import { useTranslation } from "react-i18next";
import { viewErrorMessage } from "../../i18n/labels";
import { FeedbackLink } from "../FeedbackLink";
import { Icon } from "../Icon";
import { RetryAction } from "./RetryAction";

interface Props {
  message: string;
  onRetry?: () => void;
}

export function ErrorPane({ message, onRetry }: Props) {
  const { t } = useTranslation();
  return (
    <div className="gf-view-loading is-error" role="alert">
      <Icon name="warning" size={20} />
      <span>{viewErrorMessage(t, message)}</span>
      {onRetry && <RetryAction className="gf-view-retry" onClick={onRetry} />}
      <FeedbackLink labelKey="feedback.error" className="gf-error-feedback" />
    </div>
  );
}
