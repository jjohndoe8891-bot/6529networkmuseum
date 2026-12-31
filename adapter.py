import json
import subprocess
import sys

sys.path.insert(0, "scripts")
from stream_adapter import StreamAdapterError, museum_envelope_to_stream_record

path = "records/entities/6529NM-ACC-ENT-0001.json"
for name, revision in (("before #175", "732fc51c^"), ("main", "d7f852ee")):
    commit = subprocess.check_output(["git", "rev-parse", revision], text=True).strip()
    record = json.loads(subprocess.check_output(["git", "show", f"{commit}:{path}"]))
    try:
        museum_envelope_to_stream_record(
            record["envelope"], source_commit=commit, source_path=path,
            source_payload=record["payload"], source_root=".")
        print(f"{name}: accepted")
    except StreamAdapterError as error:
        print(f"{name}: {error}")
