# 🌷 valentinachavez/portfolio.git

`GitHub Pages` -> [valentinachavez.github.io/portfolio](https://valentinachavez.github.io/portfolio)

## 📜 README.md

This is the GitHub repository for [valentinachavez.github.io/portfolio](https://valentinachavez.github.io/portfolio), Valentina Chavez's art portfolio website, which is hosted via [GitHub Pages](https://pages.github.com/).

## 🛠️ How the site works

Plain HTML and CSS, no frameworks. Each page is a folder with an `index.html` in it:

| File | What it is |
| --- | --- |
| `index.html` | Home page ("Work"), the four cover images |
| `paintings/`, `paper-pulp/`, `works-on-paper-and-prints/`, `nikon-coolpix-4600/` | Gallery pages |
| `about/`, `contact/` | About (bio + CV) and Contact pages |
| `style.css` | The look of every page: fonts, colors, spacing |
| `site.js` | The lightbox and the phone menu button |
| `images/` | Original artwork files (not shown directly; too big) |
| `images/web/` | Smaller copies the site actually shows, made by `make-web-images.py` |
| `images/covers/` | The cropped 16:9 cover images on the home page |

**Adding artwork:** put the original in its `images/<section>/` folder, run `python make-web-images.py`, and paste the line it prints for that image into the gallery page, wherever it should appear.

**Editing text:** the bio and CV are written directly in `about/index.html`. The sidebar menu is copied into every page, so a menu change has to be made in each `index.html`.

**Previewing locally:** run `python -m http.server` in this folder and open <http://localhost:8000>.
