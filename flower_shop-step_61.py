# === Stage 61: Отмена и повтор ===
# Project: FlowerShop
"""FlowerShop - operation stack for undo and redo of the last action."""

from collections import deque


class OperationStack:
    """A stack that records a single action so it can be undone or redone."""

    def __init__(self):
        self._undo = deque()
        self._redo = deque()

    def push(self, action):
        """Store an action on the undo stack and clear any redo entries."""
        self._redo.clear()
        self._undo.append(action)

    def undo(self):
        """Take the most recent action and move it to the redo stack.

        Returns the action that was undone, or None when the stack is empty.
        """
        if not self._undo:
            return None
        action = self._undo.pop()
        self._redo.append(action)
        return action

    def redo(self):
        """Move the last undone action back onto the undo stack.

        Returns the action that was redone, or None when the stack is empty.
        """
        if not self._redo:
            return None
        action = self._redo.pop()
        self._undo.append(action)
        return action

    def can_undo(self):
        """Report whether there is an action available to undo."""
        return bool(self._undo)

    def can_redo(self):
        """Report whether there is an action available to redo."""
        return bool(self._redo)


def describe_action(action):
    """Return a short human-readable label for an undone or redone action."""
    verb = "undone" if action is None else "redone"
    if action.get("type") == "add_bouquet":
        return f"Bouquet '{action['name']}' {verb}"
    if action.get("type") == "remove_bouquet":
        return f"Bouquet '{action['name']}' {verb}"
    if action.get("type") == "add_flower":
        return f"Flower '{action['name']}' {verb}"
    if action.get("type") == "remove_flower":
        return f"Flower '{action['name']}' {verb}"
    return f"Action {verb}"
