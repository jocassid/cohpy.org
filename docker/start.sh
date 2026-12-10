#!/bin/sh

# This is a script for starting the various services running in the 1
# container version of the cohpy site.

set -e

. /cohpy-venv/bin/activate

uwsgi --ini /cohpy/uwsgi.ini &

exec nginx -g 'daemon off;'