from typing import Iterable, Optional

class ImmutableNumberList:
    def __init__(self, elements: Iterable[int]):
        self.elements = [e for e in elements]

    def first(self) -> Optional[int]:
        return self.elements[0] if self.elements else None

    def last(self) -> Optional[int]:
        return self.elements[-1] if self.elements else None

    def length(self) -> int:
        return len(self.elements)

    def largest(self) -> Optional[int]:
        if not self.elements:
            return None
        return max(self.elements)

class SortedImmutableNumberList(ImmutableNumberList):
    def __init__(self, elements: Iterable[int]):
        super().__init__(sorted(elements))

    def largest(self) -> Optional[int]:
        return self.last()  # Faster — already sorted

    def max_gap_between_values(self) -> Optional[int]:
        if not self.elements:
            return None
        max_gap = -1
        for i in range(1, len(self.elements)):
            gap = self.elements[i] - self.elements[i - 1]
            if gap > max_gap:
                max_gap = gap
        return max_gap

values = SortedImmutableNumberList([1, 19, 7, 13, 4])
print(values.largest())           # 19
print(values.max_gap_between_values())  # 12

unsorted = ImmutableNumberList([1, 19, 7, 13, 4])
print(unsorted.largest())         # 19
# unsorted.max_gap_between_values()  # AttributeError — not defined on base class