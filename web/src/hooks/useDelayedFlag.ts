import { useEffect, useState } from "react";

/**
 * Returns true only after `active` has stayed true for `delayMs`.
 *
 * Brief pending states never become visible, which keeps a fast request from
 * flashing a loading surface. The flag drops immediately when `active` turns
 * false, and a pending timer is cancelled on unmount or deactivation.
 */
export function useDelayedFlag(active: boolean, delayMs = 150): boolean {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    if (!active) {
      setVisible(false);
      return;
    }
    const timer = setTimeout(() => setVisible(true), delayMs);
    return () => clearTimeout(timer);
  }, [active, delayMs]);

  return active && visible;
}
