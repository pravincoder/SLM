def count_pairs(ids:list[int])-> dict[tuple[int,int],int]:
    """Count how often each adjacent pair of ids appears in the list of ids.
    """
    counts = {}
    for i in range(len(ids)-1):
        pair = (ids[i], ids[i+1])
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def merge_pair(
    ids: list[int],
    pair: tuple[int, int],
    new_id: int
) -> list[int]:
    """Merge all non-overlapping occurrences of a pair."""

    output = []
    i = 0

    while i < len(ids):
        if i < len(ids) - 1 and (ids[i], ids[i + 1]) == pair:
            output.append(new_id)
            i += 2
        else:
            output.append(ids[i])
            i += 1

    return output


def get_most_frequent_pair(counts: dict[tuple[int, int], int]) -> tuple[int, int]:
    """Return the pair with the highest count. Tie-break by lowest IDs."""
    return max(counts, key=lambda p: (counts[p], -p[0], -p[1]))


def build_vocab(num_merges: int) -> dict[int, bytes]:
    """Start with the 256 single-byte tokens."""
    return {i: bytes([i]) for i in range(256)}

# test 1
assert count_pairs([108, 111, 119, 108, 111, 119]) == {(108,111):2,(111,119):2,(119,108):1}
assert count_pairs([5]) == {}
assert count_pairs([]) == {}

# test 2
assert merge_pair([108,111,119,108,111,119], (108,111), 256) == [256,119,256,119]
assert merge_pair([1,1,1], (1,1), 9) == [9,1]
assert merge_pair([1,2], (9,9), 5) == [1,2]       # no match, unchanged

# test 3
assert get_most_frequent_pair({(108,111):2,(111,119):2,(119,108):1}) == (108,111)
assert get_most_frequent_pair({(5,6):1}) == (5,6)

# test 4
v = build_vocab(4)
assert len(v) == 256 and v[0] == b'\x00' and v[255] == b'\xff'