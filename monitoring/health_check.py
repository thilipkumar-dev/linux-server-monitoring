from monitoring.system_monitor import get_system_metrics
CPU_WARNING = 70
CPU_CRITICAL = 90

RAM_WARNING = 75
RAM_CRITICAL = 90

DISK_WARNING = 75
DISK_CRITICAL = 90


def check_resource(name, usage, warning, critical):

    if usage >= critical:
        return f"CRITICAL: {name} usage is {usage}%"

    elif usage >= warning:
        return f"WARNING: {name} usage is {usage}%"

    else:
        return f"HEALTHY: {name} usage is {usage}%"


def check_server_health():

    metrics = get_system_metrics()

    alerts = []

    alerts.append(
        check_resource(
            "CPU",
            metrics["cpu_usage"],
            CPU_WARNING,
            CPU_CRITICAL
        )
    )

    alerts.append(
        check_resource(
            "RAM",
            metrics["ram_usage"],
            RAM_WARNING,
            RAM_CRITICAL
        )
    )

    alerts.append(
        check_resource(
            "DISK",
            metrics["disk_usage"],
            DISK_WARNING,
            DISK_CRITICAL
        )
    )

    return alerts


if __name__ == "__main__":

    print("\n========== SERVER HEALTH REPORT ==========\n")

    health_report = check_server_health()

    for alert in health_report:
        print(alert)

    print("\n==========================================")

    print("\n========== ALERT TEST ==========")
