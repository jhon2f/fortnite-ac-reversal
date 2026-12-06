# Devirtualized pseudocode — chain bdll_1803eccab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eccab` |
| seed | `0xe25858908893df91` |
| insns_emulated | `1318` |
| expected_insns | `1092` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 1702 |
| stmts after lifting | 2854 |
| constant-only writes before fold | 1480 |
| constant-only writes after fold  | 1480 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 771 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x9ed18029f7eacdb0
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2925 ^ v2923)
    t2 = (v2927 * v2923)
    t3 = (v2938 >> 0x3c)
    t4 = (v2949 >> 0x20)
    t5 = (v2951 >> (zext<64>(extract<7:0>(v2940)) & 0x3f))
    t6 = (v2967 ^ v2965)
    t7 = (v2969 * v2965)
    t8 = (v2980 >> 0x3c)
    t9 = (v2989 >> 0x20)
   t10 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
   t11 = (v2958 ^ v2934)
   t12 = (v3005 * v2923)
   t13 = (v2998 ^ v2976)
   t14 = (v3016 * v2965)
   t15 = (v3036 ^ v3012)
   t16 = concat(0x0, ((v3062 == 1) ? 0x1 : 0x0))
   t17 = (v3086 ^ v3073)
   t18 = (v3088 * v3073)
   t19 = (v3099 >> 0x3c)
   t20 = (v3108 >> 0x20)
   t21 = (v3110 >> (zext<64>(extract<7:0>(v3101)) & 0x3f))
   t22 = (v3117 ^ v3095)
   t23 = (v3124 * v3073)
   t24 = (v3131 ^ v3012)
   t25 = concat(0x0, ((v3161 == 1) ? 0x1 : 0x0))
   t26 = (v3171 ^ v3169)
   t27 = (v3173 * v3169)
   t28 = (v3184 >> 0x3c)
   t29 = (v3193 >> 0x20)
   t30 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t31 = (v3202 ^ v3180)
   t32 = (v3209 * v3169)
   t33 = zext<?>(v3220)
   t34 = concat(extract<63:8>(v3221), (((v3161 == 1) ? 0x1 : 0x0) & ((v3062 == 1) ? 0x1 : 0x0)))
   t35 = (v3216 ^ v3012)
   t36 = concat(0x0, ((v3245 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3259)
   t38 = zext<?>(v3262)
   t39 = (v3281 * v3263)
   t40 = zext<?>(v3572)
   t41 = (v3693 - v3582)
   t42 = (v3703 - v3684)
   t43 = (v3713 + v3705)
   t44 = (v3684 + v3582)
   t45 = (v3763 - v3756)
   t46 = (v3773 + v3765)
   t47 = (v3756 + v3582)
   t48 = (v3816 - v3691)
   t49 = (v3841 + v3820)
   t50 = (v3856 + v3848)
   t51 = (v3902 - v3895)
   t52 = (v3895 + v3582)
   t53 = (v3904 + v3931)
   t54 = (v3956 + v3912)
   t55 = zext<?>(v3993)
   t56 = zext<?>(v3996)
   t57 = zext<?>(v4013)
   t58 = zext<?>(v4016)
   t59 = (v4024 >> 0x1b)
   t60 = zext<?>(v4046)
   t61 = zext<?>(v4060)
   t62 = concat(0x0, ((v4084 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4092)
   t64 = (v4101 << 0x1b)
   t65 = (v4017 | v4103)
   t66 = (v4026 >> 0x36)
   t67 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4140)
   t69 = (v4110 & v4148)
   t70 = (v4157 - v3987)
   t71 = (v4159 + v4150)
   t72 = zext<?>(v4175)
   t73 = (v4176 << 0x36)
   t74 = (v4167 + v4197)
   t75 = (v4306 - v4308)
   t76 = (v4345 + v4352)
   t77 = (v4362 + v4354)
   t78 = (v4226 + v2803)
   t79 = (v4372 + 0xfffffffffffffef0)
   t80 = -(v4226)
   t81 = (v4420 + v4416)
   t82 = zext<?>(v4434)
   t83 = zext<?>(v4439)
   t84 = concat(0x0, ((v4456 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4466)
   t86 = (v4475 << 0x1b)
   t87 = (v4440 | v4477)
   t88 = concat(0x0, ((v4503 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4507)
   t90 = (v4484 & v4515)
   t91 = (v3977 - v4416)
   t92 = (v4524 + v4517)
   t93 = zext<?>(v4540)
   t94 = (v4541 << 0x36)
   t95 = (v4532 + v4549)
   t96 = (v4566 + v4352)
   t97 = (v4573 - v4416)
   t98 = (v4620 + v4612)
   t99 = (v3695 - v4740)
  t100 = (v4757 + v4749)
  t101 = (v4740 + v4432)
  t102 = (v4800 ^ v4798)
  t103 = (v4802 * v4798)
  t104 = (v4813 >> 0x3c)
  t105 = (v4822 >> 0x20)
  t106 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
  t107 = (v4831 ^ v4809)
  t108 = (v4838 * v4798)
  t109 = (v4845 ^ v3012)
  t110 = (v4990 + v4856)
  t111 = (v4992 * v3263)
  t112 = (v5028 - v5000)
  t113 = concat(extract<63:8>(v4432), 0x0)
  t114 = (v5038 + v5000)
  t115 = (v5407 - v5399)
  t116 = (v5417 + v5409)
  t117 = (v5455 ^ v5451)
  t118 = (v5457 * v5451)
  t119 = (v5468 >> 0x3c)
  t120 = (v5477 >> 0x20)
  t121 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
  t122 = (v5486 ^ v5464)
  t123 = (v5501 * v5451)
  t124 = (v5514 ^ v5512)
  t125 = (v5516 * v5512)
  t126 = (v5527 >> 0x3c)
  t127 = (v5536 >> 0x20)
  t128 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
  t129 = (v5545 ^ v5523)
  t130 = (v5552 * v5512)
  t131 = (v5508 ^ v5559)
  t132 = (v5570 ^ v5563)
  t133 = (v5581 ^ v5579)
  t134 = (v5583 * v5579)
  t135 = (v5594 >> 0x3c)
  t136 = (v5603 >> 0x20)
  t137 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t138 = (v5612 ^ v5590)
  t139 = (v5619 * v5579)
  t140 = (v5626 ^ v5559)
  t141 = (v5639 ^ v5637)
  t142 = (v5641 * v5637)
  t143 = (v5652 >> 0x3c)
  t144 = (v5661 >> 0x20)
  t145 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
  t146 = (v5677 ^ v5630)
  t147 = (v5679 | v5572)
  t148 = (v5670 ^ v5648)
  t149 = (v5693 * v5637)
  t150 = (v5700 ^ v5559)
  t151 = (v5711 ^ v5704)
  t152 = (v5731 - v5493)
  t153 = (v5713 | v5686)
  t154 = concat(0x0, ((v5770 == 1) ? 0x1 : 0x0))
  t155 = (v5776 ^ v5774)
  t156 = (v5778 * v5774)
  t157 = (v5789 >> 0x3c)
  t158 = (v5798 >> 0x20)
  t159 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
  t160 = (v5807 ^ v5785)
  t161 = (v5814 * v5774)
  t162 = (v5821 ^ v5559)
  t163 = (v5843 - v5493)
  t164 = (v5861 + v5853)
  t165 = (v5873 ^ v5871)
  t166 = (v5875 * v5871)
  t167 = (v5886 >> 0x3c)
  t168 = (v5895 >> 0x20)
  t169 = (v5897 >> (zext<64>(extract<7:0>(v5888)) & 0x3f))
  t170 = (v5913 ^ v5911)
  t171 = (v5915 * v5911)
  t172 = (v5926 >> 0x3c)
  t173 = (v5935 >> 0x20)
  t174 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
  t175 = (v5904 ^ v5882)
  t176 = (v5951 * v5871)
  t177 = (v5944 ^ v5922)
  t178 = (v5962 * v5911)
  t179 = (v6036 - v6028)
  t180 = (v5958 ^ v5969)
  t181 = (v6086 ^ v6084)
  t182 = (v6088 * v6084)
  t183 = (v6099 >> 0x3c)
  t184 = (v6108 >> 0x20)
  t185 = (v6110 >> (zext<64>(extract<7:0>(v6101)) & 0x3f))
  t186 = (v6117 ^ v6095)
  t187 = (v6139 * v6084)
  t188 = (v6146 ^ v5969)
  t189 = (v6173 ^ v6171)
  t190 = (v6177 * v6171)
  t191 = (v6188 >> 0x3c)
  t192 = (v6197 >> 0x20)
  t193 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t194 = (v6206 ^ v6184)
  t195 = (v6253 * v6171)
  t196 = (v6260 ^ v5969)
  t197 = concat(extract<63:8>(v6238), ((v6279 == 1) ? 0x1 : 0x0))
  t198 = (v6285 ^ v6283)
  t199 = (v6287 * v6283)
  t200 = (v6298 >> 0x3c)
  t201 = (v6307 >> 0x20)
  t202 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
  t203 = (v6316 ^ v6294)
  t204 = (v6323 * v6283)
  t205 = (v6330 ^ v5969)
  t206 = (v6352 - v5493)
  t207 = (v6386 + v6378)
  t208 = (v6028 + v3416)
  t209 = (v6412 + v6404)
  t210 = concat(0x0, ((v6165 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6424)
  t212 = concat(extract<63:8>(v5493), ((v6078 == 1) ? 0x1 : 0x0))
  t213 = concat(extract<63:8>(v6425), (((v6165 == 1) ? 0x1 : 0x0) & ((v6078 == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:8>(v6425), ((((v6165 == 1) ? 0x1 : 0x0) & ((v6078 == 1) ? 0x1 : 0x0)) & ((v6279 == 1) ? 0x1 : 0x0)))
  t215 = zext<?>(v6444)
  t216 = (v6481 - v4650)
  t217 = (v6491 + v6483)
  t218 = (v6541 + v4670)
  t219 = (v6575 - v6568)
  t220 = (v6585 + v6577)
  t221 = concat(extract<63:8>(v6238), (((v6279 == 1) ? 0x1 : 0x0) & ((v6078 == 1) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v6238), ((((v6279 == 1) ? 0x1 : 0x0) & ((v6078 == 1) ? 0x1 : 0x0)) & ((v6165 == 1) ? 0x1 : 0x0)))
  t223 = zext<?>(v6720)
  t224 = zext<?>(v6723)
  t225 = -(v6857)
  t226 = (v6873 * v6857)
  t227 = (v6875 - v6869)
  t228 = (v6895 * v6897)
  t229 = (v6899 + v6849)
  t230 = (v6849 - v6857)
  t231 = (v6911 - v6869)
  t232 = (v6927 + v6857)
  t233 = -(v6927)
  t234 = (v7041 - v7043)
  t235 = (v7045 + v7053)
  t236 = (v7067 - v7043)
  t237 = (v7101 + v7093)
  t238 = (v7188 * v6897)
  t239 = (v7205 * v6893)
  t240 = (v7207 + v7190)
  t241 = (v7201 * v7186)
  t242 = (v7223 * v6893)
  t243 = (v6903 + v7219)
  t244 = (v7225 + v7219)
  t245 = (v7299 - v7292)
  t246 = (v7309 + v7301)
  t247 = (v7352 * v7354)
  t248 = zext<?>(v7444)
  t249 = concat(extract<63:8>(v7445), (((v3245 == 1) ? 0x1 : 0x0) & ((v3161 == 1) ? 0x1 : 0x0)))
  t250 = zext<?>(v7455)
  t251 = zext<?>(v7458)
  t252 = zext<?>(v7461)
  t253 = zext<?>(v7503)
  t254 = (v7410 * v7525)
  t255 = (v7525 * v7398)
  t256 = extract<127:64>((zext<?>(v7525) * 0xffffffff3c380934))
  t257 = (v7537 + v7532)
  t258 = (v7541 + v7391)
  t259 = (v7543 + zext<?>(v7553))
  t260 = (v7589 * v3263)
  t261 = (v7596 | v7389)
  t262 = (v7607 - v7600)
  t263 = zext<?>(v7623)
  t264 = zext<?>(v7628)
  t265 = zext<?>(v7646)
  t266 = zext<?>(v7668)
  t267 = (v7647 << 0x1b)
  t268 = (v7629 | v7676)
  t269 = concat(extract<63:16>(v7857), (extract<15:0>(v7857) + zext<?>(v7692)))
  t270 = (v7683 & v7867)
  t271 = zext<?>(v7877)
  t272 = (v7878 << 0x36)
  t273 = (v7869 - v7600)
  t274 = (v7887 + v7880)
  t275 = (v7917 - v7600)
  t276 = (v7919 + v6334)
  t277 = (v7961 + v7953)
  t278 = (v8008 - v8012)
  t279 = (v7998 + v8014)
  t280 = (v8014 + v5825)
  t281 = (v8060 - v8006)
  t282 = (v8070 + v8062)
  t283 = (v8072 * v8080)
  t284 = (v8082 + v8010)
  t285 = (v8010 - v8044)
  t286 = (v8094 + v8102)
  t287 = (v8134 + v8126)
  t288 = (v8102 + v8086)
  t289 = (v8169 + 0x4982c)
  t290 = (v8190 * v8080)
  t291 = (v8198 * v8192)
  t292 = (v8204 + v8200)
  t293 = (v8200 - v8214)
  t294 = (v8218 + v8226)
  t295 = (v8242 + v8234)
  t296 = (v8226 + v8256)
  t297 = (v8284 + v8276)
  t298 = (v8306 + v8298)
  t299 = (v8194 + v8006)
  t300 = (v8320 + v8214)
  t301 = (v8376 + v8368)
  t302 = (v8378 + v7700)
  t303 = zext<?>(v8478)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2054)
  t347 = extract<55:48>(v2054)
  t348 = extract<47:40>(v2054)
  t349 = extract<39:32>(v2054)
  t350 = extract<31:24>(v2054)
  t351 = extract<23:16>(v2054)
  t352 = extract<15:8>(v2054)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2247)
  t361 = extract<55:48>(v2247)
  t362 = extract<47:40>(v2247)
  t363 = extract<39:32>(v2247)
  t364 = extract<31:24>(v2247)
  t365 = extract<23:16>(v2247)
  t366 = extract<15:8>(v2247)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2053)
  t375 = extract<55:48>(v2053)
  t376 = extract<47:40>(v2053)
  t377 = extract<39:32>(v2053)
  t378 = extract<31:24>(v2053)
  t379 = extract<23:16>(v2053)
  t380 = extract<15:8>(v2053)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = (v3040 - v3047)
  t389 = ((v3062 == 1) ? 0x1 : 0x0)
  t390 = extract<31:0>(v3064)
  t391 = extract<63:56>(v2813)
  t392 = extract<55:48>(v2813)
  t393 = extract<47:40>(v2813)
  t394 = extract<39:32>(v2813)
  t395 = extract<31:24>(v2813)
  t396 = extract<23:16>(v2813)
  t397 = extract<15:8>(v2813)
  t398 = extract<63:56>(v3012)
  t399 = extract<55:48>(v3012)
  t400 = extract<47:40>(v3012)
  t401 = extract<39:32>(v3012)
  t402 = extract<31:24>(v3012)
  t403 = extract<23:16>(v3012)
  t404 = extract<15:8>(v3012)
  t405 = (v3146 - v3153)
  t406 = ((v3161 == 1) ? 0x1 : 0x0)
  t407 = extract<31:0>(v3163)
  t408 = (v3230 - v3237)
  t409 = ((v3245 == 1) ? 0x1 : 0x0)
  t410 = extract<31:0>(v3249)
  t411 = (((v3161 == 1) ? 0x1 : 0x0) & ((v3062 == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v3258)
  t413 = (v3259 & extract<31:0>(v3249))
  t414 = extract<63:56>(v3263)
  t415 = extract<55:48>(v3263)
  t416 = extract<47:40>(v3263)
  t417 = extract<39:32>(v3263)
  t418 = extract<31:24>(v3262)
  t419 = extract<23:16>(v3262)
  t420 = extract<15:8>(v3262)
  t421 = extract<63:56>(v3283)
  t422 = extract<55:48>(v3283)
  t423 = extract<47:40>(v3283)
  t424 = extract<39:32>(v3283)
  t425 = extract<31:24>(v3283)
  t426 = extract<23:16>(v3283)
  t427 = extract<15:8>(v3283)
  t428 = extract<63:56>(v3429)
  t429 = extract<55:48>(v3429)
  t430 = extract<47:40>(v3429)
  t431 = extract<39:32>(v3429)
  t432 = extract<31:24>(v3429)
  t433 = extract<23:16>(v3429)
  t434 = extract<15:8>(v3429)
  t435 = extract<63:56>(v3442)
  t436 = extract<55:48>(v3442)
  t437 = extract<47:40>(v3442)
  t438 = extract<39:32>(v3442)
  t439 = extract<31:24>(v3442)
  t440 = extract<23:16>(v3442)
  t441 = extract<15:8>(v3442)
  t442 = extract<63:56>(v3494)
  t443 = extract<55:48>(v3494)
  t444 = extract<47:40>(v3494)
  t445 = extract<39:32>(v3494)
  t446 = extract<31:24>(v3494)
  t447 = extract<23:16>(v3494)
  t448 = extract<15:8>(v3494)
  t449 = extract<63:56>(v3507)
  t450 = extract<55:48>(v3507)
  t451 = extract<47:40>(v3507)
  t452 = extract<39:32>(v3507)
  t453 = extract<31:24>(v3507)
  t454 = extract<23:16>(v3507)
  t455 = extract<15:8>(v3507)
  t456 = extract<63:56>(v3520)
  t457 = extract<55:48>(v3520)
  t458 = extract<47:40>(v3520)
  t459 = extract<39:32>(v3520)
  t460 = extract<31:24>(v3520)
  t461 = extract<23:16>(v3520)
  t462 = extract<15:8>(v3520)
  t463 = extract<63:56>(v3533)
  t464 = extract<55:48>(v3533)
  t465 = extract<47:40>(v3533)
  t466 = extract<39:32>(v3533)
  t467 = extract<31:24>(v3533)
  t468 = extract<23:16>(v3533)
  t469 = extract<15:8>(v3533)
  t470 = extract<63:56>(v3546)
  t471 = extract<55:48>(v3546)
  t472 = extract<47:40>(v3546)
  t473 = extract<39:32>(v3546)
  t474 = extract<31:24>(v3546)
  t475 = extract<23:16>(v3546)
  t476 = extract<15:8>(v3546)
  t477 = extract<31:0>(v2053)
  t478 = extract<7:0>(v2053)
  t479 = extract<63:56>(v3735)
  t480 = extract<55:48>(v3735)
  t481 = extract<47:40>(v3735)
  t482 = extract<39:32>(v3735)
  t483 = extract<31:24>(v3735)
  t484 = extract<23:16>(v3735)
  t485 = extract<15:8>(v3735)
  t486 = extract<63:56>(v3797)
  t487 = extract<55:48>(v3797)
  t488 = extract<47:40>(v3797)
  t489 = extract<39:32>(v3797)
  t490 = extract<31:24>(v3797)
  t491 = extract<23:16>(v3797)
  t492 = extract<15:8>(v3797)
  t493 = extract<63:56>(v3820)
  t494 = extract<55:48>(v3820)
  t495 = extract<47:40>(v3820)
  t496 = extract<39:32>(v3820)
  t497 = extract<31:24>(v3820)
  t498 = extract<23:16>(v3820)
  t499 = extract<15:8>(v3820)
  t500 = extract<63:56>(v3912)
  t501 = extract<55:48>(v3912)
  t502 = extract<47:40>(v3912)
  t503 = extract<39:32>(v3912)
  t504 = extract<31:24>(v3912)
  t505 = extract<23:16>(v3912)
  t506 = extract<15:8>(v3912)
  t507 = extract<63:56>(v3958)
  t508 = extract<55:48>(v3958)
  t509 = extract<47:40>(v3958)
  t510 = extract<39:32>(v3958)
  t511 = extract<31:24>(v3958)
  t512 = extract<23:16>(v3958)
  t513 = extract<15:8>(v3958)
  t514 = extract<31:0>(v3582)
  t515 = (v3993 & 0x7ffffff)
  t516 = extract<31:24>(v3996)
  t517 = extract<23:16>(v3996)
  t518 = extract<15:8>(v3996)
  t519 = extract<7:0>(v3996)
  t520 = extract<31:0>((v3582 + v4011))
  t521 = (v4013 & 0x7ffffff)
  t522 = extract<63:56>(v3582)
  t523 = extract<55:48>(v3582)
  t524 = extract<47:40>(v3582)
  t525 = extract<39:32>(v3582)
  t526 = extract<31:24>(v3582)
  t527 = extract<23:16>(v3582)
  t528 = extract<15:8>(v3582)
  t529 = extract<31:0>(v4039)
  t530 = extract<63:56>(v4039)
  t531 = extract<55:48>(v4039)
  t532 = extract<47:40>(v4039)
  t533 = extract<39:32>(v4039)
  t534 = extract<31:24>(v4039)
  t535 = extract<23:16>(v4039)
  t536 = extract<15:8>(v4039)
  t537 = (v4046 & 0x7ffffff)
  t538 = extract<31:24>(v4060)
  t539 = extract<23:16>(v4060)
  t540 = extract<15:8>(v4060)
  t541 = extract<7:0>(v4060)
  t542 = (v4016 - 0x11f)
  t543 = (extract<31:0>(v4039) + extract<31:0>(v4090))
  t544 = (v4092 & 0x7ffffff)
  t545 = (extract<31:0>(v4138) & extract<31:0>(v4090))
  t546 = (v4140 + extract<31:0>(v4117))
  t547 = extract<63:56>(v4117)
  t548 = extract<55:48>(v4117)
  t549 = extract<47:40>(v4117)
  t550 = extract<39:32>(v4117)
  t551 = extract<31:24>(v4117)
  t552 = extract<23:16>(v4117)
  t553 = extract<15:8>(v4117)
  t554 = extract<63:56>(v4324)
  t555 = extract<55:48>(v4324)
  t556 = extract<47:40>(v4324)
  t557 = extract<39:32>(v4324)
  t558 = extract<31:24>(v4324)
  t559 = extract<23:16>(v4324)
  t560 = extract<15:8>(v4324)
  t561 = extract<63:56>(v4374)
  t562 = extract<55:48>(v4374)
  t563 = extract<47:40>(v4374)
  t564 = extract<39:32>(v4374)
  t565 = extract<31:24>(v4374)
  t566 = extract<23:16>(v4374)
  t567 = extract<15:8>(v4374)
  t568 = extract<31:0>((v4432 + v4430))
  t569 = (v4434 & 0x7ffffff)
  t570 = (v4439 - 0x118)
  t571 = (extract<31:0>(v4464) + extract<31:0>(v4462))
  t572 = (v4466 & 0x7ffffff)
  t573 = (extract<31:0>(v4505) & extract<31:0>(v4462))
  t574 = (v4507 + extract<31:0>(v4184))
  t575 = extract<63:56>(v4593)
  t576 = extract<55:48>(v4593)
  t577 = extract<47:40>(v4593)
  t578 = extract<39:32>(v4593)
  t579 = extract<31:24>(v4593)
  t580 = extract<23:16>(v4593)
  t581 = extract<15:8>(v4593)
  t582 = extract<63:56>(v4779)
  t583 = extract<55:48>(v4779)
  t584 = extract<47:40>(v4779)
  t585 = extract<39:32>(v4779)
  t586 = extract<31:24>(v4779)
  t587 = extract<23:16>(v4779)
  t588 = extract<15:8>(v4779)
  t589 = extract<63:56>(v4849)
  t590 = extract<55:48>(v4849)
  t591 = extract<47:40>(v4849)
  t592 = extract<39:32>(v4849)
  t593 = extract<31:24>(v4849)
  t594 = extract<23:16>(v4849)
  t595 = extract<15:8>(v4849)
  t596 = extract<63:56>(v5825)
  t597 = extract<55:48>(v5825)
  t598 = extract<47:40>(v5825)
  t599 = extract<39:32>(v5825)
  t600 = extract<31:24>(v5825)
  t601 = extract<23:16>(v5825)
  t602 = extract<15:8>(v5825)
  t603 = (v6063 - v6070)
  t604 = ((v6078 == 1) ? 0x1 : 0x0)
  t605 = extract<63:56>(v5453)
  t606 = extract<55:48>(v5453)
  t607 = extract<47:40>(v5453)
  t608 = extract<39:32>(v5453)
  t609 = extract<31:24>(v5453)
  t610 = extract<23:16>(v5453)
  t611 = extract<15:8>(v5453)
  t612 = (v6150 - v6157)
  t613 = ((v6165 == 1) ? 0x1 : 0x0)
  t614 = extract<63:56>(v6236)
  t615 = extract<55:48>(v6236)
  t616 = extract<47:40>(v6236)
  t617 = extract<39:32>(v6236)
  t618 = extract<31:24>(v6236)
  t619 = extract<23:16>(v6236)
  t620 = extract<15:8>(v6236)
  t621 = (v6264 - v6271)
  t622 = extract<63:56>(v6334)
  t623 = extract<55:48>(v6334)
  t624 = extract<47:40>(v6334)
  t625 = extract<39:32>(v6334)
  t626 = extract<31:24>(v6334)
  t627 = extract<23:16>(v6334)
  t628 = extract<15:8>(v6334)
  t629 = extract<31:0>(v6422)
  t630 = ((((v6165 == 1) ? 0x1 : 0x0) & ((v6078 == 1) ? 0x1 : 0x0)) & ((v6279 == 1) ? 0x1 : 0x0))
  t631 = zext<?>(v6443)
  t632 = extract<63:56>(v6462)
  t633 = extract<55:48>(v6462)
  t634 = extract<47:40>(v6462)
  t635 = extract<39:32>(v6462)
  t636 = extract<31:24>(v6462)
  t637 = extract<23:16>(v6462)
  t638 = extract<15:8>(v6462)
  t639 = extract<63:56>(v6545)
  t640 = extract<55:48>(v6545)
  t641 = extract<47:40>(v6545)
  t642 = extract<39:32>(v6545)
  t643 = extract<31:24>(v6545)
  t644 = extract<23:16>(v6545)
  t645 = extract<15:8>(v6545)
  t646 = ((((v6279 == 1) ? 0x1 : 0x0) & ((v6078 == 1) ? 0x1 : 0x0)) & ((v6165 == 1) ? 0x1 : 0x0))
  t647 = zext<?>(v6719)
  t648 = (v6720 | 0xadf55011)
  t649 = extract<63:56>(v7269)
  t650 = extract<55:48>(v7269)
  t651 = extract<47:40>(v7269)
  t652 = extract<39:32>(v7269)
  t653 = extract<31:24>(v7269)
  t654 = extract<23:16>(v7269)
  t655 = extract<15:8>(v7269)
  t656 = (((v3245 == 1) ? 0x1 : 0x0) & ((v3161 == 1) ? 0x1 : 0x0))
  t657 = zext<?>(v7454)
  t658 = (v7458 & v7455)
  t659 = (v7461 | 0x1)
  t660 = extract<31:0>((0xf8 + v7621))
  t661 = (v7623 & 0x7ffffff)
  t662 = (v7628 - v3996)
  t663 = (extract<31:0>(v7644) + zext<?>(v7638))
  t664 = (0x7ffffff & v7646)
  t665 = (v7668 - v4060)
  t666 = extract<63:56>(v7700)
  t667 = extract<55:48>(v7700)
  t668 = extract<47:40>(v7700)
  t669 = extract<39:32>(v7700)
  t670 = extract<31:24>(v7700)
  t671 = extract<23:16>(v7700)
  t672 = extract<15:8>(v7700)
  t673 = extract<63:56>(v7713)
  t674 = extract<55:48>(v7713)
  t675 = extract<47:40>(v7713)
  t676 = extract<39:32>(v7713)
  t677 = extract<31:24>(v7713)
  t678 = extract<23:16>(v7713)
  t679 = extract<15:8>(v7713)
  t680 = extract<63:56>(v7033)
  t681 = extract<55:48>(v7033)
  t682 = extract<47:40>(v7033)
  t683 = extract<39:32>(v7033)
  t684 = extract<31:24>(v7033)
  t685 = extract<23:16>(v7033)
  t686 = extract<15:8>(v7033)
  t687 = extract<63:56>(v7153)
  t688 = extract<55:48>(v7153)
  t689 = extract<47:40>(v7153)
  t690 = extract<39:32>(v7153)
  t691 = extract<31:24>(v7153)
  t692 = extract<23:16>(v7153)
  t693 = extract<15:8>(v7153)
  t694 = extract<63:56>(v7787)
  t695 = extract<55:48>(v7787)
  t696 = extract<47:40>(v7787)
  t697 = extract<39:32>(v7787)
  t698 = extract<31:24>(v7787)
  t699 = extract<23:16>(v7787)
  t700 = extract<15:8>(v7787)
  t701 = extract<63:56>(v7366)
  t702 = extract<55:48>(v7366)
  t703 = extract<47:40>(v7366)
  t704 = extract<39:32>(v7366)
  t705 = extract<31:24>(v7366)
  t706 = extract<23:16>(v7366)
  t707 = extract<15:8>(v7366)
  t708 = extract<63:56>(v7551)
  t709 = extract<55:48>(v7551)
  t710 = extract<47:40>(v7551)
  t711 = extract<39:32>(v7551)
  t712 = extract<31:24>(v7551)
  t713 = extract<23:16>(v7551)
  t714 = extract<15:8>(v7551)
  t715 = extract<63:56>(v7559)
  t716 = extract<55:48>(v7559)
  t717 = extract<47:40>(v7559)
  t718 = extract<39:32>(v7559)
  t719 = extract<31:24>(v7559)
  t720 = extract<23:16>(v7559)
  t721 = extract<15:8>(v7559)
  t722 = (extract<15:0>(v7857) + zext<?>(v7692))
  t723 = zext<?>(v7876)
  t724 = extract<63:56>(v7977)
  t725 = extract<55:48>(v7977)
  t726 = extract<47:40>(v7977)
  t727 = extract<39:32>(v7977)
  t728 = extract<31:24>(v7977)
  t729 = extract<23:16>(v7977)
  t730 = extract<15:8>(v7977)
  t731 = extract<63:56>(v8150)
  t732 = extract<55:48>(v8150)
  t733 = extract<47:40>(v8150)
  t734 = extract<39:32>(v8150)
  t735 = extract<31:24>(v8150)
  t736 = extract<23:16>(v8150)
  t737 = extract<15:8>(v8150)
  t738 = extract<63:56>(v8171)
  t739 = extract<55:48>(v8171)
  t740 = extract<47:40>(v8171)
  t741 = extract<39:32>(v8171)
  t742 = extract<31:24>(v8171)
  t743 = extract<23:16>(v8171)
  t744 = extract<15:8>(v8171)
  t745 = concat(v7836, v7837, v7838, v7839, v7840, v7841, v7842, v7843, v7825, v7826, v7827, v7828, v7829, v7830, v7831, v7832)
  t746 = extract<63:56>(v8442)
  t747 = extract<55:48>(v8442)
  t748 = extract<47:40>(v8442)
  t749 = extract<39:32>(v8442)
  t750 = extract<31:24>(v8442)
  t751 = extract<23:16>(v8442)
  t752 = extract<15:8>(v8442)
  t753 = extract<63:56>(v8446)
  t754 = extract<55:48>(v8446)
  t755 = extract<47:40>(v8446)
  t756 = extract<39:32>(v8446)
  t757 = extract<31:24>(v8446)
  t758 = extract<23:16>(v8446)
  t759 = extract<15:8>(v8446)
  t760 = extract<63:56>(v8462)
  t761 = extract<55:48>(v8462)
  t762 = extract<47:40>(v8462)
  t763 = extract<39:32>(v8462)
  t764 = extract<31:24>(v8462)
  t765 = extract<23:16>(v8462)
  t766 = extract<15:8>(v8462)
  t767 = extract<63:56>(v8420)
  t768 = extract<55:48>(v8420)
  t769 = extract<47:40>(v8420)
  t770 = extract<39:32>(v8420)
  t771 = extract<31:24>(v8420)
  t772 = extract<23:16>(v8420)
  t773 = extract<15:8>(v8420)
  t774 = extract<63:56>(v8454)
  t775 = extract<55:48>(v8454)
  t776 = extract<47:40>(v8454)
  t777 = extract<39:32>(v8454)
  t778 = extract<31:24>(v8454)
  t779 = extract<23:16>(v8454)
  t780 = extract<15:8>(v8454)
  t781 = extract<63:56>(v8585)
  t782 = extract<55:48>(v8585)
  t783 = extract<47:40>(v8585)
  t784 = extract<39:32>(v8585)
  t785 = extract<31:24>(v8585)
  t786 = extract<23:16>(v8585)
  t787 = extract<15:8>(v8585)
  t788 = extract<63:56>(v8910)
  t789 = extract<55:48>(v8910)
  t790 = extract<47:40>(v8910)
  t791 = extract<39:32>(v8910)
  t792 = extract<31:24>(v8910)
  t793 = extract<23:16>(v8910)
  t794 = extract<15:8>(v8910)
  t795 = extract<63:56>(v8583)
  t796 = extract<55:48>(v8583)
  t797 = extract<47:40>(v8583)
  t798 = extract<39:32>(v8583)
  t799 = extract<31:24>(v8583)
  t800 = extract<23:16>(v8583)
  t801 = extract<15:8>(v8583)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bda694: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18149fcb6: mov rbp, rsp
    rbp = v2791;

    // 0x18149fcc0: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x18149fcc5: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18149fcd4: sub rax, r15
    rax = v2817;

    // 0x18149fcd7: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2752;

    // 0x18149fcf1: mov r13, rdx
    r13 = v2846;

    // 0x18149fd26: mov rbx, rdx
    rbx = v2908;

    // 0x18149fd37: mov rdi, r11
    rdi = v2813;

    // 0x18149fd3a: xor rdi, rdx
    rdi = t1;

    // 0x18149fd3d: imul rdi, rdx
    rdi = t2;

    // 0x18149fd41: mov rcx, rdi
    rcx = v2934;

    // 0x18149fd44: shr rcx, 0x3c
    rcx = t3;

    // 0x18149fd48: mov rsi, r12
    rsi = v2673;

    // 0x18149fd4b: mov r12, rdi
    r12 = v2934;

    // 0x18149fd4e: shr r12, 0x20
    r12 = t4;

    // 0x18149fd52: shr r12, cl
    r12 = t5;

    // 0x18149fd5f: mov r9, r11
    r9 = v2813;

    // 0x18149fd62: xor r9, r8
    r9 = t6;

    // 0x18149fd65: imul r9, r8
    r9 = t7;

    // 0x18149fd69: mov rcx, r9
    rcx = v2976;

    // 0x18149fd6c: shr rcx, 0x3c
    rcx = t8;

    // 0x18149fd70: mov r10, r9
    r10 = v2976;

    // 0x18149fd73: shr r10, 0x20
    r10 = t9;

    // 0x18149fd77: shr r10, cl
    r10 = t10;

    // 0x18149fd7a: xor r12, rdi
    r12 = t11;

    // 0x18149fd7d: imul r12, rdx
    r12 = t12;

    // 0x18149fd81: xor r10, r9
    r10 = t13;

    // 0x18149fd84: or rbx, r13
    rbx = v2848;

    // 0x18149fd8b: mov r13, rbx
    r13 = v3023;

    // 0x18149fd8e: imul r10, r8
    r10 = t14;

    // 0x18149fd92: xor r10, r12
    r10 = t15;

    // 0x18149fda4: sete dl
    rdx = t16;

    // 0x18149fdbe: mov r8, r11
    r8 = v2813;

    // 0x18149fdc1: xor r8, rdi
    r8 = t17;

    // 0x18149fdc4: imul r8, rdi
    r8 = t18;

    // 0x18149fdc8: mov rcx, r8
    rcx = v3095;

    // 0x18149fdcb: shr rcx, 0x3c
    rcx = t19;

    // 0x18149fdcf: mov r9, r8
    r9 = v3095;

    // 0x18149fdd2: shr r9, 0x20
    r9 = t20;

    // 0x18149fdd6: shr r9, cl
    r9 = t21;

    // 0x18149fdd9: xor r9, r8
    r9 = t22;

    // 0x18149fddc: imul r9, rdi
    r9 = t23;

    // 0x18149fde4: xor r9, r12
    r9 = t24;

    // 0x18149fdf4: sete bl
    rbx = t25;

    // 0x18149fe04: mov r8, r11
    r8 = v2813;

    // 0x18149fe07: xor r8, rdi
    r8 = t26;

    // 0x18149fe0a: imul r8, rdi
    r8 = t27;

    // 0x18149fe0e: mov rcx, r8
    rcx = v3180;

    // 0x18149fe11: shr rcx, 0x3c
    rcx = t28;

    // 0x18149fe15: mov r9, r8
    r9 = v3180;

    // 0x18149fe18: shr r9, 0x20
    r9 = t29;

    // 0x18149fe1c: shr r9, cl
    r9 = t30;

    // 0x18149fe1f: xor r9, r8
    r9 = t31;

    // 0x18149fe22: imul r9, rdi
    r9 = t32;

    // 0x18149fe26: mov ecx, ebx
    rcx = t33;

    // 0x18149fe28: and cl, dl
    rcx = t34;

    // 0x18149fe2a: xor r9, r12
    r9 = t35;

    // 0x18149fe3f: sete dl
    rdx = t36;

    // 0x18149fe48: movzx ecx, cl
    rcx = t37;

    // 0x18149fe4b: and ecx, edx
    rcx = t38;

    // 0x18149fe5b: imul rdx, rcx
    rdx = t39;

    // 0x18149fe6b: mov rdx, r15
    rdx = v2815;

    // 0x18149fe78: mov r8, r15
    r8 = v2815;

    // 0x18149fe92: or rdi, r8
    rdi = v3313;

    // 0x18149fe99: mov r8, r15
    r8 = v2815;

    // 0x18149feb1: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x18149febb: mov rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x18149fec6: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x18149fece: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x18149feef: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x18149fefd: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x18149ff08: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x18149ff16: mov rcx, qword ptr [rsi + 0xc8]
    rcx = v2051;

    // 0x18149ff24: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2247;

    // 0x18149ff3d: mov ecx, dword ptr [rsi + 0x138]
    rcx = t40;

    // 0x18149ff49: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x18149ffa5: or r11, rax
    r11 = v3657;

    // 0x18149ffb2: mov r9, r14
    r9 = v2827;

    // 0x18149ffbf: mov r12, rsi
    r12 = v3691;

    // 0x18149ffc2: sub r12, rcx
    r12 = t41;

    // 0x18149ffc5: mov rax, r12
    rax = v3695;

    // 0x18149ffc8: sub rax, rdx
    rax = t42;

    // 0x18149ffd5: add r10, rax
    r10 = t43;

    // 0x18149ffdc: add rdx, rcx
    rdx = t44;

    // 0x18149ffdf: add rdx, r10
    rdx = v3727;

    // 0x18149fff3: mov rax, r12
    rax = v3695;

    // 0x18149fff6: sub rax, rdx
    rax = t45;

    // 0x1814a0003: add r10, rax
    r10 = t46;

    // 0x1814a000a: mov rdi, r13
    rdi = v3034;

    // 0x1814a000d: add rdx, rcx
    rdx = t47;

    // 0x1814a0010: add rdx, r10
    rdx = v3789;

    // 0x1814a0017: mov rdx, rcx
    rdx = v3582;

    // 0x1814a001a: mov r14, rsi
    r14 = v3691;

    // 0x1814a001d: sub rdx, rsi
    rdx = t48;

    // 0x1814a0034: add rax, rdx
    rax = t49;

    // 0x1814a0041: add r13, rax
    r13 = t50;

    // 0x1814a0044: mov r8, rsi
    r8 = v3691;

    // 0x1814a004a: mov r10, rdi
    r10 = v3787;

    // 0x1814a0062: mov rdi, r12
    rdi = v3695;

    // 0x1814a0065: sub rdi, rdx
    rdi = t51;

    // 0x1814a0068: add rdx, rcx
    rdx = t52;

    // 0x1814a007c: add rdi, rsi
    rdi = t53;

    // 0x1814a0091: add rsi, rdx
    rsi = t54;

    // 0x1814a009e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2878;

    // 0x1814a00a5: imul r13, rbx
    r13 = v3858;

    // 0x1814a00ae: mov edx, ecx
    rdx = t55;

    // 0x1814a00b0: and edx, eax
    rdx = t56;

    // 0x1814a00be: lea r15d, [rcx + r10]
    r15 = t57;

    // 0x1814a00c2: and r15d, eax
    r15 = t58;

    // 0x1814a00c5: mov rdx, rcx
    rdx = v3582;

    // 0x1814a00c8: mov rsi, rcx
    rsi = v3582;

    // 0x1814a00d2: shr rdx, 0x1b
    rdx = t59;

    // 0x1814a00d6: mov ecx, edx
    rcx = t60;

    // 0x1814a00df: and ecx, eax
    rcx = t61;

    // 0x1814a00ec: setb cl
    rcx = t62;

    // 0x1814a00ef: add edx, ecx
    rdx = t63;

    // 0x1814a00f1: mov r10, rdx
    r10 = v4093;

    // 0x1814a00f4: shl r10, 0x1b
    r10 = t64;

    // 0x1814a00f8: or r15, r10
    r15 = t65;

    // 0x1814a00fb: shr rsi, 0x36
    rsi = t66;

    // 0x1814a0107: sete al
    rax = t67;

    // 0x1814a010a: and eax, ecx
    rax = t68;

    // 0x1814a0116: and r15, rcx
    r15 = t69;

    // 0x1814a0119: mov rcx, r14
    rcx = v3977;

    // 0x1814a011c: sub rcx, r13
    rcx = t70;

    // 0x1814a011f: add rcx, r15
    rcx = t71;

    // 0x1814a0122: add eax, esi
    rax = t72;

    // 0x1814a0124: mov r15, rsi
    r15 = v4117;

    // 0x1814a012e: shl rax, 0x36
    rax = t73;

    // 0x1814a0132: add rcx, rax
    rcx = t74;

    // 0x1814a0135: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2846;

    // 0x1814a0140: add rcx, r13
    rcx = v3987;

    // 0x1814a0143: mov rsi, rcx
    rsi = v4218;

    // 0x1814a0166: mov rdi, r9
    rdi = v3682;

    // 0x1814a0170: mov rax, qword ptr [rbp - 0x30]
    rax = v2815;

    // 0x1814a0192: mov rcx, rax
    rcx = v4298;

    // 0x1814a0195: mov r8, qword ptr [rbp - 0x50]
    r8 = v3507;

    // 0x1814a0199: sub rcx, r8
    rcx = t75;

    // 0x1814a01a0: mov r13, r10
    r13 = v4212;

    // 0x1814a01a3: add rcx, r8
    rcx = v4308;

    // 0x1814a01b7: mov r10, qword ptr [rbp - 0x90]
    r10 = v3820;

    // 0x1814a01be: add rcx, r10
    rcx = t76;

    // 0x1814a01cb: add r9, rcx
    r9 = t77;

    // 0x1814a01ce: lea rcx, [rsi + rbp]
    rcx = t78;

    // 0x1814a01d2: add rcx, -0x110
    rcx = t79;

    // 0x1814a01dd: neg rsi
    rsi = t80;

    // 0x1814a01eb: imul r9, rbx
    r9 = v4364;

    // 0x1814a01f6: add r8, r9
    r8 = t81;

    // 0x1814a01fe: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3582;

    // 0x1814a0205: lea r11d, [rbx + rcx]
    r11 = t82;

    // 0x1814a020e: and r11d, edx
    r11 = t83;

    // 0x1814a0216: setb dl
    rdx = t84;

    // 0x1814a0219: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4039;

    // 0x1814a0220: add ecx, edx
    rcx = t85;

    // 0x1814a0222: mov rsi, rcx
    rsi = v4467;

    // 0x1814a0225: shl rsi, 0x1b
    rsi = t86;

    // 0x1814a0229: or r11, rsi
    r11 = t87;

    // 0x1814a0234: sete sil
    rsi = t88;

    // 0x1814a0238: and esi, edx
    rsi = t89;

    // 0x1814a0244: and r11, rcx
    r11 = t90;

    // 0x1814a0247: sub r14, r9
    r14 = t91;

    // 0x1814a024a: add r14, r11
    r14 = t92;

    // 0x1814a024d: add esi, r15d
    rsi = t93;

    // 0x1814a0250: shl rsi, 0x36
    rsi = t94;

    // 0x1814a0254: add r14, rsi
    r14 = t95;

    // 0x1814a0264: add rcx, r10
    rcx = t96;

    // 0x1814a0267: sub rcx, r9
    rcx = t97;

    // 0x1814a026e: add r8, r14
    r8 = v4422;

    // 0x1814a0278: sub rcx, r14
    rcx = v4581;

    // 0x1814a0285: add rsi, rcx
    rsi = t98;

    // 0x1814a0288: mov r14, rsi
    r14 = v4622;

    // 0x1814a028b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3559;

    // 0x1814a0296: mov r15, r13
    r15 = v4322;

    // 0x1814a02c1: sub rdx, rax
    rdx = v4689;

    // 0x1814a02c4: mov r13, qword ptr [rbp - 0x28]
    r13 = v4261;

    // 0x1814a02cc: add rdx, rax
    rdx = v4642;

    // 0x1814a02cf: add rdx, rsi
    rdx = v4632;

    // 0x1814a02e6: mov r10, rdi
    r10 = v4259;

    // 0x1814a02e9: sub r12, rcx
    r12 = t99;

    // 0x1814a02f6: add rax, r12
    rax = t100;

    // 0x1814a02fe: add rcx, rbx
    rcx = t101;

    // 0x1814a0301: add rcx, rax
    rcx = v4771;

    // 0x1814a0315: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2813;

    // 0x1814a031c: xor rdx, rax
    rdx = t102;

    // 0x1814a031f: imul rdx, rax
    rdx = t103;

    // 0x1814a0323: mov rcx, rdx
    rcx = v4809;

    // 0x1814a0326: shr rcx, 0x3c
    rcx = t104;

    // 0x1814a032a: mov rsi, rdx
    rsi = v4809;

    // 0x1814a032d: shr rsi, 0x20
    rsi = t105;

    // 0x1814a0331: shr rsi, cl
    rsi = t106;

    // 0x1814a0334: xor rsi, rdx
    rsi = t107;

    // 0x1814a0337: imul rsi, rax
    rsi = t108;

    // 0x1814a033b: xor rsi, qword ptr [rbp - 0x38]
    rsi = t109;

    // 0x1814a033f: mov rdi, rsi
    rdi = v4849;

    // 0x1814a0353: mov r11, qword ptr [rbp - 0x30]
    r11 = v2815;

    // 0x1814a0357: mov rsi, r11
    rsi = v4871;

    // 0x1814a035a: xor rsi, rax
    rsi = v4869;

    // 0x1814a0361: mov rcx, rsi
    rcx = v4882;

    // 0x1814a0368: mov rdx, rsi
    rdx = v4882;

    // 0x1814a037f: mov r9, r11
    r9 = v4871;

    // 0x1814a0382: mov r12, r11
    r12 = v4871;

    // 0x1814a0385: xor r9, r8
    r9 = v4918;

    // 0x1814a038c: mov rcx, r9
    rcx = v4931;

    // 0x1814a0393: mov rsi, r9
    rsi = v4931;

    // 0x1814a03bd: add rax, rdi
    rax = t110;

    // 0x1814a03c0: imul rax, qword ptr [rbp - 0xa0]
    rax = t111;

    // 0x1814a03cb: mov r14, r10
    r14 = v4747;

    // 0x1814a03ce: mov r10, qword ptr [rbp - 0x98]
    r10 = v2878;

    // 0x1814a03e6: sub r8, rax
    r8 = t112;

    // 0x1814a03e9: imul r8, rcx
    r8 = v5030;

    // 0x1814a0422: mov r9, r11
    r9 = v4871;

    // 0x1814a0425: xor r9, rdx
    r9 = v5099;

    // 0x1814a042c: mov rcx, r9
    rcx = v5110;

    // 0x1814a0433: mov r11, r9
    r11 = v5110;

    // 0x1814a0460: sete bl
    rbx = t113;

    // 0x1814a0470: mov r9, r12
    r9 = v4922;

    // 0x1814a0473: xor r9, rdx
    r9 = v5193;

    // 0x1814a047a: mov rcx, r9
    rcx = v5204;

    // 0x1814a0481: mov r11, r9
    r11 = v5204;

    // 0x1814a04cf: mov r11, r12
    r11 = v4922;

    // 0x1814a04d2: xor r11, r9
    r11 = v5315;

    // 0x1814a04d9: mov rcx, r11
    rcx = v5326;

    // 0x1814a04e0: mov rdi, r11
    rdi = v5326;

    // 0x1814a04f4: mov r10, qword ptr [rbp - 0x10]
    r10 = v3735;

    // 0x1814a050d: add r8, rax
    r8 = t114;

    // 0x1814a0510: mov rax, rdi
    rax = v5381;

    // 0x1814a0513: sub rax, r8
    rax = t115;

    // 0x1814a0520: add r13, rax
    r13 = t116;

    // 0x1814a053a: mov r10, qword ptr [rbp - 0x118]
    r10 = v3429;

    // 0x1814a0541: mov rdx, r10
    rdx = v5453;

    // 0x1814a0544: xor rdx, rax
    rdx = t117;

    // 0x1814a0547: imul rdx, rax
    rdx = t118;

    // 0x1814a054b: mov rcx, rdx
    rcx = v5464;

    // 0x1814a054e: shr rcx, 0x3c
    rcx = t119;

    // 0x1814a0552: mov rsi, rdx
    rsi = v5464;

    // 0x1814a0555: shr rsi, 0x20
    rsi = t120;

    // 0x1814a0559: shr rsi, cl
    rsi = t121;

    // 0x1814a055c: add r13, r8
    r13 = v5399;

    // 0x1814a055f: xor rsi, rdx
    rsi = t122;

    // 0x1814a0562: imul rsi, rax
    rsi = t123;

    // 0x1814a0570: mov rdi, r10
    rdi = v5453;

    // 0x1814a0573: xor rdi, rdx
    rdi = t124;

    // 0x1814a0576: imul rdi, rdx
    rdi = t125;

    // 0x1814a057a: mov rcx, rdi
    rcx = v5523;

    // 0x1814a057d: shr rcx, 0x3c
    rcx = t126;

    // 0x1814a0581: mov rax, rdi
    rax = v5523;

    // 0x1814a0584: shr rax, 0x20
    rax = t127;

    // 0x1814a0588: shr rax, cl
    rax = t128;

    // 0x1814a058b: xor rax, rdi
    rax = t129;

    // 0x1814a058e: imul rax, rdx
    rax = t130;

    // 0x1814a0592: xor rsi, rax
    rsi = t131;

    // 0x1814a059f: xor rdx, rsi
    rdx = t132;

    // 0x1814a05ac: mov r8, r10
    r8 = v5453;

    // 0x1814a05af: xor r8, rdi
    r8 = t133;

    // 0x1814a05b2: imul r8, rdi
    r8 = t134;

    // 0x1814a05b6: mov rcx, r8
    rcx = v5590;

    // 0x1814a05b9: shr rcx, 0x3c
    rcx = t135;

    // 0x1814a05bd: mov rsi, r8
    rsi = v5590;

    // 0x1814a05c0: shr rsi, 0x20
    rsi = t136;

    // 0x1814a05c4: shr rsi, cl
    rsi = t137;

    // 0x1814a05c7: xor rsi, r8
    rsi = t138;

    // 0x1814a05ca: imul rsi, rdi
    rsi = t139;

    // 0x1814a05ce: xor rsi, rax
    rsi = t140;

    // 0x1814a05db: mov r8, r10
    r8 = v5453;

    // 0x1814a05de: xor r8, rdi
    r8 = t141;

    // 0x1814a05e1: imul r8, rdi
    r8 = t142;

    // 0x1814a05e5: mov rcx, r8
    rcx = v5648;

    // 0x1814a05e8: shr rcx, 0x3c
    rcx = t143;

    // 0x1814a05ec: mov r11, r8
    r11 = v5648;

    // 0x1814a05ef: shr r11, 0x20
    r11 = t144;

    // 0x1814a05f3: shr r11, cl
    r11 = t145;

    // 0x1814a0600: xor rcx, rsi
    rcx = t146;

    // 0x1814a0603: or rcx, rdx
    rcx = t147;

    // 0x1814a0606: xor r11, r8
    r11 = t148;

    // 0x1814a0609: imul r11, rdi
    r11 = t149;

    // 0x1814a060d: xor r11, rax
    r11 = t150;

    // 0x1814a061a: xor rdx, r11
    rdx = t151;

    // 0x1814a0620: mov r12, r14
    r12 = v5006;

    // 0x1814a0630: sub r9, r13
    r9 = t152;

    // 0x1814a0640: or rdx, rcx
    rdx = t153;

    // 0x1814a0643: sete dil
    rdi = t154;

    // 0x1814a0651: mov rsi, r10
    rsi = v5453;

    // 0x1814a0654: xor rsi, rdx
    rsi = t155;

    // 0x1814a0657: imul rsi, rdx
    rsi = t156;

    // 0x1814a065b: mov rcx, rsi
    rcx = v5785;

    // 0x1814a065e: shr rcx, 0x3c
    rcx = t157;

    // 0x1814a0662: mov r8, rsi
    r8 = v5785;

    // 0x1814a0665: shr r8, 0x20
    r8 = t158;

    // 0x1814a0669: shr r8, cl
    r8 = t159;

    // 0x1814a066c: xor r8, rsi
    r8 = t160;

    // 0x1814a066f: imul r8, rdx
    r8 = t161;

    // 0x1814a0673: xor r8, rax
    r8 = t162;

    // 0x1814a067d: mov rax, r8
    rax = v5825;

    // 0x1814a0680: sub rax, r13
    rax = t163;

    // 0x1814a0683: sub rax, r9
    rax = v5845;

    // 0x1814a0690: add r8, rax
    r8 = t164;

    // 0x1814a069d: mov rsi, r10
    rsi = v5453;

    // 0x1814a06a0: xor rsi, rdx
    rsi = t165;

    // 0x1814a06a3: imul rsi, rdx
    rsi = t166;

    // 0x1814a06a7: mov rcx, rsi
    rcx = v5882;

    // 0x1814a06aa: shr rcx, 0x3c
    rcx = t167;

    // 0x1814a06ae: mov rbx, rsi
    rbx = v5882;

    // 0x1814a06b1: shr rbx, 0x20
    rbx = t168;

    // 0x1814a06b5: shr rbx, cl
    rbx = t169;

    // 0x1814a06c2: mov r14, r10
    r14 = v5453;

    // 0x1814a06c5: xor r14, r11
    r14 = t170;

    // 0x1814a06c8: imul r14, r11
    r14 = t171;

    // 0x1814a06cc: mov rcx, r14
    rcx = v5922;

    // 0x1814a06cf: shr rcx, 0x3c
    rcx = t172;

    // 0x1814a06d3: mov rax, r14
    rax = v5922;

    // 0x1814a06d6: shr rax, 0x20
    rax = t173;

    // 0x1814a06da: shr rax, cl
    rax = t174;

    // 0x1814a06dd: xor rbx, rsi
    rbx = t175;

    // 0x1814a06e0: imul rbx, rdx
    rbx = t176;

    // 0x1814a06e4: xor rax, r14
    rax = t177;

    // 0x1814a06e7: imul rax, r11
    rax = t178;

    // 0x1814a06f6: mov rdx, r12
    rdx = v5722;

    // 0x1814a0707: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4261;

    // 0x1814a0711: add rdx, r13
    rdx = v5493;

    // 0x1814a071e: sub rsi, rdx
    rsi = t179;

    // 0x1814a072c: xor rbx, rax
    rbx = t180;

    // 0x1814a074a: mov r14, r10
    r14 = v5453;

    // 0x1814a074d: xor r14, rbx
    r14 = t181;

    // 0x1814a0750: imul r14, rbx
    r14 = t182;

    // 0x1814a0754: mov rcx, r14
    rcx = v6095;

    // 0x1814a0757: shr rcx, 0x3c
    rcx = t183;

    // 0x1814a075b: mov r15, r14
    r15 = v6095;

    // 0x1814a075e: shr r15, 0x20
    r15 = t184;

    // 0x1814a0762: shr r15, cl
    r15 = t185;

    // 0x1814a076f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3797;

    // 0x1814a0777: xor r15, r14
    r15 = t186;

    // 0x1814a077a: imul r15, rbx
    r15 = t187;

    // 0x1814a077e: xor r15, rax
    r15 = t188;

    // 0x1814a079c: mov r14, r10
    r14 = v5453;

    // 0x1814a079f: mov r12, r10
    r12 = v5453;

    // 0x1814a07a2: xor r14, rbx
    r14 = t189;

    // 0x1814a07a5: imul r14, rbx
    r14 = t190;

    // 0x1814a07a9: mov rcx, r14
    rcx = v6184;

    // 0x1814a07ac: shr rcx, 0x3c
    rcx = t191;

    // 0x1814a07b0: mov r15, r14
    r15 = v6184;

    // 0x1814a07b3: shr r15, 0x20
    r15 = t192;

    // 0x1814a07b7: shr r15, cl
    r15 = t193;

    // 0x1814a07ba: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3958;

    // 0x1814a07c1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3941;

    // 0x1814a07c9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4324;

    // 0x1814a07cd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4374;

    // 0x1814a07d1: mov r10, qword ptr [rbp - 0x128]
    r10 = v4401;

    // 0x1814a07dc: xor r15, r14
    r15 = t194;

    // 0x1814a07df: imul r15, rbx
    r15 = t195;

    // 0x1814a07e3: xor r15, rax
    r15 = t196;

    // 0x1814a07f3: sete dil
    rdi = t197;

    // 0x1814a0801: mov r14, r12
    r14 = v6175;

    // 0x1814a0804: xor r14, r10
    r14 = t198;

    // 0x1814a0807: imul r14, r10
    r14 = t199;

    // 0x1814a080b: mov rcx, r14
    rcx = v6294;

    // 0x1814a080e: shr rcx, 0x3c
    rcx = t200;

    // 0x1814a0812: mov rbx, r14
    rbx = v6294;

    // 0x1814a0815: shr rbx, 0x20
    rbx = t201;

    // 0x1814a0819: shr rbx, cl
    rbx = t202;

    // 0x1814a081c: xor rbx, r14
    rbx = t203;

    // 0x1814a081f: imul rbx, r10
    rbx = t204;

    // 0x1814a0823: xor rbx, rax
    rbx = t205;

    // 0x1814a082a: mov rax, rbx
    rax = v6334;

    // 0x1814a082d: sub rax, r13
    rax = t206;

    // 0x1814a0830: sub rax, r9
    rax = v6354;

    // 0x1814a0833: sub rax, r8
    rax = v6362;

    // 0x1814a0836: sub rax, rsi
    rax = v6370;

    // 0x1814a0843: add rcx, rax
    rcx = t207;

    // 0x1814a0846: add rdx, qword ptr [rbp - 0xf8]
    rdx = t208;

    // 0x1814a084d: add rdx, rsi
    rdx = v6396;

    // 0x1814a085a: add rsi, rdx
    rsi = t209;

    // 0x1814a085d: mov r9b, byte ptr [rbp - 1]
    r9 = t210;

    // 0x1814a0861: mov eax, r9d
    rax = t211;

    // 0x1814a0864: mov r13b, byte ptr [rbp - 2]
    r13 = t212;

    // 0x1814a0868: and al, r13b
    rax = t213;

    // 0x1814a086b: and al, dil
    rax = t214;

    // 0x1814a086e: movzx eax, al
    rax = t215;

    // 0x1814a0871: mov r10, qword ptr [rbp - 0x28]
    r10 = v4261;

    // 0x1814a087c: mov rdx, rax
    rdx = v6449;

    // 0x1814a087f: add rsi, rcx
    rsi = v6414;

    // 0x1814a0886: mov rcx, r12
    rcx = v6175;

    // 0x1814a0889: sub rcx, qword ptr [rbp - 0x120]
    rcx = t216;

    // 0x1814a089a: add rax, rcx
    rax = t217;

    // 0x1814a08ac: or rcx, rdx
    rcx = v6514;

    // 0x1814a08af: mov r11, rdx
    r11 = v6460;

    // 0x1814a08b6: imul rcx, rax
    rcx = v6493;

    // 0x1814a08ba: add rcx, qword ptr [rbp - 0x68]
    rcx = t218;

    // 0x1814a08cc: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5722;

    // 0x1814a08d6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3442;

    // 0x1814a08da: sub rdx, rcx
    rdx = t219;

    // 0x1814a08e7: add rax, rdx
    rax = t220;

    // 0x1814a08fa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2908;

    // 0x1814a08fe: mov r15, qword ptr [rbp - 0x50]
    r15 = v5741;

    // 0x1814a0902: or rcx, r15
    rcx = v6614;

    // 0x1814a0909: or rbx, rcx
    rbx = v6616;

    // 0x1814a090c: or r11, qword ptr [rbp - 0x18]
    r11 = v6046;

    // 0x1814a0914: or rbx, qword ptr [rbp - 0x10]
    rbx = v5973;

    // 0x1814a0918: or r11, rbx
    r11 = v6659;

    // 0x1814a091b: mov r8, qword ptr [rbp - 0x20]
    r8 = v5429;

    // 0x1814a091f: or r11, r8
    r11 = v6673;

    // 0x1814a0926: add rdx, rax
    rdx = v6597;

    // 0x1814a092d: and dil, r13b
    rdi = t221;

    // 0x1814a0930: and dil, r9b
    rdi = t222;

    // 0x1814a0933: movzx ecx, dil
    rcx = t223;

    // 0x1814a0937: or ecx, esi
    rcx = t224;

    // 0x1814a0939: mov r14, rsi
    r14 = v6566;

    // 0x1814a093f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3468;

    // 0x1814a0946: mov rax, rsi
    rax = v6740;

    // 0x1814a094d: mov r12, rcx
    r12 = v6733;

    // 0x1814a096f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3481;

    // 0x1814a097e: add rdi, rdx
    rdi = v6770;

    // 0x1814a0981: add rdi, rcx
    rdi = v6763;

    // 0x1814a0984: add rax, rsi
    rax = v6740;

    // 0x1814a09af: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2813;

    // 0x1814a09b6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2815;

    // 0x1814a09ba: sub rdi, rsi
    rdi = t225;

    // 0x1814a09bd: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6861;

    // 0x1814a09cc: imul rdx, rsi
    rdx = t226;

    // 0x1814a09d0: sub rdx, rdi
    rdx = t227;

    // 0x1814a09d7: mov r14, r8
    r14 = v6673;

    // 0x1814a09e8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3520;

    // 0x1814a09ef: imul r8, r9
    r8 = t228;

    // 0x1814a09f3: add r8, rax
    r8 = t229;

    // 0x1814a09f6: sub rax, rsi
    rax = t230;

    // 0x1814a09f9: sub rax, rdi
    rax = t231;

    // 0x1814a09fc: add rdi, rdx
    rdi = v6869;

    // 0x1814a09ff: sub rax, rdx
    rax = v6919;

    // 0x1814a0a02: lea rdx, [rdi + rsi]
    rdx = t232;

    // 0x1814a0a06: mov r12, qword ptr [rbp - 0x10]
    r12 = v5973;

    // 0x1814a0a0a: mov r10, r12
    r10 = v6945;

    // 0x1814a0a0d: or r10, r15
    r10 = v6614;

    // 0x1814a0a14: neg rdi
    rdi = t233;

    // 0x1814a0a17: mov rsi, rdi
    rsi = v6967;

    // 0x1814a0a1e: add rdx, rsi
    rdx = v6943;

    // 0x1814a0a21: sub rax, rsi
    rax = v6935;

    // 0x1814a0a24: sub rdi, rsi
    rdi = v6967;

    // 0x1814a0a27: mov r15, qword ptr [rbp - 0x18]
    r15 = v6046;

    // 0x1814a0a2f: add rdx, rax
    rdx = v6981;

    // 0x1814a0a32: sub rdi, rax
    rdi = v6997;

    // 0x1814a0a35: mov r10, qword ptr [rbp - 0x48]
    r10 = v6460;

    // 0x1814a0a3d: add rdi, rdx
    rdi = v7011;

    // 0x1814a0a40: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3494;

    // 0x1814a0a47: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3912;

    // 0x1814a0a4e: sub rsi, rdx
    rsi = t234;

    // 0x1814a0a5b: add rsi, rax
    rsi = t235;

    // 0x1814a0a68: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5722;

    // 0x1814a0a72: sub rax, rdx
    rax = t236;

    // 0x1814a0a75: or rbx, r14
    rbx = v6891;

    // 0x1814a0a7c: sub rax, rbx
    rax = v7074;

    // 0x1814a0a89: add rdx, rax
    rdx = t237;

    // 0x1814a0a8c: sub rsi, rbx
    rsi = v7055;

    // 0x1814a0a8f: add rbx, qword ptr [rbp - 0xe0]
    rbx = v3958;

    // 0x1814a0a9a: sub rsi, rdx
    rsi = v7111;

    // 0x1814a0a9d: add rbx, rdx
    rbx = v7119;

    // 0x1814a0aa0: mov r14, r10
    r14 = v7027;

    // 0x1814a0aa7: add rbx, rsi
    rbx = v7139;

    // 0x1814a0aaa: mov rax, qword ptr [rbp - 0x148]
    rax = v5073;

    // 0x1814a0ab1: or rax, qword ptr [rbp - 0x40]
    rax = v7161;

    // 0x1814a0ab5: mov r10, qword ptr [rbp - 0x138]
    r10 = v5174;

    // 0x1814a0ad4: imul rdx, r9
    rdx = t238;

    // 0x1814a0ad8: or r10, r12
    r10 = v7179;

    // 0x1814a0adb: imul r10, r9
    r10 = v6897;

    // 0x1814a0adf: mov rsi, r10
    rsi = v7201;

    // 0x1814a0ae2: imul rsi, r13
    rsi = t239;

    // 0x1814a0ae6: add rsi, rdx
    rsi = t240;

    // 0x1814a0ae9: imul r10, rax
    r10 = t241;

    // 0x1814a0aed: mov rax, r9
    rax = v6897;

    // 0x1814a0af0: imul rax, r13
    rax = t242;

    // 0x1814a0af4: add r8, r10
    r8 = t243;

    // 0x1814a0af7: add rax, r10
    rax = t244;

    // 0x1814a0afe: add rsi, r8
    rsi = v7211;

    // 0x1814a0b01: sub rax, r8
    rax = v7237;

    // 0x1814a0b08: add rax, rsi
    rax = v7249;

    // 0x1814a0b1c: mov r14, rcx
    r14 = v7065;

    // 0x1814a0b22: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3533;

    // 0x1814a0b29: sub rdx, rax
    rdx = t245;

    // 0x1814a0b36: add rcx, rdx
    rcx = t246;

    // 0x1814a0b4a: add rdx, rcx
    rdx = v7325;

    // 0x1814a0b5b: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3546;

    // 0x1814a0b62: imul r11, rax
    r11 = t247;

    // 0x1814a0b66: mov r15, qword ptr [rbp - 0x58]
    r15 = v6641;

    // 0x1814a0b6e: add r11, rax
    r11 = v7354;

    // 0x1814a0b7b: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3597;

    // 0x1814a0b82: mov rsi, r9
    rsi = v7376;

    // 0x1814a0b88: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3623;

    // 0x1814a0b92: or rsi, r12
    rsi = v7389;

    // 0x1814a0b98: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3584;

    // 0x1814a0b9f: mov rcx, r8
    rcx = v7406;

    // 0x1814a0ba5: mov rax, qword ptr [rbp - 0x170]
    rax = v4593;

    // 0x1814a0bac: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4719;

    // 0x1814a0bb3: mov r13, qword ptr [rbp - 0x158]
    r13 = v4975;

    // 0x1814a0bbf: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2846;

    // 0x1814a0bc9: mov eax, dword ptr [rbp - 0xb8]
    rax = t248;

    // 0x1814a0bcf: and al, byte ptr [rbp - 4]
    rax = t249;

    // 0x1814a0bd2: movzx eax, al
    rax = t250;

    // 0x1814a0bd5: mov edx, dword ptr [rbp - 0xbc]
    rdx = t251;

    // 0x1814a0bdb: and edx, eax
    rdx = t252;

    // 0x1814a0bdd: or edx, r13d
    rdx = t252;

    // 0x1814a0bf3: mov rax, qword ptr [rbp - 0x150]
    rax = v5086;

    // 0x1814a0bfd: or edx, dword ptr [rbp - 0x38]
    rdx = t253;

    // 0x1814a0c00: or edx, dword ptr [rbp - 0x68]
    rdx = t253;

    // 0x1814a0c06: or eax, edx
    rax = t253;

    // 0x1814a0c08: imul rcx, rax
    rcx = t254;

    // 0x1814a0c0c: mul r9
    rax = t255;
    rdx = t256;

    // 0x1814a0c0f: mov r14, rax
    r14 = v7536;

    // 0x1814a0c12: add rdx, rcx
    rdx = t257;

    // 0x1814a0c15: add r14, rsi
    r14 = t258;

    // 0x1814a0c18: adc rdx, r8
    rdx = t259;

    // 0x1814a0c25: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3610;

    // 0x1814a0c34: add rcx, rsi
    rcx = v7569;

    // 0x1814a0c44: imul r10, qword ptr [rbp - 0xa0]
    r10 = t260;

    // 0x1814a0c4c: or r10, r12
    r10 = t261;

    // 0x1814a0c59: sub r8, r10
    r8 = t262;

    // 0x1814a0c61: mov rax, qword ptr [rbp - 0xd8]
    rax = v3582;

    // 0x1814a0c68: lea r9d, [rax + 0xf8]
    r9 = t263;

    // 0x1814a0c74: and r9d, eax
    r9 = t264;

    // 0x1814a0c7e: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4039;

    // 0x1814a0c85: adc r15d, 0
    r15 = t265;

    // 0x1814a0c93: mov r12d, dword ptr [rbp - 0xc0]
    r12 = t40;

    // 0x1814a0c9a: mov r13, qword ptr [rbp - 0x180]
    r13 = v4779;

    // 0x1814a0ca5: and eax, r15d
    rax = t266;

    // 0x1814a0ca8: shl r15, 0x1b
    r15 = t267;

    // 0x1814a0cac: or r9, r15
    r9 = t268;

    // 0x1814a0cb5: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v2947;

    // 0x1814a0cbc: mov r15, qword ptr [rbp - 0x60]
    r15 = v6462;

    // 0x1814a0cc4: mov rax, qword ptr [rbp - 0x78]
    rax = v6545;

    // 0x1814a0ccd: mov rax, qword ptr [rbp - 0x80]
    rax = v6686;

    // 0x1814a0cd6: mov rax, qword ptr [rbp - 0x88]
    rax = v6819;

    // 0x1814a0ce2: mov rax, qword ptr [rbp - 0x28]
    rax = v6800;

    // 0x1814a0cf8: mov rax, qword ptr [rbp - 0xa8]
    rax = v7269;

    // 0x1814a0d07: mov rax, qword ptr [rbp - 0x40]
    rax = v7333;

    // 0x1814a0d33: mov rax, qword ptr [rbp - 0x190]
    rax = v4117;

    // 0x1814a0d3a: adc ax, 0
    rax = t269;

    // 0x1814a0d48: and r9, rcx
    r9 = t270;

    // 0x1814a0d4b: movzx eax, ax
    rax = t271;

    // 0x1814a0d4e: shl rax, 0x36
    rax = t272;

    // 0x1814a0d52: sub r9, r10
    r9 = t273;

    // 0x1814a0d55: add r9, rax
    r9 = t274;

    // 0x1814a0d58: sub r9, r8
    r9 = v7895;

    // 0x1814a0d60: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3416;

    // 0x1814a0d67: mov rax, rsi
    rax = v7915;

    // 0x1814a0d6a: sub rax, r10
    rax = t275;

    // 0x1814a0d6d: add rax, qword ptr [rbp - 0x70]
    rax = t276;

    // 0x1814a0d71: lea rcx, [r10 + r8]
    rcx = v7600;

    // 0x1814a0d75: sub rax, r8
    rax = v7927;

    // 0x1814a0d78: add rcx, r9
    rcx = v7935;

    // 0x1814a0d7b: sub rax, r9
    rax = v7937;

    // 0x1814a0d88: add rdx, rax
    rdx = t277;

    // 0x1814a0d8b: mov r14, qword ptr [rbp - 0x48]
    r14 = v6460;

    // 0x1814a0d93: add rdx, rcx
    rdx = v7945;

    // 0x1814a0daf: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v3455;

    // 0x1814a0db6: mov r8, rsi
    r8 = v7915;

    // 0x1814a0dbd: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3283;

    // 0x1814a0dc4: sub r8, rdi
    r8 = t278;

    // 0x1814a0dc7: add rcx, r8
    rcx = t279;

    // 0x1814a0dca: add r8, qword ptr [rbp - 0x140]
    r8 = t280;

    // 0x1814a0dd1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5429;

    // 0x1814a0dd9: add rdi, rcx
    rdi = v8012;

    // 0x1814a0ddc: sub r8, rcx
    r8 = v8030;

    // 0x1814a0ddf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4849;

    // 0x1814a0de6: sub rdx, r11
    rdx = t281;

    // 0x1814a0df3: add rcx, rdx
    rcx = t282;

    // 0x1814a0df6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3263;

    // 0x1814a0dfd: imul rcx, rsi
    rcx = t283;

    // 0x1814a0e01: add rcx, rax
    rcx = t284;

    // 0x1814a0e04: sub rax, rdi
    rax = t285;

    // 0x1814a0e11: add rax, rdx
    rax = t286;

    // 0x1814a0e14: mov r9, qword ptr [rbp - 0x50]
    r9 = v5741;

    // 0x1814a0e1c: add rdi, rax
    rdi = v8044;

    // 0x1814a0e1f: sub r8, rax
    r8 = v8052;

    // 0x1814a0e2c: add rax, r8
    rax = t287;

    // 0x1814a0e2f: mov r10, qword ptr [rbp - 0x10]
    r10 = v5973;

    // 0x1814a0e37: add rax, rdi
    rax = v8118;

    // 0x1814a0e42: lea rax, [rdx + rcx]
    rax = t288;

    // 0x1814a0e46: add rax, 0x4982c
    rax = t289;

    // 0x1814a0e5e: mov rcx, rsi
    rcx = v8080;

    // 0x1814a0e61: imul rax, rsi
    rax = t290;

    // 0x1814a0e6f: imul rsi, rcx
    rsi = t291;

    // 0x1814a0e7d: add rcx, rsi
    rcx = t292;

    // 0x1814a0e80: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8206;

    // 0x1814a0e85: sub rsi, rcx
    rsi = t293;

    // 0x1814a0e92: lea rdi, [rsi + rdx]
    rdi = t294;

    // 0x1814a0e9a: sub rsi, rdi
    rsi = v8218;

    // 0x1814a0ea7: add r8, rsi
    r8 = t295;

    // 0x1814a0eae: sub rsi, r8
    rsi = v8234;

    // 0x1814a0eb1: add rdx, rsi
    rdx = t296;

    // 0x1814a0eb8: sub rsi, rdx
    rsi = v8256;

    // 0x1814a0ec5: add r9, rsi
    r9 = t297;

    // 0x1814a0ecd: sub rsi, r9
    rsi = v8276;

    // 0x1814a0eda: add r10, rsi
    r10 = t298;

    // 0x1814a0ee1: add rax, r11
    rax = t299;

    // 0x1814a0ee4: add rax, rcx
    rax = t300;

    // 0x1814a0ee7: add rax, rdi
    rax = v8328;

    // 0x1814a0eea: add rax, r8
    rax = v8336;

    // 0x1814a0eed: add rax, rdx
    rax = v8344;

    // 0x1814a0ef0: add rax, r9
    rax = v8352;

    // 0x1814a0ef3: add rax, r10
    rax = v8360;

    // 0x1814a0f00: add rcx, rax
    rcx = t301;

    // 0x1814a0f03: add rcx, r15
    rcx = t302;

    // 0x1814a0f0d: pop rbp
    rbp = v2057;

    // 0x1803eaced: mov rsp, r12
    rsp = v7698;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7713;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7726;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7033;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7153;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7787;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7800;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7366;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t303;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7579;

    // 0x18014251f: mov rdi, r9
    rdi = v8448;

    // 0x180142522: mov r14, r8
    r14 = v8426;

    // 0x180142525: mov rbx, rdx
    rbx = v8436;

    // 0x180142528: mov rsi, rcx
    rsi = v8434;

    // 0x180142535: mov rdx, r8
    rdx = v8426;

    // 0x18014253c: mov r12, rdx
    r12 = v8591;

    // 0x180142543: mov rcx, rdx
    rcx = v8591;

    // 0x180142554: xor r12, r8
    r12 = 0x9ed18029f7eacdb0;

    // 0x18014255e: mov r8, rdx
    r8 = v8640;

    // 0x180142561: sub r8, rax
    r8 = v8642;

    // 0x1801425c4: mov rdx, rdi
    rdx = v8683;

    // 0x180005711: mov rax, rcx
    rax = v8705;

    // 0x18000571e: mov rsi, rcx
    rsi = v8705;

    // 0x180005725: mov r9, rsi
    r9 = v8780;

    // 0x18000572c: mov rcx, rsi
    rcx = v8780;

    // 0x18000580e: mov rcx, rax
    rcx = v8876;

    // 0x180005815: pop rdi
    rdi = v8683;

    // 0x180005816: pop rsi
    rsi = v8585;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8728;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8897;

    // 0x180185aad: mov rdx, rcx
    rdx = v8897;

    // 0x180185ab4: mov r15, rdx
    r15 = v9002;

    // 0x180185abb: mov rcx, rdx
    rcx = v9002;

    // 0x180185acc: xor r15, rbx
    r15 = 0xdd1d73d274abf43c;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v9119;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9083;

    // 0x18000fb89: mov rdx, r8
    rdx = v9136;

    // 0x18000fb90: mov r10, rdx
    r10 = v9215;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9215;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9270;

    // 0x18000fc04: mov rax, r10
    rax = v9307;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee7f = t311;
    *(uint8_t*)0x7fff001fee7e = t312;
    *(uint8_t*)0x7fff001fee7d = t313;
    *(uint8_t*)0x7fff001fee7c = t314;
    *(uint8_t*)0x7fff001fee7b = t315;
    *(uint8_t*)0x7fff001fee7a = t316;
    *(uint8_t*)0x7fff001fee79 = t317;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t325;
    *(uint8_t*)0x7fff001feebe = t326;
    *(uint8_t*)0x7fff001feebd = t327;
    *(uint8_t*)0x7fff001feebc = t328;
    *(uint8_t*)0x7fff001feebb = t329;
    *(uint8_t*)0x7fff001feeba = t330;
    *(uint8_t*)0x7fff001feeb9 = t331;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t332;
    *(uint8_t*)0x7fff001feec6 = t333;
    *(uint8_t*)0x7fff001feec5 = t334;
    *(uint8_t*)0x7fff001feec4 = t335;
    *(uint8_t*)0x7fff001feec3 = t336;
    *(uint8_t*)0x7fff001feec2 = t337;
    *(uint8_t*)0x7fff001feec1 = t338;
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
    *(uint8_t*)0x7fff001feee7 = t339;
    *(uint8_t*)0x7fff001feee6 = t340;
    *(uint8_t*)0x7fff001feee5 = t341;
    *(uint8_t*)0x7fff001feee4 = t342;
    *(uint8_t*)0x7fff001feee3 = t343;
    *(uint8_t*)0x7fff001feee2 = t344;
    *(uint8_t*)0x7fff001feee1 = t345;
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
    *(uint8_t*)0x7fff001feeff = t346;
    *(uint8_t*)0x7fff001feefe = t347;
    *(uint8_t*)0x7fff001feefd = t348;
    *(uint8_t*)0x7fff001feefc = t349;
    *(uint8_t*)0x7fff001feefb = t350;
    *(uint8_t*)0x7fff001feefa = t351;
    *(uint8_t*)0x7fff001feef9 = t352;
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
    *(uint8_t*)0x7fff001fef0f = t353;
    *(uint8_t*)0x7fff001fef0e = t354;
    *(uint8_t*)0x7fff001fef0d = t355;
    *(uint8_t*)0x7fff001fef0c = t356;
    *(uint8_t*)0x7fff001fef0b = t357;
    *(uint8_t*)0x7fff001fef0a = t358;
    *(uint8_t*)0x7fff001fef09 = t359;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t360;
    *(uint8_t*)0x7fff001fef36 = t361;
    *(uint8_t*)0x7fff001fef35 = t362;
    *(uint8_t*)0x7fff001fef34 = t363;
    *(uint8_t*)0x7fff001fef33 = t364;
    *(uint8_t*)0x7fff001fef32 = t365;
    *(uint8_t*)0x7fff001fef31 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t374;
    *(uint8_t*)0x7fff001fef7e = t375;
    *(uint8_t*)0x7fff001fef7d = t376;
    *(uint8_t*)0x7fff001fef7c = t377;
    *(uint8_t*)0x7fff001fef7b = t378;
    *(uint8_t*)0x7fff001fef7a = t379;
    *(uint8_t*)0x7fff001fef79 = t380;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t381;
    *(uint8_t*)0x7fff001fefbe = t382;
    *(uint8_t*)0x7fff001fefbd = t383;
    *(uint8_t*)0x7fff001fefbc = t384;
    *(uint8_t*)0x7fff001fefbb = t385;
    *(uint8_t*)0x7fff001fefba = t386;
    *(uint8_t*)0x7fff001fefb9 = t387;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eccc2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bda6a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bda6b0: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x84a7bf22033e9b27ae6a07d9c3c7f6cc;

    // 0x180bda6c6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18149fcb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18149fceb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xabdd41222114c16a;

    // 0x18149fcf4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2846;

    // 0x18149fd07: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1056c0fda69e9ac0;

    // 0x18149fd0d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2878;

    // 0x18149fd20: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1056c0fda69e9abf;

    // 0x18149fd29: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2908;

    // 0x18149fda1: cmp r10, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x18149fda7: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t389;
    *(uint32_t*)0x7fff001fed74 = t390;

    // 0x18149fdb7: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t391;
    *(uint8_t*)0x7fff001fed4e = t392;
    *(uint8_t*)0x7fff001fed4d = t393;
    *(uint8_t*)0x7fff001fed4c = t394;
    *(uint8_t*)0x7fff001fed4b = t395;
    *(uint8_t*)0x7fff001fed4a = t396;
    *(uint8_t*)0x7fff001fed49 = t397;
    *(uint64_t*)0x7fff001fed48 = v2813;

    // 0x18149fde0: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t398;
    *(uint8_t*)0x7fff001fedfe = t399;
    *(uint8_t*)0x7fff001fedfd = t400;
    *(uint8_t*)0x7fff001fedfc = t401;
    *(uint8_t*)0x7fff001fedfb = t402;
    *(uint8_t*)0x7fff001fedfa = t403;
    *(uint8_t*)0x7fff001fedf9 = t404;
    *(uint64_t*)0x7fff001fedf8 = v3012;

    // 0x18149fdf1: cmp r9, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x18149fdf7: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t406;
    *(uint8_t*)0x7fff001fee2c = t406;

    // 0x18149fe26: mov ecx, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x18149fe37: cmp r9, rdi
    *(bytes<0>*)<sym> = t408;

    // 0x18149fe42: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t409;
    *(uint32_t*)0x7fff001fed78 = t410;

    // 0x18149fe48: movzx ecx, cl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x18149fe4b: and ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x18149fe4d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t414;
    *(uint8_t*)0x7fff001fed96 = t415;
    *(uint8_t*)0x7fff001fed95 = t416;
    *(uint8_t*)0x7fff001fed94 = t417;
    *(uint8_t*)0x7fff001fed93 = t418;
    *(uint8_t*)0x7fff001fed92 = t419;
    *(uint8_t*)0x7fff001fed91 = t420;
    *(uint64_t*)0x7fff001fed90 = v3263;

    // 0x18149fe5f: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t421;
    *(uint8_t*)0x7fff001fec56 = t422;
    *(uint8_t*)0x7fff001fec55 = t423;
    *(uint8_t*)0x7fff001fec54 = t424;
    *(uint8_t*)0x7fff001fec53 = t425;
    *(uint8_t*)0x7fff001fec52 = t426;
    *(uint8_t*)0x7fff001fec51 = t427;
    *(uint64_t*)0x7fff001fec50 = v3283;

    // 0x18149fe85: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18149fe95: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2815;

    // 0x18149fea0: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149fea3: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v2947;

    // 0x18149feb4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x56;
    *(uint8_t*)0x7fff001fed3e = 0x87;
    *(uint8_t*)0x7fff001fed3d = 0x1e;
    *(uint8_t*)0x7fff001fed3c = 0x57;
    *(uint8_t*)0x7fff001fed3b = 0xed;
    *(uint8_t*)0x7fff001fed3a = 0xc3;
    *(uint8_t*)0x7fff001fed39 = 0x72;
    *(uint64_t*)0x7fff001fed38 = v3416;

    // 0x18149febf: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t428;
    *(uint8_t*)0x7fff001fed1e = t429;
    *(uint8_t*)0x7fff001fed1d = t430;
    *(uint8_t*)0x7fff001fed1c = t431;
    *(uint8_t*)0x7fff001fed1b = t432;
    *(uint8_t*)0x7fff001fed1a = t433;
    *(uint8_t*)0x7fff001fed19 = t434;
    *(uint64_t*)0x7fff001fed18 = v3429;

    // 0x18149feca: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t435;
    *(uint8_t*)0x7fff001fedb6 = t436;
    *(uint8_t*)0x7fff001fedb5 = t437;
    *(uint8_t*)0x7fff001fedb4 = t438;
    *(uint8_t*)0x7fff001fedb3 = t439;
    *(uint8_t*)0x7fff001fedb2 = t440;
    *(uint8_t*)0x7fff001fedb1 = t441;
    *(uint64_t*)0x7fff001fedb0 = v3442;

    // 0x18149fed2: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x7f;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xb6;
    *(uint64_t*)0x7fff001fec58 = v3455;

    // 0x18149fedd: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3468;

    // 0x18149fee8: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3481;

    // 0x18149fef6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t442;
    *(uint8_t*)0x7fff001fec9e = t443;
    *(uint8_t*)0x7fff001fec9d = t444;
    *(uint8_t*)0x7fff001fec9c = t445;
    *(uint8_t*)0x7fff001fec9b = t446;
    *(uint8_t*)0x7fff001fec9a = t447;
    *(uint8_t*)0x7fff001fec99 = t448;
    *(uint64_t*)0x7fff001fec98 = v3494;

    // 0x18149ff04: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v3507;

    // 0x18149ff0f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t456;
    *(uint8_t*)0x7fff001fed8e = t457;
    *(uint8_t*)0x7fff001fed8d = t458;
    *(uint8_t*)0x7fff001fed8c = t459;
    *(uint8_t*)0x7fff001fed8b = t460;
    *(uint8_t*)0x7fff001fed8a = t461;
    *(uint8_t*)0x7fff001fed89 = t462;
    *(uint64_t*)0x7fff001fed88 = v3520;

    // 0x18149ff1d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t463;
    *(uint8_t*)0x7fff001fec96 = t464;
    *(uint8_t*)0x7fff001fec95 = t465;
    *(uint8_t*)0x7fff001fec94 = t466;
    *(uint8_t*)0x7fff001fec93 = t467;
    *(uint8_t*)0x7fff001fec92 = t468;
    *(uint8_t*)0x7fff001fec91 = t469;
    *(uint64_t*)0x7fff001fec90 = v3533;

    // 0x18149ff2b: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t470;
    *(uint8_t*)0x7fff001fec8e = t471;
    *(uint8_t*)0x7fff001fec8d = t472;
    *(uint8_t*)0x7fff001fec8c = t473;
    *(uint8_t*)0x7fff001fec8b = t474;
    *(uint8_t*)0x7fff001fec8a = t475;
    *(uint8_t*)0x7fff001fec89 = t476;
    *(uint64_t*)0x7fff001fec88 = v3546;

    // 0x18149ff39: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3559;

    // 0x18149ff3d: mov ecx, dword ptr [rsi + 0x138]
    *(bytes<0>*)<sym> = t477;

    // 0x18149ff43: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = t378;
    *(uint8_t*)0x7fff001fed72 = t379;
    *(uint8_t*)0x7fff001fed71 = t380;
    *(uint8_t*)0x7fff001fed70 = t478;
    *(uint32_t*)0x7fff001fed70 = v3572;

    // 0x18149ff57: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3584;

    // 0x18149ff65: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3597;

    // 0x18149ff73: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3610;

    // 0x18149ff81: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xae;
    *(uint8_t*)0x7fff001fec7e = 0x6a;
    *(uint8_t*)0x7fff001fec7d = 0x7;
    *(uint8_t*)0x7fff001fec7c = 0xd9;
    *(uint8_t*)0x7fff001fec7b = 0xc3;
    *(uint8_t*)0x7fff001fec7a = 0xc7;
    *(uint8_t*)0x7fff001fec79 = 0xf6;
    *(uint64_t*)0x7fff001fec78 = v3623;

    // 0x18149ff88: mov qword ptr [rax + r15], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2815;

    // 0x18149ffe2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = v3735;

    // 0x1814a0013: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t486;
    *(uint8_t*)0x7fff001fedee = t487;
    *(uint8_t*)0x7fff001feded = t488;
    *(uint8_t*)0x7fff001fedec = t489;
    *(uint8_t*)0x7fff001fedeb = t490;
    *(uint8_t*)0x7fff001fedea = t491;
    *(uint8_t*)0x7fff001fede9 = t492;
    *(uint64_t*)0x7fff001fede8 = v3797;

    // 0x1814a0020: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t493;
    *(uint8_t*)0x7fff001feda6 = t494;
    *(uint8_t*)0x7fff001feda5 = t495;
    *(uint8_t*)0x7fff001feda4 = t496;
    *(uint8_t*)0x7fff001feda3 = t497;
    *(uint8_t*)0x7fff001feda2 = t498;
    *(uint8_t*)0x7fff001feda1 = t499;
    *(uint64_t*)0x7fff001feda0 = v3820;

    // 0x1814a004d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3787;

    // 0x1814a006b: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t500;
    *(uint8_t*)0x7fff001fecae = t501;
    *(uint8_t*)0x7fff001fecad = t502;
    *(uint8_t*)0x7fff001fecac = t503;
    *(uint8_t*)0x7fff001fecab = t504;
    *(uint8_t*)0x7fff001fecaa = t505;
    *(uint8_t*)0x7fff001feca9 = t506;
    *(uint64_t*)0x7fff001feca8 = v3912;

    // 0x1814a0083: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3941;

    // 0x1814a0094: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t507;
    *(uint8_t*)0x7fff001fed56 = t508;
    *(uint8_t*)0x7fff001fed55 = t509;
    *(uint8_t*)0x7fff001fed54 = t510;
    *(uint8_t*)0x7fff001fed53 = t511;
    *(uint8_t*)0x7fff001fed52 = t512;
    *(uint8_t*)0x7fff001fed51 = t513;
    *(uint64_t*)0x7fff001fed50 = v3958;

    // 0x1814a00ae: mov edx, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1814a00b0: and edx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1814a00b2: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = t516;
    *(uint8_t*)0x7fff001fed82 = t517;
    *(uint8_t*)0x7fff001fed81 = t518;
    *(uint8_t*)0x7fff001fed80 = t519;
    *(uint32_t*)0x7fff001fed80 = v3996;

    // 0x1814a00be: lea r15d, [rcx + r10]
    *(bytes<0>*)<sym> = t520;

    // 0x1814a00c2: and r15d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1814a00cb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t522;
    *(uint8_t*)0x7fff001fed5e = t523;
    *(uint8_t*)0x7fff001fed5d = t524;
    *(uint8_t*)0x7fff001fed5c = t525;
    *(uint8_t*)0x7fff001fed5b = t526;
    *(uint8_t*)0x7fff001fed5a = t527;
    *(uint8_t*)0x7fff001fed59 = t528;
    *(uint64_t*)0x7fff001fed58 = v3582;

    // 0x1814a00d6: mov ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1814a00d8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t530;
    *(uint8_t*)0x7fff001fed46 = t531;
    *(uint8_t*)0x7fff001fed45 = t532;
    *(uint8_t*)0x7fff001fed44 = t533;
    *(uint8_t*)0x7fff001fed43 = t534;
    *(uint8_t*)0x7fff001fed42 = t535;
    *(uint8_t*)0x7fff001fed41 = t536;
    *(uint64_t*)0x7fff001fed40 = v4039;

    // 0x1814a00df: and ecx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x1814a00e1: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = t538;
    *(uint8_t*)0x7fff001fed7e = t539;
    *(uint8_t*)0x7fff001fed7d = t540;
    *(uint8_t*)0x7fff001fed7c = t541;
    *(uint32_t*)0x7fff001fed7c = v4060;

    // 0x1814a00e9: cmp r15d, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x1814a00ef: add edx, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1814a0101: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t544;

    // 0x1814a010a: and eax, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x1814a0122: add eax, esi
    *(bytes<0>*)<sym> = t546;

    // 0x1814a0127: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t547;
    *(uint8_t*)0x7fff001feca6 = t548;
    *(uint8_t*)0x7fff001feca5 = t549;
    *(uint8_t*)0x7fff001feca4 = t550;
    *(uint8_t*)0x7fff001feca3 = t551;
    *(uint8_t*)0x7fff001feca2 = t552;
    *(uint8_t*)0x7fff001feca1 = t553;
    *(uint64_t*)0x7fff001feca0 = v4117;

    // 0x1814a0150: cmp r9, rax
    *(bytes<0>*)<sym> = 0x91fb23b38b972eb3;

    // 0x1814a0163: cmp r9, rax
    *(bytes<0>*)<sym> = 0x91fb23b38b972eb4;

    // 0x1814a016c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4261;

    // 0x1814a0174: mov qword ptr [r8 + r11], rax
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4274;

    // 0x1814a01a6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t554;
    *(uint8_t*)0x7fff001fedd6 = t555;
    *(uint8_t*)0x7fff001fedd5 = t556;
    *(uint8_t*)0x7fff001fedd4 = t557;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v4324;

    // 0x1814a01d9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t561;
    *(uint8_t*)0x7fff001fedde = t562;
    *(uint8_t*)0x7fff001feddd = t563;
    *(uint8_t*)0x7fff001feddc = t564;
    *(uint8_t*)0x7fff001feddb = t565;
    *(uint8_t*)0x7fff001fedda = t566;
    *(uint8_t*)0x7fff001fedd9 = t567;
    *(uint64_t*)0x7fff001fedd8 = v4374;

    // 0x1814a01e4: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4401;

    // 0x1814a0205: lea r11d, [rbx + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x1814a020e: and r11d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1814a0213: cmp r11d, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x1814a0220: add ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1814a022e: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t572;

    // 0x1814a0238: and esi, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1814a024d: add esi, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x1814a0271: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t575;
    *(uint8_t*)0x7fff001fecc6 = t576;
    *(uint8_t*)0x7fff001fecc5 = t577;
    *(uint8_t*)0x7fff001fecc4 = t578;
    *(uint8_t*)0x7fff001fecc3 = t579;
    *(uint8_t*)0x7fff001fecc2 = t580;
    *(uint8_t*)0x7fff001fecc1 = t581;
    *(uint64_t*)0x7fff001fecc0 = v4593;

    // 0x1814a02a6: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x63;
    *(uint8_t*)0x7fff001fed16 = 0x43;
    *(uint8_t*)0x7fff001fed15 = 0xc6;
    *(uint8_t*)0x7fff001fed14 = 0x7;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xf8;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v4650;

    // 0x1814a02ba: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4670;

    // 0x1814a02d2: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v4719;

    // 0x1814a0304: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t582;
    *(uint8_t*)0x7fff001fecb6 = t583;
    *(uint8_t*)0x7fff001fecb5 = t584;
    *(uint8_t*)0x7fff001fecb4 = t585;
    *(uint8_t*)0x7fff001fecb3 = t586;
    *(uint8_t*)0x7fff001fecb2 = t587;
    *(uint8_t*)0x7fff001fecb1 = t588;
    *(uint64_t*)0x7fff001fecb0 = v4779;

    // 0x1814a0342: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t589;
    *(uint8_t*)0x7fff001feda6 = t590;
    *(uint8_t*)0x7fff001feda5 = t591;
    *(uint8_t*)0x7fff001feda4 = t592;
    *(uint8_t*)0x7fff001feda3 = t593;
    *(uint8_t*)0x7fff001feda2 = t594;
    *(uint8_t*)0x7fff001feda1 = t595;
    *(uint64_t*)0x7fff001feda0 = v4849;

    // 0x1814a03ac: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4975;

    // 0x1814a03d8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5010;

    // 0x1814a03ff: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb1e5b9775c9f8ed6;

    // 0x1814a0406: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5073;

    // 0x1814a0411: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5086;

    // 0x1814a0453: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x41de1bef7fa9d024;

    // 0x1814a0459: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5174;

    // 0x1814a0463: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1814a04ab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5b672f340c6ca475;

    // 0x1814a04b2: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5291;

    // 0x1814a04bf: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1814a04f8: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint64_t*)0x50 = v4922;

    // 0x1814a0506: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xb4;
    *(uint8_t*)0x7fff001fecd6 = 0x96;
    *(uint8_t*)0x7fff001fecd5 = 0x46;
    *(uint8_t*)0x7fff001fecd4 = 0x92;
    *(uint8_t*)0x7fff001fecd3 = 0xba;
    *(uint8_t*)0x7fff001fecd2 = 0x15;
    *(uint8_t*)0x7fff001fecd1 = 0x9d;
    *(uint64_t*)0x7fff001fecd0 = v5381;

    // 0x1814a0528: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5429;

    // 0x1814a0636: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5741;

    // 0x1814a0676: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t596;
    *(uint8_t*)0x7fff001fecf6 = t597;
    *(uint8_t*)0x7fff001fecf5 = t598;
    *(uint8_t*)0x7fff001fecf4 = t599;
    *(uint8_t*)0x7fff001fecf3 = t600;
    *(uint8_t*)0x7fff001fecf2 = t601;
    *(uint8_t*)0x7fff001fecf1 = t602;
    *(uint64_t*)0x7fff001fecf0 = v5825;

    // 0x1814a06ee: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5973;

    // 0x1814a06f9: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x4a;
    *(uint8_t*)0x7fff001fed6e = 0x71;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0xd2;
    *(uint8_t*)0x7fff001fed6b = 0xad;
    *(uint8_t*)0x7fff001fed6a = 0xf5;
    *(uint8_t*)0x7fff001fed69 = 0x50;
    *(uint64_t*)0x7fff001fed68 = v5722;

    // 0x1814a0724: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6046;

    // 0x1814a0739: cmp rbx, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x1814a073c: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t604;
    *(uint8_t*)0x7fff001fee2e = t604;

    // 0x1814a0773: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x77 = t605;
    *(uint8_t*)0x76 = t606;
    *(uint8_t*)0x75 = t607;
    *(uint8_t*)0x74 = t608;
    *(uint8_t*)0x73 = t609;
    *(uint8_t*)0x72 = t610;
    *(uint8_t*)0x71 = t611;
    *(uint64_t*)0x70 = v5453;

    // 0x1814a078b: cmp r15, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x1814a078e: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t613;
    *(uint8_t*)0x7fff001fee2f = t613;

    // 0x1814a07c5: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint8_t*)0x68 = 0x0;
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint128_t*)0x60 = 0x0;

    // 0x1814a07d8: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7f = t614;
    *(uint8_t*)0x7e = t615;
    *(uint8_t*)0x7d = t616;
    *(uint8_t*)0x7c = t617;
    *(uint8_t*)0x7b = t618;
    *(uint8_t*)0x7a = t619;
    *(uint8_t*)0x79 = t620;
    *(uint64_t*)0x78 = v6236;

    // 0x1814a07f0: cmp r15, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x1814a0826: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t622;
    *(uint8_t*)0x7fff001fedc6 = t623;
    *(uint8_t*)0x7fff001fedc5 = t624;
    *(uint8_t*)0x7fff001fedc4 = t625;
    *(uint8_t*)0x7fff001fedc3 = t626;
    *(uint8_t*)0x7fff001fedc2 = t627;
    *(uint8_t*)0x7fff001fedc1 = t628;
    *(uint64_t*)0x7fff001fedc0 = v6334;

    // 0x1814a0861: mov eax, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x1814a086e: movzx eax, al
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x1814a0882: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t632;
    *(uint8_t*)0x7fff001fedd6 = t633;
    *(uint8_t*)0x7fff001fedd5 = t634;
    *(uint8_t*)0x7fff001fedd4 = t635;
    *(uint8_t*)0x7fff001fedd3 = t636;
    *(uint8_t*)0x7fff001fedd2 = t637;
    *(uint8_t*)0x7fff001fedd1 = t638;
    *(uint64_t*)0x7fff001fedd0 = v6462;

    // 0x1814a08b2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6460;

    // 0x1814a08be: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t639;
    *(uint8_t*)0x7fff001fedbe = t640;
    *(uint8_t*)0x7fff001fedbd = t641;
    *(uint8_t*)0x7fff001fedbc = t642;
    *(uint8_t*)0x7fff001fedbb = t643;
    *(uint8_t*)0x7fff001fedba = t644;
    *(uint8_t*)0x7fff001fedb9 = t645;
    *(uint64_t*)0x7fff001fedb8 = v6545;

    // 0x1814a0905: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6616;

    // 0x1814a0910: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6641;

    // 0x1814a0929: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x23;
    *(uint8_t*)0x7fff001fedb6 = 0x20;
    *(uint8_t*)0x7fff001fedb5 = 0xfa;
    *(uint8_t*)0x7fff001fedb4 = 0x94;
    *(uint8_t*)0x7fff001fedb3 = 0xb0;
    *(uint8_t*)0x7fff001fedb2 = 0xa5;
    *(uint8_t*)0x7fff001fedb1 = 0x5b;
    *(uint64_t*)0x7fff001fedb0 = v6686;

    // 0x1814a0933: movzx ecx, dil
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1814a0937: or ecx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x1814a0950: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6733;

    // 0x1814a0987: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6800;

    // 0x1814a098e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6819;

    // 0x1814a0a10: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6949;

    // 0x1814a0b0b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t649;
    *(uint8_t*)0x7fff001fed8e = t650;
    *(uint8_t*)0x7fff001fed8d = t651;
    *(uint8_t*)0x7fff001fed8c = t652;
    *(uint8_t*)0x7fff001fed8b = t653;
    *(uint8_t*)0x7fff001fed8a = t654;
    *(uint8_t*)0x7fff001fed89 = t655;
    *(uint64_t*)0x7fff001fed88 = v7269;

    // 0x1814a0b4d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7333;

    // 0x1814a0bba: mov qword ptr [r13 + rax], rdx
    *(uint8_t*)0x87 = 0x0;
    *(uint8_t*)0x86 = 0x0;
    *(uint8_t*)0x85 = 0x60;
    *(uint8_t*)0x84 = 0x0;
    *(uint8_t*)0x83 = 0x0;
    *(uint8_t*)0x82 = 0x0;
    *(uint8_t*)0x81 = 0x4;
    *(uint64_t*)0x80 = v7420;

    // 0x1814a0bc9: mov eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t410;

    // 0x1814a0bd2: movzx eax, al
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x1814a0bd5: mov edx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t390;

    // 0x1814a0bdb: and edx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1814a0bfd: or edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t659;

    // 0x1814a0c68: lea r9d, [rax + 0xf8]
    *(bytes<0>*)<sym> = t660;

    // 0x1814a0c74: and r9d, eax
    *(bytes<0>*)<sym> = t661;

    // 0x1814a0c77: cmp r9d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t662;

    // 0x1814a0c85: adc r15d, 0
    *(bytes<0>*)<sym> = t663;

    // 0x1814a0ca1: mov dword ptr [rsi + r13], r12d
    *(uint8_t*)0x4b = t378;
    *(uint8_t*)0x4a = t379;
    *(uint8_t*)0x49 = t380;
    *(uint8_t*)0x48 = t478;
    *(uint32_t*)0x48 = v3572;

    // 0x1814a0ca5: and eax, r15d
    *(bytes<0>*)<sym> = t664;

    // 0x1814a0caf: cmp eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t665;

    // 0x1814a0cc0: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v7700;

    // 0x1814a0cc8: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v7713;

    // 0x1814a0cd1: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x23;
    *(uint8_t*)0x7fff001fee7e = 0x20;
    *(uint8_t*)0x7fff001fee7d = 0xfa;
    *(uint8_t*)0x7fff001fee7c = 0x94;
    *(uint8_t*)0x7fff001fee7b = 0xb0;
    *(uint8_t*)0x7fff001fee7a = 0xa5;
    *(uint8_t*)0x7fff001fee79 = 0x5b;
    *(uint64_t*)0x7fff001fee78 = v7726;

    // 0x1814a0cdd: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v7739;

    // 0x1814a0ce6: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7752;

    // 0x1814a0ceb: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t680;
    *(uint8_t*)0x7fff001feebe = t681;
    *(uint8_t*)0x7fff001feebd = t682;
    *(uint8_t*)0x7fff001feebc = t683;
    *(uint8_t*)0x7fff001feebb = t684;
    *(uint8_t*)0x7fff001feeba = t685;
    *(uint8_t*)0x7fff001feeb9 = t686;
    *(uint64_t*)0x7fff001feeb8 = v7033;

    // 0x1814a0cf0: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t687;
    *(uint8_t*)0x7fff001feec6 = t688;
    *(uint8_t*)0x7fff001feec5 = t689;
    *(uint8_t*)0x7fff001feec4 = t690;
    *(uint8_t*)0x7fff001feec3 = t691;
    *(uint8_t*)0x7fff001feec2 = t692;
    *(uint8_t*)0x7fff001feec1 = t693;
    *(uint64_t*)0x7fff001feec0 = v7153;

    // 0x1814a0cff: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t694;
    *(uint8_t*)0x7fff001feefe = t695;
    *(uint8_t*)0x7fff001feefd = t696;
    *(uint8_t*)0x7fff001feefc = t697;
    *(uint8_t*)0x7fff001feefb = t698;
    *(uint8_t*)0x7fff001feefa = t699;
    *(uint8_t*)0x7fff001feef9 = t700;
    *(uint64_t*)0x7fff001feef8 = v7787;

    // 0x1814a0d0b: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v7800;

    // 0x1814a0d13: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t701;
    *(uint8_t*)0x7fff001fef36 = t702;
    *(uint8_t*)0x7fff001fef35 = t703;
    *(uint8_t*)0x7fff001fef34 = t704;
    *(uint8_t*)0x7fff001fef33 = t705;
    *(uint8_t*)0x7fff001fef32 = t706;
    *(uint8_t*)0x7fff001fef31 = t707;
    *(uint64_t*)0x7fff001fef30 = v7366;

    // 0x1814a0d1b: mov qword ptr [r12 + 0x180], r14
    *(uint8_t*)0x7fff001fefc7 = t708;
    *(uint8_t*)0x7fff001fefc6 = t709;
    *(uint8_t*)0x7fff001fefc5 = t710;
    *(uint8_t*)0x7fff001fefc4 = t711;
    *(uint8_t*)0x7fff001fefc3 = t712;
    *(uint8_t*)0x7fff001fefc2 = t713;
    *(uint8_t*)0x7fff001fefc1 = t714;
    *(uint64_t*)0x7fff001fefc0 = v7551;

    // 0x1814a0d23: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t715;
    *(uint8_t*)0x7fff001fefce = t716;
    *(uint8_t*)0x7fff001fefcd = t717;
    *(uint8_t*)0x7fff001fefcc = t718;
    *(uint8_t*)0x7fff001fefcb = t719;
    *(uint8_t*)0x7fff001fefca = t720;
    *(uint8_t*)0x7fff001fefc9 = t721;
    *(uint64_t*)0x7fff001fefc8 = v7559;

    // 0x1814a0d2b: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7579;

    // 0x1814a0d4b: movzx eax, ax
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x1814a0d96: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v7977;

    // 0x1814a0e3a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v8150;

    // 0x1814a0e4c: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v8171;

    // 0x1803eacf0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1803eacf5;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t745;

    // 0x1803eacfd: call 0x180142512
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x1803ead02;

    // 0x180142512: push r15
    *(uint8_t*)0x7fff001feff7 = t746;
    *(uint8_t*)0x7fff001feff6 = t747;
    *(uint8_t*)0x7fff001feff5 = t748;
    *(uint8_t*)0x7fff001feff4 = t749;
    *(uint8_t*)0x7fff001feff3 = t750;
    *(uint8_t*)0x7fff001feff2 = t751;
    *(uint8_t*)0x7fff001feff1 = t752;
    *(uint64_t*)0x7fff001feff0 = v8442;

    // 0x180142514: push r14
    *(uint8_t*)0x7fff001fefef = t753;
    *(uint8_t*)0x7fff001fefee = t754;
    *(uint8_t*)0x7fff001fefed = t755;
    *(uint8_t*)0x7fff001fefec = t756;
    *(uint8_t*)0x7fff001fefeb = t757;
    *(uint8_t*)0x7fff001fefea = t758;
    *(uint8_t*)0x7fff001fefe9 = t759;
    *(uint64_t*)0x7fff001fefe8 = v8446;

    // 0x180142516: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8456;

    // 0x180142518: push rsi
    *(uint8_t*)0x7fff001fefdf = t760;
    *(uint8_t*)0x7fff001fefde = t761;
    *(uint8_t*)0x7fff001fefdd = t762;
    *(uint8_t*)0x7fff001fefdc = t763;
    *(uint8_t*)0x7fff001fefdb = t764;
    *(uint8_t*)0x7fff001fefda = t765;
    *(uint8_t*)0x7fff001fefd9 = t766;
    *(uint64_t*)0x7fff001fefd8 = v8462;

    // 0x180142519: push rdi
    *(uint8_t*)0x7fff001fefd7 = t767;
    *(uint8_t*)0x7fff001fefd6 = t768;
    *(uint8_t*)0x7fff001fefd5 = t769;
    *(uint8_t*)0x7fff001fefd4 = t770;
    *(uint8_t*)0x7fff001fefd3 = t771;
    *(uint8_t*)0x7fff001fefd2 = t772;
    *(uint8_t*)0x7fff001fefd1 = t773;
    *(uint64_t*)0x7fff001fefd0 = v8420;

    // 0x18014251a: push rbx
    *(uint8_t*)0x7fff001fefcf = t774;
    *(uint8_t*)0x7fff001fefce = t775;
    *(uint8_t*)0x7fff001fefcd = t776;
    *(uint8_t*)0x7fff001fefcc = t777;
    *(uint8_t*)0x7fff001fefcb = t778;
    *(uint8_t*)0x7fff001fefca = t779;
    *(uint8_t*)0x7fff001fefc9 = t780;
    *(uint64_t*)0x7fff001fefc8 = v8454;

    // 0x180142582: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1801425c7: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0x25;
    *(uint64_t*)0x7fff001fef98 = 0x1801425ca;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001fef97 = t781;
    *(uint8_t*)0x7fff001fef96 = t782;
    *(uint8_t*)0x7fff001fef95 = t783;
    *(uint8_t*)0x7fff001fef94 = t784;
    *(uint8_t*)0x7fff001fef93 = t785;
    *(uint8_t*)0x7fff001fef92 = t786;
    *(uint8_t*)0x7fff001fef91 = t787;
    *(uint64_t*)0x7fff001fef90 = v8585;

    // 0x18000570c: push rdi
    *(uint64_t*)0x7fff001fef88 = v8683;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v8728;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xfffffffffffff081;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef97 = t746;
    *(uint8_t*)0x7fff001fef96 = t747;
    *(uint8_t*)0x7fff001fef95 = t748;
    *(uint8_t*)0x7fff001fef94 = t749;
    *(uint8_t*)0x7fff001fef93 = t750;
    *(uint8_t*)0x7fff001fef92 = t751;
    *(uint8_t*)0x7fff001fef91 = t752;
    *(uint64_t*)0x7fff001fef90 = v8442;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef8f = 0x23;
    *(uint8_t*)0x7fff001fef8e = 0x20;
    *(uint8_t*)0x7fff001fef8d = 0xfa;
    *(uint8_t*)0x7fff001fef8c = 0x94;
    *(uint8_t*)0x7fff001fef8b = 0xb0;
    *(uint8_t*)0x7fff001fef8a = 0xa5;
    *(uint8_t*)0x7fff001fef89 = 0x5b;
    *(uint64_t*)0x7fff001fef88 = v8581;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef87 = 0x9e;
    *(uint8_t*)0x7fff001fef86 = 0xd1;
    *(uint8_t*)0x7fff001fef85 = 0x80;
    *(uint8_t*)0x7fff001fef84 = 0x29;
    *(uint8_t*)0x7fff001fef83 = 0xf7;
    *(uint8_t*)0x7fff001fef82 = 0xea;
    *(uint8_t*)0x7fff001fef81 = 0xcd;
    *(uint64_t*)0x7fff001fef80 = v8631;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef7f = t788;
    *(uint8_t*)0x7fff001fef7e = t789;
    *(uint8_t*)0x7fff001fef7d = t790;
    *(uint8_t*)0x7fff001fef7c = t791;
    *(uint8_t*)0x7fff001fef7b = t792;
    *(uint8_t*)0x7fff001fef7a = t793;
    *(uint8_t*)0x7fff001fef79 = t794;
    *(uint64_t*)0x7fff001fef78 = v8910;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v8907;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef6f = t795;
    *(uint8_t*)0x7fff001fef6e = t796;
    *(uint8_t*)0x7fff001fef6d = t797;
    *(uint8_t*)0x7fff001fef6c = t798;
    *(uint8_t*)0x7fff001fef6b = t799;
    *(uint8_t*)0x7fff001fef6a = t800;
    *(uint8_t*)0x7fff001fef69 = t801;
    *(uint64_t*)0x7fff001fef68 = v8583;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x18;
    *(uint8_t*)0x7fff001fef39 = 0x5b;
    *(uint64_t*)0x7fff001fef38 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8994;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9065;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = 0x5f;
    *(uint8_t*)0x7fff001fef26 = 0x80;
    *(uint8_t*)0x7fff001fef25 = 0xd0;
    *(uint8_t*)0x7fff001fef24 = 0x93;
    *(uint8_t*)0x7fff001fef23 = 0xcf;
    *(uint8_t*)0x7fff001fef22 = 0x5c;
    *(uint8_t*)0x7fff001fef21 = 0x13;
    *(uint64_t*)0x7fff001fef20 = v8996;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
