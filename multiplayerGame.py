import time

class Game:
    def __init__(self, num_players, time_per_player):
        self.num_players = num_players
        self.time_per_player = time_per_player
        self.global_time = 0
        self.player_time = [time_per_player] * num_players
        self.player_states = [None] * num_players

    def tick(self):
        self.global_time += 1
        for i in range(self.num_players):
            self.player_time[i] -= 1
            if self.player_time[i] <= 0:
                print(f"Player {i} time expired")

    def player_action(self, player_id, action):
        if self.player_time[player_id] > 0:
            # Apply action to player_states[player_id]
            pass

# Example usage
game = Game(3, 30)  # 3 players, 30 seconds each
while True:
    for i in range(game.num_players):
        game.player_action(i, input(f"Player {i} action: "))
    game.tick()
