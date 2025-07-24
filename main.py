import networkx as nx
import pandas as pd
import matplotlib.pyplot as plot
import openpyxl as op


EXCEL_FILE = pd.read_excel(r'C:\Users\saeed\OneDrive\Desktop\Assignment3_Dataset.xlsx')

# create graph
graph = nx.Graph()
for i in range(0, len(EXCEL_FILE)):
    graph.add_edge(EXCEL_FILE.iloc[i, 0], EXCEL_FILE.iloc[i, 1])

nx.draw(graph)
plot.show()


nodeList = graph.nodes()


print('Degree of all nodes:')
for node in nodeList:
    print(node, ' = ', graph.degree(node))

# degree centrality
print('Degree Centrality')
degreeCentrality = nx.degree_centrality(graph)
print(degreeCentrality)

# betweeness centrality
print('Betweeness Centrality')
betCentrality = nx.betweenness_centrality(graph)
print(betCentrality)

# closeness centrality
print('Closeness Centrality')
close = nx.closeness_centrality(graph)
print(close)

