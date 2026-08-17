import squarify
import matplotlib.pyplot as plt

labels = [
    "Python", "AI", "Data Science",
    "ML", "Pandas", "NumPy",
    "Deep Learning", "SQL"
]

sizes = [30, 25, 20, 15, 12, 10, 8, 6]

plt.figure(figsize=(10, 6))

squarify.plot(
    sizes=sizes,
    label=labels,
    alpha=0.85,
    text_kwargs={"fontsize": 13}
)

plt.axis("off")
plt.show()