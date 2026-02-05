#!/usr/bin/env python3
"""
Generate static HTML documentation site from hub components.

This script scans the hub repository and generates a searchable HTML site
showing all components with their metadata and documentation.
"""

import json
import yaml
import os
from pathlib import Path
from datetime import datetime


def load_component_config(component_path):
    """Load config.yaml from component folder."""
    config_file = component_path / "config.yaml"
    if not config_file.exists():
        return None
    
    try:
        with open(config_file) as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Error loading {config_file}: {e}")
        return None


def load_readme(component_path):
    """Load README.md from component folder."""
    readme_file = component_path / "README.md"
    if not readme_file.exists():
        return None
    
    try:
        with open(readme_file) as f:
            return f.read()
    except Exception as e:
        print(f"Error loading {readme_file}: {e}")
        return None


def scan_hub_components(hub_path):
    """Scan hub directory and return all components."""
    components = {
        'normalizers': [],
        'postprocessors': [],
        'models': [],
        'pipelines': []
    }
    
    hub_path = Path(hub_path)
    
    for component_type in components.keys():
        type_path = hub_path / component_type
        if not type_path.exists():
            continue
        
        for component_folder in type_path.iterdir():
            if not component_folder.is_dir():
                continue
            
            config = load_component_config(component_folder)
            if not config:
                continue
            
            readme = load_readme(component_folder)
            
            component = {
                'id': component_folder.name,
                'type': component_type,
                'path': str(component_folder.relative_to(hub_path)),
                **config,
                'readme': readme
            }
            components[component_type].append(component)
    
    return components


def generate_html_site(components, output_dir):
    """Generate HTML site from components."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate index.html
    index_html = generate_index_html(components)
    (output_path / "index.html").write_text(index_html)
    
    # Generate CSS
    css = generate_css()
    (output_path / "style.css").write_text(css)
    
    # Generate JavaScript
    js = generate_js()
    (output_path / "search.js").write_text(js)
    
    # Generate data.json for search
    data_json = json.dumps(components, indent=2)
    (output_path / "data.json").write_text(data_json)
    
    # Generate individual component pages
    for component_type, components_list in components.items():
        for comp in components_list:
            comp_html = generate_component_page(comp)
            comp_file = output_path / f"{component_type}_{comp['id']}.html"
            comp_file.write_text(comp_html)
    
    print(f"✓ Generated site in {output_path}")


def generate_index_html(components):
    """Generate main index page."""
    total_comps = sum(len(v) for v in components.values())
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CellMapFlow Hub - Component Registry</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="header">
        <div class="container">
            <h1>🧬 CellMapFlow Hub</h1>
            <p>Community-driven component registry for CellMapFlow inference pipelines</p>
        </div>
    </header>

    <nav class="navbar">
        <div class="container">
            <a href="index.html" class="logo">Hub</a>
            <div class="search-box">
                <input type="text" id="searchInput" placeholder="Search components..." class="search-input">
                <button onclick="performSearch()" class="search-btn">🔍</button>
            </div>
        </div>
    </nav>

    <main class="container">
        <section class="stats">
            <div class="stat-card">
                <h3>{total_comps}</h3>
                <p>Total Components</p>
            </div>
            <div class="stat-card">
                <h3>{len(components['normalizers'])}</h3>
                <p>Normalizers</p>
            </div>
            <div class="stat-card">
                <h3>{len(components['postprocessors'])}</h3>
                <p>Postprocessors</p>
            </div>
            <div class="stat-card">
                <h3>{len(components['models'])}</h3>
                <p>Models</p>
            </div>
            <div class="stat-card">
                <h3>{len(components['pipelines'])}</h3>
                <p>Pipelines</p>
            </div>
        </section>

        <div id="searchResults" style="display:none;" class="search-results">
            <h2>Search Results</h2>
            <div id="resultsContainer"></div>
        </div>

        <div id="componentsView">
            {generate_component_sections(components)}
        </div>
    </main>

    <footer class="footer">
        <div class="container">
            <p>CellMapFlow Hub • Generated {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}</p>
            <p><a href="https://github.com/cellmap/cellmap_flow_hub">View on GitHub</a></p>
        </div>
    </footer>

    <script src="search.js"></script>
</body>
</html>"""


