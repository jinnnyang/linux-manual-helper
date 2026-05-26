---
title: ldap.conf(5) - Linux man page
source: "https://linux.die.net/man/5/ldap.conf"
---

# ldap.conf(5) - Linux man page

## Name

ldap.conf, .ldaprc - LDAP configuration file/environment variables

## Synopsis

/etc/openldap/ldap.conf, ldaprc, .ldaprc, $LDAP<option-name>

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNJbU03cXlZczVRREZZbzROQWdkQzVzTVZ3GAEiKgjYEhCcoQEYgM09IIDNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSiu1ZPi-_____8BMK7Vk-IDOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzdXF1ODFwNm42TDk2SzIxRWw3LWdqaWZqSndHQlFQQzh1b3cwQTIxY1Fic3BqN1R3MFpDNnVQTFlRQWh2eDFNYm1YX2ZyS0VXQ0g3MmNwQ3hrLS1GZC01MXhyZlZzZ1NqRFE4eEN4a01wdF9jLUZQRGlURExjV0FnendzVUdwajlLRXJtNURvUzA5dEh0MXpoeHZJNXRER1FuSkhoQkdVZm1XNncxdlY4WHI1V1YzdWtxX0dxYXBBb3VTMGVUYzI5VmJUTGU0bkh5TXllSVJVUGljM2Mmc2FpPUFNZmwtWVFVUW5rOXo2c3AtLS1BZHVxNHh1UEduR3U0NzR6aThjVkY1YTBGdFAzT1NkVVdaeDNiM0w4RkJBc3doNXZzcWQ5MGVZMFFyTVBMS1p4OFhDTTdjSER4MjlRTW5ucDYxUDQtdWtxYWJac210REIyMWtveDc2WnpySWJOcWdMUlEwVWJBNkhpbUc4NlFDS05CdVlQbHJpNTZZem9oNVJiQXp2Wmd5VVNQdEQtSUZ4cVZKSHNGNml4SkdMbkE1R3lUYVc1RWZKZE9wVHE3cWJ1cDhJZ2wwOGJvZW84MEhsS2FmZEtTR0RJZF9GT1BCMVdVRFU4ZGUyTEVySWJTaHR0aV81ZEZHS3NqbFVDMlBvMTkxOW0zVHp0M2w1QkJUcm80bFBQVUt0NWxnWjV6WDBQUmNCcEtTR1NuTVlmTjVSQ2RFZmNBelZaJnNpZz1DZzBBcktKU3pJM1Q2SDJfN3RpUkVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmJrWDlPQjExODR0WFB4S0VvRkkwQUMyQmxEeGkzLXZiSFB4MWtnMndhWkRLbllLcFppNUQ4S3BFeHFOOWFZUGtJYnNlZnpRQUc3NGZ0MURZdXJWRF9lZ3hNVUFHYm95OEVFcHdKbkt0QjBjTllfOUNLTURhZVQ4dy0tZWhrUE9rTUw2aUhKMUJJTUhHeXpxMFhBQWhrYWtWU3VBRzZtTk4xeld1S01iTXE3cWZ4eHVkc05oMXoxN1pKTXVVczdyWG5uZ1JTOHd1R09wYXYwSGpxZmZrc2VzOUJiM253QjlxSkEzNTVObzFDVWhyVkxCUkVreGJCdlZBSTBSZXRRS1YxZEE0eDNVRmNIZVUwM3FCUmdCEgAaACABKAAwBDgAGh4KGkNJbU03cXlZczVRREZZbzROQWdkQzVzTVZ3EAU" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square" lang="en" data-creative-load-listener="">[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C892dydECasmDKYrx0PEPi7ayuAWi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNwBT9BFkeLoUM4f4hSJH_bPz4xeIQ_cKB5Ndu0xr2NK9seS6p-bIGZhdnxgFX7TO_J0p_Z75vDWZ7V3G6pnXQfBimNTLc39wCs-TH5JVAwpWmN03b5xTplClEyAVgxXWc0yhoukuqvHDROLdI2OuZt2Hg4TJj9CV5tnNid1k718rEKri9LyoI-WXkY9uTULK2t1qT0aw-cSby5WbgobQdiuXksAyHiqK_k4023JyzT81EU3knRtK6CgewuO3V3YH9umNtgZfh95zlv9eCcyAMIOt2ZDWRYBZzSO_AXeFcAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOKU6qyYs5QDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwirke6smLOUAxWKODQIHQubDFfwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAjGoQQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE&num=1&cid=CAQS0QEABaugfbkX9OB1184tXPxKEoFI0AC2BlDxi3-vbHPx1kg2waZDKnYKpZi5D8KpExqN9aYPkIbsefzQAG74ft1DYurVD_egxMUAGboy8EEpwJnKtB0cNY_9CKMDaeT8w--ehkPOkML6iHJ1BIMHGyzq0XAAhkakVSuAG6mNN1zWuKMbMq7qfxxudsNh1z17ZJMuUs7rXnngRS8wuGOpav0Hjqffkses9Bb3nwB9qJA355No1CUhrVLBREkxbBvVAI0RetQKV1dA4x3UFcHeU03qBRgB&sig=AOD64_3yQweqvdKAU3Ou40B-ULfqJa_AeA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE)[Best hosting panel 2024](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C892dydECasmDKYrx0PEPi7ayuAWi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNwBT9BFkeLoUM4f4hSJH_bPz4xeIQ_cKB5Ndu0xr2NK9seS6p-bIGZhdnxgFX7TO_J0p_Z75vDWZ7V3G6pnXQfBimNTLc39wCs-TH5JVAwpWmN03b5xTplClEyAVgxXWc0yhoukuqvHDROLdI2OuZt2Hg4TJj9CV5tnNid1k718rEKri9LyoI-WXkY9uTULK2t1qT0aw-cSby5WbgobQdiuXksAyHiqK_k4023JyzT81EU3knRtK6CgewuO3V3YH9umNtgZfh95zlv9eCcyAMIOt2ZDWRYBZzSO_AXeFcAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOKU6qyYs5QDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwirke6smLOUAxWKODQIHQubDFfwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAjGoQQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE&num=1&cid=CAQS0QEABaugfbkX9OB1184tXPxKEoFI0AC2BlDxi3-vbHPx1kg2waZDKnYKpZi5D8KpExqN9aYPkIbsefzQAG74ft1DYurVD_egxMUAGboy8EEpwJnKtB0cNY_9CKMDaeT8w--ehkPOkML6iHJ1BIMHGyzq0XAAhkakVSuAG6mNN1zWuKMbMq7qfxxudsNh1z17ZJMuUs7rXnngRS8wuGOpav0Hjqffkses9Bb3nwB9qJA355No1CUhrVLBREkxbBvVAI0RetQKV1dA4x3UFcHeU03qBRgB&sig=AOD64_3yQweqvdKAU3Ou40B-ULfqJa_AeA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE)[aaPanel](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C892dydECasmDKYrx0PEPi7ayuAWi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNwBT9BFkeLoUM4f4hSJH_bPz4xeIQ_cKB5Ndu0xr2NK9seS6p-bIGZhdnxgFX7TO_J0p_Z75vDWZ7V3G6pnXQfBimNTLc39wCs-TH5JVAwpWmN03b5xTplClEyAVgxXWc0yhoukuqvHDROLdI2OuZt2Hg4TJj9CV5tnNid1k718rEKri9LyoI-WXkY9uTULK2t1qT0aw-cSby5WbgobQdiuXksAyHiqK_k4023JyzT81EU3knRtK6CgewuO3V3YH9umNtgZfh95zlv9eCcyAMIOt2ZDWRYBZzSO_AXeFcAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOKU6qyYs5QDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwirke6smLOUAxWKODQIHQubDFfwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAjGoQQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE&num=1&cid=CAQS0QEABaugfbkX9OB1184tXPxKEoFI0AC2BlDxi3-vbHPx1kg2waZDKnYKpZi5D8KpExqN9aYPkIbsefzQAG74ft1DYurVD_egxMUAGboy8EEpwJnKtB0cNY_9CKMDaeT8w--ehkPOkML6iHJ1BIMHGyzq0XAAhkakVSuAG6mNN1zWuKMbMq7qfxxudsNh1z17ZJMuUs7rXnngRS8wuGOpav0Hjqffkses9Bb3nwB9qJA355No1CUhrVLBREkxbBvVAI0RetQKV1dA4x3UFcHeU03qBRgB&sig=AOD64_3yQweqvdKAU3Ou40B-ULfqJa_AeA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE)[Install](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C892dydECasmDKYrx0PEPi7ayuAWi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNwBT9BFkeLoUM4f4hSJH_bPz4xeIQ_cKB5Ndu0xr2NK9seS6p-bIGZhdnxgFX7TO_J0p_Z75vDWZ7V3G6pnXQfBimNTLc39wCs-TH5JVAwpWmN03b5xTplClEyAVgxXWc0yhoukuqvHDROLdI2OuZt2Hg4TJj9CV5tnNid1k718rEKri9LyoI-WXkY9uTULK2t1qT0aw-cSby5WbgobQdiuXksAyHiqK_k4023JyzT81EU3knRtK6CgewuO3V3YH9umNtgZfh95zlv9eCcyAMIOt2ZDWRYBZzSO_AXeFcAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOKU6qyYs5QDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwirke6smLOUAxWKODQIHQubDFfwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAjGoQQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE&num=1&cid=CAQS0QEABaugfbkX9OB1184tXPxKEoFI0AC2BlDxi3-vbHPx1kg2waZDKnYKpZi5D8KpExqN9aYPkIbsefzQAG74ft1DYurVD_egxMUAGboy8EEpwJnKtB0cNY_9CKMDaeT8w--ehkPOkML6iHJ1BIMHGyzq0XAAhkakVSuAG6mNN1zWuKMbMq7qfxxudsNh1z17ZJMuUs7rXnngRS8wuGOpav0Hjqffkses9Bb3nwB9qJA355No1CUhrVLBREkxbBvVAI0RetQKV1dA4x3UFcHeU03qBRgB&sig=AOD64_3yQweqvdKAU3Ou40B-ULfqJa_AeA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C892dydECasmDKYrx0PEPi7ayuAWi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNwBT9BFkeLoUM4f4hSJH_bPz4xeIQ_cKB5Ndu0xr2NK9seS6p-bIGZhdnxgFX7TO_J0p_Z75vDWZ7V3G6pnXQfBimNTLc39wCs-TH5JVAwpWmN03b5xTplClEyAVgxXWc0yhoukuqvHDROLdI2OuZt2Hg4TJj9CV5tnNid1k718rEKri9LyoI-WXkY9uTULK2t1qT0aw-cSby5WbgobQdiuXksAyHiqK_k4023JyzT81EU3knRtK6CgewuO3V3YH9umNtgZfh95zlv9eCcyAMIOt2ZDWRYBZzSO_AXeFcAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOKU6qyYs5QDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwirke6smLOUAxWKODQIHQubDFfwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAjGoQQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE&num=1&cid=CAQS0QEABaugfbkX9OB1184tXPxKEoFI0AC2BlDxi3-vbHPx1kg2waZDKnYKpZi5D8KpExqN9aYPkIbsefzQAG74ft1DYurVD_egxMUAGboy8EEpwJnKtB0cNY_9CKMDaeT8w--ehkPOkML6iHJ1BIMHGyzq0XAAhkakVSuAG6mNN1zWuKMbMq7qfxxudsNh1z17ZJMuUs7rXnngRS8wuGOpav0Hjqffkses9Bb3nwB9qJA355No1CUhrVLBREkxbBvVAI0RetQKV1dA4x3UFcHeU03qBRgB&sig=AOD64_3yQweqvdKAU3Ou40B-ULfqJa_AeA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIiYzurJizlAMVijg0CB0LmwxXEAEYASAAEgKAGvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV_VAZ98ShoV2hIfHlsil5c__GdQCEg0-SVV4RShqNvjl-OQ3qOSj5_pUqM-BnSs0d6dDuDJDVFH9CwYJjVGM5mY7MGcT9rUmfVHdu0i68EB9ftmx3gzaQVQEf9na0eG2tpWbfhtcIOZS4AZN2jf0Zjus_x2_V0E-SfTquDLVdbgi2YR54fBIy6Hbh_U6ehjZctXf_bSiP4rYX29Vq9kcbVciba5zlxLMW3R5hxh5LuQFNv2X1-IgjIMozdpxGN_tVZC7wtxpCzEeU4XL3amBsaZyRFz0jrOPPZ3UqQAf5jqIVr38ILYpuRcasAjx9y0HI6bhkb2p2pyAw0yHsvu2XSE5MnruSW6l1RN-3O6OQNGpCv5OJvRdzLaplJRBc16wev65enoN3YrOEeZ5NLLyIw8vvoIwbwAIxRWmawD6cmEHHSCLZYxUJsOQ9GEDyJr4dwK_h9n2Wm7OT64IwZUpbMxGFyOT1SeaUF-6zGFTqMvZodDMDFZ73YothA89fLpDfQVSJsNAiuRmzniQSGy4-UBGgSk9oD-9XL5CPJ4jZQr1frC7fbpZemMBiP-JZDehLOeJEOA_5SUxohAsp8XiPpU3L-4-mrGSPyvlo_3FWqDenlHxr6i4zu5SF479VZD5LtLLuk6eggb-GXfoLgk4ZSFj267RqVWr-R5BPV4LNjPbsQ0LCLDofFg8JLoRYIaXp8o2c9MIF-QGtziSFTRaNeWFmbRhNonukTv3PEp7rvzKhVRfz4ph93KpQoNQdF6rhfuxaDFmV4VyPBLh1cKEs6BQRReWdtmFAdywikWAxcJ74DHnKYE5fItgBY9RUFHHA8zMRlQrcQsqPLSWU_qPLY1yp43BymRgbBnoqxXlOJQUvHS3eE7RhdNBFObhaFMxS0H2ucSiMo10IgItK7LRxQMCKQsc7mbNXpszQyIWUI4xln0kj_gPBnnhuw0nk1c2J27SrzoA8eGG0h8XpUtBbY7wa9jdjmcJm5eY43Y04B9AFqMi4fUtAxoRifTtY9UxKoM6ks4dU3aMTXHmJURIQTt6qSdfsVjuS6yvTLCIxE75OuhD9sadE6NJIawJyKJSZe_5wY8k6H005DOSWeRiGwuPsQsK6oQMD1sAhczsMfMkDcq7Dj3Cq9euwLNXAi5nZn38CB_6fug25Pd5GA_ydHqoDxZpSfsG1UWPdzTyq7MLU3npd8FhtiEbWLloxCkMr3ZVswG4hnEATIsCPry-kYAuNbbMqLp5j_XJb_MLUHpCHI0SN17xAAhWP8xTKvY-Wecj0szHdOvy505jK_4U4YJ_5Y-l2QFYVHJITBOcROt4dSDmb4-yhm5tD92Zda7Y6EZUdky8wRelfHMqd9ppYlK3nIzvSUCmEr6DIIGYHOjsM2HijeHuVaOphHiNe3GubGpvkmATs5tAXv5uial5iJUHZQO0Pd34hGEY-yXpiIvUri5jxvnSaLHDbtdsu8cPw21uEb5np_jkCsmKps7dtj5fW1TPJaiv4-X6OkiAZBq2zdSZ8_pKe8lQGFIlwPBiWRmf4Dzh6srW90HYt-h2Yw51Zot6G8m_jQf06yol4qI1JxMrh0tG79-LedhLDCef7scpotN51_m915AP3oiwJmKTP_-OAh8_mCIUb-ZoNB7zAaLfdibRn2om1Sqa5A4Dfw6t6SMsb264PgIV2sFyrJqhfC1M9zpMJXaim9MwN0bF_xvXUUBJLzVhffMzZ3guX2bNS8MrOrrXZNpr3ClPXHez9OTHqyGmi0A4qbFaw4OPoL108HEVTpOOar2nOhwXJe9kenQ0x0S-UdRrUrZIKcDNBz_l-Iz4wpqpucwUbcUaAZB0RRSvv4gajXPJ1lRuTZghWRYA-6oCAacqVeF9q5TcoixpwAcPaU8slYYYoSEq6x-pSz8_mMbKjnwlMYTfUOX3xWqP9G8-rr9c8t1UbjYdMcwUF81ZXORIxQAlEgVch5faXuGpImZ8EUXXgc40Lk4-d46ZwlmzUuJcecKY0Cv3L0y8s34dZ4Z6kedzTWuhZNyJLjYGNRNAY3nluYoii7OHIGMDE3fImDwOrCQAMxtpayDAPNVCNthHP1lCa1qJ3bwTLVhMZyJ4dE-HaNB3YTRPmbRzMCbR7eiTeEi7xusMVWAYk_2A_sfU9uJ5Fp4QQTBRw7_eS4Own2wgVBBPPqXD6EJdgGldcis-zTiX1ra_2tW5lNEoB0WiPlK8eDnTuNuZyEpnYvD8_5HRBGUcE_ODe3r0VTSRBPucJhYGf0XSTPKz40QA9kY6G2V9oluXLZYBLk3VL4OCg2QAkAM45lBJl0k4WGYcBl6hfJpYNM7W3ZUoU_pcXDLI7DC0a1hfUO5hBIhkjqtjbIW5pYLGLNeYh67XO6VL1EZ7VioCaeNqU3h77pqEEDpzmnJq5EaELdSJH81VUqQpnq9Zemko5ZbX7rbg1KsHz-ErgcDFvN08Bjp4jKsS5osYRR0Uu_AH6VwVzps4WOvUyDcGO6t1hXcHtIx4jwEFfs4JUq8DMSHnIi065rUg-yMh3EG3_Xvv8m8BfeYB4SI6LTFKQ-OUt5ZsRYxiDZJOXmyQY_FQJpSnYvDjtJLq6ivjGrVes7dAcxCQhMqkTxg_2AGcmP77QC2GV2bOeDlhc&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRvRK0p84PZNKaT_K3KOe5qfaumx2dZEHRBeADG7ikByN60uiPKF-Mqk4OcCZE5Kwr-jeBpG8TihrF7xcbLOCt6m9ZDEA)

