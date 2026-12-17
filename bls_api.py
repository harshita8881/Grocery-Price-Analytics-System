"""Small helper for retrieving US CPI series from the BLS public API."""
import requests

BLS_API_URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

def get_cpi_series(series_id="CUUR0000SA0", start_year=None, end_year=None):
    """Fetch CPI-U, All items, U.S. city average by default.

    The public API may apply request limits. For higher-volume use, consult BLS API
    registration and documentation. Returns the raw JSON response.
    """
    import datetime
    year = datetime.date.today().year
    payload = {
        "seriesid": [series_id],
        "startyear": str(start_year or year - 5),
        "endyear": str(end_year or year),
    }
    response = requests.post(BLS_API_URL, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()
