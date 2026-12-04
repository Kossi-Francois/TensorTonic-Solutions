import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    # Write code here
    # Admam Optimizer step
    # momentum:: mt = β₁.mt-1 + (1-β₁).gt :: with β₁ is typically 0.9, 90% of the previous direction carries over and 10% comes from the new gradient.
    # RMSProp:: vt = β2.vt-1 + (1-β2).gt² :: learning rate scaling: Parameters with large gradient get smaller effective learning rates and inversly for params wih smaller grad

    #bias correction:
    # mt = mt/(1 - B_1^t)
    # vt = vt/(1 - B_2^t)

    # Wt = Wt-1 - [ η / (sqrt(vt) + € ) ] . mt
    
    m = [ beta1 * mi + (1-beta1) * gradi         for (mi, gradi) in zip(m, grad)  ]
    v = [ beta2 * vi + (1-beta2) * gradi *gradi  for (vi, gradi) in zip(v, grad)  ]

    m_hat = [mi/(1-beta1**t) for mi in m]
    v_hat = [vi/(1-beta2**t) for vi in v]

    param = [wi - lr * mi/(np.sqrt(vi) + eps) for (wi, mi, vi) in zip(param, m_hat,v_hat)]
    return (param, m, v)