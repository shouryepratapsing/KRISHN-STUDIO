# KRISHN STUDIO

A mobile-first creative workspace preview with a Liquid Glass interface.

## Current status

This repository currently hosts a static UI prototype. The composer, model selector, and navigation are interactive UI demonstrations only. Authentication, AI generation, project persistence, and live credits are not connected yet.

## Source

The original single-page app shell is stored as `source/index.html.gz` to keep the repository lightweight. The Pages workflow decompresses it to `index.html` before deployment.

## Local preview

```bash
gzip -dc source/index.html.gz > index.html
```

Then open `index.html` in a browser.
