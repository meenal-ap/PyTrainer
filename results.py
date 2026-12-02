def calculate_score(results):
    correct_count = 0
    for result in results:
        if result == "Correct":
            correct_count += 1
    return correct_count

def calculate_percentage(correct_count, total_count):
    if total_count == 0:
        return 0
    else:
        percentage = correct_count / total_count * 100
        return percentage 

def format_results(correct_count, total_count, percentage):
    return (f"Your score: {correct_count}/{total_count} ({percentage}%)")