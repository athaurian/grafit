import { describe, expect, test } from "bun:test";
import { renderToStaticMarkup } from "react-dom/server";
import { ErrorPane } from "../src/components/feedback/ErrorPane";

describe("ErrorPane", () => {
  test("maps unknown course errors to user-facing copy", () => {
    const markup = renderToStaticMarkup(<ErrorPane message="Unknown course: ddp1" />);

    expect(markup).toContain("The selected course is not available");
    expect(markup).not.toContain("Unknown course");
  });

  test("maps unsupported statuses to recovery guidance", () => {
    const markup = renderToStaticMarkup(
      <ErrorPane message="unsupported status: Done" />,
    );

    expect(markup).toContain("Use Covered, Partial, or Missing");
  });
});
