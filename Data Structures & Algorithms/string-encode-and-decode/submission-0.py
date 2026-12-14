class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for s in strs:
            encoded += '#' + str(len(s)) + '#' + s
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = s.find('#', i + 1)
            length = int(s[i+1:j])
            start = j + 1
            end = start + length
            decoded.append(s[start:end])
            i = end
        return decoded