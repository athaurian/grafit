import { afterEach, describe, expect, test } from "bun:test";
import i18n, { detectLocale, localeFromSearch, setLocale } from "../src/i18n";
import en from "../src/i18n/locales/en";
import id from "../src/i18n/locales/id";
import { createRuntimeDom } from "./runtimeDom";

function flatten(value: unknown, prefix = ""): string[] {
  if (typeof value !== "object" || value === null) return [prefix];
  return Object.entries(value).flatMap(([key, child]) =>
    flatten(child, prefix ? `${prefix}.${key}` : key),
  );
}

function pluralBase(key: string): string {
  return key.replace(/_(zero|one|two|few|many|other)$/, "");
}

const enKeys = flatten(en);
const idKeys = flatten(id);

afterEach(async () => {
  await setLocale("en", { persist: false, updateUrl: false });
});

describe("catalog parity", () => {
  test("every English message has an Indonesian counterpart", () => {
    const enBases = new Set(enKeys.map(pluralBase));
    const idBases = new Set(idKeys.map(pluralBase));
    expect([...enBases].filter((key) => !idBases.has(key))).toEqual([]);
    expect([...idBases].filter((key) => !enBases.has(key))).toEqual([]);
  });

  test("every plural message has an Indonesian other form", () => {
    const pluralBases = new Set(
      enKeys.filter((key) => /_(one|other)$/.test(key)).map(pluralBase),
    );
    for (const base of pluralBases) {
      expect(idKeys).toContain(`${base}_other`);
    }
  });

  test("Indonesian plural messages do not repeat one forms", () => {
    const idPluralBases = idKeys
      .filter((key) => /_(one|other)$/.test(key))
      .map(pluralBase);
    expect(new Set(idPluralBases).size).toBe(idPluralBases.length);
  });

  test("representative translations differ from English", () => {
    expect(i18n.getFixedT("id")("status.covered")).toBe("Tuntas");
    expect(i18n.getFixedT("id")("app.matrix")).toBe("Matriks");
    expect(i18n.getFixedT("id")("sidebar.topicCount", { count: 3 })).toBe("3 topik");
    expect(i18n.getFixedT("en")("sidebar.topicCount", { count: 1 })).toBe("1 topic");
    expect(i18n.getFixedT("en")("sidebar.topicCount", { count: 3 })).toBe("3 topics");
  });
});

describe("locale detection", () => {
  test("reads only supported languages from the query string", () => {
    expect(localeFromSearch("?lang=id")).toBe("id");
    expect(localeFromSearch("?lang=id-ID")).toBe("id");
    expect(localeFromSearch("?lang=EN")).toBe("en");
    expect(localeFromSearch("?lang=fr")).toBeNull();
    expect(localeFromSearch("")).toBeNull();
  });

  test("prefers the URL, then storage, then the browser language", async () => {
    const runtime = await createRuntimeDom();
    const storageDescriptor = Object.getOwnPropertyDescriptor(
      globalThis,
      "localStorage",
    );
    Object.defineProperty(globalThis, "localStorage", {
      configurable: true,
      value: runtime.window.localStorage,
    });
    try {
      runtime.window.history.replaceState(null, "", "/?lang=id");
      runtime.window.localStorage.setItem("grafit:language", "en");
      runtime.mockProperty(runtime.window.navigator, "language", "en-US");
      expect(detectLocale()).toBe("id");

      runtime.window.history.replaceState(null, "", "/");
      expect(detectLocale()).toBe("en");

      runtime.window.localStorage.clear();
      runtime.mockProperty(runtime.window.navigator, "language", "id-ID");
      expect(detectLocale()).toBe("id");

      runtime.mockProperty(runtime.window.navigator, "language", "fr-FR");
      expect(detectLocale()).toBe("en");
    } finally {
      await runtime.cleanup();
      if (storageDescriptor) {
        Object.defineProperty(globalThis, "localStorage", storageDescriptor);
      } else {
        Reflect.deleteProperty(globalThis, "localStorage");
      }
    }
  });
});

describe("locale changes", () => {
  test("persists the choice, updates the URL, and sets the document language", async () => {
    const runtime = await createRuntimeDom();
    const storageDescriptor = Object.getOwnPropertyDescriptor(
      globalThis,
      "localStorage",
    );
    Object.defineProperty(globalThis, "localStorage", {
      configurable: true,
      value: runtime.window.localStorage,
    });
    try {
      await setLocale("id");
      expect(runtime.window.localStorage.getItem("grafit:language")).toBe("id");
      expect(runtime.window.location.search).toBe("?lang=id");
      expect(runtime.window.document.documentElement.lang).toBe("id");
      expect(i18n.t("status.covered")).toBe("Tuntas");
    } finally {
      await setLocale("en", { persist: false, updateUrl: false });
      await runtime.cleanup();
      if (storageDescriptor) {
        Object.defineProperty(globalThis, "localStorage", storageDescriptor);
      } else {
        Reflect.deleteProperty(globalThis, "localStorage");
      }
    }
  });
});
