def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    merged=[]
    for s,e in intervals:
        if not merged or s>merged[-1][1]:
            merged.append([s,e])
        else:
            merged[-1][1]=max(merged[-1][1],e)
    return merged
print(merge([[1,3],[2,6],[8,10],[15,18]]))
