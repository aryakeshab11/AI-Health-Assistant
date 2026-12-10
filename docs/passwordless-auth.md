# Local passwordless authentication

The local Compose stack provides Mailpit as a development-only SMTP inbox. It accepts Gmail and iCloud addresses as recipients without requiring a purchased sender domain; messages are captured locally and are not delivered to those inboxes.

1. Copy `.env.example` to `.env`.
2. Replace `AUTH_SECRET_KEY` with a unique random value:
   `python -c "import secrets; print(secrets.token_urlsafe(48))"`
3. Run `docker compose up --build`.
4. Open the frontend at `http://localhost:5173`, API docs at `http://localhost:8000/docs`, and Mailpit at `http://localhost:8025`.
5. `POST /auth/request-code` with `{"email":"you@gmail.com"}`. Read the nine-digit code in Mailpit.
6. `POST /auth/verify-code` with the same email and code. Use the returned bearer access token for protected API requests.

Codes expire after 10 minutes, can be used once, have a five-attempt limit, and can be re-requested once per minute for the same address. A code request returns a generic message to reduce account enumeration. The default local Mailpit service captures mail; it does not deliver it to Gmail or iCloud. For actual delivery, configure a dedicated sender/service and use SMTP settings from environment variables, never checked-in secrets. This first increment exposes backend registration/login API endpoints; a polished frontend login experience remains follow-up work.

Do not deploy the local Mailpit setup or `AUTH_DISABLED=true` as production authentication. Before deployment, configure a strong secret in the hosting secret store, TLS-enabled SMTP delivery, shared persistent database, distributed request throttling, and operational monitoring.
