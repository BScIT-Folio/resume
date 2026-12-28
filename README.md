# Mr Karabo Nhlamulo Magongwa – Resume

Digital resume of a PHP Developer with a BScIT in Software Engineering, based in South Africa (remote / hybrid).

**View it live: https://bscit-folio.github.io/resume/**

The page works on desktop and phone. **Download Resume** saves both the PDF and Word versions.

## What's here

| Path | Purpose |
|---|---|
| `index.html` | The finished page served by GitHub Pages. Generated, so don't edit it by hand. |
| `Mr Karabo Nhlamulo Magongwa Resume.pdf` | The PDF version. Also generated. |
| `resume/content.py` | All the resume text and links. **Edit this file.** |
| `resume/assets/` | The profile photo, fonts and the Word version. |
| `resume/models.py` | Classes for the parts of a resume: `Resume`, `Job`, `School`, `Project` and so on. |
| `resume/rendering.py`, `resume/styles.py` | `HtmlRenderer`, which turns a `Resume` into the page, and its styling. |
| `resume/pdf.py`, `resume/builder.py` | `PdfPrinter` and `SiteBuilder`, which create the PDF and the page. |
| `resume/server.py` | `SiteServer`, for a local preview. |
| `resume/config.py` | `Settings`, read from environment variables. |
| `tests/` | Automated checks. |

## Updating the resume

You need Python 3.13 or newer and Chrome or Edge (used to create the PDF). There are no packages to install.

1. Edit `resume/content.py`, and make the same change in `resume/assets/resume.docx`.
2. Build and check:

   ```
   python -m resume build
   python -m unittest
   ```

3. Preview at http://127.0.0.1:8000 if you like: `python -m resume serve`
4. Commit and push to `main`. GitHub Pages updates within a minute or two.

## Settings

All optional, and set as environment variables.

| Variable | Default | Purpose |
|---|---|---|
| `RESUME_OUTPUT_DIR` | `.` | Folder the site is built into and served from |
| `RESUME_BROWSER` | found automatically | Chromium browser that creates the PDF |
| `HOST` | `127.0.0.1` | Address the preview listens on |
| `PORT` | `8000` | Port the preview listens on |
| `LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING` or `ERROR` |

## Twelve-factor design

| Factor | In this project |
|---|---|
| 1. Codebase | One Git repository, deployed from `main`. |
| 2. Dependencies | Declared in `pyproject.toml`: Python 3.13 and no packages. The PDF also needs Chrome or Edge. |
| 3. Config | Environment variables only, read in `resume/config.py`. |
| 4. Backing services | None. The site has no database or external service. |
| 5. Build, release, run | `build` creates the files, a Git commit is the release, and GitHub Pages or `serve` runs it. |
| 6. Processes | The server keeps no state between requests. |
| 7. Port binding | `serve` is its own web server on `HOST` and `PORT`. |
| 8. Concurrency | More copies can run on other ports. GitHub Pages handles this for the live site. |
| 9. Disposability | Starts quickly and stops cleanly on Ctrl+C or a terminate signal. |
| 10. Dev/prod parity | The preview serves the same files as the live site. |
| 11. Logs | Written to standard output. |
| 12. Admin processes | One-off tasks run from the same code: `python -m resume build`. |

## Contact

- Email: [magongwa.nk@gmail.com](mailto:magongwa.nk@gmail.com)
- LinkedIn: [karabo-devfolio](https://www.linkedin.com/in/karabo-devfolio)
- Portfolio: [portfolio-ashen-three-67.vercel.app](https://portfolio-ashen-three-67.vercel.app/)
- Projects: [projects-nine-brown.vercel.app](https://projects-nine-brown.vercel.app/)
