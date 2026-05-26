---
title: commandline(1) - Linux man page
source: "https://linux.die.net/man/1/commandline"
---

# commandline(1) - Linux man page

## Name

commandline - set or get the current commandline buffer

**Synopsis**

commandline [OPTIONS] [CMD]

**Description**

• CMD is the new value of the commandline. If unspecified, the current value of the commandline is written to standard output. All output from the commandline builtin is escaped, i.e. quotes are removed, backslash escapes are expanded, etc..
The following switches change what the commandline builtin does
• -C or --cursor set or get the current cursor position, not the contents of the buffer. If no argument is given, the current cursor position is printed, otherwise the argument is interpreted as the new cursor position.

• -f or --function inject readline functions into the reader. This option can not be combined with any other option. It will cause any additional arguments to be interpreted as readline functions, and these functions will be injected into the reader, so that they will be returned to the reader before any additional actual key presses are read.
The following switches change the way commandline updates the commandline buffer
• -a or --append do not remove the current commandline, append the specified string at the end of it

• -i or --insert do not remove the current commandline, insert the specified string at the current cursor position

• -r or --replace remove the current commandline and replace it with the specified string (default)
The following switches change what part of the commandline is printed or updated
• -b or --current-buffer select the entire buffer (default)

• -j or --current-job select the current job

• -p or --current-process select the current process

• -t or --current-token select the current token.
The following switch changes the way commandline prints the current commandline buffer
• -c or --cut-at-cursor only print selection up until the current cursor position

• -o or --tokenize tokenize the selection and print one string-type token per line
If commandline is called during a call to complete a given string using complete -C STRING, commandline will consider the specified string to be the current contents of the commandline.

**Example**

commandline -j $history[3]

