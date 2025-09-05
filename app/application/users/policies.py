class PermissionError(Exception):
    pass

def ensure_admin(role: str) -> None:
    if role != "A":
        raise PermissionError("Solo un usuario con rol 'A' puede crear usuarios.")
