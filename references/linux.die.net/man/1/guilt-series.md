---
title: "guilt-series(1): Print stack of patches - Linux man page"
source: "https://linux.die.net/man/1/guilt-series"
---

# guilt-series(1) - Linux man page

## Name

guilt-series - Print the stack of patches

## Synopsis

*guilt-series* [-v | -g | -e]

## Description

Print the stack of patches on this branch.

## Options

-e

: Edit the series file.

-g
: Instead of outputting the series, start gitk and display the applied patches. Ignores the verbose flag.

-v
: Verbose output; adds an = next to the top most applied patch, and a + to all other applied patches

## Author

Written by Josef "Jeff" Sipek < **[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)** [1] >

## Documentation

Documentation by Josef "Jeff" Sipek < **[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)** [1] >

## Guilt

Part of the linkguilt:guilt[7] suite (Generated for Guilt v0.33)

## Notes

1.

[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)
: [mailto:jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)