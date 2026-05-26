---
title: "end(7): commit current transaction - Linux man page"
source: "https://linux.die.net/man/7/end"
---

# end(7) - Linux man page

## Name

END - commit the current transaction

## Synopsis

```
END [ WORK | TRANSACTION ]
```

## Description

**END** commits the current transaction. All changes made by the transaction become visible to others and are guaranteed to be durable if a crash occurs. This command is a PostgreSQL extension that is equivalent to COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)].

## Parameters

**WORK**
**TRANSACTION**
: Optional key words. They have no effect.

## Notes

Use ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)] to abort a transaction.

Issuing **END** when not inside a transaction does no harm, but it will provoke a warning message.

## Examples

To commit the current transaction and make all changes permanent:

```
END;
```

## Compatibility

**END** is a PostgreSQL extension that provides functionality equivalent to COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)], which is specified in the SQL standard.

## See Also

BEGIN [ **[begin](https://linux.die.net/man/7/begin)** (7)], COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)], ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)]