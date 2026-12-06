# Devirtualized pseudocode — chain bdll_1803e904d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e904d` |
| seed | `0xbaf2f4d7d445c95e` |
| insns_emulated | `3396` |
| expected_insns | `723` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 693 |
| raw mem_writes | 6173 |
| stmts after lifting | 1728 |
| constant-only writes before fold | 956 |
| constant-only writes after fold  | 956 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 428 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1468
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2050), 0x1)
    t3 = (v2948 + v2792)
    t4 = (v2894 - v2955)
    t5 = (v2971 + v2963)
    t6 = (v3091 ^ v3089)
    t7 = (v3095 * v3089)
    t8 = (v3106 >> 0x3c)
    t9 = (v3115 >> 0x20)
   t10 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t11 = (v3133 ^ v3131)
   t12 = (v3137 * v3131)
   t13 = (v3148 >> 0x3c)
   t14 = (v3157 >> 0x20)
   t15 = (v3159 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t16 = (v3124 ^ v3102)
   t17 = (v3173 * v3089)
   t18 = (v3166 ^ v3144)
   t19 = (v3184 * v3131)
   t20 = (v3180 ^ v3191)
   t21 = (v3202 + v3195)
   t22 = (v3214 ^ v3212)
   t23 = (v3216 * v3212)
   t24 = (v3227 >> 0x3c)
   t25 = (v3236 >> 0x20)
   t26 = (v3238 >> (zext<64>(extract<7:0>(v3229)) & 0x3f))
   t27 = (v3245 ^ v3223)
   t28 = (v3252 * v3212)
   t29 = (v3259 ^ v3191)
   t30 = (v3270 ^ v3263)
   t31 = (v3281 ^ v3279)
   t32 = (v3294 * v3279)
   t33 = (v3305 >> 0x3c)
   t34 = (v3314 >> 0x20)
   t35 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t36 = (v3323 ^ v3301)
   t37 = (v3330 * v3279)
   t38 = (v3337 ^ v3191)
   t39 = (v3348 ^ v3341)
   t40 = (v3350 | v3272)
   t41 = concat(0x0, ((v3369 == 1) ? 0x1 : 0x0))
   t42 = (v3375 ^ v3373)
   t43 = (v3377 * v3373)
   t44 = (v3388 >> 0x3c)
   t45 = (v3397 >> 0x20)
   t46 = (v3399 >> (zext<64>(extract<7:0>(v3390)) & 0x3f))
   t47 = (v3406 ^ v3384)
   t48 = (v3413 * v3373)
   t49 = (v3420 ^ v3191)
   t50 = concat(0x0, ((v3446 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3494)
   t52 = (v3204 * v3495)
   t53 = (v3699 - v3658)
   t54 = (v3709 + v3658)
   t55 = (v4063 - v4055)
   t56 = (v4073 + v4065)
   t57 = concat(extract<63:8>(v4055), 0x1)
   t58 = (v4302 - v4087)
   t59 = (v4545 - v4087)
   t60 = (v4547 - v4325)
   t61 = (v4605 + v4555)
   t62 = (v4775 + v4087)
   t63 = (v4785 - v4777)
   t64 = (v4976 - v4087)
   t65 = (v4978 - v4325)
   t66 = (v5010 + v5002)
   t67 = (v4777 + v3773)
   t68 = (v5036 + v5028)
   t69 = (v5061 & v5086)
   t70 = (v5127 - v5095)
   t71 = (v5211 + v5095)
   t72 = (v5234 - v5236)
   t73 = -(v5236)
   t74 = (v5281 + v5285)
   t75 = (v5273 - v5285)
   t76 = (v5344 - v5088)
   t77 = (v5354 + v5088)
   t78 = (v5459 & v5455)
   t79 = (v5505 + v5457)
   t80 = (v5505 & v5457)
   t81 = (v5517 + v5517)
   t82 = (v5515 - v5524)
   t83 = (v5513 & v5455)
   t84 = (v5532 & v5455)
   t85 = (v5283 >> 0x25)
   t86 = (v5600 >> 0x25)
   t87 = concat(0x0, (((~(v5618) & ~(v5622)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5626)
   t89 = (v5579 >> 0x24)
   t90 = zext<?>(v5642)
   t91 = zext<?>(v5645)
   t92 = (v5648 >> 0x24)
   t93 = zext<?>(v5657)
   t94 = zext<?>(v5673)
   t95 = zext<?>(v5682)
   t96 = (v5534 & v5455)
   t97 = zext<?>(v5706)
   t98 = (v5707 << 0x25)
   t99 = (v5715 | v5691)
  t100 = concat(extract<63:8>(v5602), 0x0)
  t101 = concat(extract<63:8>(v5790), 0x1)
  t102 = concat(extract<63:8>(v5790), 0x0)
  t103 = -(v5722)
  t104 = (v6077 * v6079)
  t105 = (v6085 * v6079)
  t106 = (v6091 + v6087)
  t107 = (v6087 - v6101)
  t108 = (v6113 + v6105)
  t109 = (v6135 + v6127)
  t110 = (v6127 - v6145)
  t111 = (v6157 + v6149)
  t112 = (v6179 + v6171)
  t113 = (v6201 + v6193)
  t114 = (v6081 + v6044)
  t115 = (v6215 + v6101)
  t116 = (v6231 + v6145)
  t117 = (v6271 + v6263)
  t118 = (v6273 + v5751)
  t119 = extract<63:56>(v2059)
  t120 = extract<55:48>(v2059)
  t121 = extract<47:40>(v2059)
  t122 = extract<39:32>(v2059)
  t123 = extract<31:24>(v2059)
  t124 = extract<23:16>(v2059)
  t125 = extract<15:8>(v2059)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2056)
  t134 = extract<55:48>(v2056)
  t135 = extract<47:40>(v2056)
  t136 = extract<39:32>(v2056)
  t137 = extract<31:24>(v2056)
  t138 = extract<23:16>(v2056)
  t139 = extract<15:8>(v2056)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2049)
  t148 = extract<55:48>(v2049)
  t149 = extract<47:40>(v2049)
  t150 = extract<39:32>(v2049)
  t151 = extract<31:24>(v2049)
  t152 = extract<23:16>(v2049)
  t153 = extract<15:8>(v2049)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2051)
  t169 = extract<55:48>(v2051)
  t170 = extract<47:40>(v2051)
  t171 = extract<39:32>(v2051)
  t172 = extract<31:24>(v2051)
  t173 = extract<23:16>(v2051)
  t174 = extract<15:8>(v2051)
  t175 = extract<63:56>(v2247)
  t176 = extract<55:48>(v2247)
  t177 = extract<47:40>(v2247)
  t178 = extract<39:32>(v2247)
  t179 = extract<31:24>(v2247)
  t180 = extract<23:16>(v2247)
  t181 = extract<15:8>(v2247)
  t182 = extract<63:56>(v2058)
  t183 = extract<55:48>(v2058)
  t184 = extract<47:40>(v2058)
  t185 = extract<39:32>(v2058)
  t186 = extract<31:24>(v2058)
  t187 = extract<23:16>(v2058)
  t188 = extract<15:8>(v2058)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2792)
  t204 = extract<55:48>(v2792)
  t205 = extract<47:40>(v2792)
  t206 = extract<39:32>(v2792)
  t207 = extract<31:24>(v2792)
  t208 = extract<23:16>(v2792)
  t209 = extract<15:8>(v2792)
  t210 = extract<63:56>(v3010)
  t211 = extract<55:48>(v3010)
  t212 = extract<47:40>(v3010)
  t213 = extract<39:32>(v3010)
  t214 = extract<31:24>(v3010)
  t215 = extract<23:16>(v3010)
  t216 = extract<15:8>(v3010)
  t217 = extract<63:56>(v3135)
  t218 = extract<55:48>(v3135)
  t219 = extract<47:40>(v3135)
  t220 = extract<39:32>(v3135)
  t221 = extract<31:24>(v3135)
  t222 = extract<23:16>(v3135)
  t223 = extract<15:8>(v3135)
  t224 = (v3424 - v3431)
  t225 = (extract<31:0>(v3450) & extract<31:0>(v3371))
  t226 = extract<63:56>(v3495)
  t227 = extract<55:48>(v3495)
  t228 = extract<47:40>(v3495)
  t229 = extract<39:32>(v3495)
  t230 = extract<31:24>(v3494)
  t231 = extract<23:16>(v3494)
  t232 = extract<15:8>(v3494)
  t233 = extract<63:56>(v3786)
  t234 = extract<55:48>(v3786)
  t235 = extract<47:40>(v3786)
  t236 = extract<39:32>(v3786)
  t237 = extract<31:24>(v3786)
  t238 = extract<23:16>(v3786)
  t239 = extract<15:8>(v3786)
  t240 = extract<63:56>(v3812)
  t241 = extract<55:48>(v3812)
  t242 = extract<47:40>(v3812)
  t243 = extract<39:32>(v3812)
  t244 = extract<31:24>(v3812)
  t245 = extract<23:16>(v3812)
  t246 = extract<15:8>(v3812)
  t247 = extract<63:56>(v3825)
  t248 = extract<55:48>(v3825)
  t249 = extract<47:40>(v3825)
  t250 = extract<39:32>(v3825)
  t251 = extract<31:24>(v3825)
  t252 = extract<23:16>(v3825)
  t253 = extract<15:8>(v3825)
  t254 = extract<63:56>(v3838)
  t255 = extract<55:48>(v3838)
  t256 = extract<47:40>(v3838)
  t257 = extract<39:32>(v3838)
  t258 = extract<31:24>(v3838)
  t259 = extract<23:16>(v3838)
  t260 = extract<15:8>(v3838)
  t261 = extract<63:56>(v3851)
  t262 = extract<55:48>(v3851)
  t263 = extract<47:40>(v3851)
  t264 = extract<39:32>(v3851)
  t265 = extract<31:24>(v3851)
  t266 = extract<23:16>(v3851)
  t267 = extract<15:8>(v3851)
  t268 = extract<63:56>(v3888)
  t269 = extract<55:48>(v3888)
  t270 = extract<47:40>(v3888)
  t271 = extract<39:32>(v3888)
  t272 = extract<31:24>(v3888)
  t273 = extract<23:16>(v3888)
  t274 = extract<15:8>(v3888)
  t275 = extract<63:56>(v3903)
  t276 = extract<55:48>(v3903)
  t277 = extract<47:40>(v3903)
  t278 = extract<39:32>(v3903)
  t279 = extract<31:24>(v3903)
  t280 = extract<23:16>(v3903)
  t281 = extract<15:8>(v3903)
  t282 = extract<63:56>(v5108)
  t283 = extract<55:48>(v5108)
  t284 = extract<47:40>(v5108)
  t285 = extract<39:32>(v5108)
  t286 = extract<31:24>(v5108)
  t287 = extract<23:16>(v5108)
  t288 = extract<15:8>(v5108)
  t289 = extract<63:56>(v5215)
  t290 = extract<55:48>(v5215)
  t291 = extract<47:40>(v5215)
  t292 = extract<39:32>(v5215)
  t293 = extract<31:24>(v5215)
  t294 = extract<23:16>(v5215)
  t295 = extract<15:8>(v5215)
  t296 = extract<63:56>(v5325)
  t297 = extract<55:48>(v5325)
  t298 = extract<47:40>(v5325)
  t299 = extract<39:32>(v5325)
  t300 = extract<31:24>(v5325)
  t301 = extract<23:16>(v5325)
  t302 = extract<15:8>(v5325)
  t303 = extract<63:56>(v5358)
  t304 = extract<55:48>(v5358)
  t305 = extract<47:40>(v5358)
  t306 = extract<39:32>(v5358)
  t307 = extract<31:24>(v5358)
  t308 = extract<23:16>(v5358)
  t309 = extract<15:8>(v5358)
  t310 = -(v5579)
  t311 = extract<31:0>(v5593)
  t312 = extract<31:0>((v5627 + v5624))
  t313 = extract<31:0>((v5635 + (v5643 * 0x2)))
  t314 = (v5645 & extract<31:0>(v5650))
  t315 = (v5586 - v5461)
  t316 = ((v5626 + extract<31:0>(v5602)) + zext<?>(v5667))
  t317 = (v5673 + extract<31:0>(v5624))
  t318 = (v5586 - v5691)
  t319 = (v5682 - (v5657 + zext<?>(v5700)))
  t320 = extract<63:56>(v5751)
  t321 = extract<55:48>(v5751)
  t322 = extract<47:40>(v5751)
  t323 = extract<39:32>(v5751)
  t324 = extract<31:24>(v5751)
  t325 = extract<23:16>(v5751)
  t326 = extract<15:8>(v5751)
  t327 = extract<63:56>(v5764)
  t328 = extract<55:48>(v5764)
  t329 = extract<47:40>(v5764)
  t330 = extract<39:32>(v5764)
  t331 = extract<31:24>(v5764)
  t332 = extract<23:16>(v5764)
  t333 = extract<15:8>(v5764)
  t334 = extract<63:56>(v5777)
  t335 = extract<55:48>(v5777)
  t336 = extract<47:40>(v5777)
  t337 = extract<39:32>(v5777)
  t338 = extract<31:24>(v5777)
  t339 = extract<23:16>(v5777)
  t340 = extract<15:8>(v5777)
  t341 = extract<63:56>(v5790)
  t342 = extract<55:48>(v5790)
  t343 = extract<47:40>(v5790)
  t344 = extract<39:32>(v5790)
  t345 = extract<31:24>(v5790)
  t346 = extract<23:16>(v5790)
  t347 = extract<15:8>(v5790)
  t348 = extract<63:56>(v5447)
  t349 = extract<55:48>(v5447)
  t350 = extract<47:40>(v5447)
  t351 = extract<39:32>(v5447)
  t352 = extract<31:24>(v5447)
  t353 = extract<23:16>(v5447)
  t354 = extract<15:8>(v5447)
  t355 = extract<63:56>(v5853)
  t356 = extract<55:48>(v5853)
  t357 = extract<47:40>(v5853)
  t358 = extract<39:32>(v5853)
  t359 = extract<31:24>(v5853)
  t360 = extract<23:16>(v5853)
  t361 = extract<15:8>(v5853)
  t362 = extract<7:0>(v6369)
  t363 = (0x2 * extract<7:0>(v6369))
  t364 = (0x3 * extract<7:0>(v6369))
  t365 = (0x4 * extract<7:0>(v6369))
  t366 = (0x5 * extract<7:0>(v6369))
  t367 = (0x6 * extract<7:0>(v6369))
  t368 = (0x7 * extract<7:0>(v6369))
  t369 = (0x8 * extract<7:0>(v6369))
  t370 = (0x9 * extract<7:0>(v6369))
  t371 = (0xa * extract<7:0>(v6369))
  t372 = (0xb * extract<7:0>(v6369))
  t373 = (0xc * extract<7:0>(v6369))
  t374 = (0xd * extract<7:0>(v6369))
  t375 = (0xe * extract<7:0>(v6369))
  t376 = (0xf * extract<7:0>(v6369))
  t377 = (0x10 * extract<7:0>(v6369))
  t378 = (0x11 * extract<7:0>(v6369))
  t379 = (0x12 * extract<7:0>(v6369))
  t380 = (0x13 * extract<7:0>(v6369))
  t381 = (0x14 * extract<7:0>(v6369))
  t382 = (0x15 * extract<7:0>(v6369))
  t383 = (0x16 * extract<7:0>(v6369))
  t384 = (0x17 * extract<7:0>(v6369))
  t385 = (0x18 * extract<7:0>(v6369))
  t386 = (0x19 * extract<7:0>(v6369))
  t387 = (0x1a * extract<7:0>(v6369))
  t388 = (0x1b * extract<7:0>(v6369))
  t389 = (0x1c * extract<7:0>(v6369))
  t390 = (0x1d * extract<7:0>(v6369))
  t391 = (0x1e * extract<7:0>(v6369))
  t392 = (0x1f * extract<7:0>(v6369))
  t393 = (0x20 * extract<7:0>(v6369))
  t394 = (0x21 * extract<7:0>(v6369))
  t395 = (0x22 * extract<7:0>(v6369))
  t396 = (0x23 * extract<7:0>(v6369))
  t397 = (0x24 * extract<7:0>(v6369))
  t398 = (0x25 * extract<7:0>(v6369))
  t399 = (0x26 * extract<7:0>(v6369))
  t400 = (0x27 * extract<7:0>(v6369))
  t401 = (0x28 * extract<7:0>(v6369))
  t402 = (0x29 * extract<7:0>(v6369))
  t403 = (0x2a * extract<7:0>(v6369))
  t404 = (0x2b * extract<7:0>(v6369))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f2960: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807c5f3d: mov rbp, rsp
    rbp = v2770;

    // 0x1807c5f47: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1807c5f53: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1807c5f5b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1807c5f7d: setb bl
    rbx = t1;

    // 0x1807c5f90: seta r8b
    r8 = t2;

    // 0x1807c5fcb: mov rsi, r8
    rsi = v2894;

    // 0x1807c5fd1: mov r9, rsi
    r9 = v2898;

    // 0x1807c5fe4: imul r11, rax
    r11 = v2918;

    // 0x1807c5ffb: add r9, r14
    r9 = t3;

    // 0x1807c5ffe: sub r8, r9
    r8 = t4;

    // 0x1807c600b: add rax, r8
    rax = t5;

    // 0x1807c6023: or bl, r8b
    rbx = t1;

    // 0x1807c602e: add rax, r9
    rax = v2955;

    // 0x1807c6052: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1807c605e: add r11, r9
    r11 = v3062;

    // 0x1807c606f: mov r11, rsi
    r11 = v3056;

    // 0x1807c6072: mov r8, rsi
    r8 = v3056;

    // 0x1807c6075: xor r11, r9
    r11 = t6;

    // 0x1807c6078: imul r11, r9
    r11 = t7;

    // 0x1807c607c: mov rcx, r11
    rcx = v3102;

    // 0x1807c607f: shr rcx, 0x3c
    rcx = t8;

    // 0x1807c6083: mov rsi, r11
    rsi = v3102;

    // 0x1807c6086: shr rsi, 0x20
    rsi = t9;

    // 0x1807c608a: shr rsi, cl
    rsi = t10;

    // 0x1807c6097: mov r14, r8
    r14 = v3093;

    // 0x1807c609a: mov r15, r8
    r15 = v3093;

    // 0x1807c609d: xor r14, rbx
    r14 = t11;

    // 0x1807c60a0: imul r14, rbx
    r14 = t12;

    // 0x1807c60a4: mov rcx, r14
    rcx = v3144;

    // 0x1807c60a7: shr rcx, 0x3c
    rcx = t13;

    // 0x1807c60ab: mov r8, r14
    r8 = v3144;

    // 0x1807c60ae: shr r8, 0x20
    r8 = t14;

    // 0x1807c60b2: shr r8, cl
    r8 = t15;

    // 0x1807c60b5: xor rsi, r11
    rsi = t16;

    // 0x1807c60b8: imul rsi, r9
    rsi = t17;

    // 0x1807c60bc: xor r8, r14
    r8 = t18;

    // 0x1807c60bf: imul r8, rbx
    r8 = t19;

    // 0x1807c60c3: xor rsi, r8
    rsi = t20;

    // 0x1807c60d0: add r14, rsi
    r14 = t21;

    // 0x1807c60dd: mov r9, r15
    r9 = v3135;

    // 0x1807c60e0: xor r9, rsi
    r9 = t22;

    // 0x1807c60e3: imul r9, rsi
    r9 = t23;

    // 0x1807c60e7: mov rcx, r9
    rcx = v3223;

    // 0x1807c60ea: shr rcx, 0x3c
    rcx = t24;

    // 0x1807c60ee: mov r11, r9
    r11 = v3223;

    // 0x1807c60f1: shr r11, 0x20
    r11 = t25;

    // 0x1807c60f5: shr r11, cl
    r11 = t26;

    // 0x1807c60f8: xor r11, r9
    r11 = t27;

    // 0x1807c60fb: imul r11, rsi
    r11 = t28;

    // 0x1807c60ff: xor r11, r8
    r11 = t29;

    // 0x1807c610c: xor r9, r11
    r9 = t30;

    // 0x1807c6119: mov r11, r15
    r11 = v3135;

    // 0x1807c6123: xor r11, rsi
    r11 = t31;

    // 0x1807c6126: imul r11, rsi
    r11 = t32;

    // 0x1807c612a: mov rcx, r11
    rcx = v3301;

    // 0x1807c612d: shr rcx, 0x3c
    rcx = t33;

    // 0x1807c6131: mov rbx, r11
    rbx = v3301;

    // 0x1807c6134: shr rbx, 0x20
    rbx = t34;

    // 0x1807c6138: shr rbx, cl
    rbx = t35;

    // 0x1807c613b: xor rbx, r11
    rbx = t36;

    // 0x1807c613e: imul rbx, rsi
    rbx = t37;

    // 0x1807c6142: xor rbx, r8
    rbx = t38;

    // 0x1807c614f: xor rcx, rbx
    rcx = t39;

    // 0x1807c6154: or rcx, r9
    rcx = t40;

    // 0x1807c6157: sete sil
    rsi = t41;

    // 0x1807c6165: mov r11, r15
    r11 = v3135;

    // 0x1807c6168: xor r11, r9
    r11 = t42;

    // 0x1807c616b: imul r11, r9
    r11 = t43;

    // 0x1807c616f: mov rcx, r11
    rcx = v3384;

    // 0x1807c6172: shr rcx, 0x3c
    rcx = t44;

    // 0x1807c6176: mov rbx, r11
    rbx = v3384;

    // 0x1807c6179: shr rbx, 0x20
    rbx = t45;

    // 0x1807c617d: shr rbx, cl
    rbx = t46;

    // 0x1807c6180: xor rbx, r11
    rbx = t47;

    // 0x1807c6183: imul rbx, r9
    rbx = t48;

    // 0x1807c6187: xor rbx, r8
    rbx = t49;

    // 0x1807c619a: sete r8b
    r8 = t50;

    // 0x1807c619e: mov rbx, r8
    rbx = v3448;

    // 0x1807c61a1: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807c61b3: mov r11, rax
    r11 = v3452;

    // 0x1807c61b6: xor r11, r8
    r11 = v3454;

    // 0x1807c61bd: mov rcx, r11
    rcx = v3465;

    // 0x1807c61c4: mov r9, r11
    r9 = v3465;

    // 0x1807c61cb: shr r9, cl
    r9 = v3480;

    // 0x1807c61ce: and ebx, esi
    rbx = t51;

    // 0x1807c61e8: mov r11, rax
    r11 = v3452;

    // 0x1807c61eb: xor r11, rsi
    r11 = v3524;

    // 0x1807c61f2: mov rcx, r11
    rcx = v3535;

    // 0x1807c61f9: mov r8, r11
    r8 = v3535;

    // 0x1807c6217: mov r11, rax
    r11 = v3452;

    // 0x1807c621a: xor r11, rsi
    r11 = v3582;

    // 0x1807c6221: mov rcx, r11
    rcx = v3593;

    // 0x1807c6228: mov r15, r11
    r15 = v3593;

    // 0x1807c6256: imul r14, rbx
    r14 = t52;

    // 0x1807c6266: mov rbx, r13
    rbx = v2807;

    // 0x1807c6269: mov r11, r9
    r11 = v3675;

    // 0x1807c6280: sub r9, r14
    r9 = t53;

    // 0x1807c6283: imul r9, r11
    r9 = v3701;

    // 0x1807c629c: mov r15, rax
    r15 = v3452;

    // 0x1807c629f: xor r15, r11
    r15 = v3722;

    // 0x1807c62a6: mov rcx, r15
    rcx = v3744;

    // 0x1807c62ad: mov r13, r15
    r13 = v3744;

    // 0x1807c62b7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1807c62bf: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1807c62c8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1807c62d4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1807c62dd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1807c62e9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1807c62f8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1807c6317: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1807c6330: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x1807c635e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3010;

    // 0x1807c6369: mov r11, rdx
    r11 = v3964;

    // 0x1807c637a: xor rax, rdx
    rax = v3970;

    // 0x1807c6381: mov rcx, rax
    rcx = v3979;

    // 0x1807c6388: mov rdi, rax
    rdi = v3979;

    // 0x1807c63aa: add r9, r14
    r9 = t54;

    // 0x1807c63ad: mov rax, rdi
    rax = v4037;

    // 0x1807c63b0: sub rax, r9
    rax = t55;

    // 0x1807c63bd: add r15, rax
    r15 = t56;

    // 0x1807c63c4: add r15, r9
    r15 = v4055;

    // 0x1807c63d1: mov rax, r10
    rax = v3962;

    // 0x1807c63d4: xor rax, rsi
    rax = v4095;

    // 0x1807c63db: mov rcx, rax
    rcx = v4106;

    // 0x1807c63e2: mov rdx, rax
    rdx = v4106;

    // 0x1807c63f9: mov r8, r10
    r8 = v3962;

    // 0x1807c63fc: xor r8, rdi
    r8 = v4142;

    // 0x1807c6403: mov rcx, r8
    rcx = v4153;

    // 0x1807c640a: mov rax, r8
    rax = v4153;

    // 0x1807c642c: mov rdi, r10
    rdi = v3962;

    // 0x1807c642f: xor rdi, rsi
    rdi = v4204;

    // 0x1807c6436: mov rcx, rdi
    rcx = v4215;

    // 0x1807c643d: mov r8, rdi
    r8 = v4215;

    // 0x1807c6471: mov r9b, byte ptr [rbp - 0x10]
    r9 = t57;

    // 0x1807c6482: sub r12, r15
    r12 = t58;

    // 0x1807c648c: imul r12, rdx
    r12 = v4304;

    // 0x1807c64a7: mov rdi, r10
    rdi = v3962;

    // 0x1807c64ae: xor rdi, rsi
    rdi = v4349;

    // 0x1807c64b5: mov rcx, rdi
    rcx = v4371;

    // 0x1807c64bc: mov r8, rdi
    r8 = v4371;

    // 0x1807c64ec: mov r9, rcx
    r9 = v4452;

    // 0x1807c64f9: mov rdi, r10
    rdi = v3962;

    // 0x1807c64fc: xor rdi, rsi
    rdi = v4456;

    // 0x1807c6503: mov rcx, rdi
    rcx = v4467;

    // 0x1807c650a: mov r8, rdi
    r8 = v4467;

    // 0x1807c652f: mov rdx, r8
    rdx = v4527;

    // 0x1807c6532: sub rdx, r15
    rdx = t59;

    // 0x1807c6535: sub rdx, r12
    rdx = t60;

    // 0x1807c6542: mov r10, qword ptr [rbp - 0x38]
    r10 = v3452;

    // 0x1807c6546: mov rdi, r10
    rdi = v4565;

    // 0x1807c6549: xor rdi, rsi
    rdi = v4563;

    // 0x1807c6550: mov rcx, rdi
    rcx = v4576;

    // 0x1807c6557: mov rax, rdi
    rax = v4576;

    // 0x1807c656b: add r11, rdx
    r11 = t61;

    // 0x1807c657f: mov rsi, r10
    rsi = v4565;

    // 0x1807c6582: xor rsi, rdx
    rsi = v4626;

    // 0x1807c6589: mov rcx, rsi
    rcx = v4637;

    // 0x1807c6590: mov r8, rsi
    r8 = v4637;

    // 0x1807c65bb: mov rsi, r10
    rsi = v4565;

    // 0x1807c65be: xor rsi, rdx
    rsi = v4693;

    // 0x1807c65c5: mov rcx, rsi
    rcx = v4704;

    // 0x1807c65cc: mov r8, rsi
    r8 = v4704;

    // 0x1807c65fb: lea rdx, [r12 + r11]
    rdx = v4325;

    // 0x1807c65ff: add rdx, r15
    rdx = t62;

    // 0x1807c660c: sub rsi, rdx
    rsi = t63;

    // 0x1807c662c: mov r14, r10
    r14 = v4565;

    // 0x1807c662f: xor r14, rdi
    r14 = v4821;

    // 0x1807c6636: mov rcx, r14
    rcx = v4832;

    // 0x1807c663d: mov r8, r14
    r8 = v4832;

    // 0x1807c666e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3070;

    // 0x1807c6684: xor r10, rbx
    r10 = v4911;

    // 0x1807c668b: mov rcx, r10
    rcx = v4920;

    // 0x1807c6692: mov r9, r10
    r9 = v4920;

    // 0x1807c66ad: mov rcx, r9
    rcx = v4969;

    // 0x1807c66b0: sub rcx, r15
    rcx = t64;

    // 0x1807c66b3: sub rcx, r12
    rcx = t65;

    // 0x1807c66b6: sub rcx, r11
    rcx = v4986;

    // 0x1807c66b9: sub rcx, rsi
    rcx = v4994;

    // 0x1807c66c6: add rax, rcx
    rax = t66;

    // 0x1807c66c9: add rdx, qword ptr [rbp - 0x68]
    rdx = t67;

    // 0x1807c66cd: add rdx, rsi
    rdx = v5020;

    // 0x1807c66da: add rcx, rdx
    rcx = t68;

    // 0x1807c66dd: mov r8, rcx
    r8 = v5038;

    // 0x1807c66ea: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3677;

    // 0x1807c6706: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3851;

    // 0x1807c670a: and rdx, rsi
    rdx = t69;

    // 0x1807c670d: shr rsi, cl
    rsi = v5086;

    // 0x1807c6710: mov r15, r14
    r15 = v4951;

    // 0x1807c6717: add r8, rax
    r8 = v5046;

    // 0x1807c671e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3786;

    // 0x1807c6722: sub r10, rsi
    r10 = t70;

    // 0x1807c6731: mov rax, rcx
    rax = v5148;

    // 0x1807c6734: mov r13, qword ptr [rbp - 0x10]
    r13 = v4795;

    // 0x1807c6738: or rax, r13
    rax = v5157;

    // 0x1807c673b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4312;

    // 0x1807c673f: or rax, rbx
    rax = v5166;

    // 0x1807c6742: or rax, r14
    rax = v5168;

    // 0x1807c6749: mov r8, qword ptr [rbp - 0x20]
    r8 = v4008;

    // 0x1807c674d: or rax, r8
    rax = v5175;

    // 0x1807c6750: mov r14, qword ptr [rbp - 0x58]
    r14 = v4498;

    // 0x1807c6754: or rax, r14
    rax = v5195;

    // 0x1807c6757: imul r10, rax
    r10 = v5129;

    // 0x1807c675b: add r10, rsi
    r10 = t71;

    // 0x1807c6762: mov r10, qword ptr [rbp - 0x48]
    r10 = v3812;

    // 0x1807c6766: mov r11, qword ptr [rbp - 0x98]
    r11 = v3888;

    // 0x1807c676d: sub r10, r11
    r10 = t72;

    // 0x1807c6770: or rcx, r8
    rcx = v5193;

    // 0x1807c6777: sub rdi, r11
    rdi = t73;

    // 0x1807c677a: sub rdi, rcx
    rdi = v5257;

    // 0x1807c677d: sub r10, rcx
    r10 = v5238;

    // 0x1807c6780: lea rsi, [rcx + r11]
    rsi = v5236;

    // 0x1807c6784: mov rcx, r11
    rcx = v5236;

    // 0x1807c6787: imul rdi, rbx
    rdi = v5265;

    // 0x1807c678b: add rsi, rdi
    rsi = t74;

    // 0x1807c678e: sub r10, rdi
    r10 = t75;

    // 0x1807c6791: or r15, r13
    r15 = v5157;

    // 0x1807c6794: mov rdi, r14
    rdi = v5202;

    // 0x1807c6797: or rdi, r15
    rdi = v5305;

    // 0x1807c679e: add r10, rsi
    r10 = v5289;

    // 0x1807c67a5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3825;

    // 0x1807c67a9: sub rsi, rdx
    rsi = t76;

    // 0x1807c67ac: imul rsi, rax
    rsi = v5346;

    // 0x1807c67b0: add rsi, rdx
    rsi = t77;

    // 0x1807c67b7: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3838;

    // 0x1807c67be: mov r8, qword ptr [rbp - 0x38]
    r8 = v3452;

    // 0x1807c67c2: sub r14, r8
    r14 = v5377;

    // 0x1807c67c5: imul r14, rax
    r14 = v5381;

    // 0x1807c67d3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3962;

    // 0x1807c67d7: mov rax, rdi
    rax = v5395;

    // 0x1807c67dd: mov r10, qword ptr [rbp - 0x70]
    r10 = v3875;

    // 0x1807c67e4: mov rsi, rdi
    rsi = v5395;

    // 0x1807c67f7: add r10, rsi
    r10 = v5424;

    // 0x1807c67fa: add r14, r8
    r14 = v5389;

    // 0x1807c6807: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3135;

    // 0x1807c680e: mov r8, r13
    r8 = v5457;

    // 0x1807c6811: and r8, rsi
    r8 = t78;

    // 0x1807c6817: mov rdi, r10
    rdi = v5439;

    // 0x1807c6822: add rdi, rax
    rdi = v5468;

    // 0x1807c6828: add r11, rdi
    r11 = v5236;

    // 0x1807c682b: mov r12, r11
    r12 = v5505;

    // 0x1807c682e: lea rax, [r11 + r13]
    rax = t79;

    // 0x1807c6832: and r11, r13
    r11 = t80;

    // 0x1807c6835: add r11, r11
    r11 = t81;

    // 0x1807c6838: mov r10, rax
    r10 = v5515;

    // 0x1807c683b: sub rax, r11
    rax = t82;

    // 0x1807c6844: mov r11, rdi
    r11 = v5489;

    // 0x1807c6850: and r12, rsi
    r12 = t83;

    // 0x1807c6853: and r10, rsi
    r10 = t84;

    // 0x1807c6856: shr rcx, 0x25
    rcx = t85;

    // 0x1807c685a: mov rdx, r13
    rdx = v5457;

    // 0x1807c685d: shr rdx, 0x25
    rdx = t86;

    // 0x1807c6866: seta bl
    rbx = t87;

    // 0x1807c6869: add edi, ecx
    rdi = t88;

    // 0x1807c686b: shr r12, 0x24
    r12 = t89;

    // 0x1807c686f: lea r11d, [rdi + rbx]
    r11 = t90;

    // 0x1807c6873: lea r11d, [r12 + r11*2]
    r11 = t91;

    // 0x1807c6877: mov r12, r13
    r12 = v5457;

    // 0x1807c687a: shr r12, 0x24
    r12 = t92;

    // 0x1807c687e: and r11d, r12d
    r11 = t93;

    // 0x1807c6884: adc edi, edx
    rdi = t94;

    // 0x1807c6886: add edi, ebx
    rdi = t95;

    // 0x1807c6888: and rax, rsi
    rax = t96;

    // 0x1807c688e: sbb edi, r11d
    rdi = t97;

    // 0x1807c6891: shl rdi, 0x25
    rdi = t98;

    // 0x1807c6895: or rdi, rax
    rdi = t99;

    // 0x1807c6898: mov dl, byte ptr [rbp - 3]
    rdx = t100;

    // 0x1807c68a0: mov rax, qword ptr [rbp - 0x90]
    rax = v4434;

    // 0x1807c68ae: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x1807c68b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v5108;

    // 0x1807c68bd: mov rax, qword ptr [rbp - 0x40]
    rax = v5215;

    // 0x1807c68c6: mov rax, qword ptr [rbp - 0x48]
    rax = v5325;

    // 0x1807c68cf: mov rax, qword ptr [rbp - 0x50]
    rax = v5358;

    // 0x1807c68e3: setne al
    rax = t101;

    // 0x1807c68e6: or al, dl
    rax = t101;

    // 0x1807c68e8: and al, bl
    rax = t102;

    // 0x1807c68ed: or rax, r15
    rax = v5305;

    // 0x1807c68f0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3452;

    // 0x1807c68f4: sub rcx, rdi
    rcx = t103;

    // 0x1807c68fb: add rcx, rdi
    rcx = v5722;

    // 0x1807c6917: mov r14, qword ptr [rbp - 0x20]
    r14 = v4008;

    // 0x1807c691f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4527;

    // 0x1807c6926: sub rdx, rax
    rdx = v5888;

    // 0x1807c6944: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4498;

    // 0x1807c6950: mov r8, qword ptr [rbp - 0x68]
    r8 = v3773;

    // 0x1807c6954: sub rdx, rsi
    rdx = v5910;

    // 0x1807c6967: sub r9, rsi
    r9 = v4969;

    // 0x1807c696a: mov r10, qword ptr [rbp - 0x10]
    r10 = v4795;

    // 0x1807c6972: sub r9, rdi
    r9 = v5953;

    // 0x1807c6982: add rax, r8
    rax = v5925;

    // 0x1807c6985: add rax, rcx
    rax = v5985;

    // 0x1807c6988: add rax, rdi
    rax = v5993;

    // 0x1807c6998: mov r15, qword ptr [rbp - 0x28]
    r15 = v4951;

    // 0x1807c69a0: add rcx, rdx
    rcx = v6011;

    // 0x1807c69ab: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3799;

    // 0x1807c69b2: mov rcx, r8
    rcx = v5925;

    // 0x1807c69d7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3495;

    // 0x1807c69de: imul rax, rcx
    rax = t104;

    // 0x1807c69ec: imul rdx, rcx
    rdx = t105;

    // 0x1807c69fa: add rcx, rdx
    rcx = t106;

    // 0x1807c69fd: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v6093;

    // 0x1807c6a05: sub rdx, rcx
    rdx = t107;

    // 0x1807c6a12: add rsi, rdx
    rsi = t108;

    // 0x1807c6a19: sub rdx, rsi
    rdx = v6105;

    // 0x1807c6a26: add rdi, rdx
    rdi = t109;

    // 0x1807c6a29: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6137;

    // 0x1807c6a2e: sub rdx, rdi
    rdx = t110;

    // 0x1807c6a3b: add r8, rdx
    r8 = t111;

    // 0x1807c6a42: sub rdx, r8
    rdx = v6149;

    // 0x1807c6a4f: add r9, rdx
    r9 = t112;

    // 0x1807c6a56: sub rdx, r9
    rdx = v6171;

    // 0x1807c6a63: add r10, rdx
    r10 = t113;

    // 0x1807c6a6a: add rax, r11
    rax = t114;

    // 0x1807c6a6d: add rax, rcx
    rax = t115;

    // 0x1807c6a70: add rax, rsi
    rax = v6223;

    // 0x1807c6a73: add rax, rdi
    rax = t116;

    // 0x1807c6a76: add rax, r8
    rax = v6239;

    // 0x1807c6a79: add rax, r9
    rax = v6247;

    // 0x1807c6a7c: add rax, r10
    rax = v6255;

    // 0x1807c6a89: add rcx, rax
    rcx = t117;

    // 0x1807c6a8c: add rcx, r13
    rcx = t118;

    // 0x1807c6a96: pop rbp
    rbp = v2057;

    // 0x1803c4e59: mov rsp, r12
    rsp = v5749;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5764;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5777;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5790;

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
    r9 = v5447;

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
    rax = v5853;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c4e69: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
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
    *(uint8_t*)0x7fff001fee7f = t126;
    *(uint8_t*)0x7fff001fee7e = t127;
    *(uint8_t*)0x7fff001fee7d = t128;
    *(uint8_t*)0x7fff001fee7c = t129;
    *(uint8_t*)0x7fff001fee7b = t130;
    *(uint8_t*)0x7fff001fee7a = t131;
    *(uint8_t*)0x7fff001fee79 = t132;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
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
    *(uint8_t*)0x7fff001feebf = t140;
    *(uint8_t*)0x7fff001feebe = t141;
    *(uint8_t*)0x7fff001feebd = t142;
    *(uint8_t*)0x7fff001feebc = t143;
    *(uint8_t*)0x7fff001feebb = t144;
    *(uint8_t*)0x7fff001feeba = t145;
    *(uint8_t*)0x7fff001feeb9 = t146;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t147;
    *(uint8_t*)0x7fff001feec6 = t148;
    *(uint8_t*)0x7fff001feec5 = t149;
    *(uint8_t*)0x7fff001feec4 = t150;
    *(uint8_t*)0x7fff001feec3 = t151;
    *(uint8_t*)0x7fff001feec2 = t152;
    *(uint8_t*)0x7fff001feec1 = t153;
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
    *(uint8_t*)0x7fff001feee7 = t154;
    *(uint8_t*)0x7fff001feee6 = t155;
    *(uint8_t*)0x7fff001feee5 = t156;
    *(uint8_t*)0x7fff001feee4 = t157;
    *(uint8_t*)0x7fff001feee3 = t158;
    *(uint8_t*)0x7fff001feee2 = t159;
    *(uint8_t*)0x7fff001feee1 = t160;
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
    *(uint8_t*)0x7fff001feeff = t161;
    *(uint8_t*)0x7fff001feefe = t162;
    *(uint8_t*)0x7fff001feefd = t163;
    *(uint8_t*)0x7fff001feefc = t164;
    *(uint8_t*)0x7fff001feefb = t165;
    *(uint8_t*)0x7fff001feefa = t166;
    *(uint8_t*)0x7fff001feef9 = t167;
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
    *(uint8_t*)0x7fff001fef0f = t168;
    *(uint8_t*)0x7fff001fef0e = t169;
    *(uint8_t*)0x7fff001fef0d = t170;
    *(uint8_t*)0x7fff001fef0c = t171;
    *(uint8_t*)0x7fff001fef0b = t172;
    *(uint8_t*)0x7fff001fef0a = t173;
    *(uint8_t*)0x7fff001fef09 = t174;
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
    *(uint8_t*)0x7fff001fef37 = t175;
    *(uint8_t*)0x7fff001fef36 = t176;
    *(uint8_t*)0x7fff001fef35 = t177;
    *(uint8_t*)0x7fff001fef34 = t178;
    *(uint8_t*)0x7fff001fef33 = t179;
    *(uint8_t*)0x7fff001fef32 = t180;
    *(uint8_t*)0x7fff001fef31 = t181;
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
    *(uint8_t*)0x7fff001fef67 = t182;
    *(uint8_t*)0x7fff001fef66 = t183;
    *(uint8_t*)0x7fff001fef65 = t184;
    *(uint8_t*)0x7fff001fef64 = t185;
    *(uint8_t*)0x7fff001fef63 = t186;
    *(uint8_t*)0x7fff001fef62 = t187;
    *(uint8_t*)0x7fff001fef61 = t188;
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
    *(uint8_t*)0x7fff001fef7f = t189;
    *(uint8_t*)0x7fff001fef7e = t190;
    *(uint8_t*)0x7fff001fef7d = t191;
    *(uint8_t*)0x7fff001fef7c = t192;
    *(uint8_t*)0x7fff001fef7b = t193;
    *(uint8_t*)0x7fff001fef7a = t194;
    *(uint8_t*)0x7fff001fef79 = t195;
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
    *(uint8_t*)0x7fff001fefbf = t196;
    *(uint8_t*)0x7fff001fefbe = t197;
    *(uint8_t*)0x7fff001fefbd = t198;
    *(uint8_t*)0x7fff001fefbc = t199;
    *(uint8_t*)0x7fff001fefbb = t200;
    *(uint8_t*)0x7fff001fefba = t201;
    *(uint8_t*)0x7fff001fefb9 = t202;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e9064: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f2971: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f2982: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807c5f3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807c5f4f: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t203;
    *(uint8_t*)0x7fff001fee16 = t204;
    *(uint8_t*)0x7fff001fee15 = t205;
    *(uint8_t*)0x7fff001fee14 = t206;
    *(uint8_t*)0x7fff001fee13 = t207;
    *(uint8_t*)0x7fff001fee12 = t208;
    *(uint8_t*)0x7fff001fee11 = t209;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1807c5f7a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb13198b0367839b;

    // 0x1807c5f80: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1807c5f8d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb13198b0367839c;

    // 0x1807c5fa4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x15198858ec9e9f32;

    // 0x1807c5fb5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x15198858ec9e9f31;

    // 0x1807c5fbb: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1807c6018: cmp r13, r8
    *(bytes<0>*)<sym> = 0xd978f910a6fe4520;

    // 0x1807c6031: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t210;
    *(uint8_t*)0x7fff001fee1e = t211;
    *(uint8_t*)0x7fff001fee1d = t212;
    *(uint8_t*)0x7fff001fee1c = t213;
    *(uint8_t*)0x7fff001fee1b = t214;
    *(uint8_t*)0x7fff001fee1a = t215;
    *(uint8_t*)0x7fff001fee19 = t216;
    *(uint64_t*)0x7fff001fee18 = v3010;

    // 0x1807c6061: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3070;

    // 0x1807c611c: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t217;
    *(uint8_t*)0x7fff001fed76 = t218;
    *(uint8_t*)0x7fff001fed75 = t219;
    *(uint8_t*)0x7fff001fed74 = t220;
    *(uint8_t*)0x7fff001fed73 = t221;
    *(uint8_t*)0x7fff001fed72 = t222;
    *(uint8_t*)0x7fff001fed71 = t223;
    *(uint64_t*)0x7fff001fed70 = v3135;

    // 0x1807c6197: cmp rbx, rcx
    *(bytes<0>*)<sym> = t224;

    // 0x1807c61ce: and ebx, esi
    *(bytes<0>*)<sym> = t225;

    // 0x1807c61d0: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t226;
    *(uint8_t*)0x7fff001fed66 = t227;
    *(uint8_t*)0x7fff001fed65 = t228;
    *(uint8_t*)0x7fff001fed64 = t229;
    *(uint8_t*)0x7fff001fed63 = t230;
    *(uint8_t*)0x7fff001fed62 = t231;
    *(uint8_t*)0x7fff001fed61 = t232;
    *(uint64_t*)0x7fff001fed60 = v3495;

    // 0x1807c6260: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x7c;

    // 0x1807c626f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3681;

    // 0x1807c6298: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3452;

    // 0x1807c62bb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x18;
    *(uint8_t*)0x7fff001fedce = 0xbc;
    *(uint8_t*)0x7fff001fedcd = 0x97;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0x65;
    *(uint8_t*)0x7fff001fedca = 0x78;
    *(uint8_t*)0x7fff001fedc9 = 0xf2;
    *(uint64_t*)0x7fff001fedc8 = v3773;

    // 0x1807c62c4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t233;
    *(uint8_t*)0x7fff001fedf6 = t234;
    *(uint8_t*)0x7fff001fedf5 = t235;
    *(uint8_t*)0x7fff001fedf4 = t236;
    *(uint8_t*)0x7fff001fedf3 = t237;
    *(uint8_t*)0x7fff001fedf2 = t238;
    *(uint8_t*)0x7fff001fedf1 = t239;
    *(uint64_t*)0x7fff001fedf0 = v3786;

    // 0x1807c62cd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3799;

    // 0x1807c62d9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t240;
    *(uint8_t*)0x7fff001fedee = t241;
    *(uint8_t*)0x7fff001feded = t242;
    *(uint8_t*)0x7fff001fedec = t243;
    *(uint8_t*)0x7fff001fedeb = t244;
    *(uint8_t*)0x7fff001fedea = t245;
    *(uint8_t*)0x7fff001fede9 = t246;
    *(uint64_t*)0x7fff001fede8 = v3812;

    // 0x1807c62e5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t247;
    *(uint8_t*)0x7fff001fede6 = t248;
    *(uint8_t*)0x7fff001fede5 = t249;
    *(uint8_t*)0x7fff001fede4 = t250;
    *(uint8_t*)0x7fff001fede3 = t251;
    *(uint8_t*)0x7fff001fede2 = t252;
    *(uint8_t*)0x7fff001fede1 = t253;
    *(uint64_t*)0x7fff001fede0 = v3825;

    // 0x1807c62f1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t254;
    *(uint8_t*)0x7fff001fed8e = t255;
    *(uint8_t*)0x7fff001fed8d = t256;
    *(uint8_t*)0x7fff001fed8c = t257;
    *(uint8_t*)0x7fff001fed8b = t258;
    *(uint8_t*)0x7fff001fed8a = t259;
    *(uint8_t*)0x7fff001fed89 = t260;
    *(uint64_t*)0x7fff001fed88 = v3838;

    // 0x1807c6300: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t261;
    *(uint8_t*)0x7fff001fedb6 = t262;
    *(uint8_t*)0x7fff001fedb5 = t263;
    *(uint8_t*)0x7fff001fedb4 = t264;
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint64_t*)0x7fff001fedb0 = v3851;

    // 0x1807c6304: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1807c6313: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3875;

    // 0x1807c631f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t268;
    *(uint8_t*)0x7fff001fed9e = t269;
    *(uint8_t*)0x7fff001fed9d = t270;
    *(uint8_t*)0x7fff001fed9c = t271;
    *(uint8_t*)0x7fff001fed9b = t272;
    *(uint8_t*)0x7fff001fed9a = t273;
    *(uint8_t*)0x7fff001fed99 = t274;
    *(uint64_t*)0x7fff001fed98 = v3888;

    // 0x1807c6334: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001fed57 = t275;
    *(uint8_t*)0x7fff001fed56 = t276;
    *(uint8_t*)0x7fff001fed55 = t277;
    *(uint8_t*)0x7fff001fed54 = t278;
    *(uint8_t*)0x7fff001fed53 = t279;
    *(uint8_t*)0x7fff001fed52 = t280;
    *(uint8_t*)0x7fff001fed51 = t281;
    *(uint64_t*)0x7fff001fed50 = v3903;

    // 0x1807c6351: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x533b9424d6d03737;

    // 0x1807c6395: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4008;

    // 0x1807c63a3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xca;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0x40;
    *(uint8_t*)0x7fff001fed84 = 0x65;
    *(uint8_t*)0x7fff001fed83 = 0x65;
    *(uint8_t*)0x7fff001fed82 = 0xca;
    *(uint8_t*)0x7fff001fed81 = 0xe4;
    *(uint64_t*)0x7fff001fed80 = v4037;

    // 0x1807c646b: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xc1;
    *(uint8_t*)0x7fff001fedd6 = 0x4d;
    *(uint8_t*)0x7fff001fedd5 = 0x46;
    *(uint8_t*)0x7fff001fedd4 = 0x2;
    *(uint8_t*)0x7fff001fedd3 = 0x12;
    *(uint8_t*)0x7fff001fedd2 = 0xdc;
    *(uint8_t*)0x7fff001fedd1 = 0xfd;
    *(uint64_t*)0x7fff001fedd0 = v3677;

    // 0x1807c6488: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4312;

    // 0x1807c6493: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x9f;
    *(uint8_t*)0x7fff001fed96 = 0xde;
    *(uint8_t*)0x7fff001fed95 = 0xc6;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0x3f;
    *(uint8_t*)0x7fff001fed92 = 0x5d;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v4329;

    // 0x1807c64aa: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3962;

    // 0x1807c64e2: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x12;
    *(uint8_t*)0x7fff001feda6 = 0x4a;
    *(uint8_t*)0x7fff001feda5 = 0xd1;
    *(uint8_t*)0x7fff001feda4 = 0x93;
    *(uint8_t*)0x7fff001feda3 = 0x3e;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0xc4;
    *(uint64_t*)0x7fff001feda0 = v4434;

    // 0x1807c651a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4498;

    // 0x1807c6528: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x37;
    *(uint8_t*)0x7fff001fedae = 0xaf;
    *(uint8_t*)0x7fff001fedad = 0x8e;
    *(uint8_t*)0x7fff001fedac = 0xc1;
    *(uint8_t*)0x7fff001fedab = 0x31;
    *(uint8_t*)0x7fff001fedaa = 0xc9;
    *(uint8_t*)0x7fff001feda9 = 0x3e;
    *(uint64_t*)0x7fff001feda8 = v4527;

    // 0x1807c6613: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4795;

    // 0x1807c6661: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2d7554d7dad94fe;

    // 0x1807c671a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t282;
    *(uint8_t*)0x7fff001fee06 = t283;
    *(uint8_t*)0x7fff001fee05 = t284;
    *(uint8_t*)0x7fff001fee04 = t285;
    *(uint8_t*)0x7fff001fee03 = t286;
    *(uint8_t*)0x7fff001fee02 = t287;
    *(uint8_t*)0x7fff001fee01 = t288;
    *(uint64_t*)0x7fff001fee00 = v5108;

    // 0x1807c6745: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4951;

    // 0x1807c675e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t289;
    *(uint8_t*)0x7fff001fedf6 = t290;
    *(uint8_t*)0x7fff001fedf5 = t291;
    *(uint8_t*)0x7fff001fedf4 = t292;
    *(uint8_t*)0x7fff001fedf3 = t293;
    *(uint8_t*)0x7fff001fedf2 = t294;
    *(uint8_t*)0x7fff001fedf1 = t295;
    *(uint64_t*)0x7fff001fedf0 = v5215;

    // 0x1807c67a1: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t296;
    *(uint8_t*)0x7fff001fedee = t297;
    *(uint8_t*)0x7fff001feded = t298;
    *(uint8_t*)0x7fff001fedec = t299;
    *(uint8_t*)0x7fff001fedeb = t300;
    *(uint8_t*)0x7fff001fedea = t301;
    *(uint8_t*)0x7fff001fede9 = t302;
    *(uint64_t*)0x7fff001fede8 = v5325;

    // 0x1807c67b3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t303;
    *(uint8_t*)0x7fff001fede6 = t304;
    *(uint8_t*)0x7fff001fede5 = t305;
    *(uint8_t*)0x7fff001fede4 = t306;
    *(uint8_t*)0x7fff001fede3 = t307;
    *(uint8_t*)0x7fff001fede2 = t308;
    *(uint8_t*)0x7fff001fede1 = t309;
    *(uint64_t*)0x7fff001fede0 = v5358;

    // 0x1807c6863: cmp r11, r12
    *(bytes<0>*)<sym> = t310;

    // 0x1807c6869: add edi, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x1807c686f: lea r11d, [rdi + rbx]
    *(bytes<0>*)<sym> = t312;

    // 0x1807c6873: lea r11d, [r12 + r11*2]
    *(bytes<0>*)<sym> = t313;

    // 0x1807c687e: and r11d, r12d
    *(bytes<0>*)<sym> = t314;

    // 0x1807c6881: cmp r10, r8
    *(bytes<0>*)<sym> = t315;

    // 0x1807c6884: adc edi, edx
    *(bytes<0>*)<sym> = t316;

    // 0x1807c6886: add edi, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x1807c688b: cmp r10, rax
    *(bytes<0>*)<sym> = t318;

    // 0x1807c688e: sbb edi, r11d
    *(bytes<0>*)<sym> = t319;

    // 0x1807c68b9: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t320;
    *(uint8_t*)0x7fff001fee46 = t321;
    *(uint8_t*)0x7fff001fee45 = t322;
    *(uint8_t*)0x7fff001fee44 = t323;
    *(uint8_t*)0x7fff001fee43 = t324;
    *(uint8_t*)0x7fff001fee42 = t325;
    *(uint8_t*)0x7fff001fee41 = t326;
    *(uint64_t*)0x7fff001fee40 = v5751;

    // 0x1807c68c1: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t327;
    *(uint8_t*)0x7fff001fee7e = t328;
    *(uint8_t*)0x7fff001fee7d = t329;
    *(uint8_t*)0x7fff001fee7c = t330;
    *(uint8_t*)0x7fff001fee7b = t331;
    *(uint8_t*)0x7fff001fee7a = t332;
    *(uint8_t*)0x7fff001fee79 = t333;
    *(uint64_t*)0x7fff001fee78 = v5764;

    // 0x1807c68ca: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t334;
    *(uint8_t*)0x7fff001feebe = t335;
    *(uint8_t*)0x7fff001feebd = t336;
    *(uint8_t*)0x7fff001feebc = t337;
    *(uint8_t*)0x7fff001feebb = t338;
    *(uint8_t*)0x7fff001feeba = t339;
    *(uint8_t*)0x7fff001feeb9 = t340;
    *(uint64_t*)0x7fff001feeb8 = v5777;

    // 0x1807c68d3: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t341;
    *(uint8_t*)0x7fff001feec6 = t342;
    *(uint8_t*)0x7fff001feec5 = t343;
    *(uint8_t*)0x7fff001feec4 = t344;
    *(uint8_t*)0x7fff001feec3 = t345;
    *(uint8_t*)0x7fff001feec2 = t346;
    *(uint8_t*)0x7fff001feec1 = t347;
    *(uint64_t*)0x7fff001feec0 = v5790;

    // 0x1807c68db: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t348;
    *(uint8_t*)0x7fff001fef0e = t349;
    *(uint8_t*)0x7fff001fef0d = t350;
    *(uint8_t*)0x7fff001fef0c = t351;
    *(uint8_t*)0x7fff001fef0b = t352;
    *(uint8_t*)0x7fff001fef0a = t353;
    *(uint8_t*)0x7fff001fef09 = t354;
    *(uint64_t*)0x7fff001fef08 = v5447;

    // 0x1807c68fe: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
    *(uint64_t*)0x7fff001fefb0 = v5853;

    // 0x1807c69a3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x52;
    *(uint8_t*)0x7fff001fefde = 0x2f;
    *(uint8_t*)0x7fff001fefdd = 0x2;
    *(uint8_t*)0x7fff001fefdc = 0xf3;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0x27;
    *(uint8_t*)0x7fff001fefd9 = 0xeb;
    *(uint64_t*)0x7fff001fefd8 = v6025;

    // 0x1807c69c5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0x67;
    *(uint64_t*)0x7fff001fefe0 = v6058;

    // 0x1803c4e5c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4e61;

    // 0x1803c4e69: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1803c4e6b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;
```
