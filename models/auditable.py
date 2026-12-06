from datetime import datetime


class Auditable:
    """Mixin class: gives any class an audit trail (used for multiple inheritance)."""

    def log_action(self, action):
        if not hasattr(self, "_audit_log"):
            self._audit_log = []
        self._audit_log.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} - {action}")

    def get_audit_log(self):
        return list(getattr(self, "_audit_log", []))
