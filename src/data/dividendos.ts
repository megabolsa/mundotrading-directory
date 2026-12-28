import rawData from "./assets.json";
import { MERCADOS_SEO, MERCADOS_ORDER, type MarketFilterKey } from "./mercados";

export interface Asset {
  ticker: string;
  slug: string;
  name: string;
  isEtf?: boolean;
  index?: string;
  sector?: string;
  country?: string;
  currency?: string;
  price: number;
  changePercent: number;
  return12m?: number | null;
  marketCap?: number | null;
  dividendYield?: number | null;
  dividendRate?: number | null;
  payoutRatio?: number | null;
  exDividendDate?: string | null;
  dividendDate?: string | null;
  isIbex35?: boolean;
  inContinuo?: boolean;
  isDax40?: boolean;
  isEuroStoxx50?: boolean;
  isCac40?: boolean;
  isFtseMib?: boolean;
  isNasdaq100?: boolean;
  isDowJones30?: boolean;
  isFtse100?: boolean;
}

export type RegionGroup = "ES" | "EU" | "NA" | "OTHER";

export interface CountryInfo {
  code: string;
  slug: string;
  name: string;
  region: RegionGroup;
  regionLabel: string;
}

export interface StockDividendRow {
  slug: string;
  name: string;
  ticker: string;
  country: CountryInfo;
  marketLabel: string;
  sectorLabel: string;
  currency: string;
  price: number;
  dividendYield: number;
  dividendRate: number | null;
  payoutRatio: number | null;
  marketCap: number;
  exDividendDate: string | null;
  dividendDate: string | null;
  isUpcoming: boolean;
  searchBlob: string;
}

export interface CountrySummary {
  code: string;
  slug: string;
  name: string;
  region: RegionGroup;
  regionLabel: string;
  count: number;
  upcomingCount: number;
  medianYield: number | null;
  currencies: string;
  leader: StockDividendRow;
}

export interface DividendDataset {
  totalStocksCount: number;
  stockDivRows: StockDividendRow[];
  rowsByCountrySlug: Map<string, StockDividendRow[]>;
  countrySummaries: CountrySummary[];
  euroCountryCount: number;
  globalMedianYield: number | null;
  upcomingEvents: StockDividendRow[];
  recentEvents: StockDividendRow[];
  generatedAt?: string;
  todayIso: string;
  currentYear: string;
  updatedLabel: string | null;
}

export const CURRENCY_SYMBOLS: Record<string, string> = {
  EUR: "€",
  USD: "$",
  GBP: "£",
  CHF: "CHF",
  GBX: "p"
};

const COUNTRY_META: Record<string, { name: string; region: RegionGroup }> = {
  ES: { name: "España", region: "ES" },
  DE: { name: "Alemania", region: "EU" },
  FR: { name: "Francia", region: "EU" },
  IT: { name: "Italia", region: "EU" },
  GB: { name: "Reino Unido", region: "EU" },
  NL: { name: "Países Bajos", region: "EU" },
  CH: { name: "Suiza", region: "EU" },
  BE: { name: "Bélgica", region: "EU" },
  IE: { name: "Irlanda", region: "EU" },
  LU: { name: "Luxemburgo", region: "EU" },
  AT: { name: "Austria", region: "EU" },
  PT: { name: "Portugal", region: "EU" },
  FI: { name: "Finlandia", region: "EU" },
  SE: { name: "Suecia", region: "EU" },
  DK: { name: "Dinamarca", region: "EU" },
  NO: { name: "Noruega", region: "EU" },
  PL: { name: "Polonia", region: "EU" },
  GR: { name: "Grecia", region: "EU" },
  CZ: { name: "Chequia", region: "EU" },
  HU: { name: "Hungría", region: "EU" },
  US: { name: "Estados Unidos", region: "NA" },
  CA: { name: "Canadá", region: "NA" },
  MX: { name: "México", region: "OTHER" },
  BR: { name: "Brasil", region: "OTHER" },
  JP: { name: "Japón", region: "OTHER" },
  CN: { name: "China", region: "OTHER" },
  AU: { name: "Australia", region: "OTHER" }
};

