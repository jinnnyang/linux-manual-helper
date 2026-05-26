---
title: "mlmmj-send(1): send mail to mailinglist/similar - Linux man page"
source: "https://linux.die.net/man/1/mlmmj-send"
---

# mlmmj-send(1) - Linux man page

## Name

mlmmj-send - send mail to a mailinglist or similar

## Synopsis

**mlmmj-send** [ *-L* /path/to/list | *-l* listctrl] *-m* /path/to/mail [ *-a* ] [ *-D* ] [ *-F* ] [ *-h* ] [ *-r* ] [ *-R* ] [ *-s* ] [ *-T* ] [ *-V* ]

**-a** : Don't archive the mail
**-D** : Don't delete the mail after it's sent
**-F** : What to use as MAIL FROM:
**-h** : This help
**-l** : List control variable.
**-L** : Full path to list directory
**-m** : Full path to mail file
**-r** : Relayhost IP address (defaults to 127.0.0.1)
**-R** : What to use as Reply-To: header
**-s** : Subscribers file name
**-T** : What to use as RCPT TO:
**-V** : Print version

## Description

This binary is used to send all kinds of mail to mlmmj managed mailinglists, but can potentially be used standalone for sending mails.

The only option that is not self explanatory is the **-l** list control option:

'1' means 'send a single mail'
: 
  This is used together with **-F** and **-T** to send one mail to one recipient.
  
  '2' means 'mail to moderators'
  
  Used for sending mails to the moderators of a list.
  
  '3' means 'resend failed list mail'
  
  '4' means 'send to file with recipients'
  
  '5' means 'bounceprobe'
  
  '6' means 'single listmail to single recipient'

## Bugs

This manual page is very scarce documentation of the mlmmj-send binary. The reason for this is that it's really not supposed to be used by any human, but only supposed to be invoked from other mlmmj binaries. So in case more documentation is needed, please read the source.

## Authors

This manual page was written by the following persons:

S�ren Boll Overgaard <[boll@debian.org](mailto:boll@debian.org)> (based on html2man output)
Mads Martin J�rgensen <[mmj@mmj.dk](mailto:mmj@mmj.dk)>