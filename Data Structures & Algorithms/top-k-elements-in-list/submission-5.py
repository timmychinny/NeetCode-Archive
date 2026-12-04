class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        scores = {}
        for num in nums:
            scores[num] = scores.get(num, 0) + 1

        sorted_scores = sorted(scores.items(), key=lambda values: values[-1], reverse=True)
        return list(map(lambda x: x[0], sorted_scores[:k]))
