import { useTranslation } from "react-i18next";
import type { ViewMode } from "../types";

export function CourseViewLoading({ mode }: { mode: ViewMode }) {
  const { t } = useTranslation();
  const loading = t("app.loading");

  if (mode === "study") {
    return (
      <div className="gf-scroll" role="status" aria-label={loading} aria-busy="true">
        <span className="gf-sr-only">{loading}</span>
        <div className="gf-page gf-reading-page gf-study-loading" aria-hidden="true">
          <span className="gf-loading-bar gf-loading-title" />
          <span className="gf-loading-bar gf-loading-meta" />
          <span className="gf-loading-bar" />
          <span className="gf-loading-bar" />
          <span className="gf-loading-bar is-short" />
        </div>
      </div>
    );
  }

  if (mode === "graph") {
    return (
      <div className="gf-scroll" role="status" aria-label={loading} aria-busy="true">
        <span className="gf-sr-only">{loading}</span>
        <div className="gf-dag-viewport gf-dag-loading" aria-hidden="true">
          <span className="gf-loading-bar gf-loading-graph" />
        </div>
      </div>
    );
  }

  return (
    <div
      className="gf-view-loading"
      role="status"
      aria-label={loading}
      aria-busy="true"
    >
      <span className="gf-loading-bar" aria-hidden="true" />
      <span className="gf-loading-bar is-short" aria-hidden="true" />
      <span>{loading}</span>
    </div>
  );
}
