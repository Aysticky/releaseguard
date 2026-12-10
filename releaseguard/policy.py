"""Validate the contract for a bounded service deployment."""
import json
from pathlib import Path


def load_profile(path):
    with Path(path).open(encoding="utf-8") as source:
        return json.load(source)


def violations(profile):
    errors = []
    timeout = profile.get("request_timeout_seconds")
    retries = profile.get("max_retries")
    backoff = profile.get("retry_backoff_seconds")
    replicas = profile.get("replicas")
    budget = profile.get("request_budget_seconds")
    if type(timeout) is not int or not 1 <= timeout <= 10:
        errors.append("request timeout must be between 1 and 10 seconds")
    if type(retries) is not int or not 0 <= retries <= 3:
        errors.append("max retries must be between 0 and 3")
    if type(backoff) is not int or not 0 <= backoff <= 5:
        errors.append("retry backoff must be between 0 and 5 seconds")
    if type(replicas) is not int or not 2 <= replicas <= 8:
        errors.append("replica count must be between 2 and 8")
    if type(budget) is not int or not 1 <= budget <= 30:
        errors.append("request budget must be between 1 and 30 seconds")
    if not errors and timeout * (retries + 1) + backoff * retries > budget:
        errors.append("worst-case retry duration exceeds request budget")
    return errors
