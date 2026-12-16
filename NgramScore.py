import math

# Requires Ngram text files

class NgramScore:
    ngrams = {}
    ngrams_sum = 0
    default = 0
    key_length = 0

    def __init__(self, ngram_file):
        with open(ngram_file, encoding="ISO-8859-1", mode="r") as file:
            
            try:
                content = file.read().splitlines()
            except UnicodeDecodeError:
                print("Error reading file")
                pass

            first = True
            for line in content:
                data = line.split(' ')
                self.ngrams_sum += int(data[1])
                if first:
                    self.key_length = len(data[0])
                    first = False

            self.default = math.log10(0.01/self.ngrams_sum)

            for line in content:
                data = line.split(' ')
                self.ngrams[data[0]] = int(data[1])
                self.ngrams_sum += math.log10(int(data[1])/self.ngrams_sum)

    def score(self, text):
        score = 0
        if len(text) >= self.key_length:
            for idx in range(len(text)-self.key_length):
                key = text[idx:idx+self.key_length]
                if key in self.ngrams:
                    score += self.ngrams[key]
                else:
                    score += self.default
        return score


if __name__ == "__main__":
    # test
    ngrams3 = NgramScore("score_text/english_trigrams.txt")
    print(ngrams3.score("FORMULAONE"))
    print(ngrams3.score("GDJYHTSHKJHDHGR"))
