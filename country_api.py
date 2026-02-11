import requests
from dataclasses import dataclass
from typing import Optional


@dataclass
class CountryResult:
    found: bool
    name: Optional[str] = None
    capital: Optional[str] = None
    error: Optional[str] = None


def get_country_info(country_code) -> CountryResult:
    """Returns a CountryResult describing the lookup.

    - If country is found: CountryResult(found=True, name=..., capital=..., error=None)
    - If not found: CountryResult(found=False, name=None, capital=None, error=None)
    - On API error: CountryResult(found=False, name=None, capital=None, error='...')
    """

    try:
        url = create_url(country_code)
        json_response = make_api_request(url)
        if not json_response:
            return CountryResult(found=False)
        name = get_name_from_response(json_response)
        capital = get_capital_from_response(json_response)
        return CountryResult(found=True, name=name, capital=capital)
    except Exception:
        return CountryResult(found=False, error='Error connecting to API')

def create_url(country_code):
    url = f'https://restcountries.com/v3.1/alpha/{country_code}'
    return url


def make_api_request(url):
    response = requests.get(url)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    json = response.json()
    return json


def get_name_from_response(json_response):
    return json_response[0]['name'].get('official')


def get_capital_from_response(json_response):
    capital_list = json_response[0].get('capital')
    return capital_list[0] if capital_list else None
