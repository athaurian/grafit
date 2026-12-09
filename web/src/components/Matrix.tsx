import { useEffect, useMemo, useRef } from "react";
import { useTranslation } from "react-i18next";
import { statusLabel } from "../i18n/labels";
import type { Course, Status, Topic, ViewData } from "../types";
import { displayTitle, formatSubCpmks } from "../graph/topicLabels";
import { Icon } from "./Icon";
import { StatusIcon } from "./StatusIcon";
import { SummaryAlerts } from "./SummaryAlerts";

interface Props {
  course: Course;
  view: ViewData;
  statuses: Record<string, Status>;
  selectedTopic: string;
  chainOnly: boolean;
  onSelectTopic: (id: string) => void;
  onInspect: (id: string) => void;
  hidden?: boolean;
}

type RowItem =
  { kind: "topic"; topic: Topic } | { kind: "break"; from: number; to: number };

function weekRange(from: number, to: number): string {
  return from === to ? String(from) : `${from}-${to}`;
}

export function Matrix({
  course,
  view,
  statuses,
  selectedTopic,
  chainOnly,
  onSelectTopic,
  onInspect,
  hidden = false,
}: Props) {
  const { t } = useTranslation();
  const scrollRef = useRef<HTMLDivElement>(null);
  const selectedRowRef = useRef<HTMLTableRowElement>(null);
  const previousSelectedTopic = useRef(selectedTopic);

  const chain = useMemo(() => new Set(Object.keys(view.chain)), [view.chain]);
  const rows = course.topics;

  const termBreak = useMemo(() => {
    const weeks = [...new Set(course.topics.map((topic) => topic.week))].sort(
      (a, b) => a - b,
    );
    for (let index = 1; index < weeks.length; index += 1) {
      if (weeks[index] - weeks[index - 1] > 1) {
        return {
          after: weeks[index - 1],
          from: weeks[index - 1] + 1,
          to: weeks[index] - 1,
        };
      }
    }
    return null;
  }, [course.topics]);

  const items = useMemo(() => {
    const sorted = [...rows].sort((a, b) => a.week - b.week);
    const result: RowItem[] = [];
    const showBreak =
      termBreak !== null &&
      sorted.some((topic) => topic.week <= termBreak.after) &&
      sorted.some((topic) => topic.week > termBreak.after);
    let inserted = false;
    for (const topic of sorted) {
      if (showBreak && !inserted && topic.week > termBreak.after) {
        result.push({ kind: "break", from: termBreak.from, to: termBreak.to });
        inserted = true;
      }
      result.push({ kind: "topic", topic });
    }
    return result;
  }, [rows, termBreak]);

  useEffect(() => {
    const previous = previousSelectedTopic.current;
    previousSelectedTopic.current = selectedTopic;
    if (previous === selectedTopic || hidden) return;

    const container = scrollRef.current;
    const row = selectedRowRef.current;
    if (!container || !row) return;

    const containerRect = container.getBoundingClientRect();
    const rowRect = row.getBoundingClientRect();
    const headerHeight =
      container.querySelector("thead")?.getBoundingClientRect().height ?? 0;
    const visibleTop = containerRect.top + headerHeight;

    if (rowRect.top < visibleTop) {
      container.scrollTop -= visibleTop - rowRect.top;
    } else if (rowRect.bottom > containerRect.bottom) {
      container.scrollTop += rowRect.bottom - containerRect.bottom;
    }
  }, [selectedTopic, hidden]);

  const title = t("matrix.title");
  const statusHeading = t("common.status");

  return (
    <div ref={scrollRef} className="gf-scroll" hidden={hidden}>
      <section className="gf-matrix-card" aria-labelledby="matrix-title">
        <div className="gf-matrix-head">
          <h2 id="matrix-title">{title}</h2>
          <p className="gf-matrix-subtitle">{t("matrix.subtitle")}</p>
        </div>
        <SummaryAlerts view={view} onInspect={onInspect} />
        <table className="gf-table" role="table" aria-label={title}>
          <colgroup>
            <col className="gf-col-week" />
            <col />
            <col className="gf-col-status" />
          </colgroup>
          <thead>
            <tr>
              <th scope="col">{t("matrix.week")}</th>
              <th scope="col">{t("matrix.topic")}</th>
              <th scope="col">{statusHeading}</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => {
              if (item.kind === "break") {
                return (
                  <tr className="gf-break-row" key={`break-${item.from}`}>
                    <td colSpan={3}>
                      <span className="gf-break-label">
                        <span className="gf-break-week">
                          {weekRange(item.from, item.to)}
                        </span>
                        <Icon name="event-busy" size={14} />
                        {t("matrix.break")}
                      </span>
                    </td>
                  </tr>
                );
              }
              const { topic } = item;
              const status = statuses[topic.id] ?? "Missing";
              const selected = topic.id === selectedTopic;
              const dimmed =
                chainOnly && !chain.has(topic.id) && topic.id !== selectedTopic;
              const statusText = statusLabel(t, status);
              const statusAria = t("matrix.statusAria", {
                label: statusHeading,
                status: statusText,
              });
              return (
                <tr
                  key={topic.id}
                  ref={selected ? selectedRowRef : undefined}
                  className={`${selected ? "is-selected" : ""}${dimmed ? " is-dimmed" : ""}`.trim()}
                  onClick={() => onSelectTopic(topic.id)}
                  onKeyDown={(event) => {
                    if (event.target !== event.currentTarget) return;
                    if (event.key === "Enter" || event.key === " ") {
                      event.preventDefault();
                      onSelectTopic(topic.id);
                    }
                  }}
                  tabIndex={0}
                  aria-selected={selected}
                >
                  <td>
                    <span className="gf-week">{topic.week}</span>
                  </td>
                  <td>
                    <span className="gf-topic">
                      {displayTitle(topic)}
                      <span className="gf-sub">{formatSubCpmks(topic.sub_cpmks)}</span>
                    </span>
                  </td>
                  <td>
                    <span
                      className={`gf-matrix-status is-${status.toLowerCase()}`}
                      role="img"
                      aria-label={statusAria}
                      title={statusAria}
                    >
                      <StatusIcon status={status} size={16} />
                    </span>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </section>
    </div>
  );
}
