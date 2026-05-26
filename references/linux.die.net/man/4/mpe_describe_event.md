---
title: mpe_describe_event(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_describe_event"
---

# mpe_describe_event(4) - Linux man page

## Name

MPE_Describe_event - Create log record describing an event type

## Synopsis

```
int MPE_Describe_event( event, name )
int event;
char *name;
```

## Input Parameters

**event**

- Event number

**name**

- String describing the event.

## See Also

MPE_Log_get_event_number

## Location

mpe_log.c