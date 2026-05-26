---
title: spfd(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/spfd"
---

# spfd(1) - Linux man page

## Name

spfd - simple forking daemon to provide SPF query services

## Version

2006-02-07

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKvsFzKnRkgCnOYbjhwhjqk&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTnhXN0c9SK8aZAA4ozrfJyd_QbAh1lnemwOSHlr7SoZjDPd121T4cUpXmk_QI9xCcSNS00RaQwIr66ud0pMzym_CYSZQ)

**spfd --port** *port* [ **--set-user** *uid* │ *username* ] [ **--set-group** *gid* │ *groupname* ]

**spfd --socket** *filename* [ **--socket-user** *uid* │ *username* ] [ **--socket-group** *gid* │ *groupname* ] [ **--socket-perms** *octal-perms* ] [ **--set-user** *uid* │ *username* ] [ **--set-group** *gid* │ *groupname* ]

**spfd --help**

## Description

**spfd** is a simple forking Sender Policy Framework ( SPF ) query proxy server. spfd receives and answers SPF query requests on a TCP/IP or UNIX domain socket.

The **--port** form listens on a TCP/IP socket on the specified *port* . The default port is **5970** .

The **--socket** form listens on a UNIX domain socket that is created with the specified *filename* . The socket can be assigned specific user and group ownership with the **--socket-user** and **--socket-group** options, and specific filesystem permissions with the **--socket-perms** option.

Generally, spfd can be instructed with the **--set-user** and **--set-group** options to drop root privileges and change to another user and group before it starts listening for requests.

The **--help** form prints usage information for **spfd** .

## Request

A request consists of a series of lines delimited by \x0A ( LF ) characters (or whatever your system considers a newline). Each line must be of the form *key* **=** *value* , where the following keys are required:

**ip**

The sender IP address.
**sender**
: The envelope sender address (from the SMTP "MAIL FROM" command).

**helo**
: The envelope sender hostname (from the SMTP "HELO" command).

## Response

spfd responds to query requests with similar series of lines of the form *key* **=** *value* . The most important response keys are:

**result**
: The result of the SPF query:
: 
  *pass*
  
  The specified IP address is an authorized mailer for the sender domain/address.
  
  *fail*
  
  The specified IP address is not an authorized mailer for the sender domain/address.
  
  *softfail*
  
  The specified IP address is not an authorized mailer for the sender domain/address, however the domain is still in the process of transitioning to SPF .
  
  *neutral*
  
  The sender domain makes no assertion about the status of the IP address.
  
  *unknown*
  
  The sender domain has a syntax error in its SPF record.
  
  *error*
  
  A temporary DNS error occurred while resolving the sender policy. Try again later.
  
  *none*
  
  There is no SPF record for the sender domain.

**smtp_comment**
: The text that should be included in the receiver's SMTP response.

**header_comment**
: The text that should be included as a comment in the message's "Received-SPF:" header.

**spf_record**
: The SPF record of the envelope sender domain.

For the description of other response keys see Mail::SPF::Query.

For more information on SPF see <[http://www.openspf.org](http://www.openspf.org)>.

## Example

A running spfd could be tested using the "netcat" utility like this:

```
$ echo -e "ip=11.22.33.44\nsender=user@pobox.com\nhelo=spammer.example.net\n" │ nc localhost 5970
result=neutral
smtp_comment=Please see http://spf.pobox.com/why.html?sender=user%40pobox.com&ip=11.22.33.44&receiver=localhost
header_comment=localhost: 11.22.33.44 is neither permitted nor denied by domain of user@pobox.com
guess=neutral
smtp_guess=
header_guess=
guess_tf=neutral
smtp_tf=
header_tf=
spf_record=v=spf1 ?all
```

## See Also

Mail::SPF::Query, <[http://www.openspf.org](http://www.openspf.org)>

## Authors

This version of **spfd** was written by Meng Weng Wong <mengwong+[spf@pobox.com](mailto:spf@pobox.com)>. Improved argument parsing was added by Julian Mehnle <[julian@mehnle.net](mailto:julian@mehnle.net)>.

This man-page was written by Julian Mehnle <[julian@mehnle.net](mailto:julian@mehnle.net)>.