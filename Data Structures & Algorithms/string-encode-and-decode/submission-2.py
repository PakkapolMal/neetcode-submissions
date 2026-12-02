class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "EMPTY LIST"
        if strs == [""]:
            return "EMPTY STRING"
        return "__".join(strs)

    def decode(self, s: str) -> List[str]:
        if s == "EMPTY LIST":
            return []
        if s == "EMPTY STRING":
            return [""]
        return s.split("__")
