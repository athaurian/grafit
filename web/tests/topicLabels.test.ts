import { describe, expect, test } from "bun:test";
import { displayTitle, formatSubCpmks } from "../src/graph/topicLabels";

describe("topic labels", () => {
  test("prefers the curated display title", () => {
    expect(
      displayTitle({
        title: "Source Title",
        display_title: "Source title",
      }),
    ).toBe("Source title");
  });

  test("formats one and multiple outcomes", () => {
    expect(formatSubCpmks(["Sub-CPMK 2"])).toBe("Sub-CPMK 2");
    expect(formatSubCpmks(["Sub-CPMK 10", "Sub-CPMK 11"])).toBe("Sub-CPMK 10 and 11");
    expect(formatSubCpmks(["Sub-CPMK 1", "Sub-CPMK 2", "Sub-CPMK 17"])).toBe(
      "Sub-CPMK 1, 2, and 17",
    );
  });
});
