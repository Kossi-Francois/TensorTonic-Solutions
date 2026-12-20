import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    # let X, Y be random discret variables, a, b, and c be constant € R
    # E[x] = SUM_i_n (xi * P(X=xi))
    # E[a] = a
    # E[aX+b] = aE[x] + b
    # E[X + Y] = E[X] + E[Y], whether X and Y are dependent or not
    # E[X . Y] = E[X] . E[Y], if X and Y are NOT dependent
    # E[X . Y] = E[X] . E[Y] + Cov(X, Y), if X and Y ARE dependent
    # VAR(X) = E[X²] - (E[x])²
    # E[X|Y=y] = SUM_x( x . P(X=x|Y=y) )
    # E[x] = E[E[X|Y]] = SUM_y ( E[X|Y=y] . P(Y=y) ) = SUM_y ( SUM_x( x . P(X=x|Y=y) ) . P(Y=y) )

    return sum([xi * pi  for (xi, pi) in zip (x, p)])
    