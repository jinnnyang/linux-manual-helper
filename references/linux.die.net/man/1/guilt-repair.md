---
title: "guilt-repair(1): Repair repository state - Linux man page"
source: "https://linux.die.net/man/1/guilt-repair"
---

# guilt-repair(1) - Linux man page

## Name

guilt-repair - Repair the repository state

## Synopsis

*guilt-repair* --full | --status

## Description

Perform various repository repairs. You must specify one mode of repair:

--full

: Tries to repair everything possible. Additionally, it resets the repository state by reseting the HEAD to what's believed to be the proper commit, and reseting the applied stack. The end result should be a repository with no patches applied.
: 
  ```
  WARNING: Running this command may result in commits and working
  directory changes being lost. You may want to create a new reference
  (e.g., branch, or reflog) to the original HEAD before using
  guilt-repair.
  ```

--status
: Upgrade the status file from old format to new.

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