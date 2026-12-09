import { describe, expect, test } from "bun:test";
import { setLocale } from "../src/i18n";
import {
  courseDisplayName,
  courseName,
  prefersIndonesian,
  topicName,
} from "../src/i18n/content";

const course = { name: "Business Management", name_id: "Manajemen Bisnis" };
const topic = {
  title: "Managers in the Workplace",
  display_title: "Managers in the workplace",
  display_title_id: "Manajer di tempat kerja",
};

describe("content localization", () => {
  test("uses English by default", async () => {
    await setLocale("en", { persist: false, updateUrl: false });

    expect(prefersIndonesian()).toBe(false);
    expect(courseName(course)).toBe("Business Management");
    expect(topicName(topic)).toBe("Managers in the workplace");
  });

  test("uses Indonesian labels when the locale is id", async () => {
    await setLocale("id", { persist: false, updateUrl: false });
    try {
      expect(prefersIndonesian()).toBe(true);
      expect(courseName(course)).toBe("Manajemen Bisnis");
      expect(topicName(topic)).toBe("Manajer di tempat kerja");
    } finally {
      await setLocale("en", { persist: false, updateUrl: false });
    }
  });

  test("falls back to English when an Indonesian label is missing", async () => {
    await setLocale("id", { persist: false, updateUrl: false });
    try {
      expect(courseName({ name: "Calculus 1", name_id: null })).toBe("Calculus 1");
      expect(topicName({ title: "Limits", display_title: "Limits" })).toBe("Limits");
    } finally {
      await setLocale("en", { persist: false, updateUrl: false });
    }
  });

  test("binds a trailing number for display without changing the plain name", async () => {
    await setLocale("id", { persist: false, updateUrl: false });
    try {
      const numbered = {
        name: "Fundamentals of Programming 1",
        name_id: "Dasar-Dasar Pemrograman 1",
      };
      expect(courseName(numbered)).toBe("Dasar-Dasar Pemrograman 1");
      expect(courseDisplayName(numbered)).toBe("Dasar-Dasar Pemrograman\u00A01");
    } finally {
      await setLocale("en", { persist: false, updateUrl: false });
    }
  });

  test("keeps names without a trailing number unchanged for display", async () => {
    await setLocale("en", { persist: false, updateUrl: false });
    expect(courseDisplayName({ name: "Discrete Mathematics", name_id: null })).toBe(
      "Discrete Mathematics",
    );
  });
});
