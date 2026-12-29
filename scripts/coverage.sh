#!/bin/sh
set -e
coverage run --branch --context=blackbox --include="yellowbox_webserver/*" -m pytest tests/blackbox "$@"
coverage html
coverage report -m
coverage xml
