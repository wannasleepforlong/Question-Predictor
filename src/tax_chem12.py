"""CBSE Class 12 Chemistry (043) syllabus ontology. NCERT chapter numbering (pre-rationalisation)."""

CHAPTERS = {
    "H01": "The Solid State", "H02": "Solutions", "H03": "Electrochemistry", "H04": "Chemical Kinetics",
    "H05": "Surface Chemistry", "H06": "General Principles and Processes of Isolation of Elements",
    "H07": "The p-Block Elements", "H08": "The d- and f-Block Elements", "H09": "Coordination Compounds",
    "H10": "Haloalkanes and Haloarenes", "H11": "Alcohols, Phenols and Ethers",
    "H12": "Aldehydes, Ketones and Carboxylic Acids", "H13": "Amines", "H14": "Biomolecules",
    "H15": "Polymers", "H16": "Chemistry in Everyday Life",
}

TOPICS = {
    "H01.SOLID_STATE": ("Crystal lattices, unit cells, packing, density, defects, electrical/magnetic properties of solids", [
        (r"unit cell|crystal lattice|lattice", 3.5), (r"\bfcc\b|\bbcc\b|ccp|hcp|face[- ]centred|body[- ]centred", 4), (r"packing efficiency|close[- ]?pack", 4),
        (r"schottky|frenkel|point defect|f-centre", 4.5), (r"amorphous|crystalline solid", 3.5), (r"tetrahedral voids?|octahedral voids?|voids?", 3), (r"density of (the )?(metal|crystal|unit cell)", 2.5), (r"edge length", 3)]),
    "H02.CONCENTRATION_RAOULT": ("Concentration terms, solubility, Henry's law, Raoult's law, ideal/non-ideal solutions, azeotropes", [
        (r"raoult", 4), (r"henry'?s law", 4.5), (r"azeotrop", 4.5), (r"molality|molarity|mole fraction|mass percentage|ppm", 3), (r"ideal solution|non-ideal|positive deviation|negative deviation", 4), (r"vapour pressure", 2.5)]),
    "H02.COLLIGATIVE": ("Colligative properties, osmotic pressure, van't Hoff factor, abnormal molar mass", [
        (r"colligative", 4.5), (r"osmo(tic|sis)|reverse osmosis", 4), (r"van'?t ?hoff", 4.5), (r"elevation (in|of) boiling point|depression (in|of) freezing point|ebullioscopic|cryoscopic", 4.5), (r"relative lowering", 4), (r"abnormal molar mass|association|dissociation", 2.5), (r"isotonic|hypertonic|hypotonic", 4), (r"\bk[bf]\b", 2)]),
    "H03.CELLS_NERNST": ("Galvanic cells, electrode potential, Nernst equation, Gibbs energy, EMF", [
        (r"nernst", 4.5), (r"galvanic|electrochemical cell|daniell", 4), (r"electrode potential|\be°|standard (reduction )?potential|emf of (the )?cell|\bemf\b", 3.5), (r"gibbs (free )?energy|δ ?g|delta ?g", 2.5), (r"salt bridge|she\b|standard hydrogen electrode", 3.5), (r"equilibrium constant", 1.5)]),
    "H03.CONDUCTANCE_ELECTROLYSIS": ("Conductance, molar conductivity, Kohlrausch's law, electrolysis, Faraday's laws, batteries, corrosion", [
        (r"conductivity|conductance", 4), (r"kohlrausch", 4.5), (r"limiting molar|λ ?m|lambda", 3), (r"faraday'?s (first |second )?laws?|electrolysis", 3.5), (r"batter(y|ies)|dry cell|mercury cell|lead storage|fuel cell", 4), (r"corrosion|rusting", 3.5), (r"weak electrolyte|strong electrolyte", 3)]),
    "H04.RATE_LAW_ORDER": ("Rate of reaction, rate law, order, molecularity, integrated rate equations, half-life", [
        (r"rate (law|constant|of (the )?reaction|expression)", 3.5), (r"order of (the )?reaction|first[- ]order|zero[- ]order|second[- ]order|pseudo", 4), (r"molecularity", 4.5), (r"half[- ]life|t ?1/2", 3.5), (r"integrated rate", 4), (r"rate determining", 3)]),
    "H04.ARRHENIUS": ("Temperature dependence of rate, activation energy, Arrhenius equation, collision theory, catalysts", [
        (r"arrhenius", 4.5), (r"activation energy", 4.5), (r"collision theory|effective collision", 4), (r"temperature coefficient", 3.5), (r"catalyst .{0,40}(rate|activation)", 2.5)]),
    "H05.SURFACE": ("Adsorption, catalysis, colloids, emulsions", [
        (r"adsorption|adsorb|physisorption|chemisorption", 4.5), (r"freundlich", 4.5), (r"colloid|sol\b|lyophilic|lyophobic|tyndall|brownian|coagulation|peptization", 4), (r"emulsion|emulsifier", 4), (r"micelle", 3.5), (r"hardy[- ]schulze|zeta potential|electrophoresis", 4.5), (r"zeolites?|shape[- ]selective", 3.5), (r"enzyme catalysis|heterogeneous catalysis|homogeneous catalysis", 3.5)]),
    "H06.METALLURGY": ("Occurrence and extraction of metals; concentration, reduction, refining, Ellingham", [
        (r"metallurgy|extraction of", 3.5), (r"froth flotation|leaching|roasting|calcination|smelting", 4.5), (r"ellingham", 4.5), (r"zone refining|van arkel|mond process|electrolytic refining|liquation|poling", 4.5), (r"\bores?\b|gangue|flux|slag", 3), (r"blast furnace|cast iron|pig iron", 3.5)]),
    "H07.GROUP15_16": ("Group 15 and 16 elements: nitrogen, phosphorus, ammonia, nitric acid, oxygen, ozone, sulphur, sulphuric acid", [
        (r"group 1[56]|pnictogen|chalcogen", 4), (r"ammonia|nitric acid|ostwald", 3.5), (r"phosph(orus|ine|orus pentachloride|orous)|pcl[35]", 3.5), (r"ozone|sulph(ur dioxide|uric acid)|contact process|oleum", 3.5), (r"allotrop", 2)]),
    "H07.GROUP17_18": ("Group 17 and 18 elements: halogens, interhalogens, noble gases", [
        (r"group 1[78]|halogens?|interhalogen", 4), (r"chlorine|fluorine|bromine|iodine", 2.5), (r"noble gas|xenon|xef[246]|\bhelium|\bargon|\bneon", 4), (r"hydrochloric acid|oxoacids? of (chlorine|halogen)", 3), (r"bleaching powder", 2.5)]),
    "H08.D_BLOCK": ("Transition elements: properties, oxidation states, colour, magnetism, K2Cr2O7, KMnO4", [
        (r"transition (elements?|metals?)|d-block", 4), (r"(dichromate|permanganate)|k2cr2o7|kmno4", 4), (r"oxidation states?", 2), (r"(magnetic moment|paramagnetic|unpaired electrons?).{0,60}(ion|transition|metal)", 2.5), (r"catalytic (property|activity)|interstitial compounds?|alloy", 2.5), (r"\bsc\b|\bti\b|\bmn\b|\bcr\b|\bcu\b|\bzn\b|\bfe\b|\bco\b|\bni\b|\bv\b", 1), (r"e°.{0,30}(m2\+|mn|cr|cu|zn)", 2.5), (r"enthalpy of atomi[sz]ation", 3.5)]),
    "H08.F_BLOCK": ("Lanthanoids and actinoids; lanthanoid contraction", [(r"lanthan", 4.5), (r"actin(oid|ide)", 4.5), (r"f-block|inner transition", 4.5)]),
    "H09.COORD_NOMENCLATURE_ISOMERISM": ("Werner's theory, ligands, coordination number, IUPAC names, isomerism", [
        (r"werner", 4.5), (r"ligand", 3), (r"iupac name|write the (iupac )?name|formula of the (complex|following)", 2.5), (r"coordination (number|compounds?|entity|sphere)", 3), (r"(geometrical|optical|linkage|ionisation|ionization|coordination) isomer", 4.5), (r"ambidentate|chelat|denticity|bidentate|hexadentate|edta", 4), (r"\[(co|fe|ni|cr|pt|cu)\(", 2), (r"double salt", 3.5)]),
    "H09.COORD_BONDING": ("Valence bond theory, crystal field theory, colour and magnetism of complexes", [
        (r"crystal field|δ ?o|delta ?o|splitting", 4.5), (r"valence bond theory|hybridi[sz]ation", 3), (r"(inner|outer) orbital complex|high spin|low spin|spin[- ]only", 4.5), (r"spectrochemical series|strong field|weak field", 4.5), (r"colour of (the )?complex|coloured complex", 3)]),
    "H10.HALOALKANES": ("Haloalkanes: preparation, SN1/SN2, elimination, stereochemistry", [
        (r"haloalkane|alkyl halide", 4), (r"sn ?1|sn ?2|nucleophilic substitution", 4.5), (r"racemi[sz]|chiral|enantiomer|optical(ly)? activ|inversion of configuration", 3.5), (r"saytzeff|zaitsev|dehydrohalogenation|elimination", 3.5), (r"finkelstein|swarts|grignard", 3.5), (r"chloroform|iodoform|freons?|ddt|carbon tetrachloride", 2.5), (r"\bch3(cl|br|i)\b|bromo(ethane|propane|butane)|chloro(ethane|propane|butane|methane)", 2), (r"(butyl|propyl|ethyl|methyl|alkyl) (bromide|chloride|iodide)|alkyl halides?", 3)]),
    "H10.HALOARENES": ("Haloarenes: preparation, reactivity, electrophilic substitution, Wurtz-Fittig", [
        (r"haloarene|aryl halide|chlorobenzene|bromobenzene", 4), (r"wurtz|fittig", 4), (r"sandmeyer", 3), (r"resonance.{0,40}(c-?x|halo)", 3), (r"electrophilic substitution", 2)]),
    "H11.ALCOHOLS": ("Alcohols: preparation, properties, dehydration, oxidation, tests", [
        (r"alcohols?", 3), (r"ethanol|methanol|propan-?[12]-?ol|butan-?[12]-?ol", 2.5), (r"lucas", 4), (r"dehydration", 2.5), (r"hydroboration|acid[- ]catalysed hydration", 3.5), (r"primary,? secondary(,| and) tertiary alcohol", 3.5), (r"pcc|pyridinium chlorochromate", 3)]),
    "H11.PHENOLS_ETHERS": ("Phenols: acidity, reactions (Kolbe, Reimer-Tiemann); ethers: Williamson synthesis", [
        (r"phenol", 3.5), (r"kolbe", 4.5), (r"reimer|tiemann", 4.5), (r"williamson", 4.5), (r"\bethers?\b|anisole|methoxy", 3.5), (r"acidity of phenol|phenoxide", 4), (r"salicyl", 3)]),
    "H12.ALDEHYDES_KETONES": ("Aldehydes and ketones: preparation, nucleophilic addition, aldol, Cannizzaro, tests", [
        (r"aldehyde|ketone", 3), (r"aldol", 4.5), (r"cannizzaro", 4.5), (r"clemmensen|wolff[- ]kishner", 4.5), (r"tollens|fehling|benedict", 3.5), (r"nucleophilic addition", 4), (r"iodoform test", 3), (r"rosenmund|stephen|etard|gatterman", 4), (r"acetaldehyde|acetone|benzaldehyde|acetophenone|propanal|propanone|butanal|butanone|ethanal", 2.5), (r"semicarbazone|oxime|hydrazone|2,4-dnp", 3.5), (r"carbonyl", 2), (r"\bhcn\b|cyanohydrin|hydroxypropanoic", 2.5)]),
    "H12.CARBOXYLIC_ACIDS": ("Carboxylic acids: preparation, acidity, HVZ, decarboxylation", [
        (r"carboxylic acid", 4), (r"hell[- ]volhard|hvz", 4.5), (r"decarboxylation", 4), (r"acidity of (carboxylic|acids?)|pka", 3), (r"benzoic acid|acetic acid|ethanoic acid|chloroacetic|trichloroacetic", 2.5), (r"esterification|acid chloride|anhydride", 2.5), (r"ch2cooh|stronger acid than|-cooh", 3)]),
    "H13.AMINES": ("Amines: classification, preparation, basicity, reactions, diazonium salts", [
        (r"amines?\b", 3), (r"aniline", 3.5), (r"diazonium", 4.5), (r"hoffmann|gabriel|carbylamine|hinsberg", 4.5), (r"basic (strength|character|nature)|pkb", 3.5), (r"coupling reaction|azo dye", 4), (r"methylamine|ethylamine|dimethylamine|trimethylamine", 3), (r"nitrobenzene|nitro compounds?", 2.5), (r"c6h5so2cl|benzenesulphonyl|benzene ?sulfonyl", 4.5), (r"\bc3h9n\b|propanamine|ethanamine", 2.5)]),
    "H14.CARBOHYDRATES": ("Carbohydrates: classification, glucose, fructose, disaccharides, polysaccharides", [
        (r"carbohydrate", 4), (r"glucose|fructose|sucrose|maltose|lactose", 3.5), (r"starch|cellulose|glycogen|amylose|amylopectin", 3.5), (r"anomer|glycosidic|pyranose|furanose", 4.5), (r"reducing sugar|invert sugar|monosaccharide|disaccharide|polysaccharide", 4)]),
    "H14.PROTEINS_NUCLEIC": ("Amino acids, proteins, structure, denaturation, enzymes, vitamins, nucleic acids, hormones", [
        (r"amino acids?|zwitter", 4), (r"proteins?|peptide", 3.5), (r"denaturation|primary structure|secondary structure|tertiary structure|α-helix|alpha[- ]helix|β-pleated", 4), (r"vitamins?", 3.5), (r"nucleic acid|nucleotide|nucleoside|\bdna\b|\brna\b", 3.5), (r"enzymes?", 2), (r"hormones?", 2.5), (r"essential amino", 4)]),
    "H15.POLYMERS": ("Polymers: classification, polymerisation, rubber, biodegradable polymers", [
        (r"polymer", 4), (r"monomer", 4), (r"nylon|bakelite|terylene|dacron|teflon|pvc|polythene|buna|neoprene|glyptal|melamine", 4), (r"vulcani[sz]", 4.5), (r"addition polymer|condensation polymer|copolymer|thermosetting|thermoplastic|elastomer", 4.5), (r"phbv|biodegradable polymer", 4.5)]),
    "H16.EVERYDAY": ("Chemistry in everyday life: drugs, antacids, analgesics, antiseptics, soaps, detergents, food additives", [
        (r"analgesic|antipyretic|antiseptic|disinfectant|antibiotic|antacid|antihistamine|tranquili[sz]er|antifertility", 4.5), (r"artificial sweetener|food preservative|aspartame|saccharin|alitame|sucralose", 4.5), (r"soaps?|detergents?|cationic detergent|anionic detergent", 3.5), (r"drugs?", 2.5)]),
}

UNIT = {c: c for c in CHAPTERS}   # CBSE Chemistry weightage is given per chapter

RATIONALISED_REMOVED = {"H01.SOLID_STATE", "H05.SURFACE", "H06.METALLURGY", "H07.GROUP15_16", "H07.GROUP17_18",
                        "H15.POLYMERS", "H16.EVERYDAY"}
# Term-2 (2021-22): Electrochemistry, Kinetics, Surface, d&f block, Coordination, Aldehydes/Ketones/Acids, Amines
TERM2_2022_CHAPTERS = {"H03", "H04", "H05", "H08", "H09", "H12", "H13"}


def in_scope(topic_id, year):
    ch = topic_id.split(".")[0]
    if year <= 2020:
        return True
    if year == 2022:
        return ch in TERM2_2022_CHAPTERS
    return topic_id not in RATIONALISED_REMOVED


def scope_version(year):
    return "full-2018" if year <= 2020 else ("term2-2022" if year == 2022 else "rationalised-2023")
