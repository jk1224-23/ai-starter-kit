"""Atomic, read-only-friendly status ledger for AI Security iterations."""
import json
import os
from pathlib import Path
from datetime import datetime, timezone

STATES = {'pending', 'running', 'passed', 'failed', 'blocked'}

def update_status(path, task, status, evidence=None):
    if status not in STATES:
        raise ValueError('invalid status')
    if not task or not isinstance(task, str):
        raise ValueError('task must be a nonempty string')
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(path.read_text())
    except FileNotFoundError:
        data = {'schema_version': 1, 'tasks': {}}
    if data.get('schema_version') != 1 or not isinstance(data.get('tasks'), dict):
        raise ValueError('unsupported status file')
    data['tasks'][task] = {'status': status, 'evidence': evidence or [], 'updated_at': datetime.now(timezone.utc).isoformat()}
    temp = path.with_name(path.name + '.tmp.' + str(os.getpid()))
    try:
        with temp.open('x') as f:
            json.dump(data, f, sort_keys=True, indent=2)
            f.write('\n')
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)
    return data

def read_status(path):
    return json.loads(Path(path).read_text())
