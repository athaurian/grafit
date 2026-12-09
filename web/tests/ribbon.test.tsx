import { describe, expect, test } from "bun:test";
import { readFileSync } from "node:fs";
import { act } from "react";
import { Ribbon } from "../src/components/Ribbon";
import { createRuntimeDom } from "./runtimeDom";

type Runtime = Awaited<ReturnType<typeof createRuntimeDom>>;

function stubWindow(runtime: Runtime, matchesCompact: boolean) {
  runtime.mockProperty(runtime.window, "matchMedia", (query: string) => ({
    matches: matchesCompact && query.includes("max-width: 599px"),
    media: query,
    onchange: null,
    addEventListener: () => {},
    removeEventListener: () => {},
    addListener: () => {},
    removeListener: () => {},
    dispatchEvent: () => false,
  }));
}

function stubRailWidth(runtime: Runtime, width: () => number) {
  runtime.mockProperty(
    runtime.window.HTMLElement.prototype,
    "getBoundingClientRect",
    function (this: HTMLElement) {
      const railWidth = this.classList.contains("gf-rail") ? width() : 0;
      return new runtime.window.DOMRect(0, 0, railWidth, 900);
    },
  );
}

function ribbon() {
  return (
    <Ribbon
      sidebarOpen={false}
      detailOpen={false}
      overviewOpen={false}
      helpOpen={false}
      aboutOpen={false}
      onToggleSidebar={() => {}}
      onOpenSwitcher={() => {}}
      onToggleOverview={() => {}}
      onToggleDetail={() => {}}
      onToggleHelp={() => {}}
    />
  );
}

function renderRibbon(matchesCompact: boolean, railWidth: number) {
  return createRuntimeDom().then(async (runtime) => {
    stubWindow(runtime, matchesCompact);
    stubRailWidth(runtime, () => railWidth);
    await runtime.render(ribbon());
    return runtime;
  });
}

describe("Ribbon width sync", () => {
  test("publishes the measured rail width for pane offsets", async () => {
    const runtime = await renderRibbon(false, 82);
    try {
      expect(
        runtime.window.document.documentElement.style.getPropertyValue(
          "--gf-rail-width",
        ),
      ).toBe("82px");
    } finally {
      await runtime.cleanup();
    }
  });

  test("clears the measured width in compact layouts", async () => {
    const runtime = await renderRibbon(true, 390);
    try {
      expect(
        runtime.window.document.documentElement.style.getPropertyValue(
          "--gf-rail-width",
        ),
      ).toBe("");
    } finally {
      await runtime.cleanup();
    }
  });

  test("shrinks the published width when the rail narrows", async () => {
    const runtime = await createRuntimeDom();
    let railWidth = 120;
    let notifyResize: (() => void) | null = null;

    class MockResizeObserver {
      constructor(callback: ResizeObserverCallback) {
        notifyResize = () => callback([], this as unknown as ResizeObserver);
      }
      observe() {}
      unobserve() {}
      disconnect() {}
    }

    runtime.mockProperty(globalThis, "ResizeObserver", MockResizeObserver);
    stubWindow(runtime, false);
    stubRailWidth(runtime, () => railWidth);

    try {
      await runtime.render(ribbon());
      const root = runtime.window.document.documentElement;
      expect(root.style.getPropertyValue("--gf-rail-width")).toBe("120px");

      railWidth = 80;
      await act(async () => {
        notifyResize?.();
      });
      expect(root.style.getPropertyValue("--gf-rail-width")).toBe("80px");
    } finally {
      await runtime.cleanup();
    }
  });

  test("reserves every locale label so the rail width stays stable", async () => {
    const runtime = await renderRibbon(false, 82);
    try {
      const labels = Array.from(
        runtime.container.querySelectorAll(".gf-rail-label > span"),
      ).map((node) => node.textContent);
      expect(labels).toContain("Overview");
      expect(labels).toContain("Ringkasan");
      expect(labels).toContain("Courses");
      expect(labels).toContain("Matkul");
    } finally {
      await runtime.cleanup();
    }
  });

  test("keeps the rail minimum independent from the measured width", () => {
    const css = readFileSync(new URL("../src/index.css", import.meta.url), "utf8");
    const rail = css.match(/\.gf-rail \{([\s\S]*?)\n\}/)?.[1] ?? "";
    expect(rail).toContain("min-width: var(--gf-rail-min-width)");
    expect(rail).not.toContain("min-width: var(--gf-rail-width)");
  });
});
