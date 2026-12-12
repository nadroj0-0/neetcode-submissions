class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        letters = [[0] * 26 for _ in range(len(strs))]
        group = {}
        for i in range(len(strs)):
            for j in range(len(strs[i])):
                letters[i][ord(strs[i][j])-ord('a')] += 1
            if tuple(letters[i]) not in group:
                group[tuple(letters[i])] = []       
            group[tuple(letters[i])].append(strs[i])
        return list(group.values())   
        