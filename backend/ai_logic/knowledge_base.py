"""
AI GURU - Knowledge Base Module for 11th-12th Grade Competitive Exams
Focused on: JEE (Main/Advanced), NEET, Board Exams, NDA, BITSAT
Subjects: Physics, Chemistry, Mathematics, Biology (NEET)
"""

# Domain-specific knowledge for competitive exam preparation
KNOWLEDGE_BASE = {
    
    # ==================== PHYSICS ====================
    
    "kinematics": {
        "keywords": ["kinematics", "motion", "velocity", "acceleration", "displacement", "equations of motion"],
        "beginner": """Kinematics studies motion without considering forces.
        Key equations (constant acceleration):
        1. v = u + at (velocity-time relation)
        2. s = ut + ½at² (position-time relation)
        3. v² = u² + 2as (velocity-displacement relation)
        
        Where: u = initial velocity, v = final velocity, a = acceleration, s = displacement, t = time
        
        Tip for JEE/NEET: Always draw diagrams! Choose positive direction clearly.
        Common mistake: Confusing distance with displacement.""",
        
        "intermediate": """Advanced kinematics concepts:
        - Relative motion: v_AB = v_A - v_B
        - Projectile motion: Horizontal and vertical components independent
        - Circular motion: Centripetal acceleration = v²/r
        
        Problem-solving strategy:
        1. List known quantities (u, v, a, s, t)
        2. Identify unknown
        3. Choose appropriate equation
        4. Check units and direction
        
        JEE trick: For projectile, time of flight = 2u·sinθ/g, Range = u²·sin2θ/g""",
        
        "advanced": """Competitive exam focus:
        - Variable acceleration: Use calculus (a = dv/dt, v = ds/dt)
        - Relative motion in 2D: Vector addition/subtraction
        - Non-uniform circular motion: Tangential + centripetal acceleration
        
        JEE Advanced topics: Rain-man problems, river-boat problems, wedge problems.
        Strategy: Master graphical analysis (v-t, a-t graphs). Practice kinematics + calculus integration."""
    },
    
    "newton's laws": {
        "keywords": ["newton", "force", "mass", "friction", "tension", "normal force", "free body diagram"],
        "beginner": """Newton's Laws - Foundation of mechanics:
        1. First Law: Object continues its state unless external force acts (Inertia)
        2. Second Law: F = ma (Force causes acceleration)
        3. Third Law: Action = -Reaction (forces in pairs)
        
        Key forces:
        - Weight: W = mg (downward)
        - Normal: N (perpendicular to surface)
        - Friction: f = μN (opposes motion)
        - Tension: T (along string/rope)
        
        NEET/JEE tip: ALWAYS draw Free Body Diagram (FBD) first!""",
        
        "intermediate": """Problem-solving with Newton's Laws:
        1. Draw FBD for each object
        2. Resolve forces along axes
        3. Apply F_net = ma for each object
        4. Solve simultaneous equations
        
        Friction types:
        - Static: f_s ≤ μ_s·N (prevents motion)
        - Kinetic: f_k = μ_k·N (during motion)
        
        Connected systems: Pulley problems, Atwood machine
        JEE strategy: Write equations systematically for multi-body problems.""",
        
        "advanced": """Advanced applications for JEE:
        - Pseudo forces in non-inertial frames
        - Constraint relations in pulley systems
        - Wedge and block problems with friction
        - Spring-mass systems with Newton's second law
        
        Key insight: For system of particles, F_external = M_total × a_CM
        JEE Advanced: Combine with energy/momentum for complex problems.
        Practice: Variable mass problems (rocket motion)."""
    },
    
    "work energy power": {
        "keywords": ["work", "energy", "kinetic energy", "potential energy", "power", "conservation of energy"],
        "beginner": """Work-Energy Theorem simplifies many problems!
        
        Work: W = F·s·cosθ (Energy transferred by force)
        Kinetic Energy: KE = ½mv²
        Potential Energy: PE = mgh (gravitational)
        Power: P = W/t = F·v
        
        Conservation of Energy: Total energy remains constant (if no friction)
        KE₁ + PE₁ = KE₂ + PE₂
        
        JEE tip: Use energy method when asked for speed at a point (faster than kinematics!)""",
        
        "intermediate": """Work-Energy Applications:
        - Work by variable force: W = ∫F·dx
        - Spring potential energy: PE = ½kx²
        - Work-Energy Theorem: W_net = ΔKE
        
        Problem types:
        1. Vertical circles: Minimum velocity at top = √(gr)
        2. Spring problems: Energy conservation with elastic PE
        3. Inclined plane with friction: W_friction = -μmg·cosθ·s
        
        Strategy: Energy method avoids complex force analysis!""",
        
        "advanced": """JEE/NEET Advanced concepts:
        - Conservative vs non-conservative forces
        - Elastic vs inelastic collisions (energy conservation)
        - Power in rotational motion: P = τω
        - Variable force problems using calculus
        
        JEE Advanced tricks:
        - Combine energy + momentum for collision problems
        - Use reduced mass for two-body problems
        - Graph interpretation: Area under F-x graph = Work
        
        Common error: Forgetting to account for all forms of energy."""
    },
    
    "electrostatics": {
        "keywords": ["electrostatics", "coulomb", "electric field", "potential", "capacitor", "gauss law"],
        "beginner": """Electrostatics - Study of stationary charges:
        
        Coulomb's Law: F = k·q₁q₂/r² (k = 9×10⁹ Nm²/C²)
        Electric Field: E = F/q = kQ/r²
        Electric Potential: V = kQ/r
        Relation: E = -dV/dr
        
        Capacitor: C = Q/V
        Parallel plate: C = ε₀A/d
        Energy stored: U = ½CV²
        
        NEET/JEE tip: Field lines never cross! They start from +ve, end at -ve charge.""",
        
        "intermediate": """Key concepts for competitive exams:
        
        Gauss Law: ∮E·dA = Q_enclosed/ε₀
        Applications: Field due to sphere, cylinder, plane sheet
        
        Potential difference: V_AB = -∫E·dr
        Equipotential surfaces: Perpendicular to field lines
        
        Capacitor combinations:
        - Series: 1/C_eq = 1/C₁ + 1/C₂
        - Parallel: C_eq = C₁ + C₂
        
        JEE strategy: Use symmetry with Gauss law, saves calculation time!""",
        
        "advanced": """JEE Advanced level:
        - Dipole field and potential: E ∝ 1/r³, V ∝ 1/r²
        - Dielectrics in capacitors: C' = KC
        - Energy density: u = ½ε₀E²
        - Redistribution of charge between capacitors
        
        Problem-solving:
        1. Continuous charge distribution: Use integration
        2. Induced charges on conductors
        3. Force on dielectric slab
        
        JEE trick: Mechanical force on capacitor = ½Q²·dC/dx"""
    },
    
    # ==================== CHEMISTRY ====================
    
    "atomic structure": {
        "keywords": ["atomic structure", "bohr model", "quantum numbers", "orbitals", "electronic configuration"],
        "beginner": """Atomic Structure basics:
        
        Bohr's Model (for hydrogen):
        - Electrons in fixed orbits
        - Energy: E_n = -13.6/n² eV
        - Radius: r_n = 0.529n² Å
        
        Quantum numbers (n, l, m, s):
        - n: Principal (1,2,3...) - shell
        - l: Azimuthal (0 to n-1) - subshell (s,p,d,f)
        - m: Magnetic (-l to +l) - orbital orientation
        - s: Spin (±½)
        
        JEE tip: Aufbau principle → Fill orbitals from lowest energy.""",
        
        "intermediate": """Electronic configuration rules:
        1. Aufbau: 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p...
        2. Pauli exclusion: Max 2 electrons per orbital
        3. Hund's rule: Max unpaired electrons before pairing
        
        Exceptions (JEE important!):
        - Cr: [Ar]3d⁵4s¹ (not 3d⁴4s²)
        - Cu: [Ar]3d¹⁰4s¹ (not 3d⁹4s²)
        
        Shapes: s(spherical), p(dumbbell), d(complex)
        
        NEET focus: Remember isoelectronic species, effective nuclear charge concepts.""",
        
        "advanced": """Advanced quantum mechanics for JEE:
        - Heisenberg uncertainty: Δx·Δp ≥ h/4π
        - De Broglie wavelength: λ = h/mv
        - Photoelectric effect: KE_max = hν - φ
        
        Periodic trends:
        - Atomic radius: Decreases across period, increases down group
        - Ionization energy: Opposite of atomic radius
        - Electronegativity: F > O > N > Cl
        
        JEE tricks: Exceptions in trends, diagonal relationships, anomalies of first element."""
    },
    
    "chemical bonding": {
        "keywords": ["chemical bonding", "ionic", "covalent", "hybridization", "vsepr", "molecular orbital"],
        "beginner": """Types of Chemical Bonds:
        
        1. Ionic: Metal + Non-metal (electron transfer)
           Example: NaCl - Na⁺ + Cl⁻
        
        2. Covalent: Non-metal + Non-metal (electron sharing)
           Example: H₂, O₂, N₂
        
        3. Coordinate: One atom donates both electrons
           Example: NH₃ → BF₃
        
        VSEPR Theory predicts shape:
        - Linear (2 BP): CO₂
        - Tetrahedral (4 BP): CH₄
        - Bent (2 BP + 2 LP): H₂O
        
        JEE tip: Lone pairs repel more than bond pairs!""",
        
        "intermediate": """Hybridization (JEE/NEET crucial):
        - sp: Linear, 180° (BeF₂, CO₂)
        - sp²: Trigonal planar, 120° (BF₃, C₂H₄)
        - sp³: Tetrahedral, 109.5° (CH₄, NH₃)
        - sp³d: Trigonal bipyramidal (PCl₅)
        - sp³d²: Octahedral (SF₆)
        
        Calculation: Hybridization = ½(V + M - C + A)
        V=valence, M=monovalent atoms, C=cation charge, A=anion charge
        
        Bond parameters:
        - Bond order = (Bonding - Antibonding electrons)/2
        - Higher order → Shorter length, Higher energy""",
        
        "advanced": """Molecular Orbital Theory (JEE Advanced):
        
        MO filling: σ1s < σ*1s < σ2s < σ*2s < (π2p = π2p) < σ2p < (π*2p = π*2p) < σ*2p
        
        For O₂ and F₂: σ2p comes before π2p
        
        Magnetic properties:
        - Paramagnetic: Unpaired electrons (O₂)
        - Diamagnetic: All paired (N₂)
        
        JEE questions test: Bond order calculation, magnetic behavior prediction.
        
        Advanced: Resonance structures, formal charge, delocalization in benzene."""
    },
    
    # ==================== MATHEMATICS ====================
    
    "quadratic equations": {
        "keywords": ["quadratic", "roots", "discriminant", "parabola", "vieta formulas"],
        "beginner": """Quadratic Equation: ax² + bx + c = 0
        
        Solution: x = [-b ± √(b²-4ac)] / 2a
        
        Discriminant D = b² - 4ac determines nature:
        - D > 0: Two real distinct roots
        - D = 0: Two equal real roots
        - D < 0: No real roots (complex)
        
        Sum of roots: α + β = -b/a
        Product of roots: αβ = c/a
        
        JEE tip: For quick solving, factor when possible: x² - 5x + 6 = (x-2)(x-3)""",
        
        "intermediate": """Advanced properties (JEE Main/Advanced):
        
        Forming equation from roots:
        x² - (α+β)x + αβ = 0
        
        Common vs uncommon roots between two quadratics:
        If ax² + bx + c = 0 and px² + qx + r = 0 have common root,
        then: (br - qc)² = (cp - ar)(aq - bp)
        
        Maximum/Minimum of f(x) = ax² + bx + c:
        Occurs at x = -b/2a
        Value = -D/4a
        
        Graph: Parabola opens up if a>0, down if a<0""",
        
        "advanced": """JEE Advanced concepts:
        
        Location of roots:
        - Both roots > k: D≥0, -b/2a > k, f(k) > 0
        - Roots on opposite sides of k: f(k) < 0
        
        Relation between roots:
        If α, β are roots and α² + β² = k:
        Use (α+β)² - 2αβ = k
        
        Quadratic inequalities:
        ax² + bx + c > 0 depends on sign of 'a' and location of roots.
        
        Descartes rule of signs for positive/negative roots.
        
        JEE trick: Use transformation x = 1/y for reciprocal roots."""
    },
    
    "trigonometry": {
        "keywords": ["trigonometry", "sine", "cosine", "tan", "identities", "inverse trigonometric"],
        "beginner": """Basic Trigonometric Ratios:
        sin θ = opposite/hypotenuse
        cos θ = adjacent/hypotenuse
        tan θ = opposite/adjacent
        
        Reciprocals: cosec = 1/sin, sec = 1/cos, cot = 1/tan
        
        Fundamental identities:
        - sin²θ + cos²θ = 1
        - 1 + tan²θ = sec²θ
        - 1 + cot²θ = cosec²θ
        
        Standard angles (0°, 30°, 45°, 60°, 90°) - MUST MEMORIZE for JEE!
        
        Allied angles: sin(90°-θ) = cosθ, cos(90°-θ) = sinθ""",
        
        "intermediate": """Compound angle formulas (HIGH WEIGHTAGE in JEE):
        
        sin(A±B) = sinA·cosB ± cosA·sinB
        cos(A±B) = cosA·cosB ∓ sinA·sinB
        tan(A±B) = (tanA ± tanB)/(1 ∓ tanA·tanB)
        
        Double angle:
        sin2A = 2sinA·cosA
        cos2A = cos²A - sin²A = 2cos²A - 1 = 1 - 2sin²A
        tan2A = 2tanA/(1-tan²A)
        
        Triple angle formulas: sin3A, cos3A
        
        Product-to-sum and sum-to-product formulas for JEE Advanced.""",
        
        "advanced": """JEE Main/Advanced important topics:
        
        Inverse trigonometric functions:
        - Domain and range restrictions
        - sin⁻¹x + cos⁻¹x = π/2
        - tan⁻¹x + cot⁻¹x = π/2
        - tan⁻¹x + tan⁻¹y = tan⁻¹[(x+y)/(1-xy)]
        
        Trigonometric equations:
        General solutions of sinx = sinα, cosx = cosα, tanx = tanα
        
        Properties of triangles:
        Sine rule: a/sinA = b/sinB = c/sinC = 2R
        Cosine rule: c² = a² + b² - 2ab·cosC
        Area = ½ab·sinC = √[s(s-a)(s-b)(s-c)]
        
        Maximum/minimum of expressions like a·sinθ + b·cosθ = √(a²+b²)"""
    },
    
    "calculus": {
        "keywords": ["calculus", "derivative", "integration", "limit", "continuity", "differentiability"],
        "beginner": """Calculus - Study of change:
        
        Limit: Value function approaches as x→a
        lim(x→a) f(x) = L
        
        Derivative: Rate of change
        f'(x) = lim(h→0) [f(x+h) - f(x)]/h
        
        Basic derivatives (MEMORIZE):
        - d/dx(xⁿ) = nxⁿ⁻¹
        - d/dx(sinx) = cosx
        - d/dx(cosx) = -sinx
        - d/dx(eˣ) = eˣ
        - d/dx(lnx) = 1/x
        
        Integration: Reverse of differentiation
        ∫xⁿ dx = xⁿ⁺¹/(n+1) + C""",
        
        "intermediate": """Differentiation rules (JEE essential):
        
        1. Product rule: d/dx(uv) = u'v + uv'
        2. Quotient rule: d/dx(u/v) = (u'v - uv')/v²
        3. Chain rule: d/dx[f(g(x))] = f'(g(x))·g'(x)
        
        Applications:
        - Tangent/Normal: Slope = dy/dx
        - Maxima/Minima: f'(x) = 0, check f''(x)
        - Rate of change problems
        
        Integration techniques:
        - Substitution: ∫f(g(x))·g'(x)dx = ∫f(u)du
        - By parts: ∫u·v dx = u∫v dx - ∫(u'∫v dx)dx
        - Partial fractions for rational functions""",
        
        "advanced": """JEE Advanced calculus:
        
        Continuity and differentiability:
        - Function continuous at x=a if lim(x→a) f(x) = f(a)
        - Differentiable ⇒ Continuous (but not vice versa)
        - |x| continuous everywhere, not differentiable at x=0
        
        Rolle's Theorem, LMVT, Taylor series
        
        Definite integration:
        - ∫[a to b] f(x)dx = Area under curve
        - Properties: ∫[a to b] = -∫[b to a]
        - ∫[0 to a] f(x)dx = ∫[0 to a] f(a-x)dx
        
        Applications: Area between curves, volume of revolution
        
        Differential equations: dy/dx = f(x,y), variable separable, linear DE"""
    },
    
    # ==================== BIOLOGY (NEET) ====================
    
    "cell biology": {
        "keywords": ["cell", "membrane", "organelles", "mitochondria", "nucleus", "er", "golgi"],
        "beginner": """Cell - Basic unit of life:
        
        Types:
        1. Prokaryotic: No true nucleus (Bacteria)
        2. Eukaryotic: True nucleus (Animals, Plants)
        
        Key organelles:
        - Nucleus: Genetic material (DNA)
        - Mitochondria: Powerhouse (ATP production)
        - Ribosomes: Protein synthesis
        - ER: Transport system
        - Golgi: Packaging and secretion
        - Lysosomes: Digestive bags
        
        NEET tip: Cell membrane is selectively permeable (fluid mosaic model)""",
        
        "intermediate": """Detailed organelle functions (NEET important):
        
        Mitochondria:
        - Double membrane, cristae
        - Cellular respiration: Krebs cycle, ETC
        - Own DNA (maternal inheritance)
        
        Endoplasmic Reticulum:
        - Rough ER: Has ribosomes, protein synthesis
        - Smooth ER: Lipid synthesis, detoxification
        
        Golgi Apparatus: Packaging, modification, secretion
        
        Lysosomes: Contain hydrolytic enzymes, pH 4.5
        Autophagy, autolysis
        
        Cell membrane: Phospholipid bilayer, proteins (integral, peripheral)
        Transport: Diffusion, osmosis, active transport""",
        
        "advanced": """NEET Advanced cell biology:
        
        Cell division:
        - Mitosis: Prophase, Metaphase, Anaphase, Telophase
        - Meiosis: Reduction division, crossing over
        
        Cell cycle: G1, S, G2, M phases
        Checkpoints, cyclins, CDKs
        
        Membrane transport:
        - Passive: Simple diffusion, facilitated diffusion
        - Active: Primary (Na-K pump), Secondary
        - Bulk: Endocytosis, Exocytosis
        
        Signal transduction: Receptors, second messengers (cAMP)
        
        NEET focus: Diagrams, differences (prokaryotic vs eukaryotic, plant vs animal)"""
    },
    
    "genetics": {
        "keywords": ["genetics", "dna", "rna", "mendel", "inheritance", "gene", "chromosome", "mutation"],
        "beginner": """Genetics - Study of heredity:
        
        DNA: Double helix, A-T and G-C base pairing
        Gene: Unit of heredity
        Chromosome: Packaged DNA
        
        Mendel's Laws:
        1. Law of Dominance: Dominant trait expressed
        2. Law of Segregation: Alleles separate during gamete formation
        3. Law of Independent Assortment: Different genes assort independently
        
        Genotype: Genetic makeup (TT, Tt, tt)
        Phenotype: Physical expression (Tall, Short)
        
        NEET tip: Practice Punnett squares for crosses!""",
        
        "intermediate": """Inheritance patterns (NEET high weightage):
        
        Monohybrid cross: F2 ratio = 3:1
        Dihybrid cross: F2 ratio = 9:3:3:1
        Test cross: F1 × recessive parent
        
        Sex determination:
        - XX: Female, XY: Male
        - Sex-linked inheritance: Hemophilia, Color blindness
        
        DNA replication:
        - Semi-conservative
        - Enzymes: Helicase, Primase, DNA polymerase, Ligase
        
        Protein synthesis:
        Transcription (DNA → RNA) → Translation (RNA → Protein)
        Genetic code: 64 codons, 20 amino acids""",
        
        "advanced": """NEET Advanced genetics:
        
        Mutations:
        - Point mutation: Substitution, insertion, deletion
        - Chromosomal aberrations: Deletion, duplication, inversion, translocation
        
        Genetic disorders:
        - Autosomal: Sickle cell, Thalassemia
        - Sex-linked: Hemophilia, Duchenne MD
        - Chromosomal: Down syndrome (trisomy 21), Turner, Klinefelter
        
        Molecular basis:
        - Central dogma: DNA → RNA → Protein
        - Regulation: Operon model (lac operon, trp operon)
        - DNA fingerprinting: VNTR, forensics
        
        Evolution: Hardy-Weinberg principle, natural selection, speciation"""
    },
}

