import { useLayoutEffect, useRef } from "react";
import { useTranslation } from "react-i18next";
import { SUPPORTED_LOCALES, currentLocale } from "../i18n";
import { Icon } from "./Icon";

interface Props {
  sidebarOpen: boolean;
  detailOpen: boolean;
  overviewOpen: boolean;
  helpOpen: boolean;
  aboutOpen: boolean;
  onToggleSidebar: () => void;
  onOpenSwitcher: () => void;
  onToggleOverview: () => void;
  onToggleDetail: () => void;
  onToggleHelp: () => void;
}

type RailLabelKey =
  "ribbon.courses" | "app.overview" | "ribbon.search" | "ribbon.details" | "help.aria";

function RailItem({
  id,
  icon,
  labelKey,
  active,
  controls,
  disabled,
  onClick,
}: {
  id?: string;
  icon: React.ReactNode;
  labelKey: RailLabelKey;
  active?: boolean;
  controls?: string;
  disabled?: boolean;
  onClick: () => void;
}) {
  const { t } = useTranslation();
  const activeLocale = currentLocale();
  const label = t(labelKey);
  return (
    <button
      id={id}
      type="button"
      className={`gf-rail-item${active ? " is-active" : ""}`}
      onClick={onClick}
      aria-pressed={active ?? undefined}
      aria-controls={controls}
      aria-label={label}
      title={label}
      disabled={disabled}
    >
      <span className="gf-rail-icon">{icon}</span>
      <span className="gf-rail-label" aria-hidden="true">
        {SUPPORTED_LOCALES.map((locale) => (
          <span
            key={locale}
            className={locale === activeLocale ? undefined : "is-reserve"}
          >
            {t(labelKey, { lng: locale })}
          </span>
        ))}
      </span>
    </button>
  );
}

export function Ribbon({
  sidebarOpen,
  detailOpen,
  overviewOpen,
  helpOpen,
  aboutOpen,
  onToggleSidebar,
  onOpenSwitcher,
  onToggleOverview,
  onToggleDetail,
  onToggleHelp,
}: Props) {
  const { t } = useTranslation();
  const railRef = useRef<HTMLElement>(null);

  useLayoutEffect(() => {
    const rail = railRef.current;
    if (!rail) return;
    const compact = window.matchMedia("(max-width: 599px)");
    const root = document.documentElement;
    const sync = () => {
      if (compact.matches) {
        root.style.removeProperty("--gf-rail-width");
        return;
      }
      const width = Math.ceil(rail.getBoundingClientRect().width);
      if (width <= 0) {
        root.style.removeProperty("--gf-rail-width");
        return;
      }
      const next = `${width}px`;
      if (root.style.getPropertyValue("--gf-rail-width") !== next) {
        root.style.setProperty("--gf-rail-width", next);
      }
    };
    sync();
    compact.addEventListener("change", sync);
    if (typeof ResizeObserver === "undefined") {
      return () => {
        compact.removeEventListener("change", sync);
        root.style.removeProperty("--gf-rail-width");
      };
    }
    const observer = new ResizeObserver(sync);
    observer.observe(rail);
    return () => {
      observer.disconnect();
      compact.removeEventListener("change", sync);
      root.style.removeProperty("--gf-rail-width");
    };
  }, []);

  return (
    <nav ref={railRef} className="gf-rail" aria-label={t("ribbon.navAria")}>
      <RailItem
        id="ribbon-sidebar-toggle"
        icon={
          <Icon name={sidebarOpen ? "left-panel-close" : "left-panel-open"} size={24} />
        }
        labelKey="ribbon.courses"
        controls="course-sidebar"
        active={sidebarOpen}
        onClick={onToggleSidebar}
      />
      <RailItem
        icon={<Icon name="dashboard" size={24} />}
        labelKey="app.overview"
        active={overviewOpen}
        onClick={onToggleOverview}
      />
      <RailItem
        icon={<Icon name="search" size={24} />}
        labelKey="ribbon.search"
        onClick={onOpenSwitcher}
      />
      <RailItem
        id="ribbon-details-toggle"
        icon={
          <Icon
            name={detailOpen ? "right-panel-close" : "right-panel-open"}
            size={24}
          />
        }
        labelKey="ribbon.details"
        controls="detail-panel"
        active={detailOpen}
        disabled={helpOpen || aboutOpen || overviewOpen}
        onClick={onToggleDetail}
      />
      <RailItem
        id="ribbon-help-toggle"
        icon={<Icon name="description" size={24} />}
        labelKey="help.aria"
        active={helpOpen}
        onClick={onToggleHelp}
      />
    </nav>
  );
}
