import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 1. 定义函数
def f(x, y):
    return x**2 + y**2

# 2. 计算梯度
def gradient(x, y):
    df_dx = 2 * x
    df_dy = 2 * y
    return df_dx, df_dy

# 3. 创建网格
x = np.linspace(-5, 5, 30)
y = np.linspace(-5, 5, 30)
X, Y = np.meshgrid(x, y)
Z = f(X, Y)

# 4. 选几个点计算梯度（用于画箭头）
points = [(-3, -3), (3, -2), (0, 4), (-4, 1), (2, 2)]
dx_list, dy_list = [], []

# 5. 画图
fig = plt.figure(figsize=(15, 6))

# === 子图1：3D 表面 ===
ax1 = fig.add_subplot(1, 2, 1, projection='3d')
ax1.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
ax1.set_title('3D Surface: f(x,y) = x² + y²')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('f(x,y)')

# === 子图2：等高线 + 梯度箭头 ===
ax2 = fig.add_subplot(1, 2, 2)
contour = ax2.contour(X, Y, Z, levels=15, cmap='plasma')
ax2.clabel(contour, inline=True, fontsize=8)
ax2.set_title('Contour + Gradient Vectors')
ax2.set_xlabel('x')
ax2.set_ylabel('y')

# 画梯度箭头
for (px, py) in points:
    dfx, dfy = gradient(px, py)
    ax2.arrow(px, py, dfx*0.3, dfy*0.3,  # 缩放避免太长
              head_width=0.2, head_length=0.3, fc='red', ec='red')
    ax2.plot(px, py, 'ro')  # 标记点
    dx_list.append(dfx)
    dy_list.append(dfy)

# 添加图例说明
ax2.text(-4.5, 4.5, 'Red arrows = ∇f = (2x, 2y)\nPoint away from origin',
         color='red', fontsize=10, bbox=dict(facecolor='white', alpha=0.8))

plt.tight_layout()
plt.show()