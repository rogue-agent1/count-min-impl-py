"""Count-Min Sketch — frequency estimation in sublinear space."""
import hashlib

class CountMinSketch:
    def __init__(self, width=1000, depth=5):
        self.w, self.d = width, depth
        self.table = [[0]*width for _ in range(depth)]
    def _hash(self, item, i):
        return int(hashlib.md5(f"{item}:{i}".encode()).hexdigest(), 16) % self.w
    def add(self, item, count=1):
        for i in range(self.d):
            self.table[i][self._hash(item, i)] += count
    def estimate(self, item):
        return min(self.table[i][self._hash(item, i)] for i in range(self.d))

if __name__ == "__main__":
    cms = CountMinSketch(1000, 5)
    for _ in range(100): cms.add("hello")
    for _ in range(50): cms.add("world")
    for _ in range(10): cms.add("foo")
    assert cms.estimate("hello") >= 100
    assert cms.estimate("world") >= 50
    assert cms.estimate("foo") >= 10
    assert cms.estimate("nonexistent") < 10
    print(f"hello={cms.estimate('hello')}, world={cms.estimate('world')}, foo={cms.estimate('foo')}")
    print("All tests passed!")
