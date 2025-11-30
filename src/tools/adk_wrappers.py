from typing import Dict, List, Any
from google.adk.tools import FunctionTool as tool

from tools.ingestion import ingest_transactions as original_ingest_transactions
from tools.ingestion import ingest_pos as original_ingest_pos
from memory.store import persist_data as original_persist_data
from memory.store import load_data as original_load_data

@tool
def ingest_transactions_tool(source: str) -> List[Dict[str, Any]]:
    """
    Ingests transactions from a CSV file or API source.
    
    Args:
        source: Path to CSV file or API endpoint string.
    """
    return original_ingest_transactions(source)

@tool
def ingest_pos_tool(source: str) -> Dict[str, Any]:
    """
    Ingests POS data (sales history and inventory snapshot).
    
    Args:
        source: Path to CSV file or API endpoint.
    """
    return original_ingest_pos(source)

@tool
def persist_data_tool(key: str, data: Any) -> bool:
    """
    Saves data to the persistent store under the given key.
    
    Args:
        key: The key to store data under.
        data: The data to store.
    """
    return original_persist_data(key, data)

@tool
def load_data_tool(key: str) -> Any:
    """
    Retrieves data from the persistent store by key.
    
    Args:
        key: The key to retrieve data for.
    """
    return original_load_data(key)
