# Career Agent — friend pilot

Free, local-first job-search assistant. No account, API key or database is required for the basic workflow.

## Start in 3 steps

1. Install Python 3.10 or newer from https://www.python.org/downloads/ (on Windows, select **Add Python to PATH** if offered).
2. Download the project ZIP and extract it. If using GitHub, choose Code → Download ZIP.
3. Windows: double-click `start-windows.bat`. macOS: open Terminal in the extracted folder and run `python3 launch.py` (or double-click `start-mac.command` if your Mac permits it). Linux: run `python3 launch.py`.

The first run creates a private virtual environment and downloads Python dependencies from PyPI. It starts a local server and opens the browser automatically; keep the terminal window open while using the app. If it cannot open your browser, copy the printed local URL. Press Ctrl+C to stop the server. Later runs reuse the environment unless dependencies change.

## Use it

- **About you:** enter basic details and optional job preferences. Existing users can import their previously saved JSON file.
- **Your experience:** upload a PDF/DOCX/TXT or answer the guided career interview. Review the drafts, correct the categories, titles, dates and skills, and confirm each true fact. Ask additional follow-ups to uncover missing accomplishments.
- **Find jobs:** explore suggested roles, choose promising targets, and search live employer boards or open wider Google, LinkedIn and Indeed searches. If you find a role elsewhere, paste its title and description to evaluate it. Demo jobs are fictional.
- **Build resume:** select and reorder the evidence relevant to a role. Review and export a one-page PDF. If it is too sparse or too long, change the selected evidence and try again.

**Save career profile** downloads a JSON file. Save before closing or refreshing. Import that file to resume later, and reconfirm facts. Do not upload your personal profile or resumes to GitHub. The application has no server database and does not retain the profile between sessions. External search sites receive the search title/location, not the resume. Search sites may require accounts or display different results.

## Optional: enable AI or broader automated searches

Basic mode is rule-based, not ChatGPT. The model-assisted interview, structured extraction and rewriting require a separately installed compatible model server or a hosted API. Copy `config.example.env` to `config.env`, then set `LLM_BASE_URL` and `LLM_MODEL`. A local model endpoint can be used without paid inference, but hardware and model quality vary. For optional Adzuna search set the app credentials in the same file. Restart the launcher. Hosted models receive the submitted career/job text; do not enable one without understanding its privacy terms and costs. No model or API subscription is bundled.

## Feedback for the pilot

Tell the developer: your major/field, whether you started with a resume, useful suggested roles, missing roles, whether search results were relevant, and whether the final PDF was useful. Do not send personal resume details unless you choose to.

## Limitations

Starter employer boards are limited and may be unavailable or change slugs. Broader search links open third-party websites; the app does not scrape them or rank all results from those sites. The matching score is a heuristic, not hiring probability or an eligibility decision. Resume extraction without AI needs manual cleanup, and AI-generated content must be reviewed. Scanned PDFs are unsupported. No auto-applying, persistent tracking, public hosting, or scheduled alerts yet. See README.md for technical details.