const REGION_LABELS: Record<RegionGroup, string> = {
  ES: "España",
  EU: "Europa",
  NA: "Norteamérica",
  OTHER: "Internacional"
};

const REGION_ORDER: Record<RegionGroup, number> = {
  ES: 0,
  EU: 1,
  NA: 2,
  OTHER: 3
};

const COUNTRY_ALIASES: Record<string, string> = {
  uk: "GB",
  espana: "ES",
  spain: "ES",
  alemania: "DE",
  germany: "DE",
  francia: "FR",
  france: "FR",
  italia: "IT",
  italy: "IT",
  "reino unido": "GB",
  "united kingdom": "GB",
  "paises bajos": "NL",
  holanda: "NL",
  netherlands: "NL",
  suiza: "CH",
  switzerland: "CH",
  belgica: "BE",
  belgium: "BE",
  irlanda: "IE",
  ireland: "IE",
  luxemburgo: "LU",
  luxembourg: "LU",
  austria: "AT",
  portugal: "PT",
  finlandia: "FI",
  finland: "FI",
  suecia: "SE",
  sweden: "SE",
  dinamarca: "DK",
  denmark: "DK",
  noruega: "NO",
  norway: "NO",
  "estados unidos": "US",
  "united states": "US",
  usa: "US",
  eeuu: "US",
  canada: "CA",
  japon: "JP",
  japan: "JP",
  china: "CN",
  australia: "AU",
  mexico: "MX",
  brasil: "BR",
  brazil: "BR"
};

export const SECTOR_ES: Record<string, string> = {
  "Financial Services": "Servicios Financieros",
  Technology: "Tecnología",
  Healthcare: "Salud y Farmacia",
  Industrials: "Industria",
  "Consumer Cyclical": "Consumo Cíclico",
  "Consumer Defensive": "Consumo Defensivo",
  Energy: "Energía",
  Utilities: "Servicios Públicos",
  "Real Estate": "Inmobiliario",
  "Basic Materials": "Materiales Básicos",
  "Communication Services": "Comunicaciones y Medios"
};

const COUNTRY_EDITORIAL_NOTES: Record<string, string> = {
  ES: "Las acciones españolas cotizan en euros (EUR) y suelen repartir dividendo en uno o varios pagos al año (a cuenta y complementario), con algunos casos de dividendo flexible. Para residentes fiscales en España conviene revisar la retención vigente aplicable a rendimientos del capital mobiliario y distinguir entre pagos ordinarios y extraordinarios.",
  DE: "En Alemania las cotizadas negocian en euros (EUR) y mantienen de forma mayoritaria un único pago anual tras la junta general de accionistas. Si inviertes desde España, conviene revisar la retención en origen alemana y cómo se aplica o solicita la devolución del exceso según el convenio de doble imposición vigente.",
  FR: "El mercado francés opera en euros (EUR) y combina pagos anuales y semestrales, con algunas compañías que ofrecen primas de fidelidad o dividendo en acciones. Antes de invertir conviene comprobar la retención en origen francesa y el tratamiento fiscal aplicable en tu bróker bajo el convenio de doble imposición.",
  IT: "Las empresas italianas cotizan en euros (EUR) y suelen distribuir dividendos anuales o semestrales, con fuerte peso en banca, energía y servicios públicos. Para inversores residentes en España es recomendable comprobar la retención en origen italiana y los posibles trámites de recuperación del exceso.",
  GB: "En Reino Unido las acciones suelen cotizar en libras esterlinas (GBP) o peniques (GBX) y es habitual el reparto semestral o trimestral. Además del riesgo de tipo de cambio frente al euro, conviene diferenciar el tratamiento fiscal de las acciones ordinarias frente a los vehículos inmobiliarios (REIT).",
  NL: "Las compañías con domicilio fiscal en Países Bajos operan en euros (EUR) y suelen combinar pagos anuales y semestrales. Conviene revisar la retención en origen neerlandesa y su compensación en la declaración de la renta conforme al convenio de doble imposición.",
  CH: "En Suiza las compañías negocian en francos suizos (CHF) y habitualmente pagan dividendo una vez al año. Al valorar sus rentabilidades desde la zona euro conviene tener en cuenta tanto el tipo de cambio EUR/CHF como la retención en origen suiza y el coste administrativo de solicitar su devolución.",
  US: "Las acciones estadounidenses cotizan en dólares (USD) y destacan por la tradición de pagos trimestrales regulares. Para inversores desde España influyen el tipo de cambio EUR/USD y el formulario fiscal del bróker para aplicar el convenio de doble imposición sobre dividendos en origen."
};

