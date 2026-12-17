from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        encoding = [[0] * len(beginWord) for _ in range(len(wordList)+2)]
        for i in range(len(wordList)+2) :
            for j in range(len(beginWord)):
                if i == 0:
                    encoding[i][j] = ord(beginWord[j])
                elif i == 1:
                    encoding[i][j] = ord(endWord[j])
                else:
                    encoding[i][j] = ord(wordList[i-2][j])
        end_index = wordList.index(endWord) + 2
        front = {0}
        back = {end_index}
        visited_front = {0}
        visited_back = {end_index}
        candidates = [0] + list(range(2, len(wordList)+2))
        length = 1
        while front and back:
            if len(front) > len(back):
                front, back = back, front
                visited_front, visited_back = visited_back, visited_front
            next_front = set()
            for word_index in front:
                for i in candidates:
                    if i == word_index:
                        continue
                    differences = sum(encoding[word_index][j] != encoding[i][j] for j in range(len(beginWord)))
                    if differences == 1:
                        if i in back:
                            return length + 1
                        if i not in visited_front:
                            visited_front.add(i)
                            next_front.add(i)
            front = next_front
            length += 1
        return 0