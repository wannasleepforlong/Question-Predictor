"""Syllabus ontology for CBSE Class 10 Science (NCERT chapter numbering, pre-rationalisation).

Subject -> Chapter -> Topic.  Each topic has weighted keyword patterns used by the mapper
(src/label.py).  Patterns are regexes matched case-insensitively against English question text.
A topic id looks like  C12.SERIES_PARALLEL .

Syllabus versions (scope masks) say which chapters/topics were assessable in a given exam year.
They encode *officially published* curriculum documents, which are legitimately available
before the exam (proposal section 10.1), not anything learned from the target paper.
"""

CHAPTERS = {
    "C01": "Chemical Reactions and Equations",
    "C02": "Acids, Bases and Salts",
    "C03": "Metals and Non-metals",
    "C04": "Carbon and its Compounds",
    "C05": "Periodic Classification of Elements",
    "C06": "Life Processes",
    "C07": "Control and Coordination",
    "C08": "How do Organisms Reproduce?",
    "C09": "Heredity and Evolution",
    "C10": "Light - Reflection and Refraction",
    "C11": "The Human Eye and the Colourful World",
    "C12": "Electricity",
    "C13": "Magnetic Effects of Electric Current",
    "C14": "Sources of Energy",
    "C15": "Our Environment",
    "C16": "Sustainable Management of Natural Resources",
}

