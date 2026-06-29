# 🌳 Northern Illinois Native Tree Field Guide

A desktop field guide for identifying native trees in the northern Illinois region — built with Python and PySimpleGUI.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![PySimpleGUI](https://img.shields.io/badge/GUI-PySimpleGUI-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## Features

- **12 native species** covered: oaks, hickories, elms, maple, cherry, walnut, basswood, and more
- **Field ID tips** for each species — the most important traits for in-the-field identification
- **Search** by name, keyword, trait, or ecological note
- **Filter by tag** (oak, hickory, floodplain, nut, pollinator, etc.)
- Full species profiles: leaf, bark, fruit, bloom, habitat, and natural history notes
- Clean, nature-inspired UI with a warm forest palette

---

## Species Included

| Common Name      | Scientific Name       | Family        |
|------------------|-----------------------|---------------|
| Bur Oak          | Quercus macrocarpa    | Fagaceae      |
| White Oak        | Quercus alba          | Fagaceae      |
| Shagbark Hickory | Carya ovata           | Juglandaceae  |
| Pignut Hickory   | Carya glabra          | Juglandaceae  |
| Black Cherry     | Prunus serotina       | Rosaceae      |
| American Elm     | Ulmus americana       | Ulmaceae      |
| Slippery Elm     | Ulmus rubra           | Ulmaceae      |
| American Basswood| Tilia americana       | Malvaceae     |
| Boxelder         | Acer negundo          | Sapindaceae   |
| Sugar Maple      | Acer saccharum        | Sapindaceae   |
| Black Walnut     | Juglans nigra         | Juglandaceae  |
| Hackberry        | Celtis occidentalis   | Cannabaceae   |

---

## Getting Started

### Requirements

- Python 3.10+
- PySimpleGUI 4.60+

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/il-tree-guide.git
cd il-tree-guide
pip install -r requirements.txt
python app.py
```

> **Note:** PySimpleGUI 5.x changed its licensing model. If you encounter issues, pin to `PySimpleGUI==4.60.5`:
> ```bash
> pip install PySimpleGUI==4.60.5
> ```

---

## Project Structure

```
il_tree_guide/
├── app.py              # Main application — window layout and event loop
├── data/
│   ├── __init__.py
│   └── trees.py        # All species data + filter/search helpers
├── requirements.txt
└── README.md
```

---

## Extending the App

**Adding a species:** Edit `data/trees.py` and add a new dict to the `TREES` list following the existing schema. The UI updates automatically.

**Adding a field:** Add the key to the tree dicts in `trees.py`, then add a `section()` call in `make_detail_panel()` in `app.py`.

**Ideas for future features:**
- Dichotomous key (step-by-step ID quiz)
- Photo attachments per species
- Export species list to PDF
- Seasonal calendar view (bloom times, fruit drop)
- "Species of the day" on launch

---

## Data Sources & References

Species data compiled from:
- Illinois Department of Natural Resources — Native Trees of Illinois
- USDA PLANTS Database
- *Trees of the Eastern and Central United States* — George A. Petrides (Peterson Field Guides)
- Morton Arboretum native species records

---

## License

MIT — free to use, fork, and adapt. If you add species or fix data errors, PRs are welcome.
