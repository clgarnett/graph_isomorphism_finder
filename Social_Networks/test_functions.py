import networkx as nx
import matplotlib.pyplot as plt



def graphs_equal(g1:nx.Graph,g2:nx.Graph):
    return nx.edges(g1) == nx.edges(g2)



def test_text_wise(G1:nx.Graph, G2:nx.Graph, iso:dict):
    print('iso:     ', iso)
    print()
    G1_edges = sorted([sorted([e[0],e[1]]) for e in G1.edges()])
    G2_edges = sorted([sorted([e[0],e[1]]) for e in G2.edges()])
    print(f'{G1.name} edges:    \n {G1_edges}\n')
    print(f'{G2.name} edges:    \n {G2_edges}\n')
    
    G1_iso_edges = [[iso[e[0]],iso[e[1]]] for e in G1.edges()]
    G1_iso_edges_sorted = sorted([sorted([e[0],e[1]]) for e in G2.edges()])
    
    print(f'{G1.name} --> {G2.name} with isomorphism edges:     \n {G1_iso_edges} \n')
    print(f'Edges above, sorted:\n{G1_iso_edges_sorted}\n')
    
    G1_iso_graph = nx.from_edgelist(G1_iso_edges)
    
    print(f'{G1.name} iso = {G2.name}, graph test:', graphs_equal(G2, G1_iso_graph))
    if G1_iso_edges_sorted == G2_edges:
        print(f'{G1.name} iso = {G2.name}, sorted edges test:', G1_iso_edges_sorted == G2_edges)
    else:
        print(f'{G1.name} iso != {G2.name}')
        print()
        print(f'Edges in {G1.name} iso not in {G2.name}:{[e for e in G1_iso_edges if e not in G2_edges]}')
        print()
        print(f'Edges in {G2.name} not in {G1.name} iso:{[e for e in G2_edges if e not in G1_iso_edges]}')
        print()
        print(f'Edges in both:{[e for e in G2_edges if e in G1_iso_edges]}')



def test_visual(G1:nx.graph, G2:nx.graph, iso:dict):
    fig, axs = plt.subplots(2, 2, figsize=(10, 8))
    G1_shifted = {i:nx.circular_layout(G1)[iso[i]] for i in range(len(iso))}
    G2_shifted = {iso[i]:nx.circular_layout(G2)[i] for i in range(len(iso))}

    nx.draw(G1, nx.circular_layout(G1), ax=axs[0, 0], with_labels=True, font_weight='bold', node_color="lime", width=0.5)
    axs[0, 0].set_title(G1.name)
    nx.draw(G2, nx.circular_layout(G2), ax=axs[0, 1], with_labels=True, font_weight='bold', node_color="orange", width=0.5)
    axs[0, 1].set_title(G2.name)
    nx.draw(G2, G2_shifted, ax=axs[1, 0], with_labels=True, font_weight='bold', node_color="orange", width=0.5)
    axs[1, 0].set_title(f'{G2.name} shifted')
    nx.draw(G1, G1_shifted, ax=axs[1, 1], with_labels=True, font_weight='bold', node_color="lime", width=0.5)
    axs[1, 1].set_title(f'{G1.name} shifted')

    fig.suptitle(f'Visual isomorphism display between {G1.name} and {G2.name}', fontsize=16)
    plt.savefig(f'Social_Networks/Iso_from_{G1.name}_to_{G2.name}.png')
    plt.show()

def draw_graphs(graphs:list):
    i = 0
    for G1 in graphs:
        i += 0.1
        nx.draw(G1, nx.circular_layout(G1), with_labels=True, font_weight='bold', node_color=[0.6-i,1-0.5*i,2*i], style=':')
        plt.title(f'{G1.name} circular')
        plt.savefig(f'social_networks_{G1.name}_circular',bbox_inches='tight')
        plt.show()