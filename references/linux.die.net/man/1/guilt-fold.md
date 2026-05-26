---
title: guilt-fold(1) - Linux man page
source: "https://linux.die.net/man/1/guilt-fold"
---

# guilt-fold(1) - Linux man page

## Name

guilt-fold - Fold a specified patch into the topmost applied patch

## Synopsis

*guilt-fold* [-k] <patchname>

## Options

-k

: Do not remove the patch file.

<patchname>
: Fold this patch into the topmost applied patch. *patchname* is removed from the series, as well as from the patches directory. (A backup file is created.)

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