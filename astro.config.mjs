import { defineConfig } from 'astro/config';
import tailwind from '@astrojs/tailwind';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://mundotrading.net',
  integrations: [
    tailwind(),
    sitemap({
      filter: (page) => !page.includes('/404')
    })
  ],
  output: 'static'
});
