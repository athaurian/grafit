import { describe, expect, test } from "bun:test";
import { renderToStaticMarkup } from "react-dom/server";
import { CourseSidebar } from "../src/components/CourseSidebar";
import { courseCategory, courseIcon } from "../src/courseCategories";
import { ICONS } from "../src/icons";
import type { CourseMeta } from "../src/types";

function course(code: string): CourseMeta {
  return {
    id: code,
    code,
    name: code,
    term: "Test term",
    topic_count: 1,
    topic_ids: ["topic"],
    topic_labels: { topic: "Topic" },
    topic_source_titles: { topic: "Topic" },
    audit_status: "Not Audited",
  };
}

describe("course categories", () => {
  test("maps every current course code to its subject icon", () => {
    const expected = {
      CSGE601012: ["mathematics", "calculate"],
      CSGE601020: ["programming", "code"],
      CSGE601010: ["theory", "account-tree"],
      CSIM603291: ["business-communication", "edit-note"],
      CSIM601190: ["business-management", "business-center"],
      CSCM601150: ["computer-systems", "memory"],
    } as const;

    for (const [code, [category, icon]] of Object.entries(expected)) {
      expect(courseCategory(code)).toBe(category);
      expect(courseIcon({ code })).toBe(icon);
    }
  });

  test("uses the book fallback for an unknown course code", () => {
    expect(courseCategory("UNKNOWN")).toBe("other");
    expect(courseIcon({ code: "UNKNOWN" })).toBe("menu-book");
  });

  test("renders subject icons in the courses drawer", () => {
    const markup = renderToStaticMarkup(
      <CourseSidebar
        courses={[course("CSGE601020"), course("CSIM601190")]}
        activeId={null}
        onSelect={() => {}}
      />,
    );

    expect(markup).toContain(ICONS.code.body);
    expect(markup).toContain(ICONS["business-center"].body);
    expect(markup).not.toContain(ICONS["menu-book"].body);
  });

  test("renders the fallback in the courses drawer", () => {
    const markup = renderToStaticMarkup(
      <CourseSidebar
        courses={[course("UNKNOWN")]}
        activeId={null}
        onSelect={() => {}}
      />,
    );

    expect(markup).toContain(ICONS["menu-book"].body);
  });
});
