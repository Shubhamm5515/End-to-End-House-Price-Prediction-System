// API Configuration
// Use environment variable if available, otherwise use localhost for development
const API_BASE_URL = typeof window !== 'undefined' && window.location.hostname !== 'localhost'
    ? 'https://your-backend-url.railway.app'  // Replace with your Railway backend URL
    : 'http://localhost:8000';

// Check API health on load
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const data = await response.json();
        
        const apiStatus = document.getElementById('api-status');
        const modelStatus = document.getElementById('model-status');
        
        if (data.status === 'healthy') {
            apiStatus.textContent = 'Online';
            apiStatus.className = 'status-value online';
        } else {
            apiStatus.textContent = 'Degraded';
            apiStatus.className = 'status-value offline';
        }
        
        if (data.model_loaded) {
            modelStatus.textContent = data.model_info.model_type || 'Loaded';
            modelStatus.className = 'status-value online';
        } else {
            modelStatus.textContent = 'Not Loaded';
            modelStatus.className = 'status-value offline';
        }
    } catch (error) {
        const apiStatus = document.getElementById('api-status');
        const modelStatus = document.getElementById('model-status');
        
        apiStatus.textContent = 'Offline';
        apiStatus.className = 'status-value offline';
        modelStatus.textContent = 'Unavailable';
        modelStatus.className = 'status-value offline';
    }
}

// Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(amount);
}

// Handle form submission
document.getElementById('prediction-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const btn = document.getElementById('predict-btn');
    const btnText = btn.querySelector('.btn-text');
    const btnLoader = btn.querySelector('.btn-loader');
    
    // Disable button and show loading
    btn.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline';
    
    // Collect form data
    const formData = new FormData(e.target);
    const data = {};
    
    formData.forEach((value, key) => {
        data[key] = parseFloat(value) || parseInt(value);
    });
    
    try {
        const response = await fetch(`${API_BASE_URL}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            throw new Error('Prediction failed');
        }
        
        const result = await response.json();
        displayResult(result);
        
    } catch (error) {
        displayError(error.message);
    } finally {
        // Re-enable button
        btn.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
});

// Display prediction result
function displayResult(result) {
    const container = document.getElementById('result-container');
    
    const confidenceHTML = result.confidence_interval ? `
        <div class="confidence-range">
            <p><strong>95% Confidence Interval</strong></p>
            <p>Lower: ${formatCurrency(result.confidence_interval.lower)}</p>
            <p>Upper: ${formatCurrency(result.confidence_interval.upper)}</p>
        </div>
    ` : '';
    
    container.innerHTML = `
        <div class="result-card">
            <h3>Estimated House Price</h3>
            <div class="predicted-price">${formatCurrency(result.predicted_price)}</div>
            ${confidenceHTML}
            <div class="model-info">
                Model Version: ${result.model_version}
            </div>
        </div>
    `;
}

// Display error message
function displayError(message) {
    const container = document.getElementById('result-container');
    container.innerHTML = `
        <div class="error-message">
            <h3>❌ Prediction Error</h3>
            <p>${message}</p>
            <p>Please check if the API server is running and try again.</p>
        </div>
    `;
}

// Initialize
checkAPIHealth();
setInterval(checkAPIHealth, 30000); // Check every 30 seconds
