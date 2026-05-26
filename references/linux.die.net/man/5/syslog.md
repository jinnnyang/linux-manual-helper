---
title: "syslog.conf(5): syslogd config file - Linux man page"
source: "https://linux.die.net/man/5/syslog.conf"
---

# syslog.conf(5) - Linux man page

## Name

syslog.conf - **[syslogd](https://linux.die.net/man/8/syslogd)** (8) configuration file

## Description

The *syslog.conf* file is the main configuration file for the **[syslogd](https://linux.die.net/man/8/syslogd)** (8) which logs system messages on *nix systems. This file specifies rules for logging. For special features see the **[sysklogd](https://linux.die.net/man/8/sysklogd)** (8) manpage.

Every rule consists of two fields, a *selector* field and an *action* field. These two fields are separated by one or more spaces or tabs. The selector field specifies a pattern of facilities and priorities belonging to the specified action.

Lines starting with a hash mark (''#'') and empty lines are ignored.

This release of **syslogd** is able to understand an extended syntax. One rule can be divided into several lines if the leading line is terminated with an backslash (''\'').

## Selectors

The selector field itself again consists of two parts, a *facility* and a *priority* , separated by a period (''.''). Both parts are case insensitive and can also be specified as decimal numbers, but don't do that, you have been warned. Both facilities and priorities are described in **[syslog](https://linux.die.net/man/3/syslog)** (3). The names mentioned below correspond to the similar **LOG_** -values in *[/usr/include/syslog.h](https://linux.die.net/include/syslog.h)* .

The *facility* is one of the following keywords: **auth** , **authpriv** , **cron** , **daemon** , **kern** , **lpr** , **mail** , **mark** , **news** , **security** (same as **auth** ), **syslog** , **user** , **uucp** and **local0** through **local7** . The keyword **security** should not be used anymore and **mark** is only for internal use and therefore should not be used in applications. Anyway, you may want to specify and redirect these messages here. The *facility* specifies the subsystem that produced the message, i.e. all mail programs log with the mail facility ( **LOG_MAIL** ) if they log using syslog.

The *priority* is one of the following keywords, in ascending order: **debug** , **info** , **notice** , **warning** , **warn** (same as **warning** ), **err** , **error** (same as **err** ), **crit** , **alert** , **emerg** , **panic** (same as **emerg** ). The keywords **error** , **warn** and **panic** are deprecated and should not be used anymore. The *priority* defines the severity of the message

The behavior of the original BSD syslogd is that all messages of the specified priority and higher are logged according to the given action. This **[syslogd](https://linux.die.net/man/8/syslogd)** (8) behaves the same, but has some extensions.

In addition to the above mentioned names the **[syslogd](https://linux.die.net/man/8/syslogd)** (8) understands the following extensions: An asterisk (''*'') stands for all facilities or all priorities, depending on where it is used (before or after the period). The keyword **none** stands for no priority of the given facility.

You can specify multiple facilities with the same priority pattern in one statement using the comma ('','') operator. You may specify as much facilities as you want. Remember that only the facility part from such a statement is taken, a priority part would be skipped.

Multiple selectors may be specified for a single *action* using the semicolon ('';'') separator. Remember that each selector in the *selector* field is capable to overwrite the preceding ones. Using this behavior you can exclude some priorities from the pattern.

This **[syslogd](https://linux.die.net/man/8/syslogd)** (8) has a syntax extension to the original BSD source, that makes its use more intuitively. You may precede every priority with an equation sign (''='') to specify only this single priority and not any of the above. You may also (both is valid, too) precede the priority with an exclamation mark (''!'') to ignore all that priorities, either exact this one or this and any higher priority. If you use both extensions than the exclamation mark must occur before the equation sign, just use it intuitively.

## Actions

The action field of a rule describes the abstract term ''logfile''. A ''logfile'' need not to be a real file, btw. The **[syslogd](https://linux.die.net/man/8/syslogd)** (8) provides the following actions.

**Regular File**

Typically messages are logged to real files. The file has to be specified with full pathname, beginning with a slash ''/''.

You may prefix each entry with the minus ''-'' sign to omit syncing the file after every logging. Note that you might lose information if the system crashes right behind a write attempt. Nevertheless this might give you back some performance, especially if you run programs that use logging in a very verbose manner.

**Named Pipes**

This version of **[syslogd](https://linux.die.net/man/8/syslogd)** (8) has support for logging output to named pipes (fifos). A fifo or named pipe can be used as a destination for log messages by prepending a pipe symbol (''|'') to the name of the file. This is handy for debugging. Note that the fifo must be created with the **[mkfifo](https://linux.die.net/man/1/mkfifo)** (1) command before **[syslogd](https://linux.die.net/man/8/syslogd)** (8) is started.

**Terminal and Console**

If the file you specified is a tty, special tty-handling is done, same with */dev/console* .

**Remote Machine**

This **[syslogd](https://linux.die.net/man/8/syslogd)** (8) provides full remote logging, i.e. is able to send messages to a remote host running **[syslogd](https://linux.die.net/man/8/syslogd)** (8) and to receive messages from remote hosts. The remote host won't forward the message again, it will just log them locally. To forward messages to another host, prepend the hostname with the at sign (''@'').

Using this feature you're able to control all syslog messages on one host, if all other machines will log remotely to that. This tears down administration needs.

**List of Users**

Usually critical messages are also directed to ''root'' on that machine. You can specify a list of users that shall get the message by simply writing the login. You may specify more than one user by separating them with commas ('',''). If they're logged in they get the message. Don't think a mail would be sent, that might be too late.

**Everyone logged on**

Emergency messages often go to all users currently online to notify them that something strange is happening with the system. To specify this **[wall](https://linux.die.net/man/1/wall)** (1)-feature use an asterisk (''*'').

## Examples

Here are some example, partially taken from a real existing site and configuration. Hopefully they rub out all questions to the configuration, if not, drop me (Joey) a line.

: 
  ```
  # Store critical stuff in critical
  #
  *.=crit;kern.none            /var/adm/critical
  ```

This will store all messages with the priority **crit** in the file */var/adm/critical* , except for any kernel message.
: 
  ```
  # Kernel messages are first, stored in the kernel
  # file, critical messages and higher ones also go
  # to another host and to the console
  #
  kern.*                       /var/adm/kernel
  kern.crit                    @finlandia
  kern.crit                    /dev/console
  kern.info;kern.!err          /var/adm/kernel-info
  ```

The first rule direct any message that has the kernel facility to the file */var/adm/kernel* .

The second statement directs all kernel messages of the priority **crit** and higher to the remote host finlandia. This is useful, because if the host crashes and the disks get irreparable errors you might not be able to read the stored messages. If they're on a remote host, too, you still can try to find out the reason for the crash.

The third rule directs these messages to the actual console, so the person who works on the machine will get them, too.

The fourth line tells the syslogd to save all kernel messages that come with priorities from **info** up to **warning** in the file */var/adm/kernel-info* . Everything from *err* and higher is excluded.
: 
  ```
  # The tcp wrapper loggs with mail.info, we display
  # all the connections on tty12
  #
  mail.=info                   /dev/tty12
  ```

This directs all messages that uses **mail.info** (in source **LOG_MAIL** | **LOG_INFO** ) to */dev/tty12* , the 12th console. For example the tcpwrapper **[tcpd](https://linux.die.net/man/8/tcpd)** (8) uses this as it's default.
: 
  ```
  # Store all mail concerning stuff in a file
  #
  mail.*;mail.!=info           /var/adm/mail
  ```

This pattern matches all messages that come with the **mail** facility, except for the **info** priority. These will be stored in the file */var/adm/mail* .
: 
  ```
  # Log all mail.info and news.info messages to info
  #
  mail,news.=info              /var/adm/info
  ```

This will extract all messages that come either with **mail.info** or with **news.info** and store them in the file */var/adm/info* .
: 
  ```
  # Log info and notice messages to messages file
  #
  *.=info;*.=notice;\
  ```
: mail.none /var/log/messages

This lets the **syslogd** log all messages that come with either the **info** or the **notice** facility into the file */var/log/messages* , except for all messages that use the **mail** facility.
: 
  ```
  # Log info messages to messages file
  #
  *.=info;\
  ```
: mail,news.none /var/log/messages

This statement causes the **syslogd** to log all messages that come with the **info** priority to the file */var/log/messages* . But any message coming either with the **mail** or the **news** facility will not be stored.
: 
  ```
  # Emergency messages will be displayed using wall
  #
  *.=emerg                     *
  ```

This rule tells the **syslogd** to write all emergency messages to all currently logged in users. This is the wall action.
: 
  ```
  # Messages of the priority alert will be directed
  # to the operator
  #
  *.alert                      root,joey
  ```

This rule directs all messages with a priority of **alert** or higher to the terminals of the operator, i.e. of the users ''root'' and ''joey'' if they're logged in.
: 
  ```
  *.*                          @finlandia
  ```

This rule would redirect all messages to a remote host called finlandia. This is useful especially in a cluster of machines where all syslog messages will be stored on only one machine.

## Configuration File Syntax Differences

**Syslogd** uses a slightly different syntax for its configuration file than the original BSD sources. Originally all messages of a specific priority and above were forwarded to the log file. The modifiers ''='', ''!'' and ''-'' were added to make the **syslogd** more flexible and to use it in a more intuitive manner.

The original BSD syslogd doesn't understand spaces as separators between the selector and the action field.

## Files

*/etc/syslog.conf*

: Configuration file for **syslogd**

## Bugs

The effects of multiple selectors are sometimes not intuitive. For example ''mail.crit,*.err'' will select ''mail'' facility messages at the level of ''err'' or higher, not at the level of ''crit'' or higher.

## See Also

**[sysklogd](https://linux.die.net/man/8/sysklogd)** (8), **[klogd](https://linux.die.net/man/8/klogd)** (8), **[logger](https://linux.die.net/man/1/logger)** (1), **[syslog](https://linux.die.net/man/2/syslog)** (2), **[syslog](https://linux.die.net/man/3/syslog)** (3)

## Authors

The **syslogd** is taken from BSD sources, Greg Wettstein ([greg@wind.enjellic.com](mailto:greg@wind.enjellic.com)) performed the port to Linux, Martin Schulze ([joey@linux.de](mailto:joey@linux.de)) made some bugfixes and added some new features.

## Referenced By

**[apcupsd.conf](https://linux.die.net/man/5/apcupsd.conf)** (5), **[apgd](https://linux.die.net/man/8/apgd)** (8), **[conman.conf](https://linux.die.net/man/5/conman.conf)** (5), **[dictd](https://linux.die.net/man/8/dictd)** (8), **[dkim-filter.conf](https://linux.die.net/man/5/dkim-filter.conf)** (5), **[ftp.proxy](https://linux.die.net/man/1/ftp.proxy)** (1), **[gnome-system-log](https://linux.die.net/man/1/gnome-system-log)** (1), **[indexer.conf](https://linux.die.net/man/5/indexer.conf)** (5), **[ip6tables](https://linux.die.net/man/8/ip6tables)** (8), **[ip6tables-1.4.7](https://linux.die.net/man/8/ip6tables-1.4.7)** (8), **[ipppd](https://linux.die.net/man/8/ipppd)** (8), **[iptables](https://linux.die.net/man/8/iptables)** (8), **[iptables-1.4.7](https://linux.die.net/man/8/iptables-1.4.7)** (8), **[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5), **[milter-regex](https://linux.die.net/man/8/milter-regex)** (8), **[newslog](https://linux.die.net/man/5/newslog)** (5), **[nxtvepg](https://linux.die.net/man/1/nxtvepg)** (1), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[pppd](https://linux.die.net/man/8/pppd)** (8), **[qdisk](https://linux.die.net/man/5/qdisk)** (5), **[racoon](https://linux.die.net/man/8/racoon)** (8), **[sensord](https://linux.die.net/man/8/sensord)** (8), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[smartd](https://linux.die.net/man/8/smartd)** (8), **[smartd.conf](https://linux.die.net/man/5/smartd.conf)** (5), **[xinetd](https://linux.die.net/man/8/xinetd)** (8), **[zarafa-archiver.cfg](https://linux.die.net/man/5/zarafa-archiver.cfg)** (5), **[zarafa-dagent.cfg](https://linux.die.net/man/5/zarafa-dagent.cfg)** (5), **[zarafa-gateway.cfg](https://linux.die.net/man/5/zarafa-gateway.cfg)** (5), **[zarafa-ical.cfg](https://linux.die.net/man/5/zarafa-ical.cfg)** (5), **[zarafa-indexer.cfg](https://linux.die.net/man/5/zarafa-indexer.cfg)** (5), **[zarafa-monitor.cfg](https://linux.die.net/man/5/zarafa-monitor.cfg)** (5), **[zarafa-server.cfg](https://linux.die.net/man/5/zarafa-server.cfg)** (5), **[zarafa-spooler.cfg](https://linux.die.net/man/5/zarafa-spooler.cfg)** (5)