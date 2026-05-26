---
title: mpe_log_get_solo_eventid(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_log_get_solo_eventid"
---

# mpe_log_get_solo_eventid(4) - Linux man page

## Name

MPE_Log_get_solo_eventID - Get a single event number to be used to define EVENT drawable through MPE_Describe_event().

## Synopsis

```
int MPE_Log_get_solo_eventID( int *eventdef_eventID )
```

## INPUT/OUTPUT PARAMETERS

**eventdef_eventID**

: - eventID for the definition of event drawable.

## Notes

This routine is provided to ensure that users are using unique event numbers. It relies on all packages using this routine.

This function is threadsafe.

## Location