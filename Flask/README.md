# Flask Weather App 🌤️

A simple Flask web application that displays current weather information for any city using the Open-Meteo API without requiring an API key.

## Features

✅ Search for weather by city name  
✅ Display current temperature, weather condition, and weather icon  
✅ Show additional details: humidity, wind speed, pressure, "feels like" temperature  
✅ Responsive design (works on desktop and mobile)  
✅ Beautiful gradient UI with smooth animations  
✅ Error handling for invalid cities and API failures  

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd Flask
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   
   **On macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```
   
   **On Windows:**
   ```bash
   venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **No API key required:**
   This app uses the Open-Meteo API, which does not require an API key. If you want to customize Flask settings, edit the `.env` file.

## Running the App

```bash
python app.py
```

The app will start on `http://localhost:5001`

## Usage

1. Open your browser and go to `http://localhost:5001`
2. Enter a city name in the search box
3. Click "Search" or press Enter
4. View the current weather information with icons and details

## Project Structure

```
Flask/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── .env                      # Optional Flask config (not in version control)
├── .env.example              # Example environment variables
├── .gitignore               # Git ignore file
├── README.md                # This file
├── templates/
│   └── index.html           # HTML template
└── static/
    ├── css/
    │   └── style.css        # Styling
    └── js/
        └── script.js        # Frontend logic
```

## Technologies Used

- **Backend:** Flask (Python web framework)
- **API:** Open-Meteo (no API key required)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Icons:** Font Awesome
- **Styling:** Custom CSS with gradients and animations

## API Details

- Uses Open-Meteo's geocoding and current weather endpoints
- No API key is required
- Response data includes: temperature, weather condition, humidity, wind speed, pressure, and weather emoji

## Features Breakdown

### Backend (app.py)
- Flask route for weather endpoint (`/weather`)
- Open-Meteo API integration with geocoding
- Input validation and error handling
- Returns JSON response with formatted weather data

### Frontend (HTML/CSS/JS)
- Clean, responsive user interface
- Form submission handling with AJAX
- Dynamic weather display with icons
- Loading and error states
- Weather details displayed in card format

## Troubleshooting

**"City not found" error:**
- Make sure the city name is spelled correctly
- Try with country code: "London, UK"

**API key error:**
- No API key is required for this app
- If you see API errors, the Open-Meteo service may be temporarily unavailable

**Port already in use:**
- Change the port in `app.py`: `app.run(debug=True, port=5002)`

## Future Enhancements

- [ ] Add 5-day forecast
- [ ] Store search history
- [ ] Temperature unit toggle (°C/°F)
- [ ] Multiple city comparison
- [ ] Geolocation support
- [ ] Weather alerts
- [ ] Caching to reduce API calls

## License

This project is open source and available for learning purposes.

## Notes

- Never commit your `.env` file with real API keys
- The `.env.example` file shows the format needed
- For production, use environment variables or a secrets manager
