"""Converts source clip ranges into a continuous frame timeline and formats non-drop-frame timecodes."""


def analyze(data):
    fps = data["fps"]
    if type(fps) is not int or fps <= 0:
        raise ValueError("positive integer frame rate required")
    def timecode(frame):
        seconds, sub = divmod(frame, fps)
        minutes, sec = divmod(seconds, 60)
        hours, minute = divmod(minutes, 60)
        return f"{hours:02}:{minute:02}:{sec:02}:{sub:02}"
    cursor, edits = 0, []
    for source, first, stop in data["clips"]:
        if first < 0 or stop <= first:
            raise ValueError("invalid source range")
        end = cursor + stop-first
        edits.append({"source": source, "record_in": timecode(cursor), "record_out": timecode(end)})
        cursor = end
    return {"frames": cursor, "edits": edits}
