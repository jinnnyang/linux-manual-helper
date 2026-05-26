---
title: "relevation(1): searcher for Revelation files - Linux man page"
source: "https://linux.die.net/man/1/relevation"
---

# relevation(1) - Linux man page

## Name

relevation -- command-line searcher for **Revelation** files

## Synopsis

**relevation** [ **options** ] [ *search string* [ *...* ] ]

## Description

Access and print or search passwords in a **Revelation** password file.

Only read access is provided, to edit the files **Revelation** must be used.

With a search string, only entries that match the search string in any of its fields will be printed.

When no search string is provided the whole list of entries will be printed.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-f *file.revelation*** , **--file= *file.revelation***
: File name of the **revelation** file (the file containing the list of stored credentials).

**-p *password*** , **--password= *password***
: Decryption password.

**-a** , **--ask** , **-0** , **--stdin**
: Ask interactively for password.

When **-a** or **--ask** is used a prompt will be printed.
Use either one of this variants or **--password** .
**-t *type*** , **--type= *type***
: Print only entries of a certain type.

Known types: creditcard, cryptokey, database, door, email, folder, ftp, generic, phone, shell, website.
If preceded by a slash it will be negated, i.e. '-website' will select entries that are not of type website.
When searching for a string, folders are skipped (equivalent to '--type=-folder').
**-i** , **--case-insensitive**
: When searching for text, disregard case.

This is the default behaviour.
If the search string contains special/non-English characters this is likely to fail.
**-c** , **--case-sensitive**
: When searching for text, obey case.

**-s *search string*** , **--search= *search string*** , ***search string***
: Search the file for a pice of text. All fields will be searched.

**-h** , **--help**
: Show summary of options.

**--version**
: Show version information for relevation.

## Configuration File

A configuration file '.relevation.conf' located at the user's home directory can be used to avoid having to provide the filename and/or password on each run.

Example '~/.relevation.conf':

```
[relevation]
file=~/passwords.revelation
password=my secret password
```

Both file and password are optional, so you can store the filename without storing the password.

Please understand your password is stored in this file in clear text, modify the file permissions appropriately so that only your user can read it, otherwise your master password might be compromised and hence all your stored password will be too.

## See Also

*revelation (1)*

## Author

This manual page was written by Toni Corvera <[outlyer@gmail.com](mailto:outlyer@gmail.com)>. Permission is granted to copy, distribute and/or modify this document under the terms of a BSD 2-clause license.