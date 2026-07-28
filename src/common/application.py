# common/application.py
"""
BfG API application layer.

This module implements the server-side application logic for the BfG API.
Each function corresponds to a single API action and is invoked by a Django
view after request parsing and CSRF validation.

Responsibilities:
- Translate GameRequest objects into domain operations
- Coordinate calls to board, bidding, and cardplay subsystems
- Persist user and room state
- Emit structured logs for all state changes

Conventions:
- All functions are side-effect free unless explicitly mutating state
- Functions return JSON-serializable dicts or None
- Authentication and CSRF are handled at the view layer
"""

import json
from datetime import timedelta
from importlib.metadata import version

from bfgdealer import DUO_SET_HANDS, SOLO_SET_HANDS, Board
from bridgeobjects import CALLS
from django.db import transaction
from django.utils import timezone

from bfg_api import __version__
from common.archive import (
    get_board_file_from_room,
    get_history_boards_text,
    get_user_archive_list,
    rotate_archived_boards,
    save_boards_file_to_room,
)
from common.bidding import get_bid_context, get_bid_made
from common.board import (
    get_board_from_pbn,
    get_history_board,
    get_new_board,
    get_room_board,
    restart_board_context,
    undo_context,
)
from common.cardplay import (
    card_played_context,
    claim_context,
    compare_scores_context,
    get_cardplay_context,
    replay_board_context,
)
from common.constants import PACKAGES, SOURCES
from common.images import CARD_IMAGES, CURSOR
from common.models import Room
from common.utilities import GameRequest, get_user_from_username
from config.logging import get_logger

logger = get_logger(__name__)


# ─────────────────────────────
# Static / bootstrap
# ─────────────────────────────
def static_data(ip_address: str) -> dict[str, object]:
    """Return a dict of static data."""
    logger.info("Static data", ip_address=ip_address)
    context = {
        "card_images": CARD_IMAGES,
        "cursor": CURSOR,
        "calls": CALLS,
        "solo_set_hands": SOLO_SET_HANDS,
        "duo_set_hands": DUO_SET_HANDS,
        "sources": SOURCES,
        "versions": package_versions(),
    }
    return context


def get_version() -> str:
    return __version__


# ─────────────────────────────
# User session
# ─────────────────────────────
def user_login(req: GameRequest, ip_address: str) -> None:
    user = get_user_from_username(req.username)
    user.logged_in = True
    user.save()
    logger.info("login", username=req.username, ip_address=ip_address)
    return None


def user_logout(req: GameRequest, ip_address: str) -> None:
    user = get_user_from_username(req.username)
    user.logged_in = False
    user.save()
    logger.info("logout", username=req.username, ip_address=ip_address)
    return None


def get_user_status(req) -> dict:
    user = get_user_from_username(req.user_query)
    last_activity_iso = None
    if user.last_activity:
        _logout_inactive_user(user)
        last_activity_iso = _get_last_activity(user)

    return {
        "logged_in": user.logged_in,
        "last_activity": last_activity_iso,
    }


# ─────────────────────────────
# Board lifecycle
# ─────────────────────────────
def new_board(req: GameRequest) -> dict[str, object]:
    """Return the context after a new board has been generated."""
    logger.info("new-board", board=req)
    return get_new_board(req)


def room_board(req: GameRequest) -> dict[str, object]:
    logger.info(
        "room-board", board_id=req.board_id, board_number=req.board_number
    )
    return get_room_board(req)


def restart_board(req: GameRequest) -> dict[str, object]:
    """Return the context for restart board."""
    logger.info("restart-board", board=req.board_number)
    return restart_board_context(req)


def replay_board(req: GameRequest) -> dict[str, object]:
    """Return the context for replay board."""
    logger.info("replay-board", board=req.board_number)
    return replay_board_context(req)


def board_from_pbn(req: GameRequest):
    """Return board from a PBN string."""
    return get_board_from_pbn(req)


def get_history(req: GameRequest):
    return get_history_boards_text(req)


def save_board_file(req: GameRequest):
    return save_boards_file_to_room(req)


def get_archive_list(req: GameRequest):
    return get_user_archive_list(req)


def get_board_file(req: GameRequest):
    return get_board_file_from_room(req)


def history_board(req) -> Board:
    return get_history_board(req)


def rotate_boards(req: GameRequest) -> dict[str, object]:
    return rotate_archived_boards(req)


# ─────────────────────────────
# Bidding
# ─────────────────────────────
def bid_made(req: GameRequest) -> dict[str, str]:
    return get_bid_made(req)


def use_bid(req: GameRequest, use_suggested_bid=True) -> dict[str, str]:
    return get_bid_context(req, use_suggested_bid)


# ─────────────────────────────
# Card play
# ─────────────────────────────
def cardplay_setup(req: GameRequest) -> dict[str, object]:
    """Return the static context for cardplay."""
    return get_cardplay_context(req)


def card_played(req: GameRequest) -> dict[str, object]:
    """
    Add a card to the current trick and increment current player.
    if necessary, complete the trick.
    """
    return card_played_context(req)


def claim(req: GameRequest):
    return claim_context(req)


def compare_scores(req: GameRequest):
    return compare_scores_context(req)


def undo(req: GameRequest):
    return undo_context(req)


def get_user_set_hands(req: GameRequest):
    return {
        "set_hands": json.loads(req.room.set_hands),
        "use_set_hands": req.room.use_set_hands,
        "display_hand_type": req.room.display_hand_type,
    }


@transaction.atomic
def set_user_set_hands(req: GameRequest):
    room = Room.objects.select_for_update().get(pk=req.room.pk)
    room.set_hands = json.dumps(req.set_hands)
    room.use_set_hands = req.use_set_hands
    room.display_hand_type = req.display_hand_type
    room.save()
    logger.info(
        "update-set-hands", username=req.username, set_hands=req.set_hands
    )


def package_versions():
    versions = {
        "api": __version__,
    }
    for package in PACKAGES:
        versions[package] = version(package)
    return versions


def message_sent(req: GameRequest) -> None:
    logger.info("message-sent", username=req.username, message=req.message)
    return None


def message_received(req: GameRequest) -> None:
    logger.info("message-received", username=req.username, message=req.message)
    return None


def database_update(req: GameRequest) -> None:
    logger.info("database-update", username=req.username, payload=req.payload)
    return None


def _logout_inactive_user(user: object) -> None:
    time_diff = abs(timezone.now() - user.last_activity)
    if time_diff > timedelta(hours=1):
        user.logged_in = False
        user.save()


def _get_last_activity(user: object) -> str:
    return (
        user.last_activity.replace(
            microsecond=(user.last_activity.microsecond // 1000) * 1000
        )  # milliseconds only
        .isoformat()
        .replace("+00:00", "Z")  # if it's UTC-aware
    )


def seat_assigned(req: GameRequest) -> None:
    logger.info("seat-assigned", username=req.username, seat=req.seat)
    return None