export function normalizeText(str: string): string {
  return str
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .trim();
}

export function slugifyCountry(str: string): string {
  return (
    normalizeText(str)
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-+|-+$/g, "") || "otros-paises"
  );
}

export function resolveCountry(a: Asset): CountryInfo {
  const raw = (a.country || "").trim();
  if (raw) {
    const upper = raw.toUpperCase();
    const mappedIso = upper === "UK" ? "GB" : upper;
    if (COUNTRY_META[mappedIso]) {
      const meta = COUNTRY_META[mappedIso];
      return {
        code: mappedIso,
        slug: slugifyCountry(meta.name),
        name: meta.name,
        region: meta.region,
        regionLabel: REGION_LABELS[meta.region]
      };
    }
    const aliasIso = COUNTRY_ALIASES[normalizeText(raw)];
    if (aliasIso && COUNTRY_META[aliasIso]) {
      const meta = COUNTRY_META[aliasIso];
      return {
        code: aliasIso,
        slug: slugifyCountry(meta.name),
        name: meta.name,
        region: meta.region,
        regionLabel: REGION_LABELS[meta.region]
      };
    }
    return {
      code: mappedIso.replace(/[^A-Z0-9_-]/g, "") || "OTHER",
      slug: slugifyCountry(raw),
      name: raw,
      region: "OTHER",
      regionLabel: REGION_LABELS.OTHER
    };
  }

  let fallbackIso = "";
  if (a.isIbex35 || a.inContinuo) fallbackIso = "ES";
  else if (a.isDax40) fallbackIso = "DE";
  else if (a.isCac40) fallbackIso = "FR";
  else if (a.isFtseMib) fallbackIso = "IT";
  else if (a.isFtse100) fallbackIso = "GB";
  else if (a.isNasdaq100 || a.isDowJones30) fallbackIso = "US";

  if (fallbackIso && COUNTRY_META[fallbackIso]) {
    const meta = COUNTRY_META[fallbackIso];
    return {
      code: fallbackIso,
      slug: slugifyCountry(meta.name),
      name: meta.name,
      region: meta.region,
      regionLabel: REGION_LABELS[meta.region]
    };
  }

  return {
    code: "ND",
    slug: "otros-paises",
    name: "Otros países",
    region: "OTHER",
    regionLabel: REGION_LABELS.OTHER
  };
}

export function getPrimaryMarketLabel(a: Asset): string {
  for (const slug of MERCADOS_ORDER) {
    const cfg = MERCADOS_SEO[slug];
    if (cfg && a[cfg.filterKey as MarketFilterKey]) {
      return cfg.shortName;
    }
  }
  return a.index || "";
}

export function fmtNum(val: number, decimals = 2): string {
  return val.toLocaleString("es-ES", {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals
  });
}

export function fmtPrice(val: number, cur?: string, decimals = 2): string {
  const code = (cur || "EUR").toUpperCase();
  const sym = CURRENCY_SYMBOLS[code] || code;
  return `${fmtNum(val, decimals)} ${sym}`;
}

