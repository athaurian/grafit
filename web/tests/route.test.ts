import { describe, expect, test } from "bun:test";
import { parseRoute, serializeRoute } from "../src/lib/route";

describe("route parsing", () => {
  test("parses the top-level destinations", () => {
    expect(parseRoute("#/overview")).toEqual({ name: "overview" });
    expect(parseRoute("#/help")).toEqual({ name: "help" });
    expect(parseRoute("#/about")).toEqual({ name: "about" });
  });

  test("parses every course view", () => {
    for (const view of ["matrix", "graph", "study"] as const) {
      expect(parseRoute(`#/courses/kombistek/${view}`)).toEqual({
        name: "course",
        courseId: "kombistek",
        view,
        topicId: null,
      });
    }
  });

  test("parses a selected topic", () => {
    expect(parseRoute("#/courses/kombistek/study/kombistek-w01-foundations")).toEqual({
      name: "course",
      courseId: "kombistek",
      view: "study",
      topicId: "kombistek-w01-foundations",
    });
  });

  test("round-trips encoded identifiers", () => {
    const route = {
      name: "course" as const,
      courseId: "course/one",
      view: "study" as const,
      topicId: "topic one",
    };

    const hash = serializeRoute(route);

    expect(hash).toBe("#/courses/course%2Fone/study/topic%20one");
    expect(parseRoute(hash)).toEqual(route);
  });

  test("rejects a malformed topic segment", () => {
    expect(parseRoute("#/courses/kombistek/study/%E0%A4%A")).toBeNull();
  });

  test("serializes a course route without a topic", () => {
    expect(
      serializeRoute({
        name: "course",
        courseId: "kombistek",
        view: "study",
        topicId: null,
      }),
    ).toBe("#/courses/kombistek/study");
  });

  test("accepts trailing slashes and ignores hash queries", () => {
    expect(parseRoute("#/courses/kombistek/matrix/")).toEqual({
      name: "course",
      courseId: "kombistek",
      view: "matrix",
      topicId: null,
    });
    expect(parseRoute("#/courses/kombistek/graph?chain=1")).toEqual({
      name: "course",
      courseId: "kombistek",
      view: "graph",
      topicId: null,
    });
  });

  test("rejects empty and malformed hashes", () => {
    expect(parseRoute("")).toBeNull();
    expect(parseRoute("#")).toBeNull();
    expect(parseRoute("#/")).toBeNull();
    expect(parseRoute("#/courses")).toBeNull();
    expect(parseRoute("#/courses/kombistek")).toBeNull();
    expect(parseRoute("#/courses/kombistek/lecture")).toBeNull();
    expect(parseRoute("#/courses//matrix")).toBeNull();
    expect(parseRoute("#/courses/%E0%A4%A/matrix")).toBeNull();
    expect(parseRoute("#/courses/kombistek/matrix/one/two")).toBeNull();
    expect(parseRoute("#/unknown")).toBeNull();
    expect(parseRoute("courses/kombistek/matrix")).toBeNull();
  });

  test("serializes the top-level destinations", () => {
    expect(serializeRoute({ name: "overview" })).toBe("#/overview");
    expect(serializeRoute({ name: "help" })).toBe("#/help");
    expect(serializeRoute({ name: "about" })).toBe("#/about");
  });
});
