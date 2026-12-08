import unittest

from comment_scanner.parsers import common, python_parser


def extract(code):
    return [(c.text(), c.line_number(), c.is_multiline())
            for c in python_parser.extract_comments(code)]


class PythonParserTest(unittest.TestCase):

    def test_comments(self):
        code = '"""Module."""\nx = 1  # one\ns = """not a comment"""\n'
        self.assertEqual(extract(code), [('Module.', [1], True), (' one', 2, False)])

    def test_prefixed_docstrings(self):
        code = 'def f():\n    r"""Raw \\d."""\n    U\'\'\'Unicode.\'\'\'\n'
        self.assertEqual(extract(code),
                         [('Raw \\d.', [2], True), ('Unicode.', [3], True)])

    def test_unterminated_string(self):
        with self.assertRaises(common.TokenizeError):
            extract('"""open\n')

    def test_inconsistent_indentation(self):
        with self.assertRaises(common.TokenizeError):
            extract('def f():\n    x = 1\n  y = 2\n')


if __name__ == '__main__':
    unittest.main()
