---
title: "drop_conversion(7): remove conversion - Linux man page"
source: "https://linux.die.net/man/7/drop_conversion"
---

# drop_conversion(7) - Linux man page

## Name

DROP CONVERSION - remove a conversion

## Synopsis

```
DROP CONVERSION [ IF EXISTS ]  name  [ CASCADE | RESTRICT ]
```

## Description

**DROP CONVERSION** removes a previously defined conversion. To be able to drop a conversion, you must own the conversion.

## Parameters

**IF EXISTS**

: Do not throw an error if the conversion does not exist. A notice is issued in this case.

*name*

The name of the conversion. The conversion name can be schema-qualified.
**CASCADE**
**RESTRICT**
: These key words do not have any effect, since there are no dependencies on conversions.

## Examples

To drop the conversion named myname:

```
DROP CONVERSION myname;
```

## Compatibility

There is no **DROP CONVERSION** statement in the SQL standard.

## See Also

ALTER CONVERSION [ **[alter_conversion](https://linux.die.net/man/7/alter_conversion)** (7)], CREATE CONVERSION [ **[create_conversion](https://linux.die.net/man/7/create_conversion)** (7)]