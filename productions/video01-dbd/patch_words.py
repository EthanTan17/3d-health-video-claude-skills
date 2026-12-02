# S01 number words: align.py interpolates them (the transcriber writes digits); use the ElevenLabs raw timings / tempo 1.0901 instead
import json
d = json.load(open('words.json'))
fix = {'Dua': (0.07, 0.15), 'puluh': (0.29, 0.44), 'delapan': (0.51, 0.81), 'juta': (0.88, 1.03), 'rupiah': (1.10, 1.73)}
for w in d['words'][:5]: w[2], w[3] = fix[w[1]]
json.dump(d, open('words.json', 'w'), ensure_ascii=False)
