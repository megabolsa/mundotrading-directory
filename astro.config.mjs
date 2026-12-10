import { defineConfig } from 'astro/config';
import tailwind from '@astrojs/tailwind';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://mundotrading.net',
  integrations: [tailwind(), sitemap()],
  output: 'static'
});
