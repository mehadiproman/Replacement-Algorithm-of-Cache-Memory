# FIFO Cache Replacement

class FIFOcache:
    def __init__(self, capacity):
        self.capacity =capacity

        self.cache = {}
        self.queue = []

        self.hits = 0
        self.misses = 0

    def get(self, key):
        if key in self.cache:
            self.hits = self.hits + 1
        else:
            self.misses = self.misses + 1
            return None

    def put(self, key, value):
        if key in self.cache:
            self.cache[key] = value
            return
        
        if len(self.queue) >= self.capacity:
            oldest_key = self.queue.pop(0)
            del self.cache[oldest_key]


        self.cache[key] = value
        self.queue.append(key)

    def display(self):
        print("Current FIFO Queue: ", self.queue)
        print("Cache content: ", self.cache)
        print("HITS = ", self.hits, " | MISSES = ", self.misses)
        print("-" * 40)


        

print("FIFO Cache Replacement Algorithm Test")

capacity = int(input("Enter cache size: "))
cache = FIFOcache(capacity)

while True:
    print("\nChoose an operation:")
    print("1. Insert (PUT)")
    print("2. Access (GET)")
    print("3. Show Cache")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        key = input("Enter key: ")
        value = input("Enter value: ")
        cache.put(key, value)
        print("Inserted successfully.")
        cache.display()

    if choice == "2":
        key = input("Enter key: ")
        result = cache.get(key)
        if result is not None:
            print("CACHE HIT → Value:", result)
        else:
            print("CACHE MISS → Key not found.")
        cache.display()

    elif choice == "3":
        cache.display()

    elif choice == "4":
        print("Exiting programme!")
        break
    else:
        print("You choice is invalid, Try once!") 