# Fallback explanations for general questions
GENERAL_EXPLANATIONS = {
    "how to study": """Effective study strategy for competitive exams:
    1. Understand concepts deeply, don't just memorize
    2. Practice numericals daily (Physics, Chemistry, Math)
    3. Make short notes and formula sheets
    4. Solve previous year questions (highly recommended!)
    5. Take regular mock tests
    6. Focus on weak areas
    7. Stay consistent - 6-8 hours daily study
    
    Subject-wise tips:
    - Physics: Master numerical problem-solving
    - Chemistry: Memorize + understand reactions
    - Math: Practice, practice, practice!
    - Biology (NEET): Diagrams and NCERT line-by-line""",
    
    "exam strategy": """Competitive exam strategy:
    
    Before exam:
    - Revise formulas and important concepts
    - Don't study new topics on last day
    - Get good sleep (8 hours)
    
    During exam:
    - Read questions carefully
    - Attempt easy questions first
    - Manage time: Don't spend too long on one question
    - Use elimination method in MCQs
    - Check negative marking pattern
    - Keep 10-15 min for review
    
    JEE/NEET specific: Accuracy > Speed initially. Build speed with practice.""",
    
    "time management": """Time management for 11th-12th students:
    
    Daily schedule (8-10 hours):
    - Morning: Most difficult subject (2-3 hours)
    - Afternoon: Medium difficulty (2-3 hours)
    - Evening: Revision + practice (2-3 hours)
    - Night: Light reading or biology
    
    Weekly plan:
    - 6 days study + 1 day full revision
    - Take mock tests on Sundays
    
    Balance: 40% theory + 60% problem-solving
    
    Remember: Quality > Quantity. Focused 4 hours better than distracted 8 hours!"""
}


def get_topic_keywords():
    """Extract all keywords for topic matching"""
    all_keywords = {}
    for topic, data in KNOWLEDGE_BASE.items():
        for keyword in data["keywords"]:
            all_keywords[keyword.lower()] = topic
    return all_keywords


def get_exam_tips():
    """Return general exam preparation tips"""
    return {
        "jee": "Focus on NCERT first, then reference books. Practice previous 10 years papers.",
        "neet": "NCERT is Bible for NEET. Read line by line. Practice diagrams.",
        "boards": "NCERT enough. Focus on writing practice and time management.",
        "physics": "Master free body diagrams and sign conventions.",
        "chemistry": "Balance equations well. Remember exceptions.",
        "math": "No shortcuts - practice minimum 50 problems per chapter.",
        "biology": "Mnemonics help! Create your own memory tricks."
    }
