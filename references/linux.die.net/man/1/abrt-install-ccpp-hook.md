---
title: abrt-install-ccpp-hook(1) - Linux man page
source: "https://linux.die.net/man/1/abrt-install-ccpp-hook"
---

# abrt-install-ccpp-hook(1) - Linux man page

## Name

abrt-install-ccpp-hook - Install coredump handler.

## Synopsis

*abrt-install-ccpp-hook* install | uninstall | is-installed

## Description

*abrt-install-ccpp-hook* registers ABRT coredump handler (which saves segfault data) into kernel.

## Options

install

: Install coredump handler.

uninstall
: Uninstall coredump handler.

is-installed
: Returns 0 if handler is installed, otherwise 1.

## Authors

• ABRT team