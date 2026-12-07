"""datacloud-py-lww-element-crdt — Conflict-Free Replicated Data Type (LWW-Map CRDT) state merger."""
def merge_lww(map_a, map_b):
    out = dict(map_a)
    for k, (ts, val) in map_b.items():
        if k not in out or ts >= out[k][0]: out[k] = (ts, val)
    return out
