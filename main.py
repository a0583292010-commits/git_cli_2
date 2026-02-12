from config import *
from checks import *
from reader import *
from analyzer import *
from reporter import *
# print(*list_logs(),sep ="\n")
# print(*list_of_all_external_IPs(),sep ="\n")
# print(*list_of_all_sensitive_ports(),sep ="\n")
# print(*filtering_by_size(),sep="\n")
# print(*tag_logs(),sep="\n")
print(set_logs_and_count())
print(set_ports_and_protokol())