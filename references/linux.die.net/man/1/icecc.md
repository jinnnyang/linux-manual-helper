---
title: "icecc(1): Icecream compiler stub - Linux man page"
source: "https://linux.die.net/man/1/icecc"
---

# icecc(1) - Linux man page

## Name

icecc - Icecream compiler stub

## Synopsis

**icecc** [ **options** ] [-o OBJECT] [-c SOURCE]

## Description

icecc is the Icecream compiler stub. It gets called in place of the actual compiler and transparently routes the compile requests to the Icecream network. You shouldn't call icecc directly, but place the specific compiler stubs in your path: **export PATH=/opt/icecream/bin:$PATH** .

## See Also

icecream, scheduler, iceccd, icemon

## Author

Cornelius Schumacher