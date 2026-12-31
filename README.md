# The quantum map

The quantum map of the [Quantum Research Center](https://quantumresearch.center), served at
[quantumresearch.center/map/](https://quantumresearch.center/map/).

The map places quantum science as land: six fields, their subfields and topics, and the results proved in them. Each place
sits where its prerequisites put it, joined to them by roads. Every place has a page with its definition, its standing
and sources, the course sections, articles, papers, projects and tools about it, and the proof moves it shares with
other places. The map is also published as open data (CC BY 4.0) at
[/map/data/](https://quantumresearch.center/map/data/).

Until 2026-12-27 the map was the site's landing page, with its files at `/quantum-map/`. The site forwards the old place pages,
and `/map/#topic-id` links from the older topic map still open the same topic.

## Layout

| Path | What it holds |
|---|---|
| `content/world.json`, `content/places/*.json`, `content/layout.json` | the fields, every place, and the survey that positions them |
| `content/threads.json`, `content/arguments.json`, `content/strategies.json` | the deep ideas, the proof moves and the proof strategies that run through many places |
| `content/pages/<id>.md` | hand-written place pages |
| `content/components/*.json` | copies of the other parts' manifests: their pages, the places each concerns, the courses' outlines (`scripts/manifests.py`) |
| `content/quantummap.md`, `content/quantummap-daily.md`, `content/LOG.md` | the design, the daily growth procedure, and the log |
| `build.py` | the builder: `place`, `check`, `report`, `find`, `suggest-links`, …, and with no command the whole map and `qrc.json` |
| `map.js`, `map.css`, `template.html.in`, `place.css` | the map page and the place pages |
| `frame.py`, `site_navigation.py`, `site_logo.py`, `asset_versions.py` | the site's frame round the place pages (see below) |
| `scripts/daily.py`, `content/daily.json` | the daily brief, and the record of reviews, defects and changes to the procedure |
| `scripts/check_sources.py` | looks up the works a place cites |
| `tests/` | `python3 -m unittest discover -s tests` (the browser tests need Node and Chrome) |

## How this repository joins the site

- **From the site and the other parts.** `frame.py` reads the site's frame, `assets/shell.json`: the bar, the footer and the
  versions of the shared styles. It reads it from the site checkout beside this one (`../quantumresearchcenter`), else from the
  live site. `scripts/manifests.py` copies the manifests of the courses, news, research and tools, whose pages and places the
  map's layers and place pages show.
- **To the site and the other parts.** `build.py` writes `qrc.json`: the map's pages, each place by its page, the six fields
  with their names and colours, and the data files. The site reads it to:
  - publish the fields in its frame;
  - check every other part's place ids;
  - forward the old `/quantum-map/` pages.
- **Read live by the site.** The build also writes `part.json` and `sitemap.xml`, which the site reads in the reader's browser: the sky on the site's landing page (the fields and every place where the map draws it) and the map's entries in the bar's search and menu. A deploy of this repository reaches them at once, without a build of the site. The format is described in the site's `MAINTAINING.md` ("How the parts join").

  The other parts read `data/places.json` and `moves.json` for their place links and proof moves.

## Building and previewing

```sh
python3 scripts/manifests.py   # the other parts' manifests, from their checkouts or the live site
python3 build.py check
python3 build.py
python3 -m unittest discover -s tests
```

`python3 scripts/run_tests.py` runs the same tests in several processes, in about a minute.

Install the check that runs before every push once per checkout. It does what the deploy does, on the commit being pushed, and
stops a push that would fail to publish:

```sh
ln -s ../../scripts/check_push.sh .git/hooks/pre-push
```

The map page loads the site's styles from the site's root. To see it, run `python3 scripts/components.py link map` in the
site's checkout, and serve the site's root. The browser tests do the same: they serve the site checkout beside this one
(or `QRC_SITE`), with this repository linked in as `map/`.

The map's data are under the Creative Commons Attribution 4.0 International licence (CC BY 4.0); the code is under the
Apache License 2.0 (`LICENSE`).
