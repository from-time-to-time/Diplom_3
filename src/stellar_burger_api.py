import allure
import requests

BASE_URL = "https://stellarburgers.education-services.ru"


class StellarBurgerApi:
    def __init__(self, base_url=BASE_URL, default_headers=None):
        self.base_url = base_url
        self.default_headers = default_headers or {}

    @allure.step('POST create user')
    def create_user(self, **kwargs):
        return requests.post(f'{BASE_URL}/api/auth/register', **kwargs)

    @allure.step('DELETE user')
    def delete_user(self, **kwargs):
        return requests.delete(f'{BASE_URL}/api/auth/user', **kwargs)
