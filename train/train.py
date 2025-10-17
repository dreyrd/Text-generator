import pandas as pd
import os

def training() -> dict:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    text_path = os.path.join(script_dir, 'memoriasBras.txt')

    with open(text_path, 'r', encoding='utf-8') as file:
        text = file.read()
        text = text.replace('\n', ' ').replace('.', ' .').replace(',', ' ,').replace('"', '').replace('?', ' ?').replace(';', ' ;').lower()
        words = text.split(' ');
        
        words = [word for word in words if word != '']


    words_connections = {}

    for i in range(len(words) - 1):
        if words[i] not in words_connections.keys():
            words_connections[words[i]] = {words[i + 1]: 1}
        else:
            if words[i + 1] not in words_connections[words[i]].keys():
                words_connections[words[i]][words[i + 1]] = 1
            else:
                words_connections[words[i]][words[i + 1]] += 1


    return words_connections
