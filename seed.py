class prng:

    def __init__(self, seed):
        self.seed = int(seed) % 2147483647
        if self.seed <= 0:
            self.seed += 2147483646

    def next(self):
        self.seed = 16807 * self.seed % 2147483647
        return self.seed
    
    def nextFloat(self):
        return (self.next() - 1) / 2147483646
    
    def shuffleArray(self, array):
        if len(array) == 0:
            return array
        for i in range(len(array) - 1, 0, -1):
            j = int(self.nextFloat() * (i + 1))
            array[i], array[j] = array[j], array[i]
        return array
    def getCurrentSeed(self):
        return self.seed

