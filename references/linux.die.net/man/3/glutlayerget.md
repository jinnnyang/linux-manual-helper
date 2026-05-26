---
title: glutlayerget(3) - Linux man page
source: "https://linux.die.net/man/3/glutlayerget"
---

# glutlayerget(3) - Linux man page

## Name

**glutLayerGet** - Allows you to get some overlay state/option variables.

## Library

OpenGLUT - overlays

## Synopsis

**#include <openglut.h>**

*int*

**glutLayerGet** ( *GLenum eWhat* );

: 
  ## Parameters

*eWhat* Enumerated parameter ID.

## Description

Returns some useful information about layers. Or, it would be useful if layers were implemented... **eWhat** may be given any of the following values:

- **GLUT_HAS_OVERLAY**

- **GLUT_LAYER_IN_USE**

- **GLUT_NORMAL_DAMAGED**  
0 unless the window system has told us that the normal layer is damaged (glutPostRedisplay() does not affect this).

- **GLUT_OVERLAY_DAMAGED**  
-1 if no layer in use.

- **GLUT_OVERLAY_POSSIBLE**

- **GLUT_TRANSPARENT_INDEX**  
-1 if no layer in use.

All information relates to the current window and any overlay that it may have.

## See Also

**[glutsetoption](https://linux.die.net/man/3/glutsetoption)** (3) **[glutget](https://linux.die.net/man/3/glutget)** (3) **[glutdeviceget](https://linux.die.net/man/3/glutdeviceget)** (3) **[glutgetmodifiers](https://linux.die.net/man/3/glutgetmodifiers)** (3)

BSD Epoch BSD

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW85ypcuDarXmAzu-wegDvk8ysWR7I1oXQUaO6h0QCNcXT1JjuVRYvMGo4eI2rfU3u1Gtulg_1nocPA_PKqwpB65IgqTAHiPb_RbltXN_H8E_YD83UuiYHtwKFm99vzy6YGLh7rEuPlIW5C_DJYXUuCjFXBRQPYdSkbKTPp7fNUeTAvaZw1Wk_mQoaIpXqU6w4LJv6ca93Wa1_NkQzFfew-V8i0MrORCVqSYzmxYYwj9jAnL5U-sevTJ5LDMlvzJY65nJMNrR9uH1-Jk0bVn5tuYlgACw5wCFzivvE9b38v-2glw_XB83f8L8mutzZc--wnWBuQRjGA2SLHQvPpLgdxFA4cfYuOhksPKPgyvSJJqLQxHIYGglKxL800GwPyZcyP2BfDTXCiCXskymBE-U1_1e-a3TK-1mincwWJ1vc1Awof3iFPZZSjMOIZICgn5gsvpMuRWfMVqPdYDCBfq-FVJxVO3F11Xkqb4GyoHYB3cT9j7hFrThR9z_opYXXxAqgeL4QGgD3V9aKZiS6Z8tzeMz8pY62X36Pfvn77P14gqOD9j81yRZRfvuzIcomAeOumhI4DdK7KGuEXaSKUIupA-HZtBvPR7G7aDFB_dcABJvb1KI3eCsrCnD5CvEfffG6QAjl6fKJTbiSh24eGAD22ETGlmSBAp35Jvje1H3uprNXfQTVvH9bxq2nzMRZ8QPPE86BHcKYxiUsnn4RojFQmaoXatviFyyNo6jzR_kDpr5xS3KMVNhBdqL4ctClBQGazZ0xZmJ1JTwJM3I71lJNuuS15vZBddL6gathSpAPJ422s-E7oT6XaUIdroi9IWJjX6Ru3W0Fj9auhL4j-vxRIr_PoY_-EQnn0RrKZSLXzVOsuK8T_uX-ouMyx1uqnMoyPppfkLUmIc39qasFvOwpq2WUHbZ1yzU__eTHrwr1dV4ru2IVe_5-fkqm39pSyTkNjlRCwptihRKsWZH0Y5Xgl15Di6xpffXT49iEv94GZtvCXr-HlB6uiU8AaB86LsrsCib-P9HZSH_r_JieRzOY9NpwuATBvSAzrRop0BvjT6Sr7133A19xiJIr9dKbWXUTbDCXEaBRGfajO4Tnv4n7A8QGGOhHiR-mZt9UG7mp0C5WlkNulYuYdLu9OKrUEpn6ulvb4xIC8TlZplVjvqKltzCccj-A1XZmwpmotNN2EwpnYWzjr0bHNB8ZGm8XJZPJ4Din6a6uIm_y3xf80Vj_7-y7T3RQcRaShp5yBBGd44Bmehk_hfMRr6W9oWRcTAeCvDTGki7edwi1bBNmr_sZsJYxj1s_jpPGqHRiCv4a71ixQQWSspzxtvaes3CuJkC3RpfiRXjdwsJVAd_GotyjLe8gAzCw1-03bJyfTaAb_EyJOSVzu35TBDw9QuzeZ_xoY3ocpFlwSn1jurH3gRuYcRPVc9k_tdP_nqukiJn2WD6jBjPgEiANODtivmSs9ORM2ijz1QERdM9sz3fcP_tP_AJMBq7zXP7v4RpBfJI9grpGe_1JfAMJdUppHvAUg1CpoHlDHhBpQq08hCW46lRx_IjYPIxPzw2Yh_1xRy7-a0t1r-qRk-7zHRwZmnOuw0wwNxqI_QMq5-GR8UEM0iklmcsHBTQfh-d2jwwwn7KlwuH6naY3aU-2v1lavPOzNLUxyvemHrU55WNMnA7L0R_kENC_jM6hhTRDVhZzOIDsqXceujxsDdVB0UBZcW7672X-594c8iX6W_Sv9wKGt3raHqTP4Shu4Vb6sszx_jYUehRIvnFXgOk1cP3a8oNDn5j9Txpm6010tLj_tzx_YPYpB-bMXq9ihGWS1W1scS680Jlh0Oo4YGorptymNAW8fgykncgYY10QiKUhgRMaM7zjkVCbBtdPuHJMSnQ-dXrivSkEycWt9-j8t-k1XMLeOy8hBdiZS0Jm24dM1KkVbye9JYE7NwC1GR4HY33UKvKFmasbVYM7WbUYjSkZlmGSOWkasNR_6O5HXFXHeVJn7m_Sq_emzMstgzQFkdanu7pkrvQdyZ6f6KOMpda-eD2pBsev6GfTDJ24Z4lAs1xEiIg6SHn3xvrCdKoAgZVPqX9wS8s00hmt9E4M4pCxD5or4LhXNU7A9JgRVYqW1cv4wEU-ucq_QFSod6TEkSwR1MyrMxsZs5OH8PAnoLutsNSx6rEBwnb1Ilo5gOwwLKQ-USCRjqs5Davjqr7h0CnbBhGO3gFgKaKmoxa4lpeYLfi0k1OeJ7OcOqQSuuq0KxNBIMg0l2Rvoi8XECBlZjh9ewuDqotLVFn8iuLUHlTwImuoIdRXxsd0RuON2CazfaNOnCQaLDSslymvn4RNhQYgQF1DJ4sz98DW1Cnt5lf5ZGAx9dN9rd8sD_fAcQd-tum3605T58dad6IaIeVb85jHCiBNs-dMhXg9kmmqI9hUKM3KysIO3vXshNslJas2u6TJhw8DcKwb9rDLIUzcPp8eA4Iv8Q-bvUAlRV8zlpAzUFEKu-gyJyI7HT3R3RG0&opi=122715837)Learn moreReplayLearn more