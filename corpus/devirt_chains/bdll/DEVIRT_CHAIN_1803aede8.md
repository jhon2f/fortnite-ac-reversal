# Devirtualized pseudocode — chain bdll_1803aede8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aede8` |
| seed | `0x28ef927174cff9d5` |
| insns_emulated | `3256` |
| expected_insns | `758` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd57e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 771 |
| raw mem_writes | 5844 |
| stmts after lifting | 1927 |
| constant-only writes before fold | 1100 |
| constant-only writes after fold  | 1100 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd580
```

## CSE common sub-expressions

```
    t1 = (v3192 - v3194)
    t2 = (v3229 + v2880)
    t3 = (v3233 - v3141)
    t4 = (v3272 - v3194)
    t5 = (v3293 + v2880)
    t6 = (v3297 - v3141)
    t7 = (v3466 >> 0x30)
    t8 = zext<?>(v3482)
    t9 = (v3492 << 0x30)
   t10 = (v3507 & v3089)
   t11 = (v3509 | v3500)
   t12 = (v3373 ^ v3602)
   t13 = (v3606 * v3602)
   t14 = (v3617 >> 0x3c)
   t15 = (v3626 >> 0x20)
   t16 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t17 = (v3644 ^ v3642)
   t18 = (v3648 * v3642)
   t19 = (v3659 >> 0x3c)
   t20 = (v3668 >> 0x20)
   t21 = (v3670 >> (zext<64>(extract<7:0>(v3661)) & 0x3f))
   t22 = (v3635 ^ v3613)
   t23 = (v3684 * v3602)
   t24 = (v3677 ^ v3655)
   t25 = (v3695 * v3642)
   t26 = (v3691 ^ v3702)
   t27 = (v3713 ^ v3706)
   t28 = (v3724 ^ v3722)
   t29 = (v3726 * v3722)
   t30 = (v3737 >> 0x3c)
   t31 = (v3746 >> 0x20)
   t32 = (v3748 >> (zext<64>(extract<7:0>(v3739)) & 0x3f))
   t33 = (v3755 ^ v3733)
   t34 = (v3762 * v3722)
   t35 = (v3769 ^ v3702)
   t36 = (v3780 ^ v3773)
   t37 = (v3782 | v3715)
   t38 = concat(0x0, ((v3873 == 1) ? 0x1 : 0x0))
   t39 = (v3879 ^ v3877)
   t40 = (v3892 * v3877)
   t41 = (v3903 >> 0x3c)
   t42 = (v3912 >> 0x20)
   t43 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t44 = (v3921 ^ v3899)
   t45 = (v3928 * v3877)
   t46 = (v3935 ^ v3702)
   t47 = concat(0x0, ((v3954 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3960)
   t49 = (v3983 ^ v3981)
   t50 = (v3985 * v3981)
   t51 = (v3996 >> 0x3c)
   t52 = (v4005 >> 0x20)
   t53 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t54 = (v4014 ^ v3992)
   t55 = (v4021 * v3981)
   t56 = (v4028 ^ v3702)
   t57 = (v4100 + v4052)
   t58 = (v4102 * v3968)
   t59 = (v4525 - v4388)
   t60 = (v4561 - v4559)
   t61 = (v4618 - v4610)
   t62 = (v4934 - v4388)
   t63 = (v4968 + v4960)
   t64 = (v5011 - v5003)
   t65 = (v5003 + v3360)
   t66 = (v5029 + v5021)
   t67 = (v5086 - v5088)
   t68 = (v5104 * v5090)
   t69 = (v5088 + v5111)
   t70 = (v5123 - v5115)
   t71 = (v5090 - v5139)
   t72 = (v5155 - v5133)
   t73 = (v5382 | v5102)
   t74 = (v5403 - v5395)
   t75 = (v5413 + v5405)
   t76 = (v5602 - v5604)
   t77 = (v5648 * v5606)
   t78 = (v5655 + v5604)
   t79 = zext<?>(v5981)
   t80 = zext<?>(v5984)
   t81 = zext<?>(v5992)
   t82 = zext<?>(v5995)
   t83 = (v6003 >> 0x1a)
   t84 = zext<?>(v6012)
   t85 = zext<?>(v6015)
   t86 = zext<?>(v6031)
   t87 = zext<?>(v6040)
   t88 = zext<?>(v6048)
   t89 = zext<?>(v6056)
   t90 = zext<?>(v6072)
   t91 = (v6083 + v4032)
   t92 = zext<?>(v6105)
   t93 = (v5979 >> 0x34)
   t94 = concat(extract<63:16>(v6113), (extract<15:0>(v6113) + zext<?>(v6122)))
   t95 = zext<?>(v6232)
   t96 = zext<?>(v6240)
   t97 = zext<?>(v6248)
   t98 = zext<?>(v6261)
   t99 = (v6091 >> 0x20)
  t100 = zext<?>(v6306)
  t101 = zext<?>(v6319)
  t102 = zext<?>(v6348)
  t103 = (v6417 * v6419)
  t104 = (v6425 * v6419)
  t105 = (v6431 + v6427)
  t106 = (v6453 + v6445)
  t107 = (v6475 + v6467)
  t108 = (v6497 + v6489)
  t109 = (v6421 + v6284)
  t110 = (v6551 + v6543)
  t111 = (v6553 + v6130)
  t112 = (v6759 * v6757)
  t113 = (v6765 >> 0x20)
  t114 = (v6774 >> 0x3c)
  t115 = (v6767 >> (zext<64>(extract<7:0>(v6776)) & 0x3f))
  t116 = (v6783 ^ v6761)
  t117 = (v6790 * v6757)
  t118 = (v6797 ^ v6755)
  t119 = (v6808 * v6801)
  t120 = -(v6810)
  t121 = (v6826 * v6801)
  t122 = -(v6828)
  t123 = (v6844 * v6801)
  t124 = -(v6846)
  t125 = (v6862 * v6801)
  t126 = -(v6864)
  t127 = (v6880 * v6801)
  t128 = (v6886 ^ v6755)
  t129 = (v6888 ^ v6882)
  t130 = (v6902 * v6801)
  t131 = (v6908 - v6904)
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v3272)
  t217 = extract<55:48>(v3272)
  t218 = extract<47:40>(v3272)
  t219 = extract<39:32>(v3272)
  t220 = extract<31:24>(v3272)
  t221 = extract<23:16>(v3272)
  t222 = extract<15:8>(v3272)
  t223 = extract<63:56>(v3388)
  t224 = extract<55:48>(v3388)
  t225 = extract<47:40>(v3388)
  t226 = extract<39:32>(v3388)
  t227 = extract<31:24>(v3388)
  t228 = extract<23:16>(v3388)
  t229 = extract<15:8>(v3388)
  t230 = extract<63:56>(v3401)
  t231 = extract<55:48>(v3401)
  t232 = extract<47:40>(v3401)
  t233 = extract<39:32>(v3401)
  t234 = extract<31:24>(v3401)
  t235 = extract<23:16>(v3401)
  t236 = extract<15:8>(v3401)
  t237 = extract<63:56>(v3414)
  t238 = extract<55:48>(v3414)
  t239 = extract<47:40>(v3414)
  t240 = extract<39:32>(v3414)
  t241 = extract<31:24>(v3414)
  t242 = extract<23:16>(v3414)
  t243 = extract<15:8>(v3414)
  t244 = extract<63:56>(v3427)
  t245 = extract<55:48>(v3427)
  t246 = extract<47:40>(v3427)
  t247 = extract<39:32>(v3427)
  t248 = extract<31:24>(v3427)
  t249 = extract<23:16>(v3427)
  t250 = extract<15:8>(v3427)
  t251 = extract<63:56>(v3089)
  t252 = extract<55:48>(v3089)
  t253 = extract<47:40>(v3089)
  t254 = extract<39:32>(v3089)
  t255 = extract<31:24>(v3089)
  t256 = extract<23:16>(v3089)
  t257 = extract<15:8>(v3089)
  t258 = extract<31:0>(v3468)
  t259 = extract<63:56>(v3516)
  t260 = extract<55:48>(v3516)
  t261 = extract<47:40>(v3516)
  t262 = extract<39:32>(v3516)
  t263 = extract<31:24>(v3516)
  t264 = extract<23:16>(v3516)
  t265 = extract<15:8>(v3516)
  t266 = extract<63:56>(v3646)
  t267 = extract<55:48>(v3646)
  t268 = extract<47:40>(v3646)
  t269 = extract<39:32>(v3646)
  t270 = extract<31:24>(v3646)
  t271 = extract<23:16>(v3646)
  t272 = extract<15:8>(v3646)
  t273 = (v3939 - v3946)
  t274 = (extract<31:0>(v3958) & extract<31:0>(v3875))
  t275 = extract<63:56>(v3961)
  t276 = extract<55:48>(v3961)
  t277 = extract<47:40>(v3961)
  t278 = extract<39:32>(v3961)
  t279 = extract<31:24>(v3960)
  t280 = extract<23:16>(v3960)
  t281 = extract<15:8>(v3960)
  t282 = extract<63:56>(v4032)
  t283 = extract<55:48>(v4032)
  t284 = extract<47:40>(v4032)
  t285 = extract<39:32>(v4032)
  t286 = extract<31:24>(v4032)
  t287 = extract<23:16>(v4032)
  t288 = extract<15:8>(v4032)
  t289 = extract<63:56>(v4388)
  t290 = extract<55:48>(v4388)
  t291 = extract<47:40>(v4388)
  t292 = extract<39:32>(v4388)
  t293 = extract<31:24>(v4388)
  t294 = extract<23:16>(v4388)
  t295 = extract<15:8>(v4388)
  t296 = extract<63:56>(v4797)
  t297 = extract<55:48>(v4797)
  t298 = extract<47:40>(v4797)
  t299 = extract<39:32>(v4797)
  t300 = extract<31:24>(v4797)
  t301 = extract<23:16>(v4797)
  t302 = extract<15:8>(v4797)
  t303 = extract<63:56>(v5067)
  t304 = extract<55:48>(v5067)
  t305 = extract<47:40>(v5067)
  t306 = extract<39:32>(v5067)
  t307 = extract<31:24>(v5067)
  t308 = extract<23:16>(v5067)
  t309 = extract<15:8>(v5067)
  t310 = extract<31:0>(v5979)
  t311 = (v5981 & 0x3ffffff)
  t312 = extract<31:0>((0x25f0 + v5979))
  t313 = (v5992 & 0x3ffffff)
  t314 = extract<31:0>(v6005)
  t315 = (v6012 & 0x3ffffff)
  t316 = (v5995 - v5984)
  t317 = (extract<31:0>(v6005) + zext<?>(v6025))
  t318 = (0x3ffffff & v6031)
  t319 = (v6031 << 0x1a)
  t320 = (v6048 | v5995)
  t321 = (v6056 + 0xd2df2e11)
  t322 = (v6040 >> 0x6)
  t323 = (v6040 - v6015)
  t324 = extract<63:56>(v6130)
  t325 = extract<55:48>(v6130)
  t326 = extract<47:40>(v6130)
  t327 = extract<39:32>(v6130)
  t328 = extract<31:24>(v6130)
  t329 = extract<23:16>(v6130)
  t330 = extract<15:8>(v6130)
  t331 = extract<63:56>(v5225)
  t332 = extract<55:48>(v5225)
  t333 = extract<47:40>(v5225)
  t334 = extract<39:32>(v5225)
  t335 = extract<31:24>(v5225)
  t336 = extract<23:16>(v5225)
  t337 = extract<15:8>(v5225)
  t338 = extract<63:56>(v5659)
  t339 = extract<55:48>(v5659)
  t340 = extract<47:40>(v5659)
  t341 = extract<39:32>(v5659)
  t342 = extract<31:24>(v5659)
  t343 = extract<23:16>(v5659)
  t344 = extract<15:8>(v5659)
  t345 = (extract<31:0>(v6224) << 0x14)
  t346 = (v6232 | v6105)
  t347 = (v6240 - extract<31:0>(v6091))
  t348 = extract<31:0>(v6091)
  t349 = extract<31:24>(v6091)
  t350 = extract<23:16>(v6091)
  t351 = extract<15:8>(v6091)
  t352 = (0x803c1123 - extract<31:0>(v6277))
  t353 = extract<31:0>(v6277)
  t354 = (0xe0b0b73e - v6319)
  t355 = extract<31:24>(v6277)
  t356 = extract<23:16>(v6277)
  t357 = extract<15:8>(v6277)
  t358 = extract<7:0>(v6277)
  t359 = extract<63:56>(v6617)
  t360 = extract<55:48>(v6617)
  t361 = extract<47:40>(v6617)
  t362 = extract<39:32>(v6617)
  t363 = extract<31:24>(v6617)
  t364 = extract<23:16>(v6617)
  t365 = extract<15:8>(v6617)
  t366 = extract<63:56>(v6621)
  t367 = extract<55:48>(v6621)
  t368 = extract<47:40>(v6621)
  t369 = extract<39:32>(v6621)
  t370 = extract<31:24>(v6621)
  t371 = extract<23:16>(v6621)
  t372 = extract<15:8>(v6621)
  t373 = extract<63:56>(v6595)
  t374 = extract<55:48>(v6595)
  t375 = extract<47:40>(v6595)
  t376 = extract<39:32>(v6595)
  t377 = extract<31:24>(v6595)
  t378 = extract<23:16>(v6595)
  t379 = extract<15:8>(v6595)
  t380 = extract<63:56>(v6629)
  t381 = extract<55:48>(v6629)
  t382 = extract<47:40>(v6629)
  t383 = extract<39:32>(v6629)
  t384 = extract<31:24>(v6629)
  t385 = extract<23:16>(v6629)
  t386 = extract<15:8>(v6629)
  t387 = extract<7:0>(v6904)
  t388 = (0x2 * extract<7:0>(v6904))
  t389 = (0x3 * extract<7:0>(v6904))
  t390 = (0x4 * extract<7:0>(v6904))
  t391 = (0x5 * extract<7:0>(v6904))
  t392 = (0x6 * extract<7:0>(v6904))
  t393 = (0x7 * extract<7:0>(v6904))
  t394 = (0x8 * extract<7:0>(v6904))
  t395 = (0x9 * extract<7:0>(v6904))
  t396 = (0xa * extract<7:0>(v6904))
  t397 = (0xb * extract<7:0>(v6904))
  t398 = (0xc * extract<7:0>(v6904))
  t399 = (0xd * extract<7:0>(v6904))
  t400 = (0xe * extract<7:0>(v6904))
  t401 = (0xf * extract<7:0>(v6904))
  t402 = (0x10 * extract<7:0>(v6904))
  t403 = (0x11 * extract<7:0>(v6904))
  t404 = (0x12 * extract<7:0>(v6904))
  t405 = (0x13 * extract<7:0>(v6904))
  t406 = (0x14 * extract<7:0>(v6904))
  t407 = (0x15 * extract<7:0>(v6904))
  t408 = (0x16 * extract<7:0>(v6904))
  t409 = (0x17 * extract<7:0>(v6904))
  t410 = (0x18 * extract<7:0>(v6904))
  t411 = (0x19 * extract<7:0>(v6904))
  t412 = (0x1a * extract<7:0>(v6904))
  t413 = (0x1b * extract<7:0>(v6904))
  t414 = (0x1c * extract<7:0>(v6904))
  t415 = (0x1d * extract<7:0>(v6904))
  t416 = (0x1e * extract<7:0>(v6904))
  t417 = (0x1f * extract<7:0>(v6904))
  t418 = (0x20 * extract<7:0>(v6904))
  t419 = (0x21 * extract<7:0>(v6904))
  t420 = (0x22 * extract<7:0>(v6904))
  t421 = (0x23 * extract<7:0>(v6904))
  t422 = (0x24 * extract<7:0>(v6904))
  t423 = (0x25 * extract<7:0>(v6904))
  t424 = (0x26 * extract<7:0>(v6904))
  t425 = (0x27 * extract<7:0>(v6904))
  t426 = (0x28 * extract<7:0>(v6904))
  t427 = (0x29 * extract<7:0>(v6904))
  t428 = (0x2a * extract<7:0>(v6904))
  t429 = (0x2b * extract<7:0>(v6904))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c0f41: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810ed4de: mov rbp, rsp
    rbp = v2783;

    // 0x1810ed4e8: mov r11, r12
    r11 = v2673;

    // 0x1810ed4eb: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1810ed4f3: mov rbx, qword ptr [r11 + 0x1a0]
    rbx = v2744;

    // 0x1810ed52c: mov r9, r12
    r9 = v2807;

    // 0x1810ed52f: xor r9, rsi
    r9 = v2840;

    // 0x1810ed536: mov rcx, r9
    rcx = v2851;

    // 0x1810ed53d: mov rdx, r9
    rdx = v2851;

    // 0x1810ed55b: mov r9, r12
    r9 = v2807;

    // 0x1810ed55e: xor r9, rsi
    r9 = v2899;

    // 0x1810ed565: mov rcx, r9
    rcx = v2910;

    // 0x1810ed56c: mov rax, r9
    rax = v2910;

    // 0x1810ed597: mov r9, r12
    r9 = v2807;

    // 0x1810ed59a: xor r9, rdx
    r9 = v2966;

    // 0x1810ed5a1: mov rcx, r9
    rcx = v2977;

    // 0x1810ed5a8: mov r10, r9
    r10 = v2977;

    // 0x1810ed5cb: or rcx, rsi
    rcx = v2959;

    // 0x1810ed5db: mov r9, r12
    r9 = v2807;

    // 0x1810ed5de: xor r9, rsi
    r9 = v3049;

    // 0x1810ed5e5: mov rcx, r9
    rcx = v3060;

    // 0x1810ed5ec: mov r10, r9
    r10 = v3060;

    // 0x1810ed5f6: mov r13, qword ptr [r11 + 0xf0]
    r13 = v2247;

    // 0x1810ed622: imul rcx, r8
    rcx = v2880;

    // 0x1810ed632: mov r14, rbx
    r14 = v2809;

    // 0x1810ed640: mov r10, rsi
    r10 = v3175;

    // 0x1810ed647: mov r15, qword ptr [r11 + 0x198]
    r15 = v2729;

    // 0x1810ed64e: mov rsi, r13
    rsi = v3089;

    // 0x1810ed658: sub rsi, rdx
    rsi = t1;

    // 0x1810ed66b: imul rsi, r9
    rsi = v3196;

    // 0x1810ed66f: add rsi, r8
    rsi = t2;

    // 0x1810ed672: sub rsi, rcx
    rsi = t3;

    // 0x1810ed68b: mov r10, qword ptr [r11 + 0xb8]
    r10 = v2054;

    // 0x1810ed696: sub r10, rdx
    r10 = t4;

    // 0x1810ed699: imul r10, r9
    r10 = v3285;

    // 0x1810ed69d: add r10, r8
    r10 = t5;

    // 0x1810ed6a0: sub r10, rcx
    r10 = t6;

    // 0x1810ed6a6: sub r10, rsi
    r10 = v3305;

    // 0x1810ed6a9: add rcx, rsi
    rcx = v3313;

    // 0x1810ed6b0: add rcx, r10
    rcx = v3329;

    // 0x1810ed6ba: mov rsi, qword ptr [r11]
    rsi = v2710;

    // 0x1810ed6c4: mov r9, qword ptr [r11 + 8]
    r9 = v2059;

    // 0x1810ed6c8: mov rsi, qword ptr [r11 + 0x50]
    rsi = v2234;

    // 0x1810ed6d3: mov rsi, qword ptr [r11 + 0x78]
    rsi = v2048;

    // 0x1810ed6de: mov rsi, qword ptr [r11 + 0x80]
    rsi = v2049;

    // 0x1810ed6ec: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v2055;

    // 0x1810ed6fa: mov rsi, qword ptr [r11 + 0x120]
    rsi = v2058;

    // 0x1810ed71e: mov rcx, r13
    rcx = v3089;

    // 0x1810ed721: shr rcx, 0x30
    rcx = t7;

    // 0x1810ed728: lea edi, [rsi + rcx]
    rdi = t8;

    // 0x1810ed72d: sub edi, esi
    rdi = t8;

    // 0x1810ed72f: shl rdi, 0x30
    rdi = t9;

    // 0x1810ed73d: and rcx, r13
    rcx = t10;

    // 0x1810ed740: or rcx, rdi
    rcx = t11;

    // 0x1810ed754: mov rdi, r12
    rdi = v2807;

    // 0x1810ed757: xor rdi, rsi
    rdi = v3534;

    // 0x1810ed75e: mov rcx, rdi
    rcx = v3545;

    // 0x1810ed765: mov r8, rdi
    r8 = v3545;

    // 0x1810ed790: mov rsi, r9
    rsi = v3373;

    // 0x1810ed793: xor r9, rdi
    r9 = t12;

    // 0x1810ed796: imul r9, rdi
    r9 = t13;

    // 0x1810ed79a: mov rcx, r9
    rcx = v3613;

    // 0x1810ed79d: shr rcx, 0x3c
    rcx = t14;

    // 0x1810ed7a1: mov r8, r9
    r8 = v3613;

    // 0x1810ed7a4: shr r8, 0x20
    r8 = t15;

    // 0x1810ed7a8: shr r8, cl
    r8 = t16;

    // 0x1810ed7b5: mov r11, rsi
    r11 = v3604;

    // 0x1810ed7b8: mov r14, rsi
    r14 = v3604;

    // 0x1810ed7bb: xor r11, r10
    r11 = t17;

    // 0x1810ed7be: imul r11, r10
    r11 = t18;

    // 0x1810ed7c2: mov rcx, r11
    rcx = v3655;

    // 0x1810ed7c5: shr rcx, 0x3c
    rcx = t19;

    // 0x1810ed7c9: mov rsi, r11
    rsi = v3655;

    // 0x1810ed7cc: shr rsi, 0x20
    rsi = t20;

    // 0x1810ed7d0: shr rsi, cl
    rsi = t21;

    // 0x1810ed7d3: xor r8, r9
    r8 = t22;

    // 0x1810ed7d6: imul r8, rdi
    r8 = t23;

    // 0x1810ed7da: xor rsi, r11
    rsi = t24;

    // 0x1810ed7dd: imul rsi, r10
    rsi = t25;

    // 0x1810ed7e1: xor r8, rsi
    r8 = t26;

    // 0x1810ed7ee: xor rdi, r8
    rdi = t27;

    // 0x1810ed7fb: mov r9, r14
    r9 = v3646;

    // 0x1810ed7fe: xor r9, r8
    r9 = t28;

    // 0x1810ed801: imul r9, r8
    r9 = t29;

    // 0x1810ed805: mov rcx, r9
    rcx = v3733;

    // 0x1810ed808: shr rcx, 0x3c
    rcx = t30;

    // 0x1810ed80c: mov r10, r9
    r10 = v3733;

    // 0x1810ed80f: shr r10, 0x20
    r10 = t31;

    // 0x1810ed813: shr r10, cl
    r10 = t32;

    // 0x1810ed816: xor r10, r9
    r10 = t33;

    // 0x1810ed819: imul r10, r8
    r10 = t34;

    // 0x1810ed81d: xor r10, rsi
    r10 = t35;

    // 0x1810ed82a: xor rcx, r10
    rcx = t36;

    // 0x1810ed82d: sub rdx, r12
    rdx = v3194;

    // 0x1810ed830: mov r8, qword ptr [rbp - 0x20]
    r8 = v3123;

    // 0x1810ed834: imul rdx, r8
    rdx = v3789;

    // 0x1810ed83f: sub r10, r12
    r10 = v3803;

    // 0x1810ed845: add rdx, r12
    rdx = v3799;

    // 0x1810ed84c: mov r13, qword ptr [rbp - 0x78]
    r13 = v3175;

    // 0x1810ed85f: or rcx, rdi
    rcx = t37;

    // 0x1810ed862: sete r8b
    r8 = t38;

    // 0x1810ed870: mov r9, r14
    r9 = v3646;

    // 0x1810ed87a: xor r9, rdi
    r9 = t39;

    // 0x1810ed87d: imul r9, rdi
    r9 = t40;

    // 0x1810ed881: mov rcx, r9
    rcx = v3899;

    // 0x1810ed884: shr rcx, 0x3c
    rcx = t41;

    // 0x1810ed888: mov r10, r9
    r10 = v3899;

    // 0x1810ed88b: shr r10, 0x20
    r10 = t42;

    // 0x1810ed88f: shr r10, cl
    r10 = t43;

    // 0x1810ed892: xor r10, r9
    r10 = t44;

    // 0x1810ed895: imul r10, rdi
    r10 = t45;

    // 0x1810ed899: xor r10, rsi
    r10 = t46;

    // 0x1810ed8ae: sete cl
    rcx = t47;

    // 0x1810ed8b1: and ecx, r8d
    rcx = t48;

    // 0x1810ed8b4: mov rdx, rcx
    rdx = v3961;

    // 0x1810ed8c5: mov r8, r14
    r8 = v3646;

    // 0x1810ed8c8: xor r8, rdi
    r8 = t49;

    // 0x1810ed8cb: imul r8, rdi
    r8 = t50;

    // 0x1810ed8cf: mov rcx, r8
    rcx = v3992;

    // 0x1810ed8d2: shr rcx, 0x3c
    rcx = t51;

    // 0x1810ed8d6: mov r9, r8
    r9 = v3992;

    // 0x1810ed8d9: shr r9, 0x20
    r9 = t52;

    // 0x1810ed8dd: shr r9, cl
    r9 = t53;

    // 0x1810ed8e0: xor r9, r8
    r9 = t54;

    // 0x1810ed8e3: imul r9, rdi
    r9 = t55;

    // 0x1810ed8e7: xor r9, rsi
    r9 = t56;

    // 0x1810ed8f1: mov rsi, r9
    rsi = v4032;

    // 0x1810ed8f4: sub rsi, rax
    rsi = v4050;

    // 0x1810ed901: mov r9, r15
    r9 = v3190;

    // 0x1810ed90b: mov rcx, r9
    rcx = v4071;

    // 0x1810ed912: mov rdi, r9
    rdi = v4071;

    // 0x1810ed926: add r10, rsi
    r10 = t57;

    // 0x1810ed93a: mov r9, r15
    r9 = v3190;

    // 0x1810ed944: mov rcx, r9
    rcx = v4132;

    // 0x1810ed94b: mov rsi, r9
    rsi = v4132;

    // 0x1810ed95c: imul r10, rdx
    r10 = t58;

    // 0x1810ed988: mov r8, r15
    r8 = v3190;

    // 0x1810ed992: mov rcx, r8
    rcx = v4222;

    // 0x1810ed999: mov r9, r8
    r9 = v4222;

    // 0x1810ed9a0: shr r9, cl
    r9 = v4237;

    // 0x1810ed9d7: mov rcx, r15
    rcx = v4306;

    // 0x1810ed9de: mov r8, r15
    r8 = v4306;

    // 0x1810eda0d: add r10, rax
    r10 = v4172;

    // 0x1810eda1a: mov rdx, r12
    rdx = v2807;

    // 0x1810eda1d: xor rdx, rax
    rdx = v4396;

    // 0x1810eda24: mov rcx, rdx
    rcx = v4407;

    // 0x1810eda2b: mov r14, rdx
    r14 = v4407;

    // 0x1810eda3f: mov rdi, r12
    rdi = v2807;

    // 0x1810eda42: xor rdi, rsi
    rdi = v4436;

    // 0x1810eda49: mov rcx, rdi
    rcx = v4447;

    // 0x1810eda50: mov r8, rdi
    r8 = v4447;

    // 0x1810eda6b: mov r15, r13
    r15 = v3840;

    // 0x1810eda86: sub rdi, r10
    rdi = t59;

    // 0x1810eda93: lea r9, [r10 + rdi]
    r9 = v4388;

    // 0x1810edaa1: sub r13, r9
    r13 = t60;

    // 0x1810edaaf: mov r11, rbx
    r11 = v3270;

    // 0x1810edabc: add r9, r13
    r9 = v4559;

    // 0x1810edac9: sub rax, r9
    rax = t61;

    // 0x1810edaf6: mov rbx, r12
    rbx = v2807;

    // 0x1810edaf9: xor rbx, rsi
    rbx = v4671;

    // 0x1810edb00: mov rcx, rbx
    rcx = v4682;

    // 0x1810edb07: mov r14, rbx
    r14 = v4682;

    // 0x1810edb3b: mov r15, r12
    r15 = v2807;

    // 0x1810edb3e: mov r10, r12
    r10 = v2807;

    // 0x1810edb41: xor r15, rbx
    r15 = v4755;

    // 0x1810edb48: mov rcx, r15
    rcx = v4768;

    // 0x1810edb4f: mov r14, r15
    r14 = v4768;

    // 0x1810edb59: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3516;

    // 0x1810edb60: mov r11, qword ptr [rbp - 0x40]
    r11 = v3821;

    // 0x1810edb64: mov r12, qword ptr [rbp - 0x38]
    r12 = v3842;

    // 0x1810edb94: mov r14, r10
    r14 = v4759;

    // 0x1810edb97: xor r14, rbx
    r14 = v4851;

    // 0x1810edb9e: mov rcx, r14
    rcx = v4862;

    // 0x1810edba5: mov r15, r14
    r15 = v4862;

    // 0x1810edbc3: mov rcx, r15
    rcx = v4916;

    // 0x1810edbc6: sub rcx, qword ptr [rbp - 0x98]
    rcx = t62;

    // 0x1810edbcd: sub rcx, rdi
    rcx = v4936;

    // 0x1810edbd0: sub rcx, r13
    rcx = v4944;

    // 0x1810edbd3: sub rcx, rax
    rcx = v4952;

    // 0x1810edbe0: add rdx, rcx
    rdx = t63;

    // 0x1810edbe3: add rax, r9
    rax = v4610;

    // 0x1810edbea: mov rdi, r11
    rdi = v4898;

    // 0x1810edbf4: add rax, rdx
    rax = v4978;

    // 0x1810edc01: sub rcx, rax
    rcx = t64;

    // 0x1810edc04: add rax, qword ptr [rbp - 0x88]
    rax = t65;

    // 0x1810edc15: add rdx, rax
    rdx = t66;

    // 0x1810edc25: mov r8, rax
    r8 = v5048;

    // 0x1810edc2c: add rdx, rcx
    rdx = v5031;

    // 0x1810edc33: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3388;

    // 0x1810edc3a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3414;

    // 0x1810edc41: sub rdx, rax
    rdx = t67;

    // 0x1810edc44: mov r13, qword ptr [rbp - 0x68]
    r13 = v4507;

    // 0x1810edc48: mov rcx, r13
    rcx = v5098;

    // 0x1810edc4b: mov r15, qword ptr [rbp - 0x70]
    r15 = v3961;

    // 0x1810edc4f: or rcx, r15
    rcx = v5102;

    // 0x1810edc52: imul rcx, rdx
    rcx = t68;

    // 0x1810edc56: add rax, rcx
    rax = t69;

    // 0x1810edc59: mov r11, qword ptr [rbp - 0x80]
    r11 = v3089;

    // 0x1810edc5d: sub r11, rax
    r11 = t70;

    // 0x1810edc60: mov rsi, rax
    rsi = v5115;

    // 0x1810edc68: add rcx, r11
    rcx = v5111;

    // 0x1810edc6b: sub rdx, rcx
    rdx = t71;

    // 0x1810edc6e: mov rax, qword ptr [rbp - 0x18]
    rax = v3272;

    // 0x1810edc72: sub rax, rsi
    rax = t72;

    // 0x1810edc75: sub rax, r11
    rax = v5157;

    // 0x1810edc78: add r11, rsi
    r11 = v5133;

    // 0x1810edc7b: or rdi, qword ptr [rbp - 0x28]
    rdi = v4628;

    // 0x1810edc83: mov rcx, rdx
    rcx = v5147;

    // 0x1810edc8a: sub rax, rcx
    rax = v5165;

    // 0x1810edc8d: add r11, rcx
    r11 = v5173;

    // 0x1810edc94: add r11, rax
    r11 = v5213;

    // 0x1810edca1: mov rdi, r10
    rdi = v4759;

    // 0x1810edca4: xor rdi, rdx
    rdi = v5233;

    // 0x1810edcab: mov rcx, rdi
    rcx = v5244;

    // 0x1810edcb2: mov rsi, rdi
    rsi = v5244;

    // 0x1810edcc6: mov r9, r10
    r9 = v4759;

    // 0x1810edcc9: mov r12, r10
    r12 = v4759;

    // 0x1810edccc: xor r9, r8
    r9 = v5273;

    // 0x1810edcd3: mov rcx, r9
    rcx = v5286;

    // 0x1810edcda: mov r10, r9
    r10 = v5286;

    // 0x1810edd0c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2809;

    // 0x1810edd23: mov rax, qword ptr [rbp - 0x20]
    rax = v3123;

    // 0x1810edd27: or rax, r15
    rax = t73;

    // 0x1810edd2e: add rcx, rsi
    rcx = v5357;

    // 0x1810edd31: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3401;

    // 0x1810edd38: sub rsi, rcx
    rsi = t74;

    // 0x1810edd45: add rdx, rsi
    rdx = t75;

    // 0x1810edd48: mov rsi, r13
    rsi = v5098;

    // 0x1810edd5f: sub r8, rsi
    r8 = v5438;

    // 0x1810edd6f: mov r10, qword ptr [rbp - 0x48]
    r10 = v4571;

    // 0x1810edd77: sub rdx, rsi
    rdx = v5415;

    // 0x1810edd7a: sub rdx, rdi
    rdx = v5470;

    // 0x1810edd7d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5181;

    // 0x1810edd95: sub r8, rsi
    r8 = v5501;

    // 0x1810edd98: sub r8, rdi
    r8 = v5509;

    // 0x1810edd9b: sub r8, rdx
    r8 = v5517;

    // 0x1810eddab: add rsi, rcx
    rsi = v5395;

    // 0x1810eddae: add rsi, rdi
    rsi = v5543;

    // 0x1810eddb1: add rsi, rdx
    rsi = v5551;

    // 0x1810eddc1: mov r14, qword ptr [rbp - 8]
    r14 = v5048;

    // 0x1810eddc9: add rcx, r9
    rcx = v5569;

    // 0x1810eddd0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3089;

    // 0x1810eddd4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3516;

    // 0x1810edddb: sub rcx, rdx
    rcx = t76;

    // 0x1810eddde: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4628;

    // 0x1810edde2: or rdi, r10
    rdi = v5464;

    // 0x1810edde5: or rdi, r14
    rdi = v5577;

    // 0x1810edde8: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4898;

    // 0x1810eddef: or rdi, r15
    rdi = v5630;

    // 0x1810eddf2: mov r8, rax
    r8 = v5384;

    // 0x1810eddf5: or r8, rdi
    r8 = v5639;

    // 0x1810eddf8: or r8, r13
    r8 = v5641;

    // 0x1810eddfb: imul r8, rcx
    r8 = t77;

    // 0x1810eddff: add r8, rdx
    r8 = t78;

    // 0x1810ede02: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3427;

    // 0x1810ede09: mov r9, r12
    r9 = v5277;

    // 0x1810ede0c: sub rcx, r12
    rcx = v5667;

    // 0x1810ede0f: or rdi, r13
    rdi = v5098;

    // 0x1810ede16: add rdi, r12
    rdi = v5277;

    // 0x1810ede1d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3442;

    // 0x1810ede21: mov rdx, rcx
    rdx = v5709;

    // 0x1810ede28: sub r9, rdx
    r9 = v5669;

    // 0x1810ede2b: or rax, r13
    rax = v5384;

    // 0x1810ede32: sub rcx, rdx
    rcx = v5709;

    // 0x1810ede35: add rdx, rax
    rdx = v5735;

    // 0x1810ede38: sub rcx, rax
    rcx = v5739;

    // 0x1810ede3b: sub r9, rax
    r9 = v5720;

    // 0x1810ede3e: mov rsi, rcx
    rsi = v5755;

    // 0x1810ede41: mov rax, rcx
    rax = v5755;

    // 0x1810ede48: add rdx, rsi
    rdx = v5775;

    // 0x1810ede4b: sub r9, rsi
    r9 = v5763;

    // 0x1810ede4e: sub rax, rsi
    rax = v5773;

    // 0x1810ede55: add rdx, r9
    rdx = v5803;

    // 0x1810ede58: sub rax, r9
    rax = v5795;

    // 0x1810ede5f: add rax, rdx
    rax = v5807;

    // 0x1810ede7c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3360;

    // 0x1810ede9f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2809;

    // 0x1810edea3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3270;

    // 0x1810eded1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3646;

    // 0x1810eded8: mov r14d, ecx
    r14 = t79;

    // 0x1810ededb: and r14d, ebx
    r14 = t80;

    // 0x1810edede: lea r12d, [rcx + 0x25f0]
    r12 = t81;

    // 0x1810edee5: and r12d, ebx
    r12 = t82;

    // 0x1810edee8: mov r9, rcx
    r9 = v5979;

    // 0x1810edeeb: shr r9, 0x1a
    r9 = t83;

    // 0x1810edeef: mov r13d, r9d
    r13 = t84;

    // 0x1810edef2: and r13d, ebx
    r13 = t85;

    // 0x1810edef8: adc r9d, 0
    r9 = t86;

    // 0x1810edefc: and ebx, r9d
    rbx = t87;

    // 0x1810edeff: shl r9d, 0x1a
    r9 = t88;

    // 0x1810edf03: or r9d, r12d
    r9 = t89;

    // 0x1810edf06: sub r9d, edx
    r9 = t89;

    // 0x1810edf09: add r9d, r10d
    r9 = t90;

    // 0x1810edf19: add r10, qword ptr [rbp - 0xc8]
    r10 = t91;

    // 0x1810edf24: mov r14d, ebx
    r14 = t87;

    // 0x1810edf27: shr r14d, 6
    r14 = t92;

    // 0x1810edf2b: shr rcx, 0x34
    rcx = t93;

    // 0x1810edf32: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2805;

    // 0x1810edf39: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5067;

    // 0x1810edf46: mov r11, qword ptr [rbp - 0x20]
    r11 = v5583;

    // 0x1810edf5a: mov r8, qword ptr [rbp - 0x28]
    r8 = v5690;

    // 0x1810edf66: mov r8, qword ptr [rbp - 0x50]
    r8 = v5827;

    // 0x1810edf72: mov r8, qword ptr [rbp - 0x10]
    r8 = v5962;

    // 0x1810edf96: adc cx, 0
    rcx = t94;

    // 0x1810edf9a: shl ecx, 0x14
    rcx = t95;

    // 0x1810edf9d: or ecx, r14d
    rcx = t96;

    // 0x1810edfa0: sub ecx, r10d
    rcx = t97;

    // 0x1810edfa6: add ecx, r10d
    rcx = t98;

    // 0x1810edfb1: shr r10, 0x20
    r10 = t99;

    // 0x1810edfb5: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3375;

    // 0x1810edfce: sub ecx, r10d
    rcx = t100;

    // 0x1810edfd5: add ecx, r10d
    rcx = t101;

    // 0x1810edfeb: sub esi, ecx
    rsi = t102;

    // 0x1810edff1: add esi, ecx
    rsi = t101;

    // 0x1810ee01d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3961;

    // 0x1810ee021: imul rax, rcx
    rax = t103;

    // 0x1810ee02f: imul rdx, rcx
    rdx = t104;

    // 0x1810ee03d: add rcx, rdx
    rcx = t105;

    // 0x1810ee045: sub rdx, rcx
    rdx = v6427;

    // 0x1810ee052: add rsi, rdx
    rsi = t106;

    // 0x1810ee05a: sub rdx, rsi
    rdx = v6445;

    // 0x1810ee067: add rdi, rdx
    rdi = t107;

    // 0x1810ee06f: sub rdx, rdi
    rdx = v6467;

    // 0x1810ee07c: add r8, rdx
    r8 = t108;

    // 0x1810ee084: add rax, r9
    rax = t109;

    // 0x1810ee087: add rax, rcx
    rax = v6511;

    // 0x1810ee08a: add rax, rsi
    rax = v6519;

    // 0x1810ee08d: add rax, rdi
    rax = v6527;

    // 0x1810ee090: add rax, r8
    rax = v6535;

    // 0x1810ee09d: add rcx, rax
    rcx = t110;

    // 0x1810ee0a0: add rcx, rbx
    rcx = t111;

    // 0x1810ee0aa: pop rbp
    rbp = v2057;

    // 0x1803ee6d5: mov rsp, r12
    rsp = v6128;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5225;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6154;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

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
    rbx = v5659;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6178;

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
    rax = v6191;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v6611;

    // 0x180185aa0: mov rbx, rcx
    rbx = v6609;

    // 0x180185aad: mov rdx, rcx
    rdx = v6609;

    // 0x180185ab0: imul rdx, rax
    rdx = t112;

    // 0x180185ab4: mov r15, rdx
    r15 = v6761;

    // 0x180185ab7: shr r15, 0x20
    r15 = t113;

    // 0x180185abb: mov rcx, rdx
    rcx = v6761;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t114;

    // 0x180185ac2: shr r15, cl
    r15 = t115;

    // 0x180185ac5: xor r15, rdx
    r15 = t116;

    // 0x180185ac8: imul r15, rax
    r15 = t117;

    // 0x180185acc: xor r15, rbx
    r15 = t118;

    // 0x180185ad9: imul rax, r15
    rax = t119;

    // 0x180185ae4: neg rax
    rax = t120;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t121;

    // 0x180185b00: neg rax
    rax = t122;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t123;

    // 0x180185b1c: neg rax
    rax = t124;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t125;

    // 0x180185b38: neg rax
    rax = t126;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t127;

    // 0x180185b57: xor r8, rbx
    r8 = t128;

    // 0x180185b5a: xor r8, rax
    r8 = t129;

    // 0x180185b67: imul rax, r15
    rax = t130;

    // 0x180185b72: sub r9, rax
    r9 = t131;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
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
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803aedff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c0f52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c0f60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801c0f75: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1810ed4dd: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810ed611: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ed61e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3123;

    // 0x1810ed635: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2809;

    // 0x1810ed639: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x7cbf2903705a9c08;

    // 0x1810ed643: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3175;

    // 0x1810ed661: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x19a86c7;

    // 0x1810ed685: cmp r14, r10
    *(bytes<0>*)<sym> = 0x65227079bd0b181a;

    // 0x1810ed692: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t216;
    *(uint8_t*)0x7fff001fee1e = t217;
    *(uint8_t*)0x7fff001fee1d = t218;
    *(uint8_t*)0x7fff001fee1c = t219;
    *(uint8_t*)0x7fff001fee1b = t220;
    *(uint8_t*)0x7fff001fee1a = t221;
    *(uint8_t*)0x7fff001fee19 = t222;
    *(uint64_t*)0x7fff001fee18 = v3272;

    // 0x1810ed6b3: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1810ed6bd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xa2;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0x3d;
    *(uint8_t*)0x7fff001fedac = 0xf7;
    *(uint8_t*)0x7fff001fedab = 0x7b;
    *(uint8_t*)0x7fff001fedaa = 0x40;
    *(uint8_t*)0x7fff001feda9 = 0x31;
    *(uint64_t*)0x7fff001feda8 = v3360;

    // 0x1810ed6cc: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3375;

    // 0x1810ed6d7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t223;
    *(uint8_t*)0x7fff001fed86 = t224;
    *(uint8_t*)0x7fff001fed85 = t225;
    *(uint8_t*)0x7fff001fed84 = t226;
    *(uint8_t*)0x7fff001fed83 = t227;
    *(uint8_t*)0x7fff001fed82 = t228;
    *(uint8_t*)0x7fff001fed81 = t229;
    *(uint64_t*)0x7fff001fed80 = v3388;

    // 0x1810ed6e5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t230;
    *(uint8_t*)0x7fff001fed76 = t231;
    *(uint8_t*)0x7fff001fed75 = t232;
    *(uint8_t*)0x7fff001fed74 = t233;
    *(uint8_t*)0x7fff001fed73 = t234;
    *(uint8_t*)0x7fff001fed72 = t235;
    *(uint8_t*)0x7fff001fed71 = t236;
    *(uint64_t*)0x7fff001fed70 = v3401;

    // 0x1810ed6f3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t237;
    *(uint8_t*)0x7fff001fed8e = t238;
    *(uint8_t*)0x7fff001fed8d = t239;
    *(uint8_t*)0x7fff001fed8c = t240;
    *(uint8_t*)0x7fff001fed8b = t241;
    *(uint8_t*)0x7fff001fed8a = t242;
    *(uint8_t*)0x7fff001fed89 = t243;
    *(uint64_t*)0x7fff001fed88 = v3414;

    // 0x1810ed701: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t244;
    *(uint8_t*)0x7fff001fed66 = t245;
    *(uint8_t*)0x7fff001fed65 = t246;
    *(uint8_t*)0x7fff001fed64 = t247;
    *(uint8_t*)0x7fff001fed63 = t248;
    *(uint8_t*)0x7fff001fed62 = t249;
    *(uint8_t*)0x7fff001fed61 = t250;
    *(uint64_t*)0x7fff001fed60 = v3427;

    // 0x1810ed716: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3442;

    // 0x1810ed71a: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t251;
    *(uint8_t*)0x7fff001fedb6 = t252;
    *(uint8_t*)0x7fff001fedb5 = t253;
    *(uint8_t*)0x7fff001fedb4 = t254;
    *(uint8_t*)0x7fff001fedb3 = t255;
    *(uint8_t*)0x7fff001fedb2 = t256;
    *(uint8_t*)0x7fff001fedb1 = t257;
    *(uint64_t*)0x7fff001fedb0 = v3089;

    // 0x1810ed728: lea edi, [rsi + rcx]
    *(bytes<0>*)<sym> = t258;

    // 0x1810ed743: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t259;
    *(uint8_t*)0x7fff001feda6 = t260;
    *(uint8_t*)0x7fff001feda5 = t261;
    *(uint8_t*)0x7fff001feda4 = t262;
    *(uint8_t*)0x7fff001feda3 = t263;
    *(uint8_t*)0x7fff001feda2 = t264;
    *(uint8_t*)0x7fff001feda1 = t265;
    *(uint64_t*)0x7fff001feda0 = v3516;

    // 0x1810ed848: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3821;

    // 0x1810ed854: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3842;

    // 0x1810ed873: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t266;
    *(uint8_t*)0x7fff001fed7e = t267;
    *(uint8_t*)0x7fff001fed7d = t268;
    *(uint8_t*)0x7fff001fed7c = t269;
    *(uint8_t*)0x7fff001fed7b = t270;
    *(uint8_t*)0x7fff001fed7a = t271;
    *(uint8_t*)0x7fff001fed79 = t272;
    *(uint64_t*)0x7fff001fed78 = v3646;

    // 0x1810ed8a6: cmp r10, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x1810ed8b1: and ecx, r8d
    *(bytes<0>*)<sym> = t274;

    // 0x1810ed8b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t275;
    *(uint8_t*)0x7fff001fedc6 = t276;
    *(uint8_t*)0x7fff001fedc5 = t277;
    *(uint8_t*)0x7fff001fedc4 = t278;
    *(uint8_t*)0x7fff001fedc3 = t279;
    *(uint8_t*)0x7fff001fedc2 = t280;
    *(uint8_t*)0x7fff001fedc1 = t281;
    *(uint64_t*)0x7fff001fedc0 = v3961;

    // 0x1810ed8ea: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v4032;

    // 0x1810ed970: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92b1b52e7c62b066;

    // 0x1810ed97a: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1810ed9b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x75d4c16b625de581;

    // 0x1810ed9c3: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1810eda01: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7bf27ac876550842;

    // 0x1810eda0a: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1810eda71: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4507;

    // 0x1810eda7f: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t289;
    *(uint8_t*)0x7fff001fed9e = t290;
    *(uint8_t*)0x7fff001fed9d = t291;
    *(uint8_t*)0x7fff001fed9c = t292;
    *(uint8_t*)0x7fff001fed9b = t293;
    *(uint8_t*)0x7fff001fed9a = t294;
    *(uint8_t*)0x7fff001fed99 = t295;
    *(uint64_t*)0x7fff001fed98 = v4388;

    // 0x1810edaa7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4571;

    // 0x1810edab2: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3270;

    // 0x1810edacf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4628;

    // 0x1810edae6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x856156f0c6f53bda;

    // 0x1810edb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe6c2fef86f048b7a;

    // 0x1810edb68: mov qword ptr [r12 + r11], rcx
    *(uint8_t*)0x7fff001fed4f = t296;
    *(uint8_t*)0x7fff001fed4e = t297;
    *(uint8_t*)0x7fff001fed4d = t298;
    *(uint8_t*)0x7fff001fed4c = t299;
    *(uint8_t*)0x7fff001fed4b = t300;
    *(uint8_t*)0x7fff001fed4a = t301;
    *(uint8_t*)0x7fff001fed49 = t302;
    *(uint64_t*)0x7fff001fed48 = v4797;

    // 0x1810edb83: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa6eeeefc7aa51b68;

    // 0x1810edbbf: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x2b;
    *(uint8_t*)0x7fff001fedf6 = 0x42;
    *(uint8_t*)0x7fff001fedf5 = 0xc1;
    *(uint8_t*)0x7fff001fedf4 = 0x8;
    *(uint8_t*)0x7fff001fedf3 = 0x90;
    *(uint8_t*)0x7fff001fedf2 = 0xd1;
    *(uint8_t*)0x7fff001fedf1 = 0x3b;
    *(uint64_t*)0x7fff001fedf0 = v4916;

    // 0x1810edbed: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4898;

    // 0x1810edc28: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5048;

    // 0x1810edc2f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t303;
    *(uint8_t*)0x7fff001fedfe = t304;
    *(uint8_t*)0x7fff001fedfd = t305;
    *(uint8_t*)0x7fff001fedfc = t306;
    *(uint8_t*)0x7fff001fedfb = t307;
    *(uint8_t*)0x7fff001fedfa = t308;
    *(uint8_t*)0x7fff001fedf9 = t309;
    *(uint64_t*)0x7fff001fedf8 = v5067;

    // 0x1810edc7f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5181;

    // 0x1810eddcc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5583;

    // 0x1810ede19: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5690;

    // 0x1810ede62: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5827;

    // 0x1810edeaa: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5912;

    // 0x1810edec8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5962;

    // 0x1810eded8: mov r14d, ecx
    *(bytes<0>*)<sym> = t310;

    // 0x1810ededb: and r14d, ebx
    *(bytes<0>*)<sym> = t311;

    // 0x1810edede: lea r12d, [rcx + 0x25f0]
    *(bytes<0>*)<sym> = t312;

    // 0x1810edee5: and r12d, ebx
    *(bytes<0>*)<sym> = t313;

    // 0x1810edeef: mov r13d, r9d
    *(bytes<0>*)<sym> = t314;

    // 0x1810edef2: and r13d, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x1810edef5: cmp r12d, r14d
    *(bytes<0>*)<sym> = t316;

    // 0x1810edef8: adc r9d, 0
    *(bytes<0>*)<sym> = t317;

    // 0x1810edefc: and ebx, r9d
    *(bytes<0>*)<sym> = t318;

    // 0x1810edeff: shl r9d, 0x1a
    *(bytes<0>*)<sym> = t319;

    // 0x1810edf03: or r9d, r12d
    *(bytes<0>*)<sym> = t320;

    // 0x1810edf09: add r9d, r10d
    *(bytes<0>*)<sym> = t321;

    // 0x1810edf27: shr r14d, 6
    *(bytes<0>*)<sym> = t322;

    // 0x1810edf2f: cmp ebx, r13d
    *(bytes<0>*)<sym> = t323;

    // 0x1810edf3d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t324;
    *(uint8_t*)0x7fff001fee46 = t325;
    *(uint8_t*)0x7fff001fee45 = t326;
    *(uint8_t*)0x7fff001fee44 = t327;
    *(uint8_t*)0x7fff001fee43 = t328;
    *(uint8_t*)0x7fff001fee42 = t329;
    *(uint8_t*)0x7fff001fee41 = t330;
    *(uint64_t*)0x7fff001fee40 = v6130;

    // 0x1810edf41: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t331;
    *(uint8_t*)0x7fff001feebe = t332;
    *(uint8_t*)0x7fff001feebd = t333;
    *(uint8_t*)0x7fff001feebc = t334;
    *(uint8_t*)0x7fff001feebb = t335;
    *(uint8_t*)0x7fff001feeba = t336;
    *(uint8_t*)0x7fff001feeb9 = t337;
    *(uint64_t*)0x7fff001feeb8 = v5225;

    // 0x1810edf4a: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6154;

    // 0x1810edf52: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t338;
    *(uint8_t*)0x7fff001fef36 = t339;
    *(uint8_t*)0x7fff001fef35 = t340;
    *(uint8_t*)0x7fff001fef34 = t341;
    *(uint8_t*)0x7fff001fef33 = t342;
    *(uint8_t*)0x7fff001fef32 = t343;
    *(uint8_t*)0x7fff001fef31 = t344;
    *(uint64_t*)0x7fff001fef30 = v5659;

    // 0x1810edf5e: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6178;

    // 0x1810edf6a: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6191;

    // 0x1810edf7e: mov dword ptr [r12 + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0xa3ade7cc;

    // 0x1810edf8e: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x2d20d1ef;

    // 0x1810edf9a: shl ecx, 0x14
    *(bytes<0>*)<sym> = t345;

    // 0x1810edf9d: or ecx, r14d
    *(bytes<0>*)<sym> = t346;

    // 0x1810edfa0: sub ecx, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x1810edfa6: add ecx, r10d
    *(bytes<0>*)<sym> = t348;

    // 0x1810edfa9: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t349;
    *(uint8_t*)0x7fff001fefe2 = t350;
    *(uint8_t*)0x7fff001fefe1 = t351;
    *(uint32_t*)0x7fff001fefe0 = v6261;

    // 0x1810edfce: sub ecx, r10d
    *(bytes<0>*)<sym> = t352;

    // 0x1810edfd5: add ecx, r10d
    *(bytes<0>*)<sym> = t353;

    // 0x1810edfeb: sub esi, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x1810edff3: mov dword ptr [r12 + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = t355;
    *(uint8_t*)0x7fff001fefe6 = t356;
    *(uint8_t*)0x7fff001fefe5 = t357;
    *(uint8_t*)0x7fff001fefe4 = t358;
    *(uint32_t*)0x7fff001fefe4 = v6319;

    // 0x1810ee00b: mov dword ptr [r12 + 0x1a8], edx
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1803ee6d8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ee6dd;

    // 0x1803ee6e5: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ee6ea;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t359;
    *(uint8_t*)0x7fff001feff6 = t360;
    *(uint8_t*)0x7fff001feff5 = t361;
    *(uint8_t*)0x7fff001feff4 = t362;
    *(uint8_t*)0x7fff001feff3 = t363;
    *(uint8_t*)0x7fff001feff2 = t364;
    *(uint8_t*)0x7fff001feff1 = t365;
    *(uint64_t*)0x7fff001feff0 = v6617;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t366;
    *(uint8_t*)0x7fff001fefee = t367;
    *(uint8_t*)0x7fff001fefed = t368;
    *(uint8_t*)0x7fff001fefec = t369;
    *(uint8_t*)0x7fff001fefeb = t370;
    *(uint8_t*)0x7fff001fefea = t371;
    *(uint8_t*)0x7fff001fefe9 = t372;
    *(uint64_t*)0x7fff001fefe8 = v6621;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6631;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6637;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t373;
    *(uint8_t*)0x7fff001fefd6 = t374;
    *(uint8_t*)0x7fff001fefd5 = t375;
    *(uint8_t*)0x7fff001fefd4 = t376;
    *(uint8_t*)0x7fff001fefd3 = t377;
    *(uint8_t*)0x7fff001fefd2 = t378;
    *(uint8_t*)0x7fff001fefd1 = t379;
    *(uint64_t*)0x7fff001fefd0 = v6595;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t380;
    *(uint8_t*)0x7fff001fefce = t381;
    *(uint8_t*)0x7fff001fefcd = t382;
    *(uint8_t*)0x7fff001fefcc = t383;
    *(uint8_t*)0x7fff001fefcb = t384;
    *(uint8_t*)0x7fff001fefca = t385;
    *(uint8_t*)0x7fff001fefc9 = t386;
    *(uint64_t*)0x7fff001fefc8 = v6629;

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
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;
```
