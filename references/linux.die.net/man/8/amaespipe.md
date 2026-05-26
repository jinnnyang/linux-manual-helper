---
title: "amaespipe(8): wrapper program for aespipe - Linux man page"
source: "https://linux.die.net/man/8/amaespipe"
---

# amaespipe(8) - Linux man page

## Name

amaespipe - wrapper program for aespipe

## Synopsis

**amaespipe**

## Description

**amaespipe** requires **aespipe** , **uuencode** and **gpg** to work. Aespipe is available from : [http://loop-aes.sourceforge.net](http://loop-aes.sourceforge.net/)

**amaespipe** will search for the aespipe program in the following directories: /usr/bin:/usr/local/bin:/sbin:/usr/sbin.

**amaespipe** is called by **amcrypt** for *Amanda* data encryption.

**amaespipe** is based on aespipe's bzaespipe program. It calls aespipe to encrypt data using AES256 as the encryption and SHA256 as the hash function. GPG key should be stored in $AMANDA_HOME/.gnupg/am_key.gpg. **amaespipe** reads passphrase from file descriptor 3. During decryption, **amaespipe** autodects encryption type and hash function from the encrypted image.

## See Also

**[amanda](https://linux.die.net/man/8/amanda)** (8), **[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5), **[aespipe](https://linux.die.net/man/1/aespipe)** (1), **[amcrypt](https://linux.die.net/man/8/amcrypt)** (8), **[gpg](https://linux.die.net/man/1/gpg)** (1), : [http://wiki.zmanda.com](http://wiki.zmanda.com/)

## Author

**Kevin Till** <[kevin.till@zmanda.com](mailto:kevin.till@zmanda.com)>

: Zmanda, Inc. ([http://www.zmanda.com](http://www.zmanda.com/))