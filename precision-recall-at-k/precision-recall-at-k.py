def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    # Rk the set of top-K recommended items (with |Rk| = K) and T the set of truly relevant items
    # Precision@K = (|Rk n T|) / K
    # Call@K = (|Rk n T| )/ |T|
    # F1@K = 2 * (Precision@K * Call@K) / ( Precision@K + Call@K )
    # AP = (1/|T|) * Sum_k=1^K(Precision@K * rel(k))
    # MPA : Mean of average precision
    top_k = set(recommended[:k])
    relevant_ = set(relevant)
    intersection_len = len(top_k.intersection(relevant_))
    precision_at_k = intersection_len/k
    recall_at_k    = intersection_len/len( relevant )
    
    return [precision_at_k, recall_at_k]