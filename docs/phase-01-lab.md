# Phase 1 lab — understand before automating

## 1. Set up the service

Follow the README commands. Explain what the virtual environment isolates,
why application and test dependencies are separate, and why we use
`python -m pip` instead of assuming pip belongs to the correct interpreter.

## 2. Inspect the application

Read app/config.py and app/main.py. Run the three curl calls. Change the version
through the environment without modifying application code. Try an invalid
APP_ENV and confirm the server fails on startup. Restore the defaults.

Explain the difference between a health probe and readiness probe, and why
build metadata is useful in smoke testing, incident investigation and rollback.

## 3. Run the tests

```bash
python -m unittest discover -s tests -v
```

Open tests/test_api.py. Add one test of your own for invalid version or commit
metadata. Temporarily change an expected health status to make a test fail,
observe the output, then restore it and make the suite pass.

## 4. Set up Git locally

Run inside the project directory:

```bash
git init -b main
git add .
git diff --cached --stat
git commit -m "Initialize build metadata API and baseline CI"
git status
```

Confirm that .venv and any .env file are ignored. Create a new **empty** GitHub
repository called python-devsecops-cicd-platform when ready; do not initialize
it with a conflicting README. After authenticating to GitHub using your
preferred safe authentication method, connect and push:

```bash
git remote add origin https://github.com/jasanihardik/python-devsecops-cicd-platform.git
git push -u origin main
```

The URL is a proposed destination; the remote is not created by this starter.
Review the Actions tab and inspect the output of each CI step.

## 5. Definition of done

- [ ] I can start the API locally without external infrastructure.
- [ ] I can explain each endpoint and configuration check.
- [ ] All local tests pass.
- [ ] I have committed the starter to a Git branch and reviewed changed files.
- [ ] I understand push vs pull_request triggers.
- [ ] GitHub Actions has passed on my actual repository.
- [ ] I can demonstrate a failing test blocking a PR once required checks are configured.

Do not move to Phase 2 until the foundational steps are understood.
