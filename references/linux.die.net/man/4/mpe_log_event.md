---
title: "mpe_log_event(4): Logs event - Linux man page"
source: "https://linux.die.net/man/4/mpe_log_event"
---

# mpe_log_event(4) - Linux man page

## Name

MPE_Log_event - Logs an event

## Synopsis

```
int MPE_Log_event(event,data,string)
int event, data;
char *string;
```

## Input Parameters

**event**

- Event number

**data**

- Integer data value

**string**

- Optional string describing event

## Location

mpe_log.c