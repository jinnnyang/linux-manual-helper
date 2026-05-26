---
title: pam_echo(8) - Linux man page
source: "https://linux.die.net/man/8/pam_echo"
---

# pam_echo(8) - Linux man page

## Name

pam_echo - PAM module for printing text messages

## Synopsis

**pam_echo.so** [file= */path/message* ]

## Description

The *pam_echo* PAM module is for printing text messages to inform user about special things. Sequences starting with the *%* character are interpreted in the following way:

*%H*

: The name of the remote host (PAM_RHOST).

*%h*
: The name of the local host.

*%s*
: The service name (PAM_SERVICE).

*%t*
: The name of the controlling terminal (PAM_TTY).

*%U*
: The remote user name (PAM_RUSER).

*%u*
: The local user name (PAM_USER).

All other sequences beginning with *%* expands to the characters following the *%* character.

## Options

**file=** */path/message*

: The content of the file /path/message will be printed with the PAM conversion function as PAM_TEXT_INFO.

## Module Types Provided

All module types ( **auth** , **account** , **password** and **session** ) are provided.

## Return Values

PAM_BUF_ERR

: Memory buffer error.

PAM_SUCCESS
: Message was successful printed.

PAM_IGNORE
: PAM_SILENT flag was given or message file does not exist, no message printed.

## Examples

For an example of the use of this module, we show how it may be used to print information about good passwords:

: 
  ```
  password optional pam_echo.so file=/usr/share/doc/good-password.txt
  password required pam_unix.so
  ```

## See Also

**[pam.conf](https://linux.die.net/man/8/pam.conf)** (8), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

Thorsten Kukuk <[kukuk@thkukuk.de](mailto:kukuk@thkukuk.de)>