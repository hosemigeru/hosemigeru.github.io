# hosemigeru.github.io

Academic homepage of José Miguel Figueroa-O'Farrill, built with Jekyll and served by
GitHub Pages at <https://hosemigeru.github.io>. Every `git push` to `main` republishes
the site within a minute or two.

## Where things live

| To change…               | Edit                                   |
|--------------------------|----------------------------------------|
| Papers                   | `_data/papers.yml` (mostly automatic, see below) |
| Topics (tags) for papers | `_data/tags.yml`                       |
| Talks / seminars         | `_data/talks.yml` (+ PDFs in `talks/`) |
| Lecture notes, courses   | `_data/teaching.yml` (+ PDFs in `notes/`) |
| Home page text           | `index.md`                             |
| Research overview        | `research.md`                          |
| Contact, CV              | `contact.md`, `cv.md`                  |
| Name, links, menu        | `_config.yml`                          |
| MathJax macros           | `_includes/mathjax.html`               |
| Look and feel            | `assets/css/main.css`                  |
| Photo                    | `assets/img/photo.jpeg`                |

LaTeX works everywhere: `$...$` inline and `$$...$$` displayed, in pages and in the YAML
data files (titles of papers, talks, notes).

## Papers

`_data/papers.yml` is generated from INSPIRE-HEP (author `J.M.Figueroa.O.Farrill.1`), newest
first. Each paper looks like

```yaml
- id: '2508.08390'
  title: Planons and their Carroll-Galilei symmetries
  authors: [...]                       # co-authors
  year: 2025
  journal: JHEP ...
  arxiv: '2508.08390'
  doi: ...
  inspire: ...
  tags: [nonlorentzian]                # one or more slugs from _data/tags.yml
  notes: true                          # optional: also list under Teaching
```

**Updating.** A GitHub Action (`.github/workflows/update-papers.yml`) checks INSPIRE every
Monday and commits any new papers, so remember to `git pull` before editing locally. You can
also run it from the *Actions* tab on GitHub ("Run workflow") or locally:

```sh
pip3 install pyyaml
python3 scripts/update_papers.py --dry-run   # see what's new
python3 scripts/update_papers.py
```

New papers get *suggested* tags and a `check: true` line. Fix the tags, delete the
`check: true` line, commit. Existing entries are never overwritten, so hand edits (tags,
titles) are safe. Misattributed INSPIRE records go in `EXCLUDE` at the top of the script.

**Topics.** To rename a topic, change its `name` in `_data/tags.yml`. To add one, add an
entry there and use its `slug` in papers' `tags:`. Papers with no tags appear under
"Other" in the by-topic view.

## Talks

Add an entry to `_data/talks.yml` (date, title, event, place, optional slides/video) and drop
the slides PDF into `talks/`. Future talks are shown as "Upcoming" automatically.

## Lecture notes

Copy the compiled PDF into `notes/` and add four lines under `notes:` in `_data/teaching.yml`.

## Previewing locally (optional)

You don't need this: GitHub builds the site for you. To preview before pushing, install a
recent Ruby (`brew install ruby`), then

```sh
bundle install
bundle exec jekyll serve      # open http://localhost:4000
```
