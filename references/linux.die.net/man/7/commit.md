---
title: "commit(7): commit current transaction - Linux man page"
source: "https://linux.die.net/man/7/commit"
---

# commit(7) - Linux man page

## Name

COMMIT - commit the current transaction

## Synopsis

```
COMMIT [ WORK | TRANSACTION ]
```

## Description

**COMMIT** commits the current transaction. All changes made by the transaction become visible to others and are guaranteed to be durable if a crash occurs.

## Parameters

**WORK**
**TRANSACTION**
: Optional key words. They have no effect.

## Notes

Use ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)] to abort a transaction.

Issuing **COMMIT** when not inside a transaction does no harm, but it will provoke a warning message.

## Examples

To commit the current transaction and make all changes permanent:

```
COMMIT;
```

## Compatibility

The SQL standard only specifies the two forms COMMIT and COMMIT WORK. Otherwise, this command is fully conforming.

## See Also

BEGIN [ **[begin](https://linux.die.net/man/7/begin)** (7)], ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)]

## Referenced By

**[abort](https://linux.die.net/man/7/abort)** (7), **[declare](https://linux.die.net/man/7/declare)** (7), **[end](https://linux.die.net/man/7/end)** (7), **[lock](https://linux.die.net/man/7/lock)** (7), **[release_savepoint](https://linux.die.net/man/7/release_savepoint)** (7), **[rollback_to_savepoint](https://linux.die.net/man/7/rollback_to_savepoint)** (7), **[savepoint](https://linux.die.net/man/7/savepoint)** (7), **[start_transaction](https://linux.die.net/man/7/start_transaction)** (7)