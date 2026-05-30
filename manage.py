#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# ── PyMySQL Compatibility Hook ─────────────────────────────────────────────
# WHY: Django's MySQL backend expects 'MySQLdb' (a C library).
# PyMySQL is a pure-Python alternative that works on Windows without
# needing Visual C++ build tools.
# install_as_MySQLdb() makes PyMySQL pretend to be MySQLdb so Django
# accepts it without any other code changes.
try:
    import pymysql
    pymysql.install_as_MySQLdb()
except ImportError:
    pass  # If PyMySQL isn't installed yet (e.g. first run), skip silently
# ── End PyMySQL Hook ───────────────────────────────────────────────────────


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
