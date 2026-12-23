
# ============================================================
# WAYFINDER - EXPANDED TRAVEL DATABASE
# 32 destinations + 112 tourist attractions
# ============================================================

# Destination format:
# (name, country, description, climate, best_months,
#  cost_tier, interests, latitude, longitude)

DESTINATIONS = [

    # Original destinations
    ("Jaipur", "India", "The Pink City: forts, palaces and bazaars.",
     "hot", [10, 11, 12, 1, 2, 3], 1,
     "heritage,shopping,food,culture", 26.9124, 75.7873),

    ("Kyoto", "Japan", "Temples, tea houses and bamboo groves.",
     "temperate", [3, 4, 5, 10, 11], 3,
     "heritage,culture,spirituality,food,nature", 35.0116, 135.7681),

    ("Lisbon", "Portugal", "Hilltop viewpoints, trams and seafood.",
     "mild", [4, 5, 6, 9, 10], 2,
     "heritage,food,nightlife,culture", 38.7223, -9.1393),

    ("Ubud, Bali", "Indonesia", "Rice terraces, temples and surf nearby.",
     "tropical", [4, 5, 6, 7, 8, 9], 1,
     "nature,spirituality,beaches,adventure,culture", -8.5069, 115.2625),

    # India
    ("Hyderabad", "India", "Historic forts, famous biryani and modern city life.",
     "hot", [10, 11, 12, 1, 2], 1,
     "heritage,food,shopping,culture", 17.3850, 78.4867),

    ("Goa", "India", "Beautiful beaches, water sports and nightlife.",
     "tropical", [11, 12, 1, 2, 3], 2,
     "beaches,adventure,nightlife,food", 15.2993, 74.1240),

    ("Munnar", "India", "Green tea gardens, hills and waterfalls.",
     "mild", [9, 10, 11, 12, 1, 2, 3], 1,
     "nature,adventure", 10.0889, 77.0595),

    ("Manali", "India", "Himalayan mountains, snow and adventure sports.",
     "cold", [3, 4, 5, 6, 9, 10], 2,
     "nature,adventure", 32.2432, 77.1892),

    ("Leh Ladakh", "India", "High-altitude landscapes and mountain adventures.",
     "cold", [5, 6, 7, 8, 9], 3,
     "adventure,nature,spirituality", 34.1526, 77.5771),

    ("Varanasi", "India", "Ancient temples and spiritual riverfront experiences.",
     "hot", [10, 11, 12, 1, 2, 3], 1,
     "spirituality,heritage,culture", 25.3176, 82.9739),

    ("Agra", "India", "Home of the magnificent Taj Mahal.",
     "hot", [10, 11, 12, 1, 2, 3], 1,
     "heritage,culture", 27.1767, 78.0081),

    ("Rishikesh", "India", "Yoga, river rafting and Himalayan scenery.",
     "mild", [3, 4, 9, 10, 11], 1,
     "adventure,spirituality,nature", 30.0869, 78.2676),

    ("Hampi", "India", "Ancient ruins, stone temples and historic landscapes.",
     "hot", [10, 11, 12, 1, 2], 1,
     "heritage,culture,nature", 15.3350, 76.4600),

    ("Ooty", "India", "Mountain railway, gardens and tea plantations.",
     "mild", [3, 4, 5, 6, 9, 10], 1,
     "nature,adventure", 11.4102, 76.6950),

    # Asia
    ("Tokyo", "Japan", "Modern technology, shopping and traditional culture.",
     "temperate", [3, 4, 5, 10, 11], 3,
     "shopping,food,culture,nightlife", 35.6762, 139.6503),

    ("Bangkok", "Thailand", "Street food, temples and lively markets.",
     "tropical", [11, 12, 1, 2], 2,
     "food,shopping,nightlife,heritage", 13.7563, 100.5018),

    ("Singapore", "Singapore", "Gardens, futuristic architecture and entertainment.",
     "tropical", [2, 3, 4, 7, 8, 9], 3,
     "shopping,food,nature,culture", 1.3521, 103.8198),

    ("Hanoi", "Vietnam", "Historic streets, lakes and authentic Vietnamese food.",
     "mild", [3, 4, 10, 11], 1,
     "food,culture,heritage", 21.0285, 105.8542),

    ("Kathmandu", "Nepal", "Himalayan views, ancient temples and spirituality.",
     "mild", [3, 4, 10, 11], 1,
     "adventure,spirituality,heritage", 27.7172, 85.3240),

    ("Siem Reap", "Cambodia", "Ancient Angkor temples and Khmer culture.",
     "tropical", [11, 12, 1, 2, 3], 1,
     "heritage,culture,spirituality", 13.3671, 103.8448),

    ("Dubai", "UAE", "Luxury shopping, desert safaris and skyscrapers.",
     "hot", [11, 12, 1, 2, 3], 3,
     "shopping,adventure,food,nightlife", 25.2048, 55.2708),

    # Europe
    ("Paris", "France", "Art museums, romantic streets and iconic landmarks.",
     "mild", [4, 5, 6, 9, 10], 3,
     "culture,heritage,shopping,food", 48.8566, 2.3522),

    ("Rome", "Italy", "Ancient Roman architecture and Italian cuisine.",
     "mild", [4, 5, 6, 9, 10], 2,
     "heritage,culture,food", 41.9028, 12.4964),

    ("Barcelona", "Spain", "Beaches, architecture and vibrant nightlife.",
     "mild", [5, 6, 9, 10], 2,
     "beaches,culture,nightlife,food", 41.3874, 2.1686),

    ("Amsterdam", "Netherlands", "Canals, museums and beautiful cycling routes.",
     "mild", [4, 5, 6, 9], 3,
     "culture,nature,food", 52.3676, 4.9041),

    ("Prague", "Czech Republic", "Medieval architecture and charming old town.",
     "cold", [4, 5, 6, 9, 10], 2,
     "heritage,culture,food", 50.0755, 14.4378),

    ("Interlaken", "Switzerland", "Alpine lakes, mountains and adventure activities.",
     "cold", [5, 6, 7, 8, 9], 3,
     "adventure,nature", 46.6863, 7.8632),

    # Americas
    ("New York", "USA", "Famous landmarks, shopping and entertainment.",
     "cold", [4, 5, 6, 9, 10], 3,
     "shopping,nightlife,culture,food", 40.7128, -74.0060),

    ("Vancouver", "Canada", "Mountains, forests and beautiful coastal scenery.",
     "mild", [5, 6, 7, 8, 9], 3,
     "nature,adventure,beaches", 49.2827, -123.1207),

    ("Rio de Janeiro", "Brazil", "Tropical beaches, mountains and lively festivals.",
     "tropical", [5, 6, 7, 8, 9, 10], 2,
     "beaches,nightlife,adventure", -22.9068, -43.1729),

    # Africa
    ("Cape Town", "South Africa", "Coastal scenery, Table Mountain and wildlife.",
     "mild", [11, 12, 1, 2, 3], 2,
     "nature,beaches,adventure", -33.9249, 18.4241),

    # Middle East
    ("Istanbul", "Turkey", "Historic mosques, bazaars and diverse cuisine.",
     "mild", [4, 5, 9, 10], 2,
     "heritage,food,culture,shopping", 41.0082, 28.9784),
]


