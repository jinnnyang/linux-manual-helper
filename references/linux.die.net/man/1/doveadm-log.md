---
title: doveadm-log(1) - Linux man page
source: "https://linux.die.net/man/1/doveadm-log"
---

# doveadm-log(1) - Linux man page

## Name

doveadm-log - Locate, test or reopen Dovecot's log files

## Synopsis

**doveadm** [ **-Dv** ] **log find** [ *directory* ] **  
doveadm** [ **-Dv** ] **log reopen  
doveadm** [ **-Dv** ] **log test**

## Description

The **doveadm log** *commands* are used to locate and reopen the log files of **[dovecot](https://linux.die.net/man/1/dovecot)** (1). It's also possible to test the configured targets of the **log_path* settings.

## Options

Global **[doveadm](https://linux.die.net/man/1/doveadm)** (1) *options* :

**-D**

Enables verbosity and debug messages.

**-v**

Enables verbosity, including progress counter.

## Commands

**log find**

**doveadm log find** [ *directory* ]

The **log find** command is used to show the location of the log files, to which **[dovecot](https://linux.die.net/man/1/dovecot)** (1) sends its log messages. If **[dovecot](https://linux.die.net/man/1/dovecot)** (1) logs its messages through **[syslogd](https://linux.die.net/man/8/syslogd)** (8) and **[doveadm](https://linux.die.net/man/1/doveadm)** (1) could not find any log files, you can specify the *directory* where your syslogd writes its log files.

**log reopen**

**doveadm log reopen**

This command causes **doveadm** to reopen all log files, configured in the *log_path* , *info_log_path* and *debug_log_path* settings. These settings are configured in */etc/dovecot/conf.d/10-logging.conf* .  
This is for example useful after manually rotating the log files.

**log test**

**doveadm log test**

This command causes **doveadm** to write the message "This is Dovecot's *priority* log ( *timestamp* )" to the configured log files. The used priorities are: **debug** , **info** , **warning** , **error** and **fatal** .

## Example

This example shows how to locate the log files used by **[dovecot](https://linux.die.net/man/1/dovecot)** (1).

```
doveadm log find
 Looking for log files from /var/log
Debug: /var/log/dovecot.debug
Info: /var/log/mail.log
Warning: /var/log/mail.log
Error: /var/log/mail.log
Fatal: /var/log/mail.log
```

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[doveadm](https://linux.die.net/man/1/doveadm)** (1)