---
title: perf-buildid-list(1) - Linux man page
source: "https://linux.die.net/man/1/perf-buildid-list"
---

# perf-buildid-list(1) - Linux man page

## Name

perf-buildid-list - List the buildids in a perf.data file

## Synopsis

```
perf buildid-list <options>
```

## Description

This command displays the buildids found in a perf.data file, so that other tools can be used to fetch packages with matching symbol tables for use by perf report.

It can also be used to show the build id of the running kernel or in an ELF file using -i/--input.

## Options

-H, --with-hits

: Show only DSOs with hits.

-i, --input=
: Input file name. (default: perf.data unless stdin is a fifo)

-f, --force
: Don't do ownership validation.

-k, --kernel
: Show running kernel build id.

-v, --verbose
: Be more verbose.

## See Also

**[perf-record](https://linux.die.net/man/1/perf-record)** (1), **[perf-top](https://linux.die.net/man/1/perf-top)** (1), **[perf-report](https://linux.die.net/man/1/perf-report)** (1)

## Referenced By

**[perf-archive](https://linux.die.net/man/1/perf-archive)** (1), **[perf-buildid-cache](https://linux.die.net/man/1/perf-buildid-cache)** (1), **[perf-kvm](https://linux.die.net/man/1/perf-kvm)** (1)