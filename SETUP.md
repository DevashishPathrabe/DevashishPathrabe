# Setup guide

Replace the files in your profile repo (github.com/DevashishPathrabe/DevashishPathrabe)
with everything here. Keep the hidden `.github` folder. Everything lives in the
repo — there is no external website.

## 1. The animated banner

`assets/banner.svg` is a single self-contained animated SVG. It cycles through
all 7 colour themes (Cyberpunk, Synthwave, Aurora, Dracula, Matrix, Vaporwave,
Terminal Amber) on a ~13-second loop, right on your profile. No setup needed —
GitHub renders the animation automatically.

## 2. Daily commits (keeps your graph green)

`.github/workflows/profile.yml` runs daily at 07:31 UTC, refreshes the snake and
3D calendar, and commits under your name. After your first push:

1. **Settings -> Actions -> General -> Workflow permissions** -> choose
   **Read and write permissions** and save.
2. **Actions** tab -> **Update profile artwork** -> **Run workflow** once.

## 3. Pinned project cards (optional)

In `README.md`, find `~/projects` and replace the two placeholders:

```html
<a href="https://github.com/DevashishPathrabe/REPO-NAME">
  <img src="https://github-readme-stats.vercel.app/api/pin/?username=DevashishPathrabe&repo=REPO-NAME&theme=github_dark&hide_border=true" alt="REPO-NAME">
</a>
```

## 4. Spotify now-playing (optional)

Needs your Spotify login once (can't be automated from the repo):
1. Deploy the free app: https://github.com/kittinan/spotify-github-profile
2. Connect Spotify; it gives you a personal URL.
3. Replace the Spotify placeholder in `README.md` with that URL.

---

### Note on themes
All 7 themes live in the banner, which cycles through them automatically. The
other cards (stats, skills, certs) use GitHub's automatic light/dark. There's no
clickable switcher because GitHub strips JavaScript from READMEs — the cycling
banner is how you get every theme onto the profile itself.
