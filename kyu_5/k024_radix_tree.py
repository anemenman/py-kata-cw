"""
Radix Tree

Implement a function which creates a radix tree ( a space-optimized trie [prefix tree] )

in which each node that is the only child is merged with its parent ( unless a word from the input ends there )

from a given list of words

using dictionaries ( aka hash tables, hash maps, maps, or objects )

where:

The dictionary keys are the nodes.
Leaf nodes are empty dictionaries.
The value for empty input is an empty dictionary.
Words are all lowercase or empty strings.
Words can contain duplicates.
Examples:
\\>>> radix_tree()
{}

\\>>> radix_tree("")
{}

\\>>> radix_tree("", "")
{}

\\>>> radix_tree("radix", "tree")
{"radix": {}, "tree": {}}

\\>>> radix_tree("ape", "apple")
{"ap": {"e": {}, "ple": {}}}

\\>>> radix_tree("apple", "applet", "apple", "ape")
{"ap": {"ple": {"t": {}}, "e": {}}}

\\>>> radix_tree("romane", "romanus", "romulus", "rubens", "rubicon", "rubicundus")
{"r": {"om": {"an": {"e": {}, "us": {}}, "ulus": {}},
       "ub": {"ens": {}, "ic": {"on": {}, "undus": {}}}}}

\\>>> radix_tree("appleabcd", "apple")
{"apple": {"abcd": {}}}
"""


def radix_tree(*words):
    if len(words) == 1 and isinstance(words[0], (list, tuple)):
        words = words[0]

    trie = {}
    for word in words:
        if word:
            node = trie
            for c in word:
                node = node.setdefault(c, {})
            node['$'] = 1

    def compress(node):
        res = {}
        for k, v in node.items():
            if k != '$':
                p = k
                while len(v) == 1 and '$' not in v:
                    k, v = next(iter(v.items()))
                    p += k
                res[p] = compress(v)
        return res

    return compress(trie)


assert radix_tree(()) == {}
assert radix_tree(("")) == {}
assert radix_tree(("ape", "apple")) == {"ap": {"e": {}, "ple": {}, }}
assert radix_tree(("ape", "appendix", "apel")) == {"ap": {"e": {"l": {}, }, "pendix": {}}}
assert radix_tree(("ape", "apple", "applet", "appendix")) == {"ap": {"e": {}, "p": {"le": {"t": {}, }, "endix": {}}}}
assert radix_tree(("romane", "romanus", "romulus")) == {"rom": {"an": {"e": {}, "us": {}, }, "ulus": {}, }, }
assert radix_tree(("romane", "romanus", "romulus", "rubens", "rubicon", "rubicundus")) == {
    "r": {"om": {"an": {"e": {}, "us": {}, }, "ulus": {}, },
          "ub": {"ens": {}, "ic": {"on": {}, "undus": {}, }, }, }, }
assert radix_tree(("test", "tester", "testers")) == {"test": {"er": {"s": {}}}}
assert radix_tree(("test", "tester", "testers", "tester")) == {"test": {"er": {"s": {}}}}
assert radix_tree(("testers", "tester", "test")) == {'test': {'er': {'s': {}}}}
