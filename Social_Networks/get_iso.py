import networkx as nx
from test_functions import graphs_equal

def get_iso(G1, G2, s_V1:list=[], debug:bool=False):
    """
    Given two isomorphic graphs G1 and G2, returns a dictionary that takes elements in G1 and
        translates them to elements in G2.
    Assumes that both graphs have nodes equal to 0,1,...,|V|-1
    """
    
    def dict_is_isomorphism(G1,G2,d):
        """
        Checks if a dictionary corresponds to an isomorphism D:G1-->G2. 
        """
        G1_iso = nx.from_edgelist([(d[e[0]],d[e[1]]) for e in nx.edges(G1)])
        return graphs_equal(G1_iso, G2)
    
    V1 = sorted([int(v) for v in G1.nodes()])
    order = len(G1.nodes())
    
    if s_V1 == []: # Only really called upon instantiation of the function
        print('\n ------------------------- \n ### Algorithm Started ### \n -------------------------') if debug else None
        s_V1:list = [int(V1[0])]        
    print(f'\nTrying subgraph {s_V1}') if debug else None
    
    s_G1 = nx.subgraph(G1, sorted(s_V1))
    s_G2 = nx.subgraph(G2, [x for x in range(len(s_V1))])
    
    D = {}
    for i in range(len(s_V1)):
        D[s_V1[i]] = i
        
    
    # Current dict IS an isomorphism
    # ----------------------------------
    def iterate_iso(l:list, start:int): #for lists bdd below by 0
        """
        Returns the list plus the first interger not in the list.  
        :param start: Value with which to start counting.
        :param l: The list. 
        
        Should always return an integer, given our use. 
        """
        for x in range(0, order):
            x += start
            #print(f'l:{l}, x:{x}')
            if x >= order:
            
                l.pop(-1)
                l[-1] += 1
                return l
        
            if x not in l:
                l.append(x)
                return l
            
    if dict_is_isomorphism(s_G1, s_G2, D):
        if len(s_V1) == len(V1):
            D_sorted = {i:D[i] for i in range(len(D))}
            print('\n-----------------------')
            print('GRAPH ISOMORHISM FOUND:\n', D)
            print('-----------------------')
            return D
        
        print('Current dict is isomorphic') if debug else None 
        s_V1 = iterate_iso(s_V1, 0) # commented because (*)
        return get_iso(G1, G2, s_V1)
    
        
    # Current dict is NOT an isomorphism
    # ----------------------------------
    def iterate_not_iso(l:list):
        """
        Returns C+1 where C is the number characterizes by l as a list of base-order digits and trailing zeros are cut.
        :param l: list to iterate over
        """
        if len(l) == 1:
            return [l[0]+1]
        l[-1] += 1
        ticks = 0
        while l[-1] in l[0:-1] and ticks <= order:
            ticks += 1
            l[-1] += 1
            
        if l[-1] >= order:
            l.pop(-1)
            return iterate_not_iso(l)
        return l


    s_V1 = iterate_not_iso(s_V1)
    print(f'Dict is not isomorphic') if debug else None
    return get_iso(G1, G2, s_V1)