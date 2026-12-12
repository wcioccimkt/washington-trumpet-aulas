# Washington Ciocci — Aulas de Trompete Online

Site moderno e responsivo em [Astro](https://astro.build), criado a partir do portfólio de Washington Ciocci (https://sites.google.com/view/washingtontrumpet/home), para divulgação de aulas de trompete online.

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

## Deploy na Vercel (gratuito)

Importe este repositório na Vercel. A configuração em `vercel.json` já define framework Astro, comando de build e pasta de saída. Cada push na branch principal gera um novo deploy.

## SEO

- Título, descrição, canonical, Open Graph e Twitter Cards
- Dados estruturados Schema.org (Person, Course, FAQPage, WebSite)
- Sitemap automático (`@astrojs/sitemap`) e `robots.txt`
- HTML semântico, responsivo e rápido (Astro gera HTML estático)

> Ao definir o domínio final, atualize o campo `site` em `astro.config.mjs` e a linha `Sitemap:` em `public/robots.txt`.
