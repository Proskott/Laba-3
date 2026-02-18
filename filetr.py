import sys

# --- ПОЧАТОК ЛАТКИ (для Python 3.13+) ---
if sys.version_info >= (3, 13):
    import email.message
    class MockCgi:
        def parse_header(self, line):
            m = email.message.Message()
            m['content-type'] = line
            return m.get_content_type(), m.get_params()
    sys.modules['cgi'] = MockCgi()
# --- КІНЕЦЬ ЛАТКИ ---

import json
import os
import re
# Імпортуємо всі модулі
from admin_khodakivskiy import mod_google, mod_deep_old, mod_deep_new

CONFIG_PATH = "files/config.json"

def main():
    # 1. Читаємо конфіг
    if not os.path.exists(CONFIG_PATH):
        print(f"Config file not found at {CONFIG_PATH}")
        return

    with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
        conf = json.load(f)

    filename = conf['text_file']
    target_lang = conf['target_language']
    module_choice = conf['module']
    output_method = conf['output']
    lim_chars = conf['limit_chars']
    lim_words = conf['limit_words']
    lim_sents = conf['limit_sentences']

    print(f"--- File Processing: {filename} ---")

    # 2. Вибір модуля
    if module_choice == "mod_google":
        mod = mod_google
    elif module_choice == "mod_deep_old":
        mod = mod_deep_old
    else:
        mod = mod_deep_new

    # 3. Читання тексту
    if not os.path.exists(filename):
        print("Text file not found!")
        return
    
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()

    # 4. Статистика та Детекція
    chars_count = len(text)
    words_count = len(text.split())
    sentences_count = len(re.split(r'[.!?]+', text)) - 1
    
    # Визначаємо мову (обережно, бо старий модуль може не вміти)
    try:
        lang_detected = mod.LangDetect(text[:100], "lang")
    except:
        lang_detected = "Unknown"

    print(f"File: {filename}")
    print(f"Size: {chars_count} chars, {words_count} words, {sentences_count} sentences")
    print(f"Language: {lang_detected}")
    print("-" * 20)

    # 5. Обрізка тексту
    process_text = text
    if chars_count > lim_chars:
        process_text = process_text[:lim_chars]
    
    words = process_text.split()
    if len(words) > lim_words:
        process_text = " ".join(words[:lim_words])
        
    sents = re.split(r'(?<=[.!?])\s+', process_text)
    if len(sents) > lim_sents:
        process_text = " ".join(sents[:lim_sents])

    # 6. Переклад
    print("Translating...")
    res_text = mod.TransLate(process_text, 'auto', target_lang)

    # 7. Вивід
    if output_method == "screen":
        print(f"\nTranslated to {target_lang} using {module_choice}:")
        print(res_text)
        print("Ok")
    elif output_method == "file":
        new_name = f"{filename.split('.')[0]}_{target_lang}.txt"
        with open(new_name, 'w', encoding='utf-8') as f:
            f.write(res_text)
        print(f"Ok. Saved to {new_name}")

if __name__ == "__main__":
    main()