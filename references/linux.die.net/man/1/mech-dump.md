---
title: "mech-dump(1): Dumps info about web page - Linux man page"
source: "https://linux.die.net/man/1/mech-dump"
---

# mech-dump(1) - Linux man page

## Name

mech-dump - Dumps information about a web page

## Synopsis

mech-dump [options] [file|url]

Options:

```
--headers       Dump HTTP response headers
--forms         Dump table of forms (default action)
--links         Dump table of links
--images        Dump table of images
--all           Dump all four of the above, in that order

--user=user     Set the username
--password=pass Set the password

--agent=agent   Specify the UserAgent to pass
--agent-alias=alias
                Specify the alias for the UserAgent to pass.
                Pick one of:
                    * Windows IE 6
                    * Windows Mozilla
                    * Mac Safari
                    * Mac Mozilla
                    * Linux Mozilla
                    * Linux Konqueror

--absolute      Show URLs as absolute, even if relative in the page
--help          Show this message
```

The order of the options specified is relevant. Repeated options get repeated dumps.