# Devirtualized pseudocode — chain bdll_1803ee204

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee204` |
| seed | `0xc1f8c2adb7195b76` |
| insns_emulated | `4000` |
| expected_insns | `1548` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x298499157ffdcd7f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1459 |
| raw mem_writes | 6313 |
| stmts after lifting | 3146 |
| constant-only writes before fold | 2098 |
| constant-only writes after fold  | 2098 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 1359 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x94586f5f22e6c5cb
   rcx = 0x5382950f92d14a7b
   rdx = 0x400
   r12 = 0x231aed12c19169b3
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x298499157ffdcd81
```

## CSE common sub-expressions

```
    t1 = (v2910 + v2805)
    t2 = (v2918 - v2818)
    t3 = (v2942 - v2928)
    t4 = (v2958 + v2928)
    t5 = zext<?>(v3066)
    t6 = (v3141 ^ v3076)
    t7 = (v3051 - v3309)
    t8 = (v3456 + v3311)
    t9 = (v3471 + v3463)
   t10 = (v3494 + v3311)
   t11 = (v3509 + v3501)
   t12 = (v3532 + v3311)
   t13 = (v3547 + v3539)
   t14 = (v3644 + v3311)
   t15 = (v3651 - v3627)
   t16 = (v3667 + v3659)
   t17 = zext<?>(v3710)
   t18 = zext<?>(v3719)
   t19 = (v3839 + v3311)
   t20 = (v3854 + v3846)
   t21 = (v3422 + v3311)
   t22 = (v4132 + v3311)
   t23 = (v4235 - v4158)
   t24 = (v4122 + v4237)
   t25 = (v4132 + v4237)
   t26 = (v4302 - v4298)
   t27 = zext<?>(v4719)
   t28 = zext<?>(v4722)
   t29 = zext<?>(v4730)
   t30 = zext<?>(v4733)
   t31 = (v4741 >> 0x15)
   t32 = zext<?>(v4750)
   t33 = zext<?>(v4753)
   t34 = zext<?>(v4769)
   t35 = (v4770 << 0x15)
   t36 = (v4734 | v4780)
   t37 = zext<?>(v4794)
   t38 = (v4802 >> 0x2a)
   t39 = zext<?>(v4813)
   t40 = zext<?>(v4816)
   t41 = zext<?>(v4832)
   t42 = (v4833 << 0x2a)
   t43 = (v4787 & v4867)
   t44 = (v4869 | v4860)
   t45 = zext<?>(v4883)
   t46 = (v4891 >> 0x3f)
   t47 = concat(0x3ffffffff, (((~(v4902) & ~(v4906)) == 1) ? 0x1 : 0x0))
   t48 = concat(0x3ffffffff, ((((~(v4902) & ~(v4906)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4893)))
   t49 = ((extract<0:0>((v4876 >> 0x3f)) == 0) ? v4876 : (v4876 & (v4876 - 0x8000000000000000)))
   t50 = (v4984 + v4437)
   t51 = zext<?>(v4995)
   t52 = (v4996 << 0x3f)
   t53 = (v4986 + v4998)
   t54 = (v5005 - v4711)
   t55 = (v5029 - v5053)
   t56 = (v5045 + v5053)
   t57 = (v6334 - v6326)
   t58 = (v6350 - v6344)
   t59 = (v6344 + v6326)
   t60 = (v6376 + v4237)
   t61 = (v6431 + v6383)
   t62 = (v9309 - v9303)
   t63 = (v9281 - v9303)
   t64 = (v9303 + v9327)
   t65 = (v9331 - v9327)
   t66 = (v9291 - v9339)
   t67 = (v9380 + v9372)
   t68 = (v9485 - v9487)
   t69 = (v9487 + v9501)
   t70 = (v9507 - v9514)
   t71 = (v9532 + v9522)
   t72 = (v9501 + v9542)
   t73 = (v9489 - v9546)
   t74 = (v9562 ^ v2805)
   t75 = (v9571 - v9530)
   t76 = (v9573 - v9542)
   t77 = (v9542 + v9530)
   t78 = (v9874 - v9859)
   t79 = (v9890 + v9882)
   t80 = (v9919 - v9859)
   t81 = (v9859 + v9927)
   t82 = (v9931 - v9927)
   t83 = (v9849 - v9939)
   t84 = (v9975 + v9967)
   t85 = concat(extract<63:8>(v10037), 0x28)
   t86 = concat(extract<63:8>(v10037), 0x29)
   t87 = (v10067 - v9564)
   t88 = (v10095 + v9564)
   t89 = (v10186 ^ v3076)
   t90 = (v10247 - v10243)
   t91 = (v10241 - v10243)
   t92 = (v10367 - v10265)
   t93 = (v10387 + v10265)
   t94 = (v11101 * v11099)
   t95 = (v11107 >> 0x20)
   t96 = (v11116 >> 0x3c)
   t97 = (v11109 >> (zext<64>(extract<7:0>(v11118)) & 0x3f))
   t98 = (v11125 ^ v11103)
   t99 = (v11132 * v11099)
  t100 = (v11139 ^ v10961)
  t101 = (v11097 << 0x2b)
  t102 = (v11095 | v11150)
  t103 = (v11174 * v11143)
  t104 = (v11180 ^ v10961)
  t105 = (v11182 ^ v11176)
  t106 = (v11196 * v11143)
  t107 = (v11202 - v11198)
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2049)
  t137 = extract<55:48>(v2049)
  t138 = extract<47:40>(v2049)
  t139 = extract<39:32>(v2049)
  t140 = extract<31:24>(v2049)
  t141 = extract<23:16>(v2049)
  t142 = extract<15:8>(v2049)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2247)
  t165 = extract<55:48>(v2247)
  t166 = extract<47:40>(v2247)
  t167 = extract<39:32>(v2247)
  t168 = extract<31:24>(v2247)
  t169 = extract<23:16>(v2247)
  t170 = extract<15:8>(v2247)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2974)
  t200 = extract<55:48>(v2974)
  t201 = extract<47:40>(v2974)
  t202 = extract<39:32>(v2974)
  t203 = extract<31:24>(v2974)
  t204 = extract<23:16>(v2974)
  t205 = extract<15:8>(v2974)
  t206 = extract<63:56>(v2999)
  t207 = extract<55:48>(v2999)
  t208 = extract<47:40>(v2999)
  t209 = extract<39:32>(v2999)
  t210 = extract<31:24>(v2999)
  t211 = extract<23:16>(v2999)
  t212 = extract<15:8>(v2999)
  t213 = extract<63:56>(v3025)
  t214 = extract<55:48>(v3025)
  t215 = extract<47:40>(v3025)
  t216 = extract<39:32>(v3025)
  t217 = extract<31:24>(v3025)
  t218 = extract<23:16>(v3025)
  t219 = extract<15:8>(v3025)
  t220 = extract<63:56>(v3038)
  t221 = extract<55:48>(v3038)
  t222 = extract<47:40>(v3038)
  t223 = extract<39:32>(v3038)
  t224 = extract<31:24>(v3038)
  t225 = extract<23:16>(v3038)
  t226 = extract<15:8>(v3038)
  t227 = extract<63:56>(v3053)
  t228 = extract<55:48>(v3053)
  t229 = extract<47:40>(v3053)
  t230 = extract<39:32>(v3053)
  t231 = extract<31:24>(v3053)
  t232 = extract<23:16>(v3053)
  t233 = extract<15:8>(v3053)
  t234 = extract<31:0>(v2247)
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
  t249 = extract<63:56>(v3291)
  t250 = extract<55:48>(v3291)
  t251 = extract<47:40>(v3291)
  t252 = extract<39:32>(v3291)
  t253 = extract<31:24>(v3291)
  t254 = extract<23:16>(v3291)
  t255 = extract<15:8>(v3291)
  t256 = extract<63:56>(v3473)
  t257 = extract<55:48>(v3473)
  t258 = extract<47:40>(v3473)
  t259 = extract<39:32>(v3473)
  t260 = extract<31:24>(v3473)
  t261 = extract<23:16>(v3473)
  t262 = extract<15:8>(v3473)
  t263 = extract<63:56>(v3511)
  t264 = extract<55:48>(v3511)
  t265 = extract<47:40>(v3511)
  t266 = extract<39:32>(v3511)
  t267 = extract<31:24>(v3511)
  t268 = extract<23:16>(v3511)
  t269 = extract<15:8>(v3511)
  t270 = extract<63:56>(v3549)
  t271 = extract<55:48>(v3549)
  t272 = extract<47:40>(v3549)
  t273 = extract<39:32>(v3549)
  t274 = extract<31:24>(v3549)
  t275 = extract<23:16>(v3549)
  t276 = extract<15:8>(v3549)
  t277 = extract<63:56>(v3669)
  t278 = extract<55:48>(v3669)
  t279 = extract<47:40>(v3669)
  t280 = extract<39:32>(v3669)
  t281 = extract<31:24>(v3669)
  t282 = extract<23:16>(v3669)
  t283 = extract<15:8>(v3669)
  t284 = (0xef315359 - v3066)
  t285 = (v3710 + 0xdbefc2b1)
  t286 = extract<63:56>(v3856)
  t287 = extract<55:48>(v3856)
  t288 = extract<47:40>(v3856)
  t289 = extract<39:32>(v3856)
  t290 = extract<31:24>(v3856)
  t291 = extract<23:16>(v3856)
  t292 = extract<15:8>(v3856)
  t293 = extract<63:56>(v4237)
  t294 = extract<55:48>(v4237)
  t295 = extract<47:40>(v4237)
  t296 = extract<39:32>(v4237)
  t297 = extract<31:24>(v4237)
  t298 = extract<23:16>(v4237)
  t299 = extract<15:8>(v4237)
  t300 = extract<7:0>(v2247)
  t301 = extract<31:0>(v4717)
  t302 = (v4719 & 0x1fffff)
  t303 = extract<31:0>((0x10 + v4717))
  t304 = (v4730 & 0x1fffff)
  t305 = extract<31:0>(v4743)
  t306 = (v4750 & 0x1fffff)
  t307 = (v4733 - v4722)
  t308 = (extract<31:0>(v4743) + zext<?>(v4763))
  t309 = (v4769 & 0x1fffff)
  t310 = extract<31:0>(v4806)
  t311 = (v4813 & 0x1fffff)
  t312 = (v4794 - v4753)
  t313 = (extract<31:0>(v4806) + zext<?>(v4826))
  t314 = (v4832 & 0x1fffff)
  t315 = (v4816 - v4883)
  t316 = ((((~(v4902) & ~(v4906)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4893))
  t317 = zext<?>(v4994)
  t318 = extract<63:56>(v9453)
  t319 = extract<55:48>(v9453)
  t320 = extract<47:40>(v9453)
  t321 = extract<39:32>(v9453)
  t322 = extract<31:24>(v9453)
  t323 = extract<23:16>(v9453)
  t324 = extract<15:8>(v9453)
  t325 = extract<63:56>(v9653)
  t326 = extract<55:48>(v9653)
  t327 = extract<47:40>(v9653)
  t328 = extract<39:32>(v9653)
  t329 = extract<31:24>(v9653)
  t330 = extract<23:16>(v9653)
  t331 = extract<15:8>(v9653)
  t332 = extract<63:56>(v10037)
  t333 = extract<55:48>(v10037)
  t334 = extract<47:40>(v10037)
  t335 = extract<39:32>(v10037)
  t336 = extract<31:24>(v10037)
  t337 = extract<23:16>(v10037)
  t338 = extract<15:8>(v10037)
  t339 = extract<63:56>(v10099)
  t340 = extract<55:48>(v10099)
  t341 = extract<47:40>(v10099)
  t342 = extract<39:32>(v10099)
  t343 = extract<31:24>(v10099)
  t344 = extract<23:16>(v10099)
  t345 = extract<15:8>(v10099)
  t346 = extract<63:56>(v10403)
  t347 = extract<55:48>(v10403)
  t348 = extract<47:40>(v10403)
  t349 = extract<39:32>(v10403)
  t350 = extract<31:24>(v10403)
  t351 = extract<23:16>(v10403)
  t352 = extract<15:8>(v10403)
  t353 = extract<63:56>(v10955)
  t354 = extract<55:48>(v10955)
  t355 = extract<47:40>(v10955)
  t356 = extract<39:32>(v10955)
  t357 = extract<31:24>(v10955)
  t358 = extract<23:16>(v10955)
  t359 = extract<15:8>(v10955)
  t360 = extract<63:56>(v10959)
  t361 = extract<55:48>(v10959)
  t362 = extract<47:40>(v10959)
  t363 = extract<39:32>(v10959)
  t364 = extract<31:24>(v10959)
  t365 = extract<23:16>(v10959)
  t366 = extract<15:8>(v10959)
  t367 = extract<63:56>(v10975)
  t368 = extract<55:48>(v10975)
  t369 = extract<47:40>(v10975)
  t370 = extract<39:32>(v10975)
  t371 = extract<31:24>(v10975)
  t372 = extract<23:16>(v10975)
  t373 = extract<15:8>(v10975)
  t374 = extract<63:56>(v10933)
  t375 = extract<55:48>(v10933)
  t376 = extract<47:40>(v10933)
  t377 = extract<39:32>(v10933)
  t378 = extract<31:24>(v10933)
  t379 = extract<23:16>(v10933)
  t380 = extract<15:8>(v10933)
  t381 = extract<63:56>(v10967)
  t382 = extract<55:48>(v10967)
  t383 = extract<47:40>(v10967)
  t384 = extract<39:32>(v10967)
  t385 = extract<31:24>(v10967)
  t386 = extract<23:16>(v10967)
  t387 = extract<15:8>(v10967)
  t388 = extract<7:0>(v11198)
  t389 = (0x2 * extract<7:0>(v11198))
  t390 = (0x3 * extract<7:0>(v11198))
  t391 = (0x4 * extract<7:0>(v11198))
  t392 = (0x5 * extract<7:0>(v11198))
  t393 = (0x6 * extract<7:0>(v11198))
  t394 = (0x7 * extract<7:0>(v11198))
  t395 = (0x8 * extract<7:0>(v11198))
  t396 = (0x9 * extract<7:0>(v11198))
  t397 = (0xa * extract<7:0>(v11198))
  t398 = (0xb * extract<7:0>(v11198))
  t399 = (0xc * extract<7:0>(v11198))
  t400 = (0xd * extract<7:0>(v11198))
  t401 = (0xe * extract<7:0>(v11198))
  t402 = (0xf * extract<7:0>(v11198))
  t403 = (0x10 * extract<7:0>(v11198))
  t404 = (0x11 * extract<7:0>(v11198))
  t405 = (0x12 * extract<7:0>(v11198))
  t406 = (0x13 * extract<7:0>(v11198))
  t407 = (0x14 * extract<7:0>(v11198))
  t408 = (0x15 * extract<7:0>(v11198))
  t409 = (0x16 * extract<7:0>(v11198))
  t410 = (0x17 * extract<7:0>(v11198))
  t411 = (0x18 * extract<7:0>(v11198))
  t412 = (0x19 * extract<7:0>(v11198))
  t413 = (0x1a * extract<7:0>(v11198))
  t414 = (0x1b * extract<7:0>(v11198))
  t415 = (0x1c * extract<7:0>(v11198))
  t416 = (0x1d * extract<7:0>(v11198))
  t417 = (0x1e * extract<7:0>(v11198))
  t418 = (0x1f * extract<7:0>(v11198))
  t419 = (0x20 * extract<7:0>(v11198))
  t420 = (0x21 * extract<7:0>(v11198))
  t421 = (0x22 * extract<7:0>(v11198))
  t422 = (0x23 * extract<7:0>(v11198))
  t423 = (0x24 * extract<7:0>(v11198))
  t424 = (0x25 * extract<7:0>(v11198))
  t425 = (0x26 * extract<7:0>(v11198))
  t426 = (0x27 * extract<7:0>(v11198))
  t427 = (0x28 * extract<7:0>(v11198))
  t428 = (0x29 * extract<7:0>(v11198))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c3fcbf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805d8228: mov rbp, rsp
    rbp = v2770;

    // 0x1805d8232: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805d823d: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805d824c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805d8254: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805d82a3: mov r9, rdx
    r9 = v2884;

    // 0x1805d82c4: lea rsi, [rax + rdi]
    rsi = t1;

    // 0x1805d82c8: sub rsi, r10
    rsi = t2;

    // 0x1805d82cb: imul rsi, r9
    rsi = v2920;

    // 0x1805d82dc: sub rax, rsi
    rax = t3;

    // 0x1805d82e2: add rdx, rsi
    rdx = t4;

    // 0x1805d82e5: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805d82f5: add rdx, rax
    rdx = v2966;

    // 0x1805d82f8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805d8304: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805d8310: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805d831c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805d832b: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x1805d8333: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1805d8342: mov eax, dword ptr [r12 + 0xf0]
    rax = t5;

    // 0x1805d834d: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1805d835c: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1805d8368: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1805d83b8: mov r8, rdi
    r8 = v2934;

    // 0x1805d83bb: mov rsi, rdi
    rsi = v2934;

    // 0x1805d83db: add rdx, rdi
    rdx = v3191;

    // 0x1805d83f9: mov rsi, r8
    rsi = v3156;

    // 0x1805d8417: add rdx, rdi
    rdx = v3260;

    // 0x1805d8428: mov r13, rax
    r13 = v3145;

    // 0x1805d842b: xor rbx, r9
    rbx = t6;

    // 0x1805d843c: sub r15, r9
    r15 = t7;

    // 0x1805d843f: mov rdx, r11
    rdx = v2865;

    // 0x1805d8499: mov rbx, rsi
    rbx = v3414;

    // 0x1805d84c7: add rdx, r15
    rdx = t8;

    // 0x1805d84d4: add rax, rdx
    rax = t9;

    // 0x1805d84e8: add rdx, r15
    rdx = t10;

    // 0x1805d84f5: add rax, rdx
    rax = t11;

    // 0x1805d8509: add rdx, r15
    rdx = t12;

    // 0x1805d8516: add rax, rdx
    rax = t13;

    // 0x1805d8524: mov rdx, r10
    rdx = v2818;

    // 0x1805d854e: imul rax, qword ptr [rbp - 0x18]
    rax = v3619;

    // 0x1805d8564: add rsi, r15
    rsi = t14;

    // 0x1805d8567: sub rsi, rax
    rsi = t15;

    // 0x1805d8574: add rax, rsi
    rax = t16;

    // 0x1805d8587: mov esi, dword ptr [rbp - 0x20]
    rsi = t5;

    // 0x1805d858a: sub eax, esi
    rax = t17;

    // 0x1805d858c: add eax, 0xdbefc2b1
    rax = t18;

    // 0x1805d8595: add eax, esi
    rax = t5;

    // 0x1805d85aa: mov rax, r8
    rax = v3156;

    // 0x1805d85c4: add rdi, rsi
    rdi = v3780;

    // 0x1805d85fc: add rax, r15
    rax = t19;

    // 0x1805d8609: add rcx, rax
    rcx = t20;

    // 0x1805d862a: mov rsi, r13
    rsi = v3289;

    // 0x1805d862d: xor rsi, rdx
    rsi = v3892;

    // 0x1805d8634: mov rcx, rsi
    rcx = v3903;

    // 0x1805d863b: mov rdi, rsi
    rdi = v3903;

    // 0x1805d8667: mov rdx, r13
    rdx = v3289;

    // 0x1805d866e: xor rdx, rax
    rdx = v3964;

    // 0x1805d8675: mov rcx, rdx
    rcx = v3986;

    // 0x1805d867c: mov rsi, rdx
    rsi = v3986;

    // 0x1805d8690: mov rax, rsi
    rax = v4022;

    // 0x1805d86a1: mov rdx, r13
    rdx = v3289;

    // 0x1805d86a4: xor rdx, r8
    rdx = v4046;

    // 0x1805d86ab: mov rcx, rdx
    rcx = v4057;

    // 0x1805d86b2: mov rsi, rdx
    rsi = v4057;

    // 0x1805d86e0: mov r8, rbx
    r8 = v3422;

    // 0x1805d86e3: lea r13, [rbx + r15]
    r13 = t21;

    // 0x1805d86e7: mov rax, r11
    rax = v2865;

    // 0x1805d86ee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3435;

    // 0x1805d86f2: lea r12, [rdx + r15]
    r12 = t22;

    // 0x1805d86fa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3473;

    // 0x1805d8702: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3511;

    // 0x1805d870a: mov r10, qword ptr [rbp - 0x68]
    r10 = v3549;

    // 0x1805d871d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3669;

    // 0x1805d8729: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3856;

    // 0x1805d8744: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3089;

    // 0x1805d8748: sub rsi, r15
    rsi = t23;

    // 0x1805d8757: add r8, rsi
    r8 = t24;

    // 0x1805d8762: mov r11, rax
    r11 = v4126;

    // 0x1805d8765: mov rax, qword ptr [rbp - 0x50]
    rax = v3934;

    // 0x1805d8769: imul rax, qword ptr [rbp - 0x18]
    rax = v4296;

    // 0x1805d876e: add rdx, rsi
    rdx = t25;

    // 0x1805d8771: sub rdx, rax
    rdx = t26;

    // 0x1805d879b: mov rax, qword ptr [rbp - 0x58]
    rax = v3690;

    // 0x1805d87c9: mov r14, r11
    r14 = v4427;

    // 0x1805d87d5: or rcx, r9
    rcx = v4088;

    // 0x1805d87f2: mov r9, qword ptr [rbp - 0x30]
    r9 = v3321;

    // 0x1805d8813: mov r13, rax
    r13 = v4465;

    // 0x1805d8824: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3289;

    // 0x1805d8828: xor rdx, rax
    rdx = v4587;

    // 0x1805d882f: mov rcx, rdx
    rcx = v4598;

    // 0x1805d8836: mov r9, rdx
    r9 = v4598;

    // 0x1805d8844: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4179;

    // 0x1805d8848: mov ebx, dword ptr [rbp - 0xa8]
    rbx = t5;

    // 0x1805d8885: imul rcx, rax
    rcx = v4703;

    // 0x1805d888e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2974;

    // 0x1805d8895: mov eax, r9d
    rax = t27;

    // 0x1805d8898: and eax, edi
    rax = t28;

    // 0x1805d889a: lea esi, [r9 + 0x10]
    rsi = t29;

    // 0x1805d889e: and esi, edi
    rsi = t30;

    // 0x1805d88a0: mov rdx, r9
    rdx = v4717;

    // 0x1805d88a3: shr rdx, 0x15
    rdx = t31;

    // 0x1805d88a7: mov ebx, edx
    rbx = t32;

    // 0x1805d88a9: and ebx, edi
    rbx = t33;

    // 0x1805d88ad: adc edx, 0
    rdx = t34;

    // 0x1805d88b0: mov eax, edx
    rax = t34;

    // 0x1805d88b2: shl rdx, 0x15
    rdx = t35;

    // 0x1805d88b6: or rsi, rdx
    rsi = t36;

    // 0x1805d88b9: and eax, edi
    rax = t37;

    // 0x1805d88bb: mov rdx, r9
    rdx = v4717;

    // 0x1805d88be: mov r12, r9
    r12 = v4717;

    // 0x1805d88c1: shr rdx, 0x2a
    rdx = t38;

    // 0x1805d88c5: mov r9d, edx
    r9 = t39;

    // 0x1805d88c8: and r9d, edi
    r9 = t40;

    // 0x1805d88cd: adc edx, 0
    rdx = t41;

    // 0x1805d88da: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3788;

    // 0x1805d88e1: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3818;

    // 0x1805d88ec: mov eax, edx
    rax = t41;

    // 0x1805d88ee: shl rdx, 0x2a
    rdx = t42;

    // 0x1805d88fc: and rsi, rbx
    rsi = t43;

    // 0x1805d88ff: or rsi, rdx
    rsi = t44;

    // 0x1805d8902: and eax, edi
    rax = t45;

    // 0x1805d8904: mov rdx, r12
    rdx = v4804;

    // 0x1805d8907: shr rdx, 0x3f
    rdx = t46;

    // 0x1805d8911: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4196;

    // 0x1805d891a: mov rax, qword ptr [rbp - 0x70]
    rax = v4256;

    // 0x1805d8923: mov rax, qword ptr [rbp - 0x68]
    rax = v4279;

    // 0x1805d892c: mov rax, qword ptr [rbp - 0x58]
    rax = v4401;

    // 0x1805d8938: seta bl
    rbx = t47;

    // 0x1805d893b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4318;

    // 0x1805d893f: mov r9, qword ptr [rbp - 0x10]
    r9 = v4348;

    // 0x1805d8947: xor bl, dl
    rbx = t48;

    // 0x1805d8949: btr rsi, 0x3f
    rsi = t49;

    // 0x1805d894e: add rsi, r14
    rsi = t50;

    // 0x1805d8951: movzx eax, bl
    rax = t51;

    // 0x1805d8954: shl rax, 0x3f
    rax = t52;

    // 0x1805d8958: add rsi, rax
    rsi = t53;

    // 0x1805d895f: sub rsi, rcx
    rsi = t54;

    // 0x1805d896f: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5021;

    // 0x1805d8974: sub r11, rsi
    r11 = t55;

    // 0x1805d8977: add r8, rsi
    r8 = t56;

    // 0x1805d8982: add r8, r11
    r8 = v5065;

    // 0x1805d898a: mov rax, qword ptr [rbp - 0x60]
    rax = v3289;

    // 0x1805d89a1: mov rsi, rax
    rsi = v5087;

    // 0x1805d89a4: mov r11, rax
    r11 = v5087;

    // 0x1805d89b9: mov r10, rsi
    r10 = v5120;

    // 0x1805d89d4: mov r15, r11
    r15 = v5118;

    // 0x1805d8a10: mov rax, rsi
    rax = v5226;

    // 0x1805d8a17: mov rcx, rsi
    rcx = v5226;

    // 0x1805d8a27: mov rcx, rax
    rcx = v5294;

    // 0x1805d8ac7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3289;

    // 0x1805d8ad9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5226;

    // 0x1805d8b16: mov r10, qword ptr [rbp - 0x58]
    r10 = v5120;

    // 0x1805d8b54: mov r15, qword ptr [rbp - 0x20]
    r15 = v5309;

    // 0x1805d8b66: or rdx, r8
    rdx = v5920;

    // 0x1805d8b7a: or rdx, r11
    rdx = v5934;

    // 0x1805d8b96: mov rsi, rdx
    rsi = v5950;

    // 0x1805d8b99: xor rsi, rax
    rsi = v5982;

    // 0x1805d8ba0: mov rcx, rsi
    rcx = v5993;

    // 0x1805d8ba7: mov r11, rsi
    r11 = v5993;

    // 0x1805d8bc5: mov rsi, rdx
    rsi = v5950;

    // 0x1805d8bc8: xor rsi, rax
    rsi = v6040;

    // 0x1805d8bcf: mov rcx, rsi
    rcx = v6051;

    // 0x1805d8bd6: mov r10, rsi
    r10 = v6051;

    // 0x1805d8c01: mov r10, rdx
    r10 = v5950;

    // 0x1805d8c04: xor r10, rsi
    r10 = v6107;

    // 0x1805d8c0b: mov rcx, r10
    rcx = v6118;

    // 0x1805d8c12: mov rbx, r10
    rbx = v6118;

    // 0x1805d8c3d: xor rdx, r10
    rdx = v6174;

    // 0x1805d8c44: mov rcx, rdx
    rcx = v6183;

    // 0x1805d8c4b: mov rbx, rdx
    rbx = v6183;

    // 0x1805d8c7b: mov r13, qword ptr [rbp - 0x90]
    r13 = v2820;

    // 0x1805d8c99: mov r12, qword ptr [rbp - 0x40]
    r12 = v4672;

    // 0x1805d8ca8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2974;

    // 0x1805d8caf: sub rdx, rax
    rdx = t57;

    // 0x1805d8cb2: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6336;

    // 0x1805d8cc1: sub rdi, rdx
    rdi = t58;

    // 0x1805d8cc4: add rdx, rax
    rdx = t59;

    // 0x1805d8cd4: add rax, qword ptr [rbp - 0x28]
    rax = t60;

    // 0x1805d8ce2: mov r8, qword ptr [rbp - 0x60]
    r8 = v3289;

    // 0x1805d8ce6: xor r8, rsi
    r8 = v6391;

    // 0x1805d8ced: mov rcx, r8
    rcx = v6402;

    // 0x1805d8cf4: mov r9, r8
    r9 = v6402;

    // 0x1805d8d08: add rbx, rax
    rbx = t61;

    // 0x1805d8d16: mov r14, r9
    r14 = v6452;

    // 0x1805d8d2a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3102;

    // 0x1805d8d31: mov r8, r15
    r8 = v6474;

    // 0x1805d8d34: xor r8, rsi
    r8 = v6472;

    // 0x1805d8d3b: mov rcx, r8
    rcx = v6485;

    // 0x1805d8d42: mov rax, r8
    rax = v6485;

    // 0x1805d8d56: mov r11, r15
    r11 = v6474;

    // 0x1805d8d59: xor r11, r10
    r11 = v6514;

    // 0x1805d8d60: mov rcx, r11
    rcx = v6525;

    // 0x1805d8d67: mov r9, r11
    r9 = v6525;

    // 0x1805d8d99: mov r8, r15
    r8 = v6474;

    // 0x1805d8d9c: xor r8, rax
    r8 = v6592;

    // 0x1805d8da3: mov rcx, r8
    rcx = v6603;

    // 0x1805d8daa: mov r10, r8
    r10 = v6603;

    // 0x1805d8dcb: mov rax, qword ptr [rbp - 0x88]
    rax = v4294;

    // 0x1805d8dee: imul rax, r12
    rax = v6682;

    // 0x1805d8df5: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x1805d8e0d: imul r11, r8
    r11 = v6718;

    // 0x1805d8e21: mov r8, r15
    r8 = v6474;

    // 0x1805d8e24: xor r8, rsi
    r8 = v6739;

    // 0x1805d8e2b: mov rcx, r8
    rcx = v6750;

    // 0x1805d8e32: mov r10, r8
    r10 = v6750;

    // 0x1805d8e69: mov r8, rdx
    r8 = v6824;

    // 0x1805d8e7a: mov rsi, r15
    rsi = v6474;

    // 0x1805d8e7d: xor rsi, rdx
    rsi = v6844;

    // 0x1805d8e84: mov rcx, rsi
    rcx = v6855;

    // 0x1805d8e8b: mov rdi, rsi
    rdi = v6855;

    // 0x1805d8ea9: mov rax, rdi
    rax = v6895;

    // 0x1805d8ec0: add rcx, r11
    rcx = v6913;

    // 0x1805d8ec3: mov rsi, rcx
    rsi = v6945;

    // 0x1805d8eca: mov rdx, r10
    rdx = v6816;

    // 0x1805d8ecd: mov rcx, r10
    rcx = v6816;

    // 0x1805d8ed4: mov r9, qword ptr [rbp - 0x38]
    r9 = v5226;

    // 0x1805d8ed8: mov rax, r9
    rax = v6977;

    // 0x1805d8ef5: mov rsi, r10
    rsi = v6816;

    // 0x1805d8efc: mov r8, r10
    r8 = v6816;

    // 0x1805d8f05: mov r14, r10
    r14 = v6816;

    // 0x1805d8f65: mov r10, r9
    r10 = v6977;

    // 0x1805d8f76: mov r11, r9
    r11 = v6977;

    // 0x1805d9044: or r14, r11
    r14 = v7587;

    // 0x1805d9058: or r14, r10
    r14 = v7610;

    // 0x1805d905f: mov rcx, r11
    rcx = v7624;

    // 0x1805d9066: btr r14, 0x3f
    r14 = v7617;

    // 0x1805d906b: or r14, rcx
    r14 = v7628;

    // 0x1805d9078: mov rsi, r14
    rsi = v7638;

    // 0x1805d907b: xor rsi, rdx
    rsi = v7645;

    // 0x1805d9082: mov rcx, rsi
    rcx = v7656;

    // 0x1805d9089: mov rbx, rsi
    rbx = v7656;

    // 0x1805d90a0: mov r8, r14
    r8 = v7638;

    // 0x1805d90a3: xor r8, rdi
    r8 = v7692;

    // 0x1805d90aa: mov rcx, r8
    rcx = v7703;

    // 0x1805d90b1: mov rsi, r8
    rsi = v7703;

    // 0x1805d90d3: mov rdi, r14
    rdi = v7638;

    // 0x1805d90dd: xor rdi, rdx
    rdi = v7754;

    // 0x1805d90e4: mov rcx, rdi
    rcx = v7776;

    // 0x1805d90eb: mov r8, rdi
    r8 = v7776;

    // 0x1805d9126: xor r14, rsi
    r14 = v7848;

    // 0x1805d912d: mov rcx, r14
    rcx = v7857;

    // 0x1805d9134: mov r8, r14
    r8 = v7857;

    // 0x1805d9173: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6997;

    // 0x1805d917e: mov rax, qword ptr [rbp - 0x10]
    rax = v6945;

    // 0x1805d9182: add rax, r15
    rax = v7980;

    // 0x1805d919c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3102;

    // 0x1805d91a3: mov rax, r10
    rax = v8002;

    // 0x1805d91a6: xor rax, rsi
    rax = v8000;

    // 0x1805d91ad: mov rcx, rax
    rcx = v8013;

    // 0x1805d91b4: mov rdx, rax
    rdx = v8013;

    // 0x1805d91cb: mov r8, r10
    r8 = v8002;

    // 0x1805d91ce: xor r8, rdi
    r8 = v8049;

    // 0x1805d91d5: mov rcx, r8
    rcx = v8060;

    // 0x1805d91dc: mov rax, r8
    rax = v8060;

    // 0x1805d91fe: mov rdi, r10
    rdi = v8002;

    // 0x1805d9201: xor rdi, rsi
    rdi = v8111;

    // 0x1805d9208: mov rcx, rdi
    rcx = v8122;

    // 0x1805d920f: mov r8, rdi
    r8 = v8122;

    // 0x1805d924a: mov rdi, r10
    rdi = v8002;

    // 0x1805d924d: xor rdi, rsi
    rdi = v8194;

    // 0x1805d9254: mov rcx, rdi
    rcx = v8205;

    // 0x1805d925b: mov r8, rdi
    r8 = v8205;

    // 0x1805d9262: shr r8, cl
    r8 = v8220;

    // 0x1805d927c: mov r9, qword ptr [rbp - 0x88]
    r9 = v4294;

    // 0x1805d92b0: mov rdx, r12
    rdx = v8302;

    // 0x1805d92b3: xor rdx, rax
    rdx = v8304;

    // 0x1805d92ba: mov rcx, rdx
    rcx = v8315;

    // 0x1805d92c1: mov r13, rdx
    r13 = v8315;

    // 0x1805d92d5: mov rdi, r12
    rdi = v8302;

    // 0x1805d92d8: xor rdi, rsi
    rdi = v8344;

    // 0x1805d92df: mov rcx, rdi
    rcx = v8355;

    // 0x1805d92e6: mov r8, rdi
    r8 = v8355;

    // 0x1805d931e: mov rdx, r12
    rdx = v8302;

    // 0x1805d9321: xor rdx, rax
    rdx = v8429;

    // 0x1805d9328: mov rcx, rdx
    rcx = v8440;

    // 0x1805d932f: mov rsi, rdx
    rsi = v8440;

    // 0x1805d9365: mov rdx, r12
    rdx = v8302;

    // 0x1805d9368: xor rdx, rax
    rdx = v8503;

    // 0x1805d936f: mov rcx, rdx
    rcx = v8514;

    // 0x1805d9376: mov rsi, rdx
    rsi = v8514;

    // 0x1805d93ac: xor r12, rdx
    r12 = v8584;

    // 0x1805d93b3: mov rcx, r12
    rcx = v8593;

    // 0x1805d93ba: mov rbx, r12
    rbx = v8593;

    // 0x1805d93ce: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6665;

    // 0x1805d93e3: mov rcx, rbx
    rcx = v8644;

    // 0x1805d93e6: mov rax, qword ptr [rbp - 0x10]
    rax = v6945;

    // 0x1805d93ed: sub rcx, r15
    rcx = v8655;

    // 0x1805d93f0: sub rcx, r11
    rcx = v8663;

    // 0x1805d9407: add rax, r15
    rax = v8689;

    // 0x1805d940a: add rax, r11
    rax = v8697;

    // 0x1805d940d: mov rcx, rax
    rcx = v8705;

    // 0x1805d942e: mov r12, rcx
    r12 = v8741;

    // 0x1805d9431: add rax, rdx
    rax = v8717;

    // 0x1805d9434: mov r14, rax
    r14 = v8754;

    // 0x1805d943b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6816;

    // 0x1805d9464: mov rdi, rdx
    rdi = v8775;

    // 0x1805d9480: mov r9, r8
    r9 = v8877;

    // 0x1805d9487: or rcx, r9
    rcx = v8887;

    // 0x1805d94cc: or rcx, r8
    rcx = v8992;

    // 0x1805d94cf: mov rax, qword ptr [rbp - 0x60]
    rax = v3289;

    // 0x1805d950b: mov r10, r8
    r10 = v9104;

    // 0x1805d9512: or r9, r10
    r9 = v9114;

    // 0x1805d9515: mov rax, qword ptr [rbp - 0x58]
    rax = v5120;

    // 0x1805d954d: or r9, r8
    r9 = v9219;

    // 0x1805d9550: sub r9, rcx
    r9 = v9233;

    // 0x1805d9558: add r9, rcx
    r9 = v9008;

    // 0x1805d9565: mov r15, qword ptr [rbp - 0x90]
    r15 = v2820;

    // 0x1805d956f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2818;

    // 0x1805d9576: sub rdx, r9
    rdx = v9271;

    // 0x1805d957c: mov rax, qword ptr [rbp - 0x138]
    rax = v2999;

    // 0x1805d9583: sub rax, r9
    rax = v9289;

    // 0x1805d9586: mov rcx, rax
    rcx = v9291;

    // 0x1805d9589: mov r13, qword ptr [rbp - 0x40]
    r13 = v4672;

    // 0x1805d958d: imul rcx, r13
    rcx = v9299;

    // 0x1805d9591: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2974;

    // 0x1805d9598: sub r8, r9
    r8 = v9307;

    // 0x1805d959b: sub r8, rcx
    r8 = t62;

    // 0x1805d959e: mov r11, qword ptr [rbp - 0x28]
    r11 = v6698;

    // 0x1805d95a2: imul r8, r11
    r8 = v9317;

    // 0x1805d95a6: sub rdx, rcx
    rdx = t63;

    // 0x1805d95a9: lea rsi, [rcx + r8]
    rsi = t64;

    // 0x1805d95ad: sub rdx, r8
    rdx = t65;

    // 0x1805d95b0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7956;

    // 0x1805d95b4: or rdi, qword ptr [rbp - 0x80]
    rdi = v6824;

    // 0x1805d95b8: sub rax, rsi
    rax = t66;

    // 0x1805d95bb: mov r8, rdi
    r8 = v9351;

    // 0x1805d95c2: sub rdx, r8
    rdx = v9341;

    // 0x1805d95cf: add r10, rdx
    r10 = t67;

    // 0x1805d95d2: add r9, rsi
    r9 = v9339;

    // 0x1805d95d5: sub rax, r8
    rax = v9358;

    // 0x1805d95d8: add r9, r8
    r9 = v9390;

    // 0x1805d95db: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8272;

    // 0x1805d95e3: sub rax, r10
    rax = v9398;

    // 0x1805d95e6: add r9, r10
    r9 = v9406;

    // 0x1805d95e9: mov r10, r12
    r10 = v8752;

    // 0x1805d95f4: add r9, rax
    r9 = v9428;

    // 0x1805d95f7: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1805d9607: mov rax, qword ptr [rbp - 0x140]
    rax = v3025;

    // 0x1805d960e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3291;

    // 0x1805d9615: sub rax, rdx
    rax = t68;

    // 0x1805d9618: mov rsi, r13
    rsi = v9301;

    // 0x1805d961b: mov r14, r13
    r14 = v9301;

    // 0x1805d961e: imul rsi, rax
    rsi = v9489;

    // 0x1805d962f: add rdx, rsi
    rdx = t69;

    // 0x1805d9632: sub r8, rdx
    r8 = t70;

    // 0x1805d9635: mov r15, rdx
    r15 = v9514;

    // 0x1805d9642: add rdx, r8
    rdx = t71;

    // 0x1805d9645: imul rdx, r11
    rdx = v9534;

    // 0x1805d9649: add rsi, rdx
    rsi = t72;

    // 0x1805d964c: sub rax, rsi
    rax = t73;

    // 0x1805d964f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3076;

    // 0x1805d9656: xor r9, qword ptr [rbp - 0x100]
    r9 = t74;

    // 0x1805d965d: mov rsi, r9
    rsi = v9564;

    // 0x1805d9660: sub rsi, r15
    rsi = t75;

    // 0x1805d9663: sub rsi, rdx
    rsi = t76;

    // 0x1805d9666: add rdx, r15
    rdx = t77;

    // 0x1805d9669: mov r8, rdi
    r8 = v9351;

    // 0x1805d9670: sub rsi, r8
    rsi = v9581;

    // 0x1805d9673: sub rax, r8
    rax = v9554;

    // 0x1805d9676: add rdx, r8
    rdx = v9589;

    // 0x1805d967d: mov r13, rcx
    r13 = v9414;

    // 0x1805d9680: sub rax, rsi
    rax = v9611;

    // 0x1805d9683: add rdx, rsi
    rdx = v9619;

    // 0x1805d968a: add rdx, rax
    rdx = v9641;

    // 0x1805d9692: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5662;

    // 0x1805d96ae: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5777;

    // 0x1805d96b5: mov r8, rsi
    r8 = v9710;

    // 0x1805d96bc: or r10, r8
    r10 = v9684;

    // 0x1805d96cf: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5901;

    // 0x1805d96e7: or r10, r8
    r10 = v9770;

    // 0x1805d96ea: mov rdx, rcx
    rdx = v9708;

    // 0x1805d96f1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5681;

    // 0x1805d96f8: or rcx, rdx
    rcx = v9786;

    // 0x1805d96fe: mov rax, rsi
    rax = v9751;

    // 0x1805d9705: or rcx, rax
    rcx = v9811;

    // 0x1805d970b: mov r11, qword ptr [rbp - 0x50]
    r11 = v6300;

    // 0x1805d970f: imul rcx, r11
    rcx = v9825;

    // 0x1805d9716: mov r15, qword ptr [rbp - 0x148]
    r15 = v3038;

    // 0x1805d971d: sub r15, rcx
    r15 = v9847;

    // 0x1805d9720: mov rdx, r15
    rdx = v9849;

    // 0x1805d9723: imul rdx, r14
    rdx = v9857;

    // 0x1805d9731: mov r10, qword ptr [rbp - 0x90]
    r10 = v2820;

    // 0x1805d973b: sub rsi, rcx
    rsi = v9867;

    // 0x1805d973e: sub rsi, rdx
    rsi = t78;

    // 0x1805d974b: add r8, rsi
    r8 = t79;

    // 0x1805d975b: mov rax, qword ptr [rbp - 0x98]
    rax = v2818;

    // 0x1805d9762: sub rax, rcx
    rax = v9909;

    // 0x1805d9768: imul r8, qword ptr [rbp - 0x28]
    r8 = v9892;

    // 0x1805d976d: sub rax, rdx
    rax = t80;

    // 0x1805d9770: add rdx, r8
    rdx = t81;

    // 0x1805d9773: sub rax, r8
    rax = t82;

    // 0x1805d9776: sub r15, rdx
    r15 = t83;

    // 0x1805d977d: sub rax, rdi
    rax = v9947;

    // 0x1805d978a: add rsi, rax
    rsi = t84;

    // 0x1805d978d: add rcx, rdx
    rcx = v9939;

    // 0x1805d9790: mov rax, r15
    rax = v9955;

    // 0x1805d9793: sub rax, rdi
    rax = v9993;

    // 0x1805d9796: add rcx, rdi
    rcx = v9985;

    // 0x1805d979d: sub rax, rsi
    rax = v9995;

    // 0x1805d97a0: add rcx, rsi
    rcx = v10003;

    // 0x1805d97a3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8752;

    // 0x1805d97ab: add rcx, rax
    rcx = v10023;

    // 0x1805d97ae: mov rdi, r12
    rdi = v9461;

    // 0x1805d97b9: mov cl, byte ptr [rbp - 0x78]
    rcx = t85;

    // 0x1805d97bc: or cl, byte ptr [rbp - 4]
    rcx = t86;

    // 0x1805d97bf: mov rax, qword ptr [rbp - 0x100]
    rax = v2805;

    // 0x1805d97c6: sub rax, r9
    rax = t87;

    // 0x1805d97d1: mov rdx, r12
    rdx = v10079;

    // 0x1805d97d4: or rdx, rsi
    rdx = v10086;

    // 0x1805d97d7: imul rdx, rax
    rdx = v10069;

    // 0x1805d97db: add rdx, r9
    rdx = t88;

    // 0x1805d97f4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6816;

    // 0x1805d97fb: mov rax, qword ptr [rbp - 0x60]
    rax = v3289;

    // 0x1805d9809: sub rax, rsi
    rax = v10144;

    // 0x1805d9810: add rax, rsi
    rax = v10135;

    // 0x1805d9813: mov rsi, rax
    rsi = v10174;

    // 0x1805d9823: xor rcx, qword ptr [rbp - 0xf0]
    rcx = t89;

    // 0x1805d9834: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3102;

    // 0x1805d983b: mov r10, r13
    r10 = v10203;

    // 0x1805d984c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7638;

    // 0x1805d985b: add rdx, r10
    rdx = v10207;

    // 0x1805d985e: mov r11, qword ptr [rbp - 0x158]
    r11 = v3053;

    // 0x1805d9865: sub r11, rax
    r11 = v10229;

    // 0x1805d9868: mov r10, r11
    r10 = v10231;

    // 0x1805d986b: mov r15, r11
    r15 = v10231;

    // 0x1805d986e: imul r10, r14
    r10 = v10239;

    // 0x1805d9872: sub rcx, rax
    rcx = v10194;

    // 0x1805d9875: sub rcx, r10
    rcx = t90;

    // 0x1805d9878: mov rax, qword ptr [rbp - 0x28]
    rax = v6698;

    // 0x1805d987c: imul rcx, rax
    rcx = v10255;

    // 0x1805d9880: mov r14, qword ptr [rbp - 0x10]
    r14 = v8752;

    // 0x1805d9884: or r14, qword ptr [rbp - 0x18]
    r14 = v8272;

    // 0x1805d9893: mov rax, r13
    rax = v10203;

    // 0x1805d9896: sub r8, r9
    r8 = v10289;

    // 0x1805d9899: mov r11, r8
    r11 = v10295;

    // 0x1805d989c: mov r13, qword ptr [rbp - 0x80]
    r13 = v6824;

    // 0x1805d98a4: sub rdx, r9
    rdx = v10221;

    // 0x1805d98a7: sub rdx, r11
    rdx = v10311;

    // 0x1805d98aa: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7956;

    // 0x1805d98b2: sub r8, r11
    r8 = v10295;

    // 0x1805d98b5: sub r8, rdx
    r8 = v10333;

    // 0x1805d98bc: or r14, r13
    r14 = v10305;

    // 0x1805d98bf: or r14, rdi
    r14 = v10327;

    // 0x1805d98c2: sub r15, r10
    r15 = t91;

    // 0x1805d98c5: sub r15, rcx
    r15 = t92;

    // 0x1805d98cc: add r10, rsi
    r10 = v10243;

    // 0x1805d98cf: add r10, rcx
    r10 = t93;

    // 0x1805d98d2: add r10, r15
    r10 = v10395;

    // 0x1805d98d5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2673;

    // 0x1805d98f1: add rcx, r9
    rcx = v10278;

    // 0x1805d98f4: add rcx, r11
    rcx = v10307;

    // 0x1805d98f7: add rcx, rdx
    rcx = v10329;

    // 0x1805d98fa: add r8, rcx
    r8 = v10446;

    // 0x1805d9904: mov r9, qword ptr [rbp - 0x160]
    r9 = v3128;

    // 0x1805d991c: mov r8, qword ptr [rbp - 0x168]
    r8 = v3115;

    // 0x1805d994e: or rcx, r12
    rcx = v10079;

    // 0x1805d9951: imul r8, rcx
    r8 = v10505;

    // 0x1805d9955: imul rcx, rdx
    rcx = v10497;

    // 0x1805d9967: mov r12, rsi
    r12 = v10411;

    // 0x1805d9978: mov rax, qword ptr [rbp - 0xa8]
    rax = v6452;

    // 0x1805d997f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6895;

    // 0x1805d999a: add rcx, rax
    rcx = v10600;

    // 0x1805d99b1: sub rbx, rdx
    rbx = v10648;

    // 0x1805d99c8: add rcx, rdx
    rcx = v10674;

    // 0x1805d99d8: mov r11, qword ptr [rbp - 0x10]
    r11 = v8752;

    // 0x1805d99e0: add rax, rsi
    rax = v10692;

    // 0x1805d99f5: mov rax, qword ptr [rbp - 0x40]
    rax = v4672;

    // 0x1805d99f9: imul rcx, rax
    rcx = v10725;

    // 0x1805d9a0e: imul rdx, rax
    rdx = v10741;

    // 0x1805d9a1f: imul rax, qword ptr [rbp - 0x28]
    rax = v10749;

    // 0x1805d9a38: sub rdx, rsi
    rdx = v10761;

    // 0x1805d9a4c: sub rdx, r8
    rdx = v10783;

    // 0x1805d9a61: sub rdx, r9
    rdx = v10805;

    // 0x1805d9a78: add rax, rsi
    rax = v10849;

    // 0x1805d9a7b: add rax, r8
    rax = v10857;

    // 0x1805d9a7e: add rax, r9
    rax = v10865;

    // 0x1805d9a81: add rax, r10
    rax = v10873;

    // 0x1805d9a9c: pop rbp
    rbp = v2057;

    // 0x1803ccd94: mov rsp, r12
    rsp = v10576;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9453;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9653;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10037;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10099;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10403;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v10454;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180076e87: mov rbx, r9
    rbx = v10961;

    // 0x180076e8a: mov rsi, r8
    rsi = v10939;

    // 0x180076e8d: mov rdi, rdx
    rdi = v10949;

    // 0x180076e90: mov rax, rcx
    rax = v10947;

    // 0x180076e9d: mov r8, r9
    r8 = v10961;

    // 0x180076ea0: imul r8, rdx
    r8 = t94;

    // 0x180076ea4: mov r12, r8
    r12 = v11103;

    // 0x180076ea7: shr r12, 0x20
    r12 = t95;

    // 0x180076eab: mov rcx, r8
    rcx = v11103;

    // 0x180076eae: shr rcx, 0x3c
    rcx = t96;

    // 0x180076eb2: shr r12, cl
    r12 = t97;

    // 0x180076eb5: xor r12, r8
    r12 = t98;

    // 0x180076eb8: imul r12, rdx
    r12 = t99;

    // 0x180076ebc: xor r12, r9
    r12 = t100;

    // 0x180076ebf: shl rax, 0x2b
    rax = t101;

    // 0x180076ec3: or rdi, rax
    rdi = t102;

    // 0x180076eca: sub r14, qword ptr [rsi]
    r14 = v11164;

    // 0x180076ed7: imul rax, r12
    rax = t103;

    // 0x180076ee5: xor rcx, r9
    rcx = t104;

    // 0x180076ee8: xor rcx, rax
    rcx = t105;

    // 0x180076ef5: imul rax, r12
    rax = t106;

    // 0x180076f00: sub r8, rax
    r8 = t107;

    // 0x180076f03: mov rdx, rdi
    rdx = v11157;

    // 0x180076f06: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee7f = t115;
    *(uint8_t*)0x7fff001fee7e = t116;
    *(uint8_t*)0x7fff001fee7d = t117;
    *(uint8_t*)0x7fff001fee7c = t118;
    *(uint8_t*)0x7fff001fee7b = t119;
    *(uint8_t*)0x7fff001fee7a = t120;
    *(uint8_t*)0x7fff001fee79 = t121;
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
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint8_t*)0x7fff001feebf = t129;
    *(uint8_t*)0x7fff001feebe = t130;
    *(uint8_t*)0x7fff001feebd = t131;
    *(uint8_t*)0x7fff001feebc = t132;
    *(uint8_t*)0x7fff001feebb = t133;
    *(uint8_t*)0x7fff001feeba = t134;
    *(uint8_t*)0x7fff001feeb9 = t135;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t136;
    *(uint8_t*)0x7fff001feec6 = t137;
    *(uint8_t*)0x7fff001feec5 = t138;
    *(uint8_t*)0x7fff001feec4 = t139;
    *(uint8_t*)0x7fff001feec3 = t140;
    *(uint8_t*)0x7fff001feec2 = t141;
    *(uint8_t*)0x7fff001feec1 = t142;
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
    *(uint8_t*)0x7fff001feee7 = t143;
    *(uint8_t*)0x7fff001feee6 = t144;
    *(uint8_t*)0x7fff001feee5 = t145;
    *(uint8_t*)0x7fff001feee4 = t146;
    *(uint8_t*)0x7fff001feee3 = t147;
    *(uint8_t*)0x7fff001feee2 = t148;
    *(uint8_t*)0x7fff001feee1 = t149;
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
    *(uint8_t*)0x7fff001feeff = t150;
    *(uint8_t*)0x7fff001feefe = t151;
    *(uint8_t*)0x7fff001feefd = t152;
    *(uint8_t*)0x7fff001feefc = t153;
    *(uint8_t*)0x7fff001feefb = t154;
    *(uint8_t*)0x7fff001feefa = t155;
    *(uint8_t*)0x7fff001feef9 = t156;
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
    *(uint8_t*)0x7fff001fef0f = t157;
    *(uint8_t*)0x7fff001fef0e = t158;
    *(uint8_t*)0x7fff001fef0d = t159;
    *(uint8_t*)0x7fff001fef0c = t160;
    *(uint8_t*)0x7fff001fef0b = t161;
    *(uint8_t*)0x7fff001fef0a = t162;
    *(uint8_t*)0x7fff001fef09 = t163;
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
    *(uint8_t*)0x7fff001fef37 = t164;
    *(uint8_t*)0x7fff001fef36 = t165;
    *(uint8_t*)0x7fff001fef35 = t166;
    *(uint8_t*)0x7fff001fef34 = t167;
    *(uint8_t*)0x7fff001fef33 = t168;
    *(uint8_t*)0x7fff001fef32 = t169;
    *(uint8_t*)0x7fff001fef31 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef7f = t178;
    *(uint8_t*)0x7fff001fef7e = t179;
    *(uint8_t*)0x7fff001fef7d = t180;
    *(uint8_t*)0x7fff001fef7c = t181;
    *(uint8_t*)0x7fff001fef7b = t182;
    *(uint8_t*)0x7fff001fef7a = t183;
    *(uint8_t*)0x7fff001fef79 = t184;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t185;
    *(uint8_t*)0x7fff001fefbe = t186;
    *(uint8_t*)0x7fff001fefbd = t187;
    *(uint8_t*)0x7fff001fefbc = t188;
    *(uint8_t*)0x7fff001fefbb = t189;
    *(uint8_t*)0x7fff001fefba = t190;
    *(uint8_t*)0x7fff001fefb9 = t191;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ee21b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c3fcd0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c3fce1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805d8227: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805d8236: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x72;
    *(uint8_t*)0x7fff001fed3e = 0x3b;
    *(uint8_t*)0x7fff001fed3d = 0xb2;
    *(uint8_t*)0x7fff001fed3c = 0x4e;
    *(uint8_t*)0x7fff001fed3b = 0x6e;
    *(uint8_t*)0x7fff001fed3a = 0xfb;
    *(uint8_t*)0x7fff001fed39 = 0x33;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1805d8245: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t192;
    *(uint8_t*)0x7fff001fed36 = t193;
    *(uint8_t*)0x7fff001fed35 = t194;
    *(uint8_t*)0x7fff001fed34 = t195;
    *(uint8_t*)0x7fff001fed33 = t196;
    *(uint8_t*)0x7fff001fed32 = t197;
    *(uint8_t*)0x7fff001fed31 = t198;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x1805d8266: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe31b0d9f310e5a1;

    // 0x1805d8269: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1805d8277: cmp r14, rax
    *(bytes<0>*)<sym> = 0x108c9b34b48146e5;

    // 0x1805d828a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe31b0d9f310e5a2;

    // 0x1805d829d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x108c9b34b48146e6;

    // 0x1805d82a6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x1805d82ea: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t199;
    *(uint8_t*)0x7fff001fed6e = t200;
    *(uint8_t*)0x7fff001fed6d = t201;
    *(uint8_t*)0x7fff001fed6c = t202;
    *(uint8_t*)0x7fff001fed6b = t203;
    *(uint8_t*)0x7fff001fed6a = t204;
    *(uint8_t*)0x7fff001fed69 = t205;
    *(uint64_t*)0x7fff001fed68 = v2974;

    // 0x1805d82fd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t206;
    *(uint8_t*)0x7fff001fecfe = t207;
    *(uint8_t*)0x7fff001fecfd = t208;
    *(uint8_t*)0x7fff001fecfc = t209;
    *(uint8_t*)0x7fff001fecfb = t210;
    *(uint8_t*)0x7fff001fecfa = t211;
    *(uint8_t*)0x7fff001fecf9 = t212;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1805d8309: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v3012;

    // 0x1805d8315: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t213;
    *(uint8_t*)0x7fff001fecf6 = t214;
    *(uint8_t*)0x7fff001fecf5 = t215;
    *(uint8_t*)0x7fff001fecf4 = t216;
    *(uint8_t*)0x7fff001fecf3 = t217;
    *(uint8_t*)0x7fff001fecf2 = t218;
    *(uint8_t*)0x7fff001fecf1 = t219;
    *(uint64_t*)0x7fff001fecf0 = v3025;

    // 0x1805d8324: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t220;
    *(uint8_t*)0x7fff001fecee = t221;
    *(uint8_t*)0x7fff001feced = t222;
    *(uint8_t*)0x7fff001fecec = t223;
    *(uint8_t*)0x7fff001feceb = t224;
    *(uint8_t*)0x7fff001fecea = t225;
    *(uint8_t*)0x7fff001fece9 = t226;
    *(uint64_t*)0x7fff001fece8 = v3038;

    // 0x1805d833b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t227;
    *(uint8_t*)0x7fff001fecde = t228;
    *(uint8_t*)0x7fff001fecdd = t229;
    *(uint8_t*)0x7fff001fecdc = t230;
    *(uint8_t*)0x7fff001fecdb = t231;
    *(uint8_t*)0x7fff001fecda = t232;
    *(uint8_t*)0x7fff001fecd9 = t233;
    *(uint64_t*)0x7fff001fecd8 = v3053;

    // 0x1805d8342: mov eax, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t234;

    // 0x1805d834a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t168;
    *(uint8_t*)0x7fff001fee12 = t169;
    *(uint8_t*)0x7fff001fee11 = t170;
    *(uint32_t*)0x7fff001fee10 = v3066;

    // 0x1805d8355: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t235;
    *(uint8_t*)0x7fff001fed46 = t236;
    *(uint8_t*)0x7fff001fed45 = t237;
    *(uint8_t*)0x7fff001fed44 = t238;
    *(uint8_t*)0x7fff001fed43 = t239;
    *(uint8_t*)0x7fff001fed42 = t240;
    *(uint8_t*)0x7fff001fed41 = t241;
    *(uint64_t*)0x7fff001fed40 = v3076;

    // 0x1805d8364: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t242;
    *(uint8_t*)0x7fff001fee0e = t243;
    *(uint8_t*)0x7fff001fee0d = t244;
    *(uint8_t*)0x7fff001fee0c = t245;
    *(uint8_t*)0x7fff001fee0b = t246;
    *(uint8_t*)0x7fff001fee0a = t247;
    *(uint8_t*)0x7fff001fee09 = t248;
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x1805d8370: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3102;

    // 0x1805d837f: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3115;

    // 0x1805d838e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3128;

    // 0x1805d83e8: mov dword ptr [rsi + rdx], r13d
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint32_t*)0x7fff001ff068 = 0x0;

    // 0x1805d83fc: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3156;

    // 0x1805d8424: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v3145;

    // 0x1805d842e: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t249;
    *(uint8_t*)0x7fff001fed06 = t250;
    *(uint8_t*)0x7fff001fed05 = t251;
    *(uint8_t*)0x7fff001fed04 = t252;
    *(uint8_t*)0x7fff001fed03 = t253;
    *(uint8_t*)0x7fff001fed02 = t254;
    *(uint8_t*)0x7fff001fed01 = t255;
    *(uint64_t*)0x7fff001fed00 = v3291;

    // 0x1805d8446: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3321;

    // 0x1805d8457: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x93;
    *(uint8_t*)0x7fff001fece6 = 0x58;
    *(uint8_t*)0x7fff001fece5 = 0x4c;
    *(uint8_t*)0x7fff001fece4 = 0x98;
    *(uint8_t*)0x7fff001fece3 = 0xe9;
    *(uint8_t*)0x7fff001fece2 = 0x3b;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3338;

    // 0x1805d846d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x27;
    *(uint8_t*)0x7fff001fed26 = 0x74;
    *(uint8_t*)0x7fff001fed25 = 0x45;
    *(uint8_t*)0x7fff001fed24 = 0xda;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0x20;
    *(uint8_t*)0x7fff001fed21 = 0x9a;
    *(uint64_t*)0x7fff001fed20 = v3365;

    // 0x1805d8478: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3384;

    // 0x1805d84b6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3435;

    // 0x1805d84d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t256;
    *(uint8_t*)0x7fff001fedee = t257;
    *(uint8_t*)0x7fff001feded = t258;
    *(uint8_t*)0x7fff001fedec = t259;
    *(uint8_t*)0x7fff001fedeb = t260;
    *(uint8_t*)0x7fff001fedea = t261;
    *(uint8_t*)0x7fff001fede9 = t262;
    *(uint64_t*)0x7fff001fede8 = v3473;

    // 0x1805d84f8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t263;
    *(uint8_t*)0x7fff001fedc6 = t264;
    *(uint8_t*)0x7fff001fedc5 = t265;
    *(uint8_t*)0x7fff001fedc4 = t266;
    *(uint8_t*)0x7fff001fedc3 = t267;
    *(uint8_t*)0x7fff001fedc2 = t268;
    *(uint8_t*)0x7fff001fedc1 = t269;
    *(uint64_t*)0x7fff001fedc0 = v3511;

    // 0x1805d8519: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t270;
    *(uint8_t*)0x7fff001fedce = t271;
    *(uint8_t*)0x7fff001fedcd = t272;
    *(uint8_t*)0x7fff001fedcc = t273;
    *(uint8_t*)0x7fff001fedcb = t274;
    *(uint8_t*)0x7fff001fedca = t275;
    *(uint8_t*)0x7fff001fedc9 = t276;
    *(uint64_t*)0x7fff001fedc8 = v3549;

    // 0x1805d851d: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1805d853a: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1805d8553: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3627;

    // 0x1805d8577: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t277;
    *(uint8_t*)0x7fff001fedf6 = t278;
    *(uint8_t*)0x7fff001fedf5 = t279;
    *(uint8_t*)0x7fff001fedf4 = t280;
    *(uint8_t*)0x7fff001fedf3 = t281;
    *(uint8_t*)0x7fff001fedf2 = t282;
    *(uint8_t*)0x7fff001fedf1 = t283;
    *(uint64_t*)0x7fff001fedf0 = v3669;

    // 0x1805d8583: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3690;

    // 0x1805d858a: sub eax, esi
    *(bytes<0>*)<sym> = t284;

    // 0x1805d858c: add eax, 0xdbefc2b1
    *(bytes<0>*)<sym> = t285;

    // 0x1805d8597: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t168;
    *(uint8_t*)0x7fff001fed8a = t169;
    *(uint8_t*)0x7fff001fed89 = t170;
    *(uint32_t*)0x7fff001fed88 = v3066;

    // 0x1805d85c7: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3788;

    // 0x1805d85e8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3818;

    // 0x1805d860c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v3856;

    // 0x1805d8652: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3934;

    // 0x1805d866a: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3289;

    // 0x1805d8693: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4022;

    // 0x1805d8719: add qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = 0x7fff001ff064;

    // 0x1805d8725: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4179;

    // 0x1805d8731: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4196;

    // 0x1805d8741: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0xa4851dee;

    // 0x1805d874b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t293;
    *(uint8_t*)0x7fff001fee0e = t294;
    *(uint8_t*)0x7fff001fee0d = t295;
    *(uint8_t*)0x7fff001fee0c = t296;
    *(uint8_t*)0x7fff001fee0b = t297;
    *(uint8_t*)0x7fff001fee0a = t298;
    *(uint8_t*)0x7fff001fee09 = t299;
    *(uint64_t*)0x7fff001fee08 = v4237;

    // 0x1805d8753: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4256;

    // 0x1805d875e: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4279;

    // 0x1805d8777: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4318;

    // 0x1805d877b: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4294;

    // 0x1805d8786: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4348;

    // 0x1805d878a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x75;
    *(uint8_t*)0x7fff001feda6 = 0x8;
    *(uint8_t*)0x7fff001feda5 = 0xa5;
    *(uint8_t*)0x7fff001feda4 = 0x38;
    *(uint8_t*)0x7fff001feda3 = 0x5b;
    *(uint8_t*)0x7fff001feda2 = 0x7b;
    *(uint8_t*)0x7fff001feda1 = 0x29;
    *(uint64_t*)0x7fff001feda0 = v2820;

    // 0x1805d87ab: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4401;

    // 0x1805d884e: mov dword ptr [rdi + rcx], ebx
    *(uint8_t*)0x7fff001ff067 = t168;
    *(uint8_t*)0x7fff001ff066 = t169;
    *(uint8_t*)0x7fff001ff065 = t170;
    *(uint8_t*)0x7fff001ff064 = t300;
    *(uint32_t*)0x7fff001ff064 = v3066;

    // 0x1805d8866: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8873: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4672;

    // 0x1805d887e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4690;

    // 0x1805d8895: mov eax, r9d
    *(bytes<0>*)<sym> = t301;

    // 0x1805d8898: and eax, edi
    *(bytes<0>*)<sym> = t302;

    // 0x1805d889a: lea esi, [r9 + 0x10]
    *(bytes<0>*)<sym> = t303;

    // 0x1805d889e: and esi, edi
    *(bytes<0>*)<sym> = t304;

    // 0x1805d88a7: mov ebx, edx
    *(bytes<0>*)<sym> = t305;

    // 0x1805d88a9: and ebx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x1805d88ab: cmp esi, eax
    *(bytes<0>*)<sym> = t307;

    // 0x1805d88ad: adc edx, 0
    *(bytes<0>*)<sym> = t308;

    // 0x1805d88b9: and eax, edi
    *(bytes<0>*)<sym> = t309;

    // 0x1805d88c5: mov r9d, edx
    *(bytes<0>*)<sym> = t310;

    // 0x1805d88c8: and r9d, edi
    *(bytes<0>*)<sym> = t311;

    // 0x1805d88cb: cmp eax, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x1805d88cd: adc edx, 0
    *(bytes<0>*)<sym> = t313;

    // 0x1805d88e8: mov qword ptr [rax + rbx], r10
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0xa;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v4845;

    // 0x1805d8902: and eax, edi
    *(bytes<0>*)<sym> = t314;

    // 0x1805d890b: cmp r9d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x1805d8927: movups xmmword ptr [rax + r13], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x27;
    *(uint8_t*)0x7fff001fed56 = 0x74;
    *(uint8_t*)0x7fff001fed55 = 0x45;
    *(uint8_t*)0x7fff001fed54 = 0xda;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint128_t*)0x7fff001fed50 = 0x277445dac7209a0e;

    // 0x1805d8943: mov dword ptr [r9 + rdi], eax
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x1;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x2;
    *(uint32_t*)0x7fff001ff148 = 0x10002;

    // 0x1805d8951: movzx eax, bl
    *(bytes<0>*)<sym> = t316;
    *(bytes<0>*)<sym> = t317;

    // 0x1805d8994: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1805d89b1: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x1805d89bc: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5120;

    // 0x1805d89db: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1805d8a13: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5226;

    // 0x1805d8a1e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5309;

    // 0x1805d8a40: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8a47: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8a68: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1805d8a82: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8a8c: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8aa2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8ab8: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8adf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5662;

    // 0x1805d8ae8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5681;

    // 0x1805d8af7: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b03: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b10: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b22: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5777;

    // 0x1805d8b34: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b42: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b5e: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5901;

    // 0x1805d8c95: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6300;

    // 0x1805d8d19: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x7f;
    *(uint8_t*)0x7fff001fed8e = 0x4;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0xd;
    *(uint8_t*)0x7fff001fed8a = 0xd9;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v6452;

    // 0x1805d8dda: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6665;

    // 0x1805d8dfc: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6698;

    // 0x1805d8e55: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x1ee20fb1c24de1a9;

    // 0x1805d8e6c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6824;

    // 0x1805d8e9f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x4b;
    *(uint8_t*)0x7fff001fed0e = 0x40;
    *(uint8_t*)0x7fff001fed0d = 0x92;
    *(uint8_t*)0x7fff001fed0c = 0xa7;
    *(uint8_t*)0x7fff001fed0b = 0x68;
    *(uint8_t*)0x7fff001fed0a = 0xa8;
    *(uint8_t*)0x7fff001fed09 = 0x2b;
    *(uint64_t*)0x7fff001fed08 = v6895;

    // 0x1805d8ec6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6945;

    // 0x1805d8eee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x3f;
    *(uint8_t*)0x7fff001fed96 = 0xab;
    *(uint8_t*)0x7fff001fed95 = 0x78;
    *(uint8_t*)0x7fff001fed94 = 0xa2;
    *(uint8_t*)0x7fff001fed93 = 0x77;
    *(uint8_t*)0x7fff001fed92 = 0x70;
    *(uint8_t*)0x7fff001fed91 = 0x45;
    *(uint64_t*)0x7fff001fed90 = v6997;

    // 0x1805d8f08: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6816;

    // 0x1805d8f10: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8f27: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8f49: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8f98: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8faf: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8fb7: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8fd7: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8fe3: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d9003: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0xffe003ff;

    // 0x1805d9012: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x1805d9026: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x1805d90d6: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7638;

    // 0x1805d916f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7956;

    // 0x1805d928f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8272;

    // 0x1805d929e: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805d930b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d9311: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1805d934d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d9397: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d939e: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1805d93d5: mov word ptr [rsi + rcx], ax
    *(uint8_t*)0x7fff001fed51 = 0x1d;
    *(uint16_t*)0x7fff001fed50 = 0x1dee;

    // 0x1805d9437: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x5d;
    *(uint8_t*)0x7fff001fedee = 0x66;
    *(uint8_t*)0x7fff001feded = 0xe7;
    *(uint8_t*)0x7fff001fedec = 0xf6;
    *(uint8_t*)0x7fff001fedeb = 0xb3;
    *(uint8_t*)0x7fff001fedea = 0x18;
    *(uint8_t*)0x7fff001fede9 = 0xe1;
    *(uint64_t*)0x7fff001fede8 = v8754;

    // 0x1805d946b: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d9473: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d9497: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d94b1: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d94f5: cmp dword ptr [rbp - 0x68], r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d94fe: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d9523: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d953d: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d95ec: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8752;

    // 0x1805d95fe: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x5d;
    *(uint8_t*)0x7fff001fee46 = 0x66;
    *(uint8_t*)0x7fff001fee45 = 0xe7;
    *(uint8_t*)0x7fff001fee44 = 0xf6;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0x18;
    *(uint8_t*)0x7fff001fee41 = 0xe1;
    *(uint64_t*)0x7fff001fee40 = v8762;

    // 0x1805d9602: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t318;
    *(uint8_t*)0x7fff001fee7e = t319;
    *(uint8_t*)0x7fff001fee7d = t320;
    *(uint8_t*)0x7fff001fee7c = t321;
    *(uint8_t*)0x7fff001fee7b = t322;
    *(uint8_t*)0x7fff001fee7a = t323;
    *(uint8_t*)0x7fff001fee79 = t324;
    *(uint64_t*)0x7fff001fee78 = v9453;

    // 0x1805d968d: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t325;
    *(uint8_t*)0x7fff001feebe = t326;
    *(uint8_t*)0x7fff001feebd = t327;
    *(uint8_t*)0x7fff001feebc = t328;
    *(uint8_t*)0x7fff001feebb = t329;
    *(uint8_t*)0x7fff001feeba = t330;
    *(uint8_t*)0x7fff001feeb9 = t331;
    *(uint64_t*)0x7fff001feeb8 = v9653;

    // 0x1805d96a7: cmp r10d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d96c2: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d97b1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t332;
    *(uint8_t*)0x7fff001feec6 = t333;
    *(uint8_t*)0x7fff001feec5 = t334;
    *(uint8_t*)0x7fff001feec4 = t335;
    *(uint8_t*)0x7fff001feec3 = t336;
    *(uint8_t*)0x7fff001feec2 = t337;
    *(uint8_t*)0x7fff001feec1 = t338;
    *(uint64_t*)0x7fff001feec0 = v10037;

    // 0x1805d9802: mov qword ptr [rdi + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t339;
    *(uint8_t*)0x7fff001feefe = t340;
    *(uint8_t*)0x7fff001feefd = t341;
    *(uint8_t*)0x7fff001feefc = t342;
    *(uint8_t*)0x7fff001feefb = t343;
    *(uint8_t*)0x7fff001feefa = t344;
    *(uint8_t*)0x7fff001feef9 = t345;
    *(uint64_t*)0x7fff001feef8 = v10099;

    // 0x1805d98dc: mov qword ptr [rsi + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t346;
    *(uint8_t*)0x7fff001fef0e = t347;
    *(uint8_t*)0x7fff001fef0d = t348;
    *(uint8_t*)0x7fff001fef0c = t349;
    *(uint8_t*)0x7fff001fef0b = t350;
    *(uint8_t*)0x7fff001fef0a = t351;
    *(uint8_t*)0x7fff001fef09 = t352;
    *(uint64_t*)0x7fff001fef08 = v10403;

    // 0x1805d98fd: mov qword ptr [rsi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10454;

    // 0x1805d996a: mov qword ptr [rsi + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v10568;

    // 0x1805d9971: mov qword ptr [rsi + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10560;

    // 0x1805d99e3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10706;

    // 0x1803ccd97: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1803ccd9c;

    // 0x1803ccda4: call 0x180076e7a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1803ccda9;

    // 0x180076e7a: push r15
    *(uint8_t*)0x7fff001feff7 = t353;
    *(uint8_t*)0x7fff001feff6 = t354;
    *(uint8_t*)0x7fff001feff5 = t355;
    *(uint8_t*)0x7fff001feff4 = t356;
    *(uint8_t*)0x7fff001feff3 = t357;
    *(uint8_t*)0x7fff001feff2 = t358;
    *(uint8_t*)0x7fff001feff1 = t359;
    *(uint64_t*)0x7fff001feff0 = v10955;

    // 0x180076e7c: push r14
    *(uint8_t*)0x7fff001fefef = t360;
    *(uint8_t*)0x7fff001fefee = t361;
    *(uint8_t*)0x7fff001fefed = t362;
    *(uint8_t*)0x7fff001fefec = t363;
    *(uint8_t*)0x7fff001fefeb = t364;
    *(uint8_t*)0x7fff001fefea = t365;
    *(uint8_t*)0x7fff001fefe9 = t366;
    *(uint64_t*)0x7fff001fefe8 = v10959;

    // 0x180076e7e: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10969;

    // 0x180076e80: push rsi
    *(uint8_t*)0x7fff001fefdf = t367;
    *(uint8_t*)0x7fff001fefde = t368;
    *(uint8_t*)0x7fff001fefdd = t369;
    *(uint8_t*)0x7fff001fefdc = t370;
    *(uint8_t*)0x7fff001fefdb = t371;
    *(uint8_t*)0x7fff001fefda = t372;
    *(uint8_t*)0x7fff001fefd9 = t373;
    *(uint64_t*)0x7fff001fefd8 = v10975;

    // 0x180076e81: push rdi
    *(uint8_t*)0x7fff001fefd7 = t374;
    *(uint8_t*)0x7fff001fefd6 = t375;
    *(uint8_t*)0x7fff001fefd5 = t376;
    *(uint8_t*)0x7fff001fefd4 = t377;
    *(uint8_t*)0x7fff001fefd3 = t378;
    *(uint8_t*)0x7fff001fefd2 = t379;
    *(uint8_t*)0x7fff001fefd1 = t380;
    *(uint64_t*)0x7fff001fefd0 = v10933;

    // 0x180076e82: push rbx
    *(uint8_t*)0x7fff001fefcf = t381;
    *(uint8_t*)0x7fff001fefce = t382;
    *(uint8_t*)0x7fff001fefcd = t383;
    *(uint8_t*)0x7fff001fefcc = t384;
    *(uint8_t*)0x7fff001fefcb = t385;
    *(uint8_t*)0x7fff001fefca = t386;
    *(uint8_t*)0x7fff001fefc9 = t387;
    *(uint64_t*)0x7fff001fefc8 = v10967;

    // 0x180076f06: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x7;
    *(uint8_t*)0x7fff001fef89 = 0x6f;
    *(uint64_t*)0x7fff001fef88 = 0x180076f09;

    // 0x298499157ffdbb1d: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t388;
    *(uint8_t*)0x94586f5f22e6c5cb = t388;

    // 0x298499157ffdbb1f: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t389;
    *(uint8_t*)0x94586f5f22e6c5cb = t389;

    // 0x298499157ffdbb21: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t390;
    *(uint8_t*)0x94586f5f22e6c5cb = t390;

    // 0x298499157ffdbb23: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t391;
    *(uint8_t*)0x94586f5f22e6c5cb = t391;

    // 0x298499157ffdbb25: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t392;
    *(uint8_t*)0x94586f5f22e6c5cb = t392;

    // 0x298499157ffdbb27: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t393;
    *(uint8_t*)0x94586f5f22e6c5cb = t393;

    // 0x298499157ffdbb29: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t394;
    *(uint8_t*)0x94586f5f22e6c5cb = t394;

    // 0x298499157ffdbb2b: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t395;
    *(uint8_t*)0x94586f5f22e6c5cb = t395;

    // 0x298499157ffdbb2d: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t396;
    *(uint8_t*)0x94586f5f22e6c5cb = t396;

    // 0x298499157ffdbb2f: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t397;
    *(uint8_t*)0x94586f5f22e6c5cb = t397;

    // 0x298499157ffdbb31: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t398;
    *(uint8_t*)0x94586f5f22e6c5cb = t398;

    // 0x298499157ffdbb33: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t399;
    *(uint8_t*)0x94586f5f22e6c5cb = t399;

    // 0x298499157ffdbb35: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t400;
    *(uint8_t*)0x94586f5f22e6c5cb = t400;

    // 0x298499157ffdbb37: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t401;
    *(uint8_t*)0x94586f5f22e6c5cb = t401;

    // 0x298499157ffdbb39: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t402;
    *(uint8_t*)0x94586f5f22e6c5cb = t402;

    // 0x298499157ffdbb3b: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t403;
    *(uint8_t*)0x94586f5f22e6c5cb = t403;

    // 0x298499157ffdbb3d: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t404;
    *(uint8_t*)0x94586f5f22e6c5cb = t404;

    // 0x298499157ffdbb3f: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t405;
    *(uint8_t*)0x94586f5f22e6c5cb = t405;

    // 0x298499157ffdbb41: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t406;
    *(uint8_t*)0x94586f5f22e6c5cb = t406;

    // 0x298499157ffdbb43: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t407;
    *(uint8_t*)0x94586f5f22e6c5cb = t407;

    // 0x298499157ffdbb45: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t408;
    *(uint8_t*)0x94586f5f22e6c5cb = t408;

    // 0x298499157ffdbb47: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t409;
    *(uint8_t*)0x94586f5f22e6c5cb = t409;

    // 0x298499157ffdbb49: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t410;
    *(uint8_t*)0x94586f5f22e6c5cb = t410;

    // 0x298499157ffdbb4b: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t411;
    *(uint8_t*)0x94586f5f22e6c5cb = t411;

    // 0x298499157ffdbb4d: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t412;
    *(uint8_t*)0x94586f5f22e6c5cb = t412;

    // 0x298499157ffdbb4f: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t413;
    *(uint8_t*)0x94586f5f22e6c5cb = t413;

    // 0x298499157ffdbb51: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t414;
    *(uint8_t*)0x94586f5f22e6c5cb = t414;

    // 0x298499157ffdbb53: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t415;
    *(uint8_t*)0x94586f5f22e6c5cb = t415;

    // 0x298499157ffdbb55: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t416;
    *(uint8_t*)0x94586f5f22e6c5cb = t416;

    // 0x298499157ffdbb57: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t417;
    *(uint8_t*)0x94586f5f22e6c5cb = t417;

    // 0x298499157ffdbb59: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t418;
    *(uint8_t*)0x94586f5f22e6c5cb = t418;

    // 0x298499157ffdbb5b: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t419;
    *(uint8_t*)0x94586f5f22e6c5cb = t419;

    // 0x298499157ffdbb5d: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t420;
    *(uint8_t*)0x94586f5f22e6c5cb = t420;

    // 0x298499157ffdbb5f: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t421;
    *(uint8_t*)0x94586f5f22e6c5cb = t421;

    // 0x298499157ffdbb61: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t422;
    *(uint8_t*)0x94586f5f22e6c5cb = t422;

    // 0x298499157ffdbb63: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t423;
    *(uint8_t*)0x94586f5f22e6c5cb = t423;

    // 0x298499157ffdbb65: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t424;
    *(uint8_t*)0x94586f5f22e6c5cb = t424;

    // 0x298499157ffdbb67: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t425;
    *(uint8_t*)0x94586f5f22e6c5cb = t425;

    // 0x298499157ffdbb69: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t426;
    *(uint8_t*)0x94586f5f22e6c5cb = t426;

    // 0x298499157ffdbb6b: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t427;
    *(uint8_t*)0x94586f5f22e6c5cb = t427;

    // 0x298499157ffdbb6d: add byte ptr [rax], al
    *(uint8_t*)0x94586f5f22e6c5cb = t428;
    *(uint8_t*)0x94586f5f22e6c5cb = t428;
```
