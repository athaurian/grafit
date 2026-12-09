import { useEffect, useId, useRef, useState } from "react";
import { useTranslation } from "react-i18next";
import {
  auditStatusLabel,
  formatDate,
  sourceFootnote,
  statusLabel,
} from "../i18n/labels";
import { type Course, type Status, type Topic, type ViewData } from "../types";
import { displayTitle } from "../graph/topicLabels";
import { Collapse } from "./Collapse";
import { useDismissLayer } from "./DismissalProvider";
import { Icon } from "./Icon";
import { StatusIcon } from "./StatusIcon";
import { StatusMenu } from "./StatusMenu";

interface Props {
  course: Course;
  topic: Topic;
  view: ViewData;
  statuses: Record<string, Status>;
  onSelectTopic: (id: string) => void;
  onStatusChange: (id: string, status: Status) => void;
  onClose: () => void;
  onOpenStudy: () => void;
}

function Section({
  title,
  count,
  defaultOpen = false,
  children,
}: {
  title: string;
  count?: number;
  defaultOpen?: boolean;
  children: React.ReactNode;
}) {
  const [open, setOpen] = useState(defaultOpen);
  const id = useId();
  return (
    <section className="gf-section">
      <button
        type="button"
        className={`gf-section-head${open ? " is-open" : ""}`}
        onClick={() => setOpen((value) => !value)}
        aria-expanded={open}
        aria-controls={id}
      >
        <Icon name="chevron-right" size={16} />
        <span>{title}</span>
        {count !== undefined && <span className="gf-section-count">{count}</span>}
      </button>
      <Collapse open={open} id={id} className="gf-section-body">
        {children}
      </Collapse>
    </section>
  );
}

function Line({
  icon,
  label,
  value,
  stacked = false,
}: {
  icon: React.ReactNode;
  label: string;
  value: string;
  stacked?: boolean;
}) {
  return (
    <div className={`gf-line${stacked ? " is-stacked" : ""}`}>
      {icon}
      <span className="gf-line-label">{label}</span>
      <span className="gf-line-value">{value}</span>
    </div>
  );
}

export function TransparencyDetails({
  course,
  topic,
}: Pick<Props, "course" | "topic">) {
  const { t, i18n } = useTranslation();
  const reference = topic.reference;
  return (
    <div className="gf-transparency">
      <Line
        icon={<Icon name="description" size={16} />}
        label={t("detail.scope")}
        value={course.source_scope_label}
        stacked
      />
      <Line
        icon={<Icon name="verified-user" size={16} />}
        label={t("detail.auditStatus")}
        value={auditStatusLabel(t, course.audit_status)}
      />
      <Line
        icon={<Icon name="calendar-month" size={16} />}
        label={t("detail.reviewed")}
        value={formatDate(course.reviewed_on, i18n.language)}
      />
      <Line
        icon={<Icon name="publish" size={16} />}
        label={t("detail.publicationReady")}
        value={reference.publication_ready ? t("common.yes") : t("common.no")}
      />
      <p className="gf-footnote">{sourceFootnote(t, reference.provenance)}</p>
    </div>
  );
}

