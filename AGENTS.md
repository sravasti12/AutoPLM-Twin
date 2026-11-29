# AutoPLM Twin development and learning documentation

Follow the user's current phase scope and approval gates. Do not start the next phase, commit, push,
deploy, or create a release/tag without the applicable explicit authorization. Do not spawn additional
agents merely because this file exists.

Learning documentation is part of completion for every approved development phase. Read the current
`docs/learning/DEVELOPMENT_LOG.md` and relevant learning documents before phase work. Update these
alongside README.md and PROJECT_PROGRESS.md before reporting completion:

- PROJECT_LEARNING_GUIDE.md: beginner explanation and study order.
- ARCHITECTURE_DEEP_DIVE.md: actual paths, interfaces, inputs/outputs, dependencies, errors, tests and diagrams.
- DEVELOPMENT_LOG.md: append dated phase entries; preserve historical entries.
- TECHNICAL_DECISIONS.md: observed/proposed decisions, rationale, alternatives, trade-offs and consequences.
- INTERVIEW_PREPARATION.md: source-grounded questions, answers, exercises and learning summaries.

All five files are under `docs/learning/`. Mark each capability as implemented, tested/mocked, planned,
historically verified or externally blocked as appropriate. Cite actual source paths/tests. Do not treat
mocked results as live-provider/database/browser/hosted acceptance or reuse old test counts as new results.
Preserve prior documentation and audit evidence; append corrections explicitly rather than rewriting history.

At phase completion include a separate learning summary: what/why, steps, files, classes/functions, data flow,
prerequisites, 3–5 safe exercises, interview questions and independent explanation goals. Record this summary
in the learning docs as well as providing it to the user. At project closure deliver a source-grounded study
roadmap and a candid implementation/verification handover. Do not invent independent user authorship or
completed learning exercises; development is AI-assisted.

Keep secrets out of all documentation, logs, screenshots and Git. Do not weaken engineering verification,
promotion/review authorization, baseline integrity or least-privilege database boundaries for a demonstration.
