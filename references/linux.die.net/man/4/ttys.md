---
title: "ttys(4): serial terminal lines - Linux man page"
source: "https://linux.die.net/man/4/ttys"
---

# ttys(4) - Linux man page

## Name

ttyS - serial terminal lines

## Description

**ttyS[0-3]** are character devices for the serial terminal lines.

They are typically created by:

> mknod -m 660 /dev/ttyS0 c 4 64 # base address 0x3f8  
> mknod -m 660 /dev/ttyS1 c 4 65 # base address 0x2f8  
> mknod -m 660 /dev/ttyS2 c 4 66 # base address 0x3e8  
> mknod -m 660 /dev/ttyS3 c 4 67 # base address 0x2e8  
> chown root:tty /dev/ttyS[0-3]

## Files

/dev/ttyS[0-3]

## See Also

***[chown](https://linux.die.net/man/1/chown)** (1)* , ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[tty](https://linux.die.net/man/4/tty)** (4)* , ***[agetty](https://linux.die.net/man/8/agetty)** (8)* , ***[mingetty](https://linux.die.net/man/8/mingetty)** (8)* , ***[setserial](https://linux.die.net/man/8/setserial)** (8)*

## Referenced By

**[console](https://linux.die.net/man/4/console)** (4), **[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4), **[ldattach](https://linux.die.net/man/8/ldattach)** (8), **[mouse](https://linux.die.net/man/4/mouse)** (4), **[vcsa](https://linux.die.net/man/4/vcsa)** (4)