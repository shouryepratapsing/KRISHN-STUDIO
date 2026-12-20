# KRISHN STUDIO

Mobile-first creative workspace with a Liquid Glass interface.

## Live API

The edge API is deployed at `https://krishn-studio-api.shouryepratapsingh.workers.dev`. The workspace reads `/health` and `/v1/connectors` without a login and uses `/v1/me` after Clerk sign-in. Real Clerk identity verification remains pending until the Clerk issuer/JWKS and Publishable Key are configured.

## Published app

- Workspace: https://shouryepratapsing.github.io/KRISHN-STUDIO/
- Custom Clerk login: https://shouryepratapsing.github.io/KRISHN-STUDIO/login.html
- OAuth callback: https://shouryepratapsing.github.io/KRISHN-STUDIO/sso-callback.html

## Browser configuration

Edit `source/runtime-config.js`:
- `CLERK_PUBLISHABLE_KEY`: public Clerk Publishable Key.
- `API_BASE_URL`: deployed KRISHN STUDIO API origin (HTTPS, no trailing `/v1`).

Never put `CLERK_SECRET_KEY`, `API_ACCESS_TOKEN` or provider API keys in frontend code.

## Clerk Dashboard setup

1. Put the Clerk Publishable Key in `source/runtime-config.js`.
2. Enable Google and GitHub social connections.
3. Enable Hugging Face as an SSO connection; production requires your own Hugging Face Connected App.
4. Enable email sign-in/sign-up with verification codes.
5. Allow origin `https://shouryepratapsing.github.io`.
6. Register callback `https://shouryepratapsing.github.io/KRISHN-STUDIO/sso-callback.html`.

The home page checks the Clerk session. When `API_BASE_URL` is set, it calls authenticated `GET /v1/me` and reads `GET /v1/connectors` for server readiness.

## API security boundary

The browser never receives `API_ACCESS_TOKEN`, `CLERK_SECRET_KEY` or provider credentials. Provider tests/actions remain server-to-server protected until per-user OAuth grants and an encrypted credential vault are implemented. Connector Connect/Disconnect buttons currently maintain a local demo list; they do not authorize accounts at external providers.

## Status

- [x] Custom Clerk login page: Google, GitHub, Hugging Face, email code
- [x] OAuth callback
- [x] Clerk session gate and sign-out
- [x] API user verification client: `GET /v1/me`
- [x] Connector readiness client: `GET /v1/connectors`
- [ ] Add real Clerk Publishable Key to runtime config
- [ ] Deploy API and set `API_BASE_URL`
- [ ] Add Clerk Secret Key and authorized parties to API host
- [ ] Per-user OAuth vault, AI generation, projects and live credits