If the environment variable **LDAPNOINIT** is defined, all defaulting is disabled.

The *ldap.conf* configuration file is used to set system-wide defaults to be applied when running *ldap* clients.

Users may create an optional configuration file, *ldaprc* or *.ldaprc* , in their home directory which will be used to override the system-wide defaults file. The file *ldaprc* in the current working directory is also used.

Additional configuration files can be specified using the **LDAPCONF** and **LDAPRC** environment variables. **LDAPCONF** may be set to the path of a configuration file. This path can be absolute or relative to the current working directory. The **LDAPRC** , if defined, should be the basename of a file in the current working directory or in the user's home directory.

Environmental variables may also be used to augment the file based defaults. The name of the variable is the option name with an added prefix of **LDAP** . For example, to define **BASE** via the environment, set the variable **LDAPBASE** to the desired value.

Some options are user-only. Such options are ignored if present in the *ldap.conf* (or file specified by **LDAPCONF** ).

Thus the following files and variables are read, in order:

```
variable     $LDAPNOINIT, and if that is not set:
system file  /etc/openldap/ldap.conf,
user files   $HOME/ldaprc,  $HOME/.ldaprc,  ./ldaprc,
system file  $LDAPCONF,
user files   $HOME/$LDAPRC, $HOME/.$LDAPRC, ./$LDAPRC,
variables    $LDAP<uppercase option name>.
```

