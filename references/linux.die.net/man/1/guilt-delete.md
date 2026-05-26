---
title: "guilt-delete(1): Delete patch - Linux man page"
source: "https://linux.die.net/man/1/guilt-delete"
---

# guilt-delete(1) - Linux man page

## Name

guilt-delete - Delete a patch

## Synopsis

*guilt-delete* [-f] <patchname>

## Description

Delete an unapplied patch from the series.

## Options

-f

: Remove the patch from the series and disk

<patchname>
: Name of the patch to delete.

## Examples

Delete a patch called *foobar* :

: 
  ```
  $ guilt-delete foobar
  ```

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