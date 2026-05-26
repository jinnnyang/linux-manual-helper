---
title: "secpwgen(1): secure password generator - Linux man page"
source: "https://linux.die.net/man/1/secpwgen"
---

# secpwgen(1) - Linux man page

## Name

**secpwgen** - secure password generator

## Synopsis

**secpwgen -p[e]** *n*

**secpwgen -s[e]** *n*

**secpwgen -A[adhsy]** *n*

**secpwgen -r** *n*

**secpwgen -k** *n*

: 
  ## Description

The **secpwgen** command is used to generate secure, high-entropy passwords by several methods. It aims to generate passwords that are strong and secure enough for cryptographic purposes (e.g. for protecting keys). The exact method is chosen by the options listed below:

```
-p
```

Diceware method with the diceware dictionary. *n* is the number of words in the password. If the method is specified as **-pe** then an enhanced password is generated.

**-s**  
Same as **-p** and **-pe** but with the S/Key dictionary.

**-A**  
Generates an ASCII password of *n* parts. At least one letter after A is mandatory. Each letter incorporates additional set of components from which random elements are drawn. See the exact method description below.

**-r**  
Generates a random password and outputs it as base-64 encoded string. *n* is the desired number of bits of entropy. It will be rounded up to the next higher multiple of 8.

**-k**  
Same as **-r** but uses the "koremutake" encoding instead of base 64 encoding. Koremutake is yet another way of producing pronouncible phrases from long bit strings.

*n*  
Specifies the size of the password. The exact meaning depends on the method and is described above in options.

The program outputs the generated passphrase and a calculated entropy of the passphrase.

## Method Descriptions

The following subsections give detailed explanations of the password generation methods.

## Diceware Method

This method selects *n* random words from the given dictionary. The diceware dictionary contains 8192 words, and the S/Key dictionary contains 2048 words. Both dictionaries have been taken from the internet (see references).

## Enhanced Diceware Method

Extends the diceware method by chosing a random letter in each word and replacing that letter with one of 32 special symbols and 4 upper-case letters (all words in the dictionary are lower-case).

## Ascii Method

Draws *n* random elements from randomly chosen allowed sets and concatenates them in a single string. The allowed sets are specified by the letters following the **-A** flag and have these meanings:

```
a
```

alphanumeric characters  
d  
decimal digits  
h  
hexadecimal digits  
s  
special characters  
y  
3- and 4-letter syllables

Note that these sets are not all mutually exclusive. Such combinations will have the same effect as specifying a single "larger" set.

## Random Methods

Rounds *n* up to the next higher multiple of 8 (7 in case of koremutake) bits (does nothing if it is already a multiple) and generates *n/8* ( *n/7* ) random bytes. The resulting passphrase is output as a base-64 or koremutake encoded string.

In case of koremutake, for programming simplicity, each random byte is taken mod 128 and looked up in the syllable dictionary. Since the random number generator is assumed to be secure, i.e. generates uniformly distributed radnom numbers, there is no weakness by using the mod operation.

## Security

First of all, a **warning:** as recommended on the diceware site, NEVER actually put spaces between individual words of the generated passphrase. On many keyboards the space key has very distinctive sound which makes possible for the attacker to learn the number of words and possibly the number of letters in each word (in correct order). These facts divulge much information and make passphrase easier to guess.

In the author's opinion the program is written very carefully so that the generated passphrase can't end up accidentaly on the swap or core file. The steps taken in securing the program:

```
•  Dedicating a separate block of memory for all confidential data.
```

**•** Zeroing that block of memory upon program exit (by registering the atexit() function).

**•** Locking all programs' memory with mlockall(MCL_FUTURE), if possible (the program must be run with root privileges or installed setuid root to be able to do that).

On some systems, locking memory with mlockall causes the program to fail (because some library routines try to allocate too much memory). In that case mlock is used with reduced security: the stack is not locked in memory.

**•** Disabling core-dumps in the event of crash.

**•** Cryptographically strong random number generator (using OpenSSL or cryptlib). The exact method for generation is described in its respective source file.

