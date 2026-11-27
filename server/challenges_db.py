"""
AgriAI Challenge Arena - Official Challenge Database
Curated agricultural, environmental, smart-village, and sustainability challenges.
Organized across 10 categories with multi-tier difficulty and comprehensive agronomic rubrics.
"""

CHALLENGES = [
    # ---------------------------------------------------------
    # 1. SMART AGRICULTURE
    # ---------------------------------------------------------
    {
        "id": "SMART-AG-01",
        "category": "Smart Agriculture",
        "category_icon": "🌾",
        "title": "Autonomous Drone Pest Defense on a Zero-Budget Smallholding",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "A cooperative of 40 smallholder paddy farmers faces sudden Fall Armyworm infestations. Commercial drone spraying services cost $80/hectare, far beyond their seasonal margin.",
        "core_crisis": "Rapidly spread nocturnal pests destroying rice crop canopies with zero local drone infrastructure or funds for commercial agrochemical aerial fleets.",
        "constraints": [
            "Total capital expenditure must not exceed $150 across the entire collective.",
            "Zero synthetic organophosphate pesticides allowed (organic certified buffer zone).",
            "Must operate without reliable 4G/cellular internet in remote valleys."
        ],
        "key_questions": [
            "How do you detect and localize pest hot-spots without expensive multispectral drones?",
            "What low-cost deterrent or biological control can be deployed swiftly?",
            "How can local farmers synchronize their response without cell coverage?"
        ],
        "keywords": ["pheromone", "light trap", "neem oil", "loRa", "edge ai", "biological", "parasitoid wasp", "trichogramma", "community scouting"],
        "ai_archetype": """**AgriAI Pro Strategy: Edge-Scouting & Autonomous Pheromone Traps**
1. **Low-Cost Distributed Optical Traps:** Deploy 15 solar-powered LED-UV pheromone bucket traps constructed from recycled plastic containers with sticky vegetable oil funnels ($3.50/unit).
2. **Biological Drone-Free Parasitoid Inoculation:** Release *Trichogramma chilonis* egg parasitoids (100,000 cards cost ~$12) along windward paddy margins at dusk.
3. **Offline Mesh Scouting Relay:** Equip three cooperative youth scouts with lightweight offline optical cameras running quantized Edge-YOLO detection on second-hand Android phones via ESP32 LoRa beacons ($25 total) to map cluster heatmaps on open-source paper grid maps.
4. **Targeted Botanical Aerosol:** Apply neem kernel seed extract (NSKE 5%) with cold-pressed soap adjuvant using existing manual knapsack sprayers solely on georeferenced hot-spots, cutting pesticide volume by 88%."""
    },
    {
        "id": "SMART-AG-02",
        "category": "Smart Agriculture",
        "category_icon": "🌾",
        "title": "Hyper-Localized Frost Prediction & Micro-Climate Shielding",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 90,
        "scenario": "A high-altitude apple and stone-fruit orchard experiences catastrophic spring radiation frost events when clear night skies cause temperatures to drop to -4°C in valley depressions.",
        "core_crisis": "Traditional diesel smudge pots cause severe particulate pollution and cost $400/night. Wind machines fail during calm inversion layers.",
        "constraints": [
            "Zero fossil-fuel combustion or smoke generation permitted near residential fringe.",
            "Water reserves for overhead aspersion are limited to 40,000 liters total.",
            "Alert-to-activation window is under 30 minutes before blossom damage occurs."
        ],
        "key_questions": [
            "How can you accurately predict inversion frost 2 hours ahead using micro-climate sensors?",
            "How to maximize latent heat of fusion with minimal water consumption?",
            "What passive or biological thermal retention methods can support the trees?"
        ],
        "keywords": ["inversion layer", "latent heat", "pulsed micro-sprinklers", "dew point", "wet bulb", "kaolin clay", "thermal barrier", "battery", "lorawan"],
        "ai_archetype": """**AgriAI Pro Strategy: Pulsed Latent-Heat Micro-Aspersion & Predictive Thermal Barriers**
1. **Dew-Point & Wet-Bulb Edge Predictor:** Install sub-$10 DHT22 and infrared leaf-temperature sensors communicating via LoRaWAN; trigger automatic alerts when wet-bulb temperature reaches +0.8°C with falling barometer.
2. **Targeted Pulsed Under-Canopy Micro-Sprinklers:** Instead of continuous flood spraying, run automated 45-second pulses every 3 minutes directly over branch junctures, continuously freezing a protective ice layer that releases 334 Joules/gram of latent heat of fusion while cutting water use by 70%.
3. **Biological & Physical Reflective Pre-Coat:** Spray prophylactic food-grade potassium silicate with hydrophobic agricultural biodegradable wax 24 hours prior to frost forecast, reducing ice-nucleating bacteria (*Pseudomonas syringae*) colonization by 94%."""
    },
    {
        "id": "SMART-AG-03",
        "category": "Smart Agriculture",
        "category_icon": "🌾",
        "title": "Subsurface Acoustic Root Weevil Detection & Bio-Acoustic Trapping",
        "difficulty": "Grandmaster Eco-Strategist",
        "time_limit": 120,
        "scenario": "A 100-hectare commercial date palm and citrus grove is suffering hidden root destruction by subterranean Red Palm Weevil and white grubs with zero above-ground symptoms until trunk collapse.",
        "core_crisis": "Chemical soil drenching poisons local groundwater aquifers and costs over $15,000 annually while failing to reach deep taproot larvae.",
        "constraints": [
            "Aquifer contamination must strictly remain at 0.00 ppm for potable compliance.",
            "Must detect infestations at instar-1 or instar-2 larval stage (before structural hollows).",
            "Solution must be deployable by two field technicians across the entire grove."
        ],
        "key_questions": [
            "How do you non-invasively probe underground root vibration and acoustic signatures?",
            "What biological or physical intervention neutralizes grubs without systemic toxins?",
            "How do you create an autonomous monitoring grid without digging up tree roots?"
        ],
        "keywords": ["piezoelectric", "acoustic sensor", "entomopathogenic nematodes", "heterorhabditis", "subsurface audio", "fft spectrum", "kairomones", "bio-acoustics"],
        "ai_archetype": """**AgriAI Pro Strategy: Piezo-Acoustic Wavelet Probing & Entomopathogenic Micro-Inoculation**
1. **Piezoelectric Ground-Spike Acoustic Probes:** Insert 30cm steel acoustic waveguide spikes equipped with sub-$4 ceramic piezo-transducers at tree root zones; process gnawing frequency spectra (1.2 kHz - 3.5 kHz) using low-power microcontroller FFT filters to spot instar-1 chewing signatures.
2. **Entomopathogenic Nematode Bio-Injection:** Deliver *Heterorhabditis bacteriophora* parasitic nematodes directly through existing drip emitters into acoustic-flagged root circles; the nematodes seek and consume beetle larvae within 48 hours without any synthetic chemical runoff.
3. **Subterranean Kairomone Sonic Lure:** Install solar-powered subsurface sound emitters mimicking female acoustic calls paired with ethyl acetate aggregation pheromones to draw emerging adults into mechanical collection wells."""
    },

    # ---------------------------------------------------------
    # 2. SOIL HEALTH
    # ---------------------------------------------------------
    {
        "id": "SOIL-01",
        "category": "Soil Health",
        "category_icon": "🌱",
        "title": "Rapid Regeneration of Highly Alkaline Sodic Soils",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "An inland semi-arid agrarian tract has reached an Exchangeable Sodium Percentage (ESP) of 28% and pH of 9.4, resulting in severe soil crusting, impermeable hardpans, and seedling death.",
        "core_crisis": "Traditional reclamation requires 15 metric tons of commercial gypsum per hectare plus massive fresh water flushing, neither of which the local community can afford.",
        "constraints": [
            "Budget capped at $60 per hectare.",
            "Water allocation restricted to seasonal rainfall only (monsoon/winter).",
            "Must achieve cultivable soil conditions for salt-tolerant pulses within 1 season."
        ],
        "key_questions": [
            "How can you displace sodium cations on clay platelets without expensive mined gypsum?",
            "How do you physically break the impermeable crust without diesel heavy subsoilers?",
            "Which biological pioneers can survive high pH and pump organic carbon into deep layers?"
        ],
        "keywords": ["gypsum alternative", "pyrite", "phosphogypsum", "sesbania", "biochar", "mycorrhizae", "organic acids", "deep-root taproot", "cation exchange"],
        "ai_archetype": """**AgriAI Pro Strategy: Organic Acid In-Situ Displacement & Halophytic Deep-Tillage**
1. **Bio-Acidifying Compost Slurry:** Ferment locally available agricultural waste (molasses wash, citrus peel residue, and dairy sour whey) into organic lactic and citric acid liquor; application protonates sodium carbonate and solubilizes native calcium carbonate already locked in the alkaline soil.
2. **Pioneering Biological Deep Subsoiler:** Broadcast *Sesbania aculeata* (Dhaincha) pre-inoculated with *Rhizobium* and mycorrhizal fungi immediately before first rain. Its deep, aggressive taproots fracture the calcified hardpan down to 1.2 meters, secreting malic and oxalic acids.
3. **Green Manure Incorporation & Native Sulfur Mulching:** Incorporate Sesbania biomass at day 45 (50% flowering), sequestering displaced sodium in organic humus complexes and dropping rhizosphere pH from 9.4 to 7.8 in a single seasonal cycle."""
    },
    {
        "id": "SOIL-02",
        "category": "Soil Health",
        "category_icon": "🌱",
        "title": "Zero-Till Living Mycorrhizal Highway for Heavy Clay Farmland",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 90,
        "scenario": "Intensive tractor rototilling has obliterated the fungal hyphal networks in a 200-hectare Vertisol (black cotton clay) watershed, creating severe compaction and anaerobic waterlogging.",
        "core_crisis": "Farmers cannot stop continuous cropping to rest fields for multiple fallow years, and synthetic fertilizers are locked in clay lattices unavailable to crops.",
        "constraints": [
            "Zero commercial synthetic NPK additions allowed during trial.",
            "Must maintain full continuous yield baseline of grain sorghum or soybean.",
            "Heavy machinery cannot be driven on saturated soils without exacerbating compaction."
        ],
        "key_questions": [
            "How do you rebuild Glomalin and fungal networks under continuous cash crop production?",
            "What living mulch or companion planting scheme maintains nutrient uptake without root competition?",
            "How can soil compaction be mechanically or biologically relieved without tilling?"
        ],
        "keywords": ["glomalin", "arbuscular mycorrhizal fungi", "crimper roller", "living mulch", "sub-canopy clover", "biological aeration", "vertisol"],
        "ai_archetype": """**AgriAI Pro Strategy: Multi-Species Living Understory & Glomalin Acceleration**
1. **Permanent Companion Understory Relay:** Inter-seed subterranean white clover and Daikon forage radish beneath cash grain rows; the forage radish decomposes to leave 5cm natural vertical aeration bio-channels without soil disturbance.
2. **On-Farm Arbuscular Mycorrhizal Inoculum Nursery:** Cultivate native AMF (*Glomus intraradices*) on bahiagrass host plants in vermiculite beds; coat all cash crop seeds with liquid fungal spore slurry prior to direct-drilling.
3. **No-Till Roller-Crimper Biomass Blanket:** Terminate the cover crop with an un-powered chevron roller-crimper ahead of planting, forming a 10cm unbroken organic thatch that insulates fungal hyphae from UV radiation and increases glomalin synthesis by 310% in 180 days."""
    },

    # ---------------------------------------------------------
    # 3. WATER MANAGEMENT
    # ---------------------------------------------------------
    {
        "id": "WATER-01",
        "category": "Water Management",
        "category_icon": "💧",
        "title": "Autonomous Gravity-Fed Micro-Drip Irrigation with Zero Electronics",
        "difficulty": "Beginner Friendly",
        "time_limit": 60,
        "scenario": "A hillside vegetable terraced community has plenty of spring water at a 30m higher elevation, but standard drip kits clog instantly from silt or blow out emitter gaskets from uncontrolled hydraulic pressure.",
        "core_crisis": "Farmers have no electrical power grid, no batteries, and commercial pressure-regulating solenoid valves fail in muddy conditions.",
        "constraints": [
            "Must operate 100% on gravity hydraulic head pressure (no pumps, no solar panels).",
            "Must use locally repairable plumbing fittings and bamboo or clay materials.",
            "Water efficiency must reach at least 85% compared to furrow flood irrigation."
        ],
        "key_questions": [
            "How do you automatically regulate fluctuating gravity head pressure without electronic valves?",
            "How do you filter mountain stream silt continuously without motorized backwash?",
            "How do you deliver precise micro-irrigation without micro-orifice plastic dripper clogging?"
        ],
        "keywords": ["siphon", "sand filter", "vortex sediment trap", "break-pressure tank", "ollas", "porous terracotta", "gravity head", "venturi"],
        "ai_archetype": """**AgriAI Pro Strategy: Stepped Break-Pressure Chambers & Self-Scouring Terracotta Ollas**
1. **Hydraulic Vortex Desilting Chamber:** Route mountain spring runoff through a conical stone-settling vortex trap that uses tangential centrifugal entry to spin heavy silt into an automatic lower flush port with zero moving parts.
2. **Tiered Float-Valve Break-Pressure Tanks:** Construct 200-liter masonry surge drums at 10-meter elevation steps equipped with mechanical toilet-style brass ball float valves, stabilizing output manifold pressure at a steady 0.8 bar.
3. **Porous Buried Terracotta Emitters (Ollas Network):** Connect flexible sub-lines to unglazed micro-porous baked clay bulbs buried 15cm under crop root zones; soil matric suction automatically draws moisture outward through clay walls only when dry, preventing silt clogs and achieving 92% irrigation efficiency."""
    },
    {
        "id": "WATER-02",
        "category": "Water Management",
        "category_icon": "💧",
        "title": "Solar Dew & Atmospheric Fog Harvester for Desert Perma-Gardens",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 90,
        "scenario": "A hyper-arid coastal desert farming hamlet receives under 40mm of annual rainfall. Groundwater is hyper-saline (8,500 ppm TDS), but nightly coastal relative humidity reaches 85%.",
        "core_crisis": "Desalination plants require mega-watts of grid energy and discharge toxic brine. Traditional mesh fog nets produce insufficient yield during windless nights.",
        "constraints": [
            "Must harvest at least 5 liters of potable/irrigation water per square meter per day.",
            "Power supply strictly limited to passive diurnal radiative cooling and 50W solar power.",
            "Zero toxic brine discharge into local ecosystem."
        ],
        "key_questions": [
            "How do you leverage sky-radiative cooling surfaces to induce condensation before ambient dew point?",
            "How do you combine desiccant absorption/desorption cycles with solar daytime heat?",
            "How can harvested water be mineralized naturally for optimal crop root absorption?"
        ],
        "keywords": ["radiative cooling", "hydrogel desiccant", "calcium chloride", "metal-organic framework", "raschel mesh", "selective emitter", "dew point"],
        "ai_archetype": """**AgriAI Pro Strategy: Diurnal Radiative Condensation & Thermo-Desiccant Solar Cycling**
1. **Sub-Ambient Radiative Cooling Film:** Erect tilted collectors surfaced with polydimethylsiloxane (PDMS) coated micro-aluminum sheets emitting thermal radiation in the 8-13 μm atmospheric transparency window, chilling collector plates 6°C below ambient air to initiate condensation at 1:00 AM.
2. **Dual-Phase Hydrogel Solar Desiccant Chamber:** During the humid pre-dawn hours, air passes through porous calcium-chloride/polyacrylamide hydrogel sponges; when morning solar radiation heats the enclosed acrylic chamber, vapor is driven off and condenses on shaded underground copper heat pipes.
3. **Calcite Mineralization Bed:** Route the pure distillate through local crushed limestone and biochar gravel beds, imparting 120 ppm vital calcium and magnesium ions before gravity-feeding wicking beds."""
    },

    # ---------------------------------------------------------
    # 4. RENEWABLE ENERGY
    # ---------------------------------------------------------
    {
        "id": "ENERGY-01",
        "category": "Renewable Energy",
        "category_icon": "⚡",
        "title": "Agri-Voltaic Micro-Grid with Solar Thermal Biomass Hybrid Drying",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "A 10-acre organic spice and cardamom estate loses 35% of harvest to post-harvest mold during overcast monsoon weeks due to unreliable grid blackouts and inability to run dehydrators.",
        "core_crisis": "Relying on wood burning blackens delicate cardamom pods and causes deforestation, while lithium battery storage for electric heaters costs over $25,000.",
        "constraints": [
            "Total electrical energy storage must avoid expensive Li-ion battery banks.",
            "Temperature of spice dehydrator must stay precisely within 48°C - 52°C to preserve essential oils.",
            "Agricultural crop yield under the solar canopy cannot drop by more than 5%."
        ],
        "key_questions": [
            "How can bifacial solar panels be positioned to allow sufficient photosynthetically active radiation (PAR)?",
            "How can you store thermal heat overnight without high-cost batteries?",
            "What renewable biomass auxiliary mechanism can bridge multi-day monsoon gloom?"
        ],
        "keywords": ["agrivoltaics", "bifacial", "rock-bed thermal storage", "phase change material", "thermosiphon", "gasifier", "essential oils", "par spectrum"],
        "ai_archetype": """**AgriAI Pro Strategy: High-Clearance Elevated Agri-Voltaics & Basalt Rock Heat Reservoir**
1. **Stilt-Mounted Bifacial Agri-Voltaic Array:** Mount 400W bifacial panels 3.2m above ground spaced at 5m row pitch; shade-tolerant cardamom and vanilla flourish under diffused 60% PAR light, reducing sunburn and moisture transpiration stress.
2. **Insulated Basalt Rock-Bed Thermal Battery:** Direct daytime excess solar hot air from thermal collector panels into a subterranean trench filled with 12 tons of fractured volcanic basalt gravel insulated with rice husk ash, storing 180 kWh of thermal energy with zero chemical batteries.
3. **Clean-Gas Pyrolysis Draft Assist:** During extended continuous overcast days, ignite a dry coconut shell micro-gasifier burning in a secondary flameless cyclonic combustion chamber, feeding clean hot air (50°C) through an air-to-air heat exchanger with zero smoke or tar contamination."""
    },
    {
        "id": "ENERGY-02",
        "category": "Renewable Energy",
        "category_icon": "⚡",
        "title": "Decentralized Agricultural Cold-Storage Powered by Farm Bio-CNG",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 120,
        "scenario": "A dairy cooperative of 150 marginal cattle owners loses 800 liters of evening milk every week because milk chilling centers are 22 kilometers away over unpaved roads.",
        "core_crisis": "Diesel generators burn $18/day in fuel and frequently break down. Raw bovine manure accumulates in open slurry pits releasing methane into the atmosphere.",
        "constraints": [
            "Must maintain 2,000 liters of raw milk at 4°C within 2 hours of milking.",
            "Must convert dairy cattle waste directly on-site into cold storage power.",
            "Operating system must be manageable by local cooperative members without engineering degrees."
        ],
        "key_questions": [
            "How do you scrub hydrogen sulfide (H2S) and moisture from raw biogas with simple local materials?",
            "What thermal absorption refrigeration cycle can directly use thermal biogas heat?",
            "How do you distribute the remaining digestate effectively as high-value bio-fertilizer?"
        ],
        "keywords": ["biogas", "methane", "anaerobic digester", "scrubber", "iron sponge", "ammonia absorption chiller", "thermal storage", "milk chilling"],
        "ai_archetype": """**AgriAI Pro Strategy: Anaerobic High-Rate Digester & Ammonia-Water Absorption Chiller**
1. **Continuous Plug-Flow Anaerobic Digester:** Feed 1,200 kg of daily cattle dung and wash water into an insulated geomembrane balloon digester producing 45 m³ of raw biogas (62% CH4) daily.
2. **Low-Cost Rusty Iron Oxide & Wood Shavings Scrubber:** Strip corrosive H2S gas via two alternating dry-column canisters filled with rusted steel wool and wood shavings; condense moisture through an underground buried poly pipe cooling coil.
3. **Direct-Fired Ammonia Absorption Chiller:** Burn cleaned biogas in an absorption refrigeration cycle (NH3-H2O) to chill an insulated eutectic brine tank down to -3°C; milk cans are plunged into the chilled plate heat exchanger, bringing milk from 37°C to 4°C in 48 minutes with zero electricity.
4. **Enriched Bio-Slurry Separation:** Centrifugally separate odorless liquid effluent for immediate fertigation and dry fiber cakes for bedding, eliminating chemical fertilizer costs for all 150 member farms."""
    },

    # ---------------------------------------------------------
    # 5. HYDROPONICS
    # ---------------------------------------------------------
    {
        "id": "HYDRO-01",
        "category": "Hydroponics",
        "category_icon": "🧪",
        "title": "Low-Tech Kratky Hydroponic Tower with Waste-Stream Nutrient Brew",
        "difficulty": "Beginner Friendly",
        "time_limit": 60,
        "scenario": "An urban peri-urban school wants to set up a zero-electricity vertical hydroponic greens farm to provide 50 kg of fresh lettuce and kale weekly for student lunches.",
        "core_crisis": "Commercial hydroponic chemical mineral salts (Part A/B) are too expensive ($120/month) and frequent power cuts kill roots in active water-pump systems.",
        "constraints": [
            "Must operate 100% passive without circulating electric submersible pumps.",
            "Nutrient solution must be derived entirely from organic compost and kitchen scraps.",
            "System must fit within a 30 square meter concrete rooftop."
        ],
        "key_questions": [
            "How do roots access oxygen in a non-circulating passive water solution?",
            "How do you balance EC (electrical conductivity) and pH using fermented organic extracts?",
            "What vertical geometry maximizes sunlight capture on a flat rooftop?"
        ],
        "keywords": ["kratky method", "air gap", "vermicompost tea", "wood ash", "eggshell vinegar", "ph buffer", "vertical a-frame", "organic nutrient"],
        "ai_archetype": """**AgriAI Pro Strategy: Optimized Kratky Air-Gap Towers with Bio-Chelated Nutrient Brew**
1. **Passive Kratky Differential Root Zone:** Use stacked food-grade 20-liter buckets arranged on an angled southern-facing A-frame; fill solution to 50% depth only, allowing the upper 50% of roots to morph into specialized air-breathing roots while lower tips drink liquid without pumps.
2. **Fermented Waste Nutrient Formulation:**
   - **Nitrogen & Trace Minerals:** Aerated vermicompost tea steeped with fish amino acids.
   - **Potassium & Phosphorus:** Diluted banana peel ferment and wood ash extract.
   - **Calcium & Magnesium:** Crushed eggshells dissolved in brown rice vinegar (calcium acetate chelate).
3. **Biological pH Buffering:** Add beneficial *Bacillus subtilis* and humic acid to prevent anaerobic root rot and stabilize solution pH between 6.0 and 6.6 without synthetic phosphoric acid."""
    },
    {
        "id": "HYDRO-02",
        "category": "Hydroponics",
        "category_icon": "🧪",
        "title": "Automated Deep-Water Culture Root Hypoxia Emergency Recovery",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 90,
        "scenario": "A 10,000-plant commercial Deep Water Culture (DWC) facility experiences a sudden compressor blower failure during a 38°C heatwave. Water dissolved oxygen (DO) crashes from 8.2 mg/L to 2.1 mg/L.",
        "core_crisis": "Roots are beginning to exhibit brown pythium rot and leaf wilting. Total crop mortality will occur within 3 hours unless dissolved oxygen is immediately restored.",
        "constraints": [
            "Spare mechanical air pumps are 6 hours away in shipping.",
            "Water temperature cannot be instantly flushed (100,000-liter reservoir volume).",
            "Any intervention must not scorch tender root tissue or trigger chemical toxicity."
        ],
        "key_questions": [
            "What chemical or electrochemical reaction can safely inject dissolved oxygen into water?",
            "How can biological pathogens (*Pythium*) be halted immediately in warm hypoxic water?",
            "What emergency shading or transpiration reduction technique buys time for root recovery?"
        ],
        "keywords": ["dissolved oxygen", "hydrogen peroxide", "catalase", "micro-nanobubbles", "hypoxia", "pythium", "potassium silicate", "anti-transpirant"],
        "ai_archetype": """**AgriAI Pro Strategy: Catalytic Oxygen Injection & Root-Immunity Stabilization**
1. **Calculated Micro-Dose Food-Grade H2O2 Inoculation:** Meter 34% food-grade hydrogen peroxide into reservoir distribution headers at a strictly calculated 2.5 mL per 100 liters; H2O2 catalytic decomposition instantly releases atomic oxygen (O1) and stable molecular O2, surging dissolved oxygen from 2.1 to 6.8 mg/L within 20 minutes while lysing fungal *Pythium* zoospores.
2. **Venturi Induction Nozzle Circulation:** Reconfigure existing water circulation drainage pumps through wide-aperture Venturi aspiration pipes positioned 5cm above surface to draft external atmospheric air via fluid vortex suction.
3. **Emergency Foliar Transpiration Dampener:** Mist foliar canopy with a 0.5% potassium silicate and fulvic acid spray; this promotes immediate guard cell turgor closure, dropping plant transpiration water demand by 45% while roots recover oxygen intake."""
    },

    # ---------------------------------------------------------
    # 6. AGRICULTURAL WASTE MANAGEMENT
    # ---------------------------------------------------------
    {
        "id": "WASTE-01",
        "category": "Agricultural Waste Management",
        "category_icon": "♻️",
        "title": "Zero-Smoke Paddy Stubble Upcycling into High-Value Myco-Materials",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "Northern agricultural plains face intense seasonal smog because rice farmers burn 20 million tons of paddy straw stubble in open fields within a narrow 15-day window before wheat sowing.",
        "core_crisis": "Conventional in-situ mulchers consume excessive diesel and jam in tough high-silica rice straw, while off-site trucking of loose straw is economically unviable.",
        "constraints": [
            "Farmers must clear fields completely within 10 days.",
            "Solution must provide positive cash return rather than an added cost burden.",
            "Zero open combustion or toxic particulate emissions allowed."
        ],
        "key_questions": [
            "How can tough, high-silica paddy straw be rapidly broken down without high-energy grinders?",
            "What mushroom or biological organism can colonize rice straw substrate rapidly?",
            "How can the post-harvest byproduct be transformed into industrial packaging or building blocks?"
        ],
        "keywords": ["stubble burning", "mycelium packaging", "pleurotus ostreatus", "oyster mushroom", "lignin", "bio-composite", "silica", "rapid decomposition"],
        "ai_archetype": """**AgriAI Pro Strategy: Distributed Field Myco-Packaging & Accelerated In-Situ Bio-Digestion**
1. **Mobile Hydraulic Baler & Calcium Hydroxide Cold Pasteurized Substrate:** Collect straw via co-op balers; soak chopped straw in 1% agricultural lime (Ca(OH)2) cold water tanks for 6 hours, hydrolyzing protective silica-lignin bonds without boiling fuel.
2. **High-Yield Oyster Mushroom (*Pleurotus ostreatus*) Inoculation:** Inoculate treated straw with fast-growing grey oyster mushroom grain spawn; farmers harvest 18 kg of edible protein mushrooms per 100 kg of straw within 16 days, generating $35 profit per quintal.
3. **Molded Mycelium Architectural Packaging:** Shred spent mushroom substrate into modular molds; fungal mycelium re-binds fibers over 5 days into biodegradable thermal insulation panels and protective shipping packaging that replaces toxic Styrofoam at 3x market value."""
    },
    {
        "id": "WASTE-02",
        "category": "Agricultural Waste Management",
        "category_icon": "♻️",
        "title": "Black Soldier Fly Larvae (BSFL) Bioreactor for Sugar Mill Press-Mud",
        "difficulty": "Grandmaster Eco-Strategist",
        "time_limit": 120,
        "scenario": "A sugarcane cooperative generates 120 metric tons of sulfurous press-mud and bagasse sludge daily, creating putrid leachate that pollutes surrounding waterways and attracts disease vectors.",
        "core_crisis": "Standard composting takes 90 days and requires massive land acreage, while flies and anaerobic foul odors provoke severe regulatory fines.",
        "constraints": [
            "Must process 10 tons of organic waste daily on less than 500 m² footprint.",
            "Must generate valuable animal feed protein and high-grade organic frass.",
            "Odors and greenhouse gas emissions (CH4/NH3) must be reduced by 90%."
        ],
        "key_questions": [
            "How do you condition hot, acidic sugarcane press-mud for insect larvae consumption?",
            "How do you automate continuous self-harvesting of prepupae larvae without manual sifting?",
            "What is the nutrient profile and economic value of the resulting insect protein and frass?"
        ],
        "keywords": ["black soldier fly", "hermetia illucens", "bsfl", "press mud", "frass", "chitin", "crude protein", "continuous bioreactor"],
        "ai_archetype": """**AgriAI Pro Strategy: High-Density Bioreactor with Self-Harvesting BSFL Crawl Ramps**
1. **Substrate Pre-Conditioning:** Blend high-moisture press mud with pulverized dry bagasse fiber (70:30 ratio) and inoculate with *Lactobacillus* silage culture; this neutralizes volatile sulfur amines, balances C:N ratio to 22:1, and stabilizes pH from 5.1 to 6.4 in 24 hours.
2. **Automated Vertical Larval Bioreactor Trays:** Distribute 5-day-old *Hermetia illucens* larvae onto automated vertical racking bins; larvae consume 100% of organic matter within 10 days, reducing total waste volume by 68%.
3. **Self-Harvesting Photophobic Crawl Ramps:** Exploiting natural prepupal behavior, mature larvae migrate up 35-degree smooth ramps away from feeding light, falling cleanly into collection bins (yield: 2.2 tons of 42% crude protein feed daily).
4. **Bio-Active Insect Frass:** Collect insect frass enriched with natural antimicrobial chitin, packaging it as a premium soil conditioner that suppresses plant-parasitic root nematodes."""
    },

    # ---------------------------------------------------------
    # 7. SMART VILLAGE MANAGEMENT
    # ---------------------------------------------------------
    {
        "id": "VILLAGE-01",
        "category": "Smart Village Management",
        "category_icon": "🏡",
        "title": "Autonomous Drone-Free Village Disaster Early Warning Mesh",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "A remote mountain village of 850 residents frequently experiences flash floods and mudslides during cloudburst events. Cellular towers are severed during storms, isolating the council.",
        "core_crisis": "Commercial seismic/hydrological telemetry systems cost $45,000, requiring satellite uplinks that fail in heavy torrential downpours.",
        "constraints": [
            "Must cost under $300 for the entire village deployment.",
            "Must operate autonomously on solar/super-capacitor power for 7 days in darkness.",
            "Must broadcast immediate localized audio siren warnings to all households within 15 seconds."
        ],
        "key_questions": [
            "What physical upstream sensor triggers detect sudden debris dam bursts reliably?",
            "How do you propagate signals down a winding valley without cellular towers?",
            "How do you prevent false alarms triggered by wandering livestock or heavy wind?"
        ],
        "keywords": ["lora mesh", "ultrasonic water level", "tilt sensor", "esp32", "supercapacitor", "siren node", "disaster warning", "offline mesh"],
        "ai_archetype": """**AgriAI Pro Strategy: Upstream Multi-Sensor LoRa Mesh & Autonomous Acoustic Alert Nodes**
1. **Upstream Dual-Validation River Gages:** Deploy 3 battery-free sensor capsules 4km upstream containing ultrasonic water-distance sensors ($8) and dual MEMS accelerometer tilt sensors fastened to bedrock; logic requires BOTH rapid water level rise (>15 cm/min) and ground vibration to trip emergency thresholds, eliminating false alarms.
2. **Self-Healing LoRa Mesh Repeater Nodes:** Link nodes via 868MHz / 433MHz LoRa radios running low-overhead hop-by-hop mesh packet routing across solar super-capacitor poles installed along the ridgeline, transmitting through heavy rain attenuation without internet.
3. **Automated Village Horn & Household Beacon Actuation:** When triggered, the signal activates high-decibel piezo sirens atop the community school and temple, while flashing ultra-bright strobe lights on 12 distributed street-corners, granting residents 22 vital minutes to evacuate to high ground."""
    },
    {
        "id": "VILLAGE-02",
        "category": "Smart Village Management",
        "category_icon": "🏡",
        "title": "Decentralized Village Greywater Phytoremediation Wetland & Biogas Loop",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 120,
        "scenario": "Domestic wastewater and open drain runoffs in a village of 300 homes pool into stagnant roadside ditches, breeding mosquitoes, spreading dengue, and contaminating open shallow drinking wells.",
        "core_crisis": "Constructing an underground centralized sewer pipe network and concrete treatment plant costs $1.2 million, which the local panchayat does not possess.",
        "constraints": [
            "Zero chemical chlorine or mechanical aerator electricity bills.",
            "Total land area utilized must not encroach on valuable private agricultural plots.",
            "Effluent water must meet safe irrigation standards (BOD < 10 mg/L, zero pathogens)."
        ],
        "key_questions": [
            "How can you convert open roadside stormwater trenches into self-cleansing biological drains?",
            "Which native plants and subsurface gravel beds extract nitrates and surfactants rapidly?",
            "How can the collected wetland biomass be converted into village economic assets?"
        ],
        "keywords": ["constructed wetland", "phytoremediation", "canna indica", "typha latifolia", "subsurface flow", "bod reduction", "anaerobic baffled reactor", "greywater"],
        "ai_archetype": """**AgriAI Pro Strategy: Community Anaerobic Baffled Vaults & Vegetated Subsurface Wetlands**
1. **Decentralized Neighborhood Settling Vaults:** Route household greywater into four underground brick-lined Anaerobic Baffled Reactors (ABR) with anaerobic filter media; settles 75% of suspended solids and digests soaps before reaching open daylight.
2. **Subsurface Horizontal Constructed Wetlands:** Gravity-feed settled effluent into a 250 m² gravel trench planted with *Typha latifolia* (Cattail) and *Canna indica*; wastewater flows 30cm *below* the pea-gravel surface, entirely eliminating mosquito breeding and odors while plant roots absorb nitrogen, phosphorus, and surfactants.
3. **Ecological Polishing Pond with Duckweed (*Lemna minor*):** Final stage discharges into an aquaculture pond; duckweed doubles biomass every 48 hours, absorbing remaining heavy metals.
4. **Biomass Valorization:** Village youth harvest duckweed as 38% crude protein feed for village poultry, and treated effluent irrigates a community woodlot of neem and bamboo."""
    },

    # ---------------------------------------------------------
    # 8. SUSTAINABILITY
    # ---------------------------------------------------------
    {
        "id": "SUSTAIN-01",
        "category": "Sustainability",
        "category_icon": "🔄",
        "title": "Circular Nutrient Loop: Smallholder Bio-Refinery & Fish-Poultry Symbiosis",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "A 2-acre diversified smallholder struggles with compounding feed costs: commercial layer poultry feed and tilapia fish pellets consume 72% of total operational revenue.",
        "core_crisis": "Purchasing commercial grain feed leaves zero profit margin, yet animal waste from chicken coops produces excessive ammonia and flies.",
        "constraints": [
            "Must achieve 80% feed self-sufficiency within 60 days.",
            "Must maintain clean water quality in fish pond (ammonia < 0.25 ppm).",
            "Zero synthetic antibiotics or hormones in livestock diet."
        ],
        "key_questions": [
            "How do you design a direct spatial symbiosis between poultry, insects, and fish?",
            "What aquatic macrophyte can be cultivated on pond surface without suffocating fish?",
            "How do you eliminate pathogenic bacteria (*Salmonella/E. coli*) transfer between species?"
        ],
        "keywords": ["integrated multi-trophic", "azolla caroliniana", "spirogyra", "black soldier fly", "ammonia nitrification", "duckweed", "circular agriculture"],
        "ai_archetype": """**AgriAI Pro Strategy: Over-Pond Bio-Insect Canopy & Floating Azolla Nitrogen Loop**
1. **Cantilevered Slatted Poultry Coops over Deep Biological Sump:** House 120 chickens in well-ventilated wire-mesh coops suspended above a concrete vermi-composting collection trough rather than open water, preventing direct manure contamination.
2. **Floating High-Protein *Azolla pinnata* Nursery:** Divide pond surface with floating bamboo booms, dedicating 35% of water area to *Azolla* ferns; Azolla fixes atmospheric nitrogen via *Anabaena* cyanobacteria, producing 1.8 kg of 28% protein green feed daily for direct poultry and tilapia ingestion.
3. **Automated Night Light Bug Traps:** Install low-wattage solar LED lamps with downward fans over the pond center; nocturnal insects are drawn to light, knocked down by fan blades directly into the pond as live, wild protein forage for tilapia.
4. **Nitrifying Gravel Reed Bed Filter:** Pump pond bottom wastewater through a volcanic scoria biofilter to convert toxic ammonia into nitrates before irrigating household vegetable rows."""
    },
    {
        "id": "SUSTAIN-02",
        "category": "Sustainability",
        "category_icon": "🔄",
        "title": "Zero-Emissions Agro-Forestry Micro-Climate Regeneration in Degraded Savanna",
        "difficulty": "Advanced Systems Engineer",
        "time_limit": 120,
        "scenario": "A 50-hectare communal pasture suffers progressive desertification, topsoil loss, and intense solar winds that bake the soil to 55°C, killing grass seedlings.",
        "core_crisis": "Traditional reforestation tree saplings die within their first dry season (85% mortality rate) due to desiccating winds and lack of irrigation.",
        "constraints": [
            "Zero piped irrigation infrastructure exists across the 50-hectare plateau.",
            "Must achieve sapling survival rate above 80% without manual daily watering.",
            "Must provide immediate fodder forage for pastoralist livestock within Year 1."
        ],
        "key_questions": [
            "How do earthworks and terrain geomorphology harvest sparse seasonal runoff?",
            "What pioneer leguminous nurse trees establish deep taproots in fractured bedrock?",
            "How can windbreaks be engineered to reduce crop evapotranspiration across wide plains?"
        ],
        "keywords": ["swales", "keyline design", "nurse tree", "acacia senegal", "vetiver grass", "micro-climate", "evapotranspiration", "water harvesting"],
        "ai_archetype": """**AgriAI Pro Strategy: Keyline Swale Contours & Symbiotic Nurse-Tree Guilds**
1. **Keyline Contour Water-Harvesting Swales:** Plow 1-meter-deep curving swale ditches along natural topographic contours using an oxen-drawn ripper; captures 100% of episodic storm runoff, infiltrating water directly into the deep subsoil aquifer instead of washing away topsoil.
2. **Deep-Planted Deep-Root Pioneer Guilds:** Plant drought-hardy nitrogen-fixing *Faidherbia albida* and *Acacia senegal* inside the uncompacted swale mounds; *Faidherbia* possesses 'reverse phenology' (sheds leaves during monsoon, providing nitrogen mulch, and retains canopy in dry summer, shielding grasses from brutal 55°C heat).
3. **Perennial Deep-Root Vetiver Windbreak Hedgerows:** Plant dense double-rows of sterile *Chrysopogon zizanioides* (Vetiver) windward; dense 2.5m root curtains anchor the hillside, slowing surface wind velocity by 40% and reducing broadfield evapotranspiration by 32%."""
    },

    # ---------------------------------------------------------
    # 9. ENVIRONMENTAL PROTECTION
    # ---------------------------------------------------------
    {
        "id": "ENV-01",
        "category": "Environmental Protection",
        "category_icon": "🛡️",
        "title": "Bio-Remediation of Hexavalent Chromium & Heavy Metal Runoff from Tannery Belt",
        "difficulty": "Grandmaster Eco-Strategist",
        "time_limit": 120,
        "scenario": "Agricultural fields adjacent to an industrial leather tanning cluster have accumulated 85 mg/kg of toxic Hexavalent Chromium [Cr(VI)], rendering groundwater unusable and crops unmarketable.",
        "core_crisis": "Excavation and chemical soil washing would cost over $2 million and destroy all biological fertility. Cr(VI) is highly soluble and carcinogenic.",
        "constraints": [
            "Must stabilize and reduce Cr(VI) to non-toxic, insoluble Cr(III).",
            "Remediation must be carried out in-situ while farmers cultivate non-food commercial crops.",
            "Must prevent toxic leaching into the regional drinking water aquifer."
        ],
        "key_questions": [
            "What biochemical mechanism reduces soluble Cr(VI) to insoluble Cr(III)?",
            "Which hyper-accumulating plants or mycorrhizae sequester heavy metals safely in non-edible tissues?",
            "How do you generate revenue for affected farm families during the 3-year remediation timeline?"
        ],
        "keywords": ["phytoremediation", "chromium reduction", "biochar", "helianthus annuus", "hyperaccumulator", "vetiver", "cr(iii)", "lignocellulosic biomass"],
        "ai_archetype": """**AgriAI Pro Strategy: Reductive Biochar Immobilization & Industrial Sunflower Hyper-Extraction**
1. **Engineered In-Situ Chemical Reduction via Acidified Biochar:** Incorporate 15 tons/hectare of hardwood biochar enriched with ferrous sulfate (FeSO4); the abundant electron donors reduce mobile, carcinogenic Cr(VI) into stable, insoluble Chromium Hydroxide [Cr(OH)3 / Cr(III)] precipitates locked permanently in the soil matrix.
2. **Multi-Harvest Sunflower (*Helianthus annuus*) Phytoremediation:** Plant industrial oilseed sunflowers; their root exudates mobilize residual metals into vegetative stalks rather than seed kernels. Farmers sell harvested sunflower oil exclusively for industrial bio-lubricant manufacture, generating immediate cash flow.
3. **Deep Deep-Root Vetiver Hydro-Barrier:** Plant deep-rooted *Chrysopogon zizanioides* around the entire perimeter boundary; roots penetrate 4 meters, forming an impenetrable subterranean bio-curtain that intercepts and filters any lateral heavy-metal leachate before it reaches neighboring rivers."""
    },
    {
        "id": "ENV-02",
        "category": "Environmental Protection",
        "category_icon": "🛡️",
        "title": "Restoration of Native Pollinator Corridors in Intensive Monoculture Plains",
        "difficulty": "Intermediate Agronomist",
        "time_limit": 90,
        "scenario": "A 5,000-hectare monoculture corn and soybean belt has suffered an 88% collapse in native wild bee and bumblebee populations due to loss of continuous bloom flowering and systemic insecticides.",
        "core_crisis": "Farmers are reluctant to take productive prime cropland out of production, yet crop yields are stagnating due to poor pollination efficiency.",
        "constraints": [
            "Land removed from row-crop production cannot exceed 3.5% of total acreage.",
            "Must provide continuous nectar and pollen bloom from March through October.",
            "Must establish natural predator reservoirs to reduce chemical insecticide use by 50%."
        ],
        "key_questions": [
            "Where can high-density pollinator floral strips be strategically placed without obstructing machinery?",
            "What native perennial seed mix provides continuous overlapping flowering periods?",
            "How do beetle banks and hedgerows shelter predatory hoverflies and ground beetles?"
        ],
        "keywords": ["pollinator strip", "beetle bank", "hoverfly", "flowering phenology", "hedgerow", "solitary bee", "margin farming", "beneficial insect"],
        "ai_archetype": """**AgriAI Pro Strategy: Precision Field-Edge Pollinator Strips & Raised Beetle Banks**
1. **Marginal Infield Buffer Strips:** Convert unprofitable field edges, pivot-irrigation corners, and ditch banks (3.2% total area) into continuous pollinator strips; laser-guided seed drills plant a 12-species native perennial mix (including clover, phacelia, buckwheat, and echinacea) designed with staggered phenology for unbroken bloom across 7 months.
2. **Raised Perennial Grass Beetle Banks:** Construct 0.5m high linear ridges across large fields sown with tussock-forming grasses (*Dactylis glomerata*); these provide overwintering shelter for predatory ground beetles and rove beetles that consume 120 aphids/day per beetle.
3. **Solitary Bee Adobe Nesting Blocks:** Mount mud-and-bamboo solitary bee hotels every 200 meters; wild *Osmia* and *Megachile* bees flourish, delivering 300x the pollination efficiency of commercial honeybees and restoring native biodiversity."""
    },

    # ---------------------------------------------------------
    # 10. ADVANCED MYSTERY CHALLENGES
    # ---------------------------------------------------------
    {
        "id": "MYSTERY-01",
        "category": "Advanced Mystery Challenges",
        "category_icon": "⚡",
        "title": "Subterranean Ghost Salt Intrusion in Historic Coastal Olive Orchards",
        "difficulty": "Grandmaster Eco-Strategist",
        "time_limit": 120,
        "scenario": "Centuries-old heritage olive groves located 3 km inland suddenly show tip-burn, yellowing leaves, and stunted fruit. Deep borewells have turned brackish due to subterranean seawater intrusion.",
        "core_crisis": "If deep irrigation stops, the 400-year-old trees will desiccate in summer; if brackish borewell water continues to be pumped, soil salinity will permanently poison the roots.",
        "constraints": [
            "Cannot replace ancient heritage olive trees with alternative crops.",
            "Desalination equipment cannot be installed due to lack of coastal brine discharge permits.",
            "Groundwater extraction quotas are officially cut by 80% with immediate effect."
        ],
        "key_questions": [
            "How do you halt lateral subterranean seawater intrusion along the coastal wedge?",
            "What deficit-irrigation or root-shielding technology protects olive trees from sodium stress?",
            "How can shallow rainwater lens harvesting recharge the freshwater aquifer above the salt wedge?"
        ],
        "keywords": ["salt wedge", "managed aquifer recharge", "saline intrusion", "arbuscular mycorrhizae", "regulated deficit irrigation", "calcium displacement", "subsurface injection"],
        "ai_archetype": """**AgriAI Pro Strategy: Managed Aquifer Freshwater Injection & Regulated Deficit Shielding**
1. **Managed Aquifer Recharge (MAR) Injection Wells:** Divert seasonal storm runoff through gravel-filtered gravity recharge borewells positioned between the groves and the coast; pumping fresh water down deep creates a pressurized hydraulic freshwater ridge that physically repels and halts the encroaching marine salt wedge.
2. **Regulated Deficit Subsurface Root Shielding:** Transition trees to sub-canopy pulsed micro-drip running exclusively at night; enrich drip water with soluble calcium nitrate (Ca(NO3)2) to outcompete sodium ions at root ion-transport channels, preventing toxic leaf uptake.
3. **Halophytic Inter-Row Desalination Sponges:** Seed salt-accumulating *Mesembryanthemum crystallinum* (ice plant) between olive rows; the plant absorbs up to 1.2 tons of elemental sodium per hectare into harvestable foliage, physically mining salt out of the topsoil."""
    },
    {
        "id": "MYSTERY-02",
        "category": "Advanced Mystery Challenges",
        "category_icon": "⚡",
        "title": "Extraterrestrial Closed-Loop Greenhouse Simulation for Mars Regolith Farming",
        "difficulty": "Grandmaster Eco-Strategist",
        "time_limit": 120,
        "scenario": "An experimental space biology bio-dome must cultivate high-calorie potatoes and beans using simulated Martian basalt regolith containing 0.8% toxic perchlorate salts (ClO4-) and zero organic matter.",
        "core_crisis": "Perchlorates inhibit thyroid/human metabolism and kill earthworm biology. Resupply missions from Earth take 9 months, so all nitrogen, water, and oxygen must be 100% recycled in-situ.",
        "constraints": [
            "Zero earth-imported soil or synthetic nitrogen fertilizer after Day 1.",
            "Perchlorate contamination in edible tubers must be reduced to 0.00 ppm.",
            "Atmospheric leakage and water cycle loss must be under 0.1% per month."
        ],
        "key_questions": [
            "What anaerobic or micro-aerophilic bacteria biologically degrade toxic perchlorates into harmless chloride?",
            "How do you rapidly generate nitrogen-fixing fertile humus from sterile crushed basalt?",
            "What closed-loop human waste conversion protocol produces pathogen-free organic fertilizer?"
        ],
        "keywords": ["perchlorate reduction", "dechloromonas", "martian regolith", "closed ecological life support", "chlorella", "cyanobacteria", "struvite", "spirulina"],
        "ai_archetype": """**AgriAI Pro Strategy: Biological Perchlorate Remediation & Micro-Algal Humus Synthesis**
1. **Bio-Dechlorination Inoculation:** Soak crushed basalt regolith in a closed bioreactor inoculated with *Dechloromonas agitata* and *Azospira suillum* bacteria; these specialized microbes utilize perchlorate (ClO4-) as an electron acceptor, reducing toxic oxidizers completely into harmless chloride salts (Cl-) and oxygen gas (O2).
2. **Cyanobacteria Bio-Soil Aggregation:** Inoculate cleaned regolith with nitrogen-fixing *Nostoc commune* and *Chlorella vulgaris* micro-algae under low-pressure LEDs; photosynthetic biomass excretes exopolysaccharides that bind sharp regolith dust into fertile crumb soil structure while fixing atmospheric nitrogen.
3. **Closed-Loop Human Waste Urine-to-Struvite Recovery:** Precipitate magnesium ammonium phosphate (Struvite: MgNH4PO4·6H2O) crystals from crew urine using recycled magnesium salts, producing an odorless, pure, slow-release N-P fertilizer for potato tubers with 100% closed-loop nutrient retention."""
    },
    {
        "id": "MYSTERY-03",
        "category": "Advanced Mystery Challenges",
        "category_icon": "⚡",
        "title": "Cryogenic Highland Seed Vault Blackout in Glacial Permafrost Thaw",
        "difficulty": "Grandmaster Eco-Strategist",
        "time_limit": 120,
        "scenario": "A catastrophic geothermal event has severed power to a remote Himalayan seed bank housing 45,000 endangered alpine heirloom crop varieties. Internal vault temperature is rising at 1.5°C per hour.",
        "core_crisis": "Critical embryo viability begins degrading at temperatures above -5°C. Rescue helicopters are grounded by blizzards for the next 72 hours.",
        "constraints": [
            "Zero electrical grid power or functioning backup diesel generators available.",
            "Must maintain core seed chambers below -10°C for 72 continuous hours.",
            "Must utilize passive thermodynamic principles and locally available glacial resources."
        ],
        "key_questions": [
            "How can surrounding sub-zero glacial ice and snow be channeled safely without moisture/condensation ruining seed packets?",
            "What endothermic chemical mixing reaction can drop ambient chamber temperatures rapidly?",
            "How do you insulate airtight seed storage envelopes from humidity spikes during thermal bridging?"
        ],
        "keywords": ["latent heat of fusion", "endothermic salt eutectic", "ammonium nitrate", "phase change", "passive air siphon", "hermetic seed seal", "cryogenic preservation"],
        "ai_archetype": """**AgriAI Pro Strategy: Eutectic Cryo-Thermal Salt Sinks & Glacial Air-Siphon Ventilation**
1. **Endothermic Eutectic Brine Freezing Vaults:** Pack perimeter chamber cavities with a mixture of crushed glacial ice and coarse rock salt (NaCl/CaCl2) in a 3:1 ratio; this triggers an intense endothermic melting reaction that artificially drives freezing point down to -21.2°C, soaking up ambient thermal heat without electricity.
2. **Moisture-Vapor Hermetic Barrier Protection:** Immediately transfer all seed envelopes into airtight aluminum-foil laminate pouches packed with desiccated silica gel and dry wood ash; prevents relative humidity from exceeding 15% and stops condensation ice crystallization from rupturing seed embryos.
3. **Passive Cold-Air Siphon Chimney:** Open lower tunnel vent facing the sub-zero exterior glacial katabatic wind while sealing top chimneys, driving dense -18°C mountain air into the chamber floor while allowing warm air to vent outward through one-way flapper baffles."""
    }
]

