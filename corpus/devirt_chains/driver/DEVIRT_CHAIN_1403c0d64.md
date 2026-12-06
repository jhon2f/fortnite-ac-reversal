# Devirtualized pseudocode — chain driver_1403c0d64

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c0d64` |
| seed | `0x141e6507bfc8fe4b` |
| insns_emulated | `1330` |
| expected_insns | `1180` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1190 |
| raw mem_writes | 1443 |
| stmts after lifting | 2633 |
| constant-only writes before fold | 1402 |
| constant-only writes after fold  | 1402 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 878 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0xba043e2e0f619b90
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2941)
    t2 = zext<?>(v2944)
    t3 = zext<?>(v2952)
    t4 = zext<?>(v2955)
    t5 = (v2963 >> 0x17)
    t6 = zext<?>(v2972)
    t7 = zext<?>(v2975)
    t8 = zext<?>(v2991)
    t9 = zext<?>(v3002)
   t10 = (v2992 << 0x17)
   t11 = (v2956 | v3010)
   t12 = (v2794 >> 0x2e)
   t13 = zext<?>(v3039)
   t14 = (v3040 << 0x2e)
   t15 = (v3017 & v3055)
   t16 = (v3057 - v2901)
   t17 = (v3064 + v3048)
   t18 = zext<?>(v3136)
   t19 = (v3141 ^ v3139)
   t20 = (v3143 * v3139)
   t21 = (v3154 >> 0x3c)
   t22 = (v3163 >> 0x20)
   t23 = (v3165 >> (zext<64>(extract<7:0>(v3156)) & 0x3f))
   t24 = (v3172 ^ v3150)
   t25 = (v3189 * v3139)
   t26 = (v3202 ^ v3200)
   t27 = (v3204 * v3200)
   t28 = (v3215 >> 0x3c)
   t29 = (v3224 >> 0x20)
   t30 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t31 = (v3233 ^ v3211)
   t32 = (v3240 * v3200)
   t33 = (v3247 ^ v3196)
   t34 = (v3258 ^ v3251)
   t35 = (v3269 ^ v3267)
   t36 = (v3282 * v3267)
   t37 = (v3293 >> 0x3c)
   t38 = (v3304 >> 0x20)
   t39 = (v3306 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t40 = (v3313 ^ v3289)
   t41 = (v3320 * v3267)
   t42 = (v3327 ^ v3196)
   t43 = (v3338 ^ v3331)
   t44 = (v3340 | v3260)
   t45 = concat(0x0, ((v3391 == 1) ? 0x1 : 0x0))
   t46 = (v3137 ^ v3395)
   t47 = (v3397 * v3395)
   t48 = (v3408 >> 0x3c)
   t49 = (v3417 >> 0x20)
   t50 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t51 = (v3426 ^ v3404)
   t52 = (v3433 * v3395)
   t53 = (v3440 ^ v3196)
   t54 = concat(0x0, ((v3459 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3608)
   t56 = (v3181 * v3616)
   t57 = (v3641 + v3649)
   t58 = (v4019 - v3897)
   t59 = (v4035 + v4027)
   t60 = (v4045 + v3897)
   t61 = (v4588 ^ v4586)
   t62 = (v4590 * v4586)
   t63 = (v4601 >> 0x3c)
   t64 = (v4610 >> 0x20)
   t65 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t66 = (v4619 ^ v4597)
   t67 = (v4626 * v4586)
   t68 = (v4633 ^ v3196)
   t69 = (v4637 - v4682)
   t70 = (v4698 + v4690)
   t71 = zext<?>(v4897)
   t72 = (v4700 * v4898)
   t73 = (v4916 + v4682)
   t74 = (v5099 - v5091)
   t75 = (v5149 + v5101)
   t76 = (v5336 - v5334)
   t77 = (v5544 - v5091)
   t78 = (v5610 + v5562)
   t79 = (v5651 - v5091)
   t80 = (v5705 + v5697)
   t81 = (v5334 + v3472)
   t82 = (v5739 + v5731)
   t83 = (v5804 & v5800)
   t84 = (v5806 + v5806)
   t85 = (v5800 + v5802)
   t86 = (v5821 - v5813)
   t87 = (v5841 & v5839)
   t88 = (v5829 & v5839)
   t89 = (v5831 & v5839)
   t90 = (v5874 + v5866)
   t91 = (v5914 >> 0x28)
   t92 = (v5923 >> 0x27)
   t93 = zext<?>(v5932)
   t94 = concat(0x0, (((~(v5949) & ~(v5953)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5957)
   t96 = zext<?>(v5973)
   t97 = zext<?>(v5982)
   t98 = zext<?>(v5991)
   t99 = (v5992 << 0x28)
  t100 = (v6007 - v5901)
  t101 = (v5857 + v6009)
  t102 = (v6017 + v6000)
  t103 = (v6025 * v6035)
  t104 = zext<?>(v6057)
  t105 = zext<?>(v6062)
  t106 = zext<?>(v6077)
  t107 = zext<?>(v6080)
  t108 = zext<?>(v6088)
  t109 = zext<?>(v6099)
  t110 = zext<?>(v6102)
  t111 = zext<?>(v6110)
  t112 = zext<?>(v6119)
  t113 = zext<?>(v6122)
  t114 = zext<?>(v6133)
  t115 = (v6141 >> 0x17)
  t116 = zext<?>(v6150)
  t117 = zext<?>(v6153)
  t118 = (v6170 >> 0x16)
  t119 = zext<?>(v6190)
  t120 = zext<?>(v6193)
  t121 = concat(0x0, ((v6210 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((~(v6227) & ~(v6231)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6235)
  t124 = zext<?>(v6240)
  t125 = zext<?>(v6245)
  t126 = zext<?>(v6254)
  t127 = (v6255 << 0x17)
  t128 = (v6134 | v6265)
  t129 = zext<?>(v6279)
  t130 = zext<?>(v6287)
  t131 = (v6295 >> 0x2e)
  t132 = (v6317 >> 0x2d)
  t133 = zext<?>(v6337)
  t134 = zext<?>(v6340)
  t135 = concat(0x0, ((v6360 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6364)
  t137 = concat(0x0, ((v6383 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6391)
  t139 = zext<?>(v6399)
  t140 = zext<?>(v6408)
  t141 = concat(0x0, ((v6429 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6433)
  t143 = concat(0x0, (((~(v6450) & ~(v6454)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6458)
  t145 = zext<?>(v6466)
  t146 = zext<?>(v6475)
  t147 = zext<?>(v6484)
  t148 = zext<?>(v6493)
  t149 = (v6494 << 0x2e)
  t150 = (v6272 & v6509)
  t151 = (v6511 | v6502)
  t152 = (v6525 * v6527)
  t153 = (v6533 * v6527)
  t154 = (v6009 - v6053)
  t155 = (v6529 + v6557)
  t156 = (v6559 - v6567)
  t157 = (v6569 - v6053)
  t158 = (v6535 + v6557)
  t159 = (v6585 - v6567)
  t160 = (v6593 - v6053)
  t161 = (v6567 + v6541)
  t162 = (v6609 + v6053)
  t163 = (v6549 + v6518)
  t164 = zext<?>(v6708)
  t165 = zext<?>(v6711)
  t166 = (v6712 + v6712)
  t167 = (v6727 + v5802)
  t168 = (v6729 - v6719)
  t169 = (v6749 & v6747)
  t170 = (v6737 & v6747)
  t171 = (v6765 >> 0x22)
  t172 = (v6774 >> 0x21)
  t173 = zext<?>(v6783)
  t174 = (v6739 & v6747)
  t175 = concat(0x0, (((~(v6807) & ~(v6811)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6815)
  t177 = zext<?>(v6831)
  t178 = zext<?>(v6840)
  t179 = zext<?>(v6849)
  t180 = (v6850 << 0x22)
  t181 = (v6858 | v6791)
  t182 = (v6872 - v6865)
  t183 = (v6891 | v6035)
  t184 = (v6909 * v6898)
  t185 = (v6917 * v6874)
  t186 = (v6924 + v6865)
  t187 = (v6942 - v6911)
  t188 = (v6911 + v6541)
  t189 = (v6518 - v5802)
  t190 = zext<?>(v7161)
  t191 = zext<?>(v7169)
  t192 = zext<?>(v7172)
  t193 = zext<?>(v7183)
  t194 = zext<?>(v7201)
  t195 = zext<?>(v7211)
  t196 = zext<?>(v7219)
  t197 = zext<?>(v7251)
  t198 = concat(0x0, (((~(v7269) & ~(v7273)) == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v7286) & ~(v7290)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7294)
  t201 = zext<?>(v7305)
  t202 = zext<?>(v7313)
  t203 = zext<?>(v7322)
  t204 = zext<?>(v7331)
  t205 = (v7323 << 0x17)
  t206 = (v7220 | v7339)
  t207 = zext<?>(v7362)
  t208 = concat(0x0, (((~(v7388) & ~(v7392)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7413)
  t210 = concat(0x0, ((v7434 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7438)
  t212 = zext<?>(v7446)
  t213 = concat(0x0, (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v7525)
  t215 = zext<?>(v7534)
  t216 = concat(0x0, ((v7555 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7559)
  t218 = zext<?>(v7567)
  t219 = zext<?>(v7575)
  t220 = zext<?>(v7584)
  t221 = zext<?>(v7593)
  t222 = zext<?>(v7602)
  t223 = (v7346 & v7611)
  t224 = (v7603 << 0x2e)
  t225 = (v7613 | v7620)
  t226 = (v7634 * v7627)
  t227 = (v7627 - v7640)
  t228 = (v7636 - v7640)
  t229 = (v7742 * v7722)
  t230 = (v7993 * v7995)
  t231 = -(v8017)
  t232 = (v8027 | v4650)
  t233 = (v8019 * v8029)
  t234 = (v8051 * v8017)
  t235 = (v8017 + v8047)
  t236 = (v8053 - v8047)
  t237 = (v8460 * v8462)
  t238 = (v8462 - v8453)
  t239 = (v8476 * v8468)
  t240 = (v8453 + v8478)
  t241 = -(v8482)
  t242 = (v8468 - v8504)
  t243 = (v8464 - v8482)
  t244 = (v8742 * v4898)
  t245 = (v8732 - v8750)
  t246 = (v8762 + v8754)
  t247 = (v8784 + v8776)
  t248 = (v8806 + v8798)
  t249 = (v8828 + v8820)
  t250 = (v8850 + v8750)
  t251 = (v8898 + v8890)
  t252 = (v8900 + v5753)
  t253 = (v9134 * v9132)
  t254 = (v9140 >> 0x20)
  t255 = (v9149 >> 0x3c)
  t256 = (v9142 >> (zext<64>(extract<7:0>(v9151)) & 0x3f))
  t257 = (v9158 ^ v9136)
  t258 = (v9165 * v9132)
  t259 = (v9172 ^ v9126)
  t260 = (v9240 * v9176)
  t261 = (v9246 ^ v9242)
  t262 = concat(extract<63:8>(v9266), 0x0)
  t263 = concat(extract<63:8>(v9266), 0x8)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<31:0>(v2794)
  t349 = (v2941 & 0x7fffff)
  t350 = extract<31:0>((0x20 + v2794))
  t351 = (v2952 & 0x7fffff)
  t352 = extract<31:0>(v2965)
  t353 = (v2972 & 0x7fffff)
  t354 = (v2955 - v2944)
  t355 = (extract<31:0>(v2965) + zext<?>(v2985))
  t356 = (v2991 & 0x7fffff)
  t357 = (v3002 - v2975)
  t358 = (extract<31:0>(v3024) + zext<?>(v3033))
  t359 = extract<63:56>(v3122)
  t360 = extract<55:48>(v3122)
  t361 = extract<47:40>(v3122)
  t362 = extract<39:32>(v3122)
  t363 = extract<31:24>(v3122)
  t364 = extract<23:16>(v3122)
  t365 = extract<15:8>(v3122)
  t366 = extract<7:0>(v3122)
  t367 = zext<?>(v3135)
  t368 = extract<63:56>(v3137)
  t369 = extract<55:48>(v3137)
  t370 = extract<47:40>(v3137)
  t371 = extract<39:32>(v3137)
  t372 = extract<31:24>(v3136)
  t373 = extract<23:16>(v3136)
  t374 = extract<15:8>(v3136)
  t375 = (v3444 - v3451)
  t376 = extract<63:56>(v3485)
  t377 = extract<55:48>(v3485)
  t378 = extract<47:40>(v3485)
  t379 = extract<39:32>(v3485)
  t380 = extract<31:24>(v3485)
  t381 = extract<23:16>(v3485)
  t382 = extract<15:8>(v3485)
  t383 = extract<63:56>(v3498)
  t384 = extract<55:48>(v3498)
  t385 = extract<47:40>(v3498)
  t386 = extract<39:32>(v3498)
  t387 = extract<31:24>(v3498)
  t388 = extract<23:16>(v3498)
  t389 = extract<15:8>(v3498)
  t390 = extract<63:56>(v3524)
  t391 = extract<55:48>(v3524)
  t392 = extract<47:40>(v3524)
  t393 = extract<39:32>(v3524)
  t394 = extract<31:24>(v3524)
  t395 = extract<23:16>(v3524)
  t396 = extract<15:8>(v3524)
  t397 = extract<63:56>(v3550)
  t398 = extract<55:48>(v3550)
  t399 = extract<47:40>(v3550)
  t400 = extract<39:32>(v3550)
  t401 = extract<31:24>(v3550)
  t402 = extract<23:16>(v3550)
  t403 = extract<15:8>(v3550)
  t404 = extract<63:56>(v3576)
  t405 = extract<55:48>(v3576)
  t406 = extract<47:40>(v3576)
  t407 = extract<39:32>(v3576)
  t408 = extract<31:24>(v3576)
  t409 = extract<23:16>(v3576)
  t410 = extract<15:8>(v3576)
  t411 = extract<63:56>(v3589)
  t412 = extract<55:48>(v3589)
  t413 = extract<47:40>(v3589)
  t414 = extract<39:32>(v3589)
  t415 = extract<31:24>(v3589)
  t416 = extract<23:16>(v3589)
  t417 = extract<15:8>(v3589)
  t418 = (extract<31:0>(v3606) & extract<31:0>(v3393))
  t419 = extract<63:56>(v3609)
  t420 = extract<55:48>(v3609)
  t421 = extract<47:40>(v3609)
  t422 = extract<39:32>(v3609)
  t423 = extract<31:24>(v3608)
  t424 = extract<23:16>(v3608)
  t425 = extract<15:8>(v3608)
  t426 = extract<63:56>(v4067)
  t427 = extract<55:48>(v4067)
  t428 = extract<47:40>(v4067)
  t429 = extract<39:32>(v4067)
  t430 = extract<31:24>(v4067)
  t431 = extract<23:16>(v4067)
  t432 = extract<15:8>(v4067)
  t433 = (v3608 & 0x1)
  t434 = extract<63:56>(v4898)
  t435 = extract<55:48>(v4898)
  t436 = extract<47:40>(v4898)
  t437 = extract<39:32>(v4898)
  t438 = extract<31:24>(v4897)
  t439 = extract<23:16>(v4897)
  t440 = extract<15:8>(v4897)
  t441 = extract<63:56>(v5753)
  t442 = extract<55:48>(v5753)
  t443 = extract<47:40>(v5753)
  t444 = extract<39:32>(v5753)
  t445 = extract<31:24>(v5753)
  t446 = extract<23:16>(v5753)
  t447 = extract<15:8>(v5753)
  t448 = extract<63:56>(v5897)
  t449 = extract<55:48>(v5897)
  t450 = extract<47:40>(v5897)
  t451 = extract<39:32>(v5897)
  t452 = extract<31:24>(v5897)
  t453 = extract<23:16>(v5897)
  t454 = extract<15:8>(v5897)
  t455 = (extract<31:0>(v5925) & 0xe90ed4)
  t456 = (v5857 - v5850)
  t457 = (extract<31:0>(v5955) | v5932)
  t458 = (v5850 - v5843)
  t459 = (extract<31:0>(v5916) + zext<?>(v5967))
  t460 = (v5973 - v5957)
  t461 = (v5982 + 0x74876a)
  t462 = extract<63:56>(v6035)
  t463 = extract<55:48>(v6035)
  t464 = extract<47:40>(v6035)
  t465 = extract<39:32>(v6035)
  t466 = extract<31:0>(v5802)
  t467 = (v6057 & 0x7fffff)
  t468 = extract<31:24>(v6062)
  t469 = extract<23:16>(v6062)
  t470 = extract<15:8>(v6062)
  t471 = extract<7:0>(v6062)
  t472 = (v6077 & 0x190afb)
  t473 = (v6080 + v6080)
  t474 = extract<31:0>((v5802 + v6097))
  t475 = (v6099 & 0x7fffff)
  t476 = -(v6088)
  t477 = extract<31:0>((v5802 + v6111))
  t478 = (v6119 + 0x590afb)
  t479 = (v6122 & 0x7fffff)
  t480 = extract<31:0>(v6143)
  t481 = (v6150 & 0x7fffff)
  t482 = extract<31:24>(v6153)
  t483 = extract<23:16>(v6153)
  t484 = extract<15:8>(v6153)
  t485 = extract<7:0>(v6153)
  t486 = extract<63:56>(v6172)
  t487 = extract<55:48>(v6172)
  t488 = extract<47:40>(v6172)
  t489 = extract<39:32>(v6172)
  t490 = extract<31:24>(v6172)
  t491 = extract<23:16>(v6172)
  t492 = extract<15:8>(v6172)
  t493 = extract<31:0>(v6172)
  t494 = (v6190 & 0x4782a3)
  t495 = (v6102 - 0x590afb)
  t496 = (v6133 - v6102)
  t497 = extract<31:0>((v6216 + v6143))
  t498 = extract<31:0>((v6236 + v6238))
  t499 = (v6240 - v6193)
  t500 = (v6245 - extract<31:0>(v6233))
  t501 = (v6240 & 0x7fffff)
  t502 = (v6254 & 0x7fffff)
  t503 = extract<63:56>(v6297)
  t504 = extract<55:48>(v6297)
  t505 = extract<47:40>(v6297)
  t506 = extract<39:32>(v6297)
  t507 = extract<31:24>(v6297)
  t508 = extract<23:16>(v6297)
  t509 = extract<15:8>(v6297)
  t510 = extract<63:56>(v6319)
  t511 = extract<55:48>(v6319)
  t512 = extract<47:40>(v6319)
  t513 = extract<39:32>(v6319)
  t514 = extract<31:24>(v6319)
  t515 = extract<23:16>(v6319)
  t516 = extract<15:8>(v6319)
  t517 = extract<31:0>(v6319)
  t518 = (v6337 & 0x5bfb)
  t519 = (v6235 & 0x7fffff)
  t520 = (extract<31:0>(v6362) & extract<31:0>(v6216))
  t521 = (v6279 - 0x63c151)
  t522 = (extract<31:0>(v6389) | v6364)
  t523 = (v6193 + extract<31:0>(v6233))
  t524 = -(v6399)
  t525 = (v6408 & 0x7fffff)
  t526 = (extract<31:0>(v6431) & extract<31:0>(v6233))
  t527 = (v6287 - v6279)
  t528 = (extract<31:0>(v6456) | v6433)
  t529 = (v6458 + v6340)
  t530 = (v6391 + extract<31:0>(v6304))
  t531 = (v6475 - v6466)
  t532 = (v6484 + 0x22dfd)
  t533 = extract<63:56>(v6689)
  t534 = extract<55:48>(v6689)
  t535 = extract<47:40>(v6689)
  t536 = extract<39:32>(v6689)
  t537 = extract<31:24>(v6689)
  t538 = extract<23:16>(v6689)
  t539 = extract<15:8>(v6689)
  t540 = (v6708 & 0xa04a008a)
  t541 = (extract<31:0>(v6776) & 0x2f8de360)
  t542 = (v6791 - v6758)
  t543 = (extract<31:0>(v6813) | v6783)
  t544 = (v6758 - v6751)
  t545 = (extract<31:0>(v6767) + zext<?>(v6825))
  t546 = (v6831 - v6815)
  t547 = (v6840 + 0x17c6f1b0)
  t548 = extract<63:56>(v6970)
  t549 = extract<55:48>(v6970)
  t550 = extract<47:40>(v6970)
  t551 = extract<39:32>(v6970)
  t552 = extract<31:24>(v6970)
  t553 = extract<23:16>(v6970)
  t554 = extract<15:8>(v6970)
  t555 = extract<63:56>(v7130)
  t556 = extract<55:48>(v7130)
  t557 = extract<47:40>(v7130)
  t558 = extract<39:32>(v7130)
  t559 = extract<31:24>(v7130)
  t560 = extract<23:16>(v7130)
  t561 = extract<15:8>(v7130)
  t562 = (0xa8d90afb & extract<31:0>(v5802))
  t563 = extract<31:0>((v7151 + v5802))
  t564 = (v7161 + v7161)
  t565 = (v7169 - v7172)
  t566 = (0xfdc782a3 & extract<31:0>(v6172))
  t567 = (v7169 & 0x7fffff)
  t568 = (v7183 & 0x7fffff)
  t569 = (extract<31:0>(v6143) + 0xfee3c151)
  t570 = (v6062 - v7211)
  t571 = (v7219 - v7211)
  t572 = (v7251 + extract<31:0>(v7275))
  t573 = (v7294 & 0x7fffff)
  t574 = (v7294 - v7201)
  t575 = (v7313 - extract<31:0>(v7292))
  t576 = (0x7fffff & v7322)
  t577 = (0x45bfb & extract<31:0>(v6319))
  t578 = (v6153 - v7305)
  t579 = (0xfee3c151 + extract<31:0>(v7275))
  t580 = (v7413 & 0x7fffff)
  t581 = (extract<31:0>(v7436) & extract<31:0>(v7275))
  t582 = (v7438 | extract<31:0>(v7394))
  t583 = (v7331 - v7305)
  t584 = extract<63:56>(v7471)
  t585 = extract<55:48>(v7471)
  t586 = extract<47:40>(v7471)
  t587 = extract<39:32>(v7471)
  t588 = extract<31:24>(v7471)
  t589 = extract<23:16>(v7471)
  t590 = extract<15:8>(v7471)
  t591 = extract<63:56>(v7484)
  t592 = extract<55:48>(v7484)
  t593 = extract<47:40>(v7484)
  t594 = extract<39:32>(v7484)
  t595 = extract<31:24>(v7484)
  t596 = extract<23:16>(v7484)
  t597 = extract<15:8>(v7484)
  t598 = extract<63:56>(v6928)
  t599 = extract<55:48>(v6928)
  t600 = extract<47:40>(v6928)
  t601 = extract<39:32>(v6928)
  t602 = extract<31:24>(v6928)
  t603 = extract<23:16>(v6928)
  t604 = extract<15:8>(v6928)
  t605 = extract<63:56>(v7508)
  t606 = extract<55:48>(v7508)
  t607 = extract<47:40>(v7508)
  t608 = extract<39:32>(v7508)
  t609 = extract<31:24>(v7508)
  t610 = extract<23:16>(v7508)
  t611 = extract<15:8>(v7508)
  t612 = (v7201 + extract<31:0>(v7292))
  t613 = -(v7525)
  t614 = (v7534 & 0x7fffff)
  t615 = (extract<31:0>(v7557) & extract<31:0>(v7292))
  t616 = (v7559 | extract<31:0>(v7523))
  t617 = (v7567 + v7362)
  t618 = (0x22dfd + extract<31:0>(v6297))
  t619 = (v7584 + v7446)
  t620 = (v7593 - v7575)
  t621 = extract<63:56>(v7686)
  t622 = extract<55:48>(v7686)
  t623 = extract<47:40>(v7686)
  t624 = extract<39:32>(v7686)
  t625 = extract<31:24>(v7686)
  t626 = extract<23:16>(v7686)
  t627 = extract<15:8>(v7686)
  t628 = extract<63:56>(v7766)
  t629 = extract<55:48>(v7766)
  t630 = extract<47:40>(v7766)
  t631 = extract<39:32>(v7766)
  t632 = extract<31:24>(v7766)
  t633 = extract<23:16>(v7766)
  t634 = extract<15:8>(v7766)
  t635 = extract<63:56>(v8029)
  t636 = extract<55:48>(v8029)
  t637 = extract<47:40>(v8029)
  t638 = extract<39:32>(v8029)
  t639 = extract<31:24>(v8029)
  t640 = extract<23:16>(v8029)
  t641 = extract<15:8>(v8029)
  t642 = extract<63:56>(v8005)
  t643 = extract<55:48>(v8005)
  t644 = extract<47:40>(v8005)
  t645 = extract<39:32>(v8005)
  t646 = extract<31:24>(v8005)
  t647 = extract<23:16>(v8005)
  t648 = extract<15:8>(v8005)
  t649 = extract<63:56>(v8077)
  t650 = extract<55:48>(v8077)
  t651 = extract<47:40>(v8077)
  t652 = extract<39:32>(v8077)
  t653 = extract<31:24>(v8077)
  t654 = extract<23:16>(v8077)
  t655 = extract<15:8>(v8077)
  t656 = extract<63:56>(v8566)
  t657 = extract<55:48>(v8566)
  t658 = extract<47:40>(v8566)
  t659 = extract<39:32>(v8566)
  t660 = extract<31:24>(v8566)
  t661 = extract<23:16>(v8566)
  t662 = extract<15:8>(v8566)
  t663 = extract<63:56>(v8980)
  t664 = extract<55:48>(v8980)
  t665 = extract<47:40>(v8980)
  t666 = extract<39:32>(v8980)
  t667 = extract<31:24>(v8980)
  t668 = extract<23:16>(v8980)
  t669 = extract<15:8>(v8980)
  t670 = extract<63:56>(v8956)
  t671 = extract<55:48>(v8956)
  t672 = extract<47:40>(v8956)
  t673 = extract<39:32>(v8956)
  t674 = extract<31:24>(v8956)
  t675 = extract<23:16>(v8956)
  t676 = extract<15:8>(v8956)
  t677 = extract<63:56>(v8978)
  t678 = extract<55:48>(v8978)
  t679 = extract<47:40>(v8978)
  t680 = extract<39:32>(v8978)
  t681 = extract<31:24>(v8978)
  t682 = extract<23:16>(v8978)
  t683 = extract<15:8>(v8978)
  t684 = extract<63:56>(v8954)
  t685 = extract<55:48>(v8954)
  t686 = extract<47:40>(v8954)
  t687 = extract<39:32>(v8954)
  t688 = extract<31:24>(v8954)
  t689 = extract<23:16>(v8954)
  t690 = extract<15:8>(v8954)
  t691 = extract<63:56>(v8964)
  t692 = extract<55:48>(v8964)
  t693 = extract<47:40>(v8964)
  t694 = extract<39:32>(v8964)
  t695 = extract<31:24>(v8964)
  t696 = extract<23:16>(v8964)
  t697 = extract<15:8>(v8964)
  t698 = extract<63:56>(v8996)
  t699 = extract<55:48>(v8996)
  t700 = extract<47:40>(v8996)
  t701 = extract<39:32>(v8996)
  t702 = extract<31:24>(v8996)
  t703 = extract<23:16>(v8996)
  t704 = extract<15:8>(v8996)
  t705 = extract<63:56>(v8986)
  t706 = extract<55:48>(v8986)
  t707 = extract<47:40>(v8986)
  t708 = extract<39:32>(v8986)
  t709 = extract<31:24>(v8986)
  t710 = extract<23:16>(v8986)
  t711 = extract<15:8>(v8986)
  t712 = extract<63:56>(v8994)
  t713 = extract<55:48>(v8994)
  t714 = extract<47:40>(v8994)
  t715 = extract<39:32>(v8994)
  t716 = extract<31:24>(v8994)
  t717 = extract<23:16>(v8994)
  t718 = extract<15:8>(v8994)
  t719 = (v9266 - 0x40)
  t720 = (v9266 - 0x320)
  t721 = extract<63:56>(v9266)
  t722 = extract<55:48>(v9266)
  t723 = extract<47:40>(v9266)
  t724 = extract<39:32>(v9266)
  t725 = extract<31:24>(v9266)
  t726 = extract<23:16>(v9266)
  t727 = extract<15:8>(v9266)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401937f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14172e564: mov rbp, rsp
    rbp = v2770;

    // 0x14172e56e: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14172e576: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14172e57e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14172e5c9: mov rdi, r10
    rdi = v2792;

    // 0x14172e5df: imul rax, rdx
    rax = v2889;

    // 0x14172e601: mov edi, ecx
    rdi = t1;

    // 0x14172e603: and edi, edx
    rdi = t2;

    // 0x14172e605: lea esi, [rcx + 0x20]
    rsi = t3;

    // 0x14172e608: and esi, edx
    rsi = t4;

    // 0x14172e60a: mov r8, rcx
    r8 = v2794;

    // 0x14172e60d: shr r8, 0x17
    r8 = t5;

    // 0x14172e611: mov ebx, r8d
    rbx = t6;

    // 0x14172e614: and ebx, edx
    rbx = t7;

    // 0x14172e618: adc r8d, 0
    r8 = t8;

    // 0x14172e61c: mov edi, r8d
    rdi = t8;

    // 0x14172e61f: and edi, edx
    rdi = t9;

    // 0x14172e621: shl r8, 0x17
    r8 = t10;

    // 0x14172e625: or rsi, r8
    rsi = t11;

    // 0x14172e628: shr rcx, 0x2e
    rcx = t12;

    // 0x14172e62e: adc ecx, 0
    rcx = t13;

    // 0x14172e631: shl rcx, 0x2e
    rcx = t14;

    // 0x14172e63f: and rsi, rdi
    rsi = t15;

    // 0x14172e642: sub rsi, rax
    rsi = t16;

    // 0x14172e645: add rsi, rcx
    rsi = t17;

    // 0x14172e65c: mov r8, r11
    r8 = v2796;

    // 0x14172e663: mov r11, r10
    r11 = v2792;

    // 0x14172e66c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14172e67b: movzx edx, cl
    rdx = t18;

    // 0x14172e688: mov r15, rdx
    r15 = v3137;

    // 0x14172e68b: xor r15, r14
    r15 = t19;

    // 0x14172e68e: imul r15, r14
    r15 = t20;

    // 0x14172e692: mov rcx, r15
    rcx = v3150;

    // 0x14172e695: shr rcx, 0x3c
    rcx = t21;

    // 0x14172e699: mov rdi, r15
    rdi = v3150;

    // 0x14172e69c: shr rdi, 0x20
    rdi = t22;

    // 0x14172e6a0: shr rdi, cl
    rdi = t23;

    // 0x14172e6b0: xor rdi, r15
    rdi = t24;

    // 0x14172e6b3: imul rdi, r14
    rdi = t25;

    // 0x14172e6c1: mov r14, rdx
    r14 = v3137;

    // 0x14172e6c4: xor r14, r11
    r14 = t26;

    // 0x14172e6c7: imul r14, r11
    r14 = t27;

    // 0x14172e6cb: mov rcx, r14
    rcx = v3211;

    // 0x14172e6ce: shr rcx, 0x3c
    rcx = t28;

    // 0x14172e6d2: mov r15, r14
    r15 = v3211;

    // 0x14172e6d5: shr r15, 0x20
    r15 = t29;

    // 0x14172e6d9: shr r15, cl
    r15 = t30;

    // 0x14172e6dc: xor r15, r14
    r15 = t31;

    // 0x14172e6df: imul r15, r11
    r15 = t32;

    // 0x14172e6e3: xor r15, rdi
    r15 = t33;

    // 0x14172e6f0: xor r11, r15
    r11 = t34;

    // 0x14172e6fd: mov r15, rdx
    r15 = v3137;

    // 0x14172e704: xor r15, r14
    r15 = t35;

    // 0x14172e707: imul r15, r14
    r15 = t36;

    // 0x14172e70b: mov rcx, r15
    rcx = v3289;

    // 0x14172e70e: shr rcx, 0x3c
    rcx = t37;

    // 0x14172e712: mov r13, r12
    r13 = v2673;

    // 0x14172e715: mov r12, r15
    r12 = v3289;

    // 0x14172e718: shr r12, 0x20
    r12 = t38;

    // 0x14172e71c: shr r12, cl
    r12 = t39;

    // 0x14172e71f: xor r12, r15
    r12 = t40;

    // 0x14172e722: imul r12, r14
    r12 = t41;

    // 0x14172e726: xor r12, rdi
    r12 = t42;

    // 0x14172e733: xor rcx, r12
    rcx = t43;

    // 0x14172e752: or rcx, r11
    rcx = t44;

    // 0x14172e755: sete r14b
    r14 = t45;

    // 0x14172e763: xor rdx, r11
    rdx = t46;

    // 0x14172e766: imul rdx, r11
    rdx = t47;

    // 0x14172e76a: mov rcx, rdx
    rcx = v3404;

    // 0x14172e76d: shr rcx, 0x3c
    rcx = t48;

    // 0x14172e771: mov r12, rdx
    r12 = v3404;

    // 0x14172e774: shr r12, 0x20
    r12 = t49;

    // 0x14172e778: shr r12, cl
    r12 = t50;

    // 0x14172e77b: xor r12, rdx
    r12 = t51;

    // 0x14172e77e: imul r12, r11
    r12 = t52;

    // 0x14172e782: xor r12, rdi
    r12 = t53;

    // 0x14172e799: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x14172e7a4: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x14172e7ac: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x14172e7bc: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x14172e7ca: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x14172e7d8: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x14172e7e6: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x14172e7f4: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x14172e802: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x14172e819: sete al
    rax = t54;

    // 0x14172e81c: and eax, r14d
    rax = t55;

    // 0x14172e81f: mov rcx, rax
    rcx = v3609;

    // 0x14172e826: mov rax, r9
    rax = v3371;

    // 0x14172e83a: imul rbx, rcx
    rbx = t56;

    // 0x14172e83e: add rsi, rbx
    rsi = t57;

    // 0x14172e868: mov r11, r10
    r11 = v3602;

    // 0x14172e86b: xor r11, r9
    r11 = v3688;

    // 0x14172e872: mov rcx, r11
    rcx = v3699;

    // 0x14172e879: mov rax, r11
    rax = v3699;

    // 0x14172e88d: mov r12, r10
    r12 = v3602;

    // 0x14172e890: xor r12, r14
    r12 = v3728;

    // 0x14172e897: mov rcx, r12
    rcx = v3739;

    // 0x14172e89e: mov r13, r12
    r13 = v3739;

    // 0x14172e8d4: mov r14, r10
    r14 = v3602;

    // 0x14172e8d7: xor r14, r9
    r14 = v3806;

    // 0x14172e8de: mov rcx, r14
    rcx = v3828;

    // 0x14172e8e5: mov r12, r14
    r12 = v3828;

    // 0x14172e90a: mov r13, qword ptr [rbp - 0x28]
    r13 = v2845;

    // 0x14172e90e: imul rsi, r13
    rsi = v3653;

    // 0x14172e915: or rcx, r11
    rcx = v3799;

    // 0x14172e926: xor r10, r11
    r10 = v3917;

    // 0x14172e92d: mov rcx, r10
    rcx = v3926;

    // 0x14172e934: mov r12, r10
    r12 = v3926;

    // 0x14172e964: imul r15, rax
    r15 = v3680;

    // 0x14172e968: mov r10, qword ptr [rbp - 0x50]
    r10 = v3353;

    // 0x14172e972: sub rbx, rsi
    rbx = t58;

    // 0x14172e97f: add rcx, rbx
    rcx = t59;

    // 0x14172e986: add r10, rsi
    r10 = t60;

    // 0x14172e989: mov rax, qword ptr [rbp - 8]
    rax = v2926;

    // 0x14172e991: add r10, rcx
    r10 = v4053;

    // 0x14172e9c2: imul r9, r13
    r9 = v4114;

    // 0x14172ea05: add rdx, r11
    rdx = v4190;

    // 0x14172ea19: mov r9, qword ptr [rbp - 0x88]
    r9 = v3563;

    // 0x14172ea20: mov rbx, r9
    rbx = v4223;

    // 0x14172ea23: xor rbx, rsi
    rbx = v4221;

    // 0x14172ea2a: mov rcx, rbx
    rcx = v4234;

    // 0x14172ea31: mov r11, rbx
    r11 = v4234;

    // 0x14172ea45: mov r15, r9
    r15 = v4223;

    // 0x14172ea48: mov rdx, r9
    rdx = v4223;

    // 0x14172ea4b: xor r15, r14
    r15 = v4263;

    // 0x14172ea52: mov rcx, r15
    rcx = v4276;

    // 0x14172ea59: mov r9, r15
    r9 = v4276;

    // 0x14172ea8b: mov rbx, rdx
    rbx = v4267;

    // 0x14172ea8e: xor rbx, r11
    rbx = v4344;

    // 0x14172ea95: mov rcx, rbx
    rcx = v4355;

    // 0x14172ea9c: mov r14, rbx
    r14 = v4355;

    // 0x14172eac7: mov r14, rdx
    r14 = v4267;

    // 0x14172eaca: xor r14, rbx
    r14 = v4411;

    // 0x14172ead1: mov rcx, r14
    rcx = v4422;

    // 0x14172ead8: mov r15, r14
    r15 = v4422;

    // 0x14172eb0b: mov r14, rdx
    r14 = v4267;

    // 0x14172eb0e: xor r14, r11
    r14 = v4494;

    // 0x14172eb15: mov rcx, r14
    rcx = v4505;

    // 0x14172eb1c: mov r15, r14
    r15 = v4505;

    // 0x14172eb47: mov r10, rcx
    r10 = v4566;

    // 0x14172eb5b: mov rax, qword ptr [rbp - 0x18]
    rax = v3137;

    // 0x14172eb5f: xor rax, r9
    rax = t61;

    // 0x14172eb62: imul rax, r9
    rax = t62;

    // 0x14172eb66: mov rcx, rax
    rcx = v4597;

    // 0x14172eb69: shr rcx, 0x3c
    rcx = t63;

    // 0x14172eb6d: mov r11, rax
    r11 = v4597;

    // 0x14172eb70: shr r11, 0x20
    r11 = t64;

    // 0x14172eb74: shr r11, cl
    r11 = t65;

    // 0x14172eb77: xor r11, rax
    r11 = t66;

    // 0x14172eb7a: imul r11, r9
    r11 = t67;

    // 0x14172eb7e: xor r11, rdi
    r11 = t68;

    // 0x14172eb99: sub rdi, rsi
    rdi = v4668;

    // 0x14172eb9c: imul rdi, rax
    rdi = v4670;

    // 0x14172eba0: add rdi, rsi
    rdi = v4678;

    // 0x14172eba3: sub r11, rdi
    r11 = t69;

    // 0x14172ebb0: add r12, r11
    r12 = t70;

    // 0x14172ebbd: mov rax, rdx
    rax = v4267;

    // 0x14172ebc0: mov rbx, rdx
    rbx = v4267;

    // 0x14172ebc3: xor rbx, r11
    rbx = v4708;

    // 0x14172ebca: mov rcx, rbx
    rcx = v4721;

    // 0x14172ebd1: mov r9, rbx
    r9 = v4721;

    // 0x14172ebe5: mov r15, rdx
    r15 = v4267;

    // 0x14172ebe8: xor r15, r14
    r15 = v4750;

    // 0x14172ebef: mov rcx, r15
    rcx = v4761;

    // 0x14172ebf6: mov r8, r15
    r8 = v4761;

    // 0x14172ec28: mov rbx, rdx
    rbx = v4267;

    // 0x14172ec2b: xor rbx, r9
    rbx = v4828;

    // 0x14172ec32: mov rcx, rbx
    rcx = v4839;

    // 0x14172ec39: mov r14, rbx
    r14 = v4839;

    // 0x14172ec5a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3609;

    // 0x14172ec5e: and edx, r13d
    rdx = t71;

    // 0x14172ec65: imul r12, rdx
    r12 = t72;

    // 0x14172ec79: mov r11, rax
    r11 = v4710;

    // 0x14172ec7c: xor r11, r9
    r11 = v4929;

    // 0x14172ec83: mov rcx, r11
    rcx = v4940;

    // 0x14172ec8a: mov r14, r11
    r14 = v4940;

    // 0x14172ecbf: mov r11, rax
    r11 = v4710;

    // 0x14172ecc2: xor r11, r9
    r11 = v5013;

    // 0x14172ecc9: mov rcx, r11
    rcx = v5024;

    // 0x14172ecd0: mov rbx, r11
    rbx = v5024;

    // 0x14172ecf2: add r12, rdi
    r12 = t73;

    // 0x14172ecf5: mov r8, rbx
    r8 = v5073;

    // 0x14172ecf8: sub r8, r12
    r8 = t74;

    // 0x14172ed05: mov r11, rax
    r11 = v4710;

    // 0x14172ed08: xor r11, r9
    r11 = v5109;

    // 0x14172ed0f: mov rcx, r11
    rcx = v5120;

    // 0x14172ed16: mov rdi, r11
    rdi = v5120;

    // 0x14172ed2a: add rsi, r8
    rsi = t75;

    // 0x14172ed3e: mov r11, rax
    r11 = v4710;

    // 0x14172ed41: xor r11, r8
    r11 = v5170;

    // 0x14172ed48: mov rcx, r11
    rcx = v5181;

    // 0x14172ed4f: mov r9, r11
    r9 = v5181;

    // 0x14172ed6d: mov r11, rax
    r11 = v4710;

    // 0x14172ed70: mov r15, rax
    r15 = v4710;

    // 0x14172ed73: xor r11, r8
    r11 = v5228;

    // 0x14172ed7a: mov rcx, r11
    rcx = v5241;

    // 0x14172ed81: mov rbx, r11
    rbx = v5241;

    // 0x14172edba: mov r13, qword ptr [rbp - 0x80]
    r13 = v3091;

    // 0x14172edc1: mov rax, qword ptr [rbp - 8]
    rax = v2926;

    // 0x14172edc7: lea rdi, [r12 + rsi]
    rdi = v5091;

    // 0x14172edd5: sub r8, rdi
    r8 = t76;

    // 0x14172edf3: mov r14, r15
    r14 = v5232;

    // 0x14172edf6: mov rdx, r15
    rdx = v5232;

    // 0x14172edf9: xor r14, r11
    r14 = v5372;

    // 0x14172ee00: mov rcx, r14
    rcx = v5385;

    // 0x14172ee07: mov r15, r14
    r15 = v5385;

    // 0x14172ee0e: shr r15, cl
    r15 = v5400;

    // 0x14172ee1a: mov r14, rax
    r14 = v5325;

    // 0x14172ee3d: mov r15, r11
    r15 = v5457;

    // 0x14172ee4e: xor rdx, r11
    rdx = v5477;

    // 0x14172ee55: mov rcx, rdx
    rcx = v5486;

    // 0x14172ee5c: mov rax, rdx
    rax = v5486;

    // 0x14172ee77: mov r9, rax
    r9 = v5526;

    // 0x14172ee7a: sub r9, r12
    r9 = t77;

    // 0x14172ee7d: sub r9, rsi
    r9 = v5546;

    // 0x14172ee80: sub r9, r8
    r9 = v5554;

    // 0x14172ee8d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3602;

    // 0x14172ee91: xor rbx, r11
    rbx = v5570;

    // 0x14172ee98: mov rcx, rbx
    rcx = v5581;

    // 0x14172ee9f: mov rax, rbx
    rax = v5581;

    // 0x14172eea6: shr rax, cl
    rax = v5596;

    // 0x14172eeb3: add rcx, r9
    rcx = t78;

    // 0x14172eeb6: mov r9, qword ptr [rbp - 0x20]
    r9 = v3987;

    // 0x14172eed3: sub rax, r12
    rax = t79;

    // 0x14172eed6: sub rax, rsi
    rax = v5669;

    // 0x14172eedd: sub rax, r8
    rax = v5677;

    // 0x14172eee0: sub rax, rcx
    rax = v5689;

    // 0x14172eeed: add rdx, rax
    rdx = t80;

    // 0x14172eef0: add rdi, qword ptr [rbp - 0x98]
    rdi = t81;

    // 0x14172eef7: add rdi, r8
    rdi = v5715;

    // 0x14172eefa: add rdi, rcx
    rdi = v5723;

    // 0x14172ef07: add rax, rdi
    rax = t82;

    // 0x14172ef0e: add rax, rdx
    rax = v5741;

    // 0x14172ef37: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3524;

    // 0x14172ef3e: mov rdx, r12
    rdx = v5802;

    // 0x14172ef41: and rdx, r8
    rdx = t83;

    // 0x14172ef44: add rdx, rdx
    rdx = t84;

    // 0x14172ef47: add r8, r12
    r8 = t85;

    // 0x14172ef4a: mov rcx, r8
    rcx = v5821;

    // 0x14172ef4d: sub r8, rdx
    r8 = t86;

    // 0x14172ef5a: mov rdx, r12
    rdx = v5802;

    // 0x14172ef5d: and rdx, rsi
    rdx = t87;

    // 0x14172ef60: and rcx, rsi
    rcx = t88;

    // 0x14172ef63: and r8, rsi
    r8 = t89;

    // 0x14172ef73: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3485;

    // 0x14172ef77: add rsi, rdi
    rsi = t90;

    // 0x14172ef7a: mov r9, rdi
    r9 = v5866;

    // 0x14172ef81: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5876;

    // 0x14172ef86: mov r11, rsi
    r11 = v5897;

    // 0x14172ef8d: mov rsi, r12
    rsi = v5802;

    // 0x14172ef90: shr rsi, 0x28
    rsi = t91;

    // 0x14172ef94: mov rdi, r12
    rdi = v5802;

    // 0x14172ef97: shr rdi, 0x27
    rdi = t92;

    // 0x14172ef9b: and edi, 0xe90ed4
    rdi = t93;

    // 0x14172efa6: seta bl
    rbx = t94;

    // 0x14172efa9: or ebx, edi
    rbx = t95;

    // 0x14172efae: adc esi, 0
    rsi = t96;

    // 0x14172efb1: sub esi, ebx
    rsi = t97;

    // 0x14172efb3: add esi, 0x74876a
    rsi = t98;

    // 0x14172efb9: shl rsi, 0x28
    rsi = t99;

    // 0x14172efbd: mov rbx, r9
    rbx = v5884;

    // 0x14172efc0: sub rbx, r11
    rbx = t100;

    // 0x14172efc3: add r8, rbx
    r8 = t101;

    // 0x14172efc6: add r8, rsi
    r8 = t102;

    // 0x14172efc9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4898;

    // 0x14172efcd: or rcx, r10
    rcx = v6033;

    // 0x14172efd4: imul r8, rcx
    r8 = t103;

    // 0x14172efd8: mov ecx, r12d
    rcx = t104;

    // 0x14172efe0: and ecx, edi
    rcx = t105;

    // 0x14172efe5: mov ecx, r12d
    rcx = t106;

    // 0x14172efe8: and ecx, 0x190afb
    rcx = t107;

    // 0x14172efee: add ecx, ecx
    rcx = t108;

    // 0x14172eff5: lea esi, [r12 + rdx]
    rsi = t109;

    // 0x14172eff9: and esi, edi
    rsi = t110;

    // 0x14172effb: neg ecx
    rcx = t111;

    // 0x14172effd: lea r11d, [r12 + rcx]
    r11 = t112;

    // 0x14172f001: add r11d, 0x590afb
    r11 = t113;

    // 0x14172f00d: and r11d, ecx
    r11 = t114;

    // 0x14172f010: mov r15, r12
    r15 = v5802;

    // 0x14172f013: shr r15, 0x17
    r15 = t115;

    // 0x14172f017: mov edi, r15d
    rdi = t116;

    // 0x14172f01a: and edi, ecx
    rdi = t117;

    // 0x14172f025: mov rcx, r12
    rcx = v5802;

    // 0x14172f028: shr rcx, 0x16
    rcx = t118;

    // 0x14172f033: mov r9d, ecx
    r9 = t119;

    // 0x14172f036: and r9d, 0x4782a3
    r9 = t120;

    // 0x14172f042: setb r10b
    r10 = t121;

    // 0x14172f04b: seta dil
    rdi = t122;

    // 0x14172f04f: lea esi, [r10 + r15]
    rsi = t123;

    // 0x14172f058: lea ecx, [rsi + rax]
    rcx = t124;

    // 0x14172f05b: mov edx, ecx
    rdx = t124;

    // 0x14172f05d: sub ecx, r9d
    rcx = t125;

    // 0x14172f060: sub ecx, edi
    rcx = t126;

    // 0x14172f062: mov r14d, ecx
    r14 = t126;

    // 0x14172f065: shl rcx, 0x17
    rcx = t127;

    // 0x14172f069: or r11, rcx
    r11 = t128;

    // 0x14172f06c: and edx, r13d
    rdx = t129;

    // 0x14172f06f: and r14d, r13d
    r14 = t130;

    // 0x14172f072: mov rax, r12
    rax = v5802;

    // 0x14172f075: shr rax, 0x2e
    rax = t131;

    // 0x14172f079: mov r13, rax
    r13 = v6297;

    // 0x14172f083: mov rax, r12
    rax = v5802;

    // 0x14172f086: shr rax, 0x2d
    rax = t132;

    // 0x14172f091: mov ecx, eax
    rcx = t133;

    // 0x14172f093: and ecx, 0x5bfb
    rcx = t134;

    // 0x14172f0a1: sete al
    rax = t135;

    // 0x14172f0a4: and eax, r10d
    rax = t136;

    // 0x14172f0b1: setb r10b
    r10 = t137;

    // 0x14172f0b5: or r10d, eax
    r10 = t138;

    // 0x14172f0b8: add r9d, edi
    r9 = t139;

    // 0x14172f0bb: neg r9d
    r9 = t140;

    // 0x14172f0c7: sete al
    rax = t141;

    // 0x14172f0ca: and eax, edi
    rax = t142;

    // 0x14172f0d1: seta sil
    rsi = t143;

    // 0x14172f0d5: or esi, eax
    rsi = t144;

    // 0x14172f0d7: add esi, ecx
    rsi = t145;

    // 0x14172f0d9: add r10d, r13d
    r10 = t146;

    // 0x14172f0dc: sub r10d, esi
    r10 = t147;

    // 0x14172f0df: add r10d, 0x22dfd
    r10 = t148;

    // 0x14172f0e6: shl r10, 0x2e
    r10 = t149;

    // 0x14172f0f4: and r11, rax
    r11 = t150;

    // 0x14172f0f7: or r11, r10
    r11 = t151;

    // 0x14172f104: mov rax, qword ptr [rbp - 0x38]
    rax = v3485;

    // 0x14172f108: imul r9, rax
    r9 = t152;

    // 0x14172f116: imul rdx, rax
    rdx = t153;

    // 0x14172f12b: sub rbx, r8
    rbx = t154;

    // 0x14172f12e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5866;

    // 0x14172f132: add r9, rcx
    r9 = t155;

    // 0x14172f135: mov rax, qword ptr [rbp - 0x10]
    rax = v5897;

    // 0x14172f139: sub r9, rax
    r9 = t156;

    // 0x14172f13c: sub r9, r8
    r9 = t157;

    // 0x14172f13f: add rdx, rcx
    rdx = t158;

    // 0x14172f142: sub rdx, rax
    rdx = t159;

    // 0x14172f145: sub rdx, r8
    rdx = t160;

    // 0x14172f148: add rax, rdi
    rax = t161;

    // 0x14172f14b: add rax, r8
    rax = t162;

    // 0x14172f14e: add rbx, r11
    rbx = t163;

    // 0x14172f151: mov r10, qword ptr [rbp - 0x28]
    r10 = v5346;

    // 0x14172f159: sub r9, rbx
    r9 = v6577;

    // 0x14172f15c: sub rdx, rbx
    rdx = v6601;

    // 0x14172f15f: add rax, rbx
    rax = v6617;

    // 0x14172f162: mov r14, qword ptr [rbp - 0x68]
    r14 = v5457;

    // 0x14172f16a: sub rdx, r9
    rdx = v6647;

    // 0x14172f16d: add rax, r9
    rax = v6655;

    // 0x14172f175: add rax, rdx
    rax = v6677;

    // 0x14172f17c: mov eax, r12d
    rax = t164;

    // 0x14172f17f: and eax, 0xa04a008a
    rax = t165;

    // 0x14172f184: add rax, rax
    rax = t166;

    // 0x14172f18c: add rcx, r12
    rcx = t167;

    // 0x14172f18f: mov rdx, rcx
    rdx = v6729;

    // 0x14172f192: sub rcx, rax
    rcx = t168;

    // 0x14172f19f: mov rsi, r12
    rsi = v5802;

    // 0x14172f1a2: and rsi, r9
    rsi = t169;

    // 0x14172f1a5: and rdx, r9
    rdx = t170;

    // 0x14172f1a8: mov rax, r12
    rax = v5802;

    // 0x14172f1ab: shr rax, 0x22
    rax = t171;

    // 0x14172f1af: mov r8, r12
    r8 = v5802;

    // 0x14172f1b2: shr r8, 0x21
    r8 = t172;

    // 0x14172f1b6: and r8d, 0x2f8de360
    r8 = t173;

    // 0x14172f1bd: and rcx, r9
    rcx = t174;

    // 0x14172f1c5: seta bl
    rbx = t175;

    // 0x14172f1c8: or ebx, r8d
    rbx = t176;

    // 0x14172f1ce: adc eax, 0
    rax = t177;

    // 0x14172f1d1: sub eax, ebx
    rax = t178;

    // 0x14172f1d3: add eax, 0x17c6f1b0
    rax = t179;

    // 0x14172f1d8: shl rax, 0x22
    rax = t180;

    // 0x14172f1dc: or rax, rcx
    rax = t181;

    // 0x14172f1df: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3498;

    // 0x14172f1e3: sub rsi, rax
    rsi = t182;

    // 0x14172f1e6: mov r13, r10
    r13 = v6633;

    // 0x14172f1e9: or r13, qword ptr [rbp - 0x18]
    r13 = v4650;

    // 0x14172f1ed: or r13, r14
    r13 = v6884;

    // 0x14172f1f0: or r13, qword ptr [rbp - 8]
    r13 = t183;

    // 0x14172f1f4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3511;

    // 0x14172f1f8: mov r9, qword ptr [rbp - 0x30]
    r9 = v5866;

    // 0x14172f200: imul r8, r13
    r8 = t184;

    // 0x14172f204: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5622;

    // 0x14172f208: or r13, rcx
    r13 = v6898;

    // 0x14172f20b: imul r13, rsi
    r13 = t185;

    // 0x14172f20f: add r13, rax
    r13 = t186;

    // 0x14172f223: sub rax, r8
    rax = t187;

    // 0x14172f226: add r8, rdi
    r8 = t188;

    // 0x14172f22d: add r8, rax
    r8 = v6958;

    // 0x14172f23e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3602;

    // 0x14172f242: mov rsi, r8
    rsi = v6991;

    // 0x14172f245: xor rsi, rax
    rsi = v6989;

    // 0x14172f24c: mov rcx, rsi
    rcx = v7002;

    // 0x14172f253: mov rdx, rsi
    rdx = v7002;

    // 0x14172f267: xor r8, rdi
    r8 = v7031;

    // 0x14172f26e: mov rcx, r8
    rcx = v7040;

    // 0x14172f275: mov r9, r8
    r9 = v7040;

    // 0x14172f2a1: sub r11, r12
    r11 = t189;

    // 0x14172f2a8: add r11, r12
    r11 = v5802;

    // 0x14172f2be: and eax, r12d
    rax = t190;

    // 0x14172f2c1: lea r11d, [rcx + r12]
    r11 = t191;

    // 0x14172f2c5: add eax, eax
    rax = t192;

    // 0x14172f2c7: mov esi, r11d
    rsi = t191;

    // 0x14172f2ca: sub r11d, eax
    r11 = t193;

    // 0x14172f2cd: mov rdi, rcx
    rdi = v7151;

    // 0x14172f2d4: and edi, dword ptr [rbp - 0xb8]
    rdi = t194;

    // 0x14172f2df: and esi, eax
    rsi = t195;

    // 0x14172f2e1: and r11d, eax
    r11 = t196;

    // 0x14172f2ea: mov rdx, rcx
    rdx = v7151;

    // 0x14172f2ed: mov rax, rcx
    rax = v7151;

    // 0x14172f2f8: add r15d, edx
    r15 = t197;

    // 0x14172f300: seta cl
    rcx = t198;

    // 0x14172f309: seta r9b
    r9 = t199;

    // 0x14172f30d: add r15d, ecx
    r15 = t200;

    // 0x14172f310: mov ebx, r15d
    rbx = t200;

    // 0x14172f313: and ebx, r10d
    rbx = t201;

    // 0x14172f316: sub r15d, edi
    r15 = t202;

    // 0x14172f319: sub r15d, r9d
    r15 = t203;

    // 0x14172f31c: and r10d, r15d
    r10 = t204;

    // 0x14172f31f: shl r15, 0x17
    r15 = t205;

    // 0x14172f323: or r11, r15
    r11 = t206;

    // 0x14172f326: mov r8, rax
    r8 = v7231;

    // 0x14172f32d: and r8d, dword ptr [rbp - 0xb0]
    r8 = t207;

    // 0x14172f334: mov rsi, rax
    rsi = v7231;

    // 0x14172f341: seta r15b
    r15 = t208;

    // 0x14172f34f: mov r12, qword ptr [rbp - 0x50]
    r12 = v4067;

    // 0x14172f353: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4202;

    // 0x14172f35e: add edx, ecx
    rdx = t209;

    // 0x14172f368: sete al
    rax = t210;

    // 0x14172f36b: and eax, ecx
    rax = t211;

    // 0x14172f36d: or eax, r15d
    rax = t212;

    // 0x14172f375: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3302;

    // 0x14172f37c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5753;

    // 0x14172f383: mov r10, qword ptr [rbp - 0x10]
    r10 = v6689;

    // 0x14172f38f: mov r10, qword ptr [rbp - 0x60]
    r10 = v6970;

    // 0x14172f397: mov r10, rdx
    r10 = v7469;

    // 0x14172f39a: seta cl
    rcx = t213;

    // 0x14172f39d: add edi, r9d
    rdi = t214;

    // 0x14172f3a0: neg edi
    rdi = t215;

    // 0x14172f3aa: sete dl
    rdx = t216;

    // 0x14172f3ad: and edx, r9d
    rdx = t217;

    // 0x14172f3b0: or edx, ecx
    rdx = t218;

    // 0x14172f3b2: add edx, r8d
    rdx = t219;

    // 0x14172f3b5: add esi, dword ptr [rbp - 0xc0]
    rsi = t220;

    // 0x14172f3bb: add esi, eax
    rsi = t221;

    // 0x14172f3bd: sub esi, edx
    rsi = t222;

    // 0x14172f3c9: and r11, rax
    r11 = t223;

    // 0x14172f3cc: shl rsi, 0x2e
    rsi = t224;

    // 0x14172f3d0: or r11, rsi
    r11 = t225;

    // 0x14172f3dd: imul rax, r11
    rax = t226;

    // 0x14172f3e1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7130;

    // 0x14172f3e5: sub r11, rdx
    r11 = t227;

    // 0x14172f3e8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5457;

    // 0x14172f3f0: sub rax, rdx
    rax = t228;

    // 0x14172f3f3: add rdx, r11
    rdx = v7640;

    // 0x14172f3f6: sub rax, r11
    rax = v7656;

    // 0x14172f3f9: mov r12, qword ptr [rbp - 0x20]
    r12 = v5622;

    // 0x14172f401: add rax, rdx
    rax = v7664;

    // 0x14172f404: mov r8, r10
    r8 = v7521;

    // 0x14172f40e: mov rax, rcx
    rax = v7650;

    // 0x14172f411: mov rbx, rcx
    rbx = v7650;

    // 0x14172f414: mov r10, qword ptr [rbp - 0x28]
    r10 = v5346;

    // 0x14172f418: or rax, r10
    rax = v7711;

    // 0x14172f41b: mov rcx, rax
    rcx = v7713;

    // 0x14172f41e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3550;

    // 0x14172f437: add rdx, rdi
    rdx = v7722;

    // 0x14172f444: imul rsi, rdi
    rsi = t229;

    // 0x14172f456: add rdi, rsi
    rdi = v7744;

    // 0x14172f45d: add rdi, rdx
    rdi = v7734;

    // 0x14172f467: mov r14, r8
    r14 = v7694;

    // 0x14172f474: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3091;

    // 0x14172f483: or rdx, qword ptr [rbp - 0x118]
    rdx = v2815;

    // 0x14172f498: mov r13, qword ptr [rbp - 0x88]
    r13 = v3563;

    // 0x14172f4a3: mov r11, qword ptr [rbp - 8]
    r11 = v6035;

    // 0x14172f4a7: or rdx, r11
    rdx = v7826;

    // 0x14172f4c0: add rcx, r8
    rcx = v7822;

    // 0x14172f4cb: add rdx, r9
    rdx = v7859;

    // 0x14172f4ea: add rsi, rdx
    rsi = v7873;

    // 0x14172f4f1: sub rdx, rsi
    rdx = v7863;

    // 0x14172f4f4: mov r8, qword ptr [rbp - 0x30]
    r8 = v7151;

    // 0x14172f4f8: add r8, rdx
    r8 = v7907;

    // 0x14172f4fb: add rdi, rdx
    rdi = v7883;

    // 0x14172f502: sub rdi, r8
    rdi = v7917;

    // 0x14172f512: add rsi, rcx
    rsi = v7847;

    // 0x14172f515: add rsi, r8
    rsi = v7925;

    // 0x14172f51c: add rsi, rdx
    rsi = v7963;

    // 0x14172f526: or rax, r12
    rax = v7680;

    // 0x14172f533: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3122;

    // 0x14172f53a: imul rcx, rdx
    rcx = t230;

    // 0x14172f542: add rcx, rdx
    rcx = v7995;

    // 0x14172f545: mov r12, qword ptr [rbp - 0x70]
    r12 = v3602;

    // 0x14172f549: mov rsi, r12
    rsi = v8013;

    // 0x14172f54c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3576;

    // 0x14172f553: sub rsi, rdi
    rsi = t231;

    // 0x14172f556: mov rdx, r11
    rdx = v7826;

    // 0x14172f559: or rdx, qword ptr [rbp - 0x18]
    rdx = t232;

    // 0x14172f561: imul rsi, rdx
    rsi = t233;

    // 0x14172f56f: imul rdx, rdi
    rdx = t234;

    // 0x14172f573: add rdi, rsi
    rdi = t235;

    // 0x14172f576: sub rdx, rsi
    rdx = t236;

    // 0x14172f57d: add rdx, rdi
    rdx = v8057;

    // 0x14172f585: mov r14, r13
    r14 = v7820;

    // 0x14172f58b: mov rbx, r13
    rbx = v7820;

    // 0x14172f59c: mov rax, rdi
    rax = v8112;

    // 0x14172f5aa: mov rsi, r11
    rsi = v8125;

    // 0x14172f5b8: add rsi, r10
    rsi = v8138;

    // 0x14172f5bb: mov r9, rsi
    r9 = v8142;

    // 0x14172f5be: add rsi, rax
    rsi = v8118;

    // 0x14172f5ce: add r15, r15
    r15 = v8162;

    // 0x14172f5db: add rax, rsi
    rax = v8177;

    // 0x14172f5de: mov r8, rax
    r8 = v8179;

    // 0x14172f5e1: sub rax, r15
    rax = v8179;

    // 0x14172f620: mov rbx, rsi
    rbx = v8152;

    // 0x14172f633: mov rsi, r11
    rsi = v8271;

    // 0x14172f644: mov r13, qword ptr [rbp - 0x90]
    r13 = v3302;

    // 0x14172f69c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3589;

    // 0x14172f6a3: imul rax, rcx
    rax = t237;

    // 0x14172f6a7: sub rcx, rsi
    rcx = t238;

    // 0x14172f6aa: mov rdx, qword ptr [rbp - 8]
    rdx = v8029;

    // 0x14172f6ae: imul rdx, rcx
    rdx = t239;

    // 0x14172f6b2: add rsi, rdx
    rsi = t240;

    // 0x14172f6b5: sub r12, rsi
    r12 = t241;

    // 0x14172f6b8: mov r9, qword ptr [rbp - 0x28]
    r9 = v5346;

    // 0x14172f6c0: add rdx, r12
    rdx = v8478;

    // 0x14172f6c3: sub rcx, rdx
    rcx = t242;

    // 0x14172f6c6: sub rax, rsi
    rax = t243;

    // 0x14172f6c9: lea rdx, [rsi + r12]
    rdx = v8482;

    // 0x14172f6cd: sub rax, r12
    rax = v8520;

    // 0x14172f6d0: mov r10, qword ptr [rbp - 0x68]
    r10 = v5457;

    // 0x14172f6d8: add rdx, rcx
    rdx = v8528;

    // 0x14172f6db: sub rax, rcx
    rax = v8530;

    // 0x14172f6de: mov r11, qword ptr [rbp - 0x20]
    r11 = v5622;

    // 0x14172f6e6: add rax, rdx
    rax = v8544;

    // 0x14172f701: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5055;

    // 0x14172f70c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5526;

    // 0x14172f713: sub rdx, rax
    rdx = v8601;

    // 0x14172f727: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5651;

    // 0x14172f72e: sub rdx, rax
    rdx = v8625;

    // 0x14172f731: sub rdx, rcx
    rdx = v8627;

    // 0x14172f734: mov rsi, rdx
    rsi = v8635;

    // 0x14172f744: add rax, qword ptr [rbp - 0x98]
    rax = v3472;

    // 0x14172f74b: add rax, rcx
    rax = v8655;

    // 0x14172f75f: add rcx, rdx
    rcx = v8673;

    // 0x14172f773: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4566;

    // 0x14172f796: add rcx, rdx
    rcx = v8718;

    // 0x14172f799: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8720;

    // 0x14172f7ae: imul rsi, qword ptr [rbp - 0x48]
    rsi = t244;

    // 0x14172f7b3: sub rdx, rsi
    rdx = t245;

    // 0x14172f7c0: add rdi, rdx
    rdi = t246;

    // 0x14172f7c7: sub rdx, rdi
    rdx = v8754;

    // 0x14172f7d4: add r8, rdx
    r8 = t247;

    // 0x14172f7db: sub rdx, r8
    rdx = v8776;

    // 0x14172f7e8: add r9, rdx
    r9 = t248;

    // 0x14172f7ef: sub rdx, r9
    rdx = v8798;

    // 0x14172f7fc: add r10, rdx
    r10 = t249;

    // 0x14172f803: add rax, qword ptr [rbp - 0xa0]
    rax = v3537;

    // 0x14172f80d: add rax, rsi
    rax = t250;

    // 0x14172f810: add rax, rdi
    rax = v8858;

    // 0x14172f813: add rax, r8
    rax = v8866;

    // 0x14172f816: add rax, r9
    rax = v8874;

    // 0x14172f819: add rax, r10
    rax = v8882;

    // 0x14172f826: add rcx, rax
    rcx = t251;

    // 0x14172f829: add rcx, qword ptr [rbp - 0x40]
    rcx = t252;

    // 0x14172f82d: mov r12, r13
    r12 = v8322;

    // 0x14172f837: pop rbp
    rbp = v2057;

    // 0x140453b29: mov rsp, r12
    rsp = v8916;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7484;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6928;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7508;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7686;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7766;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7967;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8005;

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
    rdi = v8077;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8566;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fce5: mov rax, rcx
    rax = v8944;

    // 0x14000fce8: movabs r12, 0xba043e2e0f619b90
    r12 = 0xba043e2e0f619b90;

    // 0x14000fd06: mov r8, rcx
    r8 = v8944;

    // 0x14000fd09: imul r8, rdx
    r8 = t253;

    // 0x14000fd0d: mov r15, r8
    r15 = v9136;

    // 0x14000fd10: shr r15, 0x20
    r15 = t254;

    // 0x14000fd14: mov rcx, r8
    rcx = v9136;

    // 0x14000fd17: shr rcx, 0x3c
    rcx = t255;

    // 0x14000fd1b: shr r15, cl
    r15 = t256;

    // 0x14000fd1e: xor r15, r8
    r15 = t257;

    // 0x14000fd21: imul r15, rdx
    r15 = t258;

    // 0x14000fd25: xor r15, rax
    r15 = t259;

    // 0x14000fd2d: xor r14d, r14d
    r14 = 0x0;

    // 0x14000fd34: xchg rbx, r8
    rbx = v9136;
    r8 = v9130;

    // 0x14000fd39: xchg rbx, r8
    rbx = v9209;
    r8 = v9212;

    // 0x14000fd53: imul rax, r15
    rax = t260;

    // 0x14000fd61: xor rsi, rax
    rsi = t261;

    // 0x14000fd64: lea rdi, [rsp + 0x7b]
    rdi = 0x7fff001fefab;

    // 0x14000fd69: mov rcx, rdi
    rcx = v9255;

    // 0x14000fd6e: mov r8, rsi
    r8 = v9248;

    // 0x14027c200: mov rax, rcx
    rax = v9257;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001feea0;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t262;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t263;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c0d7b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140193806: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140193817: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14172e563: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14172e592: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1089f3da685926b9;

    // 0x14172e598: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2815;

    // 0x14172e5ab: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1089f3da685926ba;

    // 0x14172e5b1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2845;

    // 0x14172e5f2: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc90ff20968900166;

    // 0x14172e5f8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2926;

    // 0x14172e601: mov edi, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x14172e603: and edi, edx
    *(bytes<0>*)<sym> = t349;

    // 0x14172e605: lea esi, [rcx + 0x20]
    *(bytes<0>*)<sym> = t350;

    // 0x14172e608: and esi, edx
    *(bytes<0>*)<sym> = t351;

    // 0x14172e611: mov ebx, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x14172e614: and ebx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x14172e616: cmp esi, edi
    *(bytes<0>*)<sym> = t354;

    // 0x14172e618: adc r8d, 0
    *(bytes<0>*)<sym> = t355;

    // 0x14172e61f: and edi, edx
    *(bytes<0>*)<sym> = t356;

    // 0x14172e62c: cmp edi, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x14172e62e: adc ecx, 0
    *(bytes<0>*)<sym> = t358;

    // 0x14172e65f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14172e674: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t359;
    *(uint8_t*)0x7fff001fed26 = t360;
    *(uint8_t*)0x7fff001fed25 = t361;
    *(uint8_t*)0x7fff001fed24 = t362;
    *(uint8_t*)0x7fff001fed23 = t363;
    *(uint8_t*)0x7fff001fed22 = t364;
    *(uint8_t*)0x7fff001fed21 = t365;
    *(uint64_t*)0x7fff001fed20 = v3122;

    // 0x14172e67b: movzx edx, cl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x14172e700: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t368;
    *(uint8_t*)0x7fff001fee1e = t369;
    *(uint8_t*)0x7fff001fee1d = t370;
    *(uint8_t*)0x7fff001fee1c = t371;
    *(uint8_t*)0x7fff001fee1b = t372;
    *(uint8_t*)0x7fff001fee1a = t373;
    *(uint8_t*)0x7fff001fee19 = t374;
    *(uint64_t*)0x7fff001fee18 = v3137;

    // 0x14172e748: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3353;

    // 0x14172e78f: cmp r12, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x14172e792: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v3302;

    // 0x14172e79d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x40;
    *(uint8_t*)0x7fff001fed9e = 0xf2;
    *(uint8_t*)0x7fff001fed9d = 0x8e;
    *(uint8_t*)0x7fff001fed9c = 0xdd;
    *(uint8_t*)0x7fff001fed9b = 0xcd;
    *(uint8_t*)0x7fff001fed9a = 0xaf;
    *(uint8_t*)0x7fff001fed99 = 0x8e;
    *(uint64_t*)0x7fff001fed98 = v3472;

    // 0x14172e7a8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t376;
    *(uint8_t*)0x7fff001fedfe = t377;
    *(uint8_t*)0x7fff001fedfd = t378;
    *(uint8_t*)0x7fff001fedfc = t379;
    *(uint8_t*)0x7fff001fedfb = t380;
    *(uint8_t*)0x7fff001fedfa = t381;
    *(uint8_t*)0x7fff001fedf9 = t382;
    *(uint64_t*)0x7fff001fedf8 = v3485;

    // 0x14172e7b0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t383;
    *(uint8_t*)0x7fff001fedde = t384;
    *(uint8_t*)0x7fff001feddd = t385;
    *(uint8_t*)0x7fff001feddc = t386;
    *(uint8_t*)0x7fff001feddb = t387;
    *(uint8_t*)0x7fff001fedda = t388;
    *(uint8_t*)0x7fff001fedd9 = t389;
    *(uint64_t*)0x7fff001fedd8 = v3498;

    // 0x14172e7b8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3511;

    // 0x14172e7c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t390;
    *(uint8_t*)0x7fff001fed6e = t391;
    *(uint8_t*)0x7fff001fed6d = t392;
    *(uint8_t*)0x7fff001fed6c = t393;
    *(uint8_t*)0x7fff001fed6b = t394;
    *(uint8_t*)0x7fff001fed6a = t395;
    *(uint8_t*)0x7fff001fed69 = t396;
    *(uint64_t*)0x7fff001fed68 = v3524;

    // 0x14172e7d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3537;

    // 0x14172e7df: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t397;
    *(uint8_t*)0x7fff001fed36 = t398;
    *(uint8_t*)0x7fff001fed35 = t399;
    *(uint8_t*)0x7fff001fed34 = t400;
    *(uint8_t*)0x7fff001fed33 = t401;
    *(uint8_t*)0x7fff001fed32 = t402;
    *(uint8_t*)0x7fff001fed31 = t403;
    *(uint64_t*)0x7fff001fed30 = v3550;

    // 0x14172e7ed: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3563;

    // 0x14172e7fb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v3576;

    // 0x14172e809: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t411;
    *(uint8_t*)0x7fff001fed16 = t412;
    *(uint8_t*)0x7fff001fed15 = t413;
    *(uint8_t*)0x7fff001fed14 = t414;
    *(uint8_t*)0x7fff001fed13 = t415;
    *(uint8_t*)0x7fff001fed12 = t416;
    *(uint8_t*)0x7fff001fed11 = t417;
    *(uint64_t*)0x7fff001fed10 = v3589;

    // 0x14172e81c: and eax, r14d
    *(bytes<0>*)<sym> = t418;

    // 0x14172e822: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t419;
    *(uint8_t*)0x7fff001fedee = t420;
    *(uint8_t*)0x7fff001feded = t421;
    *(uint8_t*)0x7fff001fedec = t422;
    *(uint8_t*)0x7fff001fedeb = t423;
    *(uint8_t*)0x7fff001fedea = t424;
    *(uint8_t*)0x7fff001fede9 = t425;
    *(uint64_t*)0x7fff001fede8 = v3609;

    // 0x14172e8d0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x14172e8f6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3775;

    // 0x14172e952: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14172e960: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3987;

    // 0x14172e994: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t426;
    *(uint8_t*)0x7fff001fede6 = t427;
    *(uint8_t*)0x7fff001fede5 = t428;
    *(uint8_t*)0x7fff001fede4 = t429;
    *(uint8_t*)0x7fff001fede3 = t430;
    *(uint8_t*)0x7fff001fede2 = t431;
    *(uint8_t*)0x7fff001fede1 = t432;
    *(uint64_t*)0x7fff001fede0 = v4067;

    // 0x14172e9d3: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x56;
    *(uint8_t*)0x7fff001fedb6 = 0xaa;
    *(uint8_t*)0x7fff001fedb5 = 0x89;
    *(uint8_t*)0x7fff001fedb4 = 0x34;
    *(uint8_t*)0x7fff001fedb3 = 0x50;
    *(uint8_t*)0x7fff001fedb2 = 0x79;
    *(uint8_t*)0x7fff001fedb1 = 0xce;
    *(uint64_t*)0x7fff001fedb0 = v3091;

    // 0x14172ea08: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xfc;
    *(uint64_t*)0x7fff001fed48 = v4202;

    // 0x14172eb3a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x715292d685f7a696;

    // 0x14172eb4a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4566;

    // 0x14172eb8b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4650;

    // 0x14172ec5e: and edx, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x14172ec61: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t434;
    *(uint8_t*)0x7fff001fedee = t435;
    *(uint8_t*)0x7fff001feded = t436;
    *(uint8_t*)0x7fff001fedec = t437;
    *(uint8_t*)0x7fff001fedeb = t438;
    *(uint8_t*)0x7fff001fedea = t439;
    *(uint8_t*)0x7fff001fede9 = t440;
    *(uint64_t*)0x7fff001fede8 = v4898;

    // 0x14172ecae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f7cfac96bc82c3e;

    // 0x14172eceb: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x8b;
    *(uint8_t*)0x7fff001fed46 = 0xd2;
    *(uint8_t*)0x7fff001fed45 = 0xa8;
    *(uint8_t*)0x7fff001fed44 = 0x2c;
    *(uint8_t*)0x7fff001fed43 = 0xb0;
    *(uint8_t*)0x7fff001fed42 = 0x9f;
    *(uint8_t*)0x7fff001fed41 = 0x58;
    *(uint64_t*)0x7fff001fed40 = v5073;

    // 0x14172edb3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5055;

    // 0x14172eddb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5346;

    // 0x14172ee2a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x62b7be39a85fcd00;

    // 0x14172ee40: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5457;

    // 0x14172ee70: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x83;
    *(uint8_t*)0x7fff001fed56 = 0x9e;
    *(uint8_t*)0x7fff001fed55 = 0x2c;
    *(uint8_t*)0x7fff001fed54 = 0x85;
    *(uint8_t*)0x7fff001fed53 = 0xf8;
    *(uint8_t*)0x7fff001fed52 = 0xc1;
    *(uint8_t*)0x7fff001fed51 = 0x62;
    *(uint64_t*)0x7fff001fed50 = v5526;

    // 0x14172eebd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5622;

    // 0x14172eecc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x9e;
    *(uint8_t*)0x7fff001fed5e = 0xed;
    *(uint8_t*)0x7fff001fed5d = 0xbe;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x2d;
    *(uint8_t*)0x7fff001fed5a = 0x9a;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v5651;

    // 0x14172ef11: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v5753;

    // 0x14172ef26: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x89;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0x21;
    *(uint8_t*)0x7fff001fed8b = 0x31;
    *(uint8_t*)0x7fff001fed8a = 0xf7;
    *(uint8_t*)0x7fff001fed89 = 0x18;
    *(uint64_t*)0x7fff001fed88 = v5781;

    // 0x14172ef7d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5866;

    // 0x14172ef89: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v5897;

    // 0x14172ef9b: and edi, 0xe90ed4
    *(bytes<0>*)<sym> = t455;

    // 0x14172efa3: cmp r8, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x14172efa9: or ebx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x14172efab: cmp rcx, rdx
    *(bytes<0>*)<sym> = t458;

    // 0x14172efae: adc esi, 0
    *(bytes<0>*)<sym> = t459;

    // 0x14172efb1: sub esi, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x14172efb3: add esi, 0x74876a
    *(bytes<0>*)<sym> = t461;

    // 0x14172efd0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t462;
    *(uint8_t*)0x7fff001fee2e = t463;
    *(uint8_t*)0x7fff001fee2d = t464;
    *(uint8_t*)0x7fff001fee2c = t465;
    *(uint8_t*)0x7fff001fee2b = t438;
    *(uint8_t*)0x7fff001fee2a = t439;
    *(uint8_t*)0x7fff001fee29 = t440;
    *(uint64_t*)0x7fff001fee28 = v6035;

    // 0x14172efd8: mov ecx, r12d
    *(bytes<0>*)<sym> = t466;

    // 0x14172efe0: and ecx, edi
    *(bytes<0>*)<sym> = t467;

    // 0x14172efe2: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint32_t*)0x7fff001fedbc = v6062;

    // 0x14172efe5: mov ecx, r12d
    *(bytes<0>*)<sym> = t466;

    // 0x14172efe8: and ecx, 0x190afb
    *(bytes<0>*)<sym> = t472;

    // 0x14172efee: add ecx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x14172eff5: lea esi, [r12 + rdx]
    *(bytes<0>*)<sym> = t474;

    // 0x14172eff9: and esi, edi
    *(bytes<0>*)<sym> = t475;

    // 0x14172effb: neg ecx
    *(bytes<0>*)<sym> = t476;

    // 0x14172effd: lea r11d, [r12 + rcx]
    *(bytes<0>*)<sym> = t477;

    // 0x14172f001: add r11d, 0x590afb
    *(bytes<0>*)<sym> = t478;

    // 0x14172f00d: and r11d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x14172f017: mov edi, r15d
    *(bytes<0>*)<sym> = t480;

    // 0x14172f01a: and edi, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x14172f01c: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = t482;
    *(uint8_t*)0x7fff001fedba = t483;
    *(uint8_t*)0x7fff001fedb9 = t484;
    *(uint8_t*)0x7fff001fedb8 = t485;
    *(uint32_t*)0x7fff001fedb8 = v6153;

    // 0x14172f02c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t486;
    *(uint8_t*)0x7fff001fed7e = t487;
    *(uint8_t*)0x7fff001fed7d = t488;
    *(uint8_t*)0x7fff001fed7c = t489;
    *(uint8_t*)0x7fff001fed7b = t490;
    *(uint8_t*)0x7fff001fed7a = t491;
    *(uint8_t*)0x7fff001fed79 = t492;
    *(uint64_t*)0x7fff001fed78 = v6172;

    // 0x14172f033: mov r9d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x14172f036: and r9d, 0x4782a3
    *(bytes<0>*)<sym> = t494;

    // 0x14172f040: cmp esi, edx
    *(bytes<0>*)<sym> = t495;

    // 0x14172f048: cmp r11d, esi
    *(bytes<0>*)<sym> = t496;

    // 0x14172f04f: lea esi, [r10 + r15]
    *(bytes<0>*)<sym> = t497;

    // 0x14172f058: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t498;

    // 0x14172f05d: sub ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x14172f060: sub ecx, edi
    *(bytes<0>*)<sym> = t500;

    // 0x14172f06c: and edx, r13d
    *(bytes<0>*)<sym> = t501;

    // 0x14172f06f: and r14d, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x14172f07c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t503;
    *(uint8_t*)0x7fff001fed76 = t504;
    *(uint8_t*)0x7fff001fed75 = t505;
    *(uint8_t*)0x7fff001fed74 = t506;
    *(uint8_t*)0x7fff001fed73 = t507;
    *(uint8_t*)0x7fff001fed72 = t508;
    *(uint8_t*)0x7fff001fed71 = t509;
    *(uint64_t*)0x7fff001fed70 = v6297;

    // 0x14172f08a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t510;
    *(uint8_t*)0x7fff001fed86 = t511;
    *(uint8_t*)0x7fff001fed85 = t512;
    *(uint8_t*)0x7fff001fed84 = t513;
    *(uint8_t*)0x7fff001fed83 = t514;
    *(uint8_t*)0x7fff001fed82 = t515;
    *(uint8_t*)0x7fff001fed81 = t516;
    *(uint64_t*)0x7fff001fed80 = v6319;

    // 0x14172f091: mov ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x14172f093: and ecx, 0x5bfb
    *(bytes<0>*)<sym> = t518;

    // 0x14172f09b: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t519;

    // 0x14172f0a4: and eax, r10d
    *(bytes<0>*)<sym> = t520;

    // 0x14172f0af: cmp edx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x14172f0b5: or r10d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x14172f0b8: add r9d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x14172f0bb: neg r9d
    *(bytes<0>*)<sym> = t524;

    // 0x14172f0c0: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t525;

    // 0x14172f0ca: and eax, edi
    *(bytes<0>*)<sym> = t526;

    // 0x14172f0ce: cmp r14d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x14172f0d5: or esi, eax
    *(bytes<0>*)<sym> = t528;

    // 0x14172f0d7: add esi, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14172f0d9: add r10d, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x14172f0dc: sub r10d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x14172f0df: add r10d, 0x22dfd
    *(bytes<0>*)<sym> = t532;

    // 0x14172f178: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v6689;

    // 0x14172f17c: mov eax, r12d
    *(bytes<0>*)<sym> = t466;

    // 0x14172f17f: and eax, 0xa04a008a
    *(bytes<0>*)<sym> = t540;

    // 0x14172f1b6: and r8d, 0x2f8de360
    *(bytes<0>*)<sym> = t541;

    // 0x14172f1c2: cmp rcx, rdx
    *(bytes<0>*)<sym> = t542;

    // 0x14172f1c8: or ebx, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x14172f1cb: cmp rdx, rsi
    *(bytes<0>*)<sym> = t544;

    // 0x14172f1ce: adc eax, 0
    *(bytes<0>*)<sym> = t545;

    // 0x14172f1d1: sub eax, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x14172f1d3: add eax, 0x17c6f1b0
    *(bytes<0>*)<sym> = t547;

    // 0x14172f230: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v6970;

    // 0x14172f29d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xa6;
    *(uint8_t*)0x7fff001fedfe = 0x21;
    *(uint8_t*)0x7fff001fedfd = 0x5f;
    *(uint8_t*)0x7fff001fedfc = 0x75;
    *(uint8_t*)0x7fff001fedfb = 0x76;
    *(uint8_t*)0x7fff001fedfa = 0x61;
    *(uint8_t*)0x7fff001fedf9 = 0xa1;
    *(uint64_t*)0x7fff001fedf8 = v7100;

    // 0x14172f2ab: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t555;
    *(uint8_t*)0x7fff001fedde = t556;
    *(uint8_t*)0x7fff001feddd = t557;
    *(uint8_t*)0x7fff001feddc = t558;
    *(uint8_t*)0x7fff001feddb = t559;
    *(uint8_t*)0x7fff001fedda = t560;
    *(uint8_t*)0x7fff001fedd9 = t561;
    *(uint64_t*)0x7fff001fedd8 = v7130;

    // 0x14172f2be: and eax, r12d
    *(bytes<0>*)<sym> = t562;

    // 0x14172f2c1: lea r11d, [rcx + r12]
    *(bytes<0>*)<sym> = t563;

    // 0x14172f2c5: add eax, eax
    *(bytes<0>*)<sym> = t564;

    // 0x14172f2ca: sub r11d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x14172f2d4: and edi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t566;

    // 0x14172f2df: and esi, eax
    *(bytes<0>*)<sym> = t567;

    // 0x14172f2e1: and r11d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x14172f2f0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x8b;
    *(uint8_t*)0x7fff001fee06 = 0x7f;
    *(uint8_t*)0x7fff001fee05 = 0x71;
    *(uint8_t*)0x7fff001fee04 = 0xe0;
    *(uint8_t*)0x7fff001fee03 = 0xa8;
    *(uint8_t*)0x7fff001fee02 = 0xd9;
    *(uint8_t*)0x7fff001fee01 = 0xa;
    *(uint64_t*)0x7fff001fee00 = v7151;

    // 0x14172f2f8: add r15d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x14172f2fd: cmp dword ptr [rbp - 0x74], esi
    *(bytes<0>*)<sym> = t570;

    // 0x14172f306: cmp r11d, esi
    *(bytes<0>*)<sym> = t571;

    // 0x14172f30d: add r15d, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14172f313: and ebx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x14172f316: sub r15d, edi
    *(bytes<0>*)<sym> = t574;

    // 0x14172f319: sub r15d, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x14172f31c: and r10d, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x14172f32d: and r8d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t577;

    // 0x14172f33e: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = t578;

    // 0x14172f35a: mov qword ptr [rax + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v7400;

    // 0x14172f35e: add edx, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x14172f362: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t580;

    // 0x14172f36b: and eax, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x14172f36d: or eax, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x14172f372: cmp r10d, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x14172f380: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v7471;

    // 0x14172f387: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v7484;

    // 0x14172f38b: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v6928;

    // 0x14172f393: mov qword ptr [rdx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t605;
    *(uint8_t*)0x7fff001fee8e = t606;
    *(uint8_t*)0x7fff001fee8d = t607;
    *(uint8_t*)0x7fff001fee8c = t608;
    *(uint8_t*)0x7fff001fee8b = t609;
    *(uint8_t*)0x7fff001fee8a = t610;
    *(uint8_t*)0x7fff001fee89 = t611;
    *(uint64_t*)0x7fff001fee88 = v7508;

    // 0x14172f39d: add edi, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x14172f3a0: neg edi
    *(bytes<0>*)<sym> = t613;

    // 0x14172f3a4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t614;

    // 0x14172f3ad: and edx, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x14172f3b0: or edx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x14172f3b2: add edx, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x14172f3b5: add esi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t618;

    // 0x14172f3bb: add esi, eax
    *(bytes<0>*)<sym> = t619;

    // 0x14172f3bd: sub esi, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14172f407: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t621;
    *(uint8_t*)0x7fff001feece = t622;
    *(uint8_t*)0x7fff001feecd = t623;
    *(uint8_t*)0x7fff001feecc = t624;
    *(uint8_t*)0x7fff001feecb = t625;
    *(uint8_t*)0x7fff001feeca = t626;
    *(uint8_t*)0x7fff001feec9 = t627;
    *(uint64_t*)0x7fff001feec8 = v7686;

    // 0x14172f460: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v7766;

    // 0x14172f51f: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7967;

    // 0x14172f55d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t635;
    *(uint8_t*)0x7fff001fee2e = t636;
    *(uint8_t*)0x7fff001fee2d = t637;
    *(uint8_t*)0x7fff001fee2c = t638;
    *(uint8_t*)0x7fff001fee2b = t639;
    *(uint8_t*)0x7fff001fee2a = t640;
    *(uint8_t*)0x7fff001fee29 = t641;
    *(uint64_t*)0x7fff001fee28 = v8029;

    // 0x14172f63d: cmp r10, r9
    *(bytes<0>*)<sym> = v8138;

    // 0x14172f64b: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t642;
    *(uint8_t*)0x7fff001fef3e = t643;
    *(uint8_t*)0x7fff001fef3d = t644;
    *(uint8_t*)0x7fff001fef3c = t645;
    *(uint8_t*)0x7fff001fef3b = t646;
    *(uint8_t*)0x7fff001fef3a = t647;
    *(uint8_t*)0x7fff001fef39 = t648;
    *(uint64_t*)0x7fff001fef38 = v8005;

    // 0x14172f652: cmp r11, r9
    *(bytes<0>*)<sym> = v8271;

    // 0x14172f658: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t649;
    *(uint8_t*)0x7fff001fef9e = t650;
    *(uint8_t*)0x7fff001fef9d = t651;
    *(uint8_t*)0x7fff001fef9c = t652;
    *(uint8_t*)0x7fff001fef9b = t653;
    *(uint8_t*)0x7fff001fef9a = t654;
    *(uint8_t*)0x7fff001fef99 = t655;
    *(uint64_t*)0x7fff001fef98 = v8077;

    // 0x14172f677: cmp r8, rbx
    *(bytes<0>*)<sym> = v8289;

    // 0x14172f67f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14172f6e9: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t656;
    *(uint8_t*)0x7fff001fefb6 = t657;
    *(uint8_t*)0x7fff001fefb5 = t658;
    *(uint8_t*)0x7fff001fefb4 = t659;
    *(uint8_t*)0x7fff001fefb3 = t660;
    *(uint8_t*)0x7fff001fefb2 = t661;
    *(uint8_t*)0x7fff001fefb1 = t662;
    *(uint64_t*)0x7fff001fefb0 = v8566;

    // 0x14172f762: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8685;

    // 0x140453b2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x140453b31;

    // 0x140453b39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x140453b3d;

    // 0x14000fcd2: push r15
    *(uint8_t*)0x7fff001feff7 = t663;
    *(uint8_t*)0x7fff001feff6 = t664;
    *(uint8_t*)0x7fff001feff5 = t665;
    *(uint8_t*)0x7fff001feff4 = t666;
    *(uint8_t*)0x7fff001feff3 = t667;
    *(uint8_t*)0x7fff001feff2 = t668;
    *(uint8_t*)0x7fff001feff1 = t669;
    *(uint64_t*)0x7fff001feff0 = v8980;

    // 0x14000fcd4: push r14
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v8956;

    // 0x14000fcd6: push r13
    *(uint8_t*)0x7fff001fefe7 = t677;
    *(uint8_t*)0x7fff001fefe6 = t678;
    *(uint8_t*)0x7fff001fefe5 = t679;
    *(uint8_t*)0x7fff001fefe4 = t680;
    *(uint8_t*)0x7fff001fefe3 = t681;
    *(uint8_t*)0x7fff001fefe2 = t682;
    *(uint8_t*)0x7fff001fefe1 = t683;
    *(uint64_t*)0x7fff001fefe0 = v8978;

    // 0x14000fcd8: push r12
    *(uint8_t*)0x7fff001fefdf = t684;
    *(uint8_t*)0x7fff001fefde = t685;
    *(uint8_t*)0x7fff001fefdd = t686;
    *(uint8_t*)0x7fff001fefdc = t687;
    *(uint8_t*)0x7fff001fefdb = t688;
    *(uint8_t*)0x7fff001fefda = t689;
    *(uint8_t*)0x7fff001fefd9 = t690;
    *(uint64_t*)0x7fff001fefd8 = v8954;

    // 0x14000fcda: push rsi
    *(uint8_t*)0x7fff001fefd7 = t691;
    *(uint8_t*)0x7fff001fefd6 = t692;
    *(uint8_t*)0x7fff001fefd5 = t693;
    *(uint8_t*)0x7fff001fefd4 = t694;
    *(uint8_t*)0x7fff001fefd3 = t695;
    *(uint8_t*)0x7fff001fefd2 = t696;
    *(uint8_t*)0x7fff001fefd1 = t697;
    *(uint64_t*)0x7fff001fefd0 = v8964;

    // 0x14000fcdb: push rdi
    *(uint8_t*)0x7fff001fefcf = t698;
    *(uint8_t*)0x7fff001fefce = t699;
    *(uint8_t*)0x7fff001fefcd = t700;
    *(uint8_t*)0x7fff001fefcc = t701;
    *(uint8_t*)0x7fff001fefcb = t702;
    *(uint8_t*)0x7fff001fefca = t703;
    *(uint8_t*)0x7fff001fefc9 = t704;
    *(uint64_t*)0x7fff001fefc8 = v8996;

    // 0x14000fcdc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t705;
    *(uint8_t*)0x7fff001fefc6 = t706;
    *(uint8_t*)0x7fff001fefc5 = t707;
    *(uint8_t*)0x7fff001fefc4 = t708;
    *(uint8_t*)0x7fff001fefc3 = t709;
    *(uint8_t*)0x7fff001fefc2 = t710;
    *(uint8_t*)0x7fff001fefc1 = t711;
    *(uint64_t*)0x7fff001fefc0 = v8986;

    // 0x14000fcdd: push rbx
    *(uint8_t*)0x7fff001fefbf = t712;
    *(uint8_t*)0x7fff001fefbe = t713;
    *(uint8_t*)0x7fff001fefbd = t714;
    *(uint8_t*)0x7fff001fefbc = t715;
    *(uint8_t*)0x7fff001fefbb = t716;
    *(uint8_t*)0x7fff001fefba = t717;
    *(uint8_t*)0x7fff001fefb9 = t718;
    *(uint64_t*)0x7fff001fefb8 = v8994;

    // 0x14000fd28: mov byte ptr [rsp + 0x54], 0
    *(uint8_t*)0x7fff001fef84 = 0x0;

    // 0x14000fd3c: mov dword ptr [rsp + 0x48], r8d
    *(uint8_t*)0x7fff001fef7b = 0x75;
    *(uint8_t*)0x7fff001fef7a = 0x6e;
    *(uint8_t*)0x7fff001fef79 = 0x65;
    *(uint8_t*)0x7fff001fef78 = 0x47;
    *(uint32_t*)0x7fff001fef78 = 0x756e6547;

    // 0x14000fd41: mov dword ptr [rsp + 0x4c], edx
    *(uint8_t*)0x7fff001fef7f = 0x49;
    *(uint8_t*)0x7fff001fef7e = 0x65;
    *(uint8_t*)0x7fff001fef7d = 0x6e;
    *(uint8_t*)0x7fff001fef7c = 0x69;
    *(uint32_t*)0x7fff001fef7c = 0x49656e69;

    // 0x14000fd45: mov dword ptr [rsp + 0x50], ecx
    *(uint8_t*)0x7fff001fef83 = 0x6c;
    *(uint8_t*)0x7fff001fef82 = 0x65;
    *(uint8_t*)0x7fff001fef81 = 0x74;
    *(uint32_t*)0x7fff001fef80 = 0x6c65746e;

    // 0x14000fd71: call 0x14027c200
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0xfd;
    *(uint64_t*)0x7fff001fef28 = 0x14000fd76;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t719;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t720;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xef;
    *(uint64_t*)0x7fff001fef20 = v9255;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x27;
    *(uint8_t*)0x7fff001fef19 = 0xc3;
    *(uint64_t*)0x7fff001fef18 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef17 = 0x1;
    *(uint8_t*)0x7fff001fef16 = 0x1;
    *(uint8_t*)0x7fff001fef15 = 0x1;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x1;
    *(uint8_t*)0x7fff001fef12 = 0x1;
    *(uint8_t*)0x7fff001fef11 = 0x1;
    *(uint64_t*)0x7fff001fef10 = v9284;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef0f = t721;
    *(uint8_t*)0x7fff001fef0e = t722;
    *(uint8_t*)0x7fff001fef0d = t723;
    *(uint8_t*)0x7fff001fef0c = t724;
    *(uint8_t*)0x7fff001fef0b = t725;
    *(uint8_t*)0x7fff001fef0a = t726;
    *(uint8_t*)0x7fff001fef09 = t727;
    *(uint64_t*)0x7fff001fef08 = v9266;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v9286;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xef;
    *(uint64_t*)0x7fff001feef8 = v9257;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x7f;
    *(uint8_t*)0x7fff001feef4 = 0xff;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x1f;
    *(uint8_t*)0x7fff001feef1 = 0xef;
    *(uint64_t*)0x7fff001feef0 = v9280;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x27;
    *(uint8_t*)0x7fff001feeb9 = 0xc3;
    *(uint64_t*)0x7fff001feeb8 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001feeb7 = 0x9;
    *(uint8_t*)0x7fff001feeb6 = 0x29;
    *(uint8_t*)0x7fff001feeb5 = 0x53;
    *(uint8_t*)0x7fff001feeb4 = 0xdd;
    *(uint8_t*)0x7fff001feeb3 = 0x2a;
    *(uint8_t*)0x7fff001feeb2 = 0xe;
    *(uint8_t*)0x7fff001feeb1 = 0xa5;
    *(uint64_t*)0x7fff001feeb0 = v9216;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x3;
    *(uint8_t*)0x7fff001feea1 = 0x6;
    *(uint8_t*)0x7fff001feea0 = 0xa9;
    *(uint32_t*)0x7fff001feea0 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001feea7 = 0x2;
    *(uint8_t*)0x7fff001feea6 = 0x10;
    *(uint8_t*)0x7fff001feea5 = 0x8;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint32_t*)0x7fff001feea4 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001feeab = 0x7f;
    *(uint8_t*)0x7fff001feeaa = 0xba;
    *(uint8_t*)0x7fff001feea9 = 0xe3;
    *(uint32_t*)0x7fff001feea8 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001feeaf = 0xbf;
    *(uint8_t*)0x7fff001feeae = 0xeb;
    *(uint8_t*)0x7fff001feead = 0xfb;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint32_t*)0x7fff001feeac = 0xbfebfbff;
```
