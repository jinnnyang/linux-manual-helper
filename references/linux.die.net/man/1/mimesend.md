---
title: "mimesend(1): send files via MIME mail, from - Linux man page"
source: "https://linux.die.net/man/1/mimesend"
---

# mimesend(1) - Linux man page

## Name

mimesend - send files via MIME mail, from the command line

## Usage

Pretty basic:

```
mimesend [-n] [-t to] [-s subj] (-f file [-m type])+
    -n        Don't actually send it; just print it to stdout.
    -t to     The "to" address.
    -s subj   The subject of the message.
    -f file   Path to attached file.
    -m type   MIME type of last -f file.
```

For example:

```
mimesend -t you@yourhost.com -s "Hello, nurse!"
      -f greetings.htm -f foo.gif
```

## Author

Eryq, [eryq@zeegee.com](mailto:eryq@zeegee.com)

8 Jan 1997