export function DetailPanel({
  course,
  topic,
  view,
  statuses,
  onSelectTopic,
  onStatusChange,
  onClose,
  onOpenStudy,
}: Props) {
  const { t } = useTranslation();
  const statusMenuRef = useRef<HTMLElement>(null);
  const statusMenuAnchor = useRef<HTMLElement | null>(null);
  const restoreStatusMenuFocus = useRef(false);
  const [statusMenuOpen, setStatusMenuOpen] = useState(false);
  const topicTitles = new Map(
    course.topics.map((item) => [item.id, displayTitle(item)]),
  );

  useEffect(() => {
    const menu = statusMenuRef.current;
    if (!menu) return;
    const handleOpened = () => setStatusMenuOpen(true);
    const handleClosed = () => {
      setStatusMenuOpen(false);
      if (!restoreStatusMenuFocus.current) return;
      restoreStatusMenuFocus.current = false;
      const anchor = statusMenuAnchor.current;
      if (anchor?.isConnected) anchor.focus();
    };
    menu.addEventListener("opened", handleOpened);
    menu.addEventListener("closed", handleClosed);
    return () => {
      menu.removeEventListener("opened", handleOpened);
      menu.removeEventListener("closed", handleClosed);
    };
  }, []);

  useDismissLayer(statusMenuOpen, closeStatusMenu);

  const prerequisites = view.prerequisites[topic.id] ?? [];
  const dependents = view.dependents[topic.id] ?? [];
  const status = statuses[topic.id] ?? "Missing";
  const statusText = statusLabel(t, status);

  function closeStatusMenu() {
    restoreStatusMenuFocus.current = true;
    (statusMenuRef.current as { close?: () => void } | null)?.close?.();
  }

  function openStatusMenu(event: React.MouseEvent<HTMLButtonElement>) {
    const menu = statusMenuRef.current as HTMLElement & {
      anchorElement?: HTMLElement;
      open?: boolean;
      show?: () => void;
      close?: () => void;
    };
    if (!menu) return;
    if (menu.open || menu.hasAttribute("open")) {
      closeStatusMenu();
      return;
    }
    statusMenuAnchor.current = event.currentTarget;
    menu.anchorElement = event.currentTarget;
    menu.show?.();
    setStatusMenuOpen(true);
  }

  function chooseStatus(next: Status) {
    onStatusChange(topic.id, next);
    closeStatusMenu();
  }

  return (
    <aside id="detail-panel" className="gf-detail" aria-label={t("detail.aria")}>
      <div className="gf-detail-top">
        <div className="gf-detail-title">
          <span>{displayTitle(topic)}</span>
        </div>
        <md-icon-button
          className="gf-panel-close"
          title={t("detail.close")}
          aria-label={t("detail.close")}
          onClick={onClose}
        >
          <Icon name="close" size={18} />
        </md-icon-button>
      </div>
      <p className="gf-detail-sub">{t("detail.week", { week: topic.week })}</p>

      <div className="gf-detail-status">
        <span className="gf-detail-status-label">{t("common.status")}</span>
        <button
          type="button"
          className={`gf-status-trigger is-${status.toLowerCase()}`}
          onClick={openStatusMenu}
          aria-haspopup="menu"
          aria-label={`${t("common.status")}: ${statusText}`}
        >
          <StatusIcon status={status} />
          <span>{statusText}</span>
          <Icon name="keyboard-arrow-down" size={14} className="gf-status-caret" />
        </button>
      </div>

      <md-outlined-button className="gf-detail-study" onClick={onOpenStudy}>
        <Icon slot="icon" name="menu-book" size={18} />
        {t("detail.openStudy")}
      </md-outlined-button>

      <Section
        title={t("detail.prerequisites")}
        count={prerequisites.length}
        defaultOpen
      >
        {prerequisites.length === 0 ? (
          <p className="gf-footnote">{t("detail.noPrerequisites")}</p>
        ) : (
          prerequisites.map((id, index) => (
            <button
              key={`${id}:${index}`}
              type="button"
              className="gf-line gf-link-line"
              onClick={() => onSelectTopic(id)}
            >
              <Icon name="arrow-back" size={16} />
              <span className="gf-link-row">
                {topicTitles.get(id) ?? view.labels[id] ?? id}
              </span>
            </button>
          ))
        )}
      </Section>

      <Section title={t("detail.unlocks")} count={dependents.length}>
        {dependents.length === 0 ? (
          <p className="gf-footnote">{t("detail.noDependents")}</p>
        ) : (
          dependents.map((id, index) => (
            <button
              key={`${id}:${index}`}
              type="button"
              className="gf-line gf-link-line"
              onClick={() => onSelectTopic(id)}
            >
              <Icon name="arrow-forward" size={16} />
              <span className="gf-link-row">
                {topicTitles.get(id) ?? view.labels[id] ?? id}
              </span>
            </button>
          ))
        )}
      </Section>

      <Section title={t("detail.transparency")}>
        <TransparencyDetails course={course} topic={topic} />
      </Section>

      <StatusMenu ref={statusMenuRef} current={status} onSelect={chooseStatus} />
    </aside>
  );
}
