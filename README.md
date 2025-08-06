# 🧠 QuantumCollapseSim – 1D Quantum Wavefunction Collapse Visualizer

Simulate the strange and beautiful world of **quantum wavefunction collapse** using Python.  
This tool turns a confusing physics concept into something **visual, interactive, and beginner-friendly**.

![Quantum Collapse Graph](preview.png)

---

## 🌌 What This Project Does

This simulator shows how a **quantum particle**, which normally exists **everywhere at once**, suddenly appears in **one location** when you measure it.

📉 **Before Measurement:**  
- The particle is in a *superposition* — it has equal probability of being at any point in space.

🎯 **After Measurement:**  
- The particle "collapses" to a single, random location — based on that probability.

This is a core idea in quantum mechanics: **wavefunction collapse**.

---

## 🔬 Physics Behind It

| Concept               | Meaning                                                                 |
|------------------------|-------------------------------------------------------------------------|
| Superposition          | The particle exists in all possible positions at once                  |
| Wavefunction           | A graph that shows where the particle *might* be                       |
| Collapse               | When you measure, the particle picks one exact place and appears there |
| Probability Distribution | A list of all the chances where the particle could be found         |

In short:  
Quantum particles don’t play by classical rules. They **live in probability** until we **observe** them.  
This simulation brings that moment of collapse to life visually.

---


## 🧠 How the Code Works

```python
space = np.linspace(0, 100, 100)

##Creates 100 possible positions where the particle can exist.
prob = np.ones_like(space) / len(space)

##Gives equal probability (uniform distribution) to every position — the particle is everywhere.
collapsed_index = np.random.choice(len(space), p=prob)

##Simulates a measurement: randomly picks 1 location based on the probabilities.
collapsed_prob = np.zeros_like(prob)
collapsed_prob[collapsed_index] = 1.0

##Updates the graph to show the particle is now only at one location — the rest are zero.
plt.plot(space, prob)
plt.plot(space, collapsed_prob)

##Visualizes both states: before and after collapse.
```
🖥️ How to Run
🔧 Requirements

```blush
pip install numpy matplotlib
```

▶️ Run It

```blush
python quantum_collapse.py
```

You’ll see:

A flat graph → the wavefunction before measurement (superposition)
A sharp spike → after measurement (collapse)

🎯 Why This Project is Cool
🔬 Makes quantum physics visual & beginner-friendly

🧠 Great for students, coders, and curious minds

🎓 You can modify it to create 2D, animated, or even interactive versions later

💡 Future Ideas
✅ 1D version (this)

⏳ 2D grid simulation

🔄 Animated collapse with time steps

🌐 Interactive web version (React + Three.js or D3.js)

🎮 Minecraft quantum demo (just for fun)

🧑‍💻 Author
Made by Artic Blue — 18 y/o indie dev from 🇮🇳 India

"Turning the weirdest parts of science into projects you can feel."

⭐ Star This Project
If you like physics, Python, or blowing your friends' minds with science —
give this repo a ⭐ and share it!


