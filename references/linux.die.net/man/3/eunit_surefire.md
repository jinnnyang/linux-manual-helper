---
title: "eunit_surefire(3): Surefire reports for EUnit - Linux man page"
source: "https://linux.die.net/man/3/eunit_surefire"
---

# eunit_surefire(3) - Linux man page

## Name

eunit_surefire - Surefire reports for EUnit (Format used by Maven and Atlassian Bamboo for example to integrate test results).

## Description

Surefire reports for EUnit (Format used by Maven and Atlassian Bamboo for example to integrate test results). Based on initial code from Paul Guyot.

Example: Generate XML result file in the current directory:

```
eunit:test([fib, eunit_examples],
           [{report,{eunit_surefire,[{dir,"."}]}}]).
```

## Exports

**handle_begin(Kind, Data, St) -> term()**

**handle_cancel(X1, Data, St) -> term()**
**handle_end(X1, Data, St) -> term()**
**init(Options) -> term()**
**start() -> term()**
**start(Options) -> term()**
**terminate(X1, St) -> term()**

## See Also

**eunit**

## Authors

Mickaël Rémond *<[mickael.remond@process-one.net](mailto:mickael.remond@process-one.net)>*