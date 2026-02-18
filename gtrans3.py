from admin_khodakivskiy import mod_deep_old as m2

print("--- Module 2: DeepTranslator (Docker) ---")
txt = "Docker is awesome"
print(f"Text: {txt}")
try:
    print(f"Translation (de): {m2.TransLate(txt, 'auto', 'de')}")
except Exception as e:
    print(f"Error: {e}")

# Функція CodeLang може не працювати в старій версії, тому просто виведемо текст
print("Running inside Docker container")