
def score(motifs: list[str]) -> int:
    """Return the total number of mismatches from the consensus."""
    consensus = ""

    for column in zip(*motifs):
        consensus += max("ACGT", key=column.count)

    mismatches = 0

    for motif in motifs:
        for base, expected in zip(motif, consensus):
            if base != expected:
                mismatches += 1

    return mismatches




def profile_with_pseudocounts(
    motifs: list[str],
) -> dict[str, list[float]]:
    """Build a profile matrix using pseudocount +1."""
    profile = {base: [] for base in "ACGT"}
    t = len(motifs)

    for column in zip(*motifs):
        for base in profile:
            probability = (column.count(base) + 1) / (t + 4)
            profile[base].append(probability)

    return profile
