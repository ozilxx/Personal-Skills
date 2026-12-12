#!/usr/bin/env bash
# Build a standalone Liquid Glass screen into ONE self-contained HTML file,
# using the real kit bundled in this skill (assets/components/liquid-glass, assets/styles.css).
#
# Usage:
#   build-standalone.sh <path/to/App.tsx> <out.html> [--theme light|dark] [--update]
#
# - App.tsx must `export default` a React component. Sibling .tsx/.ts/.css files next to it
#   are copied too, so the screen can be split into several files (import them with './x').
# - Import the kit exactly as the docs say: '@/components/liquid-glass' (index items) or
#   '@/components/liquid-glass/<file>' (everything else).
# - --update replaces the bundled kit with the latest files from GitHub before building.
# - Fonts (Geist, Geist Mono, Cal Sans) are bundled into the HTML, so it looks like the site offline.
set -euo pipefail

APP="${1:?usage: build-standalone.sh <App.tsx> <out.html> [--theme light|dark] [--update]}"
OUT="${2:?usage: build-standalone.sh <App.tsx> <out.html> [--theme light|dark] [--update]}"
shift 2
THEME="light"; UPDATE=0
while [ $# -gt 0 ]; do
  case "$1" in
    --theme) THEME="$2"; shift 2 ;;
    --update) UPDATE=1; shift ;;
    *) echo "unknown option: $1" >&2; exit 1 ;;
  esac
done

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
APP="$(cd "$(dirname "$APP")" && pwd)/$(basename "$APP")"
OUT_DIR="$(mkdir -p "$(dirname "$OUT")" && cd "$(dirname "$OUT")" && pwd)"
OUT="$OUT_DIR/$(basename "$OUT")"
WORK="${LG_WORKDIR:-${TMPDIR:-/tmp}/lg-standalone}"

mkdir -p "$WORK/src/components" "$WORK/src/app"
cd "$WORK"

# 1. The kit, verbatim. Bundled copy by default; GitHub only when asked to update.
rm -rf src/components/liquid-glass
if [ "$UPDATE" = 1 ]; then
  rm -rf .upstream && git clone -q --depth 1 https://github.com/bilalgursen/liquid-glass.git .upstream
  cp -r .upstream/src/components/liquid-glass src/components/
  cp .upstream/src/styles.css src/styles.css
else
  cp -r "$SKILL_DIR/assets/components/liquid-glass" src/components/
  cp "$SKILL_DIR/assets/styles.css" src/styles.css
fi

# 2. The screen.
rm -rf src/app/*
find "$(dirname "$APP")" -maxdepth 1 -type f \( -name '*.tsx' -o -name '*.ts' -o -name '*.css' \) -exec cp {} src/app/ \;
cp "$APP" src/app/App.tsx

# 3. Project files (installed once, reused on later builds).
if [ ! -d node_modules/@ui-sdk/react ]; then
  cat > package.json <<'EOF'
{ "name": "lg-standalone", "private": true, "type": "module" }
EOF
  npm install --silent --no-audit --no-fund \
    react@19 react-dom@19 \
    tailwindcss@4 @tailwindcss/vite@4 \
    @ui-sdk/core@0.1.0-beta.13 @ui-sdk/react@0.1.0-beta.13 \
    @hugeicons/react@1 @hugeicons/core-free-icons@4 \
    @fontsource/geist@5 @fontsource/geist-mono@5 @fontsource/cal-sans@5 \
    vite@8 @vitejs/plugin-react@6 vite-plugin-singlefile@2 \
    typescript @types/react@19 @types/react-dom@19 >/dev/null
fi

cat > vite.config.ts <<'EOF'
import path from 'node:path'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { viteSingleFile } from 'vite-plugin-singlefile'

export default defineConfig({
  plugins: [react(), tailwindcss(), viteSingleFile()],
  resolve: { alias: { '@': path.resolve(__dirname, './src') } },
})
EOF

cat > index.html <<EOF
<!doctype html>
<html lang="en" data-theme="$THEME">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Liquid Glass</title>
  </head>
  <body class="bg-background text-foreground font-sans antialiased">
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
EOF

cat > src/main.tsx <<'EOF'
import '@fontsource/geist/latin-400.css'
import '@fontsource/geist/latin-500.css'
import '@fontsource/geist/latin-600.css'
import '@fontsource/geist-mono/latin-400.css'
import '@fontsource/cal-sans/latin-400.css'
import './styles.css'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './app/App'

createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>)
EOF

# 4. Build and hand back one file.
npx vite build --logLevel error
cp dist/index.html "$OUT"
echo "Built: $OUT ($(du -h "$OUT" | cut -f1))"
