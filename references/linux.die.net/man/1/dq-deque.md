---
title: dq-deque(1) - Linux man page
source: "https://linux.die.net/man/1/dq-deque"
---

# dq-deque(1) - Linux man page

## Name

dq-deque - run a command on one task from an IPC::DirQueue queue

## Synopsis

**dq-deque** --dir *qdirectory command arg arg ...*

## Description

**dq-deque** will remove one task from an "IPC::DirQueue" directory, run the named command, and then exit.

The command is run as:

```
command arg arg ... nameofdatafile
```

## See Also

*IPC::DirQueue* (3) **dq-deque** (1) **[dq-list](https://linux.die.net/man/1/dq-list)** (1) **[dq-server](https://linux.die.net/man/1/dq-server)** (1) **[dq-submit](https://linux.die.net/man/1/dq-submit)** (1)

## Referenced By

**[dq-indexd](https://linux.die.net/man/1/dq-indexd)** (1)