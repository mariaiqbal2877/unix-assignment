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