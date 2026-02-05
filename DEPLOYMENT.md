# GitHub Pages Deployment

This directory contains the auto-generated CellMapFlow Hub documentation website.

## How It Works

1. **Automatic Generation**: The GitHub Actions workflow (`.github/workflows/build-docs.yml`) automatically runs on:
   - Every push to `main`
   - Every pull request to `main`

2. **Build Process**:
   - Python script scans all hub components
   - Extracts metadata from `config.yaml` files
   - Pulls documentation from `README.md` files
   - Generates static HTML/CSS/JavaScript site

3. **Deployment**:
   - On merge to `main`: Site is deployed to GitHub Pages
   - Live at: `https://cellmap.github.io/cellmap_flow_hub/`

4. **Pull Requests**:
   - Build artifact is uploaded and linked in PR comments
   - Allows preview before merge

## Local Testing

Generate the site locally:

```bash
python scripts/generate_site.py . docs
```

Then open `docs/index.html` in a browser.

## Files Generated

- `index.html` - Main hub page with component browser and stats
- `style.css` - All styling
- `search.js` - Client-side search functionality
- `data.json` - Component metadata for search
- `{type}_{component_id}.html` - Individual component detail pages

## Configuration

GitHub Pages settings (Repository Settings → Pages):
- Source: Deploy from a branch
- Branch: `gh-pages`
- Folder: `/ (root)`

The workflow automatically creates and updates the `gh-pages` branch.

## Adding Components

1. Create a new folder in appropriate category (normalizers, postprocessors, etc.)
2. Add `config.yaml`, `README.md`, `requirements.txt`, and implementation files
3. Push to `main` (or PR)
4. Workflow automatically regenerates site with your component
5. Site deploys on merge

See `HUB_STRUCTURE.md` for detailed component format.
