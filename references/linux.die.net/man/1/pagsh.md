---
title: pagsh(1) - Linux man page
source: "https://linux.die.net/man/1/pagsh"
---

# pagsh(1) - Linux man page

## Name

**pagsh** - execute a command without authentication

## Synopsis

**pagsh** [

```
[ -c ]  command args ]
```

## Description

Starts a new subprocess that is detached from any Kerberos ticket cache and AFS tokens. Without *command* a new shell is started.

## Environment

```
$SHELL
```

: 
  Default shell.
  
  KTH-KRB April 27, 1996 KTH-KRB