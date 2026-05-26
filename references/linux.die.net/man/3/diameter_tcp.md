---
title: "diameter_tcp(3): Diameter transport over TCP - Linux man pagetemu"
source: "https://linux.die.net/man/3/diameter_tcp"
---

# diameter_tcp(3) - Linux man page

## Name

diameter_tcp - Diameter transport over TCP.

## Description

This module implements diameter transport over TCP using gen_tcp. It can be specified as the value of a transport_module option to **diameter:add_transport/2** and implements the behaviour documented in *****[diameter_transport](https://linux.die.net/man/3/diameter_transport)** (3)*** .

## Exports

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM3OF4f5EEAuRdwQNqPNykA&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQkZMMR9GnMcvb6h0zYrvBBRMxCgDYbgP-FgligVt51sTSWVSZmPCWBO7l_AzxWXi5JDxBQPmI3jVa5zyBpstkPKo3bTw)

start({Type, Ref}, Svc, [Opt]) -> {ok, Pid, [LAddr]} | {error, Reason}

> Types:
> : 
>   Type = connect | accept  
>   Ref = reference()  
>   Svc = #diameter_service{}  
>   Opt = {raddr, ip_address()} | {rport, integer()} | term()  
>   Pid = pid()  
>   LAddr = ip_address()  
>   Reason = term()

> The start function required by *****[diameter_transport](https://linux.die.net/man/3/diameter_transport)** (3)*** .
> 
> The only diameter_tcp-specific argument is the options list. Options *raddr* and *rport* specify the remote address and port for a connecting transport and not valid for a listening transport. Remaining options are any accepted by gen_tcp:connect/3 for a connecting transport, or gen_tcp:listen/2 for a listening transport, with the exception of *binary* , *packet* and *active* . Also, option *port* can be specified for a listening transport to specify the local listening port, the default being the standardized 3868 if unspecified. Note that option *ip* specifies the local address.
> 
> If the service specifies more than one Host-IP-Address and option *ip* is unspecified then then the first of the service's addresses is used as the local address.
> 
> The returned local address list has length one.

## See Also

*****[diameter_transport](https://linux.die.net/man/3/diameter_transport)** (3)***