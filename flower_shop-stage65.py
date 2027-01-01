# === Stage 65: Роли доступа ===
# Project: FlowerShop
"""FlowerShop stage 65: simple roles and access checks.

Defines two roles (reader, editor) and a helper that verifies a role
can perform an action before data is changed.
"""

READER = "reader"
EDITOR = "editor"

# Permissions granted to each role.
ROLE_PERMISSIONS = {
    READER: {"read"},
    EDITOR: {"read", "write"},
}


def has_permission(role, action):
    return action in ROLE_PERMISSIONS.get(role, set())


def require_editor(role):
    return role == EDITOR


def require_reader(role):
    return role in (READER, EDITOR)


def can_update(role, bouquet_id):
    return require_editor(role)


def can_view(role, bouquet_id):
    return require_reader(role)


def check_access(role, action, resource_id):
    allowed = ROLE_PERMISSIONS.get(role, set())
    if action == "read":
        return "read" in allowed
    if action == "write":
        return "write" in allowed
    raise ValueError(f"unknown action: {action}")


def assign_role(user_id, role):
    if role not in ROLE_PERMISSIONS:
        raise ValueError(f"unknown role: {role}")
    return role


def grant_role(role, action):
    if role not in ROLE_PERMISSIONS:
        raise ValueError(f"unknown role: {role}")
    if action not in ("read", "write"):
        raise ValueError(f"unknown action: {action}")
    ROLE_PERMISSIONS[role].add(action)


def revoke_role(role, action):
    if role not in ROLE_PERMISSIONS:
        raise ValueError(f"unknown role: {role}")
    if action not in ROLE_PERMISSIONS[role]:
        raise KeyError(f"action not granted: {action}")
    ROLE_PERMISSIONS[role].discard(action)


if __name__ == "__main__":
    print(has_permission(READER, "read"))
    print(has_permission(READER, "write"))
    print(has_permission(EDITOR, "write"))
    print(can_update(READER, "b1"))
    print(can_view(READER, "b1"))
    print(assign_role("u1", EDITOR))
    grant_role(READER, "write")
    print(has_permission(READER, "write"))
    revoke_role(READER, "write")
    print(has_permission(READER, "write"))
    try:
        check_access("guest", "read", "b1")
    except ValueError as err:
        print(err)
