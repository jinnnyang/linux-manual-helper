---
title: "guilt-guard(1): Assign guards to patches - Linux man page"
source: "https://linux.die.net/man/1/guilt-guard"
---

# guilt-guard(1) - Linux man page

## Name

guilt-guard - Assign guards to patches

## Synopsis

*guilt-guard* [-l | --list | -n | --none | [<patchname>] [(+|-)<guard>...]]

## Description

Assign guards to the specified patch, or to the patch on top of the stack if no patch is given on the command line.

An unguarded patch is always pushed.

A positive guard begins with a +. A patch with a positive guard is pushed **only if** the guard is selected.

A negative guard begins with a -. A patch with a negative guard is always pushed, **unless** the guard is selected.

## Options

-l|--list

: List all patches and their guards

-n|--none
: Remove all guards from a patch

## Author

Written by Eric Lesh < **[eclesh@ucla.edu](mailto:eclesh@ucla.edu)** [1] >

## Documentation

Documentation by Eric Lesh < **[eclesh@ucla.edu](mailto:eclesh@ucla.edu)** [1] >

## Guilt

Part of the linkguilt:guilt[7] suite (Generated for Guilt v0.33)

## Notes

1.

[eclesh@ucla.edu](mailto:eclesh@ucla.edu)
: [mailto:eclesh@ucla.edu](mailto:eclesh@ucla.edu)