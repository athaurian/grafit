# Architecture

This document describes the current runtime.

## Components

| Component       | Role                                                                                                              |
| :-------------- | :---------------------------------------------------------------------------------------------------------------- |
| `grafit_engine` | Pure Python domain logic for course loading, graph checks, recommendations, and portable progress documents       |
| `grafit_server` | FastAPI HTTP layer that translates domain results into Pydantic responses and serves the built UI                 |
| `web/src`       | React and TypeScript client with a weekly matrix, prerequisite graph, Study view, Overview page, and detail panel |
| `web/dist`      | Generated self-contained frontend pages served by FastAPI                                                         |
| `data/courses`  | Course JSON files and the authoritative JSON Schema                                                               |

## Request and response flow

| Stage                | Operation                                                    | Result                                                                              |
| :------------------- | :----------------------------------------------------------- | :---------------------------------------------------------------------------------- |
| 1. Page load         | The root route returns the built app HTML                    | The React application starts                                                        |
| 2. Course list       | The client calls `GET /api/courses`                          | Course summaries populate the sidebar and supply topic labels for search            |
| 3. Course detail     | The client calls `GET /api/courses/{id}`                     | Topics, edges, references, and published Study content load without progress status |
| 4. View request      | A status change or topic selection posts the full status map | The selected topic and current progress reach the API                               |
| 5. Derivation        | The server validates input and calls the engine              | Graph maps, the ancestor chain, a recommendation, errors, and counts return         |
| 6. Progress transfer | The client calls the app-level export or import route        | A versioned JSON document for every course leaves or enters the browser             |

The response contains derived data only. The API does not write progress to disk or server memory.

## API endpoints

| Method and path               | Purpose                                                                                                         |
| :---------------------------- | :-------------------------------------------------------------------------------------------------------------- |
| `GET /api/courses`            | List course identifiers, names, terms, topic counts, topic ids, display labels, source titles, and audit status |
| `GET /api/courses/{id}`       | Return full course detail with published Study content and without per-topic progress status                    |
| `POST /api/courses/{id}/view` | Accept statuses and an optional selected topic, then return derived graph data and a recommendation             |
| `POST /api/progress/export`   | Build a `2.0` progress document for every discovered course from submitted statuses                             |
| `POST /api/progress/import`   | Validate a `2.0` progress document and return normalized per-course status maps                                 |
| `GET /`                       | Serve the built frontend                                                                                        |
| `GET /error.html`             | Serve the boot error page preview                                                                               |
| `GET /{full_path:path}`       | Serve the custom 404 page for unmatched paths and reject unknown `api/` paths with a 404                        |

Pydantic models in `grafit_server/schema.py` define request and response contracts. Invalid statuses produce a 422 response. Course detail routes return a 404 for unknown course identifiers.

- Import and export reject unknown course and topic ids with a 422 response
- Import rejects `1.0` per-course files

## Frontend

### Views

- React and TypeScript render the application shell and study views
- The course tabs order Matrix, Graph, and Study, and the tab strip scrolls horizontally when the tabs do not fit
- Overview and Help are rail destinations outside the course tabs. About opens from Help, and Back to app moves back one destination at a time
- The root route opens Overview, and course routes open directly into the course shell without an entry prompt
- Study centers the selected topic and shows its published content, with a collapsible bibliography
- Keyboard shortcuts open quick search, cycle the three course views, and close transient panels
- Loading skeletons and the status bar pending label appear only after 150ms of pending work, so fast responses render directly
- `Ctrl G` advances through the course tabs and returns from Overview or Help to Matrix
- Entering Study or Overview collapses Details, and closing Overview, Help, or About restores the state suspended when the destination opened
- Leaving Study keeps the current Details state, a manual toggle in Study takes precedence, and selecting a prerequisite stays in Study

### Routes

- The client uses hash routes so GitHub Pages and FastAPI serve the same static build without a fallback rewrite
- `#/overview` and `#/help` are rail destinations, and `#/about` opens from Help
- `#/courses/{id}/{matrix|graph|study}` selects a course view, and an optional topic segment selects a topic
- A course route without a topic replaces the address with the first topic, and an unknown course shows the shared not-found page
- An unknown topic also canonicalizes to the first topic, while the course remains visible
- Theme, panel state, and progress stay out of the URL, so a shared link never carries personal progress. The interface language is the exception and is carried by `?lang=`
- `document.title` follows the active route

#### History

