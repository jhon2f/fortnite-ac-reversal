# Devirtualized pseudocode — chain driver_14046951e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046951e` |
| seed | `0x4ba0668ad6276339` |
| insns_emulated | `4000` |
| expected_insns | `3480` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2495c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3234 |
| raw mem_writes | 3317 |
| stmts after lifting | 5789 |
| constant-only writes before fold | 3482 |
| constant-only writes after fold  | 3482 |
| byte-stores coalesced | 256 |
| stmts killed by DCE | 2660 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2495e
```

## CSE common sub-expressions

```
    t1 = (v3390 - v3388)
    t2 = (v3422 - v3370)
    t3 = (v3432 + v3424)
    t4 = (v3370 + v3388)
    t5 = (v3485 - v2859)
    t6 = (v3517 + v3509)
    t7 = (v5020 & v5022)
    t8 = (v5033 & v5022)
    t9 = (v5048 >> 0x24)
   t10 = zext<?>(v5065)
   t11 = (v5066 << 0x24)
   t12 = (v5074 | v5041)
   t13 = (v5117 - v5081)
   t14 = (v5142 - v5081)
   t15 = (v5971 - v5964)
   t16 = (v6021 + v5973)
   t17 = (v6283 - v6285)
   t18 = (v6287 + v5964)
   t19 = (v6295 - v5935)
   t20 = (v6329 + v6325)
   t21 = (v6353 + v6345)
   t22 = (v6371 + v6379)
   t23 = (v8066 * v8068)
   t24 = (v8070 + v8076)
   t25 = (v8062 + v8088)
   t26 = (v8076 - v8088)
   t27 = (v8100 + v8068)
   t28 = (v8215 * v8068)
   t29 = (v8217 + v8100)
   t30 = (v8092 + v8211)
   t31 = (v8221 - v8211)
   t32 = (v8312 & v8314)
   t33 = (v8366 & v8314)
   t34 = (v8364 + v8375)
   t35 = (v8310 >> 0x24)
   t36 = concat(0x0, (((~(v8401) & ~(v8405)) == 1) ? 0x1 : 0x0))
   t37 = (v8377 & v8314)
   t38 = zext<?>(v8424)
   t39 = (v8522 << 0x24)
   t40 = (v8524 | v8409)
   t41 = (v8538 * v8531)
   t42 = (v8544 * v8531)
   t43 = (v8546 + v3592)
   t44 = (v8594 + v8540)
   t45 = (v8846 * v8848)
   t46 = (v8850 + v8826)
   t47 = (v8826 + v8848)
   t48 = (v9009 - v8904)
   t49 = (v8874 + v9029)
   t50 = (v8894 - v9029)
   t51 = (v9047 * v8884)
   t52 = (v9049 + v8826)
   t53 = (v9069 - v8904)
   t54 = (v9163 * v9165)
   t55 = (v9175 * v9171)
   t56 = (v9177 + v9167)
   t57 = (v9189 * v9165)
   t58 = (v9171 * v9161)
   t59 = (v9195 + v9191)
   t60 = concat(extract<63:8>(v8904), 0x1)
   t61 = concat(extract<63:8>(v9029), 0x1)
   t62 = (v10258 * v10260)
   t63 = (v12690 * v12692)
   t64 = (v12694 + v12668)
   t65 = (v12692 + v12668)
   t66 = (v12799 - v12817)
   t67 = (v12807 - v12817)
   t68 = (v12859 + v12851)
   t69 = (v12869 + v12843)
   t70 = (v12791 - v12843)
   t71 = (v13158 * v13154)
   t72 = (v13463 & v13465)
   t73 = (v13744 - v13742)
   t74 = (v13746 & v13465)
   t75 = (v13761 >> 0x24)
   t76 = zext<?>(v13770)
   t77 = (v13779 + v13156)
   t78 = (v13787 + 0x1)
   t79 = (v13795 & v13465)
   t80 = concat(0x0, (((~(v13818) & ~(v13822)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v13834)
   t82 = (v13835 << 0x24)
   t83 = (v13802 - v13156)
   t84 = (v13850 + v13843)
   t85 = (v13858 * v13154)
   t86 = (v13870 * v13190)
   t87 = (v14461 & v14459)
   t88 = (0xc8 + v14403)
   t89 = (v14470 & v14459)
   t90 = (v14403 >> 0x21)
   t91 = zext<?>(v14505)
   t92 = (v14506 << 0x21)
   t93 = (v14531 - v14401)
   t94 = (v14533 + v14472)
   t95 = (v14541 + v14514)
   t96 = (v14591 - v14401)
   t97 = (v14523 + v14593)
   t98 = (v14420 + v14401)
   t99 = (v14593 - v14669)
  t100 = (v14684 + v14676)
  t101 = (v14703 - v14401)
  t102 = (v14705 - v14696)
  t103 = (v14721 + v14713)
  t104 = (v14742 + v14740)
  t105 = (v14744 + v14733)
  t106 = (v14760 >> 0x3f)
  t107 = (v14752 >> 0x3f)
  t108 = zext<?>(v14776)
  t109 = concat(extract<63:8>(v14777), (extract<7:0>(v14762) ^ extract<7:0>(v14769)))
  t110 = concat(extract<63:8>(v14777), ((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)))
  t111 = concat(extract<63:8>(v14777), (((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762)))
  t112 = (v14802 ^ v14800)
  t113 = (v14804 * v14800)
  t114 = (v14815 >> 0x3c)
  t115 = (v14824 >> 0x20)
  t116 = (v14826 >> (zext<64>(extract<7:0>(v14817)) & 0x3f))
  t117 = (v14833 ^ v14811)
  t118 = (v14860 ^ v14858)
  t119 = (v14862 * v14858)
  t120 = (v14873 >> 0x3c)
  t121 = (v14882 >> 0x20)
  t122 = (v14884 >> (zext<64>(extract<7:0>(v14875)) & 0x3f))
  t123 = (v14840 * v14800)
  t124 = (v14891 ^ v14869)
  t125 = (v14902 * v14858)
  t126 = (v14909 ^ v14898)
  t127 = (v14922 ^ v14920)
  t128 = (v14935 * v14920)
  t129 = (v14946 >> 0x3c)
  t130 = (v14955 >> 0x20)
  t131 = (v14957 >> (zext<64>(extract<7:0>(v14948)) & 0x3f))
  t132 = (v14971 ^ v14913)
  t133 = (v14964 ^ v14942)
  t134 = (v14980 * v14920)
  t135 = (v14987 ^ v14898)
  t136 = (v14998 ^ v14991)
  t137 = (v15000 | v14973)
  t138 = (v14740 ^ v15014)
  t139 = (v15016 * v15014)
  t140 = (v15027 >> 0x3c)
  t141 = (v15036 >> 0x20)
  t142 = (v15038 >> (zext<64>(extract<7:0>(v15029)) & 0x3f))
  t143 = (v15045 ^ v15023)
  t144 = (v15052 * v15014)
  t145 = (v15059 ^ v14898)
  t146 = (v15070 ^ v15063)
  t147 = (v15072 | v15007)
  t148 = concat(extract<63:8>(v14777), ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762))))
  t149 = concat(extract<63:8>(v15007), ((v15092 == 0) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v15007), (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762)))))
  t151 = zext<?>(v15105)
  t152 = concat(extract<63:8>(v15106), (extract<7:0>(v14769) ^ (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762))))))
  t153 = concat(extract<63:8>(v15106), ((extract<7:0>(v14769) ^ (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762))))) & extract<7:0>(v14769)))
  t154 = concat(extract<63:8>(v15106), (((extract<7:0>(v14769) ^ (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762))))) & extract<7:0>(v14769)) ^ (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762))))))
  t155 = zext<?>(v15156)
  t156 = (v14723 * v15157)
  t157 = (v15140 + v15170)
  t158 = (v14669 + v15224)
  t159 = (v15391 - v15348)
  t160 = (v15393 + v15384)
  t161 = (v15401 - v15514)
  t162 = (v15374 * v15622)
  t163 = (v15614 + v15624)
  t164 = (v15753 * v15622)
  t165 = (v15795 + v15805)
  t166 = (v15898 * v15803)
  t167 = (v15922 + v15930)
  t168 = (v16029 + v16021)
  t169 = (v16184 * v14740)
  t170 = (v16197 ^ v16195)
  t171 = (v16201 * v16195)
  t172 = (v16212 >> 0x3c)
  t173 = (v16221 >> 0x20)
  t174 = (v16223 >> (zext<64>(extract<7:0>(v16214)) & 0x3f))
  t175 = (v16239 ^ v16237)
  t176 = (v16241 * v16237)
  t177 = (v16252 >> 0x3c)
  t178 = (v16261 >> 0x20)
  t179 = (v16263 >> (zext<64>(extract<7:0>(v16254)) & 0x3f))
  t180 = (v16230 ^ v16208)
  t181 = (v16277 * v16195)
  t182 = (v16270 ^ v16248)
  t183 = (v16288 * v16237)
  t184 = (v16301 ^ v16299)
  t185 = (v16303 * v16299)
  t186 = (v16314 >> 0x3c)
  t187 = (v16323 >> 0x20)
  t188 = (v16325 >> (zext<64>(extract<7:0>(v16316)) & 0x3f))
  t189 = (v16332 ^ v16310)
  t190 = (v16339 * v16299)
  t191 = (v16346 ^ v16295)
  t192 = (v16359 ^ v16357)
  t193 = (v16372 * v16357)
  t194 = (v16383 >> 0x3c)
  t195 = (v16392 >> 0x20)
  t196 = (v16394 >> (zext<64>(extract<7:0>(v16385)) & 0x3f))
  t197 = (v16408 ^ v16350)
  t198 = (v16401 ^ v16379)
  t199 = (v16417 * v16357)
  t200 = (v16424 ^ v16295)
  t201 = (v16435 ^ v16428)
  t202 = (v16284 ^ v16295)
  t203 = (v16462 + v16444)
  t204 = (v16437 | v16410)
  t205 = concat(0x0, ((v16484 == 1) ? 0x1 : 0x0))
  t206 = (v16490 ^ v16488)
  t207 = (v16492 * v16488)
  t208 = (v16503 >> 0x3c)
  t209 = (v16512 >> 0x20)
  t210 = (v16514 >> (zext<64>(extract<7:0>(v16505)) & 0x3f))
  t211 = (v16521 ^ v16499)
  t212 = (v16528 * v16488)
  t213 = (v16535 ^ v16295)
  t214 = concat(0x0, ((v16554 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v16661)
  t216 = (v16464 * v16669)
  t217 = (v16895 - v16869)
  t218 = (v17112 - v17104)
  t219 = (v17124 ^ v17122)
  t220 = (v17126 * v17122)
  t221 = (v17137 >> 0x3c)
  t222 = (v17146 >> 0x20)
  t223 = (v17148 >> (zext<64>(extract<7:0>(v17139)) & 0x3f))
  t224 = (v17162 + v17114)
  t225 = (v17155 ^ v17133)
  t226 = (v17172 * v17122)
  t227 = (v17185 ^ v17183)
  t228 = (v17187 * v17183)
  t229 = (v17198 >> 0x3c)
  t230 = (v17207 >> 0x20)
  t231 = (v17209 >> (zext<64>(extract<7:0>(v17200)) & 0x3f))
  t232 = (v17216 ^ v17194)
  t233 = (v17223 * v17183)
  t234 = (v17179 ^ v17230)
  t235 = (v17241 ^ v17234)
  t236 = (v17252 ^ v17250)
  t237 = (v17254 * v17250)
  t238 = (v17265 >> 0x3c)
  t239 = (v17274 >> 0x20)
  t240 = (v17276 >> (zext<64>(extract<7:0>(v17267)) & 0x3f))
  t241 = (v17283 ^ v17261)
  t242 = (v17290 * v17250)
  t243 = (v17297 ^ v17230)
  t244 = (v17308 ^ v17301)
  t245 = (v16597 ^ v17317)
  t246 = (v17319 * v17317)
  t247 = (v17330 >> 0x3c)
  t248 = (v17339 >> 0x20)
  t249 = (v17341 >> (zext<64>(extract<7:0>(v17332)) & 0x3f))
  t250 = (v17310 | v17243)
  t251 = (v17348 ^ v17326)
  t252 = (v17362 * v17317)
  t253 = (v17369 ^ v17230)
  t254 = (v17380 ^ v17373)
  t255 = (v17382 | v17355)
  t256 = concat(0x0, ((v17398 == 0) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v17432), 0x0)
  t258 = (v17443 - v17404)
  t259 = (v17472 - v17470)
  t260 = (v17441 - v17486)
  t261 = (v17504 ^ v17502)
  t262 = (v17506 * v17502)
  t263 = (v17517 >> 0x3c)
  t264 = (v17526 >> 0x20)
  t265 = (v17528 >> (zext<64>(extract<7:0>(v17519)) & 0x3f))
  t266 = (v17544 ^ v17542)
  t267 = (v17546 * v17542)
  t268 = (v17557 >> 0x3c)
  t269 = (v17566 >> 0x20)
  t270 = (v17568 >> (zext<64>(extract<7:0>(v17559)) & 0x3f))
  t271 = (v17535 ^ v17513)
  t272 = (v17582 * v17502)
  t273 = (v17575 ^ v17553)
  t274 = (v17593 * v17542)
  t275 = (v17589 ^ v17600)
  t276 = (v17611 ^ v17604)
  t277 = (v17622 ^ v17620)
  t278 = (v17624 * v17620)
  t279 = (v17635 >> 0x3c)
  t280 = (v17644 >> 0x20)
  t281 = (v17646 >> (zext<64>(extract<7:0>(v17637)) & 0x3f))
  t282 = (v17653 ^ v17631)
  t283 = (v17660 * v17620)
  t284 = (v17667 ^ v17600)
  t285 = (v17678 ^ v17671)
  t286 = (v17689 ^ v17687)
  t287 = (v17702 * v17687)
  t288 = (v17713 >> 0x3c)
  t289 = (v17722 >> 0x20)
  t290 = (v17724 >> (zext<64>(extract<7:0>(v17715)) & 0x3f))
  t291 = (v17680 | v17613)
  t292 = (v17731 ^ v17709)
  t293 = (v17745 * v17687)
  t294 = (v17752 ^ v17600)
  t295 = (v17763 ^ v17756)
  t296 = (v17765 | v17738)
  t297 = concat(0x0, ((v17825 == 1) ? 0x1 : 0x0))
  t298 = (v17884 ^ v17882)
  t299 = (v17886 * v17882)
  t300 = (v17897 >> 0x3c)
  t301 = (v17906 >> 0x20)
  t302 = (v17908 >> (zext<64>(extract<7:0>(v17899)) & 0x3f))
  t303 = (v17915 ^ v17893)
  t304 = (v17946 * v17882)
  t305 = (v17953 ^ v17600)
  t306 = (v17975 - v17404)
  t307 = (v18009 + v18001)
  t308 = (v17404 + v16556)
  t309 = (v18443 + v18424)
  t310 = (v18445 & v18434)
  t311 = zext<?>(v18493)
  t312 = (v18494 << 0x21)
  t313 = (v18502 | v18453)
  t314 = (v18516 * v18509)
  t315 = -(v18585)
  t316 = (v18601 * v16625)
  t317 = (v18603 - v18585)
  t318 = zext<?>(v18693)
  t319 = zext<?>(v18698)
  t320 = (v18706 >> 0x1d)
  t321 = concat(0x0, (((~(v18724) & ~(v18728)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v18732)
  t323 = (v18741 << 0x1d)
  t324 = (v18699 | v18743)
  t325 = (v18757 >> 0x3a)
  t326 = concat(extract<63:8>(v18733), ((v18771 == 1) ? 0x1 : 0x0))
  t327 = concat(0x0, ((((~(v18724) & ~(v18728)) == 1) ? 0x1 : 0x0) & ((v18771 == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, (((((~(v18724) & ~(v18728)) == 1) ? 0x1 : 0x0) & ((v18771 == 1) ? 0x1 : 0x0)) + extract<7:0>(v18759)))
  t329 = zext<?>(v18791)
  t330 = (v18792 << 0x3a)
  t331 = (v18750 & v18801)
  t332 = (v18803 | v18794)
  t333 = (v18817 * v18819)
  t334 = (v18825 * v18821)
  t335 = (v18831 * v18821)
  t336 = (v18827 + v18810)
  t337 = (v18833 - v18810)
  t338 = (v18845 + v18691)
  t339 = (0x1 + v18691)
  t340 = (v18691 >> 0x26)
  t341 = (v18907 & v18916)
  t342 = zext<?>(v18933)
  t343 = (v18934 << 0x26)
  t344 = (v18942 | v18918)
  t345 = (v18956 * v18949)
  t346 = (v18958 + v18845)
  t347 = zext<?>(v19043)
  t348 = zext<?>(v19051)
  t349 = zext<?>(v19075)
  t350 = (v19108 >> 0x1d)
  t351 = zext<?>(v19117)
  t352 = zext<?>(v19120)
  t353 = concat(0x0, (((~(v19137) & ~(v19141)) == 1) ? 0x1 : 0x0))
  t354 = concat(0x0, (((~(v19154) & ~(v19158)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v19162)
  t356 = zext<?>(v19173)
  t357 = zext<?>(v19181)
  t358 = zext<?>(v19190)
  t359 = zext<?>(v19199)
  t360 = (v19191 << 0x1d)
  t361 = (v19221 >> 0x3a)
  t362 = concat(0x0, extract<7:0>(v19223))
  t363 = concat(0x0, (((~(v19248) & ~(v19252)) == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v19256)
  t365 = concat(extract<63:8>(v19257), ((v19270 == 1) ? 0x1 : 0x0))
  t366 = concat(0x0, ((((~(v19137) & ~(v19141)) == 1) ? 0x1 : 0x0) & ((v19270 == 1) ? 0x1 : 0x0)))
  t367 = concat(0x0, (((((~(v19137) & ~(v19141)) == 1) ? 0x1 : 0x0) & ((v19270 == 1) ? 0x1 : 0x0)) | (((~(v19248) & ~(v19252)) == 1) ? 0x1 : 0x0)))
  t368 = concat(extract<63:8>(v19174), (((~(v19290) & ~(v19294)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v19298)
  t370 = zext<?>(v19307)
  t371 = concat(extract<63:8>(v19200), ((v19321 == 1) ? 0x1 : 0x0))
  t372 = concat(0x0, (extract<7:0>(v19223) + (((((~(v19137) & ~(v19141)) == 1) ? 0x1 : 0x0) & ((v19270 == 1) ? 0x1 : 0x0)) | (((~(v19248) & ~(v19252)) == 1) ? 0x1 : 0x0))))
  t373 = concat(0x0, ((((~(v19154) & ~(v19158)) == 1) ? 0x1 : 0x0) & ((v19321 == 1) ? 0x1 : 0x0)))
  t374 = concat(0x0, (((((~(v19154) & ~(v19158)) == 1) ? 0x1 : 0x0) & ((v19321 == 1) ? 0x1 : 0x0)) | (((~(v19290) & ~(v19294)) == 1) ? 0x1 : 0x0)))
  t375 = concat(0x0, ((((((~(v19154) & ~(v19158)) == 1) ? 0x1 : 0x0) & ((v19321 == 1) ? 0x1 : 0x0)) | (((~(v19290) & ~(v19294)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19223)))
  t376 = concat(0x0, ((extract<7:0>(v19223) + (((((~(v19137) & ~(v19141)) == 1) ? 0x1 : 0x0) & ((v19270 == 1) ? 0x1 : 0x0)) | (((~(v19248) & ~(v19252)) == 1) ? 0x1 : 0x0))) - ((((((~(v19154) & ~(v19158)) == 1) ? 0x1 : 0x0) & ((v19321 == 1) ? 0x1 : 0x0)) | (((~(v19290) & ~(v19294)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19223))))
  t377 = (v19214 & v19371)
  t378 = zext<?>(v19381)
  t379 = (v19382 << 0x3a)
  t380 = (v19373 | v19384)
  t381 = (v19398 * v18819)
  t382 = (v19406 * v19402)
  t383 = (v19412 * v19402)
  t384 = (v19408 + v19391)
  t385 = (v19414 - v19391)
  t386 = (v19449 * v19451)
  t387 = (v19453 + v19426)
  t388 = (v19445 + v19426)
  t389 = (v19487 + v19479)
  t390 = (v19497 * v19451)
  t391 = (v19426 + v19451)
  t392 = (v19499 + v19426)
  t393 = (v19677 * v19673)
  t394 = (v19691 + v19673)
  t395 = (v19783 - v19790)
  t396 = (v19800 + v19792)
  t397 = (v19814 - v19790)
  t398 = (v19962 * v19675)
  t399 = (0xfffffffffffea41a + (v20506 + v20508))
  t400 = (v20676 * v20678)
  t401 = (v20785 - v20787)
  t402 = (v20809 - v20801)
  t403 = (v20819 + v20811)
  t404 = (v20841 - v20833)
  t405 = (v20857 - v20855)
  t406 = (v20879 - v20871)
  t407 = (v20895 - v20833)
  t408 = (v20931 + v20929)
  t409 = (v20833 + v16556)
  t410 = (v20973 + v20965)
  t411 = (v21008 * v21010)
  t412 = (v21016 * v21010)
  t413 = (v21022 + v21018)
  t414 = (v21036 + v20506)
  t415 = (v21058 + v21050)
  t416 = (v20506 + v21072)
  t417 = (v21100 + v21092)
  t418 = (v21012 + v15292)
  t419 = (v21154 + v20510)
  t420 = (v21170 + v21162)
  t421 = extract<63:56>(v2048)
  t422 = extract<55:48>(v2048)
  t423 = extract<47:40>(v2048)
  t424 = extract<39:32>(v2048)
  t425 = extract<31:24>(v2048)
  t426 = extract<23:16>(v2048)
  t427 = extract<15:8>(v2048)
  t428 = extract<63:56>(v2050)
  t429 = extract<55:48>(v2050)
  t430 = extract<47:40>(v2050)
  t431 = extract<39:32>(v2050)
  t432 = extract<31:24>(v2050)
  t433 = extract<23:16>(v2050)
  t434 = extract<15:8>(v2050)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2058)
  t443 = extract<55:48>(v2058)
  t444 = extract<47:40>(v2058)
  t445 = extract<39:32>(v2058)
  t446 = extract<31:24>(v2058)
  t447 = extract<23:16>(v2058)
  t448 = extract<15:8>(v2058)
  t449 = extract<63:56>(v2056)
  t450 = extract<55:48>(v2056)
  t451 = extract<47:40>(v2056)
  t452 = extract<39:32>(v2056)
  t453 = extract<31:24>(v2056)
  t454 = extract<23:16>(v2056)
  t455 = extract<15:8>(v2056)
  t456 = extract<63:56>(v2051)
  t457 = extract<55:48>(v2051)
  t458 = extract<47:40>(v2051)
  t459 = extract<39:32>(v2051)
  t460 = extract<31:24>(v2051)
  t461 = extract<23:16>(v2051)
  t462 = extract<15:8>(v2051)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2055)
  t471 = extract<55:48>(v2055)
  t472 = extract<47:40>(v2055)
  t473 = extract<39:32>(v2055)
  t474 = extract<31:24>(v2055)
  t475 = extract<23:16>(v2055)
  t476 = extract<15:8>(v2055)
  t477 = extract<63:56>(v2057)
  t478 = extract<55:48>(v2057)
  t479 = extract<47:40>(v2057)
  t480 = extract<39:32>(v2057)
  t481 = extract<31:24>(v2057)
  t482 = extract<23:16>(v2057)
  t483 = extract<15:8>(v2057)
  t484 = extract<63:56>(v2403)
  t485 = extract<55:48>(v2403)
  t486 = extract<47:40>(v2403)
  t487 = extract<39:32>(v2403)
  t488 = extract<31:24>(v2403)
  t489 = extract<23:16>(v2403)
  t490 = extract<15:8>(v2403)
  t491 = extract<63:56>(v2059)
  t492 = extract<55:48>(v2059)
  t493 = extract<47:40>(v2059)
  t494 = extract<39:32>(v2059)
  t495 = extract<31:24>(v2059)
  t496 = extract<23:16>(v2059)
  t497 = extract<15:8>(v2059)
  t498 = extract<63:56>(v2049)
  t499 = extract<55:48>(v2049)
  t500 = extract<47:40>(v2049)
  t501 = extract<39:32>(v2049)
  t502 = extract<31:24>(v2049)
  t503 = extract<23:16>(v2049)
  t504 = extract<15:8>(v2049)
  t505 = extract<63:56>(v3392)
  t506 = extract<55:48>(v3392)
  t507 = extract<47:40>(v3392)
  t508 = extract<39:32>(v3392)
  t509 = extract<31:24>(v3392)
  t510 = extract<23:16>(v3392)
  t511 = extract<15:8>(v3392)
  t512 = extract<63:56>(v3388)
  t513 = extract<55:48>(v3388)
  t514 = extract<47:40>(v3388)
  t515 = extract<39:32>(v3388)
  t516 = extract<31:24>(v3388)
  t517 = extract<23:16>(v3388)
  t518 = extract<15:8>(v3388)
  t519 = extract<63:56>(v3566)
  t520 = extract<55:48>(v3566)
  t521 = extract<47:40>(v3566)
  t522 = extract<39:32>(v3566)
  t523 = extract<31:24>(v3566)
  t524 = extract<23:16>(v3566)
  t525 = extract<15:8>(v3566)
  t526 = extract<63:56>(v3579)
  t527 = extract<55:48>(v3579)
  t528 = extract<47:40>(v3579)
  t529 = extract<39:32>(v3579)
  t530 = extract<31:24>(v3579)
  t531 = extract<23:16>(v3579)
  t532 = extract<15:8>(v3579)
  t533 = extract<63:56>(v3605)
  t534 = extract<55:48>(v3605)
  t535 = extract<47:40>(v3605)
  t536 = extract<39:32>(v3605)
  t537 = extract<31:24>(v3605)
  t538 = extract<23:16>(v3605)
  t539 = extract<15:8>(v3605)
  t540 = extract<63:56>(v3618)
  t541 = extract<55:48>(v3618)
  t542 = extract<47:40>(v3618)
  t543 = extract<39:32>(v3618)
  t544 = extract<31:24>(v3618)
  t545 = extract<23:16>(v3618)
  t546 = extract<15:8>(v3618)
  t547 = extract<63:56>(v3646)
  t548 = extract<55:48>(v3646)
  t549 = extract<47:40>(v3646)
  t550 = extract<39:32>(v3646)
  t551 = extract<31:24>(v3646)
  t552 = extract<23:16>(v3646)
  t553 = extract<15:8>(v3646)
  t554 = extract<63:56>(v3659)
  t555 = extract<55:48>(v3659)
  t556 = extract<47:40>(v3659)
  t557 = extract<39:32>(v3659)
  t558 = extract<31:24>(v3659)
  t559 = extract<23:16>(v3659)
  t560 = extract<15:8>(v3659)
  t561 = extract<63:56>(v3672)
  t562 = extract<55:48>(v3672)
  t563 = extract<47:40>(v3672)
  t564 = extract<39:32>(v3672)
  t565 = extract<31:24>(v3672)
  t566 = extract<23:16>(v3672)
  t567 = extract<15:8>(v3672)
  t568 = extract<63:56>(v3685)
  t569 = extract<55:48>(v3685)
  t570 = extract<47:40>(v3685)
  t571 = extract<39:32>(v3685)
  t572 = extract<31:24>(v3685)
  t573 = extract<23:16>(v3685)
  t574 = extract<15:8>(v3685)
  t575 = extract<31:0>(v5050)
  t576 = extract<63:56>(v8260)
  t577 = extract<55:48>(v8260)
  t578 = extract<47:40>(v8260)
  t579 = extract<39:32>(v8260)
  t580 = extract<31:24>(v8260)
  t581 = extract<23:16>(v8260)
  t582 = extract<15:8>(v8260)
  t583 = extract<63:56>(v8295)
  t584 = extract<55:48>(v8295)
  t585 = extract<47:40>(v8295)
  t586 = extract<39:32>(v8295)
  t587 = extract<31:24>(v8295)
  t588 = extract<23:16>(v8295)
  t589 = extract<15:8>(v8295)
  t590 = (v8316 - v8368)
  t591 = (v8409 - v8375)
  t592 = ((extract<31:0>(v8407) + extract<31:0>(v8385)) + zext<?>(v8418))
  t593 = extract<63:56>(v8598)
  t594 = extract<55:48>(v8598)
  t595 = extract<47:40>(v8598)
  t596 = extract<39:32>(v8598)
  t597 = extract<31:24>(v8598)
  t598 = extract<23:16>(v8598)
  t599 = extract<15:8>(v8598)
  t600 = extract<63:56>(v8686)
  t601 = extract<55:48>(v8686)
  t602 = extract<47:40>(v8686)
  t603 = extract<39:32>(v8686)
  t604 = extract<31:24>(v8686)
  t605 = extract<23:16>(v8686)
  t606 = extract<15:8>(v8686)
  t607 = extract<63:56>(v9119)
  t608 = extract<55:48>(v9119)
  t609 = extract<47:40>(v9119)
  t610 = extract<39:32>(v9119)
  t611 = extract<31:24>(v9119)
  t612 = extract<23:16>(v9119)
  t613 = extract<15:8>(v9119)
  t614 = extract<63:56>(v9211)
  t615 = extract<55:48>(v9211)
  t616 = extract<47:40>(v9211)
  t617 = extract<39:32>(v9211)
  t618 = extract<31:24>(v9211)
  t619 = extract<23:16>(v9211)
  t620 = extract<15:8>(v9211)
  t621 = extract<63:56>(v10340)
  t622 = extract<55:48>(v10340)
  t623 = extract<47:40>(v10340)
  t624 = extract<39:32>(v10340)
  t625 = extract<31:24>(v10340)
  t626 = extract<23:16>(v10340)
  t627 = extract<15:8>(v10340)
  t628 = extract<63:56>(v11789)
  t629 = extract<55:48>(v11789)
  t630 = extract<47:40>(v11789)
  t631 = extract<39:32>(v11789)
  t632 = extract<31:24>(v11789)
  t633 = extract<23:16>(v11789)
  t634 = extract<15:8>(v11789)
  t635 = extract<63:56>(v11816)
  t636 = extract<55:48>(v11816)
  t637 = extract<47:40>(v11816)
  t638 = extract<39:32>(v11816)
  t639 = extract<31:24>(v11816)
  t640 = extract<23:16>(v11816)
  t641 = extract<15:8>(v11816)
  t642 = extract<63:56>(v13523)
  t643 = extract<55:48>(v13523)
  t644 = extract<47:40>(v13523)
  t645 = extract<39:32>(v13523)
  t646 = extract<31:24>(v13523)
  t647 = extract<23:16>(v13523)
  t648 = extract<15:8>(v13523)
  t649 = extract<63:56>(v13536)
  t650 = extract<55:48>(v13536)
  t651 = extract<47:40>(v13536)
  t652 = extract<39:32>(v13536)
  t653 = extract<31:24>(v13536)
  t654 = extract<23:16>(v13536)
  t655 = extract<15:8>(v13536)
  t656 = extract<63:56>(v13549)
  t657 = extract<55:48>(v13549)
  t658 = extract<47:40>(v13549)
  t659 = extract<39:32>(v13549)
  t660 = extract<31:24>(v13549)
  t661 = extract<23:16>(v13549)
  t662 = extract<15:8>(v13549)
  t663 = extract<63:56>(v13562)
  t664 = extract<55:48>(v13562)
  t665 = extract<47:40>(v13562)
  t666 = extract<39:32>(v13562)
  t667 = extract<31:24>(v13562)
  t668 = extract<23:16>(v13562)
  t669 = extract<15:8>(v13562)
  t670 = extract<63:56>(v13575)
  t671 = extract<55:48>(v13575)
  t672 = extract<47:40>(v13575)
  t673 = extract<39:32>(v13575)
  t674 = extract<31:24>(v13575)
  t675 = extract<23:16>(v13575)
  t676 = extract<15:8>(v13575)
  t677 = extract<63:56>(v13588)
  t678 = extract<55:48>(v13588)
  t679 = extract<47:40>(v13588)
  t680 = extract<39:32>(v13588)
  t681 = extract<31:24>(v13588)
  t682 = extract<23:16>(v13588)
  t683 = extract<15:8>(v13588)
  t684 = extract<63:56>(v13614)
  t685 = extract<55:48>(v13614)
  t686 = extract<47:40>(v13614)
  t687 = extract<39:32>(v13614)
  t688 = extract<31:24>(v13614)
  t689 = extract<23:16>(v13614)
  t690 = extract<15:8>(v13614)
  t691 = extract<63:56>(v12911)
  t692 = extract<55:48>(v12911)
  t693 = extract<47:40>(v12911)
  t694 = extract<39:32>(v12911)
  t695 = extract<31:24>(v12911)
  t696 = extract<23:16>(v12911)
  t697 = extract<15:8>(v12911)
  t698 = (extract<31:0>(v13763) - 0x1)
  t699 = (v13467 - v13754)
  t700 = (v13802 - v13754)
  t701 = ((extract<31:0>(v13824) + v13770) + zext<?>(v13828))
  t702 = extract<63:56>(v13920)
  t703 = extract<55:48>(v13920)
  t704 = extract<47:40>(v13920)
  t705 = extract<39:32>(v13920)
  t706 = extract<31:24>(v13920)
  t707 = extract<23:16>(v13920)
  t708 = extract<15:8>(v13920)
  t709 = extract<63:56>(v14374)
  t710 = extract<55:48>(v14374)
  t711 = extract<47:40>(v14374)
  t712 = extract<39:32>(v14374)
  t713 = extract<31:24>(v14374)
  t714 = extract<23:16>(v14374)
  t715 = extract<15:8>(v14374)
  t716 = extract<63:56>(v14403)
  t717 = extract<55:48>(v14403)
  t718 = extract<47:40>(v14403)
  t719 = extract<39:32>(v14403)
  t720 = extract<31:24>(v14403)
  t721 = extract<23:16>(v14403)
  t722 = extract<15:8>(v14403)
  t723 = extract<63:56>(v14479)
  t724 = extract<55:48>(v14479)
  t725 = extract<47:40>(v14479)
  t726 = extract<39:32>(v14479)
  t727 = extract<31:24>(v14479)
  t728 = extract<23:16>(v14479)
  t729 = extract<15:8>(v14479)
  t730 = (v14472 - v14463)
  t731 = (extract<31:0>(v14479) + zext<?>(v14499))
  t732 = extract<63:56>(v14401)
  t733 = extract<55:48>(v14401)
  t734 = extract<47:40>(v14401)
  t735 = extract<39:32>(v14401)
  t736 = extract<31:24>(v14401)
  t737 = extract<23:16>(v14401)
  t738 = extract<15:8>(v14401)
  t739 = extract<63:56>(v14648)
  t740 = extract<55:48>(v14648)
  t741 = extract<47:40>(v14648)
  t742 = extract<39:32>(v14648)
  t743 = extract<31:24>(v14648)
  t744 = extract<23:16>(v14648)
  t745 = extract<15:8>(v14648)
  t746 = extract<31:0>(v14762)
  t747 = extract<63:56>(v14740)
  t748 = extract<55:48>(v14740)
  t749 = extract<47:40>(v14740)
  t750 = extract<39:32>(v14740)
  t751 = extract<31:24>(v14740)
  t752 = extract<23:16>(v14740)
  t753 = extract<15:8>(v14740)
  t754 = extract<31:0>(v14769)
  t755 = (((extract<7:0>(v14769) ^ (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762))))) & extract<7:0>(v14769)) ^ (((v15092 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14762) ^ extract<7:0>(v14769)) & extract<7:0>(v14769)) ^ extract<7:0>(v14762)))))
  t756 = zext<?>(v15155)
  t757 = extract<63:56>(v15157)
  t758 = extract<55:48>(v15157)
  t759 = extract<47:40>(v15157)
  t760 = extract<39:32>(v15157)
  t761 = extract<31:24>(v15156)
  t762 = extract<23:16>(v15156)
  t763 = extract<15:8>(v15156)
  t764 = extract<63:56>(v15262)
  t765 = extract<55:48>(v15262)
  t766 = extract<47:40>(v15262)
  t767 = extract<39:32>(v15262)
  t768 = extract<31:24>(v15262)
  t769 = extract<23:16>(v15262)
  t770 = extract<15:8>(v15262)
  t771 = extract<63:56>(v15540)
  t772 = extract<55:48>(v15540)
  t773 = extract<47:40>(v15540)
  t774 = extract<39:32>(v15540)
  t775 = extract<31:24>(v15540)
  t776 = extract<23:16>(v15540)
  t777 = extract<15:8>(v15540)
  t778 = extract<63:56>(v16199)
  t779 = extract<55:48>(v16199)
  t780 = extract<47:40>(v16199)
  t781 = extract<39:32>(v16199)
  t782 = extract<31:24>(v16199)
  t783 = extract<23:16>(v16199)
  t784 = extract<15:8>(v16199)
  t785 = extract<63:56>(v16444)
  t786 = extract<55:48>(v16444)
  t787 = extract<47:40>(v16444)
  t788 = extract<39:32>(v16444)
  t789 = extract<31:24>(v16444)
  t790 = extract<23:16>(v16444)
  t791 = extract<15:8>(v16444)
  t792 = (v16539 - v16546)
  t793 = extract<63:56>(v16569)
  t794 = extract<55:48>(v16569)
  t795 = extract<47:40>(v16569)
  t796 = extract<39:32>(v16569)
  t797 = extract<31:24>(v16569)
  t798 = extract<23:16>(v16569)
  t799 = extract<15:8>(v16569)
  t800 = extract<63:56>(v16582)
  t801 = extract<55:48>(v16582)
  t802 = extract<47:40>(v16582)
  t803 = extract<39:32>(v16582)
  t804 = extract<31:24>(v16582)
  t805 = extract<23:16>(v16582)
  t806 = extract<15:8>(v16582)
  t807 = extract<63:56>(v16599)
  t808 = extract<55:48>(v16599)
  t809 = extract<47:40>(v16599)
  t810 = extract<39:32>(v16599)
  t811 = extract<31:24>(v16599)
  t812 = extract<23:16>(v16599)
  t813 = extract<15:8>(v16599)
  t814 = extract<63:56>(v16612)
  t815 = extract<55:48>(v16612)
  t816 = extract<47:40>(v16612)
  t817 = extract<39:32>(v16612)
  t818 = extract<31:24>(v16612)
  t819 = extract<23:16>(v16612)
  t820 = extract<15:8>(v16612)
  t821 = extract<63:56>(v16625)
  t822 = extract<55:48>(v16625)
  t823 = extract<47:40>(v16625)
  t824 = extract<39:32>(v16625)
  t825 = extract<31:24>(v16625)
  t826 = extract<23:16>(v16625)
  t827 = extract<15:8>(v16625)
  t828 = extract<63:56>(v16638)
  t829 = extract<55:48>(v16638)
  t830 = extract<47:40>(v16638)
  t831 = extract<39:32>(v16638)
  t832 = extract<31:24>(v16638)
  t833 = extract<23:16>(v16638)
  t834 = extract<15:8>(v16638)
  t835 = (extract<31:0>(v16659) & extract<31:0>(v16486))
  t836 = extract<63:56>(v16662)
  t837 = extract<55:48>(v16662)
  t838 = extract<47:40>(v16662)
  t839 = extract<39:32>(v16662)
  t840 = extract<31:24>(v16661)
  t841 = extract<23:16>(v16661)
  t842 = extract<15:8>(v16661)
  t843 = extract<63:56>(v16595)
  t844 = extract<55:48>(v16595)
  t845 = extract<47:40>(v16595)
  t846 = extract<39:32>(v16595)
  t847 = extract<31:24>(v16595)
  t848 = extract<23:16>(v16595)
  t849 = extract<15:8>(v16595)
  t850 = extract<63:56>(v17957)
  t851 = extract<55:48>(v17957)
  t852 = extract<47:40>(v17957)
  t853 = extract<39:32>(v17957)
  t854 = extract<31:24>(v17957)
  t855 = extract<23:16>(v17957)
  t856 = extract<15:8>(v17957)
  t857 = extract<63:56>(v18096)
  t858 = extract<55:48>(v18096)
  t859 = extract<47:40>(v18096)
  t860 = extract<39:32>(v18096)
  t861 = extract<31:24>(v18096)
  t862 = extract<23:16>(v18096)
  t863 = extract<15:8>(v18096)
  t864 = (v18453 - v18436)
  t865 = ((0x7d1159e6 + extract<31:0>(v14479)) + zext<?>(v18487))
  t866 = extract<63:56>(v18670)
  t867 = extract<55:48>(v18670)
  t868 = extract<47:40>(v18670)
  t869 = extract<39:32>(v18670)
  t870 = extract<31:24>(v18670)
  t871 = extract<23:16>(v18670)
  t872 = extract<15:8>(v18670)
  t873 = extract<31:0>(v18691)
  t874 = (v18693 & 0x1fffffff)
  t875 = -(v18698)
  t876 = (extract<31:0>(v18708) + extract<31:0>(v18730))
  t877 = (v18732 & 0x1fffffff)
  t878 = (((((~(v18724) & ~(v18728)) == 1) ? 0x1 : 0x0) & ((v18771 == 1) ? 0x1 : 0x0)) + extract<7:0>(v18759))
  t879 = zext<?>(v18790)
  t880 = (v18918 - 0x1)
  t881 = (extract<31:0>(v18909) + zext<?>(v18927))
  t882 = extract<63:56>(v19018)
  t883 = extract<55:48>(v19018)
  t884 = extract<47:40>(v19018)
  t885 = extract<39:32>(v19018)
  t886 = extract<31:24>(v19018)
  t887 = extract<23:16>(v19018)
  t888 = extract<15:8>(v19018)
  t889 = extract<31:0>(v19041)
  t890 = (v19051 & 0x1fffffff)
  t891 = extract<31:0>(v19110)
  t892 = -(v19075)
  t893 = (v19117 + extract<31:0>(v19143))
  t894 = (v19162 & 0x1fffffff)
  t895 = (v19162 - v19120)
  t896 = (v19181 - extract<31:0>(v19160))
  t897 = (0x1fffffff & v19190)
  t898 = -(v19173)
  t899 = (extract<31:0>(v19110) + extract<31:0>(v19143))
  t900 = (v19256 & 0x1fffffff)
  t901 = (v19199 - v19173)
  t902 = (v19120 + extract<31:0>(v19160))
  t903 = -(v19298)
  t904 = (v19307 & 0x1fffffff)
  t905 = ((extract<7:0>(v19223) + (((((~(v19137) & ~(v19141)) == 1) ? 0x1 : 0x0) & ((v19270 == 1) ? 0x1 : 0x0)) | (((~(v19248) & ~(v19252)) == 1) ? 0x1 : 0x0))) - ((((((~(v19154) & ~(v19158)) == 1) ? 0x1 : 0x0) & ((v19321 == 1) ? 0x1 : 0x0)) | (((~(v19290) & ~(v19294)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19223)))
  t906 = zext<?>(v19380)
  t907 = extract<63:56>(v19884)
  t908 = extract<55:48>(v19884)
  t909 = extract<47:40>(v19884)
  t910 = extract<39:32>(v19884)
  t911 = extract<31:24>(v19884)
  t912 = extract<23:16>(v19884)
  t913 = extract<15:8>(v19884)
  t914 = extract<63:56>(v19968)
  t915 = extract<55:48>(v19968)
  t916 = extract<47:40>(v19968)
  t917 = extract<39:32>(v19968)
  t918 = extract<31:24>(v19968)
  t919 = extract<23:16>(v19968)
  t920 = extract<15:8>(v19968)
  t921 = extract<63:56>(v20510)
  t922 = extract<55:48>(v20510)
  t923 = extract<47:40>(v20510)
  t924 = extract<39:32>(v20510)
  t925 = extract<31:24>(v20510)
  t926 = extract<23:16>(v20510)
  t927 = extract<15:8>(v20510)
  t928 = extract<63:56>(v20551)
  t929 = extract<55:48>(v20551)
  t930 = extract<47:40>(v20551)
  t931 = extract<39:32>(v20551)
  t932 = extract<31:24>(v20551)
  t933 = extract<23:16>(v20551)
  t934 = extract<15:8>(v20551)
  t935 = extract<63:56>(v20564)
  t936 = extract<55:48>(v20564)
  t937 = extract<47:40>(v20564)
  t938 = extract<39:32>(v20564)
  t939 = extract<31:24>(v20564)
  t940 = extract<23:16>(v20564)
  t941 = extract<15:8>(v20564)
  t942 = extract<63:56>(v19602)
  t943 = extract<55:48>(v19602)
  t944 = extract<47:40>(v19602)
  t945 = extract<39:32>(v19602)
  t946 = extract<31:24>(v19602)
  t947 = extract<23:16>(v19602)
  t948 = extract<15:8>(v19602)
  t949 = extract<63:56>(v19864)
  t950 = extract<55:48>(v19864)
  t951 = extract<47:40>(v19864)
  t952 = extract<39:32>(v19864)
  t953 = extract<31:24>(v19864)
  t954 = extract<23:16>(v19864)
  t955 = extract<15:8>(v19864)
  t956 = extract<63:56>(v20731)
  t957 = extract<55:48>(v20731)
  t958 = extract<47:40>(v20731)
  t959 = extract<39:32>(v20731)
  t960 = extract<31:24>(v20731)
  t961 = extract<23:16>(v20731)
  t962 = extract<15:8>(v20731)
  t963 = extract<63:56>(v20989)
  t964 = extract<55:48>(v20989)
  t965 = extract<47:40>(v20989)
  t966 = extract<39:32>(v20989)
  t967 = extract<31:24>(v20989)
  t968 = extract<23:16>(v20989)
  t969 = extract<15:8>(v20989)
  t970 = extract<63:56>(v21218)
  t971 = extract<55:48>(v21218)
  t972 = extract<47:40>(v21218)
  t973 = extract<39:32>(v21218)
  t974 = extract<31:24>(v21218)
  t975 = extract<23:16>(v21218)
  t976 = extract<15:8>(v21218)
  t977 = extract<63:56>(v21226)
  t978 = extract<55:48>(v21226)
  t979 = extract<47:40>(v21226)
  t980 = extract<39:32>(v21226)
  t981 = extract<31:24>(v21226)
  t982 = extract<23:16>(v21226)
  t983 = extract<15:8>(v21226)
  t984 = extract<63:56>(v21258)
  t985 = extract<55:48>(v21258)
  t986 = extract<47:40>(v21258)
  t987 = extract<39:32>(v21258)
  t988 = extract<31:24>(v21258)
  t989 = extract<23:16>(v21258)
  t990 = extract<15:8>(v21258)
  t991 = extract<63:56>(v21256)
  t992 = extract<55:48>(v21256)
  t993 = extract<47:40>(v21256)
  t994 = extract<39:32>(v21256)
  t995 = extract<31:24>(v21256)
  t996 = extract<23:16>(v21256)
  t997 = extract<15:8>(v21256)
  t998 = extract<7:0>(v21404)
  t999 = (0x2 * extract<7:0>(v21404))
  t1000 = (0x3 * extract<7:0>(v21404))
  t1001 = (0x4 * extract<7:0>(v21404))
  t1002 = (0x5 * extract<7:0>(v21404))
  t1003 = (0x6 * extract<7:0>(v21404))
  t1004 = (0x7 * extract<7:0>(v21404))
  t1005 = (0x8 * extract<7:0>(v21404))
  t1006 = (0x9 * extract<7:0>(v21404))
  t1007 = (0xa * extract<7:0>(v21404))
  t1008 = (0xb * extract<7:0>(v21404))
  t1009 = (0xc * extract<7:0>(v21404))
  t1010 = (0xd * extract<7:0>(v21404))
  t1011 = (0xe * extract<7:0>(v21404))
  t1012 = (0xf * extract<7:0>(v21404))
  t1013 = (0x10 * extract<7:0>(v21404))
  t1014 = (0x11 * extract<7:0>(v21404))
  t1015 = (0x12 * extract<7:0>(v21404))
  t1016 = (0x13 * extract<7:0>(v21404))
  t1017 = (0x14 * extract<7:0>(v21404))
  t1018 = (0x15 * extract<7:0>(v21404))
  t1019 = (0x16 * extract<7:0>(v21404))
  t1020 = (0x17 * extract<7:0>(v21404))
  t1021 = (0x18 * extract<7:0>(v21404))
  t1022 = (0x19 * extract<7:0>(v21404))
  t1023 = (0x1a * extract<7:0>(v21404))
  t1024 = (0x1b * extract<7:0>(v21404))
  t1025 = (0x1c * extract<7:0>(v21404))
  t1026 = (0x1d * extract<7:0>(v21404))
  t1027 = (0x1e * extract<7:0>(v21404))
  t1028 = (0x1f * extract<7:0>(v21404))
  t1029 = (0x20 * extract<7:0>(v21404))
  t1030 = (0x21 * extract<7:0>(v21404))
  t1031 = (0x22 * extract<7:0>(v21404))
  t1032 = (0x23 * extract<7:0>(v21404))
  t1033 = (0x24 * extract<7:0>(v21404))
  t1034 = (0x25 * extract<7:0>(v21404))
  t1035 = (0x26 * extract<7:0>(v21404))
  t1036 = (0x27 * extract<7:0>(v21404))
  t1037 = (0x28 * extract<7:0>(v21404))
  t1038 = (0x29 * extract<7:0>(v21404))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429596de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407058fd: mov rbp, rsp
    rbp = v2770;

    // 0x140705945: or rax, rcx
    rax = v2829;

    // 0x14070594f: mov rdi, rcx
    rdi = v2866;

    // 0x140705952: mov r13, rcx
    r13 = v2866;

    // 0x1407059ae: mov r14, rcx
    r14 = v2963;

    // 0x1407059b1: mov r9, rcx
    r9 = v2963;

    // 0x1407059b4: xor r14, r8
    r14 = v2990;

    // 0x1407059bb: mov rcx, r14
    rcx = v3003;

    // 0x1407059c2: mov r10, r14
    r10 = v3003;

    // 0x1407059df: mov r14, r9
    r14 = v2994;

    // 0x1407059e2: xor r14, r8
    r14 = v3050;

    // 0x1407059e9: mov rcx, r14
    rcx = v3061;

    // 0x1407059f0: mov rdx, r14
    rdx = v3061;

    // 0x140705a1b: mov r15, r9
    r15 = v2994;

    // 0x140705a22: xor r15, r14
    r15 = v3117;

    // 0x140705a29: mov rcx, r15
    rcx = v3139;

    // 0x140705a30: mov r10, r15
    r10 = v3139;

    // 0x140705a4e: mov r15, r9
    r15 = v2994;

    // 0x140705a51: xor r15, r14
    r15 = v3186;

    // 0x140705a58: mov rcx, r15
    rcx = v3197;

    // 0x140705a5f: mov r9, r12
    r9 = v2673;

    // 0x140705a62: mov r12, r15
    r12 = v3197;

    // 0x140705a96: mov r14, qword ptr [r9 + 0x198]
    r14 = v2731;

    // 0x140705ab4: mov r10, rcx
    r10 = v3314;

    // 0x140705ade: mov rbx, rdx
    rbx = v3364;

    // 0x140705af5: mov r8, qword ptr [r9 + 0xf8]
    r8 = v2053;

    // 0x140705afc: mov rsi, r13
    rsi = v2870;

    // 0x140705aff: sub rsi, r8
    rsi = t1;

    // 0x140705b0d: mov rdx, rsi
    rdx = v3392;

    // 0x140705b10: sub rdx, rcx
    rdx = t2;

    // 0x140705b1d: add rsi, rdx
    rsi = t3;

    // 0x140705b20: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v2406;

    // 0x140705b39: add rcx, r8
    rcx = t4;

    // 0x140705b3c: add rcx, rsi
    rcx = v3477;

    // 0x140705b3f: sub rcx, rax
    rcx = t5;

    // 0x140705b42: add rax, rdi
    rax = v2859;

    // 0x140705b45: sub rcx, rdi
    rcx = v3493;

    // 0x140705b52: add rdx, rcx
    rdx = t6;

    // 0x140705b59: imul rdx, rbx
    rdx = v3519;

    // 0x140705b64: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x140705b6e: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x140705b79: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x140705b8f: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x140705b97: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x140705ba5: mov rsi, qword ptr [r9 + 0xa8]
    rsi = v2315;

    // 0x140705bac: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x140705bba: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x140705bc8: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x140705bd6: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x140705be4: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x140705c07: mov rcx, r13
    rcx = v2870;

    // 0x140705c3d: sub rax, rcx
    rax = v3795;

    // 0x140705c43: add rdi, rcx
    rdi = v3811;

    // 0x140705c46: imul rax, rbx
    rax = v3803;

    // 0x140705d3e: add rcx, rdx
    rcx = v4240;

    // 0x140705d53: mov r8, rcx
    r8 = v4248;

    // 0x140705eab: mov rax, rsi
    rax = v4851;

    // 0x140705ebb: mov r8, rsi
    r8 = v4870;

    // 0x140705f08: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3605;

    // 0x140705f0c: mov rcx, rdx
    rcx = v5018;

    // 0x140705f19: and rcx, rax
    rcx = t7;

    // 0x140705f1c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2994;

    // 0x140705f20: add rsi, rdx
    rsi = v5018;

    // 0x140705f23: and rsi, rax
    rsi = t8;

    // 0x140705f26: mov rax, rdx
    rax = v5018;

    // 0x140705f29: shr rax, 0x24
    rax = t9;

    // 0x140705f30: adc eax, 0
    rax = t10;

    // 0x140705f33: shl rax, 0x24
    rax = t11;

    // 0x140705f37: or rax, rsi
    rax = t12;

    // 0x140705f3a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2882;

    // 0x140705f51: sub rdx, rax
    rdx = t13;

    // 0x140705f64: sub r11, rax
    r11 = t14;

    // 0x140705f67: sub r11, rdx
    r11 = v5144;

    // 0x140705f6a: imul r11, qword ptr [rbp - 0x20]
    r11 = v5152;

    // 0x140705f6f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3698;

    // 0x140705f9c: mov rdi, r8
    rdi = v5011;

    // 0x140705fa9: mov r8, qword ptr [rbp - 0x28]
    r8 = v3831;

    // 0x140705fb5: mov rdx, r9
    rdx = v5164;

    // 0x140705fbe: mov r10, rdi
    r10 = v5258;

    // 0x140705fc1: mov r14, r9
    r14 = v5164;

    // 0x14070601a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3698;

    // 0x14070604e: mov r10, qword ptr [rbp - 0x68]
    r10 = v5127;

    // 0x140706052: add rax, r10
    rax = v5081;

    // 0x140706089: mov r11, qword ptr [rbp - 0x28]
    r11 = v3831;

    // 0x14070609f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3698;

    // 0x1407060b5: mov r9, rsi
    r9 = v5639;

    // 0x1407060ea: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3278;

    // 0x140706101: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3733;

    // 0x140706110: mov r11, qword ptr [rbp - 0x48]
    r11 = v3314;

    // 0x140706118: sub rcx, rdx
    rcx = v5786;

    // 0x14070611f: add rax, rdx
    rax = v5808;

    // 0x140706122: mov r12, qword ptr [rbp - 0x20]
    r12 = v3366;

    // 0x140706126: imul rcx, r12
    rcx = v5800;

    // 0x140706170: mov rcx, r14
    rcx = v5763;

    // 0x140706176: mov rax, rdi
    rax = v5782;

    // 0x140706196: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3392;

    // 0x14070619a: sub rdx, rbx
    rdx = t15;

    // 0x1407061a7: mov rsi, r9
    rsi = v5663;

    // 0x1407061aa: xor rsi, rax
    rsi = v5981;

    // 0x1407061b1: mov rcx, rsi
    rcx = v5992;

    // 0x1407061b8: mov r13, rsi
    r13 = v5992;

    // 0x1407061cc: add r15, rdx
    r15 = t16;

    // 0x1407061e0: mov rsi, r9
    rsi = v5663;

    // 0x1407061e3: xor rsi, rax
    rsi = v6042;

    // 0x1407061ea: mov rcx, rsi
    rcx = v6053;

    // 0x1407061f1: mov rdi, rsi
    rdi = v6053;

    // 0x14070621c: mov r8, r9
    r8 = v5663;

    // 0x14070621f: xor r8, rdi
    r8 = v6109;

    // 0x140706226: mov rcx, r8
    rcx = v6120;

    // 0x14070622d: mov rsi, r8
    rsi = v6120;

    // 0x14070624b: mov r8, r9
    r8 = v5663;

    // 0x14070624e: xor r8, rdi
    r8 = v6167;

    // 0x140706255: mov rcx, r8
    rcx = v6178;

    // 0x14070625c: mov r9, r8
    r9 = v6178;

    // 0x1407062a5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3388;

    // 0x1407062ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3631;

    // 0x1407062b0: sub rcx, rdx
    rcx = t17;

    // 0x1407062b3: add rcx, rbx
    rcx = t18;

    // 0x1407062c7: imul r15, rbx
    r15 = v6023;

    // 0x1407062cb: sub rcx, r10
    rcx = t19;

    // 0x1407062ce: add rcx, r15
    rcx = t20;

    // 0x1407062d1: sub rcx, r14
    rcx = v6337;

    // 0x1407062de: add rsi, rcx
    rsi = t21;

    // 0x1407062e4: add r10, r14
    r10 = v6363;

    // 0x1407062e7: imul rsi, r12
    rsi = v6355;

    // 0x1407062eb: add r10, rsi
    r10 = t22;

    // 0x140706306: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3278;

    // 0x140706310: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3733;

    // 0x140706321: mov r9, r11
    r9 = v6393;

    // 0x140706324: xor r9, rdi
    r9 = v6416;

    // 0x14070632b: mov rcx, r9
    rcx = v6427;

    // 0x140706332: mov r10, r9
    r10 = v6427;

    // 0x14070635a: mov rdi, r11
    rdi = v6393;

    // 0x14070635d: xor rdi, rsi
    rdi = v6477;

    // 0x140706364: mov rcx, rdi
    rcx = v6488;

    // 0x14070636b: mov r9, rdi
    r9 = v6488;

    // 0x140706372: shr r9, cl
    r9 = v6503;

    // 0x140706389: mov rdi, r11
    rdi = v6393;

    // 0x14070638c: xor rdi, rsi
    rdi = v6535;

    // 0x140706393: mov rcx, rdi
    rcx = v6546;

    // 0x14070639a: mov r12, rdi
    r12 = v6546;

    // 0x1407063d2: mov rax, r11
    rax = v6393;

    // 0x1407063df: or rdi, rcx
    rdi = v6577;

    // 0x1407063f0: mov r9, r11
    r9 = v6393;

    // 0x1407063f3: xor r9, rdi
    r9 = v6657;

    // 0x1407063fa: mov rcx, r9
    rcx = v6668;

    // 0x140706401: mov r12, r9
    r12 = v6668;

    // 0x14070642c: mov rsi, rcx
    rsi = v6729;

    // 0x140706446: or rbx, rax
    rbx = v6323;

    // 0x140706449: or rbx, rsi
    rbx = v6767;

    // 0x14070644c: imul r15, rbx
    r15 = v6458;

    // 0x140706453: mov r12, rcx
    r12 = v6785;

    // 0x140706463: mov rax, qword ptr [rbp - 0x10]
    rax = v3733;

    // 0x140706477: imul r9, rbx
    r9 = v6816;

    // 0x140706488: mov r14, r11
    r14 = v6393;

    // 0x14070648b: xor r14, rbx
    r14 = v6836;

    // 0x140706492: mov rcx, r14
    rcx = v6847;

    // 0x140706499: mov rdi, r14
    rdi = v6847;

    // 0x1407064b3: mov r8, rax
    r8 = v6886;

    // 0x1407064c7: mov r9, r11
    r9 = v6393;

    // 0x1407064ca: xor r9, rsi
    r9 = v6907;

    // 0x1407064d1: mov rcx, r9
    rcx = v6918;

    // 0x1407064d8: mov rax, r9
    rax = v6918;

    // 0x1407064ec: mov r14, r11
    r14 = v6393;

    // 0x1407064ef: xor r14, rbx
    r14 = v6947;

    // 0x1407064f6: mov rcx, r14
    rcx = v6958;

    // 0x1407064fd: mov r15, r14
    r15 = v6958;

    // 0x14070652f: mov r9, r11
    r9 = v6393;

    // 0x140706532: xor r9, rsi
    r9 = v7025;

    // 0x140706539: mov rcx, r9
    rcx = v7036;

    // 0x140706540: mov r14, r9
    r14 = v7036;

    // 0x140706561: mov r10, qword ptr [rbp - 0x20]
    r10 = v3366;

    // 0x140706565: imul r12, r10
    r12 = v6793;

    // 0x140706570: imul r8, r10
    r8 = v6894;

    // 0x140706594: or rcx, rbx
    rcx = v7018;

    // 0x1407065ac: mov r14, r11
    r14 = v6393;

    // 0x1407065af: xor r14, rbx
    r14 = v7179;

    // 0x1407065b6: mov rcx, r14
    rcx = v7190;

    // 0x1407065bd: mov r15, r14
    r15 = v7190;

    // 0x1407065f4: mov r15, qword ptr [rbp - 0x160]
    r15 = v5840;

    // 0x1407065fb: mov r14, r15
    r14 = v7268;

    // 0x140706605: mov rcx, r14
    rcx = v7279;

    // 0x14070660c: mov rbx, r14
    rbx = v7279;

    // 0x14070662d: mov rdi, r15
    rdi = v7268;

    // 0x140706637: mov rcx, rdi
    rcx = v7348;

    // 0x14070663e: mov r14, rdi
    r14 = v7348;

    // 0x14070664f: imul r9, rax
    r9 = v7144;

    // 0x140706676: mov r14, r15
    r14 = v7268;

    // 0x140706680: mov rcx, r14
    rcx = v7439;

    // 0x140706687: mov r12, r14
    r12 = v7439;

    // 0x1407066c4: mov r14, r15
    r14 = v7268;

    // 0x1407066ce: mov rcx, r14
    rcx = v7542;

    // 0x1407066d5: mov r12, r14
    r12 = v7542;

    // 0x1407066dc: shr r12, cl
    r12 = v7557;

    // 0x140706707: mov rdx, rax
    rdx = v7626;

    // 0x140706714: mov r12, r15
    r12 = v7268;

    // 0x14070671e: mov rcx, r12
    rcx = v7641;

    // 0x140706725: mov rax, r12
    rax = v7641;

    // 0x140706742: mov rcx, rax
    rcx = v7688;

    // 0x140706759: mov r12, rdx
    r12 = v7670;

    // 0x14070675c: add rsi, r9
    rsi = v7388;

    // 0x14070676f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3698;

    // 0x140706773: xor rbx, r9
    rbx = v7749;

    // 0x14070677a: mov rcx, rbx
    rcx = v7760;

    // 0x140706781: mov r8, rbx
    r8 = v7760;

    // 0x14070678e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6255;

    // 0x1407067b2: mov rax, qword ptr [rbp - 0x48]
    rax = v3314;

    // 0x1407067bd: lea rdx, [rsi + rcx]
    rdx = v7732;

    // 0x1407067c1: sub r8, rcx
    r8 = v7845;

    // 0x1407067c4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6623;

    // 0x1407067ce: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3278;

    // 0x1407067e5: imul rcx, rsi
    rcx = v7883;

    // 0x1407067e9: mov r14, rsi
    r14 = v7874;

    // 0x1407067fc: mov r13, rdi
    r13 = v7793;

    // 0x140706803: sub r8, rsi
    r8 = v7897;

    // 0x14070681a: add rcx, rsi
    rcx = v7946;

    // 0x14070682c: add rcx, r9
    rcx = v7954;

    // 0x140706858: mov r8, rcx
    r8 = v8031;

    // 0x14070685b: add rsi, rdx
    rsi = v8023;

    // 0x14070686f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5615;

    // 0x140706881: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3566;

    // 0x140706888: imul rcx, rbx
    rcx = t23;

    // 0x14070689a: add rcx, rsi
    rcx = t24;

    // 0x14070689d: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8080;

    // 0x1407068a2: add rdx, rcx
    rdx = t25;

    // 0x1407068a5: sub rsi, rcx
    rsi = t26;

    // 0x1407068a8: mov rcx, rax
    rcx = v7839;

    // 0x1407068ab: or rcx, r13
    rcx = v7915;

    // 0x1407068ae: mov rdi, r8
    rdi = v8037;

    // 0x1407068b1: mov r15, r8
    r15 = v8037;

    // 0x1407068b8: or r15, r14
    r15 = v7895;

    // 0x1407068bb: mov r8, r15
    r8 = v8132;

    // 0x1407068c2: or r8, qword ptr [rbp - 0xe0]
    r8 = v8141;

    // 0x1407068cd: or r8, rcx
    r8 = v8155;

    // 0x1407068d0: or rcx, r14
    rcx = v7895;

    // 0x1407068da: mov r9, rcx
    r9 = v8169;

    // 0x1407068dd: or r9, r12
    r9 = v8187;

    // 0x1407068e0: mov r13, r12
    r13 = v7730;

    // 0x1407068ea: lea r10, [rsi + rbx]
    r10 = t27;

    // 0x1407068ee: imul r9, r10
    r9 = v8209;

    // 0x1407068fc: imul rax, rbx
    rax = t28;

    // 0x140706900: add rax, rsi
    rax = t29;

    // 0x140706903: add rdx, r9
    rdx = t30;

    // 0x140706906: sub rax, r9
    rax = t31;

    // 0x140706911: add rax, rdx
    rax = v8229;

    // 0x140706925: imul rdx, r8
    rdx = v8279;

    // 0x140706936: imul rax, qword ptr [rbp - 0x120]
    rax = v3579;

    // 0x140706945: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3388;

    // 0x14070694c: mov rsi, rcx
    rsi = v8310;

    // 0x140706959: and rsi, rax
    rsi = t32;

    // 0x140706979: or rdx, r8
    rdx = v8334;

    // 0x14070697c: lea r9, [rdx + rcx]
    r9 = v8310;

    // 0x140706980: mov rbx, r9
    rbx = v8364;

    // 0x140706983: and rbx, rax
    rbx = t33;

    // 0x14070698c: add r9, r14
    r9 = t34;

    // 0x14070698f: shr rcx, 0x24
    rcx = t35;

    // 0x140706999: seta r10b
    r10 = t36;

    // 0x14070699d: and r9, rax
    r9 = t37;

    // 0x1407069a3: adc r10d, ecx
    r10 = t38;

    // 0x1407069a6: mov rbx, r11
    rbx = v6393;

    // 0x1407069ba: mov rsi, r11
    rsi = v6393;

    // 0x1407069c8: or r14, rbx
    r14 = v8460;

    // 0x1407069d2: or rsi, r14
    rsi = v8485;

    // 0x1407069dc: lea r8d, [rsi + r10]
    r8 = t38;

    // 0x1407069e0: shl r8, 0x24
    r8 = t39;

    // 0x1407069e4: or r8, r9
    r8 = t40;

    // 0x1407069f1: imul r9, r8
    r9 = t41;

    // 0x1407069ff: imul r10, r8
    r10 = t42;

    // 0x140706a03: add r10, qword ptr [rbp - 0xe8]
    r10 = t43;

    // 0x140706a17: or r8, qword ptr [rbp - 0x20]
    r8 = v8567;

    // 0x140706a22: or r8, rdi
    r8 = v8569;

    // 0x140706a25: imul r8, r10
    r8 = v8550;

    // 0x140706a29: add r8, r9
    r8 = t44;

    // 0x140706a33: mov r9, qword ptr [rbp - 0x78]
    r9 = v3605;

    // 0x140706a37: sub r9, r11
    r9 = v8617;

    // 0x140706a3a: mov rdi, r15
    rdi = v8132;

    // 0x140706a3d: mov rax, qword ptr [rbp - 0x28]
    rax = v7793;

    // 0x140706a41: or rdi, rax
    rdi = v8627;

    // 0x140706a4b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3314;

    // 0x140706a4f: mov r8, r15
    r8 = v8649;

    // 0x140706a52: or r8, rdi
    r8 = v8631;

    // 0x140706a55: imul r8, r9
    r8 = v8619;

    // 0x140706a59: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3698;

    // 0x140706a5d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5615;

    // 0x140706a61: add r9, rdi
    r9 = v8666;

    // 0x140706a64: mov rbx, r9
    rbx = v8668;

    // 0x140706a67: sub rbx, qword ptr [rbp - 0x108]
    rbx = v8676;

    // 0x140706a6e: add r8, r11
    r8 = v8660;

    // 0x140706a78: mov r12, r11
    r12 = v6393;

    // 0x140706aa4: or rbx, r8
    rbx = v8760;

    // 0x140706ab5: mov r10, qword ptr [rbp - 0x10]
    r10 = v7308;

    // 0x140706ab9: imul r10, rbx
    r10 = v8767;

    // 0x140706b02: add r8, r9
    r8 = v8792;

    // 0x140706b0f: mov r14, qword ptr [rbp - 0x158]
    r14 = v3618;

    // 0x140706b16: imul r11, r14
    r11 = t45;

    // 0x140706b1a: add r11, r10
    r11 = t46;

    // 0x140706b1d: sub r11, r9
    r11 = v8854;

    // 0x140706b24: add r8, r11
    r8 = v8838;

    // 0x140706b27: lea rbx, [r10 + r14]
    rbx = t47;

    // 0x140706b2b: mov r15, r14
    r15 = v8848;

    // 0x140706b2e: sub rbx, r9
    rbx = v8882;

    // 0x140706b31: sub rbx, r11
    rbx = v8886;

    // 0x140706b34: mov r14, rbx
    r14 = v8894;

    // 0x140706b37: imul r14, qword ptr [rbp - 0x38]
    r14 = v8902;

    // 0x140706b3c: mov rdi, r12
    rdi = v8705;

    // 0x140706b50: mov r13, qword ptr [rbp - 0x88]
    r13 = v8435;

    // 0x140706b69: or r13, rdi
    r13 = v8918;

    // 0x140706b7a: add r12, r10
    r12 = v8826;

    // 0x140706b7d: sub r12, r9
    r12 = v8993;

    // 0x140706b80: sub r12, r11
    r12 = v9001;

    // 0x140706b83: sub r12, r14
    r12 = t48;

    // 0x140706b8a: lea r13, [r14 + r12]
    r13 = v8904;

    // 0x140706b8e: add r8, r13
    r8 = t49;

    // 0x140706b91: sub rbx, r13
    rbx = t50;

    // 0x140706b9e: imul rax, r15
    rax = t51;

    // 0x140706ba2: add rax, r10
    rax = t52;

    // 0x140706ba5: sub rax, r9
    rax = v9053;

    // 0x140706ba8: sub rax, r11
    rax = v9061;

    // 0x140706bab: sub rax, r14
    rax = t53;

    // 0x140706bae: sub rax, r12
    rax = v9077;

    // 0x140706bb6: add r8, rbx
    r8 = v9031;

    // 0x140706bb9: sub rax, rbx
    rax = v9085;

    // 0x140706bbc: mov r11, qword ptr [rbp - 0x80]
    r11 = v8117;

    // 0x140706bc4: add rax, r8
    rax = v9097;

    // 0x140706bce: mov r9, qword ptr [rbp - 0x40]
    r9 = v7415;

    // 0x140706bd9: or r9, qword ptr [rbp - 0x30]
    r9 = v9140;

    // 0x140706bf2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3646;

    // 0x140706bf9: imul rdi, r10
    rdi = t54;

    // 0x140706bfd: imul r9, r10
    r9 = v9165;

    // 0x140706c0b: imul r8, r9
    r8 = t55;

    // 0x140706c0f: add r8, rdi
    r8 = t56;

    // 0x140706c1c: imul rdi, r10
    rdi = t57;

    // 0x140706c20: imul r9, rcx
    r9 = t58;

    // 0x140706c24: add r9, rdi
    r9 = t59;

    // 0x140706c2b: add r9, r8
    r9 = v9181;

    // 0x140706c36: or rsi, rdx
    rsi = v8357;

    // 0x140706c55: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3442;

    // 0x140706c76: add r8, rdx
    r8 = v9252;

    // 0x140706c79: add rcx, rsi
    rcx = v9260;

    // 0x140706c7c: sub r8, rsi
    r8 = v9270;

    // 0x140706c83: add r8, rcx
    r8 = v9278;

    // 0x140706c8d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3852;

    // 0x140706c94: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4060;

    // 0x140706c9b: add rdx, rcx
    rdx = v9317;

    // 0x140706c9e: mov rax, qword ptr [rbp - 0xb0]
    rax = v4080;

    // 0x140706ca5: add rax, rax
    rax = v9329;

    // 0x140706ca8: mov r10, rdx
    r10 = v9321;

    // 0x140706cab: sub r10, rax
    r10 = v9339;

    // 0x140706cd7: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6393;

    // 0x140706cde: mov rsi, rdi
    rsi = v9400;

    // 0x140706ce1: xor rsi, rdx
    rsi = v9398;

    // 0x140706ce8: mov rcx, rsi
    rcx = v9411;

    // 0x140706cef: mov r8, rsi
    r8 = v9411;

    // 0x140706cf9: or r10, rax
    r10 = v9382;

    // 0x140706d14: mov rdx, rdi
    rdx = v9400;

    // 0x140706d17: xor rdx, rax
    rdx = v9469;

    // 0x140706d1e: mov rcx, rdx
    rcx = v9480;

    // 0x140706d25: mov rsi, rdx
    rsi = v9480;

    // 0x140706d44: mov rdi, rax
    rdi = v9533;

    // 0x140706d53: mov rax, qword ptr [rbp - 0xc8]
    rax = v3874;

    // 0x140706d89: mov rdx, r10
    rdx = v9440;

    // 0x140706de3: seta r14b
    r14 = t60;

    // 0x140706df2: mov rdx, rdi
    rdx = v9708;

    // 0x140706e27: seta r13b
    r13 = t61;

    // 0x140706e3f: mov r9, qword ptr [rbp - 0x30]
    r9 = v9598;

    // 0x140706e9e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3852;

    // 0x140706ebb: mov rdi, rax
    rdi = v10134;

    // 0x140706ebe: sub rdi, rcx
    rdi = v10136;

    // 0x140706ec1: sub rdi, rcx
    rdi = v10138;

    // 0x140706ee3: or rdi, rdx
    rdi = v10187;

    // 0x140706f06: add rdx, r10
    rdx = v9659;

    // 0x140706f0e: add r15, rdx
    r15 = v10230;

    // 0x140706f11: sub rax, rdx
    rax = v10218;

    // 0x140706f14: sub r10, rdx
    r10 = v9659;

    // 0x140706f21: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3659;

    // 0x140706f28: imul rdx, rdi
    rdx = t62;

    // 0x140706f2c: add rdx, r10
    rdx = v10262;

    // 0x140706f2f: add r10, rdi
    r10 = v10260;

    // 0x140706f32: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7730;

    // 0x140706f3d: add r15, rax
    r15 = v10284;

    // 0x140706f40: sub rdx, rax
    rdx = v10266;

    // 0x140706f43: sub r10, rax
    r10 = v10274;

    // 0x140706f46: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3314;

    // 0x140706f4e: add r15, rdx
    r15 = v10314;

    // 0x140706f51: sub r10, rdx
    r10 = v10304;

    // 0x140706f54: mov r13, qword ptr [rbp - 0xe8]
    r13 = v8631;

    // 0x140706f5b: imul r10, r13
    r10 = v10326;

    // 0x140706f5f: add r10, r15
    r10 = v10336;

    // 0x140706f77: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2792;

    // 0x140706f84: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7246;

    // 0x140706f8b: or rdx, qword ptr [rbp - 0x100]
    rdx = v7159;

    // 0x140706f95: or rax, r9
    rax = v10282;

    // 0x140706fa6: mov rdx, rax
    rdx = v10394;

    // 0x140706fad: add rdx, r8
    rdx = v10365;

    // 0x140706fc6: add rdi, rax
    rdi = v10414;

    // 0x140706fc9: add rbx, rax
    rbx = v10414;

    // 0x140706fcc: mov rax, rbx
    rax = v10436;

    // 0x140706fd3: add rdx, rdi
    rdx = v10446;

    // 0x140706fd6: sub rax, rdi
    rax = v10444;

    // 0x140706fdd: add rax, rdx
    rax = v10450;

    // 0x140706fe7: mov r8, qword ptr [rbp - 0x118]
    r8 = v5258;

    // 0x140706ff1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3698;

    // 0x140706ff9: lea rdx, [r8 + rcx]
    rdx = v10489;

    // 0x140706ffd: mov rcx, rdx
    rcx = v10510;

    // 0x140707000: sub rcx, rax
    rcx = v10512;

    // 0x140707018: or rcx, rax
    rcx = v10562;

    // 0x14070701b: mov r8, rcx
    r8 = v10569;

    // 0x140707025: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9516;

    // 0x14070704d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9598;

    // 0x14070708c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9708;

    // 0x14070711e: mov r14, rcx
    r14 = v10904;

    // 0x140707142: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3852;

    // 0x14070714d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10116;

    // 0x140707185: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9533;

    // 0x1407071aa: mov rdi, r14
    rdi = v10912;

    // 0x1407071ba: mov r14, rdx
    r14 = v11052;

    // 0x1407071d6: mov r9, rax
    r9 = v10936;

    // 0x140707222: add rax, rcx
    rax = v11237;

    // 0x140707229: add rax, rsi
    rax = v11268;

    // 0x140707275: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3278;

    // 0x140707352: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9533;

    // 0x140707371: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3685;

    // 0x14070737f: mov r13, qword ptr [rbp - 0x188]
    r13 = v7094;

    // 0x14070738f: mov rax, qword ptr [rbp - 0x190]
    rax = v7109;

    // 0x140707396: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3618;

    // 0x140707425: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11703;

    // 0x140707447: mov rdx, rdi
    rdx = v12018;

    // 0x1407074c6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v10904;

    // 0x1407074f6: mov rax, qword ptr [rbp - 0xb8]
    rax = v11056;

    // 0x140707566: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3698;

    // 0x14070756a: lea rcx, [rax + rdx]
    rcx = v12528;

    // 0x140707570: mov rsi, rdx
    rsi = v12535;

    // 0x140707575: mov rdx, rcx
    rdx = v12537;

    // 0x140707578: sub rdx, rax
    rdx = v12556;

    // 0x14070759a: or rdx, rax
    rdx = v12608;

    // 0x1407075bd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10661;

    // 0x1407075c7: mov r10, qword ptr [rbp - 0x10]
    r10 = v7308;

    // 0x1407075cb: imul rcx, r10
    rcx = v12636;

    // 0x1407075cf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10644;

    // 0x1407075dc: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7730;

    // 0x1407075e7: add rdi, rax
    rdi = v12652;

    // 0x1407075f4: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v3672;

    // 0x1407075fb: imul rcx, r13
    rcx = t63;

    // 0x1407075ff: add rcx, rdx
    rcx = t64;

    // 0x140707602: sub rcx, rax
    rcx = v12698;

    // 0x140707605: add r13, rdx
    r13 = t65;

    // 0x140707608: mov rsi, rdx
    rsi = v12668;

    // 0x14070760b: sub r13, rax
    r13 = v12714;

    // 0x140707618: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3278;

    // 0x140707625: mov r12, qword ptr [rbp - 0x150]
    r12 = v6393;

    // 0x14070762c: add rsi, r12
    rsi = v12722;

    // 0x14070762f: sub rsi, rax
    rsi = v12753;

    // 0x140707632: sub rdx, rax
    rdx = v12743;

    // 0x140707635: mov r14, qword ptr [rbp - 0x48]
    r14 = v3314;

    // 0x14070763d: add rdi, rcx
    rdi = v12682;

    // 0x140707640: sub r13, rcx
    r13 = v12724;

    // 0x140707643: sub rsi, rcx
    rsi = v12761;

    // 0x140707646: sub rdx, rcx
    rdx = v12769;

    // 0x140707649: mov rax, r13
    rax = v12791;

    // 0x14070764c: imul rax, qword ptr [rbp - 0x38]
    rax = v12815;

    // 0x140707651: sub rsi, rax
    rsi = t66;

    // 0x140707654: mov r11, qword ptr [rbp - 0x28]
    r11 = v7793;

    // 0x14070765c: sub rdx, rax
    rdx = t67;

    // 0x14070765f: add rax, rsi
    rax = v12817;

    // 0x140707662: sub rdx, rsi
    rdx = v12835;

    // 0x14070766f: add rcx, rdx
    rcx = t68;

    // 0x140707672: mov rdx, rdi
    rdx = v12783;

    // 0x140707675: add rdx, rax
    rdx = t69;

    // 0x140707678: sub r13, rax
    r13 = t70;

    // 0x140707680: add rdx, rcx
    rdx = v12871;

    // 0x140707683: sub r13, rcx
    r13 = v12879;

    // 0x14070768b: add r13, rdx
    r13 = v12891;

    // 0x14070768e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9533;

    // 0x140707698: mov rax, qword ptr [rbp - 0x160]
    rax = v5840;

    // 0x1407076c0: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v5906;

    // 0x140707709: imul rdi, r10
    rdi = v13021;

    // 0x140707720: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v2805;

    // 0x14070772b: add rsi, rax
    rsi = v13049;

    // 0x14070772e: add rax, rdi
    rax = v13049;

    // 0x140707735: add rcx, rdx
    rcx = v13033;

    // 0x140707738: sub rsi, rdx
    rsi = v13065;

    // 0x14070773b: sub rax, rdx
    rax = v13073;

    // 0x140707742: add rcx, rsi
    rcx = v13085;

    // 0x140707745: sub rax, rsi
    rax = v13101;

    // 0x140707748: imul rax, qword ptr [rbp - 0xe8]
    rax = v13121;

    // 0x140707753: mov rcx, r8
    rcx = v12734;

    // 0x14070775b: mov rsi, rcx
    rsi = v13145;

    // 0x140707768: mov r15, qword ptr [rbp - 0x168]
    r15 = v3685;

    // 0x14070776f: mov rcx, r15
    rcx = v13156;

    // 0x140707772: imul rcx, rdx
    rcx = t71;

    // 0x14070777d: or rsi, r11
    rsi = v12829;

    // 0x14070779a: add rsi, rcx
    rsi = v13160;

    // 0x1407077a7: mov r11, r12
    r11 = v12751;

    // 0x1407077aa: xor r11, r10
    r11 = v13204;

    // 0x1407077b1: mov rcx, r11
    rcx = v13215;

    // 0x1407077b8: mov r9, r11
    r9 = v13215;

    // 0x1407077cf: mov r14, r12
    r14 = v12751;

    // 0x1407077d2: xor r14, rbx
    r14 = v13251;

    // 0x1407077d9: mov rcx, r14
    rcx = v13262;

    // 0x1407077e0: mov r11, r14
    r11 = v13262;

    // 0x140707802: mov rbx, r12
    rbx = v12751;

    // 0x140707805: xor rbx, r10
    rbx = v13313;

    // 0x14070780c: mov rcx, rbx
    rcx = v13324;

    // 0x140707813: mov r14, rbx
    r14 = v13324;

    // 0x14070784e: mov rbx, r12
    rbx = v12751;

    // 0x140707851: xor rbx, r11
    rbx = v13396;

    // 0x140707858: mov rcx, rbx
    rcx = v13407;

    // 0x14070785f: mov r14, rbx
    r14 = v13407;

    // 0x140707880: mov rcx, r15
    rcx = v13156;

    // 0x14070788d: and rcx, r11
    rcx = t72;

    // 0x14070789c: sub r9, r12
    r9 = v13483;

    // 0x1407078a9: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v3210;

    // 0x1407078b0: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8039;

    // 0x1407078bb: mov r9, qword ptr [rbp - 0x128]
    r9 = v8260;

    // 0x1407078c7: mov r9, qword ptr [rbp - 0x120]
    r9 = v8295;

    // 0x1407078d3: mov r9, qword ptr [rbp - 0x110]
    r9 = v8598;

    // 0x1407078df: mov r9, qword ptr [rbp - 0x108]
    r9 = v8686;

    // 0x1407078eb: mov r9, qword ptr [rbp - 0x180]
    r9 = v9119;

    // 0x1407078fa: mov r9, qword ptr [rbp - 0x40]
    r9 = v9211;

    // 0x140707906: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9298;

    // 0x140707915: mov r9, qword ptr [rbp - 0x130]
    r9 = v10340;

    // 0x140707924: mov r9, qword ptr [rbp - 0x138]
    r9 = v10470;

    // 0x140707943: mov r13, r12
    r13 = v13508;

    // 0x140707946: mov r10, qword ptr [rbp - 0x88]
    r10 = v8946;

    // 0x14070795c: mov r9, qword ptr [rbp - 0x68]
    r9 = v6623;

    // 0x140707977: mov r9, r15
    r9 = v13156;

    // 0x14070797a: sub r9, rax
    r9 = t73;

    // 0x14070797d: and r9, r11
    r9 = t74;

    // 0x140707980: mov r10, r15
    r10 = v13156;

    // 0x140707983: shr r10, 0x24
    r10 = t75;

    // 0x140707987: sub r10d, eax
    r10 = t76;

    // 0x14070798d: add rax, r15
    rax = t77;

    // 0x140707990: inc rax
    rax = t78;

    // 0x140707993: and rax, r11
    rax = t79;

    // 0x14070799c: seta r11b
    r11 = t80;

    // 0x1407079a3: adc r11d, r10d
    r11 = t81;

    // 0x1407079a6: shl r11, 0x24
    r11 = t82;

    // 0x1407079aa: sub rax, r15
    rax = t83;

    // 0x1407079ad: add rax, r11
    rax = t84;

    // 0x1407079b0: imul rax, rdx
    rax = t85;

    // 0x1407079b4: mov rcx, r15
    rcx = v13156;

    // 0x1407079b7: imul rcx, r8
    rcx = t86;

    // 0x1407079bb: add rax, rdi
    rax = v13866;

    // 0x1407079be: add rcx, rdi
    rcx = v13872;

    // 0x1407079c1: mov r12, qword ptr [rbp - 0x20]
    r12 = v7962;

    // 0x1407079c9: add rsi, rax
    rsi = v13196;

    // 0x1407079cc: sub rcx, rax
    rcx = v13884;

    // 0x1407079cf: mov r15, qword ptr [rbp - 0x80]
    r15 = v8117;

    // 0x1407079d7: add rcx, rsi
    rcx = v13898;

    // 0x1407079f2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7308;

    // 0x1407079f6: imul rax, rdi
    rax = v13941;

    // 0x1407079fa: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v7688;

    // 0x140707a11: mov r14, qword ptr [rbp - 0xd0]
    r14 = v7730;

    // 0x140707a1c: add rcx, rax
    rcx = v13951;

    // 0x140707a2c: mov r10, qword ptr [rbp - 0x48]
    r10 = v3314;

    // 0x140707a34: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7811;

    // 0x140707a3e: add rcx, rax
    rcx = v13981;

    // 0x140707a41: sub rsi, rax
    rsi = v14007;

    // 0x140707a51: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7895;

    // 0x140707a55: imul rax, rbx
    rax = v14033;

    // 0x140707a69: mov r11, qword ptr [rbp - 0x28]
    r11 = v7793;

    // 0x140707a71: sub rsi, rdx
    rsi = v14047;

    // 0x140707a74: mov r9, rsi
    r9 = v14071;

    // 0x140707a87: add rax, rdx
    rax = v14091;

    // 0x140707a8e: add rax, rsi
    rax = v14099;

    // 0x140707ab6: add rdx, rcx
    rdx = v14143;

    // 0x140707aca: imul rcx, rdi
    rcx = v14170;

    // 0x140707adf: imul rsi, rdi
    rsi = v14184;

    // 0x140707af5: sub rsi, rax
    rsi = v14186;

    // 0x140707b09: sub rsi, rdi
    rsi = v14198;

    // 0x140707b1a: imul r9, rbx
    r9 = v14230;

    // 0x140707b28: sub rsi, rdx
    rsi = v14236;

    // 0x140707b32: sub rsi, r8
    rsi = v14256;

    // 0x140707b46: add rax, rcx
    rax = v14176;

    // 0x140707b49: add rax, rdi
    rax = v14298;

    // 0x140707b4f: add rax, rdx
    rax = v14314;

    // 0x140707b52: add rax, r8
    rax = v14322;

    // 0x140707b55: add rax, r10
    rax = v14330;

    // 0x140707b6c: mov r12, r13
    r12 = v13662;

    // 0x140707b76: pop rbp
    rbp = v2057;

    // 0x140b4c14b: mov rbp, rsp
    rbp = v14379;

    // 0x140b4c155: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140b4c15d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140b4c16c: mov r15, qword ptr [r12 + 0x198]
    r15 = v14151;

    // 0x140b4c193: mov r8, rcx
    r8 = v14444;

    // 0x140b4c1a4: mov rax, rdx
    rax = v14403;

    // 0x140b4c1a7: and rax, rsi
    rax = t87;

    // 0x140b4c1aa: lea rcx, [rdx + 0xc8]
    rcx = t88;

    // 0x140b4c1b1: and rcx, rsi
    rcx = t89;

    // 0x140b4c1b4: shr rdx, 0x21
    rdx = t90;

    // 0x140b4c1bf: adc edx, 0
    rdx = t91;

    // 0x140b4c1c2: shl rdx, 0x21
    rdx = t92;

    // 0x140b4c1d3: mov rsi, rax
    rsi = v14523;

    // 0x140b4c1d6: sub rsi, r9
    rsi = t93;

    // 0x140b4c1d9: add rsi, rcx
    rsi = t94;

    // 0x140b4c1dc: add rsi, rdx
    rsi = t95;

    // 0x140b4c200: sub rcx, r9
    rcx = t96;

    // 0x140b4c203: add rax, rcx
    rax = t97;

    // 0x140b4c206: sub rax, rsi
    rax = v14601;

    // 0x140b4c20d: add rdi, r9
    rdi = t98;

    // 0x140b4c214: add rdi, rsi
    rdi = v14621;

    // 0x140b4c217: add rdi, rax
    rdi = v14640;

    // 0x140b4c22b: sub rcx, r10
    rcx = t99;

    // 0x140b4c238: add rdx, rcx
    rdx = t100;

    // 0x140b4c24f: sub rcx, r9
    rcx = t101;

    // 0x140b4c252: sub rcx, rsi
    rcx = t102;

    // 0x140b4c25f: add rdi, rcx
    rdi = t103;

    // 0x140b4c26f: mov rax, qword ptr [r12 + 0x150]
    rax = v13920;

    // 0x140b4c281: add r8, rax
    r8 = t104;

    // 0x140b4c284: add r8, rcx
    r8 = t105;

    // 0x140b4c287: mov rcx, rax
    rcx = v14740;

    // 0x140b4c28a: shr rcx, 0x3f
    rcx = t106;

    // 0x140b4c28e: shr r8, 0x3f
    r8 = t107;

    // 0x140b4c292: mov ebx, ecx
    rbx = t108;

    // 0x140b4c294: xor bl, r8b
    rbx = t109;

    // 0x140b4c297: and bl, r8b
    rbx = t110;

    // 0x140b4c29a: xor bl, cl
    rbx = t111;

    // 0x140b4c2a6: mov r11, rax
    r11 = v14740;

    // 0x140b4c2a9: xor r11, r9
    r11 = t112;

    // 0x140b4c2ac: imul r11, r9
    r11 = t113;

    // 0x140b4c2b0: mov rcx, r11
    rcx = v14811;

    // 0x140b4c2b3: shr rcx, 0x3c
    rcx = t114;

    // 0x140b4c2b7: mov r14, r11
    r14 = v14811;

    // 0x140b4c2ba: shr r14, 0x20
    r14 = t115;

    // 0x140b4c2be: shr r14, cl
    r14 = t116;

    // 0x140b4c2c1: xor r14, r11
    r14 = t117;

    // 0x140b4c2d5: mov r13, rax
    r13 = v14740;

    // 0x140b4c2d8: xor r13, r12
    r13 = t118;

    // 0x140b4c2db: imul r13, r12
    r13 = t119;

    // 0x140b4c2df: mov rcx, r13
    rcx = v14869;

    // 0x140b4c2e2: shr rcx, 0x3c
    rcx = t120;

    // 0x140b4c2e6: mov r11, r13
    r11 = v14869;

    // 0x140b4c2e9: shr r11, 0x20
    r11 = t121;

    // 0x140b4c2ed: shr r11, cl
    r11 = t122;

    // 0x140b4c2f0: imul r14, r9
    r14 = t123;

    // 0x140b4c2f4: xor r11, r13
    r11 = t124;

    // 0x140b4c2f7: imul r11, r12
    r11 = t125;

    // 0x140b4c2fb: xor r11, r14
    r11 = t126;

    // 0x140b4c308: mov r12, rax
    r12 = v14740;

    // 0x140b4c312: xor r12, r9
    r12 = t127;

    // 0x140b4c315: imul r12, r9
    r12 = t128;

    // 0x140b4c319: mov rcx, r12
    rcx = v14942;

    // 0x140b4c31c: shr rcx, 0x3c
    rcx = t129;

    // 0x140b4c320: mov r13, r12
    r13 = v14942;

    // 0x140b4c323: shr r13, 0x20
    r13 = t130;

    // 0x140b4c327: shr r13, cl
    r13 = t131;

    // 0x140b4c334: xor rcx, r11
    rcx = t132;

    // 0x140b4c337: xor r13, r12
    r13 = t133;

    // 0x140b4c33a: imul r13, r9
    r13 = t134;

    // 0x140b4c33e: xor r13, r14
    r13 = t135;

    // 0x140b4c34b: xor r9, r13
    r9 = t136;

    // 0x140b4c34e: or r9, rcx
    r9 = t137;

    // 0x140b4c35b: xor rax, r11
    rax = t138;

    // 0x140b4c35e: imul rax, r11
    rax = t139;

    // 0x140b4c362: mov rcx, rax
    rcx = v15023;

    // 0x140b4c365: shr rcx, 0x3c
    rcx = t140;

    // 0x140b4c369: mov r13, rax
    r13 = v15023;

    // 0x140b4c36c: shr r13, 0x20
    r13 = t141;

    // 0x140b4c370: shr r13, cl
    r13 = t142;

    // 0x140b4c373: xor r13, rax
    r13 = t143;

    // 0x140b4c376: imul r13, r11
    r13 = t144;

    // 0x140b4c37a: xor r13, r14
    r13 = t145;

    // 0x140b4c387: xor r11, r13
    r11 = t146;

    // 0x140b4c38a: mov rcx, rdx
    rcx = v14686;

    // 0x140b4c38d: mov r14, qword ptr [rbp - 0x38]
    r14 = v14444;

    // 0x140b4c395: or r11, r9
    r11 = t147;

    // 0x140b4c398: not bl
    rbx = t148;

    // 0x140b4c39a: setne r9b
    r9 = t149;

    // 0x140b4c39e: and r9b, bl
    r9 = t150;

    // 0x140b4c3a1: mov ebx, r8d
    rbx = t151;

    // 0x140b4c3a4: xor bl, r9b
    rbx = t152;

    // 0x140b4c3a7: and bl, r8b
    rbx = t153;

    // 0x140b4c3ad: sub rsi, rcx
    rsi = v15122;

    // 0x140b4c3bd: xor bl, r9b
    rbx = t154;

    // 0x140b4c3c0: movzx eax, bl
    rax = t155;

    // 0x140b4c3c7: imul rdi, rax
    rdi = t156;

    // 0x140b4c3cb: add r8, rdi
    r8 = t157;

    // 0x140b4c3ea: sub rdx, rcx
    rdx = v14686;

    // 0x140b4c3ed: mov r9, qword ptr [rbp - 8]
    r9 = v14401;

    // 0x140b4c3f1: add r10, r9
    r10 = t158;

    // 0x140b4c3f4: add r10, rcx
    r10 = v15226;

    // 0x140b4c3f7: sub rdx, r8
    rdx = v15216;

    // 0x140b4c3fa: add r10, r8
    r10 = v15234;

    // 0x140b4c401: add r10, rdx
    r10 = v15250;

    // 0x140b4c415: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v14364;

    // 0x140b4c41c: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x140b4c431: mov rcx, r11
    rcx = v15305;

    // 0x140b4c437: mov rax, rcx
    rax = v15309;

    // 0x140b4c457: mov r10, r15
    r10 = v14416;

    // 0x140b4c45a: mov r12, qword ptr [rdi + 0xa8]
    r12 = v2315;

    // 0x140b4c46b: mov rax, rdi
    rax = v15352;

    // 0x140b4c46e: mov r15, rdi
    r15 = v15352;

    // 0x140b4c48e: mov rdi, r9
    rdi = v15224;

    // 0x140b4c491: sub rdi, r12
    rdi = t159;

    // 0x140b4c494: add rdi, rax
    rdi = t160;

    // 0x140b4c497: mov r13, rsi
    r13 = v15329;

    // 0x140b4c4ae: mov r14, r11
    r14 = v15424;

    // 0x140b4c4b1: mov r9, r11
    r9 = v15424;

    // 0x140b4c4c8: mov r11, r15
    r11 = v15362;

    // 0x140b4c4f0: sub rdi, rax
    rdi = t161;

    // 0x140b4c501: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15292;

    // 0x140b4c511: sub r8, r13
    r8 = v15596;

    // 0x140b4c521: mov r9, qword ptr [rbp - 0x30]
    r9 = v15157;

    // 0x140b4c525: imul rbx, r9
    rbx = t162;

    // 0x140b4c529: add rax, rbx
    rax = t163;

    // 0x140b4c52c: sub rsi, r13
    rsi = v15329;

    // 0x140b4c532: add rdx, r13
    rdx = v15644;

    // 0x140b4c535: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14578;

    // 0x140b4c53d: sub rsi, rax
    rsi = v15636;

    // 0x140b4c540: add rdx, rax
    rdx = v15652;

    // 0x140b4c543: mov r15, qword ptr [rbp - 0x40]
    r15 = v15203;

    // 0x140b4c54b: add rdx, rsi
    rdx = v15674;

    // 0x140b4c58f: mov r8, rax
    r8 = v15726;

    // 0x140b4c592: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14444;

    // 0x140b4c59d: sub rcx, r8
    rcx = v15777;

    // 0x140b4c5ad: mov r12, r9
    r12 = v15622;

    // 0x140b4c5b0: imul rsi, r9
    rsi = t164;

    // 0x140b4c5b4: add r11, rsi
    r11 = t165;

    // 0x140b4c5b7: sub rax, r8
    rax = v15726;

    // 0x140b4c5ba: mov r9, qword ptr [rbp - 0xc0]
    r9 = v15292;

    // 0x140b4c5c4: add rbx, r8
    rbx = v15827;

    // 0x140b4c5cb: sub rax, r11
    rax = v15817;

    // 0x140b4c5ce: add rbx, r11
    rbx = v15835;

    // 0x140b4c5d5: add rbx, rax
    rbx = v15855;

    // 0x140b4c5fb: mov rsi, rax
    rsi = v15888;

    // 0x140b4c602: sub r14, rsi
    r14 = v15485;

    // 0x140b4c612: imul rcx, r12
    rcx = t166;

    // 0x140b4c616: add r8, rcx
    r8 = t167;

    // 0x140b4c619: sub rax, rsi
    rax = v15888;

    // 0x140b4c61c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15493;

    // 0x140b4c620: add rcx, rsi
    rcx = v15950;

    // 0x140b4c627: sub rax, r8
    rax = v15942;

    // 0x140b4c62a: add rcx, r8
    rcx = v15952;

    // 0x140b4c631: add rcx, rax
    rcx = v15972;

    // 0x140b4c64a: mov r12, rdx
    r12 = v15771;

    // 0x140b4c64d: mov rdx, qword ptr [rbp - 8]
    rdx = v15540;

    // 0x140b4c651: sub rdx, rax
    rdx = v16019;

    // 0x140b4c65e: add rcx, rdx
    rcx = t168;

    // 0x140b4c661: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v15559;

    // 0x140b4c668: add rdi, rax
    rdi = v16039;

    // 0x140b4c66f: add rdi, rcx
    rdi = v16041;

    // 0x140b4c686: mov r14, r10
    r14 = v15346;

    // 0x140b4c689: mov r11, qword ptr [rbp - 0xa8]
    r11 = v14364;

    // 0x140b4c690: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v13601;

    // 0x140b4c6da: add rcx, rsi
    rcx = v16151;

    // 0x140b4c6f1: imul rax, qword ptr [rbp - 0xb8]
    rax = t169;

    // 0x140b4c703: mov r8, rax
    r8 = v16191;

    // 0x140b4c706: mov r10, rax
    r10 = v16191;

    // 0x140b4c709: xor r8, rdi
    r8 = t170;

    // 0x140b4c70c: imul r8, rdi
    r8 = t171;

    // 0x140b4c710: mov rcx, r8
    rcx = v16208;

    // 0x140b4c713: shr rcx, 0x3c
    rcx = t172;

    // 0x140b4c717: mov rdx, r8
    rdx = v16208;

    // 0x140b4c71a: shr rdx, 0x20
    rdx = t173;

    // 0x140b4c71e: shr rdx, cl
    rdx = t174;

    // 0x140b4c72b: mov r9, r10
    r9 = v16199;

    // 0x140b4c72e: xor r9, rax
    r9 = t175;

    // 0x140b4c731: imul r9, rax
    r9 = t176;

    // 0x140b4c735: mov rcx, r9
    rcx = v16248;

    // 0x140b4c738: shr rcx, 0x3c
    rcx = t177;

    // 0x140b4c73c: mov rsi, r9
    rsi = v16248;

    // 0x140b4c73f: shr rsi, 0x20
    rsi = t178;

    // 0x140b4c743: shr rsi, cl
    rsi = t179;

    // 0x140b4c746: xor rdx, r8
    rdx = t180;

    // 0x140b4c749: imul rdx, rdi
    rdx = t181;

    // 0x140b4c74d: xor rsi, r9
    rsi = t182;

    // 0x140b4c750: imul rsi, rax
    rsi = t183;

    // 0x140b4c75e: mov r8, r10
    r8 = v16199;

    // 0x140b4c761: xor r8, rax
    r8 = t184;

    // 0x140b4c764: imul r8, rax
    r8 = t185;

    // 0x140b4c768: mov rcx, r8
    rcx = v16310;

    // 0x140b4c76b: shr rcx, 0x3c
    rcx = t186;

    // 0x140b4c76f: mov rdi, r8
    rdi = v16310;

    // 0x140b4c772: shr rdi, 0x20
    rdi = t187;

    // 0x140b4c776: shr rdi, cl
    rdi = t188;

    // 0x140b4c779: xor rdi, r8
    rdi = t189;

    // 0x140b4c77c: imul rdi, rax
    rdi = t190;

    // 0x140b4c780: xor rdi, rsi
    rdi = t191;

    // 0x140b4c78d: mov r8, r10
    r8 = v16199;

    // 0x140b4c797: xor r8, rax
    r8 = t192;

    // 0x140b4c79a: imul r8, rax
    r8 = t193;

    // 0x140b4c79e: mov rcx, r8
    rcx = v16379;

    // 0x140b4c7a1: shr rcx, 0x3c
    rcx = t194;

    // 0x140b4c7a5: mov r9, r8
    r9 = v16379;

    // 0x140b4c7a8: shr r9, 0x20
    r9 = t195;

    // 0x140b4c7ac: shr r9, cl
    r9 = t196;

    // 0x140b4c7b9: xor rcx, rdi
    rcx = t197;

    // 0x140b4c7bc: xor r9, r8
    r9 = t198;

    // 0x140b4c7bf: imul r9, rax
    r9 = t199;

    // 0x140b4c7c3: xor r9, rsi
    r9 = t200;

    // 0x140b4c7d0: xor rax, r9
    rax = t201;

    // 0x140b4c7d3: xor rdx, rsi
    rdx = t202;

    // 0x140b4c7e7: add r9, rdx
    r9 = t203;

    // 0x140b4c7ec: or rax, rcx
    rax = t204;

    // 0x140b4c7ef: sete bl
    rbx = t205;

    // 0x140b4c7fc: mov rdi, r10
    rdi = v16199;

    // 0x140b4c7ff: xor rdi, rax
    rdi = t206;

    // 0x140b4c802: imul rdi, rax
    rdi = t207;

    // 0x140b4c806: mov rcx, rdi
    rcx = v16499;

    // 0x140b4c809: shr rcx, 0x3c
    rcx = t208;

    // 0x140b4c80d: mov r8, rdi
    r8 = v16499;

    // 0x140b4c810: shr r8, 0x20
    r8 = t209;

    // 0x140b4c814: shr r8, cl
    r8 = t210;

    // 0x140b4c817: xor r8, rdi
    r8 = t211;

    // 0x140b4c81a: imul r8, rax
    r8 = t212;

    // 0x140b4c81e: xor r8, rsi
    r8 = t213;

    // 0x140b4c82e: mov rcx, qword ptr [r11]
    rcx = v13510;

    // 0x140b4c838: mov rcx, qword ptr [r11 + 8]
    rcx = v13523;

    // 0x140b4c840: mov rcx, qword ptr [r11 + 0x30]
    rcx = v13536;

    // 0x140b4c848: mov r13, qword ptr [r11 + 0x48]
    r13 = v13549;

    // 0x140b4c84c: mov rdi, qword ptr [r11 + 0x50]
    rdi = v13562;

    // 0x140b4c850: mov rcx, qword ptr [r11 + 0x88]
    rcx = v13575;

    // 0x140b4c85b: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v13588;

    // 0x140b4c869: mov rcx, qword ptr [r11 + 0x100]
    rcx = v13614;

    // 0x140b4c874: mov rax, qword ptr [r11 + 0x120]
    rax = v12911;

    // 0x140b4c889: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14648;

    // 0x140b4c896: sete al
    rax = t214;

    // 0x140b4c899: and eax, ebx
    rax = t215;

    // 0x140b4c89b: mov rdx, rax
    rdx = v16662;

    // 0x140b4c8ac: mov rax, rcx
    rax = v16655;

    // 0x140b4c8af: mov rsi, rcx
    rsi = v16655;

    // 0x140b4c8b2: xor rax, r10
    rax = v16682;

    // 0x140b4c8b9: mov rcx, rax
    rcx = v16695;

    // 0x140b4c8c0: mov rbx, rax
    rbx = v16695;

    // 0x140b4c8d7: mov r15, rsi
    r15 = v16686;

    // 0x140b4c8da: xor r15, rax
    r15 = v16731;

    // 0x140b4c8e1: mov rcx, r15
    rcx = v16742;

    // 0x140b4c8e8: mov r11, r15
    r11 = v16742;

    // 0x140b4c90a: mov r10, rsi
    r10 = v16686;

    // 0x140b4c90d: xor r10, rax
    r10 = v16793;

    // 0x140b4c914: mov rcx, r10
    rcx = v16804;

    // 0x140b4c91b: mov r15, r10
    r15 = v16804;

    // 0x140b4c949: imul r9, rdx
    r9 = t216;

    // 0x140b4c950: mov r8, r12
    r8 = v16017;

    // 0x140b4c964: sub r11, r9
    r11 = t217;

    // 0x140b4c97b: mov r15, rsi
    r15 = v16686;

    // 0x140b4c982: xor r15, r10
    r15 = v16918;

    // 0x140b4c989: mov rcx, r15
    rcx = v16940;

    // 0x140b4c990: mov r12, r15
    r12 = v16940;

    // 0x140b4c9b9: mov rdx, rcx
    rdx = v17011;

    // 0x140b4c9ca: mov r15, rsi
    r15 = v16686;

    // 0x140b4c9cd: xor r15, r10
    r15 = v17017;

    // 0x140b4c9d4: mov rcx, r15
    rcx = v17028;

    // 0x140b4c9db: mov r12, r15
    r12 = v17028;

    // 0x140b4c9fc: add r11, r9
    r11 = v16869;

    // 0x140b4c9ff: mov rax, r12
    rax = v17086;

    // 0x140b4ca02: sub rax, r11
    rax = t218;

    // 0x140b4ca0f: mov r10, rdi
    r10 = v16597;

    // 0x140b4ca12: xor r10, r9
    r10 = t219;

    // 0x140b4ca15: imul r10, r9
    r10 = t220;

    // 0x140b4ca19: mov rcx, r10
    rcx = v17133;

    // 0x140b4ca1c: shr rcx, 0x3c
    rcx = t221;

    // 0x140b4ca20: mov rbx, r10
    rbx = v17133;

    // 0x140b4ca23: shr rbx, 0x20
    rbx = t222;

    // 0x140b4ca27: shr rbx, cl
    rbx = t223;

    // 0x140b4ca34: add r8, rax
    r8 = t224;

    // 0x140b4ca37: xor rbx, r10
    rbx = t225;

    // 0x140b4ca3a: imul rbx, r9
    rbx = t226;

    // 0x140b4ca48: mov r10, rdi
    r10 = v16597;

    // 0x140b4ca4b: xor r10, rax
    r10 = t227;

    // 0x140b4ca4e: imul r10, rax
    r10 = t228;

    // 0x140b4ca52: mov rcx, r10
    rcx = v17194;

    // 0x140b4ca55: shr rcx, 0x3c
    rcx = t229;

    // 0x140b4ca59: mov r9, r10
    r9 = v17194;

    // 0x140b4ca5c: shr r9, 0x20
    r9 = t230;

    // 0x140b4ca60: shr r9, cl
    r9 = t231;

    // 0x140b4ca63: xor r9, r10
    r9 = t232;

    // 0x140b4ca66: imul r9, rax
    r9 = t233;

    // 0x140b4ca6a: xor rbx, r9
    rbx = t234;

    // 0x140b4ca77: xor r10, rbx
    r10 = t235;

    // 0x140b4ca84: mov rbx, rdi
    rbx = v16597;

    // 0x140b4ca87: xor rbx, rax
    rbx = t236;

    // 0x140b4ca8a: imul rbx, rax
    rbx = t237;

    // 0x140b4ca8e: mov rcx, rbx
    rcx = v17261;

    // 0x140b4ca91: shr rcx, 0x3c
    rcx = t238;

    // 0x140b4ca95: mov r15, rbx
    r15 = v17261;

    // 0x140b4ca98: shr r15, 0x20
    r15 = t239;

    // 0x140b4ca9c: shr r15, cl
    r15 = t240;

    // 0x140b4ca9f: xor r15, rbx
    r15 = t241;

    // 0x140b4caa2: imul r15, rax
    r15 = t242;

    // 0x140b4caa6: xor r15, r9
    r15 = t243;

    // 0x140b4cab3: xor rbx, r15
    rbx = t244;

    // 0x140b4cac0: xor rdi, rax
    rdi = t245;

    // 0x140b4cac3: imul rdi, rax
    rdi = t246;

    // 0x140b4cac7: mov rcx, rdi
    rcx = v17326;

    // 0x140b4caca: shr rcx, 0x3c
    rcx = t247;

    // 0x140b4cace: mov r15, rdi
    r15 = v17326;

    // 0x140b4cad1: shr r15, 0x20
    r15 = t248;

    // 0x140b4cad5: shr r15, cl
    r15 = t249;

    // 0x140b4cad8: or rbx, r10
    rbx = t250;

    // 0x140b4cadb: xor r15, rdi
    r15 = t251;

    // 0x140b4cade: imul r15, rax
    r15 = t252;

    // 0x140b4cae2: xor r15, r9
    r15 = t253;

    // 0x140b4caef: xor rax, r15
    rax = t254;

    // 0x140b4caf6: or rax, rbx
    rax = t255;

    // 0x140b4cafe: setne al
    rax = t256;

    // 0x140b4cb01: add r8, r11
    r8 = v17104;

    // 0x140b4cb04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14578;

    // 0x140b4cb11: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15157;

    // 0x140b4cb15: and cl, dl
    rcx = t257;

    // 0x140b4cb21: mov r9, rdi
    r9 = v17441;

    // 0x140b4cb24: sub r9, r8
    r9 = t258;

    // 0x140b4cb32: lea rax, [r8 + r9]
    rax = v17404;

    // 0x140b4cb40: sub rbx, rax
    rbx = t259;

    // 0x140b4cb47: add rax, rbx
    rax = v17470;

    // 0x140b4cb4a: sub rdi, rax
    rdi = t260;

    // 0x140b4cb57: mov r12, r13
    r12 = v16595;

    // 0x140b4cb5a: xor r12, r10
    r12 = t261;

    // 0x140b4cb5d: imul r12, r10
    r12 = t262;

    // 0x140b4cb61: mov rcx, r12
    rcx = v17513;

    // 0x140b4cb64: shr rcx, 0x3c
    rcx = t263;

    // 0x140b4cb68: mov r15, r12
    r15 = v17513;

    // 0x140b4cb6b: shr r15, 0x20
    r15 = t264;

    // 0x140b4cb6f: shr r15, cl
    r15 = t265;

    // 0x140b4cb7c: mov r11, r13
    r11 = v16595;

    // 0x140b4cb7f: xor r11, rdx
    r11 = t266;

    // 0x140b4cb82: imul r11, rdx
    r11 = t267;

    // 0x140b4cb86: mov rcx, r11
    rcx = v17553;

    // 0x140b4cb89: shr rcx, 0x3c
    rcx = t268;

    // 0x140b4cb8d: mov rax, r11
    rax = v17553;

    // 0x140b4cb90: shr rax, 0x20
    rax = t269;

    // 0x140b4cb94: shr rax, cl
    rax = t270;

    // 0x140b4cb97: xor r15, r12
    r15 = t271;

    // 0x140b4cb9a: imul r15, r10
    r15 = t272;

    // 0x140b4cb9e: xor rax, r11
    rax = t273;

    // 0x140b4cba1: imul rax, rdx
    rax = t274;

    // 0x140b4cba5: xor r15, rax
    r15 = t275;

    // 0x140b4cbb2: xor r10, r15
    r10 = t276;

    // 0x140b4cbbf: mov r11, r13
    r11 = v16595;

    // 0x140b4cbc2: xor r11, rdx
    r11 = t277;

    // 0x140b4cbc5: imul r11, rdx
    r11 = t278;

    // 0x140b4cbc9: mov rcx, r11
    rcx = v17631;

    // 0x140b4cbcc: shr rcx, 0x3c
    rcx = t279;

    // 0x140b4cbd0: mov r12, r11
    r12 = v17631;

    // 0x140b4cbd3: shr r12, 0x20
    r12 = t280;

    // 0x140b4cbd7: shr r12, cl
    r12 = t281;

    // 0x140b4cbda: xor r12, r11
    r12 = t282;

    // 0x140b4cbdd: imul r12, rdx
    r12 = t283;

    // 0x140b4cbe1: xor r12, rax
    r12 = t284;

    // 0x140b4cbee: xor r15, r12
    r15 = t285;

    // 0x140b4cbfb: mov r11, r13
    r11 = v16595;

    // 0x140b4cc05: xor r11, rdx
    r11 = t286;

    // 0x140b4cc08: imul r11, rdx
    r11 = t287;

    // 0x140b4cc0c: mov rcx, r11
    rcx = v17709;

    // 0x140b4cc0f: shr rcx, 0x3c
    rcx = t288;

    // 0x140b4cc13: mov r12, r11
    r12 = v17709;

    // 0x140b4cc16: shr r12, 0x20
    r12 = t289;

    // 0x140b4cc1a: shr r12, cl
    r12 = t290;

    // 0x140b4cc1d: or r15, r10
    r15 = t291;

    // 0x140b4cc20: xor r12, r11
    r12 = t292;

    // 0x140b4cc23: imul r12, rdx
    r12 = t293;

    // 0x140b4cc27: xor r12, rax
    r12 = t294;

    // 0x140b4cc34: xor rcx, r12
    rcx = t295;

    // 0x140b4cc37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15203;

    // 0x140b4cc3d: mov r12, r14
    r12 = v16081;

    // 0x140b4cc58: or rcx, r15
    rcx = t296;

    // 0x140b4cc65: mov rdx, qword ptr [rbp - 0x78]
    rdx = v15262;

    // 0x140b4cc7e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15688;

    // 0x140b4cc94: mov r11, qword ptr [rbp - 0x90]
    r11 = v15867;

    // 0x140b4cca3: sete r10b
    r10 = t297;

    // 0x140b4cca7: mov r15, r10
    r15 = v17878;

    // 0x140b4ccb4: mov r11, r13
    r11 = v16595;

    // 0x140b4ccb7: xor r11, r10
    r11 = t298;

    // 0x140b4ccba: imul r11, r10
    r11 = t299;

    // 0x140b4ccbe: mov rcx, r11
    rcx = v17893;

    // 0x140b4ccc1: shr rcx, 0x3c
    rcx = t300;

    // 0x140b4ccc5: mov r13, r11
    r13 = v17893;

    // 0x140b4ccc8: shr r13, 0x20
    r13 = t301;

    // 0x140b4cccc: shr r13, cl
    r13 = t302;

    // 0x140b4ccd9: mov r14, qword ptr [rbp - 0x18]
    r14 = v15984;

    // 0x140b4cce8: xor r13, r11
    r13 = t303;

    // 0x140b4cceb: imul r13, r10
    r13 = t304;

    // 0x140b4ccef: xor r13, rax
    r13 = t305;

    // 0x140b4ccf9: mov rax, r13
    rax = v17957;

    // 0x140b4ccfc: sub rax, r8
    rax = t306;

    // 0x140b4ccff: sub rax, r9
    rax = v17977;

    // 0x140b4cd02: sub rax, rbx
    rax = v17985;

    // 0x140b4cd05: sub rax, rdi
    rax = v17993;

    // 0x140b4cd12: add r10, rax
    r10 = t307;

    // 0x140b4cd15: add r8, qword ptr [rbp - 0xc8]
    r8 = t308;

    // 0x140b4cd1c: add r8, r9
    r8 = v18019;

    // 0x140b4cd1f: add r8, rbx
    r8 = v18027;

    // 0x140b4cd22: add r8, rdi
    r8 = v18035;

    // 0x140b4cd25: mov rsi, r8
    rsi = v18043;

    // 0x140b4cd31: mov rdi, rdx
    rdi = v17848;

    // 0x140b4cd3b: mov r8, r15
    r8 = v17939;

    // 0x140b4cd42: add rsi, r10
    rsi = v18051;

    // 0x140b4cd4c: mov rax, qword ptr [rbp - 0x48]
    rax = v16662;

    // 0x140b4cd7a: mov r15, qword ptr [rbp - 0x10]
    r15 = v16686;

    // 0x140b4cd7e: mov r11, r15
    r11 = v18135;

    // 0x140b4cd81: xor r11, rax
    r11 = v18133;

    // 0x140b4cd88: mov rcx, r11
    rcx = v18146;

    // 0x140b4cd8f: mov r10, r11
    r10 = v18146;

    // 0x140b4cda3: xor r15, rbx
    r15 = v18175;

    // 0x140b4cdaa: mov rcx, r15
    rcx = v18184;

    // 0x140b4cdb1: mov r12, r15
    r12 = v18184;

    // 0x140b4cdf4: sub r9, rdi
    r9 = v18129;

    // 0x140b4cdf7: mov r11, qword ptr [rbp - 0x60]
    r11 = v16569;

    // 0x140b4cdfb: add r11, r9
    r11 = v18275;

    // 0x140b4cdfe: mov rcx, r11
    rcx = v18277;

    // 0x140b4ce01: mov r14, r11
    r14 = v18277;

    // 0x140b4ce04: mov rdx, qword ptr [rbp - 0x50]
    rdx = v16877;

    // 0x140b4ce0c: sub r9, rcx
    r9 = v18267;

    // 0x140b4ce0f: add rax, r9
    rax = v18259;

    // 0x140b4ce12: add rsi, rdi
    rsi = v18072;

    // 0x140b4ce15: sub r14, rcx
    r14 = v18287;

    // 0x140b4ce18: add rsi, rcx
    rsi = v18291;

    // 0x140b4ce1b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v17057;

    // 0x140b4ce23: sub r14, rax
    r14 = v18319;

    // 0x140b4ce26: add rsi, rax
    rsi = v18337;

    // 0x140b4ce29: mov rax, r8
    rax = v18083;

    // 0x140b4ce2c: or rax, qword ptr [rbp - 0x20]
    rax = v17796;

    // 0x140b4ce30: mov r15, qword ptr [rbp - 0x30]
    r15 = v17457;

    // 0x140b4ce34: mov rdi, r15
    rdi = v18366;

    // 0x140b4ce37: mov r13, qword ptr [rbp - 0xa0]
    r13 = v17414;

    // 0x140b4ce3e: or rdi, r13
    rdi = v18370;

    // 0x140b4ce48: or rdi, rax
    rdi = v18359;

    // 0x140b4ce4b: mov r8, rax
    r8 = v18359;

    // 0x140b4ce52: add rsi, r14
    rsi = v18399;

    // 0x140b4ce69: mov rsi, rax
    rsi = v18424;

    // 0x140b4ce79: mov r9, qword ptr [rbp - 0xd0]
    r9 = v14403;

    // 0x140b4ce80: add r9, rax
    r9 = t309;

    // 0x140b4ce83: and r9, r10
    r9 = t310;

    // 0x140b4ce86: mov r14, qword ptr [rbp - 0x18]
    r14 = v17926;

    // 0x140b4ce8a: mov r10, qword ptr [rbp - 0x58]
    r10 = v16582;

    // 0x140b4ce8e: sub r10, r14
    r10 = v18462;

    // 0x140b4ce91: mov rcx, r10
    rcx = v18464;

    // 0x140b4ce9f: adc eax, dword ptr [rbp - 0x68]
    rax = t311;

    // 0x140b4cea2: shl rax, 0x21
    rax = t312;

    // 0x140b4cea6: or rax, r9
    rax = t313;

    // 0x140b4ceb3: imul rsi, rax
    rsi = t314;

    // 0x140b4ceb7: sub r10, rcx
    r10 = v18464;

    // 0x140b4cebe: sub rsi, rax
    rsi = v18518;

    // 0x140b4cec5: add rax, rsi
    rax = v18540;

    // 0x140b4cec8: sub r10, rsi
    r10 = v18522;

    // 0x140b4cecf: add r10, rax
    r10 = v18544;

    // 0x140b4ced6: mov rax, qword ptr [rbp - 0x28]
    rax = v17848;

    // 0x140b4ceda: mov rsi, qword ptr [rbp - 0x88]
    rsi = v16595;

    // 0x140b4cee1: sub rax, rsi
    rax = t315;

    // 0x140b4cee4: mov r14, r13
    r14 = v18370;

    // 0x140b4cef5: imul rcx, qword ptr [rbp - 8]
    rcx = t316;

    // 0x140b4cefa: sub rcx, rsi
    rcx = t317;

    // 0x140b4cefd: sub rcx, rax
    rcx = v18607;

    // 0x140b4cf04: mov r13, r15
    r13 = v18366;

    // 0x140b4cf07: add rcx, rax
    rcx = v18597;

    // 0x140b4cf0a: add rsi, rcx
    rsi = v18585;

    // 0x140b4cf14: mov r15, r8
    r15 = v18397;

    // 0x140b4cf1b: add rcx, rsi
    rcx = v18637;

    // 0x140b4cf25: mov r8, qword ptr [rbp - 0x10]
    r8 = v16686;

    // 0x140b4cf29: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16599;

    // 0x140b4cf2d: lea r11d, [rcx + r8]
    r11 = t318;

    // 0x140b4cf36: and r11d, esi
    r11 = t319;

    // 0x140b4cf39: mov rax, rcx
    rax = v18691;

    // 0x140b4cf3c: shr rax, 0x1d
    rax = t320;

    // 0x140b4cf45: seta dil
    rdi = t321;

    // 0x140b4cf49: add eax, edi
    rax = t322;

    // 0x140b4cf4b: mov r9, rax
    r9 = v18733;

    // 0x140b4cf4e: shl r9, 0x1d
    r9 = t323;

    // 0x140b4cf52: or r11, r9
    r11 = t324;

    // 0x140b4cf55: mov r9, rcx
    r9 = v18691;

    // 0x140b4cf58: shr r9, 0x3a
    r9 = t325;

    // 0x140b4cf61: sete al
    rax = t326;

    // 0x140b4cf64: and dil, al
    rdi = t327;

    // 0x140b4cf67: add dil, r9b
    rdi = t328;

    // 0x140b4cf6a: movzx eax, dil
    rax = t329;

    // 0x140b4cf6e: shl rax, 0x3a
    rax = t330;

    // 0x140b4cf7c: and r11, rdi
    r11 = t331;

    // 0x140b4cf7f: or r11, rax
    r11 = t332;

    // 0x140b4cf82: mov rax, r11
    rax = v18810;

    // 0x140b4cf85: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16662;

    // 0x140b4cf89: imul rax, rdi
    rax = t333;

    // 0x140b4cf97: imul r9, rax
    r9 = t334;

    // 0x140b4cfa5: imul r10, rax
    r10 = t335;

    // 0x140b4cfa9: add r9, r11
    r9 = t336;

    // 0x140b4cfac: sub r10, r11
    r10 = t337;

    // 0x140b4cfaf: mov rax, rbx
    rax = v18335;

    // 0x140b4cfb2: or rax, rdx
    rax = v18289;

    // 0x140b4cfb9: lea r8, [r10 + rcx]
    r8 = t338;

    // 0x140b4cfbd: mov r11, r8
    r11 = v18873;

    // 0x140b4cfc4: mov rax, qword ptr [rbp - 0x78]
    rax = v17865;

    // 0x140b4cfc8: lea rbx, [r10 + rax]
    rbx = v18845;

    // 0x140b4cfcc: sub rbx, r11
    rbx = v18883;

    // 0x140b4cfd7: add r9, rdx
    r9 = v18837;

    // 0x140b4cfda: lea r14, [rcx + 1]
    r14 = t339;

    // 0x140b4cfde: shr rcx, 0x26
    rcx = t340;

    // 0x140b4cfec: and r14, rax
    r14 = t341;

    // 0x140b4cff3: adc ecx, 0
    rcx = t342;

    // 0x140b4cff6: shl rcx, 0x26
    rcx = t343;

    // 0x140b4cffa: or rcx, r14
    rcx = t344;

    // 0x140b4d007: imul r14, rcx
    r14 = t345;

    // 0x140b4d00b: add r14, r10
    r14 = t346;

    // 0x140b4d00e: sub r14, r11
    r14 = v18962;

    // 0x140b4d011: sub r14, rbx
    r14 = v18970;

    // 0x140b4d014: sub r8, rdx
    r8 = v18873;

    // 0x140b4d01b: add r9, r14
    r9 = v18899;

    // 0x140b4d01e: sub r8, r14
    r8 = v18986;

    // 0x140b4d025: add r8, r9
    r8 = v18998;

    // 0x140b4d02c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17848;

    // 0x140b4d032: mov r9, qword ptr [rbp - 0x70]
    r9 = v16638;

    // 0x140b4d036: or eax, r9d
    rax = t347;

    // 0x140b4d039: lea r8d, [rcx + r9]
    r8 = t348;

    // 0x140b4d03d: mov rdx, r9
    rdx = v19041;

    // 0x140b4d040: mov r10d, r8d
    r10 = t348;

    // 0x140b4d04a: and r10d, esi
    r10 = t349;

    // 0x140b4d050: mov r9, rcx
    r9 = v19037;

    // 0x140b4d05d: mov r14, rdx
    r14 = v19054;

    // 0x140b4d060: shr r14, 0x1d
    r14 = t350;

    // 0x140b4d064: lea r13d, [r9 + r14]
    r13 = t351;

    // 0x140b4d068: or r9d, r14d
    r9 = t352;

    // 0x140b4d070: seta bl
    rbx = t353;

    // 0x140b4d079: seta r11b
    r11 = t354;

    // 0x140b4d07d: add r13d, ebx
    r13 = t355;

    // 0x140b4d080: mov eax, r13d
    rax = t355;

    // 0x140b4d083: and eax, esi
    rax = t356;

    // 0x140b4d085: sub r13d, r9d
    r13 = t357;

    // 0x140b4d088: sub r13d, r11d
    r13 = t358;

    // 0x140b4d08b: and esi, r13d
    rsi = t359;

    // 0x140b4d08e: shl r13, 0x1d
    r13 = t360;

    // 0x140b4d092: or r8, r13
    r8 = v19207;

    // 0x140b4d095: mov r10, rdx
    r10 = v19054;

    // 0x140b4d098: shr r10, 0x3a
    r10 = t361;

    // 0x140b4d0a3: or r13b, r10b
    r13 = t362;

    // 0x140b4d0a9: seta r15b
    r15 = t363;

    // 0x140b4d0ad: add r14d, ebx
    r14 = t364;

    // 0x140b4d0b7: sete r14b
    r14 = t365;

    // 0x140b4d0bb: and bl, r14b
    rbx = t366;

    // 0x140b4d0be: or bl, r15b
    rbx = t367;

    // 0x140b4d0c3: seta al
    rax = t368;

    // 0x140b4d0c6: add r9d, r11d
    r9 = t369;

    // 0x140b4d0c9: neg r9d
    r9 = t370;

    // 0x140b4d0d3: sete sil
    rsi = t371;

    // 0x140b4d0d7: add cl, r10b
    rcx = t362;

    // 0x140b4d0da: add cl, bl
    rcx = t372;

    // 0x140b4d0dc: and r11b, sil
    r11 = t373;

    // 0x140b4d0df: or r11b, al
    r11 = t374;

    // 0x140b4d0e2: add r11b, r13b
    r11 = t375;

    // 0x140b4d0e5: sub cl, r11b
    rcx = t376;

    // 0x140b4d0f2: and r8, rax
    r8 = t377;

    // 0x140b4d0f5: movzx eax, cl
    rax = t378;

    // 0x140b4d0f8: shl rax, 0x3a
    rax = t379;

    // 0x140b4d0fc: or r8, rax
    r8 = t380;

    // 0x140b4d0ff: mov rdx, r8
    rdx = v19391;

    // 0x140b4d102: mov r10, rdi
    r10 = v18819;

    // 0x140b4d105: imul rdx, rdi
    rdx = t381;

    // 0x140b4d113: imul rax, rdx
    rax = t382;

    // 0x140b4d121: imul rdi, rdx
    rdi = t383;

    // 0x140b4d125: add rax, r8
    rax = t384;

    // 0x140b4d128: sub rdi, r8
    rdi = t385;

    // 0x140b4d150: mov r11, qword ptr [rbp - 0x100]
    r11 = v16612;

    // 0x140b4d157: imul rdx, r11
    rdx = t386;

    // 0x140b4d15b: add rdx, rdi
    rdx = t387;

    // 0x140b4d15e: mov r12, qword ptr [rbp - 0x50]
    r12 = v16877;

    // 0x140b4d166: add r8, rdi
    r8 = t388;

    // 0x140b4d169: sub r8, rdx
    r8 = v19471;

    // 0x140b4d176: add rsi, r8
    rsi = t389;

    // 0x140b4d183: imul r15, r11
    r15 = t390;

    // 0x140b4d187: lea r8, [rdi + r11]
    r8 = t391;

    // 0x140b4d18b: add r15, rdi
    r15 = t392;

    // 0x140b4d18e: add rax, rdx
    rax = v19418;

    // 0x140b4d191: sub r8, rdx
    r8 = v19503;

    // 0x140b4d194: sub r15, rdx
    r15 = v19505;

    // 0x140b4d197: mov r14, qword ptr [rbp - 0x38]
    r14 = v17057;

    // 0x140b4d19f: add rax, rsi
    rax = v19513;

    // 0x140b4d1a2: sub r8, rsi
    r8 = v19521;

    // 0x140b4d1a5: sub r15, rsi
    r15 = v19529;

    // 0x140b4d1a8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v18372;

    // 0x140b4d1af: or rcx, qword ptr [rbp - 0x20]
    rcx = v17796;

    // 0x140b4d1b7: add rax, r8
    rax = v19543;

    // 0x140b4d1ba: sub r15, r8
    r15 = v19559;

    // 0x140b4d1bd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v17939;

    // 0x140b4d1c5: add r15, rax
    r15 = v19580;

    // 0x140b4d1c8: mov rdx, r10
    rdx = v19400;

    // 0x140b4d1cb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16686;

    // 0x140b4d1ef: add rax, rsi
    rax = v19612;

    // 0x140b4d1f2: sub r8, rsi
    r8 = v19626;

    // 0x140b4d1f5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v16085;

    // 0x140b4d1fc: add rsi, r8
    rsi = v19638;

    // 0x140b4d1ff: mov r13, qword ptr [rbp - 0x68]
    r13 = v18855;

    // 0x140b4d203: mov rdx, r13
    rdx = v19656;

    // 0x140b4d206: mov r11, qword ptr [rbp - 0xa0]
    r11 = v17414;

    // 0x140b4d20d: or rdx, r11
    rdx = v19660;

    // 0x140b4d21e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v14740;

    // 0x140b4d225: mov rdi, r10
    rdi = v19675;

    // 0x140b4d228: imul rdi, rsi
    rdi = t393;

    // 0x140b4d22c: add rdi, r8
    rdi = v19679;

    // 0x140b4d22f: sub rdi, rdx
    rdi = v19683;

    // 0x140b4d232: add rdi, rsi
    rdi = t394;

    // 0x140b4d235: add r8, qword ptr [rbp - 0x98]
    r8 = v16100;

    // 0x140b4d23c: add rax, rdx
    rax = v19669;

    // 0x140b4d23f: sub r8, rdx
    r8 = v19707;

    // 0x140b4d242: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17457;

    // 0x140b4d24a: add rax, rdi
    rax = v19733;

    // 0x140b4d24d: sub r8, rdi
    r8 = v19723;

    // 0x140b4d250: mov rsi, qword ptr [rbp - 0x60]
    rsi = v18397;

    // 0x140b4d258: add r8, rax
    r8 = v19737;

    // 0x140b4d25b: or r12, rbx
    r12 = v19596;

    // 0x140b4d25e: or r12, rcx
    r12 = v19569;

    // 0x140b4d272: mov r9, qword ptr [rbp - 0x70]
    r9 = v16638;

    // 0x140b4d276: sub rax, r9
    rax = t395;

    // 0x140b4d283: add rcx, rax
    rcx = t396;

    // 0x140b4d28a: mov rdi, r10
    rdi = v19675;

    // 0x140b4d28d: sub rdi, r9
    rdi = t397;

    // 0x140b4d290: sub rdi, rcx
    rdi = v19816;

    // 0x140b4d297: add rdi, rcx
    rdi = v19810;

    // 0x140b4d29a: add r9, rdi
    r9 = v19790;

    // 0x140b4d2a4: add rdi, r9
    rdi = v19844;

    // 0x140b4d2b5: mov rcx, r13
    rcx = v19872;

    // 0x140b4d2bc: add rcx, qword ptr [rbp - 0x108]
    rcx = v16199;

    // 0x140b4d2d5: mov rcx, qword ptr [rbp - 8]
    rcx = v16625;

    // 0x140b4d2d9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v17831;

    // 0x140b4d2e0: sub rcx, r11
    rcx = v19909;

    // 0x140b4d2e3: or r12, r14
    r12 = v19537;

    // 0x140b4d2ee: add rcx, r11
    rcx = v19911;

    // 0x140b4d2f9: imul rcx, r10
    rcx = t398;

    // 0x140b4d2fd: add rcx, r13
    rcx = v19964;

    // 0x140b4d304: mov rax, qword ptr [rbp - 0x18]
    rax = v17926;

    // 0x140b4d31c: mov rax, r11
    rax = v19911;

    // 0x140b4d323: mov rcx, r11
    rcx = v19911;

    // 0x140b4d346: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v16053;

    // 0x140b4d34d: mov r10, qword ptr [rbp - 0x120]
    r10 = v16163;

    // 0x140b4d360: mov r14, r11
    r14 = v19911;

    // 0x140b4d377: mov rax, r11
    rax = v19911;

    // 0x140b4d37a: xor rax, r12
    rax = v20125;

    // 0x140b4d381: mov rcx, rax
    rcx = v20136;

    // 0x140b4d388: mov rdx, rax
    rdx = v20136;

    // 0x140b4d3a6: mov rsi, r11
    rsi = v19911;

    // 0x140b4d3a9: xor rsi, rax
    rsi = v20183;

    // 0x140b4d3b0: mov rcx, rsi
    rcx = v20194;

    // 0x140b4d3b7: mov r12, rsi
    r12 = v20194;

    // 0x140b4d3e2: mov rax, r11
    rax = v19911;

    // 0x140b4d3e5: xor rax, r10
    rax = v20250;

    // 0x140b4d3ec: mov rcx, rax
    rcx = v20261;

    // 0x140b4d3f3: mov r12, rax
    r12 = v20261;

    // 0x140b4d41e: xor r11, r10
    r11 = v20317;

    // 0x140b4d425: mov rcx, r11
    rcx = v20326;

    // 0x140b4d42c: mov r12, r11
    r12 = v20326;

    // 0x140b4d465: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17926;

    // 0x140b4d469: mov rdx, rsi
    rdx = v20428;

    // 0x140b4d46f: mov rax, rcx
    rax = v20426;

    // 0x140b4d475: add rax, rsi
    rax = v20442;

    // 0x140b4d481: mov r10, rsi
    r10 = v20472;

    // 0x140b4d48e: and rdx, r9
    rdx = v20482;

    // 0x140b4d4a4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v18096;

    // 0x140b4d4ab: lea rcx, [r14 + rcx - 0x15be6]
    rcx = t399;

    // 0x140b4d4b3: mov r12, qword ptr [rbp - 0xa8]
    r12 = v14364;

    // 0x140b4d4be: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v18403;

    // 0x140b4d4ca: mov rdx, qword ptr [rbp - 0x58]
    rdx = v18564;

    // 0x140b4d4d3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v18670;

    // 0x140b4d4df: mov rdx, qword ptr [rbp - 0x80]
    rdx = v19018;

    // 0x140b4d4fb: mov rdx, qword ptr [rbp - 8]
    rdx = v19943;

    // 0x140b4d521: or rsi, rax
    rsi = v20625;

    // 0x140b4d532: add rax, qword ptr [rbp - 0x28]
    rax = v19968;

    // 0x140b4d536: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v14740;

    // 0x140b4d547: imul rdx, rsi
    rdx = t400;

    // 0x140b4d54b: add rdx, r13
    rdx = v20680;

    // 0x140b4d54e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v17414;

    // 0x140b4d559: mov rsi, qword ptr [rbp - 0x70]
    rsi = v19884;

    // 0x140b4d55d: add rsi, rax
    rsi = v20698;

    // 0x140b4d560: sub rdx, rax
    rdx = v20684;

    // 0x140b4d563: mov rax, qword ptr [rbp - 0x60]
    rax = v18397;

    // 0x140b4d567: mov rbx, qword ptr [rbp - 0x30]
    rbx = v17457;

    // 0x140b4d56b: or rax, rbx
    rax = v20718;

    // 0x140b4d572: add rdx, rsi
    rdx = v20700;

    // 0x140b4d57d: mov rax, qword ptr [rbp - 0xd0]
    rax = v14403;

    // 0x140b4d584: mov rdx, qword ptr [rbp - 0x78]
    rdx = v17865;

    // 0x140b4d588: sub rax, rdx
    rax = v20750;

    // 0x140b4d590: add rax, rdx
    rax = v20752;

    // 0x140b4d5a5: mov rax, qword ptr [rbp - 0x128]
    rax = v16444;

    // 0x140b4d5ac: sub rdx, rax
    rdx = t401;

    // 0x140b4d5b4: add rdx, rax
    rdx = v20787;

    // 0x140b4d5b7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v17086;

    // 0x140b4d5be: sub rsi, rdx
    rsi = t402;

    // 0x140b4d5cb: add rax, rsi
    rax = t403;

    // 0x140b4d5d3: add rax, rdx
    rax = v20801;

    // 0x140b4d5e0: sub rdx, rax
    rdx = t404;

    // 0x140b4d5e7: lea rdi, [rax + rdx]
    rdi = v20833;

    // 0x140b4d5f5: sub rsi, rdi
    rsi = t405;

    // 0x140b4d5fc: add rdi, rsi
    rdi = v20855;

    // 0x140b4d609: sub r8, rdi
    r8 = t406;

    // 0x140b4d60c: mov r10, qword ptr [rbp - 0x20]
    r10 = v17796;

    // 0x140b4d614: mov rdi, qword ptr [rbp - 0x90]
    rdi = v17957;

    // 0x140b4d61b: sub rdi, rax
    rdi = t407;

    // 0x140b4d61e: sub rdi, rdx
    rdi = v20897;

    // 0x140b4d621: sub rdi, rsi
    rdi = v20905;

    // 0x140b4d624: sub rdi, r8
    rdi = v20913;

    // 0x140b4d627: mov r11, rdi
    r11 = v20921;

    // 0x140b4d634: add rdi, r11
    rdi = t408;

    // 0x140b4d637: add rax, qword ptr [rbp - 0xc8]
    rax = t409;

    // 0x140b4d63e: add rax, rdx
    rax = v20941;

    // 0x140b4d641: add rax, rsi
    rax = v20949;

    // 0x140b4d644: add rax, r8
    rax = v20957;

    // 0x140b4d651: add rdx, rax
    rdx = t410;

    // 0x140b4d654: mov r11, qword ptr [rbp - 0x40]
    r11 = v17939;

    // 0x140b4d65c: add rdx, rdi
    rdx = v20975;

    // 0x140b4d671: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16662;

    // 0x140b4d675: imul rax, rdx
    rax = t411;

    // 0x140b4d683: imul rsi, rdx
    rsi = t412;

    // 0x140b4d691: add rdx, rsi
    rdx = t413;

    // 0x140b4d699: sub rsi, rdx
    rsi = v21018;

    // 0x140b4d69c: lea rdi, [rsi + r14]
    rdi = t414;

    // 0x140b4d6a4: sub rsi, rdi
    rsi = v21036;

    // 0x140b4d6b1: add r8, rsi
    r8 = t415;

    // 0x140b4d6b8: sub rsi, r8
    rsi = v21050;

    // 0x140b4d6bb: add r14, rsi
    r14 = t416;

    // 0x140b4d6c2: sub rsi, r14
    rsi = v21072;

    // 0x140b4d6cf: add r9, rsi
    r9 = t417;

    // 0x140b4d6d6: add rax, qword ptr [rbp - 0xc0]
    rax = t418;

    // 0x140b4d6dd: add rax, rdx
    rax = v21114;

    // 0x140b4d6e0: add rax, rdi
    rax = v21122;

    // 0x140b4d6e3: add rax, r8
    rax = v21130;

    // 0x140b4d6e6: add rax, r14
    rax = v21138;

    // 0x140b4d6e9: add rax, r9
    rax = v21146;

    // 0x140b4d6ec: add rax, rcx
    rax = t419;

    // 0x140b4d6f9: add rcx, rax
    rcx = t420;

    // 0x140b4d703: pop rbp
    rbp = v14374;

    // 0x1403aae04: mov rsp, r12
    rsp = v20512;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20525;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20538;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20551;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13562;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20564;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19602;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19759;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20599;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13627;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19864;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13133;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20731;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20766;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v21212;

    // 0x14014ff7b: mov rax, rcx
    rax = v21206;

    // 0x14014ff88: mov r10, rsi
    r10 = v21340;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v21348;

    // 0x14014ff96: mov rcx, r10
    rcx = v21348;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v21262;

    // 0x14014ffa3: xor rbx, r10
    rbx = v21370;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v21386;

    // 0x14014ffb1: or rax, r9
    rax = v21236;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v21435;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v21437;

    // 0x140150003: sub r9, rdx
    r9 = v21457;

    // 0x140150006: mov rdx, rax
    rdx = v21404;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t428;
    *(uint8_t*)0x7fff001fee76 = t429;
    *(uint8_t*)0x7fff001fee75 = t430;
    *(uint8_t*)0x7fff001fee74 = t431;
    *(uint8_t*)0x7fff001fee73 = t432;
    *(uint8_t*)0x7fff001fee72 = t433;
    *(uint8_t*)0x7fff001fee71 = t434;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t435;
    *(uint8_t*)0x7fff001fee96 = t436;
    *(uint8_t*)0x7fff001fee95 = t437;
    *(uint8_t*)0x7fff001fee94 = t438;
    *(uint8_t*)0x7fff001fee93 = t439;
    *(uint8_t*)0x7fff001fee92 = t440;
    *(uint8_t*)0x7fff001fee91 = t441;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t442;
    *(uint8_t*)0x7fff001feece = t443;
    *(uint8_t*)0x7fff001feecd = t444;
    *(uint8_t*)0x7fff001feecc = t445;
    *(uint8_t*)0x7fff001feecb = t446;
    *(uint8_t*)0x7fff001feeca = t447;
    *(uint8_t*)0x7fff001feec9 = t448;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t456;
    *(uint8_t*)0x7fff001fef2e = t457;
    *(uint8_t*)0x7fff001fef2d = t458;
    *(uint8_t*)0x7fff001fef2c = t459;
    *(uint8_t*)0x7fff001fef2b = t460;
    *(uint8_t*)0x7fff001fef2a = t461;
    *(uint8_t*)0x7fff001fef29 = t462;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t463;
    *(uint8_t*)0x7fff001fef3e = t464;
    *(uint8_t*)0x7fff001fef3d = t465;
    *(uint8_t*)0x7fff001fef3c = t466;
    *(uint8_t*)0x7fff001fef3b = t467;
    *(uint8_t*)0x7fff001fef3a = t468;
    *(uint8_t*)0x7fff001fef39 = t469;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t470;
    *(uint8_t*)0x7fff001fef46 = t471;
    *(uint8_t*)0x7fff001fef45 = t472;
    *(uint8_t*)0x7fff001fef44 = t473;
    *(uint8_t*)0x7fff001fef43 = t474;
    *(uint8_t*)0x7fff001fef42 = t475;
    *(uint8_t*)0x7fff001fef41 = t476;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t484;
    *(uint8_t*)0x7fff001fef96 = t485;
    *(uint8_t*)0x7fff001fef95 = t486;
    *(uint8_t*)0x7fff001fef94 = t487;
    *(uint8_t*)0x7fff001fef93 = t488;
    *(uint8_t*)0x7fff001fef92 = t489;
    *(uint8_t*)0x7fff001fef91 = t490;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140469535: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429596ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142959700: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407058fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t477;
    *(uint8_t*)0x7fff001fee36 = t478;
    *(uint8_t*)0x7fff001fee35 = t479;
    *(uint8_t*)0x7fff001fee34 = t480;
    *(uint8_t*)0x7fff001fee33 = t481;
    *(uint8_t*)0x7fff001fee32 = t482;
    *(uint8_t*)0x7fff001fee31 = t483;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14070590f: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x14070591e: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2805;

    // 0x14070593a: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705982: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x38001;

    // 0x140705990: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2882;

    // 0x140705a1e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2994;

    // 0x140705ab7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3314;

    // 0x140705ac5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x504817cca3435fc3;

    // 0x140705ad8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x504817cca3435fc4;

    // 0x140705aee: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v3278;

    // 0x140705b02: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v3392;

    // 0x140705b06: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v3388;

    // 0x140705b27: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3442;

    // 0x140705b31: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3455;

    // 0x140705b55: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3366;

    // 0x140705b5d: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xee;
    *(uint64_t*)0x7fff001fec68 = v3210;

    // 0x140705b67: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xf0;
    *(uint8_t*)0x7fff001fecc6 = 0x13;
    *(uint8_t*)0x7fff001fecc5 = 0xa8;
    *(uint8_t*)0x7fff001fecc4 = 0xe;
    *(uint8_t*)0x7fff001fecc3 = 0x6c;
    *(uint8_t*)0x7fff001fecc2 = 0xe5;
    *(uint8_t*)0x7fff001fecc1 = 0xcf;
    *(uint64_t*)0x7fff001fecc0 = v3553;

    // 0x140705b72: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t519;
    *(uint8_t*)0x7fff001fed0e = t520;
    *(uint8_t*)0x7fff001fed0d = t521;
    *(uint8_t*)0x7fff001fed0c = t522;
    *(uint8_t*)0x7fff001fed0b = t523;
    *(uint8_t*)0x7fff001fed0a = t524;
    *(uint8_t*)0x7fff001fed09 = t525;
    *(uint64_t*)0x7fff001fed08 = v3566;

    // 0x140705b7d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t526;
    *(uint8_t*)0x7fff001fed16 = t527;
    *(uint8_t*)0x7fff001fed15 = t528;
    *(uint8_t*)0x7fff001fed14 = t529;
    *(uint8_t*)0x7fff001fed13 = t530;
    *(uint8_t*)0x7fff001fed12 = t531;
    *(uint8_t*)0x7fff001fed11 = t532;
    *(uint64_t*)0x7fff001fed10 = v3579;

    // 0x140705b88: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3592;

    // 0x140705b93: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t533;
    *(uint8_t*)0x7fff001fedbe = t534;
    *(uint8_t*)0x7fff001fedbd = t535;
    *(uint8_t*)0x7fff001fedbc = t536;
    *(uint8_t*)0x7fff001fedbb = t537;
    *(uint8_t*)0x7fff001fedba = t538;
    *(uint8_t*)0x7fff001fedb9 = t539;
    *(uint64_t*)0x7fff001fedb8 = v3605;

    // 0x140705b9e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t540;
    *(uint8_t*)0x7fff001fecde = t541;
    *(uint8_t*)0x7fff001fecdd = t542;
    *(uint8_t*)0x7fff001fecdc = t543;
    *(uint8_t*)0x7fff001fecdb = t544;
    *(uint8_t*)0x7fff001fecda = t545;
    *(uint8_t*)0x7fff001fecd9 = t546;
    *(uint64_t*)0x7fff001fecd8 = v3618;

    // 0x140705bb3: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v3633;

    // 0x140705bc1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t547;
    *(uint8_t*)0x7fff001fed7e = t548;
    *(uint8_t*)0x7fff001fed7d = t549;
    *(uint8_t*)0x7fff001fed7c = t550;
    *(uint8_t*)0x7fff001fed7b = t551;
    *(uint8_t*)0x7fff001fed7a = t552;
    *(uint8_t*)0x7fff001fed79 = t553;
    *(uint64_t*)0x7fff001fed78 = v3646;

    // 0x140705bcf: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t554;
    *(uint8_t*)0x7fff001fed06 = t555;
    *(uint8_t*)0x7fff001fed05 = t556;
    *(uint8_t*)0x7fff001fed04 = t557;
    *(uint8_t*)0x7fff001fed03 = t558;
    *(uint8_t*)0x7fff001fed02 = t559;
    *(uint8_t*)0x7fff001fed01 = t560;
    *(uint64_t*)0x7fff001fed00 = v3659;

    // 0x140705bdd: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t561;
    *(uint8_t*)0x7fff001fec76 = t562;
    *(uint8_t*)0x7fff001fec75 = t563;
    *(uint8_t*)0x7fff001fec74 = t564;
    *(uint8_t*)0x7fff001fec73 = t565;
    *(uint8_t*)0x7fff001fec72 = t566;
    *(uint8_t*)0x7fff001fec71 = t567;
    *(uint64_t*)0x7fff001fec70 = v3672;

    // 0x140705beb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t568;
    *(uint8_t*)0x7fff001fecce = t569;
    *(uint8_t*)0x7fff001feccd = t570;
    *(uint8_t*)0x7fff001feccc = t571;
    *(uint8_t*)0x7fff001feccb = t572;
    *(uint8_t*)0x7fff001fecca = t573;
    *(uint8_t*)0x7fff001fecc9 = t574;
    *(uint64_t*)0x7fff001fecc8 = v3685;

    // 0x140705bf6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3698;

    // 0x140705c0a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3631;

    // 0x140705c11: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3733;

    // 0x140705c33: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3776;

    // 0x140705c4d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3831;

    // 0x140705c67: mov dword ptr [rbp - 0x5c], eax
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140705c70: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3874;

    // 0x140705c7a: cmp al, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140705c82: cmp sil, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x140705c9d: cmp bl, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140705ca7: test bl, 5
    *(bytes<0>*)<sym> = 0x4;

    // 0x140705cb2: cmp dl, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x140705cc2: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3852;

    // 0x140705cce: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4060;

    // 0x140705cda: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4080;

    // 0x140705d0f: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705d15: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705d5a: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705de6: cmp edi, eax
    *(bytes<0>*)<sym> = 0x10a0c;

    // 0x140705dec: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfffe8737;

    // 0x140705e1f: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x8400;

    // 0x140705e26: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x4a39;

    // 0x140705e7a: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1002;

    // 0x140705e80: cmp esi, edx
    *(bytes<0>*)<sym> = 0x3839;

    // 0x140705ec0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffffcd08;

    // 0x140705f2d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705f30: adc eax, 0
    *(bytes<0>*)<sym> = t575;

    // 0x140705f59: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5127;

    // 0x140705f85: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705f8c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x3;

    // 0x140705fd5: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v5258;

    // 0x140705fec: cmp sil, r9b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140705ff7: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070602f: cmp r14b, r13b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140706039: test dil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x140706047: cmp r9b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070605a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140706091: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5615;

    // 0x1407060ba: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v5665;

    // 0x1407060c9: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407060d1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070613a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x1;
    *(uint8_t*)0x7fff001fecd2 = 0x3d;
    *(uint8_t*)0x7fff001fecd1 = 0xef;
    *(uint64_t*)0x7fff001fecd0 = v5840;

    // 0x140706146: mov dword ptr [rbp - 0x148], esi
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x4f;
    *(uint32_t*)0x7fff001fece8 = 0x4f;

    // 0x140706150: cmp edx, 1
    *(bytes<0>*)<sym> = 0x1efb6;

    // 0x14070615c: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x1;
    *(uint8_t*)0x7fff001fec7a = 0x3d;
    *(uint8_t*)0x7fff001fec79 = 0xef;
    *(uint64_t*)0x7fff001fec78 = v5906;

    // 0x140706163: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001fecf3 = 0x1;
    *(uint8_t*)0x7fff001fecf2 = 0x3d;
    *(uint8_t*)0x7fff001fecf1 = 0xef;
    *(uint8_t*)0x7fff001fecf0 = 0xb7;
    *(uint32_t*)0x7fff001fecf0 = 0x13defb7;

    // 0x14070628d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xf8854da97fcf5554;

    // 0x140706293: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6255;

    // 0x1407063d9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6623;

    // 0x14070641f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070642f: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6729;

    // 0x140706569: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v7094;

    // 0x140706574: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v7109;

    // 0x14070657e: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x1f;
    *(uint8_t*)0x7fff001fec85 = 0x63;
    *(uint8_t*)0x7fff001fec84 = 0xd6;
    *(uint8_t*)0x7fff001fec83 = 0x93;
    *(uint8_t*)0x7fff001fec82 = 0x8;
    *(uint8_t*)0x7fff001fec81 = 0xac;
    *(uint64_t*)0x7fff001fec80 = v7124;

    // 0x140706597: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v7159;

    // 0x1407065e0: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v7246;

    // 0x140706618: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7308;

    // 0x140706668: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7415;

    // 0x1407066ad: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7502;

    // 0x1407066f7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xce8952ba6192cc2f;

    // 0x1407066fd: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v7613;

    // 0x14070673b: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xc6;
    *(uint8_t*)0x7fff001fec8e = 0x48;
    *(uint8_t*)0x7fff001fec8d = 0xdf;
    *(uint8_t*)0x7fff001fec8c = 0xd5;
    *(uint8_t*)0x7fff001fec8b = 0x8e;
    *(uint8_t*)0x7fff001fec8a = 0x4e;
    *(uint8_t*)0x7fff001fec89 = 0x90;
    *(uint64_t*)0x7fff001fec88 = v7688;

    // 0x14070679e: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xab;
    *(uint8_t*)0x7fff001fec96 = 0x2b;
    *(uint8_t*)0x7fff001fec95 = 0x36;
    *(uint8_t*)0x7fff001fec94 = 0x31;
    *(uint8_t*)0x7fff001fec93 = 0xd0;
    *(uint8_t*)0x7fff001fec92 = 0x5e;
    *(uint8_t*)0x7fff001fec91 = 0x5d;
    *(uint64_t*)0x7fff001fec90 = v7811;

    // 0x140706820: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7962;

    // 0x140706824: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7793;

    // 0x14070685e: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v8039;

    // 0x1407068b4: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v7895;

    // 0x1407068d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8169;

    // 0x1407068e3: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v7730;

    // 0x14070690d: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v8117;

    // 0x140706914: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t576;
    *(uint8_t*)0x7fff001fed0e = t577;
    *(uint8_t*)0x7fff001fed0d = t578;
    *(uint8_t*)0x7fff001fed0c = t579;
    *(uint8_t*)0x7fff001fed0b = t580;
    *(uint8_t*)0x7fff001fed0a = t581;
    *(uint8_t*)0x7fff001fed09 = t582;
    *(uint64_t*)0x7fff001fed08 = v8260;

    // 0x14070693e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t583;
    *(uint8_t*)0x7fff001fed16 = t584;
    *(uint8_t*)0x7fff001fed15 = t585;
    *(uint8_t*)0x7fff001fed14 = t586;
    *(uint8_t*)0x7fff001fed13 = t587;
    *(uint8_t*)0x7fff001fed12 = t588;
    *(uint8_t*)0x7fff001fed11 = t589;
    *(uint64_t*)0x7fff001fed10 = v8295;

    // 0x140706996: cmp rsi, rbx
    *(bytes<0>*)<sym> = t590;

    // 0x1407069a0: cmp r9, r14
    *(bytes<0>*)<sym> = t591;

    // 0x1407069a3: adc r10d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1407069ad: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v8435;

    // 0x1407069d5: cmp rdx, r8
    *(bytes<0>*)<sym> = v8357;

    // 0x140706a1b: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v8569;

    // 0x140706a2c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t593;
    *(uint8_t*)0x7fff001fed26 = t594;
    *(uint8_t*)0x7fff001fed25 = t595;
    *(uint8_t*)0x7fff001fed24 = t596;
    *(uint8_t*)0x7fff001fed23 = t597;
    *(uint8_t*)0x7fff001fed22 = t598;
    *(uint8_t*)0x7fff001fed21 = t599;
    *(uint64_t*)0x7fff001fed20 = v8598;

    // 0x140706a44: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v8631;

    // 0x140706a71: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t600;
    *(uint8_t*)0x7fff001fed2e = t601;
    *(uint8_t*)0x7fff001fed2d = t602;
    *(uint8_t*)0x7fff001fed2c = t603;
    *(uint8_t*)0x7fff001fed2b = t604;
    *(uint8_t*)0x7fff001fed2a = t605;
    *(uint8_t*)0x7fff001fed29 = t606;
    *(uint64_t*)0x7fff001fed28 = v8686;

    // 0x140706a7b: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6393;

    // 0x140706a85: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xfffffffffec2104a;

    // 0x140706a8c: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140706b45: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140706b49: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8918;

    // 0x140706b5b: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v8946;

    // 0x140706bc7: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t607;
    *(uint8_t*)0x7fff001fecb6 = t608;
    *(uint8_t*)0x7fff001fecb5 = t609;
    *(uint8_t*)0x7fff001fecb4 = t610;
    *(uint8_t*)0x7fff001fecb3 = t611;
    *(uint8_t*)0x7fff001fecb2 = t612;
    *(uint8_t*)0x7fff001fecb1 = t613;
    *(uint64_t*)0x7fff001fecb0 = v9119;

    // 0x140706c2e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t614;
    *(uint8_t*)0x7fff001fedf6 = t615;
    *(uint8_t*)0x7fff001fedf5 = t616;
    *(uint8_t*)0x7fff001fedf4 = t617;
    *(uint8_t*)0x7fff001fedf3 = t618;
    *(uint8_t*)0x7fff001fedf2 = t619;
    *(uint8_t*)0x7fff001fedf1 = t620;
    *(uint64_t*)0x7fff001fedf0 = v9211;

    // 0x140706c86: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v9298;

    // 0x140706cb0: cmp rcx, rdx
    *(bytes<0>*)<sym> = v9317;

    // 0x140706cb6: cmp rdx, r10
    *(bytes<0>*)<sym> = v9321;

    // 0x140706d03: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v9454;

    // 0x140706d36: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v9516;

    // 0x140706d47: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9533;

    // 0x140706d75: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9598;

    // 0x140706d8c: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v9440;

    // 0x140706de0: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x4;

    // 0x140706de7: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140706dec: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140706df5: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v9708;

    // 0x140706e24: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140706e4a: cmp byte ptr [rbp - 0x18], bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140706e54: test r12b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x140706e62: cmp dil, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140706e6d: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140706e79: cmp dl, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140706e7e: test al, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x140706eb0: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10116;

    // 0x140706ec6: cmp rsi, rax
    *(bytes<0>*)<sym> = v10103;

    // 0x140706ecc: cmp rax, rdi
    *(bytes<0>*)<sym> = v10134;

    // 0x140706f62: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t621;
    *(uint8_t*)0x7fff001fed06 = t622;
    *(uint8_t*)0x7fff001fed05 = t623;
    *(uint8_t*)0x7fff001fed04 = t624;
    *(uint8_t*)0x7fff001fed03 = t625;
    *(uint8_t*)0x7fff001fed02 = t626;
    *(uint8_t*)0x7fff001fed01 = t627;
    *(uint64_t*)0x7fff001fed00 = v10340;

    // 0x140706fe0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10470;

    // 0x140707005: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070700b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070701e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v10569;

    // 0x140707068: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10644;

    // 0x14070707a: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v10661;

    // 0x14070709a: cmp byte ptr [rbp - 0xa8], dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407070a7: cmp dl, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1407070d5: cmp byte ptr [rbp - 0x18], r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407070df: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407070ed: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1407070fa: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x140707121: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10904;

    // 0x140707182: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x3a2ddb00;

    // 0x140707191: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v11056;

    // 0x1407071a1: mov dword ptr [rbp - 0x54], edi
    *(uint32_t*)0x7fff001feddc = 0x2717;

    // 0x1407071b0: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v11100;

    // 0x1407071e5: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407071ed: cmp r10d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070724c: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140707295: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x4a39;

    // 0x1407072ad: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1407072c0: mov dword ptr [rbp - 0xa0], r10d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1407072d2: mov dword ptr [rbp - 0xf8], r8d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1407072e0: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x1cb;

    // 0x14070732f: mov dword ptr [rbp - 0x144], ebx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x66;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x6600;

    // 0x140707337: mov dword ptr [rbp - 0x118], edx
    *(uint32_t*)0x7fff001fed18 = 0xb039;

    // 0x140707340: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x66;
    *(uint64_t*)0x7fff001fecb8 = v11703;

    // 0x14070734c: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = 0x2c39;

    // 0x140707363: cmp r13d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x10a0c;

    // 0x14070736e: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0xfffecd0e;

    // 0x140707386: mov qword ptr [r13 + r12], rcx
    *(uint8_t*)0x7fff001fec57 = t628;
    *(uint8_t*)0x7fff001fec56 = t629;
    *(uint8_t*)0x7fff001fec55 = t630;
    *(uint8_t*)0x7fff001fec54 = t631;
    *(uint8_t*)0x7fff001fec53 = t632;
    *(uint8_t*)0x7fff001fec52 = t633;
    *(uint8_t*)0x7fff001fec51 = t634;
    *(uint64_t*)0x7fff001fec50 = v11789;

    // 0x14070739d: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fec57 = t635;
    *(uint8_t*)0x7fff001fec56 = t636;
    *(uint8_t*)0x7fff001fec55 = t637;
    *(uint8_t*)0x7fff001fec54 = t638;
    *(uint8_t*)0x7fff001fec53 = t639;
    *(uint8_t*)0x7fff001fec52 = t640;
    *(uint8_t*)0x7fff001fec51 = t641;
    *(uint64_t*)0x7fff001fec50 = v11816;

    // 0x1407073db: shr dword ptr [rbp - 0x18], 9
    *(uint32_t*)0x7fff001fee18 = 0x33;

    // 0x1407073e8: cmp dword ptr [rbp - 0xa0], r9d
    *(bytes<0>*)<sym> = 0xffff9a00;

    // 0x14070742c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070745f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x8400;

    // 0x140707466: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x6600;

    // 0x1407074ad: cmp esi, edx
    *(bytes<0>*)<sym> = 0x4842;

    // 0x1407074b3: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x17721;

    // 0x14070751d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffff6ff9;

    // 0x14070757d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xffffffff5ec61679;

    // 0x140707583: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407076dc: cmp edx, edi
    *(bytes<0>*)<sym> = 0x1efb6;

    // 0x1407078a2: cmp r9, qword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = v13493;

    // 0x1407078b7: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v13510;

    // 0x1407078c2: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t642;
    *(uint8_t*)0x7fff001fee4e = t643;
    *(uint8_t*)0x7fff001fee4d = t644;
    *(uint8_t*)0x7fff001fee4c = t645;
    *(uint8_t*)0x7fff001fee4b = t646;
    *(uint8_t*)0x7fff001fee4a = t647;
    *(uint8_t*)0x7fff001fee49 = t648;
    *(uint64_t*)0x7fff001fee48 = v13523;

    // 0x1407078ce: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t649;
    *(uint8_t*)0x7fff001fee76 = t650;
    *(uint8_t*)0x7fff001fee75 = t651;
    *(uint8_t*)0x7fff001fee74 = t652;
    *(uint8_t*)0x7fff001fee73 = t653;
    *(uint8_t*)0x7fff001fee72 = t654;
    *(uint8_t*)0x7fff001fee71 = t655;
    *(uint64_t*)0x7fff001fee70 = v13536;

    // 0x1407078da: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t656;
    *(uint8_t*)0x7fff001fee8e = t657;
    *(uint8_t*)0x7fff001fee8d = t658;
    *(uint8_t*)0x7fff001fee8c = t659;
    *(uint8_t*)0x7fff001fee8b = t660;
    *(uint8_t*)0x7fff001fee8a = t661;
    *(uint8_t*)0x7fff001fee89 = t662;
    *(uint64_t*)0x7fff001fee88 = v13549;

    // 0x1407078e6: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t663;
    *(uint8_t*)0x7fff001fee96 = t664;
    *(uint8_t*)0x7fff001fee95 = t665;
    *(uint8_t*)0x7fff001fee94 = t666;
    *(uint8_t*)0x7fff001fee93 = t667;
    *(uint8_t*)0x7fff001fee92 = t668;
    *(uint8_t*)0x7fff001fee91 = t669;
    *(uint64_t*)0x7fff001fee90 = v13562;

    // 0x1407078f2: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t670;
    *(uint8_t*)0x7fff001feece = t671;
    *(uint8_t*)0x7fff001feecd = t672;
    *(uint8_t*)0x7fff001feecc = t673;
    *(uint8_t*)0x7fff001feecb = t674;
    *(uint8_t*)0x7fff001feeca = t675;
    *(uint8_t*)0x7fff001feec9 = t676;
    *(uint64_t*)0x7fff001feec8 = v13575;

    // 0x1407078fe: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t677;
    *(uint8_t*)0x7fff001fef2e = t678;
    *(uint8_t*)0x7fff001fef2d = t679;
    *(uint8_t*)0x7fff001fef2c = t680;
    *(uint8_t*)0x7fff001fef2b = t681;
    *(uint8_t*)0x7fff001fef2a = t682;
    *(uint8_t*)0x7fff001fef29 = t683;
    *(uint64_t*)0x7fff001fef28 = v13588;

    // 0x14070790d: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v13601;

    // 0x14070791c: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t684;
    *(uint8_t*)0x7fff001fef46 = t685;
    *(uint8_t*)0x7fff001fef45 = t686;
    *(uint8_t*)0x7fff001fef44 = t687;
    *(uint8_t*)0x7fff001fef43 = t688;
    *(uint8_t*)0x7fff001fef42 = t689;
    *(uint8_t*)0x7fff001fef41 = t690;
    *(uint64_t*)0x7fff001fef40 = v13614;

    // 0x14070792b: mov qword ptr [r12 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13627;

    // 0x140707933: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t691;
    *(uint8_t*)0x7fff001fef66 = t692;
    *(uint8_t*)0x7fff001fef65 = t693;
    *(uint8_t*)0x7fff001fef64 = t694;
    *(uint8_t*)0x7fff001fef63 = t695;
    *(uint8_t*)0x7fff001fef62 = t696;
    *(uint8_t*)0x7fff001fef61 = t697;
    *(uint64_t*)0x7fff001fef60 = v12911;

    // 0x14070793b: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13133;

    // 0x140707987: sub r10d, eax
    *(bytes<0>*)<sym> = t698;

    // 0x140707999: cmp rcx, r9
    *(bytes<0>*)<sym> = t699;

    // 0x1407079a0: cmp rax, r9
    *(bytes<0>*)<sym> = t700;

    // 0x1407079a3: adc r11d, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x1407079da: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t702;
    *(uint8_t*)0x7fff001fef96 = t703;
    *(uint8_t*)0x7fff001fef95 = t704;
    *(uint8_t*)0x7fff001fef94 = t705;
    *(uint8_t*)0x7fff001fef93 = t706;
    *(uint8_t*)0x7fff001fef92 = t707;
    *(uint8_t*)0x7fff001fef91 = t708;
    *(uint64_t*)0x7fff001fef90 = v13920;

    // 0x140707ab9: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14151;

    // 0x140b4c14a: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v14374;

    // 0x140b4c165: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t716;
    *(uint8_t*)0x7fff001fed66 = t717;
    *(uint8_t*)0x7fff001fed65 = t718;
    *(uint8_t*)0x7fff001fed64 = t719;
    *(uint8_t*)0x7fff001fed63 = t720;
    *(uint8_t*)0x7fff001fed62 = t721;
    *(uint8_t*)0x7fff001fed61 = t722;
    *(uint64_t*)0x7fff001fed60 = v14403;

    // 0x140b4c18d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeefb8de0e374e828;

    // 0x140b4c196: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14444;

    // 0x140b4c1b8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t723;
    *(uint8_t*)0x7fff001fedce = t724;
    *(uint8_t*)0x7fff001fedcd = t725;
    *(uint8_t*)0x7fff001fedcc = t726;
    *(uint8_t*)0x7fff001fedcb = t727;
    *(uint8_t*)0x7fff001fedca = t728;
    *(uint8_t*)0x7fff001fedc9 = t729;
    *(uint64_t*)0x7fff001fedc8 = v14479;

    // 0x140b4c1bc: cmp rcx, rax
    *(bytes<0>*)<sym> = t730;

    // 0x140b4c1bf: adc edx, 0
    *(bytes<0>*)<sym> = t731;

    // 0x140b4c1ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe0789c0f2f74e8d4;

    // 0x140b4c1f5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14578;

    // 0x140b4c210: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t732;
    *(uint8_t*)0x7fff001fee2e = t733;
    *(uint8_t*)0x7fff001fee2d = t734;
    *(uint8_t*)0x7fff001fee2c = t735;
    *(uint8_t*)0x7fff001fee2b = t736;
    *(uint8_t*)0x7fff001fee2a = t737;
    *(uint8_t*)0x7fff001fee29 = t738;
    *(uint64_t*)0x7fff001fee28 = v14401;

    // 0x140b4c21a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t739;
    *(uint8_t*)0x7fff001fede6 = t740;
    *(uint8_t*)0x7fff001fede5 = t741;
    *(uint8_t*)0x7fff001fede4 = t742;
    *(uint8_t*)0x7fff001fede3 = t743;
    *(uint8_t*)0x7fff001fede2 = t744;
    *(uint8_t*)0x7fff001fede1 = t745;
    *(uint64_t*)0x7fff001fede0 = v14648;

    // 0x140b4c292: mov ebx, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x140b4c2c4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v14364;

    // 0x140b4c30b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t747;
    *(uint8_t*)0x7fff001fed7e = t748;
    *(uint8_t*)0x7fff001fed7d = t749;
    *(uint8_t*)0x7fff001fed7c = t750;
    *(uint8_t*)0x7fff001fed7b = t751;
    *(uint8_t*)0x7fff001fed7a = t752;
    *(uint8_t*)0x7fff001fed79 = t753;
    *(uint64_t*)0x7fff001fed78 = v14740;

    // 0x140b4c3a1: mov ebx, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x140b4c3c0: movzx eax, bl
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x140b4c3c3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t757;
    *(uint8_t*)0x7fff001fee06 = t758;
    *(uint8_t*)0x7fff001fee05 = t759;
    *(uint8_t*)0x7fff001fee04 = t760;
    *(uint8_t*)0x7fff001fee03 = t761;
    *(uint8_t*)0x7fff001fee02 = t762;
    *(uint8_t*)0x7fff001fee01 = t763;
    *(uint64_t*)0x7fff001fee00 = v15157;

    // 0x140b4c3df: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb684efe08c819ed0;

    // 0x140b4c3e6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v15203;

    // 0x140b4c404: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t764;
    *(uint8_t*)0x7fff001fedbe = t765;
    *(uint8_t*)0x7fff001fedbd = t766;
    *(uint8_t*)0x7fff001fedbc = t767;
    *(uint8_t*)0x7fff001fedbb = t768;
    *(uint8_t*)0x7fff001fedba = t769;
    *(uint8_t*)0x7fff001fedb9 = t770;
    *(uint64_t*)0x7fff001fedb8 = v15262;

    // 0x140b4c423: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v15292;

    // 0x140b4c4b7: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v15436;

    // 0x140b4c4ce: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v15466;

    // 0x140b4c4d8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15493;

    // 0x140b4c4ec: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v15521;

    // 0x140b4c4f3: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t771;
    *(uint8_t*)0x7fff001fee2e = t772;
    *(uint8_t*)0x7fff001fee2d = t773;
    *(uint8_t*)0x7fff001fee2c = t774;
    *(uint8_t*)0x7fff001fee2b = t775;
    *(uint8_t*)0x7fff001fee2a = t776;
    *(uint8_t*)0x7fff001fee29 = t777;
    *(uint64_t*)0x7fff001fee28 = v15540;

    // 0x140b4c4fa: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15559;

    // 0x140b4c54e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15688;

    // 0x140b4c5d8: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v15867;

    // 0x140b4c634: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15984;

    // 0x140b4c672: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xc7;
    *(uint8_t*)0x7fff001fed86 = 0x65;
    *(uint8_t*)0x7fff001fed85 = 0x79;
    *(uint8_t*)0x7fff001fed84 = 0xa5;
    *(uint8_t*)0x7fff001fed83 = 0xcf;
    *(uint8_t*)0x7fff001fed82 = 0x7c;
    *(uint8_t*)0x7fff001fed81 = 0x49;
    *(uint64_t*)0x7fff001fed80 = v16053;

    // 0x140b4c697: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16085;

    // 0x140b4c6ac: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v16100;

    // 0x140b4c6dd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v16163;

    // 0x140b4c790: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t778;
    *(uint8_t*)0x7fff001fed2e = t779;
    *(uint8_t*)0x7fff001fed2d = t780;
    *(uint8_t*)0x7fff001fed2c = t781;
    *(uint8_t*)0x7fff001fed2b = t782;
    *(uint8_t*)0x7fff001fed2a = t783;
    *(uint8_t*)0x7fff001fed29 = t784;
    *(uint64_t*)0x7fff001fed28 = v16199;

    // 0x140b4c7d6: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t785;
    *(uint8_t*)0x7fff001fed0e = t786;
    *(uint8_t*)0x7fff001fed0d = t787;
    *(uint8_t*)0x7fff001fed0c = t788;
    *(uint8_t*)0x7fff001fed0b = t789;
    *(uint8_t*)0x7fff001fed0a = t790;
    *(uint8_t*)0x7fff001fed09 = t791;
    *(uint64_t*)0x7fff001fed08 = v16444;

    // 0x140b4c82b: cmp r8, rax
    *(bytes<0>*)<sym> = t792;

    // 0x140b4c831: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x10;
    *(uint8_t*)0x7fff001fed6e = 0x7f;
    *(uint8_t*)0x7fff001fed6d = 0xa8;
    *(uint8_t*)0x7fff001fed6c = 0x9c;
    *(uint8_t*)0x7fff001fed6b = 0xd4;
    *(uint8_t*)0x7fff001fed6a = 0x7a;
    *(uint8_t*)0x7fff001fed69 = 0xfa;
    *(uint64_t*)0x7fff001fed68 = v16556;

    // 0x140b4c83c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t793;
    *(uint8_t*)0x7fff001fedd6 = t794;
    *(uint8_t*)0x7fff001fedd5 = t795;
    *(uint8_t*)0x7fff001fedd4 = t796;
    *(uint8_t*)0x7fff001fedd3 = t797;
    *(uint8_t*)0x7fff001fedd2 = t798;
    *(uint8_t*)0x7fff001fedd1 = t799;
    *(uint64_t*)0x7fff001fedd0 = v16569;

    // 0x140b4c844: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t800;
    *(uint8_t*)0x7fff001fedde = t801;
    *(uint8_t*)0x7fff001feddd = t802;
    *(uint8_t*)0x7fff001feddc = t803;
    *(uint8_t*)0x7fff001feddb = t804;
    *(uint8_t*)0x7fff001fedda = t805;
    *(uint8_t*)0x7fff001fedd9 = t806;
    *(uint64_t*)0x7fff001fedd8 = v16582;

    // 0x140b4c857: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t807;
    *(uint8_t*)0x7fff001fedb6 = t808;
    *(uint8_t*)0x7fff001fedb5 = t809;
    *(uint8_t*)0x7fff001fedb4 = t810;
    *(uint8_t*)0x7fff001fedb3 = t811;
    *(uint8_t*)0x7fff001fedb2 = t812;
    *(uint8_t*)0x7fff001fedb1 = t813;
    *(uint64_t*)0x7fff001fedb0 = v16599;

    // 0x140b4c862: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t814;
    *(uint8_t*)0x7fff001fed36 = t815;
    *(uint8_t*)0x7fff001fed35 = t816;
    *(uint8_t*)0x7fff001fed34 = t817;
    *(uint8_t*)0x7fff001fed33 = t818;
    *(uint8_t*)0x7fff001fed32 = t819;
    *(uint8_t*)0x7fff001fed31 = t820;
    *(uint64_t*)0x7fff001fed30 = v16612;

    // 0x140b4c870: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t821;
    *(uint8_t*)0x7fff001fee2e = t822;
    *(uint8_t*)0x7fff001fee2d = t823;
    *(uint8_t*)0x7fff001fee2c = t824;
    *(uint8_t*)0x7fff001fee2b = t825;
    *(uint8_t*)0x7fff001fee2a = t826;
    *(uint8_t*)0x7fff001fee29 = t827;
    *(uint64_t*)0x7fff001fee28 = v16625;

    // 0x140b4c87b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t828;
    *(uint8_t*)0x7fff001fedc6 = t829;
    *(uint8_t*)0x7fff001fedc5 = t830;
    *(uint8_t*)0x7fff001fedc4 = t831;
    *(uint8_t*)0x7fff001fedc3 = t832;
    *(uint8_t*)0x7fff001fedc2 = t833;
    *(uint8_t*)0x7fff001fedc1 = t834;
    *(uint64_t*)0x7fff001fedc0 = v16638;

    // 0x140b4c899: and eax, ebx
    *(bytes<0>*)<sym> = t835;

    // 0x140b4c89e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t836;
    *(uint8_t*)0x7fff001fedee = t837;
    *(uint8_t*)0x7fff001feded = t838;
    *(uint8_t*)0x7fff001fedec = t839;
    *(uint8_t*)0x7fff001fedeb = t840;
    *(uint8_t*)0x7fff001fedea = t841;
    *(uint8_t*)0x7fff001fede9 = t842;
    *(uint64_t*)0x7fff001fede8 = v16662;

    // 0x140b4c956: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16877;

    // 0x140b4c97e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v16686;

    // 0x140b4c9b3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x999cffe28dd86950;

    // 0x140b4c9e7: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17057;

    // 0x140b4c9f5: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x6a;
    *(uint8_t*)0x7fff001fed1e = 0x62;
    *(uint8_t*)0x7fff001fed1d = 0xc1;
    *(uint8_t*)0x7fff001fed1c = 0x53;
    *(uint8_t*)0x7fff001fed1b = 0xf3;
    *(uint8_t*)0x7fff001fed1a = 0xb7;
    *(uint8_t*)0x7fff001fed19 = 0xaf;
    *(uint64_t*)0x7fff001fed18 = v17086;

    // 0x140b4cb0a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17414;

    // 0x140b4cb2e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17457;

    // 0x140b4cbfe: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t843;
    *(uint8_t*)0x7fff001fedae = t844;
    *(uint8_t*)0x7fff001fedad = t845;
    *(uint8_t*)0x7fff001fedac = t846;
    *(uint8_t*)0x7fff001fedab = t847;
    *(uint8_t*)0x7fff001fedaa = t848;
    *(uint8_t*)0x7fff001feda9 = t849;
    *(uint64_t*)0x7fff001feda8 = v16595;

    // 0x140b4cc40: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x1d;
    *(uint8_t*)0x7fff001fed56 = 0xbd;
    *(uint8_t*)0x7fff001fed55 = 0xbe;
    *(uint8_t*)0x7fff001fed54 = 0xc;
    *(uint8_t*)0x7fff001fed53 = 0xfc;
    *(uint8_t*)0x7fff001fed52 = 0xf;
    *(uint8_t*)0x7fff001fed51 = 0xa2;
    *(uint64_t*)0x7fff001fed50 = v16081;

    // 0x140b4cc4d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17796;

    // 0x140b4cc6d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17831;

    // 0x140b4cc86: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v17848;

    // 0x140b4cc9f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17865;

    // 0x140b4cce1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17926;

    // 0x140b4ccf2: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t850;
    *(uint8_t*)0x7fff001feda6 = t851;
    *(uint8_t*)0x7fff001feda5 = t852;
    *(uint8_t*)0x7fff001feda4 = t853;
    *(uint8_t*)0x7fff001feda3 = t854;
    *(uint8_t*)0x7fff001feda2 = t855;
    *(uint8_t*)0x7fff001feda1 = t856;
    *(uint64_t*)0x7fff001feda0 = v17957;

    // 0x140b4cd3e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17939;

    // 0x140b4cd45: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t857;
    *(uint8_t*)0x7fff001fed3e = t858;
    *(uint8_t*)0x7fff001fed3d = t859;
    *(uint8_t*)0x7fff001fed3c = t860;
    *(uint8_t*)0x7fff001fed3b = t861;
    *(uint8_t*)0x7fff001fed3a = t862;
    *(uint8_t*)0x7fff001fed39 = t863;
    *(uint64_t*)0x7fff001fed38 = v18096;

    // 0x140b4ce41: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18372;

    // 0x140b4ce55: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18403;

    // 0x140b4ce9c: cmp r9, rsi
    *(bytes<0>*)<sym> = t864;

    // 0x140b4ce9f: adc eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t865;

    // 0x140b4ced2: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18564;

    // 0x140b4cf17: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18397;

    // 0x140b4cf1e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t866;
    *(uint8_t*)0x7fff001fedae = t867;
    *(uint8_t*)0x7fff001fedad = t868;
    *(uint8_t*)0x7fff001fedac = t869;
    *(uint8_t*)0x7fff001fedab = t870;
    *(uint8_t*)0x7fff001fedaa = t871;
    *(uint8_t*)0x7fff001feda9 = t872;
    *(uint64_t*)0x7fff001feda8 = v18670;

    // 0x140b4cf2d: lea r11d, [rcx + r8]
    *(bytes<0>*)<sym> = t873;

    // 0x140b4cf36: and r11d, esi
    *(bytes<0>*)<sym> = t874;

    // 0x140b4cf42: cmp r8d, r11d
    *(bytes<0>*)<sym> = t875;

    // 0x140b4cf49: add eax, edi
    *(bytes<0>*)<sym> = t876;

    // 0x140b4cf5c: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t877;

    // 0x140b4cf6a: movzx eax, dil
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x140b4cfb5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18855;

    // 0x140b4cfef: cmp r14, 1
    *(bytes<0>*)<sym> = t880;

    // 0x140b4cff3: adc ecx, 0
    *(bytes<0>*)<sym> = t881;

    // 0x140b4d028: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t882;
    *(uint8_t*)0x7fff001fedb6 = t883;
    *(uint8_t*)0x7fff001fedb5 = t884;
    *(uint8_t*)0x7fff001fedb4 = t885;
    *(uint8_t*)0x7fff001fedb3 = t886;
    *(uint8_t*)0x7fff001fedb2 = t887;
    *(uint8_t*)0x7fff001fedb1 = t888;
    *(uint64_t*)0x7fff001fedb0 = v19018;

    // 0x140b4d036: or eax, r9d
    *(bytes<0>*)<sym> = t889;

    // 0x140b4d039: lea r8d, [rcx + r9]
    *(bytes<0>*)<sym> = t889;

    // 0x140b4d04a: and r10d, esi
    *(bytes<0>*)<sym> = t890;

    // 0x140b4d064: lea r13d, [r9 + r14]
    *(bytes<0>*)<sym> = t891;

    // 0x140b4d068: or r9d, r14d
    *(bytes<0>*)<sym> = t891;

    // 0x140b4d06d: cmp eax, r10d
    *(bytes<0>*)<sym> = t892;

    // 0x140b4d076: cmp r8d, r10d
    *(bytes<0>*)<sym> = t892;

    // 0x140b4d07d: add r13d, ebx
    *(bytes<0>*)<sym> = t893;

    // 0x140b4d083: and eax, esi
    *(bytes<0>*)<sym> = t894;

    // 0x140b4d085: sub r13d, r9d
    *(bytes<0>*)<sym> = t895;

    // 0x140b4d088: sub r13d, r11d
    *(bytes<0>*)<sym> = t896;

    // 0x140b4d08b: and esi, r13d
    *(bytes<0>*)<sym> = t897;

    // 0x140b4d0a6: cmp r15d, eax
    *(bytes<0>*)<sym> = t898;

    // 0x140b4d0ad: add r14d, ebx
    *(bytes<0>*)<sym> = t899;

    // 0x140b4d0b0: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t900;

    // 0x140b4d0c1: cmp esi, eax
    *(bytes<0>*)<sym> = t901;

    // 0x140b4d0c6: add r9d, r11d
    *(bytes<0>*)<sym> = t902;

    // 0x140b4d0c9: neg r9d
    *(bytes<0>*)<sym> = t903;

    // 0x140b4d0cc: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t904;

    // 0x140b4d0f5: movzx eax, cl
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x140b4d2c3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t907;
    *(uint8_t*)0x7fff001fedc6 = t908;
    *(uint8_t*)0x7fff001fedc5 = t909;
    *(uint8_t*)0x7fff001fedc4 = t910;
    *(uint8_t*)0x7fff001fedc3 = t911;
    *(uint8_t*)0x7fff001fedc2 = t912;
    *(uint8_t*)0x7fff001fedc1 = t913;
    *(uint64_t*)0x7fff001fedc0 = v19884;

    // 0x140b4d2e6: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19921;

    // 0x140b4d2f1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19943;

    // 0x140b4d300: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t914;
    *(uint8_t*)0x7fff001fee0e = t915;
    *(uint8_t*)0x7fff001fee0d = t916;
    *(uint8_t*)0x7fff001fee0c = t917;
    *(uint8_t*)0x7fff001fee0b = t918;
    *(uint8_t*)0x7fff001fee0a = t919;
    *(uint8_t*)0x7fff001fee09 = t920;
    *(uint64_t*)0x7fff001fee08 = v19968;

    // 0x140b4d315: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19991;

    // 0x140b4d32e: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffc000000001;

    // 0x140b4d335: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140b4d354: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v20072;

    // 0x140b4d493: cmp qword ptr [rbp - 0x98], rdx
    *(bytes<0>*)<sym> = 0xffffffc000000001;

    // 0x140b4d4ba: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t921;
    *(uint8_t*)0x7fff001fee46 = t922;
    *(uint8_t*)0x7fff001fee45 = t923;
    *(uint8_t*)0x7fff001fee44 = t924;
    *(uint8_t*)0x7fff001fee43 = t925;
    *(uint8_t*)0x7fff001fee42 = t926;
    *(uint8_t*)0x7fff001fee41 = t927;
    *(uint64_t*)0x7fff001fee40 = v20510;

    // 0x140b4d4c5: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v20525;

    // 0x140b4d4ce: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v20538;

    // 0x140b4d4da: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t928;
    *(uint8_t*)0x7fff001fee8e = t929;
    *(uint8_t*)0x7fff001fee8d = t930;
    *(uint8_t*)0x7fff001fee8c = t931;
    *(uint8_t*)0x7fff001fee8b = t932;
    *(uint8_t*)0x7fff001fee8a = t933;
    *(uint8_t*)0x7fff001fee89 = t934;
    *(uint64_t*)0x7fff001fee88 = v20551;

    // 0x140b4d4e3: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t935;
    *(uint8_t*)0x7fff001feece = t936;
    *(uint8_t*)0x7fff001feecd = t937;
    *(uint8_t*)0x7fff001feecc = t938;
    *(uint8_t*)0x7fff001feecb = t939;
    *(uint8_t*)0x7fff001feeca = t940;
    *(uint8_t*)0x7fff001feec9 = t941;
    *(uint64_t*)0x7fff001feec8 = v20564;

    // 0x140b4d4eb: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t942;
    *(uint8_t*)0x7fff001fef2e = t943;
    *(uint8_t*)0x7fff001fef2d = t944;
    *(uint8_t*)0x7fff001fef2c = t945;
    *(uint8_t*)0x7fff001fef2b = t946;
    *(uint8_t*)0x7fff001fef2a = t947;
    *(uint8_t*)0x7fff001fef29 = t948;
    *(uint64_t*)0x7fff001fef28 = v19602;

    // 0x140b4d4f3: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19759;

    // 0x140b4d4ff: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v20599;

    // 0x140b4d507: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t949;
    *(uint8_t*)0x7fff001fef66 = t950;
    *(uint8_t*)0x7fff001fef65 = t951;
    *(uint8_t*)0x7fff001fef64 = t952;
    *(uint8_t*)0x7fff001fef63 = t953;
    *(uint8_t*)0x7fff001fef62 = t954;
    *(uint8_t*)0x7fff001fef61 = t955;
    *(uint64_t*)0x7fff001fef60 = v19864;

    // 0x140b4d516: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140b4d575: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t956;
    *(uint8_t*)0x7fff001fef96 = t957;
    *(uint8_t*)0x7fff001fef95 = t958;
    *(uint8_t*)0x7fff001fef94 = t959;
    *(uint8_t*)0x7fff001fef93 = t960;
    *(uint8_t*)0x7fff001fef92 = t961;
    *(uint8_t*)0x7fff001fef91 = t962;
    *(uint64_t*)0x7fff001fef90 = v20731;

    // 0x140b4d593: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20766;

    // 0x140b4d65f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t963;
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefdd = t965;
    *(uint8_t*)0x7fff001fefdc = t966;
    *(uint8_t*)0x7fff001fefdb = t967;
    *(uint8_t*)0x7fff001fefda = t968;
    *(uint8_t*)0x7fff001fefd9 = t969;
    *(uint64_t*)0x7fff001fefd8 = v20989;

    // 0x1403aae07: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x1403aae0c;

    // 0x1403aae14: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x1403aae18;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t970;
    *(uint8_t*)0x7fff001feff6 = t971;
    *(uint8_t*)0x7fff001feff5 = t972;
    *(uint8_t*)0x7fff001feff4 = t973;
    *(uint8_t*)0x7fff001feff3 = t974;
    *(uint8_t*)0x7fff001feff2 = t975;
    *(uint8_t*)0x7fff001feff1 = t976;
    *(uint64_t*)0x7fff001feff0 = v21218;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t977;
    *(uint8_t*)0x7fff001fefee = t978;
    *(uint8_t*)0x7fff001fefed = t979;
    *(uint8_t*)0x7fff001fefec = t980;
    *(uint8_t*)0x7fff001fefeb = t981;
    *(uint8_t*)0x7fff001fefea = t982;
    *(uint8_t*)0x7fff001fefe9 = t983;
    *(uint64_t*)0x7fff001fefe8 = v21226;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t984;
    *(uint8_t*)0x7fff001fefe6 = t985;
    *(uint8_t*)0x7fff001fefe5 = t986;
    *(uint8_t*)0x7fff001fefe4 = t987;
    *(uint8_t*)0x7fff001fefe3 = t988;
    *(uint8_t*)0x7fff001fefe2 = t989;
    *(uint8_t*)0x7fff001fefe1 = t990;
    *(uint64_t*)0x7fff001fefe0 = v21258;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t991;
    *(uint8_t*)0x7fff001fefde = t992;
    *(uint8_t*)0x7fff001fefdd = t993;
    *(uint8_t*)0x7fff001fefdc = t994;
    *(uint8_t*)0x7fff001fefdb = t995;
    *(uint8_t*)0x7fff001fefda = t996;
    *(uint8_t*)0x7fff001fefd9 = t997;
    *(uint64_t*)0x7fff001fefd8 = v21256;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;
```
