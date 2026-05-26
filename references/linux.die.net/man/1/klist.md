---
title: "klist(1): cached Kerberos tickets - Linux man page"
source: "https://linux.die.net/man/1/klist"
---

# klist(1) - Linux man page

## Name

klist - list cached Kerberos tickets

## Synopsis

**klist** [ **-e** ] [[ **-c** ] [ **-l** ] [ **-A** ] [ **-f** ] [ **-s** ] [ **-a** [ **-n** ]]] [ **-k** [ **-t** ] [ **-K** ]] [ *cache_name* | *keytab_name* ]

## Description

*Klist* lists the Kerberos principal and Kerberos tickets held in a credentials cache, or the keys held in a **keytab** file.

## Options

**-e**

displays the encryption types of the session key and the ticket for each credential in the credential cache, or each key in the keytab file.

**-c**

List tickets held in a credentials cache. This is the default if neither **-c** nor **-k** is specified.

**-l**

If a cache collection is available, displays a table summarizing the caches present in the collection.

**-A**

If a cache collection is available, displays the contents of all of the caches in the collection.

**-f**

shows the flags present in the credentials, using the following abbreviations:

F

: 
  **F** orwardable  
  f
  
  **f** orwarded  
  P
  
  **P** roxiable  
  p
  
  **p** roxy  
  D
  
  post **D** ateable  
  d
  
  post **d** ated  
  R
  
  **R** enewable  
  I
  
  **I** nitial  
  i
  
  **i** nvalid  
  H
  
  **H** ardware authenticated  
  A
  
  pre **A** uthenticated  
  T
  
  **T** ransit policy checked  
  O
  
  **O** kay as delegate  
  a
  
  **a** nonymous

**-s**

causes **klist** to run silently (produce no output), but to still set the exit status according to whether it finds the credentials cache. The exit status is '0' if **klist** finds a credentials cache, and '1' if it does not or if the tickets are expired.

**-a**

display list of addresses in credentials.

**-n**

show numeric addresses instead of reverse-resolving addresses.

**-k**

List keys held in a **keytab** file.

**-t**

display the time entry timestamps for each keytab entry in the keytab file.

**-K**

display the value of the encryption key in each keytab entry in the keytab file.

**-V**

display the Kerberos version number and exit.
If *cache_name* or *keytab_name* is not specified, klist will display the credentials in the default credentials cache or keytab file as appropriate. If the **KRB5CCNAME** environment variable is set, its value is used to name the default ticket cache.

## Environment

**Klist** uses the following environment variables:

: 
  KRB5CCNAME
  
  Location of the default Kerberos 5 credentials (ticket) cache, in the form *type* : *residual* . If no type prefix is present, the **FILE** type is assumed. The type of the default cache may determine the availability of a cache collection; for instance, a default cache of type **DIR** causes caches within the directory to be present in the collection.

## Files

/tmp/krb5cc_[uid]

default location of Kerberos 5 credentials cache ([uid] is the decimal UID of the user).

/etc/krb5.keytab

default location for the local host's **keytab** file.

## See Also

**[kinit](https://linux.die.net/man/1/kinit)** (1), **[kdestroy](https://linux.die.net/man/1/kdestroy)** (1), **krb5** (3)

## Referenced By

**[kerberos](https://linux.die.net/man/1/kerberos)** (1), **[kswitch](https://linux.die.net/man/1/kswitch)** (1)