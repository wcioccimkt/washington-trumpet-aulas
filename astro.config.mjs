import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Atualize `site` para o domínio final quando ele estiver definido.
// O sitemap e as URLs canônicas são gerados a partir deste valor.
export default defineConfig({
  site: 'https://washington-trumpet-aulas.clarinsantista.workers.dev',
  integrations: [sitemap()],
  build: { inlineStylesheets: 'auto' },
});
