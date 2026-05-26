---
title: "cadaver(1): WebDAV client for Unix - Linux man page"
source: "https://linux.die.net/man/1/cadaver"
---

# cadaver(1) - Linux man page

## Name

cadaver - A command-line WebDAV client for Unix.

## Synopsis

cadaver [-et][-V][-h] http://hostname[:port]/path

## Description

**cadaver** supports file upload, download, on-screen display, namespace operations (move and copy), collection creation and deletion, and locking operations.

Its operation is similar to the standard BSD ***[ftp](https://linux.die.net/man/1/ftp)** (1)* client and the Samba Project's ***[smbclient](https://linux.die.net/man/1/smbclient)** (1)* . A user familiar with these tools should be quite comfortable with cadaver.

## Options

-e, --expect100
: Enable sending of 'Expect: 100-continue' header.

-t, --tolerant
: Allow cd/open into non-WebDAV enabled collection; use if the server or proxy server has WebDAV compliance problems.

-V, --version
: Display version information and exit.

-h, --help
: Display this help message and exit.

## Command Reference

ls [path]
: List contents of current [or other] collection

cd path
: Change to specified collection

pwd
: Display name of current collection

put local [remote]
: Upload local file

get remote [local]
: Download remote resource

mget remote...
: Download many remote resources

mput local...
: Upload many local files

edit resource
: Edit given resource

less remote...
: Display remote resource through pager

mkcol remote...
: Create remote **collection** (s)

cat remote...
: Display remote **resource** (s)

delete remote...
: Delete non-collection **resource** (s)

rmcol remote...
: Delete remote collections and ALL contents

copy source... dest
: Copy **resource** (s) from source to dest

move source... dest
: Move **resource** (s) from source to dest

lock resource
: Lock given resource

unlock resource
: Unlock given resource

discover resource
: Display lock information for resource

steal resource
: Steal lock token for resource

showlocks
: Display list of owned locks

propnames res
: Names of properties defined on resource

chexec [+|-] remote
: Change isexecutable property of resource

propget res [propname]
: Retrieve properties of resource

propset res propname value
: Set property on resource

set [option] [value]
: Set an option, or display options

open URL
: Open connection to given URL

close
: Close current connection

quit
: Exit program

unset [option] [value]
: Unsets or clears value from option.

lcd [directory]
: Change local working directory

lls [options]
: Display local directory listing

lpwd
: Print local working directory

logout
: Logout of authentication session

help [command]
: Display help message

## Examples

cadaver http://dav.example.com/
: Connects to the server myserver.example.com, opening the root collection.

cadaver http://zope.example.com:8022/Users/fred/
: Connects to the server zope.example.com using port 8022, opening the collection "/Users/fred/".

cadaver https://secure.example.com/
: Connects to a server called secure.example.com using SSL.

## Files

~/.cadaverrc
: Individual user settings that can override cadaver defaults.

## Author

Joe Orton <[cadaver@webdav.org](mailto:cadaver@webdav.org)>

## See Also

***[ftp](https://linux.die.net/man/1/ftp)** (1)* , ***[smbclient](https://linux.die.net/man/1/smbclient)** (1)*

## Referenced By

**[mount.davfs](https://linux.die.net/man/8/mount.davfs)** (8)