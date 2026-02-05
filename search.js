// CellMapFlow Hub Search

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
