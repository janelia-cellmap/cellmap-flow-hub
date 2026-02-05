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
