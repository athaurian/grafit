# Agent conventions for Grafit

These rules apply to every file in this repository. They describe current behavior. When a rule and the code disagree, trust the code and update the rule.

## Commands

Run these from the repository root unless a row says otherwise.

| Task                     | Command                                         |
| :----------------------- | :---------------------------------------------- |
| Install both toolchains  | `make install`                                  |
| Run every check          | `make check`                                    |
| Apply fixes              | `make format`                                   |
| Sync Python dependencies | `uv sync`                                       |
| Run the API with reload  | `uv run uvicorn grafit_server.app:app --reload` |
| Build the frontend       | `cd web && bun run build`                       |
| Run the backend tests    | `uv run pytest`                                 |
| Run the frontend tests   | `cd web && bun test`                            |

Use `uv run` for every Python command so the locked environment is used. Use `bun` for frontend installs and scripts. Run `make check` before finishing a change. All checks and builds must pass.

## Architecture boundaries

- `grafit_engine` is pure domain logic and must stay free of UI and server dependencies
- Do not import web or server packages into `src/grafit_engine`
- `grafit_server` is the HTTP layer and translates domain results into Pydantic response models
- Keep validation and graph logic in the engine, not in route handlers
- The project has no Vite dev proxy
- `vite-plugin-singlefile` inlines the application into `web/dist/index.html`, `web/dist/404.html`, and `web/dist/error.html`
- FastAPI serves `index.html` at `/`, `error.html` at `/error.html`, and `404.html` with HTTP 404 for unmatched non-API paths
- Extra JavaScript or CSS asset files do not match the serving model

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

`data/courses/course.schema.json` is the single canonical definition of a course JSON file. Update it in the same change as any structural edit to a course file. Validate a course against it before committing a new course.

| File     | Top level keys                               |
| :------- | :------------------------------------------- |
| Course   | `schema_version`, `course`, `nodes`, `edges` |
| Progress | `schema_version`, `courses`                  |

- Node `title` preserves source wording, while `display_title` is the curated sentence-case label used by the API and frontend
- Node `sub_cpmks` is a nonempty array of curriculum outcome labels
- Progress documents use version 2.0 with per-course `statuses` maps, and version 1.0 per-course imports are rejected
- Edge endpoints are topic ids
- Authored learning edges are illustrative and unaudited unless `audit_status` says otherwise
- Progress is client side and the server is stateless, so topic statuses arrive on each `/view` request and are never stored on the server
- Do not add accounts, sessions, or server side progress storage without a new requirement and an impact check

## Course discovery

- `grafit_server.app` calls `discover_courses()` at import time and caches the result in `COURSES`, so adding, renaming, or editing a course JSON file requires a process restart
- The loader reads every `*.json` file in `data/courses` except files ending in `.schema.json`, which means a new course file requires no code change
- Status is client progress state only
- The loader ignores course publication metadata and reference audit flags for runtime behavior

## Git hygiene

- Do not commit `research/` because the directory is gitignored for licensing reasons
- SCELE course material under `research/` must never be redistributed
- Do not commit vendored third-party trees or local browser state

## Documentation writing rules

Write documentation in English. Never use the em dash character or semicolons in prose. Avoid the `label: explanation` colon pattern in prose, and use a table or a new sentence instead. A colon at the end of a lead-in to a list or a code block is acceptable.

- Prettier formats the frontend sources and documentation. Run `make format` after edits
- Use `docs/architecture.md` and `README.md` for current state
- Do not add a trailing period to unordered list items
