"""
Blockchain-style Logger for Federated Learning Model Updates
Simulates blockchain logging by storing model update hashes with timestamps
"""

import hashlib
import time
import json
from pathlib import Path
from typing import List, Optional, Dict, Any
import numpy as np


LOG_PATH = Path("blockchain/block_log.txt")
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)


def model_weights_hash(weights: List[np.ndarray]) -> str:
    """
    Create a SHA-256 hash from model weights to represent the model state.
    This serves as a lightweight proxy for a model fingerprint in the blockchain.
    
    Uses the first few weight arrays to keep hashing time reasonable while
    maintaining sufficient uniqueness for model identification.
    
    Args:
        weights: List of numpy arrays representing model weights.
        
    Returns:
        Hexadecimal string representation of the SHA-256 hash.
    """
    hasher = hashlib.sha256()
    
    # Use first 3 weight arrays to balance uniqueness and performance
    for i, w in enumerate(weights):
        if i >= 3:
            break
        # Convert to bytes deterministically
        hasher.update(w.tobytes())
    
    return hasher.hexdigest()


def log_to_blockchain(
    weights: List[np.ndarray], 
    round_num: int, 
    node_id: Optional[str] = None,
    additional_metadata: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Log a model update to the blockchain-style log file.
    
    Each entry contains:
    - Round number
    - Node identifier (client ID or "aggregator")
    - Timestamp
    - Model hash (SHA-256)
    - Optional additional metadata
    
    Args:
        weights: Model weights to hash and log.
        round_num: Current federated learning round number.
        node_id: Identifier for the node (client ID or "aggregator").
        additional_metadata: Optional dictionary of additional data to log.
        
    Returns:
        Dictionary containing the logged entry.
    """
    h = model_weights_hash(weights)
    
    entry = {
        "round": int(round_num),
        "node": str(node_id) if node_id is not None else "aggregator",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        "model_hash": h,
        "hash_short": h[:12]  # Short version for readability
    }
    
    # Add additional metadata if provided
    if additional_metadata:
        entry.update(additional_metadata)
    
    # Append to blockchain log file
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    
    print(f"[Blockchain Logger] Round {round_num} | Node: {node_id} | Hash: {h[:12]}...")
    
    return entry


def read_blockchain_log() -> List[Dict[str, Any]]:
    """
    Read all entries from the blockchain log file.
    
    Returns:
        List of dictionaries, each representing a logged entry.
    """
    entries = []
    
    if not LOG_PATH.exists():
        return entries
    
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    entries.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    
    return entries


def get_blockchain_stats() -> Dict[str, Any]:
    """
    Get statistics about the blockchain log.
    
    Returns:
        Dictionary containing statistics (total entries, rounds, nodes, etc.)
    """
    entries = read_blockchain_log()
    
    if not entries:
        return {
            "total_entries": 0,
            "rounds": 0,
            "unique_nodes": 0,
            "first_timestamp": None,
            "last_timestamp": None
        }
    
    rounds = set(e["round"] for e in entries)
    nodes = set(e["node"] for e in entries)
    timestamps = [e["timestamp"] for e in entries]
    
    return {
        "total_entries": len(entries),
        "rounds": len(rounds),
        "unique_nodes": len(nodes),
        "first_timestamp": min(timestamps) if timestamps else None,
        "last_timestamp": max(timestamps) if timestamps else None
    }

