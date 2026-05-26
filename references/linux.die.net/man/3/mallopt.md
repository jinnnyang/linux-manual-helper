---
title: "mallopt(3): set memory allocation parameters - Linux man page"
source: "https://linux.die.net/man/3/mallopt"
---

# mallopt(3) - Linux man page

## Name

mallopt - set memory allocation parameters

## Synopsis

**#include <[malloc.h](https://linux.die.net/include/malloc.h)>**

**int mallopt(int** *param* **, int** *value* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNPMy1rdU93dFpRREZmbThmd1FkU0pRREZnGAEiKgjYEhCcoQEYnM09IJzNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSjTh-rV-v____8BMNOH6tUCOAFAAUgAUAESwREKshFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzcUx5QjJDWmxTTWFXWVpidF9aZElWaDgxanRPdmhlTUl4andRMEJ4RDVVeWkwQ3VybEZkbXFaN2M5SkdIOFU1RmQyeENDQ1NwdXV1cWZ2ZUtGRDNJV2p2VHpKSzdQRGFscXNaMVBESUNzOVdGU0JjV0VUMjRoM0FldGtISVVrVHZiYkNIYUpLaE9MWmZCZzRjSUJrcHlxSFNvVmd4Sm11aEcxNGlmbURqblJCSDB3ajNYRjlIS19nSXZWZEV1QU9uWTZjeThQTlFsVlY0c3RZNC1kdkpiMHRMcU9OVzlWSDBGcHBSNURjZ0N0Z2RuNGUwd0dkajVKZGozdlRWc2lMLVUyTWt6NUw3aXo5RC0xalBsc3h0TWQ4eFZ4OW9PdmNKNDBISnhlWnpmUDg1WS1uYjZXT1RoMkJna3diS1pmaVlUdUdmdUsxMXdDVmRqVDdjZWs2UU1NSThKZGFmRmpvYVFHZmUzSzJCR3Zfa2MxSlpmSnhyVHMxcTJlZlVRNFNBZ1c4dVlkLWpGeWRkZXc3clhVOFJMMjRJTklEbDJ4bmNYbDYxbV9YMWVIQjZaeUdKUlVqbzFMY1Awa2lMZE1fNHlHMk5ZZ0J4QVQ2OUl1bGVfMklnUEhjaEhDTDQxR3VNUmVTT3VVejFZbWFjTjJFcmwtRG8zN1p6TVF1VnNCMW9lUjVmRVYtU3VnVGZkY1B6MHl4QUVpTERyRWs5UlhOTFZYY2xoN0ptdm5taEg3Y09uQ2Y4VDlHMG5GWjdQNGFWamtmelFXNzNqSTZyU25WZWZ5V0tmWThfYTEtVmRaVFBxYVRLaVViV0d5WHEyT1hMcVlra012aTltTHRyMHJ2cm1hYTUtR0p0RXlPZDNZd3dzNXhlZlJ2NUUwLVRLbnhGbENTTnkwWHpwcjd3Z2ZMWXdpTlFWZ2sxNk44bFFoWFRyYTM0ci1DY1JSWUF0NXVmLXNUNjVNYXozZjliQjItMDRCcGdjOUoxUWU4UkdsbzBMM2ZDUWFyQXlrLUhaTkpBcUdkdkJFd1VubnZnQ1JDemNjekozQ3VEeFJDVGJQdWotTmJQLXdsckV5OGl2SzN4UWUtMTNrUUFfNjNmdmlYWV9FQVhyU0QyTHRoUjAzV3FQbmRmTnNNTEtkZGVfRlAzQ3BxVUpVWV9ZYnltb3dwOWItUUxxVXBxaEdrUHFwakE4Q2Y5RmVfYkdEckc2Q001MXVWdE0xQzh6dzhHRHJHWnh3d2xKNnZyN2lVdzRJa29Bc2wtT0JoUGNKQkhNREFqckh5U2Y4aF9Nb0NiRk5jSEVfeFA5Y2d5bE11VXh4bG02eE51cmF3Tk8xRGhQR0JJaDBrRDZ1MFZxUEdYcnZxR3pqOWhtckliY1ZZWHl5NzlzLTZtc2IzZ2N6TGNLY21obXVGWC1VclQ3SVVKb3Z6Q3ZLbzM3Q0VVTHlSSXo5NVlEZGhlYllQYjNWd1VTQUpFUUVhVzBMTy15RzVYMXpyS1NVcEpqSV9XMS1oTzVaSkJOOTJDNDg2a09CUmZoQU1ObjJ4TEJUWTBsVUd4LVJYaHRoc0ZiWU9TX0lPQnJBaHJnckhEM1lLTG5oU0F5Ry1LbFU2Qjk5U21IQjY0TS1RMXJLX3NxZlBUTXdpSE5VTHFBekdHWDVraHVxZGZzbmRxUmJnclpSZF94MUxETzhPV2k1WnYzOFF2TVI1TlJSZHFHTGtvcXljOUZlS0Z1a1dYNWhmTDVaZVVsei1NVmRBUm50ZW1vX1FwQk1hSmxWb2M5TmZNRlFLTkZCaVhPbjhPZWtIbVIzaFd5bXVwTTNjSk5UcnpXTUVBRm1OQms5Y3otN2YwVXZnVTU2Zm9ZYzJjdkRYeEFRbWVVcEk5YVVTeXBQMVh0QzRDLXdGYXU2NmY2JnNhaT1BTWZsLVlURXAtVE9TYks4dDFzLW44UUNzM19nZzVHazkzRVM4QXpLRFJmRFR4cDE4X1hNcXNjSWNkRGlzLVN5eXdOVno0emF4MndDZnV3TWMwUks4VDBsNVJ6MU5jbXFlOVdRWk1KamQ5dThqNEV2Znl4Q0k3QS1BU29fbk1ELUlodEluUm95OEZTbjlxSVJUQlFWX3VSdnZqVmR2NC1heW13b0I4RlM4VEZlX3BWNEFDYWpvbmxSem1wYXVsallYZHMwZnFGc2RKNkhUSnFCQ2FCZ2dtY0dlR0IydVBUUUk5RmdxcGo4ZmpZMVctZTEtZURFOUdqQlhQNUhVb2RRNThiVmJBampIY0Y3d1J0U3V5QzladWM0bW5BWjB0UHBqMkdEM0tjQXlWdGxYaldPZHBkQXp4WmRjNWV6eWpVVWh0M01tSm5jX3VPNFB1UTJuUmhtQlN0SHJfWUR0ajU1ajVMN0FfQVBUcGh3WUs3bk9HSkZWWGZQZkJXWCZzaWc9Q2cwQXJLSlN6Qm1WQ2pTN3QxUGRFQUUmY2lkPUNBUVM2QUVBQmF1Z2ZZTFRrZEFNUVZ6RUk2WDByMGY5QVhrZmtDSHpJTHBuYkJPQ1JFdy1MUVJpUmZXNko4ZXRkQWVXRWdfSEhHUVpKSEJQMXNXdG90bnEwYUc0S0J4eGw2amE0NXBoMUJsaXFIaXUzd0RyeHJncDlJSTJWS2FLbGRxVWZ2cDRSVnJibEg2cUh4c1lRN3VfMXZjV0ZPTEVFUjI4VUFiUUU1UkdFMFFIUDNpUnUzcWhiQ2dyY0gybjlzanBUdmR1b0JIV2NCNXZTbGV5djFoRmppbmdNVEF3YnlzU0FTbGRYSF80a3J2d28wZkdyMWdzQ1p6Rm5HRUVCNllxOV8wbEFlZzVCS3pMMkpfcXk2UmlmT09vNHVjWEt5RC10U19RWHF4blVIZDRDdk1kWVA4TWw3NVFHQUUSABoAIAEoADAEOAAaHgoaQ08zLWt1T3d0WlFERmZtOGZ3UWRTSlFERmcQBQ" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="hu" data-creative-load-listener="">[Seres szervíz Gödöllőn.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBvl61fcDaq3AG_n5_tMPyKiOsAHo4NyBbvGXgOqiErrxxMLBARABIIeJ9QFgievFhPQToAGA-uvdA8gBAakCybqbL8YwLD6oAwHIA8sEqgTlAU_Qs8zGuE0J_866ssA48YVXzUDkq6vnxRkSxtMyYUhQ3jSiW-DE1T4L21sJnkhLI14Vob6YEURYy27uI8as8e_5T19CQelfy91BwMhrQSs0rjvgf6C0gWmrW_yMRErg0imR08bvsJz5rHBXeUlfMAYXSS_N8XQTMXBjEPbCqSFBowoSREcsygT4oqgVr4AJM3s9-Njg3oFkIWNTV05D5NWOZqFXXHttjlpZ_hBfRmW4Lt1bZgOQGrcDNF9i56Z1hmCN7_u80NlIZOF45KCb0R3Nd8ocLCDQTBHesOg1GwkwJHY5srzABKm3tsTSBIgFnofbkk-gBi6AB-iFlCKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIL_juOwtZQDsQm7IW5oLdL98oAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCOKFk-OwtZQDFfm8fwQdSJQDFvANAogOCdgTA9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAssBAEgoxODYyNzc5NjQyGAGyGAkSArhOGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE&num=1&cid=CAQS6AEABaugfYLTkdAMQVzEI6X0r0f9AXkfkCHzILpnbBOCREw-LQRiRfW6J8etdAeWEg_HHGQZJHBP1sWtotnq0aG4KBxxl6ja45ph1BliqHiu3wDrxrgp9II2VKaKldqUfvp4RVrblH6qHxsYQ7u_1vcWFOLEER28UAbQE5RGE0QHP3iRu3qhbCgrcH2n9sjpTvduoBHWcB5vSleyv1hFjingMTAwbysSASldXH_4krvwo0fGr1gsCZzFnGEEB6Yq9_0lAeg5BKzL2J_qy6RifOOo4ucXKyD-tS_QXqxnUHd4CvMdYP8Ml75QGAE&sig=AOD64_1BPQFE-OmHX4-Lupw4w41GaHmOug&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://seres.hu/hirek/2023/07/a-seres-kft-megnyitotta-uj-szervizet-godollon/%3Fgad_source%3D5%26gad_campaignid%3D21245641630%26gclid%3DEAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE)[Seres szervíz Gödöllőn.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBvl61fcDaq3AG_n5_tMPyKiOsAHo4NyBbvGXgOqiErrxxMLBARABIIeJ9QFgievFhPQToAGA-uvdA8gBAakCybqbL8YwLD6oAwHIA8sEqgTlAU_Qs8zGuE0J_866ssA48YVXzUDkq6vnxRkSxtMyYUhQ3jSiW-DE1T4L21sJnkhLI14Vob6YEURYy27uI8as8e_5T19CQelfy91BwMhrQSs0rjvgf6C0gWmrW_yMRErg0imR08bvsJz5rHBXeUlfMAYXSS_N8XQTMXBjEPbCqSFBowoSREcsygT4oqgVr4AJM3s9-Njg3oFkIWNTV05D5NWOZqFXXHttjlpZ_hBfRmW4Lt1bZgOQGrcDNF9i56Z1hmCN7_u80NlIZOF45KCb0R3Nd8ocLCDQTBHesOg1GwkwJHY5srzABKm3tsTSBIgFnofbkk-gBi6AB-iFlCKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIL_juOwtZQDsQm7IW5oLdL98oAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCOKFk-OwtZQDFfm8fwQdSJQDFvANAogOCdgTA9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAssBAEgoxODYyNzc5NjQyGAGyGAkSArhOGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE&num=1&cid=CAQS6AEABaugfYLTkdAMQVzEI6X0r0f9AXkfkCHzILpnbBOCREw-LQRiRfW6J8etdAeWEg_HHGQZJHBP1sWtotnq0aG4KBxxl6ja45ph1BliqHiu3wDrxrgp9II2VKaKldqUfvp4RVrblH6qHxsYQ7u_1vcWFOLEER28UAbQE5RGE0QHP3iRu3qhbCgrcH2n9sjpTvduoBHWcB5vSleyv1hFjingMTAwbysSASldXH_4krvwo0fGr1gsCZzFnGEEB6Yq9_0lAeg5BKzL2J_qy6RifOOo4ucXKyD-tS_QXqxnUHd4CvMdYP8Ml75QGAE&sig=AOD64_1BPQFE-OmHX4-Lupw4w41GaHmOug&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://seres.hu/hirek/2023/07/a-seres-kft-megnyitotta-uj-szervizet-godollon/%3Fgad_source%3D5%26gad_campaignid%3D21245641630%26gclid%3DEAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBvl61fcDaq3AG_n5_tMPyKiOsAHo4NyBbvGXgOqiErrxxMLBARABIIeJ9QFgievFhPQToAGA-uvdA8gBAakCybqbL8YwLD6oAwHIA8sEqgTlAU_Qs8zGuE0J_866ssA48YVXzUDkq6vnxRkSxtMyYUhQ3jSiW-DE1T4L21sJnkhLI14Vob6YEURYy27uI8as8e_5T19CQelfy91BwMhrQSs0rjvgf6C0gWmrW_yMRErg0imR08bvsJz5rHBXeUlfMAYXSS_N8XQTMXBjEPbCqSFBowoSREcsygT4oqgVr4AJM3s9-Njg3oFkIWNTV05D5NWOZqFXXHttjlpZ_hBfRmW4Lt1bZgOQGrcDNF9i56Z1hmCN7_u80NlIZOF45KCb0R3Nd8ocLCDQTBHesOg1GwkwJHY5srzABKm3tsTSBIgFnofbkk-gBi6AB-iFlCKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIL_juOwtZQDsQm7IW5oLdL98oAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCOKFk-OwtZQDFfm8fwQdSJQDFvANAogOCdgTA9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAssBAEgoxODYyNzc5NjQyGAGyGAkSArhOGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE&num=1&cid=CAQS6AEABaugfYLTkdAMQVzEI6X0r0f9AXkfkCHzILpnbBOCREw-LQRiRfW6J8etdAeWEg_HHGQZJHBP1sWtotnq0aG4KBxxl6ja45ph1BliqHiu3wDrxrgp9II2VKaKldqUfvp4RVrblH6qHxsYQ7u_1vcWFOLEER28UAbQE5RGE0QHP3iRu3qhbCgrcH2n9sjpTvduoBHWcB5vSleyv1hFjingMTAwbysSASldXH_4krvwo0fGr1gsCZzFnGEEB6Yq9_0lAeg5BKzL2J_qy6RifOOo4ucXKyD-tS_QXqxnUHd4CvMdYP8Ml75QGAE&sig=AOD64_1BPQFE-OmHX4-Lupw4w41GaHmOug&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://seres.hu/hirek/2023/07/a-seres-kft-megnyitotta-uj-szervizet-godollon/%3Fgad_source%3D5%26gad_campaignid%3D21245641630%26gclid%3DEAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBvl61fcDaq3AG_n5_tMPyKiOsAHo4NyBbvGXgOqiErrxxMLBARABIIeJ9QFgievFhPQToAGA-uvdA8gBAakCybqbL8YwLD6oAwHIA8sEqgTlAU_Qs8zGuE0J_866ssA48YVXzUDkq6vnxRkSxtMyYUhQ3jSiW-DE1T4L21sJnkhLI14Vob6YEURYy27uI8as8e_5T19CQelfy91BwMhrQSs0rjvgf6C0gWmrW_yMRErg0imR08bvsJz5rHBXeUlfMAYXSS_N8XQTMXBjEPbCqSFBowoSREcsygT4oqgVr4AJM3s9-Njg3oFkIWNTV05D5NWOZqFXXHttjlpZ_hBfRmW4Lt1bZgOQGrcDNF9i56Z1hmCN7_u80NlIZOF45KCb0R3Nd8ocLCDQTBHesOg1GwkwJHY5srzABKm3tsTSBIgFnofbkk-gBi6AB-iFlCKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIL_juOwtZQDsQm7IW5oLdL98oAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCOKFk-OwtZQDFfm8fwQdSJQDFvANAogOCdgTA9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAssBAEgoxODYyNzc5NjQyGAGyGAkSArhOGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE&num=1&cid=CAQS6AEABaugfYLTkdAMQVzEI6X0r0f9AXkfkCHzILpnbBOCREw-LQRiRfW6J8etdAeWEg_HHGQZJHBP1sWtotnq0aG4KBxxl6ja45ph1BliqHiu3wDrxrgp9II2VKaKldqUfvp4RVrblH6qHxsYQ7u_1vcWFOLEER28UAbQE5RGE0QHP3iRu3qhbCgrcH2n9sjpTvduoBHWcB5vSleyv1hFjingMTAwbysSASldXH_4krvwo0fGr1gsCZzFnGEEB6Yq9_0lAeg5BKzL2J_qy6RifOOo4ucXKyD-tS_QXqxnUHd4CvMdYP8Ml75QGAE&sig=AOD64_1BPQFE-OmHX4-Lupw4w41GaHmOug&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://seres.hu/hirek/2023/07/a-seres-kft-megnyitotta-uj-szervizet-godollon/%3Fgad_source%3D5%26gad_campaignid%3D21245641630%26gclid%3DEAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE)[Megnyitás](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBvl61fcDaq3AG_n5_tMPyKiOsAHo4NyBbvGXgOqiErrxxMLBARABIIeJ9QFgievFhPQToAGA-uvdA8gBAakCybqbL8YwLD6oAwHIA8sEqgTlAU_Qs8zGuE0J_866ssA48YVXzUDkq6vnxRkSxtMyYUhQ3jSiW-DE1T4L21sJnkhLI14Vob6YEURYy27uI8as8e_5T19CQelfy91BwMhrQSs0rjvgf6C0gWmrW_yMRErg0imR08bvsJz5rHBXeUlfMAYXSS_N8XQTMXBjEPbCqSFBowoSREcsygT4oqgVr4AJM3s9-Njg3oFkIWNTV05D5NWOZqFXXHttjlpZ_hBfRmW4Lt1bZgOQGrcDNF9i56Z1hmCN7_u80NlIZOF45KCb0R3Nd8ocLCDQTBHesOg1GwkwJHY5srzABKm3tsTSBIgFnofbkk-gBi6AB-iFlCKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIL_juOwtZQDsQm7IW5oLdL98oAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCOKFk-OwtZQDFfm8fwQdSJQDFvANAogOCdgTA9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAssBAEgoxODYyNzc5NjQyGAGyGAkSArhOGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE&num=1&cid=CAQS6AEABaugfYLTkdAMQVzEI6X0r0f9AXkfkCHzILpnbBOCREw-LQRiRfW6J8etdAeWEg_HHGQZJHBP1sWtotnq0aG4KBxxl6ja45ph1BliqHiu3wDrxrgp9II2VKaKldqUfvp4RVrblH6qHxsYQ7u_1vcWFOLEER28UAbQE5RGE0QHP3iRu3qhbCgrcH2n9sjpTvduoBHWcB5vSleyv1hFjingMTAwbysSASldXH_4krvwo0fGr1gsCZzFnGEEB6Yq9_0lAeg5BKzL2J_qy6RifOOo4ucXKyD-tS_QXqxnUHd4CvMdYP8Ml75QGAE&sig=AOD64_1BPQFE-OmHX4-Lupw4w41GaHmOug&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://seres.hu/hirek/2023/07/a-seres-kft-megnyitotta-uj-szervizet-godollon/%3Fgad_source%3D5%26gad_campaignid%3D21245641630%26gclid%3DEAIaIQobChMI7f6S47C1lAMV-bx_BB1IlAMWEAEYASAAEgJX_PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUgHqR9B0EhWSkdYuVl-y_H85tgLVSE_0WTgGJD0W1vW6QBzp0U4vmGZ9lDNjWWQSV_RSDN5OhcaM7aMtE5h2l7mabrEsL3nUE8-m8xb2lXq-xrxRHoyFn_H67Tvkf_zg7teLCV-6I4eb0YzGHFyPfWJ3yJTtF4_Xozhxa6h81QoWxuqj21APQVVQydoPY5s_WgtkNbzk4Y_27KTNRK6lP7f-oKeDDg36ESteV1-2dXKmLku9H_l5wyOwxQFqQeslhkcgCW3WnHsPh0Op5hBDO797tzhabOXf7iiDJ3fSbG0SXbMOURHFZISL9OsiPPcTEK0nySqv-sPjfGVAgDCZNW-LNthHtCeOsc9q5-2Cl0MA1ftoKBbGazJt_xjXbLwkgIZ1mtEqf4vrXnPCIRhDWPvnX_fSZ-62iB7TBax19q7vDoh25nyCWFn2WR37nlUkSLNFbaLtpiFFD-aKT5SjFPlljnuK5pgBBfnWKU0YHlUtkT-QjUAxIB1nQ-zBTDVotvQEp_lDk-K8h1JurI9CgdCwaL0sfQDEv9XuQYXrMj_j2-I7ck0kvqnBTUug7YpUq2FaoMypMp-Y5OMuURrQWWmr48BG2863DLOa4rH9L25eReZCWSaym8dxG5UNiaz-fIpSATvC0-GVaNHrvgH-2d3cvuwdHevN6LrN-Hd_WW9DVMKgtZhyqkSbjv41BbKHaig3Hfw9Z5wf4nftgunUAFYi_-Ho5yYXBdHfEmQtj-pb-RwHayl8HZL52oV39tXLvbk4fBaO0AaLB8-L64deABEutx9Mvh2-QEwxudAkMK-U31Bx005NgYC4HQhH5ASp1uClsSy9VJLOpfaVSU6xUjyDewKPppfKM6PHZ5-Y0Pw_ql_6ZnUE3LU4s_2QgSTWVc0XYTYuz1aos8YXff0xFdleiIsZoWHXOh6m9uxzRPysr2lGVazReYKwR_1rpXsDkb1bXzvnfmsPwZdoaAJ61vs7avYumwTLym3xV7HfxdEEM4aHNxpTksenA8dTUOxAInnmG0uD3XxF-6D4QVr4t904DH0r_ysuwLNjrZLRTYsiDDJ9O6GUib3jNmljLOzjJTkCf48JLdA5_7rFkeuaz2afYHSTfifg_QKaf1Dn7WPxUkWofsZ0td2Er_hOek1Yatcyvl6R8GVM1HHDat8H-BSEalHkWVbAKtNm0AjiOYrks5uZ2e5iuM2XZeMd3x9uFWReFB1oEibPWJTmPgsAn7MbEddP3anvV4y9a2J9-nR3A90mCIRoP8FUKC5B91uqcTCehdefjhw0FixYT_0Tt2i9zwDMRXB9xdsWSu9MBbRTQIKE5qPnbwTwGWgGv9Fb729ROWNGLZtFXecJw9uJuqIsbU-DSbiQPFqwtdxh-NIil3apmUSUpFDgi-hZnvJFO3JJPALXn23_Ce8N-f81gG8-WI6o5lmRWeMll4xS10jIJWwrM8giZwJrXXaxMYjl4WqIuLA8VedPckZuNHRN7I1HxOk0LvQRx9mB2SPloYdqb6IvdTV3GaoZHL0p9N7dhs2G9MgCCtVTMRd9c8Q_NW0o5AfMKBmn6X_VAsgyQ3XDzSx5K1ZHS8KqdPyPWMOo1Uzw6yijOq9d8-v5zk6NVChxfzq_2kP5jds00Xz-yp-nrDLiO1Ec_srhA9JY4q8JoOr5ZMMfy05DBqkE0ZvkH4Vj90aQkIFNAxxJtB7RFWXEtDfM9Puu7xVVvP2LVbC5wGr5O23jgHv23CzCrofia6cxnJiKiu2HeqfL3y0oul2rFQ7ABjE6pcvaXGQcOlPla6t2ie_QuKpkRhfDUzdKEu5n36uSsBaARFpt71zjvRHk9u8kCatlO9a7HCkXJosxRMDieqGO9aaHwG96Poj8uB2A79ZlrMcXynW_vKiQ9IF3uErPyqq9chHqAP4zHGJ-dk4YAXPm3dwDOb111wyNdcCh1Xztih6P8n7Om95ExiB3l-62r-hOjU-SG--p2TPlk1CtjbuCT9crXZ8_mvkN0fhgyp0mJTlh68hB6zP3Qs0MwLU-5KHQqNwmr7Dff9DtHDMaNkipSNWxMVtq__FJ7QizG_5yndg2ARIigZJIR5vK9QI9NRdlYARe1FM32iaM-Nm8fRtY-ZNR-s2W3kjx9Ddib1ReF_-fxs5QPZO2ArzPEZyrAvFOYUZiI9Q7rgVmD1QYo65WUyqGnL0le-Pj5oGRhnaKzdzXqwky_CdLeCAFCuFVYHWqDVQht7dmvMheHZ713etrExrH0oE_3CGlyQ-p5PF0Fc63Zqy2xH3Hf0H-pd8TpfeyUil7Mn4FTRRIljdUwHQYgBxsc9ufRPfQqwcMMAhWOrxvEzZsn4REQivMvTtc2kcevdv8QhP0NWhGY8fY85Un6WffkSApwTVBP33wzkmBsxsgAqw1GKlNzBVkDe_B6LgQvRLqRU3TpkdqSkrRmvQxM73RbhD4qGVZds3LrSDWY-HfQZjT3N_fwDnQcFmFO6bTOFx1_Xgw&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSsn0tAc0Iywh4Ul7gkDXRblhQulhMNXlHKfkKIOtOgeVqg_mFdjKH_TyFikEnBx_BZAsarE9PFgY37Grc-Xl9zgm_d6A)

The **mallopt** () function adjusts parameters that control the behavior of the memory-allocation functions (see **[malloc](https://linux.die.net/man/3/malloc)** (3)). The *param* argument specifies the parameter to be modified, and *value* specifies the new value for that parameter.

The following values can be specified for *param* :

**M_CHECK_ACTION**
: Setting this parameter controls how glibc responds when various kinds of programming errors are detected (e.g., freeing the same pointer twice). The 3 least significant bits (2, 1, and 0) of the value assigned to this parameter determine the glibc behavior, as follows:
: 
  Bit 0
  
  If this bit is set, then print a one-line message on *stderr* that provides details about the error. The message starts with the string "*** glibc detected ***", followed by the program name, the name of the memory-allocation function in which the error was detected, a brief description of the error, and the memory address where the error was detected.
  
  Bit 1
  
  If this bit is set, then, after printing any error message specified by bit 0, the program is terminated by calling **[abort](https://linux.die.net/man/3/abort)** (3). In glibc versions since 2.4, if bit 0 is also set, then, between printing the error message and aborting, the program also prints a stack trace in the manner of **[backtrace](https://linux.die.net/man/3/backtrace)** (3), and prints the process's memory mapping in the style of */proc/[pid]/maps* (see **[proc](https://linux.die.net/man/5/proc)** (5)).
: Bit 2 (since glibc 2.4)

This bit has an effect only if bit 0 is also set. If this bit is set, then the one-line message describing the error is simplified to contain just the name of the function where the error was detected and the brief description of the error.

: 
  The remaining bits in *value* are ignored.
  
  Combining the above details, the following numeric values are meaningful for **M_CHECK_ACTION** :
: 
  0
  
  Ignore error conditions; continue execution (with undefined results).
  
  1
  
  Print a detailed error message and continue execution.
  
  2
  
  Abort the program.
  
  3
  
  Print detailed error message, stack trace, and memory mappings, and abort the program.
  
  5
  
  Print a simple error message and continue execution.
  
  7
  
  Print simple error message, stack trace, and memory mappings, and abort the program.
: 
  Since glibc 2.3.4, the default value for the **M_CHECK_ACTION** parameter is 3. In glibc version 2.3.3 and earlier, the default value is 1.
  
  Using a nonzero **M_CHECK_ACTION** value can be useful because otherwise a crash may happen much later, and the true cause of the problem is then very hard to track down.

**M_MMAP_MAX**
: This parameter specifies the maximum number of allocation requests that may be simultaneously serviced using **[mmap](https://linux.die.net/man/2/mmap)** (2). This parameter exists because some systems have a limited number of internal tables for use by **[mmap](https://linux.die.net/man/2/mmap)** (2), and using more than a few of them may degrade performance.
: The default value is 65,536, a value which has no special significance and which servers only as a safeguard. Setting this parameter to 0 disables the use of **[mmap](https://linux.die.net/man/2/mmap)** (2) for servicing large allocation requests.

**M_MMAP_THRESHOLD**
: For allocations greater than or equal to the limit specified (in bytes) by **M_MMAP_THRESHOLD** that can't be satisfied from the free list, the memory-allocation functions employ **[mmap](https://linux.die.net/man/2/mmap)** (2) instead of increasing the program break using **[sbrk](https://linux.die.net/man/2/sbrk)** (2).
: 
  Allocating memory using **[mmap](https://linux.die.net/man/2/mmap)** (2) has the significant advantage that the allocated memory blocks can always be independently released back to the system. (By contrast, the heap can be trimmed only if memory is freed at the top end.) On the other hand, there are some disadvantages to the use of **[mmap](https://linux.die.net/man/2/mmap)** (2): deallocated space is not placed on the free list for reuse by later allocations; memory may be wasted because **[mmap](https://linux.die.net/man/2/mmap)** (2) allocations must be page-aligned; and the kernel must perform the expensive task of zeroing out memory allocated via **[mmap](https://linux.die.net/man/2/mmap)** (2). Balancing these factors leads to a default setting of 128*1024 for the **M_MMAP_THRESHOLD** parameter.
  
  The lower limit for this parameter is 0. The upper limit is **DEFAULT_MMAP_THRESHOLD_MAX** : 512*1024 on 32-bit systems or *4*1024*1024*sizeof(long)* on 64-bit systems.
  
  *Note:* Nowadays, glibc uses a dynamic mmap threshold by default. The initial value of the threshold is 128*1024, but when blocks larger than the current threshold and less than or equal to **DEFAULT_MMAP_THRESHOLD_MAX** are freed, the threshold is adjusted upwards to the size of the freed block. When dynamic mmap thresholding is in effect, the threshold for trimming the heap is also dynamically adjusted to be twice the dynamic mmap threshold. Dynamic adjustment of the mmap threshold is disabled if any of the **M_TRIM_THRESHOLD** , **M_TOP_PAD** , **M_MMAP_THRESHOLD** , or **M_MMAP_MAX** parameters is set.

**M_MXFAST** (since glibc 2.3)
: Set the upper limit for memory allocation requests that are satisfied using "fastbins". (The measurement unit for this parameter is bytes.) Fastbins are storage areas that hold deallocated blocks of memory of the same size without merging adjacent free blocks. Subsequent reallocation of blocks of the same size can be handled very quickly by allocating from the fastbin, although memory fragmentation and the overall memory footprint of the program can increase. The default value for this parameter is *64*sizeof(size_t)/4* (i.e., 64 on 32-bit architectures). The range for this parameter is 0 to *80*sizeof(size_t)/4* . Setting **M_MXFAST** to 0 disables the use of fastbins.

**M_PERTURB** (since glibc 2.4)
: If this parameter is set to a nonzero value, then bytes of allocated memory (other than allocations via **[calloc](https://linux.die.net/man/3/calloc)** (3)) are initialized to the complement of the value in the least significant byte of *value* , and when allocated memory is released using **[free](https://linux.die.net/man/3/free)** (3), the freed bytes are set to the least significant byte of *value* . This can be useful for detecting errors where programs incorrectly rely on allocated memory being initialized to zero, or reuse values in memory that has already been freed.

**M_TOP_PAD**
: This parameter defines the amount of padding to employ when calling **[sbrk](https://linux.die.net/man/2/sbrk)** (2) to modify the program break. (The measurement unit for this parameter is bytes.) This parameter has an effect in the following circumstances:
: 
  *
  
  When the program break is increased, then **M_TOP_PAD** bytes are added to the **[sbrk](https://linux.die.net/man/2/sbrk)** (2) request.
  
  *
  
  When the heap is trimmed as a consequence of calling **[free](https://linux.die.net/man/3/free)** (3) (see the discussion of **M_TRIM_THRESHOLD** ) this much free space is preserved at the top of the heap.
: 
  In either case, the amount of padding is always rounded to a system page boundary.
  
  Modifying **M_TOP_PAD** is a trade-off between increasing the number of system calls (when the parameter is set low) and wasting unused memory at the top of the heap (when the parameter is set high).
  
  The default value for this parameter is 128*1024.

**M_TRIM_THRESHOLD**
: When the amount of contiguous free memory at the top of the heap grows sufficiently large, **[free](https://linux.die.net/man/3/free)** (3) employs **[sbrk](https://linux.die.net/man/2/sbrk)** (2) to release this memory back to the system. (This can be useful in programs that continue to execute for a long period after freeing a significant amount of memory.) The **M_TRIM_THRESHOLD** parameter specifies the minimum size (in bytes) that this block of memory must reach before **[sbrk](https://linux.die.net/man/2/sbrk)** (2) is used to trim the heap.
: 
  The default value for this parameter is 128*1024. Setting **M_TRIM_THRESHOLD** to -1 disables trimming completely.
  
  Modifying **M_TRIM_THRESHOLD** is a trade-off between increasing the number of system calls (when the parameter is set low) and wasting unused memory at the top of the heap (when the parameter is set high).

**Environment variables**

A number of environment variables can be defined to modify some of the same parameters as are controlled by **mallopt** (). Using these variables has the advantage that the source code of the program need not be changed. To be effective, these variables must be defined before the first call to a memory-allocation function. (If the same parameters are adjusted via **mallopt** () then the **mallopt** () settings take precedence.) For security reasons, these variables are ignored in set-user-ID and set-group-ID programs.

The environment variables are as follows (note the trailing underscore at the end of the name of each variable):
**MALLOC_CHECK_**
: This environment variable controls the same parameter as **mallopt** () **M_CHECK_ACTION** . If this variable is set to a nonzero value, then a special implementation of the memory-allocation functions is used. (This is accomplished using the **[malloc_hook](https://linux.die.net/man/3/malloc_hook)** (3) feature.) This implementation performs additional error checking, but is slower than the standard set of memory-allocation functions. (This implementation does not detect all possible errors; memory leaks can still occur.)
: 
  The value assigned to this environment variable should be a single digit, whose meaning is as described for **M_CHECK_ACTION** . Any characters beyond the initial digit are ignored.
  
  For security reasons, the effect of **MALLOC_CHECK_** is disabled by default for set-user-ID and set-group-ID programs. However, if the file */etc/suid-debug* exists (the content of the file is irrelevant), then **MALLOC_CHECK_** also has an effect for set-user-ID and set-group-ID programs.

**MALLOC_MMAP_MAX_**
: Controls the same parameter as **mallopt** () **M_MMAP_MAX** .

**MALLOC_MMAP_THRESHOLD_**
: Controls the same parameter as **mallopt** () **M_MMAP_THRESHOLD** .

**MALLOC_PERTURB_**
: Controls the same parameter as **mallopt** () **M_PERTURB** .

**MALLOC_TRIM_THRESHOLD_**
: Controls the same parameter as **mallopt** () **M_TRIM_THRESHOLD** .

**MALLOC_TOP_PAD_**
: Controls the same parameter as **mallopt** () **M_TOP_PAD** .

## Return Value

On success, **mallopt** () returns 1. On error, it returns 0.

## Errors

On error, *errno* is *not* set.

## Conforming To

This function is not specified by POSIX or the C standards. A similar function exists on many System V derivatives, but the range of values for *param* varies across systems. The SVID defined options **M_MXFAST** , **M_NLBLKS** , **M_GRAIN** , and **M_KEEP** , but only the first of these is implemented in glibc.

## Bugs

Specifying an invalid value for *param* does not generate an error.

A calculation error within the glibc implementation means that a call of the form:

```
mallopt(M_MXFAST, n)
```

does not result in fastbins being employed for all allocations of size up to *n* . To ensure desired results, *n* should be rounded up to the next multiple greater than or equal to *(2k+1)*sizeof(size_t)* , where *k* is an integer.

The **MALLOC_MMAP_THRESHOLD_** and **MALLOC_MMAP_MAX_** variables are *not* ignored in set-group-ID programs.

If **mallopt** () is used to set **M_PERTURB** , then, as expected, the bytes of allocated memory are initialized to the complement of the byte in *value* , and when that memory is freed, the bytes of the region are initialized to the byte specified in *value* . However, there is an off-by- *sizeof(size_t)* error in the implementation: instead of initializing precisely the block of memory being freed by the call ***free** (p)* , the block starting at *p+sizeof(size_t)* is initialized.

## Example

The program below demonstrates the use of **M_CHECK_ACTION** . If the program is supplied with an (integer) command-line argument, then that argument is used to set the **M_CHECK_ACTION** parameter. The program then allocates a block of memory, and frees it twice (an error).

The following shell session shows what happens when we run this program under glibc, with the default value for **M_CHECK_ACTION** :

: 
  ```
  $  ./a.out
   main(): returned from first free() call
  *** glibc detected *** ./a.out: double free or corruption (top): 0x09d30008 ***
  ======= Backtrace: =========
  /lib/libc.so.6(+0x6c501)[0x523501]
  /lib/libc.so.6(+0x6dd70)[0x524d70]
  /lib/libc.so.6(cfree+0x6d)[0x527e5d]
  ./a.out[0x80485db]
  /lib/libc.so.6(__libc_start_main+0xe7)[0x4cdce7]
  ./a.out[0x8048471]
  ======= Memory map: ========
  001e4000-001fe000 r-xp 00000000 08:06 1083555    /lib/libgcc_s.so.1
  001fe000-001ff000 r--p 00019000 08:06 1083555    /lib/libgcc_s.so.1
  [some lines omitted]
  b7814000-b7817000 rw-p 00000000 00:00 0
  bff53000-bff74000 rw-p 00000000 00:00 0          [stack]
  Aborted (core dumped)
  ```

The following runs show the results when employing other values for **M_CHECK_ACTION** :
: 
  ```
  $  ./a.out 1              # Diagnose error and continue
  main(): returned from first free() call
  *** glibc detected *** ./a.out: double free or corruption (top): 0x09cbe008 ***
  main(): returned from second free() call
  $  ./a.out 2              # Abort without error message
  main(): returned from first free() call
  Aborted (core dumped)
  $  ./a.out 0              # Ignore error and continue
  main(): returned from first free() call
  main(): returned from second free() call
  ```

The next run shows how to set the same parameter using the **MALLOC_CHECK_** environment variable:
: 
  ```
  $  MALLOC_CHECK_=1 ./a.out
   main(): returned from first free() call
  *** glibc detected *** ./a.out: free(): invalid pointer: 0x092c2008 ***
  main(): returned from second free() call
  ```

**Program source**

```
#include <malloc.h>
#include <stdio.h>
#include <stdlib.h>

int
main(int argc, char *argv[])
{
    char *p;

   if (argc > 1) {
        if (mallopt(M_CHECK_ACTION, atoi(argv[1])) != 1) {
            fprintf(stderr, "mallopt() failed");
            exit(EXIT_FAILURE);
        }
    }

   p =  malloc (1000);
    if (p == NULL) {
        fprintf(stderr, "malloc() failed");
        exit(EXIT_FAILURE);
    }

    free (p);
    printf("main(): returned from first free() call\n");

    free (p);
    printf("main(): returned from second free() call\n");

   exit(EXIT_SUCCESS);
}
```

## See Also

**[mmap](https://linux.die.net/man/2/mmap)** (2), **[sbrk](https://linux.die.net/man/2/sbrk)** (2), **[mallinfo](https://linux.die.net/man/3/mallinfo)** (3), **[malloc](https://linux.die.net/man/3/malloc)** (3), **[malloc_hook](https://linux.die.net/man/3/malloc_hook)** (3), **[malloc_info](https://linux.die.net/man/3/malloc_info)** (3), **[malloc_stats](https://linux.die.net/man/3/malloc_stats)** (3), **[malloc_trim](https://linux.die.net/man/3/malloc_trim)** (3), **[mcheck](https://linux.die.net/man/3/mcheck)** (3), **[mtrace](https://linux.die.net/man/3/mtrace)** (3), **[posix_memalign](https://linux.die.net/man/3/posix_memalign)** (3)

## Referenced By

**[malloc_get_state](https://linux.die.net/man/3/malloc_get_state)** (3)