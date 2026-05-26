---
title: "erl_id_trans(3): Identity Parse Transform - Linux man page"
source: "https://linux.die.net/man/3/erl_id_trans"
---

# erl_id_trans(3) - Linux man page

## Name

erl_id_trans - An Identity Parse Transform

## Description

This module performs an identity parse transformation of Erlang code. It is included as an example for users who may wish to write their own parse transformers. If the option *{parse_transform,Module}* is passed to the compiler, a user written function *parse_transform/2* is called by the compiler before the code is checked for errors.

## Exports

parse_transform(Forms, Options) -> Forms

> Types:
> : 
>   Forms = [  
>   Options = [

> Performs an identity transformation on Erlang forms, as an example.

## Parse Transformations

Parse transformations are used if a programmer wants to use Erlang syntax, but with different semantics. The original Erlang code is then transformed into other Erlang code.

> Note:

Programmers are strongly advised not to engage in parse transformations and no support is offered for problems encountered.

## See Also

*****[erl_parse](https://linux.die.net/man/3/erl_parse)** (3)*** , *****[compile](https://linux.die.net/man/3/compile)** (3)*** .