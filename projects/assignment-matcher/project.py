"""Assigns volunteers to eligible single-person shifts using augmenting paths to maximize filled shifts."""


def analyze(data):
    eligible = data["eligibility"]
    assigned = {}
    def place(volunteer, seen):
        for shift in sorted(set(eligible[volunteer]) - seen):
            if shift in seen:
                continue
            seen.add(shift)
            if shift not in assigned or place(assigned[shift], seen):
                assigned[shift] = volunteer
                return True
        return False
    for volunteer in sorted(eligible):
        place(volunteer, set())
    return dict(sorted(assigned.items()))
