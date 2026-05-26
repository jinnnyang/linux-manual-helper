---
title: "securetty(8): add tty to /etc/securetty - Linux man page"
source: "https://linux.die.net/man/8/securetty"
---

# securetty(8) - Linux man page

## Name

securetty - add a tty to /etc/securetty

## Synopsis

**securetty *tty***

## Description

**securetty** safely adds *tty* to /etc/securetty.

## Notes

**securetty** is not normally meant to be run by hand; it is invoked by the upstart job that sets up the system serial console.

## See Also

*****[securetty](https://linux.die.net/man/5/securetty)** (5)***