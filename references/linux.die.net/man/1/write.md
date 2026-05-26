---
title: "write(1): send message to another user - Linux man page"
source: "https://linux.die.net/man/1/write"
---

# write(1) - Linux man page

## Name

write - send a message to another user

## Synopsis

**write** *user* [ *ttyname* ]

## Description

**Write** allows you to communicate with other users, by copying lines from your terminal to theirs.

When you run the **write** command, the user you are writing to gets a message of the form:

> Message from yourname@yourhost on yourtty at hh:mm ...

Any further lines you enter will be copied to the specified user's terminal. If the other user wants to reply, they must run **write** as well.

When you are done, type an end-of-file or interrupt character. The other user will see the message **EOF** indicating that the conversation is over.

You can prevent people (other than the super-user) from writing to you with the ***[mesg](https://linux.die.net/man/1/mesg)** (1)* command. Some commands, for example ***[nroff](https://linux.die.net/man/1/nroff)** (1)* and ***[pr](https://linux.die.net/man/1/pr)** (1)* , may disallow writing automatically, so that your output isn't overwritten.

If the user you want to write to is logged in on more than one terminal, you can specify which terminal to write to by specifying the terminal name as the second operand to the **write** command. Alternatively, you can let **write** select one of the terminals - it will pick the one with the shortest idle time. This is so that if the user is logged in at work and also dialed up from home, the message will go to the right place.

The traditional protocol for writing to someone is that the string '-o', either at the end of a line or on a line by itself, means that it's the other person's turn to talk. The string 'oo' means that the person believes the conversation to be over.

## See Also

***[mesg](https://linux.die.net/man/1/mesg)** (1)* , ***[talk](https://linux.die.net/man/1/talk)** (1)* , ***[who](https://linux.die.net/man/1/who)** (1)*

## History

A **write** command appeared in Version 6 AT&T UNIX.

## Availability

The write command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[kibitz](https://linux.die.net/man/1/kibitz)** (1), **[swatch](https://linux.die.net/man/1/swatch)** (1), **[talkd](https://linux.die.net/man/8/talkd)** (8), **[urxvt](https://linux.die.net/man/1/urxvt)** (1), **[urxvt-ml](https://linux.die.net/man/1/urxvt-ml)** (1), **[urxvt256c](https://linux.die.net/man/1/urxvt256c)** (1), **[urxvt256c-ml](https://linux.die.net/man/1/urxvt256c-ml)** (1), **[xkibitz](https://linux.die.net/man/1/xkibitz)** (1)