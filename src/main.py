import pygame
import sys

from const import *
from game import Game
from square import Square
from move import Move

class Main:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
        pygame.display.set_caption('Chess')
        self.game = Game()
        self.ai_enabled = False  # Disable AI by default for fresh games
        self.ai_color = 'black' # AI plays black
        self.ai_depth = 2  # Default AI difficulty (depth)
        self.show_menu = True  # Show menu at start

    def draw_menu(self):
        """Draw the main menu with all features and controls."""
        self.screen.fill((240, 240, 240))  # Light gray background
        
        # Title
        font_large = pygame.font.Font(None, 72)
        font_medium = pygame.font.Font(None, 36)
        font_small = pygame.font.Font(None, 24)
        
        title = font_large.render("♔ CHESS GAME ♔", True, (50, 50, 50))
        title_rect = title.get_rect(center=(WIDTH//2, 80))
        self.screen.blit(title, title_rect)
        
        # Features section
        features_y = 150
        features_title = font_medium.render("🎮 GAME FEATURES", True, (30, 30, 30))
        self.screen.blit(features_title, (50, features_y))
        
        features = [
            "• Classic chess gameplay with all standard rules",
            "• Drag and drop piece movement",
            "• Visual move highlighting and hover effects",
            "• AI opponent with adjustable difficulty levels",
            "• Real-time move evaluation and statistics",
            "• Sound effects for captures and moves",
            "• Automatic checkmate and stalemate detection",
            "• Clean, modern interface"
        ]
        
        for i, feature in enumerate(features):
            text = font_small.render(feature, True, (60, 60, 60))
            self.screen.blit(text, (70, features_y + 40 + i * 25))
        
        # Controls section
        controls_y = 400
        controls_title = font_medium.render("⌨️  CONTROLS", True, (30, 30, 30))
        self.screen.blit(controls_title, (50, controls_y))
        
        controls = [
            "Mouse: Drag and drop pieces to move",
            "A: Enable/Disable AI opponent",
            "1-4: Set AI difficulty (Easy to Expert)",
            "C: Clear the board (new game)",
            "T: Toggle AI thinking time display",
            "R: Reset game to starting position",
            "H: Show this help menu",
            "ESC: Exit game"
        ]
        
        for i, control in enumerate(controls):
            text = font_small.render(control, True, (60, 60, 60))
            self.screen.blit(text, (70, controls_y + 40 + i * 25))
        
        # AI Difficulty levels
        difficulty_y = 650
        difficulty_title = font_medium.render("🤖 AI DIFFICULTY LEVELS", True, (30, 30, 30))
        self.screen.blit(difficulty_title, (50, difficulty_y))
        
        difficulties = [
            "1 - Easy: Basic moves and captures (depth 1)",
            "2 - Medium: Strategic positioning (depth 2)",
            "3 - Hard: Tactical combinations (depth 3)",
            "4 - Expert: Advanced planning (depth 4)"
        ]
        
        for i, difficulty in enumerate(difficulties):
            text = font_small.render(difficulty, True, (60, 60, 60))
            self.screen.blit(text, (70, difficulty_y + 40 + i * 25))
        
        # Start game button
        button_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT - 80, 200, 50)
        pygame.draw.rect(self.screen, (50, 150, 50), button_rect)
        pygame.draw.rect(self.screen, (30, 100, 30), button_rect, 3)
        
        start_text = font_medium.render("START GAME", True, (255, 255, 255))
        start_rect = start_text.get_rect(center=button_rect.center)
        self.screen.blit(start_text, start_rect)
        
        # Instructions
        instruction_text = font_small.render("Click 'START GAME' or press SPACE to begin", True, (100, 100, 100))
        instruction_rect = instruction_text.get_rect(center=(WIDTH//2, HEIGHT - 30))
        self.screen.blit(instruction_text, instruction_rect)
        
        pygame.display.update()

    def handle_menu_events(self):
        """Handle events while in menu mode."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.show_menu = False
                    return True
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Check if start game button was clicked
                mouse_pos = pygame.mouse.get_pos()
                button_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT - 80, 200, 50)
                if button_rect.collidepoint(mouse_pos):
                    self.show_menu = False
                    return True
        
        return False

    def mainloop(self):
        
        screen = self.screen
        game = self.game
        board = self.game.board
        dragger = self.game.dragger

        # Show menu first
        while self.show_menu:
            self.draw_menu()
            if self.handle_menu_events():
                break

        # Welcome message after menu
        print("\n=== WELCOME TO CHESS ===")
        print("AI is disabled by default. Press 'A' to enable AI.")
        print("Press 'H' for help and controls.")
        print("Current AI difficulty: Medium (depth 2)")
        print("========================\n")

        while True:
            # AI turn
            ai_moved = False
            if self.ai_enabled and game.next_player == self.ai_color:
                # User's recent change: Display updates moved here
                game.show_bg(screen)
                game.show_last_move(screen)
                game.show_pieces(screen)
                game.show_hover(screen)
                pygame.display.update()
                
                # Check if AI has any moves available
                ai_moves = board.all_moves(self.ai_color, debug=False)
                if not ai_moves:
                    print(f"\n🎯 GAME OVER! {self.ai_color.capitalize()} has no moves available.")
                    if game.next_player == 'white':
                        print("🏆 Black wins by checkmate!")
                    else:
                        print("🏆 White wins by checkmate!")
                    # Wait a bit then exit
                    pygame.time.wait(3000)
                    pygame.quit()
                    sys.exit()
                
                ai_result = board.get_ai_move(self.ai_color, self.ai_depth)
                if ai_result:
                    piece, move = ai_result
                    # Check if the piece still exists at the initial square
                    if board.squares[move.initial.row][move.initial.col].has_piece():
                        # Add delay to show AI is thinking
                        print(f"AI is moving {piece.name} from {chr(97+move.initial.col)}{8-move.initial.row} to {chr(97+move.final.col)}{8-move.final.row}")
                        pygame.time.wait(1000)  # 1 second delay
                        board.move(piece, move)
                        game.next_turn()
                        ai_moved = True
                    else:
                        print("AI piece not found at expected location!")
                        return

            # Human turn
            if not ai_moved:
                # Check if human has any moves available
                human_moves = board.all_moves(game.next_player, debug=False)
                if not human_moves:
                    print(f"\n🎯 GAME OVER! {game.next_player.capitalize()} has no moves available.")
                    if game.next_player == 'white':
                        print("🏆 Black wins by checkmate!")
                    else:
                        print("🏆 White wins by checkmate!")
                    # Wait a bit then exit
                    pygame.time.wait(3000)
                    pygame.quit()
                    sys.exit()

            # show methods
            game.show_bg(screen)
            game.show_last_move(screen)
            game.show_moves(screen)
            game.show_pieces(screen)
            game.show_hover(screen)

            if dragger.dragging:
                dragger.update_blit(screen)

            # If AI just moved, update display and skip event processing
            if ai_moved:
                pygame.display.update()
                pygame.time.wait(200) # Small delay to make move visible
                continue

            for event in pygame.event.get():
                # Only allow human moves if it's NOT the AI's turn
                if not (self.ai_enabled and game.next_player == self.ai_color):
                    # click
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        dragger.update_mouse(event.pos)

                        clicked_row = dragger.mouseY // SQSIZE
                        clicked_col = dragger.mouseX // SQSIZE

                        # if clicked square has a piece ?
                        if board.squares[clicked_row][clicked_col].has_piece():
                            piece = board.squares[clicked_row][clicked_col].piece
                            # valid piece (color) ?
                            if piece.color == game.next_player:
                                board.calc_moves(piece, clicked_row, clicked_col, bool=True)
                                dragger.save_initial(event.pos)
                                dragger.drag_piece(piece)
                                # show methods 
                                game.show_bg(screen)
                                game.show_last_move(screen)
                                game.show_moves(screen)
                                game.show_pieces(screen)
                
                    # mouse motion
                    elif event.type == pygame.MOUSEMOTION:
                        motion_row = event.pos[1] // SQSIZE
                        motion_col = event.pos[0] // SQSIZE

                        game.set_hover(motion_row, motion_col)

                        if dragger.dragging:
                            dragger.update_mouse(event.pos)
                            # show methods
                            game.show_bg(screen)
                            game.show_last_move(screen)
                            game.show_moves(screen)
                            game.show_pieces(screen)
                            game.show_hover(screen)
                            dragger.update_blit(screen)
                
                    # click release
                    elif event.type == pygame.MOUSEBUTTONUP:
                        
                        if dragger.dragging:
                            dragger.update_mouse(event.pos)

                            released_row = dragger.mouseY // SQSIZE
                            released_col = dragger.mouseX // SQSIZE

                            # create possible move
                            initial = Square(dragger.initial_row, dragger.initial_col)
                            final = Square(released_row, released_col)
                            move = Move(initial, final)

                            # valid move ?
                            if board.valid_move(dragger.piece, move):
                                # normal capture
                                captured = board.squares[released_row][released_col].has_piece()
                                board.move(dragger.piece, move)
                                board.set_true_en_passant(dragger.piece)                            
                                
                                # Update piece reference in case of promotion
                                if board.squares[released_row][released_col].has_piece():
                                    dragger.piece = board.squares[released_row][released_col].piece

                                # sounds
                                game.play_sound(captured)
                                # show methods
                                game.show_bg(screen)
                                game.show_last_move(screen)
                                game.show_pieces(screen)
                                # Force display update and add small delay
                                pygame.display.update()
                                pygame.time.wait(100)  # Small delay to make move visible
                                # next turn
                                game.next_turn()
                                # Reset dragger after everything is displayed
                                dragger.undrag_piece()
                            else:
                                # Invalid move - reset the dragger
                                dragger.undrag_piece()
                
                # key press (allow toggling AI, reset, etc. anytime)
                if event.type == pygame.KEYDOWN:
                    # changing themes
                    if event.key == pygame.K_t:
                        game.change_theme()

                    # reset game
                    if event.key == pygame.K_r:
                        game.reset()
                        game = self.game
                        board = self.game.board
                        dragger = self.game.dragger

                    # TOGGLE AI MODE
                    if event.key == pygame.K_a:
                        self.ai_enabled = not self.ai_enabled
                        print(f"AI mode {'enabled' if self.ai_enabled else 'disabled'}")

                    # SWITCH AI COLOR
                    if event.key == pygame.K_c:
                        self.ai_color = 'white' if self.ai_color == 'black' else 'black'
                        print(f"AI now plays as {self.ai_color}")

                    # CHANGE AI DIFFICULTY
                    if event.key == pygame.K_1:
                        self.ai_depth = 1
                        print(f"AI difficulty set to Easy (depth 1)")
                    if event.key == pygame.K_2:
                        self.ai_depth = 2
                        print(f"AI difficulty set to Medium (depth 2)")
                    if event.key == pygame.K_3:
                        self.ai_depth = 3
                        print(f"AI difficulty set to Hard (depth 3)")
                    if event.key == pygame.K_4:
                        self.ai_depth = 4
                        print(f"AI difficulty set to Expert (depth 4)")

                    # SHOW CONTROLS
                    if event.key == pygame.K_h:
                        # Show menu again
                        self.show_menu = True
                        while self.show_menu:
                            self.draw_menu()
                            if self.handle_menu_events():
                                break

                # quit application
                elif event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            pygame.display.update()

main = Main()
main.mainloop()