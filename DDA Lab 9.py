# Ex. No. 9
# Efficient Bin Packing using Approximation Algorithm
# CS5303 – DAA Lab


# First Fit Algorithm
def first_fit(items, capacity=1.0):

    # Stores remaining space in each bin
    bins = []

    # Stores items placed in each bin
    bin_contents = []

    for item in items:

        placed = False

        # Check existing bins
        for i, space in enumerate(bins):

            if space >= item:

                bins[i] -= item
                bin_contents[i].append(item)

                placed = True
                break

        # If item cannot be placed, create new bin
        if not placed:

            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# First Fit Decreasing Algorithm
def first_fit_decreasing(items, capacity=1.0):

    # Sort items in decreasing order
    sorted_items = sorted(items, reverse=True)

    return first_fit(sorted_items, capacity)


# Best Fit Decreasing Algorithm
def best_fit_decreasing(items, capacity=1.0):

    # Sort items in decreasing order
    sorted_items = sorted(items, reverse=True)

    bins = []
    bin_contents = []

    for item in sorted_items:

        best_idx = -1
        best_space = float('inf')

        # Find the bin with minimum remaining space
        for i, space in enumerate(bins):

            if space >= item and space - item < best_space:

                best_space = space - item
                best_idx = i

        # Place item in the best bin
        if best_idx >= 0:

            bins[best_idx] -= item
            bin_contents[best_idx].append(item)

        # Otherwise create a new bin
        else:

            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# Display bin details
def display_bins(label, bins):

    print(f"\n{label}: {len(bins)} bins")

    for i, b in enumerate(bins, 1):

        used = sum(b)

        # Create visual bar
        bar = "#" * int(used * 20)

        print(
            f" Bin {i}: "
            f"{[round(x, 1) for x in b]} "
            f"| Used: {used:.1f} "
            f"| [{bar:<20}]"
        )


# --------------------------------------------------
# Main Program
# --------------------------------------------------

# Items to be packed
items = [
    0.5, 0.7, 0.3, 0.9, 0.2,
    0.6, 0.8, 0.4, 0.1, 0.5
]

# Bin capacity
capacity = 1.0


# Calculate lower bound
lower_bound = -(-sum(items) // capacity)


# Display input information
print(f"Items: {items}")
print(f"Capacity: {capacity}")
print(f"Sum of items: {sum(items)}")
print(f"Lower bound on bins: {int(lower_bound)}")


# Apply algorithms
ff_bins = first_fit(items, capacity)

ffd_bins = first_fit_decreasing(
    items, capacity
)

bfd_bins = best_fit_decreasing(
    items, capacity
)


# Display results
display_bins("First Fit (FF)", ff_bins)

display_bins(
    "First Fit Decreasing (FFD)",
    ffd_bins
)

display_bins(
    "Best Fit Decreasing (BFD)",
    bfd_bins
)


# Summary
print(
    f"\nSummary: "
    f"Lower Bound = {int(lower_bound)}, "
    f"FF = {len(ff_bins)}, "
    f"FFD = {len(ffd_bins)}, "
    f"BFD = {len(bfd_bins)}"
)