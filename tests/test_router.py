from router_parser.models import Router

router = Router(
    "tor-sw-01",
    "10.10.10.5",
    "Nexus 9300",
    "Toronto"
)

print(router.to_dict())