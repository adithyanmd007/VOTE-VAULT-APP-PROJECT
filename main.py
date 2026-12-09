print("WELCOME TO VOTEVAULT - CLASS ELECTION SYSTEM")

def register_candidates():
    candidates={}
    numberofcandidates=int(input("Enter the Number of Candidates: "))
    for i in range(1,numberofcandidates+1):
        cname=input("Enter the Name of the Candidate: ")
        strippedname=cname.strip().title()
        candidates[strippedname]= 0
    print(candidates)
    return candidates

register_candidates()