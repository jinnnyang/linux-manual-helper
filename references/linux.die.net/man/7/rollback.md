---
title: "rollback(7): abort current transaction - Linux man page"
source: "https://linux.die.net/man/7/rollback"
---

# rollback(7) - Linux man page

## Name

ROLLBACK - abort the current transaction

## Synopsis

```
ROLLBACK [ WORK | TRANSACTION ]
```

## Description

**ROLLBACK** rolls back the current transaction and causes all the updates made by the transaction to be discarded.

## Parameters

**WORK**
**TRANSACTION**
: Optional key words. They have no effect.

## Notes

Use COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)] to successfully terminate a transaction.

Issuing **ROLLBACK** when not inside a transaction does no harm, but it will provoke a warning message.

## Examples

To abort all changes:

```
ROLLBACK;
```

## Compatibility

The SQL standard only specifies the two forms ROLLBACK and ROLLBACK WORK. Otherwise, this command is fully conforming.

## See Also

BEGIN [ **[begin](https://linux.die.net/man/7/begin)** (7)], COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)], ROLLBACK TO SAVEPOINT [ **[rollback_to_savepoint](https://linux.die.net/man/7/rollback_to_savepoint)** (7)]

## Referenced By

**[abort](https://linux.die.net/man/7/abort)** (7), **[declare](https://linux.die.net/man/7/declare)** (7), **[end](https://linux.die.net/man/7/end)** (7), **[lock](https://linux.die.net/man/7/lock)** (7), **[release_savepoint](https://linux.die.net/man/7/release_savepoint)** (7), **[savepoint](https://linux.die.net/man/7/savepoint)** (7), **[start_transaction](https://linux.die.net/man/7/start_transaction)** (7)