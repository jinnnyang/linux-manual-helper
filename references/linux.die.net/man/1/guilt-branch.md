---
title: "guilt-branch(1): Branch entire patch series - Linux man page"
source: "https://linux.die.net/man/1/guilt-branch"
---

# guilt-branch(1) - Linux man page

## Name

guilt-branch - Branch the entire patch series

## Synopsis

*guilt-branch* [<new_name>]

## Description

Create a copy of the entire branch patch directory (.git/patches/<branch>) to (.git/patches/<new_name>), create a new git branch <new_name> and check it out.

## Options

<new_name>

: The name of the new branch to create. If not specified, the current branch name is appended with the current year, month and day.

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