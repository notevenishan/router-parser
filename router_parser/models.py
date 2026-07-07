from router_parser.utils import (
    clean_hostname,
    clean_ip,
    clean_model,
    clean_site
)


class Router:
     # Initialize a router and clean all input values
    def __init__(self, hostname, ip_address, model, site):
        self.hostname = clean_hostname(hostname)
        self.ip_address = clean_ip(ip_address)
        self.model = clean_model(model)
        self.site = clean_site(site)

    # Convert the router object into a dictionary for JSON export
    def to_config_block(self):
        return {
            "hostname": self.hostname,
            "ip_address": self.ip_address,
            "model": self.model,
            "site": self.site,
        }