# Grafit

[🇮🇩 Bahasa Indonesia](README-id.md)

Grafit is a study navigator for first-year Fasilkom UI courses. It runs in the browser and combines course content, prerequisite relationships, and personal progress in one interface. The interface is available in English and Indonesian, and course content stays in its source language with curated Indonesian labels where available.

## Problem

First-year Fasilkom UI students take more than one course at once. The material that guides their study is spread across separate places:

- Official BRP and syllabus documents on SCELE
- Per-topic slide files
- Readings
- Previous exam questions
- Personal notes

The project starts from the identification of three main problems, formulated as the following hypotheses:

1. Students are presumed to struggle when deciding the order of material to study first after falling behind in lectures.
2. Study references are scattered across those separate places.
3. Students have no prerequisite map between concepts integrated with a record of their self-study coverage.

Grafit combines the weekly plan, the prerequisite relationships, and the published study content in one study map. It is designed to help students determine what to study next and find references faster than with the BRP and SCELE folders they normally access.

## Live demo

Open <https://athaurian.github.io/grafit/>. The Pages site calls the FastAPI service at <https://optiplex.tail1e8f95.ts.net>. The [Local setup](#local-setup) section covers the local setup.

## Interface

| Matrix                                                                   | Graph                                                                                          |
| :----------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------- |
| ![Weekly matrix with course topics and progress](docs/assets/matrix.png) | ![Prerequisite graph focused on the earlier topics of a selected topic](docs/assets/graph.png) |

## Course views

| Area               | Features                                                                                         |
| :----------------- | :----------------------------------------------------------------------------------------------- |
| Weekly matrix      | Browse topics by week and view each topic's current status                                       |
| Prerequisite graph | Trace prerequisite relationships with pan, zoom, chain filtering, topic focus, and details       |
| Study              | Open published readings, exercises, recommendations, and materials for the selected topic        |
| Overview           | Compare combined and per-course coverage and export, import, or reset progress for every course  |
| Search and Help    | Find topics across courses and read shortcuts, status meanings, and progress guidance            |
| Language           | Switch the interface between English and Indonesian, with the choice kept in the URL and browser |
| Topic details      | Review prerequisites, unlocks, and audit status                                                  |

You can share the interface language through `?lang=en` or `?lang=id`, and Study marks Indonesian-language sources with a circular flag.

## Architecture

Grafit uses Python on the backend. `grafit_engine` loads and validates course files, answers graph queries, and produces recommendations and progress documents. `grafit_server` implements the HTTP API with FastAPI and serves the built React client.

The React client in `web/src` renders the interface.

## Local progress

- Progress is stored in the browser for each course
- Export and import one JSON file to move progress for every course between browsers
- The API receives the current statuses to compute each view and stores no progress
- No account or server-side session is required

## Local setup

Requirements:

- Python 3.11 or later
- [`uv`](https://docs.astral.sh/uv/)
- [`bun`](https://bun.sh/)
- GNU Make

Run these commands from the repository root:

```bash
make install
make build
uv run uvicorn grafit_server.app:app --reload --host 127.0.0.1 --port 8000
```

### App access

Open <http://127.0.0.1:8000/>. FastAPI serves the built app, and `/error.html` previews the startup error page. The [Architecture](docs/architecture.md#build-and-serving) guide covers the serving model, including the 404 behavior.

## Static deployment

The workflow in `.github/workflows/deploy-site.yml` publishes the site to <https://athaurian.github.io/grafit/> with GitHub Pages. The [Deployment](docs/deployment.md) guide covers the Pages build, the API service, and the allowed origin.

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

Start from the [Documentation index](docs/index.md). It is the single hub for current guides, the course schema, and data source notes.

## License

MIT for the source code. See [LICENSE](LICENSE). Bundled Adwaita fonts use SIL OFL 1.1, and course data has separate terms described in [Course data](docs/course-data.md).
