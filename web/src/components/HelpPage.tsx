import type { ReactNode } from "react";
import { useTranslation } from "react-i18next";
import type { IconName } from "../icons";
import { currentLocale, setLocale } from "../i18n";
import { withViewTransition } from "../lib/viewTransition";
import { statusLabel, themeSwitchLabel } from "../i18n/labels";
import {
  CLOSE_KEY,
  MOVE_DOWN_KEY,
  MOVE_UP_KEY,
  OPEN_KEY,
  SEARCH_ALT_KEY,
  SEARCH_KEY,
  SWITCH_VIEW_KEY,
} from "../lib/shortcuts";
import type { Theme } from "../theme/theme";
import { FeedbackLink } from "./FeedbackLink";
import type { Status } from "../types";
import { useDismissLayer } from "./DismissalProvider";
import { Icon } from "./Icon";
import { StatusIcon } from "./StatusIcon";

interface Props {
  theme: Theme;
  onToggleTheme: (theme: Theme) => void;
  onOpenAbout: () => void;
  onClose: () => void;
}

const STATUS_ROWS = [
  { status: "Covered", text: "help.statusCovered" },
  { status: "Partial", text: "help.statusPartial" },
  { status: "Missing", text: "help.statusMissing" },
] as const satisfies ReadonlyArray<{ status: Status; text: string }>;

const KEYBOARD_ROWS = [
  { keys: [SEARCH_KEY, SEARCH_ALT_KEY], text: "help.openSearch" },
  { keys: [SWITCH_VIEW_KEY], text: "help.switchView" },
  { keys: [MOVE_UP_KEY, MOVE_DOWN_KEY], text: "help.moveResults" },
  { keys: [OPEN_KEY], text: "help.openTopic" },
  { keys: [CLOSE_KEY], text: "help.close" },
] as const;

interface SymbolRowData {
  icon: IconName;
  label: string;
  text: string;
}

const VIEW_ROWS = [
  { icon: "table-view", label: "app.matrix", text: "help.matrixInteractions" },
  { icon: "account-tree", label: "app.graph", text: "help.graphInteractions" },
  { icon: "menu-book", label: "app.study", text: "help.studyInteractions" },
] as const satisfies ReadonlyArray<SymbolRowData>;

const PANEL_ROWS = [
  { icon: "dashboard", label: "app.overview", text: "help.overviewInteractions" },
  { icon: "right-panel-open", label: "ribbon.details", text: "help.openInStudy" },
  {
    icon: "center-focus-strong",
    label: "help.earlierTopics",
    text: "help.highlightChain",
  },
] as const satisfies ReadonlyArray<SymbolRowData>;

const INTERACTION_ROWS = [
  { icon: "ads-click", label: "help.selectTopic", text: "help.showReferences" },
  { icon: "touch-app", label: "help.touch", text: "help.touchInteractions" },
] as const satisfies ReadonlyArray<SymbolRowData>;

function HelpKeyRow({ keys, text }: { keys: readonly string[]; text: string }) {
  return (
    <div className="gf-help-row">
      <div className="gf-help-keys">
        {keys.map((key) => (
          <span key={key} className="gf-kbd">
            {key}
          </span>
        ))}
      </div>
      <span>{text}</span>
    </div>
  );
}

function HelpSymbolRow({ icon, label, text }: SymbolRowData) {
  return (
    <div className="gf-help-row">
      <span className="gf-help-symbol" data-icon={icon}>
        <Icon name={icon} size={18} />
        <span>{label}</span>
      </span>
      <span>{text}</span>
    </div>
  );
}

function HelpGroup({ title, children }: { title: string; children: ReactNode }) {
  return (
    <div className="gf-help-group">
      <h3>{title}</h3>
      {children}
    </div>
  );
}

