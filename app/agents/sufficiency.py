def internal_sufficient(chunks, min_score=0.65):

    if not chunks:
        return False

    high = [c for c in chunks if c.get("score", 0) >= min_score]

    return len(high) >= 2
