import json
import threading
import time
from datetime import datetime, timezone
from pathlib import Path


LOG_VERSION = 1

class EventLog:
    """Append-only JSONL logs: one file per trial, plus an 'untrialed' file per room."""

    def __init__(self, log_dir="logs"):
        self.dir = Path(log_dir)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.run_stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        self._lock = threading.RLock()
        self._seq = {}                       # file key -> last sequence number

        self._state_path = self.dir / "active_sessions.json"
        self.active = {}                     # room -> {"session_id": ..., "round": ... }
        if self._state_path.exists():
            self.active = json.loads(self._state_path.read_text())

    # --- sessions and rounds ---------------------------------------------------------

    def active_session(self, room):
        return self.active.get(room)

    def session_exists(self, session_id):
        return (self.dir / f"{session_id}.jsonl").exists()

    def open_session(self, room, session_id, meta):
        """
        The session already exists (it may still be waiting to begin):
        Start the log here
        """
        with self._lock:
            path = self.dir / f"{session_id}.jsonl"
            if path.exists():
                raise ValueError(f"session {session_id} already has a log file")
            self.active[room] = {"session_id": session_id, "round": None}
            self._save_state()
            return self.record(room, "session_open",
                               payload={"log_version": LOG_VERSION, **meta})

    def start_session(self, room, payload=None):
        """
        The session's rounds begin (after waiting/count down)
        """
        return self.record(room, "session_start", payload=payload)
        
    def set_round(self, room, round_no):
        with self._lock:
            session = self.active.get(room)
            if session is None:
                raise ValueError(f"no active session in room {room}")

            if round_no is not None and session["round"] is not None:
                raise ValueError(f"round {session['round']} is still active in room {room}")

            session["round"] = round_no
            self._save_state()
        
    def end_session(self, room, payload=None):
        with self._lock:
            session = self.active.get(room)
            if session and session["round"] is not None:
                self.record(room, "round_end",
                            payload={"round": session["round"],
                                     "reason": "session_end"})
                session["round"]=None
            event = self.record(room, "session_end", payload=payload)
            self.active.pop(room, None)
            self._save_state()
            return event

    def _save_state(self):
        tmp = self._state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.active, indent=2))
        tmp.replace(self._state_path)

    # --- recording ------------------------------------------------------

    def _file_key(self, room):
        session = self.active.get(room)
        if session:
            return session["session_id"]
        return f"{room}_nosession_{datetime.now():%Y%m%d}"

    def _next_seq(self, key, path):
        if key not in self._seq:
            self._seq[key] = self._last_seq(path)
        self._seq[key] += 1
        return self._seq[key]

    @staticmethod
    def _last_seq(path):
        """Recover the last sequence number from an existing file (after a restart)."""
        if not path.exists():
            return 0
        last = 0
        with open(path) as f:
            for line in f:
                try:
                    last = json.loads(line)["seq"]
                except (ValueError, KeyError):
                    pass
        return last


    def _jsonable(obj):
        """
        Last-resort encoder: logging must never fail on an odd value or error
        """
        if hasattr(obj, "model_dump"):
            return obj.model_dump()
        if isinstance(obj, (set, frozenset)):
            return sorted(obj, key=str)

        return str(obj)
    
    
    def record(self, room, event_type, sender=None, kind=None, payload=None):
        with self._lock:
            key = self._file_key(room)
            path = self.dir / f"{key}.jsonl"
            session = self.active.get(room) or {}
            event = {
                "seq": self._next_seq(key, path),
                "ts": datetime.now(timezone.utc).isoformat(),
                "t_mono": time.monotonic(),
                "server_run": self.run_stamp,
                "session_id": session.get("session_id"),
                "round": session.get("round"),
                "room": room,
                "type": event_type,
                "sender": sender,
                "kind": kind,
                "payload": payload or {},
            }
            with open(path, "a") as f:
                f.write(json.dumps(event, default=self._jsonable) + "\n")
            return event
