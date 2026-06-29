"""
Northern Illinois Native Tree Field Guide
A desktop field guide for identifying native trees in northern Illinois.
"""

import PySimpleGUI as sg
from data.trees import TREES, get_all_tags, filter_trees

# ── theme / palette ───────────────────────────────────────────────────────────
BARK       = "#2C1F0E"   # deep dark brown — sidebar, headers
HEARTWOOD  = "#5C3317"   # mid brown — accents
CANOPY     = "#3B5E2B"   # forest green — highlights, buttons
LICHEN     = "#A8B89A"   # muted sage — secondary text, borders
PARCHMENT  = "#F5EED8"   # warm cream — main background
PAPER      = "#FBF7ED"   # near-white — card backgrounds
INK        = "#1A1208"   # near-black — primary text
MIST       = "#E8E0CC"   # light warm gray — list backgrounds

FONT_BODY  = ("Georgia", 11)
FONT_SMALL = ("Georgia", 9)
FONT_H1    = ("Georgia", 18, "bold")
FONT_H2    = ("Georgia", 13, "bold")
FONT_MONO  = ("Courier New", 10)
FONT_TAG   = ("Courier New", 9)

sg.theme("SystemDefault")

# ── layout helpers ────────────────────────────────────────────────────────────

def make_sidebar(trees: list[dict], selected_idx: int = 0) -> sg.Column:
    """Left panel: search, filter, tree list."""
    tags = ["All"] + get_all_tags()

    header = sg.Text(
        "🌳 IL Tree Guide",
        font=("Georgia", 14, "bold"),
        text_color=PARCHMENT,
        background_color=BARK,
        pad=((12, 12), (14, 6)),
    )

    search_row = [
        sg.Input(
            key="-SEARCH-",
            size=(20, 1),
            font=FONT_BODY,
            background_color=PAPER,
            text_color=INK,
            pad=((8, 4), (8, 4)),
            tooltip="Search by name, trait, or keyword",
        ),
        sg.Button(
            "×",
            key="-CLEAR-",
            font=("Georgia", 12, "bold"),
            button_color=(INK, MIST),
            size=(2, 1),
            pad=((0, 8), (8, 4)),
            tooltip="Clear search",
        ),
    ]

    tag_row = [
        sg.Combo(
            tags,
            default_value="All",
            key="-TAG-",
            font=FONT_SMALL,
            size=(22, 1),
            readonly=True,
            background_color=PAPER,
            text_color=INK,
            pad=((8, 8), (2, 8)),
            enable_events=True,
            tooltip="Filter by category",
        )
    ]

    tree_names = [f"  {t['name']}" for t in trees]
    tree_list = sg.Listbox(
        values=tree_names,
        default_values=[tree_names[selected_idx]] if tree_names else [],
        key="-TREELIST-",
        size=(24, 30),
        font=FONT_BODY,
        background_color=MIST,
        text_color=INK,
        highlight_background_color=CANOPY,
        highlight_text_color=PARCHMENT,
        enable_events=True,
        select_mode=sg.LISTBOX_SELECT_MODE_SINGLE,
        pad=((8, 8), (0, 8)),
        no_scrollbar=False,
    )

    count_text = sg.Text(
        f"{len(trees)} species",
        key="-COUNT-",
        font=FONT_SMALL,
        text_color=LICHEN,
        background_color=BARK,
        pad=((10, 8), (2, 8)),
    )

    return sg.Column(
        [
            [header],
            [sg.HorizontalSeparator(color=HEARTWOOD, pad=(0, 0))],
            search_row,
            tag_row,
            [sg.Text("Species:", font=FONT_SMALL, text_color=LICHEN, background_color=BARK, pad=((10, 0), (4, 2)))],
            [tree_list],
            [count_text],
        ],
        background_color=BARK,
        vertical_alignment="top",
        pad=(0, 0),
    )


