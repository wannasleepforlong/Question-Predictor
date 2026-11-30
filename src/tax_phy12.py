"""CBSE Class 12 Physics (042) syllabus ontology. NCERT chapter numbering (pre-rationalisation)."""

CHAPTERS = {
    "P01": "Electric Charges and Fields", "P02": "Electrostatic Potential and Capacitance",
    "P03": "Current Electricity", "P04": "Moving Charges and Magnetism", "P05": "Magnetism and Matter",
    "P06": "Electromagnetic Induction", "P07": "Alternating Current", "P08": "Electromagnetic Waves",
    "P09": "Ray Optics and Optical Instruments", "P10": "Wave Optics", "P11": "Dual Nature of Radiation and Matter",
    "P12": "Atoms", "P13": "Nuclei", "P14": "Semiconductor Electronics", "P15": "Communication Systems",
}

TOPICS = {
    "P01.COULOMB_FIELD": ("Charge, Coulomb's law, electric field, field lines, dipole", [
        (r"coulomb'?s law", 4), (r"electric field (lines?|intensity|due to)", 3), (r"electric dipole|dipole moment", 3.5), (r"point charges?", 2),
        (r"quanti[sz]ation of charge|conservation of charge", 3.5), (r"torque on (an? )?(electric )?dipole", 3), (r"\bcharges? .{0,30}(placed|separated)", 1.5)]),
    "P01.GAUSS": ("Electric flux and Gauss's law; field of wire, sheet, shell", [
        (r"gauss", 4), (r"electric flux|\bflux\b", 2.5), (r"gaussian surface", 4), (r"infinite(ly long)? (line|wire|plane|sheet)|charged (sheet|shell|sphere)", 3), (r"linear charge density|surface charge density", 3)]),
    "P02.POTENTIAL": ("Electrostatic potential, potential energy, equipotential surfaces", [
        (r"electrostatic potential|electric potential", 3.5), (r"equipotential", 4), (r"potential energy of (a |the )?(system|dipole|charges?)", 3.5), (r"potential gradient", 2), (r"work done in (moving|bringing)", 2.5)]),
    "P02.CAPACITORS": ("Capacitors, capacitance, combinations, dielectrics, energy stored", [
        (r"capacit", 4), (r"dielectric", 3.5), (r"parallel plate", 3), (r"energy stored", 2.5), (r"\bpf\b|\bμf\b|microfarad|picofarad", 2.5), (r"polari[sz]ation", 1.5)]),
    "P03.OHM_DRIFT": ("Drift velocity, mobility, Ohm's law, resistivity, temperature dependence", [
        (r"drift (velocity|speed)", 4), (r"mobility", 3.5), (r"resistivity|conductivity", 3), (r"relaxation time", 4), (r"ohm'?s law", 3), (r"temperature coefficient|variation of resistance with temperature", 3.5), (r"current density", 3), (r"i ?- ?v (graph|characteristic)", 1.5), (r"ohm'?s law is (obeyed|valid|not obeyed)|ohmic", 3)]),
    "P03.CELLS_KIRCHHOFF": ("EMF, internal resistance, cells in series/parallel, Kirchhoff's rules, Wheatstone bridge, potentiometer", [
        (r"kirchhoff", 4), (r"wheatstone", 4), (r"meter bridge|metre bridge", 4), (r"potentiometer", 4), (r"internal resistance", 3.5), (r"\bemf\b|electromotive", 3), (r"cells? (in|connected in) (series|parallel)", 3), (r"terminal voltage|balancing length|balance point", 3)]),
    "P03.COMBINATION_POWER": ("Resistor networks, equivalent resistance, electrical power", [
        (r"equivalent resistance|effective resistance", 3.5), (r"resistors? .{0,30}(series|parallel)", 2.5), (r"electric(al)? power|power dissipated", 2.5), (r"\bresistance\b", 1)]),
    "P04.BIOT_AMPERE": ("Biot-Savart law, Ampere's circuital law, field of wire, loop, solenoid, toroid", [
        (r"\bbiot", 4), (r"amp[eè]re'?s? (circuital )?law", 4), (r"solenoid|toroid", 3.5), (r"circular (loop|coil)", 2.5), (r"magnetic field (at|due to) .{0,40}(wire|loop|coil|centre|conductor)", 3), (r"long straight (wire|conductor)", 2)]),
    "P04.FORCE_TORQUE": ("Lorentz force, motion in magnetic field, force between conductors, torque on loop, galvanometer, cyclotron", [
        (r"lorentz", 4), (r"cyclotron", 4), (r"galvanometer", 3), (r"(force|torque) on (a )?(current|loop|coil|moving charge)", 3.5), (r"(two )?parallel (current[- ]carrying )?(wires|conductors)", 3), (r"helical|circular path|radius of (the )?(circular )?path", 3), (r"(convert|conversion).{0,40}(ammeter|voltmeter)|shunt", 3.5), (r"magnetic moment of (a )?(current )?loop", 2.5), (r"velocity selector", 3.5)]),
    "P05.MAGNETISM": ("Bar magnet, magnetic dipole, earth's magnetism, dia/para/ferro-magnetism, susceptibility, hysteresis", [
        (r"diamagnet|paramagnet|ferromagnet", 4), (r"susceptibility|permeability", 3), (r"hysteresis|retentivity|coercivity", 4), (r"bar magnet", 3), (r"magnetic (dipole|declination|inclination|dip)|earth'?s magnet", 3.5), (r"curie", 3.5), (r"magneti[sz]ation|magnetic intensity", 3)]),
    "P06.FARADAY_LENZ": ("Magnetic flux, Faraday's and Lenz's laws, motional emf, eddy currents", [
        (r"faraday", 3.5), (r"lenz", 4), (r"induced (emf|current)", 3.5), (r"magnetic flux", 3), (r"motional emf|rod .{0,40}(moving|moved|slid)", 3.5), (r"eddy current", 4), (r"electromagnetic induction", 3)]),
    "P06.INDUCTANCE": ("Self and mutual inductance; AC generator", [
        (r"self[- ]inductance|mutual inductance|self[- ]induction|mutual induction", 4), (r"inductance", 3), (r"\bac generator|\bdynamo|generator", 3), (r"energy stored in (an? )?inductor", 3.5)]),
    "P07.AC_CIRCUITS": ("AC voltage, reactance, LCR series circuit, impedance, resonance, power factor, LC oscillations", [
        (r"reactance|impedance", 4), (r"resonan", 3.5), (r"power factor|wattless", 4), (r"lcr|series l ?- ?c ?- ?r|l-c-r", 4), (r"phasor", 3.5), (r"\brms\b|root mean square|peak value", 3), (r"lc oscillat", 4), (r"alternating (current|voltage)|\bac source|\bac circuit", 2.5), (r"quality factor|q[- ]factor", 3)]),
    "P07.TRANSFORMER": ("Transformers", [(r"transformer", 4.5), (r"step[- ](up|down)", 3.5), (r"turns ratio|primary (coil|winding)|secondary (coil|winding)", 3)]),
    "P08.EM_WAVES": ("Displacement current, EM wave properties, electromagnetic spectrum", [
        (r"displacement current", 7), (r"electromagnetic (waves?|spectrum|radiation)", 3.5), (r"microwaves?|infra-?red|ultraviolet|x-?rays?|gamma rays?|radio waves", 2.5), (r"maxwell", 3)]),
    "P09.REFLECTION_REFRACTION": ("Mirrors, refraction, total internal reflection, refraction at spherical surfaces, lenses, lens maker's formula, power, combinations", [
        (r"total internal reflection|critical angle|optical fib", 4), (r"lens ?maker", 4.5), (r"refractive index", 2.5), (r"(convex|concave) (lens|mirror)", 2.5), (r"focal length", 2), (r"spherical (surface|refracting)", 3.5), (r"power of (a |the )?(lens|combination)", 3), (r"real depth|apparent depth", 3), (r"\blens(es)?\b|\bmirrors?\b", 1), (r"glass sphere|air bubble|spherical (glass|refracting)", 4)]),
    "P09.PRISM": ("Refraction through a prism; dispersion; scattering", [(r"prism", 4), (r"angle of (minimum )?deviation|minimum deviation", 4), (r"dispersion", 3), (r"scattering|rainbow", 2.5)]),
    "P09.INSTRUMENTS": ("Microscopes and telescopes; magnifying power", [
        (r"microscope", 4), (r"telescope", 4), (r"magnifying power", 4), (r"eyepiece|objective (lens)?", 3), (r"(astronomical|reflecting|refracting) telescope|cassegrain", 3.5), (r"normal adjustment|least distance of distinct vision", 3)]),
    "P10.HUYGENS_INTERFERENCE": ("Huygens principle, wavefronts, coherent sources, Young's double slit, fringe width", [
        (r"huygen", 4), (r"wavefront", 3.5), (r"young'?s? double[- ]slit|ydse|double slit", 4), (r"fringe width|fringes?", 3), (r"interference", 3.5), (r"coherent", 3), (r"path difference", 2.5)]),
    "P10.DIFFRACTION_POLARISATION": ("Single-slit diffraction, resolving power, polarisation, Brewster's law, Malus' law", [
        (r"diffraction", 4), (r"single slit", 3.5), (r"polari[sz]", 4), (r"brewster", 4), (r"malus", 4), (r"polaroid", 4), (r"resolving power|limit of resolution", 3.5), (r"central maximum", 3)]),
    "P11.PHOTOELECTRIC": ("Photoelectric effect, Einstein's equation, work function, stopping potential", [
        (r"photo-?electric", 4.5), (r"work function", 4), (r"stopping potential|cut-?off (voltage|potential)", 4), (r"threshold (frequency|wavelength)", 4), (r"einstein'?s? (photoelectric )?equation", 3.5), (r"photons?", 2), (r"photo-?cell|photo-?current", 3)]),
    "P11.DE_BROGLIE": ("Matter waves, de Broglie wavelength, Davisson-Germer", [
        (r"de[- ]?broglie", 4.5), (r"matter waves?", 4), (r"davisson|germer", 4.5), (r"wave nature of (matter|electrons?)", 3.5)]),
    "P12.ATOM_MODELS": ("Rutherford alpha-scattering, Bohr model, hydrogen spectrum, energy levels", [
        (r"rutherford|alpha[- ]particle scattering|gold foil", 4), (r"bohr", 4), (r"distance of closest approach|impact parameter", 4), (r"hydrogen (atom|spectrum)|spectral series|lyman|balmer|paschen", 4), (r"energy level|ground state|excited state|orbit", 2.5), (r"ionization (energy|potential)", 2.5)]),
    "P13.NUCLEI": ("Nuclear size, mass defect, binding energy, radioactivity, fission, fusion", [
        (r"binding energy", 4), (r"mass defect", 4), (r"nucle(us|i|ar)", 2), (r"fission|fusion", 3.5), (r"radioactiv|half[- ]life|decay constant|alpha decay|beta decay", 3.5), (r"nuclear (density|radius|force|size)", 3.5), (r"isotopes?|isobars?|isotones?", 3), (r"\bmev\b|q[- ]value", 2)]),
    "P14.SEMICONDUCTORS_DIODES": ("Semiconductors, intrinsic/extrinsic, p-n junction, diode, rectifiers, Zener, LED, photodiode, solar cell", [
        (r"semiconductor", 3), (r"p-?n junction|junction diode", 4), (r"rectifier|rectification", 4), (r"zener", 4), (r"intrinsic|extrinsic|n-type|p-type|dop(ed|ing)", 3.5), (r"depletion (region|layer)|barrier potential", 4), (r"forward bias|reverse bias", 3.5), (r"\bled\b|light emitting diode|photodiode|solar cell", 3.5), (r"energy band|band gap|valence band|conduction band", 3.5), (r"\bholes?\b", 1)]),
    "P14.TRANSISTOR_LOGIC": ("Transistors, amplifiers, oscillators, logic gates", [
        (r"transistor", 4.5), (r"logic gate|\band gate|\bor gate|\bnand|\bnor\b|truth table", 4.5), (r"amplifier|current gain|voltage gain", 3.5), (r"common[- ]emitter|common[- ]base", 4), (r"oscillator", 3)]),
    "P15.COMMUNICATION": ("Communication systems: modulation, propagation, bandwidth", [
        (r"modulation|modulated|amplitude modulat", 4.5), (r"communication system", 4.5), (r"ground wave|sky wave|space wave", 4.5), (r"bandwidth", 3), (r"transmitter|receiver|repeater|antenna", 3), (r"carrier wave", 4)]),
}

