# Key Gainer

**The shortcut to skill: one place with the best free courses, playlists and study material, curated by students for students.**

[**Live site: shravanrevanna.me/keygainer**](https://shravanrevanna.me/keygainer/)

Key Gainer is a community-built learning launchpad. Instead of drowning in a thousand tabs of "best course for X", you land on a hand-picked shelf: web dev, Python, Flutter, Java, machine learning, data science, blockchain, productivity, plus first-year engineering notes and coding material. Every card links straight to the resource, with no sign-up and no paywall in between.

## Why it's cool

- **Curated, not crawled.** Every link was picked by people who actually used it, from Google's Python certificate on Coursera to CS50 and Angela Yu's bootcamps.
- **Filter by what you want to learn.** The course catalogue is tag-filtered (programming, Python, art, marketing, management, and more), so you narrow 20+ resources to the five that matter in one click.
- **Fast and static.** Plain HTML/CSS/JS with minified assets and Lottie animations. It's served free from GitHub Pages, and there's no backend to break.
- **Community-run.** Built and maintained by a five-person student team (see the "Team" section on the site), with an Instagram community at [@key_gainer](https://www.instagram.com/key_gainer).

## How it works

```mermaid
flowchart LR
    U[Learner] --> H[index.html<br/>hero + top picks]
    H --> C[courses.html<br/>tag-filtered catalogue]
    H --> J[journal.html<br/>curated websites]
    C -->|one click| R[(External resource:<br/>Coursera, YouTube, Notion, Telegram)]
    J --> R
    subgraph Static assets
      CSS[css/*.min.css]
      JS[js/*.min.js + Lottie]
    end
    H -.-> CSS & JS
```

| Page | What's on it |
| --- | --- |
| `index.html` | Hero, top three picks, community links, team |
| `courses.html` | Full catalogue with category filters |
| `journal.html` | Hand-picked websites and tools |
| `404.html` | Animated not-found page |

## Quickstart

```bash
git clone https://github.com/myselfshravan/keygainer.git
cd keygainer
python3 -m http.server 8000     # then open http://localhost:8000
```

Check the site is healthy (every local `href`/`src` resolves to a file). CI runs this same check on every push and PR:

```bash
python3 scripts/check_site.py
# 4 pages, 85 local references checked, 0 broken
```

## Add a resource

Copy a `<li class="list_courses-card course-card ...">` block in `courses.html`, set the title, author and link, and tag it with `data-groups='["programming"]'` (or any existing category). Open a PR, and CI checks that you didn't break a link.

## Tech stack

HTML5, CSS3 (minified), vanilla JavaScript, [Lottie](https://lottiefiles.com/) animations, Font Awesome and Devicon icons, GitHub Pages hosting, and a GitHub Actions link check.

## Credits

The visual design is built on the **Edison** education template by [Merkulove](https://merkulov.design/), used under its Envato license. That license governs the template's CSS/JS. The curation, content and customisation are Key Gainer's own.
