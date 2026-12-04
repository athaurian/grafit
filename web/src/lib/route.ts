import type { ViewMode } from "../types";

export type Route =
  | { name: "overview" }
  | { name: "help" }
  | { name: "about" }
  | {
      name: "course";
      courseId: string;
      view: ViewMode;
      topicId: string | null;
    };

const VIEWS: readonly ViewMode[] = ["matrix", "graph", "study"];

function decode(value: string): string | null {
  try {
    return decodeURIComponent(value);
  } catch {
    return null;
  }
}

export function parseRoute(hash: string): Route | null {
  if (!hash.startsWith("#/")) return null;

  const path = hash.slice(1).split("?")[0] ?? "";
  const segments = path.split("/").filter(Boolean);

  if (segments.length === 1) {
    if (segments[0] === "overview") return { name: "overview" };
    if (segments[0] === "help") return { name: "help" };
    if (segments[0] === "about") return { name: "about" };
    return null;
  }

  if (segments[0] !== "courses" || segments.length < 3 || segments.length > 4) {
    return null;
  }

  const courseId = decode(segments[1] ?? "");
  const view = segments[2] as ViewMode;
  if (!courseId || !VIEWS.includes(view)) return null;

  if (segments.length === 4) {
    const topicId = decode(segments[3] ?? "");
    if (!topicId) return null;
    return { name: "course", courseId, view, topicId };
  }

  return { name: "course", courseId, view, topicId: null };
}

export function serializeRoute(route: Route): string {
  switch (route.name) {
    case "overview":
      return "#/overview";
    case "help":
      return "#/help";
    case "about":
      return "#/about";
    case "course": {
      const base = `#/courses/${encodeURIComponent(route.courseId)}/${route.view}`;
      return route.topicId ? `${base}/${encodeURIComponent(route.topicId)}` : base;
    }
  }
}
