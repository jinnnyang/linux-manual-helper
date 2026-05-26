---
title: "cp_thread_pool(3): thread pool implementation - Linux man page"
source: "https://linux.die.net/man/3/cp_thread_pool"
---

# cp_thread_pool(3) - Linux man page

## Name

cp_thread_pool - a thread pool implementation

## Synopsis

**#include <cprops/thread.h>**

**cp_thread_pool *cp_thread_pool_create(int** *min_size* **, int** *max_size* **);**

**void cp_thread_pool_destroy(cp_thread_pool *** *pool* **);**

**int cp_thread_pool_stop(cp_thread_pool *** *pool* **);**

**cp_thread *cp_thread_pool_get(cp_thread_pool *** *pool* **,**

**cp_thread_action** *action* **, void *** *prm* **);**

**cp_thread *cp_thread_pool_get_stoppable(cp_thread_pool *** *pool* **,**

**cp_thread_action** *action* **, void *** *action_prm* **, cp_thread_stop_fn** *stop_fn* **, void *** *stop_prm* **);**

**cp_thread *cp_thread_pool_get_nb(cp_thread_pool *** *pool* **,**

**cp_thread_action** *action* **, void *** *prm* **);**

**cp_thread *cp_thread_pool_get_stoppable_nb(cp_thread_pool *** *pool* **,**

**cp_thread_action** *action* **, void *** *action_prm* **, cp_thread_stop_fn** *stop_fn* **, void *** *stop_prm* **);**

**cp_thread *cp_thread_pool_get_impl(cp_thread_pool *** *pool* **,**

**cp_thread_action** *action* **, void *** *action_prm* **, cp_thread_stop_fn** *stop_fn* **, void *** *stop_prm* **, int** *block* **);**

**int cp_thread_pool_wait(cp_thread_pool *** *pool* **);**

**int cp_thread_pool_count_available(cp_thread_pool *** *pool* **);**

## Description

When calling **cp_thread_pool_create** *min* threads are created and set in wait mode. **cp_thread_pool_get** requests a thread from the pool. If one is available the function specified by the *action* parameter is invoked with the given *prm* parameter. If no thread is available but the pool size is less than the *max* value given at creation time, a new thread is created to perform the requested action. Otherwise **cp_thread_pool_get** will block until a thread becomes available or **cp_thread_pool_stop** is called on the pool, either directly or by **cp_thread_pool_destroy** .

**cp_thread_pool_get_nb** never blocks but may return **NULL** if the pool has reached maximal size and no free threads are available.

**cp_thread_pool_get_stoppable** allows specifying a stop function and an optional stop parameter. The stop function is called by the framework on shutdown - enabling client code to terminate and perform cleanup for example. If no stop parameter is set, the stop function is invoked with the action parameter the client thread was initialized with. **cp_thread_pool_get_stoppable_nb** is the equivalent non-blocking version.

The stop function should be defined as

: 
  ```
  int cp_thread_stop_function(void *stop_prm);
  ```

Load balancing different operations by switching threads from one to the other can be done by defining a **[cp_pooled_thread_client_interface](https://linux.die.net/man/3/cp_pooled_thread_client_interface)** (3) for each action and registering them with the same **[cp_pooled_thread_scheduler](https://linux.die.net/man/3/cp_pooled_thread_scheduler)** (3).

**cp_thread_pool_wait** blocks until all threads are done executing.

## See Also

**[cp_pooled_thread_client_interface](https://linux.die.net/man/3/cp_pooled_thread_client_interface)** (3), **[cp_pooled_thread_scheduler](https://linux.die.net/man/3/cp_pooled_thread_scheduler)** (3)

## Referenced By

**[cp_thread](https://linux.die.net/man/3/cp_thread)** (3)