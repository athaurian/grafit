import i18n from "i18next";
import { initReactI18next } from "react-i18next";
import en from "./locales/en";
import id from "./locales/id";

export const SUPPORTED_LOCALES = ["en", "id"] as const;
export type Locale = (typeof SUPPORTED_LOCALES)[number];

const STORAGE_KEY = "grafit:language";

function baseLanguage(value: string | null | undefined): Locale | null {
  if (!value) return null;
  const base = value.toLowerCase().split(/[-_]/)[0];
  return SUPPORTED_LOCALES.includes(base as Locale) ? (base as Locale) : null;
}

export function localeFromSearch(search: string): Locale | null {
  return baseLanguage(new URLSearchParams(search).get("lang"));
}

function storedLocale(): Locale | null {
  try {
    return baseLanguage(localStorage.getItem(STORAGE_KEY));
  } catch {
    return null;
  }
}

function browserLocale(): Locale | null {
  if (typeof navigator === "undefined") return null;
  return baseLanguage(navigator.language);
}

export function detectLocale(): Locale {
  const fromUrl =
    typeof window === "undefined" ? null : localeFromSearch(window.location.search);
  return fromUrl ?? storedLocale() ?? browserLocale() ?? "en";
}

void i18n.use(initReactI18next).init({
  resources: {
    en: { translation: en },
    id: { translation: id },
  },
  lng: detectLocale(),
  fallbackLng: "en",
  supportedLngs: [...SUPPORTED_LOCALES],
  nonExplicitSupportedLngs: true,
  initAsync: false,
  interpolation: { escapeValue: false },
  returnNull: false,
});

function applyLanguage(locale: string) {
  if (typeof document !== "undefined") {
    document.documentElement.lang = locale;
  }
}

applyLanguage(i18n.language);

i18n.on("languageChanged", (locale) => {
  applyLanguage(locale);
});

export function currentLocale(): Locale {
  return baseLanguage(i18n.resolvedLanguage ?? i18n.language) ?? "en";
}

export function setLocale(
  locale: Locale,
  options: { persist?: boolean; updateUrl?: boolean } = {},
): Promise<unknown> {
  const { persist = true, updateUrl = true } = options;
  if (persist) {
    try {
      localStorage.setItem(STORAGE_KEY, locale);
    } catch {
      // The language still applies for this session.
    }
  }
  if (updateUrl && typeof window !== "undefined") {
    const url = new URL(window.location.href);
    url.searchParams.set("lang", locale);
    window.history.replaceState(window.history.state, "", url);
  }
  return i18n.changeLanguage(locale);
}

export default i18n;
