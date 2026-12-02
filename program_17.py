
# Program 17: Merge Intervals

def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])

    merged = []

    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    return merged


intervals = eval(input("Enter intervals: "))

print("Merged Intervals:", merge_intervals(intervals))
