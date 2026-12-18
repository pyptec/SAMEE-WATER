"""Local password provisioning; the password is never accepted as an argument."""
import getpass
import hashlib
import hmac
import json
import os
import re
import secrets
import tempfile
from pathlib import Path


def create_record(username, password):
    if not re.fullmatch(r'[A-Za-z0-9_.-]{1,64}', username):
        raise ValueError('invalid username')
    if not isinstance(password, str) or not 12 <= len(password) <= 256:
        raise ValueError('password length must be 12 to 256 characters')
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode('utf-8'), salt=salt, n=16384, r=8, p=1, dklen=32)
    return {'algorithm': 'scrypt-16384-8-1', 'username': username, 'salt': salt.hex(), 'hash': digest.hex()}


def verify(record, username, password):
    try:
        if record['algorithm'] != 'scrypt-16384-8-1' or not isinstance(password, str) or len(password) > 256:
            return False
        salt, expected = bytes.fromhex(record['salt']), bytes.fromhex(record['hash'])
        if len(salt) != 16 or len(expected) != 32:
            return False
        actual = hashlib.scrypt(password.encode('utf-8'), salt=salt, n=16384, r=8, p=1, dklen=32)
        return hmac.compare_digest(actual, expected) and hmac.compare_digest(username, record['username'])
    except (ValueError, TypeError, KeyError):
        return False


def main():
    username = input('Usuario administrador: ').strip()
    password = getpass.getpass('Contraseña (mínimo 12 caracteres): ')
    if password != getpass.getpass('Repetir contraseña: '):
        raise SystemExit('Las contraseñas no coinciden')
    record = create_record(username, password)
    directory = Path('/etc/samee-water-admin')
    fd, name = tempfile.mkstemp(prefix='.auth-', dir=directory)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            if os.name == 'posix':
                # The parent inherits the registry-reader group; credential
                # hashes must instead be readable only by the admin service.
                import grp
                os.fchown(stream.fileno(), -1, grp.getgrnam('samee-admin').gr_gid)
            json.dump(record, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(name, 0o640)
        os.replace(name, directory / 'auth.json')
    finally:
        if os.path.exists(name):
            os.unlink(name)


if __name__ == '__main__':
    main()
