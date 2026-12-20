#!/usr/bin/env python3
"""Make the hash for the site's password screen (assets/gate.js, HASH2). Added 20 Dec 2026.

Run it on your own computer:  python3 tools/make_gate_hash.py
Type the new password (it is not shown and not saved anywhere); the script prints a
64-character hash. Only the hash goes into assets/gate.js (HASH2) or to Claude, never the
password. Same settings as gate.js: PBKDF2-SHA-256, 600,000 rounds, salt 'oak-forest-gate-v2'.
Use a long password (four or more unrelated words); the slow hash only helps if it is not guessable.
"""
import getpass, hashlib

SALT2, ROUNDS = b'oak-forest-gate-v2', 600000

if __name__ == '__main__':
    pw = getpass.getpass('New site password: ')
    if pw != getpass.getpass('Type it again: '):
        raise SystemExit('The two did not match; nothing was made.')
    if len(pw) < 12:
        print('Note: under 12 characters. A longer password (several words) is much harder to guess.')
    print('\nHash for HASH2 in assets/gate.js:\n' + hashlib.pbkdf2_hmac('sha256', pw.encode(), SALT2, ROUNDS).hex())
