---
title: sam_register(3) - Linux man page
source: "https://linux.die.net/man/3/sam_register"
---

# sam_register(3) - Linux man page

## Name

sam_rehister - Register component for health checking

## Synopsis

**#include <corosync/sam.h>**

**cs_error_t sam_register (unsigned int *** *instance_id* );

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW3yWqsVUqdW_6hs-MzaONBUlOx7somedxDtP58Mqu-eBkCNT_7F23nNEVGsm7vSYvMkHxUar-8KaioIkw-udy0fTRju0xktJBL56ryq39iVy4880uj9Wm_KOTHEQAYp44JPZXMYyRrAUGPR_SLZab-_qGhK8ljRM8hyCUEMdW3rtm6WFJsRd94IMfaCO0ci154mu6pReb00HWZKxgESTo-2X-C0uXJS4aN87d0qUm8u5nnBiD8mN2DkMjG-_u39QmvjUMDa3oqhafhDTmJKFNmWm6g8SLM0yACq_l3fFHmH7N8qiOcaXQDClFdpAMw-C7i1u5NLxXywSrN8h6yXmO0ou__VnO3DieObfr6VVMfSLIGa10_1lIAyUkllqXq-C0EedSRY8Wpjj23G6sTyV4x2ukSH-DjF7oECEqCtvBxaNlHcEu6NvFk6rZ4Pm_3MJUd9mCqF8rSe1ZgSxVhk-zex0hN2ENAoRPc72m23QTmI8XVGv1Mx8suThOBdQshDG4Q_mW0z6b_frY9UXz2_iOOtlXjvkdI319UdWhyFgniPi1RH1zlE40N2YcvMDCaZGCIX8CCBaPZ0OYC3c_2kc0ppnMRDDjSUFdU4rqGhv3DhlLANS-pIUC4K_d81baKneldUn1GpapUjgcRr4ooDgLgdmWGdFdP4BUHmQTeR_suEik2f_neD7PeJ9OkVEjaGKIG3tm8oBMTDabxSB487Pal7Q571hX-JiyAdBTymzyAEgo2yziEcYq-_8vafotJRoJri7TFIfA7FUlYPOwx-kF4tKajwPptoYcb1cCIvMcTj2A7aJQwoWvv6cGOUVs8Ng-DCXCv22nAeQIOj2If8Me7jgRWijuOliiYne5KVlfgS297s4mxqvI84kHddH5lsEKeeNQ7AamP6bYquG9G1KswvrooNm_41KLoA26EjbDk6g94NgPAjCTkOoBv8tObxVNMgZ_WECvKhLv33MzXIAlZm1YJQjcctRgCYVQyRY797-uBMPmD8qiKnDTRroICqfeDqciFMPXYvu2bnHwgcCOE6Ma-ut7-trBSqwlvtrtHlZil5FNJSi6sqmyoj5j8IDwtrpBW7h-n6uJXmYhvbQykyUXUrf43TCDkGk98egaIKprbftZGm-89fqGtoTdfo8QQ5DZCgEuYR8I7Rdfb4jPyb4ASTK8xA4wsKfntRnXbLOiZTrmGxJYFwcPV9c1hJjn5x0_eXURbOj4qjObAFrioFJdLwODECFcYyJcsY-eJy_c1Ug5NFCSt_cJdgQTnajyj7VfEXu4eT64zpK0fe9LnvHmtbICe0GHszIwTCr-phji3htwyCUfO7rSqEW6naBMY4-ZTY7y41OyoVm7i5Wo7E9vtMmzFeYTB9AD32ua9i_WgEaGmJ7VSrAyUyUDwtKACs-Kou97otEPt26Cx6_EA6yeHDD5GJxrTF21VDErSaJCqQ6s81MWB8lYVggwq3M94GthJpRqtnqmJYGMYz7htWOFVTtF0ku-JJOOK6jpYzYrJMagsS1W-g3MrIxxi3_r0S5b7pi4Qt2LNNQl72dAgJfCk8hItR_jzqy54IOBkALQbopo4mKhQ9ZeV9vyQ6MSc5MnaW4XuNVeqBBca3C1q-o8EC7gOpuMZiOcmTCFr4ehpmla9DECXGLRnTBWr5-O1v47jfoDryClkfVQubrRmbHcd3Ix53i1DyTRcro0b05ooCTass6QhvheFbDr-0xZf6sWMYJvTMX3Oqfqm0fd5xTIBuG-B4uL-kJtL0GNYtxhnR3JpRgyR2q8ySaW6J6OMLqMWQA6RkuLJY3ldKEQEM-KzLLUq0GzeRxE3vGGGUsh48ZtgY9VXsEVbcBxWR-wuRqni7Cd-MoO7Cu-q1ptGOCUwwDkkErp-uTsNCNgO_QngxYOIY6XDW7KyZJGCG164xKx7GIJzRNxCG1YOH93mg7MXvXdOc9-B_49wGbPJh1STI7rMKPJrtz58MtcOdqyOwFKuy66MCFZknUqeE-9TIK-f0Tk9HQ1qNyLGcSKz6fplSAK09owETPFC6uPrd5sJK8v7-qqmMaVJJVyXgHXHRyBfhaHqV4BQx3em0tdIRXePntq-yJ9Z8cfcaEgsHHSF3dRlSZSlOvmc68Gwgx9wzbecT4kIR_QdIKjU_Q4RHyLkYa9zDo6eH-tRLSkawNmp7J0xCH_VU03suU_8FLGoT24LsuRRIN0GhptPMqRlbgj66cOfKCrt5Phio2EPgoTkBntxFT_Et9Lm5mnAfVezYVJ4LmaTnTTMGhkPM4CuLcz5-x1zk60v1ensGz0FIeQ_sffPwu43bUyqBx0Xl_l50ammD1wipbl1BKFlgMc_CGnZ9PjcLdqFUhW8CYxed35GSouHhbvG7DooHWGUnKxqtx1c86_BOZhRKRho6kZ3nWNEGWLg67PFFgjp9ri2lPol0YyEo64_cXVh5TmuI-eOLQWb5vq6iEa1_LJZDRt-oGJZIjK_gs6kfUVMJsn41gV1FScBnFeS-pnqaVUjygTA7JbFqOtoFttZOs8dOZDLWyXA18Jj4kjDL6zPhOkkkNOqlnRnQwNeXYTbWcgEMmPXk0eKuQ&opi=122715837)Learn moreReplayLearn more

