import json
import os
from typing import Any, Dict, Optional

MEMORY_FILE = "data/memory_store.json"

class MemoryStore:
    def __init__(self, filepath: str = MEMORY_FILE):
        self.filepath = filepath
        self._ensure_store_exists()

    def _ensure_store_exists(self):
        if not os.path.exists(os.path.dirname(self.filepath)):
            os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        if not os.path.exists(self.filepath):
            with open(self.filepath, 'w') as f:
                json.dump({}, f)

    def persist_data(self, key: str, data: Any) -> bool:
        """
        Saves data to the persistent store under the given key.
        """
        try:
            with open(self.filepath, 'r') as f:
                store = json.load(f)
            
            store[key] = data
            
            with open(self.filepath, 'w') as f:
                json.dump(store, f, indent=2)
            return True
        except Exception as e:
            print(f"Error persisting data: {e}")
            return False

    def load_data(self, key: str) -> Optional[Any]:
        """
        Retrieves data from the persistent store by key.
        """
        try:
            with open(self.filepath, 'r') as f:
                store = json.load(f)
            return store.get(key)
        except Exception as e:
            print(f"Error loading data: {e}")
            return None

# Global instance for easy access
_store = MemoryStore()

def persist_data(key: str, data: Any) -> bool:
    return _store.persist_data(key, data)

def load_data(key: str) -> Optional[Any]:
    return _store.load_data(key)
