---
title: "guilt-pop(1): Pop patches from tree - Linux man page"
source: "https://linux.die.net/man/1/guilt-pop"
---

# guilt-pop(1) - Linux man page

## Name

guilt-pop - Pop patches from the tree

## Synopsis

*guilt-pop* [-f] [-a | --all | -n <num> | <patchname>]

## Options

--all, -a

: Pop all patches off the tree

-f
: Force; discards any unrefreshed changes

-n <num>
: Push specified number of patches

<patchname>
: Pop all patches up to and including this patch off the tree

If no patchname is given, pop the top-most patch.

## Author

Written by Josef "Jeff" Sipek < **[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)** [1] >

## Documentation

Documentation by Brandon Philips < **[brandon@ifup.org](mailto:brandon@ifup.org)** [2] >

## Guilt

Part of the linkguilt:guilt[7] suite (Generated for Guilt v0.33)

## Notes

1.

[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)
: [mailto:jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)

2.

[brandon@ifup.org](mailto:brandon@ifup.org)
: [mailto:brandon@ifup.org](mailto:brandon@ifup.org)