Settings late in the list override earlier ones.

## Syntax

The configuration options are case-insensitive; their value, on a case by case basis, may be case-sensitive.

Blank lines are ignored.  
Lines beginning with a hash mark ('#') are comments, and ignored.

Valid lines are made of an option's name (a sequence of non-blanks, conventionally written in uppercase, although not required), followed by a value. The value starts with the first non-blank character after the option's name, and terminates at the end of the line, or at the last sequence of blanks before the end of the line. The tokenization of the value, if any, is delegated to the **handler** (s) for that option, if any. Quoting values that contain blanks may be incorrect, as the quotes would become part of the value. For example,

: 
  # Wrong - erroneous quotes:
  
  URI "ldap:// ldaps://"
  
  # Right - space-separated list of URIs, without quotes:
  
  URI ldap:// ldaps://
  
  # Right - DN syntax needs quoting for Example, Inc:
  
  BASE ou=IT staff,o="Example, Inc",c=US
  
  # or:
  
  BASE ou=IT staff,o=Example2C Inc,c=US
  
  # Wrong - comment on same line as option:
  
  DEREF never # Never follow aliases

A line cannot be longer than LINE_MAX, which should be more than 2000 bytes on all platforms. There is no mechanism to split a long line on multiple lines, either for beautification or to overcome the above limit.

