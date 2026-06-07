score = 0

def add_score(event):

    global score

    if "phone" in event.lower():
        score += 10

    elif "laptop" in event.lower():
        score += 5

    elif "multiple" in event.lower():
        score += 15

    elif "no face" in event.lower():
        score += 5

    return score

def get_score():
    return score
