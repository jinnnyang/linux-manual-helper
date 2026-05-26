---
title: "block(1): temporarily block delivery of events - Linux man page"
source: "https://linux.die.net/man/1/block"
---

# block(1) - Linux man page

## Name

block - temporarily block delivery of events

**Synopsis**

block [OPTIONS...]

**Description**

• -l or --local Release the block at the end of the currently innermost block scope

• -g or --global Never automatically release the lock

• -e or --erase Release global block

**Example**

```
block -g
#Do something that should not be interrupted
block -e
```