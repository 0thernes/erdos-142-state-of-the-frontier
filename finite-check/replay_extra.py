"""Native replays for edition 1.1.0. Run with -B. See README.md."""
import argparse
import json
import lzma
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from audit import digest, here, read
from independent import PIN, need

ORDER = [65,69,52,26,25,24,23,22,27]


def compile_cpp(path, folder):
    exe = folder/(path.stem+('.exe' if os.name=='nt' else ''))
    cmd = [os.environ.get('CXX','g++'),'-std=c++17','-O3','-Wall','-Wextra']
    if os.name=='nt':
        cmd.append('-static')
    env = {**os.environ,'TMP':str(folder),'TEMP':str(folder),'TMPDIR':str(folder)}
    subprocess.run([*cmd,str(path),'-o',str(exe)],check=True,env=env,cwd=folder)
    return str(exe)


def controls(exe, folder):
    path = folder/'example.ap3'

    def sample(a=1,b=1,v=2,p=2,count=1):
        return (struct.pack('<8s7I',b'AP3BLOCK',1,p,3,1,1,2,count)
                +struct.pack('<QQI',a,b,v)*count)

    valid = sample()
    cases = [
        (valid, None),
        (valid[:6], 'missing file or signature'),
        (b'X'+valid[1:], 'signature'),
        (sample(p=0), 'header'),
        (valid[:-1], 'truncated'),
        (valid+b'X', 'trailing bytes'),
        (sample(count=2), 'duplicate state'),
        (sample(a=0), 'invalid state'),
        (sample(b=2), 'invalid state'),
        (sample(v=3), 'invalid state'),
        (sample(v=1), 'uncovered checkpoint'),
        (sample(b=0), 'uncovered checkpoint'),
    ]
    for blob,err in cases:
        path.write_bytes(blob)
        proc = subprocess.run([exe,str(path)],text=True,capture_output=True,cwd=folder)
        if err:
            need(proc.returncode==1 and proc.stderr.strip()==err and not proc.stdout,
                 ('unexpected response',err,proc))
        else:
            need(proc.returncode==0 and proc.stdout.strip()=='3 1 2 3 1 1 2 1 3 1'
                 and not proc.stderr, 'valid sample')
    print('Small certificate passed,',len(cases)-1,'mutations rejected',flush=True)


def unpack(repo,folder):
    pins = json.loads(read('pins.json'))
    inputs = {}
    for path,dig in pins.items():
        blob = subprocess.check_output(['git','-C',str(repo),'show',PIN+':'+path])
        need(digest(blob)==dig, 'Git blob mismatch '+path)
        if path.endswith(('.cpp','.py')):
            (folder/Path(path).name).write_bytes(blob)
            continue
        raw = lzma.decompress(blob) if path.endswith('.xz') else blob
        form,d,p,q,first,stride,cap,count = struct.unpack('<8s7I',raw[:36])
        size = {b'AP3BLOCK':20,b'AP3B128!':36,b'AP4BLOCK':16}[form]
        need(len(raw)==36+size*count and d not in inputs,'header inconsistency')
        inputs[d] = folder/f'block{d}.raw'
        inputs[d].write_bytes(raw)
    need(set(inputs)==set(ORDER),'certificate coverage')
    return inputs


def reproduce(name, cmd, folder):
    out = subprocess.check_output(cmd,cwd=folder,text=True)
    need(out.splitlines()==read(name).splitlines(),'transcript mismatch '+name)
    print(name,'reproduced',flush=True)


def replay(args,folder):
    if args.part in ('all','blocks','controls'):
        exe = compile_cpp(here/'blocks.cpp',folder)
        controls(exe,folder)
    if args.part in ('all','seven'):
        reproduce('seven.txt',[compile_cpp(here/'seven.cpp',folder)],folder)
    if args.part in ('all','project','blocks'):
        data = unpack(args.repo.resolve(),folder)
        print('11 source blobs match the pinned SHA-256 values',flush=True)
        if args.part in ('all','project'):
            reproduce('SmallPrime.txt',[sys.executable,'-B',str(folder/'SmallPrime.py')],folder)
            reproduce('d7.tsv',[compile_cpp(folder/'deletions.cpp',folder),'7'],folder)
        if args.part in ('all','blocks'):
            reproduce('blocks.txt',[exe,*[str(data[d]) for d in ORDER]],folder)


if __name__=='__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('repo',type=Path,nargs='?',help='local checkout of the Atlas')
    cli.add_argument('--part',choices=['all','controls','seven','project','blocks'],default='all')
    args = cli.parse_args()
    if args.repo is None and args.part in ('all','project','blocks'):
        cli.error('this pass requires a local Atlas checkout')
    with tempfile.TemporaryDirectory(dir=here) as td:
        replay(args,Path(td))
