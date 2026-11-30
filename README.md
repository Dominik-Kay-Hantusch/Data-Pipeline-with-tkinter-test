# City Geocoding & Weather ETL Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-4B8BBE?style=for-the-badge&logo=python&logoColor=white)
![OpenWeatherMap](https://img.shields.io/badge/OpenWeatherMap_API-EB6E4B?style=for-the-badge&logo=icloud&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter_GUI-FF2A85?style=for-the-badge&logo=windowsterminal&logoColor=white)

<img width="416" height="278" alt="image" src="https://github.com/user-attachments/assets/c0d7041b-c046-4f7c-a5fb-51e37c8ae047" />

---

## Interface Showcase


<img width="1701" height="729" alt="image" src="https://github.com/user-attachments/assets/35a83659-8407-4029-8154-3c3d8e78a054" />

---

## Cool. But how does the pipeline works?

The application connects three modular Python scripts into a local end-to-end ETL workflow:

1. **The GUI Orchestration (`tkinter_gui.py`)**
   * Provides a Vice City-inspired control panel to enter German city names and trigger the pipeline.
   * Displays live status feedback and lets you open, inspect, and close both generated CSV datasets directly inside scrollable `Treeview` windows.
   * Born by the idea of explore tkinter, the application would also runs with just using Data Gathering and API.py, since there is a subprocess to automate wetter_api.py
2. **Extract & Transform with City Geocoding (`Data Gathering and API.py`)**
   * Checks `staedte.csv` first to prevent duplicate city entries.
   * Scrapes the German Wikipedia page of the requested city (`requests` + `BeautifulSoup`) to extract its `latitude` and `longitude`.
   * Appends the cleaned city record to `staedte.csv` and passes the parameters to the weather script via `subprocess`.
3. **Extract, Transform & Load: Our Weather Forecast (`wetter_api.py`)**
   * Receives city name and coordinates via CLI arguments (`sys.argv`).
   * Queries the **OpenWeatherMap 5-Day / 3-Hour Forecast API** (`units=metric`, `lang=de`) using an environment-stored API key.
   * Parses the JSON response into a structured `pandas.DataFrame` (including a retrieval timestamp) and appends the 40 forecast intervals to `wetter.csv`.
   * `de` was just my preference. You might easily replace that to got your results in your preferred language.
   
---

---

## Output Data Schemas

### `staedte.csv`
| Column | Description |
| :--- | :--- |
| `city` | Capitalized German city name |
| `latitude` | Geographic latitude scraped from Wikipedia |
| `longitude` | Geographic longitude scraped from Wikipedia |

### `wetter.csv`
| Column | Description |
| :--- | :--- |
| `city` | Target city name |
| `forecast_time` | Timestamp of the 3-hour forecast interval (`dt_txt`) |
| `temperature` | Forecast temperature in °C |
| `feels_like` | Perceived temperature in °C |
| `humidity` | Relative humidity in % |
| `weather` | Localized German weather condition description |
| `wind_speed` | Wind speed in m/s |
| `pop` | Probability of precipitation (`0` to `1`) |
| `rain_3h` | Rain volume for the last 3 hours in mm |
| `retrieved_at` | Local timestamp when the API request was executed |

---

## About the Project Structure:

Just save everything in the same place, create .env like below, install the requirements and run the gui.

---

### Setup & Usage

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Dominik-Kay-Hantusch/Data-Pipeline-with-tkinter-test.git](https://github.com/Dominik-Kay-Hantusch/Data-Pipeline-with-tkinter-test.git)
   cd Data-Pipeline-with-tkinter-test
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your OpenWeatherMap API key**
   * Rename `.env.example` or create `.env`.
   * Insert your personal [OpenWeatherMap API key](https://openweathermap.org/api):
     ```env
     OWM_API_KEY=your_api_key_here
     ```

4. **Launch the GUI**
   ```bash
   python tkinter_gui.py
   ```
   Enter a German city name (e.g., `Berlin`, `Hamburg`, `Frankfurt am Main`), press **Starten** (or `Enter`), and view the collected data via **Städte öffnen** and **Wetter öffnen**.
Acknowledgments
Geolocation data sourced from [Wikipedia](https://de.wikipedia.org/).

Weather forecast data provided by [OpenWeatherMap](https://openweathermap.org/).

- Background artwork (gta_bg.jpg) generated with AI in a Vice City sunset aesthetic and edited by myself with [Photopea](https://www.photopea.com/#).
