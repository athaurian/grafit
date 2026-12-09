import { useMemo, useState } from "react";
import { useTranslation } from "react-i18next";
import { courseIcon } from "../courseCategories";
import { courseName } from "../i18n/content";
import type { CourseMeta } from "../types";
import { Icon } from "./Icon";

interface Props {
  courses: CourseMeta[];
  activeId: string | null;
  onSelect: (id: string) => void;
}

export function CourseSidebar({ courses, activeId, onSelect }: Props) {
  const { t } = useTranslation();
  const [filter, setFilter] = useState("");

  const visible = useMemo(() => {
    const needle = filter.trim().toLowerCase();
    if (!needle) return courses;
    return courses.filter((course) =>
      `${courseName(course)} ${course.code}`.toLowerCase().includes(needle),
    );
  }, [courses, filter]);

  return (
    <aside id="course-sidebar" className="gf-sidebar" aria-label={t("sidebar.aria")}>
      <div className="gf-side-search-wrap">
        <md-outlined-text-field
          class="gf-field"
          label={t("sidebar.filter")}
          value={filter}
          onInput={(event: React.FormEvent<HTMLElement>) =>
            setFilter((event.target as HTMLInputElement).value)
          }
        >
          <span slot="leading-icon">
            <Icon name="search" size={18} />
          </span>
        </md-outlined-text-field>
      </div>
      <div className="gf-side-list">
        {visible.map((course) => (
          <button
            key={course.id}
            type="button"
            className={`gf-side-row${course.id === activeId ? " is-active" : ""}`}
            onClick={() => onSelect(course.id)}
            aria-current={course.id === activeId ? "true" : undefined}
            title={courseName(course)}
          >
            <span className="gf-side-leading" aria-hidden="true">
              <Icon name={courseIcon(course)} size={18} />
            </span>
            <span className="gf-side-row-copy">
              <span className="gf-side-name">{courseName(course)}</span>
              <span className="gf-side-meta">
                {course.code}, {t("sidebar.topicCount", { count: course.topic_count })}
              </span>
            </span>
          </button>
        ))}
        {visible.length === 0 && <p className="gf-empty">{t("sidebar.noMatch")}</p>}
      </div>
    </aside>
  );
}
