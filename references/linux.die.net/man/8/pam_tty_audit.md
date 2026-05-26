---
title: pam_tty_audit(8) - Linux man page
source: "https://linux.die.net/man/8/pam_tty_audit"
---

# pam_tty_audit(8) - Linux man page

## Name

pam_tty_audit - Enable or disable TTY auditing for specified users

## Synopsis

**pam_tty_audit.so** [disable= *patterns* ] [enable= *patterns* ]

## Description

The pam_tty_audit PAM module is used to enable or disable TTY auditing. By default, the kernel does not audit input on any TTY.

## Options

**disable=** *patterns*

: For each user matching one of comma-separated glob *patterns* , disable TTY auditing. This overrides any previous **enable** option matching the same user name on the command line.

**enable=** *patterns*
: For each user matching one of comma-separated glob *patterns* , enable TTY auditing. This overrides any previous **disable** option matching the same user name on the command line.

**open_only**
: Set the TTY audit flag when opening the session, but do not restore it when closing the session. Using this option is necessary for some services that don't **fork()** to run the authenticated session, such as **sudo** .

## Module Types Provided

Only the **session** type is supported.

## Return Values

PAM_SESSION_ERR

: Error reading or modifying the TTY audit flag. See the system log for more details.

PAM_SUCCESS
: Success.

## Notes

When TTY auditing is enabled, it is inherited by all processes started by that user. In particular, daemons restarted by an user will still have TTY auditing enabled, and audit TTY input even by other users unless auditing for these users is explicitly disabled. Therefore, it is recommended to use **disable=*** as the first option for most daemons using PAM.

To view the data that was logged by the kernel to audit use the command **aureport --tty** .

## Examples

Audit all administrative actions.

: 
  session
  
  required pam_tty_audit.so disable=* enable=root

## See Also

**[aureport](https://linux.die.net/man/8/aureport)** (8), **[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_tty_audit was written by Miloslav Trmač <[mitr@redhat.com](mailto:mitr@redhat.com)>.