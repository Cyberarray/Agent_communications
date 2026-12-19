import unittest
import os

class TestAllLanguagesConsistency(unittest.TestCase):
    def test_languages_exist(self):
        langs = ['flux', 'forth_minimal', 'iota', 'lisp_minimal', 'nova', 'zeta']
        for lang in langs:
            self.assertTrue(os.path.exists(f'langs/{lang}/grammar.ebnf'), f"{lang} missing grammar")
            self.assertTrue(os.path.exists(f'langs/{lang}/interop.py'), f"{lang} missing interop.py")

if __name__ == '__main__':
    unittest.main()
