class MyHashSet:
    def __init__(self):
        self.buckets=[[] for _ in range(1009)]
    def add(self,key):
        bucket=self.buckets[key%len(self.buckets)]
        if key not in bucket:
            bucket.append(key)
    def remove(self,key):
        bucket=self.buckets[key%len(self.buckets)]
        if key in bucket:
            bucket.remove(key)
    def contains(self,key):
        return key in self.buckets[key%len(self.buckets)]