def make_detail_panel(tree: dict | None) -> sg.Column:
    """Right panel: full tree detail view."""
    if tree is None:
        return sg.Column(
            [[sg.Text("Select a tree to begin.", font=FONT_BODY, text_color=LICHEN, background_color=PARCHMENT, pad=(30, 30))]],
            background_color=PARCHMENT,
            expand_x=True,
            expand_y=True,
        )

    def section(label: str, content: str) -> list:
        return [
            sg.Text(label, font=("Georgia", 10, "bold"), text_color=HEARTWOOD, background_color=PAPER, pad=((0, 0), (10, 2))),
            sg.Text(content, font=FONT_BODY, text_color=INK, background_color=PAPER, size=(56, None), pad=((0, 0), (0, 6)), justification="left"),
        ]

    # Tags
    tag_str = "  ".join(f"[{t}]" for t in tree["tags"])

    # ID tips as bullet points
    id_bullets = "\n".join(f"  • {tip}" for tip in tree["id_tips"])

    rows = [
        # ── header ──
        [sg.Text(tree["name"], font=FONT_H1, text_color=BARK, background_color=PAPER, pad=((0, 0), (12, 0)))],
        [sg.Text(tree["scientific"], font=("Georgia", 11, "italic"), text_color=HEARTWOOD, background_color=PAPER, pad=((0, 0), (0, 2)))],
        [sg.Text(f"{tree['family']}  ·  {tree['type']}  ·  Max {tree['max_height_ft']} ft", font=FONT_SMALL, text_color=LICHEN, background_color=PAPER, pad=((0, 0), (0, 6)))],
        [sg.Text(tag_str, font=FONT_TAG, text_color=CANOPY, background_color=PAPER, pad=((0, 0), (0, 8)))],
        [sg.HorizontalSeparator(color=MIST, pad=((0, 0), (0, 10)))],

        # ── rarity badge ──
        [sg.Text(f"Abundance: {tree['rarity']}", font=("Georgia", 10, "bold"), text_color=CANOPY if "Common" in tree["rarity"] else HEARTWOOD, background_color=PAPER, pad=((0, 0), (0, 10)))],

        # ── ID section (most important — comes first) ──
        [sg.Text("🔍  Field ID Tips", font=FONT_H2, text_color=BARK, background_color=PAPER, pad=((0, 0), (4, 4)))],
        [sg.Text(id_bullets, font=FONT_BODY, text_color=INK, background_color=PAPER, size=(56, None), pad=((0, 0), (0, 10)))],
        [sg.HorizontalSeparator(color=MIST, pad=((0, 0), (0, 10)))],

        # ── characteristics ──
        [sg.Text("Characteristics", font=FONT_H2, text_color=BARK, background_color=PAPER, pad=((0, 0), (4, 4)))],
        *[section("Leaf:", tree["leaf"])],
        *[section("Bark:", tree["bark"])],
        *[section("Fruit / Seed:", tree["fruit"])],
        *[section("Bloom:", tree["bloom"])],
        [sg.HorizontalSeparator(color=MIST, pad=((0, 0), (6, 10)))],

        # ── habitat & notes ──
        [sg.Text("Habitat", font=FONT_H2, text_color=BARK, background_color=PAPER, pad=((0, 0), (4, 4)))],
        [sg.Text(tree["habitat"], font=FONT_BODY, text_color=INK, background_color=PAPER, size=(56, None), pad=((0, 0), (0, 10)))],
        [sg.Text("Notes", font=FONT_H2, text_color=BARK, background_color=PAPER, pad=((0, 0), (4, 4)))],
        [sg.Text(tree["notes"], font=FONT_BODY, text_color=INK, background_color=PAPER, size=(56, None), pad=((0, 0), (0, 20)))],
    ]

    return sg.Column(
        rows,
        key="-DETAIL-",
        background_color=PAPER,
        expand_x=True,
        expand_y=True,
        scrollable=True,
        vertical_scroll_only=True,
        size=(620, None),
        pad=(16, 12),
    )


# ── main window ───────────────────────────────────────────────────────────────

def build_layout(trees: list[dict], selected_idx: int = 0) -> list:
    tree = trees[selected_idx] if trees else None
    return [
        [
            make_sidebar(trees, selected_idx),
            sg.VSeparator(color=MIST, pad=(0, 0)),
            make_detail_panel(tree),
        ]
    ]


def main():
    current_trees  = list(TREES)
    selected_idx   = 0
    current_search = ""
    current_tag    = "All"

    window = sg.Window(
        "Northern Illinois Native Tree Field Guide",
        build_layout(current_trees, selected_idx),
        background_color=BARK,
        resizable=True,
        size=(950, 680),
        finalize=True,
        icon=None,
    )

    window.set_min_size((700, 500))

    def refresh(trees, idx=0):
        """Tear down and rebuild the window contents."""
        nonlocal window, selected_idx
        selected_idx = idx
        window.close()
        window = sg.Window(
            "Northern Illinois Native Tree Field Guide",
            build_layout(trees, idx),
            background_color=BARK,
            resizable=True,
            size=(950, 680),
            finalize=True,
        )
        window.set_min_size((700, 500))
        return window

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "Exit"):
            break

        elif event == "-TREELIST-":
            sel = values["-TREELIST-"]
            if sel:
                chosen_name = sel[0].strip()
                for i, t in enumerate(current_trees):
                    if t["name"] == chosen_name:
                        selected_idx = i
                        break
                window = refresh(current_trees, selected_idx)

        elif event in ("-SEARCH-", "-TAG-"):
            current_search = values.get("-SEARCH-", "").strip()
            current_tag    = values.get("-TAG-", "All")
            current_trees  = filter_trees(current_search, current_tag)
            selected_idx   = 0
            window = refresh(current_trees, selected_idx)

        elif event == "-CLEAR-":
            current_search = ""
            current_trees  = filter_trees("", current_tag)
            selected_idx   = 0
            window = refresh(current_trees, selected_idx)
            window["-SEARCH-"].update("")

    window.close()


if __name__ == "__main__":
    main()
