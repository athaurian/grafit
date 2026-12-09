import { useTranslation } from "react-i18next";

export function DetailLoading() {
  const { t } = useTranslation();
  return (
    <aside className="gf-detail gf-detail-loading" aria-label={t("app.loading")}>
      <p className="gf-footnote">{t("app.loading")}</p>
    </aside>
  );
}
