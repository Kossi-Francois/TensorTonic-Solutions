import numpy as np

def rmsprop_step(
    w: list,
    g: list,
    s: list,
    lr: float = 0.001,
    beta: float = 0.9,
    eps: float = 1e-8,
) -> tuple[list, list]:
    """
    Returns (new_w, new_s) with the same shapes as the inputs.
    """
    # Write code here
    # let st the weighted average
    # st = B1 . st-1 + (1-B1). gt²
    # wt = wt-1 - [(n/(sqt(st + epsilon))] . gt

    new_w, new_s = [], []
    for (wi, si, gi) in zip(w, s, g):
        if type(wi) == list: 
            new_wi, new_si = rmsprop_step(wi, gi, si, lr, beta, eps)
        else: 
            new_si = beta * si + (1-beta) * gi * gi
            new_wi = wi - lr/(np.sqrt(new_si + eps)) * gi

        new_w.append(new_wi)
        new_s.append(new_si)
        
    return new_w, new_s