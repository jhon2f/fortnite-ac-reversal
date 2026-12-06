# Devirtualized pseudocode — chain driver_1403bec6e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bec6e` |
| seed | `0x300d779484bbb9dc` |
| insns_emulated | `3665` |
| expected_insns | `1221` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba338b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1133 |
| raw mem_writes | 6164 |
| stmts after lifting | 2616 |
| constant-only writes before fold | 1452 |
| constant-only writes after fold  | 1452 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 797 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.27 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x0
   rdx = 0x7fff001ff070
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba338ba
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3244)
    t2 = (v3249 ^ v3247)
    t3 = (v3253 * v3247)
    t4 = (v3264 >> 0x3c)
    t5 = (v3288 >> 0x2)
    t6 = zext<?>(v3299)
    t7 = (v3292 >> (zext<64>(extract<7:0>(v3266)) & 0x3f))
    t8 = (v3302 ^ v3260)
    t9 = (v3309 * v3247)
   t10 = (v3322 ^ v3320)
   t11 = (v3326 * v3320)
   t12 = (v3337 >> 0x3c)
   t13 = (v3346 >> 0x2)
   t14 = zext<?>(v3361)
   t15 = (v3354 >> (zext<64>(extract<7:0>(v3339)) & 0x3f))
   t16 = (v3364 ^ v3333)
   t17 = (v3371 * v3320)
   t18 = (v3316 ^ v3378)
   t19 = (v3414 ^ v3405)
   t20 = concat(0x0, ((v3428 == 1) ? 0x1 : 0x0))
   t21 = (v3445 ^ v3443)
   t22 = (v3460 * v3443)
   t23 = (v3471 >> 0x3c)
   t24 = (v3480 >> 0x2)
   t25 = zext<?>(v3491)
   t26 = (v3484 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
   t27 = (v3494 ^ v3467)
   t28 = (v3729 * v3443)
   t29 = (v3736 ^ v3412)
   t30 = (v3758 ^ v3751)
   t31 = concat(0x0, ((v3772 == 1) ? 0x1 : 0x0))
   t32 = (v3447 ^ v3787)
   t33 = (v3789 * v3787)
   t34 = (v3800 >> 0x3c)
   t35 = (v3809 >> 0x2)
   t36 = zext<?>(v3822)
   t37 = (v3815 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
   t38 = zext<?>(v3832)
   t39 = (v3825 ^ v3796)
   t40 = (v3840 * v3787)
   t41 = (v3847 ^ v3412)
   t42 = (v3858 ^ v3851)
   t43 = concat(0x0, ((v3865 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3882)
   t45 = (v3236 * v3883)
   t46 = (v3901 + v3386)
   t47 = concat(0x0, ((v4380 == 0) ? 0x1 : 0x0))
   t48 = (v4395 * v3979)
   t49 = (v4424 + v4402)
   t50 = (v5121 ^ v5117)
   t51 = (v5123 * v5117)
   t52 = (v5134 >> 0x3c)
   t53 = (v5160 >> 0x20)
   t54 = zext<?>(v5171)
   t55 = (v5164 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
   t56 = (v5174 ^ v5130)
   t57 = (v5181 * v5117)
   t58 = (v5194 ^ v5192)
   t59 = (v5196 * v5192)
   t60 = (v5207 >> 0x3c)
   t61 = (v5216 >> 0x20)
   t62 = zext<?>(v5227)
   t63 = (v5220 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
   t64 = (v5230 ^ v5203)
   t65 = (v5248 ^ v5246)
   t66 = (v5250 * v5246)
   t67 = (v5261 >> 0x3c)
   t68 = (v5270 >> 0x20)
   t69 = zext<?>(v5281)
   t70 = (v5274 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
   t71 = (v5244 * v5192)
   t72 = (v5284 ^ v5257)
   t73 = (v5295 * v5246)
   t74 = (v5302 ^ v5188)
   t75 = (v5315 ^ v5313)
   t76 = (v5317 * v5313)
   t77 = (v5328 >> 0x3c)
   t78 = (v5337 >> 0x20)
   t79 = zext<?>(v5348)
   t80 = (v5341 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t81 = (v5358 ^ v5306)
   t82 = (v5351 ^ v5324)
   t83 = (v5367 * v5313)
   t84 = (v5374 ^ v5188)
   t85 = (v5385 ^ v5378)
   t86 = (v5417 ^ v5188)
   t87 = (v5437 + v5419)
   t88 = (v5387 | v5360)
   t89 = concat(0x0, ((v5459 == 1) ? 0x1 : 0x0))
   t90 = (v5465 ^ v5463)
   t91 = (v5467 * v5463)
   t92 = (v5478 >> 0x3c)
   t93 = (v5487 >> 0x20)
   t94 = zext<?>(v5500)
   t95 = (v5493 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
   t96 = (v5503 ^ v5489)
   t97 = (v5510 * v5463)
   t98 = (v5517 ^ v5188)
   t99 = concat(0x0, ((v5536 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5542)
  t101 = (v5439 * v5550)
  t102 = (v5809 - v5783)
  t103 = concat(extract<63:8>(v5550), 0x0)
  t104 = (v6025 - v6017)
  t105 = (v6035 + v6027)
  t106 = (v6049 - v6017)
  t107 = (v6433 ^ v6431)
  t108 = (v6435 * v6431)
  t109 = (v6446 >> 0x3c)
  t110 = (v6455 >> 0x2)
  t111 = zext<?>(v6468)
  t112 = (v6461 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t113 = (v6471 ^ v6457)
  t114 = (v6478 * v6431)
  t115 = (v6485 ^ v3412)
  t116 = (v6496 - v6017)
  t117 = (v6522 + v6514)
  t118 = (v6682 - v6017)
  t119 = (v6704 + v6665)
  t120 = (v6744 + v6736)
  t121 = (v6017 + v3512)
  t122 = (v6786 + v6778)
  t123 = (v6819 * v6821)
  t124 = (v6821 - v6827)
  t125 = zext<?>(v6873)
  t126 = zext<?>(v6878)
  t127 = zext<?>(v6886)
  t128 = zext<?>(v6895)
  t129 = zext<?>(v6900)
  t130 = (v6909 >> 0x1d)
  t131 = (v6918 >> 0x1d)
  t132 = zext<?>(v6929)
  t133 = (v6823 - v6858)
  t134 = zext<?>(v6953)
  t135 = zext<?>(v6956)
  t136 = zext<?>(v6964)
  t137 = zext<?>(v6972)
  t138 = (v6980 >> 0x1e)
  t139 = zext<?>(v6989)
  t140 = zext<?>(v6992)
  t141 = (v6920 >> 0x1e)
  t142 = zext<?>(v7007)
  t143 = concat(0x0, (((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7050)
  t146 = zext<?>(v7061)
  t147 = zext<?>(v7069)
  t148 = zext<?>(v7078)
  t149 = zext<?>(v7087)
  t150 = (v7079 << 0x1e)
  t151 = (v6973 | v7095)
  t152 = (v7111 >> 0x3b)
  t153 = (v6871 >> 0x3b)
  t154 = zext<?>(v7129)
  t155 = (v7137 >> 0x3c)
  t156 = (v7120 >> 0x3c)
  t157 = concat(extract<63:8>(v6993), (((~(v7155) & ~(v7159)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7163)
  t159 = concat(extract<63:8>(v7164), ((v7177 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0) & ((v7177 == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, (((((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0) & ((v7177 == 1) ? 0x1 : 0x0)) | (((~(v7155) & ~(v7159)) == 1) ? 0x1 : 0x0)))
  t162 = concat(extract<63:8>(v7109), (((~(v7197) & ~(v7201)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7222)
  t164 = zext<?>(v7231)
  t165 = concat(extract<63:8>(v7232), ((v7245 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, (((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)) | (((~(v7197) & ~(v7201)) == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, ((((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)) | (((~(v7197) & ~(v7201)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7129)))
  t169 = concat(extract<63:8>(v7146), (extract<7:0>(v7146) + extract<7:0>(v7139)))
  t170 = concat(extract<63:8>(v7146), ((extract<7:0>(v7146) + extract<7:0>(v7139)) + (((((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0) & ((v7177 == 1) ? 0x1 : 0x0)) | (((~(v7155) & ~(v7159)) == 1) ? 0x1 : 0x0))))
  t171 = concat(extract<63:8>(v7146), (((extract<7:0>(v7146) + extract<7:0>(v7139)) + (((((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0) & ((v7177 == 1) ? 0x1 : 0x0)) | (((~(v7155) & ~(v7159)) == 1) ? 0x1 : 0x0))) - ((((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)) | (((~(v7197) & ~(v7201)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7129))))
  t172 = (v7295 & v7102)
  t173 = zext<?>(v7305)
  t174 = (v7306 << 0x3c)
  t175 = (v7297 | v7308)
  t176 = (v7340 - v7324)
  t177 = (v7388 & 0xffffffffffffff00)
  t178 = (v7397 | v7390)
  t179 = (v7408 * v7399)
  t180 = (v7414 * v7410)
  t181 = (v7416 + v7399)
  t182 = (v7386 - v7399)
  t183 = (v7436 * v7410)
  t184 = (v7438 + v7428)
  t185 = concat(extract<63:8>(v7499), 0x1)
  t186 = concat(0x0, (((v4380 == 0) ? 0x1 : 0x0) & 0x1))
  t187 = concat(0x0, ((((v4380 == 0) ? 0x1 : 0x0) & 0x1) | 0x1))
  t188 = zext<?>(v7579)
  t189 = (v7593 - v7315)
  t190 = (v7595 * v7586)
  t191 = (v7603 + v7315)
  t192 = concat(extract<63:8>(v7580), 0x0)
  t193 = (v7675 * v7406)
  t194 = (v7681 * v7677)
  t195 = (v7687 * v7677)
  t196 = (v7683 + v7673)
  t197 = (v7689 - v7673)
  t198 = (v7830 - v7832)
  t199 = (v7828 + v7870)
  t200 = (v7913 - v7915)
  t201 = -(v7949)
  t202 = (v7951 - v3512)
  t203 = (v7941 + v7970)
  t204 = (v8008 * v7406)
  t205 = (v8016 + v8012)
  t206 = (v8049 + v8041)
  t207 = (v8103 * v8010)
  t208 = (v7878 - v8105)
  t209 = (v8145 - v8105)
  t210 = (v7905 - v8105)
  t211 = (v7735 + v7758)
  t212 = (v8388 - v8381)
  t213 = (v8398 + v8390)
  t214 = (v8416 + v8410)
  t215 = (v8452 * v8454)
  t216 = (v7860 + v8105)
  t217 = (v8579 + v8571)
  t218 = (v8620 + v8612)
  t219 = (v8630 - v7931)
  t220 = (v8632 + v6665)
  t221 = (v8672 + v8670)
  t222 = (v7931 + v8682)
  t223 = (v8708 + v8700)
  t224 = (v8776 + v8784)
  t225 = (v8800 + v8792)
  t226 = (v8814 + v8784)
  t227 = (v8456 + v3590)
  t228 = (v8874 + v6800)
  t229 = (v8890 + v8882)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = zext<?>(v2479)
  t315 = extract<31:0>(v3266)
  t316 = extract<31:0>(v3339)
  t317 = extract<63:56>(v3423)
  t318 = extract<55:48>(v3423)
  t319 = extract<47:40>(v3423)
  t320 = extract<39:32>(v3423)
  t321 = extract<31:24>(v3423)
  t322 = extract<23:16>(v3423)
  t323 = extract<15:8>(v3423)
  t324 = extract<63:56>(v3324)
  t325 = extract<55:48>(v3324)
  t326 = extract<47:40>(v3324)
  t327 = extract<39:32>(v3324)
  t328 = extract<31:24>(v3244)
  t329 = extract<23:16>(v3244)
  t330 = extract<15:8>(v3244)
  t331 = extract<31:0>(v3473)
  t332 = extract<63:56>(v3525)
  t333 = extract<55:48>(v3525)
  t334 = extract<47:40>(v3525)
  t335 = extract<39:32>(v3525)
  t336 = extract<31:24>(v3525)
  t337 = extract<23:16>(v3525)
  t338 = extract<15:8>(v3525)
  t339 = extract<63:56>(v3538)
  t340 = extract<55:48>(v3538)
  t341 = extract<47:40>(v3538)
  t342 = extract<39:32>(v3538)
  t343 = extract<31:24>(v3538)
  t344 = extract<23:16>(v3538)
  t345 = extract<15:8>(v3538)
  t346 = extract<63:56>(v3564)
  t347 = extract<55:48>(v3564)
  t348 = extract<47:40>(v3564)
  t349 = extract<39:32>(v3564)
  t350 = extract<31:24>(v3564)
  t351 = extract<23:16>(v3564)
  t352 = extract<15:8>(v3564)
  t353 = extract<63:56>(v3577)
  t354 = extract<55:48>(v3577)
  t355 = extract<47:40>(v3577)
  t356 = extract<39:32>(v3577)
  t357 = extract<31:24>(v3577)
  t358 = extract<23:16>(v3577)
  t359 = extract<15:8>(v3577)
  t360 = extract<63:56>(v3603)
  t361 = extract<55:48>(v3603)
  t362 = extract<47:40>(v3603)
  t363 = extract<39:32>(v3603)
  t364 = extract<31:24>(v3603)
  t365 = extract<23:16>(v3603)
  t366 = extract<15:8>(v3603)
  t367 = extract<63:56>(v3629)
  t368 = extract<55:48>(v3629)
  t369 = extract<47:40>(v3629)
  t370 = extract<39:32>(v3629)
  t371 = extract<31:24>(v3629)
  t372 = extract<23:16>(v3629)
  t373 = extract<15:8>(v3629)
  t374 = extract<63:56>(v3655)
  t375 = extract<55:48>(v3655)
  t376 = extract<47:40>(v3655)
  t377 = extract<39:32>(v3655)
  t378 = extract<31:24>(v3655)
  t379 = extract<23:16>(v3655)
  t380 = extract<15:8>(v3655)
  t381 = extract<63:56>(v3668)
  t382 = extract<55:48>(v3668)
  t383 = extract<47:40>(v3668)
  t384 = extract<39:32>(v3668)
  t385 = extract<31:24>(v3668)
  t386 = extract<23:16>(v3668)
  t387 = extract<15:8>(v3668)
  t388 = extract<63:56>(v3412)
  t389 = extract<55:48>(v3412)
  t390 = extract<47:40>(v3412)
  t391 = extract<39:32>(v3412)
  t392 = extract<31:24>(v3412)
  t393 = extract<23:16>(v3412)
  t394 = extract<15:8>(v3412)
  t395 = extract<63:56>(v3767)
  t396 = extract<55:48>(v3767)
  t397 = extract<47:40>(v3767)
  t398 = extract<39:32>(v3767)
  t399 = extract<31:24>(v3767)
  t400 = extract<23:16>(v3767)
  t401 = extract<15:8>(v3767)
  t402 = extract<31:0>(v3802)
  t403 = (extract<31:0>(v3785) & extract<31:0>(v3441))
  t404 = extract<63:56>(v3860)
  t405 = extract<55:48>(v3860)
  t406 = extract<47:40>(v3860)
  t407 = extract<39:32>(v3860)
  t408 = extract<31:24>(v3860)
  t409 = extract<23:16>(v3860)
  t410 = extract<15:8>(v3860)
  t411 = (extract<31:0>(v3880) & v3832)
  t412 = extract<63:56>(v3883)
  t413 = extract<55:48>(v3883)
  t414 = extract<47:40>(v3883)
  t415 = extract<39:32>(v3883)
  t416 = extract<31:24>(v3882)
  t417 = extract<23:16>(v3882)
  t418 = extract<15:8>(v3882)
  t419 = extract<63:56>((v3767 | v3987))
  t420 = extract<55:48>((v3767 | v3987))
  t421 = extract<47:40>((v3767 | v3987))
  t422 = extract<39:32>((v3767 | v3987))
  t423 = extract<31:24>((v3767 | v3987))
  t424 = extract<23:16>((v3767 | v3987))
  t425 = extract<15:8>((v3767 | v3987))
  t426 = (v3767 | v3987)
  t427 = extract<63:56>(((v3767 | v3987) | v4364))
  t428 = extract<55:48>(((v3767 | v3987) | v4364))
  t429 = extract<47:40>(((v3767 | v3987) | v4364))
  t430 = extract<39:32>(((v3767 | v3987) | v4364))
  t431 = extract<31:24>(((v3767 | v3987) | v4364))
  t432 = extract<23:16>(((v3767 | v3987) | v4364))
  t433 = extract<15:8>(((v3767 | v3987) | v4364))
  t434 = ((v3767 | v3987) | v4364)
  t435 = extract<31:0>(v5136)
  t436 = extract<31:0>(v5209)
  t437 = extract<31:0>(v5263)
  t438 = extract<31:0>(v5330)
  t439 = extract<63:56>(v5419)
  t440 = extract<55:48>(v5419)
  t441 = extract<47:40>(v5419)
  t442 = extract<39:32>(v5419)
  t443 = extract<31:24>(v5419)
  t444 = extract<23:16>(v5419)
  t445 = extract<15:8>(v5419)
  t446 = extract<31:0>(v5480)
  t447 = (v5521 - v5528)
  t448 = (extract<31:0>(v5540) & extract<31:0>(v5461))
  t449 = extract<63:56>(v5543)
  t450 = extract<55:48>(v5543)
  t451 = extract<47:40>(v5543)
  t452 = extract<39:32>(v5543)
  t453 = extract<31:24>(v5542)
  t454 = extract<23:16>(v5542)
  t455 = extract<15:8>(v5542)
  t456 = extract<31:0>(v6448)
  t457 = extract<63:56>(v6665)
  t458 = extract<55:48>(v6665)
  t459 = extract<47:40>(v6665)
  t460 = extract<39:32>(v6665)
  t461 = extract<31:24>(v6665)
  t462 = extract<23:16>(v6665)
  t463 = extract<15:8>(v6665)
  t464 = extract<63:56>(v6800)
  t465 = extract<55:48>(v6800)
  t466 = extract<47:40>(v6800)
  t467 = extract<39:32>(v6800)
  t468 = extract<31:24>(v6800)
  t469 = extract<23:16>(v6800)
  t470 = extract<15:8>(v6800)
  t471 = extract<63:56>(v6850)
  t472 = extract<55:48>(v6850)
  t473 = extract<47:40>(v6850)
  t474 = extract<39:32>(v6850)
  t475 = extract<31:24>(v6850)
  t476 = extract<23:16>(v6850)
  t477 = extract<15:8>(v6850)
  t478 = extract<31:0>(v6871)
  t479 = (v6873 & extract<31:0>(v6876))
  t480 = (v6878 + v6878)
  t481 = extract<31:0>((v6871 + v6876))
  t482 = (v6895 - v6886)
  t483 = (extract<31:0>(v6911) & extract<31:0>(v6922))
  t484 = (v6953 & 0x3fffffff)
  t485 = (v6895 & 0x3fffffff)
  t486 = (v6900 & 0x3fffffff)
  t487 = extract<31:0>(v6982)
  t488 = (v6989 & 0x3fffffff)
  t489 = (extract<31:0>(v6982) + extract<31:0>(v7000))
  t490 = (v6956 - v6964)
  t491 = (v6972 - v6964)
  t492 = (v7007 + extract<31:0>(v7031))
  t493 = (v7050 & 0x3fffffff)
  t494 = (v7050 - v6929)
  t495 = (v7069 - extract<31:0>(v7048))
  t496 = (0x3fffffff & v7078)
  t497 = (extract<31:0>(v7122) & extract<31:0>(v7113))
  t498 = (v6992 - v7061)
  t499 = (extract<31:0>(v7000) + extract<31:0>(v7031))
  t500 = (v7163 & 0x3fffffff)
  t501 = (v7087 - v7061)
  t502 = (v6929 + extract<31:0>(v7048))
  t503 = -(v7222)
  t504 = (v7231 & 0x3fffffff)
  t505 = (((extract<7:0>(v7146) + extract<7:0>(v7139)) + (((((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0) & ((v7177 == 1) ? 0x1 : 0x0)) | (((~(v7155) & ~(v7159)) == 1) ? 0x1 : 0x0))) - ((((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)) | (((~(v7197) & ~(v7201)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7129)))
  t506 = zext<?>(v7304)
  t507 = extract<63:56>(v7525)
  t508 = extract<55:48>(v7525)
  t509 = extract<47:40>(v7525)
  t510 = extract<39:32>(v7525)
  t511 = extract<31:24>(v7525)
  t512 = extract<23:16>(v7525)
  t513 = extract<15:8>(v7525)
  t514 = extract<63:56>(v7378)
  t515 = extract<55:48>(v7378)
  t516 = extract<47:40>(v7378)
  t517 = extract<39:32>(v7378)
  t518 = extract<31:24>(v7378)
  t519 = extract<23:16>(v7378)
  t520 = extract<15:8>(v7378)
  t521 = extract<63:56>(v7499)
  t522 = extract<55:48>(v7499)
  t523 = extract<47:40>(v7499)
  t524 = extract<39:32>(v7499)
  t525 = extract<31:24>(v7499)
  t526 = extract<23:16>(v7499)
  t527 = extract<15:8>(v7499)
  t528 = ((((v4380 == 0) ? 0x1 : 0x0) & 0x1) | 0x1)
  t529 = zext<?>(v7578)
  t530 = extract<63:56>(v7607)
  t531 = extract<55:48>(v7607)
  t532 = extract<47:40>(v7607)
  t533 = extract<39:32>(v7607)
  t534 = extract<31:24>(v7607)
  t535 = extract<23:16>(v7607)
  t536 = extract<15:8>(v7607)
  t537 = extract<63:56>(v7739)
  t538 = extract<55:48>(v7739)
  t539 = extract<47:40>(v7739)
  t540 = extract<39:32>(v7739)
  t541 = extract<31:24>(v7739)
  t542 = extract<23:16>(v7739)
  t543 = extract<15:8>(v7739)
  t544 = extract<63:56>(v7886)
  t545 = extract<55:48>(v7886)
  t546 = extract<47:40>(v7886)
  t547 = extract<39:32>(v7886)
  t548 = extract<31:24>(v7886)
  t549 = extract<23:16>(v7886)
  t550 = extract<15:8>(v7886)
  t551 = extract<63:56>(v7951)
  t552 = extract<55:48>(v7951)
  t553 = extract<47:40>(v7951)
  t554 = extract<39:32>(v7951)
  t555 = extract<31:24>(v7951)
  t556 = extract<23:16>(v7951)
  t557 = extract<15:8>(v7951)
  t558 = extract<63:56>(v8105)
  t559 = extract<55:48>(v8105)
  t560 = extract<47:40>(v8105)
  t561 = extract<39:32>(v8105)
  t562 = extract<31:24>(v8105)
  t563 = extract<23:16>(v8105)
  t564 = extract<15:8>(v8105)
  t565 = extract<63:56>(v8255)
  t566 = extract<55:48>(v8255)
  t567 = extract<47:40>(v8255)
  t568 = extract<39:32>(v8255)
  t569 = extract<31:24>(v8255)
  t570 = extract<23:16>(v8255)
  t571 = extract<15:8>(v8255)
  t572 = extract<63:56>(v8424)
  t573 = extract<55:48>(v8424)
  t574 = extract<47:40>(v8424)
  t575 = extract<39:32>(v8424)
  t576 = extract<31:24>(v8424)
  t577 = extract<23:16>(v8424)
  t578 = extract<15:8>(v8424)
  t579 = extract<63:56>(v8589)
  t580 = extract<55:48>(v8589)
  t581 = extract<47:40>(v8589)
  t582 = extract<39:32>(v8589)
  t583 = extract<31:24>(v8589)
  t584 = extract<23:16>(v8589)
  t585 = extract<15:8>(v8589)
  t586 = extract<63:56>(v8724)
  t587 = extract<55:48>(v8724)
  t588 = extract<47:40>(v8724)
  t589 = extract<39:32>(v8724)
  t590 = extract<31:24>(v8724)
  t591 = extract<23:16>(v8724)
  t592 = extract<15:8>(v8724)
  t593 = extract<7:0>(v8958)
  t594 = (0x2 * extract<7:0>(v8958))
  t595 = (0x3 * extract<7:0>(v8958))
  t596 = (0x4 * extract<7:0>(v8958))
  t597 = (0x5 * extract<7:0>(v8958))
  t598 = (0x6 * extract<7:0>(v8958))
  t599 = (0x7 * extract<7:0>(v8958))
  t600 = (0x8 * extract<7:0>(v8958))
  t601 = (0x9 * extract<7:0>(v8958))
  t602 = (0xa * extract<7:0>(v8958))
  t603 = (0xb * extract<7:0>(v8958))
  t604 = (0xc * extract<7:0>(v8958))
  t605 = (0xd * extract<7:0>(v8958))
  t606 = (0xe * extract<7:0>(v8958))
  t607 = (0xf * extract<7:0>(v8958))
  t608 = (0x10 * extract<7:0>(v8958))
  t609 = (0x11 * extract<7:0>(v8958))
  t610 = (0x12 * extract<7:0>(v8958))
  t611 = (0x13 * extract<7:0>(v8958))
  t612 = (0x14 * extract<7:0>(v8958))
  t613 = (0x15 * extract<7:0>(v8958))
  t614 = (0x16 * extract<7:0>(v8958))
  t615 = (0x17 * extract<7:0>(v8958))
  t616 = (0x18 * extract<7:0>(v8958))
  t617 = (0x19 * extract<7:0>(v8958))
  t618 = (0x1a * extract<7:0>(v8958))
  t619 = (0x1b * extract<7:0>(v8958))
  t620 = (0x1c * extract<7:0>(v8958))
  t621 = (0x1d * extract<7:0>(v8958))
  t622 = (0x1e * extract<7:0>(v8958))
  t623 = (0x1f * extract<7:0>(v8958))
  t624 = (0x20 * extract<7:0>(v8958))
  t625 = (0x21 * extract<7:0>(v8958))
  t626 = (0x22 * extract<7:0>(v8958))
  t627 = (0x23 * extract<7:0>(v8958))
  t628 = (0x24 * extract<7:0>(v8958))
  t629 = (0x25 * extract<7:0>(v8958))
  t630 = (0x26 * extract<7:0>(v8958))
  t631 = (0x27 * extract<7:0>(v8958))
  t632 = (0x28 * extract<7:0>(v8958))
  t633 = (0x29 * extract<7:0>(v8958))
  t634 = (0x2a * extract<7:0>(v8958))
  t635 = (0x2b * extract<7:0>(v8958))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419e6f09: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427430b8: mov rbp, rsp
    rbp = v2809;

    // 0x1427430c2: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1427430ca: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x14274310e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142743149: add r13, rcx
    r13 = v2960;

    // 0x142743156: mov rsi, rdi
    rsi = v2904;

    // 0x142743167: mov rax, rsi
    rax = v2991;

    // 0x14274316d: mov rcx, rax
    rcx = v3002;

    // 0x142743177: add rsi, rdx
    rsi = v3003;

    // 0x14274317a: mov rax, rdi
    rax = v2904;

    // 0x142743180: mov rdi, rax
    rdi = v3023;

    // 0x142743187: sub rdi, rax
    rdi = v3032;

    // 0x142743197: add rdx, rdi
    rdx = v3039;

    // 0x1427431a3: add rax, rcx
    rax = v3007;

    // 0x1427431ff: mov rdx, r10
    rdx = v2833;

    // 0x14274320d: mov rcx, r8
    rcx = v2831;

    // 0x142743216: mov r10, r12
    r10 = v2673;

    // 0x142743226: movzx ecx, byte ptr [r10 + 0xf8]
    rcx = t1;

    // 0x142743238: mov rdi, rcx
    rdi = v3245;

    // 0x14274323b: mov r8, rcx
    r8 = v3245;

    // 0x14274323e: xor rdi, rax
    rdi = t2;

    // 0x142743241: imul rdi, rax
    rdi = t3;

    // 0x142743245: mov rsi, rdi
    rsi = v3260;

    // 0x142743248: shr rsi, 0x3c
    rsi = t4;

    // 0x142743252: mov r11, rdi
    r11 = v3260;

    // 0x142743257: shr r11, cl
    r11 = t5;

    // 0x14274325a: mov ecx, esi
    rcx = t6;

    // 0x14274325c: shr r11, cl
    r11 = t7;

    // 0x14274325f: xor r11, rdi
    r11 = t8;

    // 0x142743262: imul r11, rax
    r11 = t9;

    // 0x142743270: mov rdi, r8
    rdi = v3251;

    // 0x142743273: mov r14, r8
    r14 = v3251;

    // 0x142743276: xor rdi, rax
    rdi = t10;

    // 0x142743279: imul rdi, rax
    rdi = t11;

    // 0x14274327d: mov rsi, rdi
    rsi = v3333;

    // 0x142743280: shr rsi, 0x3c
    rsi = t12;

    // 0x142743284: mov r8, rdi
    r8 = v3333;

    // 0x14274328c: shr r8, cl
    r8 = t13;

    // 0x14274328f: mov ecx, esi
    rcx = t14;

    // 0x142743291: shr r8, cl
    r8 = t15;

    // 0x142743294: xor r8, rdi
    r8 = t16;

    // 0x142743297: imul r8, rax
    r8 = t17;

    // 0x14274329b: mov rcx, r15
    rcx = v3212;

    // 0x1427432ac: xor r11, r8
    r11 = t18;

    // 0x1427432af: mov rdi, r8
    rdi = v3378;

    // 0x1427432bf: xor rax, r11
    rax = t19;

    // 0x1427432c9: sete r8b
    r8 = t20;

    // 0x1427432d7: mov rbx, r14
    rbx = v3324;

    // 0x1427432da: mov rax, r14
    rax = v3324;

    // 0x1427432e1: xor rbx, r11
    rbx = t21;

    // 0x1427432e4: imul rbx, r11
    rbx = t22;

    // 0x1427432e8: mov rsi, rbx
    rsi = v3467;

    // 0x1427432eb: shr rsi, 0x3c
    rsi = t23;

    // 0x1427432ef: mov r14, rbx
    r14 = v3467;

    // 0x1427432f4: shr r14, cl
    r14 = t24;

    // 0x1427432f7: mov ecx, esi
    rcx = t25;

    // 0x1427432f9: shr r14, cl
    r14 = t26;

    // 0x142743303: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x14274330d: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x142743318: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x14274332b: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x142743336: mov rcx, qword ptr [r10 + 0x88]
    rcx = v2058;

    // 0x142743341: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x14274334f: mov rcx, qword ptr [r10 + 0x100]
    rcx = v2055;

    // 0x14274336b: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x142743387: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x142743395: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x1427433a0: mov rcx, qword ptr [r10 + 0x198]
    rcx = v2729;

    // 0x1427433ae: mov rcx, qword ptr [r10 + 0x1a0]
    rcx = v2742;

    // 0x1427433d5: xor r14, rbx
    r14 = t27;

    // 0x1427433d8: imul r14, r11
    r14 = t28;

    // 0x1427433e0: xor r14, rdi
    r14 = t29;

    // 0x1427433f0: xor rcx, r14
    rcx = t30;

    // 0x1427433f7: sete r11b
    r11 = t31;

    // 0x142743405: xor rax, rdx
    rax = t32;

    // 0x142743408: imul rax, rdx
    rax = t33;

    // 0x14274340c: mov rsi, rax
    rsi = v3796;

    // 0x14274340f: shr rsi, 0x3c
    rsi = t34;

    // 0x142743413: mov r13, rax
    r13 = v3796;

    // 0x14274341d: shr r13, cl
    r13 = t35;

    // 0x142743420: mov ecx, esi
    rcx = t36;

    // 0x142743422: shr r13, cl
    r13 = t37;

    // 0x142743425: and r11d, r8d
    r11 = t38;

    // 0x142743428: xor r13, rax
    r13 = t39;

    // 0x14274342b: imul r13, rdx
    r13 = t40;

    // 0x14274342f: xor r13, rdi
    r13 = t41;

    // 0x14274343c: xor rax, r13
    rax = t42;

    // 0x14274344b: sete al
    rax = t43;

    // 0x14274344e: and eax, r11d
    rax = t44;

    // 0x142743455: imul r12, rax
    r12 = t45;

    // 0x142743459: add r12, qword ptr [rbp - 0x30]
    r12 = t46;

    // 0x142743477: mov rax, qword ptr [rbp - 0x68]
    rax = v2833;

    // 0x14274347e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2919;

    // 0x1427434b6: mov rax, qword ptr [rbp - 0x90]
    rax = v3423;

    // 0x1427434cb: mov r8, rcx
    r8 = v3919;

    // 0x1427434ce: mov r11, rcx
    r11 = v3919;

    // 0x1427434d1: xor r8, rdi
    r8 = v4005;

    // 0x1427434d8: mov rsi, r8
    rsi = v4018;

    // 0x1427434df: mov rax, r8
    rax = v4018;

    // 0x1427434fd: mov r9, r11
    r9 = v4009;

    // 0x142743500: xor r9, rdx
    r9 = v4060;

    // 0x142743507: mov rsi, r9
    rsi = v4071;

    // 0x14274350e: mov r8, r9
    r8 = v4071;

    // 0x14274352f: mov rdx, r8
    rdx = v4115;

    // 0x14274354f: mov r8, r11
    r8 = v4009;

    // 0x142743556: xor r8, rax
    r8 = v4151;

    // 0x14274355d: mov rsi, r8
    rsi = v4173;

    // 0x142743564: mov r9, r8
    r9 = v4173;

    // 0x1427435ad: mov rdi, r11
    rdi = v4009;

    // 0x1427435b0: xor rdi, rax
    rdi = v4265;

    // 0x1427435b7: mov rsi, rdi
    rsi = v4276;

    // 0x1427435be: mov r8, rdi
    r8 = v4276;

    // 0x1427435f8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3860;

    // 0x142743603: setne cl
    rcx = t47;

    // 0x14274360d: or rax, rcx
    rax = v4382;

    // 0x142743610: imul rax, r13
    rax = t48;

    // 0x142743617: sub r10, rbx
    r10 = v4406;

    // 0x142743627: add rcx, rax
    rcx = t49;

    // 0x14274362e: add r14, rbx
    r14 = v4440;

    // 0x142743636: add r14, rcx
    r14 = v4448;

    // 0x142743645: mov rsi, qword ptr [rbp - 8]
    rsi = v3079;

    // 0x14274366b: mov rax, rsi
    rax = v4481;

    // 0x142743672: mov rdi, rsi
    rdi = v4481;

    // 0x142743675: mov r14, rsi
    r14 = v4481;

    // 0x1427436b9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3098;

    // 0x1427436c2: mov r8, r14
    r8 = v4547;

    // 0x14274374c: mov rax, qword ptr [rbp - 0x38]
    rax = v3098;

    // 0x142743750: mov r14, qword ptr [rbp - 8]
    r14 = v3079;

    // 0x142743760: mov r15, qword ptr [rbp - 0x68]
    r15 = v2833;

    // 0x142743775: mov r14, rax
    r14 = v4927;

    // 0x1427437ba: btr r10, 0x3f
    r10 = v4880;

    // 0x1427437cc: mov r12, r15
    r12 = v4912;

    // 0x1427437dc: mov rbx, r10
    rbx = v5060;

    // 0x1427437fd: mov r13, qword ptr [rbp - 0x88]
    r13 = v3564;

    // 0x142743804: mov r8, r13
    r8 = v5119;

    // 0x142743807: xor r8, rdi
    r8 = t50;

    // 0x14274380a: imul r8, rdi
    r8 = t51;

    // 0x14274380e: mov rdx, r8
    rdx = v5130;

    // 0x142743811: shr rdx, 0x3c
    rdx = t52;

    // 0x14274381c: mov rsi, r8
    rsi = v5130;

    // 0x142743821: shr rsi, cl
    rsi = t53;

    // 0x142743824: mov ecx, edx
    rcx = t54;

    // 0x142743826: shr rsi, cl
    rsi = t55;

    // 0x142743829: xor rsi, r8
    rsi = t56;

    // 0x14274382c: imul rsi, rdi
    rsi = t57;

    // 0x14274383a: mov r8, r13
    r8 = v5119;

    // 0x14274383d: xor r8, rdi
    r8 = t58;

    // 0x142743840: imul r8, rdi
    r8 = t59;

    // 0x142743844: mov rdx, r8
    rdx = v5203;

    // 0x142743847: shr rdx, 0x3c
    rdx = t60;

    // 0x14274384b: mov r9, r8
    r9 = v5203;

    // 0x142743850: shr r9, cl
    r9 = t61;

    // 0x142743853: mov ecx, edx
    rcx = t62;

    // 0x142743855: shr r9, cl
    r9 = t63;

    // 0x142743858: xor r9, r8
    r9 = t64;

    // 0x14274385b: mov r11, r9
    r11 = v5237;

    // 0x142743868: mov r10, r13
    r10 = v5119;

    // 0x14274386b: xor r10, r9
    r10 = t65;

    // 0x14274386e: imul r10, r9
    r10 = t66;

    // 0x142743872: mov rdx, r10
    rdx = v5257;

    // 0x142743875: shr rdx, 0x3c
    rdx = t67;

    // 0x142743879: mov r8, r10
    r8 = v5257;

    // 0x14274387e: shr r8, cl
    r8 = t68;

    // 0x142743881: mov ecx, edx
    rcx = t69;

    // 0x142743883: shr r8, cl
    r8 = t70;

    // 0x142743886: imul r11, rdi
    r11 = t71;

    // 0x14274388a: xor r8, r10
    r8 = t72;

    // 0x14274388d: imul r8, r9
    r8 = t73;

    // 0x142743891: xor r8, rsi
    r8 = t74;

    // 0x14274389e: mov r9, r13
    r9 = v5119;

    // 0x1427438a1: xor r9, rdi
    r9 = t75;

    // 0x1427438a4: imul r9, rdi
    r9 = t76;

    // 0x1427438a8: mov rdx, r9
    rdx = v5324;

    // 0x1427438ab: shr rdx, 0x3c
    rdx = t77;

    // 0x1427438af: mov r10, r9
    r10 = v5324;

    // 0x1427438b4: shr r10, cl
    r10 = t78;

    // 0x1427438b7: mov ecx, edx
    rcx = t79;

    // 0x1427438b9: shr r10, cl
    r10 = t80;

    // 0x1427438c6: xor rcx, r8
    rcx = t81;

    // 0x1427438c9: xor r10, r9
    r10 = t82;

    // 0x1427438cc: imul r10, rdi
    r10 = t83;

    // 0x1427438d0: xor r10, rsi
    r10 = t84;

    // 0x1427438dd: xor rdx, r10
    rdx = t85;

    // 0x1427438e5: add r14, rbx
    r14 = v5094;

    // 0x1427438ef: mov rdi, r11
    rdi = v5291;

    // 0x1427438f2: xor rdi, rsi
    rdi = t86;

    // 0x142743906: add r11, rdi
    r11 = t87;

    // 0x14274390b: or rdx, rcx
    rdx = t88;

    // 0x14274390e: sete dil
    rdi = t89;

    // 0x14274391c: mov rcx, r13
    rcx = v5119;

    // 0x14274391f: xor rcx, r8
    rcx = t90;

    // 0x142743922: imul rcx, r8
    rcx = t91;

    // 0x142743926: mov rdx, rcx
    rdx = v5474;

    // 0x142743929: shr rdx, 0x3c
    rdx = t92;

    // 0x14274392d: mov r9, rcx
    r9 = v5474;

    // 0x142743930: mov r10, rcx
    r10 = v5474;

    // 0x142743935: shr r9, cl
    r9 = t93;

    // 0x142743938: mov ecx, edx
    rcx = t94;

    // 0x14274393a: shr r9, cl
    r9 = t95;

    // 0x14274393d: xor r9, r10
    r9 = t96;

    // 0x142743940: imul r9, r8
    r9 = t97;

    // 0x142743944: xor r9, rsi
    r9 = t98;

    // 0x142743959: sete al
    rax = t99;

    // 0x14274395c: and eax, edi
    rax = t100;

    // 0x14274395e: mov rbx, rax
    rbx = v5543;

    // 0x14274396f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3694;

    // 0x142743973: mov rdi, r9
    rdi = v5565;

    // 0x14274397d: mov rdx, rdi
    rdx = v5576;

    // 0x14274398b: mov r8, rdi
    r8 = v5576;

    // 0x1427439a9: mov rdi, r9
    rdi = v5565;

    // 0x1427439ac: mov r10, r9
    r10 = v5565;

    // 0x1427439b6: mov rdx, rdi
    rdx = v5650;

    // 0x1427439bd: mov r9, rdi
    r9 = v5650;

    // 0x1427439eb: mov r9, r10
    r9 = v5641;

    // 0x1427439ee: mov r13, r10
    r13 = v5641;

    // 0x1427439f8: mov rdx, r9
    rdx = v5723;

    // 0x1427439ff: mov r10, r9
    r10 = v5723;

    // 0x142743a23: imul r11, rbx
    r11 = t101;

    // 0x142743a2a: mov r14, qword ptr [rbp - 0x20]
    r14 = v2891;

    // 0x142743a3f: sub rsi, r11
    rsi = t102;

    // 0x142743a49: sete bl
    rbx = t103;

    // 0x142743a56: mov r9, r13
    r9 = v5714;

    // 0x142743a60: mov rdx, r9
    rdx = v5843;

    // 0x142743a67: mov r10, r9
    r10 = v5843;

    // 0x142743a7b: mov rdx, r14
    rdx = v5789;

    // 0x142743a96: mov r14, rdi
    r14 = v5920;

    // 0x142743aa6: mov r10, r13
    r10 = v5714;

    // 0x142743ab0: mov rdx, r10
    rdx = v5937;

    // 0x142743ab7: mov rbx, r10
    rbx = v5937;

    // 0x142743adc: add rsi, r11
    rsi = v5783;

    // 0x142743adf: mov rax, rbx
    rax = v5999;

    // 0x142743ae2: sub rax, rsi
    rax = t104;

    // 0x142743aef: add r11, rax
    r11 = t105;

    // 0x142743b00: sub r15, rsi
    r15 = t106;

    // 0x142743b03: sub r15, r11
    r15 = v6051;

    // 0x142743b10: mov r13, qword ptr [rbp - 0x70]
    r13 = v3551;

    // 0x142743b14: mov rdx, r13
    rdx = v6069;

    // 0x142743b1e: mov rax, rdx
    rax = v6080;

    // 0x142743b25: mov r8, rdx
    r8 = v6080;

    // 0x142743b44: mov rbx, r13
    rbx = v6069;

    // 0x142743b4e: mov rax, rbx
    rax = v6133;

    // 0x142743b55: mov rdx, rbx
    rdx = v6133;

    // 0x142743b7b: mov r10, r13
    r10 = v6069;

    // 0x142743b85: mov rax, r10
    rax = v6199;

    // 0x142743b8c: mov rbx, r10
    rbx = v6199;

    // 0x142743b97: shr rbx, cl
    rbx = v6216;

    // 0x142743bc5: mov rbx, rax
    rbx = v6272;

    // 0x142743bd9: mov rcx, r13
    rcx = v6069;

    // 0x142743be3: mov rax, rcx
    rax = v6303;

    // 0x142743bea: mov r9, rcx
    r9 = v6303;

    // 0x142743bed: mov r10, rcx
    r10 = v6303;

    // 0x142743c19: mov r14, qword ptr [rbp - 0x28]
    r14 = v3177;

    // 0x142743c2e: mov rax, rbx
    rax = v6279;

    // 0x142743c48: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3324;

    // 0x142743c4c: xor rcx, rdx
    rcx = t107;

    // 0x142743c4f: imul rcx, rdx
    rcx = t108;

    // 0x142743c53: mov rax, rcx
    rax = v6442;

    // 0x142743c56: shr rax, 0x3c
    rax = t109;

    // 0x142743c5a: mov rbx, rcx
    rbx = v6442;

    // 0x142743c5d: mov r9, rcx
    r9 = v6442;

    // 0x142743c63: shr rbx, cl
    rbx = t110;

    // 0x142743c66: mov ecx, eax
    rcx = t111;

    // 0x142743c68: shr rbx, cl
    rbx = t112;

    // 0x142743c6b: xor rbx, r9
    rbx = t113;

    // 0x142743c6e: imul rbx, rdx
    rbx = t114;

    // 0x142743c72: xor rbx, qword ptr [rbp - 0x80]
    rbx = t115;

    // 0x142743c76: mov rax, rbx
    rax = v6489;

    // 0x142743c79: sub rax, rsi
    rax = t116;

    // 0x142743c7c: sub rax, r11
    rax = v6498;

    // 0x142743c7f: sub rax, r15
    rax = v6506;

    // 0x142743c8c: add rdx, rax
    rdx = t117;

    // 0x142743c8f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3883;

    // 0x142743c93: or r10d, ecx
    r10 = t44;

    // 0x142743c99: mov rdi, r10
    rdi = v6541;

    // 0x142743cbf: mov r9, qword ptr [rbp - 0x30]
    r9 = v4009;

    // 0x142743cc3: xor r9, r8
    r9 = v6593;

    // 0x142743cca: mov rax, r9
    rax = v6604;

    // 0x142743cd1: mov r10, r9
    r10 = v6604;

    // 0x142743cf9: mov rax, r10
    rax = v6644;

    // 0x142743d0b: sub rax, rsi
    rax = t118;

    // 0x142743d0e: add rax, rbx
    rax = t119;

    // 0x142743d11: sub rax, r11
    rax = v6712;

    // 0x142743d14: sub rax, r15
    rax = v6720;

    // 0x142743d17: sub rax, rdx
    rax = v6728;

    // 0x142743d24: add rcx, rax
    rcx = t120;

    // 0x142743d27: add rsi, qword ptr [rbp - 0xc8]
    rsi = t121;

    // 0x142743d2e: add rsi, r11
    rsi = v6754;

    // 0x142743d31: add rsi, r15
    rsi = v6762;

    // 0x142743d34: add rsi, rdx
    rsi = v6770;

    // 0x142743d41: add rax, rsi
    rax = t122;

    // 0x142743d48: add rax, rcx
    rax = v6788;

    // 0x142743d59: mov rax, qword ptr [rbp - 0xa0]
    rax = v3525;

    // 0x142743d60: imul r15, rax
    r15 = t123;

    // 0x142743d64: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3603;

    // 0x142743d6b: sub rax, rcx
    rax = t124;

    // 0x142743d6e: mov rdx, qword ptr [rbp - 8]
    rdx = v5970;

    // 0x142743d72: or rdx, qword ptr [rbp - 0x38]
    rdx = v5791;

    // 0x142743d7a: add rdx, rcx
    rdx = v6827;

    // 0x142743d7d: mov rcx, rdx
    rcx = v6850;

    // 0x142743d87: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3655;

    // 0x142743d8e: mov eax, edx
    rax = t125;

    // 0x142743d90: mov r12, qword ptr [rbp - 0x18]
    r12 = v3577;

    // 0x142743d94: and eax, r12d
    rax = t126;

    // 0x142743d97: add eax, eax
    rax = t127;

    // 0x142743d99: lea ebx, [rdx + r12]
    rbx = t128;

    // 0x142743d9d: mov r10d, ebx
    r10 = t128;

    // 0x142743da0: sub ebx, eax
    rbx = t129;

    // 0x142743da2: mov rdi, rdx
    rdi = v6871;

    // 0x142743da5: shr rdi, 0x1d
    rdi = t130;

    // 0x142743da9: mov rax, r12
    rax = v6876;

    // 0x142743dac: mov r9, r12
    r9 = v6876;

    // 0x142743daf: shr rax, 0x1d
    rax = t131;

    // 0x142743db3: and edi, eax
    rdi = t132;

    // 0x142743db5: sub r15, rcx
    r15 = t133;

    // 0x142743db8: mov r12, qword ptr [rbp - 0x20]
    r12 = v6389;

    // 0x142743dc6: mov eax, edx
    rax = t134;

    // 0x142743dc8: and eax, r14d
    rax = t135;

    // 0x142743dcb: and r10d, r14d
    r10 = t136;

    // 0x142743dce: and ebx, r14d
    rbx = t137;

    // 0x142743dd1: mov rcx, rdx
    rcx = v6871;

    // 0x142743dd4: shr rcx, 0x1e
    rcx = t138;

    // 0x142743dd8: mov r13d, ecx
    r13 = t139;

    // 0x142743ddb: and r13d, r14d
    r13 = t140;

    // 0x142743dde: shr r9, 0x1e
    r9 = t141;

    // 0x142743de2: add ecx, r9d
    rcx = t142;

    // 0x142743deb: seta r8b
    r8 = t143;

    // 0x142743df5: seta r11b
    r11 = t144;

    // 0x142743df9: add ecx, r8d
    rcx = t145;

    // 0x142743dfc: mov esi, ecx
    rsi = t145;

    // 0x142743dfe: and esi, r14d
    rsi = t146;

    // 0x142743e01: sub ecx, edi
    rcx = t147;

    // 0x142743e03: sub ecx, r11d
    rcx = t148;

    // 0x142743e06: and r14d, ecx
    r14 = t149;

    // 0x142743e09: shl rcx, 0x1e
    rcx = t150;

    // 0x142743e0d: or rbx, rcx
    rbx = t151;

    // 0x142743e10: mov rax, qword ptr [rbp - 0x18]
    rax = v3577;

    // 0x142743e14: mov rcx, rax
    rcx = v7109;

    // 0x142743e17: shr rcx, 0x3b
    rcx = t152;

    // 0x142743e1b: mov r10, rdx
    r10 = v6871;

    // 0x142743e1e: shr rdx, 0x3b
    rdx = t153;

    // 0x142743e22: and edx, ecx
    rdx = t154;

    // 0x142743e24: mov rcx, rax
    rcx = v7109;

    // 0x142743e27: shr rcx, 0x3c
    rcx = t155;

    // 0x142743e2b: shr r10, 0x3c
    r10 = t156;

    // 0x142743e32: seta r13b
    r13 = t157;

    // 0x142743e36: add r9d, r8d
    r9 = t158;

    // 0x142743e40: sete r9b
    r9 = t159;

    // 0x142743e44: and r8b, r9b
    r8 = t160;

    // 0x142743e47: or r8b, r13b
    r8 = t161;

    // 0x142743e4d: seta al
    rax = t162;

    // 0x142743e5a: mov r14, qword ptr [rbp - 0x120]
    r14 = v4460;

    // 0x142743e61: mov r13, qword ptr [rbp - 0x108]
    r13 = v5398;

    // 0x142743e6c: add edi, r11d
    rdi = t163;

    // 0x142743e6f: neg edi
    rdi = t164;

    // 0x142743e77: sete dil
    rdi = t165;

    // 0x142743e7b: and r11b, dil
    r11 = t166;

    // 0x142743e7e: or r11b, al
    r11 = t167;

    // 0x142743e81: add r11b, dl
    r11 = t168;

    // 0x142743e84: add r10b, cl
    r10 = t169;

    // 0x142743e87: add r10b, r8b
    r10 = t170;

    // 0x142743e8a: sub r10b, r11b
    r10 = t171;

    // 0x142743e97: and rdi, rbx
    rdi = t172;

    // 0x142743e9a: movzx eax, r10b
    rax = t173;

    // 0x142743e9e: shl rax, 0x3c
    rax = t174;

    // 0x142743ea2: or rdi, rax
    rdi = t175;

    // 0x142743ea5: mov rax, qword ptr [rbp - 0xa0]
    rax = v6850;

    // 0x142743eac: add rax, r12
    rax = v7322;

    // 0x142743eaf: sub r15, r12
    r15 = v6937;

    // 0x142743eb2: mov rdx, rdi
    rdx = v7315;

    // 0x142743eb5: sub rdx, rax
    rdx = t176;

    // 0x142743eb8: mov r9, qword ptr [rbp - 0x58]
    r9 = v6541;

    // 0x142743ec0: sub r15, rdx
    r15 = v7332;

    // 0x142743ec3: add rdx, rax
    rdx = v7324;

    // 0x142743ec6: mov r11, qword ptr [rbp - 0x28]
    r11 = v6575;

    // 0x142743ece: add rdx, r15
    rdx = v7364;

    // 0x142743ed1: mov r8, qword ptr [rbp - 0x138]
    r8 = v3538;

    // 0x142743ed8: mov rax, r8
    rax = v7386;

    // 0x142743edb: and rax, 0xffffffffffffff00
    rax = t177;

    // 0x142743ee1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3126;

    // 0x142743ee8: or rsi, rax
    rsi = t178;

    // 0x142743eeb: mov r15, qword ptr [rbp - 0x10]
    r15 = v5543;

    // 0x142743eef: mov rax, r15
    rax = v7406;

    // 0x142743ef2: imul rax, rsi
    rax = t179;

    // 0x142743f00: imul rcx, rax
    rcx = t180;

    // 0x142743f04: add rcx, rsi
    rcx = t181;

    // 0x142743f07: sub r8, rsi
    r8 = t182;

    // 0x142743f14: imul rsi, rax
    rsi = t183;

    // 0x142743f18: add rsi, r8
    rsi = t184;

    // 0x142743f1b: mov r10, r11
    r10 = v7372;

    // 0x142743f1e: or r10, r9
    r10 = v7350;

    // 0x142743f28: mov rax, qword ptr [rbp - 0x38]
    rax = v5791;

    // 0x142743f2c: mov r8, qword ptr [rbp - 0x20]
    r8 = v6389;

    // 0x142743f30: or rax, r8
    rax = v7472;

    // 0x142743f33: or rax, qword ptr [rbp - 8]
    rax = v5970;

    // 0x142743f37: or rax, r10
    rax = v7452;

    // 0x142743f3e: add rax, rcx
    rax = v7420;

    // 0x142743f41: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6360;

    // 0x142743f53: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3232;

    // 0x142743f5a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6800;

    // 0x142743f69: setne al
    rax = t185;

    // 0x142743f6c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4382;

    // 0x142743f73: and cl, al
    rcx = t186;

    // 0x142743f75: or cl, byte ptr [rbp - 0xb8]
    rcx = t187;

    // 0x142743f7b: movzx eax, cl
    rax = t188;

    // 0x142743f7e: mov rcx, rax
    rcx = v7580;

    // 0x142743f81: mov rsi, r11
    rsi = v7372;

    // 0x142743f84: or rcx, r11
    rcx = v7582;

    // 0x142743f87: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3577;

    // 0x142743f8b: sub rdx, rdi
    rdx = t189;

    // 0x142743f8e: imul rdx, rcx
    rdx = t190;

    // 0x142743f92: add rdx, rdi
    rdx = t191;

    // 0x142743f9c: and al, r8b
    rax = t192;

    // 0x142743fae: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2831;

    // 0x142743fba: add rcx, rdx
    rcx = v7644;

    // 0x142743fc4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5060;

    // 0x142743fcb: mov rax, rcx
    rax = v7673;

    // 0x142743fce: imul rax, r15
    rax = t193;

    // 0x142743fdc: imul rsi, rax
    rsi = t194;

    // 0x142743fea: imul rbx, rax
    rbx = t195;

    // 0x142743fee: mov rax, qword ptr [rbp - 0xe8]
    rax = v2904;

    // 0x142743ff5: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3681;

    // 0x142743fff: mov r11, qword ptr [rbp - 0x140]
    r11 = v3707;

    // 0x142744012: add rax, rdi
    rax = v7695;

    // 0x142744023: add rsi, rcx
    rsi = t196;

    // 0x14274402d: sub rbx, rcx
    rbx = t197;

    // 0x14274403a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2861;

    // 0x142744041: or rcx, rax
    rcx = v7775;

    // 0x142744074: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3668;

    // 0x142744078: mov rax, rsi
    rax = v7828;

    // 0x14274407b: mov r9, qword ptr [rbp - 0x60]
    r9 = v3694;

    // 0x14274407f: sub rax, r9
    rax = t198;

    // 0x142744086: add rax, r9
    rax = v7832;

    // 0x1427440aa: add rsi, r13
    rsi = t199;

    // 0x1427440b1: add r13, qword ptr [rbp - 0x30]
    r13 = v7870;

    // 0x1427440bf: mov rax, qword ptr [rbp - 0x90]
    rax = v5419;

    // 0x1427440c6: sub r12, rax
    r12 = t200;

    // 0x1427440c9: mov r11, qword ptr [rbp - 0x38]
    r11 = v5791;

    // 0x1427440d1: add r12, rax
    r12 = v7915;

    // 0x1427440e1: mov rax, r12
    rax = v7931;

    // 0x1427440e4: neg rax
    rax = t201;

    // 0x1427440eb: sub rax, qword ptr [rbp - 0xc8]
    rax = t202;

    // 0x1427440f2: add r14, rax
    r14 = t203;

    // 0x1427440f5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6389;

    // 0x1427440f9: or rcx, rsi
    rcx = v7777;

    // 0x1427440fc: mov rdi, qword ptr [rbp - 8]
    rdi = v5970;

    // 0x142744100: or rcx, rdi
    rcx = v7988;

    // 0x142744111: mov rax, r15
    rax = v7406;

    // 0x142744114: imul rdx, r15
    rdx = t204;

    // 0x142744122: add r15, rdx
    r15 = t205;

    // 0x14274412d: sub rdx, r15
    rdx = v8012;

    // 0x14274413a: add r15, rdx
    r15 = t206;

    // 0x142744145: mov r15, rdi
    r15 = v7995;

    // 0x142744148: or r15, rsi
    r15 = v7986;

    // 0x14274414b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7452;

    // 0x142744152: or rcx, rdi
    rcx = v7997;

    // 0x14274415c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7809;

    // 0x142744160: imul rsi, rax
    rsi = t207;

    // 0x142744168: mov rcx, rax
    rcx = v8010;

    // 0x14274416b: sub r9, rsi
    r9 = t208;

    // 0x142744176: mov rax, qword ptr [rbp - 0x50]
    rax = v7886;

    // 0x14274417a: sub rax, rsi
    rax = t209;

    // 0x14274417d: sub rax, r9
    rax = v8147;

    // 0x142744188: sub r13, rsi
    r13 = t210;

    // 0x14274418b: sub r13, r9
    r13 = v8178;

    // 0x14274418e: sub r13, rax
    r13 = v8186;

    // 0x142744195: or rdi, r15
    rdi = v8076;

    // 0x142744198: add r8, rbx
    r8 = t211;

    // 0x14274419b: add rbx, qword ptr [rbp - 0xe8]
    rbx = v7758;

    // 0x1427441a6: mov rax, qword ptr [rbp - 0xb8]
    rax = v7739;

    // 0x1427441ad: add rax, r8
    rax = v8233;

    // 0x1427441b0: sub rbx, r8
    rbx = v8221;

    // 0x1427441b7: add rbx, rax
    rbx = v8235;

    // 0x1427441ba: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3232;

    // 0x1427441c8: mov rax, qword ptr [rbp - 0x150]
    rax = v3616;

    // 0x1427441ef: add rbx, rax
    rbx = v8276;

    // 0x142744204: sub r8, rax
    r8 = v8304;

    // 0x142744214: add rax, r15
    rax = v8318;

    // 0x14274421b: add rbx, rax
    rbx = v8334;

    // 0x14274421e: sub r15, rax
    r15 = v8290;

    // 0x142744225: add r15, rbx
    r15 = v8338;

    // 0x142744239: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2833;

    // 0x142744240: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3629;

    // 0x142744247: sub rsi, rax
    rsi = t212;

    // 0x142744254: add r8, rsi
    r8 = t213;

    // 0x142744257: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8085;

    // 0x14274425e: imul rcx, r8
    rcx = v8400;

    // 0x14274426f: add r8, rcx
    r8 = t214;

    // 0x142744290: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5543;

    // 0x142744294: imul r8, rbx
    r8 = t215;

    // 0x142744298: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3642;

    // 0x1427442bf: add r15, rsi
    r15 = v8460;

    // 0x1427442c2: sub rcx, rsi
    rcx = v8445;

    // 0x1427442d2: add rbx, rax
    rbx = v8496;

    // 0x1427442d9: add r15, rbx
    r15 = v8512;

    // 0x1427442dc: sub rax, rbx
    rax = v8474;

    // 0x1427442e3: add rax, r15
    rax = v8516;

    // 0x1427442ed: add r10, qword ptr [rbp - 0x18]
    r10 = t216;

    // 0x1427442f1: add r10, qword ptr [rbp - 8]
    r10 = v8555;

    // 0x1427442f5: add r10, qword ptr [rbp - 0x50]
    r10 = v8563;

    // 0x142744303: add rax, r10
    rax = t217;

    // 0x142744306: add rax, r13
    rax = v8581;

    // 0x142744310: mov r10, r9
    r10 = v8263;

    // 0x142744313: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7951;

    // 0x142744317: sub rcx, r14
    rcx = v8610;

    // 0x142744324: add rax, rcx
    rax = t218;

    // 0x142744327: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6682;

    // 0x14274432b: sub rcx, r12
    rcx = t219;

    // 0x14274432e: add rcx, qword ptr [rbp - 0x78]
    rcx = t220;

    // 0x142744332: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6389;

    // 0x14274433a: sub rcx, r14
    rcx = v8640;

    // 0x14274433d: sub rcx, rax
    rcx = v8654;

    // 0x142744340: mov rsi, rcx
    rsi = v8662;

    // 0x14274434d: add rcx, rsi
    rcx = t221;

    // 0x142744350: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3512;

    // 0x142744357: add r12, rsi
    r12 = t222;

    // 0x14274435a: add r12, r14
    r12 = v8684;

    // 0x14274435d: add r12, rax
    r12 = v8692;

    // 0x14274436a: add rax, r12
    rax = t223;

    // 0x14274436d: mov r9, qword ptr [rbp - 0x28]
    r9 = v6575;

    // 0x142744375: add rax, rcx
    rax = v8710;

    // 0x142744378: mov r12, r10
    r12 = v8608;

    // 0x14274439d: mov r10, qword ptr [rbp - 0x60]
    r10 = v8059;

    // 0x1427443a1: sub rdx, r10
    rdx = v8041;

    // 0x1427443ae: lea rcx, [rdx + rax]
    rcx = t224;

    // 0x1427443b6: sub rdx, rcx
    rdx = v8776;

    // 0x1427443c3: add rsi, rdx
    rsi = t225;

    // 0x1427443cb: sub rdx, rsi
    rdx = v8792;

    // 0x1427443ce: add rdx, rax
    rdx = t226;

    // 0x1427443d5: add r8, qword ptr [rbp - 0xd0]
    r8 = t227;

    // 0x1427443dc: add r8, qword ptr [rbp - 0x30]
    r8 = v8834;

    // 0x1427443e0: add r8, r10
    r8 = v8842;

    // 0x1427443e3: add r8, rcx
    r8 = v8850;

    // 0x1427443e6: add r8, rsi
    r8 = v8858;

    // 0x1427443e9: add r8, rdx
    r8 = v8866;

    // 0x1427443ec: add r8, qword ptr [rbp - 0x40]
    r8 = t228;

    // 0x1427443fa: add rax, r8
    rax = t229;

    // 0x142744404: pop rbp
    rbp = v2057;

    // 0x1404641b6: mov rsp, r12
    rsp = v8732;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7378;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7499;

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
    rsi = v7607;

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
    rax = v8255;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8358;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8424;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8536;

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
    rdx = v8589;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404641c6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x1403bec85: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419e6f1a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419e6f28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1419e6f3a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xbd;
    *(uint8_t*)0x7fff001fefe6 = 0x69;
    *(uint8_t*)0x7fff001fefe5 = 0xb1;
    *(uint8_t*)0x7fff001fefe4 = 0x8b;
    *(uint8_t*)0x7fff001fefe3 = 0x68;
    *(uint8_t*)0x7fff001fefe2 = 0x71;
    *(uint8_t*)0x7fff001fefe1 = 0xc0;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1419e6f4c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x4d;
    *(uint8_t*)0x7fff001fefee = 0x9a;
    *(uint8_t*)0x7fff001fefed = 0x54;
    *(uint8_t*)0x7fff001fefec = 0xe0;
    *(uint8_t*)0x7fff001fefeb = 0xcd;
    *(uint8_t*)0x7fff001fefea = 0x57;
    *(uint8_t*)0x7fff001fefe9 = 0xf6;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1419e6f61: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1427430b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427430eb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf0bba4bbd369428b;

    // 0x1427430f1: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v2861;

    // 0x142743104: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf0bba4bbd369428c;

    // 0x14274310a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x142743116: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2904;

    // 0x142743127: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2919;

    // 0x142743145: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x1427431a6: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3079;

    // 0x1427431ad: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3098;

    // 0x1427431be: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3126;

    // 0x1427431d2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa9c4baffa9eabc7;

    // 0x1427431e8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa9c4baffa9eabc8;

    // 0x1427431ee: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3177;

    // 0x142743202: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xd;
    *(uint8_t*)0x7fff001fedce = 0xb1;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0xbc;
    *(uint8_t*)0x7fff001fedcb = 0xac;
    *(uint8_t*)0x7fff001fedca = 0x57;
    *(uint8_t*)0x7fff001fedc9 = 0x33;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x142743226: movzx ecx, byte ptr [r10 + 0xf8]
    *(bytes<0>*)<sym> = t314;

    // 0x14274325a: mov ecx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x14274328f: mov ecx, esi
    *(bytes<0>*)<sym> = t316;

    // 0x1427432a8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3386;

    // 0x1427432c2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t317;
    *(uint8_t*)0x7fff001feda6 = t318;
    *(uint8_t*)0x7fff001feda5 = t319;
    *(uint8_t*)0x7fff001feda4 = t320;
    *(uint8_t*)0x7fff001feda3 = t321;
    *(uint8_t*)0x7fff001feda2 = t322;
    *(uint8_t*)0x7fff001feda1 = t323;
    *(uint64_t*)0x7fff001feda0 = v3423;

    // 0x1427432dd: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t324;
    *(uint8_t*)0x7fff001fedde = t325;
    *(uint8_t*)0x7fff001feddd = t326;
    *(uint8_t*)0x7fff001feddc = t327;
    *(uint8_t*)0x7fff001feddb = t328;
    *(uint8_t*)0x7fff001fedda = t329;
    *(uint8_t*)0x7fff001fedd9 = t330;
    *(uint64_t*)0x7fff001fedd8 = v3324;

    // 0x1427432f7: mov ecx, esi
    *(bytes<0>*)<sym> = t331;

    // 0x1427432fc: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v3232;

    // 0x142743306: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x2c;
    *(uint8_t*)0x7fff001fed6e = 0xae;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x5d;
    *(uint8_t*)0x7fff001fed6b = 0x9c;
    *(uint8_t*)0x7fff001fed6a = 0x44;
    *(uint8_t*)0x7fff001fed69 = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v3512;

    // 0x142743311: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t332;
    *(uint8_t*)0x7fff001fed96 = t333;
    *(uint8_t*)0x7fff001fed95 = t334;
    *(uint8_t*)0x7fff001fed94 = t335;
    *(uint8_t*)0x7fff001fed93 = t336;
    *(uint8_t*)0x7fff001fed92 = t337;
    *(uint8_t*)0x7fff001fed91 = t338;
    *(uint64_t*)0x7fff001fed90 = v3525;

    // 0x14274331c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t339;
    *(uint8_t*)0x7fff001fecfe = t340;
    *(uint8_t*)0x7fff001fecfd = t341;
    *(uint8_t*)0x7fff001fecfc = t342;
    *(uint8_t*)0x7fff001fecfb = t343;
    *(uint8_t*)0x7fff001fecfa = t344;
    *(uint8_t*)0x7fff001fecf9 = t345;
    *(uint64_t*)0x7fff001fecf8 = v3538;

    // 0x142743327: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3551;

    // 0x14274332f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t346;
    *(uint8_t*)0x7fff001fedae = t347;
    *(uint8_t*)0x7fff001fedad = t348;
    *(uint8_t*)0x7fff001fedac = t349;
    *(uint8_t*)0x7fff001fedab = t350;
    *(uint8_t*)0x7fff001fedaa = t351;
    *(uint8_t*)0x7fff001feda9 = t352;
    *(uint64_t*)0x7fff001feda8 = v3564;

    // 0x14274333d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t353;
    *(uint8_t*)0x7fff001fee1e = t354;
    *(uint8_t*)0x7fff001fee1d = t355;
    *(uint8_t*)0x7fff001fee1c = t356;
    *(uint8_t*)0x7fff001fee1b = t357;
    *(uint8_t*)0x7fff001fee1a = t358;
    *(uint8_t*)0x7fff001fee19 = t359;
    *(uint64_t*)0x7fff001fee18 = v3577;

    // 0x142743348: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3590;

    // 0x142743356: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t360;
    *(uint8_t*)0x7fff001fed0e = t361;
    *(uint8_t*)0x7fff001fed0d = t362;
    *(uint8_t*)0x7fff001fed0c = t363;
    *(uint8_t*)0x7fff001fed0b = t364;
    *(uint8_t*)0x7fff001fed0a = t365;
    *(uint8_t*)0x7fff001fed09 = t366;
    *(uint64_t*)0x7fff001fed08 = v3603;

    // 0x142743364: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3616;

    // 0x142743372: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t367;
    *(uint8_t*)0x7fff001fecde = t368;
    *(uint8_t*)0x7fff001fecdd = t369;
    *(uint8_t*)0x7fff001fecdc = t370;
    *(uint8_t*)0x7fff001fecdb = t371;
    *(uint8_t*)0x7fff001fecda = t372;
    *(uint8_t*)0x7fff001fecd9 = t373;
    *(uint64_t*)0x7fff001fecd8 = v3629;

    // 0x142743380: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3642;

    // 0x14274338e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t374;
    *(uint8_t*)0x7fff001fed06 = t375;
    *(uint8_t*)0x7fff001fed05 = t376;
    *(uint8_t*)0x7fff001fed04 = t377;
    *(uint8_t*)0x7fff001fed03 = t378;
    *(uint8_t*)0x7fff001fed02 = t379;
    *(uint8_t*)0x7fff001fed01 = t380;
    *(uint64_t*)0x7fff001fed00 = v3655;

    // 0x14274339c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v3668;

    // 0x1427433a7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x4f;
    *(uint8_t*)0x7fff001fecee = 0x27;
    *(uint8_t*)0x7fff001feced = 0x76;
    *(uint8_t*)0x7fff001fecec = 0x12;
    *(uint8_t*)0x7fff001feceb = 0xb2;
    *(uint8_t*)0x7fff001fecea = 0x7;
    *(uint8_t*)0x7fff001fece9 = 0x40;
    *(uint64_t*)0x7fff001fece8 = v3681;

    // 0x1427433b5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3694;

    // 0x1427433c0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xcd;
    *(uint8_t*)0x7fff001fecf2 = 0x57;
    *(uint8_t*)0x7fff001fecf1 = 0xf6;
    *(uint64_t*)0x7fff001fecf0 = v3707;

    // 0x1427433d1: mov dword ptr [rcx + r13], r9d
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x1;
    *(uint32_t*)0x7fff001ff034 = 0x1;

    // 0x1427433dc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t388;
    *(uint8_t*)0x7fff001fedb6 = t389;
    *(uint8_t*)0x7fff001fedb5 = t390;
    *(uint8_t*)0x7fff001fedb4 = t391;
    *(uint8_t*)0x7fff001fedb3 = t392;
    *(uint8_t*)0x7fff001fedb2 = t393;
    *(uint8_t*)0x7fff001fedb1 = t394;
    *(uint64_t*)0x7fff001fedb0 = v3412;

    // 0x1427433f3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint64_t*)0x7fff001fee20 = v3767;

    // 0x142743420: mov ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x142743425: and r11d, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x14274343f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v3860;

    // 0x14274344e: and eax, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x142743451: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t412;
    *(uint8_t*)0x7fff001fedbe = t413;
    *(uint8_t*)0x7fff001fedbd = t414;
    *(uint8_t*)0x7fff001fedbc = t415;
    *(uint8_t*)0x7fff001fedbb = t416;
    *(uint8_t*)0x7fff001fedba = t417;
    *(uint8_t*)0x7fff001fedb9 = t418;
    *(uint64_t*)0x7fff001fedb8 = v3883;

    // 0x1427434bd: or qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
    *(uint64_t*)0x7fff001fee20 = t426;

    // 0x14274353e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x14845f524a31ec03;

    // 0x142743552: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4009;

    // 0x14274357c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x5e;
    *(uint8_t*)0x7fff001fed1e = 0xae;
    *(uint8_t*)0x7fff001fed1d = 0x66;
    *(uint8_t*)0x7fff001fed1c = 0x65;
    *(uint8_t*)0x7fff001fed1b = 0xe6;
    *(uint8_t*)0x7fff001fed1a = 0x96;
    *(uint8_t*)0x7fff001fed19 = 0x56;
    *(uint64_t*)0x7fff001fed18 = v4130;

    // 0x14274358d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6be1648c5113ccf0;

    // 0x14274359d: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1427435e0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5fad7a92edb5e3eb;

    // 0x1427435eb: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1427435ff: or qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
    *(uint64_t*)0x7fff001fee20 = t434;

    // 0x142743606: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4382;

    // 0x142743639: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xcc;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x3;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0x94;
    *(uint8_t*)0x7fff001fed12 = 0x75;
    *(uint8_t*)0x7fff001fed11 = 0xd0;
    *(uint64_t*)0x7fff001fed10 = v4460;

    // 0x142743684: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274368d: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142743699: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1427436e0: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427436f2: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142743703: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142743714: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142743778: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142743784: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274379a: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427437a7: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427437df: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x98;
    *(uint8_t*)0x7fff001fed26 = 0x31;
    *(uint8_t*)0x7fff001fed25 = 0xca;
    *(uint8_t*)0x7fff001fed24 = 0xe2;
    *(uint8_t*)0x7fff001fed23 = 0x7b;
    *(uint8_t*)0x7fff001fed22 = 0xa3;
    *(uint8_t*)0x7fff001fed21 = 0x26;
    *(uint64_t*)0x7fff001fed20 = v5060;

    // 0x142743824: mov ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x142743853: mov ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x142743881: mov ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x1427438b7: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1427438e8: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x98;
    *(uint8_t*)0x7fff001fed2e = 0x31;
    *(uint8_t*)0x7fff001fed2d = 0xca;
    *(uint8_t*)0x7fff001fed2c = 0xe2;
    *(uint8_t*)0x7fff001fed2b = 0x7b;
    *(uint8_t*)0x7fff001fed2a = 0xa3;
    *(uint8_t*)0x7fff001fed29 = 0x26;
    *(uint64_t*)0x7fff001fed28 = v5398;

    // 0x1427438f5: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t439;
    *(uint8_t*)0x7fff001feda6 = t440;
    *(uint8_t*)0x7fff001feda5 = t441;
    *(uint8_t*)0x7fff001feda4 = t442;
    *(uint8_t*)0x7fff001feda3 = t443;
    *(uint8_t*)0x7fff001feda2 = t444;
    *(uint8_t*)0x7fff001feda1 = t445;
    *(uint64_t*)0x7fff001feda0 = v5419;

    // 0x142743938: mov ecx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x142743951: cmp r9, rax
    *(bytes<0>*)<sym> = t447;

    // 0x14274395c: and eax, edi
    *(bytes<0>*)<sym> = t448;

    // 0x142743961: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v5543;

    // 0x142743a31: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5791;

    // 0x142743a8f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd6d1400b56d96bb;

    // 0x142743ac7: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v5970;

    // 0x142743ad5: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0x80;
    *(uint8_t*)0x7fff001fedac = 0x34;
    *(uint8_t*)0x7fff001fedab = 0x8;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0x47;
    *(uint64_t*)0x7fff001feda8 = v5999;

    // 0x142743ba7: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x84;
    *(uint8_t*)0x7fff001fed36 = 0xfe;
    *(uint8_t*)0x7fff001fed35 = 0xd5;
    *(uint8_t*)0x7fff001fed34 = 0x36;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0x18;
    *(uint8_t*)0x7fff001fed31 = 0x31;
    *(uint64_t*)0x7fff001fed30 = v6234;

    // 0x142743bc8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x78;
    *(uint8_t*)0x7fff001fed3e = 0xad;
    *(uint8_t*)0x7fff001fed3d = 0x13;
    *(uint8_t*)0x7fff001fed3c = 0xc5;
    *(uint8_t*)0x7fff001fed3b = 0x6;
    *(uint8_t*)0x7fff001fed3a = 0x92;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v6272;

    // 0x142743c15: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x45;
    *(uint8_t*)0x7fff001fedc6 = 0x3b;
    *(uint8_t*)0x7fff001fedc5 = 0x4b;
    *(uint8_t*)0x7fff001fedc4 = 0xd3;
    *(uint8_t*)0x7fff001fedc3 = 0x17;
    *(uint8_t*)0x7fff001fedc2 = 0x1b;
    *(uint8_t*)0x7fff001fedc1 = 0x6d;
    *(uint64_t*)0x7fff001fedc0 = v6360;

    // 0x142743c26: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6389;

    // 0x142743c66: mov ecx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x142743c9c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6541;

    // 0x142743cb1: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6575;

    // 0x142743cf5: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t457;
    *(uint8_t*)0x7fff001fedbe = t458;
    *(uint8_t*)0x7fff001fedbd = t459;
    *(uint8_t*)0x7fff001fedbc = t460;
    *(uint8_t*)0x7fff001fedbb = t461;
    *(uint8_t*)0x7fff001fedba = t462;
    *(uint8_t*)0x7fff001fedb9 = t463;
    *(uint64_t*)0x7fff001fedb8 = v6665;

    // 0x142743d03: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x65;
    *(uint8_t*)0x7fff001fedb6 = 0xbd;
    *(uint8_t*)0x7fff001fedb5 = 0x90;
    *(uint8_t*)0x7fff001fedb4 = 0x71;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0xcf;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v6682;

    // 0x142743d4b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t464;
    *(uint8_t*)0x7fff001fedf6 = t465;
    *(uint8_t*)0x7fff001fedf5 = t466;
    *(uint8_t*)0x7fff001fedf4 = t467;
    *(uint8_t*)0x7fff001fedf3 = t468;
    *(uint8_t*)0x7fff001fedf2 = t469;
    *(uint8_t*)0x7fff001fedf1 = t470;
    *(uint64_t*)0x7fff001fedf0 = v6800;

    // 0x142743d80: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t471;
    *(uint8_t*)0x7fff001fed96 = t472;
    *(uint8_t*)0x7fff001fed95 = t473;
    *(uint8_t*)0x7fff001fed94 = t474;
    *(uint8_t*)0x7fff001fed93 = t475;
    *(uint8_t*)0x7fff001fed92 = t476;
    *(uint8_t*)0x7fff001fed91 = t477;
    *(uint64_t*)0x7fff001fed90 = v6850;

    // 0x142743d8e: mov eax, edx
    *(bytes<0>*)<sym> = t478;

    // 0x142743d94: and eax, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x142743d97: add eax, eax
    *(bytes<0>*)<sym> = t480;

    // 0x142743d99: lea ebx, [rdx + r12]
    *(bytes<0>*)<sym> = t481;

    // 0x142743da0: sub ebx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x142743db3: and edi, eax
    *(bytes<0>*)<sym> = t483;

    // 0x142743dc6: mov eax, edx
    *(bytes<0>*)<sym> = t478;

    // 0x142743dc8: and eax, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x142743dcb: and r10d, r14d
    *(bytes<0>*)<sym> = t485;

    // 0x142743dce: and ebx, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x142743dd8: mov r13d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x142743ddb: and r13d, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x142743de2: add ecx, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x142743de8: cmp eax, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x142743df2: cmp ebx, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x142743df9: add ecx, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x142743dfe: and esi, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x142743e01: sub ecx, edi
    *(bytes<0>*)<sym> = t494;

    // 0x142743e03: sub ecx, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x142743e06: and r14d, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x142743e22: and edx, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x142743e2f: cmp r13d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x142743e36: add r9d, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x142743e39: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t500;

    // 0x142743e4a: cmp r14d, esi
    *(bytes<0>*)<sym> = t501;

    // 0x142743e68: mov qword ptr [r9 + r14], r13
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v7209;

    // 0x142743e6c: add edi, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x142743e6f: neg edi
    *(bytes<0>*)<sym> = t503;

    // 0x142743e71: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t504;

    // 0x142743e9a: movzx eax, r10b
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x142743f21: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7452;

    // 0x142743f5e: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v7525;

    // 0x142743f61: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v7378;

    // 0x142743f65: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
    *(uint64_t*)0x7fff001fee70 = v7499;

    // 0x142743f7b: movzx eax, cl
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x142743f95: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t530;
    *(uint8_t*)0x7fff001feece = t531;
    *(uint8_t*)0x7fff001feecd = t532;
    *(uint8_t*)0x7fff001feecc = t533;
    *(uint8_t*)0x7fff001feecb = t534;
    *(uint8_t*)0x7fff001feeca = t535;
    *(uint8_t*)0x7fff001feec9 = t536;
    *(uint64_t*)0x7fff001feec8 = v7607;

    // 0x142743fbd: mov qword ptr [r9 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7654;

    // 0x142744026: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t537;
    *(uint8_t*)0x7fff001fed7e = t538;
    *(uint8_t*)0x7fff001fed7d = t539;
    *(uint8_t*)0x7fff001fed7c = t540;
    *(uint8_t*)0x7fff001fed7b = t541;
    *(uint8_t*)0x7fff001fed7a = t542;
    *(uint8_t*)0x7fff001fed79 = t543;
    *(uint64_t*)0x7fff001fed78 = v7739;

    // 0x142744070: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7809;

    // 0x1427440ad: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t544;
    *(uint8_t*)0x7fff001fede6 = t545;
    *(uint8_t*)0x7fff001fede5 = t546;
    *(uint8_t*)0x7fff001fede4 = t547;
    *(uint8_t*)0x7fff001fede3 = t548;
    *(uint8_t*)0x7fff001fede2 = t549;
    *(uint8_t*)0x7fff001fede1 = t550;
    *(uint64_t*)0x7fff001fede0 = v7886;

    // 0x1427440e7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t551;
    *(uint8_t*)0x7fff001fedee = t552;
    *(uint8_t*)0x7fff001feded = t553;
    *(uint8_t*)0x7fff001fedec = t554;
    *(uint8_t*)0x7fff001fedeb = t555;
    *(uint8_t*)0x7fff001fedea = t556;
    *(uint8_t*)0x7fff001fede9 = t557;
    *(uint64_t*)0x7fff001fede8 = v7951;

    // 0x142744129: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8026;

    // 0x142744141: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8059;

    // 0x142744155: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8085;

    // 0x142744164: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v8105;

    // 0x142744172: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8130;

    // 0x142744184: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8163;

    // 0x1427441c1: mov qword ptr [r9 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t565;
    *(uint8_t*)0x7fff001fef36 = t566;
    *(uint8_t*)0x7fff001fef35 = t567;
    *(uint8_t*)0x7fff001fef34 = t568;
    *(uint8_t*)0x7fff001fef33 = t569;
    *(uint8_t*)0x7fff001fef32 = t570;
    *(uint8_t*)0x7fff001fef31 = t571;
    *(uint64_t*)0x7fff001fef30 = v8255;

    // 0x142744228: mov qword ptr [r9 + 0x108], r15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8358;

    // 0x142744272: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t572;
    *(uint8_t*)0x7fff001fef66 = t573;
    *(uint8_t*)0x7fff001fef65 = t574;
    *(uint8_t*)0x7fff001fef64 = t575;
    *(uint8_t*)0x7fff001fef63 = t576;
    *(uint8_t*)0x7fff001fef62 = t577;
    *(uint8_t*)0x7fff001fef61 = t578;
    *(uint64_t*)0x7fff001fef60 = v8424;

    // 0x1427442e6: mov qword ptr [r9 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8536;

    // 0x142744309: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v8589;

    // 0x14274437b: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v8724;

    // 0x142744396: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xfa;
    *(uint8_t*)0x7fff001feff6 = 0x45;
    *(uint8_t*)0x7fff001feff5 = 0x28;
    *(uint8_t*)0x7fff001feff4 = 0x78;
    *(uint8_t*)0x7fff001feff3 = 0xa9;
    *(uint8_t*)0x7fff001feff2 = 0x3;
    *(uint8_t*)0x7fff001feff1 = 0xd5;
    *(uint64_t*)0x7fff001feff0 = v8755;

    // 0x1404641b9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1404641be;

    // 0x1404641c6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1404641ca;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t593;
    *(uint8_t*)0x9831cae27ba3261c = t593;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t594;
    *(uint8_t*)0x9831cae27ba3261c = t594;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t595;
    *(uint8_t*)0x9831cae27ba3261c = t595;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t596;
    *(uint8_t*)0x9831cae27ba3261c = t596;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t597;
    *(uint8_t*)0x9831cae27ba3261c = t597;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t598;
    *(uint8_t*)0x9831cae27ba3261c = t598;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t599;
    *(uint8_t*)0x9831cae27ba3261c = t599;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t600;
    *(uint8_t*)0x9831cae27ba3261c = t600;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t601;
    *(uint8_t*)0x9831cae27ba3261c = t601;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t602;
    *(uint8_t*)0x9831cae27ba3261c = t602;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t603;
    *(uint8_t*)0x9831cae27ba3261c = t603;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t604;
    *(uint8_t*)0x9831cae27ba3261c = t604;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t605;
    *(uint8_t*)0x9831cae27ba3261c = t605;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t606;
    *(uint8_t*)0x9831cae27ba3261c = t606;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t607;
    *(uint8_t*)0x9831cae27ba3261c = t607;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t608;
    *(uint8_t*)0x9831cae27ba3261c = t608;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t609;
    *(uint8_t*)0x9831cae27ba3261c = t609;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t610;
    *(uint8_t*)0x9831cae27ba3261c = t610;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t611;
    *(uint8_t*)0x9831cae27ba3261c = t611;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t612;
    *(uint8_t*)0x9831cae27ba3261c = t612;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t613;
    *(uint8_t*)0x9831cae27ba3261c = t613;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t614;
    *(uint8_t*)0x9831cae27ba3261c = t614;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t615;
    *(uint8_t*)0x9831cae27ba3261c = t615;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t616;
    *(uint8_t*)0x9831cae27ba3261c = t616;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t617;
    *(uint8_t*)0x9831cae27ba3261c = t617;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t618;
    *(uint8_t*)0x9831cae27ba3261c = t618;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t619;
    *(uint8_t*)0x9831cae27ba3261c = t619;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t620;
    *(uint8_t*)0x9831cae27ba3261c = t620;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t621;
    *(uint8_t*)0x9831cae27ba3261c = t621;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t622;
    *(uint8_t*)0x9831cae27ba3261c = t622;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t623;
    *(uint8_t*)0x9831cae27ba3261c = t623;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t624;
    *(uint8_t*)0x9831cae27ba3261c = t624;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t625;
    *(uint8_t*)0x9831cae27ba3261c = t625;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t626;
    *(uint8_t*)0x9831cae27ba3261c = t626;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t627;
    *(uint8_t*)0x9831cae27ba3261c = t627;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t628;
    *(uint8_t*)0x9831cae27ba3261c = t628;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t629;
    *(uint8_t*)0x9831cae27ba3261c = t629;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t630;
    *(uint8_t*)0x9831cae27ba3261c = t630;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t631;
    *(uint8_t*)0x9831cae27ba3261c = t631;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t632;
    *(uint8_t*)0x9831cae27ba3261c = t632;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t633;
    *(uint8_t*)0x9831cae27ba3261c = t633;

    // 0x9831cae27ba3266e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t634;
    *(uint8_t*)0x9831cae27ba3261c = t634;

    // 0x9831cae27ba32670: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t635;
    *(uint8_t*)0x9831cae27ba3261c = t635;
```
