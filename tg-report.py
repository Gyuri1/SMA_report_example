import os
import requests


from tg_apikey import API_KEY


os.environ["THREAT_GRID_API_KEY"] = API_KEY

#API_KEY = os.environ.get("THREAT_GRID_API_KEY")

def get_threat_grid_aggregations(api_key: str) -> dict:
    """
    Fetches submission aggregations from Cisco Threat Grid (Panacea) API.

    Args:
        api_key: Your Threat Grid API key.

    Returns:
        JSON response as a dictionary.
    """

    url = "https://panacea.threatgrid.com/api/v3/aggregations/submissions"

    headers = {
        "Accept": "application/json",
        "Authorization": f"bearer {api_key}"
    }

    params = {
        "span": "2026-03-07T23:59:59+01:00/2026-03-14T22:53:11+01:00",
        "visibility": "org",
        "buckets": "day|status",
        "tz": "Europe/Budapest",
        "tg-dc": "US"
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # Raises HTTPError for 4xx/5xx responses
        return response.json()

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        print(f"Response status code: {response.status_code}")
        print(f"Response body: {response.text}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"An error occurred: {req_err}")

    return None


if __name__ == "__main__":
    
    result = get_threat_grid_aggregations(api_key=API_KEY)

    if result:
        import json
        print(json.dumps(result, indent=4))
    else:
        print("Failed to retrieve data.")