import os

dirname = os.path.dirname(__file__)


def credentials_file():
    return os.path.join(dirname, "credentials.json")


def token_file():
    return os.path.join(dirname, "token.pickle")


def seen_ids_file():
    return os.path.join(dirname, "seen_ids.json")


def attachments_cache_dir():
    return os.path.join(dirname, "attachments")


def cache_dir():
    return dirname
