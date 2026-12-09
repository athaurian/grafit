import type { CourseMeta } from "../types";
import i18n from "./index";

export function prefersIndonesian(): boolean {
  const language = i18n.resolvedLanguage ?? i18n.language ?? "en";
  return language.toLowerCase().startsWith("id");
}

export function courseName(course: Pick<CourseMeta, "name" | "name_id">): string {
  return prefersIndonesian() && course.name_id ? course.name_id : course.name;
}

export function courseDisplayName(
  course: Pick<CourseMeta, "name" | "name_id">,
): string {
  // Bind a trailing number to the previous word so a narrow column never orphans it.
  return courseName(course).replace(/ (\d+)$/, "\u00A0$1");
}

export function topicName(topic: {
  title: string;
  display_title: string;
  display_title_id?: string | null;
}): string {
  if (prefersIndonesian() && topic.display_title_id) return topic.display_title_id;
  return topic.display_title || topic.title;
}
