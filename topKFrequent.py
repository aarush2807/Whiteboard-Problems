# Top K Frequent Elements
# Given an integer array nums and an integer k, return the k most frequent elements.

def topKFrequent(nums, k):
    count = {}
    for num in nums:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    
    sorted_items = sorted(count.items(), key=lambda x: x[1], reverse=True)
    
    result = []
    for i in range(k):
        result.append(sorted_items[i][0])
    
    return result

