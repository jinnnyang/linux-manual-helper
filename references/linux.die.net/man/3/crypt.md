---
title: "crypt(3): password/data encryption - Linux man page"
source: "https://linux.die.net/man/3/crypt"
---

# crypt(3) - Linux man page

## Name

crypt, crypt_r - password and data encryption

## Synopsis

```
#define _XOPEN_SOURCE        /* See  feature_test_macros (7) */
 #include <unistd.h>

char *crypt(const char *  key  , const char *  salt  );

#define _GNU_SOURCE          /* See  feature_test_macros (7) */
 #include <crypt.h>

char *crypt_r(const char *  key  , const char *  salt  ,
              struct crypt_data *  data  );
```

Link with *-lcrypt* .

## Description

**crypt** () is the password encryption function. It is based on the Data Encryption Standard algorithm with variations intended (among other things) to discourage use of hardware implementations of a key search.

*key* is a user's typed password.

*salt* is a two-character string chosen from the set [ **a** - **zA** - **Z0** - **9./** ]. This string is used to perturb the algorithm in one of 4096 different ways.

By taking the lowest 7 bits of each of the first eight characters of the *key* , a 56-bit key is obtained. This 56-bit key is used to encrypt repeatedly a constant string (usually a string consisting of all zeros). The returned value points to the encrypted password, a series of 13 printable ASCII characters (the first two characters represent the salt itself). The return value points to static data whose content is overwritten by each call.

Warning: The key space consists of 2**56 equal 7.2e16 possible values. Exhaustive searches of this key space are possible using massively parallel computers. Software, such as **crack** (1), is available which will search the portion of this key space that is generally used by humans for passwords. Hence, password selection should, at minimum, avoid common words and names. The use of a **[passwd](https://linux.die.net/man/1/passwd)** (1) program that checks for crackable passwords during the selection process is recommended.

The DES algorithm itself has a few quirks which make the use of the **crypt** () interface a very poor choice for anything other than password authentication. If you are planning on using the **crypt** () interface for a cryptography project, don't do it: get a good book on encryption and one of the widely available DES libraries.

**crypt_r** () is a reentrant version of **crypt** (). The structure pointed to by *data* is used to store result data and bookkeeping information. Other than allocating it, the only thing that the caller should do with this structure is to set *data->initialized* to zero before the first call to **crypt_r** ().

## Return Value

On success, a pointer to the encrypted password is returned. On error, NULL is returned.

## Errors

**ENOSYS**

The **crypt** () function was not implemented, probably because of U.S.A. export restrictions.

## Conforming To

**crypt** (): SVr4, 4.3BSD, POSIX.1-2001. **crypt_r** () is a GNU extension.

## Notes

**Glibc notes**

The glibc2 version of this function supports additional encryption algorithms.

If *salt* is a character string starting with the characters "$ *id* $" followed by a string terminated by "$":
: $ *id* $ *salt* $ *encrypted*

then instead of using the DES machine, *id* identifies the encryption method used and this then determines how the rest of the password string is interpreted. The following values of *id* are supported:
So $5$ *salt* $ *encrypted* is an SHA-256 encoded password and $6$ *salt* $ *encrypted* is an SHA-512 encoded one.

" *salt* " stands for the up to 16 characters following "$ *id* $" in the salt. The encrypted part of the password string is the actual computed password. The size of this string is fixed:

The characters in " *salt* " and " *encrypted* " are drawn from the set [ **a** - **zA** - **Z0** - **9./** ]. In the MD5 and SHA implementations the entire *key* is significant (instead of only the first 8 bytes in DES).

## See Also

**[login](https://linux.die.net/man/1/login)** (1), **[passwd](https://linux.die.net/man/1/passwd)** (1), **[encrypt](https://linux.die.net/man/3/encrypt)** (3), **[getpass](https://linux.die.net/man/3/getpass)** (3), **[passwd](https://linux.die.net/man/5/passwd)** (5)

## Referenced By

**[apg](https://linux.die.net/man/1/apg)** (1), **[busybox](https://linux.die.net/man/1/busybox)** (1), **[calife](https://linux.die.net/man/1/calife)** (1), **[ckpasswd](https://linux.die.net/man/1/ckpasswd)** (1), **[ckpasswd](https://linux.die.net/man/8/ckpasswd)** (8), **[conserver.passwd](https://linux.die.net/man/5/conserver.passwd)** (5), **[des](https://linux.die.net/man/3/des)** (3), **[dircproxy](https://linux.die.net/man/1/dircproxy)** (1), **[dircproxy-crypt](https://linux.die.net/man/1/dircproxy-crypt)** (1), **[ecb_crypt](https://linux.die.net/man/3/ecb_crypt)** (3), **[groupadd](https://linux.die.net/man/8/groupadd)** (8), **[groupmod](https://linux.die.net/man/8/groupmod)** (8), **[gshadow](https://linux.die.net/man/5/gshadow)** (5), **[key_setsecret](https://linux.die.net/man/3/key_setsecret)** (3), **[mon](https://linux.die.net/man/8/mon)** (8), **[pam_ldap](https://linux.die.net/man/5/pam_ldap)** (5), **[pam_unix](https://linux.die.net/man/8/pam_unix)** (8), **[pam_userdb](https://linux.die.net/man/8/pam_userdb)** (8), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[radcrypt](https://linux.die.net/man/8/radcrypt)** (8), **[rlm_unix](https://linux.die.net/man/5/rlm_unix)** (5), **[rootd](https://linux.die.net/man/1/rootd)** (1), **[shadow](https://linux.die.net/man/5/shadow)** (5), **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), **[slappasswd](https://linux.die.net/man/8/slappasswd)** (8), **[useradd](https://linux.die.net/man/8/useradd)** (8), **[usermod](https://linux.die.net/man/8/usermod)** (8), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1), **[xvile](https://linux.die.net/man/1/xvile)** (1)