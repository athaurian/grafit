import { useEffect, useRef, useState } from "react";
import { useTranslation } from "react-i18next";
import type { MdDialog } from "@material/web/dialog/dialog.js";
import { courseDisplayName, courseName } from "../i18n/content";
import { statusLabel } from "../i18n/labels";
import { api } from "../lib/api";
import { getDialogCloseAnimation, getDialogOpenAnimation } from "../theme/dialogMotion";
import { Scrim, useDialogScrim } from "./Scrim";
import {
  buildExportRequest,
  combineCourseProgress,
  countStatusChanges,
  statusesForTopics,
  summarizeCourseProgress,
} from "../lib/progress";
import type { CourseMeta, Status } from "../types";
import { useDismissLayer } from "./DismissalProvider";
import { Icon } from "./Icon";
import { ProgressMeter, ProgressSummary } from "./ProgressSummary";
import { StatusIcon } from "./StatusIcon";

interface Props {
  courses: CourseMeta[];
  course: CourseMeta;
  statusesByCourse: Record<string, Record<string, Status>>;
  onOpenCourse: (id: string) => void;
  onImported: (statusesByCourse: Record<string, Record<string, Status>>) => void;
  onReset: () => void;
  onClose: () => void;
}

interface Notice {
  text: string;
  ok: boolean;
}

type Confirmation = "load" | "reset";

