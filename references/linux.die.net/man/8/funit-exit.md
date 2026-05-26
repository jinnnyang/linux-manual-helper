---
title: funit-exit(8) - Linux man page
source: "https://linux.die.net/man/8/funit-exit"
---

# funit-exit(8) - Linux man page

## Name

funit-exit - exits with specified status, or terminates with the specified signal

## Synopsis

**funit-exit** [ **-** *signal* ] [ *status* ]

## Description

**funit-exit** exits with the specified *status* or terminates with the specified *signal* .

- *signal*
: Terminate with the specified. *signal* .

*status*

Exit with the specified *status* .

## Examples

Run the 32-bit version of the **funit-exit** program.

: /usr/lib/frysk/funit-exit 0

## See Also

**[frysk](https://linux.die.net/man/1/frysk)** (1) **[funit](https://linux.die.net/man/8/funit)** (8) **[funit-child](https://linux.die.net/man/8/funit-child)** (8) **[funit-exec](https://linux.die.net/man/8/funit-exec)** (8) **funit-exit** (8) **[funit-threads](https://linux.die.net/man/8/funit-threads)** (8)

## Bugs

Report bugs to [http://sources.redhat.com/frysk/](http://sources.redhat.com/frysk/) : *http:/sources.redhat.com/frysk* .