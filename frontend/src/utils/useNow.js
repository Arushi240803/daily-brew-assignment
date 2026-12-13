import { useEffect, useState } from "react";

// Gives components the "current time" and refreshes it every minute,
// so an offer banner disappears by itself if the page stays open past the end date.
// If `fixedNow` is passed (tests, or ?now= in dev), the clock does not tick.
export function useNow(fixedNow) {
  // Compare by the timestamp number, NOT the Date object: a new Date object is created on
  // every render, which would make this effect run again and again (infinite loop).
  const fixedTime = fixedNow ? fixedNow.getTime() : null;
  const [now, setNow] = useState(() => (fixedTime !== null ? new Date(fixedTime) : new Date()));

  useEffect(() => {
    if (fixedTime !== null) {
      setNow(new Date(fixedTime));
      return undefined;
    }
    const timer = setInterval(() => setNow(new Date()), 60 * 1000);
    return () => clearInterval(timer);
  }, [fixedTime]);

  return now;
}
