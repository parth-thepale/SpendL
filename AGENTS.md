# Base44 development notes

- Run the full development stack with `docker compose -f docker-compose.base44.yml up -d`.
- The frontend is served by Vite on host port 3000; the FastAPI service is exposed on host port 8000.
- The frontend API URL and backend CORS origin are derived from `BASE44_PUBLIC_HOST_SUFFIX` at compose startup.
- SQLite data persists in the `backend_data` Docker volume. SQLAlchemy creates tables when the API starts; there is no separate migration step.
- SMTP is optional. Without it, forgot-password requests remain supported but no email is sent.
- Verify locally with `curl http://localhost:3000/` and `curl http://localhost:8000/health`; also send a non-localhost Host header to port 3000 to check preview access.
