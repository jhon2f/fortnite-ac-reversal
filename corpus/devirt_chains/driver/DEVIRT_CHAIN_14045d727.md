# Devirtualized pseudocode — chain driver_14045d727

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045d727` |
| seed | `0x8748a60cb8b42405` |
| insns_emulated | `4000` |
| expected_insns | `1174` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782cacccbc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1097 |
| raw mem_writes | 6832 |
| stmts after lifting | 7929 |
| constant-only writes before fold | 6832 |
| constant-only writes after fold  | 6832 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 6227 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x0
   rdx = 0x7fff001ff118
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782cacccbe
```

## CSE common sub-expressions

```
    t1 = (v2811 & v2809)
    t2 = (0x10 + v2807)
    t3 = (v2820 & v2809)
    t4 = (v2807 >> 0x29)
    t5 = zext<?>(v2844)
    t6 = (v2845 << 0x29)
    t7 = (v2855 | v2822)
    t8 = (v2871 - v2862)
    t9 = (v2892 & v2809)
   t10 = (v2918 - v2853)
   t11 = (v2805 >> 0x29)
   t12 = (v2920 & v2809)
   t13 = zext<?>(v2957)
   t14 = zext<?>(v2974)
   t15 = zext<?>(v2983)
   t16 = (v2984 << 0x29)
   t17 = (v2992 | v2942)
   t18 = (v3008 ^ v3006)
   t19 = (v3010 * v3006)
   t20 = (v3021 >> 0x3c)
   t21 = (v3030 >> 0x20)
   t22 = (v3032 >> (zext<64>(extract<7:0>(v3023)) & 0x3f))
   t23 = (v3039 ^ v3017)
   t24 = (v3046 * v3006)
   t25 = (v3061 ^ v3059)
   t26 = (v3065 * v3059)
   t27 = (v3076 >> 0x3c)
   t28 = (v3085 >> 0x20)
   t29 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t30 = (v3094 ^ v3072)
   t31 = (v3101 * v3059)
   t32 = (v3108 ^ v3057)
   t33 = concat(0x0, ((v3136 == 1) ? 0x1 : 0x0))
   t34 = (v3142 ^ v3140)
   t35 = (v3155 * v3140)
   t36 = (v3166 >> 0x3c)
   t37 = (v3175 >> 0x20)
   t38 = (v3177 >> (zext<64>(extract<7:0>(v3168)) & 0x3f))
   t39 = (v3184 ^ v3162)
   t40 = (v3191 * v3140)
   t41 = (v3198 ^ v3119)
   t42 = concat(0x0, ((v3228 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3234)
   t44 = (v3253 ^ v3251)
   t45 = (v3255 * v3251)
   t46 = (v3266 >> 0x3c)
   t47 = (v3275 >> 0x20)
   t48 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
   t49 = (v3286 ^ v3262)
   t50 = (v3293 * v3251)
   t51 = (v3300 ^ v3119)
   t52 = concat(0x0, ((v3319 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3334)
   t54 = (v2873 * v3335)
   t55 = (v3472 - v2862)
   t56 = (v3342 + v2862)
   t57 = (v3474 - v3342)
   t58 = (v3545 * v3335)
   t59 = (v3561 - v3547)
   t60 = (v3577 + v3547)
   t61 = (v3585 + v3600)
   t62 = (v3654 * v3335)
   t63 = (v3668 - v3656)
   t64 = (v3684 + v3656)
   t65 = (v3692 + v3700)
   t66 = (v3742 * v3335)
   t67 = (v3750 - v3773)
   t68 = (v3773 + v3725)
   t69 = (v4028 - v4009)
   t70 = (v4030 - v3634)
   t71 = (v4049 + v4019)
   t72 = (v4057 - v3796)
   t73 = (v4073 + v4065)
   t74 = (v4009 + v3634)
   t75 = (v4083 + v3796)
   t76 = (v4091 + v4099)
   t77 = (v4143 * v3335)
   t78 = (v4222 + v4230)
   t79 = (v4248 - v4244)
   t80 = (v4256 + v4190)
   t81 = (v4285 - v4244)
   t82 = (v4293 - v4272)
   t83 = (v4309 + v4301)
   t84 = (v4319 + v4244)
   t85 = (v4327 + v4272)
   t86 = (v4335 + v4343)
   t87 = (v5193 * v3335)
   t88 = (v5218 - v5201)
   t89 = (v5596 ^ v5594)
   t90 = (v5598 * v5594)
   t91 = (v5609 >> 0x3c)
   t92 = (v5618 >> 0x20)
   t93 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t94 = (v5627 ^ v5605)
   t95 = (v5647 * v5594)
   t96 = (v5658 ^ v3119)
   t97 = (v6034 + v5709)
   t98 = (v6036 + v6026)
   t99 = zext<?>(v6072)
  t100 = zext<?>(v6080)
  t101 = (v6105 ^ v6101)
  t102 = (v6107 * v6101)
  t103 = (v6118 >> 0x3c)
  t104 = (v6127 >> 0x20)
  t105 = (v6129 >> (zext<64>(extract<7:0>(v6120)) & 0x3f))
  t106 = (v6136 ^ v6114)
  t107 = (v6152 ^ v6150)
  t108 = (v6154 * v6150)
  t109 = (v6165 >> 0x3c)
  t110 = (v6174 >> 0x20)
  t111 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
  t112 = (v6143 * v6101)
  t113 = (v6183 ^ v6161)
  t114 = (v6194 * v6150)
  t115 = (v6190 ^ v6201)
  t116 = (v6214 ^ v6212)
  t117 = (v6216 * v6212)
  t118 = (v6227 >> 0x3c)
  t119 = (v6236 >> 0x20)
  t120 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
  t121 = (v6252 ^ v6205)
  t122 = (v6245 ^ v6223)
  t123 = (v6261 * v6212)
  t124 = (v6268 ^ v6201)
  t125 = (v6279 ^ v6272)
  t126 = (v6281 | v6254)
  t127 = (v6297 ^ v6295)
  t128 = (v6301 * v6295)
  t129 = (v6312 >> 0x3c)
  t130 = (v6321 >> 0x20)
  t131 = (v6323 >> (zext<64>(extract<7:0>(v6314)) & 0x3f))
  t132 = (v6330 ^ v6308)
  t133 = (v6337 * v6295)
  t134 = (v6344 ^ v6201)
  t135 = (v6355 ^ v6348)
  t136 = (v6052 * v6088)
  t137 = (v6026 - v6364)
  t138 = (v6400 + v6392)
  t139 = (v6357 | v6288)
  t140 = concat(0x0, ((v6439 == 1) ? 0x1 : 0x0))
  t141 = (v6445 ^ v6443)
  t142 = (v6447 * v6443)
  t143 = (v6458 >> 0x3c)
  t144 = (v6467 >> 0x20)
  t145 = (v6469 >> (zext<64>(extract<7:0>(v6460)) & 0x3f))
  t146 = zext<?>(v6483)
  t147 = (v6476 ^ v6454)
  t148 = (v6502 * v6443)
  t149 = (v6509 ^ v6201)
  t150 = (v6513 + v6392)
  t151 = (v6520 - v6423)
  t152 = (v6536 + v6528)
  t153 = (v6538 * v6484)
  t154 = (v6423 + v6546)
  t155 = (v6563 - v6550)
  t156 = (v6615 + v6565)
  t157 = (v6890 + v6888)
  t158 = (v6965 + v6392)
  t159 = (v6972 - v6423)
  t160 = (v6980 - v6546)
  t161 = (v6988 - v6870)
  t162 = (v7004 + v6996)
  t163 = (v7022 + v6364)
  t164 = (v7030 + v6550)
  t165 = (v7038 + v6870)
  t166 = (v7054 + v7046)
  t167 = (v7087 - v7089)
  t168 = -(v7115)
  t169 = (v7091 - v7159)
  t170 = (v7115 + v7155)
  t171 = (v7177 - v7155)
  t172 = (v7201 | v6410)
  t173 = (v7210 | v7212)
  t174 = (v7214 * v7167)
  t175 = (v7185 + v7232)
  t176 = (v7193 - v7232)
  t177 = (v7167 - v7232)
  t178 = (v7236 + v7262)
  t179 = (v7274 - v7262)
  t180 = (v7316 - v7309)
  t181 = (v7318 + v7326)
  t182 = (v7344 - v7309)
  t183 = (v7352 + v7326)
  t184 = (v7368 - v7384)
  t185 = (v7376 + v7384)
  t186 = (v7406 + v7398)
  t187 = (v7460 | v7203)
  t188 = (v7474 | v7260)
  t189 = (v7485 | v7212)
  t190 = (v7390 * v7496)
  t191 = (v7408 + v7514)
  t192 = (v7467 | v7212)
  t193 = (v7538 * v7530)
  t194 = (v7586 & v7588)
  t195 = (v7588 - v7590)
  t196 = (v7476 | v7388)
  t197 = (v7623 | v7494)
  t198 = (v7630 * v7605)
  t199 = (v7639 + v7590)
  t200 = (v7821 | v7607)
  t201 = (v7828 | v7637)
  t202 = (v7853 * v7835)
  t203 = (v7859 + v7855)
  t204 = (v7861 * v7568)
  t205 = (v7909 - v7590)
  t206 = (v7933 & v7935)
  t207 = (v7899 & v7935)
  t208 = (v7888 >> 0x29)
  t209 = zext<?>(v7967)
  t210 = zext<?>(v7983)
  t211 = zext<?>(v8007)
  t212 = (v8008 << 0x29)
  t213 = -(v7925)
  t214 = (v8023 + v8016)
  t215 = (v7925 + v8049)
  t216 = (v8039 - v8049)
  t217 = (v8061 * v7496)
  t218 = (v8069 + v8053)
  t219 = (v8238 - v8231)
  t220 = (v8248 + v8240)
  t221 = (v8250 * v7835)
  t222 = (v8264 + v8258)
  t223 = (v8324 - v8317)
  t224 = (v8326 - v8364)
  t225 = (v8408 * v8372)
  t226 = (v8400 - v8410)
  t227 = (v8424 + v8422)
  t228 = (v8372 - v8410)
  t229 = (v8434 + v8450)
  t230 = (v8442 - v8450)
  t231 = (v8499 * v8507)
  t232 = (v8513 - v8509)
  t233 = (v8509 + v8497)
  t234 = (v8531 + v8523)
  t235 = (v8533 + v8543)
  t236 = (v8594 + v5702)
  t237 = (v8667 * v8507)
  t238 = (v8657 - v8675)
  t239 = (v8687 + v8679)
  t240 = (v8679 - v8697)
  t241 = (v8709 + v8701)
  t242 = (v8711 * v8111)
  t243 = (v8701 - v8719)
  t244 = (v8731 + v8723)
  t245 = (v8723 - v8741)
  t246 = (v8755 + v8753)
  t247 = (v8777 + v8675)
  t248 = (v8785 + v8697)
  t249 = (v8793 + v8719)
  t250 = (v8801 + v8741)
  t251 = (v8825 + v8817)
  t252 = (v8827 + v7068)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = (v2822 - v2813)
  t338 = (extract<31:0>(v2829) + zext<?>(v2838))
  t339 = extract<63:56>(v2805)
  t340 = extract<55:48>(v2805)
  t341 = extract<47:40>(v2805)
  t342 = extract<39:32>(v2805)
  t343 = extract<31:24>(v2805)
  t344 = extract<23:16>(v2805)
  t345 = extract<15:8>(v2805)
  t346 = (v2942 - v2894)
  t347 = (extract<31:0>(v2928) + zext<?>(v2951))
  t348 = (v2957 + 0xffffffff)
  t349 = (v2974 - 0x315e1b)
  t350 = (v3112 - v3121)
  t351 = extract<63:56>(v3063)
  t352 = extract<55:48>(v3063)
  t353 = extract<47:40>(v3063)
  t354 = extract<39:32>(v3063)
  t355 = extract<31:24>(v3063)
  t356 = extract<23:16>(v3063)
  t357 = extract<15:8>(v3063)
  t358 = extract<63:56>(v3119)
  t359 = extract<55:48>(v3119)
  t360 = extract<47:40>(v3119)
  t361 = extract<39:32>(v3119)
  t362 = extract<31:24>(v3119)
  t363 = extract<23:16>(v3119)
  t364 = extract<15:8>(v3119)
  t365 = (v3202 - v3220)
  t366 = (extract<31:0>(v3232) & extract<31:0>(v3138))
  t367 = extract<31:24>(v3234)
  t368 = extract<23:16>(v3234)
  t369 = extract<15:8>(v3234)
  t370 = (v3304 - v3311)
  t371 = extract<31:0>(v3323)
  t372 = (v3234 & extract<31:0>(v3323))
  t373 = extract<63:56>(v3482)
  t374 = extract<55:48>(v3482)
  t375 = extract<47:40>(v3482)
  t376 = extract<39:32>(v3482)
  t377 = extract<31:24>(v3482)
  t378 = extract<23:16>(v3482)
  t379 = extract<15:8>(v3482)
  t380 = extract<63:56>(v3606)
  t381 = extract<55:48>(v3606)
  t382 = extract<47:40>(v3606)
  t383 = extract<39:32>(v3606)
  t384 = extract<31:24>(v3606)
  t385 = extract<23:16>(v3606)
  t386 = extract<15:8>(v3606)
  t387 = extract<63:56>(v3704)
  t388 = extract<55:48>(v3704)
  t389 = extract<47:40>(v3704)
  t390 = extract<39:32>(v3704)
  t391 = extract<31:24>(v3704)
  t392 = extract<23:16>(v3704)
  t393 = extract<15:8>(v3704)
  t394 = extract<63:56>(v3335)
  t395 = extract<55:48>(v3335)
  t396 = extract<47:40>(v3335)
  t397 = extract<39:32>(v3335)
  t398 = extract<31:24>(v3334)
  t399 = extract<23:16>(v3334)
  t400 = extract<15:8>(v3334)
  t401 = extract<63:56>(v3864)
  t402 = extract<55:48>(v3864)
  t403 = extract<47:40>(v3864)
  t404 = extract<39:32>(v3864)
  t405 = extract<31:24>(v3864)
  t406 = extract<23:16>(v3864)
  t407 = extract<15:8>(v3864)
  t408 = extract<63:56>(v3877)
  t409 = extract<55:48>(v3877)
  t410 = extract<47:40>(v3877)
  t411 = extract<39:32>(v3877)
  t412 = extract<31:24>(v3877)
  t413 = extract<23:16>(v3877)
  t414 = extract<15:8>(v3877)
  t415 = extract<63:56>(v3903)
  t416 = extract<55:48>(v3903)
  t417 = extract<47:40>(v3903)
  t418 = extract<39:32>(v3903)
  t419 = extract<31:24>(v3903)
  t420 = extract<23:16>(v3903)
  t421 = extract<15:8>(v3903)
  t422 = extract<63:56>(v3916)
  t423 = extract<55:48>(v3916)
  t424 = extract<47:40>(v3916)
  t425 = extract<39:32>(v3916)
  t426 = extract<31:24>(v3916)
  t427 = extract<23:16>(v3916)
  t428 = extract<15:8>(v3916)
  t429 = extract<63:56>(v3942)
  t430 = extract<55:48>(v3942)
  t431 = extract<47:40>(v3942)
  t432 = extract<39:32>(v3942)
  t433 = extract<31:24>(v3942)
  t434 = extract<23:16>(v3942)
  t435 = extract<15:8>(v3942)
  t436 = extract<63:56>(v3955)
  t437 = extract<55:48>(v3955)
  t438 = extract<47:40>(v3955)
  t439 = extract<39:32>(v3955)
  t440 = extract<31:24>(v3955)
  t441 = extract<23:16>(v3955)
  t442 = extract<15:8>(v3955)
  t443 = extract<63:56>(v3968)
  t444 = extract<55:48>(v3968)
  t445 = extract<47:40>(v3968)
  t446 = extract<39:32>(v3968)
  t447 = extract<31:24>(v3968)
  t448 = extract<23:16>(v3968)
  t449 = extract<15:8>(v3968)
  t450 = extract<63:56>(v3981)
  t451 = extract<55:48>(v3981)
  t452 = extract<47:40>(v3981)
  t453 = extract<39:32>(v3981)
  t454 = extract<31:24>(v3981)
  t455 = extract<23:16>(v3981)
  t456 = extract<15:8>(v3981)
  t457 = extract<63:56>(v5201)
  t458 = extract<55:48>(v5201)
  t459 = extract<47:40>(v5201)
  t460 = extract<39:32>(v5201)
  t461 = extract<31:24>(v5201)
  t462 = extract<23:16>(v5201)
  t463 = extract<15:8>(v5201)
  t464 = extract<63:56>(v5234)
  t465 = extract<55:48>(v5234)
  t466 = extract<47:40>(v5234)
  t467 = extract<39:32>(v5234)
  t468 = extract<31:24>(v5234)
  t469 = extract<23:16>(v5234)
  t470 = extract<15:8>(v5234)
  t471 = extract<63:56>(v5702)
  t472 = extract<55:48>(v5702)
  t473 = extract<47:40>(v5702)
  t474 = extract<39:32>(v5702)
  t475 = extract<31:24>(v5702)
  t476 = extract<23:16>(v5702)
  t477 = extract<15:8>(v5702)
  t478 = (0x1 & extract<31:0>(v3323))
  t479 = (v6072 & v3234)
  t480 = extract<63:56>(v6081)
  t481 = extract<55:48>(v6081)
  t482 = extract<47:40>(v6081)
  t483 = extract<39:32>(v6081)
  t484 = extract<31:24>(v6080)
  t485 = extract<23:16>(v6080)
  t486 = extract<15:8>(v6080)
  t487 = extract<63:56>(v6364)
  t488 = extract<55:48>(v6364)
  t489 = extract<47:40>(v6364)
  t490 = extract<39:32>(v6364)
  t491 = extract<31:24>(v6364)
  t492 = extract<23:16>(v6364)
  t493 = extract<15:8>(v6364)
  t494 = (extract<31:0>(v6441) & 0x1)
  t495 = extract<63:56>(v6484)
  t496 = extract<55:48>(v6484)
  t497 = extract<47:40>(v6484)
  t498 = extract<39:32>(v6484)
  t499 = extract<31:24>(v6483)
  t500 = extract<23:16>(v6483)
  t501 = extract<15:8>(v6483)
  t502 = extract<63:56>(v6550)
  t503 = extract<55:48>(v6550)
  t504 = extract<47:40>(v6550)
  t505 = extract<39:32>(v6550)
  t506 = extract<31:24>(v6550)
  t507 = extract<23:16>(v6550)
  t508 = extract<15:8>(v6550)
  t509 = extract<63:56>(v7068)
  t510 = extract<55:48>(v7068)
  t511 = extract<47:40>(v7068)
  t512 = extract<39:32>(v7068)
  t513 = extract<31:24>(v7068)
  t514 = extract<23:16>(v7068)
  t515 = extract<15:8>(v7068)
  t516 = extract<63:56>(v7214)
  t517 = extract<55:48>(v7214)
  t518 = extract<47:40>(v7214)
  t519 = extract<39:32>(v7214)
  t520 = extract<31:24>(v7214)
  t521 = extract<23:16>(v7214)
  t522 = extract<15:8>(v7214)
  t523 = extract<63:56>(v7288)
  t524 = extract<55:48>(v7288)
  t525 = extract<47:40>(v7288)
  t526 = extract<39:32>(v7288)
  t527 = extract<31:24>(v7288)
  t528 = extract<23:16>(v7288)
  t529 = extract<15:8>(v7288)
  t530 = extract<63:56>(v7496)
  t531 = extract<55:48>(v7496)
  t532 = extract<47:40>(v7496)
  t533 = extract<39:32>(v7496)
  t534 = extract<31:24>(v7496)
  t535 = extract<23:16>(v7496)
  t536 = extract<15:8>(v7496)
  t537 = extract<63:56>(v7731)
  t538 = extract<55:48>(v7731)
  t539 = extract<47:40>(v7731)
  t540 = extract<39:32>(v7731)
  t541 = extract<31:24>(v7731)
  t542 = extract<23:16>(v7731)
  t543 = extract<15:8>(v7731)
  t544 = extract<63:56>(v7744)
  t545 = extract<55:48>(v7744)
  t546 = extract<47:40>(v7744)
  t547 = extract<39:32>(v7744)
  t548 = extract<31:24>(v7744)
  t549 = extract<23:16>(v7744)
  t550 = extract<15:8>(v7744)
  t551 = extract<63:56>(v7518)
  t552 = extract<55:48>(v7518)
  t553 = extract<47:40>(v7518)
  t554 = extract<39:32>(v7518)
  t555 = extract<31:24>(v7518)
  t556 = extract<23:16>(v7518)
  t557 = extract<15:8>(v7518)
  t558 = extract<63:56>(v7549)
  t559 = extract<55:48>(v7549)
  t560 = extract<47:40>(v7549)
  t561 = extract<39:32>(v7549)
  t562 = extract<31:24>(v7549)
  t563 = extract<23:16>(v7549)
  t564 = extract<15:8>(v7549)
  t565 = extract<63:56>(v7686)
  t566 = extract<55:48>(v7686)
  t567 = extract<47:40>(v7686)
  t568 = extract<39:32>(v7686)
  t569 = extract<31:24>(v7686)
  t570 = extract<23:16>(v7686)
  t571 = extract<15:8>(v7686)
  t572 = extract<63:56>(v7835)
  t573 = extract<55:48>(v7835)
  t574 = extract<47:40>(v7835)
  t575 = extract<39:32>(v7835)
  t576 = extract<31:24>(v7835)
  t577 = extract<23:16>(v7835)
  t578 = extract<15:8>(v7835)
  t579 = extract<63:56>(v7869)
  t580 = extract<55:48>(v7869)
  t581 = extract<47:40>(v7869)
  t582 = extract<39:32>(v7869)
  t583 = extract<31:24>(v7869)
  t584 = extract<23:16>(v7869)
  t585 = extract<15:8>(v7869)
  t586 = extract<31:0>(v7958)
  t587 = (v7944 - v7937)
  t588 = (extract<31:0>(v7958) + zext<?>(v7977))
  t589 = (v7983 - (v7967 + zext<?>(v8001)))
  t590 = extract<63:56>(v8073)
  t591 = extract<55:48>(v8073)
  t592 = extract<47:40>(v8073)
  t593 = extract<39:32>(v8073)
  t594 = extract<31:24>(v8073)
  t595 = extract<23:16>(v8073)
  t596 = extract<15:8>(v8073)
  t597 = extract<63:56>(v8272)
  t598 = extract<55:48>(v8272)
  t599 = extract<47:40>(v8272)
  t600 = extract<39:32>(v8272)
  t601 = extract<31:24>(v8272)
  t602 = extract<23:16>(v8272)
  t603 = extract<15:8>(v8272)
  t604 = extract<63:56>(v8476)
  t605 = extract<55:48>(v8476)
  t606 = extract<47:40>(v8476)
  t607 = extract<39:32>(v8476)
  t608 = extract<31:24>(v8476)
  t609 = extract<23:16>(v8476)
  t610 = extract<15:8>(v8476)
  t611 = extract<63:56>(v8547)
  t612 = extract<55:48>(v8547)
  t613 = extract<47:40>(v8547)
  t614 = extract<39:32>(v8547)
  t615 = extract<31:24>(v8547)
  t616 = extract<23:16>(v8547)
  t617 = extract<15:8>(v8547)
  t618 = extract<63:56>(v8602)
  t619 = extract<55:48>(v8602)
  t620 = extract<47:40>(v8602)
  t621 = extract<39:32>(v8602)
  t622 = extract<31:24>(v8602)
  t623 = extract<23:16>(v8602)
  t624 = extract<15:8>(v8602)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bfb02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14212860f: mov rbp, rsp
    rbp = v2783;

    // 0x142128619: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14212861e: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142128630: mov rax, rsi
    rax = v2807;

    // 0x142128633: and rax, r9
    rax = t1;

    // 0x142128636: lea rcx, [rsi + 0x10]
    rcx = t2;

    // 0x14212863a: and rcx, r9
    rcx = t3;

    // 0x14212863d: shr rsi, 0x29
    rsi = t4;

    // 0x142128644: adc esi, 0
    rsi = t5;

    // 0x142128647: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14212864f: shl rsi, 0x29
    rsi = t6;

    // 0x142128653: or rsi, rcx
    rsi = t7;

    // 0x14212865d: mov rdi, r14
    rdi = v2869;

    // 0x142128660: sub rdi, rsi
    rdi = t8;

    // 0x14212866a: mov rcx, r10
    rcx = v2805;

    // 0x14212866d: and rcx, r9
    rcx = t9;

    // 0x142128670: mov rdx, rax
    rdx = v2853;

    // 0x142128679: mov r8, r10
    r8 = v2805;

    // 0x14212867c: sub r8, rax
    r8 = t10;

    // 0x14212867f: shr r10, 0x29
    r10 = t11;

    // 0x142128687: and r8, r9
    r8 = t12;

    // 0x14212868d: adc r10d, 0
    r10 = t13;

    // 0x142128695: adc r10d, -1
    r10 = t14;

    // 0x142128699: sub r10d, eax
    r10 = t15;

    // 0x14212869c: shl r10, 0x29
    r10 = t16;

    // 0x1421286a0: or r10, r8
    r10 = t17;

    // 0x1421286ad: mov rdx, r10
    rdx = v2999;

    // 0x1421286b0: xor rdx, rax
    rdx = t18;

    // 0x1421286b3: imul rdx, rax
    rdx = t19;

    // 0x1421286b7: mov rcx, rdx
    rcx = v3017;

    // 0x1421286ba: shr rcx, 0x3c
    rcx = t20;

    // 0x1421286be: mov r8, rdx
    r8 = v3017;

    // 0x1421286c1: shr r8, 0x20
    r8 = t21;

    // 0x1421286c5: shr r8, cl
    r8 = t22;

    // 0x1421286c8: xor r8, rdx
    r8 = t23;

    // 0x1421286cb: imul r8, rax
    r8 = t24;

    // 0x1421286cf: mov r9, r8
    r9 = v3053;

    // 0x1421286dc: mov rdx, r10
    rdx = v2999;

    // 0x1421286df: mov r11, r10
    r11 = v2999;

    // 0x1421286e2: xor rdx, rax
    rdx = t25;

    // 0x1421286e5: imul rdx, rax
    rdx = t26;

    // 0x1421286e9: mov rcx, rdx
    rcx = v3072;

    // 0x1421286ec: shr rcx, 0x3c
    rcx = t27;

    // 0x1421286f0: mov r8, rdx
    r8 = v3072;

    // 0x1421286f3: shr r8, 0x20
    r8 = t28;

    // 0x1421286f7: shr r8, cl
    r8 = t29;

    // 0x1421286fa: xor r8, rdx
    r8 = t30;

    // 0x1421286fd: imul r8, rax
    r8 = t31;

    // 0x142128701: xor r8, r9
    r8 = t32;

    // 0x142128704: mov r10, r9
    r10 = v3057;

    // 0x142128716: sete al
    rax = t33;

    // 0x142128723: mov r8, r11
    r8 = v3063;

    // 0x14212872a: xor r8, rdx
    r8 = t34;

    // 0x14212872d: imul r8, rdx
    r8 = t35;

    // 0x142128731: mov rcx, r8
    rcx = v3162;

    // 0x142128734: shr rcx, 0x3c
    rcx = t36;

    // 0x142128738: mov r9, r8
    r9 = v3162;

    // 0x14212873b: shr r9, 0x20
    r9 = t37;

    // 0x14212873f: shr r9, cl
    r9 = t38;

    // 0x142128742: xor r9, r8
    r9 = t39;

    // 0x142128745: imul r9, rdx
    r9 = t40;

    // 0x142128749: xor r9, r10
    r9 = t41;

    // 0x142128762: sete cl
    rcx = t42;

    // 0x142128765: and ecx, eax
    rcx = t43;

    // 0x142128767: mov ebx, ecx
    rbx = t43;

    // 0x142128776: mov rdx, r11
    rdx = v3063;

    // 0x142128779: xor rdx, rax
    rdx = t44;

    // 0x14212877c: imul rdx, rax
    rdx = t45;

    // 0x142128780: mov rcx, rdx
    rcx = v3262;

    // 0x142128783: shr rcx, 0x3c
    rcx = t46;

    // 0x142128787: mov r8, rdx
    r8 = v3262;

    // 0x14212878a: shr r8, 0x20
    r8 = t47;

    // 0x14212878e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x142128796: shr r8, cl
    r8 = t48;

    // 0x142128799: xor r8, rdx
    r8 = t49;

    // 0x14212879c: imul r8, rax
    r8 = t50;

    // 0x1421287a0: xor r8, r10
    r8 = t51;

    // 0x1421287b5: sete al
    rax = t52;

    // 0x1421287bb: mov r11d, ebx
    r11 = t43;

    // 0x1421287be: and r11d, eax
    r11 = t53;

    // 0x1421287c1: imul rdi, r11
    rdi = t54;

    // 0x1421287f0: mov r10, rcx
    r10 = v3393;

    // 0x14212881f: mov r8, rcx
    r8 = v3455;

    // 0x142128830: mov rax, r15
    rax = v3470;

    // 0x142128833: sub rax, rsi
    rax = t55;

    // 0x142128836: lea rcx, [rdi + rsi]
    rcx = t56;

    // 0x14212883e: sub rax, rdi
    rax = t57;

    // 0x14212884e: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14212885a: mov rbx, r14
    rbx = v2869;

    // 0x142128871: imul rsi, r11
    rsi = t58;

    // 0x142128875: mov r9, r15
    r9 = v3470;

    // 0x14212887e: sub rdx, rsi
    rdx = t59;

    // 0x142128884: add rcx, rsi
    rcx = t60;

    // 0x142128887: or r8, r10
    r8 = v3395;

    // 0x14212888a: imul rdx, r8
    rdx = v3569;

    // 0x14212888e: mov r10, r8
    r10 = v3593;

    // 0x142128891: add rcx, rdx
    rcx = t61;

    // 0x1421288a5: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1421288c1: imul rsi, r11
    rsi = t62;

    // 0x1421288cb: sub rdx, rsi
    rdx = t63;

    // 0x1421288d1: add rcx, rsi
    rcx = t64;

    // 0x1421288d4: imul rdx, r10
    rdx = v3676;

    // 0x1421288d8: add rcx, rdx
    rcx = t65;

    // 0x142128903: imul rax, r10
    rax = v3495;

    // 0x142128907: imul r14, r11
    r14 = t66;

    // 0x14212890f: sub rdx, r14
    rdx = t67;

    // 0x142128912: imul rdx, r10
    rdx = v3788;

    // 0x14212894e: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x142128959: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142128965: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14212897d: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14212898c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14212899b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1421289a7: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1421289b6: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1421289c5: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1421289d4: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1421289e3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3482;

    // 0x1421289f1: add r14, rsi
    r14 = t68;

    // 0x142128a01: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3512;

    // 0x142128a05: mov rcx, rdi
    rcx = v4026;

    // 0x142128a08: sub rcx, r14
    rcx = t69;

    // 0x142128a12: sub rcx, r8
    rcx = t70;

    // 0x142128a15: add rcx, rax
    rcx = t71;

    // 0x142128a18: sub rcx, rdx
    rcx = t72;

    // 0x142128a25: add rax, rcx
    rax = t73;

    // 0x142128a28: add r14, r8
    r14 = t74;

    // 0x142128a2b: add r14, rdx
    r14 = t75;

    // 0x142128a2e: imul rax, r10
    rax = v4075;

    // 0x142128a36: add r14, rax
    r14 = t76;

    // 0x142128a46: mov r15, rbx
    r15 = v3527;

    // 0x142128a66: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3929;

    // 0x142128a89: add r15, rax
    r15 = v4153;

    // 0x142128a9c: imul rdx, r11
    rdx = t77;

    // 0x142128aa0: add rax, rdx
    rax = t78;

    // 0x142128aa3: mov r11, qword ptr [rbp - 0x18]
    r11 = v3425;

    // 0x142128aa7: imul rax, r11
    rax = v4234;

    // 0x142128aae: sub r9, rax
    r9 = t79;

    // 0x142128ab1: add r9, rsi
    r9 = t80;

    // 0x142128ab4: imul r9, qword ptr [rbp - 8]
    r9 = v4264;

    // 0x142128ac9: sub rcx, rax
    rcx = t81;

    // 0x142128acc: sub rcx, r9
    rcx = t82;

    // 0x142128ad9: add rdx, rcx
    rdx = t83;

    // 0x142128adf: add r15, rax
    r15 = t84;

    // 0x142128ae2: add r15, r9
    r15 = t85;

    // 0x142128ae5: imul rdx, r10
    rdx = v4311;

    // 0x142128ae9: add r15, rdx
    r15 = t86;

    // 0x142128b26: mov rsi, rbx
    rsi = v4160;

    // 0x142128b29: mov rdi, rbx
    rdi = v4160;

    // 0x142128b3d: mov rdx, rbx
    rdx = v4440;

    // 0x142128b4b: mov rax, r8
    rax = v4453;

    // 0x142128b60: add rax, r9
    rax = v4466;

    // 0x142128b63: mov r10, rax
    r10 = v4481;

    // 0x142128b66: add rax, rdx
    rax = v4446;

    // 0x142128b69: imul rcx, r11
    rcx = v4405;

    // 0x142128bd9: mov r13, qword ptr [rbp - 0x58]
    r13 = v3606;

    // 0x142128bf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3929;

    // 0x142128c07: mov rsi, rdx
    rsi = v4523;

    // 0x142128c62: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3284;

    // 0x142128cb5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3704;

    // 0x142128d22: mov rax, rcx
    rax = v5084;

    // 0x142128d42: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5130;

    // 0x142128d54: mov r11, qword ptr [rbp - 0x68]
    r11 = v3284;

    // 0x142128d5b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3512;

    // 0x142128d79: imul rdi, qword ptr [rbp - 0x30]
    rdi = t87;

    // 0x142128d8f: sub rcx, rdi
    rcx = t88;

    // 0x142128d92: imul rcx, qword ptr [rbp - 0x28]
    rcx = v5226;

    // 0x142128da5: mov r10, qword ptr [rbp - 0x70]
    r10 = v3929;

    // 0x142128da9: mov rdi, r10
    rdi = v5251;

    // 0x142128dac: xor rdi, rsi
    rdi = v5249;

    // 0x142128db3: mov rcx, rdi
    rcx = v5262;

    // 0x142128dba: mov rdx, rdi
    rdx = v5262;

    // 0x142128dd1: mov r9, r10
    r9 = v5251;

    // 0x142128dd4: xor r9, r8
    r9 = v5298;

    // 0x142128ddb: mov rcx, r9
    rcx = v5309;

    // 0x142128de2: mov rdi, r9
    rdi = v5309;

    // 0x142128e04: mov r8, r10
    r8 = v5251;

    // 0x142128e07: xor r8, rsi
    r8 = v5360;

    // 0x142128e0e: mov rcx, r8
    rcx = v5371;

    // 0x142128e15: mov r9, r8
    r9 = v5371;

    // 0x142128e2c: mov rbx, rcx
    rbx = v5402;

    // 0x142128e75: mov r8, r10
    r8 = v5251;

    // 0x142128e78: xor r8, rdi
    r8 = v5493;

    // 0x142128e7f: mov rcx, r8
    rcx = v5504;

    // 0x142128e86: mov r9, r8
    r9 = v5504;

    // 0x142128ec5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3063;

    // 0x142128ec9: xor rdi, rdx
    rdi = t89;

    // 0x142128ecc: imul rdi, rdx
    rdi = t90;

    // 0x142128ed0: mov rcx, rdi
    rcx = v5605;

    // 0x142128ed3: shr rcx, 0x3c
    rcx = t91;

    // 0x142128ed7: mov rsi, rdi
    rsi = v5605;

    // 0x142128eda: shr rsi, 0x20
    rsi = t92;

    // 0x142128ede: shr rsi, cl
    rsi = t93;

    // 0x142128eef: xor rsi, rdi
    rsi = t94;

    // 0x142128ef2: imul rsi, rdx
    rsi = t95;

    // 0x142128ef6: mov rdi, rsi
    rdi = v5654;

    // 0x142128f03: mov r8, r10
    r8 = v5251;

    // 0x142128f06: mov rsi, r10
    rsi = v5251;

    // 0x142128f09: xor rsi, rdx
    rsi = v5660;

    // 0x142128f10: mov rcx, rsi
    rcx = v5673;

    // 0x142128f17: mov rax, rsi
    rax = v5673;

    // 0x142128f21: xor rdi, qword ptr [rbp - 0x10]
    rdi = t96;

    // 0x142128f25: mov r10, rdi
    r10 = v5702;

    // 0x142128f40: mov rsi, r8
    rsi = v5662;

    // 0x142128f43: mov r9, r8
    r9 = v5662;

    // 0x142128f46: xor rsi, rdx
    rsi = v5733;

    // 0x142128f4d: mov rcx, rsi
    rcx = v5746;

    // 0x142128f54: mov rdi, rsi
    rdi = v5746;

    // 0x142128f7f: xor r8, rdi
    r8 = v5802;

    // 0x142128f86: mov rcx, r8
    rcx = v5811;

    // 0x142128f8d: mov rsi, r8
    rsi = v5811;

    // 0x142128fab: mov r8, r9
    r8 = v5737;

    // 0x142128fae: xor r8, rdi
    r8 = v5858;

    // 0x142128fb5: mov rcx, r8
    rcx = v5869;

    // 0x142128fbc: mov r9, r8
    r9 = v5869;

    // 0x14212900c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3425;

    // 0x142129012: mov r9, r11
    r9 = v5162;

    // 0x142129030: add rsi, r12
    rsi = v5988;

    // 0x14212903a: imul rsi, rdx
    rsi = v5990;

    // 0x142129052: add rdx, r10
    rdx = t97;

    // 0x142129055: add rdx, r12
    rdx = t98;

    // 0x142129058: mov r15, rdx
    r15 = v6044;

    // 0x142129068: and eax, dword ptr [rbp - 0x38]
    rax = t99;

    // 0x14212906b: and eax, dword ptr [rbp - 0x48]
    rax = t100;

    // 0x14212906e: mov r11, rax
    r11 = v6081;

    // 0x14212907f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3903;

    // 0x142129086: mov rax, rsi
    rax = v6103;

    // 0x142129089: xor rax, rdi
    rax = t101;

    // 0x14212908c: imul rax, rdi
    rax = t102;

    // 0x142129090: mov rcx, rax
    rcx = v6114;

    // 0x142129093: shr rcx, 0x3c
    rcx = t103;

    // 0x142129097: mov rdx, rax
    rdx = v6114;

    // 0x14212909a: shr rdx, 0x20
    rdx = t104;

    // 0x14212909e: shr rdx, cl
    rdx = t105;

    // 0x1421290a1: xor rdx, rax
    rdx = t106;

    // 0x1421290ae: mov r14, rsi
    r14 = v6103;

    // 0x1421290b1: xor r14, r10
    r14 = t107;

    // 0x1421290b4: imul r14, r10
    r14 = t108;

    // 0x1421290b8: mov rcx, r14
    rcx = v6161;

    // 0x1421290bb: shr rcx, 0x3c
    rcx = t109;

    // 0x1421290bf: mov rax, r14
    rax = v6161;

    // 0x1421290c2: shr rax, 0x20
    rax = t110;

    // 0x1421290c6: shr rax, cl
    rax = t111;

    // 0x1421290c9: imul rdx, rdi
    rdx = t112;

    // 0x1421290cd: xor rax, r14
    rax = t113;

    // 0x1421290d0: imul rax, r10
    rax = t114;

    // 0x1421290d4: xor rdx, rax
    rdx = t115;

    // 0x1421290e1: mov r10, rsi
    r10 = v6103;

    // 0x1421290e4: xor r10, rdi
    r10 = t116;

    // 0x1421290e7: imul r10, rdi
    r10 = t117;

    // 0x1421290eb: mov rcx, r10
    rcx = v6223;

    // 0x1421290ee: shr rcx, 0x3c
    rcx = t118;

    // 0x1421290f2: mov r14, r10
    r14 = v6223;

    // 0x1421290f5: shr r14, 0x20
    r14 = t119;

    // 0x1421290f9: shr r14, cl
    r14 = t120;

    // 0x142129106: xor rcx, rdx
    rcx = t121;

    // 0x142129109: xor r14, r10
    r14 = t122;

    // 0x14212910c: imul r14, rdi
    r14 = t123;

    // 0x142129110: xor r14, rax
    r14 = t124;

    // 0x14212911d: xor rdx, r14
    rdx = t125;

    // 0x142129120: or rdx, rcx
    rdx = t126;

    // 0x14212912d: mov r10, rsi
    r10 = v6103;

    // 0x142129130: mov r8, rsi
    r8 = v6103;

    // 0x142129133: xor r10, rdi
    r10 = t127;

    // 0x142129136: imul r10, rdi
    r10 = t128;

    // 0x14212913a: mov rcx, r10
    rcx = v6308;

    // 0x14212913d: shr rcx, 0x3c
    rcx = t129;

    // 0x142129141: mov r14, r10
    r14 = v6308;

    // 0x142129144: shr r14, 0x20
    r14 = t130;

    // 0x142129148: shr r14, cl
    r14 = t131;

    // 0x14212914b: xor r14, r10
    r14 = t132;

    // 0x14212914e: imul r14, rdi
    r14 = t133;

    // 0x142129152: xor r14, rax
    r14 = t134;

    // 0x14212915f: xor rcx, r14
    rcx = t135;

    // 0x142129162: imul r15, r11
    r15 = t136;

    // 0x14212916d: mov rsi, qword ptr [rbp - 8]
    rsi = v3393;

    // 0x142129177: mov r11, r9
    r11 = v5973;

    // 0x14212917a: sub r12, r15
    r12 = t137;

    // 0x142129187: add r9, r12
    r9 = t138;

    // 0x142129192: imul r9, rdi
    r9 = v6402;

    // 0x142129198: or rcx, rdx
    rcx = t139;

    // 0x14212919b: sete dil
    rdi = t140;

    // 0x1421291a9: mov r10, r8
    r10 = v6299;

    // 0x1421291ac: xor r10, rdx
    r10 = t141;

    // 0x1421291af: imul r10, rdx
    r10 = t142;

    // 0x1421291b3: mov rcx, r10
    rcx = v6454;

    // 0x1421291b6: shr rcx, 0x3c
    rcx = t143;

    // 0x1421291ba: mov r14, r10
    r14 = v6454;

    // 0x1421291bd: shr r14, 0x20
    r14 = t144;

    // 0x1421291c1: shr r14, cl
    r14 = t145;

    // 0x1421291c4: and edi, esi
    rdi = t146;

    // 0x1421291ca: xor r14, r10
    r14 = t147;

    // 0x1421291cd: imul r14, rdx
    r14 = t148;

    // 0x1421291d1: xor r14, rax
    r14 = t149;

    // 0x1421291d4: add r14, r12
    r14 = t150;

    // 0x1421291d7: sub r14, r9
    r14 = t151;

    // 0x1421291e4: add r8, r14
    r8 = t152;

    // 0x1421291e7: imul r8, rdi
    r8 = t153;

    // 0x1421291eb: lea rax, [r9 + r8]
    rax = t154;

    // 0x1421291f3: mov r10, r12
    r10 = v6392;

    // 0x1421291f6: sub r10, rax
    r10 = t155;

    // 0x142129203: mov rax, qword ptr [rbp - 0xc8]
    rax = v3890;

    // 0x14212920a: mov r13, rax
    r13 = v6575;

    // 0x142129214: mov rcx, r13
    rcx = v6586;

    // 0x14212921b: mov rdx, r13
    rdx = v6586;

    // 0x14212922f: add rdi, r10
    rdi = t156;

    // 0x142129243: mov r13, rax
    r13 = v6575;

    // 0x142129246: mov rsi, rax
    rsi = v6575;

    // 0x142129250: mov rcx, r13
    rcx = v6649;

    // 0x142129257: mov r10, r13
    r10 = v6649;

    // 0x14212927c: mov rcx, rax
    rcx = v6705;

    // 0x142129283: mov r13, rax
    r13 = v6705;

    // 0x1421292be: mov r10, rsi
    r10 = v6640;

    // 0x1421292c1: mov r15, rsi
    r15 = v6640;

    // 0x1421292cb: mov rcx, r10
    rcx = v6790;

    // 0x1421292d2: mov r13, r10
    r13 = v6790;

    // 0x1421292f3: mov r10, qword ptr [rbp - 0x50]
    r10 = v3847;

    // 0x142129304: imul rdi, rcx
    rdi = v6617;

    // 0x142129315: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5201;

    // 0x14212931c: lea rsi, [rcx + rax]
    rsi = t157;

    // 0x14212932e: mov rax, r15
    rax = v6781;

    // 0x142129338: mov rcx, rax
    rcx = v6907;

    // 0x14212933f: mov r13, rax
    r13 = v6907;

    // 0x142129349: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5234;

    // 0x142129365: add r13, r12
    r13 = t158;

    // 0x142129368: sub r13, r9
    r13 = t159;

    // 0x14212936b: sub r13, r8
    r13 = t160;

    // 0x14212936e: sub r13, rdi
    r13 = t161;

    // 0x14212937b: add rax, r13
    rax = t162;

    // 0x14212937e: add rbx, qword ptr [rbp - 0xd8]
    rbx = v3851;

    // 0x14212938c: add rbx, qword ptr [rbp - 0xe8]
    rbx = t163;

    // 0x142129393: add rbx, qword ptr [rbp - 8]
    rbx = t164;

    // 0x142129397: add rbx, rdi
    rbx = t165;

    // 0x1421293a4: add rcx, rbx
    rcx = t166;

    // 0x1421293ab: add rcx, rax
    rcx = v7056;

    // 0x1421293b2: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3864;

    // 0x1421293b9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3942;

    // 0x1421293c0: sub r15, rcx
    r15 = t167;

    // 0x1421293c3: mov r8, qword ptr [rbp - 0x10]
    r8 = v5941;

    // 0x1421293c7: mov rax, r8
    rax = v7099;

    // 0x1421293ce: add rcx, rax
    rcx = v7089;

    // 0x1421293d1: mov rsi, rcx
    rsi = v7107;

    // 0x1421293d4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3284;

    // 0x1421293e0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4979;

    // 0x1421293e7: sub rdx, rsi
    rdx = t168;

    // 0x1421293ea: mov r10, qword ptr [rbp - 0x40]
    r10 = v5998;

    // 0x1421293ee: imul rdx, r10
    rdx = v7145;

    // 0x1421293f2: add rax, rdx
    rax = v7155;

    // 0x1421293f5: sub r15, rax
    r15 = t169;

    // 0x1421293f8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4996;

    // 0x1421293fc: sub rcx, rsi
    rcx = t168;

    // 0x1421293ff: add rsi, rdx
    rsi = t170;

    // 0x142129402: sub rcx, rdx
    rcx = t171;

    // 0x142129405: mov rax, qword ptr [rbp - 0x48]
    rax = v6484;

    // 0x142129409: or rax, qword ptr [rbp - 0x18]
    rax = t172;

    // 0x14212940d: mov rdx, rax
    rdx = v7203;

    // 0x142129410: mov r14, qword ptr [rbp - 0x38]
    r14 = v6081;

    // 0x142129414: or rdx, r14
    rdx = t173;

    // 0x14212941b: imul rdx, r15
    rdx = t174;

    // 0x14212941f: add rsi, rdx
    rsi = t175;

    // 0x142129422: sub rcx, rdx
    rcx = t176;

    // 0x142129425: sub r15, rdx
    r15 = t177;

    // 0x142129428: mov r13, qword ptr [rbp - 0x30]
    r13 = v6857;

    // 0x14212942c: imul rcx, r13
    rcx = v7244;

    // 0x142129430: add rsi, rcx
    rsi = t178;

    // 0x142129433: mov rdx, r15
    rdx = v7252;

    // 0x142129436: sub rdx, rcx
    rdx = t179;

    // 0x14212943d: add rdx, rsi
    rdx = v7266;

    // 0x142129454: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3877;

    // 0x14212945b: sub r9, rcx
    r9 = t180;

    // 0x142129468: add r9, rsi
    r9 = t181;

    // 0x14212946b: mov rdx, r8
    rdx = v7099;

    // 0x142129472: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3968;

    // 0x142129479: sub r8, rdx
    r8 = v7342;

    // 0x14212947c: sub r8, rcx
    r8 = t182;

    // 0x14212947f: add r8, rsi
    r8 = t183;

    // 0x142129482: sub r9, rdx
    r9 = v7328;

    // 0x142129485: add rdx, rcx
    rdx = v7309;

    // 0x142129488: imul r8, r10
    r8 = v7360;

    // 0x14212948c: mov r15, r10
    r15 = v7153;

    // 0x14212948f: sub r9, r8
    r9 = t184;

    // 0x142129492: add rdx, r8
    rdx = t185;

    // 0x14212949f: add r8, rdx
    r8 = t186;

    // 0x1421294a2: mov r10, rdi
    r10 = v7117;

    // 0x1421294b2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3455;

    // 0x1421294b9: or rdi, r12
    rdi = v7424;

    // 0x1421294c3: or rdi, r13
    rdi = v7260;

    // 0x1421294c6: mov rcx, r11
    rcx = v6947;

    // 0x1421294c9: or rdi, r11
    rdi = v7451;

    // 0x1421294cc: or rdi, rax
    rdi = t187;

    // 0x1421294cf: mov r11, rax
    r11 = v7203;

    // 0x1421294d2: or r11, r13
    r11 = t188;

    // 0x1421294d5: mov rax, r11
    rax = v7476;

    // 0x1421294d8: or rax, rcx
    rax = v7483;

    // 0x1421294db: mov rdx, rcx
    rdx = v7458;

    // 0x1421294de: mov rcx, r14
    rcx = v7212;

    // 0x1421294e1: or rax, r14
    rax = t189;

    // 0x1421294eb: imul r9, rax
    r9 = t190;

    // 0x1421294ef: add r8, r9
    r8 = t191;

    // 0x1421294f2: mov rax, qword ptr [rbp - 0xc8]
    rax = v3890;

    // 0x1421294f9: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3996;

    // 0x142129500: sub rax, rsi
    rax = v7526;

    // 0x142129503: or rdi, r14
    rdi = t192;

    // 0x142129506: imul rdi, rax
    rdi = t193;

    // 0x14212950a: add rdi, rsi
    rdi = v7545;

    // 0x142129524: mov r13, qword ptr [rbp - 0x78]
    r13 = v3512;

    // 0x14212952e: mov rsi, r10
    rsi = v7578;

    // 0x142129531: mov r9, qword ptr [rbp - 0x140]
    r9 = v2805;

    // 0x142129538: and rsi, r9
    rsi = t194;

    // 0x14212953b: sub r9, rsi
    r9 = t195;

    // 0x14212953e: mov r14, r9
    r14 = v7597;

    // 0x142129541: or r11, r15
    r11 = t196;

    // 0x142129544: mov r9, rdx
    r9 = v7492;

    // 0x142129547: or r9, qword ptr [rbp - 0x10]
    r9 = v5941;

    // 0x14212954b: or r9, r11
    r9 = v7607;

    // 0x14212954e: or r9, rcx
    r9 = t197;

    // 0x142129551: mov r15, rcx
    r15 = v7494;

    // 0x142129554: imul r9, r14
    r9 = t198;

    // 0x142129558: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4996;

    // 0x14212955c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3903;

    // 0x142129563: sub rbx, rcx
    rbx = v7645;

    // 0x142129566: mov rax, qword ptr [rbp - 0x120]
    rax = v3817;

    // 0x14212956d: or rax, r12
    rax = v7424;

    // 0x142129570: or rax, rdx
    rax = v7492;

    // 0x14212957b: add r9, rsi
    r9 = t199;

    // 0x14212957e: add rax, rcx
    rax = v7643;

    // 0x142129581: mov rcx, rax
    rcx = v7694;

    // 0x142129584: mov rax, qword ptr [rbp - 0x60]
    rax = v4164;

    // 0x14212958d: mov r12, qword ptr [rbp - 0x100]
    r12 = v5553;

    // 0x14212959b: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1421295a2: mov rbx, qword ptr [rbp - 8]
    rbx = v7068;

    // 0x1421295aa: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7288;

    // 0x1421295d1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5480;

    // 0x1421295dc: or rcx, r8
    rcx = v7812;

    // 0x1421295df: or rcx, rdx
    rcx = v7814;

    // 0x1421295e2: or rcx, r11
    rcx = t200;

    // 0x1421295e5: or rcx, r15
    rcx = t201;

    // 0x1421295f6: imul r8, rcx
    r8 = t202;

    // 0x142129604: add r9, r8
    r9 = t203;

    // 0x142129607: imul r9, r13
    r9 = t204;

    // 0x142129613: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4979;

    // 0x142129617: mov r9, rcx
    r9 = v7884;

    // 0x14212961a: mov r14, qword ptr [rbp - 0x128]
    r14 = v3955;

    // 0x142129621: or r9, r14
    r9 = v7888;

    // 0x142129624: lea r8, [rcx + r14]
    r8 = v7888;

    // 0x142129628: mov r11, r8
    r11 = v7897;

    // 0x14212962e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3916;

    // 0x142129635: sub rdi, rsi
    rdi = t205;

    // 0x142129638: mov r9, qword ptr [rbp - 0x10]
    r9 = v5941;

    // 0x142129640: add rsi, r9
    rsi = v7590;

    // 0x142129643: mov rax, r14
    rax = v7888;

    // 0x142129650: and rax, r13
    rax = t206;

    // 0x142129653: and r11, r13
    r11 = t207;

    // 0x14212965a: shr r14, 0x29
    r14 = t208;

    // 0x142129661: or r15d, r14d
    r15 = t209;

    // 0x142129667: adc ecx, r14d
    rcx = t210;

    // 0x142129670: sbb ecx, r15d
    rcx = t211;

    // 0x142129673: shl rcx, 0x29
    rcx = t212;

    // 0x142129677: sub r8, rsi
    r8 = t213;

    // 0x14212967a: add r8, rcx
    r8 = t214;

    // 0x14212967d: sub rdi, r9
    rdi = v7911;

    // 0x142129680: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5998;

    // 0x142129684: imul r8, rbx
    r8 = v8031;

    // 0x142129688: add rsi, r8
    rsi = t215;

    // 0x14212968b: sub rdi, r8
    rdi = t216;

    // 0x14212968e: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t217;

    // 0x142129696: add rdi, rsi
    rdi = t218;

    // 0x1421296a1: mov r9, qword ptr [rbp - 0x148]
    r9 = v3363;

    // 0x1421296a8: or r9, qword ptr [rbp - 0xa0]
    r9 = v7424;

    // 0x1421296bd: mov rax, qword ptr [rbp - 0x70]
    rax = v3929;

    // 0x1421296c5: mov r11, qword ptr [rbp - 0x48]
    r11 = v6484;

    // 0x1421296c9: or r9, r11
    r9 = v8111;

    // 0x1421296da: mov rcx, r9
    rcx = v8120;

    // 0x1421296e1: add rcx, rsi
    rcx = v8107;

    // 0x1421296ec: mov rsi, rax
    rsi = v8105;

    // 0x1421296f3: add rdx, r9
    rdx = v8140;

    // 0x1421296f6: add rdx, qword ptr [rbp - 0x98]
    rdx = v5084;

    // 0x142129701: add rsi, r9
    rsi = v8140;

    // 0x142129704: mov r9, qword ptr [rbp - 0x30]
    r9 = v6857;

    // 0x142129708: imul rdx, r9
    rdx = v8160;

    // 0x14212970c: add rcx, rdx
    rcx = v8182;

    // 0x142129712: mov r15, qword ptr [rbp - 0x80]
    r15 = v7492;

    // 0x14212971a: add rsi, rcx
    rsi = v8186;

    // 0x14212972f: mov rax, qword ptr [rbp - 0x68]
    rax = v3284;

    // 0x142129736: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3968;

    // 0x14212973d: sub rsi, rcx
    rsi = t219;

    // 0x14212974a: add rdx, rsi
    rdx = t220;

    // 0x14212974d: imul rdx, qword ptr [rbp - 0x28]
    rdx = t221;

    // 0x14212975f: add rsi, rdx
    rsi = t222;

    // 0x142129774: mov rcx, rax
    rcx = v8229;

    // 0x142129783: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3981;

    // 0x14212978a: sub rsi, r10
    rsi = t223;

    // 0x14212978d: mov rcx, rsi
    rcx = v8326;

    // 0x142129790: mov r8, qword ptr [rbp - 0x10]
    r8 = v5941;

    // 0x142129798: add r10, rcx
    r10 = v8317;

    // 0x14212979b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4996;

    // 0x1421297a2: imul rdi, rbx
    rdi = v8352;

    // 0x1421297a6: add rcx, rdi
    rcx = v8360;

    // 0x1421297a9: sub rsi, rcx
    rsi = t224;

    // 0x1421297ac: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3512;

    // 0x1421297bd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7214;

    // 0x1421297c1: imul rdi, rsi
    rdi = t225;

    // 0x1421297c5: sub rcx, rdi
    rcx = t226;

    // 0x1421297c8: mov rdx, rcx
    rdx = v8414;

    // 0x1421297d5: add rcx, rdx
    rcx = t227;

    // 0x1421297d8: add rax, rdi
    rax = v8410;

    // 0x1421297db: sub rsi, rdi
    rsi = t228;

    // 0x1421297de: imul rcx, r9
    rcx = v8426;

    // 0x1421297e2: mov r10, r9
    r10 = v8180;

    // 0x1421297e5: add rax, rcx
    rax = t229;

    // 0x1421297e8: sub rsi, rcx
    rsi = t230;

    // 0x1421297ef: add rsi, rax
    rsi = v8456;

    // 0x142129804: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3851;

    // 0x14212980e: mov r14, qword ptr [rbp - 0x38]
    r14 = v6081;

    // 0x142129812: imul rax, r14
    rax = t231;

    // 0x142129820: sub rcx, rax
    rcx = t232;

    // 0x142129823: add rax, rsi
    rax = t233;

    // 0x142129830: add rdx, rax
    rdx = t234;

    // 0x142129833: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6410;

    // 0x142129837: imul rcx, rdi
    rcx = v8515;

    // 0x14212983b: add rdx, rcx
    rdx = t235;

    // 0x142129877: add rax, qword ptr [rbp - 0x90]
    rax = t236;

    // 0x1421298b4: add rax, r8
    rax = v8643;

    // 0x1421298b7: imul rax, rbx
    rax = v8645;

    // 0x1421298cb: imul rcx, r14
    rcx = t237;

    // 0x1421298cf: sub r8, rcx
    r8 = t238;

    // 0x1421298dc: add rdx, r8
    rdx = t239;

    // 0x1421298df: imul rdx, rdi
    rdx = v8689;

    // 0x1421298e3: sub r8, rdx
    r8 = t240;

    // 0x1421298f0: add rsi, r8
    rsi = t241;

    // 0x1421298f3: imul rsi, r11
    rsi = t242;

    // 0x1421298f7: sub r8, rsi
    r8 = t243;

    // 0x142129904: add rdi, r8
    rdi = t244;

    // 0x142129907: imul rdi, r10
    rdi = v8733;

    // 0x14212990b: sub r8, rdi
    r8 = t245;

    // 0x14212990e: mov r10, r8
    r10 = v8745;

    // 0x14212991b: add r8, r10
    r8 = t246;

    // 0x142129922: add r9, qword ptr [rbp - 0xe0]
    r9 = v3634;

    // 0x14212992c: add r9, rcx
    r9 = t247;

    // 0x14212992f: add r9, rdx
    r9 = t248;

    // 0x142129932: add r9, rsi
    r9 = t249;

    // 0x142129935: add r9, rdi
    r9 = t250;

    // 0x142129938: add r9, r8
    r9 = v8809;

    // 0x142129945: add rax, r9
    rax = t251;

    // 0x142129948: add rax, qword ptr [rbp - 8]
    rax = t252;

    // 0x142129953: pop rbp
    rbp = v2057;

    // 0x140463f97: mov rsp, r12
    rsp = v7729;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7744;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7518;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7549;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7686;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7702;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8073;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8208;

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
    rbx = v8272;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8476;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140463fa7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x14045d73e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bfb13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bfb21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400bfb36: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14212860e: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142128641: cmp rcx, rax
    *(bytes<0>*)<sym> = t337;

    // 0x142128644: adc esi, 0
    *(bytes<0>*)<sym> = t338;

    // 0x142128663: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t339;
    *(uint8_t*)0x7fff001fecf6 = t340;
    *(uint8_t*)0x7fff001fecf5 = t341;
    *(uint8_t*)0x7fff001fecf4 = t342;
    *(uint8_t*)0x7fff001fecf3 = t343;
    *(uint8_t*)0x7fff001fecf2 = t344;
    *(uint8_t*)0x7fff001fecf1 = t345;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x14212868a: cmp r8, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x14212868d: adc r10d, 0
    *(bytes<0>*)<sym> = t347;

    // 0x142128691: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x4215e21329;

    // 0x142128695: adc r10d, -1
    *(bytes<0>*)<sym> = t348;

    // 0x142128699: sub r10d, eax
    *(bytes<0>*)<sym> = t349;

    // 0x142128713: cmp r8, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x142128726: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t351;
    *(uint8_t*)0x7fff001fedf6 = t352;
    *(uint8_t*)0x7fff001fedf5 = t353;
    *(uint8_t*)0x7fff001fedf4 = t354;
    *(uint8_t*)0x7fff001fedf3 = t355;
    *(uint8_t*)0x7fff001fedf2 = t356;
    *(uint8_t*)0x7fff001fedf1 = t357;
    *(uint64_t*)0x7fff001fedf0 = v3063;

    // 0x14212874c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
    *(uint64_t*)0x7fff001fee20 = v3119;

    // 0x14212875a: cmp r9, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x142128765: and ecx, eax
    *(bytes<0>*)<sym> = t366;

    // 0x142128769: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t367;
    *(uint8_t*)0x7fff001fedea = t368;
    *(uint8_t*)0x7fff001fede9 = t369;
    *(uint32_t*)0x7fff001fede8 = v3234;

    // 0x1421287ad: cmp r8, rax
    *(bytes<0>*)<sym> = t370;

    // 0x1421287b8: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = t371;

    // 0x1421287be: and r11d, eax
    *(bytes<0>*)<sym> = t372;

    // 0x1421287d1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x60908553b05568af;

    // 0x1421287d7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3363;

    // 0x1421287ea: cmp r13, rax
    *(bytes<0>*)<sym> = 0x60908553b05568b0;

    // 0x1421287f3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3393;

    // 0x142128803: cmp r13, rax
    *(bytes<0>*)<sym> = 0xae39bb0b3bb241be;

    // 0x142128809: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3425;

    // 0x142128819: cmp r13, rax
    *(bytes<0>*)<sym> = 0xae39bb0b3bb241bd;

    // 0x142128822: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3455;

    // 0x14212883a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v3482;

    // 0x142128856: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v3512;

    // 0x142128894: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v3606;

    // 0x1421288db: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t387;
    *(uint8_t*)0x7fff001fee16 = t388;
    *(uint8_t*)0x7fff001fee15 = t389;
    *(uint8_t*)0x7fff001fee14 = t390;
    *(uint8_t*)0x7fff001fee13 = t391;
    *(uint8_t*)0x7fff001fee12 = t392;
    *(uint8_t*)0x7fff001fee11 = t393;
    *(uint64_t*)0x7fff001fee10 = v3704;

    // 0x1421288ff: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3604;

    // 0x14212890b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v3335;

    // 0x142128923: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1157c1eb52dbbeb7;

    // 0x14212892a: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3817;

    // 0x14212893e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1157c1eb52dbbeb8;

    // 0x142128952: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x7d;
    *(uint8_t*)0x7fff001fed5e = 0x34;
    *(uint8_t*)0x7fff001fed5d = 0xda;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0xb6;
    *(uint8_t*)0x7fff001fed5a = 0x1c;
    *(uint8_t*)0x7fff001fed59 = 0xa9;
    *(uint64_t*)0x7fff001fed58 = v3851;

    // 0x14212895e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t401;
    *(uint8_t*)0x7fff001fed86 = t402;
    *(uint8_t*)0x7fff001fed85 = t403;
    *(uint8_t*)0x7fff001fed84 = t404;
    *(uint8_t*)0x7fff001fed83 = t405;
    *(uint8_t*)0x7fff001fed82 = t406;
    *(uint8_t*)0x7fff001fed81 = t407;
    *(uint64_t*)0x7fff001fed80 = v3864;

    // 0x14212896a: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v3877;

    // 0x142128976: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3890;

    // 0x142128985: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t415;
    *(uint8_t*)0x7fff001fed76 = t416;
    *(uint8_t*)0x7fff001fed75 = t417;
    *(uint8_t*)0x7fff001fed74 = t418;
    *(uint8_t*)0x7fff001fed73 = t419;
    *(uint8_t*)0x7fff001fed72 = t420;
    *(uint8_t*)0x7fff001fed71 = t421;
    *(uint64_t*)0x7fff001fed70 = v3903;

    // 0x142128994: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t422;
    *(uint8_t*)0x7fff001fed06 = t423;
    *(uint8_t*)0x7fff001fed05 = t424;
    *(uint8_t*)0x7fff001fed04 = t425;
    *(uint8_t*)0x7fff001fed03 = t426;
    *(uint8_t*)0x7fff001fed02 = t427;
    *(uint8_t*)0x7fff001fed01 = t428;
    *(uint64_t*)0x7fff001fed00 = v3916;

    // 0x1421289a3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3929;

    // 0x1421289af: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t429;
    *(uint8_t*)0x7fff001fed2e = t430;
    *(uint8_t*)0x7fff001fed2d = t431;
    *(uint8_t*)0x7fff001fed2c = t432;
    *(uint8_t*)0x7fff001fed2b = t433;
    *(uint8_t*)0x7fff001fed2a = t434;
    *(uint8_t*)0x7fff001fed29 = t435;
    *(uint64_t*)0x7fff001fed28 = v3942;

    // 0x1421289be: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t436;
    *(uint8_t*)0x7fff001fed0e = t437;
    *(uint8_t*)0x7fff001fed0d = t438;
    *(uint8_t*)0x7fff001fed0c = t439;
    *(uint8_t*)0x7fff001fed0b = t440;
    *(uint8_t*)0x7fff001fed0a = t441;
    *(uint8_t*)0x7fff001fed09 = t442;
    *(uint64_t*)0x7fff001fed08 = v3955;

    // 0x1421289cd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t443;
    *(uint8_t*)0x7fff001fed66 = t444;
    *(uint8_t*)0x7fff001fed65 = t445;
    *(uint8_t*)0x7fff001fed64 = t446;
    *(uint8_t*)0x7fff001fed63 = t447;
    *(uint8_t*)0x7fff001fed62 = t448;
    *(uint8_t*)0x7fff001fed61 = t449;
    *(uint64_t*)0x7fff001fed60 = v3968;

    // 0x1421289dc: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t450;
    *(uint8_t*)0x7fff001fecfe = t451;
    *(uint8_t*)0x7fff001fecfd = t452;
    *(uint8_t*)0x7fff001fecfc = t453;
    *(uint8_t*)0x7fff001fecfb = t454;
    *(uint8_t*)0x7fff001fecfa = t455;
    *(uint8_t*)0x7fff001fecf9 = t456;
    *(uint64_t*)0x7fff001fecf8 = v3981;

    // 0x1421289ea: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3996;

    // 0x142128a0b: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3634;

    // 0x142128a32: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3847;

    // 0x142128a71: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4164;

    // 0x142128aec: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x142128afd: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xde;
    *(uint8_t*)0x7fff001fedce = 0x9d;
    *(uint8_t*)0x7fff001fedcd = 0x61;
    *(uint8_t*)0x7fff001fedcc = 0x30;
    *(uint8_t*)0x7fff001fedcb = 0x29;
    *(uint8_t*)0x7fff001fedca = 0x22;
    *(uint8_t*)0x7fff001fedc9 = 0x91;
    *(uint64_t*)0x7fff001fedc8 = v3284;

    // 0x142128b59: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4466;

    // 0x142128b6d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4499;

    // 0x142128bb4: cmp ecx, 0xacb724
    *(bytes<0>*)<sym> = 0x0;

    // 0x142128bc1: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142128bc8: mov dword ptr [rbp - 0x88], r13d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142128bdd: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x142128c12: cmp r10, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = v4516;

    // 0x142128c1b: cmp rdx, r10
    *(bytes<0>*)<sym> = v4523;

    // 0x142128c80: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142128c9c: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142128ca9: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142128cbd: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4979;

    // 0x142128cd3: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4996;

    // 0x142128cd9: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142128d0d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x88;
    *(uint8_t*)0x7fff001fed9e = 0xfe;
    *(uint8_t*)0x7fff001fed9d = 0x3a;
    *(uint8_t*)0x7fff001fed9c = 0x78;
    *(uint8_t*)0x7fff001fed9b = 0x2c;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0xb7;
    *(uint64_t*)0x7fff001fed98 = v5084;

    // 0x142128d7e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t457;
    *(uint8_t*)0x7fff001fed3e = t458;
    *(uint8_t*)0x7fff001fed3d = t459;
    *(uint8_t*)0x7fff001fed3c = t460;
    *(uint8_t*)0x7fff001fed3b = t461;
    *(uint8_t*)0x7fff001fed3a = t462;
    *(uint8_t*)0x7fff001fed39 = t463;
    *(uint64_t*)0x7fff001fed38 = v5201;

    // 0x142128d97: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v5234;

    // 0x142128e2f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xbe;
    *(uint8_t*)0x7fff001fedae = 0xfa;
    *(uint8_t*)0x7fff001fedad = 0x69;
    *(uint8_t*)0x7fff001fedac = 0xd3;
    *(uint8_t*)0x7fff001fedab = 0x2d;
    *(uint8_t*)0x7fff001fedaa = 0xe1;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v5402;

    // 0x142128e4c: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x28;
    *(uint8_t*)0x7fff001fed7e = 0xd6;
    *(uint8_t*)0x7fff001fed7d = 0xdd;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint32_t*)0x7fff001fed7c = 0x28d6dd4e;

    // 0x142128e67: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5480;

    // 0x142128ea7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9;
    *(uint8_t*)0x7fff001fed36 = 0x99;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x41;
    *(uint8_t*)0x7fff001fed33 = 0xfc;
    *(uint8_t*)0x7fff001fed32 = 0xdb;
    *(uint8_t*)0x7fff001fed31 = 0xa5;
    *(uint64_t*)0x7fff001fed30 = v5553;

    // 0x142128eeb: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v5152;

    // 0x142128f28: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t471;
    *(uint8_t*)0x7fff001feda6 = t472;
    *(uint8_t*)0x7fff001feda5 = t473;
    *(uint8_t*)0x7fff001feda4 = t474;
    *(uint8_t*)0x7fff001feda3 = t475;
    *(uint8_t*)0x7fff001feda2 = t476;
    *(uint8_t*)0x7fff001feda1 = t477;
    *(uint64_t*)0x7fff001feda0 = v5702;

    // 0x142128ff1: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5941;

    // 0x142129036: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5998;

    // 0x14212903e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xa0;
    *(uint8_t*)0x7fff001fed46 = 0x1d;
    *(uint8_t*)0x7fff001fed45 = 0x75;
    *(uint8_t*)0x7fff001fed44 = 0xa9;
    *(uint8_t*)0x7fff001fed43 = 0x6;
    *(uint8_t*)0x7fff001fed42 = 0xf;
    *(uint8_t*)0x7fff001fed41 = 0xb4;
    *(uint64_t*)0x7fff001fed40 = v6011;

    // 0x142129068: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t478;

    // 0x14212906b: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t479;

    // 0x142129071: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v6081;

    // 0x142129166: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t487;
    *(uint8_t*)0x7fff001fed4e = t488;
    *(uint8_t*)0x7fff001fed4d = t489;
    *(uint8_t*)0x7fff001fed4c = t490;
    *(uint8_t*)0x7fff001fed4b = t491;
    *(uint8_t*)0x7fff001fed4a = t492;
    *(uint8_t*)0x7fff001fed49 = t493;
    *(uint64_t*)0x7fff001fed48 = v6364;

    // 0x14212918e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6410;

    // 0x1421291c4: and edi, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1421291c6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v6484;

    // 0x1421291ef: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t502;
    *(uint8_t*)0x7fff001fee2e = t503;
    *(uint8_t*)0x7fff001fee2d = t504;
    *(uint8_t*)0x7fff001fee2c = t505;
    *(uint8_t*)0x7fff001fee2b = t506;
    *(uint8_t*)0x7fff001fee2a = t507;
    *(uint8_t*)0x7fff001fee29 = t508;
    *(uint64_t*)0x7fff001fee28 = v6550;

    // 0x142129300: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6857;

    // 0x142129354: mov dword ptr [rcx + rsi], r15d
    *(uint8_t*)0x7fff001fecc3 = 0x28;
    *(uint8_t*)0x7fff001fecc2 = 0xd6;
    *(uint8_t*)0x7fff001fecc1 = 0xdd;
    *(uint32_t*)0x7fff001fecc0 = 0x28d6dd4e;

    // 0x1421293ae: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t509;
    *(uint8_t*)0x7fff001fee2e = t510;
    *(uint8_t*)0x7fff001fee2d = t511;
    *(uint8_t*)0x7fff001fee2c = t512;
    *(uint8_t*)0x7fff001fee2b = t513;
    *(uint8_t*)0x7fff001fee2a = t514;
    *(uint8_t*)0x7fff001fee29 = t515;
    *(uint64_t*)0x7fff001fee28 = v7068;

    // 0x142129417: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t516;
    *(uint8_t*)0x7fff001fede6 = t517;
    *(uint8_t*)0x7fff001fede5 = t518;
    *(uint8_t*)0x7fff001fede4 = t519;
    *(uint8_t*)0x7fff001fede3 = t520;
    *(uint8_t*)0x7fff001fede2 = t521;
    *(uint8_t*)0x7fff001fede1 = t522;
    *(uint64_t*)0x7fff001fede0 = v7214;

    // 0x142129440: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t523;
    *(uint8_t*)0x7fff001fed86 = t524;
    *(uint8_t*)0x7fff001fed85 = t525;
    *(uint8_t*)0x7fff001fed84 = t526;
    *(uint8_t*)0x7fff001fed83 = t527;
    *(uint8_t*)0x7fff001fed82 = t528;
    *(uint8_t*)0x7fff001fed81 = t529;
    *(uint64_t*)0x7fff001fed80 = v7288;

    // 0x1421294bc: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7424;

    // 0x1421294e4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t530;
    *(uint8_t*)0x7fff001fed8e = t531;
    *(uint8_t*)0x7fff001fed8d = t532;
    *(uint8_t*)0x7fff001fed8c = t533;
    *(uint8_t*)0x7fff001fed8b = t534;
    *(uint8_t*)0x7fff001fed8a = t535;
    *(uint8_t*)0x7fff001fed89 = t536;
    *(uint64_t*)0x7fff001fed88 = v7496;

    // 0x142129573: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7492;

    // 0x1421295a6: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v7731;

    // 0x1421295b1: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v7744;

    // 0x1421295b6: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v7518;

    // 0x1421295bb: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t558;
    *(uint8_t*)0x7fff001fee8e = t559;
    *(uint8_t*)0x7fff001fee8d = t560;
    *(uint8_t*)0x7fff001fee8c = t561;
    *(uint8_t*)0x7fff001fee8b = t562;
    *(uint8_t*)0x7fff001fee8a = t563;
    *(uint8_t*)0x7fff001fee89 = t564;
    *(uint64_t*)0x7fff001fee88 = v7549;

    // 0x1421295c0: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t565;
    *(uint8_t*)0x7fff001fee96 = t566;
    *(uint8_t*)0x7fff001fee95 = t567;
    *(uint8_t*)0x7fff001fee94 = t568;
    *(uint8_t*)0x7fff001fee93 = t569;
    *(uint8_t*)0x7fff001fee92 = t570;
    *(uint8_t*)0x7fff001fee91 = t571;
    *(uint64_t*)0x7fff001fee90 = v7686;

    // 0x1421295c5: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7702;

    // 0x1421295e8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t572;
    *(uint8_t*)0x7fff001fee0e = t573;
    *(uint8_t*)0x7fff001fee0d = t574;
    *(uint8_t*)0x7fff001fee0c = t575;
    *(uint8_t*)0x7fff001fee0b = t576;
    *(uint8_t*)0x7fff001fee0a = t577;
    *(uint8_t*)0x7fff001fee09 = t578;
    *(uint64_t*)0x7fff001fee08 = v7835;

    // 0x14212960b: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t579;
    *(uint8_t*)0x7fff001feeee = t580;
    *(uint8_t*)0x7fff001feeed = t581;
    *(uint8_t*)0x7fff001feeec = t582;
    *(uint8_t*)0x7fff001feeeb = t583;
    *(uint8_t*)0x7fff001feeea = t584;
    *(uint8_t*)0x7fff001feee9 = t585;
    *(uint64_t*)0x7fff001feee8 = v7869;

    // 0x142129661: or r15d, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x142129664: cmp r11, rax
    *(bytes<0>*)<sym> = t587;

    // 0x142129667: adc ecx, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x14212966d: cmp r11, r8
    *(bytes<0>*)<sym> = v7944;

    // 0x142129670: sbb ecx, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x142129699: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t590;
    *(uint8_t*)0x7fff001fef2e = t591;
    *(uint8_t*)0x7fff001fef2d = t592;
    *(uint8_t*)0x7fff001fef2c = t593;
    *(uint8_t*)0x7fff001fef2b = t594;
    *(uint8_t*)0x7fff001fef2a = t595;
    *(uint8_t*)0x7fff001fef29 = t596;
    *(uint64_t*)0x7fff001fef28 = v8073;

    // 0x14212971d: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x88;
    *(uint8_t*)0x7fff001fef36 = 0xfe;
    *(uint8_t*)0x7fff001fef35 = 0x3a;
    *(uint8_t*)0x7fff001fef34 = 0x78;
    *(uint8_t*)0x7fff001fef33 = 0x2c;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xb7;
    *(uint64_t*)0x7fff001fef30 = v8208;

    // 0x142129762: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t597;
    *(uint8_t*)0x7fff001fef96 = t598;
    *(uint8_t*)0x7fff001fef95 = t599;
    *(uint8_t*)0x7fff001fef94 = t600;
    *(uint8_t*)0x7fff001fef93 = t601;
    *(uint8_t*)0x7fff001fef92 = t602;
    *(uint8_t*)0x7fff001fef91 = t603;
    *(uint64_t*)0x7fff001fef90 = v8272;

    // 0x1421297f2: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v8476;

    // 0x14212983e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint8_t*)0x7fff001fefdb = t615;
    *(uint8_t*)0x7fff001fefda = t616;
    *(uint8_t*)0x7fff001fefd9 = t617;
    *(uint64_t*)0x7fff001fefd8 = v8547;

    // 0x142129850: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x1b;
    *(uint8_t*)0x7fff001fefe6 = 0x6b;
    *(uint8_t*)0x7fff001fefe5 = 0xdb;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x38;
    *(uint8_t*)0x7fff001fefe2 = 0x6c;
    *(uint8_t*)0x7fff001fefe1 = 0xbc;
    *(uint64_t*)0x7fff001fefe0 = v8566;

    // 0x142129862: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb5;
    *(uint8_t*)0x7fff001fefee = 0x8a;
    *(uint8_t*)0x7fff001fefed = 0x51;
    *(uint8_t*)0x7fff001fefec = 0x1f;
    *(uint8_t*)0x7fff001fefeb = 0x9f;
    *(uint8_t*)0x7fff001fefea = 0x9f;
    *(uint8_t*)0x7fff001fefe9 = 0x2b;
    *(uint64_t*)0x7fff001fefe8 = v8579;

    // 0x14212987e: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t618;
    *(uint8_t*)0x7fff001feff6 = t619;
    *(uint8_t*)0x7fff001feff5 = t620;
    *(uint8_t*)0x7fff001feff4 = t621;
    *(uint8_t*)0x7fff001feff3 = t622;
    *(uint8_t*)0x7fff001feff2 = t623;
    *(uint8_t*)0x7fff001feff1 = t624;
    *(uint64_t*)0x7fff001feff0 = v8602;

    // 0x140463f9a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x140463f9f;

    // 0x140463fa7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x140463fab;

    // 0x88fe3a782cacccbc: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = 0xd4;
```
