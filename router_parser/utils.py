import re
from colorama import Fore, Style

HOSTNAME_PATTERN = re.compile(r"^[a-z0-9-]+$")

IP_PATTERN = re.compile(
    r"^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}"
    r"(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"
)


def clean_hostname(hostname):
    hostname = hostname.strip()

    if hostname == "":
        return None

    if not HOSTNAME_PATTERN.fullmatch(hostname):
        return None

    return hostname


def clean_ip(ip):
    ip = ip.strip()

    if ip == "":
        return None

    if not IP_PATTERN.fullmatch(ip):
        return None

    return ip


def clean_model(model):
    model = model.strip()

    if model == "":
        return "N/A"

    return model


def clean_site(site):
    site = site.strip()

    if site == "":
        return None

    return site.upper()


def warning(message):
    print(Fore.YELLOW + message + Style.RESET_ALL)


def error(message):
    print(Fore.RED + message + Style.RESET_ALL)