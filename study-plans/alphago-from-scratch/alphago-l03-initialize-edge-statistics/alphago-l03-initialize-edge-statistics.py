import numpy as np

def initialize_mcts_edges(policy_logits: np.ndarray, legal_mask: np.ndarray) -> dict:
    """
    Returns: N as an int64 array; W, Q, and P as float64 arrays in a dictionary.
    """
    legal_actions = [ logit for (logit, mask) in zip(policy_logits, legal_mask ) if mask ]

    max_legal_logit = max(legal_actions)
    denominator = sum([ np.exp(logit - max_legal_logit) for logit in  legal_actions ])

    prior = [ int(mask) * np.exp(logit- max_legal_logit)/denominator  for (logit, mask) in zip(policy_logits, legal_mask )  ]

    n = len(policy_logits )
    return {"N":[0 for _ in range(n) ], "W":[0 for _ in range(n) ], "Q":[0 for _ in range(n) ], "P": prior}
