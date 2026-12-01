import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kafka_producer import resolve_kafka_bootstrap


def test_spring_bootstrap_wins_over_vault_kafka_dig():
    env = {
        "KAFKA_BOOTSTRAP_SERVERS": "kafka-dig.infra.svc.cluster.local:9092",
        "SPRING_KAFKA_BOOTSTRAP_SERVERS": "kafka-dev.asrax.in:9094",
        "PROJ_KAFKA_BOOTSTRAP_SERVERS": "kafka-dev.asrax.in:9094",
    }
    assert resolve_kafka_bootstrap(env) == "kafka-dev.asrax.in:9094"


def test_falls_back_to_kafka_bootstrap_servers():
    assert resolve_kafka_bootstrap(
        {"KAFKA_BOOTSTRAP_SERVERS": "localhost:9092"}
    ) == "localhost:9092"


def test_default_when_unset():
    assert resolve_kafka_bootstrap({}) == "localhost:9092"
