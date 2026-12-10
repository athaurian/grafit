# Course data

This directory contains the six course JSON files, the course schema, and this Markdown readme. The course JSON files are generated artifacts. Edit their builder scripts in `scripts/` instead of editing the JSON by hand. [Course data](../../docs/course-data.md) covers the schema, the curation pipeline, and the rebuild commands.

## Markdown format

The loader discovers every `*.json` file in this directory except files ending in `.schema.json`, so a JSON readme would be treated as a course.
