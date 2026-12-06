# Devirtualized pseudocode — chain driver_14046785f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046785f` |
| seed | `0x4a6d9405abcd605` |
| insns_emulated | `2571` |
| expected_insns | `2510` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14044df20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2282 |
| raw mem_writes | 2357 |
| stmts after lifting | 4639 |
| constant-only writes before fold | 2832 |
| constant-only writes after fold  | 2832 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 2112 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v6059)
    t2 = zext<?>(v6064)
    t3 = zext<?>(v6072)
    t4 = zext<?>(v6075)
    t5 = zext<?>(v6083)
    t6 = zext<?>(v6092)
    t7 = zext<?>(v6095)
    t8 = zext<?>(v6103)
    t9 = zext<?>(v6112)
   t10 = zext<?>(v6121)
   t11 = zext<?>(v6130)
   t12 = (v6138 >> 0x1b)
   t13 = zext<?>(v6147)
   t14 = zext<?>(v6150)
   t15 = (v6158 >> 0x1a)
   t16 = zext<?>(v6167)
   t17 = concat(0x0, (((~(v6184) & ~(v6188)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v6200)
   t19 = zext<?>(v6211)
   t20 = zext<?>(v6220)
   t21 = (v6221 << 0x1b)
   t22 = (v6131 | v6231)
   t23 = zext<?>(v6245)
   t24 = zext<?>(v6253)
   t25 = (v6261 >> 0x36)
   t26 = (v6270 >> 0x35)
   t27 = zext<?>(v6279)
   t28 = concat(0x0, (((~(v6296) & ~(v6300)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v6311)
   t30 = concat(0x0, ((v6318 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6322)
   t32 = zext<?>(v6330)
   t33 = zext<?>(v6338)
   t34 = concat(extract<63:16>(v6263), (extract<15:0>(v6263) + zext<?>(v6348)))
   t35 = zext<?>(v6362)
   t36 = (v6238 & v6371)
   t37 = zext<?>(v6380)
   t38 = (v6381 << 0x36)
   t39 = (v6373 | v6389)
   t40 = (v6452 - v6396)
   t41 = (v6470 - v6396)
   t42 = (v6472 - v6464)
   t43 = (v6464 + v6396)
   t44 = (v6057 - v6396)
   t45 = (v6396 + v6600)
   t46 = (v6454 - v6600)
   t47 = (v6592 - v6600)
   t48 = (v7800 - v5447)
   t49 = zext<?>(v7829)
   t50 = zext<?>(v7834)
   t51 = zext<?>(v7844)
   t52 = zext<?>(v7847)
   t53 = zext<?>(v7855)
   t54 = zext<?>(v7864)
   t55 = zext<?>(v7873)
   t56 = zext<?>(v7881)
   t57 = zext<?>(v7890)
   t58 = zext<?>(v7899)
   t59 = zext<?>(v7908)
   t60 = (v7916 >> 0x15)
   t61 = zext<?>(v7925)
   t62 = zext<?>(v7928)
   t63 = (v7936 >> 0x14)
   t64 = zext<?>(v7945)
   t65 = concat(0x0, (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v7978)
   t67 = zext<?>(v8006)
   t68 = zext<?>(v8015)
   t69 = (v8016 << 0x15)
   t70 = (v7909 | v8026)
   t71 = zext<?>(v8042)
   t72 = (v8050 >> 0x2a)
   t73 = zext<?>(v8059)
   t74 = zext<?>(v8062)
   t75 = (v8070 >> 0x29)
   t76 = zext<?>(v8079)
   t77 = zext<?>(v8087)
   t78 = concat(0x0, (((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v8112)
   t80 = zext<?>(v8120)
   t81 = concat(0x0, ((v8141 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v8145)
   t83 = zext<?>(v8148)
   t84 = zext<?>(v8156)
   t85 = zext<?>(v8172)
   t86 = (v8033 & v8181)
   t87 = zext<?>(v8192)
   t88 = zext<?>(v8201)
   t89 = (v8202 << 0x2a)
   t90 = (v8183 | v8212)
   t91 = (v8226 >> 0x3f)
   t92 = zext<?>(v8235)
   t93 = (v7827 >> 0x3e)
   t94 = concat(extract<63:8>(v8243), (extract<7:0>(v8243) ^ extract<7:0>(v8235)))
   t95 = zext<?>(v8259)
   t96 = zext<?>(v8267)
   t97 = concat(0x1fff, (((~(v8277) & ~(v8281)) == 1) ? 0x1 : 0x0))
   t98 = concat(0x1fff, ((((~(v8277) & ~(v8281)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8243) ^ extract<7:0>(v8235))))
   t99 = concat(extract<63:8>(v8268), (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, (((v8141 == 1) ? 0x1 : 0x0) & (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) | (((v8141 == 1) ? 0x1 : 0x0) & (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0))))
  t102 = zext<?>(v8381)
  t103 = zext<?>(v8389)
  t104 = concat(extract<63:8>(v8390), ((v8403 == 1) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v8390), (((v8403 == 1) ? 0x1 : 0x0) & ((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) | (((v8141 == 1) ? 0x1 : 0x0) & (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0)))))
  t106 = concat(extract<63:8>(v8390), ((((v8403 == 1) ? 0x1 : 0x0) & ((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) | (((v8141 == 1) ? 0x1 : 0x0) & (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0)))) | (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v8390), (((((v8403 == 1) ? 0x1 : 0x0) & ((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) | (((v8141 == 1) ? 0x1 : 0x0) & (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0)))) | (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0)) ^ ((((~(v8277) & ~(v8281)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8243) ^ extract<7:0>(v8235)))))
  t108 = zext<?>(v8429)
  t109 = (v8430 << 0x3f)
  t110 = ((extract<0:0>((v8219 >> 0x3f)) == 0) ? v8219 : (v8219 & (v8219 - 0x8000000000000000)))
  t111 = (v8440 - v8442)
  t112 = (v8444 + v8432)
  t113 = (v8460 + v8442)
  t114 = (v8452 - v8460)
  t115 = (v7802 - v8460)
  t116 = (v9930 ^ v9926)
  t117 = (v9932 * v9926)
  t118 = (v9943 >> 0x3c)
  t119 = (v9952 >> 0x20)
  t120 = (v9954 >> (zext<64>(extract<7:0>(v9945)) & 0x3f))
  t121 = (v9961 ^ v9939)
  t122 = (v9981 * v9926)
  t123 = (v9994 ^ v9992)
  t124 = (v9996 * v9992)
  t125 = (v10007 >> 0x3c)
  t126 = (v10016 >> 0x20)
  t127 = (v10018 >> (zext<64>(extract<7:0>(v10009)) & 0x3f))
  t128 = (v10025 ^ v10003)
  t129 = (v10032 * v9992)
  t130 = (v9988 ^ v10039)
  t131 = (v10052 ^ v10050)
  t132 = (v10056 * v10050)
  t133 = (v10067 >> 0x3c)
  t134 = (v10076 >> 0x20)
  t135 = (v10078 >> (zext<64>(extract<7:0>(v10069)) & 0x3f))
  t136 = (v10092 ^ v10043)
  t137 = (v10085 ^ v10063)
  t138 = (v10101 * v10050)
  t139 = (v10108 ^ v10039)
  t140 = (v10119 ^ v10112)
  t141 = (v10121 | v10094)
  t142 = concat(0x0, ((v10194 == 1) ? 0x1 : 0x0))
  t143 = (v10211 ^ v10209)
  t144 = (v10224 * v10209)
  t145 = (v10235 >> 0x3c)
  t146 = (v10244 >> 0x20)
  t147 = (v10246 >> (zext<64>(extract<7:0>(v10237)) & 0x3f))
  t148 = (v10253 ^ v10231)
  t149 = (v10267 * v10209)
  t150 = (v10274 ^ v10039)
  t151 = (v10285 ^ v10278)
  t152 = concat(0x0, ((v10299 == 1) ? 0x1 : 0x0))
  t153 = (v10318 ^ v10316)
  t154 = (v10320 * v10316)
  t155 = (v10331 >> 0x3c)
  t156 = (v10340 >> 0x20)
  t157 = (v10342 >> (zext<64>(extract<7:0>(v10333)) & 0x3f))
  t158 = (v10349 ^ v10327)
  t159 = (v10376 * v10316)
  t160 = (v10383 ^ v10039)
  t161 = (v10410 + v10402)
  t162 = (v10457 ^ v10455)
  t163 = (v10459 * v10455)
  t164 = (v10470 >> 0x3c)
  t165 = (v10479 >> 0x20)
  t166 = (v10481 >> (zext<64>(extract<7:0>(v10472)) & 0x3f))
  t167 = (v10497 ^ v10495)
  t168 = (v10499 * v10495)
  t169 = (v10510 >> 0x3c)
  t170 = (v10519 >> 0x20)
  t171 = (v10521 >> (zext<64>(extract<7:0>(v10512)) & 0x3f))
  t172 = (v10488 ^ v10466)
  t173 = (v10535 * v10455)
  t174 = (v10528 ^ v10506)
  t175 = (v10546 * v10495)
  t176 = (v10542 ^ v10553)
  t177 = (v10564 ^ v10557)
  t178 = (v10575 ^ v10573)
  t179 = (v10577 * v10573)
  t180 = (v10588 >> 0x3c)
  t181 = (v10597 >> 0x20)
  t182 = (v10599 >> (zext<64>(extract<7:0>(v10590)) & 0x3f))
  t183 = (v10606 ^ v10584)
  t184 = (v10613 * v10573)
  t185 = (v10620 ^ v10553)
  t186 = (v10631 ^ v10624)
  t187 = (v10633 | v10566)
  t188 = concat(extract<63:8>(v10624), ((v10681 == 1) ? 0x1 : 0x0))
  t189 = (v10687 ^ v10685)
  t190 = (v10689 * v10685)
  t191 = (v10700 >> 0x3c)
  t192 = (v10709 >> 0x20)
  t193 = (v10711 >> (zext<64>(extract<7:0>(v10702)) & 0x3f))
  t194 = (v10718 ^ v10696)
  t195 = (v10725 * v10685)
  t196 = (v10732 ^ v10553)
  t197 = concat(0x0, ((v10765 == 1) ? 0x1 : 0x0))
  t198 = (v9848 ^ v10773)
  t199 = (v10775 * v10773)
  t200 = (v10786 >> 0x3c)
  t201 = (v10795 >> 0x20)
  t202 = (v10797 >> (zext<64>(extract<7:0>(v10788)) & 0x3f))
  t203 = (v10804 ^ v10782)
  t204 = (v10829 * v10773)
  t205 = (v10836 ^ v10553)
  t206 = (v10882 ^ v10878)
  t207 = (v10884 * v10878)
  t208 = (v10895 >> 0x3c)
  t209 = (v10904 >> 0x20)
  t210 = (v10906 >> (zext<64>(extract<7:0>(v10897)) & 0x3f))
  t211 = (v10920 + v10870)
  t212 = (v10913 ^ v10891)
  t213 = (v10930 * v10878)
  t214 = (v10943 ^ v10941)
  t215 = (v10945 * v10941)
  t216 = (v10956 >> 0x3c)
  t217 = (v10965 >> 0x20)
  t218 = (v10967 >> (zext<64>(extract<7:0>(v10958)) & 0x3f))
  t219 = (v10974 ^ v10952)
  t220 = (v10981 * v10941)
  t221 = (v10988 ^ v10937)
  t222 = (v10999 ^ v10992)
  t223 = (v11010 ^ v11008)
  t224 = (v11012 * v11008)
  t225 = (v11023 >> 0x3c)
  t226 = (v11032 >> 0x20)
  t227 = (v11034 >> (zext<64>(extract<7:0>(v11025)) & 0x3f))
  t228 = (v11041 ^ v11019)
  t229 = (v11048 * v11008)
  t230 = (v11055 ^ v10937)
  t231 = (v11066 ^ v11059)
  t232 = (v11068 | v11001)
  t233 = concat(extract<63:8>(v11001), ((v11132 == 1) ? 0x1 : 0x0))
  t234 = (v11138 ^ v11136)
  t235 = (v11140 * v11136)
  t236 = (v11151 >> 0x3c)
  t237 = (v11160 >> 0x20)
  t238 = (v11162 >> (zext<64>(extract<7:0>(v11153)) & 0x3f))
  t239 = concat(extract<63:8>(v11001), 0x0)
  t240 = (v11169 ^ v11147)
  t241 = (v11183 * v11136)
  t242 = (v11190 ^ v10937)
  t243 = concat(0x0, ((v11216 == 1) ? 0x1 : 0x0))
  t244 = (v10880 ^ v11222)
  t245 = (v11224 * v11222)
  t246 = (v11235 >> 0x3c)
  t247 = (v11244 >> 0x20)
  t248 = (v11246 >> (zext<64>(extract<7:0>(v11237)) & 0x3f))
  t249 = (v11253 ^ v11231)
  t250 = (v11280 * v11222)
  t251 = (v11287 ^ v10937)
  t252 = (v11332 + v11324)
  t253 = (v11393 - v9865)
  t254 = (v11434 | v10189)
  t255 = concat(0x3bb9c674963716, ((v11441 == 0) ? 0x1 : 0x0))
  t256 = (v11515 + v10840)
  t257 = (v11555 + v11547)
  t258 = concat(0x3bb9c674963716, (((v11441 == 0) ? 0x1 : 0x0) | 0x1))
  t259 = concat(0x3bb9c674963716, ((((v11441 == 0) ? 0x1 : 0x0) | 0x1) & 0x75))
  t260 = zext<?>(v11668)
  t261 = (v11680 * v11395)
  t262 = (v11687 + v9865)
  t263 = (v11828 + v11291)
  t264 = (v11874 + v11866)
  t265 = zext<?>(v12136)
  t266 = zext<?>(v12197)
  t267 = zext<?>(v12288)
  t268 = zext<?>(v12349)
  t269 = zext<?>(v12380)
  t270 = zext<?>(v12411)
  t271 = zext<?>(v12592)
  t272 = zext<?>(v12683)
  t273 = zext<?>(v12744)
  t274 = zext<?>(v12835)
  t275 = (v13918 ^ v13914)
  t276 = (v13920 * v13914)
  t277 = (v13931 >> 0x3c)
  t278 = (v13940 >> 0x20)
  t279 = (v13942 >> (zext<64>(extract<7:0>(v13933)) & 0x3f))
  t280 = (v13949 ^ v13927)
  t281 = (v13969 * v13914)
  t282 = (v13982 ^ v13980)
  t283 = (v13984 * v13980)
  t284 = (v13995 >> 0x3c)
  t285 = (v14004 >> 0x20)
  t286 = (v14006 >> (zext<64>(extract<7:0>(v13997)) & 0x3f))
  t287 = (v14013 ^ v13991)
  t288 = (v14020 * v13980)
  t289 = (v13976 ^ v14027)
  t290 = (v14040 ^ v14038)
  t291 = (v14044 * v14038)
  t292 = (v14055 >> 0x3c)
  t293 = (v14064 >> 0x20)
  t294 = (v14066 >> (zext<64>(extract<7:0>(v14057)) & 0x3f))
  t295 = (v14080 ^ v14031)
  t296 = (v14073 ^ v14051)
  t297 = (v14089 * v14038)
  t298 = (v14096 ^ v14027)
  t299 = (v14107 ^ v14100)
  t300 = (v14109 | v14082)
  t301 = concat(0x0, ((v14182 == 1) ? 0x1 : 0x0))
  t302 = (v14199 ^ v14197)
  t303 = (v14212 * v14197)
  t304 = (v14223 >> 0x3c)
  t305 = (v14232 >> 0x20)
  t306 = (v14234 >> (zext<64>(extract<7:0>(v14225)) & 0x3f))
  t307 = concat(0x0, (((v14182 == 1) ? 0x1 : 0x0) & 0x1))
  t308 = (v14241 ^ v14219)
  t309 = (v14255 * v14197)
  t310 = (v14262 ^ v14027)
  t311 = (v14273 ^ v14266)
  t312 = concat(0x0, ((v14287 == 1) ? 0x1 : 0x0))
  t313 = (v14306 ^ v14304)
  t314 = (v14308 * v14304)
  t315 = (v14319 >> 0x3c)
  t316 = (v14328 >> 0x20)
  t317 = (v14330 >> (zext<64>(extract<7:0>(v14321)) & 0x3f))
  t318 = zext<?>(v14345)
  t319 = zext<?>(v14348)
  t320 = (v14337 ^ v14315)
  t321 = (v14367 * v14304)
  t322 = (v14374 ^ v14027)
  t323 = (v14378 - v14385)
  t324 = (v14401 + v14393)
  t325 = (v14403 * v14349)
  t326 = (v14415 + v14385)
  t327 = (v14448 ^ v14446)
  t328 = (v14450 * v14446)
  t329 = (v14461 >> 0x3c)
  t330 = (v14470 >> 0x20)
  t331 = (v14472 >> (zext<64>(extract<7:0>(v14463)) & 0x3f))
  t332 = (v14488 ^ v14486)
  t333 = (v14490 * v14486)
  t334 = (v14501 >> 0x3c)
  t335 = (v14510 >> 0x20)
  t336 = (v14512 >> (zext<64>(extract<7:0>(v14503)) & 0x3f))
  t337 = (v14479 ^ v14457)
  t338 = (v14526 * v14446)
  t339 = (v14519 ^ v14497)
  t340 = (v14537 * v14486)
  t341 = (v14533 ^ v14544)
  t342 = (v14555 ^ v14548)
  t343 = (v14566 ^ v14564)
  t344 = (v14568 * v14564)
  t345 = (v14579 >> 0x3c)
  t346 = (v14588 >> 0x20)
  t347 = (v14590 >> (zext<64>(extract<7:0>(v14581)) & 0x3f))
  t348 = (v14597 ^ v14575)
  t349 = (v14604 * v14564)
  t350 = (v14611 ^ v14544)
  t351 = (v14622 ^ v14615)
  t352 = (v14653 - v14444)
  t353 = (v14624 | v14557)
  t354 = concat(extract<63:8>(v14615), ((v14672 == 1) ? 0x1 : 0x0))
  t355 = (v14678 ^ v14676)
  t356 = (v14680 * v14676)
  t357 = (v14691 >> 0x3c)
  t358 = (v14700 >> 0x20)
  t359 = (v14702 >> (zext<64>(extract<7:0>(v14693)) & 0x3f))
  t360 = (v14709 ^ v14687)
  t361 = (v14716 * v14676)
  t362 = (v14723 ^ v14544)
  t363 = concat(0x0, ((v14756 == 1) ? 0x1 : 0x0))
  t364 = (v13836 ^ v14764)
  t365 = (v14766 * v14764)
  t366 = (v14777 >> 0x3c)
  t367 = (v14786 >> 0x20)
  t368 = (v14788 >> (zext<64>(extract<7:0>(v14779)) & 0x3f))
  t369 = (v14795 ^ v14773)
  t370 = (v14820 * v14764)
  t371 = (v14827 ^ v14544)
  t372 = (v14838 - v14444)
  t373 = (v14873 ^ v14869)
  t374 = (v14875 * v14869)
  t375 = (v14886 >> 0x3c)
  t376 = (v14895 >> 0x20)
  t377 = (v14897 >> (zext<64>(extract<7:0>(v14888)) & 0x3f))
  t378 = (v14911 + v14861)
  t379 = (v14904 ^ v14882)
  t380 = (v14921 * v14869)
  t381 = (v14934 ^ v14932)
  t382 = (v14936 * v14932)
  t383 = (v14947 >> 0x3c)
  t384 = (v14956 >> 0x20)
  t385 = (v14958 >> (zext<64>(extract<7:0>(v14949)) & 0x3f))
  t386 = (v14965 ^ v14943)
  t387 = (v14972 * v14932)
  t388 = (v14979 ^ v14928)
  t389 = (v14990 ^ v14983)
  t390 = (v15001 ^ v14999)
  t391 = (v15003 * v14999)
  t392 = (v15014 >> 0x3c)
  t393 = (v15023 >> 0x20)
  t394 = (v15025 >> (zext<64>(extract<7:0>(v15016)) & 0x3f))
  t395 = (v15032 ^ v15010)
  t396 = (v15039 * v14999)
  t397 = (v15046 ^ v14928)
  t398 = (v15057 ^ v15050)
  t399 = (v15091 - v15083)
  t400 = (v15059 | v14992)
  t401 = concat(extract<63:8>(v14992), ((v15123 == 1) ? 0x1 : 0x0))
  t402 = (v15129 ^ v15127)
  t403 = (v15131 * v15127)
  t404 = (v15142 >> 0x3c)
  t405 = (v15151 >> 0x20)
  t406 = (v15153 >> (zext<64>(extract<7:0>(v15144)) & 0x3f))
  t407 = concat(extract<63:8>(v14992), 0x0)
  t408 = (v15160 ^ v15138)
  t409 = (v15174 * v15127)
  t410 = (v15181 ^ v14928)
  t411 = concat(0x0, ((v15207 == 1) ? 0x1 : 0x0))
  t412 = (v14871 ^ v15213)
  t413 = (v15215 * v15213)
  t414 = (v15226 >> 0x3c)
  t415 = (v15235 >> 0x20)
  t416 = (v15237 >> (zext<64>(extract<7:0>(v15228)) & 0x3f))
  t417 = (v15244 ^ v15222)
  t418 = (v15271 * v15213)
  t419 = (v15278 ^ v14928)
  t420 = (v15289 - v14444)
  t421 = (v15323 + v15315)
  t422 = (v15083 + v15333)
  t423 = (v15351 + v15343)
  t424 = (v15425 | v14177)
  t425 = concat(0x3bb9c674963716, ((v15432 == 0) ? 0x1 : 0x0))
  t426 = (v15506 + v14831)
  t427 = (v15546 + v15538)
  t428 = (v15596 | v14160)
  t429 = (v15605 * v15598)
  t430 = (v15598 * v15611)
  t431 = concat(0x3bb9c674963716, (((v15432 == 0) ? 0x1 : 0x0) & 0x2c))
  t432 = (v15635 + v15613)
  t433 = zext<?>(v15659)
  t434 = (v15671 * v15386)
  t435 = (v15819 + v15282)
  t436 = (v15865 + v15857)
  t437 = (v15973 + v15965)
  t438 = (v15607 + v13226)
  t439 = (v16011 + v16003)
  t440 = (v16013 + v15365)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2054)
  t456 = extract<55:48>(v2054)
  t457 = extract<47:40>(v2054)
  t458 = extract<39:32>(v2054)
  t459 = extract<31:24>(v2054)
  t460 = extract<23:16>(v2054)
  t461 = extract<15:8>(v2054)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2056)
  t470 = extract<55:48>(v2056)
  t471 = extract<47:40>(v2056)
  t472 = extract<39:32>(v2056)
  t473 = extract<31:24>(v2056)
  t474 = extract<23:16>(v2056)
  t475 = extract<15:8>(v2056)
  t476 = extract<63:56>(v2051)
  t477 = extract<55:48>(v2051)
  t478 = extract<47:40>(v2051)
  t479 = extract<39:32>(v2051)
  t480 = extract<31:24>(v2051)
  t481 = extract<23:16>(v2051)
  t482 = extract<15:8>(v2051)
  t483 = extract<63:56>(v2053)
  t484 = extract<55:48>(v2053)
  t485 = extract<47:40>(v2053)
  t486 = extract<39:32>(v2053)
  t487 = extract<31:24>(v2053)
  t488 = extract<23:16>(v2053)
  t489 = extract<15:8>(v2053)
  t490 = extract<63:56>(v2055)
  t491 = extract<55:48>(v2055)
  t492 = extract<47:40>(v2055)
  t493 = extract<39:32>(v2055)
  t494 = extract<31:24>(v2055)
  t495 = extract<23:16>(v2055)
  t496 = extract<15:8>(v2055)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2403)
  t505 = extract<55:48>(v2403)
  t506 = extract<47:40>(v2403)
  t507 = extract<39:32>(v2403)
  t508 = extract<31:24>(v2403)
  t509 = extract<23:16>(v2403)
  t510 = extract<15:8>(v2403)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2049)
  t519 = extract<55:48>(v2049)
  t520 = extract<47:40>(v2049)
  t521 = extract<39:32>(v2049)
  t522 = extract<31:24>(v2049)
  t523 = extract<23:16>(v2049)
  t524 = extract<15:8>(v2049)
  t525 = extract<63:56>(v2805)
  t526 = extract<55:48>(v2805)
  t527 = extract<47:40>(v2805)
  t528 = extract<39:32>(v2805)
  t529 = extract<31:24>(v2805)
  t530 = extract<23:16>(v2805)
  t531 = extract<15:8>(v2805)
  t532 = extract<63:56>(v2818)
  t533 = extract<55:48>(v2818)
  t534 = extract<47:40>(v2818)
  t535 = extract<39:32>(v2818)
  t536 = extract<31:24>(v2818)
  t537 = extract<23:16>(v2818)
  t538 = extract<15:8>(v2818)
  t539 = extract<63:56>(v2947)
  t540 = extract<55:48>(v2947)
  t541 = extract<47:40>(v2947)
  t542 = extract<39:32>(v2947)
  t543 = extract<31:24>(v2947)
  t544 = extract<23:16>(v2947)
  t545 = extract<15:8>(v2947)
  t546 = extract<31:0>(v6057)
  t547 = (v6059 & 0x7ffffff)
  t548 = (v6072 & 0x3a581f6)
  t549 = (v6075 + v6075)
  t550 = extract<31:0>((0x7a581f6 + v6057))
  t551 = (v6092 & 0x7ffffff)
  t552 = -(v6083)
  t553 = (v6103 + extract<31:0>(v6057))
  t554 = (v6112 + 0x7a581f6)
  t555 = (v6121 & 0x7ffffff)
  t556 = extract<31:0>(v6140)
  t557 = (v6147 & 0x7ffffff)
  t558 = (extract<31:0>(v6160) & 0xa3cef)
  t559 = (v6130 - v6095)
  t560 = (v6095 - v6064)
  t561 = ((extract<31:0>(v6140) + 0x51e77) + zext<?>(v6194))
  t562 = (v6200 - v6167)
  t563 = (v6211 - extract<31:0>(v6190))
  t564 = (v6220 & 0x7ffffff)
  t565 = (v6200 & 0x7ffffff)
  t566 = (extract<31:0>(v6272) & 0xfa)
  t567 = (v6245 - v6253)
  t568 = (v6167 + extract<31:0>(v6190))
  t569 = (extract<31:0>(v6320) & extract<31:0>(v6190))
  t570 = (v6322 | extract<31:0>(v6302))
  t571 = (v6330 | v6279)
  t572 = (v6253 - v6150)
  t573 = (extract<31:0>(v6354) - v6338)
  t574 = (v6362 + 0x7d)
  t575 = extract<63:56>(v6573)
  t576 = extract<55:48>(v6573)
  t577 = extract<47:40>(v6573)
  t578 = extract<39:32>(v6573)
  t579 = extract<31:24>(v6573)
  t580 = extract<23:16>(v6573)
  t581 = extract<15:8>(v6573)
  t582 = extract<63:56>(v6693)
  t583 = extract<55:48>(v6693)
  t584 = extract<47:40>(v6693)
  t585 = extract<39:32>(v6693)
  t586 = extract<31:24>(v6693)
  t587 = extract<23:16>(v6693)
  t588 = extract<15:8>(v6693)
  t589 = extract<63:56>(v7812)
  t590 = extract<55:48>(v7812)
  t591 = extract<47:40>(v7812)
  t592 = extract<39:32>(v7812)
  t593 = extract<31:24>(v7812)
  t594 = extract<23:16>(v7812)
  t595 = extract<15:8>(v7812)
  t596 = extract<31:0>(v7827)
  t597 = (v7829 & 0x1fffff)
  t598 = (v7844 & 0xc9740)
  t599 = (v7847 + v7847)
  t600 = (0xc9740 + extract<31:0>(v7827))
  t601 = (v7864 & 0x1fffff)
  t602 = -(v7855)
  t603 = (v7881 + extract<31:0>(v7827))
  t604 = (v7890 + 0xc9740)
  t605 = (v7899 & 0x1fffff)
  t606 = extract<31:0>(v7918)
  t607 = (v7925 & 0x1fffff)
  t608 = (extract<31:0>(v7938) & 0x1e42ea)
  t609 = (v7908 - v7873)
  t610 = (v7873 - v7834)
  t611 = ((extract<31:0>(v7918) + 0xf2175) + zext<?>(v7972))
  t612 = (v7978 - v7945)
  t613 = (v8006 - extract<31:0>(v7968))
  t614 = (v8015 & 0x1fffff)
  t615 = extract<31:0>(v8052)
  t616 = (v8059 & 0x1fffff)
  t617 = (extract<31:0>(v8072) & 0x13e74c)
  t618 = (v7978 & 0x1fffff)
  t619 = (v8042 - v8087)
  t620 = (v7945 | extract<31:0>(v7968))
  t621 = -(v8112)
  t622 = (v8120 & 0x1fffff)
  t623 = extract<31:0>(v8143)
  t624 = (v8145 & extract<31:0>(v7968))
  t625 = (v8148 | extract<31:0>(v8110))
  t626 = (v8087 - v7928)
  t627 = ((extract<31:0>(v8052) + 0x19f3a6) + zext<?>(v8166))
  t628 = (v8172 - v8079)
  t629 = (v8192 - v8156)
  t630 = (extract<31:0>(v8228) ^ 0x975bcb1b)
  t631 = (v8201 & 0x1fffff)
  t632 = (v8172 & 0x1fffff)
  t633 = (v8062 - v8267)
  t634 = (v8259 - v8267)
  t635 = extract<63:56>(v8315)
  t636 = extract<55:48>(v8315)
  t637 = extract<47:40>(v8315)
  t638 = extract<39:32>(v8315)
  t639 = extract<31:24>(v8315)
  t640 = extract<23:16>(v8315)
  t641 = extract<15:8>(v8315)
  t642 = extract<63:56>(v8328)
  t643 = extract<55:48>(v8328)
  t644 = extract<47:40>(v8328)
  t645 = extract<39:32>(v8328)
  t646 = extract<31:24>(v8328)
  t647 = extract<23:16>(v8328)
  t648 = extract<15:8>(v8328)
  t649 = (v8156 | v8079)
  t650 = -(v8381)
  t651 = (v8389 & 0x1fffff)
  t652 = (((((v8403 == 1) ? 0x1 : 0x0) & ((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) | (((v8141 == 1) ? 0x1 : 0x0) & (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0)))) | (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0)) ^ ((((~(v8277) & ~(v8281)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8243) ^ extract<7:0>(v8235))))
  t653 = zext<?>(v8428)
  t654 = extract<63:56>(v8600)
  t655 = extract<55:48>(v8600)
  t656 = extract<47:40>(v8600)
  t657 = extract<39:32>(v8600)
  t658 = extract<31:24>(v8600)
  t659 = extract<23:16>(v8600)
  t660 = extract<15:8>(v8600)
  t661 = extract<63:56>(v8957)
  t662 = extract<55:48>(v8957)
  t663 = extract<47:40>(v8957)
  t664 = extract<39:32>(v8957)
  t665 = extract<31:24>(v8957)
  t666 = extract<23:16>(v8957)
  t667 = extract<15:8>(v8957)
  t668 = extract<63:56>(v9852)
  t669 = extract<55:48>(v9852)
  t670 = extract<47:40>(v9852)
  t671 = extract<39:32>(v9852)
  t672 = extract<31:24>(v9852)
  t673 = extract<23:16>(v9852)
  t674 = extract<15:8>(v9852)
  t675 = extract<63:56>(v10189)
  t676 = extract<55:48>(v10189)
  t677 = extract<47:40>(v10189)
  t678 = extract<39:32>(v10189)
  t679 = extract<31:24>(v10189)
  t680 = extract<23:16>(v10189)
  t681 = extract<15:8>(v10189)
  t682 = extract<63:56>(v10054)
  t683 = extract<55:48>(v10054)
  t684 = extract<47:40>(v10054)
  t685 = extract<39:32>(v10054)
  t686 = extract<31:24>(v10054)
  t687 = extract<23:16>(v10054)
  t688 = extract<15:8>(v10054)
  t689 = extract<63:56>(v10294)
  t690 = extract<55:48>(v10294)
  t691 = extract<47:40>(v10294)
  t692 = extract<39:32>(v10294)
  t693 = extract<31:24>(v10294)
  t694 = extract<23:16>(v10294)
  t695 = extract<15:8>(v10294)
  t696 = (v10743 - v10750)
  t697 = (v11194 - v11201)
  t698 = extract<63:56>(v11395)
  t699 = extract<55:48>(v11395)
  t700 = extract<47:40>(v11395)
  t701 = extract<39:32>(v11395)
  t702 = extract<31:24>(v11395)
  t703 = extract<23:16>(v11395)
  t704 = extract<15:8>(v11395)
  t705 = ((((v11441 == 0) ? 0x1 : 0x0) | 0x1) & 0x75)
  t706 = zext<?>(v11667)
  t707 = extract<63:56>(v11691)
  t708 = extract<55:48>(v11691)
  t709 = extract<47:40>(v11691)
  t710 = extract<39:32>(v11691)
  t711 = extract<31:24>(v11691)
  t712 = extract<23:16>(v11691)
  t713 = extract<15:8>(v11691)
  t714 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8609, v8610, v8611, v8612, v8613, v8614, v8615, v8616)
  t715 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t716 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t717 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t718 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11800, v11801, v11802, v11803, v11804, v11805, v11806, v11807)
  t719 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t720 = concat(v11715, v11716, v11717, v11718, v11719, v11720, v11721, v11722, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t721 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t722 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t723 = concat(v8318, v8319, v8320, v8321, v8322, v8323, v8324, v8325, v11704, v11705, v11706, v11707, v11708, v11709, v11710, v11711)
  t724 = extract<63:56>(v12046)
  t725 = extract<55:48>(v12046)
  t726 = extract<47:40>(v12046)
  t727 = extract<39:32>(v12046)
  t728 = extract<31:24>(v12046)
  t729 = extract<23:16>(v12046)
  t730 = extract<15:8>(v12046)
  t731 = extract<63:56>(v13840)
  t732 = extract<55:48>(v13840)
  t733 = extract<47:40>(v13840)
  t734 = extract<39:32>(v13840)
  t735 = extract<31:24>(v13840)
  t736 = extract<23:16>(v13840)
  t737 = extract<15:8>(v13840)
  t738 = extract<63:56>(v14177)
  t739 = extract<55:48>(v14177)
  t740 = extract<47:40>(v14177)
  t741 = extract<39:32>(v14177)
  t742 = extract<31:24>(v14177)
  t743 = extract<23:16>(v14177)
  t744 = extract<15:8>(v14177)
  t745 = extract<63:56>(v14042)
  t746 = extract<55:48>(v14042)
  t747 = extract<47:40>(v14042)
  t748 = extract<39:32>(v14042)
  t749 = extract<31:24>(v14042)
  t750 = extract<23:16>(v14042)
  t751 = extract<15:8>(v14042)
  t752 = extract<63:56>(v14282)
  t753 = extract<55:48>(v14282)
  t754 = extract<47:40>(v14282)
  t755 = extract<39:32>(v14282)
  t756 = extract<31:24>(v14282)
  t757 = extract<23:16>(v14282)
  t758 = extract<15:8>(v14282)
  t759 = (((v14182 == 1) ? 0x1 : 0x0) & 0x1)
  t760 = zext<?>(v14344)
  t761 = (extract<31:0>(v14302) & v14345)
  t762 = extract<63:56>(v14349)
  t763 = extract<55:48>(v14349)
  t764 = extract<47:40>(v14349)
  t765 = extract<39:32>(v14349)
  t766 = extract<31:24>(v14348)
  t767 = extract<23:16>(v14348)
  t768 = extract<15:8>(v14348)
  t769 = (v14734 - v14741)
  t770 = extract<63:56>(v14444)
  t771 = extract<55:48>(v14444)
  t772 = extract<47:40>(v14444)
  t773 = extract<39:32>(v14444)
  t774 = extract<31:24>(v14444)
  t775 = extract<23:16>(v14444)
  t776 = extract<15:8>(v14444)
  t777 = (v15185 - v15192)
  t778 = extract<63:56>(v15365)
  t779 = extract<55:48>(v15365)
  t780 = extract<47:40>(v15365)
  t781 = extract<39:32>(v15365)
  t782 = extract<31:24>(v15365)
  t783 = extract<23:16>(v15365)
  t784 = extract<15:8>(v15365)
  t785 = extract<63:56>(v15386)
  t786 = extract<55:48>(v15386)
  t787 = extract<47:40>(v15386)
  t788 = extract<39:32>(v15386)
  t789 = extract<31:24>(v15386)
  t790 = extract<23:16>(v15386)
  t791 = extract<15:8>(v15386)
  t792 = (((v15432 == 0) ? 0x1 : 0x0) & 0x2c)
  t793 = zext<?>(v15658)
  t794 = extract<63:56>(v15692)
  t795 = extract<55:48>(v15692)
  t796 = extract<47:40>(v15692)
  t797 = extract<39:32>(v15692)
  t798 = extract<31:24>(v15692)
  t799 = extract<23:16>(v15692)
  t800 = extract<15:8>(v15692)
  t801 = extract<63:56>(v15682)
  t802 = extract<55:48>(v15682)
  t803 = extract<47:40>(v15682)
  t804 = extract<39:32>(v15682)
  t805 = extract<31:24>(v15682)
  t806 = extract<23:16>(v15682)
  t807 = extract<15:8>(v15682)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416a25f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141889b16: mov rbp, rsp
    rbp = v2770;

    // 0x141889b20: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141889b2b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141889b37: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141889b43: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141889b4b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141889b74: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141889b83: mov rdx, rcx
    rdx = v2865;

    // 0x141889b89: mov r8, rdx
    r8 = v2869;

    // 0x141889b9c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141889ba8: imul r9, r13
    r9 = v2889;

    // 0x141889bc1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141889bf7: mov r8, rax
    r8 = v2831;

    // 0x141889c4c: mov rdi, rsi
    rdi = v3072;

    // 0x141889c71: mov r12, r10
    r12 = v2863;

    // 0x141889ca4: imul r10, r13
    r10 = v3170;

    // 0x141889ccb: mov r14, r12
    r14 = v3123;

    // 0x141889ce0: add r8, r11
    r8 = v3238;

    // 0x141889d18: mov r10, rdi
    r10 = v3315;

    // 0x141889d3f: mov rsi, rdi
    rsi = v3315;

    // 0x141889d53: mov rdi, qword ptr [rcx + r8]
    rdi = v3303;

    // 0x141889d7a: mov r10, rdi
    r10 = v3437;

    // 0x141889d84: mov rcx, r10
    rcx = v3476;

    // 0x141889d8b: mov r12, r10
    r12 = v3476;

    // 0x141889da9: mov r9, rdi
    r9 = v3437;

    // 0x141889db3: mov rcx, r9
    rcx = v3534;

    // 0x141889dba: mov r10, r9
    r10 = v3534;

    // 0x141889de5: mov r10, rdi
    r10 = v3437;

    // 0x141889def: mov rcx, r10
    rcx = v3601;

    // 0x141889df6: mov r11, r10
    r11 = v3601;

    // 0x141889e29: mov r9, rdi
    r9 = v3437;

    // 0x141889e33: mov rcx, r9
    rcx = v3684;

    // 0x141889e3a: mov r10, r9
    r10 = v3684;

    // 0x141889e70: mov r8, r9
    r8 = v3763;

    // 0x141889e7a: add r8, rdx
    r8 = v3505;

    // 0x141889ea1: mov r11, rdi
    r11 = v3437;

    // 0x141889eab: mov rcx, r11
    rcx = v3817;

    // 0x141889eb2: mov r10, r11
    r10 = v3817;

    // 0x141889ebc: mov rcx, r14
    rcx = v3225;

    // 0x141889ed6: mov rbx, rdi
    rbx = v3437;

    // 0x141889ee0: mov rcx, rbx
    rcx = v3886;

    // 0x141889ee7: mov rsi, rbx
    rsi = v3886;

    // 0x141889f05: mov rbx, rdi
    rbx = v3437;

    // 0x141889f0f: mov rcx, rbx
    rcx = v3944;

    // 0x141889f16: mov r14, rbx
    r14 = v3944;

    // 0x141889f4c: imul rdx, r13
    rdx = v3856;

    // 0x141889f50: mov rax, qword ptr [rbp - 0x50]
    rax = v2831;

    // 0x141889f6d: mov r11, rdi
    r11 = v3437;

    // 0x141889f77: mov rcx, r11
    rcx = v4080;

    // 0x141889f7e: mov r14, r11
    r14 = v4080;

    // 0x141889fb7: lea rbx, [rax + r9]
    rbx = v4171;

    // 0x141889fd3: mov rdx, r15
    rdx = v2833;

    // 0x141889fe6: mov r15, qword ptr [rbp - 0x88]
    r15 = v3123;

    // 0x14188a000: imul r9, r13
    r9 = v4248;

    // 0x14188a03b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2997;

    // 0x14188a043: add rax, r10
    rax = v4334;

    // 0x14188a057: mov r14, rdi
    r14 = v3437;

    // 0x14188a05a: mov r9, rdi
    r9 = v3437;

    // 0x14188a064: mov rcx, r9
    rcx = v4370;

    // 0x14188a06b: mov rax, r9
    rax = v4370;

    // 0x14188a090: mov r8, rdi
    r8 = v3437;

    // 0x14188a09a: mov rcx, r8
    rcx = v4439;

    // 0x14188a0a1: mov r9, r8
    r9 = v4439;

    // 0x14188a0b8: mov r11, rdi
    r11 = v3437;

    // 0x14188a0c2: mov rcx, r11
    rcx = v4486;

    // 0x14188a0c9: mov r8, r11
    r8 = v4486;

    // 0x14188a0e2: mov r12, r13
    r12 = v4332;

    // 0x14188a124: mov r11, rdi
    r11 = v3437;

    // 0x14188a12e: mov rcx, r11
    rcx = v4608;

    // 0x14188a135: mov rbx, r11
    rbx = v4608;

    // 0x14188a175: mov r10, r14
    r10 = v4359;

    // 0x14188a17f: mov rcx, r10
    rcx = v4711;

    // 0x14188a186: mov r11, r10
    r11 = v4711;

    // 0x14188a1c3: mov r10, r14
    r10 = v4359;

    // 0x14188a1cd: mov rcx, r10
    rcx = v4808;

    // 0x14188a1d4: mov rax, r10
    rax = v4808;

    // 0x14188a1f5: mov rcx, rax
    rcx = v4866;

    // 0x14188a1f8: sub rcx, rsi
    rcx = v4884;

    // 0x14188a212: mov rax, qword ptr [rbp - 0x70]
    rax = v2897;

    // 0x14188a216: mov r10, rax
    r10 = v4906;

    // 0x14188a219: xor r10, r9
    r10 = v4904;

    // 0x14188a220: mov rcx, r10
    rcx = v4917;

    // 0x14188a227: mov r8, r10
    r8 = v4917;

    // 0x14188a235: add r13, rsi
    r13 = v4557;

    // 0x14188a249: mov r10, rax
    r10 = v4906;

    // 0x14188a24c: xor r10, r9
    r10 = v4969;

    // 0x14188a253: mov rcx, r10
    rcx = v4980;

    // 0x14188a25a: mov rsi, r10
    rsi = v4980;

    // 0x14188a278: mov r10, rax
    r10 = v4906;

    // 0x14188a27b: xor r10, r9
    r10 = v5027;

    // 0x14188a282: mov rcx, r10
    rcx = v5038;

    // 0x14188a289: mov r11, r10
    r11 = v5038;

    // 0x14188a2b9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2861;

    // 0x14188a2cd: sub r15, r13
    r15 = v5125;

    // 0x14188a2d7: imul r15, rdi
    r15 = v5135;

    // 0x14188a2eb: mov r9, rax
    r9 = v4906;

    // 0x14188a2ee: xor r9, rsi
    r9 = v5156;

    // 0x14188a2f5: mov rcx, r9
    rcx = v5167;

    // 0x14188a2fc: mov r10, r9
    r10 = v5167;

    // 0x14188a325: mov r10, rsi
    r10 = v5238;

    // 0x14188a335: xor rax, rdi
    rax = v5244;

    // 0x14188a33c: mov rcx, rax
    rcx = v5253;

    // 0x14188a343: mov rdx, rax
    rdx = v5253;

    // 0x14188a350: mov rbx, r10
    rbx = v5282;

    // 0x14188a368: mov rsi, rdx
    rsi = v5313;

    // 0x14188a36b: sub rsi, r13
    rsi = v5331;

    // 0x14188a37b: mov r11, r14
    r11 = v4359;

    // 0x14188a385: mov rcx, r11
    rcx = v5360;

    // 0x14188a38c: mov r10, r11
    r10 = v5360;

    // 0x14188a3a7: lea rax, [r15 + r8]
    rax = v5143;

    // 0x14188a3bc: sub rdi, r13
    rdi = v5418;

    // 0x14188a3d0: mov rsi, r14
    rsi = v4359;

    // 0x14188a3d3: mov rbx, r14
    rbx = v4359;

    // 0x14188a3dd: mov rcx, rbx
    rcx = v5458;

    // 0x14188a3e4: mov r9, rbx
    r9 = v5458;

    // 0x14188a402: mov rbx, r14
    rbx = v4359;

    // 0x14188a40c: mov rcx, rbx
    rcx = v5516;

    // 0x14188a413: mov r14, rbx
    r14 = v5516;

    // 0x14188a441: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4210;

    // 0x14188a465: mov r11, rsi
    r11 = v5447;

    // 0x14188a46f: mov rcx, r11
    rcx = v5629;

    // 0x14188a476: mov r14, r11
    r14 = v5629;

    // 0x14188a49f: mov r14, rdx
    r14 = v5700;

    // 0x14188a4b0: mov r11, rsi
    r11 = v5447;

    // 0x14188a4ba: mov rcx, r11
    rcx = v5726;

    // 0x14188a4c1: mov rdx, r11
    rdx = v5726;

    // 0x14188a4e2: mov rcx, rdx
    rcx = v5775;

    // 0x14188a4e5: sub rcx, r13
    rcx = v5793;

    // 0x14188a4eb: sub rcx, r8
    rcx = v5803;

    // 0x14188a4ee: sub rcx, rdi
    rcx = v5811;

    // 0x14188a50f: mov rcx, rsi
    rcx = v5846;

    // 0x14188a516: mov rdx, rsi
    rdx = v5846;

    // 0x14188a520: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4141;

    // 0x14188a539: mov rcx, rdx
    rcx = v5895;

    // 0x14188a53c: sub rcx, r13
    rcx = v5913;

    // 0x14188a542: sub rcx, r8
    rcx = v5923;

    // 0x14188a549: sub rcx, rdi
    rcx = v5931;

    // 0x14188a54c: sub rcx, r9
    rcx = v5943;

    // 0x14188a55c: add r13, qword ptr [rbp - 0x98]
    r13 = v2792;

    // 0x14188a567: add r13, rdi
    r13 = v5977;

    // 0x14188a56a: add r13, r9
    r13 = v5985;

    // 0x14188a571: mov r12, rbx
    r12 = v5877;

    // 0x14188a574: add r13, rdx
    r13 = v5993;

    // 0x14188a59a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2818;

    // 0x14188a59e: mov r8d, r15d
    r8 = t1;

    // 0x14188a5a6: and r8d, eax
    r8 = t2;

    // 0x14188a5a9: mov ecx, r15d
    rcx = t3;

    // 0x14188a5ac: and ecx, 0x3a581f6
    rcx = t4;

    // 0x14188a5b2: add ecx, ecx
    rcx = t5;

    // 0x14188a5b4: lea r9d, [r15 + 0x7a581f6]
    r9 = t6;

    // 0x14188a5bb: and r9d, eax
    r9 = t7;

    // 0x14188a5be: neg ecx
    rcx = t8;

    // 0x14188a5c0: add ecx, r15d
    rcx = t9;

    // 0x14188a5c3: add ecx, 0x7a581f6
    rcx = t10;

    // 0x14188a5c9: and ecx, eax
    rcx = t11;

    // 0x14188a5cb: mov rdx, r15
    rdx = v6057;

    // 0x14188a5ce: shr rdx, 0x1b
    rdx = t12;

    // 0x14188a5d2: mov esi, edx
    rsi = t13;

    // 0x14188a5d4: and esi, eax
    rsi = t14;

    // 0x14188a5d6: mov rdi, r15
    rdi = v6057;

    // 0x14188a5d9: shr rdi, 0x1a
    rdi = t15;

    // 0x14188a5dd: and edi, 0xa3cef
    rdi = t16;

    // 0x14188a5e8: seta bl
    rbx = t17;

    // 0x14188a5ee: adc edx, 0x51e77
    rdx = t18;

    // 0x14188a5f4: mov r8d, edx
    r8 = t18;

    // 0x14188a5f7: sub r8d, edi
    r8 = t19;

    // 0x14188a5fa: sub r8d, ebx
    r8 = t20;

    // 0x14188a5fd: mov r9d, r8d
    r9 = t20;

    // 0x14188a600: shl r8, 0x1b
    r8 = t21;

    // 0x14188a604: or rcx, r8
    rcx = t22;

    // 0x14188a607: and r9d, eax
    r9 = t23;

    // 0x14188a60a: and edx, eax
    rdx = t24;

    // 0x14188a60c: mov r8, r15
    r8 = v6057;

    // 0x14188a60f: shr r8, 0x36
    r8 = t25;

    // 0x14188a613: mov r10, r15
    r10 = v6057;

    // 0x14188a616: shr r10, 0x35
    r10 = t26;

    // 0x14188a61a: and r10d, 0xfa
    r10 = t27;

    // 0x14188a627: seta r11b
    r11 = t28;

    // 0x14188a62e: add edi, ebx
    rdi = t29;

    // 0x14188a630: sete r9b
    r9 = t30;

    // 0x14188a634: and r9d, ebx
    r9 = t31;

    // 0x14188a637: or r9d, r11d
    r9 = t32;

    // 0x14188a63a: or r9d, r10d
    r9 = t33;

    // 0x14188a63f: adc r8w, 0
    r8 = t34;

    // 0x14188a644: sub r8d, r9d
    r8 = t35;

    // 0x14188a651: and rcx, rax
    rcx = t36;

    // 0x14188a654: add r8d, 0x7d
    r8 = t37;

    // 0x14188a658: shl r8, 0x36
    r8 = t38;

    // 0x14188a65c: or rcx, r8
    rcx = t39;

    // 0x14188a65f: mov rax, qword ptr [rbp - 0x80]
    rax = v5107;

    // 0x14188a663: or rax, qword ptr [rbp - 0x78]
    rax = v6403;

    // 0x14188a667: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4837;

    // 0x14188a66b: or rdx, rax
    rdx = v6405;

    // 0x14188a672: mov r9, rax
    r9 = v6405;

    // 0x14188a679: or rdx, qword ptr [rbp - 0x30]
    rdx = v6414;

    // 0x14188a67d: mov r10, qword ptr [rbp - 0x90]
    r10 = v2805;

    // 0x14188a684: sub r10, rcx
    r10 = t40;

    // 0x14188a687: mov rsi, rdx
    rsi = v6445;

    // 0x14188a68a: imul rsi, r10
    rsi = v6454;

    // 0x14188a68e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5447;

    // 0x14188a692: mov rax, rbx
    rax = v6468;

    // 0x14188a695: sub rax, rcx
    rax = t41;

    // 0x14188a698: sub rax, rsi
    rax = t42;

    // 0x14188a69b: mov rdi, r10
    rdi = v6454;

    // 0x14188a6a1: add rsi, rcx
    rsi = t43;

    // 0x14188a6a4: mov r8, rax
    r8 = v6480;

    // 0x14188a6a7: mov r11, qword ptr [rbp - 0x10]
    r11 = v5592;

    // 0x14188a6af: add rsi, r8
    rsi = v6498;

    // 0x14188a6b2: sub rdi, r8
    rdi = v6490;

    // 0x14188a6b5: sub rax, r8
    rax = v6480;

    // 0x14188a6bc: add rsi, rdi
    rsi = v6514;

    // 0x14188a6bf: sub rax, rdi
    rax = v6530;

    // 0x14188a6ca: add rax, rsi
    rax = v6542;

    // 0x14188a6d4: sub r15, rcx
    r15 = t44;

    // 0x14188a6d7: imul rdx, r15
    rdx = v6592;

    // 0x14188a6db: add rcx, rdx
    rcx = t45;

    // 0x14188a6de: sub r10, rdx
    r10 = t46;

    // 0x14188a6e1: sub r15, rdx
    r15 = t47;

    // 0x14188a6e4: mov rdx, r10
    rdx = v6612;

    // 0x14188a6eb: add rcx, rdx
    rcx = v6604;

    // 0x14188a6ee: sub r15, rdx
    r15 = v6620;

    // 0x14188a6f1: sub r10, rdx
    r10 = v6612;

    // 0x14188a6fc: add rcx, r15
    rcx = v6634;

    // 0x14188a6ff: sub r10, r15
    r10 = v6650;

    // 0x14188a706: add r10, rcx
    r10 = v6673;

    // 0x14188a70d: mov rdi, r9
    rdi = v6432;

    // 0x14188a710: or rdi, r11
    rdi = v6712;

    // 0x14188a713: or rdi, r14
    rdi = v6714;

    // 0x14188a716: mov r9, qword ptr [rbp - 0x50]
    r9 = v2831;

    // 0x14188a71a: imul rdi, r9
    rdi = v6728;

    // 0x14188a750: mov r8, rbx
    r8 = v6468;

    // 0x14188a75a: mov rcx, r8
    rcx = v6778;

    // 0x14188a761: mov rax, r8
    rax = v6778;

    // 0x14188a783: mov r8, rbx
    r8 = v6468;

    // 0x14188a78d: mov rcx, r8
    rcx = v6841;

    // 0x14188a794: mov rsi, r8
    rsi = v6841;

    // 0x14188a7d5: mov rdx, r9
    rdx = v6728;

    // 0x14188a7dc: mov rcx, rdx
    rcx = v6929;

    // 0x14188a7e6: mov r10, r8
    r10 = v6899;

    // 0x14188a81b: mov r14, r8
    r14 = v6899;

    // 0x14188a864: mov r9, qword ptr [rbp - 0x50]
    r9 = v2831;

    // 0x14188a868: mov r14, r9
    r14 = v7150;

    // 0x14188a8b7: add rcx, qword ptr [rbp - 8]
    rcx = v6742;

    // 0x14188a8d7: mov r15, qword ptr [rbp - 0x70]
    r15 = v2897;

    // 0x14188a8ef: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3745;

    // 0x14188a8f3: or rdi, qword ptr [rbp - 0x60]
    rdi = v4837;

    // 0x14188a8fb: add rdi, rax
    rdi = v7287;

    // 0x14188a904: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6405;

    // 0x14188a908: imul rcx, r15
    rcx = v7349;

    // 0x14188a90f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3284;

    // 0x14188a948: sub r15, rax
    r15 = v7391;

    // 0x14188a95f: mov r8, rsi
    r8 = v7410;

    // 0x14188a973: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6929;

    // 0x14188a980: mov r12, r10
    r12 = v7491;

    // 0x14188a995: mov r11, rsi
    r11 = v7410;

    // 0x14188aa18: btr rdx, 0x3f
    rdx = v7635;

    // 0x14188aa1d: or rdx, rcx
    rdx = v7729;

    // 0x14188aa2e: add rax, rdi
    rax = v7363;

    // 0x14188aa31: add rax, r15
    rax = v7744;

    // 0x14188aa56: add r15, rcx
    r15 = v7788;

    // 0x14188aa59: mov r13, qword ptr [rbp - 0x120]
    r13 = v2947;

    // 0x14188aa60: sub r13, qword ptr [rbp - 0x48]
    r13 = t48;

    // 0x14188aa64: mov rax, qword ptr [rbp - 0x18]
    rax = v6414;

    // 0x14188aa68: imul rax, r13
    rax = v7802;

    // 0x14188aa70: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2805;

    // 0x14188aa77: mov edx, edi
    rdx = t49;

    // 0x14188aa7e: and edx, ecx
    rdx = t50;

    // 0x14188aa85: mov eax, edi
    rax = t51;

    // 0x14188aa87: and eax, esi
    rax = t52;

    // 0x14188aa89: add eax, eax
    rax = t53;

    // 0x14188aa8b: add esi, edi
    rsi = t54;

    // 0x14188aa8d: and esi, ecx
    rsi = t55;

    // 0x14188aa8f: neg eax
    rax = t56;

    // 0x14188aa91: add eax, edi
    rax = t57;

    // 0x14188aa93: add eax, 0xc9740
    rax = t58;

    // 0x14188aa98: and eax, ecx
    rax = t59;

    // 0x14188aa9a: mov r11, rdi
    r11 = v7827;

    // 0x14188aa9d: shr r11, 0x15
    r11 = t60;

    // 0x14188aaa1: mov r8d, r11d
    r8 = t61;

    // 0x14188aaa4: and r8d, ecx
    r8 = t62;

    // 0x14188aaa7: mov rcx, rdi
    rcx = v7827;

    // 0x14188aaaa: shr rcx, 0x14
    rcx = t63;

    // 0x14188aaae: and ecx, 0x1e42ea
    rcx = t64;

    // 0x14188aab9: seta r10b
    r10 = t65;

    // 0x14188aabf: adc r11d, 0xf2175
    r11 = t66;

    // 0x14188aac6: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4189;

    // 0x14188aacd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4338;

    // 0x14188aad4: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4530;

    // 0x14188aadf: mov edx, r11d
    rdx = t66;

    // 0x14188aae2: sub edx, ecx
    rdx = t67;

    // 0x14188aae4: sub edx, r10d
    rdx = t68;

    // 0x14188aae7: mov r12d, edx
    r12 = t68;

    // 0x14188aaea: shl rdx, 0x15
    rdx = t69;

    // 0x14188aaee: or rax, rdx
    rax = t70;

    // 0x14188aaf6: and r12d, edx
    r12 = t71;

    // 0x14188aaf9: mov r9, rdi
    r9 = v7827;

    // 0x14188aafc: shr r9, 0x2a
    r9 = t72;

    // 0x14188ab00: mov r14d, r9d
    r14 = t73;

    // 0x14188ab03: and r14d, edx
    r14 = t74;

    // 0x14188ab06: mov rsi, rdi
    rsi = v7827;

    // 0x14188ab09: shr rsi, 0x29
    rsi = t75;

    // 0x14188ab0d: and esi, 0x13e74c
    rsi = t76;

    // 0x14188ab13: and r11d, edx
    r11 = t77;

    // 0x14188ab1b: seta bl
    rbx = t78;

    // 0x14188ab1e: or ecx, r10d
    rcx = t79;

    // 0x14188ab21: neg ecx
    rcx = t80;

    // 0x14188ab2b: sete dl
    rdx = t81;

    // 0x14188ab2e: mov ecx, edx
    rcx = t82;

    // 0x14188ab30: and ecx, r10d
    rcx = t83;

    // 0x14188ab33: or ecx, ebx
    rcx = t84;

    // 0x14188ab38: adc r9d, 0x19f3a6
    r9 = t85;

    // 0x14188ab49: and rax, r8
    rax = t86;

    // 0x14188ab4c: mov r8d, r9d
    r8 = t85;

    // 0x14188ab4f: sub r8d, esi
    r8 = t87;

    // 0x14188ab52: sub r8d, ecx
    r8 = t88;

    // 0x14188ab55: mov r11d, r8d
    r11 = t88;

    // 0x14188ab58: shl r8, 0x2a
    r8 = t89;

    // 0x14188ab5c: or rax, r8
    rax = t90;

    // 0x14188ab5f: mov r8, rdi
    r8 = v7827;

    // 0x14188ab62: shr r8, 0x3f
    r8 = t91;

    // 0x14188ab66: xor r8d, dword ptr [rbp - 0x58]
    r8 = t92;

    // 0x14188ab6a: shr rdi, 0x3e
    rdi = t93;

    // 0x14188ab6e: xor dil, r8b
    rdi = t94;

    // 0x14188ab77: and r11d, r8d
    r11 = t95;

    // 0x14188ab7a: and r9d, r8d
    r9 = t96;

    // 0x14188ab80: seta r8b
    r8 = t97;

    // 0x14188ab84: xor r8b, dil
    r8 = t98;

    // 0x14188ab8a: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x14188ab91: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6019;

    // 0x14188ab9c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6573;

    // 0x14188aba8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6693;

    // 0x14188abb4: mov rdi, qword ptr [rbp - 8]
    rdi = v7266;

    // 0x14188abc0: seta r9b
    r9 = t99;

    // 0x14188abcc: and dl, r10b
    rdx = t100;

    // 0x14188abcf: or bl, dl
    rbx = t101;

    // 0x14188abd1: or ecx, esi
    rcx = t102;

    // 0x14188abd3: neg ecx
    rcx = t103;

    // 0x14188abdb: sete cl
    rcx = t104;

    // 0x14188abde: and cl, bl
    rcx = t105;

    // 0x14188abe0: or cl, r9b
    rcx = t106;

    // 0x14188abe3: xor cl, r8b
    rcx = t107;

    // 0x14188abe6: movzx ecx, cl
    rcx = t108;

    // 0x14188abe9: shl rcx, 0x3f
    rcx = t109;

    // 0x14188abed: btr rax, 0x3f
    rax = t110;

    // 0x14188abf2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5447;

    // 0x14188abf6: sub rax, rdx
    rax = t111;

    // 0x14188abf9: add rax, rcx
    rax = t112;

    // 0x14188abfc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7812;

    // 0x14188ac00: lea rcx, [rsi + rdx]
    rcx = t113;

    // 0x14188ac04: sub rax, rsi
    rax = t114;

    // 0x14188ac07: sub r13, rsi
    r13 = t115;

    // 0x14188ac0a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5592;

    // 0x14188ac12: add rcx, rax
    rcx = v8462;

    // 0x14188ac15: sub r13, rax
    r13 = v8472;

    // 0x14188ac18: mov rax, qword ptr [rbp - 0x100]
    rax = v4671;

    // 0x14188ac26: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4782;

    // 0x14188ac2d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6405;

    // 0x14188ac34: or rsi, rax
    rsi = v8515;

    // 0x14188ac37: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x14188ac3e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4866;

    // 0x14188ac56: imul rsi, rax
    rsi = v8537;

    // 0x14188ac5d: mov r9, rsi
    r9 = v8545;

    // 0x14188ac60: mov rax, qword ptr [rbp - 0xc8]
    rax = v5775;

    // 0x14188ac6a: mov r10, r8
    r10 = v8549;

    // 0x14188ac7a: mov rax, qword ptr [rbp - 0x68]
    rax = v5757;

    // 0x14188ac82: mov r8, qword ptr [rbp - 0x20]
    r8 = v6005;

    // 0x14188ac86: or rax, r8
    rax = v8587;

    // 0x14188ac8d: add r13, rcx
    r13 = v8486;

    // 0x14188ac98: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5895;

    // 0x14188aca2: sub rcx, rsi
    rcx = v8621;

    // 0x14188aca5: mov r10, rcx
    r10 = v8629;

    // 0x14188acbc: add r9, rsi
    r9 = v8653;

    // 0x14188accc: add rdx, rcx
    rdx = v8671;

    // 0x14188ace1: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4410;

    // 0x14188aceb: imul rcx, qword ptr [rbp - 0x80]
    rcx = v8702;

    // 0x14188acf0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5313;

    // 0x14188acfd: mov r8, rdx
    r8 = v8724;

    // 0x14188ad25: add rcx, rdx
    rcx = v8766;

    // 0x14188ad30: mov r8, qword ptr [rbp - 0x30]
    r8 = v3745;

    // 0x14188ad34: mov rdx, r8
    rdx = v8793;

    // 0x14188ad4f: lea rcx, [r8 + r9]
    rcx = v8803;

    // 0x14188ad66: sub r8, rcx
    r8 = v8799;

    // 0x14188ad69: add rsi, r8
    rsi = v8811;

    // 0x14188ad6c: imul rsi, rbx
    rsi = v8825;

    // 0x14188ad84: sub r8, rdi
    r8 = v8837;

    // 0x14188ad8e: mov rax, qword ptr [rbp - 0x88]
    rax = v3123;

    // 0x14188ad95: mov r9, qword ptr [rbp - 0x40]
    r9 = v6038;

    // 0x14188ada2: add rcx, rdx
    rcx = v8813;

    // 0x14188ada5: add rcx, rsi
    rcx = v8833;

    // 0x14188ada8: add rcx, rdi
    rcx = v8907;

    // 0x14188adab: add rcx, r8
    rcx = v8915;

    // 0x14188adc5: pop rbp
    rbp = v2057;

    // 0x14276fc5d: mov rbp, rsp
    rbp = v8962;

    // 0x14276fc67: mov r14, qword ptr [r12 + 0xa8]
    r14 = v8341;

    // 0x14276fc6f: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v8774;

    // 0x14276fc89: mov r9, r14
    r9 = v8984;

    // 0x14276fca9: mov r11, r14
    r11 = v8984;

    // 0x14276fcd3: or r13, rdx
    r13 = v9116;

    // 0x14276fcf4: mov rdx, r8
    rdx = v8986;

    // 0x14276fd45: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14276fd57: sub r8, rsi
    r8 = v9259;

    // 0x14276fd88: mov rsi, r12
    rsi = v8300;

    // 0x14276fdb1: add r8, r12
    r8 = v9366;

    // 0x14276fdea: or rdx, rcx
    rdx = v9446;

    // 0x14276fdf1: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v7792;

    // 0x14276fe02: mov rbx, rcx
    rbx = v9480;

    // 0x14276fe05: mov r15, rcx
    r15 = v9480;

    // 0x14276fe08: xor rbx, r9
    rbx = v9482;

    // 0x14276fe0f: mov rcx, rbx
    rcx = v9495;

    // 0x14276fe16: mov r10, rbx
    r10 = v9495;

    // 0x14276fe1d: shr r10, cl
    r10 = v9510;

    // 0x14276fe2a: mov r12, r15
    r12 = v9486;

    // 0x14276fe2d: xor r12, r14
    r12 = v9524;

    // 0x14276fe34: mov rcx, r12
    rcx = v9535;

    // 0x14276fe3b: mov r11, r12
    r11 = v9535;

    // 0x14276fe6d: mov rbx, r15
    rbx = v9486;

    // 0x14276fe70: xor rbx, r10
    rbx = v9603;

    // 0x14276fe77: mov rcx, rbx
    rcx = v9614;

    // 0x14276fe7e: mov r14, rbx
    r14 = v9614;

    // 0x14276fea9: mov r14, r15
    r14 = v9486;

    // 0x14276feb3: xor r14, rbx
    r14 = v9670;

    // 0x14276feba: mov rcx, r14
    rcx = v9692;

    // 0x14276fec1: mov r12, r14
    r12 = v9692;

    // 0x14276fefa: mov rax, qword ptr [rbp - 0x18]
    rax = v9181;

    // 0x14276fefe: lea rsi, [rax + r13]
    rsi = v9123;

    // 0x14276ff0f: mov r12, r15
    r12 = v9486;

    // 0x14276ff12: xor r12, r14
    r12 = v9793;

    // 0x14276ff19: mov rcx, r12
    rcx = v9804;

    // 0x14276ff20: mov r13, r12
    r13 = v9804;

    // 0x14276ff2a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8300;

    // 0x14276ff2e: mov rax, qword ptr [rcx]
    rax = v8302;

    // 0x14276ff38: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x14276ff3c: mov rdx, qword ptr [rcx + 0x88]
    rdx = v8328;

    // 0x14276ff43: mov r10, qword ptr [rcx + 0x158]
    r10 = v2059;

    // 0x14276ff4e: mov rcx, qword ptr [rcx + 0x198]
    rcx = v8679;

    // 0x14276ff85: mov r11, rdx
    r11 = v9850;

    // 0x14276ff88: mov r8, rdx
    r8 = v9850;

    // 0x14276ff8b: xor r8, rsi
    r8 = t116;

    // 0x14276ff8e: imul r8, rsi
    r8 = t117;

    // 0x14276ff92: mov rcx, r8
    rcx = v9939;

    // 0x14276ff95: shr rcx, 0x3c
    rcx = t118;

    // 0x14276ff99: mov rdi, r8
    rdi = v9939;

    // 0x14276ff9c: shr rdi, 0x20
    rdi = t119;

    // 0x14276ffa0: shr rdi, cl
    rdi = t120;

    // 0x14276ffaa: mov rdx, r10
    rdx = v9975;

    // 0x14276ffad: xor rdi, r8
    rdi = t121;

    // 0x14276ffb0: imul rdi, rsi
    rdi = t122;

    // 0x14276ffbe: mov r9, r11
    r9 = v9928;

    // 0x14276ffc1: xor r9, r8
    r9 = t123;

    // 0x14276ffc4: imul r9, r8
    r9 = t124;

    // 0x14276ffc8: mov rcx, r9
    rcx = v10003;

    // 0x14276ffcb: shr rcx, 0x3c
    rcx = t125;

    // 0x14276ffcf: mov rsi, r9
    rsi = v10003;

    // 0x14276ffd2: shr rsi, 0x20
    rsi = t126;

    // 0x14276ffd6: shr rsi, cl
    rsi = t127;

    // 0x14276ffd9: xor rsi, r9
    rsi = t128;

    // 0x14276ffdc: imul rsi, r8
    rsi = t129;

    // 0x14276ffe0: xor rdi, rsi
    rdi = t130;

    // 0x14276ffed: mov r9, r11
    r9 = v9928;

    // 0x14276fff0: mov r12, r11
    r12 = v9928;

    // 0x14276fff3: xor r9, r8
    r9 = t131;

    // 0x14276fff6: imul r9, r8
    r9 = t132;

    // 0x14276fffa: mov rcx, r9
    rcx = v10063;

    // 0x14276fffd: shr rcx, 0x3c
    rcx = t133;

    // 0x142770001: mov r11, r9
    r11 = v10063;

    // 0x142770004: shr r11, 0x20
    r11 = t134;

    // 0x142770008: shr r11, cl
    r11 = t135;

    // 0x142770015: xor rcx, rdi
    rcx = t136;

    // 0x142770018: xor r11, r9
    r11 = t137;

    // 0x14277001b: imul r11, r8
    r11 = t138;

    // 0x14277001f: xor r11, rsi
    r11 = t139;

    // 0x14277002c: xor rdi, r11
    rdi = t140;

    // 0x14277002f: mov r15, qword ptr [rbp - 0x10]
    r15 = v9158;

    // 0x142770036: mov r10, qword ptr [rbp - 0x40]
    r10 = v9154;

    // 0x142770047: sub r8, rdx
    r8 = v10141;

    // 0x14277004a: mov r14, rdx
    r14 = v9979;

    // 0x142770069: or rdi, rcx
    rdi = t141;

    // 0x142770070: sete bl
    rbx = t142;

    // 0x14277007d: mov r9, r12
    r9 = v10054;

    // 0x142770084: xor r9, rdi
    r9 = t143;

    // 0x142770087: imul r9, rdi
    r9 = t144;

    // 0x14277008b: mov rcx, r9
    rcx = v10231;

    // 0x14277008e: shr rcx, 0x3c
    rcx = t145;

    // 0x142770092: mov r11, r9
    r11 = v10231;

    // 0x142770095: shr r11, 0x20
    r11 = t146;

    // 0x142770099: shr r11, cl
    r11 = t147;

    // 0x14277009f: xor r11, r9
    r11 = t148;

    // 0x1427700a2: imul r11, rdi
    r11 = t149;

    // 0x1427700a6: xor r11, rsi
    r11 = t150;

    // 0x1427700b5: xor rdx, r11
    rdx = t151;

    // 0x1427700bc: sete cl
    rcx = t152;

    // 0x1427700bf: mov r15, rcx
    r15 = v10312;

    // 0x1427700cc: mov rdi, r12
    rdi = v10054;

    // 0x1427700cf: xor rdi, rdx
    rdi = t153;

    // 0x1427700d2: imul rdi, rdx
    rdi = t154;

    // 0x1427700d6: mov rcx, rdi
    rcx = v10327;

    // 0x1427700d9: shr rcx, 0x3c
    rcx = t155;

    // 0x1427700dd: mov r9, rdi
    r9 = v10327;

    // 0x1427700e0: shr r9, 0x20
    r9 = t156;

    // 0x1427700e4: shr r9, cl
    r9 = t157;

    // 0x1427700f4: xor r9, rdi
    r9 = t158;

    // 0x1427700f7: imul r9, rdx
    r9 = t159;

    // 0x1427700fb: xor r9, rsi
    r9 = t160;

    // 0x1427700fe: add r8, r14
    r8 = v10151;

    // 0x142770101: sub r9, r8
    r9 = v10387;

    // 0x14277010e: add rcx, r9
    rcx = t161;

    // 0x142770115: mov rsi, rcx
    rsi = v10420;

    // 0x14277012a: add rsi, r8
    rsi = v10394;

    // 0x14277012d: mov r11, rsi
    r11 = v10445;

    // 0x14277013a: mov r9, rax
    r9 = v9848;

    // 0x14277013d: xor r9, rdi
    r9 = t162;

    // 0x142770140: imul r9, rdi
    r9 = t163;

    // 0x142770144: mov rcx, r9
    rcx = v10466;

    // 0x142770147: shr rcx, 0x3c
    rcx = t164;

    // 0x14277014b: mov rsi, r9
    rsi = v10466;

    // 0x14277014e: shr rsi, 0x20
    rsi = t165;

    // 0x142770152: shr rsi, cl
    rsi = t166;

    // 0x14277015f: mov r14, rax
    r14 = v9848;

    // 0x142770162: xor r14, rbx
    r14 = t167;

    // 0x142770165: imul r14, rbx
    r14 = t168;

    // 0x142770169: mov rcx, r14
    rcx = v10506;

    // 0x14277016c: shr rcx, 0x3c
    rcx = t169;

    // 0x142770170: mov r8, r14
    r8 = v10506;

    // 0x142770173: shr r8, 0x20
    r8 = t170;

    // 0x142770177: shr r8, cl
    r8 = t171;

    // 0x14277017a: xor rsi, r9
    rsi = t172;

    // 0x14277017d: imul rsi, rdi
    rsi = t173;

    // 0x142770181: xor r8, r14
    r8 = t174;

    // 0x142770184: imul r8, rbx
    r8 = t175;

    // 0x142770188: xor rsi, r8
    rsi = t176;

    // 0x142770195: xor rdi, rsi
    rdi = t177;

    // 0x1427701a2: mov r9, rax
    r9 = v9848;

    // 0x1427701a5: xor r9, rsi
    r9 = t178;

    // 0x1427701a8: imul r9, rsi
    r9 = t179;

    // 0x1427701ac: mov rcx, r9
    rcx = v10584;

    // 0x1427701af: shr rcx, 0x3c
    rcx = t180;

    // 0x1427701b3: mov rbx, r9
    rbx = v10584;

    // 0x1427701b6: shr rbx, 0x20
    rbx = t181;

    // 0x1427701ba: shr rbx, cl
    rbx = t182;

    // 0x1427701bd: xor rbx, r9
    rbx = t183;

    // 0x1427701c0: imul rbx, rsi
    rbx = t184;

    // 0x1427701c4: xor rbx, r8
    rbx = t185;

    // 0x1427701d1: xor rcx, rbx
    rcx = t186;

    // 0x1427701eb: sub r15, r11
    r15 = v10662;

    // 0x1427701f2: or rcx, rdi
    rcx = t187;

    // 0x1427701f5: sete bl
    rbx = t188;

    // 0x142770202: mov rdi, rax
    rdi = v9848;

    // 0x142770205: xor rdi, rsi
    rdi = t189;

    // 0x142770208: imul rdi, rsi
    rdi = t190;

    // 0x14277020c: mov rcx, rdi
    rcx = v10696;

    // 0x14277020f: shr rcx, 0x3c
    rcx = t191;

    // 0x142770213: mov r14, rdi
    r14 = v10696;

    // 0x142770216: shr r14, 0x20
    r14 = t192;

    // 0x14277021a: shr r14, cl
    r14 = t193;

    // 0x14277021d: xor r14, rdi
    r14 = t194;

    // 0x142770220: imul r14, rsi
    r14 = t195;

    // 0x142770226: xor r14, r8
    r14 = t196;

    // 0x142770238: sete sil
    rsi = t197;

    // 0x14277023c: mov r9, rsi
    r9 = v10767;

    // 0x14277024c: xor rax, rdi
    rax = t198;

    // 0x14277024f: imul rax, rdi
    rax = t199;

    // 0x142770253: mov rcx, rax
    rcx = v10782;

    // 0x142770256: shr rcx, 0x3c
    rcx = t200;

    // 0x14277025a: mov rsi, rax
    rsi = v10782;

    // 0x14277025d: shr rsi, 0x20
    rsi = t201;

    // 0x142770261: shr rsi, cl
    rsi = t202;

    // 0x14277026b: xor rsi, rax
    rsi = t203;

    // 0x14277026e: imul rsi, rdi
    rsi = t204;

    // 0x142770272: xor rsi, r8
    rsi = t205;

    // 0x142770275: mov rdx, rsi
    rdx = v10840;

    // 0x142770278: sub rdx, r11
    rdx = v10847;

    // 0x14277027b: mov r13, r11
    r13 = v10453;

    // 0x142770282: sub rdx, r15
    rdx = v10849;

    // 0x14277028f: mov r11, qword ptr [rbp - 0x70]
    r11 = v9852;

    // 0x142770293: mov r8, r11
    r8 = v10880;

    // 0x142770296: xor r8, rdi
    r8 = t206;

    // 0x142770299: imul r8, rdi
    r8 = t207;

    // 0x14277029d: mov rcx, r8
    rcx = v10891;

    // 0x1427702a0: shr rcx, 0x3c
    rcx = t208;

    // 0x1427702a4: mov rax, r8
    rax = v10891;

    // 0x1427702a7: shr rax, 0x20
    rax = t209;

    // 0x1427702ab: shr rax, cl
    rax = t210;

    // 0x1427702b8: add rbx, rdx
    rbx = t211;

    // 0x1427702bb: xor rax, r8
    rax = t212;

    // 0x1427702be: imul rax, rdi
    rax = t213;

    // 0x1427702cc: mov rdi, r11
    rdi = v10880;

    // 0x1427702cf: xor rdi, rdx
    rdi = t214;

    // 0x1427702d2: imul rdi, rdx
    rdi = t215;

    // 0x1427702d6: mov rcx, rdi
    rcx = v10952;

    // 0x1427702d9: shr rcx, 0x3c
    rcx = t216;

    // 0x1427702dd: mov r8, rdi
    r8 = v10952;

    // 0x1427702e0: shr r8, 0x20
    r8 = t217;

    // 0x1427702e4: shr r8, cl
    r8 = t218;

    // 0x1427702e7: xor r8, rdi
    r8 = t219;

    // 0x1427702ea: imul r8, rdx
    r8 = t220;

    // 0x1427702ee: xor r8, rax
    r8 = t221;

    // 0x1427702fb: xor rdx, r8
    rdx = t222;

    // 0x142770308: mov r8, r11
    r8 = v10880;

    // 0x14277030b: xor r8, rdi
    r8 = t223;

    // 0x14277030e: imul r8, rdi
    r8 = t224;

    // 0x142770312: mov rcx, r8
    rcx = v11019;

    // 0x142770315: shr rcx, 0x3c
    rcx = t225;

    // 0x142770319: mov r14, r8
    r14 = v11019;

    // 0x14277031c: shr r14, 0x20
    r14 = t226;

    // 0x142770320: shr r14, cl
    r14 = t227;

    // 0x142770323: xor r14, r8
    r14 = t228;

    // 0x142770326: imul r14, rdi
    r14 = t229;

    // 0x14277032a: xor r14, rax
    r14 = t230;

    // 0x142770337: xor rcx, r14
    rcx = t231;

    // 0x14277033e: mov r9, qword ptr [rbp - 0x20]
    r9 = v9227;

    // 0x14277034c: add r12, r13
    r12 = v10857;

    // 0x142770359: sub r13, r12
    r13 = v11100;

    // 0x142770368: or rcx, rdx
    rcx = t232;

    // 0x14277036b: sete dl
    rdx = t233;

    // 0x142770378: mov r8, r11
    r8 = v10880;

    // 0x14277037b: xor r8, rdi
    r8 = t234;

    // 0x14277037e: imul r8, rdi
    r8 = t235;

    // 0x142770382: mov rcx, r8
    rcx = v11147;

    // 0x142770385: shr rcx, 0x3c
    rcx = t236;

    // 0x142770389: mov r14, r8
    r14 = v11147;

    // 0x14277038c: shr r14, 0x20
    r14 = t237;

    // 0x142770390: shr r14, cl
    r14 = t238;

    // 0x142770393: and dl, r9b
    rdx = t239;

    // 0x142770396: xor r14, r8
    r14 = t240;

    // 0x142770399: imul r14, rdi
    r14 = t241;

    // 0x14277039d: xor r14, rax
    r14 = t242;

    // 0x1427703af: sete dil
    rdi = t243;

    // 0x1427703b3: mov r8, rdi
    r8 = v11218;

    // 0x1427703c0: xor r11, r14
    r11 = t244;

    // 0x1427703c3: imul r11, r14
    r11 = t245;

    // 0x1427703c7: mov rcx, r11
    rcx = v11231;

    // 0x1427703ca: shr rcx, 0x3c
    rcx = t246;

    // 0x1427703ce: mov r10, r11
    r10 = v11231;

    // 0x1427703d1: shr r10, 0x20
    r10 = t247;

    // 0x1427703d5: shr r10, cl
    r10 = t248;

    // 0x1427703e2: xor r10, r11
    r10 = t249;

    // 0x1427703e5: imul r10, r14
    r10 = t250;

    // 0x1427703e9: xor r10, rax
    r10 = t251;

    // 0x1427703ec: mov rax, r10
    rax = v11291;

    // 0x1427703ef: sub rax, qword ptr [rbp - 0x10]
    rax = v11298;

    // 0x1427703f3: sub rax, r15
    rax = v11300;

    // 0x1427703f6: sub rax, rbx
    rax = v11308;

    // 0x1427703f9: sub rax, r13
    rax = v11316;

    // 0x142770406: add rcx, rax
    rcx = t252;

    // 0x142770409: mov rax, qword ptr [rbp - 0x90]
    rax = v9835;

    // 0x142770410: add r12, rax
    r12 = v11342;

    // 0x142770413: add r12, r13
    r12 = v11344;

    // 0x142770427: add rdx, rcx
    rdx = v11362;

    // 0x14277042e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10054;

    // 0x142770432: sub rcx, qword ptr [rbp - 0x48]
    rcx = t253;

    // 0x14277043a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9154;

    // 0x14277044b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10294;

    // 0x14277044f: or rcx, qword ptr [rbp - 0x28]
    rcx = t254;

    // 0x142770453: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9462;

    // 0x142770457: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9758;

    // 0x142770463: setne r14b
    r14 = t255;

    // 0x142770471: mov rcx, rdi
    rcx = v11414;

    // 0x14277047b: mov r15, rax
    r15 = v11342;

    // 0x1427704a3: add rax, rsi
    rax = t256;

    // 0x1427704a6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10649;

    // 0x1427704ae: sub rax, r13
    rax = v11533;

    // 0x1427704bb: add rdi, rax
    rdi = t257;

    // 0x1427704be: mov rax, qword ptr [rbp - 0x60]
    rax = v10811;

    // 0x1427704c6: or rax, rsi
    rax = v11541;

    // 0x1427704d6: sub rsi, rdx
    rsi = v11580;

    // 0x1427704e6: mov r9, qword ptr [rbp - 0x88]
    r9 = v10358;

    // 0x1427704ed: or r9, qword ptr [rbp - 0xa0]
    r9 = v10172;

    // 0x142770510: or r14b, byte ptr [rbp - 1]
    r14 = t258;

    // 0x142770514: and r14b, bl
    r14 = t259;

    // 0x142770525: add rbx, r9
    rbx = v11644;

    // 0x14277052c: mov r8, qword ptr [rbp - 0x68]
    r8 = v11110;

    // 0x142770530: or rax, r8
    rax = v11658;

    // 0x142770533: movzx r14d, r14b
    r14 = t260;

    // 0x142770537: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11262;

    // 0x14277053b: or r14, rcx
    r14 = v11669;

    // 0x14277053e: or r14, rax
    r14 = v11673;

    // 0x142770541: imul r14, qword ptr [rbp - 0x18]
    r14 = t261;

    // 0x142770546: add r14, qword ptr [rbp - 0x48]
    r14 = t262;

    // 0x14277054a: mov r12, qword ptr [rbp - 0x50]
    r12 = v8300;

    // 0x14277054e: mov rax, qword ptr [rbp - 0x10]
    rax = v11374;

    // 0x142770569: or rax, rcx
    rax = v11734;

    // 0x142770576: imul r11, rax
    r11 = v11748;

    // 0x142770587: imul r14, qword ptr [rbp - 0xb0]
    r14 = v8984;

    // 0x1427705a1: imul r11, rax
    r11 = v11779;

    // 0x1427705c2: mov rax, qword ptr [rbp - 0x28]
    rax = v11447;

    // 0x1427705c6: sub r15, rax
    r15 = v11484;

    // 0x1427705c9: add rax, rdx
    rax = v11640;

    // 0x1427705cc: sub r15, rdx
    r15 = v11812;

    // 0x1427705dc: add r15, r10
    r15 = t263;

    // 0x1427705e3: add rax, rcx
    rax = v11854;

    // 0x1427705e6: sub r15, rcx
    r15 = v11846;

    // 0x1427705f3: add rcx, r15
    rcx = t264;

    // 0x1427705f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v11262;

    // 0x1427705fe: add rcx, rax
    rcx = v11858;

    // 0x142770609: add r13, qword ptr [rbp - 0x30]
    r13 = v11466;

    // 0x14277061a: add rax, rdi
    rax = v11919;

    // 0x142770625: mov rax, qword ptr [rbp - 0x38]
    rax = v11496;

    // 0x142770629: add rax, qword ptr [rbp - 0x98]
    rax = v11946;

    // 0x142770638: or r10, r8
    r10 = v11658;

    // 0x14277063b: sub r9, rbx
    r9 = v11622;

    // 0x142770648: add rax, r9
    rax = v11982;

    // 0x14277064f: add rsi, qword ptr [rbp - 0x58]
    rsi = v9238;

    // 0x142770653: add rsi, rbx
    rsi = v11996;

    // 0x142770656: add rsi, rax
    rsi = v12004;

    // 0x142770671: pop rbp
    rbp = v8957;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11927;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11948;

    // 0x14038d65a: mov rsp, r12
    rsp = v11699;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t265;
    zmm0 = t266;
    zmm0 = t267;
    zmm0 = t268;
    zmm0 = t269;
    zmm0 = t270;
    zmm0 = t271;
    zmm0 = t272;
    zmm0 = t273;
    zmm0 = t274;

    // 0x14038d691: mov r12, rsp
    r12 = v12858;

    // 0x14276fc5d: mov rbp, rsp
    rbp = v12950;

    // 0x14276fc6f: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v12911;

    // 0x14276fc89: mov r9, r14
    r9 = v12972;

    // 0x14276fca9: mov r11, r14
    r11 = v12972;

    // 0x14276fcd3: or r13, rdx
    r13 = v13104;

    // 0x14276fcf4: mov rdx, r8
    rdx = v12974;

    // 0x14276fd0d: imul rsi, rax
    rsi = v13161;

    // 0x14276fd88: mov rsi, r12
    rsi = v12867;

    // 0x14276fdb1: add r8, r12
    r8 = v13335;

    // 0x14276fdea: or rdx, rcx
    rdx = v13434;

    // 0x14276fe02: mov rbx, rcx
    rbx = v13468;

    // 0x14276fe05: mov r15, rcx
    r15 = v13468;

    // 0x14276fe08: xor rbx, r9
    rbx = v13470;

    // 0x14276fe0f: mov rcx, rbx
    rcx = v13483;

    // 0x14276fe16: mov r10, rbx
    r10 = v13483;

    // 0x14276fe1d: shr r10, cl
    r10 = v13498;

    // 0x14276fe2a: mov r12, r15
    r12 = v13474;

    // 0x14276fe2d: xor r12, r14
    r12 = v13512;

    // 0x14276fe34: mov rcx, r12
    rcx = v13523;

    // 0x14276fe3b: mov r11, r12
    r11 = v13523;

    // 0x14276fe6d: mov rbx, r15
    rbx = v13474;

    // 0x14276fe70: xor rbx, r10
    rbx = v13591;

    // 0x14276fe77: mov rcx, rbx
    rcx = v13602;

    // 0x14276fe7e: mov r14, rbx
    r14 = v13602;

    // 0x14276fea9: mov r14, r15
    r14 = v13474;

    // 0x14276feb3: xor r14, rbx
    r14 = v13658;

    // 0x14276feba: mov rcx, r14
    rcx = v13680;

    // 0x14276fec1: mov r12, r14
    r12 = v13680;

    // 0x14276feec: imul rax, qword ptr [rbp - 0x10]
    rax = v13738;

    // 0x14276fefa: mov rax, qword ptr [rbp - 0x18]
    rax = v13169;

    // 0x14276ff0f: mov r12, r15
    r12 = v13474;

    // 0x14276ff12: xor r12, r14
    r12 = v13781;

    // 0x14276ff19: mov rcx, r12
    rcx = v13792;

    // 0x14276ff20: mov r13, r12
    r13 = v13792;

    // 0x14276ff2a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12867;

    // 0x14276ff2e: mov rax, qword ptr [rcx]
    rax = v12890;

    // 0x14276ff38: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x14276ff3c: mov rdx, qword ptr [rcx + 0x88]
    rdx = v11691;

    // 0x14276ff43: mov r10, qword ptr [rcx + 0x158]
    r10 = v2059;

    // 0x14276ff85: mov r11, rdx
    r11 = v13838;

    // 0x14276ff88: mov r8, rdx
    r8 = v13838;

    // 0x14276ff8b: xor r8, rsi
    r8 = t275;

    // 0x14276ff8e: imul r8, rsi
    r8 = t276;

    // 0x14276ff92: mov rcx, r8
    rcx = v13927;

    // 0x14276ff95: shr rcx, 0x3c
    rcx = t277;

    // 0x14276ff99: mov rdi, r8
    rdi = v13927;

    // 0x14276ff9c: shr rdi, 0x20
    rdi = t278;

    // 0x14276ffa0: shr rdi, cl
    rdi = t279;

    // 0x14276ffaa: mov rdx, r10
    rdx = v13963;

    // 0x14276ffad: xor rdi, r8
    rdi = t280;

    // 0x14276ffb0: imul rdi, rsi
    rdi = t281;

    // 0x14276ffbe: mov r9, r11
    r9 = v13916;

    // 0x14276ffc1: xor r9, r8
    r9 = t282;

    // 0x14276ffc4: imul r9, r8
    r9 = t283;

    // 0x14276ffc8: mov rcx, r9
    rcx = v13991;

    // 0x14276ffcb: shr rcx, 0x3c
    rcx = t284;

    // 0x14276ffcf: mov rsi, r9
    rsi = v13991;

    // 0x14276ffd2: shr rsi, 0x20
    rsi = t285;

    // 0x14276ffd6: shr rsi, cl
    rsi = t286;

    // 0x14276ffd9: xor rsi, r9
    rsi = t287;

    // 0x14276ffdc: imul rsi, r8
    rsi = t288;

    // 0x14276ffe0: xor rdi, rsi
    rdi = t289;

    // 0x14276ffed: mov r9, r11
    r9 = v13916;

    // 0x14276fff0: mov r12, r11
    r12 = v13916;

    // 0x14276fff3: xor r9, r8
    r9 = t290;

    // 0x14276fff6: imul r9, r8
    r9 = t291;

    // 0x14276fffa: mov rcx, r9
    rcx = v14051;

    // 0x14276fffd: shr rcx, 0x3c
    rcx = t292;

    // 0x142770001: mov r11, r9
    r11 = v14051;

    // 0x142770004: shr r11, 0x20
    r11 = t293;

    // 0x142770008: shr r11, cl
    r11 = t294;

    // 0x142770015: xor rcx, rdi
    rcx = t295;

    // 0x142770018: xor r11, r9
    r11 = t296;

    // 0x14277001b: imul r11, r8
    r11 = t297;

    // 0x14277001f: xor r11, rsi
    r11 = t298;

    // 0x14277002c: xor rdi, r11
    rdi = t299;

    // 0x14277002f: mov r15, qword ptr [rbp - 0x10]
    r15 = v13146;

    // 0x142770036: mov r10, qword ptr [rbp - 0x40]
    r10 = v13142;

    // 0x142770047: sub r8, rdx
    r8 = v14129;

    // 0x14277004a: mov r14, rdx
    r14 = v13967;

    // 0x142770065: imul r8, rdx
    r8 = v14152;

    // 0x142770069: or rdi, rcx
    rdi = t300;

    // 0x142770070: sete bl
    rbx = t301;

    // 0x14277007d: mov r9, r12
    r9 = v14042;

    // 0x142770084: xor r9, rdi
    r9 = t302;

    // 0x142770087: imul r9, rdi
    r9 = t303;

    // 0x14277008b: mov rcx, r9
    rcx = v14219;

    // 0x14277008e: shr rcx, 0x3c
    rcx = t304;

    // 0x142770092: mov r11, r9
    r11 = v14219;

    // 0x142770095: shr r11, 0x20
    r11 = t305;

    // 0x142770099: shr r11, cl
    r11 = t306;

    // 0x14277009c: and bl, r15b
    rbx = t307;

    // 0x14277009f: xor r11, r9
    r11 = t308;

    // 0x1427700a2: imul r11, rdi
    r11 = t309;

    // 0x1427700a6: xor r11, rsi
    r11 = t310;

    // 0x1427700b5: xor rdx, r11
    rdx = t311;

    // 0x1427700bc: sete cl
    rcx = t312;

    // 0x1427700bf: mov r15, rcx
    r15 = v14300;

    // 0x1427700cc: mov rdi, r12
    rdi = v14042;

    // 0x1427700cf: xor rdi, rdx
    rdi = t313;

    // 0x1427700d2: imul rdi, rdx
    rdi = t314;

    // 0x1427700d6: mov rcx, rdi
    rcx = v14315;

    // 0x1427700d9: shr rcx, 0x3c
    rcx = t315;

    // 0x1427700dd: mov r9, rdi
    r9 = v14315;

    // 0x1427700e0: shr r9, 0x20
    r9 = t316;

    // 0x1427700e4: shr r9, cl
    r9 = t317;

    // 0x1427700e7: movzx ecx, bl
    rcx = t318;

    // 0x1427700ea: and r15d, ecx
    r15 = t319;

    // 0x1427700f4: xor r9, rdi
    r9 = t320;

    // 0x1427700f7: imul r9, rdx
    r9 = t321;

    // 0x1427700fb: xor r9, rsi
    r9 = t322;

    // 0x1427700fe: add r8, r14
    r8 = v14173;

    // 0x142770101: sub r9, r8
    r9 = t323;

    // 0x14277010e: add rcx, r9
    rcx = t324;

    // 0x142770111: imul rcx, r15
    rcx = t325;

    // 0x142770115: mov rsi, rcx
    rsi = v14411;

    // 0x14277012a: add rsi, r8
    rsi = t326;

    // 0x14277012d: mov r11, rsi
    r11 = v14436;

    // 0x14277013a: mov r9, rax
    r9 = v13836;

    // 0x14277013d: xor r9, rdi
    r9 = t327;

    // 0x142770140: imul r9, rdi
    r9 = t328;

    // 0x142770144: mov rcx, r9
    rcx = v14457;

    // 0x142770147: shr rcx, 0x3c
    rcx = t329;

    // 0x14277014b: mov rsi, r9
    rsi = v14457;

    // 0x14277014e: shr rsi, 0x20
    rsi = t330;

    // 0x142770152: shr rsi, cl
    rsi = t331;

    // 0x14277015f: mov r14, rax
    r14 = v13836;

    // 0x142770162: xor r14, rbx
    r14 = t332;

    // 0x142770165: imul r14, rbx
    r14 = t333;

    // 0x142770169: mov rcx, r14
    rcx = v14497;

    // 0x14277016c: shr rcx, 0x3c
    rcx = t334;

    // 0x142770170: mov r8, r14
    r8 = v14497;

    // 0x142770173: shr r8, 0x20
    r8 = t335;

    // 0x142770177: shr r8, cl
    r8 = t336;

    // 0x14277017a: xor rsi, r9
    rsi = t337;

    // 0x14277017d: imul rsi, rdi
    rsi = t338;

    // 0x142770181: xor r8, r14
    r8 = t339;

    // 0x142770184: imul r8, rbx
    r8 = t340;

    // 0x142770188: xor rsi, r8
    rsi = t341;

    // 0x142770195: xor rdi, rsi
    rdi = t342;

    // 0x1427701a2: mov r9, rax
    r9 = v13836;

    // 0x1427701a5: xor r9, rsi
    r9 = t343;

    // 0x1427701a8: imul r9, rsi
    r9 = t344;

    // 0x1427701ac: mov rcx, r9
    rcx = v14575;

    // 0x1427701af: shr rcx, 0x3c
    rcx = t345;

    // 0x1427701b3: mov rbx, r9
    rbx = v14575;

    // 0x1427701b6: shr rbx, 0x20
    rbx = t346;

    // 0x1427701ba: shr rbx, cl
    rbx = t347;

    // 0x1427701bd: xor rbx, r9
    rbx = t348;

    // 0x1427701c0: imul rbx, rsi
    rbx = t349;

    // 0x1427701c4: xor rbx, r8
    rbx = t350;

    // 0x1427701d1: xor rcx, rbx
    rcx = t351;

    // 0x1427701eb: sub r15, r11
    r15 = t352;

    // 0x1427701f2: or rcx, rdi
    rcx = t353;

    // 0x1427701f5: sete bl
    rbx = t354;

    // 0x142770202: mov rdi, rax
    rdi = v13836;

    // 0x142770205: xor rdi, rsi
    rdi = t355;

    // 0x142770208: imul rdi, rsi
    rdi = t356;

    // 0x14277020c: mov rcx, rdi
    rcx = v14687;

    // 0x14277020f: shr rcx, 0x3c
    rcx = t357;

    // 0x142770213: mov r14, rdi
    r14 = v14687;

    // 0x142770216: shr r14, 0x20
    r14 = t358;

    // 0x14277021a: shr r14, cl
    r14 = t359;

    // 0x14277021d: xor r14, rdi
    r14 = t360;

    // 0x142770220: imul r14, rsi
    r14 = t361;

    // 0x142770226: xor r14, r8
    r14 = t362;

    // 0x142770238: sete sil
    rsi = t363;

    // 0x14277023c: mov r9, rsi
    r9 = v14758;

    // 0x14277024c: xor rax, rdi
    rax = t364;

    // 0x14277024f: imul rax, rdi
    rax = t365;

    // 0x142770253: mov rcx, rax
    rcx = v14773;

    // 0x142770256: shr rcx, 0x3c
    rcx = t366;

    // 0x14277025a: mov rsi, rax
    rsi = v14773;

    // 0x14277025d: shr rsi, 0x20
    rsi = t367;

    // 0x142770261: shr rsi, cl
    rsi = t368;

    // 0x14277026b: xor rsi, rax
    rsi = t369;

    // 0x14277026e: imul rsi, rdi
    rsi = t370;

    // 0x142770272: xor rsi, r8
    rsi = t371;

    // 0x142770275: mov rdx, rsi
    rdx = v14831;

    // 0x142770278: sub rdx, r11
    rdx = t372;

    // 0x14277027b: mov r13, r11
    r13 = v14444;

    // 0x142770282: sub rdx, r15
    rdx = v14840;

    // 0x14277028f: mov r11, qword ptr [rbp - 0x70]
    r11 = v13840;

    // 0x142770293: mov r8, r11
    r8 = v14871;

    // 0x142770296: xor r8, rdi
    r8 = t373;

    // 0x142770299: imul r8, rdi
    r8 = t374;

    // 0x14277029d: mov rcx, r8
    rcx = v14882;

    // 0x1427702a0: shr rcx, 0x3c
    rcx = t375;

    // 0x1427702a4: mov rax, r8
    rax = v14882;

    // 0x1427702a7: shr rax, 0x20
    rax = t376;

    // 0x1427702ab: shr rax, cl
    rax = t377;

    // 0x1427702b8: add rbx, rdx
    rbx = t378;

    // 0x1427702bb: xor rax, r8
    rax = t379;

    // 0x1427702be: imul rax, rdi
    rax = t380;

    // 0x1427702cc: mov rdi, r11
    rdi = v14871;

    // 0x1427702cf: xor rdi, rdx
    rdi = t381;

    // 0x1427702d2: imul rdi, rdx
    rdi = t382;

    // 0x1427702d6: mov rcx, rdi
    rcx = v14943;

    // 0x1427702d9: shr rcx, 0x3c
    rcx = t383;

    // 0x1427702dd: mov r8, rdi
    r8 = v14943;

    // 0x1427702e0: shr r8, 0x20
    r8 = t384;

    // 0x1427702e4: shr r8, cl
    r8 = t385;

    // 0x1427702e7: xor r8, rdi
    r8 = t386;

    // 0x1427702ea: imul r8, rdx
    r8 = t387;

    // 0x1427702ee: xor r8, rax
    r8 = t388;

    // 0x1427702fb: xor rdx, r8
    rdx = t389;

    // 0x142770308: mov r8, r11
    r8 = v14871;

    // 0x14277030b: xor r8, rdi
    r8 = t390;

    // 0x14277030e: imul r8, rdi
    r8 = t391;

    // 0x142770312: mov rcx, r8
    rcx = v15010;

    // 0x142770315: shr rcx, 0x3c
    rcx = t392;

    // 0x142770319: mov r14, r8
    r14 = v15010;

    // 0x14277031c: shr r14, 0x20
    r14 = t393;

    // 0x142770320: shr r14, cl
    r14 = t394;

    // 0x142770323: xor r14, r8
    r14 = t395;

    // 0x142770326: imul r14, rdi
    r14 = t396;

    // 0x14277032a: xor r14, rax
    r14 = t397;

    // 0x142770337: xor rcx, r14
    rcx = t398;

    // 0x14277033e: mov r9, qword ptr [rbp - 0x20]
    r9 = v13215;

    // 0x14277034c: add r12, r13
    r12 = v14848;

    // 0x142770359: sub r13, r12
    r13 = t399;

    // 0x142770368: or rcx, rdx
    rcx = t400;

    // 0x14277036b: sete dl
    rdx = t401;

    // 0x142770378: mov r8, r11
    r8 = v14871;

    // 0x14277037b: xor r8, rdi
    r8 = t402;

    // 0x14277037e: imul r8, rdi
    r8 = t403;

    // 0x142770382: mov rcx, r8
    rcx = v15138;

    // 0x142770385: shr rcx, 0x3c
    rcx = t404;

    // 0x142770389: mov r14, r8
    r14 = v15138;

    // 0x14277038c: shr r14, 0x20
    r14 = t405;

    // 0x142770390: shr r14, cl
    r14 = t406;

    // 0x142770393: and dl, r9b
    rdx = t407;

    // 0x142770396: xor r14, r8
    r14 = t408;

    // 0x142770399: imul r14, rdi
    r14 = t409;

    // 0x14277039d: xor r14, rax
    r14 = t410;

    // 0x1427703af: sete dil
    rdi = t411;

    // 0x1427703b3: mov r8, rdi
    r8 = v15209;

    // 0x1427703c0: xor r11, r14
    r11 = t412;

    // 0x1427703c3: imul r11, r14
    r11 = t413;

    // 0x1427703c7: mov rcx, r11
    rcx = v15222;

    // 0x1427703ca: shr rcx, 0x3c
    rcx = t414;

    // 0x1427703ce: mov r10, r11
    r10 = v15222;

    // 0x1427703d1: shr r10, 0x20
    r10 = t415;

    // 0x1427703d5: shr r10, cl
    r10 = t416;

    // 0x1427703e2: xor r10, r11
    r10 = t417;

    // 0x1427703e5: imul r10, r14
    r10 = t418;

    // 0x1427703e9: xor r10, rax
    r10 = t419;

    // 0x1427703ec: mov rax, r10
    rax = v15282;

    // 0x1427703ef: sub rax, qword ptr [rbp - 0x10]
    rax = t420;

    // 0x1427703f3: sub rax, r15
    rax = v15291;

    // 0x1427703f6: sub rax, rbx
    rax = v15299;

    // 0x1427703f9: sub rax, r13
    rax = v15307;

    // 0x142770406: add rcx, rax
    rcx = t421;

    // 0x142770409: mov rax, qword ptr [rbp - 0x90]
    rax = v13823;

    // 0x142770410: add r12, rax
    r12 = t422;

    // 0x142770413: add r12, r13
    r12 = v15335;

    // 0x142770420: add rdx, r12
    rdx = t423;

    // 0x142770427: add rdx, rcx
    rdx = v15353;

    // 0x14277042e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14042;

    // 0x142770432: sub rcx, qword ptr [rbp - 0x48]
    rcx = v15384;

    // 0x14277043a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13142;

    // 0x14277044b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14282;

    // 0x14277044f: or rcx, qword ptr [rbp - 0x28]
    rcx = t424;

    // 0x142770453: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13450;

    // 0x142770457: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13746;

    // 0x14277045b: mov rdx, qword ptr [rdx + rcx]
    rdx = v13358;

    // 0x142770463: setne r14b
    r14 = t425;

    // 0x142770471: mov rcx, rdi
    rcx = v15405;

    // 0x14277047b: mov r15, rax
    r15 = v15333;

    // 0x1427704a3: add rax, rsi
    rax = t426;

    // 0x1427704a6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14640;

    // 0x1427704ae: sub rax, r13
    rax = v15524;

    // 0x1427704bb: add rdi, rax
    rdi = t427;

    // 0x1427704be: mov rax, qword ptr [rbp - 0x60]
    rax = v14802;

    // 0x1427704c6: or rax, rsi
    rax = v15532;

    // 0x1427704e6: mov r9, qword ptr [rbp - 0x88]
    r9 = v14349;

    // 0x1427704ed: or r9, qword ptr [rbp - 0xa0]
    r9 = t428;

    // 0x1427704fe: imul rsi, r9
    rsi = t429;

    // 0x14277050c: imul r9, r12
    r9 = t430;

    // 0x142770510: or r14b, byte ptr [rbp - 1]
    r14 = t425;

    // 0x142770514: and r14b, bl
    r14 = t431;

    // 0x142770525: add rbx, r9
    rbx = t432;

    // 0x14277052c: mov r8, qword ptr [rbp - 0x68]
    r8 = v15101;

    // 0x142770530: or rax, r8
    rax = v15649;

    // 0x142770533: movzx r14d, r14b
    r14 = t433;

    // 0x142770537: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15253;

    // 0x14277053b: or r14, rcx
    r14 = v15660;

    // 0x14277053e: or r14, rax
    r14 = v15664;

    // 0x142770541: imul r14, qword ptr [rbp - 0x18]
    r14 = t434;

    // 0x142770546: add r14, qword ptr [rbp - 0x48]
    r14 = v15678;

    // 0x14277054a: mov r12, qword ptr [rbp - 0x50]
    r12 = v12867;

    // 0x14277054e: mov rax, qword ptr [rbp - 0x10]
    rax = v15365;

    // 0x142770569: or rax, rcx
    rax = v15725;

    // 0x142770576: imul r11, rax
    r11 = v15739;

    // 0x142770587: imul r14, qword ptr [rbp - 0xb0]
    r14 = v12972;

    // 0x1427705a1: imul r11, rax
    r11 = v15770;

    // 0x1427705c2: mov rax, qword ptr [rbp - 0x28]
    rax = v15438;

    // 0x1427705c9: add rax, rdx
    rax = v15801;

    // 0x1427705cc: sub r15, rdx
    r15 = v15803;

    // 0x1427705dc: add r15, r10
    r15 = t435;

    // 0x1427705e3: add rax, rcx
    rax = v15811;

    // 0x1427705e6: sub r15, rcx
    r15 = v15837;

    // 0x1427705f3: add rcx, r15
    rcx = t436;

    // 0x1427705f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v15253;

    // 0x1427705fe: add rcx, rax
    rcx = v15849;

    // 0x142770609: add r13, qword ptr [rbp - 0x30]
    r13 = v15457;

    // 0x14277061a: add rax, rdi
    rax = v15910;

    // 0x142770625: mov rax, qword ptr [rbp - 0x38]
    rax = v15487;

    // 0x142770629: add rax, qword ptr [rbp - 0x98]
    rax = v15937;

    // 0x142770638: or r10, r8
    r10 = v15649;

    // 0x14277063b: sub r9, rbx
    r9 = v15613;

    // 0x142770648: add rax, r9
    rax = t437;

    // 0x14277064f: add rsi, qword ptr [rbp - 0x58]
    rsi = t438;

    // 0x142770653: add rsi, rbx
    rsi = v15987;

    // 0x142770656: add rsi, rax
    rsi = v15995;

    // 0x142770663: add rax, rsi
    rax = t439;

    // 0x142770666: add rax, qword ptr [rbp - 0x10]
    rax = t440;

    // 0x142770671: pop rbp
    rbp = v12046;

    // 0x14044df10: mov rsp, r12
    rsp = v15690;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15682;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15786;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8600;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044df20: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t455;
    *(uint8_t*)0x7fff001fee96 = t456;
    *(uint8_t*)0x7fff001fee95 = t457;
    *(uint8_t*)0x7fff001fee94 = t458;
    *(uint8_t*)0x7fff001fee93 = t459;
    *(uint8_t*)0x7fff001fee92 = t460;
    *(uint8_t*)0x7fff001fee91 = t461;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t462;
    *(uint8_t*)0x7fff001feece = t463;
    *(uint8_t*)0x7fff001feecd = t464;
    *(uint8_t*)0x7fff001feecc = t465;
    *(uint8_t*)0x7fff001feecb = t466;
    *(uint8_t*)0x7fff001feeca = t467;
    *(uint8_t*)0x7fff001feec9 = t468;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140467876: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416a260a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416a261b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141889b15: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141889b24: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141889b30: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t525;
    *(uint8_t*)0x7fff001feda6 = t526;
    *(uint8_t*)0x7fff001feda5 = t527;
    *(uint8_t*)0x7fff001feda4 = t528;
    *(uint8_t*)0x7fff001feda3 = t529;
    *(uint8_t*)0x7fff001feda2 = t530;
    *(uint8_t*)0x7fff001feda1 = t531;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141889b3f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t532;
    *(uint8_t*)0x7fff001fedfe = t533;
    *(uint8_t*)0x7fff001fedfd = t534;
    *(uint8_t*)0x7fff001fedfc = t535;
    *(uint8_t*)0x7fff001fedfb = t536;
    *(uint8_t*)0x7fff001fedfa = t537;
    *(uint8_t*)0x7fff001fedf9 = t538;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x141889b6d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x685cdd258fe1022;

    // 0x141889ba4: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2897;

    // 0x141889bc9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t539;
    *(uint8_t*)0x7fff001fed16 = t540;
    *(uint8_t*)0x7fff001fed15 = t541;
    *(uint8_t*)0x7fff001fed14 = t542;
    *(uint8_t*)0x7fff001fed13 = t543;
    *(uint8_t*)0x7fff001fed12 = t544;
    *(uint8_t*)0x7fff001fed11 = t545;
    *(uint64_t*)0x7fff001fed10 = v2947;

    // 0x141889bda: mov dword ptr [r8 + rsi], ebx
    *(uint32_t*)0x7fff001fecf8 = 0xadce728;

    // 0x141889be8: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141889bf1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xef91f2beddf576e0;

    // 0x141889c1e: mov qword ptr [r9 + rcx], r11
    *(uint8_t*)0x7fff001fecff = t532;
    *(uint8_t*)0x7fff001fecfe = t533;
    *(uint8_t*)0x7fff001fecfd = t534;
    *(uint8_t*)0x7fff001fecfc = t535;
    *(uint8_t*)0x7fff001fecfb = t536;
    *(uint8_t*)0x7fff001fecfa = t537;
    *(uint8_t*)0x7fff001fecf9 = t538;
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x141889c60: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001fecf8 = v3062;

    // 0x141889cce: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3123;

    // 0x141889cd8: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x141889ce7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x141889cee: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x5;
    *(uint8_t*)0x7fff001fed1e = 0x9a;
    *(uint8_t*)0x7fff001fed1d = 0xe8;
    *(uint8_t*)0x7fff001fed1c = 0x15;
    *(uint8_t*)0x7fff001fed1b = 0x31;
    *(uint8_t*)0x7fff001fed1a = 0xde;
    *(uint8_t*)0x7fff001fed19 = 0xfe;
    *(uint64_t*)0x7fff001fed18 = v3284;

    // 0x141889d1b: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3315;

    // 0x141889d29: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x141889d2f: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001fecff = 0x68;
    *(uint8_t*)0x7fff001fecfe = 0x6f;
    *(uint8_t*)0x7fff001fecfd = 0x2c;
    *(uint8_t*)0x7fff001fecfc = 0xa0;
    *(uint8_t*)0x7fff001fecfb = 0x28;
    *(uint8_t*)0x7fff001fecfa = 0x7f;
    *(uint8_t*)0x7fff001fecf9 = 0x85;
    *(uint64_t*)0x7fff001fecf8 = v3303;

    // 0x141889d46: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141889e58: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa06cfbe894af8672;

    // 0x141889e65: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3745;

    // 0x141889f37: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3922;

    // 0x141889f48: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x141889f9c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x84e5022ba029f196;

    // 0x141889fa9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4141;

    // 0x141889fc2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x33;
    *(uint8_t*)0x7fff001fed39 = 0x72;
    *(uint64_t*)0x7fff001fed38 = v4189;

    // 0x14188a011: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4210;

    // 0x14188a046: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4338;

    // 0x14188a07f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x11;
    *(uint8_t*)0x7fff001fed26 = 0x65;
    *(uint8_t*)0x7fff001fed25 = 0xa;
    *(uint8_t*)0x7fff001fed24 = 0x8f;
    *(uint8_t*)0x7fff001fed23 = 0xee;
    *(uint8_t*)0x7fff001fed22 = 0x2b;
    *(uint8_t*)0x7fff001fed21 = 0xf6;
    *(uint64_t*)0x7fff001fed20 = v4410;

    // 0x14188a0e5: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4530;

    // 0x14188a113: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4584;

    // 0x14188a15c: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x14188a1a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x343acfd49617d70c;

    // 0x14188a1ae: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4782;

    // 0x14188a1e0: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4837;

    // 0x14188a1ee: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc;
    *(uint8_t*)0x7fff001fed4e = 0x86;
    *(uint8_t*)0x7fff001fed4d = 0xeb;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x4b;
    *(uint8_t*)0x7fff001fed4a = 0x26;
    *(uint8_t*)0x7fff001fed49 = 0x62;
    *(uint64_t*)0x7fff001fed48 = v4866;

    // 0x14188a2bf: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5107;

    // 0x14188a31e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa9979292edfea2b6;

    // 0x14188a353: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5282;

    // 0x14188a361: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x72;
    *(uint8_t*)0x7fff001fed66 = 0xe6;
    *(uint8_t*)0x7fff001fed65 = 0xe7;
    *(uint8_t*)0x7fff001fed64 = 0xba;
    *(uint8_t*)0x7fff001fed63 = 0x15;
    *(uint8_t*)0x7fff001fed62 = 0xe9;
    *(uint8_t*)0x7fff001fed61 = 0x83;
    *(uint64_t*)0x7fff001fed60 = v5313;

    // 0x14188a3ab: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5403;

    // 0x14188a44d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5592;

    // 0x14188a499: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x43d6939879bf2519;

    // 0x14188a4ac: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5447;

    // 0x14188a4db: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xdc;
    *(uint8_t*)0x7fff001fed6e = 0xe6;
    *(uint8_t*)0x7fff001fed6d = 0x79;
    *(uint8_t*)0x7fff001fed6c = 0x3a;
    *(uint8_t*)0x7fff001fed6b = 0xbd;
    *(uint8_t*)0x7fff001fed6a = 0xf3;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v5775;

    // 0x14188a532: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xd0;
    *(uint8_t*)0x7fff001fed76 = 0x50;
    *(uint8_t*)0x7fff001fed75 = 0xdd;
    *(uint8_t*)0x7fff001fed74 = 0x9d;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0x65;
    *(uint8_t*)0x7fff001fed71 = 0x66;
    *(uint64_t*)0x7fff001fed70 = v5895;

    // 0x14188a58c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xca;
    *(uint8_t*)0x7fff001fed7e = 0xa;
    *(uint8_t*)0x7fff001fed7d = 0x28;
    *(uint8_t*)0x7fff001fed7c = 0xda;
    *(uint8_t*)0x7fff001fed7b = 0xc6;
    *(uint8_t*)0x7fff001fed7a = 0x2f;
    *(uint8_t*)0x7fff001fed79 = 0xc1;
    *(uint64_t*)0x7fff001fed78 = v6019;

    // 0x14188a596: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6038;

    // 0x14188a59e: mov r8d, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x14188a5a6: and r8d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14188a5a9: mov ecx, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x14188a5ac: and ecx, 0x3a581f6
    *(bytes<0>*)<sym> = t548;

    // 0x14188a5b2: add ecx, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x14188a5b4: lea r9d, [r15 + 0x7a581f6]
    *(bytes<0>*)<sym> = t550;

    // 0x14188a5bb: and r9d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x14188a5be: neg ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14188a5c0: add ecx, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x14188a5c3: add ecx, 0x7a581f6
    *(bytes<0>*)<sym> = t554;

    // 0x14188a5c9: and ecx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x14188a5d2: mov esi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x14188a5d4: and esi, eax
    *(bytes<0>*)<sym> = t557;

    // 0x14188a5dd: and edi, 0xa3cef
    *(bytes<0>*)<sym> = t558;

    // 0x14188a5e5: cmp ecx, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x14188a5eb: cmp r9d, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x14188a5ee: adc edx, 0x51e77
    *(bytes<0>*)<sym> = t561;

    // 0x14188a5f7: sub r8d, edi
    *(bytes<0>*)<sym> = t562;

    // 0x14188a5fa: sub r8d, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x14188a607: and r9d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x14188a60a: and edx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x14188a61a: and r10d, 0xfa
    *(bytes<0>*)<sym> = t566;

    // 0x14188a624: cmp r9d, edx
    *(bytes<0>*)<sym> = t567;

    // 0x14188a62e: add edi, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14188a634: and r9d, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x14188a637: or r9d, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x14188a63a: or r9d, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x14188a63d: cmp edx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x14188a644: sub r8d, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x14188a654: add r8d, 0x7d
    *(bytes<0>*)<sym> = t574;

    // 0x14188a66e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6414;

    // 0x14188a675: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6405;

    // 0x14188a6c2: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6005;

    // 0x14188a6cd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t575;
    *(uint8_t*)0x7fff001fed86 = t576;
    *(uint8_t*)0x7fff001fed85 = t577;
    *(uint8_t*)0x7fff001fed84 = t578;
    *(uint8_t*)0x7fff001fed83 = t579;
    *(uint8_t*)0x7fff001fed82 = t580;
    *(uint8_t*)0x7fff001fed81 = t581;
    *(uint64_t*)0x7fff001fed80 = v6573;

    // 0x14188a6f4: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v5757;

    // 0x14188a709: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t582;
    *(uint8_t*)0x7fff001fedfe = t583;
    *(uint8_t*)0x7fff001fedfd = t584;
    *(uint8_t*)0x7fff001fedfc = t585;
    *(uint8_t*)0x7fff001fedfb = t586;
    *(uint8_t*)0x7fff001fedfa = t587;
    *(uint8_t*)0x7fff001fedf9 = t588;
    *(uint64_t*)0x7fff001fedf8 = v6693;

    // 0x14188a734: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6742;

    // 0x14188a7df: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6929;

    // 0x14188a7f6: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1000;

    // 0x14188a814: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v7017;

    // 0x14188a82a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x14188a831: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff801;

    // 0x14188a876: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xffffffe0;

    // 0x14188a881: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x20;

    // 0x14188a8bb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7266;

    // 0x14188a96e: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x1000;

    // 0x14188a9a4: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x14188a9ad: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff801;

    // 0x14188a9f2: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0xffffffe0;

    // 0x14188a9ff: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x20;

    // 0x14188aa6c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v7812;

    // 0x14188aa77: mov edx, edi
    *(bytes<0>*)<sym> = t596;

    // 0x14188aa7e: and edx, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x14188aa85: mov eax, edi
    *(bytes<0>*)<sym> = t596;

    // 0x14188aa87: and eax, esi
    *(bytes<0>*)<sym> = t598;

    // 0x14188aa89: add eax, eax
    *(bytes<0>*)<sym> = t599;

    // 0x14188aa8b: add esi, edi
    *(bytes<0>*)<sym> = t600;

    // 0x14188aa8d: and esi, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x14188aa8f: neg eax
    *(bytes<0>*)<sym> = t602;

    // 0x14188aa91: add eax, edi
    *(bytes<0>*)<sym> = t603;

    // 0x14188aa93: add eax, 0xc9740
    *(bytes<0>*)<sym> = t604;

    // 0x14188aa98: and eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x14188aaa1: mov r8d, r11d
    *(bytes<0>*)<sym> = t606;

    // 0x14188aaa4: and r8d, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x14188aaae: and ecx, 0x1e42ea
    *(bytes<0>*)<sym> = t608;

    // 0x14188aab7: cmp eax, esi
    *(bytes<0>*)<sym> = t609;

    // 0x14188aabd: cmp esi, edx
    *(bytes<0>*)<sym> = t610;

    // 0x14188aabf: adc r11d, 0xf2175
    *(bytes<0>*)<sym> = t611;

    // 0x14188aadb: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x140337287 = 0x0;
    *(uint8_t*)0x140337286 = 0x0;
    *(uint8_t*)0x140337285 = 0x0;
    *(uint8_t*)0x140337284 = 0x0;
    *(uint8_t*)0x140337283 = 0x0;
    *(uint8_t*)0x140337282 = 0x0;
    *(uint8_t*)0x140337281 = 0x0;
    *(uint64_t*)0x140337280 = v7989;

    // 0x14188aae2: sub edx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x14188aae4: sub edx, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x14188aaf6: and r12d, edx
    *(bytes<0>*)<sym> = t614;

    // 0x14188ab00: mov r14d, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x14188ab03: and r14d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x14188ab0d: and esi, 0x13e74c
    *(bytes<0>*)<sym> = t617;

    // 0x14188ab13: and r11d, edx
    *(bytes<0>*)<sym> = t618;

    // 0x14188ab18: cmp r12d, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x14188ab1e: or ecx, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x14188ab21: neg ecx
    *(bytes<0>*)<sym> = t621;

    // 0x14188ab25: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t622;

    // 0x14188ab2e: mov ecx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x14188ab30: and ecx, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x14188ab33: or ecx, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x14188ab35: cmp r11d, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x14188ab38: adc r9d, 0x19f3a6
    *(bytes<0>*)<sym> = t627;

    // 0x14188ab4f: sub r8d, esi
    *(bytes<0>*)<sym> = t628;

    // 0x14188ab52: sub r8d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x14188ab66: xor r8d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t630;

    // 0x14188ab77: and r11d, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x14188ab7a: and r9d, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x14188ab7d: cmp r14d, r9d
    *(bytes<0>*)<sym> = t633;

    // 0x14188ab87: cmp r11d, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x14188ab98: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v8302;

    // 0x14188aba3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t635;
    *(uint8_t*)0x7fff001fee4e = t636;
    *(uint8_t*)0x7fff001fee4d = t637;
    *(uint8_t*)0x7fff001fee4c = t638;
    *(uint8_t*)0x7fff001fee4b = t639;
    *(uint8_t*)0x7fff001fee4a = t640;
    *(uint8_t*)0x7fff001fee49 = t641;
    *(uint64_t*)0x7fff001fee48 = v8315;

    // 0x14188abac: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t642;
    *(uint8_t*)0x7fff001feece = t643;
    *(uint8_t*)0x7fff001feecd = t644;
    *(uint8_t*)0x7fff001feecc = t645;
    *(uint8_t*)0x7fff001feecb = t646;
    *(uint8_t*)0x7fff001feeca = t647;
    *(uint8_t*)0x7fff001feec9 = t648;
    *(uint64_t*)0x7fff001feec8 = v8328;

    // 0x14188abb8: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v8341;

    // 0x14188abc4: mov qword ptr [r12 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v7792;

    // 0x14188abd1: or ecx, esi
    *(bytes<0>*)<sym> = t649;

    // 0x14188abd3: neg ecx
    *(bytes<0>*)<sym> = t650;

    // 0x14188abd5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t651;

    // 0x14188abe6: movzx ecx, cl
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x14188ac90: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t654;
    *(uint8_t*)0x7fff001fefb6 = t655;
    *(uint8_t*)0x7fff001fefb5 = t656;
    *(uint8_t*)0x7fff001fefb4 = t657;
    *(uint8_t*)0x7fff001fefb3 = t658;
    *(uint8_t*)0x7fff001fefb2 = t659;
    *(uint8_t*)0x7fff001fefb1 = t660;
    *(uint64_t*)0x7fff001fefb0 = v8600;

    // 0x14188accf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8679;

    // 0x14188ad28: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8774;

    // 0x14276fc5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t661;
    *(uint8_t*)0x7fff001fee36 = t662;
    *(uint8_t*)0x7fff001fee35 = t663;
    *(uint8_t*)0x7fff001fee34 = t664;
    *(uint8_t*)0x7fff001fee33 = t665;
    *(uint8_t*)0x7fff001fee32 = t666;
    *(uint8_t*)0x7fff001fee31 = t667;
    *(uint64_t*)0x7fff001fee30 = v8957;

    // 0x14276fc95: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x48;

    // 0x14276fcac: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v8984;

    // 0x14276fcb7: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276fce0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xee5ae1e1d3ac2ab5;

    // 0x14276fcf1: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xee5ae1e1d3ac2ab6;

    // 0x14276fcff: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9158;

    // 0x14276fd11: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9181;

    // 0x14276fd1f: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x2198bf493e7ec4a3;

    // 0x14276fd32: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x2198bf493e7ec4a4;

    // 0x14276fd4d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v9238;

    // 0x14276fd71: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9154;

    // 0x14276fd8b: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v8300;

    // 0x14276fda9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9227;

    // 0x14276fdbe: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x50;

    // 0x14276fdcf: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276fded: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9462;

    // 0x14276feac: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9486;

    // 0x14276fef1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9758;

    // 0x14276ff31: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xca;
    *(uint8_t*)0x7fff001feda6 = 0xa;
    *(uint8_t*)0x7fff001feda5 = 0x28;
    *(uint8_t*)0x7fff001feda4 = 0xda;
    *(uint8_t*)0x7fff001feda3 = 0xc6;
    *(uint8_t*)0x7fff001feda2 = 0x2f;
    *(uint8_t*)0x7fff001feda1 = 0xc1;
    *(uint64_t*)0x7fff001feda0 = v9835;

    // 0x14276ff4a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t668;
    *(uint8_t*)0x7fff001fedc6 = t669;
    *(uint8_t*)0x7fff001fedc5 = t670;
    *(uint8_t*)0x7fff001fedc4 = t671;
    *(uint8_t*)0x7fff001fedc3 = t672;
    *(uint8_t*)0x7fff001fedc2 = t673;
    *(uint8_t*)0x7fff001fedc1 = t674;
    *(uint64_t*)0x7fff001fedc0 = v9852;

    // 0x14276ff55: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9865;

    // 0x14276ff59: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v9370;

    // 0x14276ff74: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6959868ad63481eb;

    // 0x14277004d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9979;

    // 0x14277005e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10172;

    // 0x14277006c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t675;
    *(uint8_t*)0x7fff001fee0e = t676;
    *(uint8_t*)0x7fff001fee0d = t677;
    *(uint8_t*)0x7fff001fee0c = t678;
    *(uint8_t*)0x7fff001fee0b = t679;
    *(uint8_t*)0x7fff001fee0a = t680;
    *(uint8_t*)0x7fff001fee09 = t681;
    *(uint64_t*)0x7fff001fee08 = v10189;

    // 0x142770080: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t682;
    *(uint8_t*)0x7fff001fee1e = t683;
    *(uint8_t*)0x7fff001fee1d = t684;
    *(uint8_t*)0x7fff001fee1c = t685;
    *(uint8_t*)0x7fff001fee1b = t686;
    *(uint8_t*)0x7fff001fee1a = t687;
    *(uint8_t*)0x7fff001fee19 = t688;
    *(uint64_t*)0x7fff001fee18 = v10054;

    // 0x1427700b8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t689;
    *(uint8_t*)0x7fff001fedb6 = t690;
    *(uint8_t*)0x7fff001fedb5 = t691;
    *(uint8_t*)0x7fff001fedb4 = t692;
    *(uint8_t*)0x7fff001fedb3 = t693;
    *(uint8_t*)0x7fff001fedb2 = t694;
    *(uint8_t*)0x7fff001fedb1 = t695;
    *(uint64_t*)0x7fff001fedb0 = v10294;

    // 0x1427700ed: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10358;

    // 0x142770124: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd5d6ea9078c53be6;

    // 0x1427701dd: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10649;

    // 0x142770235: cmp r14, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x142770267: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v10811;

    // 0x14277027e: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10453;

    // 0x142770360: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v11110;

    // 0x1427703ac: cmp r14, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x1427703de: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v11262;

    // 0x14277042a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11374;

    // 0x142770436: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t698;
    *(uint8_t*)0x7fff001fee1e = t699;
    *(uint8_t*)0x7fff001fee1d = t700;
    *(uint8_t*)0x7fff001fee1c = t701;
    *(uint8_t*)0x7fff001fee1b = t702;
    *(uint8_t*)0x7fff001fee1a = t703;
    *(uint8_t*)0x7fff001fee19 = t704;
    *(uint64_t*)0x7fff001fee18 = v11395;

    // 0x14277045f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v11447;

    // 0x142770477: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v11466;

    // 0x14277048f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11496;

    // 0x142770533: movzx r14d, r14b
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x142770552: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11701;

    // 0x142770556: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t707;
    *(uint8_t*)0x7fff001feece = t708;
    *(uint8_t*)0x7fff001feecd = t709;
    *(uint8_t*)0x7fff001feecc = t710;
    *(uint8_t*)0x7fff001feecb = t711;
    *(uint8_t*)0x7fff001feeca = t712;
    *(uint8_t*)0x7fff001feec9 = t713;
    *(uint64_t*)0x7fff001feec8 = v11691;

    // 0x14277058f: mov qword ptr [r12 + 0xa8], r14
    *(uint64_t*)0x7fff001feee8 = v11764;

    // 0x1427705ba: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v11795;

    // 0x142770601: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11890;

    // 0x14277061d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11927;

    // 0x142770630: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v11948;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12050;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t714;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v8609;
    *(uint8_t*)0x7fff001ff00e = v8610;
    *(uint8_t*)0x7fff001ff00d = v8611;
    *(uint8_t*)0x7fff001ff00c = v8612;
    *(uint8_t*)0x7fff001ff00b = v8613;
    *(uint8_t*)0x7fff001ff00a = v8614;
    *(uint8_t*)0x7fff001ff009 = v8615;
    *(uint128_t*)0x7fff001ff008 = v12136;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v12197;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v12288;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v12349;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v11800;
    *(uint8_t*)0x7fff001fef8e = v11801;
    *(uint8_t*)0x7fff001fef8d = v11802;
    *(uint8_t*)0x7fff001fef8c = v11803;
    *(uint8_t*)0x7fff001fef8b = v11804;
    *(uint8_t*)0x7fff001fef8a = v11805;
    *(uint8_t*)0x7fff001fef89 = v11806;
    *(uint128_t*)0x7fff001fef88 = v12380;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v12411;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v11715;
    *(uint8_t*)0x7fff001fef26 = v11716;
    *(uint8_t*)0x7fff001fef25 = v11717;
    *(uint8_t*)0x7fff001fef24 = v11718;
    *(uint8_t*)0x7fff001fef23 = v11719;
    *(uint8_t*)0x7fff001fef22 = v11720;
    *(uint8_t*)0x7fff001fef21 = v11721;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v12592;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v12683;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v12744;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v8318;
    *(uint8_t*)0x7fff001feea6 = v8319;
    *(uint8_t*)0x7fff001feea5 = v8320;
    *(uint8_t*)0x7fff001feea4 = v8321;
    *(uint8_t*)0x7fff001feea3 = v8322;
    *(uint8_t*)0x7fff001feea2 = v8323;
    *(uint8_t*)0x7fff001feea1 = v8324;
    *(uint8_t*)0x7fff001feea0 = v8325;
    *(uint8_t*)0x7fff001fee9f = v11704;
    *(uint8_t*)0x7fff001fee9e = v11705;
    *(uint8_t*)0x7fff001fee9d = v11706;
    *(uint8_t*)0x7fff001fee9c = v11707;
    *(uint8_t*)0x7fff001fee9b = v11708;
    *(uint8_t*)0x7fff001fee9a = v11709;
    *(uint8_t*)0x7fff001fee99 = v11710;
    *(uint128_t*)0x7fff001fee98 = v12835;

    // 0x1402278e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v12890;

    // 0x1402278f2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v12911;

    // 0x14276fc5c: push rbp
    *(uint8_t*)0x7fff001fee87 = t724;
    *(uint8_t*)0x7fff001fee86 = t725;
    *(uint8_t*)0x7fff001fee85 = t726;
    *(uint8_t*)0x7fff001fee84 = t727;
    *(uint8_t*)0x7fff001fee83 = t728;
    *(uint8_t*)0x7fff001fee82 = t729;
    *(uint8_t*)0x7fff001fee81 = t730;
    *(uint64_t*)0x7fff001fee80 = v12046;

    // 0x14276fc95: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x48;

    // 0x14276fcac: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v12972;

    // 0x14276fcb7: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276fce0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x132ff4e05873c76d;

    // 0x14276fce3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = 0x0;

    // 0x14276fcf1: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x132ff4e05873c76e;

    // 0x14276fcff: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee70 = v13146;

    // 0x14276fd11: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee68 = v13169;

    // 0x14276fd1f: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x466dd247c346615b;

    // 0x14276fd22: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee7e = 0x1;

    // 0x14276fd32: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x466dd247c346615c;

    // 0x14276fd4d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v13226;

    // 0x14276fd71: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee47 = 0x3f;
    *(uint8_t*)0x7fff001fee46 = 0xdb;
    *(uint8_t*)0x7fff001fee45 = 0xc0;
    *(uint8_t*)0x7fff001fee44 = 0xc7;
    *(uint8_t*)0x7fff001fee43 = 0x52;
    *(uint8_t*)0x7fff001fee42 = 0x61;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v13142;

    // 0x14276fd8b: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xff;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x1f;
    *(uint8_t*)0x7fff001fee31 = 0xee;
    *(uint64_t*)0x7fff001fee30 = v12867;

    // 0x14276fda9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee60 = v13215;

    // 0x14276fdbe: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x50;

    // 0x14276fdcf: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276fded: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fee48 = v13450;

    // 0x14276feac: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13474;

    // 0x14276fef1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee50 = v13746;

    // 0x14276ff31: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fedf7 = 0xca;
    *(uint8_t*)0x7fff001fedf6 = 0xa;
    *(uint8_t*)0x7fff001fedf5 = 0x28;
    *(uint8_t*)0x7fff001fedf4 = 0xda;
    *(uint8_t*)0x7fff001fedf3 = 0xc6;
    *(uint8_t*)0x7fff001fedf2 = 0x2f;
    *(uint8_t*)0x7fff001fedf1 = 0xc1;
    *(uint64_t*)0x7fff001fedf0 = v13823;

    // 0x14276ff4a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fee17 = t731;
    *(uint8_t*)0x7fff001fee16 = t732;
    *(uint8_t*)0x7fff001fee15 = t733;
    *(uint8_t*)0x7fff001fee14 = t734;
    *(uint8_t*)0x7fff001fee13 = t735;
    *(uint8_t*)0x7fff001fee12 = t736;
    *(uint8_t*)0x7fff001fee11 = t737;
    *(uint64_t*)0x7fff001fee10 = v13840;

    // 0x14276ff55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v13853;

    // 0x14276ff59: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fedcf = 0xdb;
    *(uint8_t*)0x7fff001fedce = 0x3a;
    *(uint8_t*)0x7fff001fedcd = 0xeb;
    *(uint8_t*)0x7fff001fedcc = 0x5;
    *(uint8_t*)0x7fff001fedcb = 0x6d;
    *(uint8_t*)0x7fff001fedca = 0x28;
    *(uint8_t*)0x7fff001fedc9 = 0xdc;
    *(uint64_t*)0x7fff001fedc8 = v13358;

    // 0x14276ff74: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6959868ad63481eb;

    // 0x14277004d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13967;

    // 0x14277005e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14160;

    // 0x14277006c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee5f = t738;
    *(uint8_t*)0x7fff001fee5e = t739;
    *(uint8_t*)0x7fff001fee5d = t740;
    *(uint8_t*)0x7fff001fee5c = t741;
    *(uint8_t*)0x7fff001fee5b = t742;
    *(uint8_t*)0x7fff001fee5a = t743;
    *(uint8_t*)0x7fff001fee59 = t744;
    *(uint64_t*)0x7fff001fee58 = v14177;

    // 0x142770080: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee6f = t745;
    *(uint8_t*)0x7fff001fee6e = t746;
    *(uint8_t*)0x7fff001fee6d = t747;
    *(uint8_t*)0x7fff001fee6c = t748;
    *(uint8_t*)0x7fff001fee6b = t749;
    *(uint8_t*)0x7fff001fee6a = t750;
    *(uint8_t*)0x7fff001fee69 = t751;
    *(uint64_t*)0x7fff001fee68 = v14042;

    // 0x1427700b8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fee07 = t752;
    *(uint8_t*)0x7fff001fee06 = t753;
    *(uint8_t*)0x7fff001fee05 = t754;
    *(uint8_t*)0x7fff001fee04 = t755;
    *(uint8_t*)0x7fff001fee03 = t756;
    *(uint8_t*)0x7fff001fee02 = t757;
    *(uint8_t*)0x7fff001fee01 = t758;
    *(uint64_t*)0x7fff001fee00 = v14282;

    // 0x1427700e7: movzx ecx, bl
    *(bytes<0>*)<sym> = t759;
    *(bytes<0>*)<sym> = t760;

    // 0x1427700ea: and r15d, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x1427700ed: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedff = t762;
    *(uint8_t*)0x7fff001fedfe = t763;
    *(uint8_t*)0x7fff001fedfd = t764;
    *(uint8_t*)0x7fff001fedfc = t765;
    *(uint8_t*)0x7fff001fedfb = t766;
    *(uint8_t*)0x7fff001fedfa = t767;
    *(uint8_t*)0x7fff001fedf9 = t768;
    *(uint64_t*)0x7fff001fedf8 = v14349;

    // 0x142770124: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfaabfd8efd8cd89e;

    // 0x1427701dd: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14640;

    // 0x142770235: cmp r14, rcx
    *(bytes<0>*)<sym> = t769;

    // 0x142770267: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14802;

    // 0x14277027e: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee77 = t770;
    *(uint8_t*)0x7fff001fee76 = t771;
    *(uint8_t*)0x7fff001fee75 = t772;
    *(uint8_t*)0x7fff001fee74 = t773;
    *(uint8_t*)0x7fff001fee73 = t774;
    *(uint8_t*)0x7fff001fee72 = t775;
    *(uint8_t*)0x7fff001fee71 = t776;
    *(uint64_t*)0x7fff001fee70 = v14444;

    // 0x142770360: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15101;

    // 0x1427703ac: cmp r14, rcx
    *(bytes<0>*)<sym> = t777;

    // 0x1427703de: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v15253;

    // 0x14277042a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee77 = t778;
    *(uint8_t*)0x7fff001fee76 = t779;
    *(uint8_t*)0x7fff001fee75 = t780;
    *(uint8_t*)0x7fff001fee74 = t781;
    *(uint8_t*)0x7fff001fee73 = t782;
    *(uint8_t*)0x7fff001fee72 = t783;
    *(uint8_t*)0x7fff001fee71 = t784;
    *(uint64_t*)0x7fff001fee70 = v15365;

    // 0x142770436: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t785;
    *(uint8_t*)0x7fff001fee6e = t786;
    *(uint8_t*)0x7fff001fee6d = t787;
    *(uint8_t*)0x7fff001fee6c = t788;
    *(uint8_t*)0x7fff001fee6b = t789;
    *(uint8_t*)0x7fff001fee6a = t790;
    *(uint8_t*)0x7fff001fee69 = t791;
    *(uint64_t*)0x7fff001fee68 = v15386;

    // 0x14277045f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee5f = 0xdb;
    *(uint8_t*)0x7fff001fee5e = 0x3a;
    *(uint8_t*)0x7fff001fee5d = 0xeb;
    *(uint8_t*)0x7fff001fee5c = 0x5;
    *(uint8_t*)0x7fff001fee5b = 0x6d;
    *(uint8_t*)0x7fff001fee5a = 0x28;
    *(uint8_t*)0x7fff001fee59 = 0xdc;
    *(uint64_t*)0x7fff001fee58 = v15438;

    // 0x142770477: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee57 = 0x38;
    *(uint8_t*)0x7fff001fee56 = 0x5c;
    *(uint8_t*)0x7fff001fee55 = 0x70;
    *(uint8_t*)0x7fff001fee54 = 0x10;
    *(uint8_t*)0x7fff001fee53 = 0x6d;
    *(uint8_t*)0x7fff001fee52 = 0x13;
    *(uint8_t*)0x7fff001fee51 = 0x33;
    *(uint64_t*)0x7fff001fee50 = v15457;

    // 0x14277048f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x3d;
    *(uint8_t*)0x7fff001fee49 = 0x4e;
    *(uint64_t*)0x7fff001fee48 = v15487;

    // 0x142770533: movzx r14d, r14b
    *(bytes<0>*)<sym> = t792;
    *(bytes<0>*)<sym> = t793;

    // 0x142770552: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee9f = t794;
    *(uint8_t*)0x7fff001fee9e = t795;
    *(uint8_t*)0x7fff001fee9d = t796;
    *(uint8_t*)0x7fff001fee9c = t797;
    *(uint8_t*)0x7fff001fee9b = t798;
    *(uint8_t*)0x7fff001fee9a = t799;
    *(uint8_t*)0x7fff001fee99 = t800;
    *(uint64_t*)0x7fff001fee98 = v15692;

    // 0x142770556: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001fef27 = t801;
    *(uint8_t*)0x7fff001fef26 = t802;
    *(uint8_t*)0x7fff001fef25 = t803;
    *(uint8_t*)0x7fff001fef24 = t804;
    *(uint8_t*)0x7fff001fef23 = t805;
    *(uint8_t*)0x7fff001fef22 = t806;
    *(uint8_t*)0x7fff001fef21 = t807;
    *(uint64_t*)0x7fff001fef20 = v15682;

    // 0x14277058f: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v15755;

    // 0x1427705ba: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v15786;

    // 0x142770601: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff037 = 0xdb;
    *(uint8_t*)0x7fff001ff036 = 0x3a;
    *(uint8_t*)0x7fff001ff035 = 0xeb;
    *(uint8_t*)0x7fff001ff034 = 0x5;
    *(uint8_t*)0x7fff001ff033 = 0x6d;
    *(uint8_t*)0x7fff001ff032 = 0x28;
    *(uint8_t*)0x7fff001ff031 = 0xdc;
    *(uint64_t*)0x7fff001ff030 = v15881;

    // 0x14277061d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = 0x1b;
    *(uint8_t*)0x7fff001ff03e = 0xdb;
    *(uint8_t*)0x7fff001ff03d = 0x52;
    *(uint8_t*)0x7fff001ff03c = 0xf0;
    *(uint8_t*)0x7fff001ff03b = 0x7a;
    *(uint8_t*)0x7fff001ff03a = 0x27;
    *(uint8_t*)0x7fff001ff039 = 0x63;
    *(uint64_t*)0x7fff001ff038 = v15918;

    // 0x142770630: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x1;
    *(uint8_t*)0x7fff001ff043 = 0x40;
    *(uint8_t*)0x7fff001ff042 = 0x3d;
    *(uint8_t*)0x7fff001ff041 = 0x4e;
    *(uint64_t*)0x7fff001ff040 = v15939;

    // 0x14044df13: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x44;
    *(uint8_t*)0x7fff001fee91 = 0xdf;
    *(uint64_t*)0x7fff001fee90 = 0x14044df18;
```
