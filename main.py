"""Synthetic learning demo: Global Integration Performance Monitor."""
def summarise(records):
    total=len(records); ok=sum(1 for r in records if r["status"]=="ok")
    return {"total":total,"ok":ok,"rate":round(ok/total,3) if total else 0}
if __name__=="__main__":
    data=[{"status":"ok"},{"status":"blocked"},{"status":"ok"}]
    print("Global Integration Performance Monitor",summarise(data))
