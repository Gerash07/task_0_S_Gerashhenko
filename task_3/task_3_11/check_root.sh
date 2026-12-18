#!/bin/bash

check_root() {
	local USE=$EUID
	if [ $USE -eq  0 ]; then
		echo "Это суперпользователь"
	else
		echo "Но-но-но, мистер фиш!"
		exit 1
	fi
}

check_root
