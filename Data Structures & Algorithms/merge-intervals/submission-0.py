def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    out = []

    for start, end in intervals:
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])

    return out