def generate_component_sections(components):
    """Generate HTML sections for each component type."""
    html = ""
    
    type_names = {
        'normalizers': ('📥 Normalizers', 'Input normalization components'),
        'postprocessors': ('📤 Postprocessors', 'Output post-processing components'),
        'models': ('🤖 Models', 'Machine learning models'),
        'pipelines': ('🔄 Pipelines', 'Pre-built pipeline templates')
    }
    
    for comp_type, (title, desc) in type_names.items():
        comps = components.get(comp_type, [])
        if not comps:
            continue
        
        html += f"""
        <section class="component-section">
            <h2>{title}</h2>
            <p class="section-description">{desc}</p>
            <div class="components-grid" id="{comp_type}-grid">
"""
        
        for comp in sorted(comps, key=lambda x: x['name']):
            tags = " ".join([f'<span class="tag">{tag}</span>' for tag in (comp.get('tags', [])[:3])])
            html += f"""
                <div class="component-card" onclick="viewComponent('{comp_type}_{comp['id']}')">
                    <h3>{comp['name']}</h3>
                    <p class="version">v{comp.get('version', '1.0.0')}</p>
                    <p class="description">{comp.get('description', 'No description')}</p>
                    <div class="tags">
                        {tags}
                    </div>
                    <p class="author">By {comp.get('author', 'Unknown')}</p>
                </div>
"""
        
        html += """
            </div>
        </section>
"""
    
    return html


def generate_component_page(component):
    """Generate HTML page for a single component."""
    readme_html = component.get('readme', '').replace('\n', '<br>') if component.get('readme') else '<p>No documentation available</p>'
    tags = " ".join([f'<span class="tag">{tag}</span>' for tag in component.get('tags', [])])
    deps = "<br>".join(component.get('dependencies', []))
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{component['name']} - CellMapFlow Hub</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="header">
        <div class="container">
            <h1>🧬 CellMapFlow Hub</h1>
        </div>
    </header>

    <nav class="navbar">
        <div class="container">
            <a href="index.html" class="logo">← Back</a>
        </div>
    </nav>

    <main class="container">
        <div class="component-detail">
            <h1>{component['name']}</h1>
            
            <div class="component-meta">
                <div class="meta-item">
                    <strong>Version:</strong> {component.get('version', '1.0.0')}
                </div>
                <div class="meta-item">
                    <strong>Author:</strong> {component.get('author', 'Unknown')}
                </div>
                <div class="meta-item">
                    <strong>Type:</strong> {component.get('type', 'unknown')}
                </div>
            </div>

            <p class="description">{component.get('description', '')}</p>

            <div class="tags">
                {tags}
            </div>

            <section class="detail-section">
                <h2>Dependencies</h2>
                <pre><code>{deps if deps else 'None'}</code></pre>
            </section>

            <section class="detail-section">
                <h2>Minimum Requirements</h2>
                <ul>
                    <li>CellMapFlow: {component.get('min_cellmap_flow_version', 'N/A')}</li>
                    <li>Python: {component.get('min_python_version', 'N/A')}</li>
                </ul>
            </section>

            <section class="detail-section">
                <h2>Documentation</h2>
                <div class="readme-content">
                    {readme_html}
                </div>
            </section>

            <section class="detail-section">
                <h2>Installation</h2>
                <pre><code># Add to your pipeline
pip install -r requirements.txt

# Use in CellMapFlow
from cellmap_flow_hub import load_component
component = load_component('{component['type']}', '{component['id']}')</code></pre>
            </section>
        </div>
    </main>

    <footer class="footer">
        <div class="container">
            <p>CellMapFlow Hub • <a href="https://github.com/cellmap/cellmap_flow_hub">View on GitHub</a></p>
        </div>
    </footer>

    <script src="search.js"></script>
</body>
</html>"""


def generate_css():
    """Generate CSS styling."""
    return """/* CellMapFlow Hub Stylesheet - GitHub Dark Theme */

