from math import isclose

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



def profile_probability(
    pattern: str,
    profile: dict[str, list[float]],
) -> float:
    """Return Pr(pattern | profile)."""
    probability = 1.0

    for i, base in enumerate(pattern):
        probability *= profile[base][i]

    return probability


def profile_most_probable_kmer(
    text: str,
    k: int,
    profile: dict[str, list[float]],
) -> str:
    """Return the first profile-most probable k-mer in text."""
    best_kmer = text[:k]
    best_probability = profile_probability(best_kmer, profile)

    for i in range(1, len(text) - k + 1):
        kmer = text[i:i + k]
        probability = profile_probability(kmer, profile)

        if probability > best_probability and not isclose(
            probability, best_probability, rel_tol=1e-14
        ):
            best_kmer = kmer
            best_probability = probability

    return best_kmer



def greedy_motif_search(
    dna: list[str],
    k: int,
) -> list[str]:
    """Return motifs found by greedy search with pseudocounts."""
    best_motifs = [text[:k] for text in dna]

    for i in range(len(dna[0]) - k + 1):
        motifs = [dna[0][i:i + k]]

        for text in dna[1:]:
            profile = profile_with_pseudocounts(motifs)
            motifs.append(profile_most_probable_kmer(text, k, profile))

        if score(motifs) < score(best_motifs):
            best_motifs = motifs

    return best_motifs
