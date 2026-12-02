# Agent guide
Read README.md and docs/ARCHITECTURE.md first. Keep skills independent and portable. Use original instructions and avoid vendoring unreviewed upstream material. Do not introduce mandatory dependencies, external uploads, remote calls, auto-installs or telemetry. Preserve the user's project and report limitations.

Changes to skills must keep frontmatter valid and reference paths local. Changes to workbuddy packaging must validate both archives. Run `python scripts/validate.py`. For browser changes run the local demo and audit; inspect screenshots and check real interaction. Do not claim unrun tests. Update CHANGELOG and docs when behavior changes. WorkBuddy platform upload is a manual release gate.
