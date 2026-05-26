---
title: guilt-commit(1) - Linux man page
source: "https://linux.die.net/man/1/guilt-commit"
---

# guilt-commit(1) - Linux man page

## Name

guilt-commit - Commit specified number of patches

## Synopsis

*guilt-commit* -n <num> | -a | --all

Turn specified number of bottom most patches into Git commits. This removes the the patches from the series, and status file.

## Options

--all, -a

: Commit all applied patches

-n <num>
: Commit <num> bottom most patches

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