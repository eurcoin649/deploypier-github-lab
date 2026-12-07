# DeployPier V1.16 CI LAB repository

Commit the extracted files into a disposable public repository on branch `main`. Do not upload the ZIP itself. Neither project contains dependency bytes, so select **Fetch pinned public registry dependencies before deployment** in DeployPier and enable the build checkbox. Select `services/api` (Node.js) or `services/python` (Python) as root directory. Use a disposable stateless app for automatic deployment and webhooks. No production credentials or data.

Expected `/` JSON: `ok: true`, `revision: 1`, `dependencyOK: true`, `built: true`. `/build` must return `built: true` and `/health` must return HTTP 200. For webhook acceptance, change `const revision=1;` to `const revision=2;` in `services/api/server.mjs`, commit to `main` and verify new SHA and revision. The Python fixture can be updated similarly (`revision=2`).

Packages: public is-number 7.0.0 (npm) and colorama 0.4.6 (PyPI). The npm integrity was cross-checked against public lockfiles (Chromium website and Google Labs design.md); the wheel SHA256 was obtained from https://pypi.org/pypi/colorama/0.4.6/json. The development environment could not resolve registry hosts; live retrieval must be tested on your Windows server. These source files do not contain or redistribute the dependencies themselves.
