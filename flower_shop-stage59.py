# === Stage 59: Справка по командам ===
# Project: FlowerShop
HELP_COMMANDS = {
    "start": ("Start the flower shop system.", "start"),
    "add_bouquet": ("Add a new bouquet.", "add_bouquet"),
    "list_bouquets": ("List all bouquets.", "list_bouquets"),
    "add_flower": ("Add a new flower.", "add_flower"),
    "list_flowers": ("List all flowers.", "list_flowers"),
    "deliver": ("Record a delivery of flowers.", "deliver"),
    "freshness": ("Show freshness of all flowers.", "freshness"),
    "spend": ("Spend flowers that have expired.", "spend"),
    "show_help": ("Show this help screen.", "show_help"),
    "quit": ("Exit the flower shop system.", "quit"),
}

HELP_EXAMPLES = {
    "start": 'start',
    "add_bouquet": "add_bouquet | rose bouquet | 'rose, lily' | 2500 | 2024-05-01",
    "list_bouquets": "list_bouquets",
    "add_flower": "add_flower | rose | garden | 100 | 2024-05-01",
    "list_flowers": "list_flowers",
    "deliver": "deliver | rose | garden | 50 | 2024-05-10",
    "freshness": "freshness",
    "spend": "spend",
    "show_help": "show_help",
    "quit": "quit",
}
