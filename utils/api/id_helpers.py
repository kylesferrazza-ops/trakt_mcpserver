"""Helpers for building Trakt ID objects."""

from typing import Literal

ItemType = Literal["movies", "shows"]


def build_trakt_ids(item_id: str) -> dict[str, str | int]:
    """Build a Trakt ``ids`` object from a Trakt ID, slug, or IMDB ID.

    Trakt requires ``ids.trakt`` to be an integer; a slug or IMDB ID sent
    there is rejected with HTTP 400 ``invalid_request_body``.

    Raises:
        ValueError: If item_id is empty.
    """
    if not item_id:
        raise ValueError("item_id cannot be empty")
    if item_id.isdigit():
        return {"trakt": int(item_id)}
    if item_id.startswith("tt"):
        return {"imdb": item_id}
    return {"slug": item_id}


def build_trakt_id_object(
    item_id: str, item_type: ItemType
) -> dict[str, list[dict[str, dict[str, str | int]]]]:
    """Build a Trakt API ID object for POST requests.

    Args:
        item_id: Trakt ID (numeric), slug, or IMDB ID (starts with 'tt').
        item_type: Type of item ('movies' or 'shows').

    Returns:
        Dictionary formatted for Trakt API requests, e.g.:
        {"movies": [{"ids": {"trakt": 123}}]} or
        {"shows": [{"ids": {"imdb": "tt1234567"}}]}

    Raises:
        ValueError: If item_id is empty.
    """
    return {item_type: [{"ids": build_trakt_ids(item_id)}]}
