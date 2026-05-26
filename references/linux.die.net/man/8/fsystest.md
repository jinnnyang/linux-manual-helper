---
title: "fsystest(8): runs frysk's system testsuite - Linux man page"
source: "https://linux.die.net/man/8/fsystest"
---

# fsystest(8) - Linux man page

## Name

fsystest - runs frysk's system testsuite

## Synopsis

**fsystest**

## Description

**fsystest** runs frysk's system testsuite.

Frysk's system testsuite checks for regressions in the underlying system, and not regressions in frysk. For instance, this testsuite checks that the kernel correctly traces an exec system call (a problem in early 2.6.18 kernels).

## Example

/usr/lib/frysk/fsystest

## See Also

**[frysk](https://linux.die.net/man/1/frysk)** (1) **[funit](https://linux.die.net/man/8/funit)** (8)

## Bugs

Report bugs to [http://sources.redhat.com/frysk/](http://sources.redhat.com/frysk/) : *http:/sources.redhat.com/frysk* .