The **sam_register** function is used to register a process for healthchecking. If recovery policy is set to *SAM_RECOVERY_POLICY_RESTART* and recovery action will be taken, the new process instance will begin execution at the next code line after this function is called.

This function can be called only once and SAM must be initialized by ****[sam_initialize](https://linux.die.net/man/3/sam_initialize)** (3)** function.

The *instance_id* argument is a pointer to a value storing the current iteration instance. If this parameter is NULL, no *instance_id* is returned. and then, no *instance_id* will be returned. This value starts at 0 for the first iteration instance, and increases by 1 each time a recovery restart is executed. After reaching MAX_INT, the instance_id will reset to 0.

The placement of this function is important because after it is called, the process id will change.

After registration, event driven health checking is not running.

## Return Value

This call return CS_OK value if successful, otherwise and error is returned.

## Errors

CS_ERR_BAD_HANDLE

: health checking was not started by calling ****[sam_start](https://linux.die.net/man/3/sam_start)** (3)** function.

CS_ERR_LIBRARY
: internal library call failed. This can be one of pipe creation or fork. It's possible to get more information from errno.

## See Also

**[sam_start](https://linux.die.net/man/3/sam_start)** (3), **[sam_initialize](https://linux.die.net/man/3/sam_initialize)** (3), **[sam_hc_callback_register](https://linux.die.net/man/3/sam_hc_callback_register)** (3)

## Referenced By

**[sam_overview](https://linux.die.net/man/8/sam_overview)** (8)