import logging

import sentry_sdk
from canonicalwebteam.flask_base.env import get_flask_env
from flask import Flask
from sentry_sdk.integrations.flask import FlaskIntegration

import webapp.sentry_config as sentry_config

sentry_before_send = sentry_config.sentry_before_send
random = sentry_config.random

logger = logging.getLogger(__name__)
app = Flask(__name__)

sentry_dsn = get_flask_env("SENTRY_DSN")
environment = get_flask_env("FLASK_ENV", "production")

if sentry_dsn:
    sentry_sdk.init(
        dsn=sentry_dsn,
        environment=environment,
        integrations=[FlaskIntegration()],
        before_send=sentry_before_send,
    )