export function OverviewView({
  courses,
  course,
  statusesByCourse,
  onOpenCourse,
  onImported,
  onReset,
  onClose,
}: Props) {
  const { t } = useTranslation();
  const [notice, setNotice] = useState<Notice | null>(null);
  const [confirmation, setConfirmation] = useState<Confirmation | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);
  const dialogRef = useRef<HTMLElement>(null);
  const scrimOpen = useDialogScrim(confirmation !== null, dialogRef);

  useDismissLayer(true, onClose);
  const courseProgress = summarizeCourseProgress(courses, statusesByCourse);
  const overall = combineCourseProgress(courseProgress);
  const started = courseProgress.filter(
    ({ counts }) => counts.covered + counts.partial > 0,
  ).length;
  const confirmTitle =
    confirmation === "reset"
      ? t("overview.confirmResetTitle")
      : t("overview.confirmLoadTitle");
  const confirmBody =
    confirmation === "reset"
      ? t("overview.confirmResetBody")
      : t("overview.confirmLoadBody");

  useEffect(() => {
    const dialog = dialogRef.current as MdDialog | null;
    if (!dialog) return;
    dialog.getOpenAnimation = getDialogOpenAnimation;
    dialog.getCloseAnimation = getDialogCloseAnimation;
    const handleClosed = () => setConfirmation(null);
    dialog.addEventListener("closed", handleClosed);
    return () => dialog.removeEventListener("closed", handleClosed);
  }, []);

  useEffect(() => {
    if (!confirmation) return;
    const dialog = dialogRef.current as MdDialog | null;
    if (!dialog || dialog.open || dialog.hasAttribute("open")) return;
    void dialog.show?.();
  }, [confirmation]);

  function closeConfirmation() {
    const dialog = dialogRef.current as MdDialog | null;
    if (dialog?.open || dialog?.hasAttribute("open")) {
      void dialog.close?.();
    }
  }

  useDismissLayer(confirmation !== null, closeConfirmation);

  function confirmAction() {
    if (!confirmation) return;
    const action = confirmation;
    closeConfirmation();
    if (action === "load") {
      fileRef.current?.click();
      return;
    }
    onReset();
    setNotice({ text: t("overview.resetDone"), ok: true });
  }

  async function handleExport() {
    try {
      const progressDocument = await api.exportProgress(
        buildExportRequest(courses, statusesByCourse),
      );
      const blob = new Blob([JSON.stringify(progressDocument, null, 2)], {
        type: "application/json",
      });
      const url = URL.createObjectURL(blob);
      const anchor = document.createElement("a");
      anchor.href = url;
      anchor.download = "grafit-progress.json";
      anchor.click();
      URL.revokeObjectURL(url);
      setNotice({ text: t("overview.exported"), ok: true });
    } catch (error) {
      setNotice({ text: (error as Error).message, ok: false });
    }
  }

  async function handleFile(event: React.ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;
    try {
      const result = await api.importProgress(await file.text());
      const imported = Object.fromEntries(
        Object.entries(result.courses).map(([courseId, entry]) => {
          const courseMeta = courses.find((item) => item.id === courseId);
          return [
            courseId,
            courseMeta
              ? statusesForTopics(courseMeta.topic_ids, entry.statuses)
              : entry.statuses,
          ];
        }),
      );
      onImported(imported);
      const changed = countStatusChanges(statusesByCourse, result.courses);
      const courseCount = Object.keys(imported).length;
      setNotice({
        text:
          changed === 0
            ? t("overview.importSummaryNone", {
                courses: t("overview.courseCount", { count: courseCount }),
              })
            : t("overview.importSummaryChanged", {
                count: changed,
                courses: t("overview.courseCount", { count: courseCount }),
              }),
        ok: true,
      });
    } catch (error) {
      setNotice({ text: (error as Error).message, ok: false });
    }
  }

  return (
    <div className="gf-scroll" role="region" aria-label={t("overview.aria")}>
      <Scrim open={scrimOpen} scope="modal" />
      <article className="gf-page gf-progress-page">
        <section aria-labelledby="progress-overall-title">
          <div className="gf-progress-section-head">
            <h2 id="progress-overall-title">{t("overview.overall")}</h2>
            <span>
              {t("overview.topicsCovered", {
                count: overall.total,
                covered: overall.covered,
              })}
            </span>
          </div>
          <ProgressSummary counts={overall} />
        </section>

        <section
          className="gf-progress-courses"
          aria-labelledby="progress-courses-title"
        >
          <div className="gf-progress-section-head">
            <h2 id="progress-courses-title">{t("overview.courses")}</h2>
            <span>{t("overview.started", { started, total: courses.length })}</span>
          </div>
          {courseProgress.length > 0 ? (
            <div className="gf-course-progress-grid">
              {courseProgress.map(({ course: item, counts }) => (
                <button
                  key={item.id}
                  type="button"
                  className={`gf-course-progress-card${item.id === course.id ? " is-current" : ""}`}
                  aria-current={item.id === course.id ? "true" : undefined}
                  aria-label={t("overview.openCourseAria", {
                    action: t("overview.open"),
                    course: courseName(item),
                    current:
                      item.id === course.id ? `, ${t("overview.currentCourse")}` : "",
                    progress: t("overview.coveredPercent", {
                      percent: counts.percent,
                    }),
                  })}
                  onClick={() => onOpenCourse(item.id)}
                >
                  <Icon
                    name="menu-book"
                    size={20}
                    className="gf-course-progress-open"
                  />
                  <span className="gf-course-progress-identity">
                    <span className="gf-course-progress-name">
                      <strong>{courseDisplayName(item)}</strong>
                    </span>
                    <span className="gf-course-progress-term">{item.term}</span>
                  </span>
                  <span className="gf-course-progress-counts">
                    {(
                      [
                        ["Covered", counts.covered],
                        ["Partial", counts.partial],
                        ["Missing", counts.missing],
                      ] as const
                    ).map(([status, value]) => {
                      const label = statusLabel(t, status);
                      return (
                        <span
                          key={status}
                          className={`gf-course-progress-count is-${status.toLowerCase()}`}
                          aria-label={`${label}: ${value}`}
                          title={`${label}: ${value}`}
                        >
                          <StatusIcon status={status} size={14} />
                          <span className="gf-course-progress-count-value">
                            {value}
                          </span>
                          <span
                            className="gf-course-progress-count-label"
                            aria-hidden="true"
                          >
                            {label}
                          </span>
                        </span>
                      );
                    })}
                  </span>
                  <span className="gf-course-progress-percent">
                    {counts.percent}
                    <span>%</span>
                  </span>
                  <ProgressMeter counts={counts} />
                </button>
              ))}
            </div>
          ) : (
            <p className="gf-progress-empty">{t("overview.empty")}</p>
          )}
        </section>

        <section className="gf-progress-manage" aria-labelledby="progress-manage-title">
          <div className="gf-progress-manage-summary">
            <h2 id="progress-manage-title" className="gf-progress-manage-label">
              {t("overview.manageData")}
            </h2>
          </div>
          <div className="gf-progress-data">
            <p className="gf-progress-data-scope">{t("overview.dataScope")}</p>
            <div className="gf-progress-actions">
              <md-outlined-button onClick={handleExport}>
                <span slot="icon">
                  <Icon name="download" size={16} />
                </span>
                {t("overview.exportJson")}
              </md-outlined-button>
              <md-outlined-button onClick={() => setConfirmation("load")}>
                <span slot="icon">
                  <Icon name="upload" size={16} />
                </span>
                {t("overview.loadJson")}
              </md-outlined-button>
              <md-outlined-button
                className="gf-danger-btn"
                onClick={() => setConfirmation("reset")}
              >
                <span slot="icon">
                  <Icon name="restart-alt" size={16} />
                </span>
                {t("overview.resetAll")}
              </md-outlined-button>
              <input
                ref={fileRef}
                className="gf-file"
                type="file"
                accept="application/json,.json"
                onChange={handleFile}
              />
            </div>
            {notice && (
              <p
                className={`gf-msg${notice.ok ? "" : " is-error"}`}
                role={notice.ok ? "status" : "alert"}
              >
                {notice.text}
              </p>
            )}
          </div>
        </section>

        <p className="gf-progress-storage">{t("overview.storage")}</p>
      </article>

      <md-dialog
        ref={dialogRef}
        id="progress-confirm-dialog"
        class="gf-confirm-dialog"
        aria-labelledby="progress-confirm-title"
        aria-describedby="progress-confirm-body"
      >
        <h2 slot="headline" id="progress-confirm-title" className="gf-dialog-head">
          {confirmTitle}
        </h2>
        <div
          slot="content"
          id="progress-confirm-body"
          className="gf-dialog-body gf-confirm-body"
        >
          {confirmBody}
        </div>
        <div slot="actions" className="gf-confirm-actions">
          <md-text-button class="gf-dialog-cancel" onClick={closeConfirmation}>
            {t("overview.confirmCancel")}
          </md-text-button>
          <md-text-button
            class={`gf-dialog-confirm${confirmation === "reset" ? " gf-danger-text-btn" : ""}`}
            onClick={confirmAction}
          >
            {confirmation === "reset"
              ? t("overview.confirmAction")
              : t("overview.loadJson")}
          </md-text-button>
        </div>
      </md-dialog>
    </div>
  );
}
