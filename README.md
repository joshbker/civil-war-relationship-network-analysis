# Captain America: Civil War - Network Analysis Project

A comprehensive network analysis of character relationships and team dynamics in Marvel's Captain America: Civil War, including data files, visualizations, and Python analysis code.

---

## 📁 Project Files

### Data Files
- **`civil_war_edges.csv`** - All 66 character relationships (connections between characters)
- **`civil_war_nodes.csv`** - Attributes for all 12 characters (power level, team, motivation, etc.)

### Visualization Files
- **`civil_war_network_main.png`** - Main network graph with team colors and cross-team connections
- **`civil_war_network_separated.png`** - Teams positioned on opposite sides
- **`civil_war_network_bridges.png`** - Bridge character analysis (betweenness centrality)
- **`civil_war_centrality_metrics.png`** - Comparison of centrality metrics
- **`civil_war_connection_heatmap.png`** - Connection strength matrix
- **`civil_war_team_cohesion.png`** - Team cohesion analysis
- **`civil_war_power_distribution.png`** - Power level comparison

### Code
- **`visualize_civil_war.py`** - Python script to generate all visualizations and calculate network metrics

---

## 📊 Dataset Structure

### civil_war_edges.csv
Contains all character relationships (edges in the network).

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

**Total:** 66 unique relationships

### civil_war_nodes.csv
Contains character attributes (nodes in the network).

**Columns:**
- `Character`: Character name
- `Team`: Team affiliation (Team Cap or Team Iron Man)
- `Role`: Role in the conflict (Leader or Fighter)
- `PowerLevel`: Combat power on 1-10 scale
- `PreviousMoviesAppearances`: Number of MCU movies before Civil War
- `Motivation`: Primary motivation in the conflict

**Total:** 12 characters

---

## ⚔️ Team Breakdown

### Team Cap (6 members)
- **Captain America** (Leader) - Power: 8
- **Winter Soldier** - Power: 8
- **Falcon** - Power: 6
- **Hawkeye** - Power: 7
- **Scarlet Witch** - Power: 9
- **Ant-Man** - Power: 7

**Average Power: 7.50**

### Team Iron Man (6 members)
- **Iron Man** (Leader) - Power: 9
- **War Machine** - Power: 8
- **Black Widow** - Power: 7
- **Vision** - Power: 10 (highest in the network)
- **Black Panther** - Power: 8
- **Spider-Man** - Power: 7

**Average Power: 8.17**

---

## 🔍 Key Findings

### Network Statistics
- **Total Characters:** 12
- **Total Connections:** 66
- **Cross-Team Connections:** 36 (54.5% of all connections!)
- **Within-Team Density:** 100% for both teams (everyone on each team is connected)
- **Cross-Team Density:** 100% (every character has at least one cross-team connection)

### Top Bridge Characters (Betweenness Centrality)
These characters are most important for connecting the two opposing teams:

