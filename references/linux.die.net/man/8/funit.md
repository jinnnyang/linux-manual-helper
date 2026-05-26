---
title: "funit(8): runs frysk's JUnit testsuite - Linux man page"
source: "https://linux.die.net/man/8/funit"
---

# funit(8) - Linux man page

## Name

funit - runs frysk's JUnit testsuite

## Synopsis

**funit** [ **-r** *repeat-count* ] [ **--console** *CONSOLE_LOG=LEVEL* ] [ **--log** *LOG=LEVEL* ] [ **--arch** *arch* ] [ **-n** ] [ **--stress** ] [ **--all** ] [ **-e** *test-spec* ] [ **-i** *test-spec* ] [ *test-class* ...] [ **-timeout** *timeout* ]

## Description

**funit** runs frysk's entire JUnit testsuite, or just the specified *test-class* s.

Frysk's JUnit testsuite, in addition to testing frysk's internals, tests the stability of the underlying kernel.

-r *repeat-count*
: Run the JUnit tests *repeat-count* times.

--console *CONSOLE_LOG=LEVEL*
: Set the log CONSOLE_LOG to level LEVEL. Can set multiple logs. The LEVEL can be [ OFF | SEVERE | WARNING | INFO | CONFIG | FINE | FINER | FINEST | ALL]

--log *LOG*
: Set the log LOG to level LEVEL. Can set multiple logs. The LEVEL can be [ OFF | SEVERE | WARNING | INFO | CONFIG | FINE | FINER | FINEST | ALL]

--arch *arch*
: Specify the test cases' arch. The ARCH can be 64 or 32. If no arch is specified, arch-64 cases will be run. When the arch-32 cases are ready, all cases will be run be default.The option will take no effect in 32-bit machine.

-n

No not run any tests, instead list the classes that would have been tested.
--stress
: Run only stress tests (by default stress tests are excluded).

--all

Run all tests (by default stress tests are excluded).
-e *test-spec*
: Specify a test to exclude. Each passed option will be interpreted as the regex specification of a test to omit This option may be used multiple times.

-i *test-spec*
: Specify a test to include, overriding an omit specification. Each passed option will be interpreted as the regex specification of a test to include. This option may be used multiple times.

-timeout *timeout*
: Specify the test timeout value in seconds. Default is 5.

## Example

Run the **frysk** testsuite as a 32-bit process.

: /usr/lib/frysk/funit

Run the **frysk** testsuite as 64-bit process.
: /usr/lib64/frysk/funit

## See Also

**[frysk](https://linux.die.net/man/1/frysk)** (1) **funit** (8) **[funit-child](https://linux.die.net/man/8/funit-child)** (8) **[funit-exec](https://linux.die.net/man/8/funit-exec)** (8) **[funit-exit](https://linux.die.net/man/8/funit-exit)** (8) **[funit-threads](https://linux.die.net/man/8/funit-threads)** (8)

## Bugs

Report bugs to [http://sources.redhat.com/frysk/](http://sources.redhat.com/frysk/) : *http:/sources.redhat.com/frysk* .

## Referenced By

**[fcatch](https://linux.die.net/man/1/fcatch)** (1), **[fcore](https://linux.die.net/man/1/fcore)** (1), **[fexe](https://linux.die.net/man/1/fexe)** (1), **[fhpd](https://linux.die.net/man/1/fhpd)** (1), **[fltrace](https://linux.die.net/man/1/fltrace)** (1), **[fparser](https://linux.die.net/man/1/fparser)** (1), **[fstack](https://linux.die.net/man/1/fstack)** (1), **[fstep](https://linux.die.net/man/1/fstep)** (1), **[fsystest](https://linux.die.net/man/8/fsystest)** (8), **[ftail](https://linux.die.net/man/8/ftail)** (8), **[ftrace](https://linux.die.net/man/1/ftrace)** (1), **[funit-procmask](https://linux.die.net/man/8/funit-procmask)** (8)