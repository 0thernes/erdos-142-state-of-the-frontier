"""Check report destinations against the frozen trees and optionally refresh other HTTP statuses."""

import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

from prepare import VERSION, get, paths, repos, root, save


def inspect(url):
    prefix = (
        f"https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v{VERSION}/"
    )
    if url.startswith(prefix):
        dest = (root / unquote(url.split(prefix)[1])).resolve()
        if not dest.is_relative_to(root) or not dest.is_file():
            raise ValueError(url)
        return "Edition path"
    parts = unquote(urlsplit(url).path).split("/")
    for key, (repo, pin) in repos.items():
        if len(parts) >= 5 and parts[1:3] == ["0thernes", repo] and parts[4] == pin:
            path = "/".join(parts[5:])
            if (
                path
                and path not in paths[key]
                and not any(p.startswith(path + "/") for p in paths[key])
            ):
                raise ValueError(path)
            return "Pinned path"
    if "--all" not in sys.argv and url in old:
        return old[url]
    for attempt in range(3):
        try:
            with urlopen(
                Request(
                    url,
                    headers={
                        "User-Agent": "Mozilla/5.0 (compatible; ResearchLinkCheck/1.1)"
                    },
                ),
                timeout=16,
            ) as f:
                f.read(128)
                return str(f.status)
        except HTTPError as e:
            result = "HTTP " + str(e.code)
            if e.code == 410:
                return result
        except OSError as e:
            result = type(e).__name__
        time.sleep(1 + attempt)
    return result


if __name__ == "__main__":
    old = {x["url"]: x["result"] for x in get("citations")}
    urls = sorted(
        set(
            unescape(s)
            for s in re.findall(
                'href="(https:.+?)"', (root / "Report.html").read_text(encoding="utf8")
            )
        )
    )
    with ThreadPoolExecutor(max_workers=6) as pool:
        records = [dict(url=u, result=v) for u, v in zip(urls, pool.map(inspect, urls))]
    from collections import Counter

    print(Counter(x["result"] for x in records))
    for x in records:
        if x["result"] not in ("Pinned path", "Edition path", "200"):
            print(x)
    if "--write" in sys.argv:
        save("citations", records)