# topic_id: (description, [(regex, weight), ...])
TOPICS = {
    # ---------------- Chemistry ----------------
    "C01.BALANCING": ("Writing and balancing chemical equations; state symbols", [
        (r"balanc\w* (the )?(chemical )?equation", 3), (r"skeletal", 3), (r"state symbols?", 2),
        (r"\bequation\b", 0.5)]),
    "C01.REACTION_TYPES": ("Combination, decomposition, displacement, double displacement, precipitation reactions", [
        (r"\bcombination reaction", 3), (r"decomposition", 3), (r"double displacement", 3),
        (r"\bdisplacement reaction", 2), (r"precipitat", 2.5), (r"type of (chemical )?reaction", 2.5),
        (r"silver (chloride|bromide)", 2), (r"lead nitrate", 2), (r"ferrous sulphate", 2), (r"quick ?lime|calcium oxide", 1.5),
        (r"barium (chloride|sulphate)", 2), (r"thermal decomposition|electrolytic decomposition|photo ?chemical", 2.5),
        (r"exothermic|endothermic", 2), (r"respiration .{0,30}exothermic", 1)]),
    "C01.REDOX": ("Oxidation and reduction; oxidising/reducing agents", [
        (r"oxidi[sz]ing agent|reducing agent", 3), (r"redox", 3), (r"\boxidi[sz]ed\b|\breduced\b", 1.5),
        (r"oxidation and reduction|gain of oxygen|loss of (oxygen|hydrogen)", 3), (r"copper oxide.{0,40}hydrogen", 2)]),
    "C01.CORROSION_RANCIDITY": ("Corrosion and rancidity in everyday life", [
        (r"rancid", 4), (r"corro", 2.5), (r"rust", 2.5), (r"antioxidant", 3), (r"nitrogen.{0,30}chips|chips.{0,40}nitrogen", 3)]),

    "C02.INDICATORS_PROPERTIES": ("Acid-base indicators; chemical properties of acids and bases", [
        (r"indicator", 2.5), (r"litmus", 2.5), (r"phenolphthalein|methyl orange", 3), (r"olfactory indicator|turmeric", 3),
        (r"hydronium|h3o", 3), (r"neutrali[sz]", 2), (r"\bacids?\b", 1), (r"\bbases?\b|\balkali", 1),
        (r"(metal )?carbonate.{0,30}acid|acid.{0,30}(carbonate|hydrogencarbonate)", 2), (r"dilut\w+ (of )?(an )?acid.{0,20}water|water to acid", 2.5),
        (r"conduct.{0,30}(acid|solution)|aqueous solution", 1), (r"hydrogen chloride|hcl gas|guard tube", 3)]),
    "C02.PH": ("pH scale and importance of pH in everyday life", [
        (r"\bph\b", 3.5), (r"tooth decay|antacid|milk of magnesia|bee sting|nettle", 3), (r"universal indicator", 2.5),
        (r"acid rain", 1.5), (r"strength of acid|strong acid|weak acid", 2), (r"methanoic|formic acid", 3), (r"gastric juice", 1.5)]),
    "C02.SALTS": ("Salts: families, common salt, NaOH (chlor-alkali), bleaching powder, baking soda, washing soda, PoP, water of crystallisation", [
        (r"bleaching powder", 4), (r"baking (soda|powder)", 4), (r"washing soda", 4), (r"plaster of paris", 4),
        (r"chlor-?alkali", 4), (r"water of crystalli[sz]ation", 4), (r"gypsum", 3), (r"sodium hydrogen ?carbonate", 3),
        (r"copper sulphate crystals|blue vitriol", 2.5), (r"family of salts|\bsalts?\b", 1.2), (r"rock salt|common salt|sodium chloride", 2),
        (r"brine", 3), (r"caso4|calcium sulphate|1/2 h2o|½ ?h2o|hemihydrate", 3.5),
        (r"aqueous solution of (a )?common salt|electrolysis of (brine|aqueous (sodium chloride|common salt))", 4), (r"soda-acid|fire[- ]extinguisher", 3)]),

    "C03.PROPERTIES": ("Physical and chemical properties of metals and non-metals", [
        (r"malleab|ductil|sonorous|lustr", 3), (r"good conductor of heat", 2), (r"amphoteric", 3),
        (r"metals? .{0,30}(react|reaction)s? with (water|oxygen|steam|dilute|acid)", 3), (r"non-?metals?", 1.5), (r"\bmetals?\b", 1),
        (r"(sodium|potassium) (is|are) (stored|kept).{0,20}kerosene", 3), (r"aqua regia", 3), (r"hydrogen gas is not evolved.{0,40}nitric", 3),
        (r"metallic oxide|basic oxide|acidic oxide", 2),
        (r"(calcium|magnesium|sodium|potassium|iron|aluminium|zinc) .{0,40}(cold|hot) water|reacts? with water|floats?", 2.5)]),
    "C03.REACTIVITY_SERIES": ("Reactivity series and displacement among metals", [
        (r"reactivity series", 4), (r"more reactive|less reactive|most reactive", 2.5), (r"displace", 2),
        (r"iron nail.{0,40}copper sulphate|copper sulphate.{0,60}iron", 2.5)]),
    "C03.IONIC_COMPOUNDS": ("Formation and properties of ionic compounds; electron-dot of ionic bond", [
        (r"ionic compound", 4), (r"ionic bond|electrovalent", 4), (r"transfer of electrons", 3),
        (r"(formation|form) of (sodium chloride|magnesium (oxide|chloride)|calcium (oxide|chloride)|potassium chloride|nacl|mgcl2|mgo|na2o)", 2.5),
        (r"high melting point", 1.5), (r"electron dot.{0,60}(sodium|magnesium|calcium|potassium)", 2)]),
    "C03.METALLURGY": ("Occurrence and extraction of metals: ores, concentration, roasting, calcination, reduction, electrolytic refining", [
        (r"\bores?\b", 2), (r"roasting|calcination", 4), (r"gangue", 4), (r"refining|electrolytic refin", 3.5), (r"metallurgy|extraction", 3),
        (r"thermit", 4), (r"cinnabar|zinc blende|bauxite|galena", 3), (r"electrolytic reduction", 3), (r"enrichment of ores|concentration of ores", 4)]),
    "C03.CORROSION_ALLOYS": ("Corrosion of metals and its prevention; alloys", [
        (r"alloy", 3.5), (r"galvani[sz]", 3.5), (r"amalgam|solder|brass|bronze|stainless steel", 3), (r"anodi[sz]", 3),
        (r"prevent\w* (of )?(rust|corrosion)", 3), (r"tarnish", 2.5), (r"green (coat|layer)", 2)]),

    "C04.BONDING_ALLOTROPES": ("Covalent bonding, electron dot structures, catenation, tetravalency, allotropes", [
        (r"covalent", 3.5), (r"electron dot", 2.5), (r"catenation", 4), (r"tetravalen", 4), (r"allotrop", 3.5),
        (r"diamond|graphite|fullerene", 2.5), (r"versatile nature of carbon|large number of (carbon )?compounds", 3),
        (r"poor conductors? of electricity.{0,30}carbon|carbon compounds .{0,40}poor conductors?", 3),
        (r"structure of (methane|ammonia|ethane|water|oxygen molecule|nitrogen molecule|cyclohexane|benzene)", 2), (r"triple bond|double bond", 1)]),
    "C04.NOMENCLATURE_SERIES": ("Saturated/unsaturated hydrocarbons, functional groups, homologous series, nomenclature, isomers", [
        (r"homologous", 4), (r"functional group", 3.5), (r"isomer", 3.5), (r"iupac|nomenclature", 3), (r"alkan|alken|alkyn", 2.5),
        (r"saturated|unsaturated", 2), (r"ketone|aldehyde|propanone|butanone|propanal|hexanal|chloropropane|bromopentane", 2.5),
        (r"structural formula", 2), (r"\bc\s?\d?h\s?\d", 1), (r"methane|ethane|propane|butane|pentane|ethene|ethyne|propene|butene", 1)]),
    "C04.CHEM_PROPERTIES": ("Chemical properties of carbon compounds: combustion, oxidation, addition (hydrogenation), substitution", [
        (r"combustion", 3), (r"sooty|yellow flame|blue flame|smoky flame", 3), (r"hydrogenation", 4), (r"addition reaction", 4),
        (r"substitution reaction", 4), (r"nickel catalyst|catalyst", 1.5), (r"alkaline potassium permanganate|acidified potassium dichromate", 3),
        (r"vegetable (oil|ghee)", 2)]),
    "C04.ETHANOL_ETHANOIC": ("Ethanol and ethanoic acid: properties, esterification, saponification", [
        (r"ethanol", 2.5), (r"ethanoic acid|acetic acid|vinegar|glacial", 3), (r"ester", 3), (r"concentrated sulph?uric acid.{0,40}(443|ethanol)|443 ?k", 3),
        (r"denatured", 3), (r"sodium ethoxide", 3), (r"alcohol", 1)]),
    "C04.SOAPS": ("Soaps and detergents; micelles; hard water", [
        (r"\bsoaps?\b", 3), (r"detergent", 3.5), (r"micelle", 4), (r"hard water|scum", 3.5), (r"saponification", 3.5), (r"cleansing action", 4)]),

    "C05.EARLY_CLASSIFICATION": ("Dobereiner's triads, Newlands' octaves, Mendeleev's periodic table", [
        (r"d[oö]bereiner|triads?", 4), (r"newland|octave", 4), (r"mendel[ée]e?v|mendeleev", 4), (r"eka-", 4)]),
    "C05.MODERN_PERIODIC": ("Modern periodic table; trends in atomic size, valency, metallic character", [
        (r"modern periodic|periodic table", 3.5), (r"atomic (size|radius)", 3), (r"\bperiod\b.{0,40}\bgroup\b|\bgroup\b.{0,40}\bperiod\b", 2.5),
        (r"electronic configuration", 1.5), (r"valency", 1), (r"metallic character|electropositive|electronegativ", 2.5), (r"atomic number", 1.2)]),

    # ---------------- Biology ----------------
    "C06.NUTRITION_PLANTS": ("Autotrophic nutrition: photosynthesis, stomata, raw materials", [
        (r"photosynth", 3.5), (r"stomat|guard cell", 3.5), (r"chlorophyll", 2.5), (r"autotroph", 3), (r"variegated|starch test|iodine solution.{0,40}leaf", 2.5),
        (r"carbon dioxide.{0,40}(plant|leaf)|desert plants", 1.5)]),
    "C06.NUTRITION_HUMAN": ("Heterotrophic nutrition; human digestive system; enzymes; amoeba nutrition", [
        (r"digest", 3), (r"alimentary canal", 4), (r"saliva|salivary|amylase", 3), (r"bile|liver|pancrea", 2.5), (r"villi|small intestine|stomach", 2.5),
        (r"pepsin|trypsin|lipase|gastric", 3), (r"heterotroph|holozoic|parasitic nutrition|saprophyt", 3), (r"amoeba.{0,40}(food|nutrition)|paramecium", 2.5),
        (r"peristal", 3), (r"emulsif", 3)]),
    "C06.RESPIRATION": ("Respiration: aerobic/anaerobic, ATP, human respiratory system, alveoli", [
        (r"respirat", 2.5), (r"aerobic|anaerobic", 3.5), (r"pyruvate|lactic acid|atp\b", 3), (r"alveol|lungs?|trachea|bronch|diaphragm", 2.5),
        (r"breath", 2), (r"mitochondri", 1.5), (r"haemoglobin", 1.5), (r"glucose.{0,40}(broken|breakdown|oxidi)", 2)]),
    "C06.TRANSPORT_HUMAN": ("Human circulatory system: heart, blood, blood vessels, lymph, double circulation", [
        (r"heart", 2.5), (r"ventricle|atri(a|um)\b|auricle", 3.5), (r"double circulation", 4), (r"blood vessels?|arter|vein|capillar", 3),
        (r"platelet|plasma|red blood cell|rbc|lymph", 3), (r"blood pressure|sphygmomanometer", 3), (r"oxygenated|deoxygenated", 3), (r"\bblood\b", 1.5)]),
    "C06.TRANSPORT_PLANTS": ("Transport in plants: xylem, phloem, transpiration, translocation", [
        (r"xylem|phloem", 4), (r"transpiration", 4), (r"translocation", 4), (r"root pressure", 3.5)]),
    "C06.EXCRETION": ("Excretion in humans (kidney, nephron, dialysis) and plants", [
        (r"excret", 3), (r"nephron", 4), (r"kidney", 3), (r"dialysis", 4), (r"urine|ureter|urinary bladder|urethra", 3), (r"glomerul|bowman", 4),
        (r"artificial kidney|haemodialysis", 4), (r"(plants?).{0,40}(get rid|waste products)", 3)]),

    "C07.NERVOUS": ("Nervous system: neuron, synapse, reflex arc, brain, spinal cord", [
        (r"neuron|nerve cell|synap|dendrite|axon", 3.5), (r"reflex", 3.5), (r"brain|cerebrum|cerebellum|medulla|pons|hypothalamus|fore ?brain|mid ?brain|hind ?brain", 3),
        (r"spinal cord", 3), (r"receptor", 2), (r"nervous (system|tissue)", 3), (r"cranium|vertebral column", 2.5), (r"gustatory|olfactory", 2)]),
    "C07.PLANT_COORDINATION": ("Coordination in plants: tropisms, plant hormones", [
        (r"tropism|phototrop|geotrop|hydrotrop|chemotrop|thigmo", 4), (r"plant hormone|phytohormone", 4), (r"auxin|gibberellin|cytokinin|abscisic", 4),
        (r"mimosa|touch[- ]me[- ]not|sensitive plant", 3.5), (r"tendril", 3), (r"pollen tube.{0,30}(towards|grow)", 2)]),
    "C07.HORMONES_ANIMALS": ("Hormones in animals; endocrine glands; feedback mechanism", [
        (r"endocrine", 4), (r"thyroxin|thyroid|goitre|iodi[sz]ed salt", 4), (r"insulin|diabetes", 4), (r"adrenaline|adrenal", 4),
        (r"pituitary|growth hormone|dwarfism|gigantism", 4), (r"testosterone|oestrogen|estrogen", 2.5), (r"feedback mechanism", 4), (r"\bhormones?\b", 1.5)]),

    "C08.ASEXUAL": ("Asexual reproduction: fission, fragmentation, regeneration, budding, spores, vegetative propagation, tissue culture", [
        (r"fission", 4), (r"fragmentation", 4), (r"regenerat", 3.5), (r"budding", 4), (r"spore", 3), (r"vegetative propagation", 4),
        (r"tissue culture", 4), (r"rhizopus|planaria|hydra|spirogyra|bryophyllum|plasmodium|leishmania", 3), (r"asexual", 3),
        (r"layering|grafting|cutting", 2.5)]),
    "C08.DNA_VARIATION": ("Importance of DNA copying and variation in reproduction", [
        (r"dna copying|copying of dna|copies of dna", 4), (r"half (the )?(number|amount) of (chromosomes|dna)|germ cells?", 2.5), (r"variation.{0,60}(reproduction|species|survival)", 3), (r"blueprint", 3)]),
    "C08.PLANT_SEXUAL": ("Sexual reproduction in flowering plants: flower parts, pollination, fertilisation, seed/fruit", [
        (r"pollinat", 4), (r"pollen", 3), (r"stamen|pistil|carpel|ovary|ovule|stigma|style|anther", 3), (r"unisexual|bisexual", 3.5),
        (r"germinat", 3), (r"cotyledon|plumule|radicle|embryo.{0,30}seed", 3), (r"double fertili[sz]ation|zygote.{0,40}(ovule|plant)", 2.5), (r"flower", 2), (r"seed", 1.5)]),
    "C08.HUMAN_REPRODUCTION": ("Human reproductive systems; puberty; fertilisation; placenta", [
        (r"placenta", 4), (r"uterus|fallopian|oviduct|testis|testes|scrotum|vas deferens|seminal|prostate", 3.5), (r"menstruat", 4),
        (r"puberty", 3.5), (r"(male|female) reproductive", 3.5), (r"sperm|ovum|egg cell|ova\b", 2.5), (r"implantation|embryo", 2), (r"childbirth|fertili[sz]ation of (the )?egg|zygote", 2.5)]),
    "C08.REPRODUCTIVE_HEALTH": ("Reproductive health: contraception, STDs, sex-selective abortion", [
        (r"contracept|condom|copper-t|loop|oral pills", 4), (r"sexually transmitted|std|hiv|aids|gonorrh|syphilis|warts", 4),
        (r"female foeticide|sex[- ]selective|prenatal sex determination", 4), (r"reproductive health", 4), (r"population (size|control)|birth control", 3)]),

    "C09.MENDEL_INHERITANCE": ("Mendel's experiments; monohybrid and dihybrid crosses; dominant/recessive traits; genes", [
        (r"mendel", 4), (r"monohybrid|dihybrid", 4), (r"dominant|recessive", 3.5), (r"\bf1\b|\bf2\b|f\s?1 generation|f\s?2 generation|f1 progeny", 3),
        (r"genotype|phenotype", 3.5), (r"pea plants?|tall.{0,20}dwarf|round.{0,20}wrinkled", 2.5), (r"\btt\b|\brryy\b|\bttrr\b", 2), (r"inherit", 1.5),
        (r"\bgenes?\b|allele", 1.5), (r"traits?", 1), (r"heredity", 2)]),
    "C09.SEX_DETERMINATION": ("Sex determination in humans and other organisms", [
        (r"sex determin", 4), (r"sex chromosome|x ?chromosome|y ?chromosome|\bxx\b|\bxy\b", 4), (r"sex of (the )?(child|baby|individual)", 4),
        (r"chromosome", 1.5)]),
    "C09.EVOLUTION": ("Evolution: acquired vs inherited traits, speciation, homologous/analogous organs, fossils, evolution by stages", [
        (r"evolution", 3.5), (r"speciation", 4), (r"homologous organ|analogous organ", 4), (r"fossil", 4), (r"acquired (trait|character)", 4),
        (r"natural selection|genetic drift", 4), (r"darwin", 3.5), (r"artificial selection|wild cabbage", 4), (r"human evolution|origin of life", 3.5)]),

    # ---------------- Physics ----------------
    "C10.MIRROR_IMAGES": ("Reflection; spherical mirrors; image formation and ray diagrams; uses of mirrors", [
        (r"concave mirror|convex mirror|spherical mirror|plane mirror", 3.5), (r"\bmirrors?\b", 2), (r"reflect", 1.5),
        (r"rear view|solar furnace|shaving|dentist|headlights?|torch", 2.5), (r"centre of curvature|pole of", 1.5)]),
    "C10.MIRROR_FORMULA": ("Mirror formula, magnification, sign convention numericals", [
        (r"mirror formula", 4), (r"(image|object) distance", 1), (r"magnification", 2.5), (r"sign convention", 3), (r"focal length.{0,60}mirror|mirror.{0,60}focal length", 2),
        (r"\bmirror\b.{0,80}\d+\s?cm", 2)]),
    "C10.REFRACTION_LAWS": ("Refraction of light; laws of refraction; refractive index; glass slab", [
        (r"refractive index|absolute refractive|optically denser|optically rarer", 4), (r"snell|laws of refraction", 4), (r"glass slab", 3.5),
        (r"lateral (displacement|shift)", 3.5), (r"speed of light.{0,40}(medium|glass|water)", 3), (r"refraction", 1.5), (r"bends? (towards|away)", 2.5)]),
    "C10.LENS_IMAGES": ("Spherical lenses; image formation by convex/concave lenses; ray diagrams", [
        (r"convex lens|concave lens|converging lens|diverging lens|spherical lens", 3.5), (r"\blens(es)?\b", 2), (r"optical centre|principal focus", 2)]),
    "C10.LENS_FORMULA_POWER": ("Lens formula, magnification, power of a lens numericals", [
        (r"lens formula", 4), (r"(image|object) distance|calculate.{0,60}(image|focal|magnification|size)", 1.5), (r"power of (a|the|this)? ?lens|dioptre|diopter", 4), (r"\blens\b.{0,80}\d+\s?cm|\d+\s?cm.{0,80}\blens\b", 2)]),

    "C11.EYE_DEFECTS": ("Human eye structure, accommodation, defects of vision and correction", [
        (r"myopia|hypermetropia|presbyopia|cataract|near[- ]sighted|far[- ]sighted", 4), (r"accommodation", 4), (r"ciliary|retina|cornea|iris|pupil|eye lens", 3),
        (r"near point|far point|least distance of distinct", 3.5), (r"human eye|\beyes?\b", 2), (r"bifocal", 3.5), (r"spectacles?", 2.5)]),
    "C11.PRISM_DISPERSION": ("Refraction through prism; dispersion; spectrum; rainbow", [
        (r"prism", 3.5), (r"dispersion", 4), (r"spectrum|vibgyor", 4), (r"rainbow", 4), (r"angle of deviation|angle of prism", 3), (r"white light", 1.5)]),
    "C11.ATMOSPHERIC_REFRACTION": ("Atmospheric refraction: twinkling of stars, advance sunrise/delayed sunset", [
        (r"atmospheric refraction", 4), (r"twinkl", 4), (r"advance sunrise|delayed sunset|sunrise|sunset", 2.5), (r"apparent (position|flattening)", 3), (r"planets? do not twinkle", 4)]),
    "C11.SCATTERING": ("Scattering of light: Tyndall effect, blue sky, reddish sun, danger signals", [
        (r"scatter", 4), (r"tyndall", 4), (r"blue colou?r of (the )?sky|sky appear", 4), (r"danger signal", 4), (r"reddish|red colou?r.{0,30}(sun|signal)", 2.5), (r"colloid", 2)]),

    "C12.CURRENT_PD": ("Electric charge, current, potential difference; ammeter/voltmeter; circuit symbols", [
        (r"electric current", 2.5), (r"potential difference", 3), (r"ammeter|voltmeter", 3), (r"coulomb|ampere|\bvolt\b", 2), (r"electrons?.{0,40}(flow|pass)", 2),
        (r"circuit diagram|schematic diagram|circuit symbols?|symbols? (of|for)", 3), (r"charge.{0,40}(flow|pass)", 2),
        (r"\bq\s?=\s?i\s?t|\bw\s?=\s?v\s?q|\bq, ?i and t|\bq, ?v and w", 4), (r"\bcharge\b", 1)]),
    "C12.OHMS_RESISTIVITY": ("Ohm's law, V-I graph, resistance and resistivity; factors affecting resistance", [
        (r"ohm'?s law", 4), (r"resistivity", 4), (r"v ?- ?i graph|i ?- ?v graph|graph.{0,40}(current|potential)", 3), (r"length.{0,40}(area|cross)", 2),
        (r"factors? (on which|affecting).{0,30}resistance", 4), (r"alloys?.{0,40}heating elements?|nichrome|tungsten", 3), (r"\bresistance\b", 1.5)]),
    "C12.SERIES_PARALLEL": ("Resistors in series and parallel; equivalent resistance numericals", [
        (r"series", 2.5), (r"parallel", 2.5), (r"equivalent resistance|effective resistance|net resistance|total resistance", 4),
        (r"resistors?", 2), (r"\d+\s?(ohm|Ω|w\b)", 1.5)]),
    "C12.HEATING_POWER": ("Heating effect of current (Joule's law); electric power; energy in kWh", [
        (r"heating effect", 4), (r"joule'?s law", 4), (r"electric power|\bpower\b.{0,40}(bulb|appliance|heater|watt)", 3), (r"kilo ?watt ?hour|kwh|\bunits? of (electrical )?energy", 4),
        (r"\bwatts?\b|\d+\s?w\b", 2), (r"electric (iron|heater|bulb|toaster|kettle)|filament", 2.5), (r"fuse", 1.5), (r"cost of (energy|electricity)", 3)]),

    "C13.FIELD_LINES": ("Magnetic field and field lines; compass; bar magnet", [
        (r"magnetic field lines?", 4), (r"compass", 3.5), (r"bar magnet", 3.5), (r"magnetic field", 2), (r"\bmagnets?\b", 1.5)]),
    "C13.CURRENT_FIELD": ("Magnetic field due to current in straight conductor, circular loop, solenoid; right-hand thumb rule; electromagnets", [
        (r"solenoid", 4), (r"right[- ]hand thumb", 4), (r"circular (loop|coil)|current[- ]carrying (straight )?(conductor|wire|loop|coil)", 3), (r"electromagnet", 3.5),
        (r"oersted", 3), (r"magnetic field.{0,60}(current|conductor|wire)", 2.5)]),
    "C13.FORCE_MOTOR": ("Force on current-carrying conductor; Fleming's left-hand rule; (electric motor only pre-2023)", [
        (r"fleming'?s left|left[- ]hand rule", 4), (r"electric motor|\bmotor\b", 4), (r"force.{0,40}(current[- ]carrying|conductor)", 3), (r"commutator|split ring|armature", 4),
        (r"\bmri\b|magnetic resonance", 3)]),
    "C13.EMI_GENERATOR": ("Electromagnetic induction; Fleming's right-hand rule; electric generator; AC/DC", [
        (r"electromagnetic induction|induced current", 4), (r"galvanometer", 3), (r"generator|dynamo", 4), (r"fleming'?s right|right[- ]hand rule", 4),
        (r"alternating current|direct current|\bac\b|\bd\.?c\.?\b", 2.5), (r"slip rings?|brushes", 3), (r"faraday", 3), (r"two coils|coil[- ]?(1|2|a|b)\b", 3)]),
    "C13.DOMESTIC_CIRCUITS": ("Domestic electric circuits: earthing, fuse, overloading, short-circuiting", [
        (r"domestic (electric )?circuit", 4), (r"earth wire|earthing|live wire|neutral wire", 4), (r"overload", 4), (r"short[- ]circuit", 4), (r"fuse", 3),
        (r"\b220 ?v\b|mcb|miniature circuit breaker", 2.5)]),

    "C14.CONVENTIONAL": ("Conventional sources: fossil fuels, thermal and hydro power, biomass, biogas, wind", [
        (r"biogas|bio-gas|gobar", 4), (r"fossil fuel", 3.5), (r"thermal power", 4), (r"hydro ?(power|electric)|\bdam\b", 3), (r"windmill|wind energy|wind farm", 4),
        (r"charcoal|good fuel|ideal fuel|fuel", 2), (r"source of energy|sources of energy", 3)]),
    "C14.NONCONVENTIONAL": ("Non-conventional: solar cells/cookers, tidal, wave, ocean thermal, geothermal, nuclear", [
        (r"solar (cell|cooker|panel|energy)", 4), (r"tidal|wave energy|ocean thermal", 4), (r"geothermal", 4), (r"nuclear (fission|fusion|energy|power)", 4),
        (r"renewable|non-?renewable|exhaustible", 3)]),

    "C15.ECOSYSTEM_FOODCHAIN": ("Ecosystem components; food chains and webs; trophic levels; 10% law; biological magnification", [
        (r"food chain|food web", 4), (r"trophic level", 4), (r"ecosystem", 3), (r"producer|consumer|herbivore|carnivore|decomposer", 2.5),
        (r"10 ?(%|percent) law|ten percent", 4), (r"biological magnification|biomagnification", 4), (r"pesticides?.{0,40}(food|accumulat)", 2.5), (r"aquarium|pond|lake", 1.5)]),
    "C15.OZONE_WASTE": ("Ozone layer depletion; CFCs; waste management; biodegradable vs non-biodegradable", [
        (r"ozone", 4), (r"cfc|chlorofluoro", 4), (r"biodegradable", 4), (r"non-?biodegradable", 4), (r"garbage|waste (disposal|management)|kulhad|disposable cups", 3.5),
        (r"plastic", 2), (r"ultraviolet|uv radiation", 2.5)]),

    "C16.RESOURCES": ("Sustainable management: forests & wildlife, water harvesting, dams, coal & petroleum, 3Rs, Ganga action plan", [
        (r"reduce, ?reuse|three r|3 ?r|\brecycl", 4), (r"rain ?water harvesting|khadin|bundhis|kulhs|ahars", 4), (r"ganga action plan|coliform", 4),
        (r"forest|wildlife|chipko|stakeholder|sal forest", 3), (r"natural resources", 3), (r"sustainable", 3), (r"coal and petroleum|petroleum", 2.5), (r"large dams?", 3)]),
}

