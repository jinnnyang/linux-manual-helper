---
title: doveadm-dump(1) - Linux man page
source: "https://linux.die.net/man/1/doveadm-dump"
---

# doveadm-dump(1) - Linux man page

## Name

doveadm-dump - Dump the content of Dovecot's binary mailbox index/log

## Synopsis

**doveadm** [ **-Dv** ] **dump** [ **-t** *type* ] *path*

## Description

Dovecot uses several binary index and log files in order to improve performance for accessing mails. For some mailbox formats, such as sdbox and mdbox, the index files are part of the format itself. For details about index files, see also: [http://wiki2.dovecot.org/IndexFiles](http://wiki2.dovecot.org/IndexFiles)

**doveadm dump** is used to show the contents of those mailbox index/log files, in human readable format. This is mainly useful for Dovecot developers when debugging some problem.

## Options

Global **[doveadm](https://linux.die.net/man/1/doveadm)** (1) *options* :

**-D**

Enables verbosity and debug messages.

**-v**

Enables verbosity, including progress counter.
Command specific *options* :
**-t** *type*
: the file type of the file to be dumped. If the *type* was omitted, **[doveadm](https://linux.die.net/man/1/doveadm)** (1) tries to detect the type of *path* . *type* can be:
: 
  **index**
  
  ⇒ dovecot.index, dovecot.map.index
  
  **log**
  
  ⇒ dovecot.index.log, dovecot.map.index.log
  
  **mailboxlog**
  
  ⇒ dovecot.mailbox.log
  
  **thread**
  
  ⇒ dovecot.index.thread

## Arguments

*path*

The path to the corresponding index or log file. If only a directory is specified, doveadm tries to find and dump **index** type file under it.

## Example

Look at the contents of a mailbox's index:

```
doveadm dump ~/Maildir/.work/
```

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[doveadm](https://linux.die.net/man/1/doveadm)** (1)