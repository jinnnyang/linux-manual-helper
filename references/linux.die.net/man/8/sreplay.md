---
title: sreplay(8) - Linux man page
source: "https://linux.die.net/man/8/sreplay"
---

# sreplay(8) - Linux man page

## Name

sreplay - replay a log file created with slog or sslogger

## Synopsis

sreplay <filename>

## Description

sreplay allows users to replay sessions created with the sslogger utility.

## Options

**sreplay <filename>** Replays interactive session identified by filename

**sreplay help:**
: 
  Press the following keys during the sreplay session: f or / Find a string (not implemented yet)  
  n or / Find the next match (not yet implemented)  
  r or ? Find backwards (not implemented yet)  
  b Back up 1 line  
  <enter> Display next line  
  <anykey> Display next char  
  q quit  
  + or p Starts auto-replay
  
  During playback: + Increase playback speed  
  - Decrease playback speed  
  <anykey> End auto-replay

## Return Values

Non-zero on error

## Files

*/var/log/slog/**

> Default directory in which sessions are logged

## Configuration Files

/etc/group:
: #To allow user2 to replay all session files, add user2 to the sloggers group  
  sloggers:x:480:user2

/etc/sslogger.d/sslogger.conf:
: Configuration file for sslogger

## Examples

$ sreplay <filename>  
- Replays an interactive session log (may require user to be added to sloggers group, see (CONFIGURATION FILES)

## Bugs

If you feel you have found a bug in slogger utility, please submit a bug report at [http://sslogger.sourceforge.net](http://sslogger.sourceforge.net/)

## Support

Limited free support is available via the slogger-users mailing list, see [http://sslogger.sourceforge.net](http://sslogger.sourceforge.net/) to subscribe or search the archives.

## Author

Edward Brand <[edbrand@brandint.com](mailto:edbrand@brandint.com)>

## See Also

***[slog](https://linux.die.net/man/8/slog)** (8) **sreplay** (8) **[sslogger](https://linux.die.net/man/8/sslogger)** (8) **[sudo](https://linux.die.net/man/8/sudo)** (8)* , ***suders** (8)* , ***su** (2)*

## Referenced By

**[sslogger-slogd](https://linux.die.net/man/8/sslogger-slogd)** (8), **[sslogger.conf](https://linux.die.net/man/5/sslogger.conf)** (5)