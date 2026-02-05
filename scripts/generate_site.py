#!/usr/bin/env python3
"""
Generate static HTML documentation site from hub components.
Matches the CellMapFlow Pipeline Builder interface design.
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
    """Generate main index page matching pipeline builder layout."""
    total_comps = sum(len(v) for v in components.values())
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CellMapFlow Hub - Component Registry</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet" />
    <link rel="stylesheet" href="style.css">
</head>
<body class="bg-dark text-light">
    <!-- GitHub Style Header -->
    <div class="app-header">
        <div class="app-logo">
            <img src="https://raw.githubusercontent.com/janelia-cellmap/cellmap-flow/refs/heads/main/img/CMFLOW_dark.png"
                alt="CellMap Flow Hub" />
            <span style="margin-left: 12px; font-size: 16px; font-weight: 500;">Hub</span>
        </div>
        <div class="app-actions">
            <div style="display: flex; gap: 12px; align-items: center;">
                <input type="text" id="searchInput" placeholder="Search components..." class="search-input">
                <button onclick="performSearch()" class="action-btn">🔍</button>
            </div>
        </div>
    </div>

    <div class="content-area">
        <div class="main-content">
            <!-- Stats Section -->
            <div class="stats-section">
                <div class="stat-item">
                    <div class="stat-number">{total_comps}</div>
                    <div class="stat-label">Components</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">{len(components['normalizers'])}</div>
                    <div class="stat-label">Normalizers</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">{len(components['postprocessors'])}</div>
                    <div class="stat-label">Postprocessors</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">{len(components['models'])}</div>
                    <div class="stat-label">Models</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">{len(components['pipelines'])}</div>
                    <div class="stat-label">Pipelines</div>
                </div>
            </div>

            <div id="searchResults" style="display:none;" class="search-results-container">
                <h2 style="margin-bottom: 20px;">Search Results</h2>
                <div id="resultsContainer" class="components-list"></div>
            </div>

            <div id="componentsView">
                {generate_component_sections(components)}
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="search.js"></script>
</body>
</html>"""


def generate_component_sections(components):
    """Generate HTML sections for each component type."""
    html = ""
    
    type_info = {
        'normalizers': ('📥 Normalizers', 'Input normalization components'),
        'postprocessors': ('📤 Postprocessors', 'Output post-processing components'),
        'models': ('🤖 Models', 'Machine learning models'),
        'pipelines': ('🔄 Pipelines', 'Pre-built pipeline templates')
    }
    
    for comp_type, (title, desc) in type_info.items():
        comps = components.get(comp_type, [])
        if not comps:
            continue
        
        html += f"""
    <div class="component-section">
        <div class="section-header">
            <h2>{title}</h2>
            <p class="section-desc">{desc}</p>
        </div>
        <div class="components-list" id="{comp_type}-grid">
"""
        
        for comp in sorted(comps, key=lambda x: x['name']):
            tags_html = " ".join([f'<span class="component-tag">{tag}</span>' for tag in (comp.get('tags', [])[:2])])
            html += f"""            <div class="component-item" onclick="viewComponent('{comp_type}_{comp['id']}')">
                <div class="component-header">
                    <h3>{comp['name']}</h3>
                    <span class="component-version">v{comp.get('version', '1.0.0')}</span>
                </div>
                <p class="component-description">{comp.get('description', 'No description')}</p>
                <div class="component-footer">
                    <div class="component-tags">{tags_html}</div>
                    <div class="component-author">By {comp.get('author', 'Unknown')}</div>
                </div>
            </div>
"""
        
        html += """        </div>
    </div>
"""
    
    return html


def generate_component_page(component):
    """Generate HTML page for a single component."""
    readme_html = component.get('readme', '').replace('\n', '<br>') if component.get('readme') else '<p>No documentation available</p>'
    tags = " ".join([f'<span class="component-tag">{tag}</span>' for tag in component.get('tags', [])])
    deps = "<br>".join(component.get('dependencies', []))
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{component['name']} - CellMapFlow Hub</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet" />
    <link rel="stylesheet" href="style.css">
