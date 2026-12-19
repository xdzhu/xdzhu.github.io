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
# The website adds the superscripts and explanatory note automatically.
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
First Author#, Xudong Zhu#*, Last Author* (# co-first author · * corresponding author)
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

## Future daily citation sync

The Publications page reads the dated citation snapshot in `data/scholar.yaml`.
Update the count and date together after checking the linked Scholar profile.
First-author, equal-contribution, and corresponding-author roles are counted
once per paper using the publication metadata.

This is not enabled yet. When the site is ready to be published, use a scheduled
GitHub Action with a Google Scholar-compatible provider such as SerpAPI. Store the
provider key in a GitHub Actions Secret; do not put it in this repository. The
action should update citation data and flag newly detected records for review,
rather than publishing unverified papers or PDFs automatically.
