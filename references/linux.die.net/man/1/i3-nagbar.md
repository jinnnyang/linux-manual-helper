---
title: i3-nagbar(1) - Linux man page
source: "https://linux.die.net/man/1/i3-nagbar"
---

# i3-nagbar(1) - Linux man page

## Name

i3-nagbar - displays an error bar on top of your screen

## Synopsis

i3-nagbar -m *message* -b *label action*

## Description

i3-nagbar is used by i3 to tell you about errors in your configuration file (for example). While these errors are logged to the logfile (if any), the past has proven that users are either not aware of their logfile or do not check it after modifying the configuration file.

## Example

```
i3-nagbar -m 'You have an error in your i3 config file!' \
-b 'edit config' 'xterm $EDITOR ~/.i3/config'
```

## See Also

**[i3](https://linux.die.net/man/1/i3)** (1)

## Author

Michael Stapelberg and contributors