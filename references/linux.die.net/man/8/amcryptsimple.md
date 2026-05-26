---
title: amcryptsimple(8) - Linux man page
source: "https://linux.die.net/man/8/amcryptsimple"
---

# amcryptsimple(8) - Linux man page

## Name

amcryptsimple - reference simple crypt program for *Amanda* symmetric data encryption

## Synopsis

**amcryptsimple** to be called by *Amanda* only

## Description

**amcryptsimple** calls **gpg** to perform symmetric data encryption on *Amanda* backup. **amcryptsimple** will search for the gpg program in the following directories: /usr/local/bin:/usr/bin:/usr/sbin:/bin:/sbin

**amcryptsimple** uses one passphrase to encrypt the *Amanda* data and uses the same passphrase to decrypt the *Amanda* backup data. **amcryptsimple** uses AES256 as the symmetric cipher.

## How To Create Passphrase

Store the passphrase inside the home-directory of the AMANDA-user($amanda_user) and protect it with proper permissions:

echo my_secret_passphrase > ~$amanda_user/.am_passphrase chown $amanda_user:disk ~$amanda_user/.am_passphrase chmod 700 ~$amanda_user/.am_passphrase

## Notes

Choose a good passphrase and protect it properly. Backup data can only be restored with the passphrase. There is no backdoor.

If storing and securing passphrase in your environment presents challenges, *Amanda* provide public-key data encryption through **amgpgcrypt** . Public-key encryption uses the public key to encrypt and uses the private key to decrypt.

## See Also

**[amanda](https://linux.die.net/man/8/amanda)** (8), **[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5), **[amcrypt](https://linux.die.net/man/8/amcrypt)** (8), **[amgpgcrypt](https://linux.die.net/man/8/amgpgcrypt)** (8), **[amrestore](https://linux.die.net/man/8/amrestore)** (8), **[gpg](https://linux.die.net/man/1/gpg)** (1), : [http://wiki.zmanda.com](http://wiki.zmanda.com/)

## Author

**Kevin Till** <[kevin.till@zmanda.com](mailto:kevin.till@zmanda.com)>

: Zmanda, Inc. ([http://www.zmanda.com](http://www.zmanda.com/))