# ============================================================
# DETAILED CLIMATE TAGS
# Used by engine.py for climate-based recommendations
# ============================================================

CLIMATE_DETAILS = {

    # Original destinations
    "Jaipur": ["hot", "dry", "desert", "sunny"],
    "Kyoto": ["mild", "temperate", "humid", "seasonal"],
    "Lisbon": ["mild", "mediterranean", "coastal", "dry"],
    "Ubud, Bali": ["tropical", "humid", "rainy", "warm"],

    # India
    "Hyderabad": ["hot", "warm", "dry"],
    "Goa": ["tropical", "coastal", "humid", "rainy"],
    "Munnar": ["mild", "mountain", "cool", "humid"],
    "Manali": ["cold", "mountain", "snowy", "freezing"],
    "Leh Ladakh": ["cold", "mountain", "dry", "freezing"],
    "Varanasi": ["hot", "warm", "humid"],
    "Agra": ["hot", "dry", "warm"],
    "Rishikesh": ["mild", "mountain", "temperate"],
    "Hampi": ["hot", "dry", "warm"],
    "Ooty": ["mild", "mountain", "cool", "humid"],

    # Asia
    "Tokyo": ["temperate", "humid", "mild", "seasonal"],
    "Bangkok": ["tropical", "hot", "humid", "rainy"],
    "Singapore": ["tropical", "humid", "rainy", "coastal"],
    "Hanoi": ["mild", "humid", "temperate", "seasonal"],
    "Kathmandu": ["mild", "mountain", "temperate", "cool"],
    "Siem Reap": ["tropical", "hot", "humid", "dry"],
    "Dubai": ["hot", "dry", "desert", "sunny"],

    # Europe
    "Paris": ["mild", "temperate", "seasonal"],
    "Rome": ["mild", "mediterranean", "warm", "dry"],
    "Barcelona": ["mild", "mediterranean", "coastal", "warm"],
    "Amsterdam": ["mild", "temperate", "humid", "coastal"],
    "Prague": ["cold", "temperate", "seasonal"],
    "Interlaken": ["cold", "mountain", "snowy", "cool"],

    # Americas
    "New York": ["cold", "temperate", "humid", "seasonal"],
    "Vancouver": ["mild", "coastal", "mountain", "rainy"],
    "Rio de Janeiro": ["tropical", "hot", "humid", "coastal"],

    # Africa
    "Cape Town": ["mild", "mediterranean", "coastal", "dry"],

    # Middle East
    "Istanbul": ["mild", "temperate", "humid", "coastal"]
}


