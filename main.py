from train.train import training
from random import choice, choices

def word_choice(next_words: dict):
    word_sum = sum(next_words.values())
    words = list(next_words.keys())
    weights = list(next_words.values())
    
    return choices(words, weights=weights, k=1)[0]


if __name__ == '__main__':
    
    words_connections = training()
    # print(words_connections.keys())
    
    next_word = ''
    # word_sum = 0
    
    while True:
        word = next_word
        
        if word == '':
            word = choice(list(words_connections.keys()))
        
        
        next_word = word_choice(words_connections[word])
        # next_word = choice(list(words_connections[word].keys()))
        # word_sum = sum(words_connections[word].values())
    
        print(word, end=' ')
        
        if word == '.':
            break
        