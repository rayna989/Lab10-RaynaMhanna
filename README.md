# Lab 10 – Jenkins CI/CD Pipeline for a Python Project

**Name:** Rayna Mhanna  **ID:** 202404585

## Files
| File | Purpose |
|---|---|
| `app.py` | `greet(name)` → `Hello, <name> from Rayna Mhanna!` |
| `tests/test_app.py` | unittest test run by pytest |
| `requirements.txt` | flake8, pytest, coverage, bandit |
| `Jenkinsfile_Rayna_Mhanna` | Pipeline: Setup → Lint → Test → Coverage → Security Scan → Deploy |
| `deploy.py` | Local deployment: copies the app to `deploy_target/`, writes `VERSION.txt`, runs a smoke test |
| `.coveragerc`, `pytest.ini` | coverage / pytest configuration |

## Jenkins job
New Item → **Pipeline** named `Python-CI-CD` → Pipeline script from SCM → Git →
`https://github.com/rayna989/Lab10-RaynaMhanna.git`, branch `*/main`,
**Script Path:** `Jenkinsfile_Rayna_Mhanna`.

The Jenkinsfile works on both Linux (`sh`) and Windows (`bat`) Jenkins agents.
