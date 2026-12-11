## Question 1
`ls chapter??.txt`

## Question 2
`grep Dinah chapter??.txt`

## Question 3
`grep -c Alice chapter??.txt`

## Question 4
# Count lines mentioning Alice per chapter
grep -c Alice a1_materials/chapters/chapter??.txt > alice_count.txt
# Count total lines per chapter and remove the trailing total line
wc -l a1_materials/chapters/chapter??.txt | head -n -1 > line_counts.txt
# Display both lists side by side
paste alice_count.txt line_counts.txt
# Remove temporary files
rm alice_count.txt line_counts.txt

## Question 5

```python
#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split()
    alice_part = parts[0]
    total_lines = int(parts[1])

    chapter_name, alice_str = alice_part.split(":")
    alice_lines = int(alice_str)

    proportion = alice_lines / total_lines if total_lines > 0 else 0.0
    print(f"{chapter_name}: {proportion:.4f}")

    #Run from ~/unix-assignment by piping Question 4's output into proportion.py:
    ```
grep -c Alice a1_materials/chapters/chapter??.txt > alice_count.txt && \
wc -l a1_materials/chapters/chapter??.txt | head -n -1 > line_counts.txt && \
paste alice_count.txt line_counts.txt | python3 proportion.py && \
rm alice_count.txt line_counts.txt

## Question 6

```bash
tr ' ' '\n' < a1_materials/tokenized/tokenized.txt | sort | uniq -c
```

## Question 7

We need `-n` and `-r` on the second `sort` call so that tokens are ordered by their numeric frequency from highest to lowest:

- **`-n` (`--numeric-sort`)**: Sorts lines by the numeric value of the leading frequency count rather than alphabetically (lexicographically), where numbers are compared as character strings.
- **`-r` (`--reverse`)**: Reverses the sort order so the highest counts appear first instead of lowest, allowing `head -n10` to show the most frequent tokens.

Locale/language settings affect character and punctuation ordering (and tie-breaking order when counts are equal), whereas `-n` ensures counts are compared numerically rather than as text.

## Question 8

```bash
sed -E 's/^ +//'
```

## Question 9
```bash
tr ' ' '\n' < a1_materials/tokenized/tokenized.txt | sort | uniq -c | sed -E 's/^ +//' | cut -d' ' -f1 | sort | uniq -c | sort -nr
```
## Question 10

```text
460 ,   and
427 .   ‘
397 ,   ’
330 ’   said
282 !   ’
241 ’   ‘
207 said   the
199 ,   ‘
188 .   ’
169 ‘   i
157 ?   ’
129 of   the
115 said   alice
108 ’   the
 97 in   a
 83 ,   i
 82 and   the
 79 it   was
 78 in   the
 78 alice   ,
 ```
## Question 10
 ```bash
 tr ' ' '\n' < a1_materials/tokenized/tokenized.txt > one_token_per_line
tail -n+2 one_token_per_line > tok2
tail -n+3 one_token_per_line > tok3
paste one_token_per_line tok2 tok3 | sort | uniq -c | sort -nr
```
## Question 11

```bash
tr ' ' '\n' < a1_materials/tokenized/tokenized.txt > one_token_per_line
tail -n+2 one_token_per_line > tok2
tail -n+3 one_token_per_line > tok3
paste one_token_per_line tok2 tok3 | sort | uniq -c | sort -nr

```
## Question 12
```bash
egrep -v '[^a-zA-Z[:space:][:digit:]]'
```
## Question 13
53 the   mock   turtle
30 the   march   hare
29 said   the   king
21 the   white   rabbit
20 said   the   hatter
19 said   to   herself
19 said   the   mock
18 said   the   caterpillar
17 she   went   on
17 she   said   to

## Question 14

```bash
sed -E "s/[[:alpha:]]+(-[[:alpha:]]+)*|[[:digit:]]+|[[:punct:]‘’]/ & /g" a1_materials/chapters/chapters_all.txt | tr -s '[:space:]' ' ' | sed -E 's/^ //; s/ $//'
`````