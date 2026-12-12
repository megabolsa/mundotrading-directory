import rawData from '../data/assets.json';

export async function GET({ site }) {
  const baseUrl = site ? site.toString().replace(/\/$/, '') : 'https://mundotrading.net';
  const lastmod = rawData.generatedAt || new Date().toISOString();
  const assets = rawData.assets || [];

  const urls = [
    `<url><loc>${baseUrl}/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>`,
    `<url><loc>${baseUrl}/mercados/ibex-35/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>`,
    `<url><loc>${baseUrl}/mercados/mercado-continuo/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>`,
    `<url><loc>${baseUrl}/mercados/dax-40/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>`,
    ...assets.map(
      (asset) =>
        `<url><loc>${baseUrl}/activo/${asset.slug}/</loc><lastmod>${asset.updatedAt || lastmod}</lastmod><changefreq>daily</changefreq><priority>0.8</priority></url>`
    ),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.join('\n')}
</urlset>`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
}import rawData from '../data/assets.json';

export async function GET({ site }) {
  const baseUrl = site ? site.toString().replace(/\/$/, '') : 'https://mundotrading.net';
  const lastmod = rawData.generatedAt || new Date().toISOString();
  const assets = rawData.assets || [];

  const urls = [
    `<url><loc>${baseUrl}/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>`,
    `<url><loc>${baseUrl}/mercados/ibex-35/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>`,
    `<url><loc>${baseUrl}/mercados/mercado-continuo/</loc><lastmod>${lastmod}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>`,
    ...assets.map(
      (asset) =>
        `<url><loc>${baseUrl}/activo/${asset.slug}/</loc><lastmod>${asset.updatedAt || lastmod}</lastmod><changefreq>daily</changefreq><priority>0.8</priority></url>`
    ),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.join('\n')}
</urlset>`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
}