| Action                                              | History |
| :-------------------------------------------------- | :------ |
| Course, view, or topic change from a course         | Push    |
| Open a destination from a course                    | Push    |
| Switch between destinations                         | Push    |
| Select a course or search result from Help or About | Replace |
| Close a destination                                 | Pop     |
| Default topic selection or invalid route            | Replace |

### Internationalization

- Interface copy is English or Indonesian through i18next and react-i18next
- Catalogs are in `web/src/i18n/locales/en.ts` and `id.ts`, and `web/src/i18n/index.ts` initializes the runtime
- Language selection follows a fixed order:
  1. The `?lang=` parameter
  2. The `grafit:language` browser value
  3. The browser language
  4. English as the fallback
- The Help page language switch updates the URL, the stored preference, and `document.documentElement.lang`
- The navigation rail reserves the widest label across `SUPPORTED_LOCALES`, which keeps its width stable during a language switch
- Course names use balanced wrapping, and a trailing number stays bound to the previous word in narrow columns
- Dates and plurals use the active locale through `Intl`
- Enum values such as `Covered`, `Partial`, and `Missing` stay canonical in data and are translated only for display
- Course content remains English, but curated Indonesian labels (`name_id`, `display_title_id`) are shown while the interface locale is Indonesian, with English as the fallback. Bibliography titles and locators remain English
- Sources tagged `language: id` show an `ID` pill in Study, and English stays the untagged default
- Server error prose also remains English
- Static `noscript` copy stays English because it renders without JavaScript
- Indonesian occurs in the interface catalogs and the curated data labels, the documented exception to the English-only repository rule. English stays the default for every other data value, including source titles and locators

### Help and search

- Help has a Shortcuts section and a Views and navigation section
- Views and navigation groups views, panels and controls, and interactions, and component rows reuse the control icons and labels while keyboard shortcuts keep keycaps
- Help hides keyboard shortcuts on mobile or touch-only devices and keeps view interactions and topic status meanings
- Separate Help sections explain topic statuses and app-wide progress data
- Quick search is a dialog centered on desktop and anchored near the top on mobile, pins its field, and on mobile or touch layouts sizes the result list so only the list scrolls
- Quick search hides keyboard-navigation hints on mobile or touch layouts, spans every discovered course, and shows the course code beside each result
- Quick search uses Fuse.js to rank fuzzy matches on polished topic labels, wraps matches in `mark` elements, and defaults to the active course when scores tie
- Quick search reads status from each course's browser-local progress
- Selecting a result from another course switches course, returns to Matrix, and opens Details

### Adaptive scaffold

The shell uses the Material 3 breakpoint scale.

| Width            | Navigation               | Course list  | Details      |
| :--------------- | :----------------------- | :----------- | :----------- |
| Below 600px      | Bottom rail and view bar | Modal sheet  | Modal sheet  |
| 600px to 839px   | Rail                     | Modal drawer | Modal drawer |
| 840px to 1199px  | Rail                     | Modal drawer | Docked pane  |
| 1200px and above | Rail                     | Docked pane  | Docked pane  |

- Below 600px, Matrix, Graph, and Study are in a fixed bar above the bottom rail, and the chain toggle moves to the course header while its Matrix or Graph view is active
- Docked panes keep their content at a fixed inline size, animate the dock width and content opacity, set `inert` while closed, and stay mounted so the Course list filter state persists
- Panels below their dock thresholds use native `<dialog>` elements that stay mounted, animate opacity and translate, delay native `close()` until the close transition ends, and restore focus to the opener or a stable fallback
- Every overlay renders the shared `.gf-scrim` layer above the fixed view bar, rail, and alerts, and native dialog backdrops and Material Web dialog scrims stay transparent
- Overlay panels have no edge shadow, and the rail keeps its separator at every width
- The rail toggles both panes at every width and reflects the current open state, and Details stays disabled on Help, About, and Overview
- Manual pane toggles persist across breakpoint changes, overlay mode closes open panes without changing the explicit choice, and docked panes use the last explicit choice or the desktop default
- The rail width follows its widest destination label, keeps a minimum width, and supplies the drawer offset
- Page gutters use 16px on compact, 24px on medium, and 32px on expanded or larger windows
- Overview uses container queries for card columns and summary layout

### Dismissal

