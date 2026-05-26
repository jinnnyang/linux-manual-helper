---
title: "fflogview(1): log messages - Linux man page"
source: "https://linux.die.net/man/1/fflogview"
---

# fflogview(1) - Linux man page

## Name

fflogview - Show log messages

## Synopsis

```
fflogview  [-h] [hostname[:port]]
```

## Description

This program connects to a Fawkes instance over the network and shows all log messages created by that instance.

## Options

**-h**

: Show help instructions.

*[hostname[:port]]*
: Optionally hostname and port to connect to. If not given defaults to localhost:1910.

## Examples

**fflogview myrobot:1910**

: Show log messages of Fawkes instance running on host myrobot and listening on port 1910.

## See Also

**[fawkes](https://linux.die.net/man/8/fawkes)** (8)

## Author

Written by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Documentation

Documentation by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Fawkes

Part of the Fawkes Robot Software Framework. Project website is at [http://www.fawkesrobotics.org](http://www.fawkesrobotics.org/)