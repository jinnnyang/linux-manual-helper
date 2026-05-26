---
title: "passwd(5): password file - Linux man page"
source: "https://linux.die.net/man/5/passwd"
---

# passwd(5) - Linux man page

## Name

passwd - password file

## Description

The */etc/passwd* file is a text file that describes user login accounts for the system. It should have read permission allowed for all users (many utilities, like ***[ls](https://linux.die.net/man/1/ls)** (1)* use it to map user IDs to usernames), but write access only for the superuser.

In the good old days there was no great problem with this general read permission. Everybody could read the encrypted passwords, but the hardware was too slow to crack a well-chosen password, and moreover the basic assumption used to be that of a friendly user-community. These days many people run some version of the shadow password suite, where */etc/passwd* has an aqxaq character in the password field, and the encrypted passwords are in */etc/shadow* , which is readable by the superuser only.

If the encrypted password, whether in */etc/passwd* or in */etc/shadow* , is an empty string, login is allowed without even asking for a password. Note that this functionality may be intentionally disabled in applications, or configurable (for example using the "nullok" or "nonull" arguments to pam_unix.so).

If the encrypted password in */etc/passwd* is " **NP** " (without the quotes), the shadow record should be obtained from an NIS+ server.

Regardless of whether shadow passwords are used, many system administrators use an asterisk (*) in the encrypted password field to make sure that this user can not authenticate him- or herself using a password. (But see NOTES below.)

If you create a new login, first put an asterisk (*) in the password field, then use ***[passwd](https://linux.die.net/man/1/passwd)** (1)* to set it.

Each line of the file describes a single user, and contains seven colon-separated fields:

> name:password:UID:GID:GECOS:directory:shell

The field are as follows:

*name*
: This is the user's login name. It should not contain capital letters.

*password*
: This is either the encrypted user password, an asterisk (*), or the letter aqxaq. (See ***[pwconv](https://linux.die.net/man/8/pwconv)** (8)* for an explanation of aqxaq.)

*UID*
: The privileged *root* login account (superuser) has the user ID 0.

*GID*
: This is the numeric primary group ID for this user. (Additional groups for the user are defined in the system group file; see ***[group](https://linux.die.net/man/5/group)** (5)* ).

*GECOS*
: This field (sometimes called the "comment field") is optional and used only for informational purposes. Usually, it contains the full username. Some programs (for example, ***[finger](https://linux.die.net/man/1/finger)** (1)* ) display information from this field.

GECOS stands for "General Electric Comprehensive Operating System",
: which was renamed to GCOS when GE's large systems division was sold to Honeywell. Dennis Ritchie has reported: "Sometimes we sent printer output or batch jobs to the GCOS machine. The gcos field in the password file was a place to stash the information for the $IDENTcard. Not elegant."

*directory*
: This is the user's home directory: the initial directory where the user is placed after logging in. The value in this field is used to set the **HOME** environment variable.

*shell*
: This is the program to run at login (if empty, use */bin/sh* ). If set to a nonexistent executable, the user will be unable to login through ***[login](https://linux.die.net/man/1/login)** (1)* . The value in this field is used to set the **SHELL** environment variable.

## Files

*/etc/passwd*

## Notes

If you want to create user groups, there must be an entry in */etc/group* , or no group will exist.

If the encrypted password is set to an asterisk (*), the user will be unable to login using ***[login](https://linux.die.net/man/1/login)** (1)* , but may still login using ***[rlogin](https://linux.die.net/man/1/rlogin)** (1)* , run existing processes and initiate new ones through ***[rsh](https://linux.die.net/man/1/rsh)** (1)* , ***[cron](https://linux.die.net/man/8/cron)** (8)* , ***[at](https://linux.die.net/man/1/at)** (1)* , or mail filters, etc. Trying to lock an account by simply changing the shell field yields the same result and additionally allows the use of ***[su](https://linux.die.net/man/1/su)** (1)* .

## See Also

***[login](https://linux.die.net/man/1/login)** (1)* , ***[passwd](https://linux.die.net/man/1/passwd)** (1)* , ***[su](https://linux.die.net/man/1/su)** (1)* , ***[getpwent](https://linux.die.net/man/3/getpwent)** (3)* , ***[getpwnam](https://linux.die.net/man/3/getpwnam)** (3)* , ***[crypt](https://linux.die.net/man/3/crypt)** (3)* , ***[group](https://linux.die.net/man/5/group)** (5)* , ***[shadow](https://linux.die.net/man/5/shadow)** (5)*

## Referenced By

**[authconfig](https://linux.die.net/man/8/authconfig)** (8), **[chage](https://linux.die.net/man/1/chage)** (1), **[chfn](https://linux.die.net/man/1/chfn)** (1), **[chsh](https://linux.die.net/man/1/chsh)** (1), **[darcs](https://linux.die.net/man/1/darcs)** (1), **[dash](https://linux.die.net/man/1/dash)** (1), **[environ](https://linux.die.net/man/5/environ)** (5), **[environ](https://linux.die.net/man/7/environ)** (7), **[fgetpwent](https://linux.die.net/man/3/fgetpwent)** (3), **[fgetpwent_r](https://linux.die.net/man/3/fgetpwent_r)** (3), **[ftpd](https://linux.die.net/man/8/ftpd)** (8), **[ftpusers](https://linux.die.net/man/5/ftpusers)** (5), **[getgrouplist](https://linux.die.net/man/3/getgrouplist)** (3), **[getpw](https://linux.die.net/man/3/getpw)** (3), **[git-commit-tree](https://linux.die.net/man/1/git-commit-tree)** (1), **[git-var](https://linux.die.net/man/1/git-var)** (1), **[groff_mdoc](https://linux.die.net/man/7/groff_mdoc)** (7), **[grpck](https://linux.die.net/man/8/grpck)** (8), **[libbind-irs.conf](https://linux.die.net/man/5/libbind-irs.conf)** (5), **[login.defs](https://linux.die.net/man/5/login.defs)** (5), **[mdoc.samples](https://linux.die.net/man/7/mdoc.samples)** (7), **[mknetid](https://linux.die.net/man/8/mknetid)** (8), **[netgroup](https://linux.die.net/man/5/netgroup)** (5), **[newusers](https://linux.die.net/man/8/newusers)** (8), **[nscd](https://linux.die.net/man/8/nscd)** (8), **[postconf](https://linux.die.net/man/1/postconf)** (1), **[pwck](https://linux.die.net/man/8/pwck)** (8), **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[slapd-passwd](https://linux.die.net/man/5/slapd-passwd)** (5), **[slapd.backends](https://linux.die.net/man/5/slapd.backends)** (5), **[smbpasswd](https://linux.die.net/man/5/smbpasswd)** (5), **[submit](https://linux.die.net/man/1/submit)** (1), **[sudo](https://linux.die.net/man/8/sudo)** (8), **[userhelper](https://linux.die.net/man/8/userhelper)** (8), **[userinfo](https://linux.die.net/man/1/userinfo)** (1), **[vipw](https://linux.die.net/man/8/vipw)** (8), **[winbindd](https://linux.die.net/man/8/winbindd)** (8), **[ypchfn](https://linux.die.net/man/1/ypchfn)** (1), **[yppasswdd](https://linux.die.net/man/8/yppasswdd)** (8)