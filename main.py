from election_core import register_candidates, votetracking, show_results

print("WELCOME TO VOTEVAULT - CLASS ELECTION SYSTEM")

candidates = register_candidates()
total = votetracking(candidates)
show_results(candidates, total)