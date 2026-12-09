import { useTranslation } from "react-i18next";
import { Icon } from "./Icon";

export const FEEDBACK_URL =
  "https://docs.google.com/forms/d/e/1FAIpQLSctKsHTrk7Pm_-WryrkwDgSE53s_deqKyKS14T6d7izfy6tDg/viewform";

export function FeedbackLink({
  labelKey = "feedback.general",
  className,
}: {
  labelKey?: "feedback.general" | "feedback.study" | "feedback.error";
  className?: string;
}) {
  const { t } = useTranslation();
  return (
    <a
      className={`gf-text-link gf-feedback-link${className ? ` ${className}` : ""}`}
      href={FEEDBACK_URL}
      target="_blank"
      rel="noreferrer"
    >
      {t(labelKey)}
      <Icon name="arrow-outward" size={16} />
      <span className="gf-sr-only">{t("feedback.external")}</span>
    </a>
  );
}
