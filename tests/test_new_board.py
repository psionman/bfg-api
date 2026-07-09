#!/usr/bin/env python3
"""Test script for bfg-api endpoints."""

import os
import subprocess
import sys

import requests
from dotenv import load_dotenv

# --- config ---
BOARDS_TO_GENERATE = 10

load_dotenv()
BASE_URL = os.getenv("BASE_URL_LOCAL")
# BASE_URL = os.getenv("BASE_URL_LIVE")  # Hetzner IP/domain
ROOM_NAME = "fred|jeff"
USER_NAME = "jeff"
session = requests.Session()
DJANGO_DIR = "/home/jeff/projects/bfg/bfg_api"
DJANGO_PYTHON = f"{DJANGO_DIR}/.venv/bin/python3"
RESTART_COMMAND = f"{DJANGO_DIR}/src/manage.py"


def get_csrf_token() -> str:
    resp = session.get(f"{BASE_URL}/ensure-csrf/")
    resp.raise_for_status()
    token = session.cookies.get("csrftoken")
    if not token:
        raise RuntimeError("No CSRF token in cookies")
    return token


def post(uri: str, params: dict) -> dict:
    endpoint = f"{BASE_URL}/{uri.strip('/')}/"
    csrf = get_csrf_token()
    try:
        resp = session.post(
            endpoint,
            json=params,
            headers={"X-CSRFToken": csrf},
        )
    except requests.exceptions.ConnectionError:
        print(f"Connection error for {endpoint}")
        subprocess.Popen(
            [
                "konsole",
                "-e",
                "bash",
                "-c",
                f"{DJANGO_PYTHON} src/manage.py runserver 0.0.0.0:8000; bash",
            ]
        )
        sys.exit(1)
    except requests.exceptions.HTTPError:
        print(f"HTTP error for {endpoint}")
        sys.exit(1)

    print(f"POST {endpoint} -> {resp.status_code}")
    if not resp.ok:
        # print(resp.text)
        resp.raise_for_status()
    return resp.json()


def generate_boards():
    _set_user_set_hands(["19"])
    print(f"Generating boards on {BASE_URL}")
    for _ in range(BOARDS_TO_GENERATE):
        print(f"Generating board {_}", end="\r")
        new_board()

    print(f"Generated {BOARDS_TO_GENERATE} boards")


def new_board():
    params = {
        "room_name": ROOM_NAME,
        "mode": "duo",
        "seat": "S",
        "username": USER_NAME,
        "set_hands": [1],
        "use_set_hands": True,
    }
    result = post("new-board", params)
    # print(json.dumps(result, indent=2))


def _set_user_set_hands(set_hands: list[str]):
    print(f"Setting user set hands to {set_hands}")
    params = {
        "room_name": "fred|jeff",
        "seat": "N",
        "username": "jeff",
        "set_hands": set_hands,
        "use_set_hands": True,
        "display_hand_type": True,
        "mode": "duo",
        "tester": True,
        "timestamp": 1783591273472,
        "use_double_dummy": False,
        "partner_username": "fred",
    }

    result = post("set-user-set-hands", params)
    # print(json.dumps(result, indent=2))


if __name__ == "__main__":
    generate_boards()
