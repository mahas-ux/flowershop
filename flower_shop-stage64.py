# === Stage 64: Профили пользователей ===
# Project: FlowerShop
import json
import os
import datetime


class UserProfile:
    def __init__(self, user_id, name, role="buyer"):
        self.user_id = user_id
        self.name = name
        self.role = role
        self.is_active = False

    def __repr__(self):
        return f"UserProfile(id={self.user_id}, name={self.name!r}, role={self.role!r}, active={self.is_active})"

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "role": self.role,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            user_id=data["user_id"],
            name=data["name"],
            role=data.get("role", "buyer"),
            is_active=bool(data.get("is_active", False)),
        )


class ProfileManager:
    def __init__(self, storage_path="profiles.json"):
        self.storage_path = storage_path
        self.profiles = self._load_profiles()

    def _load_profiles(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, "r", encoding="utf-8") as fh:
                raw = json.load(fh)
            return [UserProfile.from_dict(item) for item in raw]
        return []

    def _save_profiles(self):
        with open(self.storage_path, "w", encoding="utf-8") as fh:
            json.dump([p.to_dict() for p in self.profiles], fh, indent=2, ensure_ascii=False)

    def add_profile(self, user_id, name, role="buyer"):
        existing = [p for p in self.profiles if p.user_id == user_id]
        if existing:
            raise ValueError(f"Profile with id {user_id} already exists")
        new_profile = UserProfile(user_id, name, role)
        self.profiles.append(new_profile)
        self._save_profiles()
        return new_profile

    def list_profiles(self):
        return list(self.profiles)

    def get_active_profile(self):
        for profile in self.profiles:
            if profile.is_active:
                return profile
        return None

    def set_active_profile(self, user_id):
        for profile in self.profiles:
            if profile.user_id == user_id:
                for other in self.profiles:
                    other.is_active = False
                profile.is_active = True
                self._save_profiles()
                return profile
        return None

    def delete_profile(self, user_id):
        remaining = [p for p in self.profiles if p.user_id != user_id]
        changed = len(remaining) != len(self.profiles)
        self.profiles = remaining
        if changed:
            self._save_profiles()
            return True
        return False


def create_default_profiles(manager):
    manager.add_profile(user_id=1, name="Alice", role="admin")
    manager.add_profile(user_id=2, name="Bob", role="buyer")
    manager.set_active_profile(1)
    return manager


def current_user_info(manager):
    active = manager.get_active_profile()
    if active is None:
        return None
    return {
        "user_id": active.user_id,
        "name": active.name,
        "role": active.role,
        "assembled_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
