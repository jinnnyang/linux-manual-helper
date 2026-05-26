---
title: "pifconfig(8): network interface - Linux man page"
source: "https://linux.die.net/man/8/pifconfig"
---

# pifconfig(8) - Linux man page

## Name

pifconfig - display information about a network interface

## Synopsis

pifconfig [INTERFACE [INTERFACE [INTERFACE] ...]]

## Description

This script mimic ifconfig behavior, but is written purely in python and python module ethtool.

## Options

INTERFACE

: Display information about only the listed interfaces. If no interface is given all interfaces are displayed.

-h, --help
: Show help message and exit.

## See Also

**[ifconfig](https://linux.die.net/man/8/ifconfig)** (8)

## Authors

Arnaldo Carvalho de Melo <[acme@redhat.com](mailto:acme@redhat.com)>

Man page written by Miroslav Suchý <[msuchy@redhat.com](mailto:msuchy@redhat.com)>, David Sommerseth <[davids@redhat.com](mailto:davids@redhat.com)>