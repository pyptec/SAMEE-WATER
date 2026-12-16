"""JSON lines for console and journald; always render timestamps in UTC."""
from datetime import datetime, timezone
import json
import logging


class UTCJSONFormatter(logging.Formatter):
    def __init__(self, secret=None):
        super().__init__()
        self.secret = secret

    def format(self, record):
        message = record.getMessage()
        if self.secret:
            message = message.replace(self.secret, '[REDACTED]')
        return json.dumps({'timestamp': datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
                           'level': record.levelname, 'logger': record.name, 'message': message},
                          ensure_ascii=True)
