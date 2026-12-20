# Clerk setup for KRISHN STUDIO

This repository uses a static HTML login page and the Clerk JavaScript SDK. Do not run the Next.js CLI setup for this project.

## 1. Select the existing Clerk Development instance

Use the existing Development instance shown in the Clerk Dashboard. Do not create a second application.

## 2. Add the browser publishable key

Copy the Development instance **Publishable key** into `clerk-config.js`. This key is safe for browser use. Never put the Clerk Secret key in this file or any frontend code.

## 3. Enable sign-in methods in Clerk

In the Development instance, enable:
- Google social connection
- GitHub social connection
- Hugging Face social connection (enable **For all users** and **Enable for sign-up and sign-in**)
- Email address sign-in with email verification code

Hugging Face's provider strategy is configured by the page as `oauth_huggingface`. For the **Development** instance shown in your screenshot, Clerk supplies shared OAuth credentials and redirect URIs; no separate Hugging Face Connected App or HF API token is needed for basic sign-in. Social sign-in also creates new Clerk users when they do not already have an account. The email-code path in this login screen is currently for existing Clerk accounts.

## 4. API server settings

On the API host only, set:
- `CLERK_PUBLISHABLE_KEY`
- `CLERK_SECRET_KEY`

Keep `CLERK_SECRET_KEY` server-side. The browser must never receive it. Add the GitHub Pages origin (including the repository path's actual origin, e.g. `https://shouryepratapsing.github.io`) to `CORS_ORIGINS`.

The API adds `GET /v1/me` to return the signed-in Clerk user ID. It does not yet save a user profile to Neon; no database migration is included.

## 5. Callback URL

For GitHub Pages, the callback page is:
`https://shouryepratapsing.github.io/KRISHN-STUDIO/sso-callback.html`

The Development instance's Hugging Face connection uses Clerk's shared OAuth redirect URI, so do not create a separate Hugging Face app for development. If Clerk asks for your app's allowed origin/redirect URL, use the Pages URL above and your local test URL.

For **Production** later, Clerk requires custom provider credentials: create a Hugging Face Connected App, select the minimum `openid`, `profile`, and `email` scopes, register the redirect URL shown by Clerk, then store the HF Client ID and App Secret in the Clerk Dashboard. Do this only when setting up the production instance.

## 6. Test checklist

- Open `/KRISHN-STUDIO/login.html`.
- Complete Google, GitHub and Hugging Face sign-in.
- Confirm the page returns to `/KRISHN-STUDIO/index.html`.
- Test email code for an existing email account.
- Call `GET /v1/me` with the Clerk session token and confirm it returns a user ID.

The login page remains custom Krishn Studio UI. Clerk's prebuilt sign-in component is not used.
