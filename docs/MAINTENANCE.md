# Website maintenance guide

This repository is the source of the academic website. Most routine updates only
involve Markdown files and do **not** require editing the Hugo templates.

## Preview locally

Run this command in the repository root, then open <http://localhost:1313/>:

```powershell
hugo server --bind 127.0.0.1 --port 1313 --disableFastRender
```

The server watches the files below and refreshes the page after every save.

## Add or update a publication

1. Create a new folder at `content/publication/<short-paper-name>/`.
2. Add `index.md` in that folder using the template below.
3. Copy the PDF into `static/uploads/papers/` and set `url_pdf` to its site path.
4. Set `featured: true` only for work that should appear in **Featured
   Publications** on the home page.

```yaml
---
title: "Paper title"

# Author order is exactly the order shown on the website.
# Use `admin` for Xudong Zhu; the site highlights this name automatically.
authors:
- First Author
- admin
- Last Author

# Optional: list co-first and corresponding authors by name below.
# The website adds superscripts and explains them once at the top of Publications.
equal_contributors:
- First Author
- admin
corresponding_authors:
- admin
- Last Author

# This date controls the publication-page ordering and year section.
date: "2026-09-01T00:00:00Z"
publishDate: "2026-09-01T00:00:00Z"

publication_types: ["article-journal"]
publication: "Physical Review B"

# Optional bibliographic fields. When present, they are appended to line three.
volume: "111"
issue: "4"
pages: "045403"
# Use `article_number` instead of `pages` for journals that use article numbers.

doi: "10.xxxx/example"
url_pdf: /uploads/papers/2026-example.pdf
links:
- name: arXiv
  url: https://arxiv.org/abs/2600.00000

# A one-sentence description used on the home-page Featured Publications card.
summary: "One concise sentence explaining the paper's main result."
featured: false
---

Optional longer description of the paper.
```

The resulting author line is rendered as:

```text
First Author#, Xudong Zhu#*, Last Author*
```

## Publication-page behaviour

- `/publication/` groups papers automatically by `date`, newest year first.
- Add published journal articles only. Keep manuscripts under review and planned
  submissions outside the public repository. An article may include its arXiv link.
- PDF, DOI, and arXiv buttons appear only when `url_pdf`, `doi`, or an `arXiv`
  entry in `links` is supplied.
- The title is intentionally plain text: readers use the PDF/DOI buttons rather
  than being sent to a separate detail page.

## Homepage and images for featured papers

Set `featured: true` on the papers you want to highlight. The homepage shows the
three most recent featured entries. Put a cropped result figure named
`result-figure.png` in the paper's folder and fill in `figure_alt`. Use
`short_title` and `summary` for the heading and one-sentence finding.

Edit the public profile links and research introduction in the author profile.
The ZStar description and documentation link come from the ZStar project entry.
The homepage lists the three newest events automatically.

## Files you normally edit

| What to change | Where |
| --- | --- |
| Biography, affiliation, and profile links | `content/authors/admin/_index.md` |
| Homepage search title and selected software | `content/_index.md` |
| A paper | `content/publication/<paper>/index.md` |
| Downloadable PDFs | `static/uploads/papers/` |
| Events | `content/event/<event>/index.md` |
| Chinese CV | `content/experience.md` |
| Navigation | `config/_default/menus.yaml` |

## Daily Google Scholar citations

Every day at 08:17 China time, [Update Google Scholar citations](https://github.com/xdzhu/xdzhu.github.io/actions/workflows/scholar.yml)
checks the public profile for `JcgLVdUAAAAJ`. Use **Run workflow** on `main` for a manual check.
Only the all-time citation count and the successful check date go into `data/scholar.yaml`.
Papers, PDFs and author roles remain under manual control. Pull the latest main branch before editing locally.

If Scholar is unreachable, returns an HTTP error or challenge, or the author or count cannot
be verified, the run logs a warning and skips saving and publishing. The same applies to a
change over 25% (minimum threshold of 20). The previous count and date remain intact until
a verified check succeeds. The next scheduled check runs the following morning.
Script errors, file errors, failed pushes and deployment failures still raise errors.
For a manual correction, verify **Citations → All** on the profile and edit both YAML fields together.
The workflow requests a separate Pages build after a successful check. If deployment fails,
rerun **Deploy website to GitHub Pages**. Hugo embeds the verified values and publishes
`/scholar.json`. The USTC mirror uses the newer of the embedded and fetched snapshots.
Both sites show only the profile link if JavaScript is disabled or the last verified date
is more than 30 calendar days old in China. A fresh snapshot restores the count and date.
