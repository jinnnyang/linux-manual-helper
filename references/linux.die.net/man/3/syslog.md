---
title: "syslog(3): send messages to system logger - Linux man page"
source: "https://linux.die.net/man/3/syslog"
---

# syslog(3) - Linux man page

## Name

closelog, openlog, syslog, vsyslog - send messages to the system logger

## Synopsis

**#include <[syslog.h](https://linux.die.net/include/syslog.h)>**

**void openlog(const char *** *ident* **, int** *option* **, int** *facility* **);  
void syslog(int** *priority* **, const char *** *format* **, ...);  
void closelog(void);**

**#include <stdarg.h>**

**void vsyslog(int** *priority* **, const char *** *format* **, va_list** *ap* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**vsyslog** (): _BSD_SOURCE

## Description

**closelog** () closes the descriptor being used to write to the system logger. The use of **closelog** () is optional.

**openlog** () opens a connection to the system logger for a program. The string pointed to by *ident* is prepended to every message, and is typically set to the program name. If *ident* is NULL, the program name is used. (POSIX.1-2008 does not specify the behavior when *ident* is NULL.)

The *option* argument specifies flags which control the operation of **openlog** () and subsequent calls to **syslog** (). The *facility* argument establishes a default to be used if none is specified in subsequent calls to **syslog** (). Values for *option* and *facility* are given below. The use of **openlog** () is optional; it will automatically be called by **syslog** () if necessary, in which case *ident* will default to NULL.

**syslog** () generates a log message, which will be distributed by **[syslogd](https://linux.die.net/man/8/syslogd)** (8). The *priority* argument is formed by ORing the *facility* and the *level* values (explained below). The remaining arguments are a *format* , as in **[printf](https://linux.die.net/man/3/printf)** (3) and any arguments required by the *format* , except that the two character sequence **%m** will be replaced by the error message string *strerror* ( *errno* ). A trailing newline may be added if needed.

The function **vsyslog** () performs the same task as **syslog** () with the difference that it takes a set of arguments which have been obtained using the **[stdarg](https://linux.die.net/man/3/stdarg)** (3) variable argument list macros.

The subsections below list the parameters used to set the values of *option* , *facility* , and *priority* .

**option**

The *option* argument to **openlog** () is an OR of any of these:
**LOG_CONS**

Write directly to system console if there is an error while sending to system logger.

**LOG_NDELAY**

Open the connection immediately (normally, the connection is opened when the first message is logged).

**LOG_NOWAIT**

Don't wait for child processes that may have been created while logging the message. (The GNU C library does not create a child process, so this option has no effect on Linux.)

**LOG_ODELAY**

The converse of **LOG_NDELAY** ; opening of the connection is delayed until **syslog** () is called. (This is the default, and need not be specified.)

**LOG_PERROR**

(Not in POSIX.1-2001 or POSIX.1-2008.) Print to *stderr* as well.

**LOG_PID**

Include PID with each message.

**facility**

The *facility* argument is used to specify what type of program is logging the message. This lets the configuration file specify that messages from different facilities will be handled differently.
**LOG_AUTH**

security/authorization messages

**LOG_AUTHPRIV**

security/authorization messages (private)

**LOG_CRON**

clock daemon ( **cron** and **at** )

**LOG_DAEMON**

system daemons without separate facility value

**LOG_FTP**

ftp daemon

**LOG_KERN**

kernel messages (these can't be generated from user processes)
**LOG_LOCAL0** through **LOG_LOCAL7**

reserved for local use

**LOG_LPR**

line printer subsystem

**LOG_MAIL**

mail subsystem

**LOG_NEWS**

USENET news subsystem

**LOG_SYSLOG**

messages generated internally by **[syslogd](https://linux.die.net/man/8/syslogd)** (8)
**LOG_USER** (default)

generic user-level messages

**LOG_UUCP**

UUCP subsystem

**level**

This determines the importance of the message. The levels are, in order of decreasing importance:
**LOG_EMERG**

system is unusable

**LOG_ALERT**

action must be taken immediately

**LOG_CRIT**

critical conditions

**LOG_ERR**

error conditions

**LOG_WARNING**

warning conditions

**LOG_NOTICE**

normal, but significant, condition

**LOG_INFO**

informational message

**LOG_DEBUG**

debug-level message
The function **[setlogmask](https://linux.die.net/man/3/setlogmask)** (3) can be used to restrict logging to specified levels only.

## Conforming To

The functions **openlog** (), **closelog** (), and **syslog** () (but not **vsyslog** ()) are specified in SUSv2, POSIX.1-2001, and POSIX.1-2008. POSIX.1-2001 specifies only the **LOG_USER** and **LOG_LOCAL*** values for *facility* . However, with the exception of **LOG_AUTHPRIV** and **LOG_FTP** , the other *facility* values appear on most UNIX systems. The **LOG_PERROR** value for *option* is not specified by POSIX.1-2001 or POSIX.1-2008, but is available in most versions of UNIX.

## Notes

The argument *ident* in the call of **openlog** () is probably stored as-is. Thus, if the string it points to is changed, **syslog** () may start prepending the changed string, and if the string it points to ceases to exist, the results are undefined. Most portable is to use a string constant.

Never pass a string with user-supplied data as a format, use the following instead:

```
syslog(priority, "%s", string);
```

## See Also

**[logger](https://linux.die.net/man/1/logger)** (1), **[setlogmask](https://linux.die.net/man/3/setlogmask)** (3), **[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5), **[syslogd](https://linux.die.net/man/8/syslogd)** (8)

## Referenced By

**[3proxy](https://linux.die.net/man/8/3proxy)** (8), **[agetty](https://linux.die.net/man/8/agetty)** (8), **[airdaemon](https://linux.die.net/man/1/airdaemon)** (1), **[amd](https://linux.die.net/man/8/amd)** (8), **[amd.conf](https://linux.die.net/man/5/amd.conf)** (5), **[atd](https://linux.die.net/man/8/atd)** (8), **[atftpd](https://linux.die.net/man/8/atftpd)** (8), **[batcher](https://linux.die.net/man/8/batcher)** (8), **[cnfsstat](https://linux.die.net/man/8/cnfsstat)** (8), **[com_err](https://linux.die.net/man/3/com_err)** (3), **[controlchan](https://linux.die.net/man/8/controlchan)** (8), **[cron](https://linux.die.net/man/8/cron)** (8), **[ctlinnd](https://linux.die.net/man/8/ctlinnd)** (8), **[dhcpd](https://linux.die.net/man/8/dhcpd)** (8), **[dictd](https://linux.die.net/man/8/dictd)** (8), **[dkim-filter](https://linux.die.net/man/8/dkim-filter)** (8), **[dkim-filter.conf](https://linux.die.net/man/5/dkim-filter.conf)** (5), **[dt-validate](https://linux.die.net/man/1/dt-validate)** (1), **[explain_output](https://linux.die.net/man/3/explain_output)** (3), **[fetchmail](https://linux.die.net/man/1/fetchmail)** (1), **[filedaemon](https://linux.die.net/man/1/filedaemon)** (1), **[gfalfs](https://linux.die.net/man/1/gfalfs)** (1), **[globus-rls-server](https://linux.die.net/man/8/globus-rls-server)** (8), **[gsissh](https://linux.die.net/man/1/gsissh)** (1), **[hddtemp](https://linux.die.net/man/8/hddtemp)** (8), **[hfaxd](https://linux.die.net/man/8/hfaxd)** (8), **[hlfsd](https://linux.die.net/man/8/hlfsd)** (8), **[hylafax-config](https://linux.die.net/man/5/hylafax-config)** (5), **[hylafax-log](https://linux.die.net/man/5/hylafax-log)** (5), **[hylafax-server](https://linux.die.net/man/5/hylafax-server)** (5), **[icmpinfo](https://linux.die.net/man/1/icmpinfo)** (1), **[initlog](https://linux.die.net/man/1/initlog)** (1), **[innd](https://linux.die.net/man/8/innd)** (8), **[innfeed.conf](https://linux.die.net/man/5/innfeed.conf)** (5), **[innxbatch](https://linux.die.net/man/8/innxbatch)** (8), **[innxmit](https://linux.die.net/man/8/innxmit)** (8), **[inotifywait](https://linux.die.net/man/1/inotifywait)** (1), **[ipsec_ipsec_pluto](https://linux.die.net/man/8/ipsec_ipsec_pluto)** (8), **[ipsec_pluto](https://linux.die.net/man/8/ipsec_pluto)** (8), **[krb5.conf](https://linux.die.net/man/5/krb5.conf)** (5), **[lg.conf](https://linux.die.net/man/5/lg.conf)** (5), **[libnids](https://linux.die.net/man/3/libnids)** (3), **[limits.conf](https://linux.die.net/man/5/limits.conf)** (5), **[lttng-ust](https://linux.die.net/man/3/lttng-ust)** (3), **[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5), **[mimedefang-filter](https://linux.die.net/man/5/mimedefang-filter)** (5), **[mon](https://linux.die.net/man/8/mon)** (8), **[newslog](https://linux.die.net/man/5/newslog)** (5), **[ngircd.conf](https://linux.die.net/man/5/ngircd.conf)** (5), **[nnrpd](https://linux.die.net/man/8/nnrpd)** (8), **[opendkim](https://linux.die.net/man/8/opendkim)** (8), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[pam](https://linux.die.net/man/8/pam)** (8), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam_access](https://linux.die.net/man/8/pam_access)** (8), **[pam_afs_session](https://linux.die.net/man/5/pam_afs_session)** (5), **[pam_cracklib](https://linux.die.net/man/8/pam_cracklib)** (8), **[pam_env](https://linux.die.net/man/8/pam_env)** (8), **[pam_faillock](https://linux.die.net/man/8/pam_faillock)** (8), **[pam_keyinit](https://linux.die.net/man/8/pam_keyinit)** (8), **[pam_krb5](https://linux.die.net/man/5/pam_krb5)** (5), **[pam_krb5](https://linux.die.net/man/8/pam_krb5)** (8), **[pam_mapi](https://linux.die.net/man/8/pam_mapi)** (8), **[pam_pwhistory](https://linux.die.net/man/8/pam_pwhistory)** (8), **[pam_pwquality](https://linux.die.net/man/8/pam_pwquality)** (8), **[pam_selinux](https://linux.die.net/man/8/pam_selinux)** (8), **[pam_sepermit](https://linux.die.net/man/8/pam_sepermit)** (8), **[pam_ssh](https://linux.die.net/man/8/pam_ssh)** (8), **[pam_sss](https://linux.die.net/man/8/pam_sss)** (8), **[pam_stack](https://linux.die.net/man/8/pam_stack)** (8), **[pam_tally2](https://linux.die.net/man/8/pam_tally2)** (8), **[pam_thinkfinger](https://linux.die.net/man/8/pam_thinkfinger)** (8), **[pam_time](https://linux.die.net/man/8/pam_time)** (8), **[pam_timestamp](https://linux.die.net/man/8/pam_timestamp)** (8), **[pam_unix](https://linux.die.net/man/8/pam_unix)** (8), **[pam_vsyslog](https://linux.die.net/man/3/pam_vsyslog)** (3), **[pam_warn](https://linux.die.net/man/8/pam_warn)** (8), **[pcscd](https://linux.die.net/man/8/pcscd)** (8), **[perlmodlib](https://linux.die.net/man/1/perlmodlib)** (1), **[portmap](https://linux.die.net/man/8/portmap)** (8), **[proofd](https://linux.die.net/man/1/proofd)** (1), **[pure-ftpd](https://linux.die.net/man/8/pure-ftpd)** (8), **[rdist](https://linux.die.net/man/1/rdist)** (1), **[rdist](https://linux.die.net/man/8/rdist)** (8), **[remctld](https://linux.die.net/man/8/remctld)** (8), **[rnews](https://linux.die.net/man/1/rnews)** (1), **[rrdcached](https://linux.die.net/man/1/rrdcached)** (1), **[rsyslog.conf](https://linux.die.net/man/5/rsyslog.conf)** (5), **[rsyslogd](https://linux.die.net/man/8/rsyslogd)** (8), **[rtpproxy](https://linux.die.net/man/8/rtpproxy)** (8), **[sec](https://linux.die.net/man/1/sec)** (1), **[sendmail.sendmail](https://linux.die.net/man/8/sendmail.sendmail)** (8), **[sensord](https://linux.die.net/man/8/sensord)** (8), **[shield.conf](https://linux.die.net/man/5/shield.conf)** (5), **[slapd](https://linux.die.net/man/8/slapd)** (8), **[ssh](https://linux.die.net/man/1/ssh)** (1), **[sshuttle](https://linux.die.net/man/8/sshuttle)** (8), **[strongswan_pluto](https://linux.die.net/man/8/strongswan_pluto)** (8), **[sudoers](https://linux.die.net/man/5/sudoers)** (5), **[syslog](https://linux.die.net/man/2/syslog)** (2), **[targets](https://linux.die.net/man/5/targets)** (5), **[tcpd](https://linux.die.net/man/8/tcpd)** (8), **[thttpd](https://linux.die.net/man/8/thttpd)** (8), **[time.conf](https://linux.die.net/man/5/time.conf)** (5), **[trickle](https://linux.die.net/man/1/trickle)** (1), **[trickled](https://linux.die.net/man/8/trickled)** (8), **[trickled.conf](https://linux.die.net/man/5/trickled.conf)** (5), **[try-from](https://linux.die.net/man/8/try-from)** (8), **[unbound.conf](https://linux.die.net/man/5/unbound.conf)** (5), **[unilog](https://linux.die.net/man/3/unilog)** (3), **[validate](https://linux.die.net/man/1/validate)** (1), **[vfs_audit](https://linux.die.net/man/8/vfs_audit)** (8), **[vfs_extd_audit](https://linux.die.net/man/8/vfs_extd_audit)** (8), **[vfs_full_audit](https://linux.die.net/man/8/vfs_full_audit)** (8), **[vtund.conf](https://linux.die.net/man/5/vtund.conf)** (5), **[xfs](https://linux.die.net/man/1/xfs)** (1), **[xproofd](https://linux.die.net/man/1/xproofd)** (1), **[yaf](https://linux.die.net/man/1/yaf)** (1), **[yafscii](https://linux.die.net/man/1/yafscii)** (1), **[ypbind](https://linux.die.net/man/8/ypbind)** (8), **[ypserv](https://linux.die.net/man/8/ypserv)** (8), **[yum.conf](https://linux.die.net/man/5/yum.conf)** (5)