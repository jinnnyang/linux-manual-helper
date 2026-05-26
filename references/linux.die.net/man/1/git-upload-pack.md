---
title: git-upload-pack(1) - Linux man page
source: "https://linux.die.net/man/1/git-upload-pack"
---

# git-upload-pack(1) - Linux man page

## Name

git-upload-pack - Send objects packed back to git-fetch-pack

## Synopsis

*git-upload-pack* [--strict] [--timeout=<n>] <directory>

## Description

Invoked by *git fetch-pack* , learns what objects the other side is missing, and sends them after packing.

This command is usually not invoked directly by the end user. The UI for the protocol is on the *git fetch-pack* side, and the program pair is meant to be used to pull updates from a remote repository. For push operations, see *git send-pack* .

## Options

--strict

: Do not try <directory>/.git/ if <directory> is no git directory.

--timeout=<n>
: Interrupt transfer after <n> seconds of inactivity.

<directory>
: The repository to sync from.

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by Junio C Hamano.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)