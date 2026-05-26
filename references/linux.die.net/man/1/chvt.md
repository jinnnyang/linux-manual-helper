---
title: "chvt(1): change foreground virtual terminal - Linux man page"
source: "https://linux.die.net/man/1/chvt"
---

# chvt(1) - Linux man page

## Name

chvt - change foreground virtual terminal

## Synopsis

**chvt** *N*

## Description

The command **chvt** *N* makes */dev/ttyN* the foreground terminal. (The corresponding screen is created if it did not exist yet. To get rid of unused VTs, use ***[deallocvt](https://linux.die.net/man/1/deallocvt)** (1)* .) The key combination (Ctrl-)LeftAlt-F *N* (with *N* in the range 1-12) usually has a similar effect.

## Referenced By

**[console](https://linux.die.net/man/4/console)** (4), **[fgconsole](https://linux.die.net/man/1/fgconsole)** (1), **[openvt](https://linux.die.net/man/1/openvt)** (1), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)