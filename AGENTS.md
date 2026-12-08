# AGENTS.md

Guidance for coding agents and developers working on this repo. See [README.md](README.md) for what the project is.

## What runs

Two processes, both started from this repo:

| Process | Entry point | Listens on | Role |
|---|---|---|---|
| Chat server | `app.py` (`app:app`) | `127.0.0.1:8000` on Beanstalk | Flask + Flask-SocketIO (`async_mode="threading"`): chatroom, admin pages, session engine |
| Agent manager | `agent_manager.py` | `127.0.0.1:5556` | aiohttp service that runs LLM agents; agents connect back to the chat server over Socket.IO |

The chat server calls the agent manager at `AGENT_MANAGER_URL` (default `http://127.0.0.1:5556`). The agent manager connects agents to `APP_URL` (default `http://127.0.0.1:5555`, the local dev port).

Main code: `session.py` / `engine.py` (session and round logic), `agent.py` (agent behaviour), `config.py` + `config/` (conditions and models), `tasks.py` + `tasks/` (task definitions, prompts, stimuli), `event_log.py` (JSONL session logs).

## Run locally

```
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in values
python run.py          # app.py (port 5555) + agent_manager.py together
```

To run the way production does:

```
gunicorn --workers 1 --threads 400 --bind 127.0.0.1:8000 --timeout 0 app:app
APP_URL=http://127.0.0.1:8000 python agent_manager.py
```

`app.py` reads `FLASK_SECRET_KEY` and `AGENT_TOKEN` with `os.environ[...]` when it is imported, so a missing value crashes gunicorn at startup.

## Deployment: AWS Elastic Beanstalk

Platform: **Python 3.13 running on 64bit Amazon Linux 2023**, behind an Application Load Balancer (HTTPS on 443, HTTP redirects to HTTPS), with the platform's default nginx in front of gunicorn. Beanstalk installs `requirements.txt` and starts the processes in the `Procfile`.

Deployment files in this repo:

- `Procfile`: `web` (gunicorn on `127.0.0.1:8000`, which nginx proxies to) and `agents` (agent manager, with `APP_URL` pointed at 8000). Only `web` receives traffic.
- `.platform/hooks/prebuild/01_log_dir.sh`: creates `/var/app/data/logs`, owned by `webapp`.
- `.ebextensions/01-health-check.config`: sets the load balancer health check to `/health`.

Infrastructure (environment, load balancer, DNS, certificate, alarms) is managed with Terraform in ASC's separate infrastructure repo, not here. Settings applied there override `.ebextensions`.

### Rules that must hold

- **One gunicorn worker on one instance.** Sessions (`SESSIONS`), connected clients and room state live in the web process's memory. Never raise `--workers` or allow the environment to scale above one instance. Use `--threads` for concurrency. Scaling out would need a Socket.IO message queue (e.g. Redis) and shared session state first.
- **Keep `async_mode="threading"`.** The Procfile uses gunicorn's threaded worker, and websockets work through `simple-websocket`. Switching to eventlet or gevent means changing the Procfile, `requirements.txt` and testing websockets again.
- **Keep `/health` public and fast.** The load balancer checks it, and `deploy.sh` reads `active_sessions` from it. Don't put it behind auth.
- **Session logs are research data.** `LOG_DIR` is set in the `Procfile` to `/var/app/data/logs`, outside `/var/app/current`, which Beanstalk replaces on every deploy. If you change the path, change it in both the Procfile and the prebuild hook. Logs survive redeploys but **not instance replacement** (terminating or rebuilding the environment, or managed platform updates that replace the instance). Copy them off the instance before doing either.
- **Redeploying ends running sessions.** Check `/health` for `active_sessions` before deploying.
- **Hooks in `.platform/hooks/` must be executable** (`chmod +x`, committed as mode 755), or Beanstalk skips them.
- **Don't add comments to the `Procfile`.** Keep one `name: command` per line.

### Environment variables

| Variable | Set by | Notes |
|---|---|---|
| `FLASK_SECRET_KEY` | SSM | required at startup |
| `AGENT_TOKEN` | SSM | required at startup; shared by the chat server and the agent manager |
| `ADMIN_PASSWORD` | SSM | `/admin` pages return 503 without it |
| `ADMIN_TOKEN` | SSM | token for the `/start_session`, `/end_round`, `/end_session` routes |
| `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY` | SSM | model providers |
| `SECURE_COOKIES` | Terraform (plain) | `1` behind HTTPS |
| `LOG_DIR` | `Procfile` | see above |
| `APP_URL` | `Procfile` | the agent manager's address for the chat server |

