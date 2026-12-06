# Devirtualized pseudocode — chain bdll_1803caab5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803caab5` |
| seed | `0xa6de99fc8507f470` |
| insns_emulated | `3780` |
| expected_insns | `1077` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd718` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1063 |
| raw mem_writes | 6492 |
| stmts after lifting | 2457 |
| constant-only writes before fold | 1530 |
| constant-only writes after fold  | 1530 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 794 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd71a
```

## CSE common sub-expressions

```
    t1 = (0x28 + v2792)
    t2 = (v2796 >> 0x27)
    t3 = (v2818 & v2794)
    t4 = zext<?>(v2835)
    t5 = (v2836 << 0x27)
    t6 = (v2844 | v2820)
    t7 = (v2895 - v2851)
    t8 = (v2798 - v2893)
    t9 = (v2949 + v2939)
   t10 = (v2964 + v2956)
   t11 = (v2974 + v2931)
   t12 = (v3249 - v2995)
   t13 = (v3269 + v2782)
   t14 = (v3347 + 0xffffffffffffff80)
   t15 = -(v3269)
   t16 = (v3382 + v2939)
   t17 = (v3397 + v3389)
   t18 = (v3407 + v2893)
   t19 = (v3524 - v3540)
   t20 = -(v3570)
   t21 = (v3665 + v2939)
   t22 = (v3680 + v3672)
   t23 = (v3696 + v2939)
   t24 = (v3703 - v3690)
   t25 = (v3719 + v3711)
   t26 = (v3733 + v2782)
   t27 = (v3792 + 0xffffffffffffff80)
   t28 = -(v3733)
   t29 = (v3827 + v2939)
   t30 = (v3842 + v3834)
   t31 = (v3860 + v2939)
   t32 = (v3867 - v3852)
   t33 = (v3883 + v3875)
   t34 = (v3916 - v3909)
   t35 = (v3926 + v3918)
   t36 = (v3899 + v2782)
   t37 = (v3960 + 0xffffffffffffff80)
   t38 = -(v3899)
   t39 = (v2893 - v3993)
   t40 = (v2931 + v3995)
   t41 = (v4024 + v3993)
   t42 = (v4026 + v2911)
   t43 = (v4074 + v2939)
   t44 = (v4089 + v4081)
   t45 = (v4105 + v2939)
   t46 = (v4112 - v4099)
   t47 = (v4128 + v4120)
   t48 = (v4142 + v2782)
   t49 = (v4208 + 0xffffffffffffff80)
   t50 = -(v4142)
   t51 = (v4243 + v2939)
   t52 = (v4258 + v4250)
   t53 = (v4285 + v2939)
   t54 = (v4292 - v4268)
   t55 = (v4308 + v4300)
   t56 = (v4381 + v2939)
   t57 = (v4396 + v4388)
   t58 = (v4408 + v2939)
   t59 = (v4415 - v4423)
   t60 = (v4435 + v4427)
   t61 = (v3995 - v4459)
   t62 = (v4474 + v4466)
   t63 = (v4508 - v3993)
   t64 = (v4510 + v4501)
   t65 = (v4518 - v4459)
   t66 = (v4542 + v4534)
   t67 = (v4459 + v3993)
   t68 = (v4322 + v2782)
   t69 = (v4591 + 0xffffffffffffff80)
   t70 = -(v4322)
   t71 = (v4449 + v2782)
   t72 = (v4657 + 0xffffffffffffff80)
   t73 = -(v4449)
   t74 = zext<?>(v4750)
   t75 = zext<?>(v4753)
   t76 = (v4761 >> 0x1d)
   t77 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4787)
   t79 = (v4796 << 0x1d)
   t80 = (v4754 | v4798)
   t81 = (v4812 >> 0x3a)
   t82 = concat(extract<63:8>(v4788), ((v4828 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, ((((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4816)))
   t85 = (v4847 & v4805)
   t86 = zext<?>(v4857)
   t87 = (v4858 << 0x3a)
   t88 = (v4849 | v4860)
   t89 = (v4814 - zext<?>(v4889))
   t90 = (v7041 - v7043)
   t91 = (v7076 + v4034)
   t92 = (v7090 - v7088)
   t93 = -(v7088)
   t94 = (v7115 - v7111)
   t95 = (v7088 + v7137)
   t96 = (v7092 - v7137)
   t97 = -(v7137)
   t98 = (v7216 - v7223)
   t99 = (v7233 + v7225)
  t100 = (v7223 + v7243)
  t101 = (v7249 - v7256)
  t102 = (v7272 + v7264)
  t103 = -(v7286)
  t104 = (v7308 - v7256)
  t105 = (v7339 + v7331)
  t106 = (v7410 - v7425)
  t107 = (v7437 + v7429)
  t108 = (v7393 - v7425)
  t109 = (v7485 - v7043)
  t110 = (v7540 - zext<?>(v7534))
  t111 = concat(extract<63:8>(v7475), 0x0)
  t112 = concat(extract<63:8>(v7669), 0x1)
  t113 = concat(extract<63:8>(v7669), 0x0)
  t114 = -(zext<?>(v7807))
  t115 = (v8382 * v8380)
  t116 = (v8388 >> 0x20)
  t117 = (v8397 >> 0x3c)
  t118 = (v8390 >> (zext<64>(extract<7:0>(v8399)) & 0x3f))
  t119 = (v8406 ^ v8384)
  t120 = (v8413 * v8380)
  t121 = (v8420 ^ v8378)
  t122 = (v8431 * v8424)
  t123 = -(v8433)
  t124 = (v8449 * v8424)
  t125 = -(v8451)
  t126 = (v8467 * v8424)
  t127 = -(v8469)
  t128 = (v8485 * v8424)
  t129 = -(v8487)
  t130 = (v8503 * v8424)
  t131 = (v8509 ^ v8378)
  t132 = (v8511 ^ v8505)
  t133 = (v8525 * v8424)
  t134 = (v8531 - v8527)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2247)
  t192 = extract<55:48>(v2247)
  t193 = extract<47:40>(v2247)
  t194 = extract<39:32>(v2247)
  t195 = extract<31:24>(v2247)
  t196 = extract<23:16>(v2247)
  t197 = extract<15:8>(v2247)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2792)
  t220 = extract<55:48>(v2792)
  t221 = extract<47:40>(v2792)
  t222 = extract<39:32>(v2792)
  t223 = extract<31:24>(v2792)
  t224 = extract<23:16>(v2792)
  t225 = extract<15:8>(v2792)
  t226 = (v2820 - 0x28)
  t227 = (extract<31:0>(v2811) + zext<?>(v2829))
  t228 = extract<63:56>(v2976)
  t229 = extract<55:48>(v2976)
  t230 = extract<47:40>(v2976)
  t231 = extract<39:32>(v2976)
  t232 = extract<31:24>(v2976)
  t233 = extract<23:16>(v2976)
  t234 = extract<15:8>(v2976)
  t235 = extract<63:56>(v3076)
  t236 = extract<55:48>(v3076)
  t237 = extract<47:40>(v3076)
  t238 = extract<39:32>(v3076)
  t239 = extract<31:24>(v3076)
  t240 = extract<23:16>(v3076)
  t241 = extract<15:8>(v3076)
  t242 = extract<63:56>(v3089)
  t243 = extract<55:48>(v3089)
  t244 = extract<47:40>(v3089)
  t245 = extract<39:32>(v3089)
  t246 = extract<31:24>(v3089)
  t247 = extract<23:16>(v3089)
  t248 = extract<15:8>(v3089)
  t249 = extract<63:56>(v3102)
  t250 = extract<55:48>(v3102)
  t251 = extract<47:40>(v3102)
  t252 = extract<39:32>(v3102)
  t253 = extract<31:24>(v3102)
  t254 = extract<23:16>(v3102)
  t255 = extract<15:8>(v3102)
  t256 = extract<63:56>(v3128)
  t257 = extract<55:48>(v3128)
  t258 = extract<47:40>(v3128)
  t259 = extract<39:32>(v3128)
  t260 = extract<31:24>(v3128)
  t261 = extract<23:16>(v3128)
  t262 = extract<15:8>(v3128)
  t263 = extract<63:56>(v3141)
  t264 = extract<55:48>(v3141)
  t265 = extract<47:40>(v3141)
  t266 = extract<39:32>(v3141)
  t267 = extract<31:24>(v3141)
  t268 = extract<23:16>(v3141)
  t269 = extract<15:8>(v3141)
  t270 = extract<63:56>(v4034)
  t271 = extract<55:48>(v4034)
  t272 = extract<47:40>(v4034)
  t273 = extract<39:32>(v4034)
  t274 = extract<31:24>(v4034)
  t275 = extract<23:16>(v4034)
  t276 = extract<15:8>(v4034)
  t277 = extract<63:56>(v4572)
  t278 = extract<55:48>(v4572)
  t279 = extract<47:40>(v4572)
  t280 = extract<39:32>(v4572)
  t281 = extract<31:24>(v4572)
  t282 = extract<23:16>(v4572)
  t283 = extract<15:8>(v4572)
  t284 = extract<63:56>(v4659)
  t285 = extract<55:48>(v4659)
  t286 = extract<47:40>(v4659)
  t287 = extract<39:32>(v4659)
  t288 = extract<31:24>(v4659)
  t289 = extract<23:16>(v4659)
  t290 = extract<15:8>(v4659)
  t291 = extract<31:0>((0x10 + v3993))
  t292 = (v4750 & 0x1fffffff)
  t293 = (v4753 - 0x10)
  t294 = (extract<31:0>(v4763) + extract<31:0>(v4785))
  t295 = (v4787 & 0x1fffffff)
  t296 = ((((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4816))
  t297 = zext<?>(v4856)
  t298 = extract<63:56>(v4867)
  t299 = extract<55:48>(v4867)
  t300 = extract<47:40>(v4867)
  t301 = extract<39:32>(v4867)
  t302 = extract<31:24>(v4867)
  t303 = extract<23:16>(v4867)
  t304 = extract<15:8>(v4867)
  t305 = extract<63:56>(v7193)
  t306 = extract<55:48>(v7193)
  t307 = extract<47:40>(v7193)
  t308 = extract<39:32>(v7193)
  t309 = extract<31:24>(v7193)
  t310 = extract<23:16>(v7193)
  t311 = extract<15:8>(v7193)
  t312 = extract<63:56>(v7080)
  t313 = extract<55:48>(v7080)
  t314 = extract<47:40>(v7080)
  t315 = extract<39:32>(v7080)
  t316 = extract<31:24>(v7080)
  t317 = extract<23:16>(v7080)
  t318 = extract<15:8>(v7080)
  t319 = extract<63:56>(v7669)
  t320 = extract<55:48>(v7669)
  t321 = extract<47:40>(v7669)
  t322 = extract<39:32>(v7669)
  t323 = extract<31:24>(v7669)
  t324 = extract<23:16>(v7669)
  t325 = extract<15:8>(v7669)
  t326 = extract<63:56>(v7369)
  t327 = extract<55:48>(v7369)
  t328 = extract<47:40>(v7369)
  t329 = extract<39:32>(v7369)
  t330 = extract<31:24>(v7369)
  t331 = extract<23:16>(v7369)
  t332 = extract<15:8>(v7369)
  t333 = extract<63:56>(v7522)
  t334 = extract<55:48>(v7522)
  t335 = extract<47:40>(v7522)
  t336 = extract<39:32>(v7522)
  t337 = extract<31:24>(v7522)
  t338 = extract<23:16>(v7522)
  t339 = extract<15:8>(v7522)
  t340 = extract<63:56>(v7514)
  t341 = extract<55:48>(v7514)
  t342 = extract<47:40>(v7514)
  t343 = extract<39:32>(v7514)
  t344 = extract<31:24>(v7514)
  t345 = extract<23:16>(v7514)
  t346 = extract<15:8>(v7514)
  t347 = extract<63:56>(v8240)
  t348 = extract<55:48>(v8240)
  t349 = extract<47:40>(v8240)
  t350 = extract<39:32>(v8240)
  t351 = extract<31:24>(v8240)
  t352 = extract<23:16>(v8240)
  t353 = extract<15:8>(v8240)
  t354 = extract<63:56>(v8244)
  t355 = extract<55:48>(v8244)
  t356 = extract<47:40>(v8244)
  t357 = extract<39:32>(v8244)
  t358 = extract<31:24>(v8244)
  t359 = extract<23:16>(v8244)
  t360 = extract<15:8>(v8244)
  t361 = extract<63:56>(v8260)
  t362 = extract<55:48>(v8260)
  t363 = extract<47:40>(v8260)
  t364 = extract<39:32>(v8260)
  t365 = extract<31:24>(v8260)
  t366 = extract<23:16>(v8260)
  t367 = extract<15:8>(v8260)
  t368 = extract<63:56>(v8218)
  t369 = extract<55:48>(v8218)
  t370 = extract<47:40>(v8218)
  t371 = extract<39:32>(v8218)
  t372 = extract<31:24>(v8218)
  t373 = extract<23:16>(v8218)
  t374 = extract<15:8>(v8218)
  t375 = extract<63:56>(v8252)
  t376 = extract<55:48>(v8252)
  t377 = extract<47:40>(v8252)
  t378 = extract<39:32>(v8252)
  t379 = extract<31:24>(v8252)
  t380 = extract<23:16>(v8252)
  t381 = extract<15:8>(v8252)
  t382 = extract<7:0>(v8527)
  t383 = (0x2 * extract<7:0>(v8527))
  t384 = (0x3 * extract<7:0>(v8527))
  t385 = (0x4 * extract<7:0>(v8527))
  t386 = (0x5 * extract<7:0>(v8527))
  t387 = (0x6 * extract<7:0>(v8527))
  t388 = (0x7 * extract<7:0>(v8527))
  t389 = (0x8 * extract<7:0>(v8527))
  t390 = (0x9 * extract<7:0>(v8527))
  t391 = (0xa * extract<7:0>(v8527))
  t392 = (0xb * extract<7:0>(v8527))
  t393 = (0xc * extract<7:0>(v8527))
  t394 = (0xd * extract<7:0>(v8527))
  t395 = (0xe * extract<7:0>(v8527))
  t396 = (0xf * extract<7:0>(v8527))
  t397 = (0x10 * extract<7:0>(v8527))
  t398 = (0x11 * extract<7:0>(v8527))
  t399 = (0x12 * extract<7:0>(v8527))
  t400 = (0x13 * extract<7:0>(v8527))
  t401 = (0x14 * extract<7:0>(v8527))
  t402 = (0x15 * extract<7:0>(v8527))
  t403 = (0x16 * extract<7:0>(v8527))
  t404 = (0x17 * extract<7:0>(v8527))
  t405 = (0x18 * extract<7:0>(v8527))
  t406 = (0x19 * extract<7:0>(v8527))
  t407 = (0x1a * extract<7:0>(v8527))
  t408 = (0x1b * extract<7:0>(v8527))
  t409 = (0x1c * extract<7:0>(v8527))
  t410 = (0x1d * extract<7:0>(v8527))
  t411 = (0x1e * extract<7:0>(v8527))
  t412 = (0x1f * extract<7:0>(v8527))
  t413 = (0x20 * extract<7:0>(v8527))
  t414 = (0x21 * extract<7:0>(v8527))
  t415 = (0x22 * extract<7:0>(v8527))
  t416 = (0x23 * extract<7:0>(v8527))
  t417 = (0x24 * extract<7:0>(v8527))
  t418 = (0x25 * extract<7:0>(v8527))
  t419 = (0x26 * extract<7:0>(v8527))
  t420 = (0x27 * extract<7:0>(v8527))
  t421 = (0x28 * extract<7:0>(v8527))
  t422 = (0x29 * extract<7:0>(v8527))
  t423 = (0x2a * extract<7:0>(v8527))
  t424 = (0x2b * extract<7:0>(v8527))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813197a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180834017: mov rbp, rsp
    rbp = v2770;

    // 0x180834021: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180834029: lea rax, [rcx + 0x28]
    rax = t1;

    // 0x18083402d: mov r11, rcx
    r11 = v2792;

    // 0x180834030: mov r8, rcx
    r8 = v2792;

    // 0x180834037: shr r11, 0x27
    r11 = t2;

    // 0x180834045: and rcx, rax
    rcx = t3;

    // 0x18083404c: adc r11d, 0
    r11 = t4;

    // 0x180834050: shl r11, 0x27
    r11 = t5;

    // 0x180834054: or r11, rcx
    r11 = t6;

    // 0x180834057: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180834087: mov rbx, r10
    rbx = v2893;

    // 0x18083408a: sub rbx, r11
    rbx = t7;

    // 0x18083408d: imul rbx, rdi
    rbx = v2897;

    // 0x1808340af: sub r8, r10
    r8 = t8;

    // 0x1808340bf: add rax, r8
    rax = t9;

    // 0x1808340cc: add r15, rax
    r15 = t10;

    // 0x1808340cf: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808340d4: add rax, r9
    rax = t11;

    // 0x1808340de: imul r15, rdi
    r15 = v2966;

    // 0x180834116: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180834121: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18083412d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180834139: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180834148: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180834154: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180834160: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18083416f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1808341b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1808341e2: mov r11, rcx
    r11 = v3206;

    // 0x1808341e8: sub r11, r15
    r11 = t12;

    // 0x1808341ef: add r11, r15
    r11 = v2995;

    // 0x180834213: mov r14, rcx
    r14 = v3206;

    // 0x180834237: add r14, r15
    r14 = v3327;

    // 0x18083423a: lea rbx, [r11 + rbp]
    rbx = t13;

    // 0x18083423e: add rbx, -0x80
    rbx = t14;

    // 0x180834242: neg r11
    r11 = t15;

    // 0x18083425a: add rbx, r8
    rbx = t16;

    // 0x180834267: add r11, rbx
    r11 = t17;

    // 0x18083426a: imul r11, rdi
    r11 = v3399;

    // 0x180834287: mov r12, rcx
    r12 = v3206;

    // 0x1808342a1: or r15, r12
    r15 = v3424;

    // 0x1808342a4: mov r14, rcx
    r14 = v3206;

    // 0x1808342c6: lea r15, [r11 + r10]
    r15 = t18;

    // 0x1808342ca: sub rbx, r15
    rbx = t19;

    // 0x1808342cd: add rbx, rax
    rbx = v3542;

    // 0x1808342d4: add r15, rbx
    r15 = v3540;

    // 0x1808342d7: add rbx, r11
    rbx = v3407;

    // 0x1808342e7: mov r11, rcx
    r11 = v3206;

    // 0x180834312: add r11, r14
    r11 = v3620;

    // 0x180834315: neg rbx
    rbx = t20;

    // 0x18083432d: add rax, r8
    rax = t21;

    // 0x18083433a: add rbx, rax
    rbx = t22;

    // 0x18083433d: imul rbx, rdi
    rbx = v3682;

    // 0x18083434e: add rax, r8
    rax = t23;

    // 0x180834351: sub rax, rbx
    rax = t24;

    // 0x18083435e: add r11, rax
    r11 = t25;

    // 0x180834365: add r11, rbx
    r11 = v3690;

    // 0x180834396: mov rcx, rdx
    rcx = v3046;

    // 0x180834399: add rbx, r14
    rbx = v3770;

    // 0x18083439c: lea rax, [r11 + rbp]
    rax = t26;

    // 0x1808343a0: add rax, -0x80
    rax = t27;

    // 0x1808343a4: neg r11
    r11 = t28;

    // 0x1808343bc: add rax, r8
    rax = t29;

    // 0x1808343c9: add rbx, rax
    rbx = t30;

    // 0x1808343cc: imul rbx, rdi
    rbx = v3844;

    // 0x1808343d0: mov rdx, rdi
    rdx = v2891;

    // 0x1808343e0: add rax, r8
    rax = t31;

    // 0x1808343e3: sub rax, rbx
    rax = t32;

    // 0x1808343f0: add r11, rax
    r11 = t33;

    // 0x1808343f3: mov rdi, rcx
    rdi = v3782;

    // 0x1808343fa: add r11, rbx
    r11 = v3852;

    // 0x18083440a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3102;

    // 0x18083440e: sub rcx, rax
    rcx = t34;

    // 0x18083441b: add rbx, rcx
    rbx = t35;

    // 0x18083442f: mov r14, rdi
    r14 = v3893;

    // 0x180834432: add rcx, rbx
    rcx = v3938;

    // 0x180834435: lea rax, [r11 + rbp]
    rax = t36;

    // 0x180834439: add rax, -0x80
    rax = t37;

    // 0x18083443d: neg r11
    r11 = t38;

    // 0x180834448: mov r12, qword ptr [rbp - 0x60]
    r12 = v2792;

    // 0x18083444c: sub r10, r12
    r10 = t39;

    // 0x18083444f: add r9, r10
    r9 = t40;

    // 0x180834452: mov rax, qword ptr [rbp - 0xa0]
    rax = v3016;

    // 0x180834459: or rax, r13
    rax = v4011;

    // 0x18083445c: imul rax, r9
    rax = v4003;

    // 0x18083446a: add rcx, r12
    rcx = t41;

    // 0x18083446d: add rcx, qword ptr [rbp - 0x18]
    rcx = t42;

    // 0x180834489: add rax, r8
    rax = t43;

    // 0x180834496: add rcx, rax
    rcx = t44;

    // 0x180834499: imul rcx, rdx
    rcx = v4091;

    // 0x1808344aa: add rdi, r8
    rdi = t45;

    // 0x1808344ad: sub rdi, rcx
    rdi = t46;

    // 0x1808344ba: add rax, rdi
    rax = t47;

    // 0x1808344c1: add rax, rcx
    rax = v4099;

    // 0x1808344ff: add rdi, r9
    rdi = v4188;

    // 0x180834502: lea rcx, [rax + rbp]
    rcx = t48;

    // 0x180834506: add rcx, -0x80
    rcx = t49;

    // 0x18083450a: neg rax
    rax = t50;

    // 0x180834522: add rax, r8
    rax = t51;

    // 0x18083452f: add rcx, rax
    rcx = t52;

    // 0x180834532: imul rcx, rdx
    rcx = v4260;

    // 0x180834547: add rax, r8
    rax = t53;

    // 0x18083454a: sub rax, rcx
    rax = t54;

    // 0x180834557: add rdi, rax
    rdi = t55;

    // 0x18083455e: add rdi, rcx
    rdi = v4268;

    // 0x18083457e: mov rbx, rax
    rbx = v4332;

    // 0x1808345a2: add rcx, r8
    rcx = t56;

    // 0x1808345af: add r11, rcx
    r11 = t57;

    // 0x1808345bf: add rcx, r8
    rcx = t58;

    // 0x1808345c2: imul r11, rdx
    r11 = v4398;

    // 0x1808345c6: sub rcx, r11
    rcx = t59;

    // 0x1808345d3: add r15, rcx
    r15 = t60;

    // 0x1808345da: add r15, r11
    r15 = v4423;

    // 0x1808345ea: sub r10, r8
    r10 = t61;

    // 0x1808345f7: add rcx, r10
    rcx = t62;

    // 0x180834614: mov r9, qword ptr [rbp - 0x40]
    r9 = v3115;

    // 0x180834618: sub r9, r12
    r9 = t63;

    // 0x18083461b: add r9, rdx
    r9 = t64;

    // 0x18083461e: sub r9, r8
    r9 = t65;

    // 0x180834621: sub r9, rcx
    r9 = v4526;

    // 0x18083462e: add rdx, r9
    rdx = t66;

    // 0x180834631: add r8, r12
    r8 = t67;

    // 0x180834634: add r8, rcx
    r8 = v4552;

    // 0x18083463b: add r8, rdx
    r8 = v4560;

    // 0x180834642: lea rdx, [rdi + rbp]
    rdx = t68;

    // 0x180834646: add rdx, -0x80
    rdx = t69;

    // 0x18083464a: neg rdi
    rdi = t70;

    // 0x180834670: add rax, rcx
    rax = v4630;

    // 0x180834673: lea rcx, [r15 + rbp]
    rcx = t71;

    // 0x180834677: add rcx, -0x80
    rcx = t72;

    // 0x18083467f: neg r15
    r15 = t73;

    // 0x180834686: mov r9, rsi
    r9 = v2858;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    rsi = t74;

    // 0x1808346b7: and esi, 0x1fffffff
    rsi = t75;

    // 0x1808346bd: mov rcx, r12
    rcx = v3993;

    // 0x1808346c0: shr rcx, 0x1d
    rcx = t76;

    // 0x1808346ca: setb r8b
    r8 = t77;

    // 0x1808346ce: add ecx, r8d
    rcx = t78;

    // 0x1808346d1: mov r11, rcx
    r11 = v4788;

    // 0x1808346d4: shl r11, 0x1d
    r11 = t79;

    // 0x1808346d8: or rsi, r11
    rsi = t80;

    // 0x1808346db: mov r11, r12
    r11 = v3993;

    // 0x1808346de: mov r14, r12
    r14 = v3993;

    // 0x1808346e1: shr r11, 0x3a
    r11 = t81;

    // 0x1808346eb: sete cl
    rcx = t82;

    // 0x1808346ee: and r8b, cl
    r8 = t83;

    // 0x1808346f1: add r8b, r11b
    r8 = t84;

    // 0x1808346fe: and r10, rsi
    r10 = t85;

    // 0x180834701: movzx ecx, r8b
    rcx = t86;

    // 0x180834705: shl rcx, 0x3a
    rcx = t87;

    // 0x180834709: or r10, rcx
    r10 = t88;

    // 0x180834713: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3180;

    // 0x180834717: sub r10, rsi
    r10 = v4867;

    // 0x18083471a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3193;

    // 0x18083471e: sbb r14, rcx
    r14 = t89;

    // 0x180834730: add r10, rsi
    r10 = v4885;

    // 0x180834752: mov r10, qword ptr [rbp - 0x98]
    r10 = v3234;

    // 0x180834759: mov rdi, r10
    rdi = v4975;

    // 0x18083475c: xor rdi, rsi
    rdi = v4973;

    // 0x180834763: mov rdx, rdi
    rdx = v4986;

    // 0x180834771: mov r8, rdi
    r8 = v4986;

    // 0x18083477e: xor r8, rdi
    r8 = v4986;

    // 0x180834785: mov r12, r8
    r12 = v5043;

    // 0x180834792: mov r8, r10
    r8 = v4975;

    // 0x180834795: xor r8, rsi
    r8 = v5049;

    // 0x18083479c: mov rdx, r8
    rdx = v5060;

    // 0x1808347a3: mov rdi, r8
    rdi = v5060;

    // 0x1808347ad: shr rdi, cl
    rdi = v5077;

    // 0x1808347bd: mov r14, r10
    r14 = v4975;

    // 0x1808347c0: xor r14, r11
    r14 = v5100;

    // 0x1808347c7: mov rdx, r14
    rdx = v5111;

    // 0x1808347ce: mov r8, r14
    r8 = v5111;

    // 0x1808347df: xor r8, r14
    r8 = v5111;

    // 0x1808347f3: mov r11, r10
    r11 = v4975;

    // 0x1808347f6: xor r11, rsi
    r11 = v5166;

    // 0x1808347fd: mov rdx, r11
    rdx = v5177;

    // 0x180834804: mov r14, r11
    r14 = v5177;

    // 0x180834860: mov r14, r10
    r14 = v4975;

    // 0x180834863: xor r14, r11
    r14 = v5290;

    // 0x18083486a: mov rdx, r14
    rdx = v5301;

    // 0x180834871: mov r12, r14
    r12 = v5301;

    // 0x1808348a0: mov r13, rax
    r13 = v5366;

    // 0x1808348b1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3206;

    // 0x1808348b8: mov rdi, rbx
    rdi = v5388;

    // 0x1808348bb: xor rdi, r11
    rdi = v5386;

    // 0x1808348c2: mov rdx, rdi
    rdx = v5399;

    // 0x1808348d2: mov r8, rdi
    r8 = v5399;

    // 0x1808348ec: mov r12, rbx
    r12 = v5388;

    // 0x1808348ef: xor r12, r14
    r12 = v5459;

    // 0x1808348f6: mov rdx, r12
    rdx = v5470;

    // 0x1808348fd: mov rdi, r12
    rdi = v5470;

    // 0x180834922: mov r14, rbx
    r14 = v5388;

    // 0x180834925: xor r14, r11
    r14 = v5525;

    // 0x18083492c: mov rdx, r14
    rdx = v5536;

    // 0x180834933: mov r12, r14
    r12 = v5536;

    // 0x18083494d: mov r10, rcx
    r10 = v5571;

    // 0x180834979: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3856;

    // 0x18083498c: sub r8, rsi
    r8 = v5644;

    // 0x180834996: imul r8, rcx
    r8 = v5646;

    // 0x18083499a: mov rcx, r10
    rcx = v5578;

    // 0x1808349b1: mov r12, rbx
    r12 = v5388;

    // 0x1808349b4: xor r12, r14
    r12 = v5689;

    // 0x1808349bb: mov rdx, r12
    rdx = v5700;

    // 0x1808349c2: mov r13, r12
    r13 = v5700;

    // 0x1808349fb: mov r10, rdx
    r10 = v5777;

    // 0x180834a0c: mov r14, rbx
    r14 = v5388;

    // 0x180834a0f: xor r14, r11
    r14 = v5797;

    // 0x180834a16: mov rdx, r14
    rdx = v5808;

    // 0x180834a1d: mov r12, r14
    r12 = v5808;

    // 0x180834a3b: add r8, rsi
    r8 = v5667;

    // 0x180834a3e: mov rax, r12
    rax = v5852;

    // 0x180834a55: add rcx, r8
    rcx = v5870;

    // 0x180834a58: mov r13, rcx
    r13 = v5902;

    // 0x180834a65: mov rdi, rbx
    rdi = v5388;

    // 0x180834a68: xor rdi, r8
    rdi = v5912;

    // 0x180834a6f: mov rdx, rdi
    rdx = v5923;

    // 0x180834a76: mov r10, qword ptr [rbp - 0x58]
    r10 = v4690;

    // 0x180834a81: mov r12, rdi
    r12 = v5923;

    // 0x180834a86: shr r12, cl
    r12 = v5955;

    // 0x180834a9b: mov r14, rbx
    r14 = v5388;

    // 0x180834a9e: mov rsi, rbx
    rsi = v5388;

    // 0x180834aa1: xor r14, r11
    r14 = v5982;

    // 0x180834aa8: mov rdx, r14
    rdx = v5995;

    // 0x180834aaf: mov rdi, r14
    rdi = v5995;

    // 0x180834ab4: shr rdi, cl
    rdi = v6008;

    // 0x180834ab9: shr rdi, cl
    rdi = v6012;

    // 0x180834ac7: mov rdx, r10
    rdx = v5936;

    // 0x180834ad4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3950;

    // 0x180834aeb: mov r10, r13
    r10 = v5910;

    // 0x180834b01: xor r12, rdi
    r12 = v6028;

    // 0x180834b14: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4692;

    // 0x180834b18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4735;

    // 0x180834b34: mov r12, rsi
    r12 = v5986;

    // 0x180834b37: xor r12, r11
    r12 = v6152;

    // 0x180834b3e: mov rdx, r12
    rdx = v6163;

    // 0x180834b45: mov r13, r12
    r13 = v6163;

    // 0x180834b4a: shr r13, cl
    r13 = v6176;

    // 0x180834b4f: shr r13, cl
    r13 = v6180;

    // 0x180834b52: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4659;

    // 0x180834b64: xor r13, rdi
    r13 = v6219;

    // 0x180834b96: mov r11, rsi
    r11 = v5986;

    // 0x180834b99: xor r11, r9
    r11 = v6255;

    // 0x180834ba0: mov rdx, r11
    rdx = v6266;

    // 0x180834ba7: mov r12, r11
    r12 = v6266;

    // 0x180834bac: shr r12, cl
    r12 = v6279;

    // 0x180834bbe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4572;

    // 0x180834bcd: xor r12, rdi
    r12 = v6329;

    // 0x180834be7: mov rbx, rcx
    rbx = v6354;

    // 0x180834bf4: mov r11, rsi
    r11 = v5986;

    // 0x180834bf7: xor r11, r9
    r11 = v6363;

    // 0x180834bfe: mov rdx, r11
    rdx = v6374;

    // 0x180834c05: mov r13, r11
    r13 = v6374;

    // 0x180834c0a: shr r13, cl
    r13 = v6387;

    // 0x180834c15: mov r14, rbx
    r14 = v6407;

    // 0x180834c23: xor r13, rdi
    r13 = v6434;

    // 0x180834c26: mov rax, r13
    rax = v6438;

    // 0x180834c2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6105;

    // 0x180834c30: sub rax, rbx
    rax = v6447;

    // 0x180834c4a: mov r9, rsi
    r9 = v5986;

    // 0x180834c4d: xor r9, r8
    r9 = v6475;

    // 0x180834c54: mov rdx, r9
    rdx = v6486;

    // 0x180834c5b: mov r10, qword ptr [rbp - 0x58]
    r10 = v4690;

    // 0x180834c66: mov rdi, r9
    rdi = v6486;

    // 0x180834c73: xor rdi, r9
    rdi = v6486;

    // 0x180834c84: mov r9, rsi
    r9 = v5986;

    // 0x180834c87: xor r9, r8
    r9 = v6549;

    // 0x180834c8e: mov rdx, r9
    rdx = v6560;

    // 0x180834c95: mov r11, r9
    r11 = v6560;

    // 0x180834ca2: xor r11, r9
    r11 = v6560;

    // 0x180834cc3: mov r9, rsi
    r9 = v5986;

    // 0x180834cc6: xor r9, r8
    r9 = v6620;

    // 0x180834ccd: mov rdx, r9
    rdx = v6631;

    // 0x180834cd4: mov r11, r9
    r11 = v6631;

    // 0x180834ce1: xor r11, r9
    r11 = v6631;

    // 0x180834cff: mov r10, qword ptr [rbp - 0x90]
    r10 = v3294;

    // 0x180834d0d: add r8, qword ptr [rbp - 0x30]
    r8 = v5910;

    // 0x180834d3a: mov r12, rsi
    r12 = v5986;

    // 0x180834d3d: mov rbx, rsi
    rbx = v5986;

    // 0x180834d40: xor r12, r14
    r12 = v6752;

    // 0x180834d47: mov rsi, r12
    rsi = v6765;

    // 0x180834d4e: mov rdx, r12
    rdx = v6765;

    // 0x180834d5b: xor rdx, r12
    rdx = v6765;

    // 0x180834d83: mov r12, rdx
    r12 = v6839;

    // 0x180834d90: mov r10, rbx
    r10 = v6756;

    // 0x180834d93: xor r10, rsi
    r10 = v6848;

    // 0x180834d9a: mov rdx, r10
    rdx = v6859;

    // 0x180834da1: mov r11, r10
    r11 = v6859;

    // 0x180834dae: xor r11, r10
    r11 = v6859;

    // 0x180834dbc: sub r11, qword ptr [rbp - 0x20]
    r11 = v6910;

    // 0x180834dc0: sub r11, r15
    r11 = v6918;

    // 0x180834dc3: sub r11, r9
    r11 = v6926;

    // 0x180834dda: add r8, r9
    r8 = v6952;

    // 0x180834dea: mov rdx, r12
    rdx = v6846;

    // 0x180834df5: add rax, rcx
    rax = v6970;

    // 0x180834e07: or rsi, qword ptr [rbp - 0xa0]
    rsi = v3016;

    // 0x180834e0e: mov rax, qword ptr [rbp - 0x120]
    rax = v2976;

    // 0x180834e15: mov r12, qword ptr [rbp - 0x60]
    r12 = v2792;

    // 0x180834e19: sub rax, r12
    rax = t90;

    // 0x180834e1c: or rdx, qword ptr [rbp - 0x18]
    rdx = v6726;

    // 0x180834e20: mov r14, qword ptr [rbp - 0x28]
    r14 = v6407;

    // 0x180834e24: or rsi, r14
    rsi = v7034;

    // 0x180834e27: or rsi, rdx
    rsi = v7062;

    // 0x180834e2a: imul rsi, rax
    rsi = v7045;

    // 0x180834e2e: add rsi, qword ptr [rbp - 0x110]
    rsi = t91;

    // 0x180834e35: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3076;

    // 0x180834e3c: mov rax, qword ptr [rbp - 0x68]
    rax = v3141;

    // 0x180834e40: sub rax, rcx
    rax = t92;

    // 0x180834e43: mov r8, qword ptr [rbp - 0x40]
    r8 = v5777;

    // 0x180834e47: or r8, qword ptr [rbp - 0x50]
    r8 = v5654;

    // 0x180834e4b: mov rdi, r8
    rdi = v7102;

    // 0x180834e4e: imul rdi, rax
    rdi = v7092;

    // 0x180834e52: sub rbx, rcx
    rbx = t93;

    // 0x180834e55: sub rbx, rdi
    rbx = t94;

    // 0x180834e58: mov r15, qword ptr [rbp - 0x38]
    r15 = v6092;

    // 0x180834e60: add rbx, rdi
    rbx = v7111;

    // 0x180834e63: add rcx, rbx
    rcx = t95;

    // 0x180834e66: sub rax, rbx
    rax = t96;

    // 0x180834e69: neg rbx
    rbx = t97;

    // 0x180834e70: add rcx, rbx
    rcx = v7145;

    // 0x180834e73: sub rax, rbx
    rax = v7153;

    // 0x180834e7a: add rax, rcx
    rax = v7173;

    // 0x180834e8b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4690;

    // 0x180834e92: mov rax, qword ptr [rbp - 0x128]
    rax = v3089;

    // 0x180834e99: sub rdi, rax
    rdi = t98;

    // 0x180834ea6: add r9, rdi
    r9 = t99;

    // 0x180834ea9: imul r9, r8
    r9 = v7235;

    // 0x180834eba: add rax, r9
    rax = t100;

    // 0x180834ebd: sub r10, rax
    r10 = t101;

    // 0x180834eca: add rdi, r10
    rdi = t102;

    // 0x180834ed1: add r9, rdi
    r9 = v7243;

    // 0x180834ed4: neg r9
    r9 = t103;

    // 0x180834ee8: sub r10, rax
    r10 = t104;

    // 0x180834eeb: sub r10, rdi
    r10 = v7315;

    // 0x180834eee: sub r10, r9
    r10 = v7323;

    // 0x180834efb: add r11, r10
    r11 = t105;

    // 0x180834efe: add rdi, rax
    rdi = v7256;

    // 0x180834f01: add rdi, r9
    rdi = v7349;

    // 0x180834f08: add rdi, r11
    rdi = v7357;

    // 0x180834f15: mov rax, qword ptr [rbp - 0x98]
    rax = v3234;

    // 0x180834f2e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3128;

    // 0x180834f35: add rcx, r10
    rcx = v7391;

    // 0x180834f45: add r11, r10
    r11 = v7403;

    // 0x180834f48: or r8, qword ptr [rbp - 0x48]
    r8 = v7102;

    // 0x180834f4c: imul r8, rcx
    r8 = v7393;

    // 0x180834f50: sub r11, r8
    r11 = t106;

    // 0x180834f5d: add r10, r11
    r10 = t107;

    // 0x180834f60: add r9, r8
    r9 = v7425;

    // 0x180834f63: sub rcx, r8
    rcx = t108;

    // 0x180834f6a: add r9, r10
    r9 = v7447;

    // 0x180834f6d: sub rcx, r10
    rcx = v7455;

    // 0x180834f70: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4867;

    // 0x180834f77: mov r8, r15
    r8 = v7483;

    // 0x180834f7a: mov rax, r12
    rax = v7043;

    // 0x180834f7d: sub r8, r12
    r8 = t109;

    // 0x180834f84: or rdx, r14
    rdx = v7060;

    // 0x180834f87: mov r12, rcx
    r12 = v7475;

    // 0x180834f8e: add r12, r9
    r12 = v7467;

    // 0x180834f91: add r8, rax
    r8 = v7487;

    // 0x180834f94: mov r10, qword ptr [rbp - 0x140]
    r10 = v3167;

    // 0x180834f9b: sub r15, r10
    r15 = v7483;

    // 0x180834f9e: mov r9, rax
    r9 = v7487;

    // 0x180834fa1: mov rax, qword ptr [rbp - 0x148]
    rax = v3154;

    // 0x180834fa8: sbb r9, rax
    r9 = t110;

    // 0x180834fab: mov r11, qword ptr [rbp - 0x90]
    r11 = v3294;

    // 0x180834fc1: mov rbx, r11
    rbx = v7561;

    // 0x180834fc4: add r15, r10
    r15 = v7530;

    // 0x180834fc7: mov r11, r15
    r11 = v7578;

    // 0x180834fcd: mov rax, qword ptr [rbp - 0x88]
    rax = v3206;

    // 0x180834fe8: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5753;

    // 0x180834ff6: mov cl, byte ptr [rbp - 1]
    rcx = t111;

    // 0x180834ff9: mov rax, qword ptr [rbp - 0x20]
    rax = v7014;

    // 0x180835006: mov r15, qword ptr [rbp - 0x138]
    r15 = v2673;

    // 0x18083500d: mov r14, qword ptr [rbp - 0x30]
    r14 = v6995;

    // 0x180835018: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7193;

    // 0x180835043: setne sil
    rsi = t112;

    // 0x180835047: or sil, cl
    rsi = t112;

    // 0x18083504a: and sil, al
    rsi = t113;

    // 0x180835051: mov r11, qword ptr [rbp - 0x38]
    r11 = v6092;

    // 0x180835055: or rcx, r11
    rcx = v7755;

    // 0x180835058: or rcx, rdx
    rcx = v7501;

    // 0x18083505f: add rcx, qword ptr [rbp - 0x108]
    rcx = v4630;

    // 0x18083506f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x180835073: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3221;

    // 0x18083507a: sub rdx, rsi
    rdx = v7801;

    // 0x18083507d: mov rax, qword ptr [rbp - 0x158]
    rax = v3208;

    // 0x180835084: sbb rcx, rax
    rcx = t114;

    // 0x18083508f: add rdx, rsi
    rdx = v7803;

    // 0x1808350b4: mov rax, qword ptr [rbp - 0x48]
    rax = v5366;

    // 0x1808350bc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5852;

    // 0x1808350c3: sub rsi, rcx
    rsi = v7885;

    // 0x1808350d3: mov r9, qword ptr [rbp - 0x40]
    r9 = v5777;

    // 0x1808350db: sub r13, rcx
    r13 = v6438;

    // 0x1808350de: sub r13, rdx
    r13 = v7911;

    // 0x1808350ee: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3050;

    // 0x1808350f5: add rcx, rdx
    rcx = v7937;

    // 0x180835105: mov r10, qword ptr [rbp - 0x28]
    r10 = v6407;

    // 0x18083510d: add rdx, rsi
    rdx = v7955;

    // 0x180835125: add rdx, qword ptr [rbp - 0x160]
    rdx = v3063;

    // 0x180835144: add rcx, rsi
    rcx = v8008;

    // 0x180835147: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8010;

    // 0x180835161: sub rsi, r8
    rsi = v8022;

    // 0x180835175: sub rsi, r9
    rsi = v8038;

    // 0x18083517f: sub rsi, rdi
    rsi = v8060;

    // 0x180835194: sub rsi, r10
    rsi = v8080;

    // 0x1808351ac: add rcx, r8
    rcx = v8124;

    // 0x1808351af: add rcx, r9
    rcx = v8132;

    // 0x1808351b2: add rcx, rdi
    rcx = v8140;

    // 0x1808351b5: add rcx, r10
    rcx = v8148;

    // 0x1808351b8: add rcx, r11
    rcx = v8156;

    // 0x1808351cb: mov r12, r15
    r12 = v7643;

    // 0x1808351d5: pop rbp
    rbp = v2057;

    // 0x1803d5a2c: mov rsp, r12
    rsp = v8190;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7080;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7669;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7369;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7522;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7514;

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
    rax = v7775;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8234;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8232;

    // 0x180185aad: mov rdx, rcx
    rdx = v8232;

    // 0x180185ab0: imul rdx, rax
    rdx = t115;

    // 0x180185ab4: mov r15, rdx
    r15 = v8384;

    // 0x180185ab7: shr r15, 0x20
    r15 = t116;

    // 0x180185abb: mov rcx, rdx
    rcx = v8384;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t117;

    // 0x180185ac2: shr r15, cl
    r15 = t118;

    // 0x180185ac5: xor r15, rdx
    r15 = t119;

    // 0x180185ac8: imul r15, rax
    r15 = t120;

    // 0x180185acc: xor r15, rbx
    r15 = t121;

    // 0x180185ad9: imul rax, r15
    rax = t122;

    // 0x180185ae4: neg rax
    rax = t123;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t124;

    // 0x180185b00: neg rax
    rax = t125;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t126;

    // 0x180185b1c: neg rax
    rax = t127;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t128;

    // 0x180185b38: neg rax
    rax = t129;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t130;

    // 0x180185b57: xor r8, rbx
    r8 = t131;

    // 0x180185b5a: xor r8, rax
    r8 = t132;

    // 0x180185b67: imul rax, r15
    rax = t133;

    // 0x180185b72: sub r9, rax
    r9 = t134;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee7f = t142;
    *(uint8_t*)0x7fff001fee7e = t143;
    *(uint8_t*)0x7fff001fee7d = t144;
    *(uint8_t*)0x7fff001fee7c = t145;
    *(uint8_t*)0x7fff001fee7b = t146;
    *(uint8_t*)0x7fff001fee7a = t147;
    *(uint8_t*)0x7fff001fee79 = t148;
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
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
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
    *(uint8_t*)0x7fff001feebf = t156;
    *(uint8_t*)0x7fff001feebe = t157;
    *(uint8_t*)0x7fff001feebd = t158;
    *(uint8_t*)0x7fff001feebc = t159;
    *(uint8_t*)0x7fff001feebb = t160;
    *(uint8_t*)0x7fff001feeba = t161;
    *(uint8_t*)0x7fff001feeb9 = t162;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t163;
    *(uint8_t*)0x7fff001feec6 = t164;
    *(uint8_t*)0x7fff001feec5 = t165;
    *(uint8_t*)0x7fff001feec4 = t166;
    *(uint8_t*)0x7fff001feec3 = t167;
    *(uint8_t*)0x7fff001feec2 = t168;
    *(uint8_t*)0x7fff001feec1 = t169;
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
    *(uint8_t*)0x7fff001feee7 = t170;
    *(uint8_t*)0x7fff001feee6 = t171;
    *(uint8_t*)0x7fff001feee5 = t172;
    *(uint8_t*)0x7fff001feee4 = t173;
    *(uint8_t*)0x7fff001feee3 = t174;
    *(uint8_t*)0x7fff001feee2 = t175;
    *(uint8_t*)0x7fff001feee1 = t176;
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
    *(uint8_t*)0x7fff001feeff = t177;
    *(uint8_t*)0x7fff001feefe = t178;
    *(uint8_t*)0x7fff001feefd = t179;
    *(uint8_t*)0x7fff001feefc = t180;
    *(uint8_t*)0x7fff001feefb = t181;
    *(uint8_t*)0x7fff001feefa = t182;
    *(uint8_t*)0x7fff001feef9 = t183;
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
    *(uint8_t*)0x7fff001fef0f = t184;
    *(uint8_t*)0x7fff001fef0e = t185;
    *(uint8_t*)0x7fff001fef0d = t186;
    *(uint8_t*)0x7fff001fef0c = t187;
    *(uint8_t*)0x7fff001fef0b = t188;
    *(uint8_t*)0x7fff001fef0a = t189;
    *(uint8_t*)0x7fff001fef09 = t190;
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
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef7f = t205;
    *(uint8_t*)0x7fff001fef7e = t206;
    *(uint8_t*)0x7fff001fef7d = t207;
    *(uint8_t*)0x7fff001fef7c = t208;
    *(uint8_t*)0x7fff001fef7b = t209;
    *(uint8_t*)0x7fff001fef7a = t210;
    *(uint8_t*)0x7fff001fef79 = t211;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803caacc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813197b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813197c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180834016: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180834033: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t219;
    *(uint8_t*)0x7fff001fedd6 = t220;
    *(uint8_t*)0x7fff001fedd5 = t221;
    *(uint8_t*)0x7fff001fedd4 = t222;
    *(uint8_t*)0x7fff001fedd3 = t223;
    *(uint8_t*)0x7fff001fedd2 = t224;
    *(uint8_t*)0x7fff001fedd1 = t225;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180834048: cmp rcx, 0x28
    *(bytes<0>*)<sym> = t226;

    // 0x18083404c: adc r11d, 0
    *(bytes<0>*)<sym> = t227;

    // 0x180834069: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x36536f2c1aeeb821;

    // 0x18083406c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18083407c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x36536f2c1aeeb822;

    // 0x18083409e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x1808340d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t228;
    *(uint8_t*)0x7fff001fed16 = t229;
    *(uint8_t*)0x7fff001fed15 = t230;
    *(uint8_t*)0x7fff001fed14 = t231;
    *(uint8_t*)0x7fff001fed13 = t232;
    *(uint8_t*)0x7fff001fed12 = t233;
    *(uint8_t*)0x7fff001fed11 = t234;
    *(uint64_t*)0x7fff001fed10 = v2976;

    // 0x1808340ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfc1450d437671559;

    // 0x1808340f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x180834107: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfc1450d43767155a;

    // 0x18083411a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0x91;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x5a;
    *(uint8_t*)0x7fff001fed89 = 0x6d;
    *(uint64_t*)0x7fff001fed88 = v3050;

    // 0x180834126: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3063;

    // 0x180834132: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t235;
    *(uint8_t*)0x7fff001fed1e = t236;
    *(uint8_t*)0x7fff001fed1d = t237;
    *(uint8_t*)0x7fff001fed1c = t238;
    *(uint8_t*)0x7fff001fed1b = t239;
    *(uint8_t*)0x7fff001fed1a = t240;
    *(uint8_t*)0x7fff001fed19 = t241;
    *(uint64_t*)0x7fff001fed18 = v3076;

    // 0x180834141: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t242;
    *(uint8_t*)0x7fff001fed0e = t243;
    *(uint8_t*)0x7fff001fed0d = t244;
    *(uint8_t*)0x7fff001fed0c = t245;
    *(uint8_t*)0x7fff001fed0b = t246;
    *(uint8_t*)0x7fff001fed0a = t247;
    *(uint8_t*)0x7fff001fed09 = t248;
    *(uint64_t*)0x7fff001fed08 = v3089;

    // 0x180834150: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
    *(uint64_t*)0x7fff001fee20 = v3102;

    // 0x18083415c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3115;

    // 0x180834168: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t256;
    *(uint8_t*)0x7fff001fed06 = t257;
    *(uint8_t*)0x7fff001fed05 = t258;
    *(uint8_t*)0x7fff001fed04 = t259;
    *(uint8_t*)0x7fff001fed03 = t260;
    *(uint8_t*)0x7fff001fed02 = t261;
    *(uint8_t*)0x7fff001fed01 = t262;
    *(uint64_t*)0x7fff001fed00 = v3128;

    // 0x180834177: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t263;
    *(uint8_t*)0x7fff001fedce = t264;
    *(uint8_t*)0x7fff001fedcd = t265;
    *(uint8_t*)0x7fff001fedcc = t266;
    *(uint8_t*)0x7fff001fedcb = t267;
    *(uint8_t*)0x7fff001fedca = t268;
    *(uint8_t*)0x7fff001fedc9 = t269;
    *(uint64_t*)0x7fff001fedc8 = v3141;

    // 0x180834183: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3154;

    // 0x180834192: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3167;

    // 0x1808341a1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3180;

    // 0x1808341ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3193;

    // 0x1808341c1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3208;

    // 0x1808341d0: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3221;

    // 0x1808341db: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3234;

    // 0x1808341ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x810945475c11b734;

    // 0x180834249: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x2a7 = 0x9e;
    *(uint8_t*)0x2a6 = 0xfd;
    *(uint8_t*)0x2a5 = 0xde;
    *(uint8_t*)0x2a4 = 0xea;
    *(uint8_t*)0x2a3 = 0x16;
    *(uint8_t*)0x2a2 = 0xd7;
    *(uint8_t*)0x2a1 = 0x7a;
    *(uint64_t*)0x2a0 = v3339;

    // 0x180834280: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x180834293: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808342ab: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808342ea: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3206;

    // 0x18083431c: mov qword ptr [rbx + r15], r11
    *(uint8_t*)0x2af = 0x28;
    *(uint8_t*)0x2ae = 0xd7;
    *(uint8_t*)0x2ad = 0x59;
    *(uint8_t*)0x2ac = 0xe9;
    *(uint8_t*)0x2ab = 0x9e;
    *(uint8_t*)0x2aa = 0xab;
    *(uint8_t*)0x2a9 = 0xaa;
    *(uint64_t*)0x2a8 = v3632;

    // 0x1808343ab: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x2b7 = 0xe5;
    *(uint8_t*)0x2b6 = 0x22;
    *(uint8_t*)0x2b5 = 0x5c;
    *(uint8_t*)0x2b4 = 0x77;
    *(uint8_t*)0x2b3 = 0x64;
    *(uint8_t*)0x2b2 = 0x18;
    *(uint8_t*)0x2b1 = 0xa5;
    *(uint64_t*)0x2b0 = v3784;

    // 0x180834444: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x2bf = 0x91;
    *(uint8_t*)0x2be = 0x97;
    *(uint8_t*)0x2bd = 0x4f;
    *(uint8_t*)0x2bc = 0xb3;
    *(uint8_t*)0x2bb = 0x25;
    *(uint8_t*)0x2ba = 0x9c;
    *(uint8_t*)0x2b9 = 0x85;
    *(uint64_t*)0x2b8 = v3952;

    // 0x180834471: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t270;
    *(uint8_t*)0x7fff001fed26 = t271;
    *(uint8_t*)0x7fff001fed25 = t272;
    *(uint8_t*)0x7fff001fed24 = t273;
    *(uint8_t*)0x7fff001fed23 = t274;
    *(uint8_t*)0x7fff001fed22 = t275;
    *(uint8_t*)0x7fff001fed21 = t276;
    *(uint64_t*)0x7fff001fed20 = v4034;

    // 0x180834478: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180834511: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x2c7 = 0x36;
    *(uint8_t*)0x2c6 = 0xf7;
    *(uint8_t*)0x2c5 = 0x52;
    *(uint8_t*)0x2c4 = 0x4;
    *(uint8_t*)0x2c3 = 0xa;
    *(uint8_t*)0x2c2 = 0xb0;
    *(uint8_t*)0x2c1 = 0x4b;
    *(uint64_t*)0x2c0 = v4200;

    // 0x180834536: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3856;

    // 0x180834581: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x6d;
    *(uint8_t*)0x7fff001fed36 = 0xde;
    *(uint8_t*)0x7fff001fed35 = 0xc8;
    *(uint8_t*)0x7fff001fed34 = 0x8e;
    *(uint8_t*)0x7fff001fed33 = 0xd0;
    *(uint8_t*)0x7fff001fed32 = 0x2d;
    *(uint8_t*)0x7fff001fed31 = 0xcf;
    *(uint64_t*)0x7fff001fed30 = v4332;

    // 0x18083463e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t277;
    *(uint8_t*)0x7fff001fee1e = t278;
    *(uint8_t*)0x7fff001fee1d = t279;
    *(uint8_t*)0x7fff001fee1c = t280;
    *(uint8_t*)0x7fff001fee1b = t281;
    *(uint8_t*)0x7fff001fee1a = t282;
    *(uint8_t*)0x7fff001fee19 = t283;
    *(uint64_t*)0x7fff001fee18 = v4572;

    // 0x180834651: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3950;

    // 0x180834669: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x50;
    *(uint8_t*)0x7fff001fed2e = 0xdf;
    *(uint8_t*)0x7fff001fed2d = 0xba;
    *(uint8_t*)0x7fff001fed2c = 0xec;
    *(uint8_t*)0x7fff001fed2b = 0x70;
    *(uint8_t*)0x7fff001fed2a = 0xc;
    *(uint8_t*)0x7fff001fed29 = 0x11;
    *(uint64_t*)0x7fff001fed28 = v4630;

    // 0x18083467b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v4659;

    // 0x18083468f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4692;

    // 0x1808346ab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4735;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    *(bytes<0>*)<sym> = t291;

    // 0x1808346b7: and esi, 0x1fffffff
    *(bytes<0>*)<sym> = t292;

    // 0x1808346c7: cmp esi, 0x10
    *(bytes<0>*)<sym> = t293;

    // 0x1808346ce: add ecx, r8d
    *(bytes<0>*)<sym> = t294;

    // 0x1808346e5: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t295;

    // 0x180834701: movzx ecx, r8b
    *(bytes<0>*)<sym> = t296;
    *(bytes<0>*)<sym> = t297;

    // 0x18083470c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t298;
    *(uint8_t*)0x7fff001fed3e = t299;
    *(uint8_t*)0x7fff001fed3d = t300;
    *(uint8_t*)0x7fff001fed3c = t301;
    *(uint8_t*)0x7fff001fed3b = t302;
    *(uint8_t*)0x7fff001fed3a = t303;
    *(uint8_t*)0x7fff001fed39 = t304;
    *(uint64_t*)0x7fff001fed38 = v4867;

    // 0x180834721: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3294;

    // 0x180834733: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4924;

    // 0x18083473d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4943;

    // 0x180834744: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x2cf = 0x50;
    *(uint8_t*)0x2ce = 0xdf;
    *(uint8_t*)0x2cd = 0xba;
    *(uint8_t*)0x2cc = 0xec;
    *(uint8_t*)0x2cb = 0x70;
    *(uint8_t*)0x2ca = 0xc;
    *(uint8_t*)0x2c9 = 0x11;
    *(uint64_t*)0x2c8 = v4649;

    // 0x180834838: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xc1;
    *(uint8_t*)0x7fff001fed46 = 0x8b;
    *(uint8_t*)0x7fff001fed45 = 0x9c;
    *(uint8_t*)0x7fff001fed44 = 0x5b;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0x5f;
    *(uint8_t*)0x7fff001fed41 = 0xd4;
    *(uint64_t*)0x7fff001fed40 = v5246;

    // 0x180834892: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4130496ebae8806c;

    // 0x1808348a3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5366;

    // 0x1808348c9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0x75;
    *(uint8_t*)0x7fff001feddd = 0xb5;
    *(uint8_t*)0x7fff001feddc = 0x67;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0xac;
    *(uint8_t*)0x7fff001fedd9 = 0x6a;
    *(uint64_t*)0x7fff001fedd8 = v4690;

    // 0x180834950: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x9a;
    *(uint8_t*)0x7fff001fed4e = 0x76;
    *(uint8_t*)0x7fff001fed4d = 0x1;
    *(uint8_t*)0x7fff001fed4c = 0x89;
    *(uint8_t*)0x7fff001fed4b = 0xd4;
    *(uint8_t*)0x7fff001fed4a = 0xd8;
    *(uint8_t*)0x7fff001fed49 = 0x8f;
    *(uint64_t*)0x7fff001fed48 = v5571;

    // 0x18083496e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x19;
    *(uint8_t*)0x7fff001fed56 = 0x6a;
    *(uint8_t*)0x7fff001fed55 = 0x9e;
    *(uint8_t*)0x7fff001fed54 = 0x56;
    *(uint8_t*)0x7fff001fed53 = 0x86;
    *(uint8_t*)0x7fff001fed52 = 0xc2;
    *(uint8_t*)0x7fff001fed51 = 0xb8;
    *(uint64_t*)0x7fff001fed50 = v5611;

    // 0x180834992: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5654;

    // 0x1808349e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x34;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0x43;
    *(uint8_t*)0x7fff001fed64 = 0x9e;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0x7e;
    *(uint8_t*)0x7fff001fed61 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v5753;

    // 0x1808349fe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x180834a34: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0xd5;
    *(uint8_t*)0x7fff001fed5e = 0xc7;
    *(uint8_t*)0x7fff001fed5d = 0x1f;
    *(uint8_t*)0x7fff001fed5c = 0x9d;
    *(uint8_t*)0x7fff001fed5b = 0xbe;
    *(uint8_t*)0x7fff001fed5a = 0x42;
    *(uint8_t*)0x7fff001fed59 = 0xbb;
    *(uint64_t*)0x7fff001fed58 = v5852;

    // 0x180834acf: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x22;

    // 0x180834aee: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5910;

    // 0x180834af5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6092;

    // 0x180834afd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6105;

    // 0x180834b11: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x42040e9cb1d5a358;

    // 0x180834b56: mov dword ptr [r15 + rcx], ebx
    *(uint8_t*)0x2d3 = 0x0;
    *(uint8_t*)0x2d2 = 0x0;
    *(uint8_t*)0x2d1 = 0x0;
    *(uint8_t*)0x2d0 = 0x0;
    *(uint32_t*)0x2d0 = 0x0;

    // 0x180834b73: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x98810f4cd40d4085;

    // 0x180834bc2: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x2e7 = 0x0;
    *(uint8_t*)0x2e6 = 0x0;
    *(uint8_t*)0x2e5 = 0x0;
    *(uint8_t*)0x2e4 = 0x0;
    *(uint8_t*)0x2e3 = 0x0;
    *(uint8_t*)0x2e2 = 0x0;
    *(uint8_t*)0x2e1 = 0x0;
    *(uint8_t*)0x2e0 = 0x0;
    *(uint8_t*)0x2df = 0x0;
    *(uint8_t*)0x2de = 0x0;
    *(uint8_t*)0x2dd = 0x0;
    *(uint8_t*)0x2dc = 0x0;
    *(uint8_t*)0x2db = 0x0;
    *(uint8_t*)0x2da = 0x0;
    *(uint8_t*)0x2d9 = 0x0;
    *(uint128_t*)0x2d8 = 0x0;

    // 0x180834bda: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x75a0a098fb7389a3;

    // 0x180834c18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6407;

    // 0x180834d21: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6726;

    // 0x180834d72: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa30f3859d92e6c09;

    // 0x180834ded: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6846;

    // 0x180834df8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0xf1;
    *(uint8_t*)0x7fff001fee05 = 0x1;
    *(uint8_t*)0x7fff001fee04 = 0xa;
    *(uint8_t*)0x7fff001fee03 = 0x74;
    *(uint8_t*)0x7fff001fee02 = 0xa4;
    *(uint8_t*)0x7fff001fee01 = 0x8c;
    *(uint64_t*)0x7fff001fee00 = v6995;

    // 0x180834e00: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7014;

    // 0x180834e7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t305;
    *(uint8_t*)0x7fff001fedce = t306;
    *(uint8_t*)0x7fff001fedcd = t307;
    *(uint8_t*)0x7fff001fedcc = t308;
    *(uint8_t*)0x7fff001fedcb = t309;
    *(uint8_t*)0x7fff001fedca = t310;
    *(uint8_t*)0x7fff001fedc9 = t311;
    *(uint64_t*)0x7fff001fedc8 = v7193;

    // 0x180835011: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0x6e;
    *(uint8_t*)0x7fff001fee46 = 0xf1;
    *(uint8_t*)0x7fff001fee45 = 0x1;
    *(uint8_t*)0x7fff001fee44 = 0xa;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0xa4;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v7645;

    // 0x180835014: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t312;
    *(uint8_t*)0x7fff001fee7e = t313;
    *(uint8_t*)0x7fff001fee7d = t314;
    *(uint8_t*)0x7fff001fee7c = t315;
    *(uint8_t*)0x7fff001fee7b = t316;
    *(uint8_t*)0x7fff001fee7a = t317;
    *(uint8_t*)0x7fff001fee79 = t318;
    *(uint64_t*)0x7fff001fee78 = v7080;

    // 0x18083501c: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v7669;

    // 0x180835020: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
    *(uint64_t*)0x7fff001feec0 = v7369;

    // 0x180835027: mov qword ptr [r15 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t333;
    *(uint8_t*)0x7fff001feefe = t334;
    *(uint8_t*)0x7fff001feefd = t335;
    *(uint8_t*)0x7fff001feefc = t336;
    *(uint8_t*)0x7fff001feefb = t337;
    *(uint8_t*)0x7fff001feefa = t338;
    *(uint8_t*)0x7fff001feef9 = t339;
    *(uint64_t*)0x7fff001feef8 = v7522;

    // 0x18083502e: mov qword ptr [r15 + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t340;
    *(uint8_t*)0x7fff001fef0e = t341;
    *(uint8_t*)0x7fff001fef0d = t342;
    *(uint8_t*)0x7fff001fef0c = t343;
    *(uint8_t*)0x7fff001fef0b = t344;
    *(uint8_t*)0x7fff001fef0a = t345;
    *(uint8_t*)0x7fff001fef09 = t346;
    *(uint64_t*)0x7fff001fef08 = v7514;

    // 0x180835035: mov qword ptr [r15 + 0x148], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7588;

    // 0x18083503c: mov qword ptr [r15 + 0x140], r11
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7586;

    // 0x180835066: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x50;
    *(uint8_t*)0x7fff001fefb6 = 0xdf;
    *(uint8_t*)0x7fff001fefb5 = 0xba;
    *(uint8_t*)0x7fff001fefb4 = 0xec;
    *(uint8_t*)0x7fff001fefb3 = 0x70;
    *(uint8_t*)0x7fff001fefb2 = 0xc;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v7775;

    // 0x180835095: mov qword ptr [r15 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v7839;

    // 0x18083509c: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7831;

    // 0x180835110: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7969;

    // 0x1803d5a2f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5a34;

    // 0x1803d5a3c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5a41;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t347;
    *(uint8_t*)0x7fff001feff6 = t348;
    *(uint8_t*)0x7fff001feff5 = t349;
    *(uint8_t*)0x7fff001feff4 = t350;
    *(uint8_t*)0x7fff001feff3 = t351;
    *(uint8_t*)0x7fff001feff2 = t352;
    *(uint8_t*)0x7fff001feff1 = t353;
    *(uint64_t*)0x7fff001feff0 = v8240;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t354;
    *(uint8_t*)0x7fff001fefee = t355;
    *(uint8_t*)0x7fff001fefed = t356;
    *(uint8_t*)0x7fff001fefec = t357;
    *(uint8_t*)0x7fff001fefeb = t358;
    *(uint8_t*)0x7fff001fefea = t359;
    *(uint8_t*)0x7fff001fefe9 = t360;
    *(uint64_t*)0x7fff001fefe8 = v8244;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8254;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t361;
    *(uint8_t*)0x7fff001fefde = t362;
    *(uint8_t*)0x7fff001fefdd = t363;
    *(uint8_t*)0x7fff001fefdc = t364;
    *(uint8_t*)0x7fff001fefdb = t365;
    *(uint8_t*)0x7fff001fefda = t366;
    *(uint8_t*)0x7fff001fefd9 = t367;
    *(uint64_t*)0x7fff001fefd8 = v8260;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t368;
    *(uint8_t*)0x7fff001fefd6 = t369;
    *(uint8_t*)0x7fff001fefd5 = t370;
    *(uint8_t*)0x7fff001fefd4 = t371;
    *(uint8_t*)0x7fff001fefd3 = t372;
    *(uint8_t*)0x7fff001fefd2 = t373;
    *(uint8_t*)0x7fff001fefd1 = t374;
    *(uint64_t*)0x7fff001fefd0 = v8218;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t375;
    *(uint8_t*)0x7fff001fefce = t376;
    *(uint8_t*)0x7fff001fefcd = t377;
    *(uint8_t*)0x7fff001fefcc = t378;
    *(uint8_t*)0x7fff001fefcb = t379;
    *(uint8_t*)0x7fff001fefca = t380;
    *(uint8_t*)0x7fff001fefc9 = t381;
    *(uint64_t*)0x7fff001fefc8 = v8252;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;
```
