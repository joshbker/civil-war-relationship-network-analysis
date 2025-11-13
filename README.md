# Civil War Network Analysis - Data Structure

## Files Included

### 1. civil_war_edges.csv
This file contains all character relationships (edges in the network).

**Columns:**
- `Character1`: First character in the relationship
- `Character2`: Second character in the relationship
- `Team1`: Team affiliation of Character1 (Team Cap or Team Iron Man)
- `Team2`: Team affiliation of Character2
- `ConnectionStrength`: Strength of relationship on 1-5 scale
  - 5 = Very strong (best friends, childhood friends, romantic)
  - 4 = Strong (close allies, teammates)
  - 3 = Moderate (acquaintances, former teammates)
  - 2 = Weak (brief encounters, opponents)
  - 1 = Very weak (strangers, antagonistic)
- `ConnectionType`: Type of relationship (e.g., best_friends, allies, opponents)

**Total Edges:** 66 unique relationships

### 2. civil_war_nodes.csv
This file contains character attributes (nodes in the network).

**Columns:**
- `Character`: Character name
- `Team`: Team affiliation (Team Cap or Team Iron Man)
- `Role`: Role in the conflict (Leader or Fighter)
- `PowerLevel`: Combat power on 1-10 scale
- `PreviousMoviesAppearances`: Number of MCU movies before Civil War
- `Motivation`: Primary motivation in the conflict

**Total Nodes:** 12 characters

## Team Breakdown

**Team Cap (6 members):**
- Captain America (Leader)
- Winter Soldier
- Falcon
- Hawkeye
- Scarlet Witch
- Ant-Man

**Team Iron Man (6 members):**
- Iron Man (Leader)
- War Machine
- Black Widow
- Vision
- Black Panther
- Spider-Man

## Network Analysis Metrics You Can Calculate

### 1. Network Density
- **Within Team Cap:** Count edges where both Team1 and Team2 = "Team Cap"
- **Within Team Iron Man:** Count edges where both Team1 and Team2 = "Team Iron Man"
- **Between Teams:** Count edges where Team1 ≠ Team2
- Formula: Density = (Actual Edges) / (Possible Edges)

### 2. Betweenness Centrality
- Use the edge list to build a network graph
- Calculate shortest paths between all character pairs
- Characters that appear on many shortest paths have high betweenness
- **Expected high scorers:** Black Widow (bridges both teams), Captain America, Iron Man

### 3. Community Detection
- Use algorithms like Louvain or Modularity
- Ignore the Team column initially
- See if the algorithm naturally groups characters into Cap vs Iron Man teams
- Measures how well the connection patterns match the team split

### 4. Cross-Team Connections
- Filter edges where Team1 ≠ Team2
- Analyze ConnectionStrength for cross-team relationships
- **Key bridges:** Black Widow (close to both Cap and Iron Man), Vision-Scarlet Witch relationship

### 5. Degree Centrality
- Count how many connections each character has
- Weight by ConnectionStrength for weighted degree
- **Expected high scorers:** Captain America, Iron Man, Black Widow

### 6. Clustering Coefficient
- Measures how connected a character's friends are to each other
- Formula: (Actual connections between neighbors) / (Possible connections between neighbors)

## Python Analysis Starter Code

```python
import pandas as pd
import networkx as nx

# Load data
edges = pd.read_csv('civil_war_edges.csv')
nodes = pd.read_csv('civil_war_nodes.csv')

# Create network graph
G = nx.Graph()

# Add nodes with attributes
for _, row in nodes.iterrows():
    G.add_node(row['Character'], 
               team=row['Team'],
               power=row['PowerLevel'])

# Add edges with weights
for _, row in edges.iterrows():
    G.add_edge(row['Character1'], 
               row['Character2'],
               weight=row['ConnectionStrength'],
               type=row['ConnectionType'])

# Calculate metrics
betweenness = nx.betweenness_centrality(G, weight='weight')
degree = nx.degree_centrality(G)
clustering = nx.clustering(G)

# Community detection
from networkx.algorithms import community
communities = community.greedy_modularity_communities(G)

# Cross-team analysis
cross_team = edges[edges['Team1'] != edges['Team2']]
print(f"Cross-team connections: {len(cross_team)}")
```

## Interesting Analysis Questions

1. **Which characters are the biggest bridges between the two teams?**
   - Look at high betweenness centrality for characters with cross-team connections

2. **Are the teams internally cohesive?**
   - Compare within-team vs between-team density

3. **Does Black Widow belong on Team Iron Man?**
   - Analyze her connection strengths to both teams

4. **How does the Vision-Scarlet Witch relationship affect the network?**
   - They're the strongest cross-team romantic connection (strength 5)

5. **New vs established characters - how well integrated?**
   - Compare PreviousMoviesAppearances with degree centrality
   - Spider-Man and Black Panther are new (0 previous), Ant-Man (1 previous)

6. **Power distribution across teams**
   - Compare average PowerLevel between teams
   - Team Iron Man has Vision (10) - the most powerful

## Notes on Data Quality

- Connection strengths are based on movie interactions and established MCU relationships
- Some relationships (like Ant-Man meeting most characters) are brief and rated lower
- Black Widow's team placement is notable - she fights for Iron Man but has deep Cap connections
- Scarlet Witch and Vision's romantic tension is emerging during this film
- Black Panther is driven by vengeance, making him less integrated initially
