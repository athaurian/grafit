import { useTranslation } from "react-i18next";
import { Icon } from "./Icon";

interface Props {
  variant: "not-found" | "error";
  description?: string;
}

export function AppStatusPage({ variant, description }: Props) {
  const { t } = useTranslation();
  const notFound = variant === "not-found";
  const homeHref = import.meta.env.BASE_URL ?? "/";

  return (
    <main
      className={`gf-status-page is-${variant}`}
      role={notFound ? undefined : "alert"}
      aria-labelledby="gf-status-title"
    >
      <div className="gf-page gf-status-page-inner">
        <span className="gf-status-page-icon" aria-hidden="true">
          <Icon name={notFound ? "robot-outline" : "warning"} size={64} />
        </span>
        <h1 id="gf-status-title" className="gf-page-title">
          {notFound ? t("app.notFoundTitle") : t("app.loadError")}
        </h1>
        <p className="gf-status-description">
          {notFound
            ? t("app.notFoundDescription")
            : (description ?? t("app.errorDescription"))}
        </p>
        {notFound ? (
          <a className="gf-text-link gf-status-action" href={homeHref}>
            <Icon name="arrow-back" size={16} />
            {t("app.notFoundAction")}
          </a>
        ) : (
          <a className="gf-text-link gf-status-action" href={homeHref}>
            <Icon name="restart-alt" size={16} />
            {t("common.retry")}
          </a>
        )}
      </div>
    </main>
  );
}