</head>
<body class="bg-dark text-light">
    <!-- GitHub Style Header -->
    <div class="app-header">
        <div class="app-logo">
            <img src="https://raw.githubusercontent.com/janelia-cellmap/cellmap-flow/refs/heads/main/img/CMFLOW_dark.png"
                alt="CellMap Flow Hub" />
            <span style="margin-left: 12px; font-size: 16px; font-weight: 500;">Hub</span>
        </div>
        <div class="app-actions">
            <button class="action-btn" onclick="window.history.back()">← Back</button>
        </div>
    </div>

    <div class="content-area">
        <div class="main-content">
            <div class="component-detail-container">
                <div class="component-detail-header">
                    <h1>{component['name']}</h1>
                    <span class="badge bg-info">{component.get('type', 'unknown')}</span>
                </div>

                <div class="detail-card">
                    <div class="detail-row">
                        <strong>Version:</strong> {component.get('version', '1.0.0')}
                    </div>
                    <div class="detail-row">
                        <strong>Author:</strong> {component.get('author', 'Unknown')}
                    </div>
                    <div class="detail-row">
                        <strong>Type:</strong> {component.get('type', 'unknown')}
                    </div>
                </div>

                <p class="component-description-full">{component.get('description', '')}</p>

                <div class="detail-tags">
                    {tags}
                </div>

                <div class="detail-section">
                    <h3>Dependencies</h3>
                    <div class="detail-content">
                        <code>{deps if deps else 'None'}</code>
                    </div>
                </div>

                <div class="detail-section">
                    <h3>Minimum Requirements</h3>
                    <div class="detail-content">
                        <ul style="margin: 0;">
                            <li>CellMapFlow: {component.get('min_cellmap_flow_version', 'N/A')}</li>
                            <li>Python: {component.get('min_python_version', 'N/A')}</li>
                        </ul>
                    </div>
                </div>

                <div class="detail-section">
                    <h3>Documentation</h3>
                    <div class="readme-content">
                        {readme_html}
                    </div>
                </div>

                <div class="detail-section">
                    <h3>Installation</h3>
                    <div class="detail-content">
                        <pre><code># Add to your pipeline
pip install -r requirements.txt

# Use in CellMapFlow
from cellmap_flow_hub import load_component
component = load_component('{component['type']}', '{component['id']}')</code></pre>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="search.js"></script>
</body>
</html>"""


def generate_css():
    """Generate CSS styling matching pipeline builder."""
    return """/* CellMapFlow Hub - Pipeline Builder Style */

:root {
    --primary: #58a6ff;
    --success: #238636;
    --dark: #0d1117;
    --dark-secondary: #161b22;
    --dark-tertiary: #1c2128;
    --text: #c9d1d9;
    --text-secondary: #8b949e;
    --border: #30363d;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: var(--dark);
    color: var(--text);
    height: 100%;
}

body {
    display: flex;
    flex-direction: column;
}

/* Header */
.app-header {
    background: var(--dark);
    border-bottom: 1px solid var(--border);
    padding: 12px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 32px;
}

.app-logo {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-shrink: 0;
}

.app-logo img {
    max-height: 32px;
    width: auto;
}

.app-actions {
    display: flex;
    gap: 12px;
    align-items: center;
    flex: 1;
    justify-content: flex-end;
}

.search-input {
    padding: 8px 12px;
    background: var(--dark-secondary);
    border: 1px solid var(--border);
    border-radius: 6px;
    color: var(--text);
    font-size: 14px;
    width: 250px;
}

.search-input::placeholder {
    color: var(--text-secondary);
}

.action-btn {
    background: transparent;
    color: var(--text);
    border: 1px solid var(--border);
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s ease;
    white-space: nowrap;
}

.action-btn:hover {
    background: var(--dark-secondary);
    border-color: var(--text-secondary);
    color: #f0f6fc;
}

.action-btn.primary {
    background: var(--success);
    border-color: #2ea043;
    color: #fff;
}

.action-btn.primary:hover {
    background: #2ea043;
    border-color: #3fb950;
}

/* Content Area */
.content-area {
    display: flex;
    flex: 1;
    overflow: hidden;
}

.main-content {
    flex: 1;
    overflow-y: auto;
    overflow-x: hidden;
    padding: 24px;
    background: var(--dark);
}

/* Stats Section */
.stats-section {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
    gap: 16px;
    margin-bottom: 32px;
}

.stat-item {
    background: var(--dark-secondary);
    border: 1px solid var(--border);
    padding: 16px;
    border-radius: 6px;
    text-align: center;
    transition: all 0.2s ease;
}

.stat-item:hover {
    border-color: var(--primary);
    background: var(--dark-tertiary);
}

.stat-number {
    font-size: 28px;
    font-weight: bold;
    color: var(--primary);
    margin-bottom: 8px;
}

.stat-label {
    font-size: 12px;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Component Sections */
.component-section {
    margin-bottom: 40px;
}

.section-header {
    margin-bottom: 16px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 12px;
}

.section-header h2 {
    font-size: 18px;
    font-weight: 600;
    margin: 0 0 4px 0;
}

.section-desc {
    font-size: 13px;
    color: var(--text-secondary);
    margin: 0;
}

/* Components List */
.components-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 12px;
}

