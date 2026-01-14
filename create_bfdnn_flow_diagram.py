import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(14, 10), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis('off')

# Define colors
color_server = '#3498db'
color_client = '#2ecc71'
color_blockchain = '#e74c3c'
color_process = '#f39c12'
color_text = '#2c3e50'

# Title
ax.text(5, 11.5, 'BFDNN System Architecture Flow', 
        fontsize=20, fontweight='bold', ha='center', color=color_text)

# ===== LAYER 1: Central Server =====
server_box = FancyBboxPatch((3.5, 9.5), 3, 1, 
                            boxstyle="round,pad=0.15", 
                            edgecolor=color_server, facecolor=color_server, 
                            linewidth=2.5, alpha=0.8)
ax.add_patch(server_box)
ax.text(5, 10, 'Central Server\n(Model Aggregation)', 
        fontsize=11, fontweight='bold', ha='center', va='center', color='white')

# ===== LAYER 2: Communication Rounds =====
ax.text(5, 8.8, 'Communication Rounds (T=5)', 
        fontsize=12, fontweight='bold', ha='center', color=color_text)

# Round box
round_box = FancyBboxPatch((2, 7.5), 6, 1, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=color_process, facecolor=color_process, 
                           linewidth=2, alpha=0.3)
ax.add_patch(round_box)

# ===== LAYER 3: Three Clients (Healthcare Institutions) =====
client_y = 5.8
client_positions = [1.5, 5, 8.5]
client_names = ['Client 1\n(Hospital A)', 'Client 2\n(Hospital B)', 'Client 3\n(Hospital C)']

for i, (pos, name) in enumerate(zip(client_positions, client_names)):
    # Client box
    client_box = FancyBboxPatch((pos - 0.9, client_y), 1.8, 1.2, 
                               boxstyle="round,pad=0.1", 
                               edgecolor=color_client, facecolor=color_client, 
                               linewidth=2.5, alpha=0.8)
    ax.add_patch(client_box)
    ax.text(pos, client_y + 0.6, name, 
           fontsize=10, fontweight='bold', ha='center', va='center', color='white')
    
    # Arrow from server to client
    arrow_down = FancyArrowPatch((5, 9.5), (pos, client_y + 1.2),
                                arrowstyle='->', mutation_scale=25, 
                                linewidth=2.5, color=color_server, alpha=0.7)
    ax.add_patch(arrow_down)

# ===== LAYER 4: Local Training =====
train_y = 4
ax.text(5, 4.7, 'Local Training (E=3 epochs)', 
        fontsize=11, fontweight='bold', ha='center', color=color_text)

train_box = FancyBboxPatch((1, train_y - 0.5), 8, 0.8, 
                          boxstyle="round,pad=0.08", 
                          edgecolor=color_process, facecolor=color_process, 
                          linewidth=2, alpha=0.3)
ax.add_patch(train_box)
ax.text(5, train_y - 0.1, 'Each Client: Trains CNN on Local Data | Computes Local Gradients', 
        fontsize=10, ha='center', va='center', color=color_text)

# Arrows from clients to local training
for pos in client_positions:
    arrow = FancyArrowPatch((pos, client_y), (pos, train_y + 0.3),
                           arrowstyle='->', mutation_scale=20, 
                           linewidth=2, color=color_client, alpha=0.6)
    ax.add_patch(arrow)

# ===== LAYER 5: Model Encryption =====
encrypt_y = 2.5
encrypt_box = FancyBboxPatch((1.5, encrypt_y - 0.4), 7, 0.7, 
                            boxstyle="round,pad=0.08", 
                            edgecolor='#9b59b6', facecolor='#9b59b6', 
                            linewidth=2, alpha=0.3)
ax.add_patch(encrypt_box)
ax.text(5, encrypt_y - 0.05, 'Model Encryption & Upload', 
        fontsize=10, fontweight='bold', ha='center', va='center', color=color_text)

# Arrow from training to encryption
arrow = FancyArrowPatch((5, train_y - 0.5), (5, encrypt_y + 0.3),
                       arrowstyle='->', mutation_scale=20, 
                       linewidth=2.5, color=color_process, alpha=0.7)
ax.add_patch(arrow)

# ===== LAYER 6: Aggregation =====
agg_y = 1.2
agg_box = FancyBboxPatch((2, agg_y - 0.4), 6, 0.7, 
                        boxstyle="round,pad=0.08", 
                        edgecolor=color_server, facecolor=color_server, 
                        linewidth=2.5, alpha=0.3)
ax.add_patch(agg_box)
ax.text(5, agg_y - 0.05, 'FedAvg Aggregation: θ(t+1) = Σ(nk/n)·θk(t+1)', 
        fontsize=10, fontweight='bold', ha='center', va='center', color=color_text)

# Arrow from encryption to aggregation
arrow = FancyArrowPatch((5, encrypt_y - 0.4), (5, agg_y + 0.3),
                       arrowstyle='->', mutation_scale=20, 
                       linewidth=2.5, color='#9b59b6', alpha=0.7)
ax.add_patch(arrow)

# ===== LAYER 7: Blockchain Verification =====
blockchain_y = -0.2
blockchain_box = FancyBboxPatch((1.5, blockchain_y - 0.5), 7, 0.8, 
                               boxstyle="round,pad=0.1", 
                               edgecolor=color_blockchain, facecolor=color_blockchain, 
                               linewidth=2.5, alpha=0.8)
ax.add_patch(blockchain_box)
ax.text(5, blockchain_y - 0.1, 'Blockchain Verification (SHA-256) | Log Immutable Transaction', 
        fontsize=10, fontweight='bold', ha='center', va='center', color='white')

# Arrow from aggregation to blockchain
arrow = FancyArrowPatch((5, agg_y - 0.4), (5, blockchain_y + 0.3),
                       arrowstyle='->', mutation_scale=20, 
                       linewidth=2.5, color=color_server, alpha=0.7)
ax.add_patch(arrow)

# ===== BOTTOM: Key Metrics =====
ax.text(5, -1.2, 'Output: Updated Global Model θ(t+1) | Security: SHA-256 Hash | Rounds: T=5 | Clients: K=3', 
        fontsize=9, ha='center', style='italic', color=color_text, 
        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.2, pad=0.5))

# ===== LEGEND =====
legend_elements = [
    mpatches.Patch(facecolor=color_server, edgecolor=color_server, label='Server/Aggregation'),
    mpatches.Patch(facecolor=color_client, edgecolor=color_client, label='Healthcare Clients'),
    mpatches.Patch(facecolor=color_blockchain, edgecolor=color_blockchain, label='Blockchain Layer'),
    mpatches.Patch(facecolor=color_process, edgecolor=color_process, label='Processing Steps')
]
ax.legend(handles=legend_elements, loc='upper left', fontsize=10, framealpha=0.95)

plt.tight_layout()
plt.savefig('f:\\Capstone BLOCKCHAIN FDNN\\Blockchain\\healthcare_bfdnn\\experimental_results\\300_DPI\\bfdnn_flow_diagram_300dpi.png',
            dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print("✓ Clean BFDNN System Flow Diagram created successfully!")
print("✓ Saved to: experimental_results/300_DPI/bfdnn_flow_diagram_300dpi.png")
print("✓ Resolution: 300 DPI (publication quality)")
plt.show()
