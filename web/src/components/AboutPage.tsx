import { useEffect, useRef } from "react";
import { Trans, useTranslation } from "react-i18next";
import { useDismissLayer } from "./DismissalProvider";
import type { Theme } from "../theme/theme";
import coursevizIcon from "../assets/courseviz.png";
import faviconDarkUrl from "../assets/favicon.svg";
import faviconLightUrl from "../assets/favicon-light.svg";
import { Icon } from "./Icon";
import { FeedbackLink } from "./FeedbackLink";

const CONTRIBUTORS = [
  {
    name: "Hanif Ilham Athaurrahman",
    role: "about.roleLead",
    github: "athaurian",
  },
  {
    name: "Freinta Yemima Mokanne",
    role: "about.roleKombistek",
    github: "raiynarey",
  },
  {
    name: "Aiko Taneisha Najla Adifa",
    role: "about.roleManbis",
    github: "aikotaneishaa",
  },
] as const;

export function AboutPage({
  hidden = false,
  theme,
  onBack,
}: {
  hidden?: boolean;
  theme: Theme;
  onBack: () => void;
}) {
  const { t } = useTranslation();
  const backRef = useRef<HTMLButtonElement>(null);

  useDismissLayer(!hidden, onBack);

  useEffect(() => {
    if (!hidden) backRef.current?.focus();
  }, [hidden]);

  const features = [
    {
      icon: "table-view",
      title: t("about.matrixTitle"),
      text: t("about.matrixText"),
    },
    {
      icon: "account-tree",
      title: t("about.graphTitle"),
      text: t("about.graphText"),
    },
    {
      icon: "palette",
      title: t("about.m3Title"),
      text: t("about.m3Text"),
    },
  ] as const;

  const meaning = [
    {
      term: t("about.meaning.graphite.term"),
      content: t("about.meaning.graphite.text"),
    },
    {
      term: t("about.meaning.graf.term"),
      content: <Trans i18nKey="about.meaning.graf.text" components={{ em: <em /> }} />,
    },
    {
      term: t("about.meaning.graphIt.term"),
      content: t("about.meaning.graphIt.text"),
    },
  ];

  return (
    <div className="gf-scroll" hidden={hidden}>
      <article className="gf-page gf-about">
        <div className="gf-about-nav">
          <button
            ref={backRef}
            type="button"
            className="gf-about-back"
            onClick={onBack}
          >
            <Icon name="arrow-back" size={16} />
            {t("about.back")}
          </button>
          <FeedbackLink />
        </div>
        <div className="gf-about-definition">
          <h1 className="gf-about-name">
            <img
              className="gf-about-mark"
              src={theme === "light" ? faviconLightUrl : faviconDarkUrl}
              alt=""
              width={36}
              height={36}
            />
            Grafit <span className="gf-about-pronunciation">/ˈɡræf.ɪt/</span>
          </h1>
          <p className="gf-about-intro">{t("about.intro")}</p>
          <ul className="gf-bullet-list gf-about-meaning">
            {meaning.map((entry) => (
              <li key={entry.term}>
                <strong>{entry.term}</strong>: {entry.content}
              </li>
            ))}
          </ul>
        </div>

        <section className="gf-about-section" aria-labelledby="about-features-title">
          <h2 id="about-features-title">{t("about.featuresTitle")}</h2>
          <div className="gf-about-grid gf-about-features">
            {features.map((feature, index) => (
              <article
                className="gf-about-card gf-about-feature"
                key={feature.title}
                aria-labelledby={`about-feature-${index}`}
              >
                <span className="gf-about-icon" aria-hidden="true">
                  <Icon name={feature.icon} size={22} />
                </span>
                <h3 id={`about-feature-${index}`}>{feature.title}</h3>
                <p>{feature.text}</p>
              </article>
            ))}
          </div>
        </section>

        <div className="gf-about-grid">
          <section
            className="gf-about-card gf-about-limitations"
            aria-labelledby="about-limitations-title"
          >
            <div className="gf-about-card-heading">
              <span className="gf-about-icon is-warning" aria-hidden="true">
                <Icon name="warning" size={22} />
              </span>
              <h2 id="about-limitations-title">{t("about.limitationsTitle")}</h2>
            </div>
            <ul className="gf-bullet-list">
              <li>{t("about.limitationsPrerequisites")}</li>
              <li>
                {t("about.limitationsRecommendations")}{" "}
                <strong>{t("about.limitationsGuidance")}</strong>
              </li>
              <li>{t("about.limitationsProgress")}</li>
              <li>{t("about.limitationsAffiliation")}</li>
            </ul>
          </section>

          <section
            className="gf-about-card gf-about-contributors"
            aria-labelledby="about-contributors-title"
          >
            <h2 id="about-contributors-title">{t("about.contributorsTitle")}</h2>
            <div className="gf-contributors">
              {CONTRIBUTORS.map((contributor) => (
                <div className="gf-contributor" key={contributor.github}>
                  <img
                    className="gf-contributor-avatar"
                    src={`https://github.com/${contributor.github}.png?size=160`}
                    alt=""
                    width={44}
                    height={44}
                    loading="lazy"
                  />
                  <div className="gf-contributor-copy">
                    <h3>{contributor.name}</h3>
                    <p>{t(contributor.role)}</p>
                  </div>
                  <a
                    className="gf-contributor-github"
                    href={`https://github.com/${contributor.github}`}
                    target="_blank"
                    rel="noreferrer"
                    aria-label={t("about.contributorLink", {
                      name: contributor.name,
                    })}
                    title={t("about.github")}
                  >
                    <Icon name="github" size={20} />
                  </a>
                </div>
              ))}
            </div>
          </section>
        </div>

        <section
          className="gf-about-section gf-about-attributions"
          aria-labelledby="about-attributions-title"
        >
          <h2 id="about-attributions-title">{t("about.attributionsTitle")}</h2>
          <p className="gf-about-attributions-intro">{t("about.attributionsIntro")}</p>
          <a
            className="gf-about-card gf-about-reference"
            href="https://course.csui.dev"
            target="_blank"
            rel="noreferrer"
          >
            <img
              className="gf-about-reference-icon gf-about-reference-icon-courseviz"
              src={coursevizIcon}
              alt=""
              width={40}
              height={40}
            />
            <span className="gf-about-reference-copy">
              <span className="gf-about-reference-name">
                {t("about.referenceCourseviz")}
              </span>
              <span className="gf-about-reference-description">
                {t("about.referenceCoursevizDescription")}
              </span>
            </span>
            <Icon name="arrow-outward" size={18} />
          </a>
          <a
            className="gf-about-card gf-about-reference"
            href="https://algebrica.org"
            target="_blank"
            rel="noreferrer"
          >
            <img
              className="gf-about-reference-icon"
              src="https://algebrica.org/wp-content/themes/algebrica-dev/images/icon-algebrica.svg"
              alt=""
              width={40}
              height={40}
            />
            <span className="gf-about-reference-copy">
              <span className="gf-about-reference-name">
                {t("about.referenceAlgebrica")}
              </span>
              <span className="gf-about-reference-description">
                {t("about.referenceAlgebricaDescription")}
              </span>
            </span>
            <Icon name="arrow-outward" size={18} />
          </a>
          <a
            className="gf-about-card gf-about-reference"
            href="https://obsidian.md"
            target="_blank"
            rel="noreferrer"
          >
            <img
              className="gf-about-reference-icon"
              src="https://obsidian.md/favicon.svg"
              alt=""
              width={40}
              height={40}
            />
            <span className="gf-about-reference-copy">
              <span className="gf-about-reference-name">
                {t("about.referenceObsidian")}
              </span>
              <span className="gf-about-reference-description">
                {t("about.referenceObsidianDescription")}
              </span>
            </span>
            <Icon name="arrow-outward" size={18} />
          </a>
          <a
            className="gf-about-card gf-about-reference"
            href="https://roadmap.sh"
            target="_blank"
            rel="noreferrer"
          >
            <img
              className="gf-about-reference-icon"
              src="https://roadmap.sh/manifest/icon196.png"
              alt=""
              width={196}
              height={196}
            />
            <span className="gf-about-reference-copy">
              <span className="gf-about-reference-name">
                {t("about.referenceRoadmap")}
              </span>
              <span className="gf-about-reference-description">
                {t("about.referenceRoadmapDescription")}
              </span>
            </span>
            <Icon name="arrow-outward" size={18} />
          </a>
        </section>

        <p className="gf-about-fonts">{t("about.fonts")}</p>
      </article>
    </div>
  );
}
