CREATE TABLE IF NOT EXISTS server_metrics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    hostname VARCHAR(100),
    operating_system VARCHAR(50),
    cpu_usage FLOAT,
    ram_usage FLOAT,
    disk_usage FLOAT,
    uptime VARCHAR(100),
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS incidents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    hostname VARCHAR(100),
    resource VARCHAR(50),
    severity VARCHAR(20),
    message VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
