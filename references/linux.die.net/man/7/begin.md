---
title: "begin(7): start transaction block - Linux man page"
source: "https://linux.die.net/man/7/begin"
---

# begin(7) - Linux man page

## Name

BEGIN - start a transaction block

## Synopsis

```
BEGIN [ WORK | TRANSACTION ] [  transaction_mode  [, ...] ]

where  transaction_mode  is one of:

   ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
```

## Description

**BEGIN** initiates a transaction block, that is, all statements after a **BEGIN** command will be executed in a single transaction until an explicit COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)] or ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)] is given. By default (without **BEGIN** ), PostgreSQL executes transactions in ''autocommit'' mode, that is, each statement is executed in its own transaction and a commit is implicitly performed at the end of the statement (if execution was successful, otherwise a rollback is done).

Statements are executed more quickly in a transaction block, because transaction start/commit requires significant CPU and disk activity. Execution of multiple statements inside a transaction is also useful to ensure consistency when making several related changes: other sessions will be unable to see the intermediate states wherein not all the related updates have been done.

If the isolation level or read/write mode is specified, the new transaction has those characteristics, as if SET TRANSACTION [ **[set_transaction](https://linux.die.net/man/7/set_transaction)** (7)] was executed.

## Parameters

**WORK**
**TRANSACTION**
: Optional key words. They have no effect.

Refer to SET TRANSACTION [ **[set_transaction](https://linux.die.net/man/7/set_transaction)** (7)] for information on the meaning of the other parameters to this statement.

## Notes

START TRANSACTION [ **[start_transaction](https://linux.die.net/man/7/start_transaction)** (7)] has the same functionality as **BEGIN** .

Use COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)] or ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)] to terminate a transaction block.

Issuing **BEGIN** when already inside a transaction block will provoke a warning message. The state of the transaction is not affected. To nest transactions within a transaction block, use savepoints (see SAVEPOINT [ **[savepoint](https://linux.die.net/man/7/savepoint)** (7)]).

For reasons of backwards compatibility, the commas between successive *transaction_modes* can be omitted.

## Examples

To begin a transaction block:

```
BEGIN;
```

## Compatibility

**BEGIN** is a PostgreSQL language extension. It is equivalent to the SQL-standard command START TRANSACTION [ **[start_transaction](https://linux.die.net/man/7/start_transaction)** (7)], whose reference page contains additional compatibility information.

Incidentally, the BEGIN key word is used for a different purpose in embedded SQL. You are advised to be careful about the transaction semantics when porting database applications.

## See Also

COMMIT [ **[commit](https://linux.die.net/man/7/commit)** (7)], ROLLBACK [ **[rollback](https://linux.die.net/man/7/rollback)** (7)], START TRANSACTION [ **[start_transaction](https://linux.die.net/man/7/start_transaction)** (7)], SAVEPOINT [ **[savepoint](https://linux.die.net/man/7/savepoint)** (7)]

## Referenced By

**[abort](https://linux.die.net/man/7/abort)** (7), **[declare](https://linux.die.net/man/7/declare)** (7), **[end](https://linux.die.net/man/7/end)** (7), **[lock](https://linux.die.net/man/7/lock)** (7), **[prepare_transaction](https://linux.die.net/man/7/prepare_transaction)** (7), **[release_savepoint](https://linux.die.net/man/7/release_savepoint)** (7), **[rollback_to_savepoint](https://linux.die.net/man/7/rollback_to_savepoint)** (7)