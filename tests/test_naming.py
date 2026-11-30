"""Naming policy checks using standard Python, without Blender."""
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'blender_object_renamer/naming.py'
spec = importlib.util.spec_from_file_location('naming', path)
naming = importlib.util.module_from_spec(spec)
spec.loader.exec_module(naming)


class Naming(unittest.TestCase):
    def test_affixes_and_count(self):
        self.assertEqual(naming.proposed_name(' Chair ', 'SM_', '_low', 10, 0, 8), 'SM_Chair_low_010')
        self.assertEqual(naming.proposed_name('Chair', '', '', 999, 1, 2), 'Chair_1000')
        self.assertEqual(naming.proposed_name('Chair', '', '', 0, 0, 2), 'Chair_000')

    def test_single_and_literal_affixes(self):
        self.assertEqual(naming.proposed_name('Chair', 'Left ', ' final', 10, 0, 1), 'Left Chair final')
        self.assertEqual(naming.proposed_name('Chair', '', '_low', 10, 0, 1, True), 'Chair_low_010')

    def test_positions_and_separators(self):
        self.assertEqual(naming.proposed_name('Bad', 'Leroy', 'Brown', 1, 0, 2, separator='.'), 'LeroyBadBrown.001')
        self.assertEqual(naming.proposed_name('Bad', 'Leroy', 'Brown', 1, 1, 2, separator='.'), 'LeroyBadBrown.002')
        self.assertEqual(naming.proposed_name('Chair', 'SM_', '_low', 10, 0, 2,
            number_position='BEFORE_SUFFIX', separator='_'), 'SM_Chair_010_low')
        self.assertEqual(naming.proposed_name('Chair', '', 'Low', 1, 0, 2,
            separator=''), 'ChairLow001')
        for position, separator in (('INVALID', '.'), ('AFTER_SUFFIX', '/')):
            with self.assertRaises(ValueError):
                naming.proposed_name('Chair', '', '', 1, 0, 2,
                    number_position=position, separator=separator)

    def test_invalid(self):
        for base, number in (('', 1), (' ', 1), ('Chair', -1), ('Chair', 1000000001)):
            with self.subTest(base=base, number=number), self.assertRaises(ValueError):
                naming.proposed_name(base, '', '', number, 0, 2)


if __name__ == '__main__':
    unittest.main()
