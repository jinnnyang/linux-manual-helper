---
title: show_hostdb(1) - Linux man page
source: "https://linux.die.net/man/1/show_hostdb"
---

# show_hostdb(1) - Linux man page

## Name

show:hostdb - This command displays host database configuration information.

## Synopsis

show:hostdb

## Description

The show:hostdb command displays the host database configuration information, including various timeout values and number of retries (see example below). The show:hostdb command takes no options.

## Example

When you execute the show:hostdb command, you see results in the following format:

```
traffic_shell> show:hostdb
Lookup Timeout ----------- 120 s
Foreground Timeout ------- 1440 s
Background Timeout ------- 720 s
Invalid Host Timeout ----- 0 s
Re-DNS on Reload --------- off
Resolve Attempt Timeout -- 20 s
Number of retries -------- 5
traffic_shell>
```

## See Also

config:hostdb