import pygame
import random
import time
from settings import *

class SlotMachine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Pygame Slot Machine")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 30, bold=True)
        self.large_font = pygame.font.SysFont("Arial", 50, bold=True)
        
        # Game State
        self.balance = STARTING_BALANCE
        self.reels = ['seven', 'seven', 'seven'] # Initial State
        self.is_spinning = False
        self.message = "Press SPACE to Spin!"
        self.last_payout = 0

    def draw_text(self, text, font, color, x, y):
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(x, y))
        self.screen.blit(surface, rect)

    def get_random_symbol(self):
        """Selects a symbol based on weighted probability."""
        symbols_list = []
        for symbol, data in SYMBOLS.items():
            symbols_list.extend([symbol] * data['weight'])
        return random.choice(symbols_list)

    def spin_animation(self):
        """Simulates the visual spinning of reels."""
        spin_duration = 20  # How many frames the animation lasts
        for _ in range(spin_duration):
            # Show random symbols rapidly
            temp_reels = [self.get_random_symbol() for _ in range(3)]
            self.draw_game(temp_reels, spinning=True)
            pygame.display.update()
            self.clock.tick(15) # Speed of the flicker

    def check_win(self):
        """Checks the result of the spin."""
        # Check if all three symbols match
        if self.reels[0] == self.reels[1] == self.reels[2]:
            symbol = self.reels[0]
            payout = BET_AMOUNT * SYMBOLS[symbol]['payout']
            self.balance += payout
            self.last_payout = payout
            self.message = f"JACKPOT! You won ${payout}!"
        
        # Optional: Check for 2 matching (smaller prize)
        elif self.reels[0] == self.reels[1] or self.reels[1] == self.reels[2]:
            self.balance += 10 # Small consolation prize
            self.last_payout = 10
            self.message = "Small Win! +$10"
        else:
            self.last_payout = 0
            self.message = "No luck. Spin again!"

    def draw_game(self, current_reels, spinning=False):
        self.screen.fill(GRAY)

        # Draw Title
        self.draw_text("SUPER SLOT MACHINE", self.large_font, GOLD, WIDTH//2, 50)

        # Draw Balance
        self.draw_text(f"Balance: ${self.balance}", self.font, WHITE, 100, HEIGHT - 50)
        
        # Draw Bet info
        self.draw_text(f"Bet: ${BET_AMOUNT}", self.font, WHITE, WIDTH - 100, HEIGHT - 50)

        # Draw Message
        self.draw_text(self.message, self.font, GOLD if self.last_payout > 0 else WHITE, WIDTH//2, HEIGHT - 100)

        # Draw Reels
        reel_y = HEIGHT // 2
        spacing = 200
        start_x = WIDTH // 2 - spacing

        for i, symbol in enumerate(current_reels):
            # Draw Reel Box
            pygame.draw.rect(self.screen, WHITE, (start_x + (i * spacing) - 75, reel_y - 75, 150, 150), 3)
            pygame.draw.rect(self.screen, BLACK, (start_x + (i * spacing) - 72, reel_y - 72, 144, 144))
            
            # Draw Symbol (Text + Color Block)
            color = SYMBOLS[symbol]['color']
            
            # Draw colored circle inside
            pygame.draw.circle(self.screen, color, (start_x + (i * spacing), reel_y), 50)
            
            # Draw Text Label
            self.draw_text(symbol.upper(), self.font, WHITE, start_x + (i * spacing), reel_y)

    def run(self):
        running = True
        while running:
            self.clock.tick(FPS)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and not self.is_spinning and self.balance >= BET_AMOUNT:
                        self.balance -= BET_AMOUNT
                        self.is_spinning = True
                        self.spin_animation()
                        
                        # Final result
                        self.reels = [self.get_random_symbol() for _ in range(3)]
                        self.check_win()
                        self.is_spinning = False
                    
                    elif event.key == pygame.K_SPACE and self.balance < BET_AMOUNT:
                        self.message = "Game Over! Press 'R' to restart."
                    
                    if event.key == pygame.K_r:
                         self.balance = STARTING_BALANCE
                         self.message = "Press SPACE to Spin!"

            self.draw_game(self.reels)
            pygame.display.update()

        pygame.quit()

if __name__ == "__main__":
    game = SlotMachine()
    game.run()