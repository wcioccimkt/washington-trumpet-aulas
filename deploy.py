#!/usr/bin/env python3
"""Deploy do site de trompete na Cloudflare (Worker washington-trumpet-aulas).

Usa Workers Static Assets via API (conector Cloudflare): cria a sessão de
upload, envia os arquivos de dist/ e publica a nova versão. Rode antes
`npm run build`. O JWT de upload nasce e morre dentro da chamada do conector.
"""
import base64, hashlib, json, mimetypes, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
SCRIPT = 'washington-trumpet-aulas'

files = {}
for dp, _, names in os.walk(DIST):
    for n in names:
        full = os.path.join(dp, n)
        rel = '/' + os.path.relpath(full, DIST).replace(os.sep, '/')
        data = open(full, 'rb').read()
        b64 = base64.b64encode(data).decode()
        ext = os.path.splitext(n)[1].lstrip('.')
        files[rel] = {
            'b64': b64,
            'size': len(data),
            'hash': hashlib.sha256((b64 + ext).encode()).hexdigest()[:32],
            'type': mimetypes.guess_type(n)[0] or 'application/octet-stream',
        }
if '/index.html' not in files:
    sys.exit('dist/index.html não encontrado — rode npm run build antes.')

code = """
async () => {
  const FILES = %s;
  const manifest = {};
  for (const [path, f] of Object.entries(FILES)) manifest[path] = { hash: f.hash, size: f.size };
  const session = await cloudflare.request({
    method: 'POST',
    path: `/accounts/${accountId}/workers/scripts/%s/assets-upload-session`,
    body: { manifest },
  });
  const { buckets, jwt } = session.result;
  let completion = jwt;
  let uploaded = 0;
  for (const bucket of buckets || []) {
    const form = new FormData();
    for (const hash of bucket) {
      const entry = Object.values(FILES).find((f) => f.hash === hash);
      form.append(hash, new File([entry.b64], hash, { type: entry.type }), hash);
    }
    const up = await cloudflare.request({
      method: 'POST',
      path: `/accounts/${accountId}/workers/assets/upload`,
      query: { base64: true },
      headers: { Authorization: `Bearer ${jwt}` },
      body: form,
    });
    if (up.result && up.result.jwt) completion = up.result.jwt;
    uploaded += bucket.length;
  }
  const meta = {
    assets: { jwt: completion, config: { html_handling: 'auto-trailing-slash', not_found_handling: 'none' } },
    compatibility_date: '2026-12-12',
  };
  const form = new FormData();
  form.append('metadata', new Blob([JSON.stringify(meta)], { type: 'application/json' }));
  const r = await cloudflare.request({
    method: 'PUT',
    path: `/accounts/${accountId}/workers/scripts/%s`,
    body: form,
  });
  return { success: r.success, errors: r.errors, uploaded, total: Object.keys(FILES).length };
}
""" % (json.dumps(files), SCRIPT, SCRIPT)

r = subprocess.run(['/opt/hatch/bin/cloudflare', 'execute', '--arguments-json',
                    json.dumps({'code': code})], capture_output=True, text=True, timeout=300)
print(r.stdout[-600:])
print(r.stderr[-600:], file=sys.stderr)
sys.exit(r.returncode)
