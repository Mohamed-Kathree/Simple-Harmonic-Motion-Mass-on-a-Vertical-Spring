GlowScript 2.7 VPython

# =============================================================================
# Simple Harmonic Motion — Mass on a Vertical Spring
# Simulates a mass suspended from a ceiling spring, comparing numerical
# (Euler) integration against the analytical (theoretical) solution
# =============================================================================


# ── Scene Objects ─────────────────────────────────────────────────────────────

Student = cylinder(
    pos    = vector(0, -2.46, 0),
    axis   = vector(0, 1, 0),
    radius = 2,
    length = 1,
    color  = vector(255/255, 255/255, 255/255),
    vel    = vector(0, 0, 0),
    acc    = vector(0, 0, 0),
    mass   = 0,
    charge = 0
)

# Reference lines — max displacement, equilibrium, min displacement
Max = box(
    pos     = vector(0, 2.46, 0),
    size    = vector(10, 0.1, 0.1),
    color   = vector(255/255, 255/255, 255/255),
    opacity = 0.34,
    vel     = vector(0, 0, 0),
    acc     = vector(0, 0, 0),
    mass    = 0,
    charge  = 0
)

Equilibrium = box(
    pos     = vector(0, 0, 0),
    size    = vector(10, 0.1, 0.1),
    color   = vector(255/255, 255/255, 255/255),
    opacity = 0.34,
    vel     = vector(0, 0, 0),
    acc     = vector(0, 0, 0),
    mass    = 0,
    charge  = 0
)

Min = box(
    pos     = vector(0, -2.46, 0),
    size    = vector(10, 0.1, 0.1),
    color   = vector(255/255, 255/255, 255/255),
    opacity = 0.34,
    vel     = vector(0, 0, 0),
    acc     = vector(0, 0, 0),
    mass    = 0,
    charge  = 0
)

Ceiling = box(
    pos    = vector(0, 7, 0),
    size   = vector(10, 2, 0),
    color  = vector(51/255, 51/255, 255/255),
    vel    = vector(0, 0, 0),
    acc    = vector(0, 0, 0),
    mass   = 0,
    charge = 0
)

Spring = helix(
    pos       = vector(0, 6, 0),
    axis      = vector(0, Student.pos.y + Ceiling.pos.y, 0),
    radius    = 0.1,
    length    = 6,
    coils     = 20,
    thickness = 0.1,
    size      = vector(1, 2, 1),
    color     = vector(255/255, 255/255, 0/255),
    vel       = vector(0, 0, 0),
    acc       = vector(0, 0, 0),
    mass      = 0,
    charge    = 0
)


# ── Graphs ────────────────────────────────────────────────────────────────────
# Each graph shows numerical (blue) vs analytical/theoretical (red)

X_T_Graph = graph(title='Position v Time')
X_T        = gdots(color=vector(0/255,   0/255, 153/255))   # Numerical
y_t_Theory = gdots(color=vector(255/255, 0/255,   0/255))   # Theoretical

V_T_Graph  = graph(title='Velocity v Time')
V_T        = gdots(color=vector(0/255,   0/255, 153/255))   # Numerical
V_t_theory = gdots(color=vector(255/255, 0/255,   0/255))   # Theoretical

A_T_Graph  = graph(title='Acceleration v Time')
A_T        = gdots(color=vector(0/255,   0/255, 153/255))   # Numerical
A_t_Theory = gdots(color=vector(255/255, 0/255,   0/255))   # Theoretical


# ── Physical Constants & Parameters ───────────────────────────────────────────

g         = 9.81    # Gravitational acceleration  (m/s²)
k         = 270     # Spring constant             (N/m)
m         = 70      # Mass of object              (kg)
A         = 2.46    # Amplitude of oscillation    (m)
Phi       = pi      # Initial phase angle         (rad)  — starts at max extension
Stop_Time = 10      # Simulation duration         (s)
h         = 0.01    # Time step                   (s)


# ── Derived Quantities ────────────────────────────────────────────────────────

W  = sqrt(k / m)    # Angular frequency  ω = √(k/m)   (rad/s)
Fg = m * g          # Weight of mass                   (N)


# ── Initial Conditions ────────────────────────────────────────────────────────

Time = 0
MVn  = 0       # Initial numerical velocity      (m/s)
MYn  = -2.46   # Initial numerical position      (m)  — at max extension (−A)
Yn0  = -2.46   # Initial position reference      (m)

# Initial spring and net force
Fs   = (-1 * k) * MYn    # Spring force:  Fs = −k × y
Fnet = Fs                 # Net force (no damping)
MAcc = Fnet / m           # Initial numerical acceleration


# ── Initial Theoretical (Analytical) Values ───────────────────────────────────

TYn  =            A  * cos(W * Time + Phi)    # y(t)  = A·cos(ωt + φ)
TVn  = (-1 * A * W)  * sin(W * Time + Phi)    # v(t)  = −Aω·sin(ωt + φ)
Tacc = (-1 * A * W**2) * cos(W * Time + Phi)  # a(t)  = −Aω²·cos(ωt + φ)


# ── Simulation Loop ───────────────────────────────────────────────────────────

while Time <= Stop_Time:

    rate(100, wait)

    # Spring restoring force:  Fs = −k × y
    Fs   = (-1 * k) * MYn
    Fnet = Fs
    MAcc = Fnet / m

    # Euler integration — update velocity then position
    MVn = MVn + MAcc * h
    MYn = MYn + MVn  * h

    # Update 3D scene
    Student.pos.y = MYn
    Spring.axis.y = MYn - 6

    # Analytical solution at current time
    TYn  =              A  * cos(W * Time + Phi)
    TVn  =   (-1 * A * W)  * sin(W * Time + Phi)
    Tacc = (-1 * A * W**2) * cos(W * Time + Phi)

    # Plot both numerical and theoretical values
    y_t_Theory.plot(Time, TYn)
    V_t_theory.plot(Time, TVn)
    A_t_Theory.plot(Time, Tacc)
    X_T.plot(Time, MYn)
    V_T.plot(Time, MVn)
    A_T.plot(Time, MAcc)

    Time = Time + h


# ── Result ────────────────────────────────────────────────────────────────────

print('Final position (y):', MYn)
print('Final velocity (v):', MVn)
