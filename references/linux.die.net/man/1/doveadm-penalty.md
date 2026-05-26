---
title: "doveadm-penalty(1): current penalties - Linux man page"
source: "https://linux.die.net/man/1/doveadm-penalty"
---

# doveadm-penalty(1) - Linux man page

## Name

doveadm-penalty - Show current penalties

## Synopsis

**doveadm** [ **-Dv** ] **penalty** [ **-a** *anvil_socket_path* ] [ *ip* [ **/** *mask* ]]

## Description

The **doveadm penalty** command can be used to see the current penalties. (Extend me!/explain it)

## Options

Global **[doveadm](https://linux.die.net/man/1/doveadm)** (1) *options* :

**-D**

Enables verbosity and debug messages.

**-v**

Enables verbosity, including progress counter.
Command specific *options* :
**-a** *anvil_socket_path*
: 
  This option is used to specify an alternative socket. The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port ( *hostname* : *port* ), in order to connect a remote host via a TCP socket.
  
  By default **[doveadm](https://linux.die.net/man/1/doveadm)** (1) will use the socket */var/run/dovecot/anvil* . The socket may be located in another directory, when the default *base_dir* setting was overridden in */etc/dovecot/dovecot.conf* .

## Arguments

*ip* [/ *mask* ]

: To reduce/filter the output supply an IP address or a network range in CIDR notation (ip/mask).

## Example

Show current penalties

```
doveadm penalty
 IP               penalty last_penalty        last_update
192.0.2.222            3 2010-06-15 15:19:27 15:19:27
192.0.2.53             3 2010-06-15 15:19:34 15:19:34
```

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[doveadm](https://linux.die.net/man/1/doveadm)** (1)