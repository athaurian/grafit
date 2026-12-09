import { useTranslation } from "react-i18next";
import { CLOSE_KEY, SEARCH_KEY } from "../lib/shortcuts";
import type { ViewMode } from "../types";
import { Icon } from "./Icon";

interface Props {
  viewMode: ViewMode;
  overviewOpen: boolean;
  helpOpen: boolean;
  aboutOpen: boolean;
  chainOnly: boolean;
  pending: boolean;
  storageError: boolean;
  error: string | null;
  onRetry: () => void;
}

export function StatusBar({
  viewMode,
  overviewOpen,
  helpOpen,
  aboutOpen,
  chainOnly,
  pending,
  storageError,
  error,
  onRetry,
}: Props) {
  const { t } = useTranslation();
  const location = aboutOpen
    ? t("statusBar.about")
    : helpOpen
      ? t("statusBar.help")
      : overviewOpen
        ? t("statusBar.overview")
        : viewMode === "study"
          ? t("statusBar.study")
          : chainOnly
            ? t("statusBar.chain")
            : viewMode === "graph"
              ? t("statusBar.graph")
              : t("statusBar.matrix");

  return (
    <footer className="gf-statusbar">
      <div className="gf-statusbar-side">
        <span
          className={`gf-stat${storageError ? " gf-statusbar-error" : ""}`}
          role={pending || storageError ? "status" : undefined}
        >
          <Icon
            name={storageError ? "warning" : pending ? "pending" : "check-circle"}
            size={12}
          />
          {storageError
            ? t("statusBar.notSaved")
            : pending
              ? t("statusBar.updating")
              : t("statusBar.local")}
        </span>
        <span className="gf-statusbar-divider" aria-hidden="true" />
        <span className="gf-stat">
          {chainOnly &&
          viewMode !== "study" &&
          !overviewOpen &&
          !helpOpen &&
          !aboutOpen ? (
            <Icon name="center-focus-strong" size={12} />
          ) : null}
          {location}
        </span>
      </div>
      <div className="gf-statusbar-side">
        {error ? (
          <span className="gf-stat gf-statusbar-error" role="alert">
            <span className="gf-statusbar-message" title={error}>
              {error}
            </span>
            <button type="button" onClick={onRetry}>
              {t("common.retry")}
            </button>
          </span>
        ) : (
          <span className="gf-stat gf-statusbar-shortcuts">
            <span className="gf-statusbar-shortcut">
              <span className="gf-kbd">{SEARCH_KEY}</span>
              {t("statusBar.hintSearch")}
            </span>
            <span className="gf-statusbar-shortcut">
              <span className="gf-kbd">{CLOSE_KEY}</span>
              {t("statusBar.hintClose")}
            </span>
          </span>
        )}
      </div>
    </footer>
  );
}
