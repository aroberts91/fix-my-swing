# FixMySwing

AI-powered golf swing analysis. Upload a video of your swing and receive personalised feedback on your mechanics, broken down by swing phase, along with drills tailored to your specific issues.

## About this project

FixMySwing is a portfolio and learning project. The technical goal is to deepen my Python expertise and demonstrate the kind of work I'd be doing in a Python-focused engineering role, building on a senior background in PHP/Symfony.

The project has been deliberately scoped to exercise a broad slice of the modern Python web and AI stack:

- **Django + Django REST Framework** for the application layer — chosen because Django is the most widely deployed Python web framework and the patterns transfer most directly from Symfony.
- **PostgreSQL** for relational data, with `JSONB` planned for storing structured swing analysis results.
- **Celery + Redis** for background processing — swing analysis takes 10–60 seconds and shouldn't block HTTP requests.
- **MediaPipe / OpenCV** for computer vision: pose estimation, swing phase segmentation, biomechanical feature extraction.
- **LLM integration** for generating coaching feedback from extracted features — a hybrid approach that keeps measurements deterministic while making the language natural.
- **HTMX** for interactive UI without a separate JavaScript framework, demonstrating the Django + HTMX pattern that's increasingly common in modern Python shops.
- **Docker + Docker Compose** for reproducible development, with a published base image (see [python-fixmyswing](https://github.com/<youruser>/python-fixmyswing)) for fast onboarding.
- **uv** for dependency management — the modern, Rust-based replacement for pip/poetry/pyenv.
- **pytest + pytest-django** for testing.

The project is built end-to-end in Python rather than splitting between a Python backend and a separate JavaScript frontend. This is partly a learning choice (focused depth over breadth) and partly a reflection of where the Django ecosystem currently sits — full-stack Python with HTMX is a mature and productive pattern.

## Tech stack

| Layer | Choice | Why |
| --- | --- | --- |
| Web framework | Django 5.2 LTS | Largest Python web ecosystem; patterns transfer from Symfony; LTS support until 2028 |
| API | Django REST Framework | De facto standard for Django APIs |
| Frontend | Django templates + HTMX | Productive full-stack Python; no separate SPA needed |
| Database | PostgreSQL 18 | Best Django integration, JSONB for analysis data, future pgvector support |
| Cache / broker | Redis | Standard pairing with Celery |
| Background jobs | Celery | De facto Python task queue |
| Computer vision | MediaPipe + OpenCV | Mature, free, runs on CPU |
| LLM | Anthropic / OpenAI API | Coaching feedback generation |
| Container runtime | Docker + Compose | Reproducible local dev |
| Dependency management | uv | Modern, fast, lockfile-based |
| Linting / formatting | Ruff | All-in-one, Rust-based, dramatically faster than flake8/black/isort |
| Testing | pytest + pytest-django | Standard Python test stack |

## Prerequisites

- Docker and Docker Compose
- Git
- A terminal (WSL2 if on Windows)

You don't need Python installed locally — everything runs in containers.

## Quickstart

Clone the repo and bootstrap:

```bash
git clone git@github.com:<youruser>/fixmyswing.git
cd fixmyswing
cp .env.example .env    # If .env.example exists; otherwise create .env (see below)
./caddie init
./caddie start
```

Visit http://localhost:8000 to see the homepage.

To create a superuser for the Django admin:

```bash
./manage createsuperuser
```

Then log in at http://localhost:8000/admin/.

## Helper scripts

The project includes several wrapper scripts so you can work with the containerised stack as if everything were running locally. Each is a thin layer over `docker compose`.

### `./manage` — Django commands

Wraps `python manage.py`. Use exactly as you would `manage.py` outside Docker.

```bash
./manage migrate
./manage makemigrations
./manage createsuperuser
./manage shell
./manage startapp <name> apps/<name>
```

### `./uv` — Dependency management

Wraps `uv`. Use exactly as you would `uv` outside Docker.

```bash
./uv add "django>=5.2,<6.0"
./uv add --dev pytest
./uv remove pillow
./uv lock
./uv lock --upgrade
./uv tree
```

`uv add` / `uv remove` automatically updates both `pyproject.toml` and `uv.lock`. Both should be committed.

### `./test` — Run tests

Wraps `pytest`.

```bash
./test
./test apps/swings/tests/
./test -k upload
./test --cov=apps
```

### `./caddie` — Container lifecycle and shell access

For everything else: starting/stopping containers, getting a shell, viewing logs. Run `./caddie help` for the full list. Most-used:

| Command | What it does |
| --- | --- |
| `./caddie init` | First-time setup: pull image, create lockfile, sync deps |
| `./caddie start` | Start all containers |
| `./caddie stop` | Stop containers |
| `./caddie restart` | Stop + start (picks up `.env` changes) |
| `./caddie logs [service]` | Tail container logs (default: `web`) |
| `./caddie shell` | Bash shell inside the web container |
| `./caddie dbshell` | psql shell inside the database |
| `./caddie dbquery <sql>` | Run a one-off SQL query |
| `./caddie reset` | Wipe all runtime state (database, media, venv) |

## Environment variables

For production deployment, `SECRET_KEY` must be replaced with a securely-generated value and `DEBUG` must be `False`.

## Development workflow

### Adding a dependency

```bash
./uv add "package-name>=1.0"
./uv add --dev "dev-package-name"
```

### Running migrations

After changing models:

```bash
./manage makemigrations
./manage migrate
```

### Running tests

```bash
./test
./test apps/swings/tests/
./test -k "test_upload"
```

### Linting and formatting

Ruff handles both:

```bash
./caddie exec ruff check .        # Lint
./caddie exec ruff format .       # Format
./caddie exec ruff check --fix .  # Auto-fix where possible
```

## Status

This project is under active development. Current state:

- [x] Docker development environment
- [x] Django scaffold with split settings
- [x] `core` app with homepage
- [ ] `swings` app with video upload
- [ ] Celery + Redis integration
- [ ] MediaPipe pose extraction
- [ ] Swing phase segmentation
- [ ] Biomechanical feature extraction
- [ ] LLM coaching feedback
- [ ] Drill library and recommendations
- [ ] Frontend polish with HTMX
- [ ] Production deployment configuration
