---
title: ipsec_pf_key(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/ipsec_pf_key"
---

# ipsec_pf_key(8) - Linux man page

## Name

ipsec_pf_key - shows pfkey messages emitted by the kernel when using the KLIPS or MAST stack.

## Synopsis

**pf_key** --ah --esp --ipip --ipcomp --daemon *filehmac-md5-96* | *hmac-sha1-96*

## Stack

Note that pf_key is only supported on the KLIPS and MAST stacks. It is not supported on any other stack.

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMQK9KZD06flfY1U_YmJNsI&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRStt_CUf13R1zrS3FLYJH9lW__0SckeXk8lEIBUOP235gD2HpObI9vDCCehmQ2MkmPcOtFnhsjGm_IrGh31-HIigd39Q)

**pf_key** is a program to open a PF_KEY socket and print all messages that are received from it. With no options, it will register itself to receive key requests for AH, ESP, IPIP and IPCOMP security associations. If given more specific options, then it will listen only to those protocols which are listed.

If the messages are recognized, the messages will be decoded.

If the option **--daemon** is provided, then after doing the registrations, the program will fork into the background. The provided file will be opened and the process ID of the background process will be written to it. This option is present to present race conditions in regression testing.

## Files

/proc/net/pf_key

## See Also

**[pf_key](https://linux.die.net/man/5/pf_key)** (5), **[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_manual](https://linux.die.net/man/8/ipsec_manual)** (8), **[ipsec_eroute](https://linux.die.net/man/5/ipsec_eroute)** (5), **[ipsec_spi](https://linux.die.net/man/5/ipsec_spi)** (5), **[ipsec_spigrp](https://linux.die.net/man/5/ipsec_spigrp)** (5), **[ipsec_klipsdebug](https://linux.die.net/man/5/ipsec_klipsdebug)** (5), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8), **[ipsec_version](https://linux.die.net/man/5/ipsec_version)** (5)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson <[mcr@freeswan.org](mailto:mcr@freeswan.org)>