:root {
    --primary: #58a6ff;
    --secondary: #3fb950;
    --warning: #ff8800;
    --dark: #0d1117;
    --light: #f0f6fc;
    --border: #30363d;
    --bg-secondary: #161b22;
    --text-primary: #c9d1d9;
    --text-secondary: #8b949e;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
    line-height: 1.6;
    color: var(--text-primary);
    background: var(--dark);
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Header */
.header {
    background: var(--dark);
    border-bottom: 1px solid var(--border);
    color: var(--light);
    padding: 60px 20px;
    text-align: center;
}

.header h1 {
    font-size: 3em;
    margin-bottom: 10px;
    color: var(--light);
}

.header p {
    font-size: 1.1em;
    opacity: 0.8;
    color: var(--text-secondary);
}

/* Navigation */
.navbar {
    background: var(--dark);
    border-bottom: 1px solid var(--border);
    padding: 15px 0;
    position: sticky;
    top: 0;
    z-index: 100;
}

.navbar .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-weight: bold;
    color: var(--primary);
    text-decoration: none;
}

.search-box {
    display: flex;
    gap: 10px;
}

.search-input {
    padding: 8px 15px;
    border: 1px solid var(--border);
    border-radius: 6px;
    font-size: 1em;
    width: 300px;
    background: var(--bg-secondary);
    color: var(--text-primary);
}

.search-input::placeholder {
    color: var(--text-secondary);
}

.search-btn {
    padding: 8px 20px;
    background: var(--primary);
    color: var(--dark);
    border: 1px solid var(--primary);
    border-radius: 6px;
    cursor: pointer;
    font-weight: 500;
    transition: all 0.2s ease;
}

.search-btn:hover {
    background: #79c0ff;
    border-color: #79c0ff;
}

/* Stats */
.stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 20px;
    margin: 50px 0;
}

.stat-card {
    background: var(--bg-secondary);
    padding: 20px;
    border-radius: 6px;
    border: 1px solid var(--border);
    text-align: center;
    box-shadow: none;
    transition: all 0.2s ease;
}

.stat-card:hover {
    border-color: var(--primary);
    background: #0d1117;
}

.stat-card h3 {
    font-size: 2em;
    color: var(--primary);
    margin-bottom: 8px;
}

.stat-card p {
    color: var(--text-secondary);
    margin: 0;
}

/* Component Sections */
.component-section {
    margin: 40px 0;
}

.component-section h2 {
    font-size: 1.8em;
    margin-bottom: 10px;
    color: var(--light);
    border-bottom: 1px solid var(--border);
    padding-bottom: 10px;
}

.section-description {
    color: var(--text-secondary);
    margin-bottom: 20px;
}

.components-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 20px;
}

/* Component Cards */
.component-card {
    background: var(--bg-secondary);
    border-radius: 6px;
    padding: 20px;
    border: 1px solid var(--border);
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: none;
}

.component-card:hover {
    transform: translateY(-4px);
    border-color: var(--primary);
    background: #0d1117;
}

.component-card h3 {
    color: var(--primary);
    margin-bottom: 8px;
    font-size: 1.1em;
}

.component-card .version {
    font-size: 0.9em;
    color: var(--text-secondary);
    margin-bottom: 10px;
}

.component-card .description {
    color: var(--text-secondary);
    margin-bottom: 15px;
    min-height: 40px;
    font-size: 0.95em;
}

.component-card .author {
    font-size: 0.85em;
    color: var(--text-secondary);
    margin-top: 15px;
    border-top: 1px solid var(--border);
    padding-top: 10px;
}

/* Tags */
.tags {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin: 10px 0;
}

.tag {
    display: inline-block;
    background: rgba(88, 166, 255, 0.1);
    color: var(--primary);
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.85em;
    font-weight: 500;
    border: 1px solid rgba(88, 166, 255, 0.3);
}

/* Search Results */
.search-results {
    background: var(--bg-secondary);
    padding: 30px;
    border-radius: 6px;
    border: 1px solid var(--border);
    margin: 30px 0;
}

.search-results h2 {
    margin-bottom: 20px;
    color: var(--light);
}

/* Component Detail */
.component-detail {
    background: var(--bg-secondary);
    padding: 40px;
    border-radius: 6px;
    border: 1px solid var(--border);
    margin: 30px 0;
}

.component-detail h1 {
    margin-bottom: 20px;
    color: var(--primary);
}

.component-meta {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin: 20px 0;
    padding: 20px;
    background: var(--dark);
    border-radius: 6px;
    border: 1px solid var(--border);
}

