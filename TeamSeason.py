class TeamSeason:
    def __init__(
        self,
        name,
        year,
        wins,
        losses,
        ot_losses,
        win_perc,
        goals_f,
        goals_a
    ):
        self.name = name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = ot_losses
        self.win_perc = win_perc
        self.goals_f = goals_f
        self.goals_a = goals_a