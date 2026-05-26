---
title: "perf-lock(1): Analyze lock events - Linux man page"
source: "https://linux.die.net/man/1/perf-lock"
---

# perf-lock(1) - Linux man page

## Name

perf-lock - Analyze lock events

## Synopsis

```
perf lock  {record|report|script|info}
```

## Description

You can analyze various lock behaviours and statistics with this *perf lock* command.

: 
  ```
  'perf lock record <command>' records lock events
  between start and end <command>. And this command
  produces the file "perf.data" which contains tracing
  results of lock events.
  ```
: 
  ```
  'perf lock report' reports statistical data.
  ```
: 
  ```
  'perf lock script' shows raw lock events.
  ```
: 
  ```
  'perf lock info' shows metadata like threads or addresses
  of lock instances.
  ```

## Common Options

-i, --input=<file>

: Input file name. (default: perf.data unless stdin is a fifo)

-v, --verbose
: Be more verbose (show symbol address, etc).

-D, --dump-raw-trace
: Dump raw trace in ASCII.

## Report Options

-k, --key=<value>

: Sorting key. Possible values: acquired (default), contended, wait_total, wait_max, wait_min.

## Info Options

-t, --threads

: dump thread list in perf.data

-m, --map
: dump map of lock instances (address:name table)

## See Also

**[perf](https://linux.die.net/man/1/perf)** (1)