#!/bin/bash

df -h | awk '
NR == 1 { next }
{
    fs  = $1
    use = $5
    sub(/%/, "", use)
    if (use + 0 > 90) {
        printf "%-25s %s\n", fs, $5
        printf "  ⚠  ПРЕДУПРЕЖДЕНИЕ: %s заполнена на %s (> 90%%)\n", fs, $5
    } else {
        printf "%-25s %s\n", fs, $5
    }
}
'
