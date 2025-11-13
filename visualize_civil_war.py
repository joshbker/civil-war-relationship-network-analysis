"""
Captain America: Civil War - Network Analysis Visualization
============================================================
This script creates multiple network visualizations to analyze
character relationships and team dynamics in Civil War.
"""

import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
import seaborn as sns

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Load data
print("Loading data...")
edges = pd.read_csv('civil_war_edges.csv')
nodes = pd.read_csv('civil_war_nodes.csv')

# Create network graph
G = nx.Graph()

# Add nodes with attributes
for _, row in nodes.iterrows():
    G.add_node(row['Character'], 
               team=row['Team'],
               power=row['PowerLevel'],
               role=row['Role'],
               previous_movies=row['PreviousMoviesAppearances'],
               motivation=row['Motivation'])

# Add edges with weights
for _, row in edges.iterrows():
    G.add_edge(row['Character1'], 
               row['Character2'],
               weight=row['ConnectionStrength'],
               connection_type=row['ConnectionType'])

print(f"Network created: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")

# Calculate network metrics
print("\nCalculating network metrics...")
betweenness = nx.betweenness_centrality(G, weight='weight')
degree = nx.degree_centrality(G)
clustering = nx.clustering(G)

# Add metrics to nodes
nx.set_node_attributes(G, betweenness, 'betweenness')
nx.set_node_attributes(G, degree, 'degree')
nx.set_node_attributes(G, clustering, 'clustering')


