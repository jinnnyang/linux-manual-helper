---
title: trace-cmd-stop(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/trace-cmd-stop"
---

# trace-cmd-stop(1) - Linux man page

## Name

trace-cmd-stop - stop the Ftrace Linux kernel tracer from writing to the ring buffer.

## Synopsis

**trace-cmd stop**

## Description

The **[trace-cmd](https://linux.die.net/man/1/trace-cmd)** (1) stop is a complement to ***[trace-cmd-start](https://linux.die.net/man/1/trace-cmd-start)** (1)* . This will disable Ftrace from writing to the ring buffer. This does not stop the overhead that the tracing may incur. Only the updating of the ring buffer is disabled, the Ftrace tracing may still be inducing overhead.

After stopping the trace, the ***[trace-cmd-extract](https://linux.die.net/man/1/trace-cmd-extract)** (1)* may strip out the data from the ring buffer and create a trace.dat file. The Ftrace pseudo file system may also be examined.

To disable the tracing completely to remove the overhead it causes, use ***[trace-cmd-reset](https://linux.die.net/man/1/trace-cmd-reset)** (1)* . But after a reset is performed, the data that has been recorded is lost.

## See Also

**[trace-cmd](https://linux.die.net/man/1/trace-cmd)** (1), **[trace-cmd-record](https://linux.die.net/man/1/trace-cmd-record)** (1), **[trace-cmd-report](https://linux.die.net/man/1/trace-cmd-report)** (1), **[trace-cmd-start](https://linux.die.net/man/1/trace-cmd-start)** (1), **[trace-cmd-extract](https://linux.die.net/man/1/trace-cmd-extract)** (1), **[trace-cmd-reset](https://linux.die.net/man/1/trace-cmd-reset)** (1), **[trace-cmd-split](https://linux.die.net/man/1/trace-cmd-split)** (1), **[trace-cmd-list](https://linux.die.net/man/1/trace-cmd-list)** (1), **[trace-cmd-listen](https://linux.die.net/man/1/trace-cmd-listen)** (1)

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

**[trace-cmd.dat](https://linux.die.net/man/5/trace-cmd.dat)** (5) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEA7BcUnlE8VuplonlTQNBsY&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQtcdhD4ui5lNPv4zg1pMBxbSaNhl9IneCxR-zC7r3hQ7DxF7bXqr4nPncza44S4k7eWdhOjEpBRNUvzI4v7y1yucMR2w)