---
title: libssh2_poll(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_poll"
---

# libssh2_poll(3) - Linux man page

## Name

libssh2_poll - poll for activity on a socket, channel or listener

## Synopsis

#include <libssh2.h>

int libssh2_poll(LIBSSH2_POLLFD *fds, unsigned int nfds, long timeout);

## Description

This function is deprecated. Do note use. We encourage users to instead use the ***[poll](https://linux.die.net/man/3/poll)** (3)* or ***[select](https://linux.die.net/man/3/select)** (3)* functions to check for socket activity or when specific sockets are ready to get recevied from or send to.

Poll for activity on a socket, channel, listener, or any combination of these three types. The calling semantics for this function generally match ***[poll](https://linux.die.net/man/2/poll)** (2)* however the structure of fds is somewhat more complex in order to accommodate the disparate datatypes, POLLFD constants have been namespaced to avoid platform discrepancies, and revents has additional values defined.

## Return Value

Number of fds with interesting events.

## See Also

*****[libssh2_poll_channel_read](https://linux.die.net/man/3/libssh2_poll_channel_read)** (3)***