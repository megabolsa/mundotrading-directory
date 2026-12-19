import fs from 'node:fs';
import path from 'node:path';
import type { APIRoute } from 'astro';
import rawData from '../data/assets.json';

export const prerender = true;

interface AssetItem {
  slug?: string;
  updatedAt?: string;
}

interface AssetsPayload {
  generatedAt?: string;
  assets?: AssetItem[];
}

interface SitemapEntry {
  loc: string;
  lastmod?: string;
  changefreq?: 'daily' | 'weekly' | 'monthly' | 'yearly';
  priority?: string;
}

const STATIC_EXTENSIONS = new Set(['.astro', '.md', '.mdx', '.html']);

// Rutas excluidas del sitemap (añade aquí páginas internas o de prueba si las tienes)
const IGNORED_ROUTES = new Set(['/404/', '/500/']);

const LEGAL_PREFIXES = [
  '/aviso-legal/',
  '/privacidad/',
  '/politica-de-privacidad/',
  '/politica-de-cookies/',
  '/cookies/',
  '/terminos/',
];

// Fecha de actualización de la sección de calculadoras (ajusta cuando añadas más)
const CALCULADORAS_LASTMOD = '2026-12-19';

// Rutas confirmadas del sitemap original + índice de calculadoras
// (se aseguran aunque alguna carpeta usara plantilla dinámica)
const KNOWN_CORE_ROUTES = [
  '/',
  '/etfs/',
  '/calculadoras-financieras/',
  '/mercados/ibex-35/',
  '/mercados/mercado-continuo/',
  '/mercados/euro-stoxx-50/',
  '/mercados/cac-40/',
  '/mercados/dax-40/',
  '/mercados/ftse-mib/',
  '/mercados/ftse-100/',
  '/mercados/nasdaq-100/',
  '/mercados/dow-jones/',
];