export function fmtPct(val: number, withSign = false): string {
  const prefix = withSign && val > 0 ? "+" : "";
  return `${prefix}${fmtNum(val, 2)}%`;
}

export function isValidIsoDate(dateStr: string | null | undefined): dateStr is string {
  return typeof dateStr === "string" && /^\d{4}-\d{2}-\d{2}$/.test(dateStr.trim());
}

export function formatDateEs(dateStr: string | null | undefined): string {
  if (!isValidIsoDate(dateStr)) return "—";
  const [y, m, d] = dateStr.trim().split("-");
  return `${d}/${m}/${y}`;
}

export function getMedian(values: number[]): number | null {
  if (!values.length) return null;
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  return sorted.length % 2 === 0 ? (sorted[mid - 1] + sorted[mid]) / 2 : sorted[mid];
}

export function getPayoutBadgeClass(payout: number | null): string {
  if (payout === null || payout <= 0) return "text-slate-400";
  if (payout <= 60) {
    return "inline-block px-2 py-0.5 rounded-md text-xs font-bold bg-emerald-50 text-emerald-700 border border-emerald-200/80";
  }
  if (payout <= 85) {
    return "inline-block px-2 py-0.5 rounded-md text-xs font-bold bg-amber-50 text-amber-800 border border-amber-200/80";
  }
  return "inline-block px-2 py-0.5 rounded-md text-xs font-bold bg-rose-50 text-rose-700 border border-rose-200/80";
}

export function getCountryEditorialNote(country: CountrySummary): string {
  if (COUNTRY_EDITORIAL_NOTES[country.code]) {
    return COUNTRY_EDITORIAL_NOTES[country.code];
  }
  return `Las acciones de ${country.name} recogidas en este ranking cotizan en ${country.currencies}. Antes de invertir por dividendos conviene revisar la frecuencia habitual de pago de cada compañía, el efecto del tipo de cambio si opera fuera del euro, la retención en origen de ${country.name} y el convenio de doble imposición aplicable.`;
}

