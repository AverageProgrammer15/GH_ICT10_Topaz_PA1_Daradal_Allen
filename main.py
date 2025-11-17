from pyscript import display
club1 = {"Daradal, Allen", "Sang-heon Choi", "Ramon Santos", "Sean Cotioco", "John Roblox"}
club2 = {"Beatrix Vilale", "Daradal, Allen", "Sang-heon Choi", "Sean Cotioco"}
atleast_one = club1 | club2 # Students nvolved in at least one club
both_clubs = club1 & club2 # Students who belong to both clubs
only_in_first = club1 - club2 # Students who belong in first club
only_in_second = club2 - club1 # Students who belong in second club
exactly_one = club1 ^ club2 #Students who are in exactly one club

display(club1, target="output")
display(club2, target="output")

display(atleast_one, target="output")
display(both_clubs, target="output")
display(only_in_first, target="output")
display(only_in_second, target="output")
display(exactly_one, target="output")
