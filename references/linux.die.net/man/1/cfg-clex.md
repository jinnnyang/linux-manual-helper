---
title: "cfg-clex(1): clex config utility - Linux man page"
source: "https://linux.die.net/man/1/cfg-clex"
---

# cfg-clex(1) - Linux man page

## Name

cfg-clex - clex configuration utility

## Synopsis

**cfg-clex**

## Description

**cfg-clex** builds the initial configuration file for the CLEX file manager. Its use is optional. It is intended for new users running CLEX for the first time or when migrating from an older version. Once the initial configuration file is created, all further changes should be made using the CLEX's configuration panel.

## Environment

**cfg-clex** makes use of the following environment variables:

*PAGER*
: Preferred pager for the view command. If not set, *less* is chosen if available, otherwise *more* .

*EDITOR*
: Preferred editor for the edit command. If not set, *vim* is chosen if available, otherwise *vi* .

## See Also

***[clex](https://linux.die.net/man/1/clex)** (1)*