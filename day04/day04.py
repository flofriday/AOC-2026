import math


def mask(broken: str, verbose: bool = False) -> str:
    for size in range(1, len(broken) + 1):
        mask = ["?"] * size  # TODO: can this also just be a string
        invalid_mask = False

        for i in range(math.ceil(len(broken) / size)):
            part = broken[i * size : min(i * size + size, len(broken))]

            if verbose:
                print(f"{size=},{mask=},{part=}")

            for j in range(len(part)):
                if part[j] == "?":
                    continue

                if mask[j] == "?":
                    mask[j] = part[j]

                if mask[j] != part[j]:
                    invalid_mask = True
                    break

            if invalid_mask:
                break

        if not invalid_mask:
            break

    # Fill placeholders
    mask = "".join(mask)
    # mask = mask.replace("?", "r")
    return mask


def part1(content: str, verbose: bool = False):
    lines = content.splitlines()
    fixed_barcodes = [mask(l, verbose=verbose) for l in lines]
    if verbose:
        print(fixed_barcodes)
    required_instructions = sum([len(l) for l in fixed_barcodes])
    print(required_instructions)


def part2(content: str, verbose: bool = False):
    # Don't even know what the challenge here was
    content = content.replace("\n", "")
    barcode = mask(content, verbose=verbose)
    print(len(barcode))
