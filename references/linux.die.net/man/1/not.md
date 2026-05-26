---
title: "not(1): negate exit status of job - Linux man page"
source: "https://linux.die.net/man/1/not"
---

# not(1) - Linux man page

## Name

not - negate the exit status of a job

**Synopsis**

not COMMAND [OPTIONS...]

**Description**

The not builtin is used to negate the exit status of another command.

**Example**

The following code reports an error and exits if no file named spoon can be found.

```
if not test -f spoon
```
: 
  echo There is no spoon
  
  exit 1

end