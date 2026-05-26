---
title: perf-archive(1) - Linux man page
source: "https://linux.die.net/man/1/perf-archive"
---

# perf-archive(1) - Linux man page

## Name

perf-archive - Create archive with object files with build-ids found in perf.data file

## Synopsis

```
perf archive  [file]
```

## Description

This command runs runs perf-buildid-list --with-hits, and collects the files with the buildids found so that analisys of perf.data contents can be possible on another machine.

## See Also

**[perf-record](https://linux.die.net/man/1/perf-record)** (1), **[perf-buildid-list](https://linux.die.net/man/1/perf-buildid-list)** (1), **[perf-report](https://linux.die.net/man/1/perf-report)** (1)

## Referenced By

**[perf-inject](https://linux.die.net/man/1/perf-inject)** (1)