- Every dismissible surface registers with the dismissal stack while it is open
- Escape closes only the top layer, stops propagation, and prevents the native dialog or menu default action
- Docked side panes dismiss one at a time, with the most recently opened pane first
- Quick search marks scrollable result edges with sticky 1px `outline-variant` dividers and scrolls a keyboard-selected result into view by the nearest list edge

### Presentation

- Material Web components supply the interactive controls, Material 3 system tokens define the visual design, and shared semantic type roles define hierarchy
- Section heading counts use 12px Adwaita Sans with tabular figures, and cards and list rows pair the gap after a leading visual with their leading inset
- Subsetted Adwaita Sans and Adwaita Mono are bundled locally
- The app follows the system color scheme until a choice is saved in localStorage, then applies that theme through `:root[data-theme]`
- M3 color roles and study pill tones have dark and light token values, Help renders a compact light mode switch, and About swaps its favicon with the theme
- Theme changes apply before paint and use a view transition crossfade when supported, with reduced-motion and unsupported-browser fallbacks
- Matrix and graph views share view padding, flex gaps, and stable scrollbar gutters with the course header, and Study, About, Help, and Overview share a centered page column driven by the `--gf-page-width` token at 880px and 960px above 1600px
- The 404 page reuses that column with the normal surface roles and links back to the app root, and boot failures replace the shell with the same layout and a retry link
- Status page descriptions cap at 52ch and narrow to 34ch below 600px, and `/error.html` previews the boot error page without an API failure
- Overview presents a portfolio dashboard inside that column, the status trigger shares the high surface role with warning cards, menus, and dialogs, and Covered, Partial, and Missing use dedicated semantic color tokens

### Matrix header

- The matrix card header holds the compact Weekly matrix title and a status selection hint
- Table header cells use inherited letter spacing, and week numbers use Adwaita Sans with tabular numerals and center alignment
- Each status cell shows only a centered status icon with an accessible label, selected rows use the primary-container fill and on-primary-container text, and row hover uses the shared 8% on-surface state layer
- Course progress is not shown in the matrix. The Overview page holds combined and per-course coverage
- Mobile keeps the title and hint header with compact gutters
- Selecting a matrix row updates the selected topic and opens Details only when the pane is docked. Below 840px the row stays selected and the Details drawer opens from the rail
- Coverage warnings render inside the matrix card below the header and above the table

### Surface roles

| Token                       | Use                                                                    |
| :-------------------------- | :--------------------------------------------------------------------- |
| `surface-container-lowest`  | Graph canvas, node masks, and edge backplates                          |
| `surface-container-low`     | Rail, sidebar, matrix card, table header, detail panel, and status bar |
| `surface`                   | App background                                                         |
| `surface-container-high`    | Warning cards, menus, dialogs, graph controls, and the status trigger  |
| `surface-container-highest` | Meter tracks, keycaps, icon tiles, and active layers                   |

### Color contrast

- System roles use exact M3 HCT tones with each color family's existing hue and chroma
- Text role pairs meet 4.5:1 in both themes
- Surface container roles stay distinct and monotonic, and the `surface` to `surface-container-low` step is at least 2 L*
- The graph grid uses `--gf-dag-grid-color` at a 2:1 floor against `surface-container-lowest`
- The base graph edge uses `--gf-dag-edge-base` at a 3:1 floor against `surface-container-lowest`
- Source pills use a 12% tint and meet 4.5:1 in both themes
- `web/tests/themeContrast.test.ts` enforces every contrast floor

## Graph behavior

### Placement

- `layoutNetwork` assigns each topic a column by breadth-first distance from a foundation, then orders topics inside each column with barycenter sweeps to reduce crossings. `depth` records the column, while teaching weeks remain metadata
- Every canvas node represents a topic, including the first BFS root. The graph has no course caption or progress banner
- Every topic uses its schema `display_title` in Matrix, Graph, Study, Details, search, and summary banners. Source `title` values remain available for provenance and search aliases, and graph labels use measured Adwaita Sans widths
- Wrapping uses a 140px limit and three lines. Ellipses appear only after the final line overflows, and accessibility metadata uses the same display labels
- All labels sit left of their dots except leaves in the final column, which sit right into the canvas margin
- Column gutters use the widest left-facing label at each depth. The canvas crops to the measured node, label, and edge bounds

### Edges

