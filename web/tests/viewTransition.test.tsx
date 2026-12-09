import { describe, expect, test } from "bun:test";
import { useTranslation } from "react-i18next";
import { setLocale } from "../src/i18n";
import { withViewTransition } from "../src/lib/viewTransition";
import { createRuntimeDom } from "./runtimeDom";

type Runtime = Awaited<ReturnType<typeof createRuntimeDom>>;

function stubReducedMotion(runtime: Runtime, matches: boolean) {
  runtime.mockProperty(runtime.window, "matchMedia", (query: string) => ({
    matches,
    media: query,
    onchange: null,
    addEventListener: () => {},
    removeEventListener: () => {},
    addListener: () => {},
    removeListener: () => {},
    dispatchEvent: () => false,
  }));
}

function Label() {
  const { t } = useTranslation();
  return <span>{t("feedback.general")}</span>;
}

describe("withViewTransition", () => {
  test("flushes the update before the new snapshot is captured", async () => {
    const runtime = await createRuntimeDom();
    try {
      stubReducedMotion(runtime, false);
      let transitioned = false;
      runtime.mockProperty(
        runtime.window.document,
        "startViewTransition",
        (callback: () => void) => {
          transitioned = true;
          callback();
        },
      );
      await runtime.render(<Label />);
      await setLocale("en", { persist: false, updateUrl: false });
      expect(runtime.container.textContent).toBe("Send feedback");

      withViewTransition(() => {
        void setLocale("id", { persist: false, updateUrl: false });
      });

      expect(transitioned).toBe(true);
      expect(runtime.container.textContent).toBe("Kirim masukan");
    } finally {
      await setLocale("en", { persist: false, updateUrl: false });
      await runtime.cleanup();
    }
  });

  test("applies the update directly without view transition support", async () => {
    const runtime = await createRuntimeDom();
    try {
      stubReducedMotion(runtime, false);
      let updated = false;

      withViewTransition(() => {
        updated = true;
      });

      expect(updated).toBe(true);
    } finally {
      await runtime.cleanup();
    }
  });

  test("skips the transition when motion is reduced", async () => {
    const runtime = await createRuntimeDom();
    try {
      stubReducedMotion(runtime, true);
      let transitioned = false;
      runtime.mockProperty(runtime.window.document, "startViewTransition", () => {
        transitioned = true;
      });
      let updated = false;

      withViewTransition(() => {
        updated = true;
      });

      expect(updated).toBe(true);
      expect(transitioned).toBe(false);
    } finally {
      await runtime.cleanup();
    }
  });
});
