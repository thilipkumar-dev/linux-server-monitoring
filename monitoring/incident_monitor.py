from monitoring.system_monitor import get_system_metrics
from monitoring.health_check import check_server_health
from database.db_operations import save_incidents

if __name__ == "__main__":

    metrics = get_system_metrics()

    print("\n========== INCIDENT MONITORING ==========\n")

    alerts = check_server_health()

    for alert in alerts:
        print(alert)

    save_incidents(alerts, metrics["hostname"])

    print("\n=========================================")
