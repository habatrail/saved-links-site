"""Append a link from an add-link issue form to links.json.

Reads the issue body from the ISSUE_BODY environment variable. Issue forms
render each field as "### Label" followed by the answer.
"""
import json
import os
import re
import sys

STATUS = {
    "Live source": ("live", "live"),
    "Reel is the source": ("reel", "reel only"),
    "Gated: comment or bio link": ("gated", "gated"),
    "Partly checked": ("other", "partly checked"),
}


def fields(body):
    out = {}
    for block in re.split(r"^### ", body, flags=re.M)[1:]:
        label, _, value = block.partition("\n")
        value = value.strip()
        out[label.strip()] = "" if value == "_No response_" else value
    return out


def main():
    f = fields(os.environ.get("ISSUE_BODY", ""))
    url = f.get("Link", "").strip()
    if not re.match(r"^https?://\S+$", url, re.I):
        sys.exit("The link must start with https:// and contain no spaces.")
    cat = f.get("Category", "").strip()
    if cat.startswith("New category"):
        cat = f.get("New category name", "").strip()
    if not cat:
        sys.exit("No category given.")
    st, label = STATUS.get(f.get("Status", ""), ("other", "partly checked"))
    row = {
        "cat": cat[:80],
        "note": f.get("My note", "").strip()[:200],
        "url": url,
        "extra": f.get("Extra links", "").strip()[:400],
        "what": f.get("What it is", "").strip()[:400],
        "raw": label + " (my add)",
        "st": st,
        "mine": True,
    }
    with open("links.json", encoding="utf-8") as fh:
        data = json.load(fh)
    if any(d.get("url") == url for d in data):
        sys.exit("That link is already on the page.")
    # Insert after the last row of the same category, or at the end before D&D.
    idx = max((i for i, d in enumerate(data) if d["cat"] == cat), default=None)
    if idx is None:
        dnd = next((i for i, d in enumerate(data) if d["cat"] == "D&D"), len(data))
        data.insert(dnd, row)
    else:
        data.insert(idx + 1, row)
    with open("links.json", "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("Added:", row["note"], "->", cat)


if __name__ == "__main__":
    main()
