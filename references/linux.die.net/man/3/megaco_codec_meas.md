---
title: megaco_codec_meas(3) - Linux man page
source: "https://linux.die.net/man/3/megaco_codec_meas"
---

# megaco_codec_meas(3) - Linux man page

## Name

megaco_codec_meas - This module implements a simple megaco codec measurement tool.

## Description

This module implements a simple megaco codec measurement tool.

Results are written to file (excel compatible text files) and on stdout.

*Note* that this module is *not* included in the runtime part of the application.

## Exports

start() -> void()  
start(MessagePackage) -> void()

> Types:
> : 
>   MessagePackageRaw = message_package()  
>   message_package() = atom()

> This function runs the measurement on all the *official* codecs; pretty, compact, ber, per and erlang.