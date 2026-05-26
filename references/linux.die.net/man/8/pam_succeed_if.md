---
title: "pam_succeed_if(8): test account characteristics - Linux man pagetemu"
source: "https://linux.die.net/man/8/pam_succeed_if"
---

# pam_succeed_if(8) - Linux man page

## Name

pam_succeed_if - test account characteristics

## Synopsis

**pam_succeed_if.so** [ *flag* ...] [ *condition* ...]

## Description

pam_succeed_if.so is designed to succeed or fail authentication based on characteristics of the account belonging to the user being authenticated. One use is to select whether to load other modules based on this test.

The module should be given one or more conditions as module arguments, and authentication will succeed only if all of the conditions are met.

## Options

The following *flag* s are supported:

**debug**

: Turns on debugging messages sent to syslog.

**use_uid**
: Evaluate conditions using the account of the user whose UID the application is running under instead of the user being authenticated.

**quiet**
: Don't log failure or success to the system log.

**quiet_fail**
: Don't log failure to the system log.

**quiet_success**
: Don't log success to the system log.

*Condition* s are three words: a field, a test, and a value to test for.

Available fields are *user* , *uid* , *gid* , *shell* , *home* and *service* :

**field < number**
: Field has a value numerically less than number.

**field <= number**
: Field has a value numerically less than or equal to number.

**field eq number**
: Field has a value numerically equal to number.

**field >= number**
: Field has a value numerically greater than or equal to number.

**field > number**
: Field has a value numerically greater than number.

**field ne number**
: Field has a value numerically different from number.

**field = string**
: Field exactly matches the given string.

**field != string**
: Field does not match the given string.

**field =~ glob**
: Field matches the given glob.

**field !~ glob**
: Field does not match the given glob.

**field in item:item:...**
: Field is contained in the list of items separated by colons.

**field notin item:item:...**
: Field is not contained in the list of items separated by colons.

**user ingroup group**
: User is in given group.

**user notingroup group**
: User is not in given group.

**user innetgr netgroup**
: (user,host) is in given netgroup.

**user notinnetgr group**
: (user,host) is not in given netgroup.

## Module Types Provided

All module types ( **account** , **auth** , **password** and **session** ) are provided.

## Return Values

PAM_SUCCESS

: The condition was true.

PAM_AUTH_ERR
: The condition was false.

PAM_SERVICE_ERR
: A service error occurred or the arguments can't be parsed correctly.

## Examples

To emulate the behaviour of *pam_wheel* , except there is no fallback to group 0:

: 
  ```
  auth required pam_succeed_if.so quiet user ingroup wheel
  ```

Given that the type matches, only loads the othermodule rule if the UID is over 500. Adjust the number after default to skip several rules.
: 
  ```
  type [default=1 success=ignore] pam_succeed_if.so quiet uid > 500
  type required othermodule.so arguments...
  ```

## See Also

**[glob](https://linux.die.net/man/7/glob)** (7), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

Nalin Dahyabhai <[nalin@redhat.com](mailto:nalin@redhat.com)>

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJous-FkCYFNoj259u2DYqM&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1ed32a8e133949768c6c98aafe8f5eb6-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1ed32a8e133949768c6c98aafe8f5eb6-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)