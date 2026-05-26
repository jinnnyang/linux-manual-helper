---
title: razor-whitelist(5) - Linux man page
source: "https://linux.die.net/man/5/razor-whitelist"
---

# razor-whitelist(5) - Linux man page

## Name

"razor-whitelist" - Format for Vipul's Razor Whitelist

## Description

The razor whitelist is a list of email addresses and body signatures. Emails that match the whitelist are not processed by any of the Razor Agents. That is, They are not checked, reported, or revoked. In the case of **[razor-check](https://linux.die.net/man/1/razor-check)** (1), they are instantly marked as non-spam.

## Location

The razor whitelist is usually "<razorhome>/razor-whitelist". The "whitelist" parameter in **[razor-agent.conf](https://linux.die.net/man/5/razor-agent.conf)** (5) should point to this file. If the "whitelist" parameter in **[razor-agent.conf](https://linux.die.net/man/5/razor-agent.conf)** (5) is missing, "whitelist" is not used.

## Format

Each whitelist rule is placed on a line of its own. Lines that begin in a '#' character are considered to be comments and are ignored by the parser. A rule contains the name of a header and the string to match against the header, separated by whitespace. Here are some examples:

```
to bugtraq@securityfocus.com
cc a.list@somewhere.net
```

These rules imply that when a mail contains "[bugtraq@securityfocus.com](mailto:bugtraq@securityfocus.com)" in its 'to' and 'cc' headers, it should be whitelisted. It's worth noting that a match occurs if the address string matches any part of the address.

```
from @mydomain.com
```

A special rule called 'sha1' can be used for whitelisting signatures. For example:

```
sha1 75f8bcc2357366bbfa9c6ab0b6e5648ed0cf7083
```

whitelists a message with the body of 'test'.

## Authors

Vipul Ved Prakash <[mail@vipul.net](mailto:mail@vipul.net)>, and Chad Norwood <[chad@samo.org](mailto:chad@samo.org)>

## See Also

**razor-agents** (1), **[razor-agent.conf](https://linux.die.net/man/5/razor-agent.conf)** (5), **[razor-check](https://linux.die.net/man/1/razor-check)** (1), **[razor-admin](https://linux.die.net/man/1/razor-admin)** (1), **[razor-report](https://linux.die.net/man/1/razor-report)** (1), **[razor-revoke](https://linux.die.net/man/1/razor-revoke)** (1)

## License

This is free software, distributed under the Artistic License 2.0.

## Referenced By

**[razor-agents](https://linux.die.net/man/5/razor-agents)** (5)