import random
import string

import allure
import pytest
from selenium import webdriver

from src.config import Config
from src.stellar_burger_api import StellarBurgerApi


@pytest.fixture(params=['chrome', 'firefox'], ids=['chrome', 'firefox'])
def driver(request):
    browser_name = request.param
    if browser_name == 'chrome':
        browser = webdriver.Chrome()
    elif browser_name == 'firefox':
        browser = webdriver.Firefox()
    else:
        raise ValueError("Don't know this browser")
    browser.get(Config.BASE_URL)
    yield browser
    browser.quit()


def _rnd(n=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(n))


@pytest.fixture
def user():
    api = StellarBurgerApi()
    payload = {"email": f"{_rnd()}@example.com", "password": _rnd(), "name": _rnd()}

    with allure.step("Регистрируем пользователя"):
        resp = api.create_user(json=payload)
        assert resp.status_code == 200, f"Регистрация упала: {resp.status_code} {resp.text}"
        body = resp.json()

    access_token = body["accessToken"]
    assert isinstance(access_token, str) and access_token.startswith("Bearer "), "Неверный формат accessToken"

    creds = {
        "email": payload["email"],
        "password": payload["password"],
        "name": payload["name"],
        "access_token": access_token,
        "refresh_token": body.get("refreshToken"),
    }

    # отдаем данные в тест
    yield creds

    # teardown: удаляем пользователя
    try:
        api.delete_user(headers={"Authorization": creds["access_token"]})
    except Exception as e:
        print(f"[cleanup] failed for {creds['email']}: {e}")


@pytest.fixture
def user_email():
    return f"{_rnd()}@example.com"
