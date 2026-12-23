class FootballTeam:
    def __init__(self, team_name, coach):
        self.team_name = team_name
        self.coach = coach
        self.players = []

    def add_player(self, name, position, number, age, nationality):
        self.players.append({
            "name": name,
            "position": position,
            "number": number,
            "age": age,
            "nationality": nationality
        })

    def find_player(self, number):
        for player in self.players:
            if player["number"] == number:
                return player

    def remove_player(self, number):
        player = self.find_player(number)
        if player:
            self.players.remove(player)

    def update_player(self, number, key, value):
        player = self.find_player(number)
        if player:
            player[key] = value

    def show_team(self):
        print(self.team_name, "-", self.coach)
        for player in self.players:
            print(player["number"], player["name"])

    def show_player(self, number):
        print(self.find_player(number))
        
bar = FootballTeam("FC Barcelona", "Pep Guardiola")

bar.add_player("Messi", "Forward", 10, 28, "Argentinian")
bar.add_player("Iniesta", "Midfielder",6, 35, "Spanish")
bar.add_player("Pique", "Defender", 3, 30, "Spanish" )
bar.add_player("Xavi", "Midfilder", 8, 32, "Spanish" )


bar.show_team()
bar.update_player(10, "goal", 1)
bar.show_player(10)
bar.remove_player(6)
bar.show_team()
