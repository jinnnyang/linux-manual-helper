---
title: kstate(2) - Linux man page
source: "https://linux.die.net/man/2/kstate"
---

# kstate(2) - Linux man page

## Name

kstate - Get synchronization status of a LAM process.

## Synopsis

#include <kreq.h>

int kstate (int pid, struct kstatus *status);

## Description

The function *kstate()* enables a LAM process to inquire about the synchronization status of any process on the local node, including itself. The argument *pid* is the identifier of the process to be stated. The special identifier 0 indicates the calling process. Information returned from the daemon will be stored in the structure addressed by the *status* argument. The structure is defined in <kreq.h> as shown below.

```
struct kstatus {
        int    ks_state;
        int    ks_priority;
        int    ks_event;
        int    ks_type;
        int    ks_signal;
        int    ks_flags;
        int    ks_length;
        int    ks_fyi[KNFYI];
    };
```

Upon return from *kstate()* , the individual fields are filled with the information described below.

ks_state
: scheduling status (see below)

ks_priority
: synchronization priority (see ***[kenter](https://linux.die.net/man/2/kenter)** (2)* )

ks_event
: currently blocked or last used message event

ks_type
: currently blocked or last used message type

ks_signal
: pending signals to be delivered

ks_flags
: internal process management flags

ks_length
: currently blocked or last used message length

ks_fyi
: application specific information

The process states, defined in <kreq.h>, are described below.

KSREADY
: ready to run

KSRECV
: blocked on ***[krecv](https://linux.die.net/man/2/krecv)** (2)* to receive a message

KSSEND
: blocked on ***[ksend](https://linux.die.net/man/2/ksend)** (2)* to send a message

## Errors

ENOTPROCESS
: The process whose process identifier was passed to *kstate()* is not a LAM process.

ENOTATTACHED
: The calling process is not a LAM process.

## See Also

***[rpstate](https://linux.die.net/man/2/rpstate)** (2)*

## Referenced By

**[state](https://linux.die.net/man/1/state)** (1)