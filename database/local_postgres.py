"""Avoid Windows TCP retry delays when local PostgreSQL is stopped."""
import os
import socket
import threading
import time

import psycopg2


class LocalDatabaseOffline(psycopg2.OperationalError):
    pass


_lock = threading.Lock()
_address = None
_next_check = 0.0


def local_address():
    global _address, _next_check
    with _lock:
        if time.monotonic() >= _next_check:
            # Windows can spend two seconds on each refused loopback address.
            # Bound only the TCP probe. Never time out a query or replay a write.
            try:
                with socket.create_connection(
                    ("localhost", int(os.getenv("PGPORT") or "5432")), timeout=0.1
                ) as probe:
                    _address = probe.getpeername()[0]
            except OSError:
                _address = None
            _next_check = time.monotonic() + (30 if _address else 1)
        if _address is None:
            raise LocalDatabaseOffline("Local PostgreSQL is unavailable")
        return _address


def connect_local(**options):
    global _next_check
    if os.name != "nt" or os.getenv("PGHOSTADDR") or os.getenv("PGSERVICE"):
        return psycopg2.connect(**options)
    address = local_address()
    try:
        return psycopg2.connect(hostaddr=address, **options)
    except psycopg2.OperationalError:
        with _lock:
            _next_check = 0.0
        raise