/* Component Item */
.component-item {
    background: var(--dark-secondary);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 16px;
    cursor: pointer;
    transition: all 0.2s ease;
    display: flex;
    flex-direction: column;
}

.component-item:hover {
    border-color: var(--primary);
    background: var(--dark-tertiary);
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
}

.component-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 8px;
}

.component-header h3 {
    font-size: 14px;
    font-weight: 600;
    color: var(--primary);
    margin: 0;
}

.component-version {
    font-size: 12px;
    color: var(--text-secondary);
    background: var(--dark);
    padding: 2px 6px;
    border-radius: 3px;
}

.component-description {
    font-size: 12px;
    color: var(--text-secondary);
    margin: 0 0 12px 0;
    flex-grow: 1;
}

.component-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.component-tags {
    display: flex;
    gap: 4px;
    flex-wrap: wrap;
}

.component-tag {
    font-size: 11px;
    background: rgba(88, 166, 255, 0.1);
    color: var(--primary);
    padding: 2px 6px;
    border-radius: 3px;
    border: 1px solid rgba(88, 166, 255, 0.2);
}

.component-author {
    font-size: 11px;
    color: var(--text-secondary);
}

/* Search Results */
.search-results-container {
    margin-bottom: 32px;
}

/* Component Detail Page */
.component-detail-container {
    max-width: 900px;
}

.component-detail-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 24px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 16px;
}

.component-detail-header h1 {
    font-size: 24px;
    font-weight: 600;
    margin: 0;
    color: var(--primary);
}

.component-detail-header .badge {
    background: var(--primary);
    color: var(--dark);
    font-size: 12px;
    padding: 4px 8px;
    border-radius: 3px;
}

.detail-card {
    background: var(--dark-secondary);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 16px;
    margin-bottom: 24px;
}

.detail-row {
    padding: 8px 0;
    font-size: 14px;
}

.detail-row strong {
    color: var(--primary);
    margin-right: 8px;
}

.component-description-full {
    font-size: 14px;
    color: var(--text-secondary);
    line-height: 1.6;
    margin-bottom: 24px;
}

.detail-tags {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    margin-bottom: 24px;
}

.detail-section {
    margin-bottom: 24px;
}

.detail-section h3 {
    font-size: 14px;
    font-weight: 600;
    color: var(--text);
    margin-bottom: 12px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 8px;
}

.detail-content {
    background: var(--dark-secondary);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 12px;
    font-size: 13px;
    color: var(--text-secondary);
}

.detail-content code {
    font-family: 'Monaco', 'Menlo', monospace;
    color: #79c0ff;
    background: var(--dark);
    padding: 2px 4px;
    border-radius: 3px;
}

.detail-content pre {
    background: var(--dark);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 12px;
    overflow-x: auto;
    margin: 0;
}

.detail-content pre code {
    color: #79c0ff;
    background: none;
    padding: 0;
}

.detail-content ul {
    margin: 0;
    padding-left: 20px;
}

.detail-content li {
    margin: 4px 0;
}

.readme-content {
    font-size: 13px;
    line-height: 1.6;
    color: var(--text-secondary);
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: var(--dark);
}

::-webkit-scrollbar-thumb {
    background: var(--border);
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: var(--text-secondary);
}

/* Responsive */
@media (max-width: 768px) {
    .components-list {
        grid-template-columns: 1fr;
    }
    
    .search-input {
        width: 150px;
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
        searchInput.addEventListener('input', function() {
            if (this.value.length > 0) {
                performSearch();
            } else {
                document.getElementById('searchResults').style.display = 'none';
                document.getElementById('componentsView').style.display = 'block';
            }
        });
    }
});

function loadComponents() {
    fetch('data.json')
        .then(response => response.json())
        .then(data => {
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
    
    let html = `<div class="components-list">`;
    
    results.forEach(comp => {
        const tags = comp.tags ? comp.tags.slice(0, 2).map(t => `<span class="component-tag">${t}</span>`).join('') : '';
        html += `
            <div class="component-item" onclick="viewComponent('${comp.type}_${comp.id}')">
                <div class="component-header">
                    <h3>${comp.name}</h3>
                    <span class="component-version">v${comp.version || '1.0.0'}</span>
                </div>
                <p class="component-description">${comp.description || ''}</p>
                <div class="component-footer">
                    <div class="component-tags">${tags}</div>
                    <div class="component-author">By ${comp.author || 'Unknown'}</div>
                </div>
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
