import json
from mytranslator import gtrans_module

with open('config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

text_file = config['text_file']
lang = config['language']
module = config['module']
output = config['output']

with open(text_file, 'r', encoding='utf-8') as f:
    text = f.read()

if module == 'gtrans_module':
    translated = gtrans_module.TransLate(text, 'auto', lang)
    if output == 'screen':
        print(translated)
    else:
        out_file = text_file.replace('.txt', f'_{lang}.txt')
        with open(out_file, 'w', encoding='utf-8') as out:
            out.write(translated)
        print('Ok')
