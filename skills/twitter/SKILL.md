---
name: twitter
description: Read X (Twitter) posts, threads and profiles via Teapawt fetched through Exa, no login or browser.
---

Read public X posts through Teapawt. Teapawt blocks direct requests from some IPs, so fetch its pages with Exa `web_fetch_exa` instead of a plain HTTP request.

- For a post or thread, replace `x.com` or `twitter.com` with `teapawt.org` and keep the path. The page includes the author's thread replies and other replies, in order.
- For recent posts from a handle, fetch `https://teapawt.org/<handle>/rss`.
- Batch URLs in one `web_fetch_exa` call when reading several posts. Raise `maxCharacters` for long threads and use `offset` to continue a truncated page.
- Public posts only. No search, no metrics such as views or bookmarks, no posting.
