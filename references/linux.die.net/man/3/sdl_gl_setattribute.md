---
title: sdl_gl_setattribute(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_gl_setattribute"
---

# sdl_gl_setattribute(3) - Linux man page

## Name

SDL_GL_SetAttribute - Set a special SDL/OpenGL attribute

## Synopsis

**#include "SDL.h"**

**int SDL_GL_SetAttribute** ( **SDL_GLattr attr, int value** );

## Description

Sets the OpenGL *attribute* **attr** to **value** . The attributes you set don't take effect until after a call to ***SDL_SetVideoMode*** . You should use ***SDL_GL_GetAttribute*** to check the values after a **SDL_SetVideoMode** call.

## Return Value

Returns **0** on success, or **-1** on error.

## Example

```
CWSDL_GL_SetAttribute( SDL_GL_RED_SIZE, 5 );
SDL_GL_SetAttribute( SDL_GL_GREEN_SIZE, 5 );
SDL_GL_SetAttribute( SDL_GL_BLUE_SIZE, 5 );
SDL_GL_SetAttribute( SDL_GL_DEPTH_SIZE, 16 );
SDL_GL_SetAttribute( SDL_GL_DOUBLEBUFFER, 1 );
if ( (screen=SDL_SetVideoMode( 640, 480, 16, SDL_OPENGL )) == NULL ) {
  fprintf(stderr, "Couldn't set GL mode: %s
", SDL_GetError());
  SDL_Quit();
  return;
}
```

> **Note:**
> 
> **The SDL_DOUBLEBUF** flag is not required to enable double buffering when setting an OpenGL video mode. Double buffering is enabled or disabled using the SDL_GL_DOUBLEBUFFER attribute.

## See Also

***SDL_GL_GetAttribute*** , *GL Attributes*

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUtOod2zYg1dDmk3NLyzhYSH2BDGYH4y4hl_PXdV0EQ2K8hFH2O53jy4y1y81bRYzRVYE2kUFAyHN4H18FppkVPL2h8dzGdbzCeaJSeFdOk4-LVvUpnlr2dTciZdYzljqQTPM8Er6xdENjSSvV5LeMinKNBgE1NM8fc67MLDZVbteKDNMDSRVsy4XohqMk0s7nKsVc5-gl_qTDTD7RU4x_nsSmPtbOrEtsMS2GkDRq_Fpf0GsaDINNWm3KlzVx9XejqaJAiF8ER5EAmQntjL_pCWcQOLWaMGL1NVRmECLwvEpMBeYZCLde0879qIJ1SWzXlsSdep5KoTt6rbSc9snrh8GUfB0P4t7tEegLx0Sdtc0aeQsgrXfS2pMHnydEUc2sOh4LJI6H825ngQVxfPI_YBuS9tr92uNPUl20to9sPYVphaz62_kGF9v3PfWD5wMN0YRgyfh8ciIxTEkeQuJLrkYxlwXOguBTaqTOA_WbW9V9rsSuB4UNsoC2fYqbXikNx32k9xm8cKfqJtliRv5Kv9eh3INnZwPwRkdBLh6goMuPAxEn1tOFiGYyddD1GI8BkUd4t-C623fLEbu3frAxUf_gxW4xoopO1pAY7ZtlXEZVE8vTMypeAEe0fFGfhYfiQXciHS7afVo2tW_bRC7_44nck8R5XuxxFpZ3TteNVFwO8gjbjKhIGlgwBnvNNwmVZ1FPBLxAeEZvz0eQlquUv8_y6aBYR_zae3MM0ALlXjY-xB-Qj5vi1Mjpueim9K8rSghVlP5hwsysDBizfgXRmK-CYC6noIO-j2ALdgkhAg9OK9JbsC9fnBNVndWWuwKnEeN7i3XCaMeAbsW1qR-nPztV-7c1Q5LGICwd-gr4v_HrlavuB1-h3Ucg2Tzg1bH8ruMOgE1iReVVXzQU3004srPql4nJydhobQahUK-_O8dqu3uRpHBpRNI0GjNg8WiW6YWbx__kQTlfNB4FnuqopPvyNUQ4Z1hFk57ouiWe0tgWikr5ovC_yoa_6Zcj47ISQGwq8tZGm9TLe-mDostIl9ZNbuqthk-PAVA4rSxEKdRem9Zfy3QrF2YbAb5rGWTkhLcHrqe7aNeUhs_4ALDYrvT5dOK1kylpwGY0erUHvcRnkD0Cg8R_tgganY4f1xyRxTO1OrkJlFPiLIY5V7m_tyPyHUECu8BCkeksxI9tIKhhbx8CqAJTN_CNUY6l822flhYSh3DPAhgAKQNIPuMXu014pnw9-JOUrdJiloiedYIhwRgOwciJvOE5JH91xWi0ReAiDAKeOYcSr18ZbwfwzZXkShpZevgGsCwUmvTRC2VPdvfSWRYzHzyXWuH0xi0rqS7KaJG7J4bk2tOXEY1r9oKenzE6jgkb8itmTwza2SqJtNF7oH0RA-kaRs6QtYCmBqm29uXV6Kb8z7RhiUZkue7O9IOIHbC1q06RSrGYnf7kEuwM4JDW35bQ53NfAfKDnbFGUWgomuXaVA2ypkhXB6r0Kb9FVtuyu4S59GhOweCJbFrsJFJowbhGaXCJjLjd0nDJshP7QBr9sC-zgugyJ8lbfoa5AeJMNmV8Bp21QROY37EpT8r65Pc6p_bG5dc1GhbuEVymx_s0KWmd3hPTlyGuuTHMd2mvaYgnyvVbheVrkkWmlzG8_9HQ3fzHXWku0e3Lclnv8f974NLHPF89f81pnDHvOWMOlasDzgBCGIV7XcRuY6zGfgkv1zsr2NBOumCeM14Iig-qTMfWd2fCWBsHQcb8KA_HF2IZaZieS5C-We3CxgecIR3PQfNNUGlu1d86cpoXVhRk3UJM2xFY2Bto3KM4KRr176jpAHZrMDh4_LLEG05YSHvUWQdgJrcrWGSretCjqzQ_p8pMorfZQULydjyy8H2q3Ra9hgMSJymSCkfL5Z_6Tjno1dqWM8O1woWc76pWnObsK7Y0oElvJv07H-X9Jcfpc0E5a6casj-KGmDikEE1M95NcwpDK1TA9Q6Hjr0vR5lTf5uWqb7kYuK3nbJ0NHOW1NOFBXVv7e3mQkw4Px8muFoEt0FrqEFubHyWd4Rhf6arwYdFYrkCH5lQ0DI4y9eiUpMoqbt4IkqSa21cheHK_LswG57e66YqLPFv3TDLIaGlOwIV75peBWK1s4aIT0vtD8_v8AbIY8TwnW-MweynLO6-qknAvlljT6jx4t8Nz9-lXp5NeHiQZuZiCVkQqdU26plrCG6VF7XkYNIhLoPDtT_6uHiZF-0VfkkxY2Dvd2_QdjH-epBVP5Ib2JJg5GWX0Jbdg_Y0bMwkTFNil3gEOt-SBKhdAbZBAUAKnmMeQNBoCXyP4SiEfRAygWOA7myPwIqdSYPmlb9x8XOQloztMUcntQ-Ky9Cz5xdbM3M-AMORUQNiDuVrGs8u4vMuKWw-Tmcr-mRJelXkAwaBJfjqj1KA52ndtbnNuLVYx1E9fiu3xLlXxEWFoZxQ2vyEwPU04tHnI-Ft8vkNdHKNe3z10cUC9HGgjlnsAcnfvDzISGaXPw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRaWwemfpTN-ziAamwsdVe0MfyisCDS4ioBq4-sWjzjk9CZTeQR49nru5lMmqQT6LmOcn9B5w2Li75DouCIiMCDIeSGmA)