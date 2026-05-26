---
title: "zmq_socket(3): create 0MQ socket - Linux man page"
source: "https://linux.die.net/man/3/zmq_socket"
---

# zmq_socket(3) - Linux man page

## Name

zmq_socket - create 0MQ socket

## Synopsis

**void *zmq_socket (void** **context* **, int** *type* **);**

## Description

The *zmq_socket()* function shall create a 0MQ socket within the specified *context* and return an opaque handle to the newly created socket. The *type* argument specifies the socket type, which determines the semantics of communication over the socket.

The newly created socket is initially unbound, and not associated with any endpoints. In order to establish a message flow a socket must first be connected to at least one endpoint with **[zmq_connect](https://linux.die.net/man/3/zmq_connect)** (3), or at least one endpoint must be created for accepting incoming connections with **[zmq_bind](https://linux.die.net/man/3/zmq_bind)** (3).

**Key differences to conventional sockets** . Generally speaking, conventional sockets present a *synchronous* interface to either connection-oriented reliable byte streams (SOCK_STREAM), or connection-less unreliable datagrams (SOCK_DGRAM). In comparison, 0MQ sockets present an abstraction of an asynchronous *message queue* , with the exact queueing semantics depending on the socket type in use. Where conventional sockets transfer streams of bytes or discrete datagrams, 0MQ sockets transfer discrete *messages* .

0MQ sockets being *asynchronous* means that the timings of the physical connection setup and tear down, reconnect and effective delivery are transparent to the user and organized by 0MQ itself. Further, messages may be *queued* in the event that a peer is unavailable to receive them.

Conventional sockets allow only strict one-to-one (two peers), many-to-one (many clients, one server), or in some cases one-to-many (multicast) relationships. With the exception of *ZMQ_PAIR* , 0MQ sockets may be connected **to multiple endpoints** using *zmq_connect()* , while simultaneously accepting incoming connections **from multiple endpoints** bound to the socket using *zmq_bind()* , thus allowing many-to-many relationships.

**Thread safety** . 0MQ *sockets* are *not* thread safe. Applications MUST NOT use a socket from multiple threads except after migrating a socket from one thread to another with a "full fence" memory barrier.

**Socket types** . The following sections present the socket types defined by 0MQ, grouped by the general *messaging pattern* which is built from related socket types.

**Request-reply pattern**

The request-reply pattern is used for sending requests from a ZMQ_REQ *client* to one or more ZMQ_REP *services* , and receiving subsequent replies to each request sent.

**ZMQ_REQ**
: 
  A socket of type *ZMQ_REQ* is used by a *client* to send requests to and receive replies from a *service* . This socket type allows only an alternating sequence of *zmq_send(request)* and subsequent *zmq_recv(reply)* calls. Each request sent is round-robined among all *services* , and each reply received is matched with the last issued request.
  
  When a *ZMQ_REQ* socket enters the *mute* state due to having reached the high water mark for all *services* , or if there are no *services* at all, then any **[zmq_send](https://linux.die.net/man/3/zmq_send)** (3) operations on the socket shall block until the *mute* state ends or at least one *service* becomes available for sending; messages are not discarded.
  
  **Table 1. Summary of ZMQ_REQ characteristics**

**ZMQ_REP**
: 
  A socket of type *ZMQ_REP* is used by a *service* to receive requests from and send replies to a *client* . This socket type allows only an alternating sequence of *zmq_recv(request)* and subsequent *zmq_send(reply)* calls. Each request received is fair-queued from among all *clients* , and each reply sent is routed to the *client* that issued the last request. If the original requester doesn't exist any more the reply is silently discarded.
  
  When a *ZMQ_REP* socket enters the *mute* state due to having reached the high water mark for a *client* , then any replies sent to the *client* in question shall be dropped until the mute state ends.
  
  **Table 2. Summary of ZMQ_REP characteristics**

**ZMQ_DEALER**
: 
  A socket of type *ZMQ_DEALER* is an advanced pattern used for extending request/reply sockets. Each message sent is round-robined among all connected peers, and each message received is fair-queued from all connected peers.
  
  When a *ZMQ_DEALER* socket enters the *mute* state due to having reached the high water mark for all peers, or if there are no peers at all, then any **[zmq_send](https://linux.die.net/man/3/zmq_send)** (3) operations on the socket shall block until the mute state ends or at least one peer becomes available for sending; messages are not discarded.
  
  When a *ZMQ_DEALER* socket is connected to a *ZMQ_REP* socket each message sent must consist of an empty message part, the *delimiter* , followed by one or more *body parts* .
  
  Deprecated alias: *ZMQ_XREQ* .
  
  **Table 3. Summary of ZMQ_DEALER characteristics**

**ZMQ_ROUTER**
: 
  A socket of type *ZMQ_ROUTER* is an advanced socket type used for extending request/reply sockets. When receiving messages a *ZMQ_ROUTER* socket shall prepend a message part containing the *identity* of the originating peer to the message before passing it to the application. Messages received are fair-queued from among all connected peers. When sending messages a *ZMQ_ROUTER* socket shall remove the first part of the message and use it to determine the *identity* of the peer the message shall be routed to. If the peer does not exist anymore the message shall be silently discarded by default, unless *ZMQ_ROUTER_BEHAVIOR* socket option is set to *1* .
  
  When a *ZMQ_ROUTER* socket enters the *mute* state due to having reached the high water mark for all peers, then any messages sent to the socket shall be dropped until the mute state ends. Likewise, any messages routed to a peer for which the individual high water mark has been reached shall also be dropped.
  
  When a *ZMQ_REQ* socket is connected to a *ZMQ_ROUTER* socket, in addition to the *identity* of the originating peer each message received shall contain an empty *delimiter* message part. Hence, the entire structure of each received message as seen by the application becomes: one or more *identity* parts, *delimiter* part, one or more *body parts* . When sending replies to a *ZMQ_REQ* socket the application must include the *delimiter* part.
  
  Deprecated alias: *ZMQ_XREP* .
  
  **Table 4. Summary of ZMQ_ROUTER characteristics**

**Publish-subscribe pattern**

The publish-subscribe pattern is used for one-to-many distribution of data from a single *publisher* to multiple *subscribers* in a fan out fashion.

**ZMQ_PUB**
: 
  A socket of type *ZMQ_PUB* is used by a *publisher* to distribute data. Messages sent are distributed in a fan out fashion to all connected peers. The **[zmq_recv](https://linux.die.net/man/3/zmq_recv)** (3) function is not implemented for this socket type.
  
  When a *ZMQ_PUB* socket enters the *mute* state due to having reached the high water mark for a *subscriber* , then any messages that would be sent to the *subscriber* in question shall instead be dropped until the mute state ends. The *zmq_send()* function shall never block for this socket type.
  
  **Table 5. Summary of ZMQ_PUB characteristics**

**ZMQ_SUB**
: 
  A socket of type *ZMQ_SUB* is used by a *subscriber* to subscribe to data distributed by a *publisher* . Initially a *ZMQ_SUB* socket is not subscribed to any messages, use the *ZMQ_SUBSCRIBE* option of **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3) to specify which messages to subscribe to. The *zmq_send()* function is not implemented for this socket type.
  
  **Table 6. Summary of ZMQ_SUB characteristics**

**ZMQ_XPUB**
: 
  Same as ZMQ_PUB except that you can receive subscriptions from the peers in form of incoming messages. Subscription message is a byte 1 (for subscriptions) or byte 0 (for unsubscriptions) followed by the subscription body.
  
  **Table 7. Summary of ZMQ_XPUB characteristics**

**ZMQ_XSUB**
: 
  Same as ZMQ_SUB except that you subscribe by sending subscription messages to the socket. Subscription message is a byte 1 (for subscriptions) or byte 0 (for unsubscriptions) followed by the subscription body.
  
  **Table 8. Summary of ZMQ_XSUB characteristics**

**Pipeline pattern**

The pipeline pattern is used for distributing data to *nodes* arranged in a pipeline. Data always flows down the pipeline, and each stage of the pipeline is connected to at least one *node* . When a pipeline stage is connected to multiple *nodes* data is round-robined among all connected *nodes* .

**ZMQ_PUSH**
: 
  A socket of type *ZMQ_PUSH* is used by a pipeline *node* to send messages to downstream pipeline *nodes* . Messages are round-robined to all connected downstream *nodes* . The *zmq_recv()* function is not implemented for this socket type.
  
  When a *ZMQ_PUSH* socket enters the *mute* state due to having reached the high water mark for all downstream *nodes* , or if there are no downstream *nodes* at all, then any **[zmq_send](https://linux.die.net/man/3/zmq_send)** (3) operations on the socket shall block until the mute state ends or at least one downstream *node* becomes available for sending; messages are not discarded.
  
  **Table 9. Summary of ZMQ_PUSH characteristics**

**ZMQ_PULL**
: 
  A socket of type *ZMQ_PULL* is used by a pipeline *node* to receive messages from upstream pipeline *nodes* . Messages are fair-queued from among all connected upstream *nodes* . The *zmq_send()* function is not implemented for this socket type.
  
  **Table 10. Summary of ZMQ_PULL characteristics**

**Exclusive pair pattern**

The exclusive pair pattern is used to connect a peer to precisely one other peer. This pattern is used for inter-thread communication across the inproc transport.

**ZMQ_PAIR**
: 
  A socket of type *ZMQ_PAIR* can only be connected to a single peer at any one time. No message routing or filtering is performed on messages sent over a *ZMQ_PAIR* socket.
  
  When a *ZMQ_PAIR* socket enters the *mute* state due to having reached the high water mark for the connected peer, or if no peer is connected, then any **[zmq_send](https://linux.die.net/man/3/zmq_send)** (3) operations on the socket shall block until the peer becomes available for sending; messages are not discarded.
: 
  **Note**
  
  *ZMQ_PAIR* sockets are designed for inter-thread communication across the **[zmq_inproc](https://linux.die.net/man/7/zmq_inproc)** (7) transport and do not implement functionality such as auto-reconnection. *ZMQ_PAIR* sockets are considered experimental and may have other missing or broken aspects.
: **Table 11. Summary of ZMQ_PAIR characteristics**

## Return Value

The *zmq_socket()* function shall return an opaque handle to the newly created socket if successful. Otherwise, it shall return NULL and set *errno* to one of the values defined below.

## Errors

**EINVAL**

: The requested socket *type* is invalid.

**EFAULT**
: The provided *context* is invalid.

**EMFILE**
: The limit on the total number of open 0MQ sockets has been reached.

**ETERM**
: The context specified was terminated.

## See Also

**[zmq_init](https://linux.die.net/man/3/zmq_init)** (3) **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3) **[zmq_bind](https://linux.die.net/man/3/zmq_bind)** (3) **[zmq_connect](https://linux.die.net/man/3/zmq_connect)** (3) **[zmq_send](https://linux.die.net/man/3/zmq_send)** (3) **[zmq_recv](https://linux.die.net/man/3/zmq_recv)** (3) **[zmq_inproc](https://linux.die.net/man/7/zmq_inproc)** (7) **[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [1] >, Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [2] >, and Pieter Hintjens < **[ph@imatix.com](mailto:ph@imatix.com)** [3] >.

## Notes

1.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

2.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)

3.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)

## Referenced By

**[zmq_close](https://linux.die.net/man/3/zmq_close)** (3), **[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7), **[zmq_device](https://linux.die.net/man/3/zmq_device)** (3), **[zmq_disconnect](https://linux.die.net/man/3/zmq_disconnect)** (3), **[zmq_getsockopt](https://linux.die.net/man/3/zmq_getsockopt)** (3), **[zmq_msg_recv](https://linux.die.net/man/3/zmq_msg_recv)** (3), **[zmq_msg_send](https://linux.die.net/man/3/zmq_msg_send)** (3), **[zmq_poll](https://linux.die.net/man/3/zmq_poll)** (3), **[zmq_proxy](https://linux.die.net/man/3/zmq_proxy)** (3), **[zmq_recvmsg](https://linux.die.net/man/3/zmq_recvmsg)** (3), **[zmq_sendmsg](https://linux.die.net/man/3/zmq_sendmsg)** (3), **[zmq_unbind](https://linux.die.net/man/3/zmq_unbind)** (3)