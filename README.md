# Career Agent — local friend pilot v0.2

**New users:** follow [QUICKSTART.md](QUICKSTART.md). Run `start-windows.bat` or `python3 launch.py` (macOS/Linux). The launcher sets up dependencies and opens the browser. No API keys are required for basic mode.

A recreation of a personal career-search workflow: collect verified career evidence, discover related paths, rank jobs, and export a targeted one-page PDF. No personal data from the original user is included.

## Start

Python 3.10+ recommended. In this directory:

```sh
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Visit http://127.0.0.1:8000. The server binds only to localhost. Run tests with `python -m unittest discover -s tests -v`.

## Try it without keys

1. Enter your name, contact details, career goals and graduation year if applicable.
2. Upload a text PDF/DOCX/TXT resume, or answer the eight interview questions. Without an LLM, uploads are broken into literal lines and answers are kept verbatim. Edit, classify and confirm each useful record; remove headers/contact fragments. Add separate facts for each accomplishment. Enter concrete skill names in the skills field. With no existing resume, the guided questions are a starting point. Confirm your answers, then use Ask adaptive follow-up to target missing tools, dates, outcomes or evidence categories. With a configured LLM it can choose a contextual question.
3. Explore roles, add targets, then use demo listings (explicitly fictional), paste a real job description, or search public employer boards.
4. Prepare a master resume (blank target/description) or select a job and tailor. Select/deselect and reorder evidence within sections. Export PDF. If too long, deselect lower-value content; if sparse, add real experience rather than filler.
5. Export a JSON career profile to preserve your evidence. Import requires reconfirmation. No backend database and no browser storage. Refreshing loses unexported work. The Save career profile button is available at every wizard step.

## Optional AI

The LLM adapter uses a Chat Completions-compatible endpoint, and is off by default. Configure the following environment variables in the shell before running `python app.py`:

```sh
export LLM_BASE_URL=http://localhost:11434/v1
export LLM_MODEL=your-installed-model
# Set LLM_API_KEY only if your provider requires it.
```

The example is for a separately installed compatible local model server; no model is bundled. Hosted endpoints can also be used if compatible. When enabled, the server sends resume/interview text and confirmed facts/job descriptions to your configured model. Use a local endpoint for sensitive data; obtain informed consent before exposing this to others. AI extraction requires verbatim supporting excerpts, but that does not guarantee paraphrase accuracy; every field is explicitly confirmed before use. AI rewrites remain proposals until approved. Unconfigured/failed AI falls back to literal extraction and evidence-ranked resumes. Model calls are not needed to fetch or rank jobs. No claim of perfect hallucination prevention.

## Job discovery

- Public job boards: `greenhouse:slug`, `lever:slug`, `ashby:slug`. Find the actual company board slug from its careers page. The prefilled sample slugs are starting points, not a verified live inventory. The wizard also generates broader Google, LinkedIn and Indeed search links from selected roles, location and career level; these links are not fetched or ranked by the application.
- Optional broad US search with Adzuna: set `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` before startup. Register at https://developer.adzuna.com/ and review terms before deploying or redistributing results. Aggregator descriptions may be truncated. This MVP retrieves one result page per query, up to five targets, and up to twelve public boards; it does not search the entire internet or LinkedIn/Indeed. Provider failures and retrieval counts are shown separately.
- Manual job descriptions can be scored without internet or API keys. Demo fixtures are synthetic, never real postings. The score is a transparent keyword/title overlap heuristic with a seniority penalty and graduation-year signal; it is not an ATS result, eligibility determination, or probability. Location is used for Adzuna queries but not hard-filtered for boards. Eligibility and missing requirements need human review. Job opening freshness is determined by providers, not independently verified.

References: https://developers.greenhouse.io/job-board.html ; https://github.com/lever/postings-api ; https://developers.ashbyhq.com/docs/public-job-posting-api ; https://developer.adzuna.com/docs/search

## Files and boundaries

- `engine.py`: extraction/interview, confirmed evidence, career families, provider adapters, relevance scoring, resume planning and PDF generation.
- `app.py`: small standard-library HTTP JSON server, no framework or database.
- `static/`: minimal browser interface; no build system.
- `tests/`: local unit tests with synthetic data and mocked provider response.

This is a local single-user prototype, not a production service. No auth, multi-user isolation, scheduled jobs, mail alerts, duplicate tracking across sessions, automated applications, OCR, or exhaustive job-search coverage. The adaptive follow-up engine is basic: it checks evidence gaps and can optionally use a model; it does not yet maintain a structured multi-turn interview history across sessions. Role suggestions cover a starter taxonomy only. The PDF template is one-column and text-extractable; multilingual fonts, exact visual density and ATS vendor compatibility are not guaranteed. No synthetic filler is used to fill sparse resumes. Before public deployment, add authentication, access controls, consent/retention/deletion controls, encrypted persistence, secure upload processing, request limits, HTTPS, provider licensing and rate limits, and a robust job ingestion scheduler. Do not expose the local development server directly to the internet.

## Next iteration

Improve adaptive follow-up selection and track coverage across career targets; store evidence with provenance and revisions; expand the job taxonomy and sources; distinguish requirements from preferences with evidence-linked qualification checks; add scheduled job ingestion, duplicate detection, alert delivery, and an application tracker. Evaluate with real volunteer users and known job-description/resume pairs before treating scores as meaningful.
