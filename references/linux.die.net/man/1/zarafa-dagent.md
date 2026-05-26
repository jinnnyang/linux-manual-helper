---
title: "zarafa-dagent(1): Deliver mails to Zarafa - Linux man pagetemu"
source: "https://linux.die.net/man/1/zarafa-dagent"
---

# zarafa-dagent(1) - Linux man page

## Name

zarafa-dagent - Deliver mails to Zarafa.

## Synopsis

**zarafa-dagent** [ *OPTION* ...] *RECIPIENT*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECej43y06-FjQ4124UvBFWg&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTeGi5pyYYuinF4QbawsaH_DKHKh2eZjKgBxMOeOG69_yP-0NufWlDCiKvW1rJ46R7S3l4DjH8EF7sq7HegYO1UVENnXw)

With **zarafa-dagent** , mail messages can be imported from Internet Mail format to Zarafa. The message is read from standard in and delivered to the Zarafa server in the mailbox of *RECIPIENT* . You can alter source and destination of this mail with various options.

The *RECIPIENT* value is resolved by zarafa-dagent prior to delivery, and therefore accepts any unique identifier for the recipient. In practice it is most useful to pass the emailaddress of the user as the *RECIPIENT* parameter since it is always unique (Note that login names are sometimes not unique since group names may overlap).

The delivery agent will accept and deliver the message piped through it or specified by **-f** and exit immediately.

The delivery agent can also run as LMTP daemon.

## Options

Various options are possible. None of these options are required.

**--config** , **-c** *file*

: 
  Use a configuration file. See the **CONFIG** () section for more information.
  
  Default: */etc/zarafa/dagent.cfg*

**--deamonize** , **-d**
: Daemonize after starting. This implies --listen and is only used when LMTP is active.

**--junk** , **-j**
: Deliver in the Junk mail folder of the specified user.

**--file** , **-f** *file*
: Read e-mail input from file. When not given, input is read from standard in.

**--host** , **-h** *path*
: Connect to the Zarafa server through *path* , e.g. file:///path/to/socket. Default: file:///var/run/zarafa.

**--listen** , **-l**
: Listen for incoming LMTP connections

**-q**
: Use qmail style exit codes. Please see the **EXITCODES** () section for more information.

**-s**
: Silent mode. No output will be printed by the DAgent, except when wrong parameters are used to call zarafa-dagent.

**-v**
: 
  Verbose mode. More output can be printed when processing the e-mail for rules.
  
  When given a second time, more debugging output will be printed.

**-e**
: Strip the domain from the given username. For example, when the DAgent is called with '-e' and the username is 'name@domain.com', the delivery will be started for user 'name' instead of 'name@domain.com'.

**-R**
: 
  The passed recipient name will always be resolved first. This means that the recipient can be a username, e-mail address or any other resolvable, unique identifier for the user. However, if the resolve fails (eg. when running as a non-trusted user), the passed name will be assumed to be a loginname of a user. Passing the -R option will disable this and will cause zarafa-dagent to exit with an error when the resolve fails.
  
  In practice, the resolve will only fail if zarafa-dagent is not running in a trusted account and is therefore only really here for backward-compatibility of earlier zarafa-dagent versions.

**-n**
: Use 'now' as the delivery time. Normally, the dagent will use the date from the first Received header, which is most likely to be the header from your own mailserver.

**--do-not-notify** , **-N**
: Do not send a new mail notification to othere connected clients. This option can be usefull when you have connected Outlook 2000 clients, which will also process rules when the mail is delivered. This is a bug workaround, and this option may disappear in the future.

**--folder** , **-F** *path\to\folder*
: Deliver the incoming email to a specified subfolder of the store. Eg. --folder 'Inbox\important'. Note that the 'Inbox' folder is language specific. If the folder does not exist, delivery is reverted to the normal Inbox of the user, or use the --create flag.

**--public** , **-P** *path\to\folder*
: 
  Deliver the incoming email to a specified subfolder of the public store. Eg. --public 'sales\incoming'. If the folder does not exist, delivery is reverted to the normal Inbox of the user, or use the --create flag.
  
  Note that before 6.20 you'd need to add 'Public Folders' to the folder name. This is not needed anymore.

**-p** *<path separator>*
: Use a different path separator. The default is '\'. If your delivery path contains a \ character, you can use this to alter the separator. Eg. -p _ --folder 'Inbox_resellers\dealers'. The mail will now be delivered in a folder called 'resellers\dealers' as a subfolder of the Inbox.

**--create** , **-C**
: Create the folder that was requested to deliver in. If there are no sufficient rights to create the folder, delivery is reverted to the normal Inbox of the user.

**--read** , **-r**
: Deliver the mail as read. Normally, the message will be marked as unread. This option can be usefull when importing old mail.

**--add-imap-data**
: Add IMAP optimizations during delivery. The original received email will also be stored in the Zarafa server. This will increase disk usage, but the zarafa-gateway will be much faster on these optimized emails. Enable if you use the zarafa-gateway as the primary method to read e-mail and you can spare the additional disk space usage.

**-a** *autoresponder*
: 
  Path to autoresponder, e.g. /usr/local/bin/zarafa-autorespond. This script will be called when the user enabled a vacation message in the Webaccess settings. When a header *X-Zarafa-Vacation* or *Precedence* was found in the received e-mail, this program will not be called to avoid loops. The Precedence header is often used in mailing lists. Other loop protections can be archieved in this separate program. This program or script will be called with the following arguments, in order:
  
  *from*
: The e-mail address of the Zarafa user sending the vacation message
: *to*
: The e-mail address of the user to send the response to
: *subject*
: The auto response subject set by the Zarafa user
: *zarafa-username*
: The username of the Zarafa user which set the auto response
: *messagefile*
: A file where the auto respond message will be temporary written to during the autorespond
: Default: */usr/bin/zarafa-autorespond* .

## Usage

To deliver an e-mail to a Zarafa user's mailbox:

**cat** *mail* **| zarafa-dagent** *username*

This pipes the input to the dagent via the standard input interface.

## Config

Normally, no configuration file is used or required. The following options can be set in the configuation file:

**server_socket**

: 
  Unix socket to find the connection to the Zarafa server.
  
  Default: *file:///var/run/zarafa*

**sslkey_file**
: 
  Use this file as key to logon to the server. This is only used when server_socket is set to an HTTPS transport. See the **[zarafa-server](https://linux.die.net/man/1/zarafa-server)** (1) manual page on how to setup SSL keys.
  
  Default: value not set.

**sslkey_pass**
: 
  The password of the SSL key file that is set in sslkey_file.
  
  Default: value not set.

## Exitcodes

The following exitcodes can be returned:

0

: Delivery was successful

64
: Wrong or not enough parameters were passed to the DAgent. Delivery cannot be started.

70, 100
: Delivery was failed, and cannot be delivered. The SMTP server should not try again. When the **-q** option is used, this value is changed to 100, otherwise 70 is returned.

75, 111
: Delivery was temporarily failed. This happens when the Zarafa server is unavailable. The SMTP server may try again in a short while. When the **-q** option is used, this value is changed to 111, otherwise 75 is returned.

## Author

Written by Zarafa.

## See Also

**[zarafa-server](https://linux.die.net/man/1/zarafa-server)** (1) **[zarafa-dagent.cfg](https://linux.die.net/man/5/zarafa-dagent.cfg)** (5)

## Referenced By

**[zarafa](https://linux.die.net/man/1/zarafa)** (1), **[zarafa-autorespond](https://linux.die.net/man/1/zarafa-autorespond)** (1)