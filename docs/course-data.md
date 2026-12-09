# Course data

This guide covers the course data structure and curation workflow.

## Authoritative schema

[`data/courses/course.schema.json`](../data/courses/course.schema.json) defines the course JSON structure with JSON Schema draft 2020-12. Update the schema in the same change as any structural course edit. Validate each new course against the schema before use.

## Current datasets

| Course                               | File             | Editorial state                                        |
| :----------------------------------- | :--------------- | :----------------------------------------------------- |
| Calculus 1                           | `calc1.json`     | Unverified archive with published public Study content |
| DDP 1                                | `ddp1.json`      | Curated with published Study content                   |
| Discrete Mathematics 1               | `dm1.json`       | Sanitized curated dataset with published Study content |
| Business and Technical Communication | `kombistek.json` | Unverified draft with published public Study content   |
| Business Management                  | `manbis.json`    | Unverified draft with published public Study content   |
| Introduction to Digital Systems      | `psd.json`       | Unverified archive with published public Study content |

All archive references remain unaudited. Every dataset uses `pending_confirmation` for publication workflow and `development_unverified` for data maturity. The table orders courses by course id, matching filename discovery.

## Schema shape

| Part               | Key fields                                                                                                                                                                                      |
| :----------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Top level          | `schema_version`, `course`, `nodes`, `edges`                                                                                                                                                    |
| Course             | `id`, `code`, `name`, optional `name_id`, `term`, `reviewed_on`, `source_scope_label`, `audit_status`, optional publication metadata, and `bibliography`                                        |
| Node identity      | `id` and `week`                                                                                                                                                                                 |
| Node curriculum    | `sub_cpmks`, `title`, `display_title`, and optional `display_title_id`                                                                                                                          |
| Node relationships | `prerequisites`, `reference`, and optional `study`                                                                                                                                              |
| Reference          | `availability`, `audit_status`, `slide_file_titles`, `slide_numbers_by_key`, `lab_topic`, `location_label`, `question_codes`, `provenance`, `publication_ready`, and optional material pointers |
| Bibliography entry | `id`, `kind`, `title`, optional `language`, authors, edition, year, publisher, url, and `publication_ready`                                                                                     |
| Study item         | `id`, `title`, optional `language`, bibliography_id, source, locator, url, note, and `publication_ready`                                                                                        |
| Study exercise     | Study item fields plus required `kind`                                                                                                                                                          |
| Study material     | `key` and `publication_ready`                                                                                                                                                                   |
| Edge               | `from`, `to`, `basis`, `audit_status`                                                                                                                                                           |

`course.source_scope_label` describes the source inventory. Workflow state remains in `course.publication_status`. Node `title` preserves source wording for provenance and search. Node `display_title` contains the curated sentence-case label used by the API and frontend.

### Bilingual labels

- English stays canonical. `course.name_id` and `node.display_title_id` are optional Indonesian labels, and the frontend uses them only while the interface locale is Indonesian, falling back to the English value when absent
- `language` marks the language of a source on bibliography entries, Study items, and material pointers. It accepts `en` or `id`, and an absent value means `en`
- Only Indonesian-language sources are tagged explicitly, so English sources stay untagged. A Study item inherits its bibliography entry's language when it has no tag of its own
- The interface shows a circular Indonesian flag beside tagged sources in Study
- The API returns both label variants (`name` and `name_id`, `display_title` and `display_title_id`, `topic_labels` and `topic_labels_id`) and never resolves a locale on the server

### Shared enums

| Enum                                       | Values                                                                               |
| :----------------------------------------- | :----------------------------------------------------------------------------------- |
| `availability`                             | `present`, `none`                                                                    |
| `audit_status`                             | `Not Audited`, `Audited`                                                             |
| `language`                                 | `en`, `id` (absent means `en`)                                                       |
| Material kinds                             | `slide`, `lab`, `material`, `practice`                                               |
| Bibliography kinds                         | `book`, `open_textbook`, `course_notes`, `documentation`, `video`, `website`, `tool` |
| Exercise kinds                             | `textbook`, `practice_set`, `past_exam`, `quiz`, `lab`                               |
| `basis`, `publication_status`, `data_tier` | Defined in the schema file                                                           |

### Study content

- `course.bibliography` holds course-level sources cited by Study, and `node.study` holds the published sections
- Every bibliography entry and study item has its own `publication_ready` flag, and the API returns only published entries and items
- A reading or exercise resolves its source and URL from `bibliography_id`, and a recommendation requires `bibliography_id` or `url`
- `study.materials` references keys declared by `reference.material_keys`, and published materials inherit their title and kind from the archive reference
- Readings, exercises, and recommendations without a public URL expose an accessible `No public link` state

### Publication coverage

