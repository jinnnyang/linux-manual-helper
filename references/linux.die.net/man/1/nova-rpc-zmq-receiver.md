---
title: nova-rpc-zmq-receiver(1) - Linux man page
source: "https://linux.die.net/man/1/nova-rpc-zmq-receiver"
---

# nova-rpc-zmq-receiver(1) - Linux man page

## Name

nova-rpc-zmq-receiver - Cloud controller fabric

## Receiver For 0mq Based Nova Rpc

**Author**

*[openstack@lists.launchpad.net](mailto:openstack@lists.launchpad.net)*

**Date**

2012-09-27
**Copyright**
: OpenStack LLC

**Version**
: 2012.1

**Manual section**
: 1

**Manual group**
: cloud computing

**SYNOPSIS**

: nova-rpc-zmq-receiver [options]

**DESCRIPTION**

The nova-rpc-zmq-receiver is a daemon which receives messages from remote systems on behalf of the ZeroMQ-based rpc backend (nova.rpc.impl_zmq). Messages are pulled by individual services from the message receiver daemon in round-robin or fanout mode, depending on the queue type.

**OPTIONS**

: **General options**

**FILES**

• /etc/nova/nova.conf

**SEE ALSO**

• *OpenStack Nova*

• *OpenStack Nova*

**BUGS**

• Nova is sourced in Launchpad so you can view current bugs at *OpenStack Nova*

## Author

OpenStack

## Copyright

2010-present, OpenStack, LLC