1. **Black Panther** - 0.1394 (surprising given he's new to the MCU!)
2. **Ant-Man** - 0.1106
3. **Spider-Man** - 0.0939
4. **Winter Soldier** - 0.0667
5. **Scarlet Witch** - 0.0212

### Strongest Cross-Team Relationships
Despite fighting on opposite sides, these characters maintain the strongest connections:

1. **Captain America ↔ Iron Man** - Strength: 5 (former_close_allies)
2. **Hawkeye ↔ Black Widow** - Strength: 5 (close_friends)
3. **Scarlet Witch ↔ Vision** - Strength: 5 (romantic_connection)
4. **Captain America ↔ Black Widow** - Strength: 4 (former_close_allies)
5. **Captain America ↔ War Machine** - Strength: 3 (acquaintances)

### Team Cohesion Metrics
- **Team Cap:** 15 internal connections, average strength 3.27
- **Team Iron Man:** 15 internal connections, average strength 3.07
- **Cross-Team:** 36 connections, average strength 2.33 (notably weaker than internal)

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas networkx matplotlib seaborn numpy
```

### Running the Visualization Script
```bash
python visualize_civil_war.py
```

This will:
1. Load the CSV data files
2. Calculate all network metrics
3. Generate 7 visualization files
4. Print summary statistics to console

### Quick Analysis in Python
```python
import pandas as pd
import networkx as nx

# Load data
edges = pd.read_csv('civil_war_edges.csv')
nodes = pd.read_csv('civil_war_nodes.csv')

# Create network
G = nx.Graph()

# Add nodes with attributes
for _, row in nodes.iterrows():
    G.add_node(row['Character'], 
               team=row['Team'],
               power=row['PowerLevel'])

# Add edges
for _, row in edges.iterrows():
    G.add_edge(row['Character1'], 
               row['Character2'],
               weight=row['ConnectionStrength'])

# Calculate metrics
betweenness = nx.betweenness_centrality(G, weight='weight')
degree = nx.degree_centrality(G)
clustering = nx.clustering(G)

# Analyze cross-team connections
cross_team = edges[edges['Team1'] != edges['Team2']]
print(f"Cross-team connections: {len(cross_team)}")
print(f"Percentage: {len(cross_team)/len(edges)*100:.1f}%")
```

---

## 📈 Visualizations Explained

### 1. Main Network Graph (`civil_war_network_main.png`)
- **Node size** = Power level
- **Node color** = Team (Blue = Team Cap, Red = Team Iron Man)
- **Edge color** = Gray for within-team, Gold for cross-team
- **Edge thickness** = Connection strength

**Insight:** Shows the dense web of cross-team connections that make this conflict so tragic.

### 2. Separated Teams (`civil_war_network_separated.png`)
- Teams positioned on opposite sides
- Highlights the 36 cross-team connections spanning the divide
- Shows how interconnected the teams remain despite the conflict

**Insight:** Despite opposing each other, characters maintain extensive relationships across team lines.

### 3. Bridge Characters (`civil_war_network_bridges.png`)
- Nodes colored by betweenness centrality (darker = higher)
- Shows which characters are most important for connecting the teams
- Identifies key mediators in the conflict

**Insight:** Black Panther, surprisingly, has the highest bridge importance despite being new.

### 4. Centrality Metrics (`civil_war_centrality_metrics.png`)
- **Betweenness:** Bridge importance
- **Degree:** Number of connections
- **Clustering:** How connected a character's friends are

**Insight:** Different characters excel at different network roles.

### 5. Connection Heatmap (`civil_war_connection_heatmap.png`)
- Matrix showing strength of all pairwise connections
- Easy to spot strong relationships (darker colors)
- Shows patterns of connectivity

**Insight:** Visualizes the complete network structure at a glance.

### 6. Team Cohesion (`civil_war_team_cohesion.png`)
- Compares within-team vs cross-team metrics
- Shows connection counts, strengths, and densities
- Includes summary statistics table

**Insight:** Both teams are equally cohesive internally, but cross-team connections are notably weaker.

### 7. Power Distribution (`civil_war_power_distribution.png`)
- Compares individual power levels within each team
- Shows average power with dotted line
- Identifies strongest/weakest members

**Insight:** Team Iron Man has a slight power advantage, especially with Vision (10/10).

---

## 🎯 Research Questions You Can Explore

### Character Analysis
1. **Why is Black Panther the top bridge character despite being new?**
   - His vendetta puts him in conflict with both sides
   - He's the only character truly neutral until late in the film

2. **Should Black Widow be on Team Iron Man?**
   - She has strong connections to Team Cap (Black Widow-Hawkeye = 5)
   - But ultimately sides with pragmatism and regulation

3. **How does the Vision-Scarlet Witch relationship affect the conflict?**
   - Strongest romantic cross-team connection (strength 5)
   - Creates emotional complexity in the fight

### Network Structure
4. **Why are cross-team connections weaker on average?**
   - Internal team connections: 3.27 and 3.07 strength
   - Cross-team connections: 2.33 strength
   - The conflict strains existing relationships

5. **Do the teams naturally cluster based on connections alone?**
   - Both teams are 100% internally connected
   - Use community detection algorithms to see if team assignments match natural groupings

6. **How do new vs. established characters integrate?**
   - Compare betweenness of newcomers (Black Panther, Spider-Man) vs veterans
   - Black Panther's high betweenness is remarkable for a debut character

### Team Dynamics
7. **Which team is more cohesive?**
   - Both have 15 internal connections and 100% density
   - Team Cap has slightly stronger average connection strength (3.27 vs 3.07)

8. **Does power level correlate with network centrality?**
   - Vision has highest power (10) but moderate betweenness
   - Black Panther has high betweenness despite moderate power (8)

9. **How do the leaders (Cap and Iron Man) differ in their networks?**
   - Compare their degree centrality and clustering coefficients
   - Analyze their cross-team connections

---

## 🎓 Academic Applications

This dataset is suitable for:

- **Network Science:** Community detection, centrality analysis, small-world properties
- **Social Network Analysis:** Bridge identification, structural holes, triadic closure
- **Data Visualization:** Creating compelling network visualizations
- **Graph Theory:** Analyzing network density, clustering, and connectivity
- **Narrative Analysis:** How character relationships drive story conflict

---

## 📝 Methodology & Data Quality

### Data Collection
- Connection strengths based on:
  - Screen time together across MCU films
  - Relationship history from previous movies
  - Interactions during Civil War
  - Comic book relationships where relevant

### Rating System
- **5 (Very Strong):** Best friends, romantic relationships, lifelong bonds
- **4 (Strong):** Close allies, trusted teammates
- **3 (Moderate):** Acquaintances, former teammates, professional relationships
- **2 (Weak):** Brief encounters, opponents in battle
- **1 (Very Weak):** Strangers, antagonistic relationships

### Limitations
- Subjective rating of connection strengths
- Some relationships (Ant-Man to most characters) are brief and may be underrated
- Black Widow's team placement is notable - she fights for Iron Man but has deep Cap connections
- New characters (Spider-Man, Black Panther) have limited interaction history

---

## 🔧 Customization

### Modifying the Script
The `visualize_civil_war.py` script is highly modular. You can:

1. **Change colors:**
   ```python
   team_colors = {
       'Team Cap': '#YOUR_COLOR',
       'Team Iron Man': '#YOUR_COLOR'
   }
   ```

2. **Adjust layout algorithms:**
   ```python
   pos = nx.spring_layout(G, k=2, iterations=50)  # Try different values
   # Or use: nx.kamada_kawai_layout(G)
   ```

3. **Add new metrics:**
   ```python
   closeness = nx.closeness_centrality(G)
   eigenvector = nx.eigenvector_centrality(G)
   ```

4. **Filter visualizations:**
   - Show only strong connections (weight > 3)
   - Focus on specific characters
   - Highlight specific relationship types

---

## 📚 Further Reading

- **Marvel Cinematic Universe Wiki:** Character backgrounds and relationships
- **NetworkX Documentation:** https://networkx.org/
- **Social Network Analysis:** Wasserman & Faust textbook
- **Graph Theory:** Introduction to Graph Theory by Douglas West

---

## 🤝 Contributing

This is a course project but feel free to:
- Suggest improvements to the data
- Add new visualizations
- Propose additional metrics
- Correct any relationship ratings

---

## 📄 License

This is an educational project analyzing publicly available information about a major motion picture. All character names and likenesses are property of Marvel Studios/Disney.

---

## 🙏 Acknowledgments

- Marvel Studios for creating this complex character web
- The Russo Brothers for directing such an intricate ensemble film
- NetworkX developers for the excellent graph analysis library
- The MCU fan community for detailed character analysis

---

**Last Updated:** November 2025  
**Course Project:** Data Science Network Analysis  
**Subject:** Captain America: Civil War Character Relationships