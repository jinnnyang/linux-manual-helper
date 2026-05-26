---
title: "guilt-refresh(1): Refresh topmost applied patch - Linux man page"
source: "https://linux.die.net/man/1/guilt-refresh"
---

# guilt-refresh(1) - Linux man page

## Name

guilt-refresh - Refresh topmost applied patch

## Synopsis

*guilt-refresh* [--git] [--diffstat]

## Description

Refresh topmost applied patch with changes in the working copy.

## Options

--git

: Generate a patch which uses all the features offered by the git diff format (e.g., rename and copy detection).

--diffstat
: 
  Include a diffstat output in the patch file. Useful for cases where patches will be submitted with other tools.
  
  If the command line option is omitted, the corresponding git-config option "guilt.diffstat" will be queried. So this would enable diffstat output by default:
: 
  ```
  git config --global guilt.diffstat true
  ```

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