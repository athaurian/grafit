.PHONY: install check test python-test web-test lint lint-python lint-web format-check format build states generated-snapshot generated-check

install:
	uv sync
	cd web && bun install

check: lint test generated-snapshot build states generated-check

test: python-test web-test

python-test:
	uv run pytest

web-test:
	cd web && bun test

lint: lint-python lint-web format-check

lint-python:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy src/grafit_engine src/grafit_server

lint-web:
	cd web && bun run lint

format-check:
	./web/node_modules/.bin/prettier --check .

format:
	uv run ruff check --fix .
	uv run ruff format .
	cd web && bun run lint -- --fix
	./web/node_modules/.bin/prettier --write .

build:
	cd web && bun run build

states:
	cd web && bun run states:build

GENERATED_SNAPSHOT := $(shell git rev-parse --git-dir)/grafit-generated-checksums

generated-snapshot:
	@{ \
		sha256sum web/src/icons.ts; \
		find web/states -type f -print0 | sort -z | xargs -0 -r sha256sum; \
	} > "$(GENERATED_SNAPSHOT)"

generated-check:
	@{ \
		sha256sum web/src/icons.ts; \
		find web/states -type f -print0 | sort -z | xargs -0 -r sha256sum; \
	} > "$(GENERATED_SNAPSHOT).after"
	@if ! diff -u "$(GENERATED_SNAPSHOT)" "$(GENERATED_SNAPSHOT).after"; then \
		echo "Generation changed the output. Review the files, then rerun make check."; \
		exit 1; \
	fi
	@rm -f "$(GENERATED_SNAPSHOT)" "$(GENERATED_SNAPSHOT).after"
