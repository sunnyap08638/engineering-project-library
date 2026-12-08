"""Selects minimum-cost cable links for a connected site plan using Kruskal's algorithm."""


def analyze(data):
    parent = {site: site for site in data["sites"]}
    def root(site):
        while parent[site] != site:
            parent[site] = parent[parent[site]]
            site = parent[site]
        return site
    selected, total = [], 0
    for cost, a, b in sorted(data["links"]):
        if a not in parent or b not in parent:
            raise ValueError("unknown site")
        left, right = root(a), root(b)
        if left != right:
            parent[left] = right
            selected.append([a, b])
            total += cost
    if len(selected) < len(parent) - 1:
        raise ValueError("disconnected sites")
    return {"cost": total, "links": selected}
