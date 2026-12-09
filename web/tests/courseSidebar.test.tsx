import { describe, expect, test } from "bun:test";
import { renderToStaticMarkup } from "react-dom/server";
import { CourseSidebar } from "../src/components/CourseSidebar";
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

describe("course sidebar", () => {
  test("uses the default book icon for every course", () => {
    const markup = renderToStaticMarkup(
      <CourseSidebar
        courses={[course("CSGE601020"), course("CSIM601190")]}
        activeId={null}
        onSelect={() => {}}
      />,
    );

    expect(markup.split(ICONS["menu-book"].body)).toHaveLength(3);
    expect(markup).not.toContain(ICONS.code.body);
    expect(markup).not.toContain(ICONS["business-center"].body);
  });
});
