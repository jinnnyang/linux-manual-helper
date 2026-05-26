---
title: trace-cmd-start(1) - Linux man pagetemutemu
source: "https://linux.die.net/man/1/trace-cmd-start"
---

# trace-cmd-start(1) - Linux man page

## Name

trace-cmd-start - start the Ftrace Linux kernel tracer without recording

## Synopsis

**trace-cmd start** [ *OPTIONS* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEA7BcUnlE8VuplonlTQNBsY&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTzyo_jKAN2cZmu4dC5HDEzQBnh7yuSa4DrD5I6p1yjS5VyvkXzDoSLGni8WhKzCQY3mTm5LicPaWnvz_AiauKLadJ1Vw)

The **[trace-cmd](https://linux.die.net/man/1/trace-cmd)** (1) start enables all the Ftrace tracing the same way **[trace-cmd-record](https://linux.die.net/man/1/trace-cmd-record)** (1) does. The difference is that it does not run threads to create a trace.dat file. This is useful just to enable Ftrace and you are only interested in the trace after some event has occurred and the trace is stopped. Then the trace can be read straight from the Ftrace pseudo file system or can be extracted with **[trace-cmd-extract](https://linux.die.net/man/1/trace-cmd-extract)** (1).

## Options

The options are the same as ***[trace-cmd-record](https://linux.die.net/man/1/trace-cmd-record)** (1)* , except that it does not take options specific to recording ( **-s** , **-o** , **-F** , **-N** , and **-t** ).

## See Also

**[trace-cmd](https://linux.die.net/man/1/trace-cmd)** (1), **[trace-cmd-record](https://linux.die.net/man/1/trace-cmd-record)** (1), **[trace-cmd-report](https://linux.die.net/man/1/trace-cmd-report)** (1), **[trace-cmd-stop](https://linux.die.net/man/1/trace-cmd-stop)** (1), **[trace-cmd-extract](https://linux.die.net/man/1/trace-cmd-extract)** (1), **[trace-cmd-reset](https://linux.die.net/man/1/trace-cmd-reset)** (1), **[trace-cmd-split](https://linux.die.net/man/1/trace-cmd-split)** (1), **[trace-cmd-list](https://linux.die.net/man/1/trace-cmd-list)** (1), **[trace-cmd-listen](https://linux.die.net/man/1/trace-cmd-listen)** (1)

## Author

Written by Steven Rostedt, < **[rostedt@goodmis.org](mailto:rostedt@goodmis.org)** [1] >

## Resources

git://git.kernel.org/pub/scm/linux/kernel/git/rostedt/trace-cmd.git

## Copying

Copyright © 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).

## Notes

1.

[rostedt@goodmis.org](mailto:rostedt@goodmis.org)
: [mailto:rostedt@goodmis.org](mailto:rostedt@goodmis.org)

## Referenced By

**[trace-cmd.dat](https://linux.die.net/man/5/trace-cmd.dat)** (5) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEA7BcUnlE8VuplonlTQNBsY&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSR1PpGzbq9OZCdROCGaCM1qoxFnIhbCPMt48lZfMUZtueyDY7oSCItitBTwH-rwNrYDUpQHVFZE1kgYaInkqi62mlFYQ)