The strength of the chain equals the strength of its weakest link. You should put as much trust in this program as you trust the implementation of any of the following used components: C library, the cryptographic toolkit used for random number generation, the kernel, and, ultimately, the system administrator (although not a SW component :), a malicious sysadmin can modify the kernel or system libraries to log somewhere all output of a program).

You should build the program as statically linked, if at all possible. There are numerous ways in which dynamic linking can be used to subvert this programs' security. Unfortunately, there is no reliable nor portable way to discover at run-time if the program is statically or dynamically linked.

## Openssl Notes

This program does not take any steps to initialize the entropy pool. OpenSSL uses the system-provided /dev/[u]random as the source of randomness. OpenSSL should report an error on systems that do not provide the /dev/random device. If you are sure that your system does not support these devices (most notably, WIN32 systems) and the program does not report an error then **do not use it** if you want really secure and unguessable passwords. There are many real-life examples where the system security was compromised because of poor random number generators.

## Cryptlib Notes

For maximum security, it is recommended to use cryptlib if at all possible. Citing its manual, it is designed around a B3 kernel and tries very hard to protect and sanitize all sensitive data (including locking it in memory if possible). Also, there are no issues about initializing the entropy pool.

## Examples

Generate an 4-word enhanced passphrase from the diceware dictionary: **secpwgen** command:

secpwgen -pe 4

gives the following typical output when run without root privileges:

```
mlockall: Operation not permitted
WARNING: using insecure memory.
----------------
ha'e ap.x ro|ue si+th  ;ENTROPY=81.32 bits
----------------
INFO: zeroing memory.
```

## Diagnostics

Exit status is 0 on success, and 1 if the command encounters a fatal error. Informational messages are omitted from this listing. Their meaning can be deduced from the source.

**WARNING: using insecure memory.** This message is not only pertained to memory; for example it can happen that the program can't turn off core file generation. The exact cause is seen in system error messages preceding the warning.

If this message is printed, you must assume that the generated password can end up in plain text on the swap device, core file or other from where it could be retrieved by an adversary.

**FATAL: out of memory.** Cannot allocate enough memory.

**FATAL: system call failed. There is no way...** The program, if installed as SUID root, drops its root privileges as soon as it obtains secure memory. This didn't succeed, and because of documented buffer overflows (see the *BUGS* section below) the program refuses to execute. Executing a SUID program with the potential of buffer overflows is an extreme security risk.

**FATAL: too small MAX_RANDOM_STATE_SIZE...** The MAX_RANDOM_STATE_SIZE macro in secure_memory.h should be enlarged to at least the size displayed after the message and the program recompiled.

**FATAL: unhandled exception** This is a real bug in the program. Report this to the author along with the exact command-line arguments, the compiler used, operating system, etc.

**ERROR: some garbage left to cryptlib.** This is an indication of the bug in the program. Report this to the author along with other data described above. Nothing "bad" happened; everything was properly cleaned by cryptlib on exit. It is just an indication that some objects were not freed by the program before shutting down cryptlib.

## See Also

**[pwgen](https://linux.die.net/man/1/pwgen)** (1), **[mlockall](https://linux.die.net/man/2/mlockall)** (2)

```
Diceware Passphrase Home Page ,                                        http://www.diceware.com.
        Koremutake encoding ,                              http://shorl.com/koremutake.php.
        RFC1760: The S/KEY One-Time Password System .
        RFC2289: A One-Time Password System .
       Peter Gutmann,                         cryptlib ,     http://www.cs.auckland.ac.nz/~pgut001/cryptlib/.
        OpenSSL ,                  http://www.openssl.org.
```

## Authors

The secpwgen program and this manual page were written by Zeljko Vrba <[zvrba@globalnet.hr](mailto:zvrba@globalnet.hr)>.

## Bugs

The program **will crash** if *n* is too big. No checks are made for the internal buffer sizes. However, since this program is intended to be used by humans who must memorize their passphrases, this is not an issue. The program works correctly for "reasonable" sizes of *n* (e.g. less than 256).

BSD April 4, 2005 BSD