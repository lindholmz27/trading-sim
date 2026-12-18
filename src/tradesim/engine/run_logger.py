from datetime import datetime, timezone


class RunLogger:
    def __init__(self):
        self.records = []

    def record(self, event: str, **fields) -> None:
        self.records.append({"event": event, "ts": datetime.now(timezone.utc).isoformat(), **fields})

    def write_jsonl(self, path) -> None:
        import json

        with open(path, "w") as f:
            for record in self.records:
                f.write(json.dumps(record, default=str) + "\n")
