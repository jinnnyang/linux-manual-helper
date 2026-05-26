---
title: megaco_edist_compress(3) - Linux man page
source: "https://linux.die.net/man/3/megaco_edist_compress"
---

# megaco_edist_compress(3) - Linux man page

## Name

megaco_edist_compress - Megaco erlang dist compress behaviour.

## Description

The following functions should be exported from a *megaco_edist_compress* callback module:

## Exports

Module:encode(R, Version) -> T

> Types:
> : 
>   R = megaco_message() | transaction() | action_reply() | action_request() | command_request()  
>   Version = integer()  
>   T = term()

> Compress a megaco component. The erlang dist encoder makes no assumption on the how or even if the component is compressed.

Module:decode(T, Version) -> R

> Types:
> : 
>   T = term()  
>   Version = integer()  
>   R = megaco_message() | transaction() | action_reply() | action_request() | command_request()

> Decompress a megaco component.