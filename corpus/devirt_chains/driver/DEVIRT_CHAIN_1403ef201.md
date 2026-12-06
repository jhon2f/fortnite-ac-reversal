# Devirtualized pseudocode — chain driver_1403ef201

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ef201` |
| seed | `0xd3dad47dc51bae1e` |
| insns_emulated | `4000` |
| expected_insns | `1142` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3991cec878bb29e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1250 |
| raw mem_writes | 7404 |
| stmts after lifting | 8654 |
| constant-only writes before fold | 7212 |
| constant-only writes after fold  | 7212 |
| byte-stores coalesced | 270 |
| stmts killed by DCE | 6508 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xac183f3d269fa8cc
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x3991cec878bb29e8
```

## CSE common sub-expressions

```
    t1 = (v2977 + v2057)
    t2 = (v3124 - v2916)
    t3 = (v3117 + v3126)
    t4 = (v3142 + v3134)
    t5 = (v3184 + v3126)
    t6 = (v3199 + v3191)
    t7 = (v2979 - v2916)
    t8 = (v3174 + v3239)
    t9 = (v3231 + v3239)
   t10 = (v3026 - v3788)
   t11 = (v3796 + v3781)
   t12 = (v3804 - v3707)
   t13 = (v3816 - v3812)
   t14 = (v3832 + v3824)
   t15 = (v3850 + v3858)
   t16 = (v5652 ^ v5648)
   t17 = (v5654 * v5648)
   t18 = (v5665 >> 0x3c)
   t19 = (v5674 >> 0x20)
   t20 = (v5676 >> (zext<64>(extract<7:0>(v5667)) & 0x3f))
   t21 = (v5683 ^ v5661)
   t22 = (v5702 * v5648)
   t23 = (v5715 ^ v5713)
   t24 = (v5717 * v5713)
   t25 = (v5728 >> 0x3c)
   t26 = (v5737 >> 0x20)
   t27 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
   t28 = (v5746 ^ v5724)
   t29 = (v5753 * v5713)
   t30 = (v5760 ^ v5709)
   t31 = (v5771 ^ v5764)
   t32 = (v5782 ^ v5780)
   t33 = (v5784 * v5780)
   t34 = (v5795 >> 0x3c)
   t35 = (v5804 >> 0x20)
   t36 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
   t37 = (v5813 ^ v5791)
   t38 = (v5820 * v5780)
   t39 = (v5827 ^ v5709)
   t40 = (v5840 ^ v5838)
   t41 = (v5842 * v5838)
   t42 = (v5853 >> 0x3c)
   t43 = (v5862 >> 0x20)
   t44 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
   t45 = (v5878 ^ v5831)
   t46 = (v5880 | v5773)
   t47 = (v5871 ^ v5849)
   t48 = (v5894 * v5838)
   t49 = (v5901 ^ v5709)
   t50 = (v5912 ^ v5905)
   t51 = (v5914 | v5887)
   t52 = concat(0x0, ((v5957 == 1) ? 0x1 : 0x0))
   t53 = (v5965 ^ v5963)
   t54 = (v5967 * v5963)
   t55 = (v5978 >> 0x3c)
   t56 = (v5987 >> 0x20)
   t57 = (v5989 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
   t58 = zext<?>(v6003)
   t59 = (v5996 ^ v5974)
   t60 = (v6022 * v5963)
   t61 = (v6029 ^ v5709)
   t62 = (v6051 - v5570)
   t63 = (v6053 - v5628)
   t64 = (v6088 + v6080)
   t65 = (v6090 * v6004)
   t66 = (v6115 + v6098)
   t67 = (v6131 - v6123)
   t68 = (v5650 ^ v6141)
   t69 = (v6145 * v6141)
   t70 = (v6156 >> 0x3c)
   t71 = (v6165 >> 0x20)
   t72 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
   t73 = (v6183 ^ v6181)
   t74 = (v6185 * v6181)
   t75 = (v6196 >> 0x3c)
   t76 = (v6205 >> 0x20)
   t77 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
   t78 = (v6174 ^ v6152)
   t79 = (v6221 * v6141)
   t80 = (v6214 ^ v6192)
   t81 = (v6232 * v6181)
   t82 = (v6228 ^ v6239)
   t83 = (v6305 ^ v6303)
   t84 = (v6307 * v6303)
   t85 = (v6318 >> 0x3c)
   t86 = (v6327 >> 0x20)
   t87 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
   t88 = (v6336 ^ v6314)
   t89 = (v6343 * v6303)
   t90 = (v6350 ^ v6239)
   t91 = (v6377 ^ v6375)
   t92 = (v6379 * v6375)
   t93 = (v6390 >> 0x3c)
   t94 = (v6399 >> 0x20)
   t95 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
   t96 = (v6408 ^ v6386)
   t97 = (v6449 * v6375)
   t98 = (v6456 ^ v6239)
   t99 = concat(extract<63:8>(v5905), ((v6475 == 1) ? 0x1 : 0x0))
  t100 = (v6143 ^ v6483)
  t101 = (v6485 * v6483)
  t102 = (v6496 >> 0x3c)
  t103 = (v6505 >> 0x20)
  t104 = (v6507 >> (zext<64>(extract<7:0>(v6498)) & 0x3f))
  t105 = (v6514 ^ v6492)
  t106 = (v6538 * v6483)
  t107 = (v6545 ^ v6239)
  t108 = (v6567 - v5570)
  t109 = (v6569 - v5628)
  t110 = (v6585 - v6098)
  t111 = (v6593 - v6278)
  t112 = (v6609 + v6601)
  t113 = (v6627 + v6098)
  t114 = (v6635 + v6278)
  t115 = (v6651 + v6643)
  t116 = concat(extract<63:8>(v6601), ((v6369 == 1) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v6601), (((v6369 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v6601), ((((v6369 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & ((v6475 == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v6678)
  t120 = zext<?>(v6681)
  t121 = (v6611 * v6682)
  t122 = (v6653 + v6700)
  t123 = (v6801 - v6864)
  t124 = (v7002 + v6995)
  t125 = (v7010 * v6876)
  t126 = -(v6864)
  t127 = (v6864 + v7018)
  t128 = (v7037 - v7018)
  t129 = (v7018 + v6860)
  t130 = (v7069 - v7061)
  t131 = (v7045 + v7081)
  t132 = (v7071 - v7081)
  t133 = (v7093 * v7101)
  t134 = (v7103 + v7085)
  t135 = (v7126 - v7128)
  t136 = (v7146 - v7128)
  t137 = (v7153 - v7140)
  t138 = (v7169 + v7161)
  t139 = (v7140 + v7128)
  t140 = (v7130 - v7140)
  t141 = (v7171 * v6876)
  t142 = (v7179 + v7189)
  t143 = (v7201 - v7189)
  t144 = (v7211 | v7079)
  t145 = (v7203 * v7213)
  t146 = (v7220 + v7193)
  t147 = (v7255 | v6874)
  t148 = (v7257 | v7213)
  t149 = (v7278 * v7247)
  t150 = (v7680 - v7665)
  t151 = (v7696 + v7688)
  t152 = (v7698 * v7724)
  t153 = (v7706 + v7726)
  t154 = -(v7726)
  t155 = (v7738 * v7213)
  t156 = (v7746 + v7730)
  t157 = concat(0x0, ((v6369 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v6369 == 1) ? 0x1 : 0x0) & ((v6475 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v6369 == 1) ? 0x1 : 0x0) & ((v6475 == 1) ? 0x1 : 0x0)) & ((v6297 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v7915)
  t161 = zext<?>(v7918)
  t162 = (v8038 - v8030)
  t163 = (v8040 + v8023)
  t164 = -(v8030)
  t165 = (v8048 - v8068)
  t166 = (v8080 + v8072)
  t167 = (v8082 * v6876)
  t168 = (v8068 + v8030)
  t169 = (v8172 - v8195)
  t170 = (v8218 + v8211)
  t171 = (v8234 * v8003)
  t172 = (v8226 - v8090)
  t173 = (v8236 - v8195)
  t174 = (v8248 - v8090)
  t175 = (v8195 + v8090)
  t176 = (v8256 - v8272)
  t177 = (v8264 + v8272)
  t178 = (v8276 * v7847)
  t179 = (v8284 + v8292)
  t180 = (v8341 - v8333)
  t181 = (v8351 + v8343)
  t182 = (v8379 + v6549)
  t183 = (v8353 * v8395)
  t184 = (v8387 - v8397)
  t185 = (v8409 + v8401)
  t186 = (v8419 + v8397)
  t187 = (v8435 + v8427)
  t188 = (v8411 * v7847)
  t189 = (v8437 + v8445)
  t190 = (v8542 * v8395)
  t191 = (v8532 - v8550)
  t192 = (v8562 + v8554)
  t193 = (v8554 - v8572)
  t194 = (v8584 + v8576)
  t195 = (v8586 * v7847)
  t196 = (v8614 + v8550)
  t197 = (v8622 + v8572)
  t198 = (v8630 + v8594)
  t199 = (v8638 + v6704)
  t200 = (v8654 + v8646)
  t201 = zext<?>(v9472)
  t202 = zext<?>(v9549)
  t203 = zext<?>(v9626)
  t204 = zext<?>(v9779)
  t205 = zext<?>(v10008)
  t206 = zext<?>(v10047)
  t207 = zext<?>(v10124)
  t208 = zext<?>(v10239)
  t209 = zext<?>(v10278)
  t210 = zext<?>(v10317)
  t211 = (v10572 ^ v10465)
  t212 = (v10841 * v10839)
  t213 = (v10847 >> 0x20)
  t214 = (v10856 >> 0x3c)
  t215 = (v10849 >> (zext<64>(extract<7:0>(v10858)) & 0x3f))
  t216 = (v10865 ^ v10843)
  t217 = (v10874 * v10839)
  t218 = (v10881 ^ v10835)
  t219 = (v10906 * v10885)
  t220 = -(v10908)
  t221 = (v10924 * v10885)
  t222 = (v10930 ^ v10835)
  t223 = (v10932 ^ v10926)
  t224 = (v10946 * v10885)
  t225 = (v10952 - v10948)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2403)
  t290 = extract<55:48>(v2403)
  t291 = extract<47:40>(v2403)
  t292 = extract<39:32>(v2403)
  t293 = extract<31:24>(v2403)
  t294 = extract<23:16>(v2403)
  t295 = extract<15:8>(v2403)
  t296 = extract<63:56>(v2059)
  t297 = extract<55:48>(v2059)
  t298 = extract<47:40>(v2059)
  t299 = extract<39:32>(v2059)
  t300 = extract<31:24>(v2059)
  t301 = extract<23:16>(v2059)
  t302 = extract<15:8>(v2059)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v2805)
  t311 = extract<55:48>(v2805)
  t312 = extract<47:40>(v2805)
  t313 = extract<39:32>(v2805)
  t314 = extract<31:24>(v2805)
  t315 = extract<23:16>(v2805)
  t316 = extract<15:8>(v2805)
  t317 = extract<63:56>(v2818)
  t318 = extract<55:48>(v2818)
  t319 = extract<47:40>(v2818)
  t320 = extract<39:32>(v2818)
  t321 = extract<31:24>(v2818)
  t322 = extract<23:16>(v2818)
  t323 = extract<15:8>(v2818)
  t324 = extract<63:56>(v2831)
  t325 = extract<55:48>(v2831)
  t326 = extract<47:40>(v2831)
  t327 = extract<39:32>(v2831)
  t328 = extract<31:24>(v2831)
  t329 = extract<23:16>(v2831)
  t330 = extract<15:8>(v2831)
  t331 = extract<63:56>(v2944)
  t332 = extract<55:48>(v2944)
  t333 = extract<47:40>(v2944)
  t334 = extract<39:32>(v2944)
  t335 = extract<31:24>(v2944)
  t336 = extract<23:16>(v2944)
  t337 = extract<15:8>(v2944)
  t338 = extract<63:56>(v3000)
  t339 = extract<55:48>(v3000)
  t340 = extract<47:40>(v3000)
  t341 = extract<39:32>(v3000)
  t342 = extract<31:24>(v3000)
  t343 = extract<23:16>(v3000)
  t344 = extract<15:8>(v3000)
  t345 = extract<63:56>(v3054)
  t346 = extract<55:48>(v3054)
  t347 = extract<47:40>(v3054)
  t348 = extract<39:32>(v3054)
  t349 = extract<31:24>(v3054)
  t350 = extract<23:16>(v3054)
  t351 = extract<15:8>(v3054)
  t352 = extract<63:56>(v3144)
  t353 = extract<55:48>(v3144)
  t354 = extract<47:40>(v3144)
  t355 = extract<39:32>(v3144)
  t356 = extract<31:24>(v3144)
  t357 = extract<23:16>(v3144)
  t358 = extract<15:8>(v3144)
  t359 = extract<63:56>(v3201)
  t360 = extract<55:48>(v3201)
  t361 = extract<47:40>(v3201)
  t362 = extract<39:32>(v3201)
  t363 = extract<31:24>(v3201)
  t364 = extract<23:16>(v3201)
  t365 = extract<15:8>(v3201)
  t366 = extract<63:56>(v3255)
  t367 = extract<55:48>(v3255)
  t368 = extract<47:40>(v3255)
  t369 = extract<39:32>(v3255)
  t370 = extract<31:24>(v3255)
  t371 = extract<23:16>(v3255)
  t372 = extract<15:8>(v3255)
  t373 = extract<63:56>(v3537)
  t374 = extract<55:48>(v3537)
  t375 = extract<47:40>(v3537)
  t376 = extract<39:32>(v3537)
  t377 = extract<31:24>(v3537)
  t378 = extract<23:16>(v3537)
  t379 = extract<15:8>(v3537)
  t380 = extract<63:56>(v3552)
  t381 = extract<55:48>(v3552)
  t382 = extract<47:40>(v3552)
  t383 = extract<39:32>(v3552)
  t384 = extract<31:24>(v3552)
  t385 = extract<23:16>(v3552)
  t386 = extract<15:8>(v3552)
  t387 = extract<63:56>(v3569)
  t388 = extract<55:48>(v3569)
  t389 = extract<47:40>(v3569)
  t390 = extract<39:32>(v3569)
  t391 = extract<31:24>(v3569)
  t392 = extract<23:16>(v3569)
  t393 = extract<15:8>(v3569)
  t394 = extract<63:56>(v3586)
  t395 = extract<55:48>(v3586)
  t396 = extract<47:40>(v3586)
  t397 = extract<39:32>(v3586)
  t398 = extract<31:24>(v3586)
  t399 = extract<23:16>(v3586)
  t400 = extract<15:8>(v3586)
  t401 = (extract<31:0>(v5961) & 0x1)
  t402 = extract<63:56>(v6004)
  t403 = extract<55:48>(v6004)
  t404 = extract<47:40>(v6004)
  t405 = extract<39:32>(v6004)
  t406 = extract<31:24>(v6003)
  t407 = extract<23:16>(v6003)
  t408 = extract<15:8>(v6003)
  t409 = extract<63:56>(v6033)
  t410 = extract<55:48>(v6033)
  t411 = extract<47:40>(v6033)
  t412 = extract<39:32>(v6033)
  t413 = extract<31:24>(v6033)
  t414 = extract<23:16>(v6033)
  t415 = extract<15:8>(v6033)
  t416 = (v6282 - v6289)
  t417 = (v6354 - v6361)
  t418 = (v6460 - v6467)
  t419 = extract<63:56>(v6549)
  t420 = extract<55:48>(v6549)
  t421 = extract<47:40>(v6549)
  t422 = extract<39:32>(v6549)
  t423 = extract<31:24>(v6549)
  t424 = extract<23:16>(v6549)
  t425 = extract<15:8>(v6549)
  t426 = ((((v6369 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & ((v6475 == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v6677)
  t428 = (v6678 & 0x1)
  t429 = extract<63:56>(v6682)
  t430 = extract<55:48>(v6682)
  t431 = extract<47:40>(v6682)
  t432 = extract<39:32>(v6682)
  t433 = extract<31:24>(v6681)
  t434 = extract<23:16>(v6681)
  t435 = extract<15:8>(v6681)
  t436 = extract<63:56>(v6704)
  t437 = extract<55:48>(v6704)
  t438 = extract<47:40>(v6704)
  t439 = extract<39:32>(v6704)
  t440 = extract<31:24>(v6704)
  t441 = extract<23:16>(v6704)
  t442 = extract<15:8>(v6704)
  t443 = extract<63:56>(v6810)
  t444 = extract<55:48>(v6810)
  t445 = extract<47:40>(v6810)
  t446 = extract<39:32>(v6810)
  t447 = extract<31:24>(v6810)
  t448 = extract<23:16>(v6810)
  t449 = extract<15:8>(v6810)
  t450 = extract<63:56>(v6876)
  t451 = extract<55:48>(v6876)
  t452 = extract<47:40>(v6876)
  t453 = extract<39:32>(v6876)
  t454 = extract<63:56>(v7107)
  t455 = extract<55:48>(v7107)
  t456 = extract<47:40>(v7107)
  t457 = extract<39:32>(v7107)
  t458 = extract<31:24>(v7107)
  t459 = extract<23:16>(v7107)
  t460 = extract<15:8>(v7107)
  t461 = extract<63:56>(v7224)
  t462 = extract<55:48>(v7224)
  t463 = extract<47:40>(v7224)
  t464 = extract<39:32>(v7224)
  t465 = extract<31:24>(v7224)
  t466 = extract<23:16>(v7224)
  t467 = extract<15:8>(v7224)
  t468 = extract<63:56>(v7526)
  t469 = extract<55:48>(v7526)
  t470 = extract<47:40>(v7526)
  t471 = extract<39:32>(v7526)
  t472 = extract<31:24>(v7526)
  t473 = extract<23:16>(v7526)
  t474 = extract<15:8>(v7526)
  t475 = extract<63:56>(v7539)
  t476 = extract<55:48>(v7539)
  t477 = extract<47:40>(v7539)
  t478 = extract<39:32>(v7539)
  t479 = extract<31:24>(v7539)
  t480 = extract<23:16>(v7539)
  t481 = extract<15:8>(v7539)
  t482 = extract<63:56>(v7552)
  t483 = extract<55:48>(v7552)
  t484 = extract<47:40>(v7552)
  t485 = extract<39:32>(v7552)
  t486 = extract<31:24>(v7552)
  t487 = extract<23:16>(v7552)
  t488 = extract<15:8>(v7552)
  t489 = extract<63:56>(v7289)
  t490 = extract<55:48>(v7289)
  t491 = extract<47:40>(v7289)
  t492 = extract<39:32>(v7289)
  t493 = extract<31:24>(v7289)
  t494 = extract<23:16>(v7289)
  t495 = extract<15:8>(v7289)
  t496 = extract<63:56>(v7750)
  t497 = extract<55:48>(v7750)
  t498 = extract<47:40>(v7750)
  t499 = extract<39:32>(v7750)
  t500 = extract<31:24>(v7750)
  t501 = extract<23:16>(v7750)
  t502 = extract<15:8>(v7750)
  t503 = ((((v6369 == 1) ? 0x1 : 0x0) & ((v6475 == 1) ? 0x1 : 0x0)) & ((v6297 == 1) ? 0x1 : 0x0))
  t504 = zext<?>(v7914)
  t505 = (v7915 & 0x1)
  t506 = extract<63:56>(v8296)
  t507 = extract<55:48>(v8296)
  t508 = extract<47:40>(v8296)
  t509 = extract<39:32>(v8296)
  t510 = extract<31:24>(v8296)
  t511 = extract<23:16>(v8296)
  t512 = extract<15:8>(v8296)
  t513 = extract<63:56>(v8449)
  t514 = extract<55:48>(v8449)
  t515 = extract<47:40>(v8449)
  t516 = extract<39:32>(v8449)
  t517 = extract<31:24>(v8449)
  t518 = extract<23:16>(v8449)
  t519 = extract<15:8>(v8449)
  t520 = extract<63:56>(v8692)
  t521 = extract<55:48>(v8692)
  t522 = extract<47:40>(v8692)
  t523 = extract<39:32>(v8692)
  t524 = extract<31:24>(v8692)
  t525 = extract<23:16>(v8692)
  t526 = extract<15:8>(v8692)
  t527 = extract<63:56>(v8698)
  t528 = extract<55:48>(v8698)
  t529 = extract<47:40>(v8698)
  t530 = extract<39:32>(v8698)
  t531 = extract<31:24>(v8698)
  t532 = extract<23:16>(v8698)
  t533 = extract<15:8>(v8698)
  t534 = extract<63:56>(v8704)
  t535 = extract<55:48>(v8704)
  t536 = extract<47:40>(v8704)
  t537 = extract<39:32>(v8704)
  t538 = extract<31:24>(v8704)
  t539 = extract<23:16>(v8704)
  t540 = extract<15:8>(v8704)
  t541 = extract<63:56>(v8712)
  t542 = extract<55:48>(v8712)
  t543 = extract<47:40>(v8712)
  t544 = extract<39:32>(v8712)
  t545 = extract<31:24>(v8712)
  t546 = extract<23:16>(v8712)
  t547 = extract<15:8>(v8712)
  t548 = extract<63:56>(v8742)
  t549 = extract<55:48>(v8742)
  t550 = extract<47:40>(v8742)
  t551 = extract<39:32>(v8742)
  t552 = extract<31:24>(v8742)
  t553 = extract<23:16>(v8742)
  t554 = extract<15:8>(v8742)
  t555 = extract<63:56>(v8722)
  t556 = extract<55:48>(v8722)
  t557 = extract<47:40>(v8722)
  t558 = extract<39:32>(v8722)
  t559 = extract<31:24>(v8722)
  t560 = extract<23:16>(v8722)
  t561 = extract<15:8>(v8722)
  t562 = extract<63:56>(v8726)
  t563 = extract<55:48>(v8726)
  t564 = extract<47:40>(v8726)
  t565 = extract<39:32>(v8726)
  t566 = extract<31:24>(v8726)
  t567 = extract<23:16>(v8726)
  t568 = extract<15:8>(v8726)
  t569 = extract<63:56>(v8728)
  t570 = extract<55:48>(v8728)
  t571 = extract<47:40>(v8728)
  t572 = extract<39:32>(v8728)
  t573 = extract<31:24>(v8728)
  t574 = extract<23:16>(v8728)
  t575 = extract<15:8>(v8728)
  t576 = extract<63:56>(v8734)
  t577 = extract<55:48>(v8734)
  t578 = extract<47:40>(v8734)
  t579 = extract<39:32>(v8734)
  t580 = extract<31:24>(v8734)
  t581 = extract<23:16>(v8734)
  t582 = extract<15:8>(v8734)
  t583 = extract<63:56>(v9114)
  t584 = extract<55:48>(v9114)
  t585 = extract<47:40>(v9114)
  t586 = extract<39:32>(v9114)
  t587 = extract<31:24>(v9114)
  t588 = extract<23:16>(v9114)
  t589 = extract<15:8>(v9114)
  t590 = extract<63:56>(v8744)
  t591 = extract<55:48>(v8744)
  t592 = extract<47:40>(v8744)
  t593 = extract<39:32>(v8744)
  t594 = extract<31:24>(v8744)
  t595 = extract<23:16>(v8744)
  t596 = extract<15:8>(v8744)
  t597 = extract<63:56>(v8748)
  t598 = extract<55:48>(v8748)
  t599 = extract<47:40>(v8748)
  t600 = extract<39:32>(v8748)
  t601 = extract<31:24>(v8748)
  t602 = extract<23:16>(v8748)
  t603 = extract<15:8>(v8748)
  t604 = concat(v8805, v8806, v8807, v8808, v8809, v8810, v8811, v8812, v8786, v8787, v8788, v8789, v8790, v8791, v8792, v8793)
  t605 = concat(v8835, v8836, v8837, v8838, v8839, v8840, v8841, v8842, v8816, v8817, v8818, v8819, v8820, v8821, v8822, v8823)
  t606 = concat(v8876, v8877, v8878, v8879, v8880, v8881, v8882, v8883, v8865, v8866, v8867, v8868, v8869, v8870, v8871, v8872)
  t607 = concat(v8982, v8983, v8984, v8985, v8986, v8987, v8988, v8989, v8944, v8945, v8946, v8947, v8948, v8949, v8950, v8951)
  t608 = concat(v9172, v9173, v9174, v9175, v9176, v9177, v9178, v9179, v9161, v9162, v9163, v9164, v9165, v9166, v9167, v9168)
  t609 = concat(v9194, v9195, v9196, v9197, v9198, v9199, v9200, v9201, v9183, v9184, v9185, v9186, v9187, v9188, v9189, v9190)
  t610 = concat(v9235, v9236, v9237, v9238, v9239, v9240, v9241, v9242, v9216, v9217, v9218, v9219, v9220, v9221, v9222, v9223)
  t611 = concat(v9295, v9296, v9297, v9298, v9299, v9300, v9301, v9302, v9276, v9277, v9278, v9279, v9280, v9281, v9282, v9283)
  t612 = concat(v9325, v9326, v9327, v9328, v9329, v9330, v9331, v9332, v9306, v9307, v9308, v9309, v9310, v9311, v9312, v9313)
  t613 = concat(v9336, v9337, v9338, v9339, v9340, v9341, v9342, v9343, v9317, v9318, v9319, v9320, v9321, v9322, v9323, v9324)
  t614 = extract<63:56>(v10453)
  t615 = extract<55:48>(v10453)
  t616 = extract<47:40>(v10453)
  t617 = extract<39:32>(v10453)
  t618 = extract<31:24>(v10453)
  t619 = extract<23:16>(v10453)
  t620 = extract<15:8>(v10453)
  t621 = extract<63:56>(v10455)
  t622 = extract<55:48>(v10455)
  t623 = extract<47:40>(v10455)
  t624 = extract<39:32>(v10455)
  t625 = extract<31:24>(v10455)
  t626 = extract<23:16>(v10455)
  t627 = extract<15:8>(v10455)
  t628 = extract<63:56>(v10463)
  t629 = extract<55:48>(v10463)
  t630 = extract<47:40>(v10463)
  t631 = extract<39:32>(v10463)
  t632 = extract<31:24>(v10463)
  t633 = extract<23:16>(v10463)
  t634 = extract<15:8>(v10463)
  t635 = extract<63:56>(v10461)
  t636 = extract<55:48>(v10461)
  t637 = extract<47:40>(v10461)
  t638 = extract<39:32>(v10461)
  t639 = extract<31:24>(v10461)
  t640 = extract<23:16>(v10461)
  t641 = extract<15:8>(v10461)
  t642 = extract<63:56>(v10574)
  t643 = extract<55:48>(v10574)
  t644 = extract<47:40>(v10574)
  t645 = extract<39:32>(v10574)
  t646 = extract<31:24>(v10574)
  t647 = extract<23:16>(v10574)
  t648 = extract<15:8>(v10574)
  t649 = extract<63:56>(v10465)
  t650 = extract<55:48>(v10465)
  t651 = extract<47:40>(v10465)
  t652 = extract<39:32>(v10465)
  t653 = extract<31:24>(v10465)
  t654 = extract<23:16>(v10465)
  t655 = extract<15:8>(v10465)
  t656 = extract<63:56>(v10451)
  t657 = extract<55:48>(v10451)
  t658 = extract<47:40>(v10451)
  t659 = extract<39:32>(v10451)
  t660 = extract<31:24>(v10451)
  t661 = extract<23:16>(v10451)
  t662 = extract<15:8>(v10451)
  t663 = extract<63:56>(v10713)
  t664 = extract<55:48>(v10713)
  t665 = extract<47:40>(v10713)
  t666 = extract<39:32>(v10713)
  t667 = extract<31:24>(v10713)
  t668 = extract<23:16>(v10713)
  t669 = extract<15:8>(v10713)
  t670 = extract<63:56>(v10753)
  t671 = extract<55:48>(v10753)
  t672 = extract<47:40>(v10753)
  t673 = extract<39:32>(v10753)
  t674 = extract<31:24>(v10753)
  t675 = extract<23:16>(v10753)
  t676 = extract<15:8>(v10753)
  t677 = extract<63:56>(v10751)
  t678 = extract<55:48>(v10751)
  t679 = extract<47:40>(v10751)
  t680 = extract<39:32>(v10751)
  t681 = extract<31:24>(v10751)
  t682 = extract<23:16>(v10751)
  t683 = extract<15:8>(v10751)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141947e80: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e03061: mov rbp, rsp
    rbp = v2770;

    // 0x141e0306b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e03076: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e0307f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e0308b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141e03097: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141e030a6: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141e030ea: mov rax, rcx
    rax = v2912;

    // 0x141e030ed: mov r10, rcx
    r10 = v2912;

    // 0x141e03103: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141e03112: imul rcx, rdi
    rcx = v2936;

    // 0x141e0311c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e03124: add rcx, qword ptr [r12 + 0x120]
    rcx = t1;

    // 0x141e0312c: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141e0313b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141e0314a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141e03159: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141e0317f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e031d1: mov rdx, rax
    rdx = v3026;

    // 0x141e031d4: sub rdx, r10
    rdx = t2;

    // 0x141e031d7: add rsi, rdx
    rsi = t3;

    // 0x141e031e4: add rdi, rsi
    rdi = t4;

    // 0x141e03212: add rsi, rdx
    rsi = t5;

    // 0x141e0321f: add rdx, rsi
    rdx = t6;

    // 0x141e03240: sub rcx, r10
    rcx = t7;

    // 0x141e03243: add r9, rcx
    r9 = t8;

    // 0x141e03246: add rsi, rcx
    rsi = t9;

    // 0x141e03264: mov rcx, r14
    rcx = v3285;

    // 0x141e03281: mov rsi, r8
    rsi = v3069;

    // 0x141e03284: xor rsi, rdx
    rsi = v3313;

    // 0x141e0328b: mov rcx, rsi
    rcx = v3324;

    // 0x141e03292: mov rbx, rsi
    rbx = v3324;

    // 0x141e032a6: mov r10, r8
    r10 = v3069;

    // 0x141e032a9: xor r10, rdi
    r10 = v3353;

    // 0x141e032b0: mov rcx, r10
    rcx = v3364;

    // 0x141e032be: mov r12, r10
    r12 = v3364;

    // 0x141e032f0: mov r12, r8
    r12 = v3069;

    // 0x141e032fa: mov rdi, r8
    rdi = v3069;

    // 0x141e032fd: xor rdi, rdx
    rdi = v3442;

    // 0x141e03304: mov rcx, rdi
    rcx = v3466;

    // 0x141e0330b: mov r10, rdi
    r10 = v3466;

    // 0x141e03330: mov r8, qword ptr [rbp - 0x70]
    r8 = v3102;

    // 0x141e03334: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3144;

    // 0x141e03338: imul rdx, r8
    rdx = v3535;

    // 0x141e03340: imul r9, r8
    r9 = v3247;

    // 0x141e03348: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3201;

    // 0x141e0334c: imul rdx, r8
    rdx = v3567;

    // 0x141e03354: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3255;

    // 0x141e03358: imul rdx, r8
    rdx = v3584;

    // 0x141e03362: or rcx, rsi
    rcx = v3435;

    // 0x141e03372: mov rdi, r12
    rdi = v3444;

    // 0x141e03375: xor rdi, rsi
    rdi = v3617;

    // 0x141e0337c: mov rcx, rdi
    rcx = v3628;

    // 0x141e03383: mov r10, rdi
    r10 = v3628;

    // 0x141e033b2: imul r15, rcx
    r15 = v3305;

    // 0x141e033c3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2844;

    // 0x141e033ca: mov rdx, rsi
    rdx = v3720;

    // 0x141e033cd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2987;

    // 0x141e03401: sub rax, r13
    rax = t10;

    // 0x141e03404: add rax, rcx
    rax = t11;

    // 0x141e03407: imul rdx, qword ptr [rbp - 0x28]
    rdx = v3771;

    // 0x141e0340c: sub rax, r15
    rax = t12;

    // 0x141e0340f: sub rax, rdx
    rax = t13;

    // 0x141e0341c: add rcx, rax
    rcx = t14;

    // 0x141e03425: imul rcx, r8
    rcx = v3834;

    // 0x141e03429: add r13, rcx
    r13 = t15;

    // 0x141e03456: mov r9, r11
    r9 = v2857;

    // 0x141e03459: mov r14, rsi
    r14 = v3720;

    // 0x141e03480: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3013;

    // 0x141e03487: mov r10, rdi
    r10 = v3940;

    // 0x141e0348a: xor r10, rsi
    r10 = v3938;

    // 0x141e03491: mov rcx, r10
    rcx = v3951;

    // 0x141e03498: mov r15, r10
    r15 = v3951;

    // 0x141e034af: mov rax, rdi
    rax = v3940;

    // 0x141e034b2: xor rax, rdx
    rax = v3987;

    // 0x141e034b9: mov rcx, rax
    rcx = v3998;

    // 0x141e034c0: mov r10, rax
    r10 = v3998;

    // 0x141e034e2: mov rdx, rdi
    rdx = v3940;

    // 0x141e034e5: mov r11, rdi
    r11 = v3940;

    // 0x141e034e8: xor rdx, rax
    rdx = v4049;

    // 0x141e034ef: mov rcx, rdx
    rcx = v4062;

    // 0x141e034f6: mov rsi, rdx
    rsi = v4062;

    // 0x141e03524: mov r10, qword ptr [rbp - 0x78]
    r10 = v3689;

    // 0x141e03528: imul r10, rbx
    r10 = v3889;

    // 0x141e0353f: mov rax, r11
    rax = v4053;

    // 0x141e03542: xor rax, rdx
    rax = v4149;

    // 0x141e03549: mov rcx, rax
    rcx = v4160;

    // 0x141e03550: mov rsi, rax
    rsi = v4160;

    // 0x141e03578: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3537;

    // 0x141e03581: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3552;

    // 0x141e0358a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3569;

    // 0x141e03598: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3586;

    // 0x141e035be: add r12, rbx
    r12 = v3889;

    // 0x141e035d5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2899;

    // 0x141e035e3: sub rax, r12
    rax = v4334;

    // 0x141e035f3: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2987;

    // 0x141e03600: add r8, r12
    r8 = v4370;

    // 0x141e03603: mov r12, qword ptr [rbp - 0x70]
    r12 = v3102;

    // 0x141e03607: imul rcx, r12
    rcx = v4352;

    // 0x141e03660: mov r8, rsi
    r8 = v4480;

    // 0x141e03663: sub r8, rcx
    r8 = v4488;

    // 0x141e03669: imul r8, rax
    r8 = v4490;

    // 0x141e0367c: sub rsi, rdi
    rsi = v4480;

    // 0x141e0367f: imul rsi, rax
    rsi = v4530;

    // 0x141e03687: mov r8, r10
    r8 = v4478;

    // 0x141e0368a: add rcx, r10
    rcx = v4478;

    // 0x141e036a1: mov rax, rdx
    rax = v4270;

    // 0x141e036ab: add rdi, r10
    rdi = v4478;

    // 0x141e036b9: mov rdx, rax
    rdx = v4641;

    // 0x141e036bc: or rdx, rcx
    rdx = v4643;

    // 0x141e036c2: lea rsi, [rax + rdx]
    rsi = v4654;

    // 0x141e036cd: add rax, rcx
    rax = v4643;

    // 0x141e036ef: or rsi, rdx
    rsi = v4713;

    // 0x141e03706: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2844;

    // 0x141e0370d: mov rax, r8
    rax = v4553;

    // 0x141e03740: mov r14, qword ptr [rbp - 0x78]
    r14 = v3689;

    // 0x141e03744: mov rdx, r14
    rdx = v4813;

    // 0x141e03747: imul rdx, rcx
    rdx = v4778;

    // 0x141e0374f: add rax, rcx
    rax = v4778;

    // 0x141e03755: mov r13, rbx
    r13 = v4320;

    // 0x141e0376f: sub rcx, rax
    rcx = v4864;

    // 0x141e03785: add r10, rax
    r10 = v4898;

    // 0x141e03788: imul rsi, r12
    rsi = v4882;

    // 0x141e037c0: imul rdx, rbx
    rdx = v4965;

    // 0x141e037d1: mov rbx, r9
    rbx = v3906;

    // 0x141e037fa: imul rsi, r12
    rsi = v5006;

    // 0x141e03812: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3069;

    // 0x141e03819: xor rdx, rax
    rdx = v5063;

    // 0x141e03820: mov rcx, rdx
    rcx = v5074;

    // 0x141e03827: mov rsi, rdx
    rsi = v5074;

    // 0x141e03834: mov r8, rsi
    r8 = v5103;

    // 0x141e03841: mov r12, qword ptr [rbp - 0x20]
    r12 = v4270;

    // 0x141e03845: mov rdi, r12
    rdi = v5114;

    // 0x141e03848: xor rdi, rsi
    rdi = v5112;

    // 0x141e0384f: mov rcx, rdi
    rcx = v5125;

    // 0x141e03856: mov rdx, rdi
    rdx = v5125;

    // 0x141e03868: mov r9, r8
    r9 = v5158;

    // 0x141e03883: mov rdi, r12
    rdi = v5114;

    // 0x141e03886: xor rdi, rsi
    rdi = v5189;

    // 0x141e0388d: mov rcx, rdi
    rcx = v5200;

    // 0x141e03894: mov rax, rdi
    rax = v5200;

    // 0x141e038b2: mov rdi, r12
    rdi = v5114;

    // 0x141e038b5: xor rdi, rsi
    rdi = v5247;

    // 0x141e038bc: mov rcx, rdi
    rcx = v5258;

    // 0x141e038c3: mov r8, rdi
    r8 = v5258;

    // 0x141e038fe: imul rdx, r14
    rdx = v5325;

    // 0x141e03915: mov r8, r12
    r8 = v5114;

    // 0x141e03918: xor r8, rdi
    r8 = v5353;

    // 0x141e0391f: mov rcx, r8
    rcx = v5364;

    // 0x141e03926: mov r9, r8
    r9 = v5364;

    // 0x141e0394d: mov r10, rdi
    r10 = v5428;

    // 0x141e0395a: mov r8, r12
    r8 = v5114;

    // 0x141e0395d: xor r8, rdi
    r8 = v5432;

    // 0x141e03964: mov rcx, r8
    rcx = v5443;

    // 0x141e0396b: mov r9, r8
    r9 = v5443;

    // 0x141e039a4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3013;

    // 0x141e039ab: xor r8, rdi
    r8 = v5530;

    // 0x141e039b2: mov rcx, r8
    rcx = v5541;

    // 0x141e039b9: mov rax, r8
    rax = v5541;

    // 0x141e039c3: add rsi, rdx
    rsi = v5333;

    // 0x141e039d2: mov r15, rbx
    r15 = v4986;

    // 0x141e039e9: imul r14, rcx
    r14 = v5620;

    // 0x141e039fd: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2944;

    // 0x141e03a04: mov r9, r12
    r9 = v5650;

    // 0x141e03a07: xor r9, rdi
    r9 = t16;

    // 0x141e03a0a: imul r9, rdi
    r9 = t17;

    // 0x141e03a0e: mov rcx, r9
    rcx = v5661;

    // 0x141e03a11: shr rcx, 0x3c
    rcx = t18;

    // 0x141e03a15: mov rdx, r9
    rdx = v5661;

    // 0x141e03a18: shr rdx, 0x20
    rdx = t19;

    // 0x141e03a1c: shr rdx, cl
    rdx = t20;

    // 0x141e03a2c: mov rbx, rcx
    rbx = v5692;

    // 0x141e03a2f: xor rdx, r9
    rdx = t21;

    // 0x141e03a32: imul rdx, rdi
    rdx = t22;

    // 0x141e03a40: mov rdi, r12
    rdi = v5650;

    // 0x141e03a43: xor rdi, rax
    rdi = t23;

    // 0x141e03a46: imul rdi, rax
    rdi = t24;

    // 0x141e03a4a: mov rcx, rdi
    rcx = v5724;

    // 0x141e03a4d: shr rcx, 0x3c
    rcx = t25;

    // 0x141e03a51: mov r9, rdi
    r9 = v5724;

    // 0x141e03a54: shr r9, 0x20
    r9 = t26;

    // 0x141e03a58: shr r9, cl
    r9 = t27;

    // 0x141e03a5b: xor r9, rdi
    r9 = t28;

    // 0x141e03a5e: imul r9, rax
    r9 = t29;

    // 0x141e03a62: xor r9, rdx
    r9 = t30;

    // 0x141e03a6f: xor rax, r9
    rax = t31;

    // 0x141e03a7c: mov r10, r12
    r10 = v5650;

    // 0x141e03a7f: xor r10, r9
    r10 = t32;

    // 0x141e03a82: imul r10, r9
    r10 = t33;

    // 0x141e03a86: mov rcx, r10
    rcx = v5791;

    // 0x141e03a89: shr rcx, 0x3c
    rcx = t34;

    // 0x141e03a8d: mov rdi, r10
    rdi = v5791;

    // 0x141e03a90: shr rdi, 0x20
    rdi = t35;

    // 0x141e03a94: shr rdi, cl
    rdi = t36;

    // 0x141e03a97: xor rdi, r10
    rdi = t37;

    // 0x141e03a9a: imul rdi, r9
    rdi = t38;

    // 0x141e03a9e: xor rdi, rdx
    rdi = t39;

    // 0x141e03aab: mov r10, r12
    r10 = v5650;

    // 0x141e03aae: xor r10, r9
    r10 = t40;

    // 0x141e03ab1: imul r10, r9
    r10 = t41;

    // 0x141e03ab5: mov rcx, r10
    rcx = v5849;

    // 0x141e03ab8: shr rcx, 0x3c
    rcx = t42;

    // 0x141e03abc: mov r11, r10
    r11 = v5849;

    // 0x141e03abf: shr r11, 0x20
    r11 = t43;

    // 0x141e03ac3: shr r11, cl
    r11 = t44;

    // 0x141e03ad0: xor rcx, rdi
    rcx = t45;

    // 0x141e03ad3: or rcx, rax
    rcx = t46;

    // 0x141e03ad6: xor r11, r10
    r11 = t47;

    // 0x141e03ad9: imul r11, r9
    r11 = t48;

    // 0x141e03add: xor r11, rdx
    r11 = t49;

    // 0x141e03aea: xor rax, r11
    rax = t50;

    // 0x141e03aed: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4276;

    // 0x141e03afe: or rax, rcx
    rax = t51;

    // 0x141e03b01: sete dil
    rdi = t52;

    // 0x141e03b05: mov r8, rdi
    r8 = v5959;

    // 0x141e03b12: mov rdi, r12
    rdi = v5650;

    // 0x141e03b15: xor rdi, rax
    rdi = t53;

    // 0x141e03b18: imul rdi, rax
    rdi = t54;

    // 0x141e03b1c: mov rcx, rdi
    rcx = v5974;

    // 0x141e03b1f: shr rcx, 0x3c
    rcx = t55;

    // 0x141e03b23: mov r9, rdi
    r9 = v5974;

    // 0x141e03b26: shr r9, 0x20
    r9 = t56;

    // 0x141e03b2a: shr r9, cl
    r9 = t57;

    // 0x141e03b2d: and r8d, r13d
    r8 = t58;

    // 0x141e03b34: xor r9, rdi
    r9 = t59;

    // 0x141e03b37: imul r9, rax
    r9 = t60;

    // 0x141e03b3b: xor r9, rdx
    r9 = t61;

    // 0x141e03b45: mov rax, r9
    rax = v6033;

    // 0x141e03b48: sub rax, rsi
    rax = t62;

    // 0x141e03b4b: sub rax, r14
    rax = t63;

    // 0x141e03b55: sub rax, rbx
    rax = v6061;

    // 0x141e03b62: add rdi, rax
    rdi = t64;

    // 0x141e03b65: imul rdi, r8
    rdi = t65;

    // 0x141e03b69: lea rax, [r14 + rbx]
    rax = v5628;

    // 0x141e03b74: add rax, rdi
    rax = t66;

    // 0x141e03b81: sub r8, rax
    r8 = t67;

    // 0x141e03b8e: mov rbx, r12
    rbx = v5650;

    // 0x141e03b91: xor r12, r10
    r12 = t68;

    // 0x141e03b94: imul r12, r10
    r12 = t69;

    // 0x141e03b98: mov rcx, r12
    rcx = v6152;

    // 0x141e03b9b: shr rcx, 0x3c
    rcx = t70;

    // 0x141e03b9f: mov r9, r12
    r9 = v6152;

    // 0x141e03ba2: shr r9, 0x20
    r9 = t71;

    // 0x141e03ba6: shr r9, cl
    r9 = t72;

    // 0x141e03bb3: mov rax, rbx
    rax = v6143;

    // 0x141e03bb6: xor rax, r13
    rax = t73;

    // 0x141e03bb9: imul rax, r13
    rax = t74;

    // 0x141e03bbd: mov rcx, rax
    rcx = v6192;

    // 0x141e03bc0: shr rcx, 0x3c
    rcx = t75;

    // 0x141e03bc4: mov rdx, rax
    rdx = v6192;

    // 0x141e03bc7: shr rdx, 0x20
    rdx = t76;

    // 0x141e03bcb: shr rdx, cl
    rdx = t77;

    // 0x141e03bce: xor r9, r12
    r9 = t78;

    // 0x141e03bd1: imul r9, r10
    r9 = t79;

    // 0x141e03bd5: xor rdx, rax
    rdx = t80;

    // 0x141e03bd8: imul rdx, r13
    rdx = t81;

    // 0x141e03be6: mov r13, qword ptr [rbp - 0x70]
    r13 = v3102;

    // 0x141e03bf7: imul r8, rax
    r8 = v6133;

    // 0x141e03bfb: xor r9, rdx
    r9 = t82;

    // 0x141e03c19: mov r9, rbx
    r9 = v6143;

    // 0x141e03c1c: xor r9, rax
    r9 = t83;

    // 0x141e03c1f: imul r9, rax
    r9 = t84;

    // 0x141e03c23: mov rcx, r9
    rcx = v6314;

    // 0x141e03c26: shr rcx, 0x3c
    rcx = t85;

    // 0x141e03c2a: mov r10, r9
    r10 = v6314;

    // 0x141e03c2d: shr r10, 0x20
    r10 = t86;

    // 0x141e03c31: shr r10, cl
    r10 = t87;

    // 0x141e03c34: xor r10, r9
    r10 = t88;

    // 0x141e03c37: imul r10, rax
    r10 = t89;

    // 0x141e03c3b: xor r10, rdx
    r10 = t90;

    // 0x141e03c59: mov r10, rbx
    r10 = v6143;

    // 0x141e03c5c: xor r10, rax
    r10 = t91;

    // 0x141e03c5f: imul r10, rax
    r10 = t92;

    // 0x141e03c63: mov rcx, r10
    rcx = v6386;

    // 0x141e03c66: shr rcx, 0x3c
    rcx = t93;

    // 0x141e03c6a: mov r12, r10
    r12 = v6386;

    // 0x141e03c6d: shr r12, 0x20
    r12 = t94;

    // 0x141e03c71: shr r12, cl
    r12 = t95;

    // 0x141e03c7e: mov r9, qword ptr [rbp - 0x48]
    r9 = v4392;

    // 0x141e03c8d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4604;

    // 0x141e03c91: mov r9, qword ptr [rbp - 0x98]
    r9 = v4500;

    // 0x141e03c98: mov r15, qword ptr [rbp - 0x90]
    r15 = v4555;

    // 0x141e03ca3: xor r12, r10
    r12 = t96;

    // 0x141e03ca6: imul r12, rax
    r12 = t97;

    // 0x141e03caa: xor r12, rdx
    r12 = t98;

    // 0x141e03cba: sete r11b
    r11 = t99;

    // 0x141e03ccf: xor rbx, rax
    rbx = t100;

    // 0x141e03cd2: imul rbx, rax
    rbx = t101;

    // 0x141e03cd6: mov rcx, rbx
    rcx = v6492;

    // 0x141e03cd9: shr rcx, 0x3c
    rcx = t102;

    // 0x141e03cdd: mov r9, rbx
    r9 = v6492;

    // 0x141e03ce0: shr r9, 0x20
    r9 = t103;

    // 0x141e03ce4: shr r9, cl
    r9 = t104;

    // 0x141e03ce7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4538;

    // 0x141e03ceb: mov r12, qword ptr [rbp - 0x38]
    r12 = v4622;

    // 0x141e03cef: mov r15, qword ptr [rbp - 0x88]
    r15 = v4729;

    // 0x141e03cfa: xor r9, rbx
    r9 = t105;

    // 0x141e03cfd: imul r9, rax
    r9 = t106;

    // 0x141e03d01: xor r9, rdx
    r9 = t107;

    // 0x141e03d0b: mov rax, r9
    rax = v6549;

    // 0x141e03d0e: sub rax, rsi
    rax = t108;

    // 0x141e03d11: sub rax, r14
    rax = t109;

    // 0x141e03d14: sub rax, qword ptr [rbp - 0xf8]
    rax = v6577;

    // 0x141e03d1b: sub rax, rdi
    rax = t110;

    // 0x141e03d1e: sub rax, r8
    rax = t111;

    // 0x141e03d2b: add rcx, rax
    rcx = t112;

    // 0x141e03d39: add rsi, rdi
    rsi = t113;

    // 0x141e03d3c: add rsi, r8
    rsi = t114;

    // 0x141e03d49: add rdx, rsi
    rdx = t115;

    // 0x141e03d4c: mov al, byte ptr [rbp - 0x50]
    rax = t116;

    // 0x141e03d4f: and al, byte ptr [rbp - 0x28]
    rax = t117;

    // 0x141e03d52: and al, r11b
    rax = t118;

    // 0x141e03d55: movzx eax, al
    rax = t119;

    // 0x141e03d58: and eax, r13d
    rax = t120;

    // 0x141e03d5f: imul rcx, rax
    rcx = t121;

    // 0x141e03d63: add rdx, rcx
    rdx = t122;

    // 0x141e03d74: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6419;

    // 0x141e03d7b: mov rax, r15
    rax = v6725;

    // 0x141e03d81: add rax, rax
    rax = v6729;

    // 0x141e03d84: add rdi, r15
    rdi = v6723;

    // 0x141e03d87: mov rdx, rdi
    rdx = v6744;

    // 0x141e03d8a: sub rdi, rax
    rdi = v6744;

    // 0x141e03d8d: mov rax, qword ptr [rbp - 0xa0]
    rax = v5598;

    // 0x141e03d9c: mov r11, qword ptr [rbp - 0x20]
    r11 = v4270;

    // 0x141e03da0: mov r8, r11
    r8 = v6781;

    // 0x141e03db6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x141e03dba: sub rcx, r8
    rcx = v6808;

    // 0x141e03dc1: mov r14, qword ptr [rbp - 0x18]
    r14 = v5472;

    // 0x141e03dc5: or r14, qword ptr [rbp - 0x78]
    r14 = v3689;

    // 0x141e03dcd: mov r13, qword ptr [rbp - 0x58]
    r13 = v5600;

    // 0x141e03dd1: or r14, r13
    r14 = v6831;

    // 0x141e03dd4: mov rax, r14
    rax = v6851;

    // 0x141e03dd7: imul rax, rcx
    rax = v6810;

    // 0x141e03ddb: add r8, rax
    r8 = v6860;

    // 0x141e03dde: mov r9, qword ptr [rbp - 0x10]
    r9 = v5923;

    // 0x141e03de2: mov r12, qword ptr [rbp - 0x60]
    r12 = v6004;

    // 0x141e03de6: or r9, r12
    r9 = v6874;

    // 0x141e03df3: mov r10, r15
    r10 = v6725;

    // 0x141e03e00: mov rcx, r15
    rcx = v6725;

    // 0x141e03e14: mov r10, rdx
    r10 = v6794;

    // 0x141e03e3b: sub rdi, r8
    rdi = t123;

    // 0x141e03e3e: add rdi, rcx
    rdi = t124;

    // 0x141e03e41: imul rdi, r9
    rdi = t125;

    // 0x141e03e49: mov rcx, r11
    rcx = v6781;

    // 0x141e03e4c: mov rbx, r11
    rbx = v6781;

    // 0x141e03e4f: sub rcx, r8
    rcx = t126;

    // 0x141e03e52: add r8, rdi
    r8 = t127;

    // 0x141e03e55: sub rcx, rdi
    rcx = t128;

    // 0x141e03e58: add rdi, rax
    rdi = t129;

    // 0x141e03e5b: mov rax, qword ptr [rbp - 0x30]
    rax = v6810;

    // 0x141e03e5f: sub rax, rdi
    rax = t130;

    // 0x141e03e62: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6265;

    // 0x141e03e69: imul rcx, r10
    rcx = v7053;

    // 0x141e03e6d: add r8, rcx
    r8 = t131;

    // 0x141e03e70: sub rax, rcx
    rax = t132;

    // 0x141e03e73: mov r11, qword ptr [rbp - 0x40]
    r11 = v6682;

    // 0x141e03e77: imul rax, r11
    rax = t133;

    // 0x141e03e7b: add rax, r8
    rax = t134;

    // 0x141e03e82: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2818;

    // 0x141e03e89: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2831;

    // 0x141e03e90: sub rsi, rdi
    rsi = t135;

    // 0x141e03e93: mov rax, r14
    rax = v6851;

    // 0x141e03e96: imul rax, rsi
    rax = v7130;

    // 0x141e03eab: sub rcx, rdi
    rcx = t136;

    // 0x141e03eae: sub rcx, rax
    rcx = t137;

    // 0x141e03ebb: add rdx, rcx
    rdx = t138;

    // 0x141e03ebe: lea rcx, [rax + rdi]
    rcx = t139;

    // 0x141e03ec2: sub rsi, rax
    rsi = t140;

    // 0x141e03ec5: imul rdx, r9
    rdx = t141;

    // 0x141e03ec9: add rcx, rdx
    rcx = t142;

    // 0x141e03ecc: mov rax, rsi
    rax = v7181;

    // 0x141e03ecf: sub rax, rdx
    rax = t143;

    // 0x141e03ed2: mov r9, r11
    r9 = v7101;

    // 0x141e03ed5: or r9, r10
    r9 = t144;

    // 0x141e03ed8: imul rax, r9
    rax = t145;

    // 0x141e03edc: add rax, rcx
    rax = t146;

    // 0x141e03ee6: mov rax, qword ptr [rbp - 0xe0]
    rax = v3069;

    // 0x141e03eed: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2944;

    // 0x141e03ef4: sub rdx, rax
    rdx = v7245;

    // 0x141e03ef7: mov r8, r13
    r8 = v6849;

    // 0x141e03efa: or r8, r12
    r8 = t147;

    // 0x141e03efd: or r8, r9
    r8 = t148;

    // 0x141e03f00: or r8, qword ptr [rbp - 0x10]
    r8 = v7264;

    // 0x141e03f04: or r8, qword ptr [rbp - 0x18]
    r8 = v7271;

    // 0x141e03f08: imul r8, rdx
    r8 = t149;

    // 0x141e03f0c: add r8, rax
    r8 = v7285;

    // 0x141e03f14: mov rax, rbx
    rax = v7035;

    // 0x141e03f1b: mov r13, rbx
    r13 = v7035;

    // 0x141e03f30: mov r12, rax
    r12 = v7299;

    // 0x141e03f4e: mov rax, qword ptr [rbp - 0x110]
    rax = v4918;

    // 0x141e03f55: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5044;

    // 0x141e03f7f: or rbx, rax
    rbx = v7439;

    // 0x141e03f9e: mov r13, qword ptr [rbp - 0x128]
    r13 = v2673;

    // 0x141e03fa5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6704;

    // 0x141e03fad: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7107;

    // 0x141e03fb5: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7224;

    // 0x141e03ff3: or rax, rcx
    rax = v7641;

    // 0x141e03ff6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3000;

    // 0x141e03ffd: sub rsi, rax
    rsi = v7655;

    // 0x141e04000: imul r14, rsi
    r14 = v7657;

    // 0x141e0400e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5598;

    // 0x141e04018: sub rcx, rax
    rcx = v7673;

    // 0x141e0401b: sub rcx, r14
    rcx = t150;

    // 0x141e04028: add rdx, rcx
    rdx = t151;

    // 0x141e0402b: add rax, r14
    rax = v7665;

    // 0x141e0402e: mov rcx, rsi
    rcx = v7657;

    // 0x141e04034: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6876;

    // 0x141e04038: imul rdx, rdi
    rdx = t152;

    // 0x141e0403c: add rax, rdx
    rax = t153;

    // 0x141e0403f: sub rcx, rdx
    rcx = t154;

    // 0x141e04042: imul rcx, r9
    rcx = t155;

    // 0x141e04046: add rcx, rax
    rcx = t156;

    // 0x141e04050: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3013;

    // 0x141e04057: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4604;

    // 0x141e0405b: sub rsi, rcx
    rsi = v7771;

    // 0x141e04062: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4246;

    // 0x141e04069: sub rdx, rcx
    rdx = v7785;

    // 0x141e0407a: add rcx, rsi
    rcx = v7781;

    // 0x141e0407d: sub rdx, rsi
    rdx = v7787;

    // 0x141e04080: sub rax, rsi
    rax = v7797;

    // 0x141e04083: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6265;

    // 0x141e0408e: add rcx, rdx
    rcx = v7827;

    // 0x141e04091: sub rax, rdx
    rax = v7817;

    // 0x141e04094: mov r12, qword ptr [rbp - 0x40]
    r12 = v6682;

    // 0x141e0409c: add rax, rcx
    rax = v7831;

    // 0x141e040b0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3041;

    // 0x141e040b7: sub rdi, rax
    rdi = v7876;

    // 0x141e040bf: mov r8, qword ptr [rbp - 0x148]
    r8 = v3028;

    // 0x141e040c6: sbb r8, rcx
    r8 = v7888;

    // 0x141e040c9: mov dl, byte ptr [rbp - 0x50]
    rdx = t157;

    // 0x141e040cc: and dl, byte ptr [rbp - 0x90]
    rdx = t158;

    // 0x141e040d2: and dl, byte ptr [rbp - 0x28]
    rdx = t159;

    // 0x141e040d5: movzx edx, dl
    rdx = t160;

    // 0x141e040d8: and edx, dword ptr [rbp - 0x70]
    rdx = t161;

    // 0x141e040db: mov r9, r10
    r9 = v7671;

    // 0x141e040ec: or rdx, rsi
    rdx = v7919;

    // 0x141e040ef: mov rsi, r8
    rsi = v7890;

    // 0x141e040fa: add rdx, rax
    rdx = v7874;

    // 0x141e0410e: mov r8, qword ptr [rbp - 0x150]
    r8 = v3054;

    // 0x141e04115: mov rcx, r8
    rcx = v8003;

    // 0x141e04118: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6419;

    // 0x141e0411f: sub rcx, r14
    rcx = v8005;

    // 0x141e04122: imul rcx, qword ptr [rbp - 0x80]
    rcx = v8009;

    // 0x141e04134: add rcx, r14
    rcx = v8017;

    // 0x141e04137: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2844;

    // 0x141e0413e: sub rdx, rcx
    rdx = t162;

    // 0x141e04141: add rdx, rax
    rdx = t163;

    // 0x141e04144: mov r9, qword ptr [rbp - 0x20]
    r9 = v4270;

    // 0x141e04148: sub r9, rcx
    r9 = t164;

    // 0x141e0414b: mov r10, qword ptr [rbp - 0x58]
    r10 = v5600;

    // 0x141e0414f: imul r9, r10
    r9 = v8058;

    // 0x141e04153: sub rdx, r9
    rdx = t165;

    // 0x141e04160: add rax, rdx
    rax = t166;

    // 0x141e04163: imul rax, qword ptr [rbp - 0x38]
    rax = t167;

    // 0x141e04175: add rsi, rsi
    rsi = v8096;

    // 0x141e04182: add rdx, r14
    rdx = v8111;

    // 0x141e04185: mov rdi, rdx
    rdi = v8113;

    // 0x141e04188: sub rdx, rsi
    rdx = v8113;

    // 0x141e04198: mov rsi, r14
    rsi = v8007;

    // 0x141e041b9: add r9, rcx
    r9 = t168;

    // 0x141e041c7: sub rdx, r9
    rdx = t169;

    // 0x141e041ca: add rdx, r15
    rdx = t170;

    // 0x141e041d7: imul rcx, r8
    rcx = t171;

    // 0x141e041db: sub rdx, rax
    rdx = t172;

    // 0x141e041de: sub rcx, r9
    rcx = t173;

    // 0x141e041e1: sub rcx, rax
    rcx = t174;

    // 0x141e041e4: add r9, rax
    r9 = t175;

    // 0x141e041e7: imul rdx, r11
    rdx = v8240;

    // 0x141e041eb: sub rcx, rdx
    rcx = t176;

    // 0x141e041ee: add r9, rdx
    r9 = t177;

    // 0x141e041f1: imul rcx, r12
    rcx = t178;

    // 0x141e041f5: add r9, rcx
    r9 = t179;

    // 0x141e04209: mov rax, qword ptr [rbp - 0x118]
    rax = v5158;

    // 0x141e04213: imul rcx, r10
    rcx = v8319;

    // 0x141e04217: mov r9, r10
    r9 = v8066;

    // 0x141e0421d: mov rax, qword ptr [rbp - 0x100]
    rax = v6033;

    // 0x141e04224: sub rax, rcx
    rax = t180;

    // 0x141e04231: add rsi, rax
    rsi = t181;

    // 0x141e0423e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3689;

    // 0x141e04242: imul rax, r8
    rax = v8361;

    // 0x141e04246: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2987;

    // 0x141e04253: add rdx, qword ptr [rbp - 0x98]
    rdx = t182;

    // 0x141e0425a: mov r10, qword ptr [rbp - 0x60]
    r10 = v6004;

    // 0x141e0425e: imul rsi, r10
    rsi = t183;

    // 0x141e04262: sub rdx, rsi
    rdx = t184;

    // 0x141e0426f: add rdi, rdx
    rdi = t185;

    // 0x141e04279: add rcx, rsi
    rcx = t186;

    // 0x141e04286: add rdx, rcx
    rdx = t187;

    // 0x141e04289: imul rdi, r12
    rdi = t188;

    // 0x141e0428d: add rdx, rdi
    rdx = t189;

    // 0x141e042a1: imul rcx, r8
    rcx = v8468;

    // 0x141e042b7: sub rcx, rdx
    rcx = v8470;

    // 0x141e042c7: imul rsi, r9
    rsi = v8498;

    // 0x141e042e0: sub rcx, rdi
    rcx = v8510;

    // 0x141e042f0: imul r8, r10
    r8 = t190;

    // 0x141e042f4: sub rcx, r8
    rcx = t191;

    // 0x141e04301: add r9, rcx
    r9 = t192;

    // 0x141e04304: imul r9, r11
    r9 = v8564;

    // 0x141e04308: sub rcx, r9
    rcx = t193;

    // 0x141e04315: add r10, rcx
    r10 = t194;

    // 0x141e04318: imul r10, r12
    r10 = t195;

    // 0x141e0431c: add rax, rdx
    rax = v8371;

    // 0x141e04322: add rax, rdi
    rax = v8606;

    // 0x141e04325: add rax, r8
    rax = t196;

    // 0x141e04328: add rax, r9
    rax = t197;

    // 0x141e0432b: add rax, r10
    rax = t198;

    // 0x141e0432e: add rax, qword ptr [rbp - 0x48]
    rax = t199;

    // 0x141e0433c: add rcx, rax
    rcx = t200;

    // 0x141e0433f: mov r12, r13
    r12 = v7524;

    // 0x141e04349: pop rbp
    rbp = v2057;

    // 0x14039046e: mov rsp, r12
    rsp = v8664;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7539;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7552;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7289;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7750;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7853;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8296;

    // 0x14038d2f8: pop rax
    rax = v8724;

    // 0x14038d313: pop rax
    rax = v8992;

    // 0x14038d3d5: pop rbx
    rbx = v8742;

    // 0x14038d3d6: pop rax
    rax = v9039;

    // 0x141487c14: mov rax, qword ptr [r12 + 0xb8]
    rax = v9101;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9417;

    // 0x14038efcd: mov rsp, r12
    rsp = v9384;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;

    // 0x14038f004: mov r12, rsp
    r12 = v9457;

    // 0x142af7275: mov rcx, qword ptr [r12]
    rcx = v8692;

    // 0x142af7279: mov rdx, qword ptr [r12 + 0x48]
    rdx = v8704;

    // 0x142af727e: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8712;

    // 0x142af7296: mov r8, qword ptr [r12 + 0x148]
    r8 = v9114;

    // 0x142af729e: mov r9, qword ptr [r12 + 0x150]
    r9 = v8744;

    // 0x142af72a6: mov r10, qword ptr [r12 + 0x168]
    r10 = v8748;

    // 0x142af72ea: mov rdi, rsi
    rdi = v10535;

    // 0x142af72ff: xor rdi, r10
    rdi = t211;

    // 0x140422d9f: mov rsp, r12
    rsp = v10432;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10554;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10574;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10465;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10603;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10616;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10511;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8726;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8728;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8734;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10451;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10574;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10537;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10707;

    // 0x14014ff7b: mov rax, rcx
    rax = v10701;

    // 0x14014ff88: mov r10, rsi
    r10 = v10835;

    // 0x14014ff8b: imul r10, r8
    r10 = t212;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10843;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t213;

    // 0x14014ff96: mov rcx, r10
    rcx = v10843;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t214;

    // 0x14014ff9d: shr rbx, cl
    rbx = t215;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10757;

    // 0x14014ffa3: xor rbx, r10
    rbx = t216;

    // 0x14014ffa6: imul rbx, r8
    rbx = t217;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t218;

    // 0x14014ffb1: or rax, r9
    rax = v10731;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t219;

    // 0x14014ffc9: neg rcx
    rcx = t220;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t221;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t222;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t223;

    // 0x14014fff8: imul rdx, rbx
    rdx = t224;

    // 0x140150003: sub r9, rdx
    r9 = t225;

    // 0x140150006: mov rdx, rax
    rdx = v10899;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t289;
    *(uint8_t*)0x7fff001fef96 = t290;
    *(uint8_t*)0x7fff001fef95 = t291;
    *(uint8_t*)0x7fff001fef94 = t292;
    *(uint8_t*)0x7fff001fef93 = t293;
    *(uint8_t*)0x7fff001fef92 = t294;
    *(uint8_t*)0x7fff001fef91 = t295;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t296;
    *(uint8_t*)0x7fff001fef9e = t297;
    *(uint8_t*)0x7fff001fef9d = t298;
    *(uint8_t*)0x7fff001fef9c = t299;
    *(uint8_t*)0x7fff001fef9b = t300;
    *(uint8_t*)0x7fff001fef9a = t301;
    *(uint8_t*)0x7fff001fef99 = t302;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ef218: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141947e91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141947ea2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e03060: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e0306f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x19;
    *(uint8_t*)0x7fff001fed4c = 0xd3;
    *(uint8_t*)0x7fff001fed4b = 0x74;
    *(uint8_t*)0x7fff001fed4a = 0x27;
    *(uint8_t*)0x7fff001fed49 = 0xea;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141e0307b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t310;
    *(uint8_t*)0x7fff001fee06 = t311;
    *(uint8_t*)0x7fff001fee05 = t312;
    *(uint8_t*)0x7fff001fee04 = t313;
    *(uint8_t*)0x7fff001fee03 = t314;
    *(uint8_t*)0x7fff001fee02 = t315;
    *(uint8_t*)0x7fff001fee01 = t316;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141e03084: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t317;
    *(uint8_t*)0x7fff001fed76 = t318;
    *(uint8_t*)0x7fff001fed75 = t319;
    *(uint8_t*)0x7fff001fed74 = t320;
    *(uint8_t*)0x7fff001fed73 = t321;
    *(uint8_t*)0x7fff001fed72 = t322;
    *(uint8_t*)0x7fff001fed71 = t323;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x141e03090: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t324;
    *(uint8_t*)0x7fff001fed06 = t325;
    *(uint8_t*)0x7fff001fed05 = t326;
    *(uint8_t*)0x7fff001fed04 = t327;
    *(uint8_t*)0x7fff001fed03 = t328;
    *(uint8_t*)0x7fff001fed02 = t329;
    *(uint8_t*)0x7fff001fed01 = t330;
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x141e0309f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x141e030c5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3a179f24cf989ffd;

    // 0x141e030d8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3a179f24cf989ffe;

    // 0x141e030df: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x141e0310b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v2944;

    // 0x141e03134: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2987;

    // 0x141e03143: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t338;
    *(uint8_t*)0x7fff001fecfe = t339;
    *(uint8_t*)0x7fff001fecfd = t340;
    *(uint8_t*)0x7fff001fecfc = t341;
    *(uint8_t*)0x7fff001fecfb = t342;
    *(uint8_t*)0x7fff001fecfa = t343;
    *(uint8_t*)0x7fff001fecf9 = t344;
    *(uint64_t*)0x7fff001fecf8 = v3000;

    // 0x141e03152: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3013;

    // 0x141e03169: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3028;

    // 0x141e03178: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3041;

    // 0x141e03187: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t345;
    *(uint8_t*)0x7fff001fece6 = t346;
    *(uint8_t*)0x7fff001fece5 = t347;
    *(uint8_t*)0x7fff001fece4 = t348;
    *(uint8_t*)0x7fff001fece3 = t349;
    *(uint8_t*)0x7fff001fece2 = t350;
    *(uint8_t*)0x7fff001fece1 = t351;
    *(uint64_t*)0x7fff001fece0 = v3054;

    // 0x141e031a6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x216af7c7a2009651;

    // 0x141e031b9: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x216af7c7a2009652;

    // 0x141e031c0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3102;

    // 0x141e031e7: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
    *(uint64_t*)0x7fff001fee20 = v3144;

    // 0x141e03222: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t359;
    *(uint8_t*)0x7fff001fee16 = t360;
    *(uint8_t*)0x7fff001fee15 = t361;
    *(uint8_t*)0x7fff001fee14 = t362;
    *(uint8_t*)0x7fff001fee13 = t363;
    *(uint8_t*)0x7fff001fee12 = t364;
    *(uint8_t*)0x7fff001fee11 = t365;
    *(uint64_t*)0x7fff001fee10 = v3201;

    // 0x141e03249: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t366;
    *(uint8_t*)0x7fff001fee1e = t367;
    *(uint8_t*)0x7fff001fee1d = t368;
    *(uint8_t*)0x7fff001fee1c = t369;
    *(uint8_t*)0x7fff001fee1b = t370;
    *(uint8_t*)0x7fff001fee1a = t371;
    *(uint8_t*)0x7fff001fee19 = t372;
    *(uint64_t*)0x7fff001fee18 = v3255;

    // 0x141e032b7: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141e032f3: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3069;

    // 0x141e0331f: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3411;

    // 0x141e0333c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v3537;

    // 0x141e03344: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v3552;

    // 0x141e03350: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t387;
    *(uint8_t*)0x7fff001fee16 = t388;
    *(uint8_t*)0x7fff001fee15 = t389;
    *(uint8_t*)0x7fff001fee14 = t390;
    *(uint8_t*)0x7fff001fee13 = t391;
    *(uint8_t*)0x7fff001fee12 = t392;
    *(uint8_t*)0x7fff001fee11 = t393;
    *(uint64_t*)0x7fff001fee10 = v3569;

    // 0x141e0335c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t394;
    *(uint8_t*)0x7fff001fee1e = t395;
    *(uint8_t*)0x7fff001fee1d = t396;
    *(uint8_t*)0x7fff001fee1c = t397;
    *(uint8_t*)0x7fff001fee1b = t398;
    *(uint8_t*)0x7fff001fee1a = t399;
    *(uint8_t*)0x7fff001fee19 = t400;
    *(uint64_t*)0x7fff001fee18 = v3586;

    // 0x141e033a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e033ae: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3689;

    // 0x141e033d7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3726;

    // 0x141e0356e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x99c8436a56adbb5f;

    // 0x141e03585: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x73 = 0x0;
    *(uint8_t*)0x72 = 0x0;
    *(uint8_t*)0x71 = 0x0;
    *(uint8_t*)0x70 = 0x0;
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
    *(uint128_t*)0x64 = 0x0;

    // 0x141e03591: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4246;

    // 0x141e0359c: mov dword ptr [rdx + rsi], ecx
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x0;
    *(uint32_t*)0x74 = 0x0;

    // 0x141e0360e: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4392;

    // 0x141e0366d: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4500;

    // 0x141e03678: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4276;

    // 0x141e03683: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4538;

    // 0x141e0368d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v4555;

    // 0x141e0369d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4270;

    // 0x141e036a7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4604;

    // 0x141e036ae: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4622;

    // 0x141e036d2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e036d8: cmp rax, rsi
    *(bytes<0>*)<sym> = v4672;

    // 0x141e036f2: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4729;

    // 0x141e0378f: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x69;
    *(uint8_t*)0x7fff001fed26 = 0x71;
    *(uint8_t*)0x7fff001fed25 = 0x38;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0x68;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0x17;
    *(uint64_t*)0x7fff001fed20 = v4918;

    // 0x141e03801: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0xa;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v5044;

    // 0x141e0386b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x8;
    *(uint8_t*)0x7fff001fed1e = 0xb0;
    *(uint8_t*)0x7fff001fed1d = 0x69;
    *(uint8_t*)0x7fff001fed1c = 0x49;
    *(uint8_t*)0x7fff001fed1b = 0x86;
    *(uint8_t*)0x7fff001fed1a = 0xb0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v5158;

    // 0x141e03946: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbba4645dd973f661;

    // 0x141e03978: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5472;

    // 0x141e039d8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5600;

    // 0x141e03af4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5923;

    // 0x141e03b2d: and r8d, r13d
    *(bytes<0>*)<sym> = t401;

    // 0x141e03b30: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t402;
    *(uint8_t*)0x7fff001fedd6 = t403;
    *(uint8_t*)0x7fff001fedd5 = t404;
    *(uint8_t*)0x7fff001fedd4 = t405;
    *(uint8_t*)0x7fff001fedd3 = t406;
    *(uint8_t*)0x7fff001fedd2 = t407;
    *(uint8_t*)0x7fff001fedd1 = t408;
    *(uint64_t*)0x7fff001fedd0 = v6004;

    // 0x141e03b3e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t409;
    *(uint8_t*)0x7fff001fed36 = t410;
    *(uint8_t*)0x7fff001fed35 = t411;
    *(uint8_t*)0x7fff001fed34 = t412;
    *(uint8_t*)0x7fff001fed33 = t413;
    *(uint8_t*)0x7fff001fed32 = t414;
    *(uint8_t*)0x7fff001fed31 = t415;
    *(uint64_t*)0x7fff001fed30 = v6033;

    // 0x141e03b4e: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5941;

    // 0x141e03b6d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6102;

    // 0x141e03bdc: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xdd;
    *(uint8_t*)0x7fff001fed96 = 0xb6;
    *(uint8_t*)0x7fff001fed95 = 0x6;
    *(uint8_t*)0x7fff001fed94 = 0xcb;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0xce;
    *(uint8_t*)0x7fff001fed91 = 0x61;
    *(uint64_t*)0x7fff001fed90 = v5598;

    // 0x141e03bf0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6265;

    // 0x141e03c08: cmp r9, rax
    *(bytes<0>*)<sym> = t416;

    // 0x141e03c48: cmp r10, rax
    *(bytes<0>*)<sym> = t417;

    // 0x141e03c86: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6419;

    // 0x141e03c9f: mov qword ptr [r9 + r15], rcx
    *(uint64_t*)0x7fff001fecd0 = v6432;

    // 0x141e03cb7: cmp r12, rax
    *(bytes<0>*)<sym> = t418;

    // 0x141e03cf6: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6525;

    // 0x141e03d04: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v6549;

    // 0x141e03d55: movzx eax, al
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x141e03d58: and eax, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x141e03d5b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t429;
    *(uint8_t*)0x7fff001fedf6 = t430;
    *(uint8_t*)0x7fff001fedf5 = t431;
    *(uint8_t*)0x7fff001fedf4 = t432;
    *(uint8_t*)0x7fff001fedf3 = t433;
    *(uint8_t*)0x7fff001fedf2 = t434;
    *(uint8_t*)0x7fff001fedf1 = t435;
    *(uint64_t*)0x7fff001fedf0 = v6682;

    // 0x141e03d66: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t436;
    *(uint8_t*)0x7fff001fedee = t437;
    *(uint8_t*)0x7fff001feded = t438;
    *(uint8_t*)0x7fff001fedec = t439;
    *(uint8_t*)0x7fff001fedeb = t440;
    *(uint8_t*)0x7fff001fedea = t441;
    *(uint8_t*)0x7fff001fede9 = t442;
    *(uint64_t*)0x7fff001fede8 = v6704;

    // 0x141e03dbd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v6810;

    // 0x141e03dc9: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6831;

    // 0x141e03df9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6887;

    // 0x141e03e1d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e03e25: cmp r10d, 0x93a6333
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e03e45: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t406;
    *(uint8_t*)0x7fff001fedfa = t407;
    *(uint8_t*)0x7fff001fedf9 = t408;
    *(uint64_t*)0x7fff001fedf8 = v6876;

    // 0x141e03e7e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v7107;

    // 0x141e03edf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t461;
    *(uint8_t*)0x7fff001fed76 = t462;
    *(uint8_t*)0x7fff001fed75 = t463;
    *(uint8_t*)0x7fff001fed74 = t464;
    *(uint8_t*)0x7fff001fed73 = t465;
    *(uint8_t*)0x7fff001fed72 = t466;
    *(uint8_t*)0x7fff001fed71 = t467;
    *(uint64_t*)0x7fff001fed70 = v7224;

    // 0x141e03f37: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e03f3e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x141e03f5c: mov qword ptr [rdx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v7384;

    // 0x141e03f84: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e03f92: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e03f9c: cmp esi, edx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141e03fa9: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v7526;

    // 0x141e03fb1: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v7539;

    // 0x141e03fbc: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v7552;

    // 0x141e03fc0: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t489;
    *(uint8_t*)0x7fff001feece = t490;
    *(uint8_t*)0x7fff001feecd = t491;
    *(uint8_t*)0x7fff001feecc = t492;
    *(uint8_t*)0x7fff001feecb = t493;
    *(uint8_t*)0x7fff001feeca = t494;
    *(uint8_t*)0x7fff001feec9 = t495;
    *(uint64_t*)0x7fff001feec8 = v7289;

    // 0x141e03fd2: test r11d, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x141e04049: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v7750;

    // 0x141e0409f: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7853;

    // 0x141e040d5: movzx edx, dl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x141e040d8: and edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t505;

    // 0x141e04100: mov qword ptr [r13 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v7973;

    // 0x141e04107: mov qword ptr [r13 + 0x160], rdx
    *(uint64_t*)0x7fff001fefa0 = v7965;

    // 0x141e041a5: cmp rdi, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = v8133;

    // 0x141e041b3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e041f8: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
    *(uint64_t*)0x7fff001fefb0 = v8296;

    // 0x141e04290: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t513;
    *(uint8_t*)0x7fff001fefde = t514;
    *(uint8_t*)0x7fff001fefdd = t515;
    *(uint8_t*)0x7fff001fefdc = t516;
    *(uint8_t*)0x7fff001fefdb = t517;
    *(uint8_t*)0x7fff001fefda = t518;
    *(uint8_t*)0x7fff001fefd9 = t519;
    *(uint64_t*)0x7fff001fefd8 = v8449;

    // 0x14039047e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x140390482;

    // 0x1404044a4: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1404044a9;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t520;
    *(uint8_t*)0x7fff001fee3e = t521;
    *(uint8_t*)0x7fff001fee3d = t522;
    *(uint8_t*)0x7fff001fee3c = t523;
    *(uint8_t*)0x7fff001fee3b = t524;
    *(uint8_t*)0x7fff001fee3a = t525;
    *(uint8_t*)0x7fff001fee39 = t526;
    *(uint64_t*)0x7fff001fee38 = v8692;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t527;
    *(uint8_t*)0x7fff001fee66 = t528;
    *(uint8_t*)0x7fff001fee65 = t529;
    *(uint8_t*)0x7fff001fee64 = t530;
    *(uint8_t*)0x7fff001fee63 = t531;
    *(uint8_t*)0x7fff001fee62 = t532;
    *(uint8_t*)0x7fff001fee61 = t533;
    *(uint64_t*)0x7fff001fee60 = v8698;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8702;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t534;
    *(uint8_t*)0x7fff001fee86 = t535;
    *(uint8_t*)0x7fff001fee85 = t536;
    *(uint8_t*)0x7fff001fee84 = t537;
    *(uint8_t*)0x7fff001fee83 = t538;
    *(uint8_t*)0x7fff001fee82 = t539;
    *(uint8_t*)0x7fff001fee81 = t540;
    *(uint64_t*)0x7fff001fee80 = v8704;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t541;
    *(uint8_t*)0x7fff001feebe = t542;
    *(uint8_t*)0x7fff001feebd = t543;
    *(uint8_t*)0x7fff001feebc = t544;
    *(uint8_t*)0x7fff001feebb = t545;
    *(uint8_t*)0x7fff001feeba = t546;
    *(uint8_t*)0x7fff001feeb9 = t547;
    *(uint64_t*)0x7fff001feeb8 = v8712;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8724;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8978;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8992;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9026;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9039;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t548;
    *(uint8_t*)0x7fff001fee1e = t549;
    *(uint8_t*)0x7fff001fee1d = t550;
    *(uint8_t*)0x7fff001fee1c = t551;
    *(uint8_t*)0x7fff001fee1b = t552;
    *(uint8_t*)0x7fff001fee1a = t553;
    *(uint8_t*)0x7fff001fee19 = t554;
    *(uint64_t*)0x7fff001fee18 = v8742;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9101;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t555;
    *(uint8_t*)0x7fff001fef1e = t556;
    *(uint8_t*)0x7fff001fef1d = t557;
    *(uint8_t*)0x7fff001fef1c = t558;
    *(uint8_t*)0x7fff001fef1b = t559;
    *(uint8_t*)0x7fff001fef1a = t560;
    *(uint8_t*)0x7fff001fef19 = t561;
    *(uint64_t*)0x7fff001fef18 = v8722;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9117;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t562;
    *(uint8_t*)0x7fff001fef2e = t563;
    *(uint8_t*)0x7fff001fef2d = t564;
    *(uint8_t*)0x7fff001fef2c = t565;
    *(uint8_t*)0x7fff001fef2b = t566;
    *(uint8_t*)0x7fff001fef2a = t567;
    *(uint8_t*)0x7fff001fef29 = t568;
    *(uint64_t*)0x7fff001fef28 = v8726;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t569;
    *(uint8_t*)0x7fff001fef36 = t570;
    *(uint8_t*)0x7fff001fef35 = t571;
    *(uint8_t*)0x7fff001fef34 = t572;
    *(uint8_t*)0x7fff001fef33 = t573;
    *(uint8_t*)0x7fff001fef32 = t574;
    *(uint8_t*)0x7fff001fef31 = t575;
    *(uint64_t*)0x7fff001fef30 = v8728;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8730;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t576;
    *(uint8_t*)0x7fff001fef56 = t577;
    *(uint8_t*)0x7fff001fef55 = t578;
    *(uint8_t*)0x7fff001fef54 = t579;
    *(uint8_t*)0x7fff001fef53 = t580;
    *(uint8_t*)0x7fff001fef52 = t581;
    *(uint8_t*)0x7fff001fef51 = t582;
    *(uint64_t*)0x7fff001fef50 = v8734;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8736;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t583;
    *(uint8_t*)0x7fff001fef86 = t584;
    *(uint8_t*)0x7fff001fef85 = t585;
    *(uint8_t*)0x7fff001fef84 = t586;
    *(uint8_t*)0x7fff001fef83 = t587;
    *(uint8_t*)0x7fff001fef82 = t588;
    *(uint8_t*)0x7fff001fef81 = t589;
    *(uint64_t*)0x7fff001fef80 = v9114;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t590;
    *(uint8_t*)0x7fff001fef8e = t591;
    *(uint8_t*)0x7fff001fef8d = t592;
    *(uint8_t*)0x7fff001fef8c = t593;
    *(uint8_t*)0x7fff001fef8b = t594;
    *(uint8_t*)0x7fff001fef8a = t595;
    *(uint8_t*)0x7fff001fef89 = t596;
    *(uint64_t*)0x7fff001fef88 = v8744;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t597;
    *(uint8_t*)0x7fff001fefa6 = t598;
    *(uint8_t*)0x7fff001fefa5 = t599;
    *(uint8_t*)0x7fff001fefa4 = t600;
    *(uint8_t*)0x7fff001fefa3 = t601;
    *(uint8_t*)0x7fff001fefa2 = t602;
    *(uint8_t*)0x7fff001fefa1 = t603;
    *(uint64_t*)0x7fff001fefa0 = v8748;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x141487c1c: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x141487c2f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9417;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9439;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t604;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v8805;
    *(uint8_t*)0x7fff001fedde = v8806;
    *(uint8_t*)0x7fff001feddd = v8807;
    *(uint8_t*)0x7fff001feddc = v8808;
    *(uint8_t*)0x7fff001feddb = v8809;
    *(uint8_t*)0x7fff001fedda = v8810;
    *(uint8_t*)0x7fff001fedd9 = v8811;
    *(uint8_t*)0x7fff001fedd7 = v8786;
    *(uint8_t*)0x7fff001fedd6 = v8787;
    *(uint8_t*)0x7fff001fedd5 = v8788;
    *(uint8_t*)0x7fff001fedd4 = v8789;
    *(uint8_t*)0x7fff001fedd3 = v8790;
    *(uint8_t*)0x7fff001fedd2 = v8791;
    *(uint8_t*)0x7fff001fedd1 = v8792;
    *(uint128_t*)0x7fff001fedd0 = v9472;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t605;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v8835;
    *(uint8_t*)0x7fff001fedfe = v8836;
    *(uint8_t*)0x7fff001fedfd = v8837;
    *(uint8_t*)0x7fff001fedfc = v8838;
    *(uint8_t*)0x7fff001fedfb = v8839;
    *(uint8_t*)0x7fff001fedfa = v8840;
    *(uint8_t*)0x7fff001fedf9 = v8841;
    *(uint8_t*)0x7fff001fedf7 = v8816;
    *(uint8_t*)0x7fff001fedf6 = v8817;
    *(uint8_t*)0x7fff001fedf5 = v8818;
    *(uint8_t*)0x7fff001fedf4 = v8819;
    *(uint8_t*)0x7fff001fedf3 = v8820;
    *(uint8_t*)0x7fff001fedf2 = v8821;
    *(uint8_t*)0x7fff001fedf1 = v8822;
    *(uint128_t*)0x7fff001fedf0 = v9549;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t606;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v8876;
    *(uint8_t*)0x7fff001fee1e = v8877;
    *(uint8_t*)0x7fff001fee1d = v8878;
    *(uint8_t*)0x7fff001fee1c = v8879;
    *(uint8_t*)0x7fff001fee1b = v8880;
    *(uint8_t*)0x7fff001fee1a = v8881;
    *(uint8_t*)0x7fff001fee19 = v8882;
    *(uint8_t*)0x7fff001fee17 = v8865;
    *(uint8_t*)0x7fff001fee16 = v8866;
    *(uint8_t*)0x7fff001fee15 = v8867;
    *(uint8_t*)0x7fff001fee14 = v8868;
    *(uint8_t*)0x7fff001fee13 = v8869;
    *(uint8_t*)0x7fff001fee12 = v8870;
    *(uint8_t*)0x7fff001fee11 = v8871;
    *(uint128_t*)0x7fff001fee10 = v9626;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t607;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v8982;
    *(uint8_t*)0x7fff001fee5e = v8983;
    *(uint8_t*)0x7fff001fee5d = v8984;
    *(uint8_t*)0x7fff001fee5c = v8985;
    *(uint8_t*)0x7fff001fee5b = v8986;
    *(uint8_t*)0x7fff001fee5a = v8987;
    *(uint8_t*)0x7fff001fee59 = v8988;
    *(uint8_t*)0x7fff001fee58 = v8989;
    *(uint8_t*)0x7fff001fee57 = v8944;
    *(uint8_t*)0x7fff001fee56 = v8945;
    *(uint8_t*)0x7fff001fee55 = v8946;
    *(uint8_t*)0x7fff001fee54 = v8947;
    *(uint8_t*)0x7fff001fee53 = v8948;
    *(uint8_t*)0x7fff001fee52 = v8949;
    *(uint8_t*)0x7fff001fee51 = v8950;
    *(uint128_t*)0x7fff001fee50 = v9779;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t608;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9172;
    *(uint8_t*)0x7fff001feebe = v9173;
    *(uint8_t*)0x7fff001feebd = v9174;
    *(uint8_t*)0x7fff001feebc = v9175;
    *(uint8_t*)0x7fff001feebb = v9176;
    *(uint8_t*)0x7fff001feeba = v9177;
    *(uint8_t*)0x7fff001feeb9 = v9178;
    *(uint8_t*)0x7fff001feeb7 = v9161;
    *(uint8_t*)0x7fff001feeb6 = v9162;
    *(uint8_t*)0x7fff001feeb5 = v9163;
    *(uint8_t*)0x7fff001feeb4 = v9164;
    *(uint8_t*)0x7fff001feeb3 = v9165;
    *(uint8_t*)0x7fff001feeb2 = v9166;
    *(uint8_t*)0x7fff001feeb1 = v9167;
    *(uint128_t*)0x7fff001feeb0 = v10008;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t609;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9194;
    *(uint8_t*)0x7fff001feece = v9195;
    *(uint8_t*)0x7fff001feecd = v9196;
    *(uint8_t*)0x7fff001feecc = v9197;
    *(uint8_t*)0x7fff001feecb = v9198;
    *(uint8_t*)0x7fff001feeca = v9199;
    *(uint8_t*)0x7fff001feec9 = v9200;
    *(uint8_t*)0x7fff001feec7 = v9183;
    *(uint8_t*)0x7fff001feec6 = v9184;
    *(uint8_t*)0x7fff001feec5 = v9185;
    *(uint8_t*)0x7fff001feec4 = v9186;
    *(uint8_t*)0x7fff001feec3 = v9187;
    *(uint8_t*)0x7fff001feec2 = v9188;
    *(uint8_t*)0x7fff001feec1 = v9189;
    *(uint128_t*)0x7fff001feec0 = v10047;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t610;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9235;
    *(uint8_t*)0x7fff001feeee = v9236;
    *(uint8_t*)0x7fff001feeed = v9237;
    *(uint8_t*)0x7fff001feeec = v9238;
    *(uint8_t*)0x7fff001feeeb = v9239;
    *(uint8_t*)0x7fff001feeea = v9240;
    *(uint8_t*)0x7fff001feee9 = v9241;
    *(uint8_t*)0x7fff001feee7 = v9216;
    *(uint8_t*)0x7fff001feee6 = v9217;
    *(uint8_t*)0x7fff001feee5 = v9218;
    *(uint8_t*)0x7fff001feee4 = v9219;
    *(uint8_t*)0x7fff001feee3 = v9220;
    *(uint8_t*)0x7fff001feee2 = v9221;
    *(uint8_t*)0x7fff001feee1 = v9222;
    *(uint128_t*)0x7fff001feee0 = v10124;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t611;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9295;
    *(uint8_t*)0x7fff001fef1e = v9296;
    *(uint8_t*)0x7fff001fef1d = v9297;
    *(uint8_t*)0x7fff001fef1c = v9298;
    *(uint8_t*)0x7fff001fef1b = v9299;
    *(uint8_t*)0x7fff001fef1a = v9300;
    *(uint8_t*)0x7fff001fef19 = v9301;
    *(uint8_t*)0x7fff001fef17 = v9276;
    *(uint8_t*)0x7fff001fef16 = v9277;
    *(uint8_t*)0x7fff001fef15 = v9278;
    *(uint8_t*)0x7fff001fef14 = v9279;
    *(uint8_t*)0x7fff001fef13 = v9280;
    *(uint8_t*)0x7fff001fef12 = v9281;
    *(uint8_t*)0x7fff001fef11 = v9282;
    *(uint128_t*)0x7fff001fef10 = v10239;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t612;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9325;
    *(uint8_t*)0x7fff001fef2e = v9326;
    *(uint8_t*)0x7fff001fef2d = v9327;
    *(uint8_t*)0x7fff001fef2c = v9328;
    *(uint8_t*)0x7fff001fef2b = v9329;
    *(uint8_t*)0x7fff001fef2a = v9330;
    *(uint8_t*)0x7fff001fef29 = v9331;
    *(uint8_t*)0x7fff001fef27 = v9306;
    *(uint8_t*)0x7fff001fef26 = v9307;
    *(uint8_t*)0x7fff001fef25 = v9308;
    *(uint8_t*)0x7fff001fef24 = v9309;
    *(uint8_t*)0x7fff001fef23 = v9310;
    *(uint8_t*)0x7fff001fef22 = v9311;
    *(uint8_t*)0x7fff001fef21 = v9312;
    *(uint128_t*)0x7fff001fef20 = v10278;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t613;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9336;
    *(uint8_t*)0x7fff001fef3e = v9337;
    *(uint8_t*)0x7fff001fef3d = v9338;
    *(uint8_t*)0x7fff001fef3c = v9339;
    *(uint8_t*)0x7fff001fef3b = v9340;
    *(uint8_t*)0x7fff001fef3a = v9341;
    *(uint8_t*)0x7fff001fef39 = v9342;
    *(uint8_t*)0x7fff001fef37 = v9317;
    *(uint8_t*)0x7fff001fef36 = v9318;
    *(uint8_t*)0x7fff001fef35 = v9319;
    *(uint8_t*)0x7fff001fef34 = v9320;
    *(uint8_t*)0x7fff001fef33 = v9321;
    *(uint8_t*)0x7fff001fef32 = v9322;
    *(uint8_t*)0x7fff001fef31 = v9323;
    *(uint128_t*)0x7fff001fef30 = v10317;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142af72ae: mov qword ptr [rdi - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t614;
    *(uint8_t*)0x7fff001feff6 = t615;
    *(uint8_t*)0x7fff001feff5 = t616;
    *(uint8_t*)0x7fff001feff4 = t617;
    *(uint8_t*)0x7fff001feff3 = t618;
    *(uint8_t*)0x7fff001feff2 = t619;
    *(uint8_t*)0x7fff001feff1 = t620;
    *(uint64_t*)0x7fff001feff0 = v10453;

    // 0x142af72b2: mov qword ptr [rdi - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t621;
    *(uint8_t*)0x7fff001fefee = t622;
    *(uint8_t*)0x7fff001fefed = t623;
    *(uint8_t*)0x7fff001fefec = t624;
    *(uint8_t*)0x7fff001fefeb = t625;
    *(uint8_t*)0x7fff001fefea = t626;
    *(uint8_t*)0x7fff001fefe9 = t627;
    *(uint64_t*)0x7fff001fefe8 = v10455;

    // 0x142af72b6: mov qword ptr [rdi - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t628;
    *(uint8_t*)0x7fff001fefe6 = t629;
    *(uint8_t*)0x7fff001fefe5 = t630;
    *(uint8_t*)0x7fff001fefe4 = t631;
    *(uint8_t*)0x7fff001fefe3 = t632;
    *(uint8_t*)0x7fff001fefe2 = t633;
    *(uint8_t*)0x7fff001fefe1 = t634;
    *(uint64_t*)0x7fff001fefe0 = v10463;

    // 0x142af72ba: mov qword ptr [rdi - 0x20], r8
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v10461;

    // 0x142af72c2: mov qword ptr [rdi - 0x28], 0xeac5f88
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0x5f;
    *(uint64_t*)0x7fff001fefd0 = 0xeac5f88;

    // 0x142af72ca: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10511;

    // 0x142af72e6: mov qword ptr [rdi - 0x60], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v10539;

    // 0x142af72f1: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10554;

    // 0x142af7302: mov qword ptr [r12 + 0x28], rdi
    *(uint8_t*)0x7fff001fedff = t642;
    *(uint8_t*)0x7fff001fedfe = t643;
    *(uint8_t*)0x7fff001fedfd = t644;
    *(uint8_t*)0x7fff001fedfc = t645;
    *(uint8_t*)0x7fff001fedfb = t646;
    *(uint8_t*)0x7fff001fedfa = t647;
    *(uint8_t*)0x7fff001fedf9 = t648;
    *(uint64_t*)0x7fff001fedf8 = v10574;

    // 0x142af7307: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee1f = t649;
    *(uint8_t*)0x7fff001fee1e = t650;
    *(uint8_t*)0x7fff001fee1d = t651;
    *(uint8_t*)0x7fff001fee1c = t652;
    *(uint8_t*)0x7fff001fee1b = t653;
    *(uint8_t*)0x7fff001fee1a = t654;
    *(uint8_t*)0x7fff001fee19 = t655;
    *(uint64_t*)0x7fff001fee18 = v10465;

    // 0x142af7316: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0xff;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0xff;
    *(uint8_t*)0x7fff001fee52 = 0xff;
    *(uint8_t*)0x7fff001fee51 = 0xff;
    *(uint64_t*)0x7fff001fee50 = v10603;

    // 0x142af7321: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v10616;

    // 0x142af7329: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v10511;

    // 0x142af7331: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fef1f = t656;
    *(uint8_t*)0x7fff001fef1e = t657;
    *(uint8_t*)0x7fff001fef1d = t658;
    *(uint8_t*)0x7fff001fef1c = t659;
    *(uint8_t*)0x7fff001fef1b = t660;
    *(uint8_t*)0x7fff001fef1a = t661;
    *(uint8_t*)0x7fff001fef19 = t662;
    *(uint64_t*)0x7fff001fef18 = v10451;

    // 0x142af7339: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef27 = t642;
    *(uint8_t*)0x7fff001fef26 = t643;
    *(uint8_t*)0x7fff001fef25 = t644;
    *(uint8_t*)0x7fff001fef24 = t645;
    *(uint8_t*)0x7fff001fef23 = t646;
    *(uint8_t*)0x7fff001fef22 = t647;
    *(uint8_t*)0x7fff001fef21 = t648;
    *(uint64_t*)0x7fff001fef20 = v10574;

    // 0x142af7341: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fef38 = v10537;

    // 0x140422da2: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x42;
    *(uint8_t*)0x7fff001fedc9 = 0x2d;
    *(uint64_t*)0x7fff001fedc8 = 0x140422da7;

    // 0x140422daf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x42;
    *(uint8_t*)0x7fff001fef89 = 0x2d;
    *(uint64_t*)0x7fff001fef88 = 0x140422db3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t663;
    *(uint8_t*)0x7fff001fef86 = t664;
    *(uint8_t*)0x7fff001fef85 = t665;
    *(uint8_t*)0x7fff001fef84 = t666;
    *(uint8_t*)0x7fff001fef83 = t667;
    *(uint8_t*)0x7fff001fef82 = t668;
    *(uint8_t*)0x7fff001fef81 = t669;
    *(uint64_t*)0x7fff001fef80 = v10713;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0xff;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint8_t*)0x7fff001fef7b = 0xff;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xff;
    *(uint64_t*)0x7fff001fef78 = v10721;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t670;
    *(uint8_t*)0x7fff001fef76 = t671;
    *(uint8_t*)0x7fff001fef75 = t672;
    *(uint8_t*)0x7fff001fef74 = t673;
    *(uint8_t*)0x7fff001fef73 = t674;
    *(uint8_t*)0x7fff001fef72 = t675;
    *(uint8_t*)0x7fff001fef71 = t676;
    *(uint64_t*)0x7fff001fef70 = v10753;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t677;
    *(uint8_t*)0x7fff001fef6e = t678;
    *(uint8_t*)0x7fff001fef6d = t679;
    *(uint8_t*)0x7fff001fef6c = t680;
    *(uint8_t*)0x7fff001fef6b = t681;
    *(uint8_t*)0x7fff001fef6a = t682;
    *(uint8_t*)0x7fff001fef69 = t683;
    *(uint64_t*)0x7fff001fef68 = v10751;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0x3991cec878bb29e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
