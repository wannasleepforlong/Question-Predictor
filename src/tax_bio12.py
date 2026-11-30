"""CBSE Class 12 Biology (044) syllabus ontology. NCERT chapter numbering (pre-rationalisation)."""

CHAPTERS = {
    "B01": "Reproduction in Organisms", "B02": "Sexual Reproduction in Flowering Plants", "B03": "Human Reproduction",
    "B04": "Reproductive Health", "B05": "Principles of Inheritance and Variation", "B06": "Molecular Basis of Inheritance",
    "B07": "Evolution", "B08": "Human Health and Disease", "B09": "Strategies for Enhancement in Food Production",
    "B10": "Microbes in Human Welfare", "B11": "Biotechnology: Principles and Processes",
    "B12": "Biotechnology and its Applications", "B13": "Organisms and Populations", "B14": "Ecosystem",
    "B15": "Biodiversity and Conservation", "B16": "Environmental Issues",
}

TOPICS = {
    "B01.ORGANISM_REPRODUCTION": ("Asexual and sexual reproduction in organisms, life span, vegetative propagation", [
        (r"life span", 3.5), (r"asexual reproduction", 3.5), (r"vegetative propagation|offsets?|rhizome|bulbil|runner|sucker", 3.5), (r"zoospore|conidia|gemmule|budding|binary fission", 3.5), (r"oestrous|menstrual cycle.{0,30}(primates|non-primates)", 2.5), (r"clone", 2)]),
    "B02.FLOWER_GAMETOPHYTES": ("Flower structure, microsporogenesis, pollen, megasporogenesis, embryo sac", [
        (r"microsporangi|microsporogenesis|microspore|pollen grain|tapetum|anther (wall|lobe)", 4), (r"megasporangi|megasporogenesis|megaspore|embryo sac|ovule|nucellus|integument|funicle|chalaza|micropyle", 4), (r"synergid|antipodal|polar nuclei|egg apparatus", 4.5), (r"exine|intine|sporopollenin|germ pore", 4.5), (r"monosporic", 4.5), (r"gynoecium|androecium|apocarpous|syncarpous|multicarpellary|bicarpellary|michelia|papaver", 4.5)]),
    "B02.POLLINATION": ("Pollination types, agents, outbreeding devices, pollen-pistil interaction, artificial hybridisation", [
        (r"pollinat", 4), (r"autogamy|geitonogamy|xenogamy|chasmogam|cleistogam", 4.5), (r"self-incompatib|outbreeding|emasculation|bagging", 4.5), (r"pollen[- ]pistil", 4.5), (r"stigma|\bstyles?\b", 1.5)]),
    "B02.FERTILISATION_SEED": ("Double fertilisation, endosperm, embryo, seed, fruit, apomixis, polyembryony", [
        (r"maize grain|castor seed|bean seed|\bgrains?\b", 3.5),
        (r"double fertili[sz]ation|triple fusion|syngamy", 4.5), (r"endosperm", 4), (r"apomixis|polyembryony|parthenocarp", 4.5), (r"false fruit|true fruit|pericarp", 4), (r"perisperm|scutellum|coleoptile|coleorhiza|cotyledon|dicot embryo|monocot embryo", 4), (r"seed dormancy|albuminous|non-albuminous", 4)]),
    "B03.HUMAN_REPRODUCTION": ("Human reproductive systems, gametogenesis, menstrual cycle, fertilisation, implantation, pregnancy, parturition, lactation", [
        (r"spermatogenesis|oogenesis|gametogenesis", 4.5), (r"menstrua|ovulation|follicular phase|luteal phase|corpus luteum", 4), (r"seminiferous|leydig|sertoli|epididymis|vas deferens|seminal vesicle|prostate|testis|testes", 4), (r"ovary|fallopian|oviduct|uterus|endometrium|graafian|ampulla|infundibulum", 3.5), (r"implantation|blastocyst|trophoblast|inner cell mass|morula|placenta|parturition|lactation|colostrum", 4), (r"\bfsh\b|\blh\b|\bhcg\b|oxytocin|relaxin|progesterone|estrogen", 2.5), (r"acrosome|zona pellucida|\bsperms?\b|\bovum\b", 2)]),
    "B04.REPRODUCTIVE_HEALTH": ("Contraception, MTP, STDs, infertility, ART (IVF, ZIFT, GIFT, ICSI), amniocentesis", [
        (r"contracepti|iud|copper-?t|lippes loop|vasectomy|tubectomy|oral pills|saheli|condom|diaphragm|cervical cap|lactational amenorrh", 4.5), (r"\bmtp\b|medical termination", 4.5), (r"sexually transmitted|\bstds?\b|\bstis?\b|gonorrh|syphilis|genital herpes|chlamydi", 4), (r"infertil|\bivf\b|\bzift\b|\bgift\b|\bicsi\b|\biui\b|test tube bab|assisted reproductive", 4.5), (r"amniocentesis|reproductive health|population (explosion|growth).{0,40}(control|india)", 3.5), (r"artificial insemination", 3)]),
    "B05.MENDELIAN": ("Mendel's laws, monohybrid/dihybrid crosses, incomplete dominance, codominance, multiple alleles, test cross", [
        (r"mendel", 4), (r"monohybrid|dihybrid|test cross|back cross", 4.5), (r"incomplete dominance|co-?dominance|multiple allel", 4.5), (r"law of (dominance|segregation|independent assortment)", 4.5), (r"blood groups?|\babo\b|\bi\s?\^?\s?[ab]\b", 3), (r"phenotyp|genotyp", 3), (r"\bf1\b|\bf2\b|9:3:3:1|3:1|1:2:1", 2.5), (r"snapdragon|pleiotrop|polygenic", 4)]),
    "B05.CHROMOSOMAL_DISORDERS": ("Chromosomal theory, linkage, sex determination, mutation, pedigree analysis, Mendelian and chromosomal disorders", [
        (r"linkage|recombination frequenc|morgan|drosophila", 4), (r"sex determination|xx-?xo|xx-?xy|zw-?zz|haplodiploid", 4.5), (r"pedigree", 4.5), (r"haemophilia|hemophilia|sickle[- ]cell|phenylketonuria|thalassemia|colour blindness|color blindness", 4.5), (r"down'?s? syndrome|klinefelter|turner'?s? syndrome|trisomy|aneuploidy|polyploidy", 4.5), (r"mutation|point mutation|frameshift", 3), (r"sex[- ]linked|x-linked|autosomal (dominant|recessive)", 4)]),
    "B06.DNA_STRUCTURE_REPLICATION": ("DNA/RNA structure, packaging, search for genetic material, replication", [
        (r"complementary strand|strands? of (a |the )?dna|dna segment|base pairing|5.?\s?-.{0,20}3", 3.5),
        (r"double helix|double helical|watson|chargaff|nucleosome|histone|chromatin|euchromatin|heterochromatin", 4), (r"griffith|avery|hershey|\bchase\b|transforming principle", 4.5), (r"replication|semi-?conservative|meselson|stahl|okazaki|dna polymerase|replication fork|leading strand|lagging strand", 4.5), (r"nucleotide|nucleoside|phosphodiester|purine|pyrimidine", 3), (r"genetic material", 3)]),
    "B06.TRANSCRIPTION_TRANSLATION": ("Transcription, genetic code, tRNA, translation, lac operon", [
        (r"transcription|rna polymerase|promoter|terminator|template strand|coding strand", 4), (r"splicing|introns?|exons?|capping|tailing|hnrna", 4), (r"genetic code|codon|anticodon|degenera|start codon|stop codon", 4.5), (r"translation|ribosome|trna|aminoacylation|charging of trna", 4), (r"lac operon|operon|repressor|inducer|lactose", 4.5), (r"\bmrna\b", 2)]),
    "B06.GENOME_FINGERPRINTING": ("Human Genome Project, DNA fingerprinting, VNTRs", [
        (r"paternity|forensic|drop of blood|crime", 4.5),
        (r"human genome project|\bhgp\b|\bests?\b|sequence annotation", 4.5), (r"dna fingerprint|vntr|satellite dna|minisatellite|southern blot", 4.5), (r"polymorphism", 2.5)]),
    "B07.EVOLUTION": ("Origin of life, evidences, theories, natural selection, Hardy-Weinberg, adaptive radiation, human evolution", [
        (r"evolution", 3.5), (r"miller|urey|oparin|haldane|origin of life", 4.5), (r"homologous organs?|analogous organs?|divergent|convergent", 4.5), (r"adaptive radiation|darwin'?s? finches|australian marsupials", 4.5), (r"hardy[- ]weinberg|gene pool|genetic drift|founder effect|gene flow", 4.5), (r"natural selection|darwin|lamarck|de vries|industrial melanism|peppered moth", 4), (r"homo (habilis|erectus|sapiens)|neanderthal|dryopithecus|ramapithecus|australopithec", 4.5), (r"fossils?", 3)]),
    "B08.DISEASES_IMMUNITY": ("Pathogens and diseases (malaria, typhoid, etc.), immunity, vaccines, allergy, autoimmunity, AIDS, cancer, drugs", [
        (r"malaria|plasmodium|typhoid|pneumonia|ringworm|ascaris|filaria|elephantiasis|amoebiasis|common cold|dengue|chikungunya", 4.5), (r"immun|antibod|antigen|vaccin|b-?lymphocyte|t-?lymphocyte|interferon|\big[gema]\b", 4), (r"allerg|autoimmun|histamine", 4), (r"\baids\b|\bhiv\b|retrovirus|helper t", 4.5), (r"cancer|tumou?r|metastasis|carcinogen|oncogen", 4), (r"drugs?|alcohol abuse|opioid|cannabinoid|cocaine|morphine|heroin|addiction", 3.5), (r"lymphoid organs?|thymus|bone marrow|spleen|lymph node", 3)]),
    "B09.FOOD_PRODUCTION": ("Animal husbandry, plant breeding, SCP, tissue culture, biofortification", [
        (r"animal husbandry|dairy|poultry|apiculture|bee-?keeping|fisheries|inbreeding|outbreeding|out-crossing|cross-?breeding|moet", 4.5), (r"plant breeding|germplasm|hybrid varieties|semi-dwarf|green revolution|biofortification", 4.5), (r"single cell protein|\bscp\b", 4.5), (r"artificial insemination.{0,40}(cattle|cow|animal)|(cattle|cow|animal).{0,60}artificial insemination", 4.5)]),
    "B09.TISSUE_CULTURE": ("Plant tissue culture and micropropagation (retained after rationalisation)", [
        (r"tissue culture|micro-?propagation|somaclone|somatic hybrid|protoplast|totipoten|explant|meristem culture|pomato", 5)]),
    "B10.MICROBES": ("Microbes in household, industrial products, sewage treatment, biogas, biocontrol, biofertilisers", [
        (r"microbes?|microorganisms?", 2.5), (r"lactobacillus|curd|yeast|saccharomyces|fermentation", 3.5), (r"antibiotic|penicillin|fleming", 3.5), (r"statins?|cyclosporin|streptokinase|lipase|pectinase|citric acid|aspergillus|monascus|trichoderma", 4.5), (r"sewage|activated sludge|primary treatment|secondary treatment|bod\b|biochemical oxygen demand|flocs", 4.5), (r"biogas|methanogen|methanobacterium|gobar", 4.5), (r"biocontrol|bacillus thuringiensis|baculovirus|nucleopolyhedrovirus|trichoderma", 4), (r"bio-?fertili[sz]er|rhizobium|azotobacter|mycorrhiza|cyanobacteria|anabaena|nostoc", 4)]),
    "B11.BIOTECH_TOOLS": ("Restriction enzymes, vectors, cloning, gel electrophoresis, PCR, bioreactors, rDNA process", [
        (r"restriction (enzyme|endonuclease|site)|ecori|palindrom|sticky ends?", 4.5), (r"vector|plasmid|pbr322|ori\b|selectable marker|insertional inactivation|blue-?white|β-galactosidase", 4.5), (r"gel electrophoresis|elution|ethidium bromide", 4.5), (r"\bpcr\b|polymerase chain reaction|taq", 4.5), (r"bioreactor|downstream processing|stirred tank", 4.5), (r"recombinant dna|rdna|genetic engineering|competent (host|cells)|microinjection|gene gun|biolistic|agrobacterium.{0,30}(vector|ti plasmid)|ti plasmid", 4), (r"ligase|cloning", 3)]),
    "B12.BIOTECH_APPLICATIONS": ("Bt crops, RNAi, GM insulin, gene therapy, molecular diagnosis, transgenic animals, biopiracy", [
        (r"\bbt\b|bt cotton|cry (genes?|proteins?)|bacillus thuringiensis", 4.5), (r"rnai|rna interference|meloidogyne|nematode", 4.5), (r"nematode[- ]resistant|tobacco plant|pest[- ]resistant", 3.5), (r"insulin|eli lilly|c-?peptide|humulin", 4), (r"gene therapy|ada deficiency|adenosine deaminase", 4.5), (r"elisa|molecular diagnosis|probe", 4), (r"transgenic|rosie|alpha-1 antitrypsin", 4.5), (r"\bgmos?\b|genetically modified|biopiracy|patent|geac|basmati", 4)]),
    "B13.POPULATIONS": ("Organisms and environment, adaptations, population attributes, growth models, interactions", [
        (r"\bpopulations?\b", 2.5), (r"birth rate|death rate|sex ratio|attributes", 3), (r"solar radiation|temperature|habitat|abiotic", 1.5),
        (r"population (density|growth|attributes)|natality|mortality|age pyramid|carrying capacity|logistic growth|exponential growth|verhulst", 4.5), (r"mutualism|commensalism|parasitism|predation|competition|amensalism|brood parasitism|gause|competitive exclusion|resource partitioning", 4.5), (r"adaptation|eurytherm|stenotherm|euryhaline|stenohaline|regulat(e|or)|conform(er|ers)|allen'?s rule", 4), (r"mycorrhiza|lichen|orchid|\bwasps?\b|\bfigs?\b", 2.5), (r"age (distribution|pyramid)|(expanding|stable|declining) (population|age)|sweden|rwanda", 4.5),
        (r"barnacle|balanus|chthamalus|parasites?|hosts?\b|interspecific|intraspecific", 3.5)]),
    "B14.ECOSYSTEM": ("Ecosystem structure, productivity, decomposition, energy flow, ecological pyramids, succession, nutrient cycling", [
        (r"ecosystem", 3.5), (r"productivity|gpp|npp|primary production", 4.5), (r"decomposition|detritus|humification|mineralisation|catabolism|fragmentation|leaching", 4), (r"food chain|food web|trophic level|grazing food chain|detritus food chain", 4), (r"ecological pyramids?|pyramid of (energy|biomass|numbers)", 4.5), (r"succession|pioneer species|climax community|\bseres?\b|xerarch|hydrarch", 4.5), (r"phosphorus cycle|carbon cycle|nutrient cycling", 4), (r"10 ?(%|per cent) law|lindeman", 4)]),
    "B15.BIODIVERSITY": ("Biodiversity levels and patterns, species-area relationship, loss (evil quartet), conservation in situ/ex situ", [
        (r"biodiversity", 4), (r"species[- ]area|rivet popper|latitudinal gradient", 4.5), (r"evil quartet|alien species|co-?extinction|habitat (loss|fragmentation)|over-?exploitation", 4.5), (r"in[- ]situ|ex[- ]situ|biosphere reserve|national park|sanctuar|sacred grove|hotspot|cryopreservation|seed bank", 4.5), (r"endemic|extinct|iucn|red list", 3.5), (r"alexander von humboldt|tilman|ehrlich", 4)]),
    "B16.ENVIRONMENTAL_ISSUES": ("Air and water pollution, solid waste, agrochemicals, radioactive waste, greenhouse effect, ozone, deforestation", [
        (r"pollution|pollutant", 3.5), (r"electrostatic precipitator|scrubber|catalytic converter|cng", 4.5), (r"eutrophication|algal bloom|biomagnification|ddt", 4), (r"greenhouse|global warming", 4), (r"ozone|cfc|montreal protocol", 4), (r"deforestation|jhum|chipko|amrita devi|joint forest management", 4.5), (r"e-?waste|solid waste|ahmed khan|polyblend|radioactive waste|ecosan|integrated organic farming", 4.5), (r"noise pollution|decibel", 3.5)]),
}

UNIT = {"B01": "U6", "B02": "U6", "B03": "U6", "B04": "U6", "B05": "U7", "B06": "U7", "B07": "U7",
        "B08": "U8", "B09": "U8", "B10": "U8", "B11": "U9", "B12": "U9", "B13": "U10", "B14": "U10", "B15": "U10", "B16": "U10"}

RATIONALISED_REMOVED = {"B01.ORGANISM_REPRODUCTION", "B09.FOOD_PRODUCTION", "B16.ENVIRONMENTAL_ISSUES", "B14.ECOSYSTEM_REMOVED"}
# Term-2 (2021-22) theory: Ch 8, 10, 11, 12, 13, 14, 15 (Term-1: reproduction & genetics)
TERM2_2022_CHAPTERS = {"B08", "B10", "B11", "B12", "B13", "B14", "B15", "B16"}


def in_scope(topic_id, year):
    ch = topic_id.split(".")[0]
    if year <= 2020:
        return True
    if year == 2022:
        return ch in TERM2_2022_CHAPTERS
    return topic_id not in RATIONALISED_REMOVED


def scope_version(year):
    return "full-2018" if year <= 2020 else ("term2-2022" if year == 2022 else "rationalised-2023")
