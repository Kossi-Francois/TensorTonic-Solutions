import numpy as np

def go_group_liberties(board: list, row: int, col: int) -> tuple:
    """
    Returns: a tuple of two sorted coordinate lists: group and liberties.
    """
    n, m = len(board), len(board[0])
    color = board[row][col]
    opposite_color = -1 * color
    space = 0

    def inBound(point):
        assert len(point ) == 2
        if point[0] >= 0 and point[0] < n and point[1] >= 0 and point[1] < m: return True
        else: return False

    def get_nbh(point):
        dirs = [(0, +1), (0, -1), (-1, 0), (+1, 0)]
        nbh = [ (point[0] + dir[0], point[1] + dir[1])  for dir in dirs]
        return [ elt for elt in nbh if (inBound(elt) and board[ elt[0]][elt[1]] != opposite_color)]

    queue = [(row, col)]
    group, liberties = [(row, col)], []
    
    while len(queue) != 0:
        node = queue.pop()
        for elt in get_nbh(node):
            if board[ elt[0]][elt[1]] == space:
                if elt not in liberties: liberties.append(elt)
            
            elif elt not in group:
                queue.append(elt)
                group.append(elt)

    group.sort()
    liberties.sort()
    return (group, liberties)
