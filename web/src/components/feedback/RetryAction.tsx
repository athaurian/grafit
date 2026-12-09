import { useTranslation } from "react-i18next";
import { Icon } from "../Icon";

interface Props {
  className?: string;
  onClick: () => void;
}

export function RetryAction({ className, onClick }: Props) {
  const { t } = useTranslation();
  return (
    <button
      type="button"
      className={`gf-text-link${className ? ` ${className}` : ""}`}
      onClick={onClick}
    >
      <Icon name="restart-alt" size={16} />
      {t("common.retry")}
    </button>
  );
}
