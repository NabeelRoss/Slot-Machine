# settings.py

# Screen settings
WIDTH = 800
HEIGHT = 600
FPS = 60

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
GOLD = (255, 215, 0)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 200)

# Game settings
STARTING_BALANCE = 1000
BET_AMOUNT = 50

# Symbols mapping: (Name, Probability Weight, Payout Multiplier, Color)
# Weights: Higher number = more frequent.
SYMBOLS = {
    'cherry': {'weight': 5, 'payout': 2, 'color': RED},
    'lemon':  {'weight': 4, 'payout': 3, 'color': GOLD},
    'grape':  {'weight': 3, 'payout': 5, 'color': GREEN},
    'seven':  {'weight': 2, 'payout': 10, 'color': BLUE},
    'diamond':{'weight': 1, 'payout': 20, 'color': WHITE}
}