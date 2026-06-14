document.getElementById('weatherForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const city = document.getElementById('cityInput').value.trim();
    
    if (!city) {
        showError('Please enter a city name');
        return;
    }
    
    await fetchWeather(city);
});

async function fetchWeather(city) {
    const loading = document.getElementById('loading');
    const error = document.getElementById('error');
    const weatherContainer = document.getElementById('weatherContainer');
    const welcome = document.getElementById('welcome');
    
    // Hide previous states
    error.style.display = 'none';
    weatherContainer.style.display = 'none';
    welcome.style.display = 'none';
    loading.style.display = 'block';
    
    try {
        const response = await fetch('/weather', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ city: city })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            showError(data.error || 'Failed to fetch weather data');
            loading.style.display = 'none';
            welcome.style.display = 'block';
            return;
        }
        
        displayWeather(data);
        loading.style.display = 'none';
        weatherContainer.style.display = 'block';
        
    } catch (err) {
        showError('Network error: Unable to reach the server');
        loading.style.display = 'none';
        welcome.style.display = 'block';
    }
}

function displayWeather(data) {
    // Update header
    document.getElementById('cityName').textContent = `${data.city}, ${data.country}`;
    document.getElementById('weatherDate').textContent = new Date().toLocaleDateString('en-US', { 
        weekday: 'long', 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
    });
    
    // Update main weather info
    document.getElementById('temperature').textContent = data.temperature;
    document.getElementById('weatherDescription').textContent = data.description;
    document.getElementById('weatherDetail').textContent = data.detail;
    
    // Update weather icon
    const icon = data.icon || '🌈';
    const iconElement = document.getElementById('weatherIcon');
    iconElement.textContent = icon;

    // Update details
    document.getElementById('feelsLike').textContent = `${data.temp_feels_like}°C`;
    document.getElementById('humidity').textContent =
        data.humidity !== 'N/A' ? `${data.humidity}%` : 'N/A';
    document.getElementById('windSpeed').textContent = `${data.wind_speed} m/s`;
    document.getElementById('pressure').textContent =
        data.pressure !== 'N/A' ? `${data.pressure} hPa` : 'N/A';
}

function showError(message) {
    const error = document.getElementById('error');
    error.textContent = message;
    error.style.display = 'block';
}

// Allow search on Enter key
document.getElementById('cityInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        document.getElementById('weatherForm').dispatchEvent(new Event('submit'));
    }
});
