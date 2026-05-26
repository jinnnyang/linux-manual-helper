---
title: "rem(1): Invoke Remind with default filename - Linux man page"
source: "https://linux.die.net/man/1/rem"
---

# rem(1) - Linux man page

## Name

rem - Invoke Remind with a default filename

## Synopsis

**rem [** *options* ] [ *date* ] [ **rep* ] [ *time* ]

## Description

**rem** is a symbolic link to **remind** . When **remind** determines that it has been invoked as **rem** , it uses a default filename rather than expecting a filename to be supplied on the command line.

If the environment variable DOTREMINDERS is set, **remind** uses the value of DOTREMINDERS as the filename. Otherwise, **remind** uses the filename $HOME/.reminders

## Author

Remind was written by David F. Skoll <[dfs@roaringpenguin.com](mailto:dfs@roaringpenguin.com)>

## See Also

**remind**