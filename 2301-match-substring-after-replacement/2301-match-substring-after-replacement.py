class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        allowed = {}

        for old, new in mappings:
            if old not in allowed:
                allowed[old] = set()
            allowed[old].add(new)

        m = len(sub)

        for i in range(len(s) - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j]:
                    if s[i + j] not in allowed.get(sub[j], set()):
                        match = False
                        break

            if match:
                return True

        return False