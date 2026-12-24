# saved-links-site
Useful links from random reels I find over time.

**[Open the saved links page](https://habatrail.github.io/saved-links-site/)**

A sorted catalog of maker, design and code links, each followed back to the real tool, repo or archive. Styled like an old printer's type specimen book.

## How it works

- `index.html` is the whole page. It loads the links from `links.json`.
- `links.json` holds one object per link:
  `{"cat", "note", "url", "extra", "what", "raw", "st"}`, where `st` is `live`, `reel`, `gated` or `other` (partly checked).
- Counts, the block tally and the footer are worked out from `links.json`, so nothing needs updating by hand.

## Adding a link

Use the **+ Add link** button on the page, or open a new issue with the "Add a link" form. A GitHub Action adds it to `links.json`, commits, and closes the issue. Only the repo owner's submissions are added; anyone else's are ignored.

You can also edit `links.json` directly on GitHub.

## Content rules

No em dashes, no emojis, one-line descriptions. 