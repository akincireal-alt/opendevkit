"""Small, dependency-free developer utilities."""
import argparse
import base64
import binascii
import hashlib
import json
import secrets
import string
from pathlib import Path


def format_json(text):
    return json.dumps(json.loads(text), ensure_ascii=False, indent=2)


def password(length=24):
    if not 12 <= length <= 4096:
        raise ValueError('Length must be between 12 and 4096')
    alphabet = string.ascii_letters + string.digits + '!@#$%^&*_-+'
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as file:
        for chunk in iter(lambda: file.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def encode(text):
    return base64.b64encode(text.encode('utf-8')).decode('ascii')


def decode(text):
    return base64.b64decode(text, validate=True).decode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('json').add_argument('file', type=Path)
    sub.add_parser('password').add_argument('--length', type=int, default=24)
    sub.add_parser('sha256').add_argument('file', type=Path)
    for name in ('encode', 'decode'):
        sub.add_parser(name).add_argument('text')
    args = parser.parse_args()
    try:
        if args.command == 'json':
            print(format_json(args.file.read_text(encoding='utf-8')))
        elif args.command == 'password':
            print(password(args.length))
        elif args.command == 'sha256':
            print(sha256(args.file))
        elif args.command == 'encode':
            print(encode(args.text))
        else:
            print(decode(args.text))
    except (ValueError, OSError, binascii.Error) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
