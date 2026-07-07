from router_parser.utils import *

print(clean_hostname(" tor-sw-01 "))
print(clean_hostname("Invalid Host"))

print(clean_ip("10.10.10.5"))
print(clean_ip("999.1.1.1"))

print(clean_model(""))
print(clean_model("Nexus 9300"))

print(clean_site("vancouver"))