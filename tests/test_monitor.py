from monitoring.system_monitor import get_system_metrics
from monitoring.health_check import check_resource


def test_system_metrics():
    metrics = get_system_metrics()

    assert "hostname" in metrics
    assert "cpu_usage" in metrics
    assert "ram_usage" in metrics
    assert "disk_usage" in metrics

    assert 0 <= metrics["cpu_usage"] <= 100
    assert 0 <= metrics["ram_usage"] <= 100
    assert 0 <= metrics["disk_usage"] <= 100


def test_cpu_healthy():
    result = check_resource("CPU", 30, 70, 90)
    assert result.startswith("HEALTHY")


def test_cpu_warning():
    result = check_resource("CPU", 75, 70, 90)
    assert result.startswith("WARNING")


def test_cpu_critical():
    result = check_resource("CPU", 95, 70, 90)
    assert result.startswith("CRITICAL")
