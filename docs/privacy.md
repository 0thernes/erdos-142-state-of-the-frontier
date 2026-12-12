# Reader privacy

The [Atlas](../web/atlas.js) and [Lab](../web/lab.js) process input in the browser. Their application code has no account system, analytics service, tracking cookies, remote quiz grader or AI inference request. Download the full edition and open it locally to work offline.

| Information | Purpose and location | Retention and control |
|---|---|---|
| Atlas query, filter, collection and page | Filter public records in the current page. A saved view can include search text in the URL fragment. | Clear the search and close the tab. Remove saved links, history and synced copies separately. Review the fragment before sharing. |
| Quiz choices and calculated outputs | Score the quiz and display results in the Lab. | Reset or close the page. An optional JSON download contains responses, score, edition and calculation outputs. |
| Atlas exports | Save matching public records to a local JSON file. | The reader controls downloads. Delete saved files, shared copies and any backups separately. |
| Contributor names, identifiers and public source references | Credit work and make claims traceable in the distributed documents and source history. | Public editions are retained for citation. A correction can update later editions. Existing downloaded copies cannot be recalled. |

The browser or operating system can retain history, form state and downloads. Visiting a hosted page, following a source link, using GitHub or requesting optional online reconstruction sends ordinary web requests to the relevant provider. Its handling of server logs is outside this application. The local verifier needs no login.

Keep personal information, access tokens, identifying paths and unsanitized logs out of public reports. Use the [private reporting route](../SECURITY.md) for accidental disclosure. Include the affected version and location without repeating the sensitive content.
