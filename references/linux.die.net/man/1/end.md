---
title: "end(1): end block of commands - Linux man page"
source: "https://linux.die.net/man/1/end"
---

# end(1) - Linux man page

## Name

end - end a block of commands.

**Synopsis**

```
begin; [COMMANDS...] end
if CONDITION; COMMANDS_TRUE...; [else; COMMANDS_FALSE...;] end
while CONDITION; COMMANDS...; end
for VARNAME in [VALUES...]; COMMANDS...; end
switch VALUE; [case [WILDCARD...]; [COMMANDS...]; ...] end
```

**Description**

end ends a block of commands. For more information, read the documentation for the block constructs, such as if, for and while.

The end command does not change the current exit status.