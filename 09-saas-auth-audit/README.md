# SaaS Authentication & Audit Starter

A learning example for password hashing, short-lived signed JWTs and recording basic audit events.

**Stack:** Python, FastAPI, Passlib, python-jose

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn passlib[bcrypt] python-jose
export JWT_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
uvicorn app:app --reload
```

## Security warning
This is not production-ready authentication: the user and audit stores are in-memory, the audit endpoint is not access-controlled, and token verification middleware is not implemented. Add secure session lifecycle, rate limiting, account recovery, authorization, persistent audit storage and security tests before deployment.
