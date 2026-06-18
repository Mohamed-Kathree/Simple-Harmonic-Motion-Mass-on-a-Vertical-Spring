# 🌀 Simple Harmonic Motion — Mass on a Vertical Spring

> A GlowScript/VPython simulation of a mass undergoing undamped simple harmonic motion on a vertical spring, comparing a numerical Euler integration against the exact analytical solution in real time.

![VPython](https://img.shields.io/badge/VPython-GlowScript%202.7-5C2D91?style=flat-square&logo=python&logoColor=white)
![Physics](https://img.shields.io/badge/Topic-Simple%20Harmonic%20Motion-1B3A5C?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

---

## Overview

A mass of 70 kg hangs from a spring (k = 270 N/m) attached to a fixed ceiling. The mass is released from its maximum downward displacement (the amplitude) and oscillates vertically. The simulation runs for 10 seconds, plotting position, velocity, and acceleration against time — each graph showing both the **numerical result** (blue) and the **theoretical/analytical result** (red), allowing direct comparison of the two approaches.

---

## Physics & Equations

### 1. Angular frequency

The natural frequency of oscillation is determined entirely by the spring constant and the mass:

```
ω = √(k / m)
```

where `k = 270 N/m` and `m = 70 kg`, giving `ω ≈ 1.963 rad/s`.

---

### 2. Spring restoring force (Hooke's Law)

The only force acting on the mass is the spring's restoring force, which always acts opposite to displacement from equilibrium:

```
F_spring = −k × y
```

where `y` is the vertical displacement from the equilibrium position. A positive displacement (mass above equilibrium) produces a negative (downward) force, and vice versa. Gravity is implicitly accounted for through the choice of equilibrium as the reference point — at equilibrium, spring force and gravity balance, so net force is zero there.

---

### 3. Net force and acceleration (Newton's second law)

Since this is undamped SHM with the equilibrium as reference, the only net force is the spring restoring force:

```
F_net = F_spring = −k × y

a = F_net / m = −(k/m) × y = −ω² × y
```

This is the defining equation of SHM: acceleration is proportional to displacement and directed toward equilibrium.

---

### 4. Analytical (theoretical) solution

For a mass released from rest at displacement `−A` (maximum extension), the initial phase is `φ = π`, giving:

```
y(t) =      A · cos(ωt + φ)
v(t) =   −Aω · sin(ωt + φ)
a(t) = −Aω² · cos(ωt + φ)
```

where:

| Symbol | Quantity | Value |
|---|---|---|
| `A` | Amplitude | 2.46 m |
| `ω` | Angular frequency | √(270/70) ≈ 1.963 rad/s |
| `φ` | Initial phase | π rad |

At `t = 0`: `y(0) = A·cos(π) = −A = −2.46 m` ✓ (starts at maximum extension)

---

### 5. Numerical integration (Euler method)

The simulation advances in discrete time steps of `h = 0.01 s`. At each step, the spring force is recomputed from the current position, then velocity and position are updated:

```
F_spring = −k × y(t)
a(t)     = F_spring / m

v(t + h) = v(t) + a(t) × h
y(t + h) = y(t) + v(t + h) × h
```

This is a **first-order Euler method**. Because acceleration is recalculated at every step from the updated position, the model captures the feedback between displacement and force correctly — although some energy drift accumulates over long runs compared to the exact analytical solution.

---

### 6. Spring visual update

The rendered helix is updated each step so its bottom end tracks the mass:

```
Spring.axis.y = y_mass − 6
```

where 6 is the fixed y-offset of the spring's attachment point at the ceiling.

---

### 7. Stopping condition

The loop runs while:

```
Time ≤ Stop_Time    (Stop_Time = 10 s)
```

---

## Methodology

```
1. Place mass at maximum extension: y₀ = −A = −2.46 m, v₀ = 0
2. Set initial phase φ = π so the analytical cosine starts at −A
3. Compute ω = √(k/m)
4. Loop until t = 10 s:
   a. Compute spring restoring force:  Fs = −k × y
   b. Compute acceleration:            a  = Fs / m
   c. Update velocity (Euler):         v  += a × h
   d. Update position (Euler):         y  += v × h
   e. Update 3D scene position of mass and spring
   f. Compute analytical values at current t:
        y_theory = A·cos(ωt + π)
        v_theory = −Aω·sin(ωt + π)
        a_theory = −Aω²·cos(ωt + π)
   g. Plot both numerical and theoretical on all three graphs
   h. Advance time: t += h
5. Print final numerical position and velocity
```

---

## Outputs

Three real-time graphs, each showing numerical vs theoretical:

| Graph | Numerical (blue) | Theoretical (red) |
|---|---|---|
| **Position v Time** | Euler y(t) | `A·cos(ωt + π)` |
| **Velocity v Time** | Euler v(t) | `−Aω·sin(ωt + π)` |
| **Acceleration v Time** | Euler a(t) | `−Aω²·cos(ωt + π)` |

Comparing the two curves on each graph shows how closely the numerical method tracks the exact solution — and where Euler drift begins to appear over longer simulation times.

---

## Parameters

| Parameter | Symbol | Value | Unit |
|---|---|---|---|
| Spring constant | `k` | 270 | N/m |
| Mass | `m` | 70 | kg |
| Amplitude | `A` | 2.46 | m |
| Initial phase | `φ` | π | rad |
| Angular frequency | `ω` | √(k/m) ≈ 1.963 | rad/s |
| Gravitational acceleration | `g` | 9.81 | m/s² |
| Time step | `h` | 0.01 | s |
| Simulation duration | `T` | 10 | s |

---

## Running the simulation

1. Go to [glowscript.org](https://www.glowscript.org) and sign in
2. Create a new program and paste the source code
3. Click **Run** — the 3D spring-mass system and three graphs will render in-browser
4. Watch the mass oscillate and both curves (numerical and theoretical) build up in real time
5. The console prints final position and velocity when the simulation ends

> No local installation required — GlowScript runs entirely in the browser.

---

## Physics context

This is a textbook example of **undamped simple harmonic motion**. The key insight is that the restoring force is always proportional to displacement and directed toward equilibrium — this is Hooke's Law, which produces the sinusoidal motion described by the analytical solution. By running the Euler integration alongside the analytical solution, the simulation also demonstrates the **accuracy and limitations of numerical methods**: the two curves should track closely for small time steps but will diverge slightly over time due to energy accumulation inherent in first-order Euler integration.

The equilibrium position here is the point where the spring force balances gravity (`k × y_eq = mg`), which is used as the reference `y = 0`. This simplifies the equations of motion to the standard SHM form with no gravity term.

---

*Part of a series of physics and mathematical modelling simulations built in VPython.*