# Topics removed by the 2022-23 NCERT/CBSE rationalisation (in force for exams 2023 onward).
RATIONALISED_REMOVED = {"C05.EARLY_CLASSIFICATION", "C05.MODERN_PERIODIC", "C09.EVOLUTION",
                        "C13.EMI_GENERATOR", "C14.CONVENTIONAL", "C14.NONCONVENTIONAL",
                        "C16.RESOURCES"}

# CBSE 2021-22 Term-2 syllabus (exam Apr-May 2022): chapters 4, 5, 8, 9, 11, 12? -> official list:
# Ch 4 Carbon compounds, Ch 5 Periodic classification, Ch 8 How do organisms reproduce,
# Ch 9 Heredity & evolution, Ch 12 Electricity, Ch 13 Magnetic effects, Ch 15 Our environment,
# Ch 16 Management of natural resources (internal assessment only).  Term-1 (Nov 2021) covered the rest.
TERM2_2022_CHAPTERS = {"C04", "C05", "C08", "C09", "C12", "C13", "C15"}


def in_scope(topic_id: str, year: int) -> bool:
    """Official syllabus scope for the board exam held in `year` (known before the exam)."""
    ch = topic_id.split(".")[0]
    if year <= 2020:
        return True
    if year == 2022:
        return ch in TERM2_2022_CHAPTERS and topic_id != "C16.RESOURCES"
    return topic_id not in RATIONALISED_REMOVED


def scope_version(year: int) -> str:
    return "full-2018" if year <= 2020 else ("term2-2022" if year == 2022 else "rationalised-2023")