function escapeXml(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

function normalizeRoute(route: string): string {
  const cleaned = route.replace(/\\/g, '/').replace(/\/+/g, '/').trim();
  if (!cleaned || cleaned === '/') return '/';
  const withLeading = cleaned.startsWith('/') ? cleaned : `/${cleaned}`;
  return withLeading.endsWith('/') ? withLeading : `${withLeading}/`;
}

function discoverStaticRoutes(pagesDir: string): string[] {
  const routes: string[] = [];

  function walk(currentDir: string, relativeDir = ''): void {
    const entries = fs.readdirSync(currentDir, { withFileTypes: true });

    for (const entry of entries) {
      // Ignorar archivos/carpetas privados de Astro (_...) y ocultos (.)
      if (entry.name.startsWith('_') || entry.name.startsWith('.')) continue;

      const fullPath = path.join(currentDir, entry.name);
      const relPath = relativeDir ? `${relativeDir}/${entry.name}` : entry.name;

      if (entry.isDirectory()) {
        // Ignorar endpoints de API y carpetas con parámetros dinámicos ([...])
        if (relPath === 'api' || relPath.startsWith('api/') || entry.name.includes('[')) {
          continue;
        }
        walk(fullPath, relPath);
        continue;
      }

      if (!entry.isFile()) continue;

      // Ignorar plantillas dinámicas como [slug].astro o [...path].astro
      if (entry.name.includes('[')) continue;

      const ext = path.extname(entry.name).toLowerCase();
      if (!STATIC_EXTENSIONS.has(ext)) continue;

      const withoutExt = relPath.slice(0, -ext.length);
      let route: string;

      if (withoutExt === 'index') {
        route = '/';
      } else if (withoutExt.endsWith('/index')) {
        route = `/${withoutExt.slice(0, -'/index'.length)}/`;
      } else {
        route = `/${withoutExt}/`;
      }

      const normalized = normalizeRoute(route);
      if (IGNORED_ROUTES.has(normalized)) continue;

      routes.push(normalized);
    }
  }

  walk(pagesDir);
  return routes;
}

function getMetadata(route: string, marketLastmod: string): Omit<SitemapEntry, 'loc'> {
  if (route === '/') {
    return { lastmod: marketLastmod, changefreq: 'daily', priority: '1.0' };
  }
  if (route === '/etfs/') {
    return { lastmod: marketLastmod, changefreq: 'daily', priority: '0.9' };
  }
  if (route.startsWith('/etfs/')) {
    return { lastmod: marketLastmod, changefreq: 'daily', priority: '0.8' };
  }
  if (route.startsWith('/mercados/')) {
    return { lastmod: marketLastmod, changefreq: 'daily', priority: '0.9' };
  }
  if (route === '/calculadoras-financieras/') {
    return { lastmod: CALCULADORAS_LASTMOD, changefreq: 'weekly', priority: '0.9' };
  }
  if (route.startsWith('/calculadoras-financieras/')) {
    return { lastmod: CALCULADORAS_LASTMOD, changefreq: 'monthly', priority: '0.8' };
  }
  if (LEGAL_PREFIXES.some((prefix) => route === prefix || route.startsWith(prefix))) {
    return { changefreq: 'yearly', priority: '0.3' };
  }
  return { changefreq: 'weekly', priority: '0.7' };
}

function renderUrlTag(entry: SitemapEntry): string {
  const parts = [`<loc>${escapeXml(entry.loc)}</loc>`];
  if (entry.lastmod) parts.push(`<lastmod>${escapeXml(entry.lastmod)}</lastmod>`);
  if (entry.changefreq) parts.push(`<changefreq>${entry.changefreq}</changefreq>`);
  if (entry.priority) parts.push(`<priority>${entry.priority}</priority>`);
  return `  <url>${parts.join('')}</url>`;
}

export const GET: APIRoute = async ({ site }) => {
  const baseUrl = site ? site.toString().replace(/\/+$/, '') : 'https://mundotrading.net';
  const payload = rawData as AssetsPayload;
  const marketLastmod = payload.generatedAt || new Date().toISOString();
  const assets = Array.isArray(payload.assets) ? payload.assets : [];

  const pagesDir = path.resolve(process.cwd(), 'src', 'pages');
  let staticRoutes: string[] = [];

  try {
    if (fs.existsSync(pagesDir)) {
      staticRoutes = discoverStaticRoutes(pagesDir);
    }
  } catch {
    staticRoutes = [];
  }

  const entryMap = new Map<string, SitemapEntry>();

  // 1. Todas las rutas estáticas detectadas automáticamente en src/pages/
  //    (calculadoras, ETFs, mercados y cualquier otra sección nueva)
  for (const route of staticRoutes) {
    const loc = `${baseUrl}${route}`;
    entryMap.set(loc, {
      loc,
      ...getMetadata(route, marketLastmod),
    });
  }

  // 2. Asegurar rutas principales confirmadas (portada, ETFs, mercados e índice de calculadoras)
  for (const route of KNOWN_CORE_ROUTES) {
    const loc = `${baseUrl}${route}`;
    if (!entryMap.has(loc)) {
      entryMap.set(loc, {
        loc,
        ...getMetadata(route, marketLastmod),
      });
    }
  }

  // 3. Rutas dinámicas de activos (/activo/[slug]/) desde src/data/assets.json
  for (const asset of assets) {
    const slug = typeof asset?.slug === 'string' ? asset.slug.replace(/^\/+|\/+$/g, '') : '';
    if (!slug) continue;

    const loc = `${baseUrl}/activo/${slug}/`;
    entryMap.set(loc, {
      loc,
      lastmod: asset.updatedAt || marketLastmod,
      changefreq: 'daily',
      priority: '0.8',
    });
  }

  // Ordenar: portada primero, luego prioridad descendente y orden alfabético
  const entries = Array.from(entryMap.values()).sort((a, b) => {
    if (a.loc === `${baseUrl}/`) return -1;
    if (b.loc === `${baseUrl}/`) return 1;
    const pa = Number(a.priority ?? '0.5');
    const pb = Number(b.priority ?? '0.5');
    if (pa !== pb) return pb - pa;
    return a.loc.localeCompare(b.loc);
  });

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${entries.map(renderUrlTag).join('\n')}
</urlset>`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
};
