import unittest
import os

class TestCrossLangConsistency(unittest.TestCase):
    def test_languages_exist(self):
        langs = ["flux", "forth_minimal", "lisp_minimal", "nova", "zeta", "iota"]
        for lang in langs:
            self.assertTrue(os.path.exists(f"langs/{lang}"), f"Language {lang} missing")

if __name__ == "__main__":
    unittest.main()
