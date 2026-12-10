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
    
    
    def goal_differential(self):
        return self.goals_f - self.goals_a
    

    def has_winning_record(self):
        return self.wins > self.losses
    

    def __str__(self):
        return (f"{self.year} {self.name}: {self.wins}-{self.losses} "
                f"({self.win_perc:.3f}), GD {self.goal_differential():+d}")
    

    def to_dict(self):
        return {
            "Team": self.name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "OT Losses": self.ot_losses,
            "Win %": self.win_perc,
            "Goals For": self.goals_f,
            "Goals Against": self.goals_a,
            "Goal Differential": self.goal_differential(),
            "Winning Record": self.has_winning_record()
        }