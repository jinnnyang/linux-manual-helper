---
title: guilt-status(1) - Linux man page
source: "https://linux.die.net/man/1/guilt-status"
---

# guilt-status(1) - Linux man page

## Name

guilt-status - Print the status of files since the last refresh

## Synopsis

*guilt-status* [-a|-A] [-c|-C] [-d|-D] [-m|-M] [-r|-R] [-t|-T] [-u|-U] [-x|-X] [-n]

## Description

Each file is printed with a prefix that describes it's status.

: 
  ```
  A   added
  C   copied
  D   deleted
  M   modified
  R   renamed
  T   type change (e.g., mode)
  U   unmerged
  ?   untracked
  ```

## Options

-n

: Hide status prefix in the output

-a, -A
: Display only added files

-c, -C
: Display only copied files

-d, -D
: Display only deleted files

-m, -M
: Display only modified files

-r, -R
: Display only renamed files

-t, -T
: Display only files with a status change (e.g., mode)

-u, -U
: Display only unmerged files

-x, -X
: Display only unknown files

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