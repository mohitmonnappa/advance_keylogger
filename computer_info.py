import socket, platform, requests


def get_hostname():
    hostname = socket.gethostname()
    return hostname


def get_internal_ip():
    hostname = get_hostname()
    internal_ip = socket.gethostbyname(hostname)
    return internal_ip


def get_platform_info():
    processor_info = platform.processor()
    system = platform.system()
    version = platform.version()
    machine_info = platform.machine()
    return [processor_info, system, version, machine_info]


def get_external_ip():
    try:
        ext_ip = requests.get("https://api.ipify.org").text
        return ext_ip
    except Exception:
        return "Could not get external IP"


def comp_info():
    filename = "computer_info.txt"
    hostname = get_hostname()
    int_ip = get_internal_ip()
    ext_ip = get_external_ip()
    platform_info = get_platform_info()
    with open(filename, 'a') as f:
        f.write("Hostname: " + hostname + "\n")
        f.write("Internal IP: " + int_ip + "\n")
        f.write("processor_info: " + platform_info[0] + "\n")
        f.write("System: " + platform_info[1] + "\n")
        f.write("Version: " + platform_info[2] + "\n")
        f.write("Machine information: " + platform_info[3] + "\n")
        f.write("External IP: " + ext_ip + "\n")


if __name__ == "__main__":
    comp_info()