export function HelpPage({ theme, onToggleTheme, onOpenAbout, onClose }: Props) {
  const { t } = useTranslation();
  const locale = currentLocale();
  useDismissLayer(true, onClose);

  return (
    <div className="gf-scroll" role="region" aria-label={t("help.aria")}>
      <article className="gf-page gf-help-page">
        <div className="gf-help-lead">
          <div className="gf-help-top">
            <div className="gf-help-preferences">
              <label className="gf-help-theme-row">
                <span
                  className="gf-help-theme-icon"
                  data-icon={theme === "light" ? "light-mode" : "dark-mode"}
                >
                  <Icon
                    name={theme === "light" ? "light-mode" : "dark-mode"}
                    size={20}
                  />
                </span>
                <md-switch
                  className="gf-help-theme-switch"
                  aria-label={themeSwitchLabel(t, theme)}
                  selected={theme === "light"}
                  onChange={() => onToggleTheme(theme === "light" ? "dark" : "light")}
                />
                <span className="gf-sr-only">{t("help.themeDescription")}</span>
              </label>
              <label className="gf-help-theme-row">
                <span
                  className="gf-help-theme-icon"
                  data-icon={locale === "id" ? "flag-id" : "flag-gb"}
                >
                  <Icon name={locale === "id" ? "flag-id" : "flag-gb"} size={20} />
                </span>
                <md-switch
                  className="gf-help-theme-switch"
                  aria-label={
                    locale === "id"
                      ? t("help.switchToEnglish")
                      : t("help.switchToIndonesian")
                  }
                  selected={locale === "id"}
                  onChange={() =>
                    withViewTransition(() => {
                      void setLocale(locale === "id" ? "en" : "id");
                    })
                  }
                />
                <span className="gf-sr-only">{t("help.languageDescription")}</span>
              </label>
            </div>
            <div className="gf-help-links">
              <button
                type="button"
                className="gf-text-link gf-help-about"
                onClick={onOpenAbout}
              >
                {t("help.about")}
                <Icon name="arrow-outward" size={16} />
              </button>
              <FeedbackLink />
            </div>
          </div>
          <p className="gf-help-intro">{t("help.intro")}</p>
        </div>

        <section
          className="gf-help-section gf-help-shortcuts"
          aria-labelledby="help-shortcuts-title"
        >
          <h2 id="help-shortcuts-title">{t("help.shortcutsHeading")}</h2>
          {KEYBOARD_ROWS.map((row) => (
            <HelpKeyRow key={row.text} keys={row.keys} text={t(row.text)} />
          ))}
        </section>

        <section
          className="gf-help-section gf-help-views"
          aria-labelledby="help-views-title"
        >
          <h2 id="help-views-title">{t("help.viewsHeading")}</h2>
          <HelpGroup title={t("help.viewsGroup")}>
            {VIEW_ROWS.map((row) => (
              <HelpSymbolRow
                key={row.label}
                icon={row.icon}
                label={t(row.label)}
                text={t(row.text)}
              />
            ))}
          </HelpGroup>
          <HelpGroup title={t("help.panelsGroup")}>
            {PANEL_ROWS.map((row) => (
              <HelpSymbolRow
                key={row.label}
                icon={row.icon}
                label={t(row.label)}
                text={t(row.text)}
              />
            ))}
          </HelpGroup>
          <HelpGroup title={t("help.interactionsGroup")}>
            {INTERACTION_ROWS.map((row) => (
              <HelpSymbolRow
                key={row.label}
                icon={row.icon}
                label={t(row.label)}
                text={t(row.text)}
              />
            ))}
          </HelpGroup>
        </section>

        <section
          className="gf-help-section gf-help-status"
          aria-labelledby="help-status-title"
        >
          <h2 id="help-status-title">{t("help.statusHeading")}</h2>
          <div className="gf-help-status-list">
            {STATUS_ROWS.map((row) => (
              <div key={row.status} className="gf-help-status-item">
                <StatusIcon status={row.status} size={16} />
                <span>
                  <strong>{statusLabel(t, row.status)}:</strong> {t(row.text)}
                </span>
              </div>
            ))}
          </div>
          <p className="gf-help-status-note">{t("help.statusEdges")}</p>
        </section>

        <section
          className="gf-help-section gf-help-progress"
          aria-labelledby="help-progress-title"
        >
          <h2 id="help-progress-title">{t("help.progressHeading")}</h2>
          <p>{t("overview.dataScope")}</p>
          <p>{t("help.storage")}</p>
        </section>
      </article>
    </div>
  );
}