# Helper lookup by category
CATEGORIES = [
    {"name": "Smart Agriculture", "icon": "🌾", "desc": "Edge-AI, IoT drones, sensors, and precision agronomy"},
    {"name": "Soil Health", "icon": "🌱", "desc": "Regenerative soil biology, mycorrhizal networks, and remediation"},
    {"name": "Water Management", "icon": "💧", "desc": "Precision irrigation, drought resilience, and micro-hydraulics"},
    {"name": "Renewable Energy", "icon": "⚡", "desc": "Agri-voltaics, bio-gas, thermal storage, and off-grid power"},
    {"name": "Hydroponics", "icon": "🧪", "desc": "Vertical farming, Kratky systems, and bio-nutrient loops"},
    {"name": "Agricultural Waste Management", "icon": "♻️", "desc": "Zero-waste upcycling, myco-materials, and bio-char"},
    {"name": "Smart Village Management", "icon": "🏡", "desc": "Decentralized infrastructure, warning mesh, and rural tech"},
    {"name": "Sustainability", "icon": "🔄", "desc": "Circular economy, symbiotic farming, and permaculture"},
    {"name": "Environmental Protection", "icon": "🛡️", "desc": "Heavy-metal remediation, biodiversity corridors, and eco-defense"},
    {"name": "Advanced Mystery Challenges", "icon": "🔮", "desc": "Extreme climate, outer space agronomy, and crisis scenarios"}
]

def get_all_challenges():
    return CHALLENGES

def get_challenge_by_id(cid):
    for c in CHALLENGES:
        if c["id"] == cid:
            return c
    return None

def get_challenges_by_category(cat_name):
    return [c for c in CHALLENGES if c["category"].lower() == cat_name.lower()]
