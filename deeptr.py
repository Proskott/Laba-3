from admin_khodakivskiy import mod_deep_new as m3

print("--- Module 3: DeepTranslator + LangDetect ---")
txt = "Buenos dias"
print(f"Text: {txt}")
print(f"Translation (en): {m3.TransLate(txt, 'auto', 'en')}")
print(f"Detection: {m3.LangDetect(txt)}")