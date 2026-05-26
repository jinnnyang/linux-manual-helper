---
title: "guilt-diff(1): Outputs various diffs - Linux man page"
source: "https://linux.die.net/man/1/guilt-diff"
---

# guilt-diff(1) - Linux man page

## Name

guilt-diff - Outputs various diffs

## Synopsis

*guilt-diff* [-z] [<path>...]

## Description

Outputs top-most applied diff and any additional changes in the working directory to standard output.

## Options

-z

: Output a interdiff against the top-most applied patch. This should produce the same diff as "guilt-new -f foo".

<path>...
: Restrict diff output to a given set of files.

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