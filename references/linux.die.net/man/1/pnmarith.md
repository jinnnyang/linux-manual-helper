---
title: pnmarith(1) - Linux man page
source: "https://linux.die.net/man/1/pnmarith"
---

# pnmarith(1) - Linux man page

## Name

pnmarith - perform arithmetic on two PNM images

## Description

This program is part of ***Netpbm** (1)* .

Starting with Netpbm 10.3, **pnmarith** is obsolete. Use ***[pamarith](https://linux.die.net/man/1/pamarith)** (1)instead.*

**pamarith** is backward compatible with **pnmarith** except where your input images have different depths. **pnmarith** would convert the one with the lesser depth to have the higher depth before doing the arithmetic. With **pamarith** , you must do that step separately, using **pgmtoppm** .

## Referenced By

**[pbmmask](https://linux.die.net/man/1/pbmmask)** (1), **[pnmpaste](https://linux.die.net/man/1/pnmpaste)** (1)