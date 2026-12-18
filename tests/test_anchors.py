import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from anchors import AnchorSearch, load_recipes


class AnchorTests(unittest.TestCase):
    def test_two_intermediates_and_reuse(self):
        roots = {'stop', 'match', 'cute', 'er'}
        search = AnchorSearch(roots, {'custom', 'stomach', 'customer'})
        result = search.search('customer', 3)
        pinned = json.loads((ROOT / 'references/customer-chain.json').read_text())
        self.assertEqual(result[0], pinned[0]['saved_chain'])
        saved = load_recipes(pinned)
        self.assertEqual(set(saved), {'customer', 'stomach', 'custom'})
        second_search = AnchorSearch({'ers'}, set(), saved)
        larger = second_search.search('customers', 3)
        self.assertTrue(any(p['source'] == 'custom' and 'recipe' in p
                            for plan in larger for p in plan['parts']))
        self.assertEqual(load_recipes([{'word': 'customer', 'saved_chain': result[0],
                                       'chains': result[1:]}])['customer'].parts, result[0]['parts'])

    def test_unrelated_words_and_already_known_base(self):
        search = AnchorSearch({'second', 'return', 'light', 'house', 'custom', 'er'}, set())
        for word, chunks in [('secret', ['sec', 'ret']), ('lighthouse', ['light', 'house']),
                             ('customer', ['custom', 'er'])]:
            parts = search.search(word, 1)[0]['parts']
            self.assertEqual([p['chunk'] for p in parts], chunks)
            self.assertTrue(all('recipe' not in part for part in parts))
        self.assertEqual(search.search('stomach', 2), [])

    def test_validation_and_saved_preference(self):
        search = AnchorSearch({'return', 'second', 'sector'}, set())
        plans = search.search('secret', 4)
        self.assertGreaterEqual(len(plans), 2)
        chosen = plans[-1]
        row = {'word': 'secret', 'chains': plans, 'saved_chain': chosen}
        self.assertEqual(load_recipes([row])['secret'].parts, chosen['parts'])
        invalid = copy.deepcopy(row)
        invalid['saved_chain']['parts'][0]['chunk'] = 'wrong'
        with self.assertRaises(ValueError):
            load_recipes([invalid])
        cyclic = copy.deepcopy(row)
        cyclic['saved_chain']['parts'][0]['source'] = 'secret'
        with self.assertRaises(ValueError):
            load_recipes([cyclic])


if __name__ == '__main__':
    unittest.main()