On Beanstalk, secrets come from SSM Parameter Store as `flask-asc-trios-<NAME>` (Terraform maps `flask-asc-trios-SECRET_KEY` to `FLASK_SECRET_KEY`). Locally they come from `.env` via `python-dotenv`. Never commit `.env`.

**Adding a new environment variable:** read it in the code, add it to `.env.example` and the table above, and tell the infrastructure maintainers which SSM parameter or Terraform setting to add. Every SSM parameter Terraform references must exist, or the environment fails to start. Beanstalk only reads SSM values on deploy or restart.

### Testing deployment changes without AWS

The `Dockerfile` uses the same Python 3.13 base and requirements. A quick check before pushing changes to the Procfile, hooks or startup code:

1. Build the image.
2. Run the container as root with `FLASK_SECRET_KEY` and `AGENT_TOKEN` set.
3. Create a `webapp` user and run `.platform/hooks/prebuild/01_log_dir.sh`.
4. Start each `Procfile` command as `webapp`.
5. Confirm that:
   - `GET http://127.0.0.1:8000/health` returns 200;
   - `GET http://127.0.0.1:5556/list` responds;
   - a Socket.IO client connects with `transports=["websocket"]` and `auth={"room": "test"}`;
   - a log file appears in `/var/app/data/logs`.

## Other deployment path

`Dockerfile`, `docker-compose.yml` and `deploy.sh` run the same app on a VM with host nginx, gunicorn on port 5555 and logs in `./data/logs`. They are independent of Beanstalk. If you change gunicorn flags or required environment variables, update both paths.

## Conventions

- Room, session and agent IDs are validated with regexes (`ROOM_PATTERN`, `ID_PATTERN`, `NAME_PATTERN`). Keep them validated before they are used in file paths.
- `requirements.txt` is a full `pip freeze`, including notebook and dev tools. It installs on Beanstalk but makes deploys slow. Trim it only after checking imports.

## Frontend style guide

Every page (landing, chatroom, admin) uses one stylesheet, `static/style/style.css`, and one page shell, `templates/base.html`. Don't add per-page stylesheets or inline `style=` attributes. Add to or reuse the shared classes instead.

- **Templates:** pages extend `base.html`, which provides the `title`, `viewport`, `head` and `content` blocks. Admin pages extend `templates/admin/base.html` (header, navigation and flashed messages) and fill `admin_content`. Chatroom-only `<head>` content (the Socket.IO script and the single-participant layout) is in `templates/_chatroom_head.html`.
- **Design tokens:** colours, radii and fonts are CSS variables in `:root` at the top of the stylesheet. Use `var(--color-...)`, not literal colours. The theme is dark (`--color-bg` near-black, `--color-text` off-white), with `--color-accent` (light blue) for links, input borders, focus rings and primary buttons.
- **Participant colours** are fixed: A blue, B orange, C green (`--color-participant-a/b/c`, Okabe-Ito colour-blind-safe palette). Use `.fromA` / `.fromB` / `.fromC`. Orange and green need dark text.
- **Components** (section 3 of the stylesheet):
  - layout: `.page` (centred column), `.page-title`, `.intro`, `.site-header` and `.site-nav`;
  - cards: `.cards` and `.card` (outlined panel), with `.card-header` and `.card-narrow`;
  - buttons: `.button` (grey default), plus `.button-primary`, `.button-danger` and `.button-small`, grouped in `.button-row`;
  - forms: `.field` wraps each label and input, with `.field-grid`, `.field-wide` and `.field-hint`;
  - tables: `.table` inside `.table-wrap`;
  - alerts: `.alert-info` and `.alert-error`;
  - `.divider`.
- **Chatroom rules** use IDs (`#messages`, `#stimuli` and so on) and keep a fixed desktop layout. The chatroom templates empty the `viewport` block on purpose. Landing and admin pages are responsive down to phone width.
- **Accessibility:** keep visible focus styles, label every input (`<label for>`), and mark the current nav link with `aria-current="page"`.

## Known issues (not yet fixed)

- `app.py`: `/add_agent` and `/stop_agent` reference an undefined `auth_check` (500 error).
- `app.py`: `/list_agents` calls an undefined `require_user` and catches `request.exceptions` instead of `requests.exceptions`.
- `agent_manager.py`: `on_shutdown` gathers `tasks` instead of `jobs`.
