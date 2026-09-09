# 2025 S3 Senior Solution Plan

## Goal

After the initial setup and after every update, compute the maximum total prettiness obtainable by choosing one pen of each of the `M` colours, with permission to recolour at most one pen for that picture only.

The target complexity is `O((N + Q) log N)` time and `O(N + M)` memory.

## Core Observation

Without recolouring, the best picture uses the prettiest pen of every colour. Let:

- `best[c]` be the prettiest pen currently having colour `c`;
- `totalBest` be the sum of their prettiness values;
- `weakestBest` be the smallest prettiness among all `best[c]` pens;
- `bestUnused` be the largest prettiness among all pens that are not currently `best[c]` for their colour.

There are only two relevant choices:

1. Make no recolouring: value `totalBest`.
2. Recolour one non-best pen to replace the weakest colour-best pen: value
   `totalBest - weakestBest + bestUnused`.

Therefore:

```text
answer = max(totalBest, totalBest - weakestBest + bestUnused)
```

The second candidate is used only when a non-best pen exists. The `(prettiness, pen_id)` key makes every pen unique, including equal prettiness values.

## Data Structures

Use randomized treaps because Python has no built-in ordered set:

- `colour_roots[c]`: all pens currently assigned colour `c`, ordered by `(prettiness, pen_id)`;
- `best_set`: the current best pen of every colour, ordered by `(prettiness, pen_id)`;
- `unused_set`: every pen that is not the best pen of its current colour, ordered by `(prettiness, pen_id)`.

Maintain arrays for the current colour, current prettiness, each pen's per-colour treap node, and each colour's current best pen. Treap operations required are insertion, deletion by key, minimum, and maximum.

## Initialization

1. Read all pens and insert each pen into its colour treap.
2. For each colour, take the maximum key as its best pen.
3. Insert every colour-best pen into `best_set` and add its prettiness to `totalBest`.
4. Insert every other pen into `unused_set`.
5. Print the answer for the initial state.

## Processing Updates

### Colour update `1 i c`

Only the old and new colour groups can change their best pens.

1. Remove the old best entries for both affected colours from `best_set` and subtract their values from `totalBest`.
2. If pen `i` was non-best, remove it from `unused_set`.
3. Erase pen `i` from the old colour treap and insert it into the new colour treap.
4. Update its stored colour.
5. Recompute and insert the best pen for each affected colour.
6. Reinsert pen `i` into `unused_set` if it is not the best pen of its new colour.
7. Print the answer.

If the new colour equals the old colour, skip the update.

### Prettiness update `2 i p`

Only pen `i`'s colour group can change its best pen.

1. Remove the current colour's best entry from `best_set`, or remove pen `i` from `unused_set` if it is non-best.
2. Erase pen `i` from its colour treap.
3. Change its prettiness and reinsert it using the new `(prettiness, pen_id)` key.
4. Recompute and insert the colour's best pen.
5. Reinsert pen `i` into `unused_set` if it is no longer best.
6. Print the answer.

## Correctness Argument

For each colour, any picture that does not recolour a pen can use at most that colour's best pen, so `totalBest` is the optimal no-recolour value.

If a picture recolours one pen, all unchanged colours still require their current best pens. The recoloured pen must come from `unused_set`; using a colour-best pen cannot improve the result because replacing it would lose that pen's original colour and cannot produce a better replacement for the source colour. The destination colour should be the colour whose current best pen has the smallest prettiness, and the recoloured pen should be the globally largest unused pen. Thus every one-recolour optimum has value at most `totalBest - weakestBest + bestUnused`, and that value is achievable by assigning `bestUnused` to the weakest colour. Taking the maximum of the two cases gives the optimum.

## Complexity

Each pen is inserted into and removed from a constant number of treaps per update. Every treap operation is expected `O(log N)`, so initialization is expected `O(N log N)` and each query is expected `O(log N)`. Total expected time is `O((N + Q) log N)` with `O(N + M)` memory.

## Validation Plan

Test the implementation with:

- `M = 1`, where recolouring is never useful;
- duplicate prettiness values, verifying `(value, pen_id)` uniqueness;
- a colour update that changes the best pen in both the old and new groups;
- a prettiness update for both a current best pen and a non-best pen;
- updates that leave the pen's colour unchanged;
- a randomized small-input differential test against brute force enumeration of all valid one-recolour choices;
- the official sample cases, once their input formatting is reconstructed from the statement.