# ============================================================
# VISUALIZATION 1: Main Network Graph with Team Colors
# ============================================================
def visualize_main_network():
    """Create the main network visualization with team-based colors"""
    print("\nCreating main network visualization...")
    
    fig, ax = plt.subplots(figsize=(16, 12))
    
    # Define team colors
    team_colors = {
        'Team Cap': '#4169E1',      # Royal Blue
        'Team Iron Man': '#DC143C'   # Crimson Red
    }
    
    # Get node colors based on team
    node_colors = [team_colors[G.nodes[node]['team']] for node in G.nodes()]
    
    # Calculate node sizes based on power level
    node_sizes = [G.nodes[node]['power'] * 300 for node in G.nodes()]
    
    # Get edge widths based on connection strength
    edge_weights = [G[u][v]['weight'] for u, v in G.edges()]
    edge_widths = [w * 0.8 for w in edge_weights]
    
    # Determine edge colors (cross-team connections in different color)
    edge_colors = []
    for u, v in G.edges():
        if G.nodes[u]['team'] == G.nodes[v]['team']:
            edge_colors.append('gray')
        else:
            edge_colors.append('#FFD700')  # Gold for cross-team
    
    # Use spring layout for positioning
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Draw the network
    nx.draw_networkx_edges(G, pos, 
                          width=edge_widths,
                          alpha=0.6,
                          edge_color=edge_colors,
                          ax=ax)
    
    nx.draw_networkx_nodes(G, pos,
                          node_color=node_colors,
                          node_size=node_sizes,
                          alpha=0.9,
                          edgecolors='black',
                          linewidths=2,
                          ax=ax)
    
    nx.draw_networkx_labels(G, pos,
                           font_size=10,
                           font_weight='bold',
                           font_color='white',
                           ax=ax)
    
    # Add legend
    legend_elements = [
        plt.scatter([], [], c='#4169E1', s=200, label='Team Cap', edgecolors='black', linewidths=2),
        plt.scatter([], [], c='#DC143C', s=200, label='Team Iron Man', edgecolors='black', linewidths=2),
        plt.Line2D([0], [0], color='gray', linewidth=3, label='Within-Team Connection'),
        plt.Line2D([0], [0], color='#FFD700', linewidth=3, label='Cross-Team Connection')
    ]
    
    ax.legend(handles=legend_elements, loc='upper left', fontsize=12, framealpha=0.9)
    ax.set_title('Captain America: Civil War - Character Network\n(Node size = Power Level, Edge width = Connection Strength)',
                fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('civil_war_network_main.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_network_main.png")
    plt.close()


# ============================================================
# VISUALIZATION 2: Separated Teams Layout
# ============================================================
def visualize_separated_teams():
    """Create a visualization with teams on opposite sides"""
    print("\nCreating separated teams visualization...")
    
    fig, ax = plt.subplots(figsize=(18, 10))
    
    # Separate nodes by team
    team_cap_nodes = [n for n in G.nodes() if G.nodes[n]['team'] == 'Team Cap']
    team_iron_nodes = [n for n in G.nodes() if G.nodes[n]['team'] == 'Team Iron Man']
    
    # Create positions manually
    pos = {}
    
    # Position Team Cap on the left
    cap_y_positions = np.linspace(-2, 2, len(team_cap_nodes))
    for i, node in enumerate(team_cap_nodes):
        pos[node] = (-3, cap_y_positions[i])
    
    # Position Team Iron Man on the right
    iron_y_positions = np.linspace(-2, 2, len(team_iron_nodes))
    for i, node in enumerate(team_iron_nodes):
        pos[node] = (3, iron_y_positions[i])
    
    # Define colors
    team_colors = {
        'Team Cap': '#4169E1',
        'Team Iron Man': '#DC143C'
    }
    
    node_colors = [team_colors[G.nodes[node]['team']] for node in G.nodes()]
    node_sizes = [G.nodes[node]['power'] * 300 for node in G.nodes()]
    
    # Separate edges by type
    within_team_edges = [(u, v) for u, v in G.edges() if G.nodes[u]['team'] == G.nodes[v]['team']]
    cross_team_edges = [(u, v) for u, v in G.edges() if G.nodes[u]['team'] != G.nodes[v]['team']]
    
    # Draw cross-team edges (highlighted)
    cross_weights = [G[u][v]['weight'] for u, v in cross_team_edges]
    nx.draw_networkx_edges(G, pos,
                          edgelist=cross_team_edges,
                          width=[w * 1.5 for w in cross_weights],
                          alpha=0.7,
                          edge_color='#FFD700',
                          style='solid',
                          ax=ax)
    
    # Draw within-team edges
    within_weights = [G[u][v]['weight'] for u, v in within_team_edges]
    nx.draw_networkx_edges(G, pos,
                          edgelist=within_team_edges,
                          width=[w * 0.5 for w in within_weights],
                          alpha=0.3,
                          edge_color='gray',
                          ax=ax)
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos,
                          node_color=node_colors,
                          node_size=node_sizes,
                          alpha=0.9,
                          edgecolors='black',
                          linewidths=2,
                          ax=ax)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos,
                           font_size=11,
                           font_weight='bold',
                           font_color='white',
                           ax=ax)
    
    # Add team labels
    ax.text(-3, -3, 'TEAM CAP', fontsize=20, fontweight='bold', 
            color='#4169E1', ha='center', va='top')
    ax.text(3, -3, 'TEAM IRON MAN', fontsize=20, fontweight='bold',
            color='#DC143C', ha='center', va='top')
    
    ax.set_title('Civil War: Team Division\n(Gold edges show cross-team connections)',
                fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('civil_war_network_separated.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_network_separated.png")
    plt.close()


# ============================================================
# VISUALIZATION 3: Bridge Characters (High Betweenness)
# ============================================================
def visualize_bridge_characters():
    """Highlight characters who bridge the two teams"""
    print("\nCreating bridge characters visualization...")
    
    fig, ax = plt.subplots(figsize=(16, 12))
    
    # Use spring layout
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Color nodes by betweenness centrality
    betweenness_values = [betweenness[node] for node in G.nodes()]
    
    # Get edge colors
    edge_colors = []
    for u, v in G.edges():
        if G.nodes[u]['team'] == G.nodes[v]['team']:
            edge_colors.append('lightgray')
        else:
            edge_colors.append('#FF6347')  # Tomato red for cross-team
    
    edge_weights = [G[u][v]['weight'] for u, v in G.edges()]
    edge_widths = [w * 0.8 for w in edge_weights]
    
    # Draw edges
    nx.draw_networkx_edges(G, pos,
                          width=edge_widths,
                          alpha=0.4,
                          edge_color=edge_colors,
                          ax=ax)
    
    # Draw nodes with betweenness-based coloring
    nodes_collection = nx.draw_networkx_nodes(G, pos,
                                             node_color=betweenness_values,
                                             node_size=[G.nodes[n]['power'] * 300 for n in G.nodes()],
                                             cmap='YlOrRd',
                                             vmin=0,
                                             vmax=max(betweenness_values),
                                             alpha=0.9,
                                             edgecolors='black',
                                             linewidths=2,
                                             ax=ax)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos,
                           font_size=10,
                           font_weight='bold',
                           ax=ax)
    
    # Add colorbar
    cbar = plt.colorbar(nodes_collection, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label('Betweenness Centrality\n(Bridge Importance)', fontsize=12, fontweight='bold')
    
    ax.set_title('Character Bridge Analysis\n(Red = Higher betweenness = More important as bridge between teams)',
                fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('civil_war_network_bridges.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_network_bridges.png")
    plt.close()


# ============================================================
# VISUALIZATION 4: Centrality Metrics Comparison
# ============================================================
def visualize_centrality_metrics():
    """Create bar charts comparing different centrality metrics"""
    print("\nCreating centrality metrics visualization...")
    
    # Prepare data
    characters = list(G.nodes())
    betweenness_vals = [betweenness[c] for c in characters]
    degree_vals = [degree[c] for c in characters]
    clustering_vals = [clustering[c] for c in characters]
    
    # Sort by betweenness
    sorted_indices = np.argsort(betweenness_vals)[::-1]
    characters_sorted = [characters[i] for i in sorted_indices]
    
    # Create subplots
    fig, axes = plt.subplots(1, 3, figsize=(20, 6))
    
    # Colors by team
    colors = ['#4169E1' if G.nodes[c]['team'] == 'Team Cap' else '#DC143C' 
              for c in characters_sorted]
    
    # Betweenness Centrality
    betweenness_sorted = [betweenness[c] for c in characters_sorted]
    axes[0].barh(characters_sorted, betweenness_sorted, color=colors, alpha=0.8, edgecolor='black')
    axes[0].set_xlabel('Betweenness Centrality', fontsize=12, fontweight='bold')
    axes[0].set_title('Bridge Importance\n(Who connects the teams?)', fontsize=14, fontweight='bold')
    axes[0].invert_yaxis()
    
    # Degree Centrality
    degree_sorted = [degree[c] for c in characters_sorted]
    axes[1].barh(characters_sorted, degree_sorted, color=colors, alpha=0.8, edgecolor='black')
    axes[1].set_xlabel('Degree Centrality', fontsize=12, fontweight='bold')
    axes[1].set_title('Connection Count\n(How many relationships?)', fontsize=14, fontweight='bold')
    axes[1].invert_yaxis()
    axes[1].set_yticklabels([])
    
    # Clustering Coefficient
    clustering_sorted = [clustering[c] for c in characters_sorted]
    axes[2].barh(characters_sorted, clustering_sorted, color=colors, alpha=0.8, edgecolor='black')
    axes[2].set_xlabel('Clustering Coefficient', fontsize=12, fontweight='bold')
    axes[2].set_title('Friend Cohesion\n(Are your friends connected?)', fontsize=14, fontweight='bold')
    axes[2].invert_yaxis()
    axes[2].set_yticklabels([])
    
    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#4169E1', edgecolor='black', label='Team Cap'),
        Patch(facecolor='#DC143C', edgecolor='black', label='Team Iron Man')
    ]
    fig.legend(handles=legend_elements, loc='upper center', ncol=2, fontsize=12, frameon=True)
    
    plt.suptitle('Network Centrality Metrics Comparison', fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig('civil_war_centrality_metrics.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_centrality_metrics.png")
    plt.close()


# ============================================================
# VISUALIZATION 5: Connection Strength Heatmap
# ============================================================
def visualize_connection_heatmap():
    """Create a heatmap showing connection strengths between all characters"""
    print("\nCreating connection strength heatmap...")
    
    # Create adjacency matrix
    characters = sorted(list(G.nodes()))
    n = len(characters)
    matrix = np.zeros((n, n))
    
    char_to_idx = {char: i for i, char in enumerate(characters)}
    
    for u, v in G.edges():
        i, j = char_to_idx[u], char_to_idx[v]
        weight = G[u][v]['weight']
        matrix[i, j] = weight
        matrix[j, i] = weight
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 12))
    
    # Create heatmap
    im = ax.imshow(matrix, cmap='RdYlBu_r', aspect='auto', vmin=0, vmax=5)
    
    # Set ticks
    ax.set_xticks(np.arange(n))
    ax.set_yticks(np.arange(n))
    ax.set_xticklabels(characters, rotation=45, ha='right')
    ax.set_yticklabels(characters)
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Connection Strength', fontsize=12, fontweight='bold', rotation=270, labelpad=20)
    
    # Add team separators
    team_cap_count = sum(1 for c in characters if G.nodes[c]['team'] == 'Team Cap')
    
    # Add grid
    for i in range(n):
        for j in range(n):
            if matrix[i, j] > 0:
                text = ax.text(j, i, f'{matrix[i, j]:.0f}',
                             ha="center", va="center", color="black", fontsize=8)
    
    ax.set_title('Character Connection Strength Matrix\n(0 = No connection, 5 = Strongest connection)',
                fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('civil_war_connection_heatmap.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_connection_heatmap.png")
    plt.close()


# ============================================================
# VISUALIZATION 6: Team Cohesion Analysis
# ============================================================
def visualize_team_cohesion():
    """Analyze and visualize team cohesion metrics"""
    print("\nCreating team cohesion analysis...")
    
    # Calculate within-team and cross-team connections
    within_cap = [(u, v) for u, v in G.edges() 
                  if G.nodes[u]['team'] == 'Team Cap' and G.nodes[v]['team'] == 'Team Cap']
    within_iron = [(u, v) for u, v in G.edges() 
                   if G.nodes[u]['team'] == 'Team Iron Man' and G.nodes[v]['team'] == 'Team Iron Man']
    cross_team = [(u, v) for u, v in G.edges() 
                  if G.nodes[u]['team'] != G.nodes[v]['team']]
    
    # Calculate average connection strength
    within_cap_strength = np.mean([G[u][v]['weight'] for u, v in within_cap]) if within_cap else 0
    within_iron_strength = np.mean([G[u][v]['weight'] for u, v in within_iron]) if within_iron else 0
    cross_team_strength = np.mean([G[u][v]['weight'] for u, v in cross_team]) if cross_team else 0
    
    # Calculate density
    team_cap_nodes = [n for n in G.nodes() if G.nodes[n]['team'] == 'Team Cap']
    team_iron_nodes = [n for n in G.nodes() if G.nodes[n]['team'] == 'Team Iron Man']
    
    possible_cap = len(team_cap_nodes) * (len(team_cap_nodes) - 1) / 2
    possible_iron = len(team_iron_nodes) * (len(team_iron_nodes) - 1) / 2
    possible_cross = len(team_cap_nodes) * len(team_iron_nodes)
    
    density_cap = len(within_cap) / possible_cap if possible_cap > 0 else 0
    density_iron = len(within_iron) / possible_iron if possible_iron > 0 else 0
    density_cross = len(cross_team) / possible_cross if possible_cross > 0 else 0
    
    # Create visualization
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    # 1. Connection counts
    categories = ['Within\nTeam Cap', 'Within\nTeam Iron Man', 'Cross-Team']
    counts = [len(within_cap), len(within_iron), len(cross_team)]
    colors_bar = ['#4169E1', '#DC143C', '#FFD700']
    
    axes[0, 0].bar(categories, counts, color=colors_bar, alpha=0.8, edgecolor='black', linewidth=2)
    axes[0, 0].set_ylabel('Number of Connections', fontsize=12, fontweight='bold')
    axes[0, 0].set_title('Connection Counts', fontsize=14, fontweight='bold')
    axes[0, 0].grid(axis='y', alpha=0.3)
    
    # Add values on bars
    for i, v in enumerate(counts):
        axes[0, 0].text(i, v + 0.5, str(v), ha='center', fontweight='bold', fontsize=12)
    
    # 2. Average connection strength
    strengths = [within_cap_strength, within_iron_strength, cross_team_strength]
    axes[0, 1].bar(categories, strengths, color=colors_bar, alpha=0.8, edgecolor='black', linewidth=2)
    axes[0, 1].set_ylabel('Average Connection Strength', fontsize=12, fontweight='bold')
    axes[0, 1].set_title('Average Connection Strength', fontsize=14, fontweight='bold')
    axes[0, 1].set_ylim(0, 5)
    axes[0, 1].grid(axis='y', alpha=0.3)
    
    # Add values on bars
    for i, v in enumerate(strengths):
        axes[0, 1].text(i, v + 0.1, f'{v:.2f}', ha='center', fontweight='bold', fontsize=12)
    
    # 3. Network density
    densities = [density_cap, density_iron, density_cross]
    axes[1, 0].bar(categories, densities, color=colors_bar, alpha=0.8, edgecolor='black', linewidth=2)
    axes[1, 0].set_ylabel('Network Density', fontsize=12, fontweight='bold')
    axes[1, 0].set_title('Network Density\n(Actual connections / Possible connections)', 
                        fontsize=14, fontweight='bold')
    axes[1, 0].set_ylim(0, 1)
    axes[1, 0].grid(axis='y', alpha=0.3)
    
    # Add values on bars
    for i, v in enumerate(densities):
        axes[1, 0].text(i, v + 0.02, f'{v:.2%}', ha='center', fontweight='bold', fontsize=12)
    
    # 4. Summary statistics table
    axes[1, 1].axis('off')
    
    summary_data = [
        ['Metric', 'Team Cap', 'Team Iron Man', 'Cross-Team'],
        ['Total Connections', len(within_cap), len(within_iron), len(cross_team)],
        ['Avg Strength', f'{within_cap_strength:.2f}', f'{within_iron_strength:.2f}', f'{cross_team_strength:.2f}'],
        ['Density', f'{density_cap:.2%}', f'{density_iron:.2%}', f'{density_cross:.2%}'],
        ['Team Size', len(team_cap_nodes), len(team_iron_nodes), '-']
    ]
    
    table = axes[1, 1].table(cellText=summary_data, cellLoc='center', loc='center',
                            colWidths=[0.3, 0.2, 0.25, 0.25])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    
    # Style header row
    for i in range(4):
        table[(0, i)].set_facecolor('#CCCCCC')
        table[(0, i)].set_text_props(weight='bold')
    
    # Color team columns
    for i in range(1, 5):
        table[(i, 1)].set_facecolor('#E6F0FF')  # Light blue
        table[(i, 2)].set_facecolor('#FFE6E6')  # Light red
    
    axes[1, 1].set_title('Summary Statistics', fontsize=14, fontweight='bold', pad=20)
    
    plt.suptitle('Team Cohesion Analysis', fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig('civil_war_team_cohesion.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_team_cohesion.png")
    plt.close()


# ============================================================
# VISUALIZATION 7: Power Distribution
# ============================================================
def visualize_power_distribution():
    """Visualize power levels across teams"""
    print("\nCreating power distribution visualization...")
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Get power levels by team
    team_cap_chars = [(n, G.nodes[n]['power']) for n in G.nodes() if G.nodes[n]['team'] == 'Team Cap']
    team_iron_chars = [(n, G.nodes[n]['power']) for n in G.nodes() if G.nodes[n]['team'] == 'Team Iron Man']
    
    team_cap_chars.sort(key=lambda x: x[1], reverse=True)
    team_iron_chars.sort(key=lambda x: x[1], reverse=True)
    
    # Plot Team Cap
    names_cap = [c[0] for c in team_cap_chars]
    powers_cap = [c[1] for c in team_cap_chars]
    axes[0].barh(names_cap, powers_cap, color='#4169E1', alpha=0.8, edgecolor='black', linewidth=2)
    axes[0].set_xlabel('Power Level', fontsize=12, fontweight='bold')
    axes[0].set_title('Team Cap Power Levels', fontsize=14, fontweight='bold', color='#4169E1')
    axes[0].set_xlim(0, 10)
    axes[0].invert_yaxis()
    axes[0].grid(axis='x', alpha=0.3)
    
    # Add values
    for i, v in enumerate(powers_cap):
        axes[0].text(v + 0.2, i, str(v), va='center', fontweight='bold')
    
    # Plot Team Iron Man
    names_iron = [c[0] for c in team_iron_chars]
    powers_iron = [c[1] for c in team_iron_chars]
    axes[1].barh(names_iron, powers_iron, color='#DC143C', alpha=0.8, edgecolor='black', linewidth=2)
    axes[1].set_xlabel('Power Level', fontsize=12, fontweight='bold')
    axes[1].set_title('Team Iron Man Power Levels', fontsize=14, fontweight='bold', color='#DC143C')
    axes[1].set_xlim(0, 10)
    axes[1].invert_yaxis()
    axes[1].grid(axis='x', alpha=0.3)
    
    # Add values
    for i, v in enumerate(powers_iron):
        axes[1].text(v + 0.2, i, str(v), va='center', fontweight='bold')
    
    # Add summary statistics
    avg_cap = np.mean(powers_cap)
    avg_iron = np.mean(powers_iron)
    
    axes[0].axvline(avg_cap, color='darkblue', linestyle='--', linewidth=2, label=f'Avg: {avg_cap:.1f}')
    axes[1].axvline(avg_iron, color='darkred', linestyle='--', linewidth=2, label=f'Avg: {avg_iron:.1f}')
    
    axes[0].legend(fontsize=11)
    axes[1].legend(fontsize=11)
    
    plt.suptitle('Power Level Comparison', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('civil_war_power_distribution.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Saved: civil_war_power_distribution.png")
    plt.close()


# ============================================================
# Print Summary Statistics
# ============================================================
def print_summary_statistics():
    """Print key network statistics to console"""
    print("\n" + "="*60)
    print("NETWORK SUMMARY STATISTICS")
    print("="*60)
    
    print(f"\nTotal Characters: {G.number_of_nodes()}")
    print(f"Total Connections: {G.number_of_edges()}")
    
    # Top betweenness (bridge characters)
    print("\n--- Top Bridge Characters (Betweenness Centrality) ---")
    top_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5]
    for char, score in top_betweenness:
        team = G.nodes[char]['team']
        print(f"  {char:20s} ({team:17s}): {score:.4f}")
    
    # Cross-team connections
    cross_team = [(u, v) for u, v in G.edges() if G.nodes[u]['team'] != G.nodes[v]['team']]
    print(f"\n--- Cross-Team Connections ---")
    print(f"Total cross-team connections: {len(cross_team)} out of {G.number_of_edges()} ({len(cross_team)/G.number_of_edges()*100:.1f}%)")
    
    # Strongest cross-team connections
    print("\nStrongest cross-team relationships:")
    cross_with_weights = [(u, v, G[u][v]['weight']) for u, v in cross_team]
    cross_with_weights.sort(key=lambda x: x[2], reverse=True)
    for u, v, weight in cross_with_weights[:5]:
        connection_type = G[u][v]['connection_type']
        print(f"  {u} <-> {v}: {weight} ({connection_type})")
    
    # Team statistics
    team_cap_nodes = [n for n in G.nodes() if G.nodes[n]['team'] == 'Team Cap']
    team_iron_nodes = [n for n in G.nodes() if G.nodes[n]['team'] == 'Team Iron Man']
    
    avg_power_cap = np.mean([G.nodes[n]['power'] for n in team_cap_nodes])
    avg_power_iron = np.mean([G.nodes[n]['power'] for n in team_iron_nodes])
    
    print(f"\n--- Team Statistics ---")
    print(f"Team Cap: {len(team_cap_nodes)} members, Avg Power: {avg_power_cap:.2f}")
    print(f"Team Iron Man: {len(team_iron_nodes)} members, Avg Power: {avg_power_iron:.2f}")
    
    print("\n" + "="*60 + "\n")


# ============================================================
# Main Execution
# ============================================================
if __name__ == "__main__":
    print("\n" + "="*60)
    print("CIVIL WAR NETWORK VISUALIZATION")
    print("="*60)
    
    # Generate all visualizations
    visualize_main_network()
    visualize_separated_teams()
    visualize_bridge_characters()
    visualize_centrality_metrics()
    visualize_connection_heatmap()
    visualize_team_cohesion()
    visualize_power_distribution()
    
    # Print statistics
    print_summary_statistics()
    
    print("="*60)
    print("ALL VISUALIZATIONS COMPLETE!")
    print("="*60)
    print("\nGenerated files:")
    print("  1. civil_war_network_main.png - Main network graph")
    print("  2. civil_war_network_separated.png - Teams on opposite sides")
    print("  3. civil_war_network_bridges.png - Bridge character analysis")
    print("  4. civil_war_centrality_metrics.png - Centrality comparison")
    print("  5. civil_war_connection_heatmap.png - Connection strength matrix")
    print("  6. civil_war_team_cohesion.png - Team cohesion metrics")
    print("  7. civil_war_power_distribution.png - Power level comparison")
    print("\n")
