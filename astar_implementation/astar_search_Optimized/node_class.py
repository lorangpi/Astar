# imports and setup
import math
from utils import get_Haversine_distance

class TreeNode:
    '''Object for storing search-tree node data.
    
       Members: 
       --------
       state: name of the city
       cost: cumulative distance
       heuristic: distance, using the Haversine formula, from city1 to city2
       parent: TreeNode that led to this node in search
           Note: will be None if and only if this is starting state
           
        Implicits
        ---------
        String conversion: defined based upon state.
        Comparison: lt (<) operator compares cost.
        
        Methods
        -------
        isGoal: returns true if and only if this node's state is identical to GOAL_STATE
        
        pathCost: returns cost + next_city.cost if supplied with node that has self as parent
            Note: will return arbitrarily large value if node has a different parent
    '''
    GOAL_STATE = None

    def __init__(self, state, cost=0, parent=None):
        self.state = state
        self.cost = cost
        self.heuristic = get_Haversine_distance(state, self.GOAL_STATE)
        self.parent = parent
        self.fn = self.cost + self.heuristic
        
    def __lt__(self, next_node):
        return self.fn < next_node.fn
    
    def __str__(self):
        return self.state
    
    def isGoal(self):
        return str(self) == self.GOAL_STATE
    
    def pathCost(self, next_node):
        if next_node.parent == self:
            return self.cost + next_node.cost
        
        return math.inf