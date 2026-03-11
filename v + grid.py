import numpy as np
import matplotlib.pyplot as plt


x1 = np.array([2021,2022,2023,2024,2025,2026])
y1 = np.array([20,25,10,5,50,95])

line_style = dict(marker=".",markersize=10,markerfacecolor="#0d9adc",linewidth = 3)
plt.title("My life",fontsize= 20,family = "Tahoma",color="#000000",fontweight="bold")
plt.xlabel("Year",fontsize= 10,family = "serif",color="#FFFFFF")
plt.ylabel("Amount of happiness",fontsize= 10,family = "serif",color="#FFFFFF")
plt.plot(x1,y1,**line_style,color="WHITE")

#Grid

plt.grid(linestyle="solid",color="#00A2FF",linewidth=1)

plt.gca().set_facecolor("black")
plt.gcf().set_facecolor("black")
plt.tick_params(axis="x",colors="white")
plt.tick_params(axis="y",colors="white")

plt.show()


