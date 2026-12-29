#!/usr/bin/env python3
"""PARASITICA: public natural-science discovery and personal collections."""
import argparse, base64, datetime as dt, html, json, os, re, sqlite3, sys, threading, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, random, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get("PARASITICA_DATA", str(Path.home()/".local/share/parasitica-biohazard-culture")))
TOPICS = [
 ("biolume","BIOCULTURE","Bioluminescence","wiki","bioluminescent marine animals"),
 ("deepsea","BIOCULTURE","Deep-sea life","wiki","deep sea animals"),
 ("fungi","MYCELIUM","Unusual mushrooms","wiki","mushroom fungi bioluminescence"),
 ("fossils","ARCHIVE","Ancient fossils","wiki","prehistoric marine fossils"),
 ("astronomy","ARCHIVE","Astronomy encyclopedia","wiki","astronomy nebula galaxies stars"),
 ("minerals","ARCHIVE","Minerals and crystals","wiki","minerals crystal geology"),
 ("extreme","BIOCULTURE","Life in extreme habitats","wiki","extreme habitats animals plants ecology"),
 ("space","PULSE","Planetary science","crossref","planetary geology exoplanet astronomy"),
 ("nasa","PULSE","NASA news releases","rss",""),
 ("birds","MYCELIUM","Bird species taxonomy","gbif","212"),
 ("pollination","GENOME","Plant and pollinator ecology","crossref","plant pollination ecology pollinator biodiversity"),
 ("evolution","GENOME","Animal diversity and evolution","crossref","animal biodiversity evolution ecology"),
 ("coral","GENOME","Coral reef ecology","crossref","coral reef biodiversity marine ecology"),
 ("ocean","GENOME","Ocean science","crossref","ocean currents marine ecology coral reefs"),
 ("volcano","BIOSPHERE","Volcanic landscapes","wiki","volcanic landforms geology"),
 ("quakes","BIOSPHERE","Recent earthquakes","usgs",""),
 ('worldlife', 'BIOWORLD', 'Global biodiversity', 'wiki', 'biodiversity biomes'),
 ('worldbiomes', 'BIOWORLD', 'Biomes and habitats', 'wiki', 'biome ecosystem'),
 ('worldmigration', 'BIOWORLD', 'Animal migration', 'wiki', 'animal migration'),
 ('worldislands', 'BIOWORLD', 'Island ecology', 'wiki', 'island ecology biogeography'),
 ('worldplants', 'BIOWORLD', 'Plants and forests', 'wiki', 'forest ecology plants'),
 ('worldconservation', 'BIOWORLD', 'Conservation science', 'wiki', 'conservation biology'),
 ('healthanatomy', 'BIOHEALTH', 'Human anatomy', 'wiki', 'human anatomy organ systems'),
 ('healthphysiology', 'BIOHEALTH', 'Human physiology', 'wiki', 'human physiology'),
 ('healthnutrition', 'BIOHEALTH', 'Nutrition science', 'wiki', 'nutrition science nutrients'),
 ('healthsleep', 'BIOHEALTH', 'Sleep science', 'wiki', 'sleep circadian rhythm'),
 ('healthpublic', 'BIOHEALTH', 'Public health history', 'wiki', 'public health history'),
 ('healthliteracy', 'BIOHEALTH', 'Health literacy', 'wiki', 'health literacy medical research'),
 ('computehistory', 'BIOCOMPUTE', 'Computer history', 'wiki', 'history of computing'),
 ('computebio', 'BIOCOMPUTE', 'Bioinformatics', 'wiki', 'bioinformatics computational biology'),
 ('computedata', 'BIOCOMPUTE', 'Data and algorithms', 'wiki', 'computer science algorithms data'),
 ('computeart', 'BIOCOMPUTE', 'Artificial life', 'wiki', 'artificial life cellular automata'),
 ('computevirus', 'BIOCOMPUTE', 'Computer virus history', 'wiki', 'history of computer viruses'),
 ('computeaccess', 'BIOCOMPUTE', 'Accessible computing', 'wiki', 'computer accessibility digital preservation'),
 ('warhistory', 'BIOWAR HISTORY', 'Biological warfare history and treaties', 'wiki', 'Biological Weapons Convention'),
 ('wardisarm', 'BIOWAR HISTORY', 'Disarmament and humanitarian law', 'wiki', 'humanitarian disarmament'),
 ('warethics', 'BIOWAR HISTORY', 'Bioethics and human rights', 'wiki', 'bioethics'),
 ('redhistory', 'RED OCTOBER', 'Red October history and public disclosure', 'wiki', 'Red October cyber espionage'),
 ('redimpact', 'RED OCTOBER', 'Public reporting and attribution uncertainty', 'wiki', 'cyber attribution'),
 ('redethics', 'RED OCTOBER', 'Digital privacy and computing ethics', 'wiki', 'computer ethics'),
 ('xenolife', 'XENOCULTURE', 'Astrobiology and origins of life', 'wiki', 'astrobiology origins of life'),
 ('xenoworld', 'XENOCULTURE', 'Habitable worlds and exoplanets', 'wiki', 'planetary habitability exoplanets'),
 ('xenoice', 'XENOCULTURE', 'Ocean worlds and icy moons', 'wiki', 'ocean worlds icy moons'),
 ('neurons', 'NEUROCULTURE', 'Neurons and nervous systems', 'wiki', 'neuron nervous system'),
 ('neurosenses', 'NEUROCULTURE', 'Perception and the senses', 'wiki', 'sensory systems perception neuroscience'),
 ('neurolearn', 'NEUROCULTURE', 'Learning and memory', 'wiki', 'learning memory neuroscience'),
 ('cryopolar', 'CRYOCULTURE', 'Polar life and ecology', 'wiki', 'polar ecology'),
 ('cryoglacier', 'CRYOCULTURE', 'Glaciers and permafrost', 'wiki', 'glacier permafrost'),
 ('cryoadapt', 'CRYOCULTURE', 'Cold-adapted ecosystems', 'wiki', 'cold adaptation ecosystem'),
 ("study_bioculture_1","BIOCULTURE","Jellyfish","wiki","jellyfish"),
 ("study_bioculture_2","BIOCULTURE","Starfish","wiki","starfish"),
 ("study_bioculture_3","BIOCULTURE","Hydrothermal vent ecology","wiki","hydrothermal vent ecology"),
 ("study_bioculture_4","BIOCULTURE","Deep-sea fish","wiki","deep-sea fish"),
 ("study_bioculture_5","BIOCULTURE","Marine plankton","wiki","marine plankton"),
 ("study_bioculture_6","BIOCULTURE","Ocean food webs","wiki","ocean food webs"),
 ("study_bioculture_7","BIOCULTURE","Marine invertebrates","wiki","marine invertebrates"),
 ("study_mycelium_1","MYCELIUM","Bioluminescent fungi","wiki","bioluminescent fungi"),
 ("study_mycelium_2","MYCELIUM","Mycorrhizal networks","wiki","mycorrhizal networks"),
 ("study_mycelium_3","MYCELIUM","Fungal taxonomy","wiki","fungal taxonomy"),
 ("study_mycelium_4","MYCELIUM","Lichens and symbiosis","wiki","lichens and symbiosis"),
 ("study_mycelium_5","MYCELIUM","Fungal decomposition","wiki","fungal decomposition"),
 ("study_mycelium_6","MYCELIUM","Mushroom anatomy","wiki","mushroom anatomy"),
 ("study_mycelium_7","MYCELIUM","Fungal evolution","wiki","fungal evolution"),
 ("study_mycelium_8","MYCELIUM","Yeast diversity","wiki","yeast diversity"),
 ("study_genome_1","GENOME","Natural selection","wiki","natural selection"),
 ("study_genome_2","GENOME","Genetic diversity","wiki","genetic diversity"),
 ("study_genome_3","GENOME","Population ecology","wiki","population ecology"),
 ("study_genome_4","GENOME","Coevolution","wiki","coevolution"),
 ("study_genome_5","GENOME","Ecological succession","wiki","ecological succession"),
 ("study_genome_6","GENOME","Species adaptation","wiki","species adaptation"),
 ("study_biosphere_1","BIOSPHERE","Plate tectonics","wiki","plate tectonics"),
 ("study_biosphere_2","BIOSPHERE","Rock cycle","wiki","rock cycle"),
 ("study_biosphere_3","BIOSPHERE","Mountain formation","wiki","mountain formation"),
 ("study_biosphere_4","BIOSPHERE","Ocean trenches","wiki","ocean trenches"),
 ("study_biosphere_5","BIOSPHERE","Sedimentary rocks","wiki","sedimentary rocks"),
 ("study_biosphere_6","BIOSPHERE","Geological time","wiki","geological time"),
 ("study_biosphere_7","BIOSPHERE","Glacial landforms","wiki","glacial landforms"),
 ("study_biosphere_8","BIOSPHERE","Earth structure","wiki","earth structure"),
 ("study_pulse_1","PULSE","Mars geology","wiki","mars geology"),
 ("study_pulse_2","PULSE","Saturn rings","wiki","saturn rings"),
 ("study_pulse_3","PULSE","Jupiter atmosphere","wiki","jupiter atmosphere"),
 ("study_pulse_4","PULSE","Lunar geology","wiki","lunar geology"),
 ("study_pulse_5","PULSE","Planet formation","wiki","planet formation"),
 ("study_pulse_6","PULSE","Exoplanet atmospheres","wiki","exoplanet atmospheres"),
 ("study_pulse_7","PULSE","Solar system exploration","wiki","solar system exploration"),
 ("study_pulse_8","PULSE","Planetary rings","wiki","planetary rings"),
 ("study_archive_1","ARCHIVE","Trilobites","wiki","trilobites"),
 ("study_archive_2","ARCHIVE","Ammonites","wiki","ammonites"),
 ("study_archive_3","ARCHIVE","Dinosaur fossils","wiki","dinosaur fossils"),
 ("study_archive_4","ARCHIVE","Amber fossils","wiki","amber fossils"),
 ("study_archive_5","ARCHIVE","Meteorites","wiki","meteorites"),
 ("study_archive_6","ARCHIVE","Nebulae","wiki","nebulae"),
 ("study_archive_7","ARCHIVE","Geological periods","wiki","geological periods"),
 ("study_bioworld_1","BIOWORLD","Freshwater ecosystems","wiki","freshwater ecosystems"),
 ("study_bioworld_2","BIOWORLD","Desert ecology","wiki","desert ecology"),
 ("study_bioworld_3","BIOWORLD","Wetlands","wiki","wetlands"),
 ("study_bioworld_4","BIOWORLD","Tropical biodiversity","wiki","tropical biodiversity"),
 ("study_biohealth_1","BIOHEALTH","Circulatory system","wiki","circulatory system"),
 ("study_biohealth_2","BIOHEALTH","Respiratory system","wiki","respiratory system"),
 ("study_biohealth_3","BIOHEALTH","Skeletal system","wiki","skeletal system"),
 ("study_biohealth_4","BIOHEALTH","Digestive system","wiki","digestive system"),
 ("study_biocompute_1","BIOCOMPUTE","History of programming languages","wiki","history of programming languages"),
 ("study_biocompute_2","BIOCOMPUTE","History of personal computers","wiki","history of personal computers"),
 ("study_biocompute_3","BIOCOMPUTE","Data visualization","wiki","data visualization"),
 ("study_biocompute_4","BIOCOMPUTE","Digital libraries","wiki","digital libraries"),
 ("study_xenoculture_1","XENOCULTURE","Europa","wiki","europa"),
 ("study_xenoculture_2","XENOCULTURE","Enceladus","wiki","enceladus"),
 ("study_xenoculture_3","XENOCULTURE","Titan","wiki","titan"),
 ("study_xenoculture_4","XENOCULTURE","Habitable zones","wiki","habitable zones"),
 ("study_xenoculture_5","XENOCULTURE","Planetary atmospheres","wiki","planetary atmospheres"),
 ("study_xenoculture_6","XENOCULTURE","Extremophile ecology","wiki","extremophile ecology"),
 ("study_xenoculture_7","XENOCULTURE","Astrobiology missions","wiki","astrobiology missions"),
 ("study_neuroculture_1","NEUROCULTURE","Attention and cognition","wiki","attention and cognition"),
 ("study_neuroculture_2","NEUROCULTURE","Visual perception","wiki","visual perception"),
 ("study_neuroculture_3","NEUROCULTURE","Auditory perception","wiki","auditory perception"),
 ("study_neuroculture_4","NEUROCULTURE","Neuroplasticity","wiki","neuroplasticity"),
 ("study_neuroculture_5","NEUROCULTURE","Spatial memory","wiki","spatial memory"),
 ("study_neuroculture_6","NEUROCULTURE","Sleep and memory","wiki","sleep and memory"),
 ("study_neuroculture_7","NEUROCULTURE","Sensory adaptation","wiki","sensory adaptation"),
 ("study_cryoculture_1","CRYOCULTURE","Sea ice","wiki","sea ice"),
 ("study_cryoculture_2","CRYOCULTURE","Antarctic ecosystems","wiki","antarctic ecosystems"),
 ("study_cryoculture_3","CRYOCULTURE","Arctic food webs","wiki","arctic food webs"),
 ("study_cryoculture_4","CRYOCULTURE","Polar animal adaptations","wiki","polar animal adaptations"),
 ("study_cryoculture_5","CRYOCULTURE","Ice sheets","wiki","ice sheets"),
 ("study_cryoculture_6","CRYOCULTURE","Alpine tundra","wiki","alpine tundra"),
 ("study_cryoculture_7","CRYOCULTURE","Snow ecology","wiki","snow ecology"),
 ("culture_bioculture_1","BIOCULTURE","Vampire squid","wiki","Vampire squid"),
 ("culture_bioculture_2","BIOCULTURE","Immortal jellyfish","wiki","Immortal jellyfish"),
 ("culture_bioculture_3","BIOCULTURE","Deep-sea gigantism","wiki","Deep-sea gigantism"),
 ("culture_bioculture_4","BIOCULTURE","Swarm intelligence","wiki","Swarm intelligence"),
 ("culture_mycelium_1","MYCELIUM","Fungal computing","wiki","Fungal computing"),
 ("culture_mycelium_2","MYCELIUM","Ophiocordyceps ecology","wiki","Ophiocordyceps ecology"),
 ("culture_mycelium_3","MYCELIUM","Fungal communication","wiki","Fungal communication"),
 ("culture_genome_1","GENOME","Cryptobiosis","wiki","Cryptobiosis"),
 ("culture_genome_2","GENOME","Evolutionary arms races","wiki","Evolutionary arms races"),
 ("culture_genome_3","GENOME","Genetic anomalies","wiki","Genetic anomalies"),
 ("culture_genome_4","GENOME","Biological information","wiki","Biological information"),
 ("culture_biosphere_1","BIOSPHERE","Volcanic lightning","wiki","Volcanic lightning"),
 ("culture_biosphere_2","BIOSPHERE","Ball lightning","wiki","Ball lightning"),
 ("culture_biosphere_3","BIOSPHERE","Geomagnetic anomalies","wiki","Geomagnetic anomalies"),
 ("culture_pulse_1","PULSE","Wow! signal","wiki","Wow! signal"),
 ("culture_pulse_2","PULSE","Rogue planets","wiki","Rogue planets"),
 ("culture_pulse_3","PULSE","Dark matter","wiki","Dark matter"),
 ("culture_pulse_4","PULSE","Fast radio bursts","wiki","Fast radio bursts"),
 ("culture_archive_1","ARCHIVE","Voynich manuscript","wiki","Voynich manuscript"),
 ("culture_archive_2","ARCHIVE","Phaistos Disc","wiki","Phaistos Disc"),
 ("culture_archive_3","ARCHIVE","Rohonc Codex","wiki","Rohonc Codex"),
 ("culture_archive_4","ARCHIVE","Kryptos sculpture","wiki","Kryptos sculpture"),
 ("culture_archive_5","ARCHIVE","Beale ciphers","wiki","Beale ciphers"),
 ("culture_archive_6","ARCHIVE","Mathematical puzzles","wiki","Mathematical puzzles"),
 ("culture_bioworld_1","BIOWORLD","Animal mimicry","wiki","Animal mimicry"),
 ("culture_bioworld_2","BIOWORLD","Animal camouflage","wiki","Animal camouflage"),
 ("culture_bioworld_3","BIOWORLD","Collective animal behavior","wiki","Collective animal behavior"),
 ("culture_biohealth_1","BIOHEALTH","Phantom limb","wiki","Phantom limb"),
 ("culture_biohealth_2","BIOHEALTH","Synesthesia","wiki","Synesthesia"),
 ("culture_biohealth_3","BIOHEALTH","Rare sensory phenomena","wiki","Rare sensory phenomena"),
 ("culture_biocompute_1","BIOCOMPUTE","Cryptography history","wiki","Cryptography history"),
 ("culture_biocompute_2","BIOCOMPUTE","Bitcoin history","wiki","Bitcoin history"),
 ("culture_biocompute_3","BIOCOMPUTE","Ethereum history","wiki","Ethereum history"),
 ("culture_biocompute_4","BIOCOMPUTE","Blockchain concepts","wiki","Blockchain concepts"),
 ("culture_biocompute_5","BIOCOMPUTE","Consensus mechanisms","wiki","Consensus mechanisms"),
 ("culture_biocompute_6","BIOCOMPUTE","Quantum computing","wiki","Quantum computing"),
 ("culture_biocompute_7","BIOCOMPUTE","DNA computing","wiki","DNA computing"),
 ("culture_biocompute_8","BIOCOMPUTE","Information theory","wiki","Information theory"),
 ("culture_biocompute_9","BIOCOMPUTE","Chaos theory","wiki","Chaos theory"),
 ("culture_biocompute_10","BIOCOMPUTE","Fractals","wiki","Fractals"),
 ("culture_biocompute_11","BIOCOMPUTE","Prime numbers","wiki","Prime numbers"),
 ("culture_biocompute_12","BIOCOMPUTE","Game theory","wiki","Game theory"),
 ("culture_biocompute_13","BIOCOMPUTE","Logic puzzles","wiki","Logic puzzles"),
 ("culture_biocompute_14","BIOCOMPUTE","Cellular automata","wiki","Cellular automata"),
 ("culture_biocompute_15","BIOCOMPUTE","Neural networks","wiki","Neural networks"),
 ("culture_biocompute_16","BIOCOMPUTE","Genetic algorithms","wiki","Genetic algorithms"),
 ("culture_biocompute_17","BIOCOMPUTE","Artificial intelligence history","wiki","Artificial intelligence history"),
 ("culture_biocompute_18","BIOCOMPUTE","Cypherpunk history","wiki","Cypherpunk history"),
 ("culture_xenoculture_1","XENOCULTURE","SETI","wiki","SETI"),
 ("culture_xenoculture_2","XENOCULTURE","Technosignatures","wiki","Technosignatures"),
 ("culture_xenoculture_3","XENOCULTURE","Extraterrestrial biosignatures","wiki","Extraterrestrial biosignatures"),
 ("culture_neuroculture_1","NEUROCULTURE","False memories","wiki","False memories"),
 ("culture_neuroculture_2","NEUROCULTURE","Pareidolia","wiki","Pareidolia"),
 ("culture_neuroculture_3","NEUROCULTURE","Lucid dreaming","wiki","Lucid dreaming"),
 ("culture_neuroculture_4","NEUROCULTURE","Urban legend psychology","wiki","Urban legend psychology"),
 ("culture_neuroculture_5","NEUROCULTURE","Cognitive biases","wiki","Cognitive biases"),
 ("culture_neuroculture_6","NEUROCULTURE","Split-brain research","wiki","Split-brain research"),
 ("culture_cryoculture_1","CRYOCULTURE","Blood Falls","wiki","Blood Falls"),
 ("culture_cryoculture_2","CRYOCULTURE","Ice worms","wiki","Ice worms"),
 ("culture_cryoculture_3","CRYOCULTURE","Ancient permafrost ecology","wiki","Ancient permafrost ecology"),
 ('culture_red_1', 'RED OCTOBER', 'Cicada 3301', 'wiki', 'Cicada 3301'),
 ('culture_red_2', 'RED OCTOBER', 'Momo Challenge hoax', 'wiki', 'Momo Challenge hoax'),
 ('culture_red_3', 'RED OCTOBER', 'Polybius urban legend', 'wiki', 'Polybius urban legend'),
 ('culture_red_4', 'RED OCTOBER', 'Webdriver Torso', 'wiki', 'Webdriver Torso'),
 ('culture_red_5', 'RED OCTOBER', 'Alternate reality games', 'wiki', 'Alternate reality games'),
 ('culture_red_6', 'RED OCTOBER', 'Petscop', 'wiki', 'Petscop'),
 ('culture_red_7', 'RED OCTOBER', 'Numbers stations', 'wiki', 'numbers station'),
 ('culture_red_8', 'RED OCTOBER', 'UVB-76', 'wiki', 'UVB-76'),
 ('culture_red_9', 'RED OCTOBER', 'Demoscene', 'wiki', 'Demoscene'),
 ('culture_red_10', 'RED OCTOBER', 'Hacker culture history', 'wiki', 'hacker culture'),
 ('culture_red_11', 'RED OCTOBER', 'Satoshi Nakamoto', 'wiki', 'Satoshi Nakamoto'),
 ('culture_red_12', 'RED OCTOBER', 'Enigma history', 'wiki', 'Enigma machine'),
 ('culture_red_13', 'RED OCTOBER', 'Slender Man', 'wiki', 'Slender Man'),
 ('culture_red_14', 'RED OCTOBER', 'Backrooms', 'wiki', 'Backrooms'),
 ('bioarchive1', 'BIOWAR HISTORY', 'MKUltra and the ethics of consent', 'wiki', 'MKUltra'),
 ('bioarchive2', 'BIOWAR HISTORY', 'Project ARTICHOKE and CIA history', 'wiki', 'Project ARTICHOKE'),
 ('bioarchive3', 'BIOWAR HISTORY', 'Church Committee investigations', 'wiki', 'Church Committee'),
 ('bioarchive4', 'BIOWAR HISTORY', 'Tuskegee study and public accountability', 'wiki', 'Tuskegee syphilis study'),
 ('bioarchive5', 'BIOWAR HISTORY', 'Nuremberg Code', 'wiki', 'Nuremberg Code'),
 ('bioarchive6', 'BIOWAR HISTORY', 'The Belmont Report', 'wiki', 'Belmont Report'),
 ('bioarchive7', 'BIOWAR HISTORY', 'Henrietta Lacks and medical consent', 'wiki', 'Henrietta Lacks'),
 ('bioarchive8', 'BIOWAR HISTORY', 'Declaration of Helsinki', 'wiki', 'Declaration of Helsinki'),
 ('bioarchive9', 'BIOWAR HISTORY', 'Geneva Protocol of 1925', 'wiki', 'Geneva Protocol'),
 ('bioarchive10', 'BIOWAR HISTORY', 'Whistleblowers in medical research', 'wiki', 'medical whistleblower'),
 ('bioarchive11', 'BIOWAR HISTORY', 'Informed consent and human rights', 'wiki', 'informed consent'),
 ('bioarchive', 'BIOWAR HISTORY', 'Curated reading collection (all)', 'reading', ''),
 ('redarchive1', 'RED OCTOBER', 'Chaos Computer Club', 'wiki', 'Chaos Computer Club'),
 ('redarchive2', 'RED OCTOBER', 'Cult of the Dead Cow', 'wiki', 'Cult of the Dead Cow'),
 ('redarchive3', 'RED OCTOBER', 'The L0pht Senate testimony', 'wiki', 'L0pht'),
 ('redarchive4', 'RED OCTOBER', 'DEF CON and hacker conventions', 'wiki', 'DEF CON hacker convention'),
 ('redarchive5', 'RED OCTOBER', 'Capture the Flag teams and rankings', 'wiki', 'capture the flag cybersecurity competition'),
 ('redarchive6', 'RED OCTOBER', '2600 and hacker magazines', 'wiki', '2600 Hacker Quarterly'),
 ('redarchive7', 'RED OCTOBER', 'Lost media and internet archives', 'wiki', 'lost media'),
 ('redarchive8', 'RED OCTOBER', 'Max Headroom broadcast interruption', 'wiki', 'Max Headroom signal hijacking'),
 ('redarchive9', 'RED OCTOBER', 'Cypherpunks and digital privacy', 'wiki', 'cypherpunk'),
 ('redarchive10', 'RED OCTOBER', 'Publicly reported incidents in 2025', 'wiki', '2025 cyberattacks'),
 ('redarchive', 'RED OCTOBER', 'Curated reading collection (all)', 'reading', ''),
]
RECIPES = [
 ["01","Glow in the dark","biolume","Choose BIOCULTURE, request 50, filter for jellyfish. Open two source pages and save one favorite."],
 ["02","Abyssal expedition","deepsea","Request 75. Compare descriptions of three different deep-sea animals. Save only your favorite."],
 ["03","Fungal wonderland","fungi","Request 50. Explore taxonomy and shapes in encyclopedia entries. This is a reading exercise; do not identify edible mushrooms from it."],
 ["04","Fossil cabinet","fossils","Request 100. Read source pages and collect three fossils with different geological periods."],
 ["05","Extreme habitats","extreme","Request 50. Compare how animals and plants inhabit deserts, polar regions and mountains."],
 ["06","Beyond Earth","space","Request 75. Compare publication years in planetary science metadata; follow DOI links for the papers."],
 ["07","Ocean pulse","ocean","Request 100. Sort by newest metadata and save three interesting titles."],
 ["08","Volcanic wonders","volcano","Request 50. Compare landform types using encyclopedia articles and make a reading list."],
 ["09","Earth in motion","quakes","Request 100. Compare reported magnitudes and dates from the USGS feed. This is educational, not an emergency alert."],
 ["10","Digital culture","simulation","Open MUTATION; seed random cells, step the mathematical grid and compare population counts. It is an abstract cellular automaton."],
 ["11","Discovery catalog","vault","Select a few search results and save them. Open TREASURE and export Catalog to create a portable HTML reading list."],
 ["12","Science magazine","vault","Choose treasures from different chambers. Export Magazine, then open the HTML file offline to enjoy your own issue."],
 ['13', 'World of life', 'worldlife', "BIOWORLD: search 'biodiversity', request 50, read the original sources. Compare three ecosystems and save one article about each."],
 ['14', 'Planet of biomes', 'worldbiomes', "BIOWORLD: search 'biome', request 50, read the original sources. Compare tundra, desert and tropical forest descriptions."],
 ['15', 'Flying highways', 'worldmigration', "BIOWORLD: search 'animal migration', request 50, read the original sources. Read about bird and butterfly migration. Compare distances described by the articles."],
 ['16', 'Islands of life', 'worldislands', "BIOWORLD: search 'island ecology', request 50, read the original sources. Explore why isolated islands have distinctive species."],
 ['17', 'Forest atlas', 'worldplants', "BIOWORLD: search 'forest ecology', request 50, read the original sources. Compare rainforest and temperate forest layers."],
 ['18', 'Conservation notebook', 'worldconservation', "BIOWORLD: search 'conservation biology', request 50, read the original sources. Collect two articles about preserving habitats and compare their themes."],
 ['19', 'Coral kingdoms', 'worldlife', "BIOWORLD: search 'coral reef', request 50, read the original sources. Read about organisms in reef communities. Save three related articles."],
 ['20', 'Polar worlds', 'worldbiomes', "BIOWORLD: search 'tundra', request 50, read the original sources. Compare polar environments and their inhabitants."],
 ['21', 'River journeys', 'worldbiomes', "BIOWORLD: search 'river ecosystem', request 50, read the original sources. Explore freshwater ecosystems and their relationships."],
 ['22', 'Plant planet', 'worldplants', "BIOWORLD: search 'plant diversity', request 50, read the original sources. Compare flowering plants, ferns and conifers."],
 ['23', 'Wildlife glossary', 'worldlife', "BIOWORLD: search 'biodiversity', request 50, read the original sources. Write definitions of species, habitat, ecosystem and biome."],
 ['24', 'Living Earth magazine', 'worldconservation', "BIOWORLD: search 'conservation biology', request 50, read the original sources. Save three world-science discoveries and export a BIOPRESS magazine."],
 ['25', 'Body atlas', 'healthanatomy', "BIOHEALTH: search 'human anatomy', request 50, read the original sources. Identify major organ systems from general educational articles."],
 ['26', 'Heart and circulation', 'healthphysiology', "BIOHEALTH: search 'circulatory system', request 50, read the original sources. Compare descriptions of heart, arteries and veins."],
 ['27', 'Brain and senses', 'healthanatomy', "BIOHEALTH: search 'nervous system', request 50, read the original sources. Read about sensory organs and nerves at a general educational level."],
 ['28', 'Breathing science', 'healthphysiology', "BIOHEALTH: search 'respiratory system', request 50, read the original sources. Summarize how lungs and circulation relate."],
 ['29', 'Nutrition vocabulary', 'healthnutrition', "BIOHEALTH: search 'nutrients', request 50, read the original sources. Compare definitions of carbohydrates, proteins, fats and micronutrients; no dietary plan."],
 ['30', 'Sleep vocabulary', 'healthsleep', "BIOHEALTH: search 'circadian rhythm', request 50, read the original sources. Compare sleep and circadian rhythm definitions, without drawing personal medical conclusions."],
 ['31', 'Public health timeline', 'healthpublic', "BIOHEALTH: search 'public health history', request 50, read the original sources. Collect historical public-health milestones from educational sources."],
 ['32', 'Bones and movement', 'healthanatomy', "BIOHEALTH: search 'skeletal system', request 50, read the original sources. Compare general descriptions of bones, joints and muscles."],
 ['33', 'Medical source literacy', 'healthliteracy', "BIOHEALTH: search 'health literacy', request 50, read the original sources. Compare author, publication date and stated purpose across three sources."],
 ['34', 'Research reading', 'healthliteracy', "BIOHEALTH: search 'medical research', request 50, read the original sources. Learn the difference between an overview, a study and a review article."],
 ['35', 'Health glossary', 'healthphysiology', "BIOHEALTH: search 'human physiology', request 50, read the original sources. Define four anatomy or physiology terms in your own words."],
 ['36', 'Health science magazine', 'healthpublic', "BIOHEALTH: search 'public health history', request 50, read the original sources. Collect general educational articles and export a reading magazine, not medical advice."],
 ['37', 'Computer history timeline', 'computehistory', "BIOCOMPUTE: search 'computer history', request 50, read the original sources. Compare descriptions of early computers, personal computers and modern computing."],
 ['38', 'Programming languages', 'computedata', "BIOCOMPUTE: search 'data and algorithms', request 50, read the original sources. Read about algorithms and data representation. Make a vocabulary list."],
 ['39', 'Bioinformatics introduction', 'computebio', "BIOCOMPUTE: search 'bioinformatics', request 50, read the original sources. Compare definitions of bioinformatics and computational biology."],
 ['40', 'Digital data', 'computedata', "BIOCOMPUTE: search 'data and algorithms', request 50, read the original sources. Read about how computers represent information conceptually."],
 ['41', 'Mathematical life', 'computeart', "BIOCOMPUTE: search 'artificial life', request 50, read the original sources. Read about cellular automata as mathematical models."],
 ['42', 'Artificial life notebook', 'computeart', "BIOCOMPUTE: search 'artificial life', request 50, read the original sources. Compare abstract artificial-life concepts with natural ecosystems."],
 ['43', 'Computer virus history', 'computevirus', "BIOCOMPUTE: search 'computer virus history', request 50, read the original sources. Read historical summaries and note their dates and social impact; no code or technical procedures."],
 ['44', 'Digital history glossary', 'computevirus', "BIOCOMPUTE: search 'computer virus history', request 50, read the original sources. Compare historical definitions of computer viruses and related terminology at a conceptual level."],
 ['45', 'Accessible technology', 'computeaccess', "BIOCOMPUTE: search 'accessible computing', request 50, read the original sources. Read about accessibility and inclusive design."],
 ['46', 'Digital preservation', 'computeaccess', "BIOCOMPUTE: search 'accessible computing', request 50, read the original sources. Compare the educational concepts of digital archives and accessibility."],
 ['47', 'Computers meet nature', 'computebio', "BIOCOMPUTE: search 'bioinformatics', request 50, read the original sources. Read about computational approaches to studying biodiversity at a conceptual level."],
 ['48', 'Computer science magazine', 'computehistory', "BIOCOMPUTE: search 'computer history', request 50, read the original sources. Save three computing-history or science articles and export a reading magazine."],
 ['49', 'Treaty timeline', 'warhistory', "BIOWAR HISTORY: open 'Biological warfare history and treaties' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Identify the dates in the historical sources and build a short chronology of international prohibition."],
 ['50', 'History and human impact', 'warhistory', "BIOWAR HISTORY: open 'Biological warfare history and treaties' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Compare why the two organizations discuss the dangers to civilians and societies."],
 ['51', 'Disarmament vocabulary', 'wardisarm', "BIOWAR HISTORY: open 'Disarmament and humanitarian law' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Define disarmament, treaty and humanitarian law in your own words."],
 ['52', 'Compare institutions', 'wardisarm', "BIOWAR HISTORY: open 'Disarmament and humanitarian law' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Compare how a UN overview and an ICRC legal factsheet frame the same convention."],
 ['53', 'Science and dignity', 'warethics', "BIOWAR HISTORY: open 'Bioethics and human rights' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Choose three general principles of bioethics and explain their public value."],
 ['54', 'Humanitarian reading issue', 'warethics', "BIOWAR HISTORY: open 'Bioethics and human rights' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Save two sources and export a magazine on responsibility in science."],
 ['55', 'Red October timeline', 'redhistory', "RED OCTOBER: open 'Red October history and public disclosure' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Read the contemporary report and note its publication date and broad historical context."],
 ['56', 'History versus speculation', 'redhistory', "RED OCTOBER: open 'Red October history and public disclosure' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Separate confirmed statements, attributed claims and unresolved questions."],
 ['57', 'Claims and uncertainty', 'redimpact', "RED OCTOBER: open 'Public reporting and attribution uncertainty' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Identify which claims the historical report attributes to others. Do not assume certainty about attribution."],
 ['58', 'Privacy and society', 'redimpact', "RED OCTOBER: open 'Public reporting and attribution uncertainty' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Compare the public history with Article 12 and discuss the societal effects of lost privacy."],
 ['59', 'Ethics of computing', 'redethics', "RED OCTOBER: open 'Digital privacy and computing ethics' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Summarize the professional duties of honesty, privacy and avoiding harm."],
 ['60', 'Digital history magazine', 'redethics', "RED OCTOBER: open 'Digital privacy and computing ethics' from the topic presets or type its title. Search Wikipedia or select the curated reading collection for background. Save educational sources and export a magazine on ethical computing and digital history."],
 ['61', 'Origins of life', 'xenolife', "XENOCULTURE: open 'Astrobiology and origins of life' from the topic presets or type its title. Request 50 results and follow original article links. Compare conceptual accounts of the origin and evolution of life. Distinguish hypotheses from evidence."],
 ['62', 'Astrobiology glossary', 'xenolife', "XENOCULTURE: open 'Astrobiology and origins of life' from the topic presets or type its title. Request 50 results and follow original article links. Define astrobiology, biosphere and habitability in your own words."],
 ['63', 'Worlds beyond', 'xenoworld', "XENOCULTURE: open 'Habitable worlds and exoplanets' from the topic presets or type its title. Request 50 results and follow original article links. Read about three exoplanet systems and compare their documented environments."],
 ['64', 'Habitability and evidence', 'xenoworld', "XENOCULTURE: open 'Habitable worlds and exoplanets' from the topic presets or type its title. Request 50 results and follow original article links. Compare the distinction between a potentially habitable world and evidence of life."],
 ['65', 'Hidden oceans', 'xenoice', "XENOCULTURE: open 'Ocean worlds and icy moons' from the topic presets or type its title. Request 50 results and follow original article links. Compare educational articles about Europa and Enceladus."],
 ['66', 'Ocean-world magazine', 'xenoice', "XENOCULTURE: open 'Ocean worlds and icy moons' from the topic presets or type its title. Request 50 results and follow original article links. Collect three articles and compare the questions scientists hope to answer."],
 ['67', 'Neuron atlas', 'neurons', "NEUROCULTURE: open 'Neurons and nervous systems' from the topic presets or type its title. Request 50 results and follow original article links. Compare general diagrams and descriptions of neurons and nervous systems."],
 ['68', 'Signals and networks', 'neurons', "NEUROCULTURE: open 'Neurons and nervous systems' from the topic presets or type its title. Request 50 results and follow original article links. Summarize neurons and networks as conceptual vocabulary without medical conclusions."],
 ['69', 'World through the senses', 'neurosenses', "NEUROCULTURE: open 'Perception and the senses' from the topic presets or type its title. Request 50 results and follow original article links. Compare introductory accounts of vision, hearing and touch."],
 ['70', 'Perception and attention', 'neurosenses', "NEUROCULTURE: open 'Perception and the senses' from the topic presets or type its title. Request 50 results and follow original article links. Compare two general articles on how perception relates to attention."],
 ['71', 'Learning and memory', 'neurolearn', "NEUROCULTURE: open 'Learning and memory' from the topic presets or type its title. Request 50 results and follow original article links. Read introductory articles on learning and memory and distinguish their definitions."],
 ['72', 'Neuroscience reading issue', 'neurolearn', "NEUROCULTURE: open 'Learning and memory' from the topic presets or type its title. Request 50 results and follow original article links. Collect introductory neuroscience sources and export a glossary magazine."],
 ['73', 'Polar ecosystems', 'cryopolar', "CRYOCULTURE: open 'Polar life and ecology' from the topic presets or type its title. Request 50 results and follow original article links. Compare Arctic and Antarctic ecosystems and identify differences between their habitats."],
 ['74', 'Polar food webs', 'cryopolar', "CRYOCULTURE: open 'Polar life and ecology' from the topic presets or type its title. Request 50 results and follow original article links. Read about how different organisms fit into their ecosystems."],
 ['75', 'Glacier atlas', 'cryoglacier', "CRYOCULTURE: open 'Glaciers and permafrost' from the topic presets or type its title. Request 50 results and follow original article links. Compare descriptions of glaciers, ice sheets and permafrost."],
 ['76', 'Cryosphere vocabulary', 'cryoglacier', "CRYOCULTURE: open 'Glaciers and permafrost' from the topic presets or type its title. Request 50 results and follow original article links. Define the cryosphere and summarize its relationship to Earth's climate."],
 ['77', 'Cold habitats', 'cryoadapt', "CRYOCULTURE: open 'Cold-adapted ecosystems' from the topic presets or type its title. Request 50 results and follow original article links. Compare general descriptions of animals and plants in cold environments."],
 ['78', 'Frozen world magazine', 'cryoadapt', "CRYOCULTURE: open 'Cold-adapted ecosystems' from the topic presets or type its title. Request 50 results and follow original article links. Collect three articles about cold environments and export a science magazine."],
]
SPECIALIST_READINGS = {'warhistory': [('United Nations', 'bwc', 'Disarmament and biological weapons', 'Overview of international disarmament and the convention against biological weapons.', 'https://www.un.org/en/node/162761', ''), ('ICRC', 'bwc-law', '1972 Biological Weapons Convention: legal overview', 'Humanitarian-law context and the history of international prohibition.', 'https://www.icrc.org/en/document/1972-convention-prohibition-bacteriological-weapons-and-their-destruction-factsheet', '2018')], 'wardisarm': [('ICRC', 'bwc-law', '1972 Biological Weapons Convention: legal overview', 'Humanitarian-law context and the history of international prohibition.', 'https://www.icrc.org/en/document/1972-convention-prohibition-bacteriological-weapons-and-their-destruction-factsheet', '2018'), ('United Nations', 'bwc', 'Disarmament and biological weapons', 'Overview of international disarmament and the convention against biological weapons.', 'https://www.un.org/en/node/162761', '')], 'warethics': [('UNESCO', 'bioethics', 'Universal Declaration on Bioethics and Human Rights', 'Read about human dignity, consent, responsibility and reducing harm in science.', 'https://www.unesco.org/en/legal-affairs/universal-declaration-bioethics-and-human-rights', '2005'), ('ICRC', 'bwc-law', '1972 Biological Weapons Convention: legal overview', 'Humanitarian-law context and the history of international prohibition.', 'https://www.icrc.org/en/document/1972-convention-prohibition-bacteriological-weapons-and-their-destruction-factsheet', '2018')], 'redhistory': [('Reuters / DefenceWeb', 'red-october', 'Red October: contemporary public reporting', 'A January 2013 news report on the public response to a historical cyber-espionage campaign. Read it as history, not as a technical guide.', 'https://uat.defenceweb.co.za/international-news/putin-orders-russian-computers-to-be-protected-after-spy-attacks/', '2013-01-23'), ('ACM', 'ethics', 'ACM Code of Ethics and Professional Conduct', 'Professional responsibilities, privacy, honesty and the obligation to avoid harm.', 'https://acm.org/binaries/content/assets/about/acm-code-of-ethics-and-professional-conduct.pdf', '')], 'redimpact': [('Reuters / DefenceWeb', 'red-october', 'Red October: contemporary public reporting', 'A January 2013 news report on the public response to a historical cyber-espionage campaign. Read it as history, not as a technical guide.', 'https://uat.defenceweb.co.za/international-news/putin-orders-russian-computers-to-be-protected-after-spy-attacks/', '2013-01-23'), ('United Nations', 'rights', 'Universal Declaration of Human Rights: privacy', 'Read Article 12 and consider why private correspondence and personal information deserve protection.', 'https://digitallibrary.un.org/record/815442/files/human-rights-booklet.pdf#page=30', '')], 'redethics': [('ACM', 'ethics', 'ACM Code of Ethics and Professional Conduct', 'Professional responsibilities, privacy, honesty and the obligation to avoid harm.', 'https://acm.org/binaries/content/assets/about/acm-code-of-ethics-and-professional-conduct.pdf', ''), ('United Nations', 'rights', 'Universal Declaration of Human Rights: privacy', 'Read Article 12 and consider why private correspondence and personal information deserve protection.', 'https://digitallibrary.un.org/record/815442/files/human-rights-booklet.pdf#page=30', '')]}
SPECIALIST_READINGS["culture_red_1"] = [("Wikipedia", "culture-red-1", "Cicada 3301", "Documented internet puzzle phenomenon; distinguish evidence from speculation.", "https://en.wikipedia.org/wiki/Cicada_3301", "")]
SPECIALIST_READINGS["culture_red_2"] = [("Wikipedia", "culture-red-2", "Momo Challenge hoax", "Media literacy and the spread of an internet hoax.", "https://en.wikipedia.org/wiki/Momo_Challenge_hoax", "")]
SPECIALIST_READINGS["culture_red_3"] = [("Wikipedia", "culture-red-3", "Polybius urban legend", "An urban legend, not an established historical event.", "https://en.wikipedia.org/wiki/Polybius_(urban_legend)", "")]
SPECIALIST_READINGS["culture_red_4"] = [("Wikipedia", "culture-red-4", "Webdriver Torso", "Internet mystery and its documented explanation.", "https://en.wikipedia.org/wiki/Webdriver_Torso", "")]
SPECIALIST_READINGS["culture_red_5"] = [("Wikipedia", "culture-red-5", "Alternate reality games", "Interactive fictional storytelling and puzzle culture.", "https://en.wikipedia.org/wiki/Alternate_reality_game", "")]
SPECIALIST_READINGS["culture_red_6"] = [("Wikipedia", "culture-red-6", "Petscop", "Fictional web series and puzzle storytelling.", "https://en.wikipedia.org/wiki/Petscop", "")]
SPECIALIST_READINGS["culture_red_7"] = [("Wikipedia", "culture-red-7", "Numbers stations", "Historical broadcasting and public cultural context.", "https://en.wikipedia.org/wiki/Numbers_station", "")]
SPECIALIST_READINGS["culture_red_8"] = [("Wikipedia", "culture-red-8", "UVB-76", "Public history of a mysterious radio station.", "https://en.wikipedia.org/wiki/UVB-76", "")]
SPECIALIST_READINGS["culture_red_9"] = [("Wikipedia", "culture-red-9", "Demoscene", "Digital art and computing subculture.", "https://en.wikipedia.org/wiki/Demoscene", "")]
SPECIALIST_READINGS["culture_red_10"] = [("Wikipedia", "culture-red-10", "Hacker culture history", "Historical computing culture and ethics.", "https://en.wikipedia.org/wiki/Hacker_culture", "")]
SPECIALIST_READINGS["culture_red_11"] = [("Wikipedia", "culture-red-11", "Satoshi Nakamoto", "Public history and unresolved identity claims.", "https://en.wikipedia.org/wiki/Satoshi_Nakamoto", "")]
SPECIALIST_READINGS["culture_red_12"] = [("Wikipedia", "culture-red-12", "Enigma history", "Historical cryptography and museum context.", "https://en.wikipedia.org/wiki/Enigma_machine", "")]
SPECIALIST_READINGS["culture_red_13"] = [("Wikipedia", "culture-red-13", "Slender Man", "Fictional internet folklore.", "https://en.wikipedia.org/wiki/Slender_Man", "")]
SPECIALIST_READINGS["culture_red_14"] = [("Wikipedia", "culture-red-14", "Backrooms", "Fictional collaborative internet folklore.", "https://en.wikipedia.org/wiki/The_Backrooms", "")]
def clean(v):
    return html.unescape(re.sub(r"<[^>]*>","",str(v or ""))).strip()[:600]
