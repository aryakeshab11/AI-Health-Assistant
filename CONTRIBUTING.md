# Contributing to AI-Health-Assistant

Thanks for your interest in contributing to AI-Health-Assistant. This project is still in its early stages, so we especially value thoughtful documentation, clean code, and user-focused improvements.

## Code of conduct

Please read and follow our Code of Conduct(CODE_OF_CONDUCT.md). We expect all contributors to engage respectfully and professionally.

## Ways to contribute

You can help by:

- improving documentation
- identifying and fixing bugs
- adding tests
- suggesting product or UX improvements
- helping with frontend, backend, or AI integration work
- contributing to design, architecture, or research

## Development workflow

1. Fork the repository and create a feature branch.
2. Create or update tests when changing behavior.
3. Keep changes focused and easy to review.
4. Run validation checks before submitting your pull request.
5. Open a PR using the repository template and explain the problem being solved.

## Recommended stack

The project currently targets:

- Backend: Python + FastAPI
- Frontend: React + Vite
- Database: SQLite for early development
- AI integration: OpenAI-compatible API or similar LLM provider

## Local setup

1. Clone the repository.
2. Create a virtual environment for the backend if needed.
3. Install dependencies for the backend and frontend.
4. Start the application using the project’s recommended local development commands.
5. Confirm the app runs before submitting changes.

## Pull request expectations

Your pull request should:

- describe the issue or feature being addressed
- explain what changed and why
- include any relevant tests or validation steps
- avoid unrelated files or scope creep
- follow the project’s coding and documentation standards

## Issue reporting
- Search existing issues before opening a new one.
- Use the provided issue templates (Bug report, Feature request, Question).
- Provide reproducible steps, environment information, and logs where applicable.

## Bug reports
- Fill out the Bug report template in full. Include stack traces and version information.

## Feature requests
- Use the Feature request template and explain the use case and alternatives.

## Pull requests
- Fork the repo and create a feature branch with a descriptive name: `feature/your-feature` or `chore/issue-management`.
- Keep changes small and focused.
- Run tests locally and ensure `pytest` passes.
- Include tests for new behavior where feasible.
- Follow code style: format with `black` and import-sort with `isort`.

## Labels and triage
- New issues are automatically labeled `triage` and receive a short welcome comment.
- The repository uses a stale policy to close inactive issues after 60 days (with a 7-day warning).

## Security
- Do not include secrets, credentials, or personal data in issues or PRs.
- For security vulnerabilities, please contact the maintainers privately.

## Code of Conduct
By participating in this project you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md) if present. Be respectful and kind.
