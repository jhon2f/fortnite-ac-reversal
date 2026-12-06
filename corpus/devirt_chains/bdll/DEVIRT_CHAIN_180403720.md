# Devirtualized pseudocode — chain bdll_180403720

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403720` |
| seed | `0xf801e26c13e09679` |
| insns_emulated | `1251` |
| expected_insns | `1113` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1134 |
| raw mem_writes | 1157 |
| stmts after lifting | 2291 |
| constant-only writes before fold | 1380 |
| constant-only writes after fold  | 1380 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 837 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (0x10 + v2792)
    t2 = (v2792 >> 0x26)
    t3 = (v2820 & v2829)
    t4 = zext<?>(v2846)
    t5 = (v2847 << 0x26)
    t6 = (v2855 | v2831)
    t7 = (v2913 - v2862)
    t8 = (v2998 - v2862)
    t9 = (v2862 + v2923)
   t10 = (v3000 - v2923)
   t11 = concat(extract<63:8>(v2055), 0x1)
   t12 = (v3728 & v3730)
   t13 = (0x8 + v3726)
   t14 = (v3739 & v3730)
   t15 = (v3748 >> 0x26)
   t16 = zext<?>(v3778)
   t17 = zext<?>(v3781)
   t18 = (v3782 << 0x26)
   t19 = (v3790 | v3741)
   t20 = (v3806 - v3797)
   t21 = (v3657 - v3797)
   t22 = (v3797 + v3816)
   t23 = (v3820 - v3816)
   t24 = (0x10 + v3726)
   t25 = (v3934 & v3936)
   t26 = zext<?>(v3953)
   t27 = zext<?>(v3956)
   t28 = (v3957 << 0x26)
   t29 = (v3965 | v3938)
   t30 = (v3979 - v3972)
   t31 = (v3995 - v3972)
   t32 = (v3972 + v3989)
   t33 = (v3997 - v3989)
   t34 = (0x18 + v3726)
   t35 = (v4135 & v4137)
   t36 = zext<?>(v4167)
   t37 = zext<?>(v4170)
   t38 = (v4171 << 0x26)
   t39 = (v4179 | v4139)
   t40 = (v3804 - v4186)
   t41 = (v4205 - v4186)
   t42 = (v4186 + v4201)
   t43 = (v4207 - v4201)
   t44 = (0x20 + v3726)
   t45 = (v4312 & v4137)
   t46 = zext<?>(v4329)
   t47 = zext<?>(v4332)
   t48 = (v4333 << 0x26)
   t49 = (v4354 | v4314)
   t50 = (v4368 - v4361)
   t51 = (v4378 + v4361)
   t52 = (v4434 - v4382)
   t53 = (v4657 - v4382)
   t54 = (v4659 + v4392)
   t55 = (v4667 - v4444)
   t56 = (v4701 + v4709)
   t57 = (v4444 + v4382)
   t58 = (v4851 - v4853)
   t59 = (v4867 - v4853)
   t60 = (v4869 - v4863)
   t61 = (v4863 + v4853)
   t62 = (0x40 + v4853)
   t63 = (v4901 & v4903)
   t64 = zext<?>(v4924)
   t65 = (v4925 << 0x26)
   t66 = (v4933 | v4905)
   t67 = (v4849 - v4940)
   t68 = (v5109 + v4940)
   t69 = (v5125 + v5132)
   t70 = -(v5134)
   t71 = (v5136 + v2782)
   t72 = (v5144 + 0xffffffffffffffc8)
   t73 = (v5160 + v5152)
   t74 = (v5170 - v5113)
   t75 = (v5172 + v5125)
   t76 = (v5194 + v5190)
   t77 = (v4432 - v5113)
   t78 = (v5180 - v5212)
   t79 = (v5196 + v5216)
   t80 = (v5212 + v5113)
   t81 = (v5336 + 0x48)
   t82 = (v5338 & v5346)
   t83 = zext<?>(v5365)
   t84 = (v5366 << 0x26)
   t85 = (v5374 | v5348)
   t86 = (v5390 - v5381)
   t87 = (v5400 + v5381)
   t88 = (v5412 - v5404)
   t89 = (v5422 + v5404)
   t90 = -(v5428)
   t91 = (v5450 + v5446)
   t92 = (v5954 ^ v5950)
   t93 = (v5956 * v5950)
   t94 = (v5967 >> 0x3c)
   t95 = (v5976 >> 0x20)
   t96 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t97 = (v5994 ^ v5992)
   t98 = (v5998 * v5992)
   t99 = (v6009 >> 0x3c)
  t100 = (v6018 >> 0x20)
  t101 = (v6020 >> (zext<64>(extract<7:0>(v6011)) & 0x3f))
  t102 = (v5985 ^ v5963)
  t103 = (v6034 * v5950)
  t104 = (v6027 ^ v6005)
  t105 = (v6045 * v5992)
  t106 = (v6041 ^ v6052)
  t107 = (v6063 ^ v6056)
  t108 = (v6074 ^ v6072)
  t109 = (v6076 * v6072)
  t110 = (v6087 >> 0x3c)
  t111 = (v6096 >> 0x20)
  t112 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
  t113 = (v6105 ^ v6083)
  t114 = (v6112 * v6072)
  t115 = (v6119 ^ v6052)
  t116 = (v6130 ^ v6123)
  t117 = (v6141 ^ v6139)
  t118 = (v6143 * v6139)
  t119 = (v6154 >> 0x3c)
  t120 = (v6163 >> 0x20)
  t121 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
  t122 = (v6132 | v6065)
  t123 = (v6172 ^ v6150)
  t124 = (v6186 * v6139)
  t125 = (v6193 ^ v6052)
  t126 = (v6204 ^ v6197)
  t127 = (v6206 | v6179)
  t128 = concat(0x0, ((v6326 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6332)
  t130 = (v6355 ^ v6353)
  t131 = (v6357 * v6353)
  t132 = (v6368 >> 0x3c)
  t133 = (v6377 >> 0x20)
  t134 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t135 = (v6386 ^ v6364)
  t136 = (v6393 * v6353)
  t137 = (v6400 ^ v6052)
  t138 = (v6404 + v6299)
  t139 = (v6411 - v6317)
  t140 = (v6469 + v6419)
  t141 = (v6471 * v6340)
  t142 = (v6742 - v6608)
  t143 = (v6758 + v6750)
  t144 = (v6791 + v6783)
  t145 = (v6817 + v6608)
  t146 = (v6841 + v6833)
  t147 = (v6942 * v6944)
  t148 = (v6944 + v6934)
  t149 = (v6946 + v6934)
  t150 = (v6966 | v6968)
  t151 = (v6950 * v6970)
  t152 = (v6958 - v6988)
  t153 = (v7008 + v7000)
  t154 = (v7156 - v7160)
  t155 = (v7160 + v7172)
  t156 = (v7154 - v7176)
  t157 = (v7200 - v7176)
  t158 = (v7223 + v7215)
  t159 = (v7235 - v7176)
  t160 = (v7250 + v7268)
  t161 = (v7252 + v7268)
  t162 = (v7260 - v7268)
  t163 = -(v7280)
  t164 = (v7304 * v7306)
  t165 = (v7288 - v7308)
  t166 = (v7320 + v7312)
  t167 = (v7272 + v7308)
  t168 = (v7296 - v7308)
  t169 = (v7416 * v7391)
  t170 = (v7430 - v7428)
  t171 = (v7391 | v7170)
  t172 = (v7449 * v7432)
  t173 = (v7456 + v7428)
  t174 = (v7428 - v7479)
  t175 = (v7498 * v7481)
  t176 = (v7479 + v7505)
  t177 = (v7481 - v7505)
  t178 = -(v7509)
  t179 = (v7424 + v7590)
  t180 = (v8265 * v6333)
  t181 = (v8255 - v8273)
  t182 = (v8285 + v8277)
  t183 = (v8299 + v8225)
  t184 = (v8337 + v8273)
  t185 = (v8361 + v6868)
  t186 = (v8377 + v8369)
  t187 = (v8565 * v8563)
  t188 = (v8571 >> 0x20)
  t189 = (v8580 >> 0x3c)
  t190 = (v8573 >> (zext<64>(extract<7:0>(v8582)) & 0x3f))
  t191 = (v8589 ^ v8567)
  t192 = (v8598 * v8563)
  t193 = (v8605 ^ v8561)
  t194 = (v8616 * v8609)
  t195 = -(v8618)
  t196 = (v8634 * v8609)
  t197 = -(v8636)
  t198 = (v8652 * v8609)
  t199 = -(v8654)
  t200 = (v8670 * v8609)
  t201 = (v8676 ^ v8561)
  t202 = (v8678 ^ v8672)
  t203 = (v8692 * v8609)
  t204 = (v8698 - v8694)
  t205 = (v8762 * v8760)
  t206 = (v8768 >> 0x20)
  t207 = (v8777 >> 0x3c)
  t208 = (v8770 >> (zext<64>(extract<7:0>(v8779)) & 0x3f))
  t209 = (v8786 ^ v8764)
  t210 = (v8793 * v8760)
  t211 = (v8800 ^ v8685)
  t212 = (v8811 * v8804)
  t213 = (v8817 ^ v8813)
  t214 = (v8826 * v8804)
  t215 = (v8832 ^ v8828)
  t216 = (v8841 * v8804)
  t217 = (v8847 ^ v8843)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2247)
  t275 = extract<55:48>(v2247)
  t276 = extract<47:40>(v2247)
  t277 = extract<39:32>(v2247)
  t278 = extract<31:24>(v2247)
  t279 = extract<23:16>(v2247)
  t280 = extract<15:8>(v2247)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v2792)
  t303 = extract<55:48>(v2792)
  t304 = extract<47:40>(v2792)
  t305 = extract<39:32>(v2792)
  t306 = extract<31:24>(v2792)
  t307 = extract<23:16>(v2792)
  t308 = extract<15:8>(v2792)
  t309 = extract<63:56>(v2805)
  t310 = extract<55:48>(v2805)
  t311 = extract<47:40>(v2805)
  t312 = extract<39:32>(v2805)
  t313 = extract<31:24>(v2805)
  t314 = extract<23:16>(v2805)
  t315 = extract<15:8>(v2805)
  t316 = (v2831 - 0x10)
  t317 = (extract<31:0>(v2822) + zext<?>(v2840))
  t318 = extract<63:56>(v3052)
  t319 = extract<55:48>(v3052)
  t320 = extract<47:40>(v3052)
  t321 = extract<39:32>(v3052)
  t322 = extract<31:24>(v3052)
  t323 = extract<23:16>(v3052)
  t324 = extract<15:8>(v3052)
  t325 = extract<63:56>(v3065)
  t326 = extract<55:48>(v3065)
  t327 = extract<47:40>(v3065)
  t328 = extract<39:32>(v3065)
  t329 = extract<31:24>(v3065)
  t330 = extract<23:16>(v3065)
  t331 = extract<15:8>(v3065)
  t332 = extract<63:56>(v3080)
  t333 = extract<55:48>(v3080)
  t334 = extract<47:40>(v3080)
  t335 = extract<39:32>(v3080)
  t336 = extract<31:24>(v3080)
  t337 = extract<23:16>(v3080)
  t338 = extract<15:8>(v3080)
  t339 = extract<63:56>(v3106)
  t340 = extract<55:48>(v3106)
  t341 = extract<47:40>(v3106)
  t342 = extract<39:32>(v3106)
  t343 = extract<31:24>(v3106)
  t344 = extract<23:16>(v3106)
  t345 = extract<15:8>(v3106)
  t346 = (v3741 - v3732)
  t347 = extract<63:56>(v3732)
  t348 = extract<55:48>(v3732)
  t349 = extract<47:40>(v3732)
  t350 = extract<39:32>(v3732)
  t351 = extract<31:24>(v3732)
  t352 = extract<23:16>(v3732)
  t353 = extract<15:8>(v3732)
  t354 = extract<31:0>(v3750)
  t355 = (v3778 + zext<?>(v3759))
  t356 = (v3938 - v3765)
  t357 = (v3953 + zext<?>(v3947))
  t358 = (v4139 - 0x18)
  t359 = extract<63:56>(v3750)
  t360 = extract<55:48>(v3750)
  t361 = extract<47:40>(v3750)
  t362 = extract<39:32>(v3750)
  t363 = extract<31:24>(v3750)
  t364 = extract<23:16>(v3750)
  t365 = extract<15:8>(v3750)
  t366 = extract<31:0>(v4154)
  t367 = (v4167 + zext<?>(v4148))
  t368 = (v4314 - 0x20)
  t369 = (v4329 + zext<?>(v4323))
  t370 = (v4905 - v4912)
  t371 = (extract<31:0>(v4922) + zext<?>(v4916))
  t372 = (v5348 - v4912)
  t373 = (extract<31:0>(v5363) + zext<?>(v5357))
  t374 = (extract<31:0>(v6330) & 0x1)
  t375 = extract<63:56>(v6333)
  t376 = extract<55:48>(v6333)
  t377 = extract<47:40>(v6333)
  t378 = extract<39:32>(v6333)
  t379 = extract<31:24>(v6332)
  t380 = extract<23:16>(v6332)
  t381 = extract<15:8>(v6332)
  t382 = extract<63:56>(v6868)
  t383 = extract<55:48>(v6868)
  t384 = extract<47:40>(v6868)
  t385 = extract<39:32>(v6868)
  t386 = extract<31:24>(v6868)
  t387 = extract<23:16>(v6868)
  t388 = extract<15:8>(v6868)
  t389 = extract<63:56>(v6970)
  t390 = extract<55:48>(v6970)
  t391 = extract<47:40>(v6970)
  t392 = extract<39:32>(v6970)
  t393 = extract<31:24>(v6970)
  t394 = extract<23:16>(v6970)
  t395 = extract<15:8>(v6970)
  t396 = extract<63:56>(v7033)
  t397 = extract<55:48>(v7033)
  t398 = extract<47:40>(v7033)
  t399 = extract<39:32>(v7033)
  t400 = extract<31:24>(v7033)
  t401 = extract<23:16>(v7033)
  t402 = extract<15:8>(v7033)
  t403 = extract<63:56>(v7133)
  t404 = extract<55:48>(v7133)
  t405 = extract<47:40>(v7133)
  t406 = extract<39:32>(v7133)
  t407 = extract<31:24>(v7133)
  t408 = extract<23:16>(v7133)
  t409 = extract<15:8>(v7133)
  t410 = extract<63:56>(v7372)
  t411 = extract<55:48>(v7372)
  t412 = extract<47:40>(v7372)
  t413 = extract<39:32>(v7372)
  t414 = extract<31:24>(v7372)
  t415 = extract<23:16>(v7372)
  t416 = extract<15:8>(v7372)
  t417 = extract<63:56>(v7559)
  t418 = extract<55:48>(v7559)
  t419 = extract<47:40>(v7559)
  t420 = extract<39:32>(v7559)
  t421 = extract<31:24>(v7559)
  t422 = extract<23:16>(v7559)
  t423 = extract<15:8>(v7559)
  t424 = extract<63:56>(v7598)
  t425 = extract<55:48>(v7598)
  t426 = extract<47:40>(v7598)
  t427 = extract<39:32>(v7598)
  t428 = extract<31:24>(v7598)
  t429 = extract<23:16>(v7598)
  t430 = extract<15:8>(v7598)
  t431 = extract<63:56>(v7471)
  t432 = extract<55:48>(v7471)
  t433 = extract<47:40>(v7471)
  t434 = extract<39:32>(v7471)
  t435 = extract<31:24>(v7471)
  t436 = extract<23:16>(v7471)
  t437 = extract<15:8>(v7471)
  t438 = extract<63:56>(v8437)
  t439 = extract<55:48>(v8437)
  t440 = extract<47:40>(v8437)
  t441 = extract<39:32>(v8437)
  t442 = extract<31:24>(v8437)
  t443 = extract<23:16>(v8437)
  t444 = extract<15:8>(v8437)
  t445 = extract<63:56>(v8441)
  t446 = extract<55:48>(v8441)
  t447 = extract<47:40>(v8441)
  t448 = extract<39:32>(v8441)
  t449 = extract<31:24>(v8441)
  t450 = extract<23:16>(v8441)
  t451 = extract<15:8>(v8441)
  t452 = extract<63:56>(v8457)
  t453 = extract<55:48>(v8457)
  t454 = extract<47:40>(v8457)
  t455 = extract<39:32>(v8457)
  t456 = extract<31:24>(v8457)
  t457 = extract<23:16>(v8457)
  t458 = extract<15:8>(v8457)
  t459 = extract<63:56>(v8415)
  t460 = extract<55:48>(v8415)
  t461 = extract<47:40>(v8415)
  t462 = extract<39:32>(v8415)
  t463 = extract<31:24>(v8415)
  t464 = extract<23:16>(v8415)
  t465 = extract<15:8>(v8415)
  t466 = extract<63:56>(v8449)
  t467 = extract<55:48>(v8449)
  t468 = extract<47:40>(v8449)
  t469 = extract<39:32>(v8449)
  t470 = extract<31:24>(v8449)
  t471 = extract<23:16>(v8449)
  t472 = extract<15:8>(v8449)
  t473 = extract<63:56>(v8596)
  t474 = extract<55:48>(v8596)
  t475 = extract<47:40>(v8596)
  t476 = extract<39:32>(v8596)
  t477 = extract<31:24>(v8596)
  t478 = extract<23:16>(v8596)
  t479 = extract<15:8>(v8596)
  t480 = extract<63:56>(v8561)
  t481 = extract<55:48>(v8561)
  t482 = extract<47:40>(v8561)
  t483 = extract<39:32>(v8561)
  t484 = extract<31:24>(v8561)
  t485 = extract<23:16>(v8561)
  t486 = extract<15:8>(v8561)
  t487 = (v8834 & v8819)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d182cc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a73556: mov rbp, rsp
    rbp = v2770;

    // 0x180a73560: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a7356c: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180a7357b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180a73583: lea rcx, [rax + 0x10]
    rcx = t1;

    // 0x180a73587: shr rax, 0x26
    rax = t2;

    // 0x180a73595: and rcx, r9
    rcx = t3;

    // 0x180a7359c: adc eax, 0
    rax = t4;

    // 0x180a7359f: shl rax, 0x26
    rax = t5;

    // 0x180a735a3: or rax, rcx
    rax = t6;

    // 0x180a735d1: sub rcx, rax
    rcx = t7;

    // 0x180a735d4: imul rcx, rdx
    rcx = v2915;

    // 0x180a7360d: mov rdx, r8
    rdx = v2805;

    // 0x180a73610: sub rdx, rax
    rdx = t8;

    // 0x180a73613: add rax, rcx
    rax = t9;

    // 0x180a73616: sub rdx, rcx
    rdx = t10;

    // 0x180a73620: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a7362f: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180a73638: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180a73644: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180a73649: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180a73655: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180a73664: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180a73673: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180a73686: lea rdi, [r13 + r9]
    rdi = v2829;

    // 0x180a7369b: mov r8, rax
    r8 = v3147;

    // 0x180a7369e: mov r11, rax
    r11 = v3147;

    // 0x180a736a8: mov rcx, r8
    rcx = v3162;

    // 0x180a736af: mov rax, r8
    rax = v3162;

    // 0x180a736c6: mov r10, r11
    r10 = v3153;

    // 0x180a736d0: mov rcx, r10
    rcx = v3209;

    // 0x180a736d7: mov r8, r10
    r8 = v3209;

    // 0x180a736f9: mov r9, r11
    r9 = v3153;

    // 0x180a7370a: mov rcx, r9
    rcx = v3282;

    // 0x180a73711: mov r10, r9
    r10 = v3282;

    // 0x180a7374c: mov r9, r11
    r9 = v3153;

    // 0x180a73756: mov rcx, r9
    rcx = v3365;

    // 0x180a7375d: mov r10, r9
    r10 = v3365;

    // 0x180a73792: mov r8, rcx
    r8 = v3432;

    // 0x180a737cd: sete r15b
    r15 = t11;

    // 0x180a73810: imul rax, rcx
    rax = v3651;

    // 0x180a73818: mov rdi, rbx
    rdi = v3657;

    // 0x180a7381b: mov r12, rsi
    r12 = v3078;

    // 0x180a7382d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2900;

    // 0x180a73831: imul r10, rsi
    r10 = v3679;

    // 0x180a73846: mov r15, qword ptr [rbp - 0x60]
    r15 = v3080;

    // 0x180a7384a: mov r10, r15
    r10 = v3726;

    // 0x180a73857: and r10, r9
    r10 = t12;

    // 0x180a7385a: lea rax, [r15 + 8]
    rax = t13;

    // 0x180a7385e: and rax, r9
    rax = t14;

    // 0x180a73861: mov r11, r15
    r11 = v3726;

    // 0x180a73864: shr r11, 0x26
    r11 = t15;

    // 0x180a7386b: mov r9, r10
    r9 = v3732;

    // 0x180a73872: mov r10d, r11d
    r10 = t16;

    // 0x180a73875: adc r10d, 0
    r10 = t17;

    // 0x180a73879: shl r10, 0x26
    r10 = t18;

    // 0x180a7387d: or r10, rax
    r10 = t19;

    // 0x180a73884: mov rax, r13
    rax = v3804;

    // 0x180a73887: sub rax, r10
    rax = t20;

    // 0x180a7388a: imul rax, rcx
    rax = v3808;

    // 0x180a7388e: sub rbx, r10
    rbx = t21;

    // 0x180a73891: add r10, rax
    r10 = t22;

    // 0x180a73894: sub rbx, rax
    rbx = t23;

    // 0x180a73897: imul rbx, rsi
    rbx = v3836;

    // 0x180a738a9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x180a738c1: imul r14, rcx
    r14 = v3871;

    // 0x180a738d1: imul rbx, rsi
    rbx = v3885;

    // 0x180a738e6: lea rax, [r15 + 0x10]
    rax = t24;

    // 0x180a738f4: and rax, r10
    rax = t25;

    // 0x180a738fa: mov r10d, r11d
    r10 = t26;

    // 0x180a738fd: adc r10d, 0
    r10 = t27;

    // 0x180a73901: shl r10, 0x26
    r10 = t28;

    // 0x180a73905: or r10, rax
    r10 = t29;

    // 0x180a73908: mov rax, r13
    rax = v3804;

    // 0x180a7390b: sub rax, r10
    rax = t30;

    // 0x180a7390e: imul rax, rcx
    rax = v3981;

    // 0x180a73912: mov r9, rcx
    r9 = v3644;

    // 0x180a73919: sub rbx, r10
    rbx = t31;

    // 0x180a7391c: add r10, rax
    r10 = t32;

    // 0x180a7391f: sub rbx, rax
    rbx = t33;

    // 0x180a73922: imul rbx, rsi
    rbx = v4013;

    // 0x180a73926: mov rax, qword ptr [rbx + r10]
    rax = v3848;

    // 0x180a73948: imul r14, rcx
    r14 = v4046;

    // 0x180a73959: mov rcx, r12
    rcx = v3661;

    // 0x180a73963: mov r14, rsi
    r14 = v3703;

    // 0x180a73966: imul rbx, rsi
    rbx = v4071;

    // 0x180a7397b: lea rax, [r15 + 0x18]
    rax = t34;

    // 0x180a73989: and rax, rsi
    rax = t35;

    // 0x180a73990: mov r12, r11
    r12 = v3750;

    // 0x180a73997: mov r10d, r12d
    r10 = t36;

    // 0x180a7399a: adc r10d, 0
    r10 = t37;

    // 0x180a7399e: shl r10, 0x26
    r10 = t38;

    // 0x180a739a2: or r10, rax
    r10 = t39;

    // 0x180a739a5: sub r13, r10
    r13 = t40;

    // 0x180a739a8: imul r13, r9
    r13 = v4193;

    // 0x180a739b0: sub rbx, r10
    rbx = t41;

    // 0x180a739b3: add r10, r13
    r10 = t42;

    // 0x180a739b6: sub rbx, r13
    rbx = t43;

    // 0x180a739b9: imul rbx, r14
    rbx = v4223;

    // 0x180a739bd: mov r13, r14
    r13 = v4108;

    // 0x180a739c0: mov rax, qword ptr [rbx + r10]
    rax = v4025;

    // 0x180a739e2: imul r14, r9
    r14 = v4258;

    // 0x180a739e6: mov r11, r9
    r11 = v3993;

    // 0x180a739f5: imul rbx, r13
    rbx = v4274;

    // 0x180a739f9: mov rcx, r13
    rcx = v4235;

    // 0x180a739ff: lea rbx, [r15 + 0x20]
    rbx = t44;

    // 0x180a73a03: and rbx, rsi
    rbx = t45;

    // 0x180a73a0a: mov r14d, r12d
    r14 = t46;

    // 0x180a73a0d: adc r14d, 0
    r14 = t47;

    // 0x180a73a1f: shl r14, 0x26
    r14 = t48;

    // 0x180a73a23: or r14, rbx
    r14 = t49;

    // 0x180a73a2a: sub r10, r14
    r10 = t50;

    // 0x180a73a2d: imul r10, r9
    r10 = v4370;

    // 0x180a73a31: add r10, r14
    r10 = t51;

    // 0x180a73a41: mov rax, r8
    rax = v3440;

    // 0x180a73a44: mov r9, r8
    r9 = v3440;

    // 0x180a73a5f: mov rbx, r12
    rbx = v4432;

    // 0x180a73a62: sub rbx, r10
    rbx = t52;

    // 0x180a73a65: imul rbx, rcx
    rbx = v4436;

    // 0x180a73a69: mov r8, qword ptr [rbp - 0x28]
    r8 = v3132;

    // 0x180a73ae2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3661;

    // 0x180a73ae6: mov rax, rsi
    rax = v4655;

    // 0x180a73ae9: sub rax, r10
    rax = t53;

    // 0x180a73aec: add rax, r13
    rax = t54;

    // 0x180a73af9: imul r15, rcx
    r15 = v4424;

    // 0x180a73b0a: sub rax, rbx
    rax = t55;

    // 0x180a73b0d: add rcx, rax
    rcx = t56;

    // 0x180a73b10: add rbx, r10
    rbx = t57;

    // 0x180a73b13: mov r14, qword ptr [rbp - 0x58]
    r14 = v2985;

    // 0x180a73b1b: mov rdi, qword ptr [rcx + rbx]
    rdi = v4237;

    // 0x180a73b30: mov r13, qword ptr [rbp - 0x30]
    r13 = v2818;

    // 0x180a73b4c: imul rdx, r11
    rdx = v4773;

    // 0x180a73b5d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2900;

    // 0x180a73b61: imul rcx, rsi
    rcx = v4798;

    // 0x180a73b7a: mov rax, rbx
    rax = v4849;

    // 0x180a73b7d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3080;

    // 0x180a73b81: sub rax, rdx
    rax = t58;

    // 0x180a73b84: imul rax, r11
    rax = v4855;

    // 0x180a73b88: mov rcx, r12
    rcx = v4432;

    // 0x180a73b8b: sub rcx, rdx
    rcx = t59;

    // 0x180a73b8e: sub rcx, rax
    rcx = t60;

    // 0x180a73b91: add rax, rdx
    rax = t61;

    // 0x180a73b94: imul rcx, rsi
    rcx = v4877;

    // 0x180a73b98: mov r11, rsi
    r11 = v4822;

    // 0x180a73b9f: lea rax, [rdx + 0x40]
    rax = t62;

    // 0x180a73bad: and rax, rcx
    rax = t63;

    // 0x180a73bb0: mov r9, qword ptr [rbp - 0x48]
    r9 = v3732;

    // 0x180a73bb7: mov r15, qword ptr [rbp - 0x18]
    r15 = v3750;

    // 0x180a73bbb: adc r15d, 0
    r15 = t64;

    // 0x180a73bbf: shl r15, 0x26
    r15 = t65;

    // 0x180a73bc3: or r15, rax
    r15 = t66;

    // 0x180a73bc6: sub rbx, r15
    rbx = t67;

    // 0x180a73c24: imul rbx, r10
    rbx = v4947;

    // 0x180a73c28: add rbx, r15
    rbx = t68;

    // 0x180a73c35: mov rdi, r13
    rdi = v4754;

    // 0x180a73c3b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x180a73c42: lea rcx, [rax + rsi]
    rcx = t69;

    // 0x180a73c46: neg rcx
    rcx = t70;

    // 0x180a73c49: add rcx, rbp
    rcx = t71;

    // 0x180a73c4c: add rcx, -0x38
    rcx = t72;

    // 0x180a73c5a: add rdx, rcx
    rdx = t73;

    // 0x180a73c5d: mov rcx, rsi
    rcx = v5132;

    // 0x180a73c60: sub rcx, rbx
    rcx = t74;

    // 0x180a73c63: add rcx, rax
    rcx = t75;

    // 0x180a73c66: mov r13, qword ptr [rbp - 0x78]
    r13 = v4682;

    // 0x180a73c6a: imul rdx, r13
    rdx = v5162;

    // 0x180a73c78: add rax, rdx
    rax = t76;

    // 0x180a73c7b: sub r12, rbx
    r12 = t77;

    // 0x180a73c7e: imul r12, r11
    r12 = v5204;

    // 0x180a73c82: sub rcx, r12
    rcx = t78;

    // 0x180a73c85: add rax, rcx
    rax = t79;

    // 0x180a73c88: add r12, rbx
    r12 = t80;

    // 0x180a73c8f: mov rax, qword ptr [rax + r12]
    rax = v4739;

    // 0x180a73ca7: mov rdx, rdi
    rdx = v5123;

    // 0x180a73cb7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3440;

    // 0x180a73cbf: imul rcx, r10
    rcx = v5280;

    // 0x180a73cc3: mov r14, qword ptr [rbp - 0x20]
    r14 = v3663;

    // 0x180a73ccd: mov r12, qword ptr [rbp - 0x80]
    r12 = v3661;

    // 0x180a73cd7: mov rsi, r11
    rsi = v4897;

    // 0x180a73cda: imul rax, r11
    rax = v5296;

    // 0x180a73ce1: mov rax, qword ptr [rbp - 0x60]
    rax = v3080;

    // 0x180a73ce5: add rax, 0x48
    rax = t81;

    // 0x180a73cf3: and rax, rcx
    rax = t82;

    // 0x180a73cf9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3750;

    // 0x180a73cfd: adc edi, 0
    rdi = t83;

    // 0x180a73d00: shl rdi, 0x26
    rdi = t84;

    // 0x180a73d04: or rdi, rax
    rdi = t85;

    // 0x180a73d0b: mov rax, rcx
    rax = v5388;

    // 0x180a73d0e: sub rax, rdi
    rax = t86;

    // 0x180a73d11: imul rax, r10
    rax = v5392;

    // 0x180a73d15: add rax, rdi
    rax = t87;

    // 0x180a73d1c: sub r11, rax
    r11 = t88;

    // 0x180a73d1f: imul r11, rsi
    r11 = v5414;

    // 0x180a73d23: mov r9, rsi
    r9 = v5322;

    // 0x180a73d26: add r11, rax
    r11 = t89;

    // 0x180a73d29: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4739;

    // 0x180a73d30: sub rcx, rbx
    rcx = v5388;

    // 0x180a73d33: imul rcx, r13
    rcx = v5438;

    // 0x180a73d37: sub rbx, r11
    rbx = t90;

    // 0x180a73d3a: add rbx, rcx
    rbx = t91;

    // 0x180a73d5a: imul r8, r10
    r8 = v5485;

    // 0x180a73d74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5244;

    // 0x180a73d7b: mov r8, r10
    r8 = v5531;

    // 0x180a73d7e: xor r8, rsi
    r8 = v5529;

    // 0x180a73d85: mov rcx, r8
    rcx = v5542;

    // 0x180a73d8c: mov rdx, r8
    rdx = v5542;

    // 0x180a73d96: imul rax, r9
    rax = v5505;

    // 0x180a73dae: mov rsi, r10
    rsi = v5531;

    // 0x180a73db1: mov r9, r10
    r9 = v5531;

    // 0x180a73db4: xor rsi, rax
    rsi = v5594;

    // 0x180a73dbb: mov rcx, rsi
    rcx = v5607;

    // 0x180a73dc2: mov r10, rsi
    r10 = v5607;

    // 0x180a73deb: mov r13, qword ptr [rbp - 0x70]
    r13 = v4264;

    // 0x180a73def: imul r12, r13
    r12 = v5655;

    // 0x180a73e10: mov rsi, r9
    rsi = v5598;

    // 0x180a73e13: xor rsi, rax
    rsi = v5682;

    // 0x180a73e1a: mov rcx, rsi
    rcx = v5693;

    // 0x180a73e21: mov r8, rsi
    r8 = v5693;

    // 0x180a73e5e: mov rsi, r9
    rsi = v5598;

    // 0x180a73e61: mov r15, r9
    r15 = v5598;

    // 0x180a73e64: xor rsi, rax
    rsi = v5765;

    // 0x180a73e6b: mov rcx, rsi
    rcx = v5778;

    // 0x180a73e72: mov r9, rsi
    r9 = v5778;

    // 0x180a73e79: shr r9, cl
    r9 = v5793;

    // 0x180a73e95: mov r11, qword ptr [rbx + r11]
    r11 = v5598;

    // 0x180a73eb6: mov rsi, r15
    rsi = v5769;

    // 0x180a73eb9: xor rsi, rax
    rsi = v5866;

    // 0x180a73ec0: mov rcx, rsi
    rcx = v5877;

    // 0x180a73ec7: mov r9, rsi
    r9 = v5877;

    // 0x180a73ee9: mov rbx, r9
    rbx = v5930;

    // 0x180a73efa: mov rax, qword ptr [rbp - 0x50]
    rax = v3052;

    // 0x180a73efe: mov r10, rax
    r10 = v5952;

    // 0x180a73f01: xor r10, r9
    r10 = t92;

    // 0x180a73f04: imul r10, r9
    r10 = t93;

    // 0x180a73f08: mov rcx, r10
    rcx = v5963;

    // 0x180a73f0b: shr rcx, 0x3c
    rcx = t94;

    // 0x180a73f0f: mov rdi, r10
    rdi = v5963;

    // 0x180a73f12: shr rdi, 0x20
    rdi = t95;

    // 0x180a73f16: shr rdi, cl
    rdi = t96;

    // 0x180a73f23: mov r11, rax
    r11 = v5952;

    // 0x180a73f26: mov r15, rax
    r15 = v5952;

    // 0x180a73f29: xor r11, rsi
    r11 = t97;

    // 0x180a73f2c: imul r11, rsi
    r11 = t98;

    // 0x180a73f30: mov rcx, r11
    rcx = v6005;

    // 0x180a73f33: shr rcx, 0x3c
    rcx = t99;

    // 0x180a73f37: mov rax, r11
    rax = v6005;

    // 0x180a73f3a: shr rax, 0x20
    rax = t100;

    // 0x180a73f3e: shr rax, cl
    rax = t101;

    // 0x180a73f41: xor rdi, r10
    rdi = t102;

    // 0x180a73f44: imul rdi, r9
    rdi = t103;

    // 0x180a73f48: xor rax, r11
    rax = t104;

    // 0x180a73f4b: imul rax, rsi
    rax = t105;

    // 0x180a73f4f: xor rdi, rax
    rdi = t106;

    // 0x180a73f5c: xor r10, rdi
    r10 = t107;

    // 0x180a73f69: mov rdi, r15
    rdi = v5996;

    // 0x180a73f6c: xor rdi, rsi
    rdi = t108;

    // 0x180a73f6f: imul rdi, rsi
    rdi = t109;

    // 0x180a73f73: mov rcx, rdi
    rcx = v6083;

    // 0x180a73f76: shr rcx, 0x3c
    rcx = t110;

    // 0x180a73f7a: mov r9, rdi
    r9 = v6083;

    // 0x180a73f7d: shr r9, 0x20
    r9 = t111;

    // 0x180a73f81: shr r9, cl
    r9 = t112;

    // 0x180a73f84: xor r9, rdi
    r9 = t113;

    // 0x180a73f87: imul r9, rsi
    r9 = t114;

    // 0x180a73f8b: xor r9, rax
    r9 = t115;

    // 0x180a73f98: xor rdi, r9
    rdi = t116;

    // 0x180a73fa5: mov r9, r15
    r9 = v5996;

    // 0x180a73fa8: xor r9, rsi
    r9 = t117;

    // 0x180a73fab: imul r9, rsi
    r9 = t118;

    // 0x180a73faf: mov rcx, r9
    rcx = v6150;

    // 0x180a73fb2: shr rcx, 0x3c
    rcx = t119;

    // 0x180a73fb6: mov r11, r9
    r11 = v6150;

    // 0x180a73fb9: shr r11, 0x20
    r11 = t120;

    // 0x180a73fbd: shr r11, cl
    r11 = t121;

    // 0x180a73fc0: or rdi, r10
    rdi = t122;

    // 0x180a73fc3: xor r11, r9
    r11 = t123;

    // 0x180a73fc6: imul r11, rsi
    r11 = t124;

    // 0x180a73fca: xor r11, rax
    r11 = t125;

    // 0x180a73fd7: xor rcx, r11
    rcx = t126;

    // 0x180a73ff8: mov r8, r13
    r8 = v5657;

    // 0x180a73ffb: imul r8, rsi
    r8 = v6247;

    // 0x180a74013: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x180a74017: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2900;

    // 0x180a74021: sub r8, r11
    r8 = v6251;

    // 0x180a74031: imul rbx, rdx
    rbx = v6309;

    // 0x180a74035: or rcx, rdi
    rcx = t127;

    // 0x180a7403d: sete cl
    rcx = t128;

    // 0x180a74040: and ecx, esi
    rcx = t129;

    // 0x180a74042: mov r10, rcx
    r10 = v6333;

    // 0x180a74053: mov rsi, r15
    rsi = v5996;

    // 0x180a74056: xor rsi, rdx
    rsi = t130;

    // 0x180a74059: imul rsi, rdx
    rsi = t131;

    // 0x180a7405d: mov rcx, rsi
    rcx = v6364;

    // 0x180a74060: shr rcx, 0x3c
    rcx = t132;

    // 0x180a74064: mov rdi, rsi
    rdi = v6364;

    // 0x180a74067: shr rdi, 0x20
    rdi = t133;

    // 0x180a7406b: shr rdi, cl
    rdi = t134;

    // 0x180a7406e: xor rdi, rsi
    rdi = t135;

    // 0x180a74071: imul rdi, rdx
    rdi = t136;

    // 0x180a74075: xor rdi, rax
    rdi = t137;

    // 0x180a74078: add rdi, r8
    rdi = t138;

    // 0x180a7407b: sub rdi, rbx
    rdi = t139;

    // 0x180a74088: mov r14, qword ptr [rbp - 0x28]
    r14 = v3132;

    // 0x180a7408c: mov r15, r14
    r15 = v6429;

    // 0x180a7408f: xor r15, rax
    r15 = v6427;

    // 0x180a74096: mov rcx, r15
    rcx = v6440;

    // 0x180a7409d: mov rsi, r15
    rsi = v6440;

    // 0x180a740b1: add r9, rdi
    r9 = t140;

    // 0x180a740c5: mov rdi, r14
    rdi = v6429;

    // 0x180a740c8: xor rdi, rax
    rdi = v6490;

    // 0x180a740cf: mov rcx, rdi
    rcx = v6501;

    // 0x180a740d6: mov r15, rdi
    r15 = v6501;

    // 0x180a740f4: mov rdx, r14
    rdx = v6429;

    // 0x180a740f7: xor rdx, rdi
    rdx = v6548;

    // 0x180a740fe: mov rcx, rdx
    rcx = v6559;

    // 0x180a74105: mov rax, rdx
    rax = v6559;

    // 0x180a74123: imul r9, r10
    r9 = t141;

    // 0x180a7414a: xor r14, r10
    r14 = v6648;

    // 0x180a74151: mov rax, r14
    rax = v6657;

    // 0x180a74158: mov rdi, r14
    rdi = v6657;

    // 0x180a7418b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2985;

    // 0x180a74195: sub r8, r9
    r8 = t142;

    // 0x180a741a2: add rax, r8
    rax = t143;

    // 0x180a741ad: sub r8, rax
    r8 = v6750;

    // 0x180a741ba: add rdx, r8
    rdx = t144;

    // 0x180a741c4: add r12, r11
    r12 = v6801;

    // 0x180a741ca: add r12, r9
    r12 = t145;

    // 0x180a741cd: add r12, rax
    r12 = v6825;

    // 0x180a741da: add r10, r12
    r10 = t146;

    // 0x180a741dd: mov rax, qword ptr [rbp - 0x78]
    rax = v4682;

    // 0x180a741eb: mov r11, rax
    r11 = v6860;

    // 0x180a741ee: add r10, rdx
    r10 = v6843;

    // 0x180a74213: mov rax, qword ptr [rbp - 0x88]
    rax = v3631;

    // 0x180a74224: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6229;

    // 0x180a74228: or r14, rsi
    r14 = v6919;

    // 0x180a74239: sub rax, r8
    rax = v6932;

    // 0x180a74246: mov r9, qword ptr [rbp - 0x50]
    r9 = v3052;

    // 0x180a7424a: imul rdi, r9
    rdi = t147;

    // 0x180a7424e: add r9, rax
    r9 = t148;

    // 0x180a74251: add rdi, rax
    rdi = t149;

    // 0x180a74254: mov rax, qword ptr [rbp - 0x10]
    rax = v6333;

    // 0x180a74258: mov r12, qword ptr [rbp - 0x20]
    r12 = v6281;

    // 0x180a7425c: or rax, r12
    rax = t150;

    // 0x180a74263: imul r9, rax
    r9 = t151;

    // 0x180a74267: sub rdi, r9
    rdi = t152;

    // 0x180a7426a: add r9, r8
    r9 = v6988;

    // 0x180a74277: add r8, r9
    r8 = t153;

    // 0x180a7427a: mov r9, r11
    r9 = v6866;

    // 0x180a7427d: mov rdx, r11
    rdx = v6866;

    // 0x180a74280: or r9, r15
    r9 = v6735;

    // 0x180a74287: add r8, rdi
    r8 = v7010;

    // 0x180a7428a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3065;

    // 0x180a74291: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4739;

    // 0x180a74298: sub rax, rbx
    rax = v7041;

    // 0x180a742a0: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x180a742b2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6635;

    // 0x180a742b8: or rcx, qword ptr [rbp - 0xe0]
    rcx = v2944;

    // 0x180a742bf: or rcx, rdx
    rcx = v7102;

    // 0x180a742c6: mov r15, rdx
    r15 = v7020;

    // 0x180a742c9: imul rax, rcx
    rax = v7045;

    // 0x180a742cd: add rax, rbx
    rax = v7129;

    // 0x180a742de: mov rax, qword ptr [rbp - 0xd0]
    rax = v3153;

    // 0x180a742e9: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2792;

    // 0x180a742f0: sub rcx, rbx
    rcx = t154;

    // 0x180a742f3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4264;

    // 0x180a742f7: imul rcx, rdx
    rcx = v7162;

    // 0x180a742fb: add rbx, rcx
    rbx = t155;

    // 0x180a742fe: sub rax, rbx
    rax = t156;

    // 0x180a7430f: mov r13, qword ptr [rbp - 0x30]
    r13 = v2818;

    // 0x180a74316: sub rdi, rbx
    rdi = t157;

    // 0x180a74319: sub rdi, rax
    rdi = v7207;

    // 0x180a74326: add r8, rdi
    r8 = t158;

    // 0x180a74336: sub r10, rbx
    r10 = t159;

    // 0x180a74339: lea rdi, [rbx + rax]
    rdi = v7176;

    // 0x180a7433d: add rcx, rax
    rcx = v7172;

    // 0x180a74340: sub r10, rax
    r10 = v7242;

    // 0x180a74343: imul r8, r12
    r8 = v7225;

    // 0x180a74347: add rdi, r8
    rdi = t160;

    // 0x180a7434a: add rcx, r8
    rcx = t161;

    // 0x180a7434d: sub r10, r8
    r10 = t162;

    // 0x180a74350: neg rcx
    rcx = t163;

    // 0x180a74353: mov r8, rcx
    r8 = v7296;

    // 0x180a74356: mov r12, qword ptr [rbp - 0x10]
    r12 = v6333;

    // 0x180a7435a: imul r8, r12
    r8 = t164;

    // 0x180a7435e: sub r10, r8
    r10 = t165;

    // 0x180a7436b: add rbx, r10
    rbx = t166;

    // 0x180a7436e: add rdi, r8
    rdi = t167;

    // 0x180a74371: sub rcx, r8
    rcx = t168;

    // 0x180a74374: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6735;

    // 0x180a7437c: add rdi, rbx
    rdi = v7330;

    // 0x180a7437f: sub rcx, rbx
    rcx = v7338;

    // 0x180a74386: add rcx, rdi
    rcx = v7352;

    // 0x180a7438d: or r9, qword ptr [rbp - 0x50]
    r9 = v6970;

    // 0x180a74391: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3093;

    // 0x180a743b8: add rax, rcx
    rax = v7406;

    // 0x180a743bb: imul rax, r9
    rax = t169;

    // 0x180a743bf: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3080;

    // 0x180a743c3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2805;

    // 0x180a743ca: sub rcx, rdi
    rcx = t170;

    // 0x180a743cd: or r9, rdx
    r9 = t171;

    // 0x180a743d0: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6229;

    // 0x180a743d4: or r9, rbx
    r9 = v7440;

    // 0x180a743d7: imul r9, rcx
    r9 = t172;

    // 0x180a743e3: add r9, rdi
    r9 = t173;

    // 0x180a743e6: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3106;

    // 0x180a743ed: sub rdi, r10
    rdi = t174;

    // 0x180a743f6: or rcx, r12
    rcx = v7306;

    // 0x180a743f9: imul rcx, rdi
    rcx = t175;

    // 0x180a743fd: add r10, rcx
    r10 = t176;

    // 0x180a74400: sub rdi, rcx
    rdi = t177;

    // 0x180a74403: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5244;

    // 0x180a7440a: sub rcx, r10
    rcx = t178;

    // 0x180a74411: add r10, rcx
    r10 = v7509;

    // 0x180a74414: sub rdi, rcx
    rdi = v7517;

    // 0x180a7441b: add rdi, r10
    rdi = v7539;

    // 0x180a74441: add rdi, rcx
    rdi = v7580;

    // 0x180a74444: add rax, rdi
    rax = t179;

    // 0x180a74455: mov rax, qword ptr [rbp - 0x100]
    rax = v3119;

    // 0x180a7445c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5842;

    // 0x180a74463: sub rax, rcx
    rax = v7628;

    // 0x180a7446b: add rax, rcx
    rax = v7630;

    // 0x180a74483: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3631;

    // 0x180a744aa: mov r14, r15
    r14 = v7127;

    // 0x180a744c5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3035;

    // 0x180a744e2: mov r13, rbx
    r13 = v7447;

    // 0x180a744eb: mov r9, qword ptr [rbp - 0x78]
    r9 = v4682;

    // 0x180a74524: mov rax, rsi
    rax = v7755;

    // 0x180a74553: mov rdi, rdx
    rdi = v7857;

    // 0x180a74601: mov r8, qword ptr [rbp - 0x70]
    r8 = v4264;

    // 0x180a74605: imul r9, r8
    r9 = v8205;

    // 0x180a74613: imul r8, rax
    r8 = v8219;

    // 0x180a74629: sub r8, rax
    r8 = v8221;

    // 0x180a74639: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8243;

    // 0x180a7464e: imul rsi, qword ptr [rbp - 0x10]
    rsi = t180;

    // 0x180a74653: sub r8, rsi
    r8 = t181;

    // 0x180a74660: add rdi, r8
    rdi = t182;

    // 0x180a74668: sub r8, rdi
    r8 = v8277;

    // 0x180a7466b: add r8, rdx
    r8 = t183;

    // 0x180a74672: mov rdx, r9
    rdx = v8215;

    // 0x180a74679: add rdx, rax
    rdx = v8321;

    // 0x180a7467f: add rdx, rsi
    rdx = t184;

    // 0x180a74682: add rdx, rdi
    rdx = v8345;

    // 0x180a74685: add rdx, r8
    rdx = v8353;

    // 0x180a74688: add rdx, qword ptr [rbp - 0xb8]
    rdx = t185;

    // 0x180a74699: add rax, rdx
    rax = t186;

    // 0x180a7469c: mov r12, r11
    r12 = v7067;

    // 0x180a746a6: pop rbp
    rbp = v2057;

    // 0x1803c371f: mov rsp, r12
    rsp = v8387;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7033;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7133;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7372;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7559;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7471;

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
    rax = v7644;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8429;

    // 0x180198970: mov r8, rcx
    r8 = v8429;

    // 0x180198973: imul r8, rax
    r8 = t187;

    // 0x180198977: mov r14, r8
    r14 = v8567;

    // 0x18019897a: shr r14, 0x20
    r14 = t188;

    // 0x18019897e: mov rcx, r8
    rcx = v8567;

    // 0x180198981: shr rcx, 0x3c
    rcx = t189;

    // 0x180198985: shr r14, cl
    r14 = t190;

    // 0x180198988: mov rsi, rdx
    rsi = v8431;

    // 0x18019898b: xor r14, r8
    r14 = t191;

    // 0x18019898e: imul r14, rax
    r14 = t192;

    // 0x180198992: xor r14, rdi
    r14 = t193;

    // 0x18019899f: imul rax, r14
    rax = t194;

    // 0x1801989aa: neg rax
    rax = t195;

    // 0x1801989bb: imul rax, r14
    rax = t196;

    // 0x1801989c6: neg rax
    rax = t197;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t198;

    // 0x1801989e2: neg rax
    rax = t199;

    // 0x1801989f3: imul rax, r14
    rax = t200;

    // 0x180198a01: xor r8, rdi
    r8 = t201;

    // 0x180198a04: xor r8, rax
    r8 = t202;

    // 0x180198a11: imul rax, r14
    rax = t203;

    // 0x180198a1c: sub r9, rax
    r9 = t204;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v8668;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8632;

    // 0x18000fb89: mov rdx, r8
    rdx = v8685;

    // 0x18000fb8c: imul rdx, rax
    rdx = t205;

    // 0x18000fb90: mov r10, rdx
    r10 = v8764;

    // 0x18000fb93: shr r10, 0x20
    r10 = t206;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8764;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t207;

    // 0x18000fb9e: shr r10, cl
    r10 = t208;

    // 0x18000fba1: xor r10, rdx
    r10 = t209;

    // 0x18000fba4: imul r10, rax
    r10 = t210;

    // 0x18000fba8: xor r10, r8
    r10 = t211;

    // 0x18000fbb5: imul rax, r10
    rax = t212;

    // 0x18000fbc3: xor rcx, rax
    rcx = t213;

    // 0x18000fbd0: imul rax, r10
    rax = t214;

    // 0x18000fbde: xor r8, rax
    r8 = t215;

    // 0x18000fbeb: imul rax, r10
    rax = t216;

    // 0x18000fbf9: xor rsi, rax
    rsi = t217;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8819;

    // 0x18000fc04: mov rax, r10
    rax = v8856;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee7f = t225;
    *(uint8_t*)0x7fff001fee7e = t226;
    *(uint8_t*)0x7fff001fee7d = t227;
    *(uint8_t*)0x7fff001fee7c = t228;
    *(uint8_t*)0x7fff001fee7b = t229;
    *(uint8_t*)0x7fff001fee7a = t230;
    *(uint8_t*)0x7fff001fee79 = t231;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001feebf = t239;
    *(uint8_t*)0x7fff001feebe = t240;
    *(uint8_t*)0x7fff001feebd = t241;
    *(uint8_t*)0x7fff001feebc = t242;
    *(uint8_t*)0x7fff001feebb = t243;
    *(uint8_t*)0x7fff001feeba = t244;
    *(uint8_t*)0x7fff001feeb9 = t245;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t246;
    *(uint8_t*)0x7fff001feec6 = t247;
    *(uint8_t*)0x7fff001feec5 = t248;
    *(uint8_t*)0x7fff001feec4 = t249;
    *(uint8_t*)0x7fff001feec3 = t250;
    *(uint8_t*)0x7fff001feec2 = t251;
    *(uint8_t*)0x7fff001feec1 = t252;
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
    *(uint8_t*)0x7fff001feee7 = t253;
    *(uint8_t*)0x7fff001feee6 = t254;
    *(uint8_t*)0x7fff001feee5 = t255;
    *(uint8_t*)0x7fff001feee4 = t256;
    *(uint8_t*)0x7fff001feee3 = t257;
    *(uint8_t*)0x7fff001feee2 = t258;
    *(uint8_t*)0x7fff001feee1 = t259;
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
    *(uint8_t*)0x7fff001feeff = t260;
    *(uint8_t*)0x7fff001feefe = t261;
    *(uint8_t*)0x7fff001feefd = t262;
    *(uint8_t*)0x7fff001feefc = t263;
    *(uint8_t*)0x7fff001feefb = t264;
    *(uint8_t*)0x7fff001feefa = t265;
    *(uint8_t*)0x7fff001feef9 = t266;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t267;
    *(uint8_t*)0x7fff001fef0e = t268;
    *(uint8_t*)0x7fff001fef0d = t269;
    *(uint8_t*)0x7fff001fef0c = t270;
    *(uint8_t*)0x7fff001fef0b = t271;
    *(uint8_t*)0x7fff001fef0a = t272;
    *(uint8_t*)0x7fff001fef09 = t273;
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
    *(uint8_t*)0x7fff001fef37 = t274;
    *(uint8_t*)0x7fff001fef36 = t275;
    *(uint8_t*)0x7fff001fef35 = t276;
    *(uint8_t*)0x7fff001fef34 = t277;
    *(uint8_t*)0x7fff001fef33 = t278;
    *(uint8_t*)0x7fff001fef32 = t279;
    *(uint8_t*)0x7fff001fef31 = t280;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef7f = t288;
    *(uint8_t*)0x7fff001fef7e = t289;
    *(uint8_t*)0x7fff001fef7d = t290;
    *(uint8_t*)0x7fff001fef7c = t291;
    *(uint8_t*)0x7fff001fef7b = t292;
    *(uint8_t*)0x7fff001fef7a = t293;
    *(uint8_t*)0x7fff001fef79 = t294;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t295;
    *(uint8_t*)0x7fff001fefbe = t296;
    *(uint8_t*)0x7fff001fefbd = t297;
    *(uint8_t*)0x7fff001fefbc = t298;
    *(uint8_t*)0x7fff001fefbb = t299;
    *(uint8_t*)0x7fff001fefba = t300;
    *(uint8_t*)0x7fff001fefb9 = t301;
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

    // 0x180403737: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d182dd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d182ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a73555: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a73565: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t302;
    *(uint8_t*)0x7fff001fed4e = t303;
    *(uint8_t*)0x7fff001fed4d = t304;
    *(uint8_t*)0x7fff001fed4c = t305;
    *(uint8_t*)0x7fff001fed4b = t306;
    *(uint8_t*)0x7fff001fed4a = t307;
    *(uint8_t*)0x7fff001fed49 = t308;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180a73574: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t309;
    *(uint8_t*)0x7fff001fed8e = t310;
    *(uint8_t*)0x7fff001fed8d = t311;
    *(uint8_t*)0x7fff001fed8c = t312;
    *(uint8_t*)0x7fff001fed8b = t313;
    *(uint8_t*)0x7fff001fed8a = t314;
    *(uint8_t*)0x7fff001fed89 = t315;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x180a73598: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t316;

    // 0x180a7359c: adc eax, 0
    *(bytes<0>*)<sym> = t317;

    // 0x180a735b0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3a0b239a9e62eb1;

    // 0x180a735b3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a735c3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3a0b239a9e62eb2;

    // 0x180a735c9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x180a735e4: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe5f88f7a7d0ce65f;

    // 0x180a735eb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2944;

    // 0x180a735fe: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe5f88f7a7d0ce660;

    // 0x180a73601: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x3b;
    *(uint8_t*)0x7fff001fee06 = 0x93;
    *(uint8_t*)0x7fff001fee05 = 0x48;
    *(uint8_t*)0x7fff001fee04 = 0x4b;
    *(uint8_t*)0x7fff001fee03 = 0x2f;
    *(uint8_t*)0x7fff001fee02 = 0x5a;
    *(uint8_t*)0x7fff001fee01 = 0x74;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x180a73609: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2985;

    // 0x180a73619: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180a73624: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xd6;
    *(uint8_t*)0x7fff001fed86 = 0xb3;
    *(uint8_t*)0x7fff001fed85 = 0xd9;
    *(uint8_t*)0x7fff001fed84 = 0xc4;
    *(uint8_t*)0x7fff001fed83 = 0x12;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0xfc;
    *(uint64_t*)0x7fff001fed80 = v3035;

    // 0x180a73634: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t318;
    *(uint8_t*)0x7fff001fede6 = t319;
    *(uint8_t*)0x7fff001fede5 = t320;
    *(uint8_t*)0x7fff001fede4 = t321;
    *(uint8_t*)0x7fff001fede3 = t322;
    *(uint8_t*)0x7fff001fede2 = t323;
    *(uint8_t*)0x7fff001fede1 = t324;
    *(uint64_t*)0x7fff001fede0 = v3052;

    // 0x180a7363d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v3065;

    // 0x180a73651: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v3080;

    // 0x180a7365d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3093;

    // 0x180a7366c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v3106;

    // 0x180a7367b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3119;

    // 0x180a7368b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3132;

    // 0x180a736fc: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3153;

    // 0x180a737b6: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x180a737c2: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a73802: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3631;

    // 0x180a73842: mov dword ptr [rax + r9], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180a73868: cmp rax, r10
    *(bytes<0>*)<sym> = t346;

    // 0x180a7386e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t347;
    *(uint8_t*)0x7fff001fedee = t348;
    *(uint8_t*)0x7fff001feded = t349;
    *(uint8_t*)0x7fff001fedec = t350;
    *(uint8_t*)0x7fff001fedeb = t351;
    *(uint8_t*)0x7fff001fedea = t352;
    *(uint8_t*)0x7fff001fede9 = t353;
    *(uint64_t*)0x7fff001fede8 = v3732;

    // 0x180a73872: mov r10d, r11d
    *(bytes<0>*)<sym> = t354;

    // 0x180a73875: adc r10d, 0
    *(bytes<0>*)<sym> = t355;

    // 0x180a738e2: mov qword ptr [rbx + r10], rax
    *(uint64_t*)0x7fff001fedf0 = v3848;

    // 0x180a738f7: cmp rax, r9
    *(bytes<0>*)<sym> = t356;

    // 0x180a738fa: mov r10d, r11d
    *(bytes<0>*)<sym> = t354;

    // 0x180a738fd: adc r10d, 0
    *(bytes<0>*)<sym> = t357;

    // 0x180a7394f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3663;

    // 0x180a7395c: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3661;

    // 0x180a73977: mov qword ptr [rbx + r10], rax
    *(uint64_t*)0x7fff001fedf0 = v4025;

    // 0x180a7398c: cmp rax, 0x18
    *(bytes<0>*)<sym> = t358;

    // 0x180a73993: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t359;
    *(uint8_t*)0x7fff001fee1e = t360;
    *(uint8_t*)0x7fff001fee1d = t361;
    *(uint8_t*)0x7fff001fee1c = t362;
    *(uint8_t*)0x7fff001fee1b = t363;
    *(uint8_t*)0x7fff001fee1a = t364;
    *(uint8_t*)0x7fff001fee19 = t365;
    *(uint64_t*)0x7fff001fee18 = v3750;

    // 0x180a73997: mov r10d, r12d
    *(bytes<0>*)<sym> = t366;

    // 0x180a7399a: adc r10d, 0
    *(bytes<0>*)<sym> = t367;

    // 0x180a73a06: cmp rbx, 0x20
    *(bytes<0>*)<sym> = t368;

    // 0x180a73a0a: mov r14d, r12d
    *(bytes<0>*)<sym> = t366;

    // 0x180a73a0d: adc r14d, 0
    *(bytes<0>*)<sym> = t369;

    // 0x180a73a1b: mov qword ptr [r15 + r10], rax
    *(uint64_t*)0x7fff001fedf0 = v4237;

    // 0x180a73a47: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3440;

    // 0x180a73a8a: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a73a9b: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a73ab6: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a73af5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4682;

    // 0x180a73b1f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4739;

    // 0x180a73b48: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4264;

    // 0x180a73b72: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fedf0 = v4739;

    // 0x180a73bb4: cmp rax, r9
    *(bytes<0>*)<sym> = t370;

    // 0x180a73bbb: adc r15d, 0
    *(bytes<0>*)<sym> = t371;

    // 0x180a73be6: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a73bed: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a73c93: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5244;

    // 0x180a73cf6: cmp rax, r9
    *(bytes<0>*)<sym> = t372;

    // 0x180a73cfd: adc edi, 0
    *(bytes<0>*)<sym> = t373;

    // 0x180a73e00: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xefc1461ade050f1f;

    // 0x180a73e35: mov qword ptr [rcx + r15], r9
    *(uint64_t*)0x7fff001fedf0 = v5598;

    // 0x180a73e4d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3f7c2070d782676d;

    // 0x180a73e92: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4bc72cadb15f04aa;

    // 0x180a73e99: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5842;

    // 0x180a73ea6: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180a73edb: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5842;

    // 0x180a73eec: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x43;
    *(uint8_t*)0x7fff001fedce = 0x28;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0x87;
    *(uint8_t*)0x7fff001fedcb = 0x1b;
    *(uint8_t*)0x7fff001fedca = 0xa6;
    *(uint8_t*)0x7fff001fedc9 = 0xd7;
    *(uint64_t*)0x7fff001fedc8 = v5930;

    // 0x180a73fe1: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180a73fea: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6229;

    // 0x180a7401d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6281;

    // 0x180a74040: and ecx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x180a74045: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v6333;

    // 0x180a7413c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6635;

    // 0x180a741a9: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6735;

    // 0x180a741f1: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t382;
    *(uint8_t*)0x7fff001fed7e = t383;
    *(uint8_t*)0x7fff001fed7d = t384;
    *(uint8_t*)0x7fff001fed7c = t385;
    *(uint8_t*)0x7fff001fed7b = t386;
    *(uint8_t*)0x7fff001fed7a = t387;
    *(uint8_t*)0x7fff001fed79 = t388;
    *(uint64_t*)0x7fff001fed78 = v6868;

    // 0x180a7425f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t389;
    *(uint8_t*)0x7fff001fede6 = t390;
    *(uint8_t*)0x7fff001fede5 = t391;
    *(uint8_t*)0x7fff001fede4 = t392;
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint64_t*)0x7fff001fede0 = v6970;

    // 0x180a742a7: mov qword ptr [r11], r10
    *(uint8_t*)0x7fff001fee47 = t382;
    *(uint8_t*)0x7fff001fee46 = t383;
    *(uint8_t*)0x7fff001fee45 = t384;
    *(uint8_t*)0x7fff001fee44 = t385;
    *(uint8_t*)0x7fff001fee43 = t386;
    *(uint8_t*)0x7fff001fee42 = t387;
    *(uint8_t*)0x7fff001fee41 = t388;
    *(uint64_t*)0x7fff001fee40 = v6868;

    // 0x180a742aa: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v7033;

    // 0x180a742c2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7109;

    // 0x180a742d0: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t403;
    *(uint8_t*)0x7fff001fee7e = t404;
    *(uint8_t*)0x7fff001fee7d = t405;
    *(uint8_t*)0x7fff001fee7c = t406;
    *(uint8_t*)0x7fff001fee7b = t407;
    *(uint8_t*)0x7fff001fee7a = t408;
    *(uint8_t*)0x7fff001fee79 = t409;
    *(uint64_t*)0x7fff001fee78 = v7133;

    // 0x180a74389: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t410;
    *(uint8_t*)0x7fff001feebe = t411;
    *(uint8_t*)0x7fff001feebd = t412;
    *(uint8_t*)0x7fff001feebc = t413;
    *(uint8_t*)0x7fff001feebb = t414;
    *(uint8_t*)0x7fff001feeba = t415;
    *(uint8_t*)0x7fff001feeb9 = t416;
    *(uint64_t*)0x7fff001feeb8 = v7372;

    // 0x180a7441e: mov qword ptr [r11 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t417;
    *(uint8_t*)0x7fff001feec6 = t418;
    *(uint8_t*)0x7fff001feec5 = t419;
    *(uint8_t*)0x7fff001feec4 = t420;
    *(uint8_t*)0x7fff001feec3 = t421;
    *(uint8_t*)0x7fff001feec2 = t422;
    *(uint8_t*)0x7fff001feec1 = t423;
    *(uint64_t*)0x7fff001feec0 = v7559;

    // 0x180a74447: mov qword ptr [r11 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t424;
    *(uint8_t*)0x7fff001fef06 = t425;
    *(uint8_t*)0x7fff001fef05 = t426;
    *(uint8_t*)0x7fff001fef04 = t427;
    *(uint8_t*)0x7fff001fef03 = t428;
    *(uint8_t*)0x7fff001fef02 = t429;
    *(uint8_t*)0x7fff001fef01 = t430;
    *(uint64_t*)0x7fff001fef00 = v7598;

    // 0x180a7444e: mov qword ptr [r11 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v7471;

    // 0x180a7446e: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7644;

    // 0x180a74505: mov word ptr [r11 + 0x199], ax
    *(uint16_t*)0x7fff001fefd9 = 0x3985;

    // 0x180a7454c: mov dword ptr [r11 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xdc137d05;

    // 0x180a745c6: mov word ptr [r11 + 0x1a1], bx
    *(uint16_t*)0x7fff001fefe1 = 0xe911;

    // 0x180a745e8: mov dword ptr [r11 + 0x1a4], edi
    *(uint32_t*)0x7fff001fefe4 = 0xee78bb8c;

    // 0x1803c3722: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1803c3727;

    // 0x1803c372f: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1803c3734;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t438;
    *(uint8_t*)0x7fff001feff6 = t439;
    *(uint8_t*)0x7fff001feff5 = t440;
    *(uint8_t*)0x7fff001feff4 = t441;
    *(uint8_t*)0x7fff001feff3 = t442;
    *(uint8_t*)0x7fff001feff2 = t443;
    *(uint8_t*)0x7fff001feff1 = t444;
    *(uint64_t*)0x7fff001feff0 = v8437;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t445;
    *(uint8_t*)0x7fff001fefee = t446;
    *(uint8_t*)0x7fff001fefed = t447;
    *(uint8_t*)0x7fff001fefec = t448;
    *(uint8_t*)0x7fff001fefeb = t449;
    *(uint8_t*)0x7fff001fefea = t450;
    *(uint8_t*)0x7fff001fefe9 = t451;
    *(uint64_t*)0x7fff001fefe8 = v8441;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t452;
    *(uint8_t*)0x7fff001fefe6 = t453;
    *(uint8_t*)0x7fff001fefe5 = t454;
    *(uint8_t*)0x7fff001fefe4 = t455;
    *(uint8_t*)0x7fff001fefe3 = t456;
    *(uint8_t*)0x7fff001fefe2 = t457;
    *(uint8_t*)0x7fff001fefe1 = t458;
    *(uint64_t*)0x7fff001fefe0 = v8457;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t459;
    *(uint8_t*)0x7fff001fefde = t460;
    *(uint8_t*)0x7fff001fefdd = t461;
    *(uint8_t*)0x7fff001fefdc = t462;
    *(uint8_t*)0x7fff001fefdb = t463;
    *(uint8_t*)0x7fff001fefda = t464;
    *(uint8_t*)0x7fff001fefd9 = t465;
    *(uint64_t*)0x7fff001fefd8 = v8415;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t466;
    *(uint8_t*)0x7fff001fefd6 = t467;
    *(uint8_t*)0x7fff001fefd5 = t468;
    *(uint8_t*)0x7fff001fefd4 = t469;
    *(uint8_t*)0x7fff001fefd3 = t470;
    *(uint8_t*)0x7fff001fefd2 = t471;
    *(uint8_t*)0x7fff001fefd1 = t472;
    *(uint64_t*)0x7fff001fefd0 = v8449;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t473;
    *(uint8_t*)0x7fff001fefa6 = t474;
    *(uint8_t*)0x7fff001fefa5 = t475;
    *(uint8_t*)0x7fff001fefa4 = t476;
    *(uint8_t*)0x7fff001fefa3 = t477;
    *(uint8_t*)0x7fff001fefa2 = t478;
    *(uint8_t*)0x7fff001fefa1 = t479;
    *(uint64_t*)0x7fff001fefa0 = v8596;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v8561;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8650;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t487;
```
