
# Program 14: Merge K Sorted Lists

import heapq

def merge_k_sorted_lists(lists):
    heap = []

    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))

    result = []

    while heap:
        value, list_index, element_index = heapq.heappop(heap)
        result.append(value)

        next_index = element_index + 1

        if next_index < len(lists[list_index]):
            next_value = lists[list_index][next_index]
            heapq.heappush(
                heap, (next_value, list_index, next_index)
            )

    return result


lists = eval(input("Enter sorted lists: "))

print("Merged Sorted List:", merge_k_sorted_lists(lists))
