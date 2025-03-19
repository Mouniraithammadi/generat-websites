from flask import Flask
from concurrent.futures import ThreadPoolExecutor
import multiprocessing
import signal
import os

executor = ThreadPoolExecutor()
processes = {}

def deploy(name, route, html, port):
    """Deploys a Flask app on a separate process."""
    process = multiprocessing.Process(target=run, args=(name, route, html, port))
    process.start()
    processes[port] = process
    return process

def run(name, route, html, port):
    """Runs a Flask app with the given parameters."""
    app = Flask(name)

    @app.route(route)
    def home():
        return html

    app.run(port=port)

def kill(port=None, process=None):
    """Kills a specific process by port or process instance."""
    if port and port in processes:
        process = processes.pop(port)
    if process and process.is_alive():
        os.kill(process.pid, signal.SIGTERM)
        process.join()
        return True
    return False

    