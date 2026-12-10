# MundoTrading.net — Directorio Financiero Automatizado

## Pasos para publicar gratis en Cloudflare Pages

1. Crea una cuenta gratuita en https://github.com y crea un repositorio nuevo llamado `mundotrading-directory`.
2. Descomprime este ZIP y sube todo su contenido al repositorio (en Mac pulsa `Cmd + Shift + .` para ver también la carpeta oculta `.github`).
3. En GitHub, entra en la pestaña **Actions** > **Actualizar datos financieros (MundoTrading)** > **Run workflow** para descargar las cotizaciones reales de los 20 activos.
4. En tu panel de **Cloudflare** > **Workers & Pages** > **Create** > **Pages** > **Connect to Git**, selecciona `mundotrading-directory` con el preset **Astro** (`npm run build` / carpeta `dist`).
5. Una vez veas la web funcionando en `mundotrading-directory.pages.dev`, entra en **Custom domains** dentro de Cloudflare Pages y añade `mundotrading.net`.