- Every valid prerequisite uses midpoint cubic controls, and edges have no arrowheads and retain original course edge indices
- Same-column prerequisite runs split at node endpoints. Each visible segment retains every edge identity, and mixed status or selection states render as separate paths
- Node `prerequisites` mirrors incoming edge source order exactly, and validation reports any mismatch
- Edge color follows the source topic status. Covered uses the soft green tertiary, Partial uses the amber secondary, and Missing keeps the neutral edge tone
- Idle edges blend the status color with the neutral outline, and edges incident to the active topic use the full status color and a thicker stroke
- Prerequisites use dashed strokes and unlocks use solid strokes, and dimming overrides both status and relationship color
- Paint order places dimmed edges at the bottom, then non-selected status edges, then selected status edges. Within each selection group, Missing paints below Partial and Covered
- Earlier-topics mode applies status colors to direct and context links. Only direct incoming edges of the selected topic are dashed, other closure edges stay solid, and edges outside the closure are dimmed
- Background masks keep crossing edges from obscuring node dots

### Interaction

- Week and break overlays are absent. A 24-unit graph-space dot grid pans and zooms with the graph, and dots keep a constant screen size
- Wheel input zooms at the pointer, and controls zoom at the viewport center
- Touch supports single-finger panning, pinch zoom around the gesture midpoint, and double-tap zoom at the tap point
- A second pointer starts pinch mode instead of replacing the active pan anchor, and gestures suppress node activation
- Fast pan releases continue with decaying inertia unless reduced motion is requested
- Programmatic pans, Fit, and zoom controls animate their graph transform, while drag, wheel, pinch, and inertia update directly
- Outside earlier-topics mode, the selected topic keeps its neighborhood emphasized at rest, hover or keyboard focus previews another topic without clearing it, earlier-topics mode keeps the full ancestor closure visible, and clicked selection remains marked
- Press-and-drag pans from the background, nodes, and labels, while an unmoved node click selects the topic. Panning preserves the current focus and selection, and clicking empty graph background clears focus without changing the selected topic
- Keyboard focus takes precedence over a stationary pointer, and the zoom percentage is announced as a polite status
- A compact relationship overlay labels incoming and outgoing edge styles with dashed and solid line samples, switching to direct and context links in earlier-topics mode. The overlay shell matches its indicator, and Help explains edge color

### Framing

- First open centers the selected node at 100% with space for the relationship overlay and control gutter. The graph stays hidden until all measurements and the initial frame are ready
- Fit frames the whole graph and can use a scale below the interactive zoom floor so large graphs still fit the viewport
- Manual zoom uses the fitted scale as its floor when Fit produces a scale below 0.1, and zoom-out disables at that floor
- If font readiness or canvas measurement fails, the graph stays hidden and shows a measurement error
- Recentering, zooming, and panning reserve the bottom control gutter so focused labels remain visible
- Selection and keyboard focus recenter clipped nodes from rendered SVG bounds with layout bounds as fallback
- A settled viewport resize centers the selected node when it is clipped, so the Details pane cannot crop it

### Activation

- Topic descriptions include relationship direction and study metadata. Buttons expose pressed state and support click, Enter, and Space activation
- Topic activation updates selection and previews relationships. Below 840px it stays inside the graph, expanded activation also opens Details, and the Details navigation opens the selected topic at every width

## Study view

The Study tab uses the `menu-book` icon. It centers the selected topic and shows published readings, exercises, recommendations, and materials.

### Study layout

- The topic heading uses the shared reading-page title style. Sub-CPMK, week, and status appear below it with icons
- Prerequisites follow on their own icon-led line
- Sections use plain text headings and rows with no card containers
- Rows share one grid for the text and the trailing link state
- The page uses the shared 880px reading column, which increases to 960px above a 1600px viewport
- The course bibliography heading has no top rule. The section gap and chevron separate it

### Study content

- Source-type pills pair an icon and tone with compact labels such as Textbook, Docs, and Video
- Pill text shares the meta line baseline so the label stays level with its citation
- Metadata and citations use commas, and the pill replaces the type word in the meta line
- External links open in a new tab, and items without a public URL expose an accessible `No public link` state without repeated visible text
- Empty sections state that no published content exists for the topic
- The course bibliography is collapsed by default and lists every published source with its citation
- The API removes unready entries and items before they reach the browser
- Every topic has at least two published readings, two published exercises, and one published recommendation
- Public study sources are link-only. Archive materials stay unpublished except DDP 1 slide and lab titles

## Overview

Overview is a rail destination that presents browser-local progress across every discovered course.

### Overview summary

