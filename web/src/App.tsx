import { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { useTranslation } from "react-i18next";
import { api } from "./lib/api";
import { parseRoute, serializeRoute, type Route } from "./lib/route";
import { withViewTransition } from "./lib/viewTransition";
import { courseDisplayName, courseName } from "./i18n/content";
import { AboutPage } from "./components/AboutPage";
import { AppStatusPage } from "./components/AppStatusPage";
import { CourseSidebar } from "./components/CourseSidebar";
import { DagView } from "./components/DagView";
import { DetailPanel } from "./components/DetailPanel";
import { HelpPage } from "./components/HelpPage";
import { Icon } from "./components/Icon";
import { Matrix } from "./components/Matrix";
import { OverviewView } from "./components/OverviewView";
import { QuickSwitcher } from "./components/QuickSwitcher";
import { Ribbon } from "./components/Ribbon";
import { CompactAlert } from "./components/feedback/CompactAlert";
import { DetailLoading } from "./components/feedback/DetailLoading";
import { ErrorPane } from "./components/feedback/ErrorPane";
import { SidePanel } from "./components/SidePanel";
import type { PanelMode } from "./components/SidePanel";
import { StatusBar } from "./components/StatusBar";
import { StudyView } from "./components/StudyView";
import { CourseViewLoading } from "./components/CourseViewLoading";
import { DismissalProvider } from "./components/DismissalProvider";
import { statusesForTopics } from "./lib/progress";
import { useDelayedFlag } from "./hooks/useDelayedFlag";
import { useMediaQuery } from "./hooks/useMediaQuery";
import {
  applyTheme,
  prefersLight,
  readStoredTheme,
  resolveTheme,
  writeStoredTheme,
  type Theme,
} from "./theme/theme";
import type { Course, CourseMeta, Status, ViewData, ViewMode } from "./types";

const VIEW_MODES: ViewMode[] = ["matrix", "graph", "study"];
const SIDEBAR_DOCK_QUERY = "(min-width: 1200px)";
const DETAIL_DOCK_QUERY = "(min-width: 840px)";

function progressKey(courseId: string): string {
  return `grafit:progress:${courseId}`;
}

function loadProgress(
  courseId: string,
  topicIds: readonly string[],
): Record<string, Status> {
  try {
    const raw = localStorage.getItem(progressKey(courseId));
    if (!raw) return {};
    const parsed = JSON.parse(raw) as {
      statuses?: Record<string, unknown>;
      courses?: Record<string, { statuses?: Record<string, unknown> }>;
    };
    const stored = parsed.courses?.[courseId]?.statuses ?? parsed.statuses;
    const result: Record<string, Status> = {};
    const validTopicIds = new Set(topicIds);
    for (const [id, value] of Object.entries(stored ?? {})) {
      if (
        validTopicIds.has(id) &&
        (value === "Covered" || value === "Partial" || value === "Missing")
      ) {
        result[id] = value;
      }
    }
    return result;
  } catch {
    return {};
  }
}

function saveProgress(courseId: string, statuses: Record<string, Status>): boolean {
  try {
    localStorage.setItem(
      progressKey(courseId),
      JSON.stringify({
        schema_version: "2.0",
        courses: { [courseId]: { statuses } },
      }),
    );
    return true;
  } catch {
    return false;
  }
}

function historyReturnTo(): string | undefined {
  const state = window.history.state as { returnTo?: unknown } | null;
  return typeof state?.returnTo === "string" ? state.returnTo : undefined;
}

function historyDepth(): number {
  const state = window.history.state as { depth?: unknown } | null;
  return typeof state?.depth === "number" ? state.depth : 0;
}

export default function App() {
  const { t } = useTranslation();
  const isLarge = useMediaQuery(SIDEBAR_DOCK_QUERY);
  const isExpanded = useMediaQuery(DETAIL_DOCK_QUERY);
  const [courses, setCourses] = useState<CourseMeta[]>([]);
  const [coursesLoaded, setCoursesLoaded] = useState(false);
  const [courseId, setCourseId] = useState<string | null>(null);
  const [course, setCourse] = useState<Course | null>(null);
  const [view, setView] = useState<ViewData | null>(null);
  const [allStatuses, setAllStatuses] = useState<
    Record<string, Record<string, Status>>
  >({});
  const [selectedTopic, setSelectedTopic] = useState("");
  const [viewMode, setViewMode] = useState<ViewMode>(() => {
    const initial = parseRoute(window.location.hash);
    return initial?.name === "course" ? initial.view : "matrix";
  });
  const [route, setRoute] = useState<Route>(
    () => parseRoute(window.location.hash) ?? { name: "overview" },
  );
  const [courseNotFound, setCourseNotFound] = useState(false);
  const [chainOnly, setChainOnly] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(() => {
    const initial = parseRoute(window.location.hash);
    return initial?.name === "about" ? false : isLarge;
  });
  const [detailOpen, setDetailOpen] = useState(() => {
    const initial = parseRoute(window.location.hash);
    return initial?.name === "course" ? isExpanded : false;
  });
  const [switcherOpen, setSwitcherOpen] = useState(false);
  const [theme, setTheme] = useState<Theme>(() =>
    resolveTheme(readStoredTheme(), prefersLight()),
  );
  const [bootError, setBootError] = useState<string | null>(null);
  const [coursesEmpty, setCoursesEmpty] = useState(false);
  const [viewError, setViewError] = useState<string | null>(null);
  const [viewPending, setViewPending] = useState(false);
  const [storageError, setStorageError] = useState(false);
  const [retryToken, setRetryToken] = useState(0);
  const [courseRetryToken, setCourseRetryToken] = useState(0);
  const [tabsElement, setTabsElement] = useState<HTMLElement | null>(null);
  const overviewOpen = route.name === "overview";
  const helpOpen = route.name === "help";
  const aboutOpen = route.name === "about";
  const destinationOpen = overviewOpen || helpOpen || aboutOpen;
  const routeView = route.name === "course" ? route.view : null;
  const displayViewMode = routeView ?? viewMode;

  const viewRequest = useRef(0);
  const previousAboutOpen = useRef(aboutOpen);
  const previousDestinationOpen = useRef(destinationOpen);
  const routeRef = useRef(route);
  const courseIdRef = useRef(courseId);
  const activeTopicIdRef = useRef("");
  const previousRouteName = useRef(route.name);
  const previousRouteView = useRef<ViewMode | null>(null);
  const sidebarMode: PanelMode = isLarge ? "docked" : "overlay";
  const detailMode: PanelMode = isExpanded ? "docked" : "overlay";
  const previousSidebarMode = useRef(sidebarMode);
  const previousDetailMode = useRef(detailMode);
  const sidebarPreference = useRef<boolean | null>(null);
  const detailPreference = useRef<boolean | null>(null);
  const studyDetailDesired = useRef(false);
  const viewModeRef = useRef(displayViewMode);
  const detailOpenRef = useRef(detailOpen);
  const changeViewModeRef = useRef<(view: ViewMode) => void>(() => {});
  routeRef.current = route;
  courseIdRef.current = courseId;
  viewModeRef.current = displayViewMode;
  detailOpenRef.current = detailOpen;

  const navigate = useCallback(
    (
      next: Route,
      options: { replace?: boolean; returnTo?: string; depth?: number } = {},
    ) => {
      const hash = serializeRoute(next);
      const state: { grafit: true; returnTo?: string; depth?: number } = {
        grafit: true,
      };
      if (options.returnTo) state.returnTo = options.returnTo;
      if (options.depth) state.depth = options.depth;
      if (options.replace || hash === serializeRoute(routeRef.current)) {
        window.history.replaceState(state, "", hash);
      } else {
        window.history.pushState(state, "", hash);
      }
      setRoute(next);
    },
    [],
  );

  const desiredDetailOpen = useCallback(
    (view: ViewMode): boolean => {
      if (view === "study") return studyDetailDesired.current;
      return detailPreference.current ?? detailMode === "docked";
    },
    [detailMode],
  );

  function applyDetailOpen(open: boolean) {
    detailOpenRef.current = open;
    setDetailOpen(open);
  }

  function changeViewMode(
    next: ViewMode,
    options: { forceDetailClose?: boolean } = {},
  ) {
    const current = viewModeRef.current;
    if (current === next) {
      if (options.forceDetailClose && next === "study") {
        studyDetailDesired.current = false;
        applyDetailOpen(false);
      }
      setViewMode(next);
      return;
    }
    if (next === "study") {
      studyDetailDesired.current = false;
      applyDetailOpen(false);
    }
    viewModeRef.current = next;
    setViewMode(next);
    if (courseId && routeRef.current.name === "course") {
      navigate({
        name: "course",
        courseId,
        view: next,
        topicId: routeRef.current.topicId ?? selectedTopic ?? null,
      });
    }
  }

  changeViewModeRef.current = changeViewMode;

  function openDestination(name: "overview" | "help" | "about") {
    navigate({ name }, { returnTo: serializeRoute(route), depth: historyDepth() + 1 });
    applyDetailOpen(false);
  }

  function validReturnRoute(target: Route | null): Route | null {
    if (target?.name !== "course") return target;
    return courses.some((item) => item.id === target.courseId) ? target : null;
  }

  function closeDestination() {
    const returnTo = historyReturnTo();
    const next = validReturnRoute(returnTo ? parseRoute(returnTo) : null);
    if (next && historyDepth() > 0) {
      window.history.back();
      return;
    }
    if (next) {
      navigate(next, { replace: true });
      return;
    }
    if (courseId) {
      navigate(
        {
          name: "course",
          courseId,
          view: viewModeRef.current,
          topicId: selectedTopic || null,
        },
        { replace: true },
      );
      return;
    }
    if (route.name !== "overview") {
      navigate({ name: "overview" }, { replace: true });
    }
  }

  useLayoutEffect(() => {
    if (previousSidebarMode.current === sidebarMode) return;
    previousSidebarMode.current = sidebarMode;
    setSidebarOpen(
      sidebarMode === "docked" ? (sidebarPreference.current ?? true) : false,
    );
  }, [sidebarMode]);

  useLayoutEffect(() => {
    if (previousDetailMode.current === detailMode) return;
    previousDetailMode.current = detailMode;
    if (detailMode === "overlay") {
      applyDetailOpen(false);
      return;
    }
    applyDetailOpen(
      !overviewOpen &&
        !helpOpen &&
        !aboutOpen &&
        desiredDetailOpen(viewModeRef.current),
    );
    // eslint-disable-next-line react-hooks/exhaustive-deps -- detail mode changes drive the pane reset
  }, [detailMode, overviewOpen, helpOpen, aboutOpen]);

  useLayoutEffect(() => {
    const wasOpen = previousDestinationOpen.current;
    previousDestinationOpen.current = destinationOpen;
    if (!wasOpen || destinationOpen) return;
    applyDetailOpen(desiredDetailOpen(viewModeRef.current));
  }, [destinationOpen, desiredDetailOpen]);

  useLayoutEffect(() => {
    const wasOpen = previousAboutOpen.current;
    previousAboutOpen.current = aboutOpen;
    if (!wasOpen || aboutOpen) return;
    const target =
      route.name === "help"
        ? document.querySelector<HTMLButtonElement>(".gf-help-about")
        : document.querySelector<HTMLButtonElement>("#ribbon-help-toggle");
    (target ?? document.querySelector<HTMLElement>(".gf-main"))?.focus();
  }, [aboutOpen, route.name]);

  useEffect(() => {
    if (!tabsElement) return;
    function onChange() {
      const index =
        (tabsElement as HTMLElement & { activeTabIndex?: number }).activeTabIndex ?? 0;
      changeViewModeRef.current(VIEW_MODES[index] ?? "matrix");
    }
    tabsElement.addEventListener("change", onChange);
    return () => tabsElement.removeEventListener("change", onChange);
  }, [tabsElement]);

  useEffect(() => {
    if (!tabsElement) return;
    const tabs = tabsElement as HTMLElement & { activeTabIndex?: number };
    const index = VIEW_MODES.indexOf(displayViewMode);
    if (index >= 0 && tabs.activeTabIndex !== index) {
      tabs.activeTabIndex = index;
    }
  }, [tabsElement, displayViewMode]);

  useLayoutEffect(() => {
    applyTheme(theme);
  }, [theme]);

  useEffect(() => {
    const query = window.matchMedia("(prefers-color-scheme: light)");
    function onChange() {
      if (readStoredTheme() === null) {
        setTheme(prefersLight() ? "light" : "dark");
      }
    }
    query.addEventListener("change", onChange);
    return () => query.removeEventListener("change", onChange);
  }, []);

  useEffect(() => {
    if (!parseRoute(window.location.hash)) {
      window.history.replaceState({ grafit: true }, "", "#/overview");
    }

    function onHashChange() {
      const next = parseRoute(window.location.hash);
      if (next) {
        setRoute(next);
      } else {
        window.history.replaceState({ grafit: true }, "", "#/overview");
        setRoute({ name: "overview" });
      }
    }

    window.addEventListener("hashchange", onHashChange);
    return () => window.removeEventListener("hashchange", onHashChange);
  }, []);

  useLayoutEffect(() => {
    if (!routeView) return;
    if (routeView === "study" && previousRouteView.current !== "study") {
      studyDetailDesired.current = false;
      applyDetailOpen(false);
    }
    previousRouteView.current = routeView;
    setViewMode(routeView);
  }, [routeView]);

  useLayoutEffect(() => {
    if (destinationOpen) applyDetailOpen(false);
  }, [destinationOpen, route.name]);

  useLayoutEffect(() => {
    if (aboutOpen) setSidebarOpen(false);
  }, [aboutOpen]);

  useEffect(() => {
    const previous = previousRouteName.current;
    previousRouteName.current = route.name;
    if (route.name === "course" && previous !== "course") {
      applyDetailOpen(desiredDetailOpen(route.view));
    }
  }, [route, desiredDetailOpen]);

  useEffect(() => {
    let alive = true;
    setBootError(null);
    setCoursesEmpty(false);
    api
      .courses()
      .then((data) => {
        if (!alive) return;
        setCourses(data.courses);
        setCoursesLoaded(true);
        setAllStatuses(
          Object.fromEntries(
            data.courses.map((item) => [
              item.id,
              statusesForTopics(item.topic_ids, loadProgress(item.id, item.topic_ids)),
            ]),
          ),
        );
        if (data.courses.length === 0) {
          setCoursesEmpty(true);
        }
      })
      .catch((error: Error) => {
        if (alive) setBootError(error.message);
      });
    return () => {
      alive = false;
    };
  }, []);

  useEffect(() => {
    if (!coursesLoaded) return;
    const first = courses[0];
    if (!first) return;

    if (route.name !== "course") {
      setCourseNotFound(false);
      const returnTo = historyReturnTo();
      const suspended = returnTo ? parseRoute(returnTo) : null;
      const suspendedId = suspended?.name === "course" ? suspended.courseId : null;
      const validSuspended =
        suspendedId && courses.some((item) => item.id === suspendedId)
          ? suspendedId
          : null;
      setCourseId((current) => validSuspended ?? current ?? first.id);
      return;
    }

    if (!courses.some((item) => item.id === route.courseId)) {
      setCourseNotFound(true);
      return;
    }

    setCourseNotFound(false);
    setCourseId(route.courseId);
  }, [route, courses, coursesLoaded]);

  useEffect(() => {
    if (!courseId) return;
    let alive = true;
    setCourse(null);
    setView(null);
    setViewError(null);
    setViewPending(false);
    setBootError(null);
    setSelectedTopic("");
    api
      .course(courseId)
      .then((data) => {
        if (!alive) return;
        setBootError(null);
        setCourse(data);
        const topicIds = data.topics.map((topic) => topic.id);
        const initial = statusesForTopics(topicIds, loadProgress(courseId, topicIds));
        setAllStatuses((previous) => ({ ...previous, [courseId]: initial }));
        const queued =
          routeRef.current.name === "course" && routeRef.current.courseId === courseId
            ? routeRef.current.topicId
            : null;
        setSelectedTopic(
          queued && topicIds.includes(queued) ? queued : (data.topics[0]?.id ?? ""),
        );
        setChainOnly(false);
      })
      .catch((error: Error) => {
        if (alive) setBootError(error.message);
      });
    return () => {
      alive = false;
    };
  }, [courseId, courseRetryToken]);

  const statuses = courseId ? allStatuses[courseId] : undefined;
  const activeCourse = course?.id === courseId ? course : null;
  const requestedTopic =
    route.name === "course" ? (route.topicId ?? selectedTopic) : selectedTopic;
  const activeTopic = activeCourse
    ? (activeCourse.topics.find((topic) => topic.id === requestedTopic) ??
      activeCourse.topics[0])
    : null;
  activeTopicIdRef.current = activeTopic?.id ?? "";
  const selectedCourse = courses.find((item) => item.id === courseId) ?? null;
  const contentError = viewError ?? bootError;
  const courseContentReady = Boolean(activeCourse && view && statuses);
  const detailContentReady = Boolean(activeCourse && activeTopic && view && statuses);
  const bootVisible = useDelayedFlag(!courseId && !bootError && !coursesEmpty);
  const courseLoadingVisible = useDelayedFlag(!courseContentReady);
  const detailLoadingVisible = useDelayedFlag(!detailContentReady);
  const statusPendingVisible = useDelayedFlag(
    !overviewOpen && !helpOpen && !aboutOpen && (viewPending || !activeCourse),
  );

  useEffect(() => {
    if (route.name !== "course" || !activeCourse) return;
    if (activeCourse.id !== route.courseId) return;

    const ids = new Set(activeCourse.topics.map((topic) => topic.id));
    if (route.topicId && ids.has(route.topicId)) {
      if (selectedTopic !== route.topicId) setSelectedTopic(route.topicId);
      return;
    }

    const first = activeCourse.topics[0]?.id;
    if (!first) return;
    if (selectedTopic !== first) setSelectedTopic(first);
    navigate({ ...route, topicId: first }, { replace: true });
  }, [route, activeCourse, selectedTopic, navigate]);

  useEffect(() => {
    if (courseNotFound) {
      document.title = `${t("app.notFoundTitle")} - ${t("app.title")}`;
      return;
    }
    if (route.name === "overview") {
      document.title = `${t("app.overview")} - ${t("app.title")}`;
      return;
    }
    if (route.name === "help") {
      document.title = `${t("help.aria")} - ${t("app.title")}`;
      return;
    }
    if (route.name === "about") {
      document.title = t("about.title");
      return;
    }
    if (!selectedCourse) {
      document.title = t("app.title");
      return;
    }
    const view =
      route.view === "matrix"
        ? t("app.matrix")
        : route.view === "graph"
          ? t("app.graph")
          : t("app.study");
    document.title = `${courseName(selectedCourse)} ${view} - ${t("app.title")}`;
  }, [route, selectedCourse, courseNotFound, t]);

  useEffect(() => {
    if (!courseId || !course || course.id !== courseId) return;
    if (!statuses || !activeTopic) return;
    let alive = true;
    const requestedCourseId = courseId;
    const requestedTopicId = activeTopic.id;
    const sequence = ++viewRequest.current;
    setViewPending(true);
    api
      .view(requestedCourseId, statuses, requestedTopicId)
      .then((data) => {
        if (!alive || sequence !== viewRequest.current) return;
        if (courseIdRef.current !== requestedCourseId) return;
        if (activeTopicIdRef.current !== requestedTopicId) return;
        setView(data);
        setViewError(null);
        setViewPending(false);
      })
      .catch((error: Error) => {
        if (!alive || sequence !== viewRequest.current) return;
        setViewError(error.message);
        setViewPending(false);
      });
    return () => {
      alive = false;
    };
  }, [courseId, course, statuses, activeTopic, retryToken]);

  useEffect(() => {
    if (!courseId || !statuses) return;
    setStorageError(!saveProgress(courseId, statuses));
  }, [courseId, statuses]);

  useEffect(() => {
    function onKeyDown(event: KeyboardEvent) {
      const modifier = event.ctrlKey || event.metaKey;
      const key = event.key.toLowerCase();
      if (
        modifier &&
        (key === "k" || key === "o" || key === "g") &&
        document.querySelector("#progress-confirm-dialog[open]")
      ) {
        event.preventDefault();
        return;
      }
      if (modifier && (key === "k" || key === "o")) {
        event.preventDefault();
        setSwitcherOpen((value) => !value);
        return;
      }
      if (modifier && key === "g") {
        event.preventDefault();

        if (route.name !== "course") {
          const returnTo = historyReturnTo();
          const suspended = validReturnRoute(returnTo ? parseRoute(returnTo) : null);
          const targetCourseId =
            suspended?.name === "course" ? suspended.courseId : courseId;
          if (targetCourseId) {
            navigate(
              {
                name: "course",
                courseId: targetCourseId,
                view: "matrix",
                topicId:
                  suspended?.name === "course"
                    ? suspended.topicId
                    : selectedTopic || null,
              },
              { replace: true },
            );
            applyDetailOpen(desiredDetailOpen("matrix"));
          }
          return;
        }

        const index = VIEW_MODES.indexOf(viewModeRef.current);
        changeViewMode(VIEW_MODES[(index + 1) % VIEW_MODES.length] ?? "matrix");
        return;
      }
    }
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
    // eslint-disable-next-line react-hooks/exhaustive-deps -- keyboard actions read the latest view state through refs
  }, [aboutOpen, detailMode, route, courseId, courses, selectedTopic]);

  function handleStatus(topicId: string, status: Status) {
    if (!courseId) return;
    setAllStatuses((previous) => {
      const current = previous[courseId] ?? {};
      if (current[topicId] === status) return previous;
      return { ...previous, [courseId]: { ...current, [topicId]: status } };
    });
  }

  function persistCourses(entries: Record<string, Record<string, Status>>) {
    let failed = false;
    for (const [id, value] of Object.entries(entries)) {
      if (!saveProgress(id, value)) failed = true;
    }
    setStorageError(failed);
  }

  function handleImported(imported: Record<string, Record<string, Status>>) {
    setAllStatuses((previous) => ({ ...previous, ...imported }));
    persistCourses(imported);
  }

  function handleReset() {
    const reset = Object.fromEntries(
      courses.map((item) => [item.id, statusesForTopics(item.topic_ids)]),
    );
    setAllStatuses((previous) => ({ ...previous, ...reset }));
    persistCourses(reset);
  }

  function handleTopicLink(topicId: string) {
    setSelectedTopic(topicId);
    if (!courseId) return;
    navigate({
      name: "course",
      courseId,
      view: route.name === "course" ? route.view : viewModeRef.current,
      topicId,
    });
  }

  function handleInspect(topicId: string) {
    if (!courseId) return;
    setSelectedTopic(topicId);
    if (route.name === "course") {
      navigate({ ...route, topicId });
    } else {
      navigate({
        name: "course",
        courseId,
        view: overviewOpen ? "matrix" : viewModeRef.current,
        topicId,
      });
    }
    detailPreference.current = true;
    applyDetailOpen(true);
  }

  function handleMatrixSelect(topicId: string) {
    setSelectedTopic(topicId);
    if (courseId) {
      navigate({ name: "course", courseId, view: "matrix", topicId });
    }
    if (detailMode === "docked") {
      detailPreference.current = true;
      applyDetailOpen(true);
    }
  }

  function handleGraphSelect(topicId: string) {
    setSelectedTopic(topicId);
    if (courseId) {
      navigate({ name: "course", courseId, view: "graph", topicId });
    }
    if (detailMode === "docked") {
      detailPreference.current = true;
      applyDetailOpen(true);
    }
  }

  function handleCourseSelect(id: string) {
    const replace = route.name === "help" || route.name === "about";
    const currentTopic =
      routeRef.current.name === "course" ? routeRef.current.topicId : selectedTopic;
    const topicId = id === courseId ? (currentTopic ?? null) : null;
    navigate({ name: "course", courseId: id, view: "matrix", topicId }, { replace });
    viewModeRef.current = "matrix";
    setViewMode("matrix");
    if (sidebarMode === "overlay") {
      setSidebarOpen(false);
    }
  }

  function handleSwitcherSelect(topicId: string) {
    const match = courses.find((item) => item.topic_ids.includes(topicId));
    setSwitcherOpen(false);
    if (sidebarMode === "overlay") {
      setSidebarOpen(false);
    }
    if (!match) return;

    const replace = route.name === "help" || route.name === "about";
    navigate(
      { name: "course", courseId: match.id, view: "matrix", topicId },
      { replace },
    );
    viewModeRef.current = "matrix";
    setViewMode("matrix");
    detailPreference.current = true;
    applyDetailOpen(true);
  }

  function handleToggleOverview() {
    if (overviewOpen) {
      closeDestination();
      return;
    }
    openDestination("overview");
  }

  function handleToggleHelp() {
    if (helpOpen) {
      closeDestination();
      return;
    }
    openDestination("help");
  }

  function handleCloseOverview() {
    closeDestination();
  }

  function handleCloseHelp() {
    closeDestination();
  }

  function handleOpenAbout() {
    openDestination("about");
    setSidebarOpen(false);
  }

  function handleCloseAbout() {
    closeDestination();
  }

  function handleToggleSidebar() {
    const next = !sidebarOpen;
    sidebarPreference.current = next;
    setSidebarOpen(next);
  }

  function handleSidebarClose() {
    sidebarPreference.current = false;
    setSidebarOpen(false);
  }

  function handleToggleDetail() {
    if (overviewOpen || aboutOpen || helpOpen) return;
    const next = !detailOpenRef.current;
    detailPreference.current = next;
    if (viewModeRef.current === "study") {
      studyDetailDesired.current = next;
    }
    applyDetailOpen(next);
  }

  function handleDetailClose() {
    detailPreference.current = false;
    if (viewModeRef.current === "study") {
      studyDetailDesired.current = false;
    }
    applyDetailOpen(false);
  }

  function handleToggleTheme(next: Theme) {
    writeStoredTheme(next);
    withViewTransition(() => {
      applyTheme(next);
      setTheme(next);
    });
  }

  function handleContentRetry() {
    if (activeCourse) setRetryToken((value) => value + 1);
    else setCourseRetryToken((value) => value + 1);
  }

  if (courseNotFound) {
    return <AppStatusPage variant="not-found" />;
  }

  if (!courseId) {
    if (bootError || coursesEmpty) {
      return (
        <AppStatusPage
          variant="error"
          description={coursesEmpty ? t("app.noCourses") : undefined}
        />
      );
    }

    return bootVisible ? (
      <div className="gf-boot" role="status">
        {t("app.loading")}
      </div>
    ) : null;
  }

  const detailContent =
    activeCourse && activeTopic && view && statuses ? (
      <DetailPanel
        key={`${activeCourse.id}:${activeTopic.id}`}
        course={activeCourse}
        topic={activeTopic}
        view={view}
        statuses={statuses}
        onSelectTopic={handleTopicLink}
        onStatusChange={handleStatus}
        onClose={handleDetailClose}
        onOpenStudy={() => changeViewMode("study", { forceDetailClose: true })}
      />
    ) : detailLoadingVisible ? (
      <DetailLoading />
    ) : null;

  const showViewBar = !aboutOpen && !helpOpen && !overviewOpen;

  function renderChainToggle(className: string, id?: string) {
    return (
      <md-icon-button
        id={id}
        className={`gf-chain-toggle ${className}${chainOnly ? " is-active" : ""}`}
        title={t("app.chainTitle")}
        aria-label={t("app.chainTitle")}
        aria-pressed={chainOnly}
        onClick={() => setChainOnly((value) => !value)}
      >
        <Icon name="center-focus-strong" size={20} />
      </md-icon-button>
    );
  }

  return (
    <DismissalProvider>
      <div className="gf-app">
        <div
          className={`gf-workspace${showViewBar ? " has-view-bar" : ""}${sidebarOpen ? " has-start-panel" : ""}`}
        >
          <Ribbon
            sidebarOpen={sidebarOpen}
            detailOpen={detailOpen}
            overviewOpen={overviewOpen}
            helpOpen={helpOpen}
            aboutOpen={aboutOpen}
            onToggleSidebar={handleToggleSidebar}
            onOpenSwitcher={() => setSwitcherOpen(true)}
            onToggleOverview={handleToggleOverview}
            onToggleDetail={handleToggleDetail}
            onToggleHelp={handleToggleHelp}
          />

          <SidePanel
            side="start"
            mode={sidebarMode}
            open={sidebarOpen}
            label={t("sidebar.aria")}
            fallbackFocus="#ribbon-sidebar-toggle"
            onClose={handleSidebarClose}
          >
            <CourseSidebar
              courses={courses}
              activeId={courseId}
              onSelect={handleCourseSelect}
            />
          </SidePanel>

          <main
            className={`gf-main is-${aboutOpen ? "about" : helpOpen ? "help" : overviewOpen ? "overview" : displayViewMode}`}
            tabIndex={-1}
          >
            <header className="gf-course-head">
              <div>
                <h1>
                  {aboutOpen
                    ? t("about.title")
                    : helpOpen
                      ? t("help.aria")
                      : overviewOpen
                        ? t("app.overview")
                        : selectedCourse
                          ? courseDisplayName(selectedCourse)
                          : t("app.loading")}
                </h1>
                {!aboutOpen && (helpOpen || selectedCourse) && (
                  <div className="gf-course-meta">
                    <span>
                      {helpOpen
                        ? t("help.headline")
                        : overviewOpen
                          ? t("overview.courseCount", { count: courses.length })
                          : selectedCourse?.term}
                    </span>
                  </div>
                )}
              </div>
              {showViewBar &&
                (displayViewMode === "matrix" || displayViewMode === "graph") && (
                  <div className="gf-course-head-actions">
                    {renderChainToggle("gf-chain-toggle-mobile")}
                  </div>
                )}
            </header>

            {showViewBar && (
              <div className="gf-pane-head">
                <md-tabs
                  ref={setTabsElement}
                  class="gf-tabs"
                  aria-label={t("app.viewAria")}
                >
                  <md-primary-tab inline-icon>
                    <Icon slot="icon" name="table-view" size={18} />
                    {t("app.matrix")}
                  </md-primary-tab>
                  <md-primary-tab inline-icon>
                    <Icon slot="icon" name="account-tree" size={18} />
                    {t("app.graph")}
                  </md-primary-tab>
                  <md-primary-tab inline-icon>
                    <Icon slot="icon" name="menu-book" size={18} />
                    {t("app.study")}
                  </md-primary-tab>
                </md-tabs>
                {(displayViewMode === "matrix" || displayViewMode === "graph") && (
                  <div className="gf-pane-actions">
                    {renderChainToggle("gf-chain-toggle-desktop", "chain-toggle")}
                  </div>
                )}
              </div>
            )}

            {!aboutOpen &&
              !helpOpen &&
              (storageError || (!overviewOpen && contentError)) && (
                <CompactAlert
                  message={
                    overviewOpen
                      ? t("statusBar.notSaved")
                      : (contentError ?? t("statusBar.notSaved"))
                  }
                  onRetry={
                    !overviewOpen && contentError ? handleContentRetry : undefined
                  }
                />
              )}

            {!aboutOpen && helpOpen ? (
              <HelpPage
                theme={theme}
                onToggleTheme={handleToggleTheme}
                onOpenAbout={handleOpenAbout}
                onClose={handleCloseHelp}
              />
            ) : !aboutOpen && overviewOpen && selectedCourse ? (
              <OverviewView
                courses={courses}
                course={selectedCourse}
                statusesByCourse={allStatuses}
                onOpenCourse={handleCourseSelect}
                onImported={handleImported}
                onReset={handleReset}
                onClose={handleCloseOverview}
              />
            ) : activeCourse && view && statuses ? (
              <>
                <Matrix
                  course={activeCourse}
                  view={view}
                  statuses={statuses}
                  selectedTopic={activeTopic?.id ?? ""}
                  chainOnly={chainOnly}
                  onSelectTopic={handleMatrixSelect}
                  onInspect={handleInspect}
                  hidden={aboutOpen || displayViewMode !== "matrix"}
                />
                <DagView
                  key={activeCourse.id}
                  course={activeCourse}
                  view={view}
                  statuses={statuses}
                  selectedTopic={activeTopic?.id ?? ""}
                  chainOnly={chainOnly}
                  onSelectTopic={handleGraphSelect}
                  hidden={aboutOpen || displayViewMode !== "graph"}
                />
                {activeTopic && (
                  <StudyView
                    course={activeCourse}
                    topic={activeTopic}
                    view={view}
                    statuses={statuses}
                    onSelectTopic={handleTopicLink}
                    hidden={aboutOpen || displayViewMode !== "study"}
                  />
                )}
              </>
            ) : !aboutOpen && !overviewOpen ? (
              contentError ? (
                <ErrorPane message={contentError} onRetry={handleContentRetry} />
              ) : courseLoadingVisible ? (
                <CourseViewLoading mode={displayViewMode} />
              ) : null
            ) : null}

            <AboutPage hidden={!aboutOpen} theme={theme} onBack={handleCloseAbout} />
          </main>

          <SidePanel
            side="end"
            mode={detailMode}
            open={detailOpen}
            label={t("ribbon.details")}
            fallbackFocus="#ribbon-details-toggle"
            onClose={handleDetailClose}
          >
            {detailContent}
          </SidePanel>
        </div>

        <StatusBar
          viewMode={displayViewMode}
          overviewOpen={overviewOpen}
          helpOpen={helpOpen}
          aboutOpen={aboutOpen}
          chainOnly={chainOnly}
          pending={statusPendingVisible}
          storageError={storageError}
          error={overviewOpen || helpOpen || aboutOpen ? null : contentError}
          onRetry={handleContentRetry}
        />

        {courses.length > 0 && (
          <QuickSwitcher
            open={switcherOpen}
            courses={courses}
            statusesByCourse={allStatuses}
            activeCourseId={courseId}
            onClose={() => setSwitcherOpen(false)}
            onSelect={handleSwitcherSelect}
          />
        )}
      </div>
    </DismissalProvider>
  );
}
