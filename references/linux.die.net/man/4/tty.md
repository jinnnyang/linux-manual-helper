---
title: "tty(4): controlling terminal - Linux man page"
source: "https://linux.die.net/man/4/tty"
---

# tty(4) - Linux man page

## Name

tty - controlling terminal

## Description

The file */dev/tty* is a character file with major number 5 and minor number 0, usually of mode 0666 and owner.group root.tty. It is a synonym for the controlling terminal of a process, if any.

In addition to the ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* requests supported by the device that **tty** refers to, the ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* request **TIOCNOTTY** is supported.

### Tiocnotty

Detach the calling process from its controlling terminal.

If the process is the session leader, then **SIGHUP** and **SIGCONT** signals are sent to the foreground process group and all processes in the current session lose their controlling tty.

This ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* call only works on file descriptors connected to */dev/tty* . It is used by daemon processes when they are invoked by a user at a terminal. The process attempts to open */dev/tty* . If the open succeeds, it detaches itself from the terminal by using **TIOCNOTTY** , while if the open fails, it is obviously not attached to a terminal and does not need to detach itself.

## Files

/dev/tty

## See Also

***[chown](https://linux.die.net/man/1/chown)** (1)* , ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* , ***[termios](https://linux.die.net/man/3/termios)** (3)* , ***[console](https://linux.die.net/man/4/console)** (4)* , ***[tty_ioctl](https://linux.die.net/man/4/tty_ioctl)** (4)* , ***[ttys](https://linux.die.net/man/4/ttys)** (4)* , ***[agetty](https://linux.die.net/man/8/agetty)** (8)* , ***[mingetty](https://linux.die.net/man/8/mingetty)** (8)*

## Referenced By

**[aterm](https://linux.die.net/man/1/aterm)** (1), **[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4), **[csh](https://linux.die.net/man/1/csh)** (1), **[gsisshd_config](https://linux.die.net/man/5/gsisshd_config)** (5), **[kgrantpty](https://linux.die.net/man/7/kgrantpty)** (7), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[open](https://linux.die.net/man/2/open)** (2), **[perlipc](https://linux.die.net/man/1/perlipc)** (1), **[pty](https://linux.die.net/man/7/pty)** (7), **[reptyr](https://linux.die.net/man/1/reptyr)** (1), **[rlogin](https://linux.die.net/man/1/rlogin)** (1), **[rxvt](https://linux.die.net/man/1/rxvt)** (1), **[setserial](https://linux.die.net/man/8/setserial)** (8), **[setterm](https://linux.die.net/man/1/setterm)** (1), **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5), **[stdin](https://linux.die.net/man/3/stdin)** (3), **[telnetd](https://linux.die.net/man/8/telnetd)** (8), **[termio](https://linux.die.net/man/7/termio)** (7), **[tset](https://linux.die.net/man/1/tset)** (1), **[urxvt](https://linux.die.net/man/1/urxvt)** (1), **[urxvt-ml](https://linux.die.net/man/1/urxvt-ml)** (1), **[urxvt256c](https://linux.die.net/man/1/urxvt256c)** (1), **[urxvt256c-ml](https://linux.die.net/man/1/urxvt256c-ml)** (1), **[vcsa](https://linux.die.net/man/4/vcsa)** (4), **[xterm](https://linux.die.net/man/1/xterm)** (1)