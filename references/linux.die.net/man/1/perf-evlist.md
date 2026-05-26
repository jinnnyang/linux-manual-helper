---
title: "perf-evlist(1): event names in perf.data file - Linux man page"
source: "https://linux.die.net/man/1/perf-evlist"
---

# perf-evlist(1) - Linux man page

## Name

perf-evlist - List the event names in a perf.data file

## Synopsis

```
perf evlist <options>
```

## Description

This command displays the names of events sampled in a perf.data file.

## Options

-i, --input=

: Input file name. (default: perf.data unless stdin is a fifo)

-F, --freq=
: Show just the sample frequency used for each event.

-v, --verbose=
: Show all fields.

## See Also

**[perf-record](https://linux.die.net/man/1/perf-record)** (1), **[perf-list](https://linux.die.net/man/1/perf-list)** (1), **[perf-report](https://linux.die.net/man/1/perf-report)** (1)