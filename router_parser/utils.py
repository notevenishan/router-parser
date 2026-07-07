import re
from colorama import Fore, Style

# Regex pattern to allow only lowercase letters, numbers, and hyphens in hostnames.
HOSTNAME_PATTERN = re.compile(r'^[a-z0-9-]+$')


# Clean and validate the router hostname.
def clean_hostname(raw: str) -> str | None:
    stripped = raw.strip()

    if not stripped:
        return None

    if not HOSTNAME_PATTERN.match(stripped):
        return None

    return stripped


# Regex pattern to validate IPv4 addresses (0–255 for each octet).
IP_PATTERN = re.compile(
    r"^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}"
    r"(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"
)


# Clean and validate the IP address.
def clean_ip(ip: str) -> str | None:
    stripped = ip.strip()

    if not stripped:
        return None

    if not IP_PATTERN.match(stripped):
        return None

    return stripped


# Clean the model name and replace empty values with "N/A".
def clean_model(model: str) -> str:
    stripped = model.strip()

    if not stripped:
        return "N/A"

    return stripped


# Clean the site name and convert it to uppercase.
def clean_site(site: str) -> str | None:
    stripped = site.strip()

    if not stripped:
        return None

    return stripped.upper()


# Display warning messages in yellow.
def warning(message: str):
    print(Fore.YELLOW + message + Style.RESET_ALL)


# Display error messages in red.
def error(message: str):
    print(Fore.RED + message + Style.RESET_ALL)