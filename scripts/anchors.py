"""Bounded spelling plans over words the learner can use as anchors."""
from collections import ChainMap, defaultdict
from dataclasses import dataclass
from heapq import nsmallest


def forms(word):
    """Keep at least half a word (two letters minimum), or delete one inside."""
    yield word, 'whole', 0
    for size in range(max(2, (len(word) + 1) // 2), len(word)):
        yield word[:size], 'prefix', size
        yield word[-size:], 'suffix', size
    if len(word) >= 4:
        for i in range(1, len(word) - 1):
            yield word[:i] + word[i + 1:], 'delete', i


@dataclass
class Plan:
    cost: float
    parts: list
    sources: frozenset

    def export(self):
        return {'cost': round(self.cost, 5), 'parts': self.parts}


def part_cost(word, chunk, op, plan):
    # One retrieval per chunk; charge more for editing or a preparatory step.
    edit = 0 if op == 'whole' else 0.4 + 0.15 * (len(word) - len(chunk))
    return 1 + edit + (0.25 if op == 'delete' else 0) + (0.36 * plan.cost if plan else 0)


def index_source(index, word, plan=None):
    for chunk, op, at in forms(word):
        cost = part_cost(word, chunk, op, plan)
        index[chunk].append((cost, word, op, at, plan))


def paths(word, index, k):
    # k-best paths to each spelling position. Later extensions have additive costs.
    best = [[] for _ in range(len(word) + 1)]
    best[0] = [(0, [])]
    for end in range(2, len(word) + 1):
        candidates = []
        for start in range(end - 1):
            if not best[start] or (start == 0 and end == len(word)):
                continue
            chunk = word[start:end]
            valid = (edge for edge in index.get(chunk, ())
                     if edge[1] != word and (not edge[4] or word not in edge[4].sources))
            for edge in nsmallest(k, valid, key=lambda e: e[:4]):
                for cost, previous in best[start]:
                    candidates.append((cost + edge[0], previous + [(chunk, edge)]))
        best[end] = nsmallest(k, candidates, key=lambda entry: entry[0])
    plans = []
    for cost, path in best[-1]:
        parts, sources = [], set()
        for chunk, (_, source, op, at, parent) in path:
            part = dict(chunk=chunk, source=source, op=op, at=at)
            sources.add(source)
            if parent:
                part['recipe'] = parent.parts
                sources.update(parent.sources)
            parts.append(part)
        plans.append(Plan(cost, parts, frozenset(sources)))
    return plans


def load_recipes(rows):
    """Replay saved operations, including nested prerequisites, before reusing them."""
    saved = {}
    preferred = {}

    def visit(word, parts, parents):
        if word in parents or not isinstance(parts, list) or len(parts) < 2:
            raise ValueError('invalid or cyclic saved recipe')
        chunks, sources, cost = [], set(), 0
        for part in parts:
            source, chunk, op, at = (part[key] for key in ('source', 'chunk', 'op', 'at'))
            if not source.isascii() or not source.isalpha() or source in parents | {word}:
                raise ValueError('invalid saved source')
            if (chunk, op, at) not in forms(source):
                raise ValueError('saved operation does not produce its chunk')
            parent = visit(source, part['recipe'], parents | {word}) if 'recipe' in part else None
            sources.add(source)
            if parent:
                sources.update(parent.sources)
            cost += part_cost(source, chunk, op, parent)
            chunks.append(chunk)
        if ''.join(chunks) != word:
            raise ValueError('saved chunks do not reconstruct ' + word)
        plan = Plan(cost, parts, frozenset(sources))
        if word not in saved or cost < saved[word].cost:
            saved[word] = plan
        return plan

    for row in rows:
        word = row['word']
        for plan in row.get('chains', []):
            visit(word, plan['parts'], set())
        if 'saved_chain' in row:
            preferred[word] = visit(word, row['saved_chain']['parts'], set())
    saved.update(preferred)
    return saved


class AnchorSearch:
    def __init__(self, roots, vocabulary, saved=None, via=None):
        self.base = defaultdict(list)
        self.direct = {}
        self.roots = set(roots)
        self.saved = saved or {}
        for word in sorted(self.roots):
            index_source(self.base, word)
        for word, plan in self.saved.items():
            if word not in self.roots:
                index_source(self.base, word, plan)
        self.donors = defaultdict(set)
        for word in sorted(set(vocabulary if via is None else via) - self.roots):
            for chunk, _, _ in forms(word):
                if len(chunk) >= 4:
                    self.donors[chunk].add(word)

    def search(self, target, k):
        # Discover plausible dependencies backwards. A bridge must supply >=4 letters.
        layers = [{target}]
        for _ in range(2):
            found = set()
            for word in layers[-1]:
                for i in range(len(word)):
                    for j in range(i + 4, len(word) + 1):
                        if j - i != len(word):
                            found.update(self.donors.get(word[i:j], ()))
            layers.append(found - {target})
        # Build bottom-up; keep k alternatives per intermediate and share direct results across targets.
        extra = {}
        recipes = {}
        index = ChainMap(extra, self.base)
        for depth, needed in enumerate((layers[2] | layers[1], layers[1])):
            for word in sorted(needed - self.saved.keys()):
                if depth == 0:
                    key = (word, k)
                    if key not in self.direct:
                        self.direct[key] = paths(word, self.base, k)
                    recipes[word] = self.direct[key]
                else:
                    recipes[word] = paths(word, index, k)
            bridges = defaultdict(list)
            for source, plans in sorted(recipes.items()):
                for plan in plans:
                    index_source(bridges, source, plan)
            extra.clear()
            extra.update({chunk: edges + self.base.get(chunk, []) for chunk, edges in bridges.items()})
        return [p.export() for p in paths(target, index, k)]


def render_chain(word, parts):
    lines = []
    def walk(target, recipe):
        pieces = []
        for part in recipe:
            source, op, at = part['source'], part['op'], part['at']
            if 'recipe' in part:
                walk(source, part['recipe'])
            if op == 'whole':
                pieces.append(source)
            else:
                action = {'prefix': f'取前{at}位', 'suffix': f'取后{at}位',
                          'delete': f'去第{at + 1}位'}[op]
                pieces.append(f"{source}（{action} → {part['chunk']}）")
        line = ' + '.join(pieces) + ' → ' + target
        if line not in lines:
            lines.append(line)
    walk(word, parts)
    return '；'.join(lines)
