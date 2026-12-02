
# Program 19: Minimum Team Selection to Cover Required Skills

def smallest_team(required, candidates):
    skill_index = {skill: i for i, skill in enumerate(required)}
    target = (1 << len(required)) - 1

    dp = {0: []}

    for i, skills in enumerate(candidates):
        person_mask = 0

        for skill in skills:
            if skill in skill_index:
                person_mask |= 1 << skill_index[skill]

        for mask, team in list(dp.items()):
            new_mask = mask | person_mask

            if new_mask not in dp or len(dp[new_mask]) > len(team) + 1:
                dp[new_mask] = team + [i]

    return dp.get(target, [])


required = input("Enter required skills: ").split()
n = int(input("Enter number of candidates: "))

candidates = []

for i in range(n):
    skills = input(f"Enter skills of candidate {i}: ").split()
    candidates.append(skills)

result = smallest_team(required, candidates)

print("Selected Team Indices:", result)
