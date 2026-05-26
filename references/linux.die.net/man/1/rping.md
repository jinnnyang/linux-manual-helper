---
title: rping(1) - Linux man page
source: "https://linux.die.net/man/1/rping"
---

# rping(1) - Linux man page

## Name

rping - RDMA CM connection and RDMA ping-pong test.

## Synopsis

```
rping -s [-v] [-V] [-d] [-P] [-a address] [-p port]
        [-C message_count] [-S message_size]
rping -c [-v] [-V] [-d] -a address [-p port]
        [-C message_count] [-S message_size]
```

## Description

Establishes a reliable RDMA connection between two nodes using the librdmacm, optionally performs RDMA transfers between the nodes, then disconnects.

## Options

-s
: Run as the server.

-c
: Run as the client.

-a address
: On the server, specifies the network address to bind the connection to. On the client, specifies the server address to connect to.

-p
: Port number for listening server.

-v
: Display ping data.

-V
: Validate ping data.

-d
: Display debug information.

-C message_count
: The number of messages to transfer over each connection. (default infinite)

-S message_size
: The size of each message transferred, in bytes. (default 100)

-P
: Run the server in persistent mode. This allows multiple rping clients to connect to a single server instance. The server will run until killed.

## Notes

Because this test maps RDMA resources to userspace, users must ensure that they have available system resources and permissions. See the libibverbs README file for additional details.

## See Also

***[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)* , ***[ucmatose](https://linux.die.net/man/1/ucmatose)** (1)* , ***[udaddy](https://linux.die.net/man/1/udaddy)** (1)* , ***[mckey](https://linux.die.net/man/1/mckey)** (1)*

## Referenced By

**[rdma_client](https://linux.die.net/man/1/rdma_client)** (1), **[rdma_server](https://linux.die.net/man/1/rdma_server)** (1), **[rdma_xclient](https://linux.die.net/man/1/rdma_xclient)** (1), **[rdma_xserver](https://linux.die.net/man/1/rdma_xserver)** (1)