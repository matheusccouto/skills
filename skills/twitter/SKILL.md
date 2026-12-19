---
name: twitter
description: Read X (Twitter) posts, threads and profiles via Teapawt fetched through Exa, no login or browser.
---

# Twitter

Fetch public X posts via Teapawt with Exa `web_fetch_exa` instead of plain HTTP, since Teapawt blocks direct requests from some IPs.

- For a post or thread, swap `x.com` or `twitter.com` for `teapawt.org` keeping the path; the page includes the author's thread replies and other replies, in order.
- For recent posts from a handle, fetch `https://teapawt.org/<handle>/rss`.
- Batch URLs in one `web_fetch_exa` call, raise `maxCharacters` for long threads, and pass `offset` to continue truncated pages.
- Read public posts only; Teapawt supports no search, metrics such as views or bookmarks, or posting.
