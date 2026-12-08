"""Fills interior missing sensor readings using linear interpolation on actual timestamps."""


def analyze(data):
    samples = data["samples"]
    if any(samples[i][0] <= samples[i-1][0] for i in range(1,len(samples))):
        raise ValueError("timestamps must increase")
    values = [v for _, v in samples]
    last = None
    for i, (time, value) in enumerate(samples):
        if value is None:
            continue
        if last is not None:
            t0, v0 = samples[last]
            for j in range(last+1,i):
                fraction = (samples[j][0]-t0)/(time-t0)
                values[j] = round(v0+(value-v0)*fraction, 6)
        last = i
    return values
