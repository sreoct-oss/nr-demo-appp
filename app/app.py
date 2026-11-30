import logging
import random
import time

import newrelic.agent
from flask import Flask, jsonify

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("demo-app")


@app.get("/")
def index():
    return jsonify(status="ok", service="nr-demo-app")


@app.get("/health")
def health():
    return jsonify(status="healthy")


@app.get("/work")
def work():
    """Simulates variable-latency work and records custom metric + event."""
    delay = random.uniform(0.05, 0.6)
    time.sleep(delay)
    newrelic.agent.record_custom_metric("Custom/Demo/WorkSeconds", delay)
    newrelic.agent.record_custom_event("DemoWork", {"delay": delay, "route": "/work"})
    log.info("work completed in %.3fs", delay)
    return jsonify(delay=round(delay, 3))


@app.get("/error")
def error():
    """Raises an exception so it appears under Errors inbox."""
    log.error("about to fail on purpose")
    raise RuntimeError("Intentional demo error")


@app.errorhandler(RuntimeError)
def handle_runtime_error(exc):
    newrelic.agent.notice_error()
    return jsonify(error=str(exc)), 500
