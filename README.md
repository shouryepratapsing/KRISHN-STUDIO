# KRISHN STUDIO

A mobile-first creative workspace preview with a Liquid Glass interface.

## Login

The custom KRISHN STUDIO login page is published at:

`https://shouryepratapsing.github.io/KRISHN-STUDIO/login.html`

It preserves the uploaded custom HTML/CSS design and adds Google, GitHub, Hugging Face, and email verification-code sign-in through Clerk. The OAuth callback page is `/sso-callback.html`. The homepage remains `index.html` and is not replaced.

### Clerk setup required before sign-in can work

1. In Clerk Dashboard, create/select the application and copy its **Publishable key**.
2. Replace `pk_test_REPLACE_WITH_YOUR_CLERK_PUBLISHABLE_KEY` in both `source/login.html.gz.b64` and `source/sso-callback.html.gz.b64) after decompressing them, then re-compress/base64 them—or edit the generated HTML before publishing.
3. In the Clerk development instance, enable Google and GitHub under Social connections. Enable Hugging Face under SSO connections (Clerk uses shared development credentials).
4. Enable email address sign-up and sign-in with email verification codes.
5. Add `https://shouryepratapsing.github.io` as an allowed origin in Clerk's instance settings.
6. Add the Clerk **Secret key** to the API host as `CLERK_SECRET_KEY`. Never add the secret key to this repository or frontend.
7. Add `CLERK_AUTHORIZED_PARTIES=https://shouryepratapsing.github.io` to the API host.

For production Hugging Face login, create a Hugging Face Connected App and configure its Client ID and App Secret in Clerk. Development uses shared OAuth credentials.

### Local preview

The original app shell stays at `source/index.html.gz`. Login and callback sources are gzip-compressed and base64-encoded text files. The Pages workflow decodes them into `login.html` and `sso-callback.html`.

## Current status

This is a static UI prototype. Authentication requires the Clerk publishable key, dashboard provider settings, and API Secret Key setup described above. API backend user-token verification is developed in the separate `KRISHN-STUDIO-API` repository.
