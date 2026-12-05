import type { IconName } from "./icons";
import type { CourseMeta } from "./types";

export type CourseCategory =
  | "general-education"
  | "mathematics"
  | "theory"
  | "programming"
  | "software-engineering"
  | "computer-systems"
  | "networks"
  | "security"
  | "databases"
  | "data-ai"
  | "hci-education"
  | "research-professional"
  | "business-management"
  | "business-communication"
  | "capstone"
  | "special-topics"
  | "other";

export const CATEGORY_ICONS: Record<CourseCategory, IconName> = {
  "general-education": "school",
  mathematics: "calculate",
  theory: "account-tree",
  programming: "code",
  "software-engineering": "handyman",
  "computer-systems": "memory",
  networks: "route",
  security: "verified-user",
  databases: "table-view",
  "data-ai": "monitoring",
  "hci-education": "smart-display",
  "research-professional": "science",
  "business-management": "business-center",
  "business-communication": "edit-note",
  capstone: "assignment",
  "special-topics": "menu-book",
  other: "menu-book",
};

const COURSE_CATEGORIES: Readonly<Record<string, CourseCategory>> = {
  CSGE601012: "mathematics",
  CSGE601020: "programming",
  CSGE601010: "theory",
  CSIM603291: "business-communication",
  CSIM601190: "business-management",
  CSCM601150: "computer-systems",
};

export function courseCategory(courseCode: string): CourseCategory {
  return COURSE_CATEGORIES[courseCode] ?? "other";
}

export function courseIcon(course: Pick<CourseMeta, "code">): IconName {
  return CATEGORY_ICONS[courseCategory(course.code)];
}
