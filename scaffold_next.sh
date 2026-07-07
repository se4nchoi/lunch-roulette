#!/usr/bin/env bash
set -e

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

DEST="$HOME/dev/lunch-roulette"
SRC="/mnt/c/Users/user/Documents/antigravity/joyful-mendel"

echo "==> Creating $DEST"
mkdir -p "$DEST"

echo "==> Copying project files from Windows to WSL native filesystem"
rsync -a --exclude='node_modules' --exclude='.venv' --exclude='*.db' \
  "$SRC/" "$DEST/"

echo "==> Setting up backend venv in WSL native filesystem"
cd "$DEST/backend"
python3 -m venv .venv
source .venv/bin/activate
pip install --quiet -r requirements.txt
cp .env.example .env
echo "Backend ready"

echo "==> Scaffolding Next.js frontend"
# Stash our pre-written src/ files
TEMP=$(mktemp -d)
cp -r "$DEST/frontend/src" "$TEMP/" 2>/dev/null || true
cp "$DEST/frontend/.env.local.example" "$TEMP/" 2>/dev/null || true
rm -rf "$DEST/frontend/src" "$DEST/frontend/.env.local.example"

# Scaffold into the now-empty frontend dir
npx -y create-next-app@latest "$DEST/frontend" \
  --typescript \
  --tailwind \
  --eslint \
  --app \
  --src-dir \
  --import-alias "@/*" \
  --no-turbopack \
  --yes

# Restore our pre-written files (overwrite scaffolded defaults)
cp -r "$TEMP/src/." "$DEST/frontend/src/"
cp "$TEMP/.env.local.example" "$DEST/frontend/"

echo "==> Installing shadcn/ui"
cd "$DEST/frontend"
npx -y shadcn@latest init --defaults --yes 2>/dev/null || true
npx -y shadcn@latest add button card badge skeleton --yes 2>/dev/null || true

echo "==> Creating frontend .env.local"
echo "NEXT_PUBLIC_API_URL=http://localhost:8000/api" > "$DEST/frontend/.env.local"

echo ""
echo "============================================"
echo "All done! Project is at: $DEST"
echo "============================================"
echo ""
echo "  Backend:  cd ~/dev/lunch-roulette/backend && source .venv/bin/activate && uvicorn app.main:app --reload"
echo "  Frontend: cd ~/dev/lunch-roulette/frontend && npm run dev"
