#!/bin/bash

read -p "Ваш вес (кг): " MASS
read -p "Ваш рост (м): " HEIGH

IMT=$(awk -v m="$MASS" -v h="$HEIGH" 'printf "%.0f", m / (h * h)')

echo "Ваш IMT: $IMT"
