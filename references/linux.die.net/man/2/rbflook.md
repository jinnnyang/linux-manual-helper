---
title: "rbflook(2): copy of buffered LAM message packet - Linux man page"
source: "https://linux.die.net/man/2/rbflook"
---

# rbflook(2) - Linux man page

## Name

rbflook - Retrieve a copy of a buffered LAM message packet.

## Synopsis

#include <net.h>

int rbflook (int node, struct nmsg *nh, int seq);

## Description

The message packet is identified solely by a sequence number, *seq* . Sequence numbers of buffered packets are learned by a prior call to ***[rbfstate](https://linux.die.net/man/2/rbfstate)** (2)* . Note that the packets and their sequence numbers reported by ***[rbfstate](https://linux.die.net/man/2/rbfstate)** (2)* are only a snapshot of a buffer daemon's state. When *rbflook()* is called, some or all of packets reported by ***[rbfstate](https://linux.die.net/man/2/rbfstate)** (2)* may have been forwarded and new ones (with unknown sequence numbers) may have arrived. The most useful application of *rbflook()* is to debug a blocked system of processes and messages.

The *nh* argument is a network message descriptor that is only used to supply a packet buffer and maximum packet length (up to MAXNMSGLEN, defined in <net.h>). The synchronization fields of the descriptor are not used. Only the sequence number identifies the message packet.

## Errors

EWOULDBLOCK
: No message packet with the supplied sequence number could be found.

## See Also

***[rbfstate](https://linux.die.net/man/2/rbfstate)** (2)*