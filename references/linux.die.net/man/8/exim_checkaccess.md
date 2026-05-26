---
title: exim_checkaccess(8) - Linux man page
source: "https://linux.die.net/man/8/exim_checkaccess"
---

# exim_checkaccess(8) - Linux man page

## Name

exim_checkaccess - Check address acceptance from given IP

## Synopsis

**exim_checkaccess** *IP-address* email@address [more Exim options]

## Description

**Exim's** *-bh* command line argument allows you to run a fake SMTP session with debugging output, in order to check what Exim is doing when it is applying policy controls to incoming SMTP mail. However, not everybody is sufficiently familiar with the SMTP protocol to be able to make full use of -bh, and sometimes you just want to answer the question lqDoes this address have access?rq without bothering with any further details.

The **exim_checkaccess** utility is a oqpackagedcq version of *-bh.* It takes two arguments, an IP address and an email address:

exim_checkaccess 10.9.8.7 A.User@a.domain.example

The utility runs a call to **Exim** with the -bh option, to test whether the given email address would be accepted in a RCPT command in a TCP/IP connection from the host with the given IP address. The output of the utility is either the word oqacceptedcq, or the SMTP error response, for example:

Rejected:  
550 Relay not permitted

When running this test, the utility uses lq<>rq as the envelope sender address for the MAIL command, but you can change this by providing additional options. These are passed directly to the Exim command. For example, to specify that the test is to be run with the sender address lqhimself@there.examplerq you can use:

exim_checkaccess 10.9.8.7 A.User@a.domain.example \  
-f himself@there.example

Note that these additional Exim command line items must be given after the two mandatory arguments.

## Bugs

This manual page needs a major re-work. If somebody knows better groff than us and has more experience in writing manual pages, any patches would be greatly appreciated.

## See Also

***[exim](https://linux.die.net/man/8/exim)** (8)* , /usr/share/doc/exim-*/

## Author

This manual page was stitched together from spec.txt by Andreas Metzler <ametzler at downhill.at.eu.org>, for the Debian GNU/Linux system (but may be used by others).