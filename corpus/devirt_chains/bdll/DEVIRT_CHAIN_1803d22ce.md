# Devirtualized pseudocode — chain bdll_1803d22ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d22ce` |
| seed | `0xff2ab3fec3a24cf9` |
| insns_emulated | `3899` |
| expected_insns | `1352` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e30462023` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1249 |
| raw mem_writes | 6443 |
| stmts after lifting | 2806 |
| constant-only writes before fold | 1600 |
| constant-only writes after fold  | 1600 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 899 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.97 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e30462025
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2909)
    t2 = (v2930 ^ v2928)
    t3 = (v2932 * v2928)
    t4 = (v2943 >> 0x3c)
    t5 = (v2952 >> 0x20)
    t6 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
    t7 = (v2961 ^ v2939)
    t8 = (v2910 ^ v2975)
    t9 = (v2979 * v2975)
   t10 = (v2990 >> 0x3c)
   t11 = (v2999 >> 0x20)
   t12 = (v3001 >> (zext<64>(extract<7:0>(v2992)) & 0x3f))
   t13 = (v2968 * v2928)
   t14 = (v3008 ^ v2986)
   t15 = (v3019 * v2975)
   t16 = (v3015 ^ v3026)
   t17 = (v3039 ^ v3037)
   t18 = (v3052 * v3037)
   t19 = (v3063 >> 0x3c)
   t20 = (v3072 >> 0x20)
   t21 = (v3074 >> (zext<64>(extract<7:0>(v3065)) & 0x3f))
   t22 = (v3088 ^ v3030)
   t23 = (v3081 ^ v3059)
   t24 = (v3097 * v3037)
   t25 = (v3104 ^ v3026)
   t26 = (v3126 ^ v3108)
   t27 = (v3128 | v3090)
   t28 = concat(0x0, ((v3182 == 1) ? 0x1 : 0x0))
   t29 = (v3188 ^ v3186)
   t30 = (v3190 * v3186)
   t31 = (v3201 >> 0x3c)
   t32 = (v3210 >> 0x20)
   t33 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t34 = (v3219 ^ v3197)
   t35 = (v3226 * v3186)
   t36 = (v3233 ^ v3026)
   t37 = concat(0x0, ((v3252 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3258)
   t39 = (v3162 * v3259)
   t40 = (v3266 + v3150)
   t41 = (v3370 + v3349)
   t42 = (v3534 * v3259)
   t43 = (v3554 + v3542)
   t44 = (v3621 - v3603)
   t45 = (v3634 + v3642)
   t46 = (v3872 * v3259)
   t47 = (v3896 + v3888)
   t48 = (v4030 * v3259)
   t49 = (v4061 + v4038)
   t50 = (v4188 * v3259)
   t51 = (v4208 + v4196)
   t52 = (v6249 ^ v6247)
   t53 = (v6251 * v6247)
   t54 = (v6262 >> 0x3c)
   t55 = (v6271 >> 0x20)
   t56 = (v6273 >> (zext<64>(extract<7:0>(v6264)) & 0x3f))
   t57 = (v6280 ^ v6258)
   t58 = (v6297 * v6247)
   t59 = (v6304 ^ v3026)
   t60 = (v6356 - v6173)
   t61 = (v6446 + v6396)
   t62 = (v6994 & v5936)
   t63 = (v6996 + v6996)
   t64 = (v6992 + v5936)
   t65 = (v7011 - v7003)
   t66 = (v7023 >> 0x24)
   t67 = (v7032 >> 0x24)
   t68 = zext<?>(v7041)
   t69 = (v7049 & v7051)
   t70 = (v7013 & v7051)
   t71 = (v7067 >> 0x25)
   t72 = (v7076 >> 0x25)
   t73 = zext<?>(v7093)
   t74 = (v7015 & v7051)
   t75 = zext<?>(v7117)
   t76 = (v7118 << 0x25)
   t77 = (v7130 | v7102)
   t78 = (v7144 - v7137)
   t79 = concat(extract<63:8>(v7102), 0x1)
   t80 = concat(extract<63:8>(v7102), 0xb5)
   t81 = (v7227 + v7137)
   t82 = (v5936 + v7250)
   t83 = (v7137 + v7250)
   t84 = (v7252 - v7301)
   t85 = (v7260 - v7301)
   t86 = (v7299 - v7325)
   t87 = (v7349 + v7325)
   t88 = (v7409 + v7401)
   t89 = (v7453 ^ v7631)
   t90 = (v7679 - v7633)
   t91 = (v7688 - v7704)
   t92 = zext<?>(v7724)
   t93 = (v7725 - v7704)
   t94 = (v7747 + v7743)
   t95 = (v6747 - v7704)
   t96 = (v7765 - v7743)
   t97 = (v7789 * v7791)
   t98 = (v7791 - v7704)
   t99 = (v7805 - v7743)
  t100 = (v7793 - v7704)
  t101 = (v7861 - v7743)
  t102 = (v7931 - v7929)
  t103 = (v7933 + v7941)
  t104 = (v7949 - v7945)
  t105 = (v7957 + v7941)
  t106 = (v7933 - v7945)
  t107 = (v7989 + v7973)
  t108 = (v8007 + v3660)
  t109 = (v8114 - v8116)
  t110 = (v8128 + v8116)
  t111 = (v8185 - v8187)
  t112 = (v8211 + v8187)
  t113 = (v8343 >> 0x1f)
  t114 = zext<?>(v8356)
  t115 = zext<?>(v8359)
  t116 = zext<?>(v8440)
  t117 = zext<?>(v8462)
  t118 = zext<?>(v8479)
  t119 = zext<?>(v8502)
  t120 = zext<?>(v8505)
  t121 = (v8506 * 0x5818e353)
  t122 = (v8506 * 0x504842da)
  t123 = (v8532 << 0x1f)
  t124 = (v8534 + v8513)
  t125 = (v8489 * 0x5818e353)
  t126 = (v8553 << 0x1f)
  t127 = (v8555 + v8541)
  t128 = (v8541 & v8570)
  t129 = (v8590 & v8570)
  t130 = zext<?>(v8599)
  t131 = zext<?>(v8602)
  t132 = zext<?>(v8612)
  t133 = zext<?>(v8615)
  t134 = zext<?>(v8623)
  t135 = zext<?>(v8632)
  t136 = zext<?>(v8641)
  t137 = zext<?>(v8649)
  t138 = zext<?>(v8658)
  t139 = zext<?>(v8661)
  t140 = zext<?>(v8670)
  t141 = (v8678 >> 0x1f)
  t142 = (v8562 >> 0x1e)
  t143 = zext<?>(v8705)
  t144 = concat(0x0, (((~(v8722) & ~(v8726)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v8738)
  t146 = zext<?>(v8741)
  t147 = zext<?>(v8752)
  t148 = zext<?>(v8761)
  t149 = (v8762 << 0x1f)
  t150 = (v8671 | v8772)
  t151 = zext<?>(v8786)
  t152 = zext<?>(v8801)
  t153 = zext<?>(v8811)
  t154 = zext<?>(v8814)
  t155 = zext<?>(v8822)
  t156 = zext<?>(v8831)
  t157 = (v8528 >> 0x1f)
  t158 = zext<?>(v8847)
  t159 = zext<?>(v8856)
  t160 = zext<?>(v8861)
  t161 = (v8549 >> 0x1f)
  t162 = zext<?>(v8877)
  t163 = concat(0x0, (((~(v8897) & ~(v8901)) == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((~(v8914) & ~(v8918)) == 1) ? 0x1 : 0x0))
  t165 = (v8922 >> 0x3e)
  t166 = concat(0x0, extract<7:0>(v8924))
  t167 = zext<?>(v8982)
  t168 = zext<?>(v8985)
  t169 = zext<?>(v8994)
  t170 = zext<?>(v9003)
  t171 = concat(extract<63:8>(v9004), (extract<7:0>(v9003) + zext<?>(v9014)))
  t172 = concat(extract<63:8>(v8947), (((~(v9030) & ~(v9034)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v9038)
  t174 = zext<?>(v9046)
  t175 = concat(extract<63:8>(v8983), ((v9060 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, ((((~(v8722) & ~(v8726)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, (((((~(v8722) & ~(v8726)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9030) & ~(v9034)) == 1) ? 0x1 : 0x0)))
  t178 = concat(extract<63:8>(v9004), ((extract<7:0>(v9003) + zext<?>(v9014)) - (((((~(v8722) & ~(v8726)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9030) & ~(v9034)) == 1) ? 0x1 : 0x0))))
  t179 = (v8779 & v9086)
  t180 = zext<?>(v9096)
  t181 = (v9097 << 0x3e)
  t182 = (v9088 | v9099)
  t183 = -(v9462)
  t184 = (v9555 - v9523)
  t185 = (v9573 + v9565)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2247)
  t243 = extract<55:48>(v2247)
  t244 = extract<47:40>(v2247)
  t245 = extract<39:32>(v2247)
  t246 = extract<31:24>(v2247)
  t247 = extract<23:16>(v2247)
  t248 = extract<15:8>(v2247)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = zext<?>(v2640)
  t271 = extract<63:56>(v2977)
  t272 = extract<55:48>(v2977)
  t273 = extract<47:40>(v2977)
  t274 = extract<39:32>(v2977)
  t275 = extract<31:24>(v2909)
  t276 = extract<23:16>(v2909)
  t277 = extract<15:8>(v2909)
  t278 = extract<63:56>(v3026)
  t279 = extract<55:48>(v3026)
  t280 = extract<47:40>(v3026)
  t281 = extract<39:32>(v3026)
  t282 = extract<31:24>(v3026)
  t283 = extract<23:16>(v3026)
  t284 = extract<15:8>(v3026)
  t285 = (v3237 - v3244)
  t286 = (extract<31:0>(v3256) & extract<31:0>(v3184))
  t287 = extract<63:56>(v3372)
  t288 = extract<55:48>(v3372)
  t289 = extract<47:40>(v3372)
  t290 = extract<39:32>(v3372)
  t291 = extract<31:24>(v3372)
  t292 = extract<23:16>(v3372)
  t293 = extract<15:8>(v3372)
  t294 = extract<63:56>(v3621)
  t295 = extract<55:48>(v3621)
  t296 = extract<47:40>(v3621)
  t297 = extract<39:32>(v3621)
  t298 = extract<31:24>(v3621)
  t299 = extract<23:16>(v3621)
  t300 = extract<15:8>(v3621)
  t301 = extract<63:56>(v3259)
  t302 = extract<55:48>(v3259)
  t303 = extract<47:40>(v3259)
  t304 = extract<39:32>(v3259)
  t305 = extract<31:24>(v3258)
  t306 = extract<23:16>(v3258)
  t307 = extract<15:8>(v3258)
  t308 = extract<63:56>(v5938)
  t309 = extract<55:48>(v5938)
  t310 = extract<47:40>(v5938)
  t311 = extract<39:32>(v5938)
  t312 = extract<31:24>(v5938)
  t313 = extract<23:16>(v5938)
  t314 = extract<15:8>(v5938)
  t315 = extract<63:56>(v5951)
  t316 = extract<55:48>(v5951)
  t317 = extract<47:40>(v5951)
  t318 = extract<39:32>(v5951)
  t319 = extract<31:24>(v5951)
  t320 = extract<23:16>(v5951)
  t321 = extract<15:8>(v5951)
  t322 = extract<63:56>(v5964)
  t323 = extract<55:48>(v5964)
  t324 = extract<47:40>(v5964)
  t325 = extract<39:32>(v5964)
  t326 = extract<31:24>(v5964)
  t327 = extract<23:16>(v5964)
  t328 = extract<15:8>(v5964)
  t329 = extract<63:56>(v5977)
  t330 = extract<55:48>(v5977)
  t331 = extract<47:40>(v5977)
  t332 = extract<39:32>(v5977)
  t333 = extract<31:24>(v5977)
  t334 = extract<23:16>(v5977)
  t335 = extract<15:8>(v5977)
  t336 = extract<63:56>(v6308)
  t337 = extract<55:48>(v6308)
  t338 = extract<47:40>(v6308)
  t339 = extract<39:32>(v6308)
  t340 = extract<31:24>(v6308)
  t341 = extract<23:16>(v6308)
  t342 = extract<15:8>(v6308)
  t343 = (extract<31:0>(v7025) & extract<31:0>(v7034))
  t344 = (v7060 - v7053)
  t345 = ((extract<31:0>(v7078) + extract<31:0>(v7069)) + zext<?>(v7087))
  t346 = (v7060 - v7102)
  t347 = (v7093 - (v7041 + zext<?>(v7111)))
  t348 = extract<63:56>(v7231)
  t349 = extract<55:48>(v7231)
  t350 = extract<47:40>(v7231)
  t351 = extract<39:32>(v7231)
  t352 = extract<31:24>(v7231)
  t353 = extract<23:16>(v7231)
  t354 = extract<15:8>(v7231)
  t355 = extract<63:56>(v7423)
  t356 = extract<55:48>(v7423)
  t357 = extract<47:40>(v7423)
  t358 = extract<39:32>(v7423)
  t359 = extract<31:24>(v7423)
  t360 = extract<23:16>(v7423)
  t361 = extract<15:8>(v7423)
  t362 = extract<31:0>(v7631)
  t363 = extract<63:56>(v8093)
  t364 = extract<55:48>(v8093)
  t365 = extract<47:40>(v8093)
  t366 = extract<39:32>(v8093)
  t367 = extract<31:24>(v8093)
  t368 = extract<23:16>(v8093)
  t369 = extract<15:8>(v8093)
  t370 = extract<63:56>(v8132)
  t371 = extract<55:48>(v8132)
  t372 = extract<47:40>(v8132)
  t373 = extract<39:32>(v8132)
  t374 = extract<31:24>(v8132)
  t375 = extract<23:16>(v8132)
  t376 = extract<15:8>(v8132)
  t377 = extract<63:56>(v8262)
  t378 = extract<55:48>(v8262)
  t379 = extract<47:40>(v8262)
  t380 = extract<39:32>(v8262)
  t381 = extract<31:24>(v8262)
  t382 = extract<23:16>(v8262)
  t383 = extract<15:8>(v8262)
  t384 = extract<31:0>(v8347)
  t385 = (v8356 & 0x7fffffff)
  t386 = extract<31:24>(v8359)
  t387 = extract<23:16>(v8359)
  t388 = extract<15:8>(v8359)
  t389 = (v8440 & 0x7fffffff)
  t390 = extract<31:24>(v8462)
  t391 = extract<23:16>(v8462)
  t392 = extract<15:8>(v8462)
  t393 = extract<63:56>(v8480)
  t394 = extract<55:48>(v8480)
  t395 = extract<47:40>(v8480)
  t396 = extract<39:32>(v8480)
  t397 = extract<31:24>(v8479)
  t398 = extract<23:16>(v8479)
  t399 = extract<15:8>(v8479)
  t400 = extract<31:0>(v8345)
  t401 = (v8502 & 0x7fffffff)
  t402 = extract<63:56>(v8513)
  t403 = extract<55:48>(v8513)
  t404 = extract<47:40>(v8513)
  t405 = extract<39:32>(v8513)
  t406 = extract<31:24>(v8513)
  t407 = extract<23:16>(v8513)
  t408 = extract<15:8>(v8513)
  t409 = extract<63:56>(v8572)
  t410 = extract<55:48>(v8572)
  t411 = extract<47:40>(v8572)
  t412 = extract<39:32>(v8572)
  t413 = extract<31:24>(v8572)
  t414 = extract<23:16>(v8572)
  t415 = extract<15:8>(v8572)
  t416 = extract<31:0>(v8562)
  t417 = (v8599 & 0x7fffffff)
  t418 = (v8612 & 0x30460cb9)
  t419 = (v8615 + v8615)
  t420 = (0x30460cb9 + extract<31:0>(v8562))
  t421 = (v8632 & 0x7fffffff)
  t422 = -(v8623)
  t423 = extract<31:0>((v8562 + v8650))
  t424 = (v8658 + 0x30460cb9)
  t425 = (v8661 & 0x7fffffff)
  t426 = extract<63:56>(v8680)
  t427 = extract<55:48>(v8680)
  t428 = extract<47:40>(v8680)
  t429 = extract<39:32>(v8680)
  t430 = extract<31:24>(v8680)
  t431 = extract<23:16>(v8680)
  t432 = extract<15:8>(v8680)
  t433 = (extract<31:0>(v8698) & 0x69d27138)
  t434 = (v8670 - v8641)
  t435 = (v8641 - v8602)
  t436 = extract<31:0>(v8680)
  t437 = ((v8738 + 0x34e9389c) + zext<?>(v8732))
  t438 = (v8741 - v8705)
  t439 = (v8752 - extract<31:0>(v8728))
  t440 = (v8761 & 0x7fffffff)
  t441 = extract<31:24>(v8786)
  t442 = extract<23:16>(v8786)
  t443 = extract<15:8>(v8786)
  t444 = (v8741 & 0x7fffffff)
  t445 = extract<31:0>(v8809)
  t446 = (v8811 << 0x1f)
  t447 = (v8814 - extract<31:0>(v8809))
  t448 = (v8822 - extract<31:0>(v8809))
  t449 = (extract<31:0>(v8840) + v8831)
  t450 = (v8440 * 0x504842da)
  t451 = (v8847 + v8856)
  t452 = (extract<31:0>(v8870) + v8861)
  t453 = (v8513 - v8893)
  t454 = (v8893 - v8592)
  t455 = extract<7:0>(v8924)
  t456 = zext<?>(v8981)
  t457 = (v8877 - v8982)
  t458 = (extract<31:0>(v8903) + v8985)
  t459 = (extract<31:0>(v8920) + v8994)
  t460 = (v8801 - extract<31:0>(v8680))
  t461 = (v8786 - v8801)
  t462 = (v8705 | extract<31:0>(v8728))
  t463 = -(v9038)
  t464 = (v9046 & 0x7fffffff)
  t465 = ((extract<7:0>(v9003) + zext<?>(v9014)) - (((((~(v8722) & ~(v8726)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9030) & ~(v9034)) == 1) ? 0x1 : 0x0)))
  t466 = zext<?>(v9095)
  t467 = extract<63:56>(v9106)
  t468 = extract<55:48>(v9106)
  t469 = extract<47:40>(v9106)
  t470 = extract<39:32>(v9106)
  t471 = extract<31:24>(v9106)
  t472 = extract<23:16>(v9106)
  t473 = extract<15:8>(v9106)
  t474 = extract<63:56>(v9181)
  t475 = extract<55:48>(v9181)
  t476 = extract<47:40>(v9181)
  t477 = extract<39:32>(v9181)
  t478 = extract<31:24>(v9181)
  t479 = extract<23:16>(v9181)
  t480 = extract<15:8>(v9181)
  t481 = extract<63:56>(v9194)
  t482 = extract<55:48>(v9194)
  t483 = extract<47:40>(v9194)
  t484 = extract<39:32>(v9194)
  t485 = extract<31:24>(v9194)
  t486 = extract<23:16>(v9194)
  t487 = extract<15:8>(v9194)
  t488 = extract<63:56>(v7921)
  t489 = extract<55:48>(v7921)
  t490 = extract<47:40>(v7921)
  t491 = extract<39:32>(v7921)
  t492 = extract<31:24>(v7921)
  t493 = extract<23:16>(v7921)
  t494 = extract<15:8>(v7921)
  t495 = extract<63:56>(v9218)
  t496 = extract<55:48>(v9218)
  t497 = extract<47:40>(v9218)
  t498 = extract<39:32>(v9218)
  t499 = extract<31:24>(v9218)
  t500 = extract<23:16>(v9218)
  t501 = extract<15:8>(v9218)
  t502 = extract<63:56>(v9231)
  t503 = extract<55:48>(v9231)
  t504 = extract<47:40>(v9231)
  t505 = extract<39:32>(v9231)
  t506 = extract<31:24>(v9231)
  t507 = extract<23:16>(v9231)
  t508 = extract<15:8>(v9231)
  t509 = extract<63:56>(v8215)
  t510 = extract<55:48>(v8215)
  t511 = extract<47:40>(v8215)
  t512 = extract<39:32>(v8215)
  t513 = extract<31:24>(v8215)
  t514 = extract<23:16>(v8215)
  t515 = extract<15:8>(v8215)
  t516 = extract<63:56>(v9255)
  t517 = extract<55:48>(v9255)
  t518 = extract<47:40>(v9255)
  t519 = extract<39:32>(v9255)
  t520 = extract<31:24>(v9255)
  t521 = extract<23:16>(v9255)
  t522 = extract<15:8>(v9255)
  t523 = extract<63:56>(v9476)
  t524 = extract<55:48>(v9476)
  t525 = extract<47:40>(v9476)
  t526 = extract<39:32>(v9476)
  t527 = extract<31:24>(v9476)
  t528 = extract<23:16>(v9476)
  t529 = extract<15:8>(v9476)
  t530 = extract<7:0>(v9854)
  t531 = (0x2 * extract<7:0>(v9854))
  t532 = (0x3 * extract<7:0>(v9854))
  t533 = (0x4 * extract<7:0>(v9854))
  t534 = (0x5 * extract<7:0>(v9854))
  t535 = (0x6 * extract<7:0>(v9854))
  t536 = (0x7 * extract<7:0>(v9854))
  t537 = (0x8 * extract<7:0>(v9854))
  t538 = (0x9 * extract<7:0>(v9854))
  t539 = (0xa * extract<7:0>(v9854))
  t540 = (0xb * extract<7:0>(v9854))
  t541 = (0xc * extract<7:0>(v9854))
  t542 = (0xd * extract<7:0>(v9854))
  t543 = (0xe * extract<7:0>(v9854))
  t544 = (0xf * extract<7:0>(v9854))
  t545 = (0x10 * extract<7:0>(v9854))
  t546 = (0x11 * extract<7:0>(v9854))
  t547 = (0x12 * extract<7:0>(v9854))
  t548 = (0x13 * extract<7:0>(v9854))
  t549 = (0x14 * extract<7:0>(v9854))
  t550 = (0x15 * extract<7:0>(v9854))
  t551 = (0x16 * extract<7:0>(v9854))
  t552 = (0x17 * extract<7:0>(v9854))
  t553 = (0x18 * extract<7:0>(v9854))
  t554 = (0x19 * extract<7:0>(v9854))
  t555 = (0x1a * extract<7:0>(v9854))
  t556 = (0x1b * extract<7:0>(v9854))
  t557 = (0x1c * extract<7:0>(v9854))
  t558 = (0x1d * extract<7:0>(v9854))
  t559 = (0x1e * extract<7:0>(v9854))
  t560 = (0x1f * extract<7:0>(v9854))
  t561 = (0x20 * extract<7:0>(v9854))
  t562 = (0x21 * extract<7:0>(v9854))
  t563 = (0x22 * extract<7:0>(v9854))
  t564 = (0x23 * extract<7:0>(v9854))
  t565 = (0x24 * extract<7:0>(v9854))
  t566 = (0x25 * extract<7:0>(v9854))
  t567 = (0x26 * extract<7:0>(v9854))
  t568 = (0x27 * extract<7:0>(v9854))
  t569 = (0x28 * extract<7:0>(v9854))
  t570 = (0x29 * extract<7:0>(v9854))
  t571 = (0x2a * extract<7:0>(v9854))
  t572 = (0x2b * extract<7:0>(v9854))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181519a6c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e55bda: mov rbp, rsp
    rbp = v2770;

    // 0x180e55be4: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180e55c16: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180e55c2c: mov rdx, r8
    rdx = v2838;

    // 0x180e55c3d: mov rbx, r8
    rbx = v2838;

    // 0x180e55c4c: movzx r9d, byte ptr [r12 + 0x178]
    r9 = t1;

    // 0x180e55c5c: mov r11, rcx
    r11 = v2919;

    // 0x180e55c69: mov rsi, r9
    rsi = v2910;

    // 0x180e55c6c: xor rsi, rdx
    rsi = t2;

    // 0x180e55c6f: imul rsi, rdx
    rsi = t3;

    // 0x180e55c73: mov rcx, rsi
    rcx = v2939;

    // 0x180e55c76: shr rcx, 0x3c
    rcx = t4;

    // 0x180e55c7a: mov rax, rsi
    rax = v2939;

    // 0x180e55c7d: shr rax, 0x20
    rax = t5;

    // 0x180e55c81: shr rax, cl
    rax = t6;

    // 0x180e55c84: xor rax, rsi
    rax = t7;

    // 0x180e55c91: mov r14, r9
    r14 = v2910;

    // 0x180e55c94: xor r9, rsi
    r9 = t8;

    // 0x180e55c97: imul r9, rsi
    r9 = t9;

    // 0x180e55c9b: mov rcx, r9
    rcx = v2986;

    // 0x180e55c9e: shr rcx, 0x3c
    rcx = t10;

    // 0x180e55ca2: mov rdi, r9
    rdi = v2986;

    // 0x180e55ca5: shr rdi, 0x20
    rdi = t11;

    // 0x180e55ca9: shr rdi, cl
    rdi = t12;

    // 0x180e55cac: imul rax, rdx
    rax = t13;

    // 0x180e55cb0: xor rdi, r9
    rdi = t14;

    // 0x180e55cb3: imul rdi, rsi
    rdi = t15;

    // 0x180e55cb7: xor rax, rdi
    rax = t16;

    // 0x180e55cc4: mov rsi, r14
    rsi = v2977;

    // 0x180e55cce: xor rsi, rdx
    rsi = t17;

    // 0x180e55cd1: imul rsi, rdx
    rsi = t18;

    // 0x180e55cd5: mov rcx, rsi
    rcx = v3059;

    // 0x180e55cd8: shr rcx, 0x3c
    rcx = t19;

    // 0x180e55cdc: mov r9, rsi
    r9 = v3059;

    // 0x180e55cdf: shr r9, 0x20
    r9 = t20;

    // 0x180e55ce3: shr r9, cl
    r9 = t21;

    // 0x180e55cf0: xor rcx, rax
    rcx = t22;

    // 0x180e55cf3: xor r9, rsi
    r9 = t23;

    // 0x180e55cf6: imul r9, rdx
    r9 = t24;

    // 0x180e55cfa: xor r9, rdi
    r9 = t25;

    // 0x180e55d0b: xor r10, r9
    r10 = t26;

    // 0x180e55d19: mov rax, r11
    rax = v2926;

    // 0x180e55d26: mov rdx, r15
    rdx = v3158;

    // 0x180e55d2e: or r10, rcx
    r10 = t27;

    // 0x180e55d31: sete sil
    rsi = t28;

    // 0x180e55d3f: mov r10, r14
    r10 = v2977;

    // 0x180e55d42: xor r10, r9
    r10 = t29;

    // 0x180e55d45: imul r10, r9
    r10 = t30;

    // 0x180e55d49: mov rcx, r10
    rcx = v3197;

    // 0x180e55d4c: shr rcx, 0x3c
    rcx = t31;

    // 0x180e55d50: mov r11, r10
    r11 = v3197;

    // 0x180e55d53: shr r11, 0x20
    r11 = t32;

    // 0x180e55d57: shr r11, cl
    r11 = t33;

    // 0x180e55d5a: xor r11, r10
    r11 = t34;

    // 0x180e55d5d: imul r11, r9
    r11 = t35;

    // 0x180e55d61: xor r11, rdi
    r11 = t36;

    // 0x180e55d77: sete r12b
    r12 = t37;

    // 0x180e55d7b: and r12d, esi
    r12 = t38;

    // 0x180e55d7e: imul rdx, r12
    rdx = t39;

    // 0x180e55d82: add rdx, rax
    rdx = t40;

    // 0x180e55d8f: mov rdi, r13
    rdi = v2792;

    // 0x180e55da6: mov r9, qword ptr [rbp - 0x28]
    r9 = v2825;

    // 0x180e55ddd: mov r13, qword ptr [rbp - 0x60]
    r13 = v2673;

    // 0x180e55de1: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x180e55de5: add rax, rcx
    rax = t41;

    // 0x180e55e1c: mov r11, rdi
    r11 = v3280;

    // 0x180e55e26: mov r14, qword ptr [r13 + 0x50]
    r14 = v2234;

    // 0x180e55e42: imul r10, rax
    r10 = v3468;

    // 0x180e55e69: mov rdi, r15
    rdi = v3158;

    // 0x180e55e6f: imul rdi, r12
    rdi = t42;

    // 0x180e55e79: add rsi, rdi
    rsi = t43;

    // 0x180e55e83: add r10, rsi
    r10 = v3570;

    // 0x180e55ea1: mov rdi, qword ptr [r13 + 0xb8]
    rdi = v2054;

    // 0x180e55eaf: sub rdi, rsi
    rdi = t44;

    // 0x180e55ebc: add rdi, rcx
    rdi = t45;

    // 0x180e55ec3: mov r13, r9
    r13 = v3310;

    // 0x180e55eda: add rdi, rcx
    rdi = v3660;

    // 0x180e55ef0: mov rax, r11
    rax = v3431;

    // 0x180e55f13: mov r9, r14
    r9 = v3446;

    // 0x180e55f16: mov rcx, r14
    rcx = v3446;

    // 0x180e55f41: mov rbx, rdi
    rbx = v3790;

    // 0x180e55f4b: mov rsi, r14
    rsi = v3446;

    // 0x180e55f5b: mov r11, r9
    r11 = v3749;

    // 0x180e55f7b: or rdi, r8
    rdi = v3831;

    // 0x180e55f7e: mov r8, r15
    r8 = v3158;

    // 0x180e55f87: sub rdi, rbx
    rdi = v3880;

    // 0x180e55f8a: imul r8, r12
    r8 = t46;

    // 0x180e55f8e: add r8, rdi
    r8 = t47;

    // 0x180e55fe4: or r8, rdi
    r8 = v3989;

    // 0x180e55fe7: mov rdi, r15
    rdi = v3158;

    // 0x180e55fed: imul rdi, r12
    rdi = t48;

    // 0x180e55ff8: sub r8, rbx
    r8 = v4053;

    // 0x180e55ffb: add r8, rdi
    r8 = t49;

    // 0x180e5602a: mov rdx, rcx
    rdx = v4119;

    // 0x180e5603b: mov rbx, r9
    rbx = v3749;

    // 0x180e56053: or r11, rcx
    r11 = v4151;

    // 0x180e56059: imul r15, r12
    r15 = t50;

    // 0x180e56060: sub r11, rdx
    r11 = v4200;

    // 0x180e56063: add r11, r15
    r11 = t51;

    // 0x180e56066: mov r14, r11
    r14 = v4216;

    // 0x180e56069: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x180e5606d: mov r11, qword ptr [rax + 0x170]
    r11 = v2411;

    // 0x180e5607e: mov rdi, r11
    rdi = v4228;

    // 0x180e56081: xor rdi, rsi
    rdi = v4230;

    // 0x180e56088: mov rcx, rdi
    rcx = v4241;

    // 0x180e5608f: mov rdx, rdi
    rdx = v4241;

    // 0x180e560a6: mov r9, r11
    r9 = v4228;

    // 0x180e560a9: xor r9, rdi
    r9 = v4277;

    // 0x180e560b0: mov rcx, r9
    rcx = v4288;

    // 0x180e560b7: mov r8, r9
    r8 = v4288;

    // 0x180e560d9: mov r9, r11
    r9 = v4228;

    // 0x180e560dc: xor r9, rsi
    r9 = v4339;

    // 0x180e560e3: mov rcx, r9
    rcx = v4350;

    // 0x180e560ea: mov r10, r9
    r10 = v4350;

    // 0x180e56122: mov r9, r11
    r9 = v4228;

    // 0x180e56125: xor r9, rsi
    r9 = v4416;

    // 0x180e5612c: mov rcx, r9
    rcx = v4427;

    // 0x180e56133: mov r10, r9
    r10 = v4427;

    // 0x180e56172: mov r9, r11
    r9 = v4228;

    // 0x180e56175: xor r9, r8
    r9 = v4514;

    // 0x180e5617c: mov rcx, r9
    rcx = v4525;

    // 0x180e56183: mov r10, r9
    r10 = v4525;

    // 0x180e561ae: mov rdx, rcx
    rdx = v4586;

    // 0x180e561bf: mov r15, qword ptr [rbp - 0x38]
    r15 = v3707;

    // 0x180e561e5: mov rcx, rax
    rcx = v4631;

    // 0x180e561eb: lea rdx, [rax + r11]
    rdx = v4631;

    // 0x180e561f2: mov rsi, r11
    rsi = v4228;

    // 0x180e561f5: mov r10, r11
    r10 = v4228;

    // 0x180e56216: mov r8, rax
    r8 = v4696;

    // 0x180e56220: mov rcx, r8
    rcx = v4714;

    // 0x180e56227: mov rdx, r8
    rdx = v4714;

    // 0x180e56242: mov r8, rax
    r8 = v4696;

    // 0x180e5624c: mov rcx, r8
    rcx = v4765;

    // 0x180e56253: mov r9, r8
    r9 = v4765;

    // 0x180e5626e: mov rcx, r9
    rcx = v4805;

    // 0x180e56271: sub rcx, rdi
    rcx = v4823;

    // 0x180e5628b: mov r8, rax
    r8 = v4696;

    // 0x180e56295: mov rcx, r8
    rcx = v4854;

    // 0x180e5629c: mov r9, r8
    r9 = v4854;

    // 0x180e562c7: mov r9, rax
    r9 = v4696;

    // 0x180e562d8: mov rcx, r9
    rcx = v4932;

    // 0x180e562df: mov r11, r9
    r11 = v4932;

    // 0x180e56313: mov r9, rax
    r9 = v4696;

    // 0x180e5631d: mov rcx, r9
    rcx = v5015;

    // 0x180e56324: mov r11, r9
    r11 = v5015;

    // 0x180e5635a: add rbx, rdi
    rbx = v4627;

    // 0x180e56367: mov rdi, r10
    rdi = v4657;

    // 0x180e5636a: xor rdi, rsi
    rdi = v5106;

    // 0x180e56371: mov rcx, rdi
    rcx = v5117;

    // 0x180e56378: mov rdx, rdi
    rdx = v5117;

    // 0x180e5637f: shr rdx, cl
    rdx = v5132;

    // 0x180e5638f: mov r9, r10
    r9 = v4657;

    // 0x180e56392: xor r9, r8
    r9 = v5153;

    // 0x180e56399: mov rcx, r9
    rcx = v5164;

    // 0x180e563a0: mov rdi, r9
    rdi = v5164;

    // 0x180e563c2: mov r8, r10
    r8 = v4657;

    // 0x180e563c5: xor r8, rsi
    r8 = v5215;

    // 0x180e563cc: mov rcx, r8
    rcx = v5226;

    // 0x180e563d3: mov r9, r8
    r9 = v5226;

    // 0x180e563ea: mov rdi, rcx
    rdi = v5257;

    // 0x180e56412: mov rax, qword ptr [rbp - 0x10]
    rax = v3433;

    // 0x180e56425: sub r8, rbx
    r8 = v5326;

    // 0x180e56428: mov r14, rbx
    r14 = v5098;

    // 0x180e56435: imul r8, rcx
    r8 = v5328;

    // 0x180e56439: mov r11, r8
    r11 = v5351;

    // 0x180e5643c: mov rcx, rdi
    rcx = v5264;

    // 0x180e5644f: mov rdi, r10
    rdi = v4657;

    // 0x180e56452: xor rdi, rsi
    rdi = v5368;

    // 0x180e56459: mov rcx, rdi
    rcx = v5379;

    // 0x180e56460: mov r8, rdi
    r8 = v5379;

    // 0x180e56497: mov r9, rcx
    r9 = v5459;

    // 0x180e564ab: mov rsi, r10
    rsi = v4657;

    // 0x180e564ae: xor rsi, rax
    rsi = v5479;

    // 0x180e564b5: mov rcx, rsi
    rcx = v5490;

    // 0x180e564bc: mov rdi, rsi
    rdi = v5490;

    // 0x180e564d7: mov rax, rdi
    rax = v5530;

    // 0x180e564da: sub rax, r14
    rax = v5548;

    // 0x180e564fb: mov rsi, r10
    rsi = v4657;

    // 0x180e564fe: xor rsi, rdx
    rsi = v5587;

    // 0x180e56505: mov rcx, rsi
    rcx = v5598;

    // 0x180e5650c: mov rax, rsi
    rax = v5598;

    // 0x180e56523: mov r8, r10
    r8 = v4657;

    // 0x180e56526: xor r8, rdi
    r8 = v5634;

    // 0x180e5652d: mov rcx, r8
    rcx = v5645;

    // 0x180e56534: mov rsi, r8
    rsi = v5645;

    // 0x180e56556: mov rdi, r10
    rdi = v4657;

    // 0x180e56559: xor rdi, rdx
    rdi = v5696;

    // 0x180e56560: mov rcx, rdi
    rcx = v5707;

    // 0x180e56567: mov r8, rdi
    r8 = v5707;

    // 0x180e5659d: mov rdi, r15
    rdi = v4608;

    // 0x180e565a8: mov r13, qword ptr [rbp - 0x80]
    r13 = v3747;

    // 0x180e565af: lea rdx, [r11 + rbx]
    rdx = v5355;

    // 0x180e565ba: add rdx, r14
    rdx = v5811;

    // 0x180e565bd: mov r11, r14
    r11 = v5336;

    // 0x180e565f4: mov r8, r10
    r8 = v4657;

    // 0x180e565f7: xor r8, rdi
    r8 = v5870;

    // 0x180e565fe: mov rcx, r8
    rcx = v5892;

    // 0x180e56605: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x180e56609: mov r12, r8
    r12 = v5892;

    // 0x180e56613: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180e5661d: mov r14, qword ptr [r9 + 8]
    r14 = v2059;

    // 0x180e56621: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180e5662c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180e5663a: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v2055;

    // 0x180e56645: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180e5665b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3291;

    // 0x180e5665f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3312;

    // 0x180e56697: mov r9, rdi
    r9 = v6061;

    // 0x180e566a8: mov rdi, r10
    rdi = v4657;

    // 0x180e566ab: xor rdi, rsi
    rdi = v6081;

    // 0x180e566b2: mov rcx, rdi
    rcx = v6092;

    // 0x180e566b9: mov r8, rdi
    r8 = v6092;

    // 0x180e566d4: mov rax, r8
    rax = v6132;

    // 0x180e566d7: mov r8, r11
    r8 = v5832;

    // 0x180e566e1: sub rax, r11
    rax = v6150;

    // 0x180e566e4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5355;

    // 0x180e566eb: mov r12, qword ptr [rbp - 0x68]
    r12 = v5772;

    // 0x180e566ef: sub rax, r12
    rax = v6175;

    // 0x180e566f2: sub rax, r15
    rax = v6185;

    // 0x180e56715: add rdx, rax
    rdx = v5824;

    // 0x180e56722: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2977;

    // 0x180e56729: xor rsi, rax
    rsi = t52;

    // 0x180e5672c: imul rsi, rax
    rsi = t53;

    // 0x180e56730: mov rcx, rsi
    rcx = v6258;

    // 0x180e56733: shr rcx, 0x3c
    rcx = t54;

    // 0x180e56737: mov rdi, rsi
    rdi = v6258;

    // 0x180e5673a: shr rdi, 0x20
    rdi = t55;

    // 0x180e5673e: shr rdi, cl
    rdi = t56;

    // 0x180e5674e: xor rdi, rsi
    rdi = t57;

    // 0x180e56751: imul rdi, rax
    rdi = t58;

    // 0x180e56755: xor rdi, qword ptr [rbp - 0x40]
    rdi = t59;

    // 0x180e56760: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2825;

    // 0x180e56774: mov rax, rdi
    rax = v6308;

    // 0x180e56777: sub rax, r8
    rax = v6354;

    // 0x180e5677a: sub rax, rbx
    rax = t60;

    // 0x180e5677d: sub rax, r12
    rax = v6364;

    // 0x180e56780: sub rax, r15
    rax = v6372;

    // 0x180e56783: sub rax, r11
    rax = v6380;

    // 0x180e56786: sub rax, r10
    rax = v6388;

    // 0x180e56793: mov r8, qword ptr [rbp - 0x10]
    r8 = v5990;

    // 0x180e56797: mov r13, r8
    r13 = v6406;

    // 0x180e567a1: mov rcx, r13
    rcx = v6417;

    // 0x180e567a8: mov rdx, r13
    rdx = v6417;

    // 0x180e567bc: add r9, rax
    r9 = t61;

    // 0x180e567d0: mov r13, r8
    r13 = v6406;

    // 0x180e567da: mov rcx, r13
    rcx = v6478;

    // 0x180e567e1: mov r12, r13
    r12 = v6478;

    // 0x180e567f2: mov rax, qword ptr [rbp - 0x70]
    rax = v3259;

    // 0x180e567f6: mov rdi, rsi
    rdi = v6326;

    // 0x180e56823: mov rax, r8
    rax = v6406;

    // 0x180e5682d: mov rcx, rax
    rcx = v6581;

    // 0x180e56834: mov r13, rax
    r13 = v6581;

    // 0x180e56866: mov rax, r8
    rax = v6406;

    // 0x180e56870: mov rcx, rax
    rcx = v6665;

    // 0x180e56877: mov r13, rax
    r13 = v6665;

    // 0x180e5688b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3582;

    // 0x180e56892: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3679;

    // 0x180e568b8: mov rax, qword ptr [rbp - 0x90]
    rax = v3790;

    // 0x180e568bf: lea rax, [rax + rcx]
    rax = v6739;

    // 0x180e568c3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3946;

    // 0x180e568ca: mov r13, qword ptr [rdi + rax]
    r13 = v6698;

    // 0x180e568ce: mov rax, qword ptr [rbp - 0x178]
    rax = v3961;

    // 0x180e568d5: lea rax, [rax + rcx]
    rax = v6739;

    // 0x180e568d9: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4104;

    // 0x180e568e0: mov rax, qword ptr [rdi + rax]
    rax = v6698;

    // 0x180e568eb: mov rax, qword ptr [rbp - 0x160]
    rax = v4119;

    // 0x180e568f2: lea rbx, [rax + rcx]
    rbx = v6739;

    // 0x180e56902: mov rdi, rax
    rdi = v6783;

    // 0x180e56916: mov rcx, r8
    rcx = v6801;

    // 0x180e5691d: mov rsi, r8
    rsi = v6801;

    // 0x180e56931: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5832;

    // 0x180e56938: sub rsi, rcx
    rsi = v6841;

    // 0x180e5693f: sub rsi, qword ptr [rbp - 0x68]
    rsi = v6858;

    // 0x180e56943: sub rsi, qword ptr [rbp - 0x138]
    rsi = v6866;

    // 0x180e5694a: sub rsi, r11
    rsi = v6874;

    // 0x180e5694d: sub rsi, r10
    rsi = v6882;

    // 0x180e56950: sub rsi, r9
    rsi = v6890;

    // 0x180e56960: add rcx, qword ptr [rbp - 0x128]
    rcx = v5923;

    // 0x180e5696e: add rcx, qword ptr [rbp - 0x80]
    rcx = v6924;

    // 0x180e56972: add rcx, r10
    rcx = v6932;

    // 0x180e56975: add rcx, r9
    rcx = v6940;

    // 0x180e56978: mov r10, rdi
    r10 = v6790;

    // 0x180e56986: add rcx, rax
    rcx = v6948;

    // 0x180e56990: mov r11, qword ptr [rbp - 0x30]
    r11 = v5977;

    // 0x180e56994: mov rcx, r11
    rcx = v6992;

    // 0x180e56997: and rcx, r14
    rcx = t62;

    // 0x180e5699a: add rcx, rcx
    rcx = t63;

    // 0x180e5699d: lea rdx, [r11 + r14]
    rdx = t64;

    // 0x180e569a1: mov rax, rdx
    rax = v7011;

    // 0x180e569a4: sub rdx, rcx
    rdx = t65;

    // 0x180e569a7: mov rsi, r11
    rsi = v6992;

    // 0x180e569aa: shr rsi, 0x24
    rsi = t66;

    // 0x180e569ae: mov rcx, r14
    rcx = v5936;

    // 0x180e569b1: shr rcx, 0x24
    rcx = t67;

    // 0x180e569b5: and esi, ecx
    rsi = t68;

    // 0x180e569b7: mov rdi, r11
    rdi = v6992;

    // 0x180e569c4: and rdi, r9
    rdi = t69;

    // 0x180e569c7: and rax, r9
    rax = t70;

    // 0x180e569ca: mov r8, r14
    r8 = v5936;

    // 0x180e569cd: shr r8, 0x25
    r8 = t71;

    // 0x180e569d1: mov rcx, r11
    rcx = v6992;

    // 0x180e569d4: shr rcx, 0x25
    rcx = t72;

    // 0x180e569db: adc ecx, r8d
    rcx = t73;

    // 0x180e569de: and rdx, r9
    rdx = t74;

    // 0x180e569e4: sbb ecx, esi
    rcx = t75;

    // 0x180e569e6: mov rax, qword ptr [rbp - 0x168]
    rax = v4483;

    // 0x180e569ed: mov rax, qword ptr [rax + rbx]
    rax = v6698;

    // 0x180e569f1: shl rcx, 0x25
    rcx = t76;

    // 0x180e569f5: or rcx, rdx
    rcx = t77;

    // 0x180e569f8: mov rdi, r14
    rdi = v5936;

    // 0x180e569fb: sub rdi, rcx
    rdi = t78;

    // 0x180e56a02: mov dl, byte ptr [rbp - 0xc8]
    rdx = t79;

    // 0x180e56a08: or dl, sil
    rdx = t80;

    // 0x180e56a0b: mov r15, rsi
    r15 = v7154;

    // 0x180e56a1b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6522;

    // 0x180e56a1f: or rdx, r10
    rdx = v6956;

    // 0x180e56a22: or rsi, rdx
    rsi = v7180;

    // 0x180e56a2c: mov r9, rdx
    r9 = v7189;

    // 0x180e56a33: imul rdi, rsi
    rdi = v7146;

    // 0x180e56a37: add rdi, rcx
    rdi = t81;

    // 0x180e56a3e: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3349;

    // 0x180e56a45: add r14, rdx
    r14 = t82;

    // 0x180e56a48: add rcx, rdx
    rcx = t83;

    // 0x180e56a4b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5459;

    // 0x180e56a52: or rdx, qword ptr [rbp - 0x130]
    rdx = v5338;

    // 0x180e56a59: mov r10, rdx
    r10 = v7270;

    // 0x180e56a5c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4586;

    // 0x180e56a60: or r10, rbx
    r10 = v7277;

    // 0x180e56a63: mov r12, qword ptr [rbp - 0x108]
    r12 = v5076;

    // 0x180e56a6a: or r10, r12
    r10 = v7281;

    // 0x180e56a6d: mov rsi, r10
    rsi = v7290;

    // 0x180e56a70: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3372;

    // 0x180e56a77: imul rsi, r8
    rsi = v7299;

    // 0x180e56a7b: sub r14, rsi
    r14 = t84;

    // 0x180e56a86: sub rcx, rsi
    rcx = t85;

    // 0x180e56a89: add rsi, r14
    rsi = v7301;

    // 0x180e56a8c: sub rcx, r14
    rcx = v7317;

    // 0x180e56a8f: sub r8, rsi
    r8 = t86;

    // 0x180e56a92: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3329;

    // 0x180e56a99: add rdi, rsi
    rdi = t87;

    // 0x180e56a9c: mov rsi, r8
    rsi = v7341;

    // 0x180e56aa4: sub rcx, rsi
    rcx = v7333;

    // 0x180e56aa7: sub r8, rsi
    r8 = v7341;

    // 0x180e56aaa: add rdi, rsi
    rdi = v7351;

    // 0x180e56ab2: sub r8, rcx
    r8 = v7373;

    // 0x180e56ab5: add rdi, rcx
    rdi = v7381;

    // 0x180e56ac2: add rcx, rdi
    rcx = t88;

    // 0x180e56ac9: add rcx, r8
    rcx = v7411;

    // 0x180e56af8: mov r11, qword ptr [rbp - 0x148]
    r11 = v4696;

    // 0x180e56aff: mov r8, r11
    r8 = v7463;

    // 0x180e56b09: mov rcx, r8
    rcx = v7474;

    // 0x180e56b10: mov r9, r8
    r9 = v7474;

    // 0x180e56b2b: mov r8, r11
    r8 = v7463;

    // 0x180e56b35: mov rcx, r8
    rcx = v7525;

    // 0x180e56b38: mov r11, r8
    r11 = v7525;

    // 0x180e56b6a: mov rcx, r8
    rcx = v7583;

    // 0x180e56b7a: mov r11, qword ptr [rbp - 0x118]
    r11 = v3749;

    // 0x180e56b90: mov r14, qword ptr [rbp - 0x30]
    r14 = v5977;

    // 0x180e56b94: xor rsi, r14
    rsi = t89;

    // 0x180e56b97: mov r9, r11
    r9 = v7602;

    // 0x180e56bbd: sub r8, rsi
    r8 = t90;

    // 0x180e56bc4: add r8, rsi
    r8 = v7633;

    // 0x180e56bc7: sub rcx, r8
    rcx = t91;

    // 0x180e56bce: mov esi, r14d
    rsi = t92;

    // 0x180e56bd1: sub rsi, r8
    rsi = t93;

    // 0x180e56bd4: sub rsi, rcx
    rsi = v7727;

    // 0x180e56bd7: imul rsi, rdx
    rsi = v7735;

    // 0x180e56bdb: lea rdx, [r8 + rcx]
    rdx = v7704;

    // 0x180e56bdf: add rdx, rsi
    rdx = t94;

    // 0x180e56be2: sub r13, r8
    r13 = t95;

    // 0x180e56be5: sub r13, rcx
    r13 = v7757;

    // 0x180e56be8: sub r13, rsi
    r13 = t96;

    // 0x180e56beb: mov r9, r13
    r9 = v7773;

    // 0x180e56bee: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5844;

    // 0x180e56c03: mov r11, qword ptr [rbp - 0x150]
    r11 = v5938;

    // 0x180e56c0a: imul rbx, r11
    rbx = t97;

    // 0x180e56c0e: sub r11, r8
    r11 = t98;

    // 0x180e56c11: sub r11, rcx
    r11 = v7797;

    // 0x180e56c14: sub r11, rsi
    r11 = t99;

    // 0x180e56c17: sub r11, r9
    r11 = v7813;

    // 0x180e56c1a: mov r12, qword ptr [rbp - 0x48]
    r12 = v6061;

    // 0x180e56c26: add rdx, r14
    rdx = v7749;

    // 0x180e56c29: sub r13, r14
    r13 = v7773;

    // 0x180e56c2c: sub rbx, r8
    rbx = t100;

    // 0x180e56c2f: sub rbx, rcx
    rbx = v7853;

    // 0x180e56c32: sub rbx, rsi
    rbx = t101;

    // 0x180e56c35: sub rbx, r9
    rbx = v7869;

    // 0x180e56c38: sub rbx, r11
    rbx = v7877;

    // 0x180e56c3b: mov r9, qword ptr [rbp - 0x40]
    r9 = v6337;

    // 0x180e56c43: add rdx, r13
    rdx = v7837;

    // 0x180e56c46: sub rbx, r13
    rbx = v7885;

    // 0x180e56c49: mov r11, qword ptr [rbp - 0x28]
    r11 = v7189;

    // 0x180e56c51: add rbx, rdx
    rbx = v7899;

    // 0x180e56c54: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3603;

    // 0x180e56c5b: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5951;

    // 0x180e56c62: sub rsi, rdx
    rsi = t102;

    // 0x180e56c6f: lea r8, [rsi + rcx]
    r8 = t103;

    // 0x180e56c73: imul r8, r10
    r8 = v7943;

    // 0x180e56c7a: sub rax, r8
    rax = t104;

    // 0x180e56c7d: add rax, rcx
    rax = t105;

    // 0x180e56c80: mov rdx, rcx
    rdx = v7941;

    // 0x180e56c83: mov rcx, rax
    rcx = v7965;

    // 0x180e56c8a: sub rsi, r8
    rsi = t106;

    // 0x180e56c8d: sub rsi, rcx
    rsi = v7981;

    // 0x180e56c90: add rsi, rdx
    rsi = t107;

    // 0x180e56c93: mov rdi, rsi
    rdi = v7997;

    // 0x180e56c96: mov rsi, r8
    rsi = v7945;

    // 0x180e56c99: add rsi, qword ptr [rbp - 0xd8]
    rsi = t108;

    // 0x180e56ca0: sub rax, rcx
    rax = v7965;

    // 0x180e56ca3: add rsi, rcx
    rsi = v8009;

    // 0x180e56ca6: mov rcx, rdi
    rcx = v8005;

    // 0x180e56ca9: mov r8, r12
    r8 = v7829;

    // 0x180e56cb0: sub rax, rcx
    rax = v8017;

    // 0x180e56cb3: sub rdi, rcx
    rdi = v8005;

    // 0x180e56cb6: add rsi, rcx
    rsi = v8025;

    // 0x180e56cb9: mov rdx, r9
    rdx = v7893;

    // 0x180e56cc0: sub rdi, rax
    rdi = v8049;

    // 0x180e56cc3: add rsi, rax
    rsi = v8057;

    // 0x180e56cc6: mov rax, rsi
    rax = v8079;

    // 0x180e56ccd: add rax, rdi
    rax = v8087;

    // 0x180e56cd4: mov r13, qword ptr [rbp - 0x50]
    r13 = v5964;

    // 0x180e56cd8: mov rcx, r13
    rcx = v8112;

    // 0x180e56cdb: mov rax, qword ptr [rbp - 0xf0]
    rax = v2926;

    // 0x180e56ce2: sub rcx, rax
    rcx = t109;

    // 0x180e56ce5: mov r9, qword ptr [rbp - 0x88]
    r9 = v7196;

    // 0x180e56cec: imul rcx, r9
    rcx = v8118;

    // 0x180e56cf0: add rcx, rax
    rcx = t110;

    // 0x180e56cfa: mov rax, qword ptr [rbp - 0xe0]
    rax = v3717;

    // 0x180e56d01: or r15, rax
    r15 = v8151;

    // 0x180e56d0b: mov rcx, r8
    rcx = v8035;

    // 0x180e56d18: mov rax, qword ptr [rbp - 0xe8]
    rax = v3621;

    // 0x180e56d1f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6755;

    // 0x180e56d26: sub rax, rdi
    rax = t111;

    // 0x180e56d2d: or r12, r11
    r12 = v8197;

    // 0x180e56d30: imul r12, rax
    r12 = v8189;

    // 0x180e56d34: add r12, rdi
    r12 = t112;

    // 0x180e56d37: mov r10, qword ptr [rbp - 0x110]
    r10 = v4657;

    // 0x180e56d41: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5977;

    // 0x180e56d45: sub rsi, rax
    rsi = v8227;

    // 0x180e56d48: or r15, rdx
    r15 = v8153;

    // 0x180e56d4b: or r15, r8
    r15 = v8237;

    // 0x180e56d4e: or r15, r11
    r15 = v8244;

    // 0x180e56d51: imul r15, rsi
    r15 = v8229;

    // 0x180e56d55: add r15, rax
    r15 = v8258;

    // 0x180e56d5c: mov rax, qword ptr [rbp - 0x18]
    rax = v3514;

    // 0x180e56d60: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5990;

    // 0x180e56d67: imul rcx, r9
    rcx = v8285;

    // 0x180e56d89: mov rax, r13
    rax = v8112;

    // 0x180e56d8c: mov r8, r13
    r8 = v8112;

    // 0x180e56d8f: shr rax, 0x1f
    rax = t113;

    // 0x180e56d98: mov esi, eax
    rsi = t114;

    // 0x180e56d9a: and esi, edi
    rsi = t115;

    // 0x180e56da3: mov r9, r10
    r9 = v8223;

    // 0x180e56dc4: lea r15d, [rax + rcx]
    r15 = t116;

    // 0x180e56dca: mov eax, r15d
    rax = t116;

    // 0x180e56dcd: sub r15d, ecx
    r15 = t116;

    // 0x180e56dd5: and eax, ecx
    rax = t117;

    // 0x180e56ddd: mov eax, r15d
    rax = t116;

    // 0x180e56de0: and eax, ecx
    rax = t118;

    // 0x180e56de8: mov rcx, rax
    rcx = v8480;

    // 0x180e56df2: mov eax, r8d
    rax = t119;

    // 0x180e56df5: and eax, 0x7fffffff
    rax = t120;

    // 0x180e56dfa: imul rsi, rax, 0x5818e353
    rsi = t121;

    // 0x180e56e08: imul rdx, rax, 0x504842da
    rdx = t122;

    // 0x180e56e0f: mov r11, rdx
    r11 = v8528;

    // 0x180e56e12: shl r11, 0x1f
    r11 = t123;

    // 0x180e56e16: add r11, rsi
    r11 = t124;

    // 0x180e56e19: imul r8, rcx, 0x5818e353
    r8 = t125;

    // 0x180e56e20: mov r14, r8
    r14 = v8549;

    // 0x180e56e23: shl r14, 0x1f
    r14 = t126;

    // 0x180e56e27: add r14, r11
    r14 = t127;

    // 0x180e56e34: and r11, rax
    r11 = t128;

    // 0x180e56e3e: mov r10, r14
    r10 = v8562;

    // 0x180e56e41: and r10, rax
    r10 = t129;

    // 0x180e56e44: mov edi, r14d
    rdi = t130;

    // 0x180e56e47: and edi, r13d
    rdi = t131;

    // 0x180e56e4f: mov ecx, r14d
    rcx = t132;

    // 0x180e56e52: and ecx, eax
    rcx = t133;

    // 0x180e56e54: add ecx, ecx
    rcx = t134;

    // 0x180e56e56: add eax, r14d
    rax = t135;

    // 0x180e56e59: and eax, r13d
    rax = t136;

    // 0x180e56e5c: neg ecx
    rcx = t137;

    // 0x180e56e5e: lea r11d, [r14 + rcx]
    r11 = t138;

    // 0x180e56e62: add r11d, 0x30460cb9
    r11 = t139;

    // 0x180e56e69: and r11d, r13d
    r11 = t140;

    // 0x180e56e6c: mov rsi, r10
    rsi = v8592;

    // 0x180e56e6f: shr rsi, 0x1f
    rsi = t141;

    // 0x180e56e7a: shr r14, 0x1e
    r14 = t142;

    // 0x180e56e7e: and r14d, 0x69d27138
    r14 = t143;

    // 0x180e56e8a: seta cl
    rcx = t144;

    // 0x180e56e8f: mov edi, esi
    rdi = t145;

    // 0x180e56e91: adc edi, 0x34e9389c
    rdi = t146;

    // 0x180e56e97: mov esi, edi
    rsi = t146;

    // 0x180e56e99: sub esi, r14d
    rsi = t147;

    // 0x180e56e9c: sub esi, ecx
    rsi = t148;

    // 0x180e56e9e: mov eax, esi
    rax = t148;

    // 0x180e56ea0: shl rsi, 0x1f
    rsi = t149;

    // 0x180e56ea4: or r11, rsi
    r11 = t150;

    // 0x180e56ea7: and eax, r13d
    rax = t151;

    // 0x180e56eb0: and edi, r13d
    rdi = t152;

    // 0x180e56eb3: mov rax, qword ptr [rbp - 0x50]
    rax = v5964;

    // 0x180e56eb7: mov esi, eax
    rsi = t153;

    // 0x180e56eb9: shl esi, 0x1f
    rsi = t154;

    // 0x180e56ebc: sub esi, eax
    rsi = t155;

    // 0x180e56ebe: sub esi, eax
    rsi = t156;

    // 0x180e56ec0: shr rdx, 0x1f
    rdx = t157;

    // 0x180e56ec4: add edx, esi
    rdx = t158;

    // 0x180e56ec6: imul esi, r15d, 0x504842da
    rsi = t159;

    // 0x180e56ecd: add edx, esi
    rdx = t160;

    // 0x180e56ecf: shr r8, 0x1f
    r8 = t161;

    // 0x180e56ed3: add r8d, edx
    r8 = t162;

    // 0x180e56ed9: mov rax, qword ptr [rbp - 0xd0]
    rax = v8572;

    // 0x180e56ee7: seta r15b
    r15 = t163;

    // 0x180e56ef0: seta dl
    rdx = t164;

    // 0x180e56ef3: mov r10, qword ptr [rbp - 0x50]
    r10 = v5964;

    // 0x180e56ef7: shr r10, 0x3e
    r10 = t165;

    // 0x180e56f05: mov eax, dword ptr [rbp - 0xe8]
    rax = t117;

    // 0x180e56f0e: adc r9b, r10b
    r9 = t166;

    // 0x180e56f17: sbb r9b, sil
    r9 = t166;

    // 0x180e56f1a: movzx esi, r9b
    rsi = t167;

    // 0x180e56f1e: sub r8d, esi
    r8 = t168;

    // 0x180e56f21: add r15d, r8d
    r15 = t169;

    // 0x180e56f24: add edx, r15d
    rdx = t170;

    // 0x180e56f2d: adc dl, 0
    rdx = t171;

    // 0x180e56f36: seta al
    rax = t172;

    // 0x180e56f39: or r14d, ecx
    r14 = t173;

    // 0x180e56f3c: neg r14d
    r14 = t174;

    // 0x180e56f46: sete sil
    rsi = t175;

    // 0x180e56f4a: and cl, sil
    rcx = t176;

    // 0x180e56f4d: or cl, al
    rcx = t177;

    // 0x180e56f4f: sub dl, cl
    rdx = t178;

    // 0x180e56f5b: and r11, rax
    r11 = t179;

    // 0x180e56f5e: movzx eax, dl
    rax = t180;

    // 0x180e56f61: shl rax, 0x3e
    rax = t181;

    // 0x180e56f65: or r11, rax
    r11 = t182;

    // 0x180e56f6c: mov rax, qword ptr [rbp - 0x180]
    rax = v5435;

    // 0x180e56f7d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7165;

    // 0x180e56f94: mov rax, qword ptr [rbp - 0x100]
    rax = v6973;

    // 0x180e56fa7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x180e56fae: mov rax, qword ptr [rbp - 0x68]
    rax = v7231;

    // 0x180e56fb6: mov rax, qword ptr [rbp - 0xc8]
    rax = v7423;

    // 0x180e56fc5: mov rax, qword ptr [rbp - 0x38]
    rax = v8093;

    // 0x180e56fd0: mov rax, qword ptr [rbp - 0xf0]
    rax = v8132;

    // 0x180e56fe5: mov rax, qword ptr [rbp - 0x30]
    rax = v8262;

    // 0x180e56ff0: mov rax, qword ptr [rbp - 0x10]
    rax = v8297;

    // 0x180e57014: lea r12, [rdx + rsi]
    r12 = v9151;

    // 0x180e57020: sub rdx, r12
    rdx = v9299;

    // 0x180e5702d: add r10, rdx
    r10 = v9317;

    // 0x180e57030: imul r10, qword ptr [rbp - 0x130]
    r10 = v9319;

    // 0x180e5703e: mov r15, qword ptr [rbp - 0x120]
    r15 = v5459;

    // 0x180e5704d: sub rdx, rsi
    rdx = v9331;

    // 0x180e5705d: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5844;

    // 0x180e57068: sub rdx, rdi
    rdx = v9364;

    // 0x180e57079: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6061;

    // 0x180e57081: sub rdx, r11
    rdx = v9388;

    // 0x180e57091: mov r14, qword ptr [rbp - 0x40]
    r14 = v6337;

    // 0x180e57099: or r14, r13
    r14 = v9382;

    // 0x180e5709c: or r14, rcx
    r14 = v9400;

    // 0x180e5709f: or r14, qword ptr [rbp - 0x28]
    r14 = v7189;

    // 0x180e570a7: or r14, rax
    r14 = v9451;

    // 0x180e570aa: mov rax, qword ptr [rbp - 0x110]
    rax = v4657;

    // 0x180e570b1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9106;

    // 0x180e570b5: sub rax, rsi
    rax = t183;

    // 0x180e570bc: add rax, rsi
    rax = v9462;

    // 0x180e570bf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x180e570ca: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v4805;

    // 0x180e570d1: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v5530;

    // 0x180e570ec: add rax, r14
    rax = v9497;

    // 0x180e570ef: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6132;

    // 0x180e5710a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6308;

    // 0x180e57111: sub rcx, rax
    rcx = t184;

    // 0x180e57114: sub rcx, r14
    rcx = v9557;

    // 0x180e57121: add r15, rcx
    r15 = t185;

    // 0x180e5712b: add rax, r14
    rax = v9583;

    // 0x180e5713b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6522;

    // 0x180e57143: add r14, r15
    r14 = v9601;

    // 0x180e5715c: sub rdx, rbx
    rdx = v9406;

    // 0x180e57166: sub rdx, r8
    rdx = v9640;

    // 0x180e5717e: add rax, qword ptr [rbp - 0x118]
    rax = v3749;

    // 0x180e57185: add rax, r12
    rax = v9682;

    // 0x180e5718b: add rax, qword ptr [rbp - 0x10]
    rax = v9698;

    // 0x180e5718f: add rax, rdi
    rax = v9706;

    // 0x180e57192: add rax, r11
    rax = v9714;

    // 0x180e57195: add rax, rbx
    rax = v9722;

    // 0x180e57198: add rax, r8
    rax = v9730;

    // 0x180e5719b: add rax, r14
    rax = v9738;

    // 0x180e571af: mov r12, rsi
    r12 = v9484;

    // 0x180e571b9: pop rbp
    rbp = v2057;

    // 0x180408079: mov rsp, r12
    rsp = v9772;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9181;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9194;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7921;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9218;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9231;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8215;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9255;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9268;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9476;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180408089: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t193;
    *(uint8_t*)0x7fff001fee7e = t194;
    *(uint8_t*)0x7fff001fee7d = t195;
    *(uint8_t*)0x7fff001fee7c = t196;
    *(uint8_t*)0x7fff001fee7b = t197;
    *(uint8_t*)0x7fff001fee7a = t198;
    *(uint8_t*)0x7fff001fee79 = t199;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t214;
    *(uint8_t*)0x7fff001feec6 = t215;
    *(uint8_t*)0x7fff001feec5 = t216;
    *(uint8_t*)0x7fff001feec4 = t217;
    *(uint8_t*)0x7fff001feec3 = t218;
    *(uint8_t*)0x7fff001feec2 = t219;
    *(uint8_t*)0x7fff001feec1 = t220;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t221;
    *(uint8_t*)0x7fff001feee6 = t222;
    *(uint8_t*)0x7fff001feee5 = t223;
    *(uint8_t*)0x7fff001feee4 = t224;
    *(uint8_t*)0x7fff001feee3 = t225;
    *(uint8_t*)0x7fff001feee2 = t226;
    *(uint8_t*)0x7fff001feee1 = t227;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t228;
    *(uint8_t*)0x7fff001feefe = t229;
    *(uint8_t*)0x7fff001feefd = t230;
    *(uint8_t*)0x7fff001feefc = t231;
    *(uint8_t*)0x7fff001feefb = t232;
    *(uint8_t*)0x7fff001feefa = t233;
    *(uint8_t*)0x7fff001feef9 = t234;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t235;
    *(uint8_t*)0x7fff001fef0e = t236;
    *(uint8_t*)0x7fff001fef0d = t237;
    *(uint8_t*)0x7fff001fef0c = t238;
    *(uint8_t*)0x7fff001fef0b = t239;
    *(uint8_t*)0x7fff001fef0a = t240;
    *(uint8_t*)0x7fff001fef09 = t241;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t256;
    *(uint8_t*)0x7fff001fef7e = t257;
    *(uint8_t*)0x7fff001fef7d = t258;
    *(uint8_t*)0x7fff001fef7c = t259;
    *(uint8_t*)0x7fff001fef7b = t260;
    *(uint8_t*)0x7fff001fef7a = t261;
    *(uint8_t*)0x7fff001fef79 = t262;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t263;
    *(uint8_t*)0x7fff001fefbe = t264;
    *(uint8_t*)0x7fff001fefbd = t265;
    *(uint8_t*)0x7fff001fefbc = t266;
    *(uint8_t*)0x7fff001fefbb = t267;
    *(uint8_t*)0x7fff001fefba = t268;
    *(uint8_t*)0x7fff001fefb9 = t269;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d22e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181519a7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181519a8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e55bd9: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e55bf6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x990c15b488f2a6e5;

    // 0x180e55c0c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x990c15b488f2a6e6;

    // 0x180e55c12: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2825;

    // 0x180e55c1e: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x180e55c32: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2855;

    // 0x180e55c44: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x30;

    // 0x180e55c4c: movzx r9d, byte ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t270;

    // 0x180e55cc7: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t271;
    *(uint8_t*)0x7fff001fed8e = t272;
    *(uint8_t*)0x7fff001fed8d = t273;
    *(uint8_t*)0x7fff001fed8c = t274;
    *(uint8_t*)0x7fff001fed8b = t275;
    *(uint8_t*)0x7fff001fed8a = t276;
    *(uint8_t*)0x7fff001fed89 = t277;
    *(uint64_t*)0x7fff001fed88 = v2977;

    // 0x180e55cfd: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t278;
    *(uint8_t*)0x7fff001fedf6 = t279;
    *(uint8_t*)0x7fff001fedf5 = t280;
    *(uint8_t*)0x7fff001fedf4 = t281;
    *(uint8_t*)0x7fff001fedf3 = t282;
    *(uint8_t*)0x7fff001fedf2 = t283;
    *(uint8_t*)0x7fff001fedf1 = t284;
    *(uint64_t*)0x7fff001fedf0 = v3026;

    // 0x180e55d12: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v2926;

    // 0x180e55d6e: cmp r11, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x180e55d7b: and r12d, esi
    *(bytes<0>*)<sym> = t286;

    // 0x180e55da2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3291;

    // 0x180e55dae: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3312;

    // 0x180e55dc2: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3329;

    // 0x180e55dd6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x32;
    *(uint8_t*)0x7fff001fec9e = 0x85;
    *(uint8_t*)0x7fff001fec9d = 0x7b;
    *(uint8_t*)0x7fff001fec9c = 0xf4;
    *(uint8_t*)0x7fff001fec9b = 0x71;
    *(uint8_t*)0x7fff001fec9a = 0x20;
    *(uint8_t*)0x7fff001fec99 = 0x93;
    *(uint64_t*)0x7fff001fec98 = v3349;

    // 0x180e55de8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t287;
    *(uint8_t*)0x7fff001fed7e = t288;
    *(uint8_t*)0x7fff001fed7d = t289;
    *(uint8_t*)0x7fff001fed7c = t290;
    *(uint8_t*)0x7fff001fed7b = t291;
    *(uint8_t*)0x7fff001fed7a = t292;
    *(uint8_t*)0x7fff001fed79 = t293;
    *(uint64_t*)0x7fff001fed78 = v3372;

    // 0x180e55e06: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x46386214c38e27d;

    // 0x180e55e09: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180e55e19: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x46386214c38e27e;

    // 0x180e55e22: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3433;

    // 0x180e55e57: cmp r8, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180e55e65: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3514;

    // 0x180e55e86: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3582;

    // 0x180e55e9a: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3603;

    // 0x180e55ea8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t294;
    *(uint8_t*)0x7fff001fed4e = t295;
    *(uint8_t*)0x7fff001fed4d = t296;
    *(uint8_t*)0x7fff001fed4c = t297;
    *(uint8_t*)0x7fff001fed4b = t298;
    *(uint8_t*)0x7fff001fed4a = t299;
    *(uint8_t*)0x7fff001fed49 = t300;
    *(uint64_t*)0x7fff001fed48 = v3621;

    // 0x180e55ed3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3660;

    // 0x180e55edd: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3679;

    // 0x180e55ef3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe01b1cb0f0470aa9;

    // 0x180e55efa: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3717;

    // 0x180e55f0d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe01b1cb0f0470aaa;

    // 0x180e55f44: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3790;

    // 0x180e55f6e: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180e55f9b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3707;

    // 0x180e55fb6: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3946;

    // 0x180e55fc1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3747;

    // 0x180e55fc5: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3961;

    // 0x180e55fd6: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x3254d7;

    // 0x180e55ff1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t301;
    *(uint8_t*)0x7fff001fedc6 = t302;
    *(uint8_t*)0x7fff001fedc5 = t303;
    *(uint8_t*)0x7fff001fedc4 = t304;
    *(uint8_t*)0x7fff001fedc3 = t305;
    *(uint8_t*)0x7fff001fedc2 = t306;
    *(uint8_t*)0x7fff001fedc1 = t307;
    *(uint64_t*)0x7fff001fedc0 = v3259;

    // 0x180e5601f: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4104;

    // 0x180e5602d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4119;

    // 0x180e5603e: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3749;

    // 0x180e56048: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x3458ef;

    // 0x180e56158: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4483;

    // 0x180e561a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x33b19711999325d1;

    // 0x180e561b1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4586;

    // 0x180e56200: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e56267: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0xe0;
    *(uint8_t*)0x7fff001fec8e = 0x3a;
    *(uint8_t*)0x7fff001fec8d = 0x57;
    *(uint8_t*)0x7fff001fec8c = 0x7b;
    *(uint8_t*)0x7fff001fec8b = 0xe7;
    *(uint8_t*)0x7fff001fec8a = 0xde;
    *(uint8_t*)0x7fff001fec89 = 0x96;
    *(uint64_t*)0x7fff001fec88 = v4805;

    // 0x180e562ca: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xca;
    *(uint8_t*)0x7fff001fecee = 0xd0;
    *(uint8_t*)0x7fff001feced = 0x47;
    *(uint8_t*)0x7fff001fecec = 0x75;
    *(uint8_t*)0x7fff001feceb = 0x89;
    *(uint8_t*)0x7fff001fecea = 0x3e;
    *(uint8_t*)0x7fff001fece9 = 0x8e;
    *(uint64_t*)0x7fff001fece8 = v4696;

    // 0x180e56342: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x37b1eb794d909685;

    // 0x180e5634f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5076;

    // 0x180e563ed: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xe0;
    *(uint8_t*)0x7fff001feca6 = 0xfe;
    *(uint8_t*)0x7fff001feca5 = 0x90;
    *(uint8_t*)0x7fff001feca4 = 0xb4;
    *(uint8_t*)0x7fff001feca3 = 0xbc;
    *(uint8_t*)0x7fff001feca2 = 0x80;
    *(uint8_t*)0x7fff001feca1 = 0x61;
    *(uint64_t*)0x7fff001feca0 = v5257;

    // 0x180e5640b: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x8;
    *(uint8_t*)0x7fff001fecae = 0xed;
    *(uint8_t*)0x7fff001fecad = 0xcd;
    *(uint8_t*)0x7fff001fecac = 0x15;
    *(uint8_t*)0x7fff001fecab = 0x59;
    *(uint8_t*)0x7fff001fecaa = 0xf4;
    *(uint8_t*)0x7fff001feca9 = 0xae;
    *(uint64_t*)0x7fff001feca8 = v5297;

    // 0x180e5642e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5338;

    // 0x180e56483: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x4a;
    *(uint8_t*)0x7fff001fecb6 = 0x6a;
    *(uint8_t*)0x7fff001fecb5 = 0x1b;
    *(uint8_t*)0x7fff001fecb4 = 0xa2;
    *(uint8_t*)0x7fff001fecb3 = 0x14;
    *(uint8_t*)0x7fff001fecb2 = 0x64;
    *(uint8_t*)0x7fff001fecb1 = 0x34;
    *(uint64_t*)0x7fff001fecb0 = v5435;

    // 0x180e5649a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5459;

    // 0x180e564d0: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xac;
    *(uint8_t*)0x7fff001fec96 = 0xa2;
    *(uint8_t*)0x7fff001fec95 = 0xd7;
    *(uint8_t*)0x7fff001fec94 = 0x9e;
    *(uint8_t*)0x7fff001fec93 = 0x90;
    *(uint8_t*)0x7fff001fec92 = 0x98;
    *(uint8_t*)0x7fff001fec91 = 0xcd;
    *(uint64_t*)0x7fff001fec90 = v5530;

    // 0x180e564e0: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5355;

    // 0x180e56599: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5772;

    // 0x180e565a5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xb4;

    // 0x180e565b3: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xdf;
    *(uint8_t*)0x7fff001fecf6 = 0x7f;
    *(uint8_t*)0x7fff001fecf5 = 0x5a;
    *(uint8_t*)0x7fff001fecf4 = 0x1b;
    *(uint8_t*)0x7fff001fecf3 = 0xfd;
    *(uint8_t*)0x7fff001fecf2 = 0xa;
    *(uint8_t*)0x7fff001fecf1 = 0x48;
    *(uint64_t*)0x7fff001fecf0 = v5811;

    // 0x180e565d1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5844;

    // 0x180e565ed: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4657;

    // 0x180e56616: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xed;
    *(uint8_t*)0x7fff001fed0e = 0xfb;
    *(uint8_t*)0x7fff001fed0d = 0x27;
    *(uint8_t*)0x7fff001fed0c = 0x51;
    *(uint8_t*)0x7fff001fed0b = 0xeb;
    *(uint8_t*)0x7fff001fed0a = 0xc8;
    *(uint8_t*)0x7fff001fed09 = 0x64;
    *(uint64_t*)0x7fff001fed08 = v5923;

    // 0x180e56625: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t308;
    *(uint8_t*)0x7fff001fece6 = t309;
    *(uint8_t*)0x7fff001fece5 = t310;
    *(uint8_t*)0x7fff001fece4 = t311;
    *(uint8_t*)0x7fff001fece3 = t312;
    *(uint8_t*)0x7fff001fece2 = t313;
    *(uint8_t*)0x7fff001fece1 = t314;
    *(uint64_t*)0x7fff001fece0 = v5938;

    // 0x180e56633: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t315;
    *(uint8_t*)0x7fff001fecde = t316;
    *(uint8_t*)0x7fff001fecdd = t317;
    *(uint8_t*)0x7fff001fecdc = t318;
    *(uint8_t*)0x7fff001fecdb = t319;
    *(uint8_t*)0x7fff001fecda = t320;
    *(uint8_t*)0x7fff001fecd9 = t321;
    *(uint64_t*)0x7fff001fecd8 = v5951;

    // 0x180e56641: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t322;
    *(uint8_t*)0x7fff001fede6 = t323;
    *(uint8_t*)0x7fff001fede5 = t324;
    *(uint8_t*)0x7fff001fede4 = t325;
    *(uint8_t*)0x7fff001fede3 = t326;
    *(uint8_t*)0x7fff001fede2 = t327;
    *(uint8_t*)0x7fff001fede1 = t328;
    *(uint64_t*)0x7fff001fede0 = v5964;

    // 0x180e5664c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v5977;

    // 0x180e56657: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5990;

    // 0x180e5666a: mov qword ptr [r9 + rbx], rcx
    *(uint64_t*)0x7fff001fedb8 = v6003;

    // 0x180e56685: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xac8d91e0cd6a016e;

    // 0x180e5669a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6061;

    // 0x180e566cd: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x61;
    *(uint8_t*)0x7fff001fed86 = 0x37;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x1e;
    *(uint8_t*)0x7fff001fed83 = 0xf1;
    *(uint8_t*)0x7fff001fed82 = 0xe6;
    *(uint8_t*)0x7fff001fed81 = 0xad;
    *(uint64_t*)0x7fff001fed80 = v6132;

    // 0x180e566da: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v5832;

    // 0x180e5670a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6215;

    // 0x180e5670e: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5857;

    // 0x180e56759: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t336;
    *(uint8_t*)0x7fff001fed8e = t337;
    *(uint8_t*)0x7fff001fed8d = t338;
    *(uint8_t*)0x7fff001fed8c = t339;
    *(uint8_t*)0x7fff001fed8b = t340;
    *(uint8_t*)0x7fff001fed8a = t341;
    *(uint8_t*)0x7fff001fed89 = t342;
    *(uint64_t*)0x7fff001fed88 = v6308;

    // 0x180e5676c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6337;

    // 0x180e567fb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6522;

    // 0x180e56812: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc4f9c4a7057f47;

    // 0x180e56856: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd047742b7cc19c7;

    // 0x180e56899: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001fedbf = 0x28;
    *(uint8_t*)0x7fff001fedbe = 0x78;
    *(uint8_t*)0x7fff001fedbd = 0x7c;
    *(uint8_t*)0x7fff001fedbc = 0xd;
    *(uint8_t*)0x7fff001fedbb = 0x70;
    *(uint8_t*)0x7fff001fedba = 0xde;
    *(uint8_t*)0x7fff001fedb9 = 0xab;
    *(uint64_t*)0x7fff001fedb8 = v6698;

    // 0x180e568b1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb4b73cb2d041cb7;

    // 0x180e568e4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x28;
    *(uint8_t*)0x7fff001fed9e = 0x78;
    *(uint8_t*)0x7fff001fed9d = 0x7c;
    *(uint8_t*)0x7fff001fed9c = 0xd;
    *(uint8_t*)0x7fff001fed9b = 0x70;
    *(uint8_t*)0x7fff001fed9a = 0xde;
    *(uint8_t*)0x7fff001fed99 = 0xab;
    *(uint64_t*)0x7fff001fed98 = v6755;

    // 0x180e5697b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6790;

    // 0x180e56989: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xcd;
    *(uint8_t*)0x7fff001fed36 = 0x7a;
    *(uint8_t*)0x7fff001fed35 = 0x81;
    *(uint8_t*)0x7fff001fed34 = 0x6d;
    *(uint8_t*)0x7fff001fed33 = 0xe8;
    *(uint8_t*)0x7fff001fed32 = 0xd2;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v6973;

    // 0x180e569b5: and esi, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x180e569d8: cmp rax, rdi
    *(bytes<0>*)<sym> = t344;

    // 0x180e569db: adc ecx, r8d
    *(bytes<0>*)<sym> = t345;

    // 0x180e569e1: cmp rax, rdx
    *(bytes<0>*)<sym> = t346;

    // 0x180e569e4: sbb ecx, esi
    *(bytes<0>*)<sym> = t347;

    // 0x180e56a11: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7167;

    // 0x180e56a25: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7196;

    // 0x180e56a2f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7189;

    // 0x180e56a3a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t348;
    *(uint8_t*)0x7fff001fedce = t349;
    *(uint8_t*)0x7fff001fedcd = t350;
    *(uint8_t*)0x7fff001fedcc = t351;
    *(uint8_t*)0x7fff001fedcb = t352;
    *(uint8_t*)0x7fff001fedca = t353;
    *(uint8_t*)0x7fff001fedc9 = t354;
    *(uint64_t*)0x7fff001fedc8 = v7231;

    // 0x180e56acc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t355;
    *(uint8_t*)0x7fff001fed6e = t356;
    *(uint8_t*)0x7fff001fed6d = t357;
    *(uint8_t*)0x7fff001fed6c = t358;
    *(uint8_t*)0x7fff001fed6b = t359;
    *(uint8_t*)0x7fff001fed6a = t360;
    *(uint8_t*)0x7fff001fed69 = t361;
    *(uint64_t*)0x7fff001fed68 = v7423;

    // 0x180e56b88: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7165;

    // 0x180e56ba2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180e56bce: mov esi, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x180e56cd0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v8093;

    // 0x180e56cf3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t370;
    *(uint8_t*)0x7fff001fed46 = t371;
    *(uint8_t*)0x7fff001fed45 = t372;
    *(uint8_t*)0x7fff001fed44 = t373;
    *(uint8_t*)0x7fff001fed43 = t374;
    *(uint8_t*)0x7fff001fed42 = t375;
    *(uint8_t*)0x7fff001fed41 = t376;
    *(uint64_t*)0x7fff001fed40 = v8132;

    // 0x180e56d58: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t377;
    *(uint8_t*)0x7fff001fee06 = t378;
    *(uint8_t*)0x7fff001fee05 = t379;
    *(uint8_t*)0x7fff001fee04 = t380;
    *(uint8_t*)0x7fff001fee03 = t381;
    *(uint8_t*)0x7fff001fee02 = t382;
    *(uint8_t*)0x7fff001fee01 = t383;
    *(uint64_t*)0x7fff001fee00 = v8262;

    // 0x180e56d6e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8297;

    // 0x180e56d98: mov esi, eax
    *(bytes<0>*)<sym> = t384;

    // 0x180e56d9a: and esi, edi
    *(bytes<0>*)<sym> = t385;

    // 0x180e56d9c: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t386;
    *(uint8_t*)0x7fff001fee1a = t387;
    *(uint8_t*)0x7fff001fee19 = t388;
    *(uint32_t*)0x7fff001fee18 = v8359;

    // 0x180e56db2: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e56dc4: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t384;

    // 0x180e56dd5: and eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x180e56dd7: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint32_t*)0x7fff001fed48 = v8462;

    // 0x180e56de0: and eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x180e56deb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t393;
    *(uint8_t*)0x7fff001fed56 = t394;
    *(uint8_t*)0x7fff001fed55 = t395;
    *(uint8_t*)0x7fff001fed54 = t396;
    *(uint8_t*)0x7fff001fed53 = t397;
    *(uint8_t*)0x7fff001fed52 = t398;
    *(uint8_t*)0x7fff001fed51 = t399;
    *(uint64_t*)0x7fff001fed50 = v8480;

    // 0x180e56df2: mov eax, r8d
    *(bytes<0>*)<sym> = t400;

    // 0x180e56df5: and eax, 0x7fffffff
    *(bytes<0>*)<sym> = t401;

    // 0x180e56e01: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t402;
    *(uint8_t*)0x7fff001fed5e = t403;
    *(uint8_t*)0x7fff001fed5d = t404;
    *(uint8_t*)0x7fff001fed5c = t405;
    *(uint8_t*)0x7fff001fed5b = t406;
    *(uint8_t*)0x7fff001fed5a = t407;
    *(uint8_t*)0x7fff001fed59 = t408;
    *(uint64_t*)0x7fff001fed58 = v8513;

    // 0x180e56e37: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t409;
    *(uint8_t*)0x7fff001fed66 = t410;
    *(uint8_t*)0x7fff001fed65 = t411;
    *(uint8_t*)0x7fff001fed64 = t412;
    *(uint8_t*)0x7fff001fed63 = t413;
    *(uint8_t*)0x7fff001fed62 = t414;
    *(uint8_t*)0x7fff001fed61 = t415;
    *(uint64_t*)0x7fff001fed60 = v8572;

    // 0x180e56e44: mov edi, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x180e56e47: and edi, r13d
    *(bytes<0>*)<sym> = t417;

    // 0x180e56e4f: mov ecx, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x180e56e52: and ecx, eax
    *(bytes<0>*)<sym> = t418;

    // 0x180e56e54: add ecx, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x180e56e56: add eax, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x180e56e59: and eax, r13d
    *(bytes<0>*)<sym> = t421;

    // 0x180e56e5c: neg ecx
    *(bytes<0>*)<sym> = t422;

    // 0x180e56e5e: lea r11d, [r14 + rcx]
    *(bytes<0>*)<sym> = t423;

    // 0x180e56e62: add r11d, 0x30460cb9
    *(bytes<0>*)<sym> = t424;

    // 0x180e56e69: and r11d, r13d
    *(bytes<0>*)<sym> = t425;

    // 0x180e56e73: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t426;
    *(uint8_t*)0x7fff001fed76 = t427;
    *(uint8_t*)0x7fff001fed75 = t428;
    *(uint8_t*)0x7fff001fed74 = t429;
    *(uint8_t*)0x7fff001fed73 = t430;
    *(uint8_t*)0x7fff001fed72 = t431;
    *(uint8_t*)0x7fff001fed71 = t432;
    *(uint64_t*)0x7fff001fed70 = v8680;

    // 0x180e56e7e: and r14d, 0x69d27138
    *(bytes<0>*)<sym> = t433;

    // 0x180e56e87: cmp r11d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x180e56e8d: cmp eax, edi
    *(bytes<0>*)<sym> = t435;

    // 0x180e56e8f: mov edi, esi
    *(bytes<0>*)<sym> = t436;

    // 0x180e56e91: adc edi, 0x34e9389c
    *(bytes<0>*)<sym> = t437;

    // 0x180e56e99: sub esi, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x180e56e9c: sub esi, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x180e56ea7: and eax, r13d
    *(bytes<0>*)<sym> = t440;

    // 0x180e56eaa: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint32_t*)0x7fff001fed78 = v8786;

    // 0x180e56eb0: and edi, r13d
    *(bytes<0>*)<sym> = t444;

    // 0x180e56eb7: mov esi, eax
    *(bytes<0>*)<sym> = t445;

    // 0x180e56eb9: shl esi, 0x1f
    *(bytes<0>*)<sym> = t446;

    // 0x180e56ebc: sub esi, eax
    *(bytes<0>*)<sym> = t447;

    // 0x180e56ebe: sub esi, eax
    *(bytes<0>*)<sym> = t448;

    // 0x180e56ec4: add edx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x180e56ec6: imul esi, r15d, 0x504842da
    *(bytes<0>*)<sym> = t450;

    // 0x180e56ecd: add edx, esi
    *(bytes<0>*)<sym> = t451;

    // 0x180e56ed3: add r8d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x180e56ee0: cmp qword ptr [rbp - 0xd8], rax
    *(bytes<0>*)<sym> = t453;

    // 0x180e56eed: cmp rax, r10
    *(bytes<0>*)<sym> = t454;

    // 0x180e56f0b: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e56f11: cmp eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e56f1a: movzx esi, r9b
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x180e56f1e: sub r8d, esi
    *(bytes<0>*)<sym> = t457;

    // 0x180e56f21: add r15d, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x180e56f24: add edx, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x180e56f27: cmp edi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t460;

    // 0x180e56f30: cmp dword ptr [rbp - 0xb8], edi
    *(bytes<0>*)<sym> = t461;

    // 0x180e56f39: or r14d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x180e56f3c: neg r14d
    *(bytes<0>*)<sym> = t463;

    // 0x180e56f3f: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t464;

    // 0x180e56f5e: movzx eax, dl
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x180e56f68: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t467;
    *(uint8_t*)0x7fff001fee1e = t468;
    *(uint8_t*)0x7fff001fee1d = t469;
    *(uint8_t*)0x7fff001fee1c = t470;
    *(uint8_t*)0x7fff001fee1b = t471;
    *(uint8_t*)0x7fff001fee1a = t472;
    *(uint8_t*)0x7fff001fee19 = t473;
    *(uint64_t*)0x7fff001fee18 = v9106;

    // 0x180e56fa3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x90;
    *(uint8_t*)0x7fff001fede6 = 0xa;
    *(uint8_t*)0x7fff001fede5 = 0xb2;
    *(uint8_t*)0x7fff001fede4 = 0x12;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0x69;
    *(uint8_t*)0x7fff001fede1 = 0xad;
    *(uint64_t*)0x7fff001fede0 = v9155;

    // 0x180e56fab: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = 0x90;
    *(uint8_t*)0x7fff001fee46 = 0xa;
    *(uint8_t*)0x7fff001fee45 = 0xb2;
    *(uint8_t*)0x7fff001fee44 = 0x12;
    *(uint8_t*)0x7fff001fee43 = 0xab;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0xad;
    *(uint64_t*)0x7fff001fee40 = v9155;

    // 0x180e56fb2: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v9181;

    // 0x180e56fbd: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t481;
    *(uint8_t*)0x7fff001fee7e = t482;
    *(uint8_t*)0x7fff001fee7d = t483;
    *(uint8_t*)0x7fff001fee7c = t484;
    *(uint8_t*)0x7fff001fee7b = t485;
    *(uint8_t*)0x7fff001fee7a = t486;
    *(uint8_t*)0x7fff001fee79 = t487;
    *(uint64_t*)0x7fff001fee78 = v9194;

    // 0x180e56fc1: mov qword ptr [rdi + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v7921;

    // 0x180e56fc9: mov qword ptr [rdi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t495;
    *(uint8_t*)0x7fff001feec6 = t496;
    *(uint8_t*)0x7fff001feec5 = t497;
    *(uint8_t*)0x7fff001feec4 = t498;
    *(uint8_t*)0x7fff001feec3 = t499;
    *(uint8_t*)0x7fff001feec2 = t500;
    *(uint8_t*)0x7fff001feec1 = t501;
    *(uint64_t*)0x7fff001feec0 = v9218;

    // 0x180e56fd7: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t502;
    *(uint8_t*)0x7fff001feee6 = t503;
    *(uint8_t*)0x7fff001feee5 = t504;
    *(uint8_t*)0x7fff001feee4 = t505;
    *(uint8_t*)0x7fff001feee3 = t506;
    *(uint8_t*)0x7fff001feee2 = t507;
    *(uint8_t*)0x7fff001feee1 = t508;
    *(uint64_t*)0x7fff001feee0 = v9231;

    // 0x180e56fde: mov qword ptr [rdi + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t509;
    *(uint8_t*)0x7fff001feefe = t510;
    *(uint8_t*)0x7fff001feefd = t511;
    *(uint8_t*)0x7fff001feefc = t512;
    *(uint8_t*)0x7fff001feefb = t513;
    *(uint8_t*)0x7fff001feefa = t514;
    *(uint8_t*)0x7fff001feef9 = t515;
    *(uint64_t*)0x7fff001feef8 = v8215;

    // 0x180e56fe9: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t516;
    *(uint8_t*)0x7fff001fef36 = t517;
    *(uint8_t*)0x7fff001fef35 = t518;
    *(uint8_t*)0x7fff001fef34 = t519;
    *(uint8_t*)0x7fff001fef33 = t520;
    *(uint8_t*)0x7fff001fef32 = t521;
    *(uint8_t*)0x7fff001fef31 = t522;
    *(uint64_t*)0x7fff001fef30 = v9255;

    // 0x180e56ff4: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9268;

    // 0x180e57049: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9349;

    // 0x180e570c3: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
    *(uint64_t*)0x7fff001fefb0 = v9476;

    // 0x180e57146: mov qword ptr [rsi + 0x198], r14
    *(uint8_t*)0x7fff001fefdf = 0x71;
    *(uint8_t*)0x7fff001fefde = 0x33;
    *(uint8_t*)0x7fff001fefdd = 0xd4;
    *(uint8_t*)0x7fff001fefdc = 0x71;
    *(uint8_t*)0x7fff001fefdb = 0xcd;
    *(uint8_t*)0x7fff001fefda = 0xb6;
    *(uint8_t*)0x7fff001fefd9 = 0x4c;
    *(uint64_t*)0x7fff001fefd8 = v9615;

    // 0x18040807c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x180408081;

    // 0x180408089: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x18040808b;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t530;
    *(uint8_t*)0x1a749c4e30460cb9 = t530;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t531;
    *(uint8_t*)0x1a749c4e30460cb9 = t531;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t532;
    *(uint8_t*)0x1a749c4e30460cb9 = t532;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t533;
    *(uint8_t*)0x1a749c4e30460cb9 = t533;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t534;
    *(uint8_t*)0x1a749c4e30460cb9 = t534;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t535;
    *(uint8_t*)0x1a749c4e30460cb9 = t535;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t536;
    *(uint8_t*)0x1a749c4e30460cb9 = t536;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t537;
    *(uint8_t*)0x1a749c4e30460cb9 = t537;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t538;
    *(uint8_t*)0x1a749c4e30460cb9 = t538;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t539;
    *(uint8_t*)0x1a749c4e30460cb9 = t539;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t540;
    *(uint8_t*)0x1a749c4e30460cb9 = t540;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t541;
    *(uint8_t*)0x1a749c4e30460cb9 = t541;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t542;
    *(uint8_t*)0x1a749c4e30460cb9 = t542;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t543;
    *(uint8_t*)0x1a749c4e30460cb9 = t543;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t544;
    *(uint8_t*)0x1a749c4e30460cb9 = t544;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t545;
    *(uint8_t*)0x1a749c4e30460cb9 = t545;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t546;
    *(uint8_t*)0x1a749c4e30460cb9 = t546;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t547;
    *(uint8_t*)0x1a749c4e30460cb9 = t547;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t548;
    *(uint8_t*)0x1a749c4e30460cb9 = t548;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t549;
    *(uint8_t*)0x1a749c4e30460cb9 = t549;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t550;
    *(uint8_t*)0x1a749c4e30460cb9 = t550;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t551;
    *(uint8_t*)0x1a749c4e30460cb9 = t551;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t552;
    *(uint8_t*)0x1a749c4e30460cb9 = t552;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t553;
    *(uint8_t*)0x1a749c4e30460cb9 = t553;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t554;
    *(uint8_t*)0x1a749c4e30460cb9 = t554;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t555;
    *(uint8_t*)0x1a749c4e30460cb9 = t555;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t556;
    *(uint8_t*)0x1a749c4e30460cb9 = t556;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t557;
    *(uint8_t*)0x1a749c4e30460cb9 = t557;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t558;
    *(uint8_t*)0x1a749c4e30460cb9 = t558;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t559;
    *(uint8_t*)0x1a749c4e30460cb9 = t559;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t560;
    *(uint8_t*)0x1a749c4e30460cb9 = t560;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t561;
    *(uint8_t*)0x1a749c4e30460cb9 = t561;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t562;
    *(uint8_t*)0x1a749c4e30460cb9 = t562;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t563;
    *(uint8_t*)0x1a749c4e30460cb9 = t563;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t564;
    *(uint8_t*)0x1a749c4e30460cb9 = t564;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t565;
    *(uint8_t*)0x1a749c4e30460cb9 = t565;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t566;
    *(uint8_t*)0x1a749c4e30460cb9 = t566;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t567;
    *(uint8_t*)0x1a749c4e30460cb9 = t567;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t568;
    *(uint8_t*)0x1a749c4e30460cb9 = t568;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t569;
    *(uint8_t*)0x1a749c4e30460cb9 = t569;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t570;
    *(uint8_t*)0x1a749c4e30460cb9 = t570;

    // 0x1a749c4e30460d0b: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t571;
    *(uint8_t*)0x1a749c4e30460cb9 = t571;

    // 0x1a749c4e30460d0d: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t572;
    *(uint8_t*)0x1a749c4e30460cb9 = t572;
```
