---
title: authman(1) - Linux man page
source: "https://linux.die.net/man/1/authman"
---

# authman(1) - Linux man page

## Name

authman - manage CGI::Auth files for user web logins

## Description

This is to manage a users.dat type file for user logins into scripts via the web the main argument is the path to where the user.dat file is or you want it to be at.

## Usage Example

```
cgiauthman /var/www/cgi-bin/auth/users.dat
```

## Option Flags

```
-p prune, get rid of old session files
```

## Notes

From the original authman.pl from CGI::Auth

## Author

Leo Charre