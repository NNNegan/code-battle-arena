# Copilot instructions for Code Battle Arena

Keep guidance short, actionable, and specific to this repo.

- Project overview
  - Small Streamlit-based single-process web app.
  - Entry point: `cba_app.py` (renders sidebar navigation and dispatches to `show_admin_page()` or `show_player_page()`).
  - Admin UI: `1_admin.py` — creates/starts challenges and writes challenge data to `datachallenge.json`.
  - Player UI: `2_player.py` — reads `datachallenge.json`, displays the challenge, and accepts player code submissions.

- How to run locally (Windows PowerShell)
  - Ensure Python 3.10+ and Streamlit are installed.
  - From the workspace root run:

    ```powershell
    python -m pip install streamlit
    streamlit run cba_app.py
    ```

- Data flow and persistence
  - Admin saves the challenge by writing a JSON object into `datachallenge.json` at the repository root.
  - The player page expects `datachallenge.json` to exist; otherwise it warns no active challenge.
  - Files are stored in the working directory; there is no database or multi-user coordination — treat `datachallenge.json` as single-source-of-truth for the running instance.

- Coding conventions and patterns to follow
  - Files are small, functional modules that expose a single function: `show_admin_page()` and `show_player_page()`.
  - Keep UI logic inside the Streamlit functions and avoid long-running/blocking operations in the main thread.
  - Use OS-relative paths (the code expects `datachallenge.json` in the app root). For testability, prefer `os.path.join()` when adding paths.
  - When modifying challenge persistence, update both `1_admin.py` (write path) and `2_player.py` (read path).

- Examples and snippets found in repo (use these exact patterns)
  - Admin write pattern:

    with open("datachallenge.json", "w") as f:
        json.dump(challenge, f)

  - Player read pattern:

    if os.path.exists("datachallenge.json"):
        with open("datachallenge.json", "r") as f:
            challenge = json.load(f)

- Tests and CI
  - No tests or CI present. Keep changes minimal and verify by running Streamlit locally.

- Common edits an AI might be asked to do
  - Add validation when reading `datachallenge.json` to handle malformed JSON.
  - Abstract file path into a single constant or helper to avoid duplication between admin and player modules.
  - Add lightweight unit tests (pytest) that mock file reads/writes; place tests in a new `tests/` folder.

- When to ask the maintainer
  - If you need multi-user persistence, confirm whether to introduce a database or simply persist to `data/` folder.
  - If auth or submission grading is required, ask how submissions should be evaluated and stored.

- Files to inspect for context
  - `cba_app.py`, `1_admin.py`, `2_player.py`, `datachallenge.json`

If anything here is unclear or you want more examples (e.g., tests or moving persistence to `data/`), tell me which area to expand.