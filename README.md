# Washington Ciocci — Aulas de Trompete Online

Site moderno e responsivo em [Astro](https://astro.build), criado  para divulgação de aulas de trompete online.

## Como rodar localmente

```bash
npm install
npm run dev
```

## Build

```bash
npm run build
```

O resultado fica em `dist/`.

## Deploy na Cloudflare (Workers, gratuito)

```bash
npx wrangler login
npm run deploy:cloudflare
```

A configuração está em `wrangler.jsonc` (assets estáticos da pasta `dist`).
Sem login do Wrangler, `python3 deploy.py` publica o `dist/` via API da Cloudflare (Workers Static Assets).


## SEO

- Título, descrição, canonical, Open Graph e Twitter Cards
- Dados estruturados Schema.org (Person, Course, FAQPage, WebSite)
- Sitemap automático (`@astrojs/sitemap`) e `robots.txt`
- HTML semântico, responsivo e rápido (Astro gera HTML estático)

> Endereço atual: https://washington-trumpet-aulas.clarinsantista.workers.dev (Cloudflare). Ao definir um domínio final, atualize o campo `site` em `astro.config.mjs` e a linha `Sitemap:` em `public/robots.txt`.

## PWA (aplicativo instalável)

`public/manifest.webmanifest` + ícones em `public/icons/` (gerados por
`scripts/generate-pwa-icons.py`), service worker seguro em `public/sw.js`
(só arquivos estáticos em cache; navegação network-first; nunca POST/API) e
botão discreto "Instalar aplicativo" em `public/pwa.js` (Android via
`beforeinstallprompt`; iPhone com instrução dispensável).
