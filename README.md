# J-dot-hue.github.io

Source for my personal research website, built with [Quarto](https://quarto.org) and published with GitHub Pages.

## How the site is organized

Every paper, talk, project, and dataset is its own page with the same metadata block, so the site doubles as a searchable index of my work.

| Folder | One page per | Key fields |
|---|---|---|
| `projects/<id>/index.qmd` | research project | `project-id`, `status` |
| `publications/<year-name>/index.qmd` | paper | `doi`, `dataset-doi`, `project` |
| `talks/<year-month-event>.qmd` | talk or poster | `talk-type`, `event`, `project` |
| `data/<year-name>.qmd` | dataset or code release | `repository`, `doi`, `project` |

- `project:` links an item to a project; the project page lists everything tagged with its `project-id` automatically.
- `categories:` are tags; every listing page can be filtered by them, and the site has full-text search.
- `clearance:` is **required**. It records why the item is public (DOI, public meeting program, ORNL release number). The publish workflow refuses to build if any page is missing it.

## Adding something

1. Copy the matching file from `_templates/`.
2. Fill in the metadata, including `clearance:`.
3. Preview with `quarto preview`, then commit and push. GitHub Actions builds and deploys.

## What never goes here

Unpublished results, figures or data; slides or posters not cleared for release; anything export-controlled, proprietary, or under a partner agreement; publisher-copyrighted figures or PDFs. Keep private notes in your ORNL OneDrive, or in `_private/`, which is never rendered or committed.

## One-time setup

1. Create a public repository named `J-dot-hue.github.io` and push this folder to `main`.
2. In the repository, open Settings, then Pages, and set Source to **GitHub Actions**.
3. The site appears at https://j-dot-hue.github.io after the first workflow run.

Tip: clone the repo somewhere outside OneDrive (for example `C:\Users\ixb\code\`), since OneDrive sync and git can conflict.
