# Devirtualized pseudocode — chain driver_14042b7b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b7b2` |
| seed | `0xea1d9d2baaab7cb0` |
| insns_emulated | `3343` |
| expected_insns | `693` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1438` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 670 |
| raw mem_writes | 6086 |
| stmts after lifting | 1664 |
| constant-only writes before fold | 886 |
| constant-only writes after fold  | 886 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 408 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x143a
```

## CSE common sub-expressions

```
    t1 = (v2824 + v2057)
    t2 = (v2946 - v2918)
    t3 = (v2984 + v2976)
    t4 = (v3211 & v3174)
    t5 = (v3121 >> 0x18)
    t6 = (v3245 & v3174)
    t7 = (v3209 >> 0x30)
    t8 = (v3368 & v3404)
    t9 = (v3442 >> 0x26)
   t10 = (v3347 >> 0x25)
   t11 = zext<?>(v3593)
   t12 = (v3370 & v3696)
   t13 = zext<?>(v3713)
   t14 = (v3714 << 0x26)
   t15 = (v3722 | v3698)
   t16 = (v3755 - v3747)
   t17 = (v3765 + v3757)
   t18 = (v3795 ^ v3793)
   t19 = (v3797 * v3793)
   t20 = (v3808 >> 0x3c)
   t21 = (v3817 >> 0x20)
   t22 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
   t23 = (v3785 + v3789)
   t24 = (v3826 ^ v3804)
   t25 = (v3852 * v3793)
   t26 = (v3867 ^ v3865)
   t27 = (v3869 * v3865)
   t28 = (v3880 >> 0x3c)
   t29 = (v3889 >> 0x20)
   t30 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t31 = (v3898 ^ v3876)
   t32 = (v3914 ^ v3912)
   t33 = (v3916 * v3912)
   t34 = (v3927 >> 0x3c)
   t35 = (v3936 >> 0x20)
   t36 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t37 = (v3905 * v3865)
   t38 = (v3945 ^ v3923)
   t39 = (v3956 * v3912)
   t40 = (v3963 ^ v3952)
   t41 = (v3976 ^ v3974)
   t42 = (v3978 * v3974)
   t43 = (v3989 >> 0x3c)
   t44 = (v3998 >> 0x20)
   t45 = (v4000 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
   t46 = (v4014 ^ v3967)
   t47 = (v4007 ^ v3985)
   t48 = (v4023 * v3974)
   t49 = (v4030 ^ v3952)
   t50 = (v4041 ^ v4034)
   t51 = (v3863 ^ v3952)
   t52 = (v4068 + v4050)
   t53 = (v4043 | v4016)
   t54 = concat(0x0, ((v4090 == 1) ? 0x1 : 0x0))
   t55 = (v3630 ^ v4094)
   t56 = (v4096 * v4094)
   t57 = (v4107 >> 0x3c)
   t58 = (v4116 >> 0x20)
   t59 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t60 = (v4125 ^ v4103)
   t61 = (v4132 * v4094)
   t62 = (v4139 ^ v3952)
   t63 = concat(0x0, ((v4158 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4164)
   t65 = (v4070 * v4165)
   t66 = (v4187 - v4183)
   t67 = (v4426 - v4253)
   t68 = (v4610 - v4253)
   t69 = (v4617 - v4440)
   t70 = (v4690 + v4638)
   t71 = (v4877 + v4625)
   t72 = (v4887 - v4879)
   t73 = (v5075 - v5093)
   t74 = (v5095 - v4646)
   t75 = (v5131 ^ v5127)
   t76 = (v5133 * v5127)
   t77 = (v5144 >> 0x3c)
   t78 = (v5153 >> 0x20)
   t79 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
   t80 = (v5169 + v5119)
   t81 = (v5162 ^ v5140)
   t82 = (v5179 * v5127)
   t83 = (v5192 ^ v5190)
   t84 = (v5194 * v5190)
   t85 = (v5205 >> 0x3c)
   t86 = (v5214 >> 0x20)
   t87 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
   t88 = (v5223 ^ v5201)
   t89 = (v5230 * v5190)
   t90 = (v5237 ^ v5186)
   t91 = (v5248 ^ v5241)
   t92 = (v5259 ^ v5257)
   t93 = (v5261 * v5257)
   t94 = (v5272 >> 0x3c)
   t95 = (v5281 >> 0x20)
   t96 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
   t97 = (v5290 ^ v5268)
   t98 = (v5297 * v5257)
   t99 = (v5304 ^ v5186)
  t100 = (v5317 ^ v5315)
  t101 = (v5319 * v5315)
  t102 = (v5330 >> 0x3c)
  t103 = (v5339 >> 0x20)
  t104 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
  t105 = (v5355 ^ v5308)
  t106 = (v5357 | v5250)
  t107 = (v5348 ^ v5326)
  t108 = (v5371 * v5315)
  t109 = (v5378 ^ v5186)
  t110 = (v5389 ^ v5382)
  t111 = (v5391 | v5364)
  t112 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
  t113 = (v5427 ^ v5425)
  t114 = (v5429 * v5425)
  t115 = (v5440 >> 0x3c)
  t116 = (v5449 >> 0x20)
  t117 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
  t118 = (v5458 ^ v5436)
  t119 = (v5465 * v5425)
  t120 = (v5472 ^ v5186)
  t121 = (v5476 - v5093)
  t122 = (v5483 - v4646)
  t123 = (v5523 + v5515)
  t124 = (v4879 + v3604)
  t125 = (v5557 + v5549)
  t126 = (v5590 - v5592)
  t127 = (v5602 * v5604)
  t128 = (v5610 * v5604)
  t129 = (v5618 * v5594)
  t130 = (v5629 - v5592)
  t131 = (v5625 + v5592)
  t132 = (v5631 - v5625)
  t133 = (v5594 - v5625)
  t134 = (v5639 + v5659)
  t135 = (v5649 - v5659)
  t136 = concat(extract<63:8>(v5625), 0x6f)
  t137 = concat(extract<63:8>(v5625), 0x90)
  t138 = (v5712 + v5612)
  t139 = (v5734 + v5726)
  t140 = (v5726 - v5744)
  t141 = (v5756 + v5748)
  t142 = (v5780 + v5772)
  t143 = (v5804 + v5796)
  t144 = (v5828 + v5820)
  t145 = -(v5928)
  t146 = (v5606 + v5961)
  t147 = (v5961 - v5971)
  t148 = (v5981 + v5973)
  t149 = (v6003 - v5995)
  t150 = (v6025 - v6017)
  t151 = (v6035 + v6027)
  t152 = (v6017 + v3604)
  t153 = (v6057 + v6049)
  t154 = (v6086 + v5744)
  t155 = (v6134 + v6126)
  t156 = (v6136 + v5571)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2998)
  t242 = extract<55:48>(v2998)
  t243 = extract<47:40>(v2998)
  t244 = extract<39:32>(v2998)
  t245 = extract<31:24>(v2998)
  t246 = extract<23:16>(v2998)
  t247 = extract<15:8>(v2998)
  t248 = extract<63:56>(v3121)
  t249 = extract<55:48>(v3121)
  t250 = extract<47:40>(v3121)
  t251 = extract<39:32>(v3121)
  t252 = extract<31:24>(v3121)
  t253 = extract<23:16>(v3121)
  t254 = extract<15:8>(v3121)
  t255 = extract<63:56>(v3213)
  t256 = extract<55:48>(v3213)
  t257 = extract<47:40>(v3213)
  t258 = extract<39:32>(v3213)
  t259 = extract<31:24>(v3213)
  t260 = extract<23:16>(v3213)
  t261 = extract<15:8>(v3213)
  t262 = extract<63:56>(v3424)
  t263 = extract<55:48>(v3424)
  t264 = extract<47:40>(v3424)
  t265 = extract<39:32>(v3424)
  t266 = extract<31:24>(v3424)
  t267 = extract<23:16>(v3424)
  t268 = extract<15:8>(v3424)
  t269 = (extract<31:0>(v3444) + zext<?>(v3587))
  t270 = extract<63:56>(v3617)
  t271 = extract<55:48>(v3617)
  t272 = extract<47:40>(v3617)
  t273 = extract<39:32>(v3617)
  t274 = extract<31:24>(v3617)
  t275 = extract<23:16>(v3617)
  t276 = extract<15:8>(v3617)
  t277 = extract<63:56>(v3645)
  t278 = extract<55:48>(v3645)
  t279 = extract<47:40>(v3645)
  t280 = extract<39:32>(v3645)
  t281 = extract<31:24>(v3645)
  t282 = extract<23:16>(v3645)
  t283 = extract<15:8>(v3645)
  t284 = extract<63:56>(v3658)
  t285 = extract<55:48>(v3658)
  t286 = extract<47:40>(v3658)
  t287 = extract<39:32>(v3658)
  t288 = extract<31:24>(v3658)
  t289 = extract<23:16>(v3658)
  t290 = extract<15:8>(v3658)
  t291 = (v3583 - v3698)
  t292 = (v3593 - zext<?>(v3707))
  t293 = extract<63:56>(v3729)
  t294 = extract<55:48>(v3729)
  t295 = extract<47:40>(v3729)
  t296 = extract<39:32>(v3729)
  t297 = extract<31:24>(v3729)
  t298 = extract<23:16>(v3729)
  t299 = extract<15:8>(v3729)
  t300 = extract<63:56>(v3833)
  t301 = extract<55:48>(v3833)
  t302 = extract<47:40>(v3833)
  t303 = extract<39:32>(v3833)
  t304 = extract<31:24>(v3833)
  t305 = extract<23:16>(v3833)
  t306 = extract<15:8>(v3833)
  t307 = extract<63:56>(v4050)
  t308 = extract<55:48>(v4050)
  t309 = extract<47:40>(v4050)
  t310 = extract<39:32>(v4050)
  t311 = extract<31:24>(v4050)
  t312 = extract<23:16>(v4050)
  t313 = extract<15:8>(v4050)
  t314 = (v4143 - v4150)
  t315 = (extract<31:0>(v4162) & extract<31:0>(v4092))
  t316 = extract<63:56>(v4165)
  t317 = extract<55:48>(v4165)
  t318 = extract<47:40>(v4165)
  t319 = extract<39:32>(v4165)
  t320 = extract<31:24>(v4164)
  t321 = extract<23:16>(v4164)
  t322 = extract<15:8>(v4164)
  t323 = extract<63:56>(v4253)
  t324 = extract<55:48>(v4253)
  t325 = extract<47:40>(v4253)
  t326 = extract<39:32>(v4253)
  t327 = extract<31:24>(v4253)
  t328 = extract<23:16>(v4253)
  t329 = extract<15:8>(v4253)
  t330 = extract<63:56>(v4954)
  t331 = extract<55:48>(v4954)
  t332 = extract<47:40>(v4954)
  t333 = extract<39:32>(v4954)
  t334 = extract<31:24>(v4954)
  t335 = extract<23:16>(v4954)
  t336 = extract<15:8>(v4954)
  t337 = extract<63:56>(v5571)
  t338 = extract<55:48>(v5571)
  t339 = extract<47:40>(v5571)
  t340 = extract<39:32>(v5571)
  t341 = extract<31:24>(v5571)
  t342 = extract<23:16>(v5571)
  t343 = extract<15:8>(v5571)
  t344 = extract<63:56>(v5663)
  t345 = extract<55:48>(v5663)
  t346 = extract<47:40>(v5663)
  t347 = extract<39:32>(v5663)
  t348 = extract<31:24>(v5663)
  t349 = extract<23:16>(v5663)
  t350 = extract<15:8>(v5663)
  t351 = extract<63:56>(v5886)
  t352 = extract<55:48>(v5886)
  t353 = extract<47:40>(v5886)
  t354 = extract<39:32>(v5886)
  t355 = extract<31:24>(v5886)
  t356 = extract<23:16>(v5886)
  t357 = extract<15:8>(v5886)
  t358 = extract<63:56>(v5876)
  t359 = extract<55:48>(v5876)
  t360 = extract<47:40>(v5876)
  t361 = extract<39:32>(v5876)
  t362 = extract<31:24>(v5876)
  t363 = extract<23:16>(v5876)
  t364 = extract<15:8>(v5876)
  t365 = extract<63:56>(v5942)
  t366 = extract<55:48>(v5942)
  t367 = extract<47:40>(v5942)
  t368 = extract<39:32>(v5942)
  t369 = extract<31:24>(v5942)
  t370 = extract<23:16>(v5942)
  t371 = extract<15:8>(v5942)
  t372 = extract<63:56>(v6067)
  t373 = extract<55:48>(v6067)
  t374 = extract<47:40>(v6067)
  t375 = extract<39:32>(v6067)
  t376 = extract<31:24>(v6067)
  t377 = extract<23:16>(v6067)
  t378 = extract<15:8>(v6067)
  t379 = extract<7:0>(v6212)
  t380 = (0x2 * extract<7:0>(v6212))
  t381 = (0x3 * extract<7:0>(v6212))
  t382 = (0x4 * extract<7:0>(v6212))
  t383 = (0x5 * extract<7:0>(v6212))
  t384 = (0x6 * extract<7:0>(v6212))
  t385 = (0x7 * extract<7:0>(v6212))
  t386 = (0x8 * extract<7:0>(v6212))
  t387 = (0x9 * extract<7:0>(v6212))
  t388 = (0xa * extract<7:0>(v6212))
  t389 = (0xb * extract<7:0>(v6212))
  t390 = (0xc * extract<7:0>(v6212))
  t391 = (0xd * extract<7:0>(v6212))
  t392 = (0xe * extract<7:0>(v6212))
  t393 = (0xf * extract<7:0>(v6212))
  t394 = (0x10 * extract<7:0>(v6212))
  t395 = (0x11 * extract<7:0>(v6212))
  t396 = (0x12 * extract<7:0>(v6212))
  t397 = (0x13 * extract<7:0>(v6212))
  t398 = (0x14 * extract<7:0>(v6212))
  t399 = (0x15 * extract<7:0>(v6212))
  t400 = (0x16 * extract<7:0>(v6212))
  t401 = (0x17 * extract<7:0>(v6212))
  t402 = (0x18 * extract<7:0>(v6212))
  t403 = (0x19 * extract<7:0>(v6212))
  t404 = (0x1a * extract<7:0>(v6212))
  t405 = (0x1b * extract<7:0>(v6212))
  t406 = (0x1c * extract<7:0>(v6212))
  t407 = (0x1d * extract<7:0>(v6212))
  t408 = (0x1e * extract<7:0>(v6212))
  t409 = (0x1f * extract<7:0>(v6212))
  t410 = (0x20 * extract<7:0>(v6212))
  t411 = (0x21 * extract<7:0>(v6212))
  t412 = (0x22 * extract<7:0>(v6212))
  t413 = (0x23 * extract<7:0>(v6212))
  t414 = (0x24 * extract<7:0>(v6212))
  t415 = (0x25 * extract<7:0>(v6212))
  t416 = (0x26 * extract<7:0>(v6212))
  t417 = (0x27 * extract<7:0>(v6212))
  t418 = (0x28 * extract<7:0>(v6212))
  t419 = (0x29 * extract<7:0>(v6212))
  t420 = (0x2a * extract<7:0>(v6212))
  t421 = (0x2b * extract<7:0>(v6212))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14002193a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a9311c: mov rbp, rsp
    rbp = v2796;

    // 0x141a93126: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141a9312e: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x141a93155: mov r8, rcx
    r8 = v2848;

    // 0x141a9316a: mov rbx, rcx
    rbx = v2869;

    // 0x141a93171: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141a93192: mov rax, rcx
    rax = v2903;

    // 0x141a93195: add rsi, qword ptr [r12 + 0x120]
    rsi = t1;

    // 0x141a9319d: or rax, r8
    rax = v2850;

    // 0x141a931a0: mov r11, r8
    r11 = v2850;

    // 0x141a931c8: sub rcx, rsi
    rcx = t2;

    // 0x141a931d5: add r14, rcx
    r14 = t3;

    // 0x141a931dc: add r14, rsi
    r14 = v2918;

    // 0x141a93215: lea r10, [rax + r8]
    r10 = v3030;

    // 0x141a9322c: sub rdi, r8
    rdi = v3105;

    // 0x141a9322f: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141a93237: imul rsi, rbx
    rsi = v3097;

    // 0x141a93248: add r10, rdi
    r10 = v3147;

    // 0x141a93258: mov r9, r13
    r9 = v2884;

    // 0x141a9325e: mov r10, r12
    r10 = v2673;

    // 0x141a93265: mov rbx, r8
    rbx = v3121;

    // 0x141a93268: mov rsi, r8
    rsi = v3121;

    // 0x141a9326b: and rsi, rax
    rsi = t4;

    // 0x141a9327c: shr r8, 0x18
    r8 = t5;

    // 0x141a93280: and r8, rax
    r8 = t6;

    // 0x141a93283: shr rbx, 0x30
    rbx = t7;

    // 0x141a9328b: mov rdi, r9
    rdi = v3189;

    // 0x141a93296: mov rdx, r13
    rdx = v3227;

    // 0x141a9329d: mov r12, rdx
    r12 = v3289;

    // 0x141a932a4: add r12, r9
    r12 = v3283;

    // 0x141a932ab: mov rax, rdi
    rax = v3310;

    // 0x141a932b2: add rax, r12
    rax = v3302;

    // 0x141a932c5: mov r10, qword ptr [r10 + 0x150]
    r10 = v2403;

    // 0x141a932cc: mov rsi, rax
    rsi = v3323;

    // 0x141a932cf: lea r15, [rax + r10]
    r15 = v3347;

    // 0x141a932d6: add rax, rax
    rax = v3353;

    // 0x141a932d9: mov r11, r15
    r11 = v3351;

    // 0x141a932dc: sub r15, rax
    r15 = v3351;

    // 0x141a932e3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2884;

    // 0x141a9330e: and r11, rax
    r11 = t8;

    // 0x141a93315: mov r11, r10
    r11 = v3347;

    // 0x141a93318: shr r11, 0x26
    r11 = t9;

    // 0x141a9331c: mov rsi, r14
    rsi = v3340;

    // 0x141a9334d: shr r10, 0x25
    r10 = t10;

    // 0x141a93357: mov r12, qword ptr [rbp - 0x40]
    r12 = v3424;

    // 0x141a9335f: adc esi, r11d
    rsi = t11;

    // 0x141a93362: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141a93366: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x141a9336d: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x141a93378: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x141a9337c: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x141a9338a: mov r9, qword ptr [rax + 0x100]
    r9 = v2055;

    // 0x141a93395: mov r10, qword ptr [rax + 0x158]
    r10 = v2059;

    // 0x141a933a3: mov rbx, qword ptr [rax + 0x1a0]
    rbx = v2742;

    // 0x141a933b4: mov r10, qword ptr [rbp - 0x50]
    r10 = v2998;

    // 0x141a933bc: add esi, ecx
    rsi = t11;

    // 0x141a933c8: and r15, rax
    r15 = t12;

    // 0x141a933ce: sbb esi, r14d
    rsi = t13;

    // 0x141a933d1: shl rsi, 0x26
    rsi = t14;

    // 0x141a933d5: or rsi, r15
    rsi = t15;

    // 0x141a933df: mov rax, rsi
    rax = v3729;

    // 0x141a933e2: sub rax, r8
    rax = t16;

    // 0x141a933ef: add rsi, rax
    rsi = t17;

    // 0x141a933ff: mov r9, rax
    r9 = v3777;

    // 0x141a93402: mov r15, qword ptr [rbp - 0x38]
    r15 = v2869;

    // 0x141a93406: imul rsi, r15
    rsi = v3767;

    // 0x141a93414: mov rdi, rdx
    rdi = v3630;

    // 0x141a93417: xor rdi, rax
    rdi = t18;

    // 0x141a9341a: imul rdi, rax
    rdi = t19;

    // 0x141a9341e: mov rcx, rdi
    rcx = v3804;

    // 0x141a93421: shr rcx, 0x3c
    rcx = t20;

    // 0x141a93425: mov r8, rdi
    r8 = v3804;

    // 0x141a93428: shr r8, 0x20
    r8 = t21;

    // 0x141a9342c: shr r8, cl
    r8 = t22;

    // 0x141a9342f: add r9, rsi
    r9 = t23;

    // 0x141a93436: xor r8, rdi
    r8 = t24;

    // 0x141a93439: imul r8, rax
    r8 = t25;

    // 0x141a9343d: mov r10, r8
    r10 = v3859;

    // 0x141a9344a: mov rdi, rdx
    rdi = v3630;

    // 0x141a9344d: xor rdi, rax
    rdi = t26;

    // 0x141a93450: imul rdi, rax
    rdi = t27;

    // 0x141a93454: mov rcx, rdi
    rcx = v3876;

    // 0x141a93457: shr rcx, 0x3c
    rcx = t28;

    // 0x141a9345b: mov rsi, rdi
    rsi = v3876;

    // 0x141a9345e: shr rsi, 0x20
    rsi = t29;

    // 0x141a93462: shr rsi, cl
    rsi = t30;

    // 0x141a93465: xor rsi, rdi
    rsi = t31;

    // 0x141a93472: mov r9, rdx
    r9 = v3630;

    // 0x141a93475: xor r9, r8
    r9 = t32;

    // 0x141a93478: imul r9, r8
    r9 = t33;

    // 0x141a9347c: mov rcx, r9
    rcx = v3923;

    // 0x141a9347f: shr rcx, 0x3c
    rcx = t34;

    // 0x141a93483: mov rdi, r9
    rdi = v3923;

    // 0x141a93486: shr rdi, 0x20
    rdi = t35;

    // 0x141a9348a: shr rdi, cl
    rdi = t36;

    // 0x141a9348d: imul rsi, rax
    rsi = t37;

    // 0x141a93491: xor rdi, r9
    rdi = t38;

    // 0x141a93494: imul rdi, r8
    rdi = t39;

    // 0x141a93498: xor rdi, rsi
    rdi = t40;

    // 0x141a934a5: mov r8, rdx
    r8 = v3630;

    // 0x141a934a8: xor r8, rax
    r8 = t41;

    // 0x141a934ab: imul r8, rax
    r8 = t42;

    // 0x141a934af: mov rcx, r8
    rcx = v3985;

    // 0x141a934b2: shr rcx, 0x3c
    rcx = t43;

    // 0x141a934b6: mov r9, r8
    r9 = v3985;

    // 0x141a934b9: shr r9, 0x20
    r9 = t44;

    // 0x141a934bd: shr r9, cl
    r9 = t45;

    // 0x141a934ca: xor rcx, rdi
    rcx = t46;

    // 0x141a934cd: xor r9, r8
    r9 = t47;

    // 0x141a934d0: imul r9, rax
    r9 = t48;

    // 0x141a934d4: xor r9, rsi
    r9 = t49;

    // 0x141a934e1: xor r8, r9
    r8 = t50;

    // 0x141a934e4: xor r10, rsi
    r10 = t51;

    // 0x141a934f5: add rdi, r10
    rdi = t52;

    // 0x141a934fa: or r8, rcx
    r8 = t53;

    // 0x141a934fd: sete al
    rax = t54;

    // 0x141a9350a: xor rdx, r8
    rdx = t55;

    // 0x141a9350d: imul rdx, r8
    rdx = t56;

    // 0x141a93511: mov rcx, rdx
    rcx = v4103;

    // 0x141a93514: shr rcx, 0x3c
    rcx = t57;

    // 0x141a93518: mov r9, rdx
    r9 = v4103;

    // 0x141a9351b: shr r9, 0x20
    r9 = t58;

    // 0x141a9351f: shr r9, cl
    r9 = t59;

    // 0x141a93522: xor r9, rdx
    r9 = t60;

    // 0x141a93525: imul r9, r8
    r9 = t61;

    // 0x141a93529: xor r9, rsi
    r9 = t62;

    // 0x141a9353e: sete cl
    rcx = t63;

    // 0x141a93541: and ecx, eax
    rcx = t64;

    // 0x141a93547: imul rdi, rcx
    rdi = t65;

    // 0x141a93555: sub rax, rdi
    rax = t66;

    // 0x141a9355d: mov r9, rax
    r9 = v4197;

    // 0x141a9356a: mov r8, qword ptr [rbp - 0x58]
    r8 = v2884;

    // 0x141a9356e: mov rsi, r8
    rsi = v4205;

    // 0x141a93571: xor rsi, rax
    rsi = v4203;

    // 0x141a93578: mov rcx, rsi
    rcx = v4216;

    // 0x141a9357f: mov rdx, rsi
    rdx = v4216;

    // 0x141a93589: add r9, rdi
    r9 = v4183;

    // 0x141a9358c: mov r11, r9
    r11 = v4245;

    // 0x141a935a0: mov rsi, r8
    rsi = v4205;

    // 0x141a935a3: xor rsi, rax
    rsi = v4266;

    // 0x141a935aa: mov rcx, rsi
    rcx = v4277;

    // 0x141a935b1: mov rdi, rsi
    rdi = v4277;

    // 0x141a935dc: mov rdi, r8
    rdi = v4205;

    // 0x141a935df: mov r9, r8
    r9 = v4205;

    // 0x141a935e2: xor rdi, rsi
    rdi = v4333;

    // 0x141a935e9: mov rcx, rdi
    rcx = v4346;

    // 0x141a935f0: mov r8, rdi
    r8 = v4346;

    // 0x141a93611: mov r14, qword ptr [rbp - 0x18]
    r14 = v2820;

    // 0x141a93618: mov r10, r15
    r10 = v3787;

    // 0x141a9362c: sub rdi, r11
    rdi = t67;

    // 0x141a9362f: imul rdi, rsi
    rdi = v4428;

    // 0x141a93633: mov r15, rdi
    r15 = v4436;

    // 0x141a93646: mov rdi, r9
    rdi = v4337;

    // 0x141a93649: xor rdi, rsi
    rdi = v4451;

    // 0x141a93650: mov rcx, rdi
    rcx = v4462;

    // 0x141a93657: mov r8, rdi
    r8 = v4462;

    // 0x141a93680: mov r8, rcx
    r8 = v4533;

    // 0x141a9368d: mov rdi, r9
    rdi = v4337;

    // 0x141a93690: xor rdi, rsi
    rdi = v4537;

    // 0x141a93697: mov rcx, rdi
    rcx = v4548;

    // 0x141a9369e: mov rax, rdi
    rax = v4548;

    // 0x141a936af: mov r10, r8
    r10 = v4579;

    // 0x141a936c0: sub rax, r11
    rax = t68;

    // 0x141a936c3: mov r12, r11
    r12 = v4253;

    // 0x141a936ca: sub rax, r15
    rax = t69;

    // 0x141a936cd: mov r11, r15
    r11 = v4440;

    // 0x141a936da: mov r9, rbx
    r9 = v3671;

    // 0x141a936dd: mov rdi, rbx
    rdi = v3671;

    // 0x141a936e7: mov rcx, rdi
    rcx = v4661;

    // 0x141a936ee: mov rsi, rdi
    rsi = v4661;

    // 0x141a93702: add r13, rax
    r13 = t70;

    // 0x141a93716: mov rdi, rbx
    rdi = v3671;

    // 0x141a93720: mov rcx, rdi
    rcx = v4722;

    // 0x141a93727: mov rax, rdi
    rax = v4722;

    // 0x141a93752: mov rdi, rbx
    rdi = v3671;

    // 0x141a9375c: mov rcx, rdi
    rcx = v4789;

    // 0x141a93763: mov r8, rdi
    r8 = v4789;

    // 0x141a93788: mov rdi, r14
    rdi = v4402;

    // 0x141a9378f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2850;

    // 0x141a9379e: lea rdi, [r15 + r13]
    rdi = v4440;

    // 0x141a937a2: add rdi, r12
    rdi = t71;

    // 0x141a937af: sub r10, rdi
    r10 = t72;

    // 0x141a937c6: mov r14, rbx
    r14 = v3671;

    // 0x141a937d0: mov rcx, r14
    rcx = v4921;

    // 0x141a937d7: mov r15, r14
    r15 = v4921;

    // 0x141a937eb: mov r12, qword ptr [rbp - 0x28]
    r12 = v3155;

    // 0x141a937ef: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3833;

    // 0x141a93834: mov rcx, r9
    rcx = v5035;

    // 0x141a9383b: mov r8, r9
    r8 = v5035;

    // 0x141a93853: mov r9, qword ptr [rbp - 0x70]
    r9 = v4253;

    // 0x141a93857: sub r8, r9
    r8 = t73;

    // 0x141a9385a: sub r8, r11
    r8 = t74;

    // 0x141a9385d: sub r8, r13
    r8 = v5103;

    // 0x141a93860: sub r8, r10
    r8 = v5111;

    // 0x141a9386d: mov r12, qword ptr [rbp - 0x88]
    r12 = v3121;

    // 0x141a93874: mov r14, r12
    r14 = v5129;

    // 0x141a93877: xor r14, rbx
    r14 = t75;

    // 0x141a9387a: imul r14, rbx
    r14 = t76;

    // 0x141a9387e: mov rcx, r14
    rcx = v5140;

    // 0x141a93881: shr rcx, 0x3c
    rcx = t77;

    // 0x141a93885: mov rdx, r14
    rdx = v5140;

    // 0x141a93888: shr rdx, 0x20
    rdx = t78;

    // 0x141a9388c: shr rdx, cl
    rdx = t79;

    // 0x141a93899: add rsi, r8
    rsi = t80;

    // 0x141a9389c: xor rdx, r14
    rdx = t81;

    // 0x141a9389f: imul rdx, rbx
    rdx = t82;

    // 0x141a938ad: mov rbx, r12
    rbx = v5129;

    // 0x141a938b0: xor rbx, r8
    rbx = t83;

    // 0x141a938b3: imul rbx, r8
    rbx = t84;

    // 0x141a938b7: mov rcx, rbx
    rcx = v5201;

    // 0x141a938ba: shr rcx, 0x3c
    rcx = t85;

    // 0x141a938be: mov r14, rbx
    r14 = v5201;

    // 0x141a938c1: shr r14, 0x20
    r14 = t86;

    // 0x141a938c5: shr r14, cl
    r14 = t87;

    // 0x141a938c8: xor r14, rbx
    r14 = t88;

    // 0x141a938cb: imul r14, r8
    r14 = t89;

    // 0x141a938cf: xor r14, rdx
    r14 = t90;

    // 0x141a938dc: xor r8, r14
    r8 = t91;

    // 0x141a938e9: mov r15, r12
    r15 = v5129;

    // 0x141a938ec: xor r15, r14
    r15 = t92;

    // 0x141a938ef: imul r15, r14
    r15 = t93;

    // 0x141a938f3: mov rcx, r15
    rcx = v5268;

    // 0x141a938f6: shr rcx, 0x3c
    rcx = t94;

    // 0x141a938fa: mov rbx, r15
    rbx = v5268;

    // 0x141a938fd: shr rbx, 0x20
    rbx = t95;

    // 0x141a93901: shr rbx, cl
    rbx = t96;

    // 0x141a93904: xor rbx, r15
    rbx = t97;

    // 0x141a93907: imul rbx, r14
    rbx = t98;

    // 0x141a9390b: xor rbx, rdx
    rbx = t99;

    // 0x141a93918: mov rax, r12
    rax = v5129;

    // 0x141a9391b: xor rax, r14
    rax = t100;

    // 0x141a9391e: imul rax, r14
    rax = t101;

    // 0x141a93922: mov rcx, rax
    rcx = v5326;

    // 0x141a93925: shr rcx, 0x3c
    rcx = t102;

    // 0x141a93929: mov r15, rax
    r15 = v5326;

    // 0x141a9392c: shr r15, 0x20
    r15 = t103;

    // 0x141a93930: shr r15, cl
    r15 = t104;

    // 0x141a9393d: xor rcx, rbx
    rcx = t105;

    // 0x141a93940: or rcx, r8
    rcx = t106;

    // 0x141a93943: xor r15, rax
    r15 = t107;

    // 0x141a93946: imul r15, r14
    r15 = t108;

    // 0x141a9394a: xor r15, rdx
    r15 = t109;

    // 0x141a93957: xor rax, r15
    rax = t110;

    // 0x141a93962: or rax, rcx
    rax = t111;

    // 0x141a93965: sete r8b
    r8 = t112;

    // 0x141a93977: mov r14, r12
    r14 = v5129;

    // 0x141a9397a: xor r14, rax
    r14 = t113;

    // 0x141a9397d: imul r14, rax
    r14 = t114;

    // 0x141a93981: mov rcx, r14
    rcx = v5436;

    // 0x141a93984: shr rcx, 0x3c
    rcx = t115;

    // 0x141a93988: mov rbx, r14
    rbx = v5436;

    // 0x141a9398b: shr rbx, 0x20
    rbx = t116;

    // 0x141a9398f: shr rbx, cl
    rbx = t117;

    // 0x141a93992: xor rbx, r14
    rbx = t118;

    // 0x141a93995: imul rbx, rax
    rbx = t119;

    // 0x141a93999: xor rbx, rdx
    rbx = t120;

    // 0x141a9399c: sub rbx, r9
    rbx = t121;

    // 0x141a9399f: sub rbx, r11
    rbx = t122;

    // 0x141a939a2: sub rbx, r13
    rbx = v5491;

    // 0x141a939a5: sub rbx, r10
    rbx = v5499;

    // 0x141a939a8: sub rbx, rsi
    rbx = v5507;

    // 0x141a939b5: add rax, rbx
    rax = t123;

    // 0x141a939b8: add rdi, qword ptr [rbp - 0x10]
    rdi = t124;

    // 0x141a939bc: add rdi, r10
    rdi = v5533;

    // 0x141a939bf: add rdi, rsi
    rdi = v5541;

    // 0x141a939cc: add rcx, rdi
    rcx = t125;

    // 0x141a939d3: add rcx, rax
    rcx = v5559;

    // 0x141a939da: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3617;

    // 0x141a939e1: mov r9, qword ptr [rbp - 0x90]
    r9 = v3658;

    // 0x141a939e8: sub rdx, r9
    rdx = t126;

    // 0x141a939f5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4165;

    // 0x141a939f9: imul rax, rcx
    rax = t127;

    // 0x141a93a07: imul r14, rcx
    r14 = t128;

    // 0x141a93a0b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3046;

    // 0x141a93a0f: or rcx, rsi
    rcx = v5604;

    // 0x141a93a12: imul rcx, rdx
    rcx = t129;

    // 0x141a93a16: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3645;

    // 0x141a93a1a: sub rdi, r9
    rdi = t130;

    // 0x141a93a1d: lea r10, [rcx + r9]
    r10 = t131;

    // 0x141a93a21: sub rdi, rcx
    rdi = t132;

    // 0x141a93a24: sub rdx, rcx
    rdx = t133;

    // 0x141a93a27: mov r9, qword ptr [rbp - 0x78]
    r9 = v4408;

    // 0x141a93a2b: imul rdi, r9
    rdi = v5641;

    // 0x141a93a2f: add r10, rdi
    r10 = t134;

    // 0x141a93a36: sub rdx, rdi
    rdx = t135;

    // 0x141a93a39: mov rdi, rdx
    rdi = v5682;

    // 0x141a93a3c: mov cl, byte ptr [rbp - 1]
    rcx = t136;

    // 0x141a93a3f: not cl
    rcx = t137;

    // 0x141a93a47: or rbx, qword ptr [rbp - 0xa8]
    rbx = v2903;

    // 0x141a93a58: add r13, r14
    r13 = t138;

    // 0x141a93a5f: sub r14, r13
    r14 = v5612;

    // 0x141a93a6c: add r12, r14
    r12 = t139;

    // 0x141a93a6f: imul r12, r9
    r12 = v5736;

    // 0x141a93a73: sub r14, r12
    r14 = t140;

    // 0x141a93a80: add r15, r14
    r15 = t141;

    // 0x141a93a83: mov r11, qword ptr [rbp - 0x38]
    r11 = v4579;

    // 0x141a93a8b: sub r14, r15
    r14 = v5748;

    // 0x141a93a98: add r9, r14
    r9 = t142;

    // 0x141a93a9b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4864;

    // 0x141a93aa3: sub r14, r9
    r14 = v5772;

    // 0x141a93ab0: add r10, r14
    r10 = t143;

    // 0x141a93ab3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5008;

    // 0x141a93abb: sub r14, r10
    r14 = v5796;

    // 0x141a93ac8: add rsi, r14
    rsi = t144;

    // 0x141a93acf: or r8, rcx
    r8 = v5790;

    // 0x141a93ad2: or rbx, r11
    rbx = v5766;

    // 0x141a93ad5: mov rcx, rdx
    rcx = v5814;

    // 0x141a93ad8: or r11, rdx
    r11 = v5814;

    // 0x141a93adb: or r11, r8
    r11 = v5842;

    // 0x141a93ae2: add rdi, qword ptr [rbp - 0x48]
    rdi = v5663;

    // 0x141a93ae6: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x141a93aea: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5571;

    // 0x141a93af5: or rbx, r8
    rbx = v5842;

    // 0x141a93af8: mov rdx, rcx
    rdx = v5856;

    // 0x141a93afb: or rbx, rcx
    rbx = v5856;

    // 0x141a93afe: mov r8, qword ptr [rbp - 0x58]
    r8 = v2884;

    // 0x141a93b02: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3729;

    // 0x141a93b06: sub r8, rcx
    r8 = t145;

    // 0x141a93b0d: add r8, rcx
    r8 = v5928;

    // 0x141a93b17: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3632;

    // 0x141a93b1e: add rax, r8
    rax = t146;

    // 0x141a93b21: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4050;

    // 0x141a93b25: sub r8, rcx
    r8 = t147;

    // 0x141a93b32: add r11, r8
    r11 = t148;

    // 0x141a93b3a: add r11, rcx
    r11 = v5971;

    // 0x141a93b47: sub r8, r11
    r8 = t149;

    // 0x141a93b4f: add r8, r11
    r8 = v5995;

    // 0x141a93b52: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5075;

    // 0x141a93b56: sub rcx, r8
    rcx = t150;

    // 0x141a93b63: add r11, rcx
    r11 = t151;

    // 0x141a93b6a: add r8, qword ptr [rbp - 0x10]
    r8 = t152;

    // 0x141a93b78: add rbx, r8
    rbx = t153;

    // 0x141a93b7b: add rbx, r11
    rbx = v6059;

    // 0x141a93b85: add rax, r13
    rax = v5963;

    // 0x141a93b88: add rax, r12
    rax = t154;

    // 0x141a93b8b: add rax, r15
    rax = v6094;

    // 0x141a93b8e: add rax, r9
    rax = v6102;

    // 0x141a93b91: add rax, r10
    rax = v6110;

    // 0x141a93b94: add rax, rsi
    rax = v6118;

    // 0x141a93ba1: add rcx, rax
    rcx = t155;

    // 0x141a93ba4: add rcx, qword ptr [rbp - 0x20]
    rcx = t156;

    // 0x141a93ba8: mov r12, r14
    r12 = v5884;

    // 0x141a93bb2: pop rbp
    rbp = v2057;

    // 0x140446143: mov rsp, r12
    rsp = v6152;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5876;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v2058;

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
    rax = v5942;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140446153: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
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
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x14042b7c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14002194b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140021959: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14002196b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x5a;
    *(uint8_t*)0x7fff001fefe6 = 0x22;
    *(uint8_t*)0x7fff001fefe5 = 0x1e;
    *(uint8_t*)0x7fff001fefe4 = 0x75;
    *(uint8_t*)0x7fff001fefe3 = 0x36;
    *(uint8_t*)0x7fff001fefe2 = 0xf9;
    *(uint8_t*)0x7fff001fefe1 = 0xde;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140021980: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x98;
    *(uint8_t*)0x7fff001fefee = 0x85;
    *(uint8_t*)0x7fff001fefed = 0xf9;
    *(uint8_t*)0x7fff001fefec = 0xc4;
    *(uint8_t*)0x7fff001fefeb = 0x23;
    *(uint8_t*)0x7fff001fefea = 0xc6;
    *(uint8_t*)0x7fff001fefe9 = 0xc4;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141a9311b: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a9314f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd4cfc7dd3f34c70a;

    // 0x141a93164: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4fb46b23427e5a16;

    // 0x141a9316d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2869;

    // 0x141a93185: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4fb46b23427e5a15;

    // 0x141a9318b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2903;

    // 0x141a931a3: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2850;

    // 0x141a931df: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t241;
    *(uint8_t*)0x7fff001fede6 = t242;
    *(uint8_t*)0x7fff001fede5 = t243;
    *(uint8_t*)0x7fff001fede4 = t244;
    *(uint8_t*)0x7fff001fede3 = t245;
    *(uint8_t*)0x7fff001fede2 = t246;
    *(uint8_t*)0x7fff001fede1 = t247;
    *(uint64_t*)0x7fff001fede0 = v2998;

    // 0x141a931ed: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x141a931fd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3046;

    // 0x141a9324b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3155;

    // 0x141a93254: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2884;

    // 0x141a93261: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141a93275: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t248;
    *(uint8_t*)0x7fff001fedae = t249;
    *(uint8_t*)0x7fff001fedad = t250;
    *(uint8_t*)0x7fff001fedac = t251;
    *(uint8_t*)0x7fff001fedab = t252;
    *(uint8_t*)0x7fff001fedaa = t253;
    *(uint8_t*)0x7fff001feda9 = t254;
    *(uint64_t*)0x7fff001feda8 = v3121;

    // 0x141a9328e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
    *(uint64_t*)0x7fff001fee20 = v3213;

    // 0x141a9330a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3406;

    // 0x141a93311: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t262;
    *(uint8_t*)0x7fff001fedf6 = t263;
    *(uint8_t*)0x7fff001fedf5 = t264;
    *(uint8_t*)0x7fff001fedf4 = t265;
    *(uint8_t*)0x7fff001fedf3 = t266;
    *(uint8_t*)0x7fff001fedf2 = t267;
    *(uint8_t*)0x7fff001fedf1 = t268;
    *(uint64_t*)0x7fff001fedf0 = v3424;

    // 0x141a9332d: cmp r9, r12
    *(bytes<0>*)<sym> = v3283;

    // 0x141a9333c: cmp r14, r12
    *(bytes<0>*)<sym> = v3340;

    // 0x141a9335b: cmp r12, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v3583;

    // 0x141a9335f: adc esi, r11d
    *(bytes<0>*)<sym> = t269;

    // 0x141a93369: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xf0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x1a;
    *(uint8_t*)0x7fff001fee24 = 0xd4;
    *(uint8_t*)0x7fff001fee23 = 0xe9;
    *(uint8_t*)0x7fff001fee22 = 0xd3;
    *(uint8_t*)0x7fff001fee21 = 0x27;
    *(uint64_t*)0x7fff001fee20 = v3604;

    // 0x141a93371: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t270;
    *(uint8_t*)0x7fff001fed9e = t271;
    *(uint8_t*)0x7fff001fed9d = t272;
    *(uint8_t*)0x7fff001fed9c = t273;
    *(uint8_t*)0x7fff001fed9b = t274;
    *(uint8_t*)0x7fff001fed9a = t275;
    *(uint8_t*)0x7fff001fed99 = t276;
    *(uint64_t*)0x7fff001fed98 = v3617;

    // 0x141a93383: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3632;

    // 0x141a93391: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t277;
    *(uint8_t*)0x7fff001fedee = t278;
    *(uint8_t*)0x7fff001feded = t279;
    *(uint8_t*)0x7fff001fedec = t280;
    *(uint8_t*)0x7fff001fedeb = t281;
    *(uint8_t*)0x7fff001fedea = t282;
    *(uint8_t*)0x7fff001fede9 = t283;
    *(uint64_t*)0x7fff001fede8 = v3645;

    // 0x141a9339c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t284;
    *(uint8_t*)0x7fff001feda6 = t285;
    *(uint8_t*)0x7fff001feda5 = t286;
    *(uint8_t*)0x7fff001feda4 = t287;
    *(uint8_t*)0x7fff001feda3 = t288;
    *(uint8_t*)0x7fff001feda2 = t289;
    *(uint8_t*)0x7fff001feda1 = t290;
    *(uint64_t*)0x7fff001feda0 = v3658;

    // 0x141a933b8: mov qword ptr [rax + r10], r9
    *(uint8_t*)0x14f = t277;
    *(uint8_t*)0x14e = t278;
    *(uint8_t*)0x14d = t279;
    *(uint8_t*)0x14c = t280;
    *(uint8_t*)0x14b = t281;
    *(uint8_t*)0x14a = t282;
    *(uint8_t*)0x149 = t283;
    *(uint64_t*)0x148 = v3645;

    // 0x141a933cb: cmp r12, r15
    *(bytes<0>*)<sym> = t291;

    // 0x141a933ce: sbb esi, r14d
    *(bytes<0>*)<sym> = t292;

    // 0x141a933d8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t293;
    *(uint8_t*)0x7fff001fede6 = t294;
    *(uint8_t*)0x7fff001fede5 = t295;
    *(uint8_t*)0x7fff001fede4 = t296;
    *(uint8_t*)0x7fff001fede3 = t297;
    *(uint8_t*)0x7fff001fede2 = t298;
    *(uint8_t*)0x7fff001fede1 = t299;
    *(uint64_t*)0x7fff001fede0 = v3729;

    // 0x141a93432: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t300;
    *(uint8_t*)0x7fff001fee06 = t301;
    *(uint8_t*)0x7fff001fee05 = t302;
    *(uint8_t*)0x7fff001fee04 = t303;
    *(uint8_t*)0x7fff001fee03 = t304;
    *(uint8_t*)0x7fff001fee02 = t305;
    *(uint8_t*)0x7fff001fee01 = t306;
    *(uint64_t*)0x7fff001fee00 = v3833;

    // 0x141a934e7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t307;
    *(uint8_t*)0x7fff001fedf6 = t308;
    *(uint8_t*)0x7fff001fedf5 = t309;
    *(uint8_t*)0x7fff001fedf4 = t310;
    *(uint8_t*)0x7fff001fedf3 = t311;
    *(uint8_t*)0x7fff001fedf2 = t312;
    *(uint8_t*)0x7fff001fedf1 = t313;
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x141a93536: cmp r9, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x141a93541: and ecx, eax
    *(bytes<0>*)<sym> = t315;

    // 0x141a93543: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t316;
    *(uint8_t*)0x7fff001fedb6 = t317;
    *(uint8_t*)0x7fff001fedb5 = t318;
    *(uint8_t*)0x7fff001fedb4 = t319;
    *(uint8_t*)0x7fff001fedb3 = t320;
    *(uint8_t*)0x7fff001fedb2 = t321;
    *(uint8_t*)0x7fff001fedb1 = t322;
    *(uint64_t*)0x7fff001fedb0 = v4165;

    // 0x141a9361e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4408;

    // 0x141a9367a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe1875f86c1f6ff33;

    // 0x141a936b2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4579;

    // 0x141a936c6: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t323;
    *(uint8_t*)0x7fff001fedc6 = t324;
    *(uint8_t*)0x7fff001fedc5 = t325;
    *(uint8_t*)0x7fff001fedc4 = t326;
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint64_t*)0x7fff001fedc0 = v4253;

    // 0x141a9378b: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x6f;

    // 0x141a9379a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4864;

    // 0x141a937f3: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = t330;
    *(uint8_t*)0x7fff001ff00e = t331;
    *(uint8_t*)0x7fff001ff00d = t332;
    *(uint8_t*)0x7fff001ff00c = t333;
    *(uint8_t*)0x7fff001ff00b = t334;
    *(uint8_t*)0x7fff001ff00a = t335;
    *(uint8_t*)0x7fff001ff009 = t336;
    *(uint64_t*)0x7fff001ff008 = v4954;

    // 0x141a9380e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x37c300133225d6a5;

    // 0x141a9381f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5008;

    // 0x141a9384f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x25;
    *(uint8_t*)0x7fff001fee06 = 0x1a;
    *(uint8_t*)0x7fff001fee05 = 0xa7;
    *(uint8_t*)0x7fff001fee04 = 0x94;
    *(uint8_t*)0x7fff001fee03 = 0xcc;
    *(uint8_t*)0x7fff001fee02 = 0x94;
    *(uint8_t*)0x7fff001fee01 = 0xea;
    *(uint64_t*)0x7fff001fee00 = v5075;

    // 0x141a939d6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v5571;

    // 0x141a93a32: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v5663;

    // 0x141a93aee: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t351;
    *(uint8_t*)0x7fff001fee46 = t352;
    *(uint8_t*)0x7fff001fee45 = t353;
    *(uint8_t*)0x7fff001fee44 = t354;
    *(uint8_t*)0x7fff001fee43 = t355;
    *(uint8_t*)0x7fff001fee42 = t356;
    *(uint8_t*)0x7fff001fee41 = t357;
    *(uint64_t*)0x7fff001fee40 = v5886;

    // 0x141a93af1: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
    *(uint64_t*)0x7fff001fee48 = v5876;

    // 0x141a93b10: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
    *(uint64_t*)0x7fff001fef30 = v5942;

    // 0x141a93b7e: mov qword ptr [r14 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t372;
    *(uint8_t*)0x7fff001fefde = t373;
    *(uint8_t*)0x7fff001fefdd = t374;
    *(uint8_t*)0x7fff001fefdc = t375;
    *(uint8_t*)0x7fff001fefdb = t376;
    *(uint8_t*)0x7fff001fefda = t377;
    *(uint8_t*)0x7fff001fefd9 = t378;
    *(uint64_t*)0x7fff001fefd8 = v6067;

    // 0x140446146: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x14044614b;

    // 0x140446153: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x140446157;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;
```