.meta-item strong {
    color: var(--primary);
}

.detail-section {
    margin: 30px 0;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border);
}

.detail-section h2 {
    margin-bottom: 15px;
    color: var(--primary);
}

.readme-content {
    color: var(--text-secondary);
    line-height: 1.8;
}

pre {
    background: var(--dark);
    padding: 15px;
    border-radius: 6px;
    overflow-x: auto;
    border: 1px solid var(--border);
}

code {
    font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
    font-size: 0.9em;
    color: #79c0ff;
}

/* Footer */
.footer {
    background: var(--dark);
    color: var(--text-secondary);
    padding: 30px 20px;
    text-align: center;
    margin-top: 50px;
    border-top: 1px solid var(--border);
}

.footer a {
    color: var(--primary);
    text-decoration: none;
}

.footer a:hover {
    text-decoration: underline;
}

/* Responsive */
@media (max-width: 768px) {
    .header h1 {
        font-size: 2em;
    }
    
    .navbar .container {
        flex-direction: column;
        gap: 15px;
    }
    
    .search-input {
        width: 100%;
    }
    
    .components-grid {
        grid-template-columns: 1fr;
    }
    
    .component-detail {
        padding: 20px;
    }
    
    .stats {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 480px) {
    .stats {
        grid-template-columns: 1fr;
    }
}
"""


def generate_js():
    """Generate JavaScript for search functionality."""
    return """// CellMapFlow Hub Search

let allComponents = [];

document.addEventListener('DOMContentLoaded', function() {
    loadComponents();
    
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
    }
});

function loadComponents() {
    fetch('data.json')
        .then(response => response.json())
        .then(data => {
            // Flatten components for search
            for (const type in data) {
                if (Array.isArray(data[type])) {
                    allComponents = allComponents.concat(data[type]);
                }
            }
        })
        .catch(err => console.error('Error loading components:', err));
}

function performSearch() {
    const query = document.getElementById('searchInput').value.toLowerCase().trim();
    
    if (!query) {
        document.getElementById('searchResults').style.display = 'none';
        document.getElementById('componentsView').style.display = 'block';
        return;
    }
    
    const results = allComponents.filter(comp => {
        const text = (
            (comp.name || '') +
            (comp.description || '') +
            (comp.author || '') +
            (comp.tags ? comp.tags.join(' ') : '')
        ).toLowerCase();
        
        return text.includes(query);
    });
    
    displaySearchResults(results, query);
}

function displaySearchResults(results, query) {
    const resultsContainer = document.getElementById('resultsContainer');
    resultsContainer.innerHTML = '';
    
    if (results.length === 0) {
        resultsContainer.innerHTML = `<p>No components found matching "<strong>${query}</strong>"</p>`;
        document.getElementById('searchResults').style.display = 'block';
        document.getElementById('componentsView').style.display = 'none';
        return;
    }
    
    let html = `<p>Found ${results.length} component(s)</p><div class="components-grid">`;
    
    results.forEach(comp => {
        const tags = comp.tags ? comp.tags.slice(0, 3).map(t => `<span class="tag">${t}</span>`).join('') : '';
        html += `
            <div class="component-card" onclick="viewComponent('${comp.type}_${comp.id}')">
                <h3>${comp.name}</h3>
                <p class="version">v${comp.version || '1.0.0'}</p>
                <p class="description">${comp.description || ''}</p>
                <div class="tags">${tags}</div>
                <p class="author">By ${comp.author || 'Unknown'}</p>
            </div>
        `;
    });
    
    html += '</div>';
    resultsContainer.innerHTML = html;
    
    document.getElementById('searchResults').style.display = 'block';
    document.getElementById('componentsView').style.display = 'none';
}

function viewComponent(componentId) {
    window.location.href = `${componentId}.html`;
}
"""


if __name__ == "__main__":
    import sys
    
    hub_path = sys.argv[1] if len(sys.argv) > 1 else "."
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "docs"
    
    print(f"Scanning hub at: {hub_path}")
    components = scan_hub_components(hub_path)
    
    print(f"Found {sum(len(v) for v in components.values())} components")
    print(f"Generating site to: {output_dir}")
    
    generate_html_site(components, output_dir)
    print("✓ Site generation complete!")
