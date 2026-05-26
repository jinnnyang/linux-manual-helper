---
title: profiles(1) - Linux man page
source: "https://linux.die.net/man/1/profiles"
---

# profiles(1) - Linux man page

## Name

profiles - A utility to report and change SIDs in registry files

## Synopsis

profiles [-v] [-c SID] [-n SID] {file}

## Description

This tool is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

profiles is a utility that reports and changes SIDs in windows registry files. It currently only supports NT.

## Options

file

: Registry file to view or edit.

-v,--verbose
: Increases verbosity of messages.

-c SID1 -n SID2
: Change all occurrences of SID1 in file by SID2.

-?|--help
: Print a summary of command line options.

## Version

This man page is correct for version 3 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.

The profiles man page was written by Jelmer Vernooij.