def row(source,key,title,detail,url,date=""):
    return dict(id=f"{source}:{key}",source=source,title=clean(title),detail=clean(detail),url=url,date=clean(date))
def get_json(url,params=None):
    if params: url += "?"+urllib.parse.urlencode(params)
    req=urllib.request.Request(url,headers={"User-Agent":"Parasitica-Biohazard-Culture/1.0 (personal science discovery)","Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=20) as response:
        return json.load(response)
def get_feed(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Parasitica-Biohazard-Culture/1.1 (personal science discovery)","Accept":"application/rss+xml, application/xml"})
    with urllib.request.urlopen(req,timeout=20) as response: return ET.fromstring(response.read(4*1024*1024))
def search(topic,limit=50,demo=False,fetch=get_json,feed_fetch=get_feed,keyword=""):
    if limit not in (50,75,100): raise ValueError("Choose 50, 75 or 100.")
    spec=next((t for t in TOPICS if t[0]==topic),None)
    if not spec: raise ValueError("Choose a discovery topic.")
    _,chamber,label,kind,query=spec
    if kind == "reading":
        return [row(source,key,title,detail,url,date) for source,key,title,detail,url,date in SPECIALIST_READINGS[topic]]

    keyword = keyword.strip()
    if keyword and (len(keyword) > 80 or not all(c.isalnum() or c in " -'" for c in keyword)):
        raise ValueError("Enter a plain science keyword.")
    if keyword and kind == "wiki":
        query = keyword
    elif keyword and kind == "crossref":
        query = keyword + " " + ("planetary science astronomy" if chamber == "PULSE" else "ecology biodiversity evolution")

    if demo:
        examples={"biolume":["Moonlight over a fictional reef","Imaginary glowing jellyfish"],"deepsea":["Fictional abyssal fish","Illustrative ocean habitat"],"fungi":["Illustrative glowing mushroom","Imaginary forest fungi"],"fossils":["Example fossil cabinet","Illustrative ancient shell"],"extreme":["Example alpine habitat","Illustrative desert habitat"],"space":["Example planetary geology record","Illustrative exoplanet study"],"ocean":["Example coral ecology record","Illustrative ocean current study"],"volcano":["Illustrative volcanic island","Example lava landscape"],"quakes":["Fictional seismic event A","Fictional seismic event B"]}
        return [row("DEMO",f"{topic}-{i}",s,"Fictional sample for practicing the interface. No live source.", "") for i,s in enumerate(examples.get(topic,[f"Fictional {label} example A",f"Fictional {label} example B"]))]
    out=[]
    if kind=="wiki":
        params={"action":"query","list":"search","srsearch":query,"srnamespace":0,"srlimit":min(50,limit),"format":"json","formatversion":2}
        for _ in range(2):
            data=fetch("https://en.wikipedia.org/w/api.php",params)
            for x in data.get("query",{}).get("search",[]):
                out.append(row("Wikipedia",x["pageid"],x["title"],x.get("snippet"),"https://en.wikipedia.org/?curid="+str(x["pageid"])))
            if len(out)>=limit or not data.get("continue"): break
            params.update(data["continue"]);params["srlimit"]=min(50,limit-len(out))
    elif kind=="crossref":
        data=fetch("https://api.crossref.org/works",{"query.bibliographic":query,"rows":limit,"filter":"type:journal-article","select":"DOI,title,container-title,published,type"})
        for x in data.get("message",{}).get("items",[]):
            doi=x.get("DOI","");title=(x.get("title") or ["Untitled"])[0]
            if not doi: continue
            parts=x.get("published",{}).get("date-parts",[[]])[0]
            date="-".join(str(a).zfill(2) for a in parts)
            out.append(row("Crossref",doi,title,(x.get("container-title") or [x.get("type","Publication metadata")])[0],"https://doi.org/"+urllib.parse.quote(doi,safe="/"),date))
    elif kind=="gbif":
        data=fetch("https://api.gbif.org/v1/species/search",{"rank":"SPECIES","highertaxon_key":query,"limit":limit,"status":"ACCEPTED", **({"q":keyword} if keyword else {})})
        for x in data.get("results",[]):
            key=x.get("key");title=x.get("scientificName") or x.get("canonicalName")
            if not key or not title: continue
            detail=" • ".join(str(x[k]) for k in ("kingdom","class","order","family") if x.get(k))
            out.append(row("GBIF",key,title,detail,"https://www.gbif.org/species/"+str(key)))
    elif kind=="rss":
        root=feed_fetch("https://www.nasa.gov/news-release/feed/")
        for x in root.findall("./channel/item")[:limit]:
            link=x.findtext("link","");title=x.findtext("title","")
            if urllib.parse.urlparse(link).scheme!="https" or not title: continue
            key=hashlib.sha256(link.encode()).hexdigest()[:24]
            out.append(row("NASA",key,title,"NASA news release — open source for full story.",link,x.findtext("pubDate","")))
    else:
        data=fetch("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_week.geojson")
        for x in sorted(data.get("features",[]),key=lambda a:a.get("properties",{}).get("time") or 0,reverse=True)[:limit]:
            p=x["properties"];date=dt.datetime.fromtimestamp((p.get("time") or 0)/1000,dt.timezone.utc).isoformat()[:16]
            out.append(row("USGS",x["id"],p.get("title"),f"Magnitude {p.get('mag','unknown')} • {p.get('place','')}", "https://earthquake.usgs.gov/earthquakes/eventpage/"+urllib.parse.quote(x["id"],safe=""),date))
    return list({r["id"]:r for r in out}.values())[:limit]
def db():
    DATA.mkdir(parents=True,exist_ok=True,mode=0o700)
    c=sqlite3.connect(DATA/"treasures.sqlite3",timeout=10)
    c.execute("CREATE TABLE IF NOT EXISTS treasures(id TEXT PRIMARY KEY, record TEXT NOT NULL)")
    return c
def vault():
    with db() as c: return [json.loads(t[0]) for t in c.execute("SELECT record FROM treasures ORDER BY rowid DESC")]
def save(items):
    with db() as c: c.executemany("INSERT OR REPLACE INTO treasures VALUES(?,?)",[(r["id"],json.dumps(r,ensure_ascii=False)) for r in items])
def remove(ids):
    with db() as c: c.executemany("DELETE FROM treasures WHERE id=?",[(i,) for i in ids])
def export(kind,records):
    esc=html.escape
    cards=[]
    for r in records:
        url=r["url"]; link=f'<a href="{esc(url,quote=True)}">Open source ↗</a>' if urllib.parse.urlparse(url).scheme=="https" else "Fictional sample"
        cards.append(f'<article><small>{esc(r["source"])} · {esc(r["date"])}</small><h2>{esc(r["title"])}</h2><p>{esc(r["detail"])}</p>{link}</article>')
    label="SCIENCE MAGAZINE" if kind=="magazine" else "SPECIMEN CATALOG"
    cover=""
    extra="article{padding:14px}main{grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}"
    if kind=="magazine":
        cover='<img class="cover" alt="Fictional neon spore artwork" src="data:image/png;base64,'+base64.b64encode((ROOT/"assets/culture.png").read_bytes()).decode()+'">'
        extra=".cover{width:100%;display:block;margin:0 0 20px;border:1px solid #744c86}article:first-child{grid-column:1/-1;background:linear-gradient(110deg,#182d17,#38133b);padding:32px}article:first-child h2{font-size:2em}header{border-bottom:none}"

    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PARASITICA | {label}</title><style>body{{background:#080b0c;color:#e2f3e7;font:16px/1.65 system-ui;margin:0 auto;max-width:1100px;padding:35px}}header{{padding:32px;background:linear-gradient(120deg,#132d17,#37143b);border:1px solid #91ff42}}h1{{color:#aaff4c;letter-spacing:.08em}}main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(275px,1fr));gap:16px}}article{{border:1px solid #485746;padding:22px;background:#101811;break-inside:avoid}}small{{color:#ed78e4}}a{{color:#83ff9a}}article h2{{color:#b2ff48}}article p{{color:#c4edcc}}h2{{font-size:1.3em}}@media print{{body,article,header{{background:white;color:black}}h1,a,small{{color:black}}}}{extra}</style><header><small>GLITCHBYTE PHANTOM LABS</small><h1>PARASITICA // {label}</h1><p>{len(records)} selected discoveries · {dt.date.today()} · Source links retained</p></header>{cover}<main>{"".join(cards)}</main><footer>Every specimen tells a story. Fictional samples are marked DEMO.</footer></html>'''
RECENT={}; LOCK=threading.Lock()
class Handler(BaseHTTPRequestHandler):
    def send(self,code,data,mime="application/json"):
        if isinstance(data,dict) or isinstance(data,list): data=json.dumps(data,ensure_ascii=False).encode()
        elif isinstance(data,str): data=data.encode()
        self.send_response(code);self.send_header("Content-Type",mime);self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
    def do_GET(self):
        path=urllib.parse.urlparse(self.path).path
        if path=="/api/config": return self.send(200,{"topics":TOPICS,"recipes":RECIPES})
        if path=="/api/vault": return self.send(200,vault())
        assets={"/":("cockpit.html","text/html; charset=utf-8"),"/assets/culture.png":("assets/culture.png","image/png")}
        if path in assets:
            f,mime=assets[path];return self.send(200,(ROOT/f).read_bytes(),mime)
        self.send(404,{"error":"Not found"})
    def do_POST(self):
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 0<size<=65536: raise ValueError("Invalid request size.")
            b=json.loads(self.rfile.read(size));path=self.path
            if path=="/api/search":
                requested=int(b["limit"])
                if requested not in (50,75,100):raise ValueError("Choose a supported batch size.")
                with LOCK:
                    if b.get("more"):
                        if b.get("session")!=STUDY_PAGING.get("session") or b["topic"]!=STUDY_PAGING.get("topic") or not STUDY_PAGING.get("more"):
                            raise ValueError("Search session ended; start a new search.")
                        rs,more=next(STUDY_PAGING["iterator"],([],False))
                    else:
                        spec=next((t for t in TOPICS if t[0]==b["topic"]),None)
                        if spec is None:raise ValueError("Choose a topic.")
                        STUDY_PAGING.clear()
                        STUDY_PAGING.update(session=str(time.time_ns()),topic=b["topic"],more=False)
                        if spec[1] in SCIENCE_EXAMPLES:
                            iterator=source_pages(spec,str(b.get("keyword","")),requested)
                            STUDY_PAGING["iterator"]=iterator
                            rs,more=next(iterator,([],False))
                        else:
                            rs,more=search(b["topic"],requested,False),False
                        RECENT.clear()
                    STUDY_PAGING["more"]=more
                    RECENT.update({r["id"]:r for r in rs})
                    session=STUDY_PAGING["session"]
                return self.send(200,{"records":rs,"requested":requested,"demo":False,"more":more,"session":session})
            if path=="/api/save":
                with LOCK: items=[RECENT[i] for i in b["ids"] if i in RECENT]
                save(items);return self.send(200,{"saved":len(items)})
            if path=="/api/remove": remove(b["ids"]);return self.send(200,{"ok":True})
            if path=="/api/export":
                kind=b["kind"]
                if kind not in ("catalog","magazine"): raise ValueError("Unknown export.")
                selected=set(b.get("ids",[]));return self.send(200,{"html":export(kind,[r for r in vault() if r["id"] in selected])})
            return self.send(404,{"error":"Not found"})
        except Exception as e: return self.send(400,{"error":f"{type(e).__name__}: {str(e)[:240]}"})
    def log_message(self,*a): pass
def pick_records(records, prompt):
    if not records:
        print("No records available.");return []
    for i,r in enumerate(records,1):print(culture_tint(f"{i:3}.", 201), culture_tint(r["title"], 154), culture_tint("| " + r["source"], 220))
    raw=input(prompt).strip()
    if not raw:return []
    try: nums={int(v.strip()) for v in raw.split(",")}
    except ValueError: print("Invalid number.");return []
    if not all(1<=i<=len(records) for i in nums):print("Number outside list.");return []
    return [r for i,r in enumerate(records,1) if i in nums]

def culture_tint(value, color):
    if sys.stdout.isatty() and not os.environ.get("NO_COLOR"):
        return f"\033[38;5;{color}m{value}\033[0m"
    return str(value)

def open_live_discovery_html(records, curated=False):
    import tempfile
    import subprocess
    folder = Path(tempfile.mkdtemp(prefix="parasitica-live-"))
    file = folder / "PARASITICA-LIVE-RESULTS.html"
    document = export("magazine", records).replace("SCIENCE MAGAZINE", "SPECIALIST READING COLLECTION" if curated else "LIVE DISCOVERY RESULTS").replace("selected discoveries", "curated readings" if curated else "live discoveries")
    file.write_text(document, encoding="utf-8")
    print(culture_tint(str(file), 201))
    try:
        subprocess.Popen(["firefox", file.as_uri()])
    except OSError:
        print("Open the printed HTML file manually.")

OPEN_RED_EXTRA = [('Mail & Guardian', 'red-mg', 'Red October international reporting', 'Historical journalism on public disclosure and institutional impact.', 'https://mg.co.za/news/tech/2013-01-21-kaspersky-releases-red-october-report/', '2013-01-21'), ('OHCHR', 'red-ohchr', 'Human rights and digital privacy', 'General human-rights background on the importance of private information.', 'https://www.ohchr.org/Documents/Publications/HRT_2_0_EN.pdf#page=63', ''), ('Computer History Museum', 'red-chm', 'Internet history timeline', 'Background reading on the development of networked computing.', 'https://www.computerhistory.org/internethistory/', ''), ('Computer History Museum', 'chm-timeline', 'Computing culture and inventions', 'A museum collection of people, ideas and technological milestones.', 'https://computerhistory.org/timelines/', ''), ('Computer History Museum', 'chm-web', 'Networking and Web history', 'Historical context for connected computers and the evolution of communication.', 'https://www.computerhistory.org/timeline/networking-the-web/', ''), ('CERN', 'cern-web', 'Birth of the World Wide Web', 'An institutional history of the Web and scientific information sharing.', 'https://home.cern/science/computing/the-birth-of-the-web/', ''), ('UNESCO', 'unesco-literacy', 'Media and information literacy', 'An introduction to critically evaluating information, bias and digital citizenship.', 'https://www.unesco.org/en/query-list/m/media-and-information-literacy', ''), ('CBS News', 'red-cbs', 'Red October public disclosure', 'Contemporary reporting on a historical cyber-espionage campaign and its societal impact.', 'https://www.cbsnews.com/news/kaspersky-labs-finds-red-october-cyber-espionage-malware/', '2013-01-14'), ('European Parliament', 'red-eu', 'Red October in parliamentary records', 'A historical record of institutional discussion and response.', 'https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=oj%3AJOC_2013_372_E_0001_01', '2013'), ('Foreign Policy', 'red-fp', 'Red October and attribution uncertainty', 'Historical reporting and commentary. Distinguish claims from established evidence.', 'https://foreignpolicy.com/2013/01/17/hunting-red-october-who-done-it/', '2013')]
OPEN_BIO_EXTRA = [('WHO', 'who-history', 'History of international public health', 'An institutional timeline of global public-health cooperation.', 'https://www.who.int/about/history/', ''), ('WHO', 'who-constitution', 'Foundations of international health cooperation', 'Historical institutional mandate and human-rights principles.', 'https://www.who.int/about/governance/constitution/', ''), ('WHO', 'who-rights', 'Health and human rights', 'Public policy and health equity reading, not individual medical advice.', 'https://www.who.int/news-room/fact-sheets/detail/human-rights-and-health', ''), ('UNESCO', 'science-ethics', 'Ethics of science and technology', 'An overview of international reflection on scientific responsibilities and bioethics.', 'https://www.unesco.org/en/ethics-science-technology?hub=387', ''), ('UNESCO', 'unesco-bio', 'Bioethics and human rights', 'Core educational principles including dignity, consent and responsibility in science.', 'https://www.unesco.org/en/legal-affairs/universal-declaration-bioethics-and-human-rights', '2005')]

STUDY_PAGING={}
def combined_readings(*groups):
    return list({r[4]:r for group in groups for r in group}.values())

RED_STUDY = combined_readings(SPECIALIST_READINGS["redhistory"],SPECIALIST_READINGS["redimpact"],SPECIALIST_READINGS["redethics"],OPEN_RED_EXTRA, *[SPECIALIST_READINGS["culture_red_"+str(i)] for i in range(1,15)])
BIO_STUDY = combined_readings(SPECIALIST_READINGS["warhistory"],SPECIALIST_READINGS["wardisarm"],SPECIALIST_READINGS["warethics"],OPEN_BIO_EXTRA)
SPECIALIST_READINGS["redarchive"]=RED_STUDY
SPECIALIST_READINGS["bioarchive"]=BIO_STUDY

HISTORY_INTROS = {
    "BIOWAR HISTORY": "Explore treaty history, secret research programs and the people who challenged abuses of consent.",
    "RED OCTOBER": "Explore hacker crews, competitions, internet mysteries and the evidence behind public reports.",
}

SCIENCE_EXAMPLES = {
    "BIOWAR HISTORY": "MKUltra, Church Committee, bioethics, Geneva Protocol, informed consent",
    "RED OCTOBER": "Cicada 3301, hacker culture, Chaos Computer Club, lost media, hacks2025",
    "BIOCULTURE": "Jellyfish, Starfish, Hydrothermal vent ecology, Deep-sea fish, Marine plankton",
    "MYCELIUM": "Bioluminescent fungi, Mycorrhizal networks, Fungal taxonomy, Lichens and symbiosis, Fungal decomposition",
    "GENOME": "Natural selection, Genetic diversity, Population ecology, Coevolution, Ecological succession",
    "BIOSPHERE": "Plate tectonics, Rock cycle, Mountain formation, Ocean trenches, Sedimentary rocks",
    "PULSE": "Mars geology, Saturn rings, Jupiter atmosphere, Lunar geology, Planet formation",
    "ARCHIVE": "Trilobites, Ammonites, Dinosaur fossils, Amber fossils, Meteorites",
    "BIOWORLD": "Freshwater ecosystems, Desert ecology, Wetlands, Tropical biodiversity",
    "BIOHEALTH": "Circulatory system, Respiratory system, Skeletal system, Digestive system",
    "BIOCOMPUTE": "History of programming languages, History of personal computers, Data visualization, Digital libraries",
    "XENOCULTURE": "Europa, Enceladus, Titan, Habitable zones, Planetary atmospheres",
    "NEUROCULTURE": "Attention and cognition, Visual perception, Auditory perception, Neuroplasticity, Spatial memory",
    "CRYOCULTURE": "Sea ice, Antarctic ecosystems, Arctic food webs, Polar animal adaptations, Ice sheets"
}
def source_pages(spec, keyword="", size=50, fetch=None, feed_fetch=None):
    """Manual, bounded requests, no app-imposed total count for science providers."""
    if size not in (50,75,100):raise ValueError("Choose 50, 75 or 100 per batch.")
    fetch=fetch or get_json
    feed_fetch=feed_fetch or get_feed
    _,chamber,label,kind,query=spec
    keyword=keyword.strip()
    if chamber in HISTORY_INTROS and keyword.casefold()=="all":
        archive=next(t for t in TOPICS if t[1]==chamber and t[3]=="reading")
        yield search(archive[0],size),False
        return
    if chamber=="RED OCTOBER" and keyword.casefold()=="hacks2025":
        keyword="2025 cyberattacks"
    if keyword and (len(keyword)>80 or not all(c.isalnum() or c in " -'" for c in keyword)):
        raise ValueError("Use a short, plain science keyword.")
    if keyword and kind=="wiki":query=keyword
    elif keyword and kind=="crossref":query=keyword+" "+("planetary science astronomy" if chamber=="PULSE" else "ecology biodiversity evolution")
    seen=set()
    def unique(items):
        out=[]
        for r in items:
            if r["id"] not in seen:
                seen.add(r["id"]);out.append(r)
        return out
    if kind=="wiki":
        params={"action":"query","list":"search","srsearch":query,"srnamespace":0,"format":"json","formatversion":2}
        continuation={}
        while True:
            batch=[];more=True
            while len(batch)<size and more:
                request={**params,**continuation,"srlimit":min(50,size-len(batch))}
                data=fetch("https://en.wikipedia.org/w/api.php",request)
                rows=data.get("query",{}).get("search",[])
                batch+=unique([row("Wikipedia",x["pageid"],x["title"],x.get("snippet"),"https://en.wikipedia.org/?curid="+str(x["pageid"])) for x in rows])
                nxt=data.get("continue")
                more=bool(nxt and nxt!=continuation and rows)
                continuation=nxt or {}
            if batch:yield batch,more
            if not more or not batch:return
    elif kind=="crossref":
        cursor="*"
        while True:
            data=fetch("https://api.crossref.org/works",{"query.bibliographic":query,"rows":size,"cursor":cursor,"filter":"type:journal-article","select":"DOI,title,container-title,published,type"})
            message=data.get("message",{});items=message.get("items",[]);batch=[]
            for x in items:
                doi=x.get("DOI","")
                if not doi:continue
                date="-".join(str(a).zfill(2) for a in x.get("published",{}).get("date-parts",[[]])[0])
                batch.append(row("Crossref",doi,(x.get("title") or ["Untitled"])[0],(x.get("container-title") or ["Publication metadata"])[0],"https://doi.org/"+urllib.parse.quote(doi,safe="/"),date))
            batch=unique(batch)
            nxt=message.get("next-cursor")
            more=bool(nxt and len(items)==size and batch)
            if batch:yield batch,more
            if not more:return
            cursor=nxt
    elif kind=="gbif":
        offset=0
        while True:
            data=fetch("https://api.gbif.org/v1/species/search",{"rank":"SPECIES","highertaxon_key":query,"limit":size,"offset":offset,"status":"ACCEPTED",**({"q":keyword} if keyword else {})})
            items=data.get("results",[]);batch=[]
            for x in items:
                key=x.get("key");title=x.get("scientificName") or x.get("canonicalName")
                if not key or not title:continue
                detail=" • ".join(str(x[k]) for k in ("kingdom","class","order","family") if x.get(k))
                batch.append(row("GBIF",key,title,detail,"https://www.gbif.org/species/"+str(key)))
            batch=unique(batch);more=bool(items and batch and not data.get("endOfRecords",len(items)<size))
            if batch:yield batch,more
            if not more:return
            offset+=len(items)
    elif kind=="rss" or kind=="usgs":
        out=[]
        if kind=="rss":
            document=feed_fetch("https://www.nasa.gov/news-release/feed/")
            for x in document.findall("./channel/item"):
                link=x.findtext("link","");title=x.findtext("title","")
                if urllib.parse.urlparse(link).scheme!="https" or not title:continue
                out.append(row("NASA",hashlib.sha256(link.encode()).hexdigest()[:24],title,"NASA news release — open original source.",link,x.findtext("pubDate","")))
        else:
            data=fetch("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_week.geojson")
            for x in sorted(data.get("features",[]),key=lambda a:a.get("properties",{}).get("time") or 0,reverse=True):
                p=x["properties"];date=dt.datetime.fromtimestamp((p.get("time") or 0)/1000,dt.timezone.utc).isoformat()[:16]
                out.append(row("USGS",x["id"],p.get("title"),f"Magnitude {p.get('mag','unknown')} • {p.get('place','')}", "https://earthquake.usgs.gov/earthquakes/eventpage/"+urllib.parse.quote(x["id"],safe=""),date))
        out=unique(out)
        for i in range(0,len(out),size):yield out[i:i+size],i+size<len(out)
    else:
        # All reading collections and computing subjects remain educational.
        yield search(spec[0],size,False,keyword=keyword),False

def show_study_rows(records, offset=0):
    for i,r in enumerate(records,offset+1):
        print(culture_tint(f"{i:3}.",201),culture_tint(r["title"],154),culture_tint("| "+r["source"],220))
        print("    ",culture_tint(r["detail"],121))
        print("    ",culture_tint(r["url"],82))

def finish_study(records,curated=False):
    if not records:return
    if input(culture_tint("View all these results in HTML? [Y/n]: ",118)).strip().lower() in ("","y","yes"):
        try:open_live_discovery_html(records,curated)
        except OSError as err:print("HTML view unavailable:",err)
    while True:
        raw=input(culture_tint("Save all or numbers (1,2,3) / Enter skips: ",154)).strip()
        if not raw:return
        if raw.casefold()=="all":
            save(records)
            print(f"Saved {len(records)} records.")
            return
        try:
            nums={int(x.strip()) for x in raw.split(",")}
            if not all(1<=n<=len(records) for n in nums):raise ValueError()
        except ValueError:print("Invalid selection. Try again.");continue
        save([r for i,r in enumerate(records,1) if i in nums]);print(f"Saved {len(nums)} records.");return

def terminal(chamber=None):
    try:
        topics=[t for t in TOPICS if chamber is None or t[1]==chamber]
        print(culture_tint(f"\n{chamber or 'DISCOVERY'} // STUDY SEARCH",154))
        if chamber in HISTORY_INTROS:
            print(HISTORY_INTROS[chamber])
            print("Enter one topic number or a keyword for Wikipedia. ? repeats topics. all opens curated links.")
        else:
            print("HOW TO USE: type a keyword or ? to see suggested topics.")
        print("Examples: "+SCIENCE_EXAMPLES.get(chamber,"computer history, bioinformatics, algorithms, artificial life"))
        print("Choose a batch size. Request more results when offered, then view HTML or save selected numbers.")
        print("0 returns to the dashboard.")
        for i,t in enumerate(topics,1):print(culture_tint(f"{i:02d}.",201),culture_tint(t[2],154))
        entry=input(culture_tint("Search (? topics, 0 return): ",201)).strip()
        while entry=="?":
            for i,t in enumerate(topics,1):print(culture_tint(f"{i:02d}.",201),culture_tint(t[2],154))
            entry=input("Topic number or keyword: ").strip()
        if entry in ("0",""):return
        word=""
        if chamber in HISTORY_INTROS and entry.casefold()=="all":
            spec=next(t for t in topics if t[3]=="reading")
        elif entry.isdigit():
            index=int(entry)-1
            if not 0<=index<len(topics):raise ValueError("Choose a displayed topic.")
            spec=topics[index]
        elif chamber=="BIOCOMPUTE":
            # Named educational computing topics only; no operational search.
            aliases={"computers":"computehistory","computer history":"computehistory","history of computing":"computehistory","bioinformatics":"computebio","computational biology":"computebio","algorithms":"computedata","data and algorithms":"computedata","artificial life":"computeart","cellular automata":"computeart","computer virus history":"computevirus","virus history":"computevirus","accessible computing":"computeaccess","digital preservation":"computeaccess"}
            key=aliases.get(entry.casefold())
            spec=next((t for t in topics if t[0]==key or t[2].casefold()==entry.casefold()),None)
            if not spec:print("Use ? for the educational computing subjects.");return
        elif chamber=="PULSE" and entry.casefold() in ("news","nasa news","nasa news releases"):
            spec=next(t for t in topics if t[0]=="nasa")
        elif chamber=="BIOSPHERE" and entry.casefold() in ("earthquakes","recent earthquakes"):
            spec=next(t for t in topics if t[0]=="quakes")
        else:
            spec=next((t for t in topics if t[2].casefold()==entry.casefold()),None)
            if not spec:spec=next((t for t in topics if t[3] in ("wiki","crossref")),topics[0]);word=entry
        if spec[1] in HISTORY_INTROS and spec[3]=="reading":
            records=search(spec[0])
            print(f"CURATED LIBRARY // {len(records)} linked readings")
            show_study_rows(records)
            return finish_study(records,curated=True)
        size=int(input(culture_tint("Results per batch (50/75/100) [50]: ",220)) or "50")
        if size not in (50,75,100):raise ValueError("Choose 50, 75 or 100.")
        records=[]
        if chamber=="BIOCOMPUTE":
            batch=search(spec[0],size,False);show_study_rows(batch);records.extend(batch)
            print(f"{len(records)} educational results returned.")
        else:
            for batch,more in source_pages(spec,word,size):
                show_study_rows(batch,len(records));records.extend(batch)
                print(culture_tint(f"TOTAL DISCOVERIES // {len(records)}",154))
                if not more:print("End of available results from this source.");break
                if input(culture_tint("Load more results? [y/N]: ",201)).strip().lower() not in ("y","yes"):break
        if records:finish_study(records)
        else:print("No results from the selected source.")
    except (KeyboardInterrupt,EOFError):return
    except Exception as err:print("Study search unavailable:",err)

def simulation():
    print('HOW TO USE: S advances the mathematical grid; R reseeds; 0 returns.')
    width,height=38,16
    grid={(x,y) for y in range(height) for x in range(width) if random.random()<.23}
    generation=0
    while True:
        print(f"\nMUTATION // abstract cellular automaton / generation {generation} / {len(grid)} cells")
        for y in range(height):print("".join("█" if (x,y) in grid else "·" for x in range(width)))
        try: action=input("[S]tep [R]eseed [0] Return: ").strip().lower()
        except (EOFError,KeyboardInterrupt):return
        if action in ("0",""):return
        if action=="r":grid={(x,y) for y in range(height) for x in range(width) if random.random()<.23};generation=0
        elif action=="s":
            nxt=set()
            for y in range(height):
                for x in range(width):
                    n=sum((x+dx,y+dy) in grid for dy in (-1,0,1) for dx in (-1,0,1) if dx or dy)
                    if n==3 or (n==2 and (x,y) in grid):nxt.add((x,y))
            grid=nxt;generation+=1

def treasure_reader(records):
    """Build an offline reading snapshot; do not alter the collection."""
    import subprocess
    esc=html.escape
    entries=[]
    for i,r in enumerate(records,1):
        title=esc(str(r.get("title","Untitled")))
        source=esc(str(r.get("source","Unknown source")))
        date=esc(str(r.get("date","")))
        detail=esc(str(r.get("detail","")))
        url=str(r.get("url",""))
        parsed=urllib.parse.urlparse(url)
        link=(f'<a href="{esc(url,quote=True)}" target="_blank" rel="noopener noreferrer">Read original article ↗</a><p class="url">{esc(url)}</p>'
              if parsed.scheme=="https" and parsed.netloc else '<p class="muted">No live article link (practice sample or unavailable link).</p>')
        entries.append(f'<article data-source="{source}"><div class="meta">{i:02d} · {source} {date}</div><h2>{title}</h2><details><summary>Read specimen notes</summary><p>{detail}</p></details>{link}</article>')
    body=''.join(entries)
    wallpaper=ROOT/"assets"/"culture.png"
    backdrop="data:image/png;base64,"+base64.b64encode(wallpaper.read_bytes()).decode("ascii") if wallpaper.is_file() else ""
    page="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PARASITICA | Treasure Reader</title><style>
:root{--accent:#b8ff57;--panel:.88;--scale:18px;--glow:0 0 18px #aaff3325;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:#090b12;color:#edf5e8;font:var(--scale)/1.65 system-ui,sans-serif}body:before{content:"";position:fixed;inset:0;background:linear-gradient(#090b1270,#090b12b0),url('"""+backdrop+"""') center/cover;z-index:-1}main{max-width:1180px;margin:auto;padding:30px 20px}header,nav,article{background:rgba(12,16,24,var(--panel));border:1px solid #647b5966;border-radius:14px;padding:24px;box-shadow:var(--glow)}header{border-top:4px solid var(--accent)}h1{font-size:clamp(2rem,5vw,3.5rem);line-height:1.1;color:var(--accent);margin:.3em 0}h2{font-size:1.3em;line-height:1.3;margin:.4em 0;color:var(--accent)}.brand,.meta{font: bold .78em monospace;letter-spacing:.08em;color:#c7a7ff}.muted,.url{font-size:.85em;color:#c1c9d0}.url{overflow-wrap:anywhere}a{color:var(--accent)}nav{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin:18px 0}label{font-size:.8em;display:grid;gap:4px}input,select,button{font:inherit;background:#151c27;color:#edf5e8;border:1px solid #647b59;border-radius:7px;padding:8px;max-width:100%}button{cursor:pointer}input[type=search]{flex:1;min-width:180px}input[type=range]{accent-color:var(--accent);width:110px}#collection{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:16px;align-items:start}article{border-left:3px solid var(--accent);overflow-wrap:anywhere}article[hidden]{display:none}details summary{cursor:pointer;color:#c7a7ff}.compact article{padding:12px}.compact #collection{grid-template-columns:1fr}@media print{body{background:white;color:black}body:before,nav{display:none}header,article{background:white;color:black;box-shadow:none}h1,h2,a,.meta,.muted,.url{color:black}#collection{display:block}article{break-inside:avoid}}
</style></head><body><main><header><div class="brand">GLITCHBYTE PHANTOM LABS / SPECIMEN ARCHIVE</div><h1>PARASITICA · Treasure Reader</h1><p id="count">"""+str(len(records))+""" saved discoveries</p><p class="muted">"""+str(dt.date.today())+""" · Offline reading snapshot. DEMO entries are fictional practice samples.</p></header>
<nav aria-label="Reader controls"><input id="find" type="search" placeholder="Search your specimens" aria-label="Search specimens"><label>Source<select id="source"><option value="">All sources</option></select></label><label>Palette<select id="palette"><option value="#b8ff57">Toxic green</option><option value="#d2a0ff">Ultraviolet</option><option value="#69e9ff">Cyan</option><option value="#ff83c9">Hot pink</option></select></label><label>Text size<input id="zoom" type="range" min="14" max="26" value="18"></label><label>Panel opacity<input id="opacity" type="range" min="65" max="100" value="88"></label><button id="compact">Compact</button><button id="glow">Glow</button><button id="expand">Expand all</button><button id="reset">Reset</button></nav><section id="collection">"""+body+"""</section></main><script>
const by=id=>document.getElementById(id), cards=[...document.querySelectorAll('article')], root=document.documentElement;
const sources=[...new Set(cards.map(c=>c.dataset.source))].sort();for(const s of sources){const o=document.createElement('option');o.value=s;o.textContent=s;by('source').append(o)}
function filter(){let n=0;const q=by('find').value.toLowerCase();for(const c of cards){c.hidden=!(c.textContent.toLowerCase().includes(q)&&(!by('source').value||c.dataset.source===by('source').value));if(!c.hidden)n++}by('count').textContent=n+' / '+cards.length+' saved discoveries'}
function style(){root.style.setProperty('--accent',by('palette').value);root.style.setProperty('--scale',by('zoom').value+'px');root.style.setProperty('--panel',by('opacity').value/100)}
by('find').oninput=filter;by('source').onchange=filter;for(const id of ['palette','zoom','opacity'])by(id).oninput=style;
by('compact').onclick=()=>document.body.classList.toggle('compact');let glow=true;by('glow').onclick=()=>{glow=!glow;root.style.setProperty('--glow',glow?'0 0 18px #aaff3325':'none')};let expanded=false;by('expand').onclick=()=>{expanded=!expanded;document.querySelectorAll('details').forEach(d=>d.open=expanded);by('expand').textContent=expanded?'Collapse all':'Expand all'};
by('reset').onclick=()=>{by('find').value='';by('source').value='';by('palette').selectedIndex=0;by('zoom').value=18;by('opacity').value=88;document.body.classList.remove('compact');glow=true;root.style.removeProperty('--glow');expanded=false;document.querySelectorAll('details').forEach(d=>d.open=false);by('expand').textContent='Expand all';style();filter()};filter();
</script></body></html>"""
    folder=DATA/"exports";folder.mkdir(parents=True,exist_ok=True)
    file=folder/"treasure-reader.html"
    # Keep the reading snapshot private locally by default.
    fd=os.open(file,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as stream:stream.write(page)
    print(file)
    try:subprocess.Popen(["firefox",file.as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
    except OSError:print("Open the HTML file manually in your preferred browser.")
    return file

def terminal_vault():
    print('HOW TO USE: Review saved articles and source links. Enter y only to select items for removal; confirm separately.')
    records=vault()
    if not records:print("Treasure vault is empty.");return
    import textwrap
    for i,r in enumerate(records,1):
        print(culture_tint(f"{i:3}.", 201), culture_tint(r["source"], 220), culture_tint(r["title"], 154))
        detail=" ".join(str(r.get("detail") or "No saved description available.").split())
        for line in textwrap.wrap(detail,width=76):
            print("     "+line)
        print("     "+culture_tint(r.get("url") or "No live source link.",82))
        print()
    if input("View all saved articles in Firefox? [Y/n]: ").strip().lower() in ("","y","yes"):
        treasure_reader(records)
    if input("Remove selected treasures? [y/N]: ").strip().lower()=="y":
        items=pick_records(records,"Numbers to remove (Enter skips): ")
        if items and input(f"Confirm removal of {len(items)} records? [y/N]: ").strip().lower()=="y":
            remove([r["id"] for r in items]);print("Selected records removed.")
def terminal_export(kind=None):
    print('HOW TO USE: Choose Catalog or Magazine, then enter saved article numbers. Open the generated HTML in Firefox.')
    if kind is None:
        kind={"1":"catalog","2":"magazine"}.get(input("1 Catalog / 2 Magazine / 0 Return: ").strip())
    if not kind:return
    records=vault();items=pick_records(records,"Export selected numbers (Enter skips): ")
    if not items:return
    folder=DATA/"exports";folder.mkdir(parents=True,exist_ok=True)
    file=folder/f"{kind}-{time.time_ns()}.html";file.write_text(export(kind,items),encoding="utf-8");print(file)
def main():
    p=argparse.ArgumentParser();p.add_argument("mode",choices=["serve","search","recipes","vault","catalog","magazine","simulation","biopress","doctor"]);p.add_argument("--port",type=int,default=8776);p.add_argument("--chamber");a=p.parse_args()
    if a.mode=="serve":
        print("HOW TO USE: Keep this terminal open while using the cockpit. 0 + Enter or Ctrl+C closes it and returns to the menu.",flush=True)
        s=ThreadingHTTPServer(("127.0.0.1",a.port),Handler);print(f"PARASITICA // BIOHAZARD CULTURE\nOpen manually: http://127.0.0.1:{s.server_port}/\n0 + Enter or Ctrl+C closes the cockpit.",flush=True)
        if sys.stdin.isatty():
            if input("Open Firefox? [Y/n]: ").strip().lower() in ("", "y", "yes"):
                import subprocess
                subprocess.Popen(["firefox", f"http://127.0.0.1:{s.server_port}/"])
        # PARASITICA_COCKPIT_RETURN: handle the existing local server while waiting for operator input.
        import select
        s.timeout=0.25
        print("Type 0 and press Enter to return to the study deck, or press Ctrl+C.",flush=True)
        try:
            if sys.stdin.isatty():
                while True:
                    ready,_,_=select.select([sys.stdin],[],[],0)
                    if ready:
                        command=sys.stdin.readline()
                        if not command or command.strip()=="0":
                            break
                        print("Enter 0 to return, or leave this terminal open while studying.",flush=True)
                    s.handle_request()
            else:
                s.serve_forever()
        except KeyboardInterrupt:pass
        finally:s.server_close()
    elif a.mode=="search":terminal(a.chamber)
    elif a.mode=="recipes":
        print("HOW TO USE: Each recipe names its chamber and a reading activity. Return to the numbered menu to try it, or open Recipe Lab in the HTML cockpit.")
        for n,title,_,desc in RECIPES: print(f"{n} {title}\n   {desc}")
    elif a.mode=="vault":terminal_vault()
    elif a.mode=="simulation":simulation()
    elif a.mode=="doctor":
        print("HOW TO USE: Read the displayed application version and local paths. No source check is made.")
        print(f"PARASITICA // BIOHAZARD CULTURE v1.1.0\nPython {sys.version.split()[0]}\nApplication: {ROOT}\nCollections: {DATA}\nSources: Wikipedia, Crossref, USGS, GBIF species taxonomy, NASA news\nNo source connection made by Lab Doctor.")
    else:terminal_export(None if a.mode=="biopress" else a.mode)
if __name__=="__main__": main()
