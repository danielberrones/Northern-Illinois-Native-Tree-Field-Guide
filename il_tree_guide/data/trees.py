"""
Northern Illinois native tree data.
Each tree entry includes identification features, habitat, and fun facts.
"""

TREES = [
    {
        "name": "Bur Oak",
        "scientific": "Quercus macrocarpa",
        "family": "Fagaceae",
        "type": "Deciduous",
        "tags": ["oak", "large", "savanna", "fire-resistant"],
        "max_height_ft": 100,
        "leaf": "Deeply lobed, broadest near tip; 6–12 in long. Classic oak shape with rounded lobes.",
        "bark": "Thick, deeply furrowed, gray-brown with corky ridges on branches.",
        "fruit": "Large acorn (up to 1 in) with shaggy, fringed cup covering half or more of the nut.",
        "habitat": "Savannas, open woodlands, upland ridges. Extremely drought-tolerant.",
        "bloom": "April–May (catkins)",
        "id_tips": [
            "Fringed acorn cup is the key ID feature — unmistakable",
            "Corky, wing-like ridges on young branches",
            "Leaf widest above middle, with a distinctive 'waist' near base",
            "Massive trunk with deeply furrowed bark on mature trees",
        ],
        "notes": "Illinois's state tree (tied with white oak). Can live 400+ years. Fire-resistant bark allowed it to dominate pre-settlement savannas.",
        "rarity": "Common",
    },
    {
        "name": "White Oak",
        "scientific": "Quercus alba",
        "family": "Fagaceae",
        "type": "Deciduous",
        "tags": ["oak", "large", "woodland"],
        "max_height_ft": 100,
        "leaf": "7–9 rounded lobes, no bristle tips; 5–9 in long. Bright green above, paler below.",
        "bark": "Light gray, scaly, flaky plates — noticeably lighter than red oak.",
        "fruit": "Small acorn, cup covers only 1/4 of nut. Matures in one season.",
        "habitat": "Upland forests, slopes, well-drained soils.",
        "bloom": "April–May",
        "id_tips": [
            "Rounded lobes with NO bristle tips (unlike red oaks)",
            "Light gray, platy bark",
            "Acorn sweetish — eaten by wildlife immediately when ripe",
            "Leaves often hold into winter as tan papery remnants",
        ],
        "notes": "Acorns are a critical mast crop for deer, turkey, and blue jays. Wood historically used for barrels due to sealed pores.",
        "rarity": "Common",
    },
    {
        "name": "Shagbark Hickory",
        "scientific": "Carya ovata",
        "family": "Juglandaceae",
        "type": "Deciduous",
        "tags": ["hickory", "large", "nut", "woodland"],
        "max_height_ft": 80,
        "leaf": "Compound, 5 leaflets (sometimes 7); terminal 3 leaflets much larger than basal pair. 8–14 in total.",
        "bark": "Long, shaggy plates that peel away from trunk in curved strips — very distinctive.",
        "fruit": "Round nut in thick 4-sectioned husk; nut is edible and sweet.",
        "habitat": "Rich upland forests, slopes, well-drained loamy soils.",
        "bloom": "April–May (catkins)",
        "id_tips": [
            "Shaggy, peeling bark is unmistakable on mature trees",
            "5 leaflets with serrated margins",
            "Thick green husk turns black as it dries",
            "Leaf scars large, heart-shaped, with 3 bundle scars",
        ],
        "notes": "Nuts were a staple food for Indigenous peoples and colonists. Hickory wood is the hardest and most shock-resistant North American hardwood.",
        "rarity": "Common",
    },
    {
        "name": "Pignut Hickory",
        "scientific": "Carya glabra",
        "family": "Juglandaceae",
        "type": "Deciduous",
        "tags": ["hickory", "large", "woodland"],
        "max_height_ft": 80,
        "leaf": "Compound, 5 leaflets; smooth (glabrous) on underside. Narrower leaflets than shagbark.",
        "bark": "Gray, interlaced ridges — tight, NOT shaggy. Key difference from shagbark.",
        "fruit": "Pear-shaped nut with thin husk that splits only partially; nut bitter.",
        "habitat": "Dry upland ridges and slopes.",
        "bloom": "April–May",
        "id_tips": [
            "Tight, non-shaggy bark (unlike shagbark)",
            "5 narrow leaflets, smooth beneath",
            "Pear-shaped fruit with thin husk",
            "Often found on drier, rockier sites than shagbark",
        ],
        "notes": "Name refers to the bitter nuts once fed to pigs. Despite bitter flavor, important wildlife food source.",
        "rarity": "Common",
    },
    {
        "name": "Black Cherry",
        "scientific": "Prunus serotina",
        "family": "Rosaceae",
        "type": "Deciduous",
        "tags": ["cherry", "medium", "woodland", "fruit"],
        "max_height_ft": 60,
        "leaf": "Simple, lance-shaped, finely toothed; 2–5 in. Shiny dark green above. Orange-brown hairs along midrib below.",
        "bark": "Young: smooth gray-brown with horizontal lenticels. Mature: dark, broken into burnt cornflake-like scales.",
        "fruit": "Small (1/4 in) dark red to black drupes in drooping clusters. Ripens July–Sept.",
        "habitat": "Forest edges, disturbed areas, old fields. Very adaptable.",
        "bloom": "April–May (white flower clusters)",
        "id_tips": [
            "Mature bark looks like burnt potato chips — unique",
            "Scratch bark: strong bitter almond / cherry scent",
            "Orange-brown tufts of hair along leaf midrib on underside",
            "Drooping clusters of small dark cherries",
        ],
        "notes": "Leaves and seeds contain cyanogenic compounds — toxic to horses and livestock. Fruits edible for humans (tart) and critical for birds. Valuable furniture wood.",
        "rarity": "Common",
    },
    {
        "name": "American Elm",
        "scientific": "Ulmus americana",
        "family": "Ulmaceae",
        "type": "Deciduous",
        "tags": ["elm", "large", "floodplain", "vase-shaped"],
        "max_height_ft": 100,
        "leaf": "Simple, doubly serrate, asymmetrical base; 3–6 in. Dark green above, rough to touch.",
        "bark": "Gray, interlacing flat-topped ridges with diamond-shaped furrows.",
        "fruit": "Flat, papery samara (winged seed) with notch at tip, ripens in spring.",
        "habitat": "Floodplains, riparian corridors, bottomland forests.",
        "bloom": "March–April (before leaves)",
        "id_tips": [
            "Classic vase-shaped crown when grown in the open",
            "Leaf base clearly unequal (one side longer than other)",
            "Leaves rough on top surface like fine sandpaper",
            "Winged samaras appear before leaves fully open",
        ],
        "notes": "Dutch Elm Disease (a fungal pathogen spread by bark beetles) devastated populations in the 20th century. Disease-resistant cultivars are now available.",
        "rarity": "Uncommon (DED pressure)",
    },
    {
        "name": "Slippery Elm",
        "scientific": "Ulmus rubra",
        "family": "Ulmaceae",
        "type": "Deciduous",
        "tags": ["elm", "medium", "woodland"],
        "max_height_ft": 70,
        "leaf": "Like American elm but larger (4–8 in) and very rough on both surfaces — sandpaper texture.",
        "bark": "Gray-brown, furrowed; inner bark mucilaginous (slippery when chewed).",
        "fruit": "Samara with no fringe on wings (unlike American elm's fringed samara).",
        "habitat": "Moist woodlands, stream banks, lower slopes.",
        "bloom": "March–April",
        "id_tips": [
            "Extremely rough leaf texture — rougher than American elm",
            "Inner bark slimy/mucilaginous when chewed or wetted",
            "Samara wings not fringed (American elm's are)",
            "Buds reddish-hairy (American elm buds smooth)",
        ],
        "notes": "Inner bark historically used medicinally and as an emergency food. More resistant to Dutch Elm Disease than American elm.",
        "rarity": "Uncommon",
    },
    {
        "name": "American Basswood",
        "scientific": "Tilia americana",
        "family": "Malvaceae",
        "type": "Deciduous",
        "tags": ["basswood", "large", "woodland", "pollinator"],
        "max_height_ft": 80,
        "leaf": "Large heart-shaped leaf (3–6 in), asymmetrical base, coarsely toothed. Very soft texture.",
        "bark": "Gray, long flat-topped ridges, becoming deeply furrowed with age.",
        "fruit": "Small round nutlet attached to distinctive strap-like bract (wing). Clusters dangle in late summer.",
        "habitat": "Rich mesic forests, north-facing slopes, ravines.",
        "bloom": "June–July (fragrant yellow-white clusters)",
        "id_tips": [
            "Dangling fruit clusters with attached papery bract — unmistakable",
            "Large, lopsided heart-shaped leaf",
            "Highly fragrant flowers in June–July attract masses of bees",
            "Inner bark fibrous — was used for rope-making (hence 'basswood')",
        ],
        "notes": "Basswood honey is prized by beekeepers for its distinctive flavor. Wood is very soft and used for carving. Large hollow trees provide den habitat.",
        "rarity": "Common",
    },
    {
        "name": "Boxelder",
        "scientific": "Acer negundo",
        "family": "Sapindaceae",
        "type": "Deciduous",
        "tags": ["maple", "medium", "floodplain", "compound-leaf"],
        "max_height_ft": 60,
        "leaf": "Compound with 3–5 leaflets (unusual for a maple). Leaflets irregularly toothed, sometimes lobed.",
        "bark": "Gray-brown, shallowly furrowed, somewhat warty on older trees.",
        "fruit": "Double samara (paired winged seeds) in drooping clusters — classic maple keys.",
        "habitat": "Floodplains, stream banks, disturbed areas. Very opportunistic.",
        "bloom": "March–April (before leaves)",
        "id_tips": [
            "Compound leaf on a maple — odd and distinctive",
            "Opposite leaf arrangement (like all maples)",
            "Green twigs with whitish waxy bloom",
            "Drooping clusters of samaras persist into winter",
        ],
        "notes": "Boxelder bugs overwinter in homes and are named for this tree. Fast-growing but brittle and short-lived. Sap can be tapped for syrup (lower sugar content than sugar maple).",
        "rarity": "Very Common",
    },
    {
        "name": "Sugar Maple",
        "scientific": "Acer saccharum",
        "family": "Sapindaceae",
        "type": "Deciduous",
        "tags": ["maple", "large", "woodland", "fall-color"],
        "max_height_ft": 80,
        "leaf": "5-lobed, sinuses between lobes U-shaped (not pointed). 3–5 in. Iconic maple shape.",
        "bark": "Gray, developing long irregular furrows and plates with age.",
        "fruit": "Paired samaras with wings nearly parallel (180°). Matures in fall.",
        "habitat": "Rich mesic upland forests, north and east-facing slopes.",
        "bloom": "April (with leaf emergence)",
        "id_tips": [
            "U-shaped sinuses between lobes (silver maple has V-shaped, deeper sinuses)",
            "Leaf underside has no tufts of hair in vein axils (unlike red maple)",
            "Spectacular orange-red fall color",
            "Paired samaras with nearly parallel wings",
        ],
        "notes": "Primary source of maple syrup. Requires ~40 gallons of sap to produce 1 gallon of syrup. Prized for its fall foliage.",
        "rarity": "Common",
    },
    {
        "name": "Black Walnut",
        "scientific": "Juglans nigra",
        "family": "Juglandaceae",
        "type": "Deciduous",
        "tags": ["walnut", "large", "nut", "woodland"],
        "max_height_ft": 100,
        "leaf": "Compound, 15–23 leaflets; terminal leaflet often absent or small. 12–24 in total length.",
        "bark": "Dark brown-black, deeply furrowed into rounded ridges — very dark overall.",
        "fruit": "Round green husk (not splitting), 1.5–2.5 in diameter. Stains hands brown permanently.",
        "habitat": "Rich bottomlands, slopes with deep fertile soil.",
        "bloom": "May (catkins)",
        "id_tips": [
            "Round green fruit that stains skin dark brown on contact",
            "Crush a leaf: strong, distinctive walnut scent",
            "Very dark, deeply furrowed bark",
            "Chambered pith (cut a twig — you'll see partitions)",
        ],
        "notes": "Releases juglone from roots, toxic to many plants (especially apple trees). Extremely valuable lumber. Husks used historically as dye and ink.",
        "rarity": "Common",
    },
    {
        "name": "Hackberry",
        "scientific": "Celtis occidentalis",
        "family": "Cannabaceae",
        "type": "Deciduous",
        "tags": ["hackberry", "medium", "woodland", "urban-tolerant"],
        "max_height_ft": 60,
        "leaf": "Simple, ovate, rough on top, asymmetrical base, long-tapered tip. 2–4 in.",
        "bark": "Gray with distinctive corky warts and ridges — very bumpy and irregular.",
        "fruit": "Small (1/4 in) dark purple drupe on long stem. Sweet, date-like flavor.",
        "habitat": "Floodplains, forest edges, disturbed sites. Extremely adaptable.",
        "bloom": "April–May (inconspicuous)",
        "id_tips": [
            "Corky, warty bark — no other northern IL tree looks quite like it",
            "Leaf rough above like sandpaper, with offset base",
            "Witches' broom galls common (dense twig clusters from mites/fungi)",
            "Small dark berries persist into winter",
        ],
        "notes": "Berries are sweet and edible; important for birds and small mammals. One of the most urban-tolerant native trees. Often forms 'witches' brooms' from a mite-fungus complex.",
        "rarity": "Very Common",
    },
]

# ── helpers ──────────────────────────────────────────────────────────────────

def get_all_tags() -> list[str]:
    seen = set()
    tags = []
    for t in TREES:
        for tag in t["tags"]:
            if tag not in seen:
                seen.add(tag)
                tags.append(tag)
    return sorted(tags)


def filter_trees(search: str = "", tag: str = "") -> list[dict]:
    results = TREES
    if tag and tag != "All":
        results = [t for t in results if tag in t["tags"]]
    if search:
        s = search.lower()
        results = [
            t for t in results
            if s in t["name"].lower()
            or s in t["scientific"].lower()
            or s in t["notes"].lower()
            or any(s in tip.lower() for tip in t["id_tips"])
        ]
    return results
