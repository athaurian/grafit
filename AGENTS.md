# AGENTS.md

## Repository

Grafit is a course-dependency graph application with a pure Python domain engine
(`grafit_engine`), a stateless FastAPI server (`grafit_server`), and a
single-file Material Web frontend (`web/`).

## Layout

| Path | Contents |
| --- | --- |
| `src/grafit_engine/` | Pure domain and graph logic (no UI or HTTP dependencies) |
| `src/grafit_server/` | Stateless FastAPI HTTP layer and Pydantic response models |
| `tests/` | Backend unit and schema tests |
| `web/` | Frontend sources (`web/src/`), Material Web registrations (`web/src/main.tsx`), styles (`web/src/index.css`), and single-file build outputs (`web/dist/`) |
| `data/courses/` | Course JSON files and canonical schema (`course.schema.json`) |
| `docs/` | Architecture documentation (`docs/architecture.md`) |
| `research/` | Gitignored SCELE source material (never commit or redistribute) |

## Commands

Run all commands from the repository root. Run `make check` and the frontend
build before finishing a change.

| Task | Command |
| --- | --- |
| Install both toolchains | `make install` |
| Run lint, typecheck, and test checks | `make check` |
| Format frontend sources and docs | `make format` |
| Sync Python dependencies | `uv sync` |
| Run the API with reload | `uv run uvicorn grafit_server.app:app --reload` |
| Build the frontend | `bun --cwd web run build` |
| Run the backend tests (including schema validation) | `uv run pytest` |
| Run the frontend tests | `bun --cwd web test` |

## Architecture boundaries

- **Pure domain engine:** Keep `src/grafit_engine/` free of UI, web, and server
  imports.
- **Thin HTTP layer:** Keep `src/grafit_server/` limited to HTTP translation and
  Pydantic response models. Keep validation and graph logic in `grafit_engine`.

## Language policy

- All user facing text, data values, and comments are English
- Interface copy may be Indonesian in the bilingual UI catalogs (`web/src/i18n/locales/id.ts`), and `README-id.md` mirrors `README.md` in Indonesian. Curated Indonesian data labels (`name_id`, `display_title_id`) are also allowed
- Do not reintroduce Indonesian text anywhere else

## Frontend conventions

### CSS classes and styles

- Prefix every custom CSS class with `gf-`, for example `gf-dag-node` or `gf-sidebar`
- Keep component styles in `web/src/index.css` alongside the existing classes

### Design tokens and spacing

- Use Material 3 CSS custom properties for design tokens, with names that follow the `--md-sys-*` pattern such as `--md-sys-color-surface`
- Aliases such as `--color-surface` point back to those system tokens
- Do not introduce hard-coded color literals where a system token exists
- Layout spacing uses the `--gf-space-*` scale in `web/src/index.css`, where the name is the pixel value, for example `--gf-space-12` is 12px
- Shell density uses `--gf-header-height`, `--gf-tab-height`, and `--gf-control-height-*`

### Components and imports

- Use Material Web controls with app theme tokens, which override menu container color and outlined text-field shape
- Do not use Tailwind utility classes in markup
- A Tailwind import remains in `web/src/index.css` for theme setup, but the components use `gf-` classes and Material Web elements
- Register Material Web elements in `web/src/main.tsx` by importing their module paths, for example `@material/web/dialog/dialog.js`
- Add a new import there whenever a component starts using a new `md-` element
- TypeScript declarations are in `web/src/m3.d.ts`

## Data and schema

`data/courses/course.schema.json` is the canonical schema for course JSON files.
Update it in the same change as any structural edit to a course file, and run
`uv run pytest` (or `make check`) to validate course files against it before
committing.

| File | Top level keys |
| :--- | :--- |
| Course | `schema_version`, `course`, `nodes`, `edges` |
| Progress | `schema_version`, `courses` |

- Node `title` preserves source wording, while `display_title` is the curated sentence-case label used by the API and frontend.
- Node `sub_cpmks` is a nonempty array of curriculum outcome labels.
- Progress documents use version 2.0 with per-course `statuses` maps, and version 1.0 per-course imports are rejected.
- Edge endpoints are topic ids.
- Authored learning edges are illustrative and unaudited unless `audit_status` says otherwise.
- Progress is client side and the server is stateless, so topic statuses arrive on each `/view` request and are never stored on the server.
- **Stateless server boundary:** Do not add accounts, sessions, or server-side progress storage unless the user approves an explicit design change updating `docs/architecture.md`.

## Course discovery

- **Import-time caching:** `grafit_server.app` calls `discover_courses()` at import time and caches `COURSES`. Restart the server after adding, renaming, or editing any course JSON file.
- **Auto-discovery:** The loader reads every `*.json` file in `data/courses/` except `*.schema.json`, ignoring publication metadata and reference audit flags at runtime.

## Constraints

- **SCELE licensing (`research/`):** Do not commit or redistribute `research/` (gitignored for licensing reasons).
- **Documentation sync:** Keep `docs/architecture.md` and `README.md` aligned with implementation changes, mirror `README.md` edits in `README-id.md`, and run `make format` after editing frontend sources or documentation.
