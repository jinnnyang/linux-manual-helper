---
title: ipsec_pf_key(5) - Linux man pagetemu
source: "https://linux.die.net/man/5/ipsec_pf_key"
---

# ipsec_pf_key(5) - Linux man page

## Name

ipsec_pf_key - lists PF_KEY sockets registered with KLIPS

## Synopsis

**cat** */proc/net/pf_key*

## Stack

Note that pf_key is only supported on the KLIPS and MAST stacks. It is not supported on any other stack.

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPglex7NZmL3PFILw85h9ec&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/b54aeb59af7942182896353c8c9cb587.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/b54aeb59af7942182896353c8c9cb587.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSBplfHB1I4GmM2Je7s2X3wqqGyrNb30HhzAU8hm-nXf6mRp93FX5uG07oV3uNbwp0Pid-rtISklhJQ1rwnQGPLlUjNlA)

/proc/net/pf_key is a read-only file which lists the presently open PF_KEY sockets on the local system and their parameters.

Each line lists one PF_KEY socket. A table entry consists of:

+

: sock pointer (sock)

+
: PID of the socket owner (pid)

+
: flag to indicate if the socket is dead (d)

+
: socket wait queue (sleep)

+
: socket pointer (socket)

+
: next socket in chain (next)

+
: previous socket in chain (prev)

+
: last socket error (e)

+
: pointer to destruct routine (destruct)

+
: is this a reused socket (r)

+
: has this socket been zapped (z)

+
: socket family to which this socket belongs (fa)

+
: local port number (n)

+
: protocol version number (p)

+
: Receive queue bytes committed (r)

+
: Transmit queue bytes committed (w)

+
: option memory allocations (o)

+
: size of send buffer in bytes (sndbf)

+
: timestamp in seconds (stamp)

+
: socket flags (Flags)

+
: socket type (Type)

+
: connection state (St)

## Examples

**c3b8c140 3553 0 c0599818 c05997fc 0 0 0 0 1 0 15 0 2 0 0 0 65535 0.103232 00000000 00000003 01**

shows that there is one pf_key socket set up that starts at **c3b8c140** , whose owning process has PID 3553, the socket is not dead, its wait queue is at **c0599818** , whose owning socket is at **c05997fc** , with no other sockets in the chain, no errors, no destructor, it is a reused socket which has not been zapped, from protocol family 15 (PF_KEY), local port number 0, protocol socket version 2, no memory allocated to transmit, receive or option queues, a send buffer of almost **64kB** , a timestamp of 0.103232, no flags set, type 3, in state 1.

## Files

/proc/net/pf_key

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_manual](https://linux.die.net/man/8/ipsec_manual)** (8), **[ipsec_eroute](https://linux.die.net/man/5/ipsec_eroute)** (5), **[ipsec_spi](https://linux.die.net/man/5/ipsec_spi)** (5), **[ipsec_spigrp](https://linux.die.net/man/5/ipsec_spigrp)** (5), **[ipsec_klipsdebug](https://linux.die.net/man/5/ipsec_klipsdebug)** (5), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8), **[ipsec_version](https://linux.die.net/man/5/ipsec_version)** (5)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Richard Guy Briggs.

## Referenced By

**[ipsec_ipsec_spi](https://linux.die.net/man/5/ipsec_ipsec_spi)** (5), **[ipsec_tncfg](https://linux.die.net/man/5/ipsec_tncfg)** (5), **[ipsec_trap_count](https://linux.die.net/man/5/ipsec_trap_count)** (5), **[ipsec_trap_sendcount](https://linux.die.net/man/5/ipsec_trap_sendcount)** (5)