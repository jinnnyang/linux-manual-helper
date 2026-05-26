---
title: "perf-buildid-cache(1): Manage build-id cache - Linux man page"
source: "https://linux.die.net/man/1/perf-buildid-cache"
---

# perf-buildid-cache(1) - Linux man page

## Name

perf-buildid-cache - Manage build-id cache.

## Synopsis

```
perf buildid-cache <options>
```

## Description

This command manages the build-id cache. It can add and remove files to/from the cache. In the future it should as well purge older entries, set upper limits for the space used by the cache, etc.

## Options

-a, --add=

: Add specified file to the cache.

-r, --remove=
: Remove specified file from the cache.

-v, --verbose
: Be more verbose.

## See Also

**[perf-record](https://linux.die.net/man/1/perf-record)** (1), **[perf-report](https://linux.die.net/man/1/perf-report)** (1), **[perf-buildid-list](https://linux.die.net/man/1/perf-buildid-list)** (1)