| Rule              | Value                                                                                                                                    |
| :---------------- | :--------------------------------------------------------------------------------------------------------------------------------------- |
| Minimum per topic | 2 published readings, 2 published exercises, and 1 published recommendation                                                              |
| Source policy     | Public HTTPS links with verified locators and no copied source text                                                                      |
| Archive materials | DDP 1 slide and lab titles are present in Study. Reference metadata stays in topic details, and other archive pointers stay out of Study |

## Discovery and loading

- The loader reads every `*.json` file in `data/courses` except files ending in `.schema.json`, and `grafit_server.app` caches discovery in `COURSES` at import time
- Adding, renaming, or editing a course file requires an API restart
- Edge endpoints are topic identifiers, and progress arrives with each `/view` request and is never stored on the server
- The loader validates every course against the schema with format checking, but does not read `publication_status`, `data_tier`, or per-reference `audit_status` for runtime behavior

## Offline curation pipeline

| Builder                              | Input                                                | Output                        |
| :----------------------------------- | :--------------------------------------------------- | :---------------------------- |
| `scripts/build_ddp1_dataset.py`      | Local research metadata and authored Study content   | `data/courses/ddp1.json`      |
| `scripts/build_dm1_dataset.py`       | Reviewed sanitized metadata                          | `data/courses/dm1.json`       |
| `scripts/build_calc1_dataset.py`     | Local inventories and sidecars                       | `data/courses/calc1.json`     |
| `scripts/build_psd_dataset.py`       | Local inventories and sidecars                       | `data/courses/psd.json`       |
| `scripts/build_kombistek_dataset.py` | BRP weekly outline and authored public Study content | `data/courses/kombistek.json` |
| `scripts/build_manbis_dataset.py`    | BRP weekly outline and authored public Study content | `data/courses/manbis.json`    |

The builders write course JSON directly and run offline. Run a builder from the repository root with `uv run python scripts/<builder>.py` after its local inputs are in place.

### Curated source inputs

| Source input             | Curated use                                            |
| :----------------------- | :----------------------------------------------------- |
| Course lecture plan      | Weekly topic boundaries and English topic titles       |
| Curriculum plan          | Supportable Sub-CPMK labels                            |
| Local material inventory | Material coverage and stable identities                |
| Slide text sidecars      | Topic assignment and sanitized English material titles |
| Deck metadata            | DDP 1 slide indices and review date                    |
| Public study source      | Verified citation, locator, and reuse terms            |

The DDP 1, Calculus 1, and PSD builders read local inputs at build time. The Discrete Mathematics 1, Kombistek, and Manbis builders store curated mappings directly. Public Study sources are authored in each builder.

## Material identity

- Explicit material keys bind each display title to its curated material
- Assigned notes and practice files use `reference.supporting_materials`, and published materials use `study.materials` with keys declared by `reference.material_keys`
- Material without a confirmed topic assignment uses `course.unassigned_materials` and stays out of Study until a topic assignment exists
- Discrete Mathematics 1 slide ranges use reviewed sidecars, while Calc 1 and PSD slide ranges stay empty because their sidecars do not establish unambiguous topic-level ranges

## Dataset caveats

### Audit and publication state

- All current datasets use course state `pending_confirmation` and data tier `development_unverified`
- Every course and learning edge keeps audit state `Not Audited`, and every archive reference has `publication_ready` set to false
- Discrete Mathematics 1 archive mappings contain no exam or lab content
- Discrete Mathematics 1 practice mappings contain no quiz content or solutions
- Discrete Mathematics 1 curriculum mappings remain draft, unaudited, and unconfirmed
- The Discrete Mathematics 1 Countability topic maps only `slide:md1-023` because the source inventory contains a duplicate deck at key 026

### Learning progressions

- All current graphs use authored progressions marked `team_proposal_illustrative` and `Not Audited`, and they express study order and concept dependencies without claiming official curriculum approval
- Every edge points from an earlier teaching week to a later teaching week, and every non-root topic has at least one incoming edge
- Node `prerequisites` arrays mirror incoming graph edges

## Provenance and licensing

- `research/` is gitignored and holds local source material
- Raw SCELE files, downloaded archives, and file-level inventories must never be committed or redistributed
- Curated English topic titles, normalized material titles, and opaque material keys are permitted for publication without SCELE URLs or copied course content
- Public SCELE references are link-only and never include the research archive or ZIP attachments

## Add or edit a course

1. Update the authoritative schema when the data structure changes
2. Update the corresponding builder and regenerate the JSON for an existing builder-backed dataset
3. Create the JSON directly under `data/courses` for a new standalone course
4. Validate the file with `uv run python -m jsonschema -i data/courses/<course>.json data/courses/course.schema.json` and run the engine tests
5. Restart the API so course discovery reads the new file
6. Verify the course in each study view
