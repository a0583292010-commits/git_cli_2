import csv
def list_logs():
    with open("C:\\Users\\משתמש\\PycharmProjects\\PythonProject1\\network_traffic.log","r",newline="",encoding="utf8") as logs:
        read_logs = csv.reader(logs)
        all_logs = [line for line in read_logs]
    return all_logs


def set_logs_and_count():
    ips = [log[1] for log in list_logs()]
    return {ip: ips.count(ip) for ip in set(ips)}


