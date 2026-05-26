---
title: mouse-test(1) - Linux man page
source: "https://linux.die.net/man/1/mouse-test"
---

# mouse-test(1) - Linux man page

## Name

mouse-test - a tool for determining mouse type and device it's attached to.

## Syntax

**mouse-test** [ *device* ... ]

## Description

This experimental and incomplete application tries to help in detecting which protocol does your mouse speak. It is able to detect MouseMan devices, and to choose between -t ms (three-buttons aware) and -t bare old two-buttons-only serial mice.

## Bugs

I know the application is buggy, but I only own one mouse device. If you are interested in this application, just call me and awake me from my laziness.

### Options

*device*
: [ *device* ... ]

Check this *device* for a mouse. If no devices are listed, mouse-test will try all possible devices.

## Author

Alessandro Rubini <[rubini@linux.it](mailto:rubini@linux.it)>

## Files

```
/dev/*              The devices used to search for a mouse
```

## See Also

```
gpm (8)
```