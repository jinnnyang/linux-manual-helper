---
title: hpievents(1) - Linux man page
source: "https://linux.die.net/man/1/hpievents"
---

# hpievents(1) - Linux man page

## Name

hpievents - An openhpi sample application that polls for events.

## Synopsis

hpievents [ -t -d -x ]

## Description

hpievents polls for events in an opened HPI session. User can specify wait time for the event. User can also select the order between hpi resource (resource event) discovery and hpi event subscription.

## Options

```
where:  -t <value> - wait <value> seconds for event;
        -t SAHPI_TIMEOUT_BLOCK or BLOCK - infinite wait
        -d - call saHpiDiscover() after saHpiSubscribe()
        -x - displays eXtra debug messages
```

## HPI APIs uniquely used in this application

SaErrorT SAHPI_API saHpiSubscribe ( SAHPI_IN SaHpiSessionIdT SessionId );

SaErrorT SAHPI_API saHpiUnsubscribe ( SAHPI_IN SaHpiSessionIdT SessionId );

SaErrorT SAHPI_API saHpiEventGet ( SAHPI_IN SaHpiSessionIdT SessionId, SAHPI_IN SaHpiTimeoutT Timeout, SAHPI_OUT SaHpiEventT *Event, SAHPI_INOUT SaHpiRdrT *Rdr, SAHPI_INOUT SaHpiRptEntryT *RptEntry, SAHPI_INOUT SaHpiEvtQueueStatusT *EventQueueStatus );

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```