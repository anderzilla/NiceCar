from nicecar_worker.main import health_snapshot


def test_worker_health_snapshot() -> None:
    snapshot = health_snapshot()
    assert snapshot["service"] == "nicecar-worker"
    assert snapshot["status"] == "ok"
