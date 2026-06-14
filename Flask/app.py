from flask import Flask, render_template, request, jsonify
import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
GEOCODE_URL = 'https://geocoding-api.open-meteo.com/v1/search'
WEATHER_URL = 'https://api.open-meteo.com/v1/forecast'

WEATHER_CODE_MAP = {
    0: ('Clear sky', '☀️'),
    1: ('Mainly clear', '🌤️'),
    2: ('Partly cloudy', '⛅'),
    3: ('Overcast', '☁️'),
    45: ('Fog', '🌫️'),
    48: ('Depositing rime fog', '🌫️'),
    51: ('Light drizzle', '🌦️'),
    53: ('Moderate drizzle', '🌧️'),
    55: ('Dense drizzle', '🌧️'),
    56: ('Freezing drizzle', '🌧️'),
    57: ('Dense freezing drizzle', '🌧️'),
    61: ('Slight rain', '🌧️'),
    63: ('Moderate rain', '🌧️'),
    65: ('Heavy rain', '⛈️'),
    66: ('Freezing rain', '🌧️'),
    67: ('Heavy freezing rain', '🌧️'),
    71: ('Slight snow', '🌨️'),
    73: ('Moderate snow', '🌨️'),
    75: ('Heavy snow', '❄️'),
    77: ('Snow grains', '🌨️'),
    80: ('Slight rain showers', '🌦️'),
    81: ('Moderate rain showers', '🌧️'),
    82: ('Violent rain showers', '⛈️'),
    85: ('Slight snow showers', '🌨️'),
    86: ('Heavy snow showers', '❄️'),
    95: ('Thunderstorm', '⛈️'),
    96: ('Thunderstorm with slight hail', '⛈️'),
    99: ('Thunderstorm with heavy hail', '⛈️')
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def get_weather():
    try:
        data = request.json
        city = data.get('city', '').strip()

        if not city:
            return jsonify({'error': 'City name cannot be empty'}), 400

        geocode_resp = requests.get(
            GEOCODE_URL,
            params={'name': city, 'count': 1, 'language': 'en', 'format': 'json'},
            timeout=10
        )
        geocode_data = geocode_resp.json()

        if geocode_resp.status_code != 200 or 'results' not in geocode_data or not geocode_data['results']:
            return jsonify({'error': f'City "{city}" not found or geocoding failed'}), 404

        location = geocode_data['results'][0]
        latitude = location['latitude']
        longitude = location['longitude']
        location_name = location.get('name', city)
        country = location.get('country', '')

        weather_resp = requests.get(
            WEATHER_URL,
            params={
                'latitude': latitude,
                'longitude': longitude,
                'current_weather': 'true',
                'hourly': 'relativehumidity_2m,pressure_msl',
                'timezone': 'auto'
            },
            timeout=10
        )
        weather_data = weather_resp.json()

        if weather_resp.status_code != 200 or 'current_weather' not in weather_data:
            error_msg = weather_data.get('reason') or weather_data.get('error') or 'Failed to fetch weather data'
            return jsonify({'error': f'Weather API error: {error_msg}'}), 500

        current = weather_data['current_weather']
        time_val = current.get('time')
        humidity = None
        pressure = None

        if 'hourly' in weather_data:
            hourly = weather_data['hourly']
            times = hourly.get('time', [])
            if times:
                if time_val in times:
                    index = times.index(time_val)
                else:
                    parsed_time = datetime.fromisoformat(time_val)
                    index = min(
                        range(len(times)),
                        key=lambda i: abs(datetime.fromisoformat(times[i]) - parsed_time)
                    )
                humidity = hourly.get('relativehumidity_2m', [None])[index]
                pressure = hourly.get('pressure_msl', [None])[index]

        weather_code = current.get('weathercode', 0)
        description, icon = WEATHER_CODE_MAP.get(weather_code, ('Unknown', '🌈'))

        result = {
            'city': location_name,
            'country': country,
            'temperature': round(current.get('temperature', 0)),
            'temp_feels_like': round(current.get('temperature', 0)),
            'humidity': humidity if humidity is not None else 'N/A',
            'wind_speed': round(current.get('windspeed', 0), 1),
            'description': description,
            'detail': f'{description} at {time_val}',
            'pressure': round(pressure, 1) if pressure is not None else 'N/A',
            'icon': icon
        }

        return jsonify(result), 200

    except requests.exceptions.RequestException:
        return jsonify({'error': 'Network error occurred'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
