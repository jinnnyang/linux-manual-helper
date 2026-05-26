---
title: sudosh(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/sudosh"
---

# sudosh(1) - Linux man page

## Name

sudosh - works like a VCR and records shell sessions.

## Synopsis

**sudosh [OPTION]...**

## Description

**sudosh** can be used as a default login shell or as a filter. sudosh takes advantage of pty devices in order to sit between the user's keyboard and a program, in this case a shell. It was designed specifically to be used in conjunction with ***[sudo](https://linux.die.net/man/8/sudo)** (8)* and allows execution of a shell with logging. It is basically a VCR and will record shell sessions and also has the ability to play back the sessions as they were originally recorded. It records all input/output, keyboard input, and timing information so that the session acn be played back in the original format.

## Options

-h
: display help synopsis and exit.

-i
: initialize LOGDIR

-v
: show version information and exit.

## Environment

SHELL
: 
  > This shell will be used with sudosh is executed. The shell must be listed in /etc/shells. If the shell specified isn't listed in /etc/shells the invoking user's login shell from /etc/passwd will be used instead.
  > 
  > AIX is different. The SHELL is set and executed by setpenv() which reads the user's attributes from /etc/passwd.

## Bugs

sudosh is difficult to pronounce.

## Examples

Initialize the logging directory which will create LOGDIR if it doesn't exist and set the correct, secure permissions.

> $ sudo
> 
> sudosh -i

Record your own session as yourself.

> $ sudosh

Obtain a root shell and record it.

> $ sudo sudosh

Login as oracle and record the session.

> $ sudo -u oracle sudosh

View recorded sessions. See also ***[sudosh-replay](https://linux.die.net/man/8/sudosh-replay)** (8)*

> # sudosh-replay

## Author

Douglas Richard Hanks, Jr. <[dhanks@gmail.com](mailto:dhanks@gmail.com)>

## See Also

***[sudosh.conf](https://linux.die.net/man/5/sudosh.conf)** (5) **[sudosh-replay](https://linux.die.net/man/8/sudosh-replay)** (8)* , ***[sudo](https://linux.die.net/man/8/sudo)** (8)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEC9cZxwDS4frsMeUy7RN31w&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRkwLZ0OBz2M342-PSurGjKKUxgDezdxo2g_0JIzc2BKYivyBlV70VFTxZDdXKggzv1e0J_GNC_eEIbP19RDfaY8l2tVQ)