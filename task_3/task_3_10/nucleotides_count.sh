#!/bin/bash

printf "%-20s %-7s %-7s %-7s %-7s\n" "Файл" "A" "T" "G" "C"

for file in *.fasta; do
    if [ ! -f "$file" ]; then
        continue
    fi
    if [ ! -s "$file" ]; then
        continue
    fi

    seq=$(grep -v "^>" "$file" | tr -d '\n\r')

    a=$(echo "$seq" | grep -o "A" | wc -l)
    t=$(echo "$seq" | grep -o "T" | wc -l)
    g=$(echo "$seq" | grep -o "G" | wc -l)
    c=$(echo "$seq" | grep -o "C" | wc -l)

    printf "%-20s %-7s %-7s %-7s %-7s\n" "$file" "$a" "$t" "$g" "$c"
done
