---
title: logger(1) - Linux man page
source: "https://linux.die.net/man/1/logger"
---

# logger(1) - Linux man page

## Name

**logger** - a shell command interface to the **[syslog](https://linux.die.net/man/3/syslog)** (3) system log module

## Synopsis

**logger** [ **-isd** ] [ **-f** *file* ] [ **-p** *pri* ] [ **-t** *tag* ] [ **-u** *socket* ] [ *message ...* ]

: 
  ## Description

**Logger** makes entries in the system log. It provides a shell command interface to the **[syslog](https://linux.die.net/man/3/syslog)** (3) system log module.

Options:

```
-i '         Log the process id of the logger process with each line.
```

: 
  **-s** ' Log the message to standard error, as well as the system log.
  
  **-f** *file*  
  Log the specified file.
  
  **-p** *pri*  
  Enter the message with the specified priority. The priority may be specified numerically or as a ''facility.level'' pair. For example, ''-p local3.info'' logs the **message** (s) as *info* rmational level in the *local3* facility. The default is ''user.notice.''
  
  **-t** *tag*  
  Mark every line in the log with the specified *tag* .
  
  **-u** *sock*  
  Write to socket as specified with *socket* instead of builtin syslog routines.
  
  **-d** ' Use a datagram instead of a stream connection to this socket.
  
  --' End the argument list. This is to allow the *message* to start with a hyphen (-).
  
  *message*  
  Write the message to log; if not specified, and the **-f** flag is not provided, standard input is logged.
  
  The **logger** utility exits 0 on success, and >0 if an error occurs.
  
  Valid facility names are: auth, authpriv (for security information of a sensitive nature), cron, daemon, ftp, kern, lpr, mail, news, security (deprecated synonym for auth), syslog, user, uucp, and local0 to local7, inclusive.
  
  Valid level names are): alert, crit, debug, emerg, err, error (deprecated synonym for err), info, notice, panic (deprecated synonym for emerg), warning, warn (deprecated synonym for warning). For the priority order and intended purposes of these levels, see **[syslog](https://linux.die.net/man/3/syslog)** (3).
  
  ## Examples

```
logger System rebooted

logger -p local0.notice -t HOSTIDM -f /dev/idmc
```

## See Also

**[syslog](https://linux.die.net/man/3/syslog)** (3), **[syslogd](https://linux.die.net/man/8/syslogd)** (8)

## Standards

The **logger** command is expected to be IEEE Std 1003.2 (''POSIX.2'') compatible.

## Availability

The logger command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

4.3 Berkeley Distribution June 6, 1993 4.3 Berkeley Distribution

## Referenced By

**[initlog](https://linux.die.net/man/1/initlog)** (1), **[ipsec_setup](https://linux.die.net/man/8/ipsec_setup)** (8), **[myproxy-server.config](https://linux.die.net/man/5/myproxy-server.config)** (5), **[pgpool](https://linux.die.net/man/8/pgpool)** (8), **[pmie](https://linux.die.net/man/1/pmie)** (1), **[pmpost](https://linux.die.net/man/1/pmpost)** (1), **[rsnapshot](https://linux.die.net/man/1/rsnapshot)** (1), **[rsyslog.conf](https://linux.die.net/man/5/rsyslog.conf)** (5), **[rsyslogd](https://linux.die.net/man/8/rsyslogd)** (8), **[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5)