# Grafit

Grafit is a browser-local study navigator for first-year Fasilkom UI courses. It combines course content, learning dependencies, and personal progress in one interface.

## Why Grafit

First-year Fasilkom UI students take more than one course at once. The weekly plan and lecture files are separate from readings and personal notes. Grafit combines the weekly order, the learning dependencies, and the study content in one study map. Progress stays in the browser.

## Live demo

Open <https://athaurian.github.io/grafit/>. The Pages site calls the FastAPI service at <https://optiplex.tail1e8f95.ts.net>. A local run is documented below.

## Interface

| Matrix                                                                   | Graph                                                                                          |
| :----------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------- |
| ![Weekly matrix with course topics and progress](docs/assets/matrix.png) | ![Prerequisite graph focused on the earlier topics of a selected topic](docs/assets/graph.png) |

## Explore a course

| Area               | Features                                                                                         |
| :----------------- | :----------------------------------------------------------------------------------------------- |
| Weekly matrix      | Browse topics by week and view each topic's current status                                       |
| Prerequisite graph | Trace learning dependencies with pan, zoom, chain filtering, topic focus, and inspection         |
| Study              | Open published readings, exercises, recommendations, and materials for the selected topic        |
| Overview           | Compare combined and per-course coverage and export, import, or reset progress for every course  |
| Search and Help    | Find topics across courses and read shortcuts, status meanings, and progress guidance            |
| Language           | Switch the interface between English and Indonesian, with the choice kept in the URL and browser |
| Topic details      | Review prerequisites, unlocks, and audit status                                                  |

## Architecture

Python implements the course engine and HTTP API. The React client is the presentation layer.

- The Python engine validates course files and computes graph queries
- The engine produces recommendations and progress documents
- The build writes three self-contained HTML entries for the app, 404 page, and error page, and the Python server serves them

## Keep progress local

- Progress is stored in the browser for each course
- One JSON export and import moves progress for every course between browsers
- The API receives the current statuses to compute each view and stores no progress
- No account or server-side session is required

## Run locally

Requirements:

- Python 3.11 or newer
- [`uv`](https://docs.astral.sh/uv/)
- [`bun`](https://bun.sh/)
- GNU Make

Run these commands from the repository root:

```bash
make install
make build
uv run uvicorn grafit_server.app:app --reload --host 127.0.0.1 --port 8000
```

Run `make check` before pushing changes.

### Open the app

Open <http://127.0.0.1:8000/>. FastAPI serves the app from `web/dist/index.html` at `/`. Unmatched non-API paths receive the custom page from `web/dist/404.html` with HTTP 404, and unknown `api/` paths return a JSON 404. Preview the boot error page at <http://127.0.0.1:8000/error.html>.

## Static deployment

The workflow in `.github/workflows/deploy-site.yml` builds the self-contained HTML entries in `web/dist` and publishes them to <https://athaurian.github.io/grafit/> with GitHub Pages. The build sets `VITE_API_BASE_URL` to the Tailscale Funnel address that serves the FastAPI app and `VITE_BASE_PATH` to `/grafit/`. The API returns cross-origin response headers only for the Pages origin.

## Current scope

| Course                               | Data state                |
| :----------------------------------- | :------------------------ |
| Calculus 1                           | Unverified archive        |
| DDP 1                                | Curated                   |
| Discrete Mathematics 1               | Sanitized curated dataset |
| Business and Technical Communication | Unverified draft          |
| Business Management                  | Unverified draft          |
| Introduction to Digital Systems      | Unverified archive        |

All archive references remain unaudited. Every course publishes Study content with public readings, exercises, and recommendations. DDP 1 also publishes sanitized slide and lab titles. Prerequisite links are illustrative team proposals, and recommendations are not official academic guidance.

## Team

| Contributor                                                   | Contribution                             |
| :------------------------------------------------------------ | :--------------------------------------- |
| [Hanif Ilham Athaurrahman](https://github.com/athaurian)      | Lead developer and maintainer            |
| [Freinta Yemima Mokanne](https://github.com/raiynarey)        | Kombistek course build and data curation |
| [Aiko Taneisha Najla Adifa](https://github.com/aikotaneishaa) | Manbis course build and data curation    |

## Project context

Grafit is a group project for Fundamentals of Programming 1 (DDP 1), Odd Semester 2026/2027. The public repository is the source of the submission. Grafit is an independent student project and is not affiliated with Fasilkom UI or SCELE.

## Documentation

Start from the [Documentation index](docs/index.md). It is the single hub for current guides, the authoritative course schema, and provenance records.

## License

MIT for the source code. See [LICENSE](LICENSE). Bundled Adwaita fonts use SIL OFL 1.1, and course data has separate provenance described in [Course data](docs/course-data.md).
