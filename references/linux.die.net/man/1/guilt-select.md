---
title: guilt-select(1) - Linux man page
source: "https://linux.die.net/man/1/guilt-select"
---

# guilt-select(1) - Linux man page

## Name

guilt-select - Select guards to apply when pushing patches

## Synopsis

*guilt-select* [ -n | --none | -s | --series | [--pop|--reapply] <guards...> ]

## Description

Select guards to apply when pushing patches.

Guards are selected without the + or - prefix. Patches are applied in the following way:

: • An unguarded patch is always applied.
: • A patch with a positive guard is applied **only** if the guard is selected with guilt-select.
: • A patch with a negative guard is applied **unless** the guard is selected with guilt-select.

## Options

-n|--none

: Remove all selected guards

--pop
: Pop back to the first guarded patch

--reapply
: Pop back to first guarded patch, select a new guard, and push

-s|--series
: List all guards listed in the series file

## Author

Written by Eric Lesh < **[eclesh@ucla.edu](mailto:eclesh@ucla.edu)** [1] >

## Documentation

Documentation by Eric Lesh < **[eclesh@ucla.edu](mailto:eclesh@ucla.edu)** [1] >

## Guilt

Part of the linkguilt:guilt[7] suite (Generated for Guilt v0.33)

## Notes

1.

[eclesh@ucla.edu](mailto:eclesh@ucla.edu)
: [mailto:eclesh@ucla.edu](mailto:eclesh@ucla.edu)