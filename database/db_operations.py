from database.db_connection import get_db_connection


# Function 1: Save server metrics into MySQL
def save_server_metrics(metrics):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO server_metrics
        (hostname, operating_system, cpu_usage, ram_usage,
         disk_usage, uptime)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        metrics["hostname"],
        metrics["operating_system"],
        metrics["cpu_usage"],
        metrics["ram_usage"],
        metrics["disk_usage"],
        metrics["uptime"]
    )

    try:
        cursor.execute(query, values)
        connection.commit()
        print("Server metrics saved to MySQL successfully!")

    finally:
        cursor.close()
        connection.close()


# Function 2: Save server incidents into MySQL
def save_incidents(alerts, hostname):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO incidents
        (hostname, resource, severity, message)
        VALUES (%s, %s, %s, %s)
    """

    try:
        incident_count = 0

        for alert in alerts:

            if alert.startswith("WARNING") or alert.startswith("CRITICAL"):

                severity, message = alert.split(":", 1)

                resource = message.strip().split()[0]

                values = (
                    hostname,
                    resource,
                    severity.strip(),
                    message.strip()
                )

                cursor.execute(query, values)
                incident_count += 1

        connection.commit()

        print(f"{incident_count} incidents saved to MySQL successfully!")

    finally:
        cursor.close()
        connection.close()
