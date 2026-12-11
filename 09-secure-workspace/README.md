# Secure Workspace

A runnable authentication and audit demo with scrypt password hashing, HMAC-signed one-hour bearer tokens, role checks and a browser UI.

## Run
`node app.js` → http://localhost:3009 (Node.js 20+, no dependencies).

## Try it
- Register a local admin and a member with a password of at least 10 characters.
- Login to receive a signed bearer token.
- Load the protected profile endpoint.
- Verify that only an admin can read the audit endpoint.
- Invalid logins and successful access attempts are written to `audit.json`.

## API
- `POST /api/register`, `POST /api/login`
- `GET /api/me`
- `GET /api/admin/audit`

## Security boundary
This is an educational single-process implementation. The demo secret is intentionally local-only; set a high-entropy SESSION_SECRET, use HTTPS, secure cookies, rate limiting, password policy/breach checks, token revocation, CSRF protection and a database before deployment. Self-service admin registration is for local demonstration only and must be removed in a real product.
