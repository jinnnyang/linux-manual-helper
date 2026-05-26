---
title: "pfhandle(5): manage postfix mail queue - Linux man page"
source: "https://linux.die.net/man/5/pfhandle"
---

# pfhandle(5) - Linux man page

## Name

pfHandle - perl script to manage the postfix mail queue

## Synopsis

**pfHandle [OPTION]**

## Description

This is a program that encorporates all the various built in tools of Postfix in a single program and extends this functionality with some additional options.

## Options

**-a**
: 
  list the current active mail queue

**-b**
: 
  list the current bounce mail queue

**-c**
: 
  list the current corrupt mail queue

**-d**
: 
  list the current deferred mail queue

**-D #**
: 
  delete the email message

**-f**
: 
  try to reprocess queued messages now

**-F sender**
: 
  delete all mail from this email address

**-h**
: 
  show this help message

**-l**
: 
  list all the current mail queues

**-m #**
: 
  display the email message

**-N**
: 
  display only the message IDs

**-P [hold|incoming|active|deferred]**
: 
  purge all messages from the mail queue

**-s**
: 
  display the mail queue statistics

**-S subject**
: 
  delete all mail with this in the subject

## Author

Carl Thompson <[carl.thompson@rackspace.com](mailto:carl.thompson@rackspace.com)>

## Project Location

[http://launchpad.net/pfhandle/1.0/initial/+download/pfHandle-1.tar.gz](http://launchpad.net/pfhandle/1.0/initial/+download/pfHandle-1.tar.gz)