- The rail places Overview directly after Courses and uses the `dashboard` icon
- The shell header says Overview and shows the discovered course count
- Overall coverage divides total Covered topics by total topics. Partial topics remain visible but do not increase the percentage
- The summary keeps status labels on the left, aligns the coverage percentage on the right, and spans a segmented meter below
- Overview renders from course summaries and local statuses without waiting for the active course view request

### Course cards

- Each card uses a two-column grid with identity and counts on the left, the course icon and percentage on the right, and the meter across the bottom
- Course cards and the courses drawer use the default `menu-book` icon for every course
- The course icon uses primary color for the current course, which also keeps a primary border and exposes `aria-current`
- Card counts keep icons and values while hiding repeated status labels, and each count retains an accessible name and tooltip
- Below 360px, cards use 12px padding and an 8px column gap
- Course cards omit the course code and Current pill
- The dashboard uses a 960px maximum measure with container-driven card columns

### Overview data controls

- The always-expanded `Manage data` section uses a standard section heading and states that its actions apply to every course
- Export JSON, Import JSON, and Reset all progress are in the section
- Import JSON and Reset all progress require confirmation, and each confirmation body describes app-wide progress
- Export and Import share the first action row, and Reset spans the second row
- The action group spans the page measure at every width
- Entering Overview collapses Details and hides the earlier-topics toggle
- Selecting a search result while Overview is active returns to Matrix, opens Details, and switches course when the topic belongs elsewhere

## About

- Help links to About from a top-right plain text button with an external-link icon, and Back to app is a plain text button with an arrow icon
- Opening About focuses the Back button, and the Back button or Escape returns focus to the Help control
- Ctrl+G from About returns to Matrix and focus to the Help control
- The Contributors card lists each contributor with a GitHub avatar, display name, role, and a link to their profile
- CourseViz uses its bundled 256x256 transparent favicon in Attributions
- Attribution cards show the project name and description without a visible URL, and each card remains the outbound link

## Details panel

- Detail rows keep the icon, label, and value on one flex line, and values take the remaining width and wrap internally
- Details shows topic metadata plus dedicated prerequisite, unlock, and transparency sections
- Prerequisite and unlock rows are full-width buttons with one click target for the arrow and label
- The Open in Study action is below the status row, switches the main pane to Study, and closes Details
- Progress controls are in the always-expanded Overview data section
- Material pointers and unassigned materials are not shown in Details. Published materials are shown in Study
- Transparency rows share one label column sized for the widest label, and Public archive uses a neutral publish icon with a `Yes` or `No` value
- Source provenance remains a separate footnote
- The UI displays the schema value `Not Audited` as `Not audited` without changing course data

## Progress and persistence

- The client sends the complete status map on each view request, and the server normalizes missing topic identifiers to `Missing`
- The server stores no accounts, sessions, or progress records
- The browser persists progress in local storage under a separate key for each course, and course summaries include authoritative topic ids so Overview ignores stale local status entries
- Each local storage value uses the `2.0` document shape with a `courses` map, and the reader also accepts legacy local values
- Export and import use a `2.0` document with a `courses` map and a status map for each course
- Export writes every discovered course and topic, defaulting absent statuses to `Missing`
- Import replaces the courses present in the file, leaves other courses unchanged, and persists each imported or reset course to its own local storage key
- Import rejects unknown course and topic ids, invalid statuses, and `1.0` per-course files

## Build and serving

- `bun run build` regenerates icon data, runs TypeScript checking, and runs the Vite production build
- `vite-plugin-singlefile` inlines the compiled application into each HTML entry
- The production output is `web/dist/index.html` for the app, `web/dist/404.html` for the not-found page, and `web/dist/error.html` for the error preview
- FastAPI serves the app file at `/`, the error preview at `/error.html`, and the not-found file for unmatched non-API paths with HTTP 404
- Vite has no development proxy for `/api`

## Runtime constraints

- `grafit_server.app` calls `discover_courses()` at import time and caches the result in `COURSES`, so adding, renaming, or editing a course JSON file requires an API restart
- Course publication metadata and reference audit flags do not control runtime behavior, while Study `publication_ready` flags control which bibliography entries and items the API returns
- The [course schema](../data/courses/course.schema.json) remains the authoritative data definition

## Related documentation

- [Getting started](getting-started.md) covers local setup and startup
- [Course data](course-data.md) covers data structure and curation
- [Development](development.md) covers repository layout, commands, and build conventions
- [UI states](ui-states.md) covers preview pages for UI fallback surfaces
