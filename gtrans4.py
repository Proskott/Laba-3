import sys

# --- ПРАВИЛЬНА ЛАТКА ДЛЯ CGI (Python 3.13+) ---
if sys.version_info >= (3, 13):
    import email.message
    class MockCgi:
        def parse_header(self, line):
            m = email.message.Message()
            m['content-type'] = line
            return m.get_content_type(), m.get_params()
    sys.modules['cgi'] = MockCgi()
# ----------------------------------------------

from admin_khodakivskiy import mod_google as m1

print("--- Module 1: GoogleTrans ---")
txt = "Hello world"
print(f"Text: {txt}")

# Перевірка функції перекладу
print(f"Translation (uk): {m1.TransLate(txt, 'auto', 'uk')}")

# Перевірка таблиці (тепер вона точно з'явиться)
m1.LanguageList("screen", "Hi")