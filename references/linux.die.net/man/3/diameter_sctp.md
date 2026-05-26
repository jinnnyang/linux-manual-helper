---
title: "diameter_sctp(3): Diameter transport over SCTP - Linux man pagetemu"
source: "https://linux.die.net/man/3/diameter_sctp"
---

# diameter_sctp(3) - Linux man page

## Name

diameter_sctp - Diameter transport over SCTP.

## Description

This module implements diameter transport over SCTP using gen_sctp. It can be specified as the value of a transport_module option to **diameter:add_transport/2** and implements the behaviour documented in *****[diameter_transport](https://linux.die.net/man/3/diameter_transport)** (3)*** .

## Exports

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
> The only diameter_sctp-specific argument is the options list. Options *raddr* and *rport* specify the remote address and port for a connecting transport and not valid for a listening transport. The former is required while latter defaults to 3868 if unspecified. More than one *raddr* option can be specified, in which case the connecting transport in question attempts each in sequence until an association is established. Remaining options are any accepted by gen_sctp:open/1, with the exception of options *mode* , *binary* , *list* , *active* and *sctp_events* . Note that options *ip* and *port* specify the local address and port respectively.
> 
> Multiple *ip* options can be specified for a multihomed peer. If none are specified then the values of Host-IP-Address on the service are used. (In particular, one of these must be specified.) Option *port* defaults to 3868 for a listening transport and 0 for a connecting transport.
> 
> diameter_sctp uses the *transport_data* field of the *diameter_packet* record to communicate the stream on which an inbound message has been received, or on which an outbound message should be sent: the value will be of the form *{stream, Id}* on an inbound message passed to a **handle_request** or **handle_answer** callback. For an outbound message, either *undefined* (explicitly of by specifying the outbound message as a *binary()* ) or a tuple should be set in the return value of **handle_request** (typically by retaining the value passed into this function) or **prepare_request** . The value *undefined* uses a "next outbound stream" id and then increments this modulo the total number outbound streams. That is, successive values of *undefined* cycle through all outbound streams.

## See Also

*****[diameter_transport](https://linux.die.net/man/3/diameter_transport)** (3)***

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM3OF4f5EEAuRdwQNqPNykA&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTpFguR_cCqU2hi8S2JeFRUnGPIXyTis-LFbMlcrKPRhrWXNvMizDVXprsTKwi3CZi5xl6WaLfNLL_xb-uqQpUVYIF6WQ)