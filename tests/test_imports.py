import unittest

import prettier_prints
from prettier_prints import Output, bold, red
from tests.helpers import VisualTestCase

STYLE_NAMES = [name for name in prettier_prints.__all__ if name != 'Output']


class TestTopLevelImports(VisualTestCase):
    def test_all_styles_exported(self):
        # Source of truth is Output, so a style added there but not exported fails here
        output_styles = {n for n in dir(Output) if not n.startswith('_')} - {'msg', 'out'}
        self.assertEqual(set(STYLE_NAMES), output_styles)
        self.assertEqual(len(STYLE_NAMES), len(set(STYLE_NAMES)), "duplicate names in __all__")
        self.assertEqual(len(STYLE_NAMES), 19)
        for name in STYLE_NAMES:
            with self.subTest(style=name):
                self.assertTrue(callable(getattr(prettier_prints, name)))

    def test_functions_match_output_methods(self):
        self.show("\n  top-level imports:")
        for name in STYLE_NAMES:
            with self.subTest(style=name):
                result = getattr(prettier_prints, name)('Hi')
                self.show(f"  {getattr(prettier_prints, name)(name)}")
                self.assertIsInstance(result, Output)
                self.assertEqual(str(result), str(getattr(Output().msg('Hi'), name)()))

    def test_non_str_input(self):
        self.assertEqual(str(red(42)), "\033[31m42\033[39m")
        self.assertEqual(str(red(None)), "\033[31mNone\033[39m")

    def test_empty_string(self):
        self.assertEqual(str(red('')), "\033[31m\033[39m")

    def test_chaining(self):
        self.assertEqual(str(red('x').bold()), str(Output().msg('x').red().bold()))

    def test_direct_nesting(self):
        self.assertEqual(str(bold(red('x'))), str(Output().msg('x').red().bold()))

    def test_nesting(self):
        result = red(f"a {bold('b')} c")
        self.show(f"\n  nested bold in red:  {result}")
        self.assertEqual(str(result), "\033[31ma \033[1mb\033[22m c\033[39m")


if __name__ == '__main__':
    unittest.main()