function getIsoDateMadrid(date: Date): string {
  const parts = new Intl.DateTimeFormat("es-ES", {
    timeZone: "Europe/Madrid",
    year: "numeric",
    month: "2-digit",
    day: "2-digit"
  }).formatToParts(date);
  const y = parts.find((p) => p.type === "year")?.value || String(date.getUTCFullYear());
  const m = (parts.find((p) => p.type === "month")?.value || String(date.getUTCMonth() + 1)).padStart(2, "0");
  const d = (parts.find((p) => p.type === "day")?.value || String(date.getUTCDate())).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

export function buildDividendDataset(): DividendDataset {
  const allAssets = (rawData.assets || []) as Asset[];
  const generatedAt = rawData.generatedAt || undefined;
  const refDateObj = generatedAt ? new Date(generatedAt) : new Date();
  const validRefDate = Number.isNaN(refDateObj.getTime()) ? new Date() : refDateObj;

  const todayIso = getIsoDateMadrid(validRefDate);
  const currentYear = todayIso.slice(0, 4);
  const updatedLabel = generatedAt
    ? validRefDate.toLocaleString("es-ES", {
        day: "2-digit",
        month: "short",
        year: "numeric",
        timeZone: "Europe/Madrid"
      })
    : null;

  const totalStocksCount = allAssets.filter((a) => !a.isEtf).length;

  const stockDivRows: StockDividendRow[] = allAssets
    .filter(
      (a) =>
        !a.isEtf &&
        typeof a.dividendYield === "number" &&
        Number.isFinite(a.dividendYield) &&
        a.dividendYield > 0
    )
    .map((a) => {
      const country = resolveCountry(a);
      const marketLabel = getPrimaryMarketLabel(a);
      const sectorLabel = a.sector ? SECTOR_ES[a.sector] || a.sector : "";
      const currency = (a.currency || "EUR").toUpperCase();
      const price = Number.isFinite(a.price) ? a.price : 0;
      const dividendYield = Number(a.dividendYield);
      const dividendRate =
        typeof a.dividendRate === "number" && Number.isFinite(a.dividendRate) && a.dividendRate > 0
          ? a.dividendRate
          : null;
      const payoutRatio =
        typeof a.payoutRatio === "number" && Number.isFinite(a.payoutRatio) && a.payoutRatio > 0
          ? a.payoutRatio
          : null;
      const marketCap =
        typeof a.marketCap === "number" && Number.isFinite(a.marketCap) && a.marketCap > 0
          ? a.marketCap
          : 0;
      const exDividendDate = isValidIsoDate(a.exDividendDate) ? a.exDividendDate.trim() : null;
      const dividendDate = isValidIsoDate(a.dividendDate) ? a.dividendDate.trim() : null;
      const isUpcoming = exDividendDate !== null && exDividendDate >= todayIso;
      const searchBlob = normalizeText(
        `${a.name} ${a.ticker} ${country.name} ${marketLabel} ${sectorLabel}`
      );

      return {
        slug: a.slug,
        name: a.name,
        ticker: a.ticker,
        country,
        marketLabel,
        sectorLabel,
        currency,
        price,
        dividendYield,
        dividendRate,
        payoutRatio,
        marketCap,
        exDividendDate,
        dividendDate,
        isUpcoming,
        searchBlob
      };
    })
    .sort((a, b) => b.dividendYield - a.dividendYield || a.name.localeCompare(b.name, "es"));

  const rowsByCountrySlug = new Map<string, StockDividendRow[]>();
  for (const row of stockDivRows) {
    const list = rowsByCountrySlug.get(row.country.slug) || [];
    list.push(row);
    rowsByCountrySlug.set(row.country.slug, list);
  }

  const countrySummaries: CountrySummary[] = Array.from(rowsByCountrySlug.entries())
    .map(([slug, list]) => {
      const info = list[0].country;
      const medianYield = getMedian(list.map((r) => r.dividendYield));
      const currencies = Array.from(new Set(list.map((r) => r.currency))).join(" / ");
      const upcomingCount = list.filter((r) => r.isUpcoming && r.exDividendDate !== null).length;
      return {
        code: info.code,
        slug,
        name: info.name,
        region: info.region,
        regionLabel: info.regionLabel,
        count: list.length,
        upcomingCount,
        medianYield,
        currencies,
        leader: list[0]
      };
    })
    .sort((a, b) => {
      const regDiff = REGION_ORDER[a.region] - REGION_ORDER[b.region];
      if (regDiff !== 0) return regDiff;
      if (b.count !== a.count) return b.count - a.count;
      return a.name.localeCompare(b.name, "es");
    });

  const euroCountryCount = countrySummaries.filter((c) => c.region === "EU").length;
  const globalMedianYield = getMedian(stockDivRows.map((r) => r.dividendYield));

  const upcomingEvents = stockDivRows
    .filter((r) => r.isUpcoming && r.exDividendDate !== null)
    .sort((a, b) => {
      const dComp = (a.exDividendDate || "").localeCompare(b.exDividendDate || "");
      return dComp !== 0 ? dComp : b.dividendYield - a.dividendYield;
    });

  const recentEvents = stockDivRows
    .filter((r) => !r.isUpcoming && r.exDividendDate !== null)
    .sort((a, b) => {
      const dComp = (b.exDividendDate || "").localeCompare(a.exDividendDate || "");
      return dComp !== 0 ? dComp : b.dividendYield - a.dividendYield;
    });

  return {
    totalStocksCount,
    stockDivRows,
    rowsByCountrySlug,
    countrySummaries,
    euroCountryCount,
    globalMedianYield,
    upcomingEvents,
    recentEvents,
    generatedAt,
    todayIso,
    currentYear,
    updatedLabel
  };
}
