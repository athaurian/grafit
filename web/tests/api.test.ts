import { readFileSync } from "node:fs";
import { describe, expect, test } from "bun:test";
import { api } from "../src/lib/api";
import { REQUEST_TIMED_OUT } from "../src/strings";

describe("API base URL", () => {
  test("prefixes requests with the configured base URL", () => {
    const source = readFileSync(new URL("../src/lib/api.ts", import.meta.url), "utf8");
    const env = readFileSync(new URL("../src/vite-env.d.ts", import.meta.url), "utf8");

    expect(source).toContain(
      'const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "";',
    );
    expect(source).toContain("fetch(`${API_BASE}${path}`");
    expect(env).toContain("readonly VITE_API_BASE_URL?: string");
  });
});

describe("API request timeout", () => {
  test("turns an expired request into a timeout error", async () => {
    const originalFetch = globalThis.fetch;
    const originalTimeout = AbortSignal.timeout;
    AbortSignal.timeout = () => AbortSignal.abort();
    globalThis.fetch = (async (_input: RequestInfo | URL, init?: RequestInit) => {
      if (!init?.signal?.aborted) throw new Error("expected an aborted signal");
      throw new DOMException("The operation timed out.", "TimeoutError");
    }) as typeof fetch;

    try {
      await expect(api.courses()).rejects.toThrow(REQUEST_TIMED_OUT);
    } finally {
      globalThis.fetch = originalFetch;
      AbortSignal.timeout = originalTimeout;
    }
  });
});
