---
title: "crond(8): daemon to execute scheduled commands - Linux man page"
source: "https://linux.die.net/man/8/crond"
---

# crond(8) - Linux man page

## Name

cron - daemon to execute scheduled commands

## Synopsis

**cron** [ **-n** | **-p** | **-s** | **-m** *<mail* **command>** ] **  
cron -x** [ext,sch,proc,pars,load,misc,test,bit]

## Description

*Cron* should be started from */etc/rc.d/init.d* or */etc/init.d*

*Cron* searches */var/spool/cron* for crontab files which are named after accounts in */etc/passwd;* The founded crontabs are loaded into memory. *Cron* also searches for */etc/anacrontab* and the files in the */etc/cron.d* directory, which are in a different format (see **[crontab](https://linux.die.net/man/5/crontab)** (5) ). *Cron* examines all stored crontabs, checking each command to see if it should be run in the current minute. When executing commands, any output is mailed to the owner of the crontab (or to the user named in the MAILTO environment variable in the crontab, if such exists). Job output can also be sent to syslog by using the **-s** option.

There are two ways, how the changes are checked in crontables. The first is checking the modtime of file and the other is using inotify support. You can find out which of them are you using, if you check */var/log/cron* where is (or isn't) inotify mentioned after start of daemon. The inotify support is watching for changes in all crontables and touch the disk only in case that something was changed.

In other case *cron* checks each minute to see if its crontables modtime have changes and reload those which have changes. There is no need to restart cron after some of the crontable is modified. The modtime option is used also when inotify couldn't be initialized.

*Cron* is checking those files or directories: */etc/anacrontab* system crontab is usually for running daily, weekly, monthly jobs. */etc/cron.d/* where are system cronjobs stored for different users. */var/spool/cron* that's mean spool directory for user crontables.

Note that the **[crontab](https://linux.die.net/man/1/crontab)** (1) command updates the modtime of the spool directory whenever it changes a crontab.

**Daylight Saving Time and other time changes**

Local time changes of less than three hours, such as those caused by the start or end of Daylight Saving Time, are handled specially. This only applies to jobs that run at a specific time and jobs that are run with a granularity greater than one hour. Jobs that run more frequently are scheduled normally.

If time has moved forward, those jobs that would have run in the interval that has been skipped will be run immediately. Conversely, if time has moved backward, care is taken to avoid running jobs twice.

Time changes of more than 3 hours are considered to be corrections to the clock or timezone, and the new time is used immediately.

It's possible to use different time zones for cron tables. More could be found in **[crontab](https://linux.die.net/man/5/crontab)** (5).

**PAM Access Control**

On Red Hat systems, crond now supports access control with PAM - see **[pam](https://linux.die.net/man/8/pam)** (8). A PAM configuration file for crond is installed in /etc/pam.d/crond. crond loads the PAM environment from the pam_env module, but these can be overriden by settings in the appropriate crontab file.

## Options

As a special case, the string *off* will disable sending mail.

**-s**

This option will direct cron to send job output to the system log using **[syslog](https://linux.die.net/man/3/syslog)** (3). This is useful if your system has no **sendmail** (8), or if mail is disabled using **-m off** .

**-m**

This option allows you to specify a shell command string to use for sending cron mail output instead of **sendmail** (8). This command must accept a fully formatted mail message (with headers) on stdin and send it as a mail message to the recipients specified in the mail headers.

**-n**

This option changes default behavior causing it to run crond in the foreground. This can be useful when starting it out of init.

**-p**

Cron permit any crontab, which user set.

**-x**

With this option is possible to set debug flags.

## Signals

On receipt of a SIGHUP , the cron daemon will close and reopen its log file. This is useful in scripts which rotate and age log files. Naturally this is not relevant if cron was built to use **[syslog](https://linux.die.net/man/3/syslog)** (3).

## Caveats

The **crontab** files have to be regular files or symlinks to regular files, they must not be executable or writable by anyone else than the owner. This requirement can be overridden by using the **-p** option on the crond command line. If inotify support is in use, changes in the symlinked crontabs are not automatically noticed by the cron daemon. The cron daemon must receive a SIGHUP to reload the crontabs. This is a limitation of inotify API.

## See Also

**[crontab](https://linux.die.net/man/1/crontab)** (1), **[crontab](https://linux.die.net/man/5/crontab)** (5), **[inotify](https://linux.die.net/man/7/inotify)** (7), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

```
Paul Vixie <vixie@isc.org>
Marcela Mašláňová <mmaslano@redhat.com>
```

## Referenced By

**[awffull](https://linux.die.net/man/1/awffull)** (1), **[crond_selinux](https://linux.die.net/man/8/crond_selinux)** (8), **[webazolver](https://linux.die.net/man/1/webazolver)** (1)