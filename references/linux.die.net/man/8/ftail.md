---
title: "ftail(8): runs Frysk's dogtail testsuite - Linux man page"
source: "https://linux.die.net/man/8/ftail"
---

# ftail(8) - Linux man page

## Name

ftail - runs Frysk's dogtail testsuite

## Synopsis

**ftail**

## Description

**ftail** runs Frysk's dogtail testsuite, which exercises the GNOME interface.

The dogtail testsuite exercises Frysk's GNOME interface using the current X display. To run the testsuite headless, run **ftail** using **dogtail-run-headless** .

## Exit Status

Exits with zero status if the testsuite run was successful, non-zero otherwize.

## Example

dogtail-run-headless /usr/lib/frysk/ftail

## See Also

**[funit](https://linux.die.net/man/8/funit)** (8) **[frysk](https://linux.die.net/man/1/frysk)** (1)

## Bugs

Report bugs to [http://sources.redhat.com/frysk/](http://sources.redhat.com/frysk/) : [http://sources.redhat.com/frysk](http://sources.redhat.com/frysk).