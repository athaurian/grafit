import type { TFunction } from "i18next";
import type { BibliographyEntry, Status } from "../types";
import type { Theme } from "../theme/theme";

export type Translate = TFunction<"translation", undefined>;

const STATUS_KEYS = {
  Covered: "status.covered",
  Partial: "status.partial",
  Missing: "status.missing",
} as const;

const EXERCISE_KIND_KEYS = {
  textbook: "kind.exercise.textbook",
  practice_set: "kind.exercise.practice_set",
  past_exam: "kind.exercise.past_exam",
  quiz: "kind.exercise.quiz",
  lab: "kind.exercise.lab",
} as const;

const BIBLIOGRAPHY_KIND_KEYS = {
  book: "kind.bibliography.book",
  open_textbook: "kind.bibliography.open_textbook",
  course_notes: "kind.bibliography.course_notes",
  documentation: "kind.bibliography.documentation",
  video: "kind.bibliography.video",
  website: "kind.bibliography.website",
  tool: "kind.bibliography.tool",
} as const;

const MATERIAL_KIND_KEYS = {
  slide: "kind.material.slide",
  lab: "kind.material.lab",
  material: "kind.material.material",
  practice: "kind.material.practice",
} as const;

export function statusLabel(t: Translate, status: Status): string {
  return t(STATUS_KEYS[status]);
}

export function exerciseKindLabel(t: Translate, kind: string): string {
  const key = EXERCISE_KIND_KEYS[kind as keyof typeof EXERCISE_KIND_KEYS];
  return key ? t(key) : kind;
}

export function bibliographyKindLabel(t: Translate, kind: string): string {
  const key = BIBLIOGRAPHY_KIND_KEYS[kind as keyof typeof BIBLIOGRAPHY_KIND_KEYS];
  return key ? t(key) : kind;
}

export function materialKindLabel(t: Translate, kind: string): string {
  const key = MATERIAL_KIND_KEYS[kind as keyof typeof MATERIAL_KIND_KEYS];
  return key ? t(key) : kind;
}

export function auditStatusLabel(t: Translate, status: string): string {
  return status === "Not Audited" ? t("detail.notAudited") : status;
}

export function bibliographyCitation(
  t: Translate,
  entry: Pick<BibliographyEntry, "authors" | "edition" | "year" | "publisher">,
): string {
  const parts = [...entry.authors];
  if (entry.edition) parts.push(t("study.edition", { edition: entry.edition }));
  if (entry.year) parts.push(String(entry.year));
  if (entry.publisher && !parts.includes(entry.publisher)) {
    parts.push(entry.publisher);
  }
  return parts.join(", ");
}

export function deckSlidePointer(t: Translate, numbers: number[]): string {
  return t("study.deckSlide", {
    count: numbers.length,
    numbers: numbers.join(", "),
  });
}

export function formatDate(value: string, language: string): string {
  return new Intl.DateTimeFormat(language, {
    dateStyle: "long",
    timeZone: "UTC",
  }).format(new Date(`${value}T00:00:00Z`));
}

export function themeSwitchLabel(t: Translate, theme: Theme): string {
  return theme === "light" ? t("theme.switchToDark") : t("theme.switchToLight");
}

export function sourceFootnote(t: Translate, source: string): string {
  return t("detail.sourceFootnote", {
    source: source.trim().replace(/[.\s]+$/, ""),
  });
}

export function viewErrorMessage(t: Translate, message: string): string {
  if (/unknown course ids?|Unknown course/i.test(message)) {
    return t("errors.unknownCourse");
  }
  if (/unsupported status/i.test(message)) {
    return t("errors.unsupportedStatus");
  }
  return message;
}
