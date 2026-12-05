import type { Topic } from "../types";

export function displayTitle(topic: Pick<Topic, "title" | "display_title">): string {
  return topic.display_title || topic.title;
}

export function formatSubCpmks(labels: string[]): string {
  const prefix = "Sub-CPMK ";
  if (!labels.every((label) => label.startsWith(prefix))) {
    return labels.join(", ");
  }
  const numbers = labels.map((label) => label.slice(prefix.length));
  if (numbers.length === 1) return labels[0];
  if (numbers.length === 2) {
    return `${prefix}${numbers[0]} and ${numbers[1]}`;
  }
  return `${prefix}${numbers.slice(0, -1).join(", ")}, and ${numbers.at(-1)}`;
}
