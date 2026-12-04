class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = {}
        for string in strs:
            key = tuple(sorted(string))
            if key not in anagram_map:
                anagram_map[key] = []
            anagram_map[key].append(string)

        return list(anagram_map.values())