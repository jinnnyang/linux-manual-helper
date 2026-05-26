---
title: diameter_transport(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/diameter_transport"
---

# diameter_transport(3) - Linux man page

## Name

diameter_transport - Diameter transport interface.

## Description

A module specified as a *transport_module* to **diameter:add_transport/2** must implement the interface documented here. The interface consists of a function with which diameter starts a transport process and a message interface with which the transport process communicates with the process that starts it (aka its parent).

## Exports

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM3OF4f5EEAuRdwQNqPNykA&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSgi1gUCJCLTpJrhuItEmNdz4VWRMMy3xO6HbaCuWGsyZXp9DkXqbPCrLzM620kbi7ZyeVfSrJFmyytUx0W_tmjC3MeGg)

Mod:start({Type, Ref}, Svc, Opts) -> {ok, Pid} | {ok, Pid, LAddrs} | {error, Reason}

> Types:
> : 
>   Type = connect | accept  
>   Ref = reference()  
>   Svc = #diameter_service{}  
>   Opts = term()  
>   Pid = pid()  
>   LAddrs = [ip_address()]  
>   Reason = term()

> Start a transport process. Called by diameter as a consequence of a call to **diameter:add_transport/2** in order to establish or accept a transport connection respectively. A transport process maintains a connection with a single remote peer.
> 
> The first argument indicates whether the transport process in question is being started for a connecting ( *connect* ) or listening ( *accept* ) transport. In the latter case, transport processes are started as required to accept connections from multiple peers. Ref is in each case the same value that was returned from the call to **diameter:add_transport/2** that has lead to starting of a transport process.
> 
> A transport process must implement the message interface documented below. It should retain the pid of its parent, monitor the parent and terminate if it dies. It should not link to the parent. It should exit if its transport connection with its peer is lost.
> 
> Transport processes for a given service are started sequentially.
> 
> The start function should use the 'Host-IP-Address' list on the service, namely *Svc#diameter_service.host_ip_address* , and/or *Opts* to select an appropriate list of local IP addresses, and should return this list if different from the service addresses. The returned list is used to populate 'Host-IP-Address' AVPs in outgoing capabilities exchange messages, the service addresses being used otherwise.

## Messages

All messages sent over the transport interface are of the form *{diameter, term()}* .

A transport process can expect the following messages from diameter.

> *{diameter, {send, Packet}}* :
> : An outbound Diameter message. Packet can be either *binary()* (the message to be sent) or a *#diameter_packet{}* whose *transport_data* field containes a value other than undefined.
> 
> *{diameter, {close, Pid}}* :
> : A request to close the transport connection. The transport process should terminate after closing the connection. Pid is the pid() of the parent process.

A transport process should send the following messages to its parent.

> *{diameter, {self(), connected}}* :
> : Inform the parent that the transport process with Type = accept has established a connection with the peer. Not sent if the transport process has Type = connect.
> 
> *{diameter, {self(), connected, Remote}}* :
> : Inform the parent that the transport process with Type = connect has established a connection with a peer. Not sent if the transport process has Type = accept. Remote is an arbitrary term that uniquely identifies the remote endpoint to which the transport has connected.
> 
> *{diameter, {recv, Packet}}* :
> : An inbound Diameter message. Packet can be either *binary()* (the message to be sent) or *#diameter_packet{}* whose *packet* field contains a *binary()* . Any value (other than undefined) set in the *transport_data* field will be passed back with a corresponding answer message in the case that the inbound message is a request unless the sender sets another value. How the *transport_data* is used/interpreted is up to the transport module.

## See Also

*****[diameter_tcp](https://linux.die.net/man/3/diameter_tcp)** (3)*** , *****[diameter_sctp](https://linux.die.net/man/3/diameter_sctp)** (3)***

## Referenced By

**[diameter](https://linux.die.net/man/3/diameter)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM3OF4f5EEAuRdwQNqPNykA&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)