# ============================================================
# ATTRACTIONS DATABASE
#
# Format:
# (dest_index, name, description, interests, lat, lon,
#  fee_usd, best_time, hours)
#
# Original destination indexes 0-3 are preserved.
# ============================================================

ATTRACTIONS = [

    # Jaipur - 0
    (0, "Amer Fort", "Hilltop fort with mirrored halls.",
     "heritage,culture", 26.9855, 75.8513, 10, "morning", 3),
    (0, "City Palace", "Royal residence and museum.",
     "heritage,culture", 26.9258, 75.8237, 8, "morning", 2),
    (0, "Hawa Mahal", "Palace of Winds facade.",
     "heritage", 26.9239, 75.8267, 3, "morning", 1),
    (0, "Jantar Mantar", "18th-century astronomical park.",
     "heritage,culture", 26.9247, 75.8246, 3, "afternoon", 1.5),
    (0, "Nahargarh Fort", "Sunset views over the city.",
     "heritage,nature", 26.9373, 75.8155, 4, "evening", 2),
    (0, "Johari Bazaar", "Jewellery and textile market.",
     "shopping,food", 26.9184, 75.8266, 0, "evening", 2),
    (0, "Albert Hall Museum", "Indo-Saracenic museum.",
     "culture,heritage", 26.9118, 75.8195, 2, "afternoon", 1.5),

    # Kyoto - 1
    (1, "Fushimi Inari Shrine", "Thousands of vermilion torii gates.",
     "spirituality,nature,heritage", 34.9671, 135.7727, 0, "morning", 2.5),
    (1, "Kinkaku-ji", "The Golden Pavilion.",
     "heritage,culture", 35.0394, 135.7292, 4, "morning", 1.5),
    (1, "Kiyomizu-dera", "Wooden temple over the hillside.",
     "spirituality,heritage", 34.9949, 135.7850, 3, "afternoon", 2),
    (1, "Arashiyama Bamboo Grove", "Bamboo path and river walk.",
     "nature", 35.0170, 135.6713, 0, "morning", 2),
    (1, "Nishiki Market", "Five-block food market.",
     "food,shopping", 35.0050, 135.7649, 0, "afternoon", 1.5),
    (1, "Gion District", "Geisha district, lantern-lit lanes.",
     "culture,food", 35.0037, 135.7756, 0, "evening", 2),
    (1, "Nijo Castle", "Shogun castle with nightingale floors.",
     "heritage,culture", 35.0142, 135.7482, 6, "afternoon", 2),

    # Lisbon - 2
    (2, "Belem Tower", "Riverside fortress tower.",
     "heritage", 38.6916, -9.2160, 7, "morning", 1),
    (2, "Jeronimos Monastery", "Manueline masterpiece.",
     "heritage,culture", 38.6979, -9.2068, 12, "morning", 1.5),
    (2, "Alfama Walk", "Old quarter and fado bars.",
     "culture,nightlife,food", 38.7110, -9.1300, 0, "evening", 2.5),
    (2, "Sao Jorge Castle", "Moorish castle viewpoint.",
     "heritage,nature", 38.7139, -9.1334, 12, "afternoon", 2),
    (2, "LX Factory", "Creative quarter, shops and cafes.",
     "shopping,food,culture", 38.7033, -9.1789, 0, "afternoon", 2),
    (2, "Time Out Market", "Food hall of local chefs.",
     "food,nightlife", 38.7068, -9.1459, 0, "evening", 1.5),
    (2, "Senhora do Monte Viewpoint", "Best sunset panorama.",
     "nature", 38.7196, -9.1328, 0, "evening", 1),

    # Ubud Bali - 3
    (3, "Tegallalang Rice Terrace", "Iconic stepped paddies.",
     "nature,adventure", -8.4312, 115.2793, 2, "morning", 2),
    (3, "Sacred Monkey Forest", "Temple forest with macaques.",
     "nature,spirituality", -8.5188, 115.2588, 5, "morning", 1.5),
    (3, "Tirta Empul", "Holy spring water temple.",
     "spirituality,culture", -8.4153, 115.3156, 3, "morning", 2),
    (3, "Campuhan Ridge Walk", "Easy scenic ridge trail.",
     "nature,adventure", -8.5062, 115.2506, 0, "morning", 1.5),
    (3, "Ubud Palace and Market", "Dance shows and crafts.",
     "culture,shopping", -8.5069, 115.2625, 2, "evening", 2),
    (3, "Uluwatu Temple", "Clifftop temple and sunset dance.",
     "spirituality,beaches,culture", -8.8291, 115.0849, 6, "evening", 2.5),
    (3, "Seminyak Beach", "Surf and beach clubs.",
     "beaches,nightlife,adventure", -8.6913, 115.1585, 0, "afternoon", 3),

    # Hyderabad - 4
    (4, "Charminar", "Iconic historic monument and market.",
     "heritage,shopping", 17.3616, 78.4747, 2, "morning", 1.5),
    (4, "Golconda Fort", "Historic fortress with panoramic views.",
     "heritage,culture", 17.3833, 78.4011, 4, "morning", 2.5),
    (4, "Salar Jung Museum", "Museum with international collections.",
     "culture,heritage", 17.3713, 78.4804, 3, "afternoon", 2),

    # Goa - 5
    (5, "Baga Beach", "Popular beach with water activities.",
     "beaches,nightlife", 15.5553, 73.7517, 0, "afternoon", 3),
    (5, "Fort Aguada", "Historic Portuguese coastal fort.",
     "heritage,culture", 15.4923, 73.7737, 2, "morning", 1.5),
    (5, "Dudhsagar Falls", "Spectacular waterfall surrounded by forest.",
     "nature,adventure", 15.3144, 74.3143, 5, "morning", 4),

    # Munnar - 6
    (6, "Eravikulam National Park", "Mountain landscapes and Nilgiri tahr.",
     "nature", 10.1660, 77.0620, 5, "morning", 3),
    (6, "Mattupetty Dam", "Scenic lake and mountain views.",
     "nature", 10.1050, 77.1250, 1, "afternoon", 2),
    (6, "Tea Museum", "Explore the history of tea plantations.",
     "culture,nature", 10.0890, 77.0600, 2, "afternoon", 1.5),

    # Manali - 7
    (7, "Solang Valley", "Adventure sports and mountain scenery.",
     "adventure,nature", 32.3167, 77.1570, 5, "morning", 3),
    (7, "Hadimba Temple", "Ancient wooden temple in a forest.",
     "spirituality,heritage", 32.2432, 77.1887, 0, "morning", 1.5),
    (7, "Old Manali", "Cafes, mountain culture and local shopping.",
     "food,shopping,culture", 32.2570, 77.1850, 0, "evening", 2),

    # Leh Ladakh - 8
    (8, "Pangong Lake", "High-altitude lake with changing blue shades.",
     "nature", 33.7595, 78.6670, 5, "morning", 3),
    (8, "Thiksey Monastery", "Hilltop Buddhist monastery.",
     "spirituality,heritage", 34.0570, 77.6660, 3, "morning", 2),
    (8, "Shanti Stupa", "Peaceful monument with panoramic views.",
     "spirituality,nature", 34.1700, 77.5840, 0, "evening", 1.5),

    # Varanasi - 9
    (9, "Dashashwamedh Ghat", "Famous Ganga riverfront and evening ceremony.",
     "spirituality,culture", 25.3060, 83.0100, 0, "evening", 2),
    (9, "Kashi Vishwanath Temple", "Important historic Hindu temple.",
     "spirituality,heritage", 25.3109, 83.0107, 0, "morning", 2),
    (9, "Assi Ghat", "Riverside walks and cultural experiences.",
     "culture,spirituality", 25.2870, 83.0060, 0, "morning", 1.5),

    # Agra - 10
    (10, "Taj Mahal", "World-famous white marble mausoleum.",
     "heritage,culture", 27.1751, 78.0421, 15, "morning", 3),
    (10, "Agra Fort", "Historic Mughal royal fortress.",
     "heritage", 27.1795, 78.0211, 8, "afternoon", 2),
    (10, "Mehtab Bagh", "Garden with a view of the Taj Mahal.",
     "nature,heritage", 27.1797, 78.0417, 2, "evening", 1.5),

    # Rishikesh - 11
    (11, "Laxman Jhula Area", "Famous riverside suspension bridge area.",
     "heritage,culture", 30.1270, 78.3210, 0, "morning", 1.5),
    (11, "Triveni Ghat", "Popular riverfront spiritual destination.",
     "spirituality,culture", 30.1050, 78.2930, 0, "evening", 1.5),
    (11, "River Rafting Point", "Adventure rafting on the Ganges.",
     "adventure", 30.1220, 78.3300, 15, "morning", 3),

    # Hampi - 12
    (12, "Virupaksha Temple", "Ancient temple complex.",
     "heritage,spirituality", 15.3350, 76.4600, 0, "morning", 2),
    (12, "Vijaya Vittala Temple", "Historic temple famous for stone architecture.",
     "heritage,culture", 15.3480, 76.4770, 3, "morning", 2),
    (12, "Matanga Hill", "Panoramic sunrise and sunset views.",
     "nature,adventure", 15.3350, 76.4660, 0, "evening", 2),

    # Ooty - 13
    (13, "Ooty Botanical Garden", "Beautiful gardens and rare plants.",
     "nature", 11.4140, 76.7110, 2, "morning", 2),
    (13, "Ooty Lake", "Boating and lakeside activities.",
     "nature,adventure", 11.4030, 76.6930, 2, "afternoon", 2),
    (13, "Doddabetta Peak", "Highest viewpoint in the Nilgiri Hills.",
     "nature", 11.4000, 76.7350, 1, "morning", 1.5),

    # Tokyo - 14
    (14, "Shibuya Crossing", "Famous busy pedestrian crossing.",
     "culture,shopping", 35.6595, 139.7005, 0, "evening", 1),
    (14, "Senso-ji Temple", "Historic Buddhist temple in Asakusa.",
     "heritage,spirituality", 35.7148, 139.7967, 0, "morning", 2),
    (14, "Tokyo Skytree", "Observation tower and shopping complex.",
     "shopping,culture", 35.7101, 139.8107, 15, "afternoon", 2),

    # Bangkok - 15
    (15, "Grand Palace", "Historic royal palace complex.",
     "heritage,culture", 13.7500, 100.4910, 15, "morning", 2.5),
    (15, "Wat Arun", "Beautiful riverside temple.",
     "heritage,spirituality", 13.7437, 100.4889, 4, "afternoon", 1.5),
    (15, "Chatuchak Market", "Large weekend shopping market.",
     "shopping,food", 13.7999, 100.5500, 0, "afternoon", 2.5),

    # Singapore - 16
    (16, "Gardens by the Bay", "Futuristic gardens and Supertree Grove.",
     "nature,culture", 1.2816, 103.8636, 15, "evening", 2.5),
    (16, "Marina Bay Sands", "Iconic architecture and city views.",
     "shopping,culture", 1.2834, 103.8607, 20, "evening", 2),
    (16, "Sentosa Island", "Beaches and entertainment attractions.",
     "beaches,adventure", 1.2494, 103.8303, 10, "afternoon", 4),

    # Hanoi - 17
    (17, "Hoan Kiem Lake", "Historic lake in the city centre.",
     "nature,culture", 21.0287, 105.8524, 0, "morning", 1.5),
    (17, "Temple of Literature", "Historic Confucian temple complex.",
     "heritage,culture", 21.0280, 105.8350, 2, "morning", 1.5),
    (17, "Old Quarter", "Street food and traditional shopping.",
     "food,shopping", 21.0340, 105.8500, 0, "evening", 2),

    # Kathmandu - 18
    (18, "Pashupatinath Temple", "Important Hindu pilgrimage site.",
     "spirituality,heritage", 27.7100, 85.3480, 5, "morning", 2),
    (18, "Boudhanath Stupa", "Large Buddhist stupa and prayer area.",
     "spirituality,culture", 27.7215, 85.3620, 2, "afternoon", 1.5),
    (18, "Swayambhunath", "Hilltop Buddhist complex with city views.",
     "heritage,nature", 27.7149, 85.2906, 2, "evening", 1.5),

    # Siem Reap - 19
    (19, "Angkor Wat", "Famous ancient temple complex.",
     "heritage,spirituality", 13.4125, 103.8670, 37, "morning", 3),
    (19, "Bayon Temple", "Temple known for its carved stone faces.",
     "heritage,culture", 13.4410, 103.8590, 0, "afternoon", 2),
    (19, "Ta Prohm", "Temple surrounded by large tree roots.",
     "nature,heritage", 13.4340, 103.8890, 0, "morning", 2),

    # Dubai - 20
    (20, "Burj Khalifa", "Observation decks in the world's famous tower.",
     "culture,shopping", 25.1972, 55.2744, 40, "evening", 2),
    (20, "Dubai Mall", "Shopping and entertainment destination.",
     "shopping,food", 25.1985, 55.2796, 0, "afternoon", 3),
    (20, "Desert Safari", "Desert adventure and cultural experience.",
     "adventure,nature", 24.8500, 55.5500, 40, "evening", 4),

    # Paris - 21
    (21, "Eiffel Tower", "Iconic Paris landmark and observation decks.",
     "heritage,culture", 48.8584, 2.2945, 20, "evening", 2),
    (21, "Louvre Museum", "World-famous art museum.",
     "culture,heritage", 48.8606, 2.3376, 20, "morning", 3),
    (21, "Notre-Dame Cathedral", "Historic Gothic cathedral.",
     "heritage,spirituality", 48.8530, 2.3499, 0, "afternoon", 1.5),

    # Rome - 22
    (22, "Colosseum", "Ancient Roman amphitheatre.",
     "heritage,culture", 41.8902, 12.4922, 20, "morning", 2),
    (22, "Trevi Fountain", "Famous historic fountain.",
     "heritage,culture", 41.9009, 12.4833, 0, "evening", 1),
    (22, "Pantheon", "Ancient Roman architectural monument.",
     "heritage,culture", 41.8986, 12.4769, 5, "afternoon", 1.5),

    # Barcelona - 23
    (23, "Sagrada Familia", "Famous basilica designed by Gaudi.",
     "heritage,culture", 41.4036, 2.1744, 25, "morning", 2),
    (23, "Park Guell", "Colourful park and architectural attraction.",
     "nature,culture", 41.4145, 2.1527, 10, "afternoon", 2),
    (23, "Barceloneta Beach", "Popular city beach.",
     "beaches,nightlife", 41.3780, 2.1925, 0, "evening", 2.5),

    # Amsterdam - 24
    (24, "Rijksmuseum", "National museum of Dutch art.",
     "culture,heritage", 52.3600, 4.8852, 20, "morning", 2.5),
    (24, "Anne Frank House", "Historic museum and memorial.",
     "heritage,culture", 52.3752, 4.8840, 15, "afternoon", 2),
    (24, "Vondelpark", "Large urban park for walking and cycling.",
     "nature", 52.3579, 4.8686, 0, "afternoon", 1.5),

    # Prague - 25
    (25, "Prague Castle", "Historic castle complex.",
     "heritage,culture", 50.0909, 14.4005, 15, "morning", 3),
    (25, "Charles Bridge", "Historic bridge with city views.",
     "heritage,culture", 50.0865, 14.4114, 0, "evening", 1),
    (25, "Old Town Square", "Historic square and astronomical clock.",
     "heritage,food", 50.0875, 14.4213, 0, "afternoon", 1.5),

    # Interlaken - 26
    (26, "Harder Kulm", "Mountain viewpoint over Interlaken.",
     "nature,adventure", 46.6970, 7.8510, 35, "morning", 2.5),
    (26, "Lake Brienz", "Turquoise lake and scenic boat rides.",
     "nature", 46.7350, 7.9630, 15, "afternoon", 2),
    (26, "Jungfraujoch", "High-altitude Alpine mountain destination.",
     "adventure,nature", 46.5475, 7.9850, 100, "morning", 5),

    # New York - 27
    (27, "Statue of Liberty", "Iconic monument on Liberty Island.",
     "heritage,culture", 40.6892, -74.0445, 25, "morning", 3),
    (27, "Central Park", "Large urban park and walking destination.",
     "nature", 40.7829, -73.9654, 0, "afternoon", 2.5),
    (27, "Times Square", "Entertainment and shopping district.",
     "shopping,nightlife", 40.7580, -73.9855, 0, "evening", 2),

    # Vancouver - 28
    (28, "Stanley Park", "Coastal park with forest trails.",
     "nature,adventure", 49.3043, -123.1443, 0, "morning", 3),
    (28, "Capilano Suspension Bridge", "Suspension bridge through a forest.",
     "adventure,nature", 49.3429, -123.1149, 40, "afternoon", 2),
    (28, "Granville Island", "Public market and waterfront area.",
     "food,shopping", 49.2712, -123.1340, 0, "evening", 2),

    # Rio de Janeiro - 29
    (29, "Copacabana Beach", "Famous urban beach.",
     "beaches,nightlife", -22.9711, -43.1822, 0, "afternoon", 3),
    (29, "Christ the Redeemer", "Iconic statue overlooking Rio.",
     "heritage,culture", -22.9519, -43.2105, 20, "morning", 2),
    (29, "Sugarloaf Mountain", "Cable car and panoramic coastal views.",
     "nature,adventure", -22.9486, -43.1566, 25, "evening", 2),

    # Cape Town - 30
    (30, "Table Mountain", "Mountain with spectacular city views.",
     "nature,adventure", -33.9628, 18.4098, 25, "morning", 3),
    (30, "Boulders Beach", "Beach famous for African penguins.",
     "beaches,nature", -34.1975, 18.4510, 10, "afternoon", 2),
    (30, "V&A Waterfront", "Shopping, restaurants and harbour views.",
     "shopping,food", -33.9036, 18.4208, 0, "evening", 2),

    # Istanbul - 31
    (31, "Hagia Sophia", "Historic architectural landmark.",
     "heritage,culture", 41.0086, 28.9802, 25, "morning", 2),
    (31, "Blue Mosque", "Historic Ottoman imperial mosque.",
     "heritage,spirituality", 41.0054, 28.9768, 0, "afternoon", 1.5),
    (31, "Grand Bazaar", "Historic covered market and shopping area.",
     "shopping,food", 41.0107, 28.9680, 0, "evening", 2.5),
]


# ============================================================
# DATABASE VALIDATION
# ============================================================

if len(DESTINATIONS) != 32:
    raise ValueError(
        f"Expected 32 destinations, found {len(DESTINATIONS)}"
    )

if len(ATTRACTIONS) != 112:
    raise ValueError(
        f"Expected 112 attractions, found {len(ATTRACTIONS)}"
    )

if any(
    a[0] < 0 or a[0] >= len(DESTINATIONS)
    for a in ATTRACTIONS
):
    raise ValueError(
        "Invalid destination index in attractions database"
    )

destination_names = {
    destination[0] for destination in DESTINATIONS
}

if set(CLIMATE_DETAILS.keys()) != destination_names:
    missing = destination_names - set(CLIMATE_DETAILS.keys())
    extra = set(CLIMATE_DETAILS.keys()) - destination_names

    raise ValueError(
        f"Climate details mismatch. Missing: {missing}, Extra: {extra}"
    )

print("Wayfinder travel database loaded successfully!")
print("Destinations:", len(DESTINATIONS))
print("Attractions:", len(ATTRACTIONS))
print("Climate profiles:", len(CLIMATE_DETAILS))
