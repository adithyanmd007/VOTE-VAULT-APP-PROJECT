def register_candidates():
    candidates = {}
    while True:
        try:
            numberofcandidates = int(input("Enter the Number of Candidates: "))
            if numberofcandidates <= 0:
                print("Please enter a number greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")

    for i in range(1, numberofcandidates + 1):
        cname = input("Enter the Name of the Candidate: ")
        strippedname = cname.strip().title()
        if strippedname == "":
            print("Candidate name cannot be empty!")
        elif strippedname in candidates:
            print("Candidate already registered!")
        else:
            candidates[strippedname] = 0
    print(candidates)
    return candidates


def votetracking(candidates):
    votertracker = set()
    print(" -----------------VOTING STARTED-----------------")
    print('Type "END" to stop the voting')
    while True:
        rnum = input("Enter your Roll Number: ")
        strippedrnum = rnum.strip().upper()
        if strippedrnum == "END":
            print("Voting has ended")
            break
        elif strippedrnum == "":
            print("Enter a Valid Roll Number: ")
            continue
        elif strippedrnum in votertracker:
            print("Roll Number already Voted!")
            continue
        for i in candidates:
            print(i)
        votedcandidate = input("Enter the Candidate for which you want to Vote: ")
        vcandidate = votedcandidate.strip().title()
        if vcandidate in candidates:
            candidates[vcandidate] += 1
            votertracker.add(strippedrnum)
            print("Vote Recorded!")
        else:
            print("Candidate Does Not Exist!")
    return len(votertracker)


def show_results(candidates, total, filename="election_results.txt"):
    f = open(filename, "w")
    if total == 0:
        a = "No Votes were cast"
        print(a)
        f.write(a)
        f.close()
        return
    header = "\n--- VOTEVAULT ELECTION RESULTS ---\nTotal Votes Cast: " + str(total)
    print(header)
    f.write(header + "\n----------------------------------\n")
    highest = -1
    Winner = ""
    for name in candidates:
        votes = candidates[name]
        percentage = votes / total * 100
        per = round(percentage, 2)
        b = name + " : " + str(votes) + " vote(s) (" + str(per) + "%)"
        print(b)
        f.write(b + "\n")
        if votes > highest:
            highest = votes
            Winner = name
        elif votes == highest:
            Winner = Winner + " & " + name
    final_winner = "----------------------------------\nWinner: " + Winner
    print(final_winner)
    f.write(final_winner + "\n")
    f.close()