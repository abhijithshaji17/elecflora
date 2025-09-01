import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon

# Dark background
plt.style.use("dark_background")

# Flower shape
θ = np.linspace(0, 24 * np.pi, 5000)
r = 1 + 0.6 * np.cos(7 * θ) * np.sin(3 * θ)
x = r * np.cos(θ)
y = r * np.sin(θ)

# Create figure
fig, ax = plt.subplots(figsize=(10, 10))

# Fill: light Prussian blue base
fill_color = '#1e3f66'
polygon = Polygon(np.column_stack((x, y)), closed=True, color=fill_color, alpha=1)
ax.add_patch(polygon)

# Yellow shading overlay
yellow_shade = '#fff200'
polygon_shade = Polygon(np.column_stack((x, y)), closed=True, color=yellow_shade, alpha=0.08)
ax.add_patch(polygon_shade)

# Glowing rainbow lines
points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)

lc = LineCollection(segments, cmap='hsv', linewidth=2.5, alpha=0.95)
lc.set_array(θ)
ax.add_collection(lc)

# Remove axes
ax.set_axis_off()
ax.set_aspect('equal')

# 🧠 Set limits with margin so the full flower fits
margin = 1.5  # Zoom out factor
ax.set_xlim(x.min() * margin, x.max() * margin)
ax.set_ylim(y.min() * margin, y.max() * margin)

plt.show()
