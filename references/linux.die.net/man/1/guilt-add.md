---
title: "guilt-add(1): Add file to git/guilt - Linux man page"
source: "https://linux.die.net/man/1/guilt-add"
---

# guilt-add(1) - Linux man page

## Name

guilt-add - Add a file to git and guilt

## Synopsis

*guilt-add* <file>...

## Description

Adds the files specified to git using git-add making it available to guilt.

## Options

<files>

: Files to add

## Examples

Create and add a new file example.c

: 
  ```
  $ touch example.c
  $ guilt-add example.c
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