class DropletError(Exception):
    """Base exception for Droplet."""


class DeserializationError(DropletError):
    """An error occured while deserializing a record."""


class CorruptedRecordError(DropletError):
    """A stored record is corrupted."""


class RateLimitExceededError(DropletError):
    """A rate limit has exceeded."""


class RateLimitNotFoundError(DropletError):
    """The rate limit you're looking for does not exist."""