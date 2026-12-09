import type { CourseMeta } from "../types";
import i18n from "./index";

export function prefersIndonesian(): boolean {
  const language = i18n.resolvedLanguage ?? i18n.language ?? "en";
  return language.toLowerCase().startsWith("id");
}

export function courseName(course: Pick<CourseMeta, "name" | "name_id">): string {
  return prefersIndonesian() && course.name_id ? course.name_id : course.name;
}

export function topicName(topic: {
  title: string;
  display_title: string;
  display_title_id?: string | null;
}): string {
  if (prefersIndonesian() && topic.display_title_id) return topic.display_title_id;
  return topic.display_title || topic.title;
}
