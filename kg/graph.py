class Node: 
    def __init__(self, id, kind, attributes=None): 
        self.id = id  
        self.kind = kind  # Pokemon / move / type 
        self.attributes = attributes if attributes is not None else {} 
    

class Edge: 
    def __init__(self, src, target, relation, weight=1.0): 
        self.src = src 
        self.target = target 
        self.relation = relation 
        self.weight = weight 

class KnowledgeGraph: 
    def __init__(self): 
        self.nodes = {}
        self.adj = {}
    
    def add_node(self, node): 
        self.nodes[node.id] = node 
        if node.id not in self.adj: 
            self.adj[node.id] = [] 

    def add_edge(self, edge):
        if edge.src not in self.nodes or edge.target not in self.nodes:
            raise ValueError(f"Both nodes must exist before adding edge: {edge.src} -> {edge.target}")
        self.adj[edge.src].append(edge)

def get_edges(self, node_id, relation = None): 
    if 