replaces the job under the cursor with the third item from the commandline history.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXIA1DPP8No5yAfglmcjpVtyw2f8hbTgmJnUQr73yX4g_qdOqFHwzq7mpi1aS67IYEBYKUYIPUqgiOL_iBYd5Zt48tD8SxfimqbHVXLbzyNMBhLJWf1ypajBHe4cxMQbFXCPLA4DEEu4Oaeky5_CXM8zYuv-9B66tKb2qDYK4JgQf5zHKXrmMhL7-HuHWXkoCg-RgphtAbhCQ_3XJqms4fV9pn6MA1LNfG-8exFLkOyqGPaSFghhgcRnwnOt9mbWWqfpMlnuroxOXKYobdHWLtKhzKePrWCVsRpoTxZT17uI-UJVUoEQxXABWbO_XKutdV4S6_pPwnz3OGjvnZ28q9WNzM7WMaeNNg93GUdbWKN70LeMR3sx8HQ12gHst4mfUGLrm7UjVceChuw_Dor3LqaQzGJpPKfNuc0AIh7ZHUnm6AJXI66KIwdowxwCtNSnrj3Tbj2f3MXktfN1kwH8iNy2N4oqAw-JneRqVJ7Y4VgX_t8ZoBrAaBnCMxa_Bn7rk0mjUgZadMaT9o0Hh4_ObayGTzf8HZ2rs_A5D6imrNy71tNNx4Irr9xYDWll2ZeL6FgTm-L4BIQf_zV69ePPOFsSlmYlZAYnXHV27Wn0k4Ex044-NPhXtVoHNbFyBlar0bKGSgfmgW2-0V4o7f2LOVrLd-trzYOOsYusKKrCh2kUP9zh2D0CCmfOUP-hX4Sui5_LJVFQPeNsFls0HiA5RhqB7EOKTVzlCUmkzQEcsKQeRzX_TVBZVAqYfhqgDWS1yYcPy84tYIzOfFCPbYjrHH2BNnihLyAVt9O8ltjOFE2Rmbbc32AmR5-1lN7rYsDaN5HROqNljgNiJOsGlzOexZ6sDRYI5K9CCdZ58rUwCsLUzue5t92v2c9oDfnTSy-Wxjm38oWAIKFYTz33ijxJ988IYyRCGu3OX9nFWm4NRZvmIzcsmXoaiFIr0YajFRQS6tkQEnfxdWBWGsvj1n31LUQ1RU27MZzF9BBmOySGINT8G9pvbMlhJ3nhfStzv73U9r8RpKN9TU9zNdutDib3scJO5z-WllCaacw4gcBKbBE-3IThNzHA5PbG9ZjUDqK-j6maDjXqm79CE8WYvcxiO6nQCJbZWQQDmHL4IhpXaFoIojWgOkhlyUke5UUyFC7QImSHbRPbkg67JpEaIsOJVncyuSF2oD2omo_MSxJtcxp1tcAF2oa8gBF_ApkAz1KRu6rXd1QaeN5soutOA6Bd9LtXvj3Y7Jx6suS5xvyb42zNPcTW-b3OhKyxFhnwsGGprBdU4exandD38NUvBn1BLsgn2aMCqmje0FI-ZU6BaEAcZaOewyrwvTRlM6efPq_PU3kWK6Zl3FtwVxUqoSsw1UMqVrrkdZULO1Qcd3lulhEcvXgkyFKCJGzNReJRNby9oxqmhv9ACfpxHR0PH1MQlaz5753iFMQtSB46bMUSDPrGW7QgYwMTYKbcBIKJOIx_jtfYEqdGhvNsUFyRSc-wIGJZM4dMNbb6Fh30H-ns_gmWIgn2kPQrA25PC7Ksvz9zbRvIdMxX8ap8i85xLhPpuI01r4IMHvwNmFTYkGgap1IV8dUA9gk1Z5vBwvoEfDXVnrq35SJxIw6Og17xTnbWLaUHeZI-3W03O20ptM_G3XJPU6ZT51h7ERjls3_9nWjTq-fxXv2AUOXOe-QW9LkMGq8-Mx30IoNvesH5QullB9pgTTH-io4KdUI2-gVWrz3Ald1d3BHOsVe-Jf4uWTD3pDMBexTrWML93iBt4MEkk2yHQl8Yox_nE9hClpLQ8C2Xxd91NhKmhQjKhD4zOUVQyGoFhYeJEjWIjVWb0fCvKbZwE0cBTg3HRAh2H24LoByvaG-45An9LKXu4yoxV9V7PqLTplhzr22arqWmlEM_TcQWBO4Zpc0fEusPxe26ynK_hPqOGCcij1BGvoPVA82QUO7Isyy4HW7-KkfhVSTl2nlCGAfWLsHvNPM4jsgWPVBCGuD3sLxBbmAgkEf9LEo0DFMfrNYZtVBmkLiCCi6y9n-wFPVpAPUeqYmo5YCkZTEN8f8NaPrpzauqpbf1GqI9rnvPntV2HZnhsnxt4AHpPIV5x9PsVMDV_g5zJwMnTNJvmC_2JBwLFmf9mUXcMjz_UCcnbRpgFTWYTiqSLgiWIIEBS_djuguC_dzeU9mu7lKyxLQ9sVkIriUY_Vy2Rinq49Y1LMRSUn9MlARL3TjrbbavQ4zB_ITk6GgkCs0daqiSIdQsl1PELH0Kw4pdPMKVvkMsDcPF89ZCtZP4MIg-OpxUbcAVRfH5Gquk9Sl2zgv6gwITPmhgn3rsKXJ1_STDd1z1JH_E2y4rrutiTltZnxUys_mrIA0ogN6rSIkcJQ9SejNjACMc6AtgfvriFQtbR2Wp84s8Z7JD3xlYNlkR3lkCsqhWIuOV7mOdnvZsEFtDxKiPw4VeBc_kMRKafD6HfxZ4Z4ngAai7EsPVBn2uQYh7AZzIf13K9fAmLqN0OY9sM8KghVlaeqFAT22FTI9C1CmGL_k5uQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTzajYAlF7Fk2soQ43bZwiLnMlX6uhlttOPxAQebbCDbcXkDBg3Dlzkh-3-G6cODGhxKjMRNFsYMEBbqnWIEBowg3ABkg)