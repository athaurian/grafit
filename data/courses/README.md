# Course data

The six current course JSON files in this directory are generated artifacts. Edit their builder scripts in `scripts/` instead of editing these files by hand. Regenerate a file by running its builder from the repository root with `uv run python scripts/<builder>.py`. Standalone courses use direct JSON authoring as described in [Course data](../../docs/course-data.md).

| Builder                              | Output                        |
| :----------------------------------- | :---------------------------- |
| `scripts/build_calc1_dataset.py`     | `data/courses/calc1.json`     |
| `scripts/build_ddp1_dataset.py`      | `data/courses/ddp1.json`      |
| `scripts/build_dm1_dataset.py`       | `data/courses/dm1.json`       |
| `scripts/build_kombistek_dataset.py` | `data/courses/kombistek.json` |
| `scripts/build_manbis_dataset.py`    | `data/courses/manbis.json`    |
| `scripts/build_psd_dataset.py`       | `data/courses/psd.json`       |

`data/courses/course.schema.json` is the authoritative definition of a course file. Each builder validates its dataset against that schema before writing the JSON file.

## Why this file is Markdown

The loader discovers every `*.json` file in this directory except files ending in `.schema.json`, so a JSON readme would be treated as a course.
