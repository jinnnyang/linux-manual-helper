---
title: pmdaeventnewclient(3) - Linux man page
source: "https://linux.die.net/man/3/pmdaeventnewclient"
---

# pmdaeventnewclient(3) - Linux man page

## Name

**pmdaEventNewClient** , **pmdaEventEndClient** , **pmdaEventClients** - client context tracking interfaces for event queues

## C Synopsis

```
#include <pcp/pmapi.h>
#include <pcp/impl.h>
#include <pcp/pmda.h>
```

**int pmdaEventNewClient(int** *context* **);**
**int pmdaEventEndClient(int** *context* **);**
**int pmdaEventClients(pmAtomValue *** *avp* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

A Performance Metrics Domain Agent (PMDA) that exports event records needs to track which clients are connected to it, in order that it can track which events have been sent to which clients so far. Only once an event has been sent to all monitoring tools that registered an interest can the event be discarded and any memory reclaimed.

The **[pmda](https://linux.die.net/man/3/pmda)** (3) library provides callback routines for PMDA developers to provide custom handling of client connections and disconnections. If the PMDA is making use of the event queueing mechanism provided by **[pmdaeventnewqueue](https://linux.die.net/man/3/pmdaeventnewqueue)** (3) and friends, client connections and disconnections must be tracked via calls to **pmdaEventNewClient** and **pmdaEventEndClient** respectively. This allows the library to keep track of when events can be discarded from a queue, for example, for the *context* specified. This parameter is passed into the EndContext callback directly, and for all other callbacks is available via the e_context field of the pmdaExt structure. Additionally, it can be queried at any time using **pmdaGetContext** .

Sometimes it is useful for the PMDA to export a metric indicating the current count of attached clients - this is available using the **pmdaEventClients** routine, which will fill in the *avp* pmAtomValue structure on behalf of a PMDA fetch callback routine.

## See Also

**[pmdaeventnewqueue](https://linux.die.net/man/3/pmdaeventnewqueue)** (3), **[pmdaeventnewarray](https://linux.die.net/man/3/pmdaeventnewarray)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3) and **[pmeventflagsstr](https://linux.die.net/man/3/pmeventflagsstr)** (3).

## Referenced By

**[pmdaeventaddrecord](https://linux.die.net/man/3/pmdaeventaddrecord)** (3)