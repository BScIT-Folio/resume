# Mr Karabo Nhlamulo Magongwa – Resume

Digital resume of a PHP Developer with a BScIT in Software Engineering, based in South Africa (remote / hybrid).

**View it live: https://bscit-folio.github.io/resume/**

The page works on desktop and phone. **Download Resume** saves both the PDF and Word versions.

## What's here

| Path | Purpose |
|---|---|
| `index.html` | The finished page served by GitHub Pages. Generated, so don't edit it by hand. |
| `Mr Karabo Nhlamulo Magongwa Resume.pdf` | The PDF version. Also generated. |
| `resume_builder/resume_data.py` | All the resume text and links. **Edit this file.** |
| `resume_builder/assets/` | The profile photo and the Word version. |
| `resume_builder/build.py` | Builds the page and the PDF. |
| `resume_builder/styles.py` | Colours, layout and print styling. |
| `resume_builder/serve.py` | Local preview at http://127.0.0.1:8000. |
| `resume_builder/test_resume.py` | Checks the page against the Word version. |

## Updating the resume

You need Python 3.12 or newer and Edge or Chrome (used to create the PDF). There are no packages to install.

1. Edit `resume_builder/resume_data.py`, and make the same change in `resume_builder/assets/resume.docx`.
2. Build and check:

   ```
   python resume_builder/build.py
   python resume_builder/test_resume.py
   ```

3. Commit and push to `main`. GitHub Pages updates within a minute or two.

## Contact

- Email: [magongwa.nk@gmail.com](mailto:magongwa.nk@gmail.com)
- LinkedIn: [karabo-devfolio](https://www.linkedin.com/in/karabo-devfolio)
- Portfolio: [portfolio-ashen-three-67.vercel.app](https://portfolio-ashen-three-67.vercel.app/)
- Projects: [projects-nine-brown.vercel.app](https://projects-nine-brown.vercel.app/)