UNIT = {"P01": "U1", "P02": "U1", "P03": "U2", "P04": "U3", "P05": "U3", "P06": "U4", "P07": "U4", "P08": "U5",
        "P09": "U6", "P10": "U6", "P11": "U7", "P12": "U8", "P13": "U8", "P14": "U9", "P15": "U9"}

RATIONALISED_REMOVED = {"P15.COMMUNICATION", "P14.TRANSISTOR_LOGIC"}
# Term-2 (2021-22) theory syllabus: EM waves, Optics, Dual nature, Atoms & Nuclei, Electronic devices
TERM2_2022_CHAPTERS = {"P08", "P09", "P10", "P11", "P12", "P13", "P14"}


def in_scope(topic_id, year):
    ch = topic_id.split(".")[0]
    if year == 2020:   # 2019-20 syllabus (confirmed by the 2019-20 SQP): communication systems and transistors deleted
        return topic_id not in RATIONALISED_REMOVED
    if year <= 2019:
        return True
    if year == 2022:
        return ch in TERM2_2022_CHAPTERS and topic_id not in ("P15.COMMUNICATION", "P14.TRANSISTOR_LOGIC")
    return topic_id not in RATIONALISED_REMOVED


def scope_version(year):
    return "full-2018" if year <= 2020 else ("term2-2022" if year == 2022 else "rationalised-2023")
