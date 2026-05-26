---
title: "guilt-push(1): Push patches onto tree - Linux man page"
source: "https://linux.die.net/man/1/guilt-push"
---

# guilt-push(1) - Linux man page

## Name

guilt-push - Push patches onto the tree

## Synopsis

*guilt-push* [ -f ] [-a | --all | -n <num> | <patchname>]

## Options

-f

: Force the push if the patch doesn't apply cleanly

--all, -a
: Push all patches on the tree

-n <num>
: Push specified number of patches

<patchname>
: Push all patches up to and including this patch on the tree

If no patchname is given, push the next patch in the series onto the tree.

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