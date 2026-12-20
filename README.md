# KRISHN STUDIO

A mobile-first creative workspace preview with a Liquid Glass interface.

## Current status

This repository currently hosts a static UI prototype. The composer, model selector, and navigation are interactive UI demonstrations only. Authentication, AI generation, project persistence, and live credits are not connected yet.

## Connectors directory

The Connectors screen lists 20 relevant services available through the connected ChatGPT tool workspace, grouped by use case. The directory is an informational UI only: it does not establish OAuth/API connections from the hosted app.

## Source

The original single-page app shell is stored as `source/index.html.gz`. The Pages workflow decompresses it to `index.html` before deployment.

## Enable hosting

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Open the **Actions** tab and check **Deploy KRISHN STUDIO to GitHub Pages**. The workflow runs automatically on pushes to `main`.

## Local preview

```bash
gzip -dc source/index.html.gz > index.html
```

Then open `index.html` in a browser.
