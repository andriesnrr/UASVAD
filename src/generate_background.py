"""
Script to generate a high-quality abstract background for the poster.
Uses Matplotlib to create a 'Neural Network' connection style gradient.
"""
import matplotlib.pyplot as plt
import numpy as np

def generate_background():
    width_px = 3508  # A3 size at ~200 dpi
    height_px = 2480
    dpi = 100
    
    fig = plt.figure(figsize=(width_px/dpi, height_px/dpi), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    
    # Gradient Background (Meshgrid)
    x = np.linspace(0, 1, 100)
    y = np.linspace(0, 1, 100)
    X, Y = np.meshgrid(x, y)
    
    # Complex radial gradient-ish pattern (Dark Navy -> Purple)
    Z = np.sqrt((X-0.5)**2 + (Y-0.5)**2)
    ax.imshow(Z, cmap='magma_r', alpha=0.9, extent=[0, width_px, 0, height_px], aspect='auto')
    
    # Overlay: Network Nodes
    np.random.seed(42)
    n_points = 60
    px = np.random.uniform(0, width_px, n_points)
    py = np.random.uniform(0, height_px, n_points)
    sizes = np.random.uniform(50, 500, n_points)
    
    # Draw Lines between close points
    for i in range(n_points):
        for j in range(i+1, n_points):
            dist = np.sqrt((px[i]-px[j])**2 + (py[i]-py[j])**2)
            if dist < 600:
                alpha = 1 - (dist/600)
                ax.plot([px[i], px[j]], [py[i], py[j]], color='white', alpha=alpha*0.3, linewidth=1)
                
    # Draw Points
    ax.scatter(px, py, s=sizes, c='white', alpha=0.2, edgecolors='none')
    
    # Corner Accents (Big glows)
    ax.scatter([0, width_px], [height_px, 0], s=20000, c='#00ffff', alpha=0.1, edgecolors='none')

    ax.set_xlim(0, width_px)
    ax.set_ylim(0, height_px)
    ax.axis('off')
    
    output_path = 'assets/poster_background_abstract.png'
    plt.savefig(output_path, dpi=dpi, bbox_inches=None, pad_inches=0)
    plt.close()
    print(f"Background generated: {output_path}")

if __name__ == "__main__":
    generate_background()
