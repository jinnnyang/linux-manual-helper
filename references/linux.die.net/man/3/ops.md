---
title: ops(3) - Linux man page
source: "https://linux.die.net/man/3/ops"
---

# ops(3) - Linux man page

## Name

ops - Perl pragma to restrict unsafe operations when compiling

## Synopsis

```
perl -Mops=:default ...    # only allow reasonably safe operations

perl -M-ops=system ...     # disable the 'system' opcode
```

## Description

Since the "ops" pragma currently has an irreversible global effect, it is only of significant practical use with the "-M" option on the command line.

See the Opcode module for information about opcodes, optags, opmasks and important information about safety.

## See Also

Opcode, Safe, perlrun