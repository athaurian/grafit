import { describe, expect, test } from "bun:test";
import { act } from "react";
import { useDelayedFlag } from "../src/hooks/useDelayedFlag";
import { createRuntimeDom } from "./runtimeDom";

function Probe({ active, delayMs }: { active: boolean; delayMs: number }) {
  return <span>{useDelayedFlag(active, delayMs) ? "visible" : "hidden"}</span>;
}

async function sleep(ms: number): Promise<void> {
  await act(async () => {
    await new Promise((resolve) => setTimeout(resolve, ms));
  });
}

describe("useDelayedFlag", () => {
  test("stays hidden when the pending state ends before the delay", async () => {
    const runtime = await createRuntimeDom();

    try {
      await runtime.render(<Probe active delayMs={40} />);
      expect(runtime.container.textContent).toBe("hidden");

      await sleep(10);
      await runtime.render(<Probe active={false} delayMs={40} />);
      expect(runtime.container.textContent).toBe("hidden");

      await sleep(60);
      expect(runtime.container.textContent).toBe("hidden");
    } finally {
      await runtime.cleanup();
    }
  });

  test("becomes visible after the delay and hides immediately after", async () => {
    const runtime = await createRuntimeDom();

    try {
      await runtime.render(<Probe active delayMs={20} />);
      expect(runtime.container.textContent).toBe("hidden");

      await sleep(40);
      expect(runtime.container.textContent).toBe("visible");

      await runtime.render(<Probe active={false} delayMs={20} />);
      expect(runtime.container.textContent).toBe("hidden");
    } finally {
      await runtime.cleanup();
    }
  });
});