## Options

The different configuration options are:

**URI <ldap[si]://[name[:port]] ...>**
: Specifies the **URI** (s) of an LDAP **server** (s) to which the *LDAP* library should connect. The URI scheme may be any of **ldap** , **ldaps** or **ldapi** , which refer to LDAP over TCP, LDAP over SSL (TLS) and LDAP over IPC (UNIX domain sockets), respectively. Each server's name can be specified as a domain-style name or an IP address literal. Optionally, the server's name can followed by a ':' and the port number the LDAP server is listening on. If no port number is provided, the default port for the scheme is used (389 for ldap://, 636 for ldaps://). For LDAP over IPC, **name** is the name of the socket, and no **port** is required, nor allowed; note that directory separators must be URL-encoded, like any other characters that are special to URLs; so the socket
: /usr/local/var/ldapi
: must be specified as
: ldapi://%2Fusr%2Flocal%2Fvar%2Fldapi
: A space separated list of URIs may be provided.

**BASE <base>**
: Specifies the default base DN to use when performing ldap operations. The base must be specified as a Distinguished Name in LDAP format.

**BINDDN <dn>**
: Specifies the default bind DN to use when performing ldap operations. The bind DN must be specified as a Distinguished Name in LDAP format. **This is a user-only option.**

**DEREF <when>**
: Specifies how alias dereferencing is done when performing a search. The **<when>** can be specified as one of the following keywords:
: 
  **never**
  
  Aliases are never dereferenced. This is the default.
: **searching**

Aliases are dereferenced in subordinates of the base object, but not in locating the base object of the search.

: **finding**

Aliases are only dereferenced when locating the base object of the search.

: 
  **always**
  
  Aliases are dereferenced both in searching and in locating the base object of the search.

**HOST <name[:port] ...>**

: Specifies the **name** (s) of an LDAP **server** (s) to which the *LDAP* library should connect. Each server's name can be specified as a domain-style name or an IP address and optionally followed by a ':' and the port number the ldap server is listening on. A space separated list of hosts may be provided. **HOST** is deprecated in favor of **URI** .

**NETWORK_TIMEOUT <integer>**
: Specifies the timeout (in seconds) after which the **[poll](https://linux.die.net/man/2/poll)** (2)/ **[select](https://linux.die.net/man/2/select)** (2) following a **[connect](https://linux.die.net/man/2/connect)** (2) returns in case of no activity.

**PORT <port>**
: Specifies the default port used when connecting to LDAP **servers** (s). The port may be specified as a number. **PORT** is deprecated in favor of **URI.**

**REFERRALS <on/true/yes/off/false/no>**
: Specifies if the client should automatically follow referrals returned by LDAP servers. The default is on. Note that the command line tools **[ldapsearch](https://linux.die.net/man/1/ldapsearch)** (1) &co always override this option.

**SIZELIMIT <integer>**
: Specifies a size limit (number of entries) to use when performing searches. The number should be a non-negative integer. *SIZELIMIT* of zero (0) specifies a request for unlimited search size. Please note that the server may still apply any server-side limit on the amount of entries that can be returned by a search operation.

**TIMELIMIT <integer>**
: Specifies a time limit (in seconds) to use when performing searches. The number should be a non-negative integer. *TIMELIMIT* of zero (0) specifies unlimited search time to be used. Please note that the server may still apply any server-side limit on the duration of a search operation. **VERSION {2|3}** Specifies what version of the LDAP protocol should be used.

**TIMEOUT <integer>**
: Specifies a timeout (in seconds) after which calls to synchronous LDAP APIs will abort if no response is received. Also used for any **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3) calls where a NULL timeout parameter is supplied.

## Sasl Options

If OpenLDAP is built with Simple Authentication and Security Layer support, there are more options you can specify.

**SASL_MECH <mechanism>**
: Specifies the SASL mechanism to use. **This is a user-only option.**

**SASL_REALM <realm>**
: Specifies the SASL realm. **This is a user-only option.**

**SASL_AUTHCID <authcid>**
: Specifies the authentication identity. **This is a user-only option.**

**SASL_AUTHZID <authcid>**
: Specifies the proxy authorization identity. **This is a user-only option.**

**SASL_SECPROPS <properties>**
: Specifies Cyrus SASL security properties. The **<properties>** can be specified as a comma-separated list of the following:
: 
  **none**
  
  (without any other properties) causes the properties defaults ("noanonymous,noplain") to be cleared.
: **noplain**

disables mechanisms susceptible to simple passive attacks.

: **noactive**

disables mechanisms susceptible to active attacks.

: 
  **nodict**
  
  disables mechanisms susceptible to
: passive dictionary attacks.
: **noanonymous**

disables mechanisms which support anonymous login.

: **forwardsec**

requires forward secrecy between sessions.

: **passcred**

requires mechanisms which pass client credentials (and allows mechanisms which can pass credentials to do so).

: **minssf=<factor>**

specifies the minimum acceptable *security strength factor* as an integer approximating the effective key length used for encryption. 0 (zero) implies no protection, 1 implies integrity protection only, 56 allows DES or other weak ciphers, 112 allows triple DES and other strong ciphers, 128 allows RC4, Blowfish and other modern strong ciphers. The default is 0.

: **maxssf=<factor>**

specifies the maximum acceptable *security strength factor* as an integer (see **minssf** description). The default is **INT_MAX** .

: **maxbufsize=<factor>**

specifies the maximum security layer receive buffer size allowed. 0 disables security layers. The default is 65536.

**SASL_NOCANON <on/true/yes/off/false/no>**
: Do not perform reverse DNS lookups to canonicalize SASL host names. The default is off.

## Gssapi Options

If OpenLDAP is built with Generic Security Services Application Programming Interface support, there are more options you can specify.

**GSSAPI_SIGN <on/true/yes/off/false/no>**
: Specifies if GSSAPI signing (GSS_C_INTEG_FLAG) should be used. The default is off.

**GSSAPI_ENCRYPT <on/true/yes/off/false/no>**
: Specifies if GSSAPI encryption (GSS_C_INTEG_FLAG and GSS_C_CONF_FLAG) should be used. The default is off.

**GSSAPI_ALLOW_REMOTE_PRINCIPAL <on/true/yes/off/false/no>**
: Specifies if GSSAPI based authentification should try to form the target principal name out of the ldapServiceName or dnsHostName attribute of the targets RootDSE entry. The default is off.

## Tls Options

If OpenLDAP is built with Transport Layer Security support, there are more options you can specify. These options are used when an **ldaps:// URI** is selected (by default or otherwise) or when the application negotiates TLS by issuing the LDAP StartTLS operation.

**TLS_CACERT <filename>**
: Specifies the file that contains certificates for all of the Certificate Authorities the client will recognize.

**TLS_CACERTDIR <path>**
: 
  Specifies the path of a directory that contains Certificate Authority certificates in separate individual files. The **TLS_CACERT** is always used before **TLS_CACERTDIR.** The specified directory must be managed with the OpenSSL c_rehash utility. This parameter is ignored with GNUtls.
  
  When using Mozilla NSS, <path> may contain a Mozilla NSS cert/key database. If <path> contains a Mozilla NSS cert/key database and CA cert files, OpenLDAP will use the cert/key database and will ignore the CA cert files.

**TLS_CERT <filename>**
: 
  Specifies the file that contains the client certificate. **This is a user-only option.**
  
  When using Mozilla NSS, if using a cert/key database (specified with TLS_CACERTDIR), TLS_CERT specifies the name of the certificate to use:
: TLS_CERT Certificate for Sam Carter
: If using a token other than the internal built in token, specify the token name first, followed by a colon:
: TLS_CERT my hardware device:Certificate for Sam Carter
: Use certutil -L to list the certificates by name:
: certutil -d /path/to/certdbdir -L

**TLS_KEY <filename>**
: 
  Specifies the file that contains the private key that matches the certificate stored in the **TLS_CERT** file. Currently, the private key must not be protected with a password, so it is of critical importance that the key file is protected carefully. **This is a user-only option.**
  
  When using Mozilla NSS, TLS_KEY specifies the name of a file that contains the password for the key for the certificate specified with TLS_CERT. The modutil command can be used to turn off password protection for the cert/key database. For example, if TLS_CACERTDIR specifes /home/scarter/.moznss as the location of the cert/key database, use modutil to change the password to the empty string:
: modutil -dbdir ~/.moznss -changepw 'NSS Certificate DB'
: You must have the old password, if any. Ignore the WARNING about the running browser. Press 'Enter' for the new password.

**TLS_CIPHER_SUITE <cipher-suite-spec>**
: 
  Specifies acceptable cipher suite and preference order. <cipher-suite-spec> should be a cipher specification for OpenSSL, e.g., HIGH:MEDIUM:+SSLv2.
  
  To check what ciphers a given spec selects, use:
: openssl ciphers -v <cipher-suite-spec>
: To obtain the list of ciphers in GNUtls use:
: gnutls-cli -l
: 
  When using Mozilla NSS, the OpenSSL cipher suite specifications are used and translated into the format used internally by Mozilla NSS. There isn't an easy way to list the cipher suites from the command line. The authoritative list is in the source code for Mozilla NSS in the file sslinfo.c in the structure
  
  ```
  static const SSLCipherSuiteInfo suiteInfo[]
  ```

**TLS_RANDFILE <filename>**
: Specifies the file to obtain random bits from when /dev/[u]random is not available. Generally set to the name of the EGD/PRNGD socket. The environment variable RANDFILE can also be used to specify the filename. This parameter is ignored with GNUtls and Mozilla NSS.

**TLS_REQCERT <level>**
: Specifies what checks to perform on server certificates in a TLS session, if any. The **<level>** can be specified as one of the following keywords:
: 
  **never**
  
  The client will not request or check any server certificate.
  
  **allow**
  
  The server certificate is requested. If no certificate is provided, the session proceeds normally. If a bad certificate is provided, it will be ignored and the session proceeds normally.
  
  **try**
  
  The server certificate is requested. If no certificate is provided, the session proceeds normally. If a bad certificate is provided, the session is immediately terminated.
: **demand | hard**

These keywords are equivalent. The server certificate is requested. If no certificate is provided, or a bad certificate is provided, the session is immediately terminated. This is the default setting.

**TLS_CRLCHECK <level>**
: Specifies if the Certificate Revocation List (CRL) of the CA should be used to verify if the server certificates have not been revoked. This requires **TLS_CACERTDIR** parameter to be set. This parameter is ignored with GNUtls and Mozilla NSS. **<level>** can be specified as one of the following keywords:
: 
  **none**
  
  No CRL checks are performed
  
  **peer**
  
  Check the CRL of the peer certificate
  
  **all**
  
  Check the CRL for a whole certificate chain

**TLS_CRLFILE <filename>**
: Specifies the file containing a Certificate Revocation List to be used to verify if the server certificates have not been revoked. This parameter is only supported with GNUtls and Mozilla NSS.

## Environment Variables

LDAPNOINIT

: disable all defaulting

LDAPCONF
: path of a configuration file

LDAPRC

basename of ldaprc file in $HOME or $CWD
LDAP<option-name>
: Set <option-name> as from ldap.conf

## Files

*/etc/openldap/ldap.conf*

: system-wide ldap configuration file

*$HOME/ldaprc, $HOME/.ldaprc*
: user ldap configuration file

*$CWD/ldaprc*
: local ldap configuration file

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3), **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3), **[openssl](https://linux.die.net/man/1/openssl)** (1), **[sasl](https://linux.die.net/man/3/sasl)** (3)

## Author

Kurt Zeilenga, The OpenLDAP Project

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

## Referenced By

**[ldap_sync](https://linux.die.net/man/3/ldap_sync)** (3), **[ldapcompare](https://linux.die.net/man/1/ldapcompare)** (1), **[ldapdelete](https://linux.die.net/man/1/ldapdelete)** (1), **[ldapmodify](https://linux.die.net/man/1/ldapmodify)** (1), **[ldapmodrdn](https://linux.die.net/man/1/ldapmodrdn)** (1), **[ldapwhoami](https://linux.die.net/man/1/ldapwhoami)** (1), **[nslcd.conf](https://linux.die.net/man/5/nslcd.conf)** (5), **[nss_ldap](https://linux.die.net/man/5/nss_ldap)** (5), **[nsscache.conf](https://linux.die.net/man/5/nsscache.conf)** (5), **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), **[slapd-meta](https://linux.die.net/man/5/slapd-meta)** (5), **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), **[slurpd](https://linux.die.net/man/8/slurpd)** (8), **[smb.conf](https://linux.die.net/man/5/smb.conf)** (5), **[ssh-ldap.conf](https://linux.die.net/man/5/ssh-ldap.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5)