# Devirtualized pseudocode — chain bdll_1803e6cd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6cd8` |
| seed | `0x954b1cd8c9597ed3` |
| insns_emulated | `4000` |
| expected_insns | `971` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb92d03ea3cd46252` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 974 |
| raw mem_writes | 7003 |
| stmts after lifting | 7977 |
| constant-only writes before fold | 7148 |
| constant-only writes after fold  | 7148 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6524 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb92d03ea3cd44b94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0xb92d03ea3cd46254
```

## CSE common sub-expressions

```
    t1 = (v2800 + v2053)
    t2 = (v2850 - v2840)
    t3 = (v2860 + v2852)
    t4 = (v2848 - v3130)
    t5 = (v3378 - v3363)
    t6 = (v3388 + v3380)
    t7 = (v3363 + v3130)
    t8 = (v3413 + v3409)
    t9 = (v3370 - v3435)
   t10 = (v3450 + v3442)
   t11 = (v3435 + v3130)
   t12 = (v3464 + v3460)
   t13 = (v4929 ^ v4925)
   t14 = (v4931 * v4925)
   t15 = (v4942 >> 0x3c)
   t16 = (v4951 >> 0x20)
   t17 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
   t18 = (v4969 ^ v4967)
   t19 = (v4971 * v4967)
   t20 = (v4982 >> 0x3c)
   t21 = (v4991 >> 0x20)
   t22 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t23 = (v4960 ^ v4938)
   t24 = (v5007 * v4925)
   t25 = (v5000 ^ v4978)
   t26 = (v5018 * v4967)
   t27 = (v5025 ^ v5014)
   t28 = (v5036 ^ v5029)
   t29 = (v5047 ^ v5045)
   t30 = (v5049 * v5045)
   t31 = (v5060 >> 0x3c)
   t32 = (v5069 >> 0x20)
   t33 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t34 = (v5078 ^ v5056)
   t35 = (v5085 * v5045)
   t36 = (v5092 ^ v5014)
   t37 = (v5103 ^ v5096)
   t38 = (v5114 ^ v5112)
   t39 = (v5116 * v5112)
   t40 = (v5127 >> 0x3c)
   t41 = (v5136 >> 0x20)
   t42 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t43 = (v5105 | v5038)
   t44 = (v5145 ^ v5123)
   t45 = (v5159 * v5112)
   t46 = (v5166 ^ v5014)
   t47 = (v5177 ^ v5170)
   t48 = (v5179 | v5152)
   t49 = concat(0x0, ((v5243 == 0) ? 0x1 : 0x0))
   t50 = (v5256 & v5254)
   t51 = -(v5280)
   t52 = (v5282 & v5254)
   t53 = (v5308 - v5278)
   t54 = (v4927 >> 0x21)
   t55 = (v5336 >> 0x21)
   t56 = (v5310 & v5254)
   t57 = zext<?>(v5360)
   t58 = zext<?>(v5377)
   t59 = zext<?>(v5386)
   t60 = (v5387 << 0x21)
   t61 = (v5395 | v5345)
   t62 = (v5411 ^ v5409)
   t63 = (v5413 * v5409)
   t64 = (v5424 >> 0x3c)
   t65 = (v5433 >> 0x20)
   t66 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
   t67 = (v5451 ^ v5449)
   t68 = (v5453 * v5449)
   t69 = (v5464 >> 0x3c)
   t70 = (v5473 >> 0x20)
   t71 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
   t72 = (v5442 ^ v5420)
   t73 = (v5489 * v5409)
   t74 = (v5482 ^ v5460)
   t75 = (v5500 * v5449)
   t76 = (v5507 ^ v5496)
   t77 = concat(extract<63:8>(v5420), ((v5526 == 1) ? 0x1 : 0x0))
   t78 = (v5532 ^ v5530)
   t79 = (v5534 * v5530)
   t80 = (v5545 >> 0x3c)
   t81 = (v5554 >> 0x20)
   t82 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t83 = (v5563 ^ v5541)
   t84 = (v5570 * v5530)
   t85 = concat(extract<63:8>(v5420), 0x0)
   t86 = (v5577 ^ v5496)
   t87 = concat(extract<63:8>(v5541), ((v5603 == 1) ? 0x1 : 0x0))
   t88 = (v5609 ^ v5607)
   t89 = (v5611 * v5607)
   t90 = (v5622 >> 0x3c)
   t91 = (v5631 >> 0x20)
   t92 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t93 = (v5640 ^ v5618)
   t94 = (v5647 * v5607)
   t95 = concat(extract<63:8>(v5541), 0x0)
   t96 = (v5654 ^ v5496)
   t97 = concat(0x0, ((v5680 == 1) ? 0x1 : 0x0))
   t98 = (v5402 ^ v5697)
   t99 = (v5699 * v5697)
  t100 = (v5710 >> 0x3c)
  t101 = (v5719 >> 0x20)
  t102 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
  t103 = (v5728 ^ v5706)
  t104 = (v5735 * v5697)
  t105 = (v5742 ^ v5496)
  t106 = (v5798 + v5790)
  t107 = (v6155 * v6157)
  t108 = (v6163 * v6157)
  t109 = (v6157 - v6148)
  t110 = (v6159 - v6185)
  t111 = (v6165 - v6185)
  t112 = (v6378 + v6376)
  t113 = (v6378 + 0x10)
  t114 = (v6465 & v6042)
  t115 = zext<?>(v6490)
  t116 = (v6491 << 0x21)
  t117 = (v6499 | v6473)
  t118 = (v6513 * v6506)
  t119 = (v6515 + v6376)
  t120 = (0x10 + v6634)
  t121 = (v6636 & v6042)
  t122 = (v6647 + v6634)
  t123 = (v6647 + v6661)
  t124 = (v6634 >> 0x21)
  t125 = zext<?>(v6708)
  t126 = (v6709 << 0x21)
  t127 = (v6717 | v6638)
  t128 = (v6733 * v6731)
  t129 = (v6735 + v6647)
  t130 = (v6859 * v6861)
  t131 = (v6867 * v6861)
  t132 = (v6861 - v6661)
  t133 = (v6863 + v6893)
  t134 = (v6869 + v6909)
  t135 = (v7343 - v7321)
  t136 = (v7363 + v7361)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2247)
  t194 = extract<55:48>(v2247)
  t195 = extract<47:40>(v2247)
  t196 = extract<39:32>(v2247)
  t197 = extract<31:24>(v2247)
  t198 = extract<23:16>(v2247)
  t199 = extract<15:8>(v2247)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v3065)
  t222 = extract<55:48>(v3065)
  t223 = extract<47:40>(v3065)
  t224 = extract<39:32>(v3065)
  t225 = extract<31:24>(v3065)
  t226 = extract<23:16>(v3065)
  t227 = extract<15:8>(v3065)
  t228 = extract<63:56>(v3091)
  t229 = extract<55:48>(v3091)
  t230 = extract<47:40>(v3091)
  t231 = extract<39:32>(v3091)
  t232 = extract<31:24>(v3091)
  t233 = extract<23:16>(v3091)
  t234 = extract<15:8>(v3091)
  t235 = extract<63:56>(v3104)
  t236 = extract<55:48>(v3104)
  t237 = extract<47:40>(v3104)
  t238 = extract<39:32>(v3104)
  t239 = extract<31:24>(v3104)
  t240 = extract<23:16>(v3104)
  t241 = extract<15:8>(v3104)
  t242 = extract<63:56>(v3132)
  t243 = extract<55:48>(v3132)
  t244 = extract<47:40>(v3132)
  t245 = extract<39:32>(v3132)
  t246 = extract<31:24>(v3132)
  t247 = extract<23:16>(v3132)
  t248 = extract<15:8>(v3132)
  t249 = extract<63:56>(v3145)
  t250 = extract<55:48>(v3145)
  t251 = extract<47:40>(v3145)
  t252 = extract<39:32>(v3145)
  t253 = extract<31:24>(v3145)
  t254 = extract<23:16>(v3145)
  t255 = extract<15:8>(v3145)
  t256 = extract<63:56>(v3472)
  t257 = extract<55:48>(v3472)
  t258 = extract<47:40>(v3472)
  t259 = extract<39:32>(v3472)
  t260 = extract<31:24>(v3472)
  t261 = extract<23:16>(v3472)
  t262 = extract<15:8>(v3472)
  t263 = extract<63:56>(v5258)
  t264 = extract<55:48>(v5258)
  t265 = extract<47:40>(v5258)
  t266 = extract<39:32>(v5258)
  t267 = extract<31:24>(v5258)
  t268 = extract<23:16>(v5258)
  t269 = extract<15:8>(v5258)
  t270 = extract<63:56>(v5282)
  t271 = extract<55:48>(v5282)
  t272 = extract<47:40>(v5282)
  t273 = extract<39:32>(v5282)
  t274 = extract<31:24>(v5282)
  t275 = extract<23:16>(v5282)
  t276 = extract<15:8>(v5282)
  t277 = extract<63:56>(v5318)
  t278 = extract<55:48>(v5318)
  t279 = extract<47:40>(v5318)
  t280 = extract<39:32>(v5318)
  t281 = extract<31:24>(v5318)
  t282 = extract<23:16>(v5318)
  t283 = extract<15:8>(v5318)
  t284 = (v5345 - v5265)
  t285 = (extract<31:0>(v5318) + zext<?>(v5354))
  t286 = (v5301 - 0x1)
  t287 = ((v5360 + 0xffffffff) + zext<?>(v5371))
  t288 = (v5377 - extract<31:0>(v5338))
  t289 = (v5511 - v5518)
  t290 = (v5588 - v5595)
  t291 = (v5665 - v5672)
  t292 = extract<63:56>(v5746)
  t293 = extract<55:48>(v5746)
  t294 = extract<47:40>(v5746)
  t295 = extract<39:32>(v5746)
  t296 = extract<31:24>(v5746)
  t297 = extract<23:16>(v5746)
  t298 = extract<15:8>(v5746)
  t299 = (v6473 - v5258)
  t300 = (extract<31:0>(v6488) + zext<?>(v6482))
  t301 = (v6638 - 0x10)
  t302 = (extract<31:0>(v6693) + zext<?>(v6702))
  t303 = extract<63:56>(v6996)
  t304 = extract<55:48>(v6996)
  t305 = extract<47:40>(v6996)
  t306 = extract<39:32>(v6996)
  t307 = extract<31:24>(v6996)
  t308 = extract<23:16>(v6996)
  t309 = extract<15:8>(v6996)
  t310 = extract<63:56>(v7682)
  t311 = extract<55:48>(v7682)
  t312 = extract<47:40>(v7682)
  t313 = extract<39:32>(v7682)
  t314 = extract<31:24>(v7682)
  t315 = extract<23:16>(v7682)
  t316 = extract<15:8>(v7682)
  t317 = extract<63:56>(v7686)
  t318 = extract<55:48>(v7686)
  t319 = extract<47:40>(v7686)
  t320 = extract<39:32>(v7686)
  t321 = extract<31:24>(v7686)
  t322 = extract<23:16>(v7686)
  t323 = extract<15:8>(v7686)
  t324 = extract<63:56>(v7706)
  t325 = extract<55:48>(v7706)
  t326 = extract<47:40>(v7706)
  t327 = extract<39:32>(v7706)
  t328 = extract<31:24>(v7706)
  t329 = extract<23:16>(v7706)
  t330 = extract<15:8>(v7706)
  t331 = extract<63:56>(v7702)
  t332 = extract<55:48>(v7702)
  t333 = extract<47:40>(v7702)
  t334 = extract<39:32>(v7702)
  t335 = extract<31:24>(v7702)
  t336 = extract<23:16>(v7702)
  t337 = extract<15:8>(v7702)
  t338 = extract<63:56>(v7660)
  t339 = extract<55:48>(v7660)
  t340 = extract<47:40>(v7660)
  t341 = extract<39:32>(v7660)
  t342 = extract<31:24>(v7660)
  t343 = extract<23:16>(v7660)
  t344 = extract<15:8>(v7660)
  t345 = extract<63:56>(v7716)
  t346 = extract<55:48>(v7716)
  t347 = extract<47:40>(v7716)
  t348 = extract<39:32>(v7716)
  t349 = extract<31:24>(v7716)
  t350 = extract<23:16>(v7716)
  t351 = extract<15:8>(v7716)
  t352 = extract<63:56>(v7694)
  t353 = extract<55:48>(v7694)
  t354 = extract<47:40>(v7694)
  t355 = extract<39:32>(v7694)
  t356 = extract<31:24>(v7694)
  t357 = extract<23:16>(v7694)
  t358 = extract<15:8>(v7694)
  t359 = extract<63:56>(v7688)
  t360 = extract<55:48>(v7688)
  t361 = extract<47:40>(v7688)
  t362 = extract<39:32>(v7688)
  t363 = extract<31:24>(v7688)
  t364 = extract<23:16>(v7688)
  t365 = extract<15:8>(v7688)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815fe2f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b1c702: mov rbp, rsp
    rbp = v2770;

    // 0x180b1c70c: mov r14, r12
    r14 = v2673;

    // 0x180b1c70f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180b1c717: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b1c750: add rax, qword ptr [r12 + 0x138]
    rax = t1;

    // 0x180b1c75f: mov rsi, rcx
    rsi = v2848;

    // 0x180b1c762: sub rsi, rax
    rsi = t2;

    // 0x180b1c76f: add r10, rsi
    r10 = t3;

    // 0x180b1c772: mov rsi, rdi
    rsi = v2838;

    // 0x180b1c77d: add r10, rax
    r10 = v2840;

    // 0x180b1c78d: mov rdi, rcx
    rdi = v2848;

    // 0x180b1c793: mov rax, rdi
    rax = v2906;

    // 0x180b1c7a6: mov r11, r9
    r11 = v2926;

    // 0x180b1c7d1: sub rsi, r11
    rsi = v2968;

    // 0x180b1c801: mov rax, r14
    rax = v2792;

    // 0x180b1c80b: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x180b1c815: mov rsi, qword ptr [r14 + 0x38]
    rsi = v2050;

    // 0x180b1c81d: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x180b1c828: mov rsi, qword ptr [r14 + 0x78]
    rsi = v2048;

    // 0x180b1c830: mov rsi, qword ptr [r14 + 0x80]
    rsi = v2049;

    // 0x180b1c84c: mov rsi, qword ptr [r14 + 0xa0]
    rsi = v2055;

    // 0x180b1c853: mov r14, qword ptr [r14 + 0xc8]
    r14 = v2051;

    // 0x180b1c861: mov r14, qword ptr [rax + 0x120]
    r14 = v2058;

    // 0x180b1c86c: mov r14, qword ptr [rax + 0x170]
    r14 = v2411;

    // 0x180b1c894: sub r9, r11
    r9 = v2926;

    // 0x180b1c8a1: add r8, r11
    r8 = v3218;

    // 0x180b1c8a4: sub r9, rbx
    r9 = v3199;

    // 0x180b1c8a7: add r8, rbx
    r8 = v3226;

    // 0x180b1c8ae: add r8, r9
    r8 = v3242;

    // 0x180b1c8ea: mov r15, qword ptr [rbp - 0x18]
    r15 = v2838;

    // 0x180b1c91a: sub rcx, rsi
    rcx = t4;

    // 0x180b1c91d: mov r8, rcx
    r8 = v3370;

    // 0x180b1c920: sub r8, rdi
    r8 = t5;

    // 0x180b1c92d: add r9, r8
    r9 = t6;

    // 0x180b1c93a: imul r9, r8
    r9 = v3390;

    // 0x180b1c93e: add rdi, rsi
    rdi = t7;

    // 0x180b1c941: add rdi, r9
    rdi = t8;

    // 0x180b1c95f: sub rcx, rdx
    rcx = t9;

    // 0x180b1c96c: add rdi, rcx
    rdi = t10;

    // 0x180b1c96f: imul rdi, r8
    rdi = v3452;

    // 0x180b1c973: add rdx, rsi
    rdx = t11;

    // 0x180b1c976: add rdx, rdi
    rdx = t12;

    // 0x180b1c9be: mov r9, r10
    r9 = v3264;

    // 0x180b1c9c1: xor r9, r8
    r9 = v3575;

    // 0x180b1c9c8: mov rcx, r9
    rcx = v3586;

    // 0x180b1c9cf: mov rdi, r9
    rdi = v3586;

    // 0x180b1c9ea: mov r9, r10
    r9 = v3264;

    // 0x180b1c9ed: mov rdx, r10
    rdx = v3264;

    // 0x180b1c9f0: xor r9, r8
    r9 = v3626;

    // 0x180b1c9f7: mov rcx, r9
    rcx = v3639;

    // 0x180b1c9fe: mov r10, r9
    r10 = v3639;

    // 0x180b1ca0b: mov r14, r10
    r14 = v3668;

    // 0x180b1ca18: mov r11, rdx
    r11 = v3630;

    // 0x180b1ca1b: xor r11, r10
    r11 = v3677;

    // 0x180b1ca22: mov rcx, r11
    rcx = v3688;

    // 0x180b1ca29: mov r9, r11
    r9 = v3688;

    // 0x180b1ca4b: mov r10, rdx
    r10 = v3630;

    // 0x180b1ca52: xor r10, r8
    r10 = v3739;

    // 0x180b1ca59: mov rcx, r10
    rcx = v3761;

    // 0x180b1ca60: mov r11, r10
    r11 = v3761;

    // 0x180b1cac5: mov r9, rdx
    r9 = v3630;

    // 0x180b1cac8: xor r9, r8
    r9 = v3896;

    // 0x180b1cacf: mov rcx, r9
    rcx = v3907;

    // 0x180b1cad6: mov r10, r9
    r10 = v3907;

    // 0x180b1cb01: mov rax, rcx
    rax = v3968;

    // 0x180b1cb24: mov rdi, rcx
    rdi = v3997;

    // 0x180b1cb27: mov rdx, rcx
    rdx = v3997;

    // 0x180b1cb2a: xor rdi, r9
    rdi = v4001;

    // 0x180b1cb31: mov rcx, rdi
    rcx = v4014;

    // 0x180b1cb38: mov r8, rdi
    r8 = v4014;

    // 0x180b1cb4f: mov r11, rdx
    r11 = v4005;

    // 0x180b1cb52: xor r11, r10
    r11 = v4050;

    // 0x180b1cb59: mov rcx, r11
    rcx = v4061;

    // 0x180b1cb60: mov rdi, r11
    rdi = v4061;

    // 0x180b1cb82: mov r10, rdx
    r10 = v4005;

    // 0x180b1cb85: xor r10, r9
    r10 = v4112;

    // 0x180b1cb8c: mov rcx, r10
    rcx = v4123;

    // 0x180b1cb93: mov r11, r10
    r11 = v4123;

    // 0x180b1cbaa: mov rbx, rcx
    rbx = v4154;

    // 0x180b1cbd9: mov rax, r15
    rax = v3315;

    // 0x180b1cbec: sub r8, rsi
    r8 = v4238;

    // 0x180b1cbf3: mov rcx, rbx
    rcx = v4161;

    // 0x180b1cc06: mov r10, rdx
    r10 = v4005;

    // 0x180b1cc09: mov r14, rdx
    r14 = v4005;

    // 0x180b1cc13: xor r10, r9
    r10 = v4263;

    // 0x180b1cc1a: mov rcx, r10
    rcx = v4287;

    // 0x180b1cc21: mov r11, r10
    r11 = v4287;

    // 0x180b1cc50: mov rdx, rcx
    rdx = v4368;

    // 0x180b1cc5d: mov r10, r14
    r10 = v4267;

    // 0x180b1cc60: xor r10, r9
    r10 = v4372;

    // 0x180b1cc67: mov rcx, r10
    rcx = v4383;

    // 0x180b1cc6e: mov r11, r10
    r11 = v4383;

    // 0x180b1cc8b: add r8, rsi
    r8 = v4212;

    // 0x180b1cc8e: sub r11, r8
    r11 = v4443;

    // 0x180b1cca2: add r15, r8
    r15 = v4450;

    // 0x180b1ccaf: mov r9, qword ptr [rbp - 0x60]
    r9 = v3158;

    // 0x180b1ccb3: mov rdx, r9
    rdx = v4490;

    // 0x180b1ccb6: xor rdx, rdi
    rdx = v4488;

    // 0x180b1ccbd: mov rcx, rdx
    rcx = v4501;

    // 0x180b1ccc4: mov rsi, rdx
    rsi = v4501;

    // 0x180b1ccdb: mov r10, r9
    r10 = v4490;

    // 0x180b1ccde: xor r10, r8
    r10 = v4537;

    // 0x180b1cce5: mov rcx, r10
    rcx = v4548;

    // 0x180b1ccec: mov rdx, r10
    rdx = v4548;

    // 0x180b1cd0e: mov r8, r9
    r8 = v4490;

    // 0x180b1cd11: xor r8, rdi
    r8 = v4599;

    // 0x180b1cd18: mov rcx, r8
    rcx = v4610;

    // 0x180b1cd1f: mov r10, r8
    r10 = v4610;

    // 0x180b1cd54: mov rax, qword ptr [rbp - 0x10]
    rax = v2957;

    // 0x180b1cd64: sub r11, r15
    r11 = v4697;

    // 0x180b1cd84: mov rsi, r9
    rsi = v4490;

    // 0x180b1cd87: xor rsi, rax
    rsi = v4740;

    // 0x180b1cd8e: mov rcx, rsi
    rcx = v4751;

    // 0x180b1cd95: mov rdi, rsi
    rdi = v4751;

    // 0x180b1cdbb: mov r8, rcx
    r8 = v4815;

    // 0x180b1cdc8: mov rsi, r9
    rsi = v4490;

    // 0x180b1cdcb: xor rsi, rax
    rsi = v4819;

    // 0x180b1cdd2: mov rcx, rsi
    rcx = v4830;

    // 0x180b1cdd9: mov rdi, rsi
    rdi = v4830;

    // 0x180b1cde9: mov r9, r8
    r9 = v4861;

    // 0x180b1cdfa: sub rdi, r15
    rdi = v4892;

    // 0x180b1cdfd: sub rdi, r11
    rdi = v4899;

    // 0x180b1ce17: mov r14, qword ptr [rbp - 0x48]
    r14 = v3091;

    // 0x180b1ce1b: mov rsi, r14
    rsi = v4927;

    // 0x180b1ce1e: xor rsi, rdx
    rsi = t13;

    // 0x180b1ce21: imul rsi, rdx
    rsi = t14;

    // 0x180b1ce25: mov rcx, rsi
    rcx = v4938;

    // 0x180b1ce28: shr rcx, 0x3c
    rcx = t15;

    // 0x180b1ce2c: mov rax, rsi
    rax = v4938;

    // 0x180b1ce2f: shr rax, 0x20
    rax = t16;

    // 0x180b1ce33: shr rax, cl
    rax = t17;

    // 0x180b1ce40: mov r8, r14
    r8 = v4927;

    // 0x180b1ce43: xor r8, rdi
    r8 = t18;

    // 0x180b1ce46: imul r8, rdi
    r8 = t19;

    // 0x180b1ce4a: mov rcx, r8
    rcx = v4978;

    // 0x180b1ce4d: shr rcx, 0x3c
    rcx = t20;

    // 0x180b1ce51: mov rbx, r8
    rbx = v4978;

    // 0x180b1ce54: shr rbx, 0x20
    rbx = t21;

    // 0x180b1ce58: shr rbx, cl
    rbx = t22;

    // 0x180b1ce5b: xor rax, rsi
    rax = t23;

    // 0x180b1ce5e: imul rax, rdx
    rax = t24;

    // 0x180b1ce62: xor rbx, r8
    rbx = t25;

    // 0x180b1ce65: imul rbx, rdi
    rbx = t26;

    // 0x180b1ce69: xor rbx, rax
    rbx = t27;

    // 0x180b1ce76: xor rdx, rbx
    rdx = t28;

    // 0x180b1ce83: mov rdi, r14
    rdi = v4927;

    // 0x180b1ce86: xor rdi, rsi
    rdi = t29;

    // 0x180b1ce89: imul rdi, rsi
    rdi = t30;

    // 0x180b1ce8d: mov rcx, rdi
    rcx = v5056;

    // 0x180b1ce90: shr rcx, 0x3c
    rcx = t31;

    // 0x180b1ce94: mov r8, rdi
    r8 = v5056;

    // 0x180b1ce97: shr r8, 0x20
    r8 = t32;

    // 0x180b1ce9b: shr r8, cl
    r8 = t33;

    // 0x180b1ce9e: xor r8, rdi
    r8 = t34;

    // 0x180b1cea1: imul r8, rsi
    r8 = t35;

    // 0x180b1cea5: xor r8, rax
    r8 = t36;

    // 0x180b1ceb2: xor rsi, r8
    rsi = t37;

    // 0x180b1cebf: mov r8, r14
    r8 = v4927;

    // 0x180b1cec2: xor r8, rdi
    r8 = t38;

    // 0x180b1cec5: imul r8, rdi
    r8 = t39;

    // 0x180b1cec9: mov rcx, r8
    rcx = v5123;

    // 0x180b1cecc: shr rcx, 0x3c
    rcx = t40;

    // 0x180b1ced0: mov rbx, r8
    rbx = v5123;

    // 0x180b1ced3: shr rbx, 0x20
    rbx = t41;

    // 0x180b1ced7: shr rbx, cl
    rbx = t42;

    // 0x180b1ceda: or rsi, rdx
    rsi = t43;

    // 0x180b1cedd: xor rbx, r8
    rbx = t44;

    // 0x180b1cee0: imul rbx, rdi
    rbx = t45;

    // 0x180b1cee4: xor rbx, rax
    rbx = t46;

    // 0x180b1cef1: xor rax, rbx
    rax = t47;

    // 0x180b1cefb: mov r8, qword ptr [rbp - 0x20]
    r8 = v3026;

    // 0x180b1cf06: add rdx, r15
    rdx = v4480;

    // 0x180b1cf13: sub rdi, rdx
    rdi = v5211;

    // 0x180b1cf21: or rax, rsi
    rax = t48;

    // 0x180b1cf24: setne r9b
    r9 = t49;

    // 0x180b1cf35: mov rax, r14
    rax = v4927;

    // 0x180b1cf38: and rax, r12
    rax = t50;

    // 0x180b1cf3b: mov rbx, rax
    rbx = v5258;

    // 0x180b1cf45: mov r8, qword ptr [rbp - 0x58]
    r8 = v3145;

    // 0x180b1cf49: mov rax, r8
    rax = v5278;

    // 0x180b1cf4c: neg rax
    rax = t51;

    // 0x180b1cf56: and rax, r12
    rax = t52;

    // 0x180b1cf59: mov rcx, r14
    rcx = v4927;

    // 0x180b1cf5c: sub rcx, r8
    rcx = t53;

    // 0x180b1cf5f: shr r14, 0x21
    r14 = t54;

    // 0x180b1cf6a: mov rsi, r8
    rsi = v5278;

    // 0x180b1cf6d: shr rsi, 0x21
    rsi = t55;

    // 0x180b1cf71: and rcx, r12
    rcx = t56;

    // 0x180b1cf77: adc r14d, 0
    r14 = t57;

    // 0x180b1cf7f: adc r14d, -1
    r14 = t58;

    // 0x180b1cf83: sub r14d, esi
    r14 = t59;

    // 0x180b1cf86: shl r14, 0x21
    r14 = t60;

    // 0x180b1cf8a: or r14, rcx
    r14 = t61;

    // 0x180b1cf97: mov rsi, r14
    rsi = v5402;

    // 0x180b1cf9a: xor rsi, r12
    rsi = t62;

    // 0x180b1cf9d: imul rsi, r12
    rsi = t63;

    // 0x180b1cfa1: mov rcx, rsi
    rcx = v5420;

    // 0x180b1cfa4: shr rcx, 0x3c
    rcx = t64;

    // 0x180b1cfa8: mov rax, rsi
    rax = v5420;

    // 0x180b1cfab: shr rax, 0x20
    rax = t65;

    // 0x180b1cfaf: shr rax, cl
    rax = t66;

    // 0x180b1cfbc: mov rbx, r14
    rbx = v5402;

    // 0x180b1cfbf: xor rbx, r13
    rbx = t67;

    // 0x180b1cfc2: imul rbx, r13
    rbx = t68;

    // 0x180b1cfc6: mov rcx, rbx
    rcx = v5460;

    // 0x180b1cfc9: shr rcx, 0x3c
    rcx = t69;

    // 0x180b1cfcd: mov r8, rbx
    r8 = v5460;

    // 0x180b1cfd0: shr r8, 0x20
    r8 = t70;

    // 0x180b1cfd4: shr r8, cl
    r8 = t71;

    // 0x180b1cfd7: xor rax, rsi
    rax = t72;

    // 0x180b1cfda: imul rax, r12
    rax = t73;

    // 0x180b1cfde: xor r8, rbx
    r8 = t74;

    // 0x180b1cfe1: imul r8, r13
    r8 = t75;

    // 0x180b1cfe5: xor r8, rax
    r8 = t76;

    // 0x180b1cff5: sete sil
    rsi = t77;

    // 0x180b1d003: mov rbx, r14
    rbx = v5402;

    // 0x180b1d006: xor rbx, r8
    rbx = t78;

    // 0x180b1d009: imul rbx, r8
    rbx = t79;

    // 0x180b1d00d: mov rcx, rbx
    rcx = v5541;

    // 0x180b1d010: shr rcx, 0x3c
    rcx = t80;

    // 0x180b1d014: mov r12, rbx
    r12 = v5541;

    // 0x180b1d017: shr r12, 0x20
    r12 = t81;

    // 0x180b1d01b: shr r12, cl
    r12 = t82;

    // 0x180b1d01e: xor r12, rbx
    r12 = t83;

    // 0x180b1d021: imul r12, r8
    r12 = t84;

    // 0x180b1d025: and sil, r9b
    rsi = t85;

    // 0x180b1d028: xor r12, rax
    r12 = t86;

    // 0x180b1d038: sete bl
    rbx = t87;

    // 0x180b1d045: mov r9, r14
    r9 = v5402;

    // 0x180b1d048: xor r9, r8
    r9 = t88;

    // 0x180b1d04b: imul r9, r8
    r9 = t89;

    // 0x180b1d04f: mov rcx, r9
    rcx = v5618;

    // 0x180b1d052: shr rcx, 0x3c
    rcx = t90;

    // 0x180b1d056: mov r13, r9
    r13 = v5618;

    // 0x180b1d059: shr r13, 0x20
    r13 = t91;

    // 0x180b1d05d: shr r13, cl
    r13 = t92;

    // 0x180b1d060: xor r13, r9
    r13 = t93;

    // 0x180b1d063: imul r13, r8
    r13 = t94;

    // 0x180b1d067: and bl, sil
    rbx = t95;

    // 0x180b1d06a: xor r13, rax
    r13 = t96;

    // 0x180b1d07f: sete sil
    rsi = t97;

    // 0x180b1d088: mov r8, rsi
    r8 = v5688;

    // 0x180b1d095: xor r14, rsi
    r14 = t98;

    // 0x180b1d098: imul r14, rsi
    r14 = t99;

    // 0x180b1d09c: mov rcx, r14
    rcx = v5706;

    // 0x180b1d09f: shr rcx, 0x3c
    rcx = t100;

    // 0x180b1d0a3: mov r9, r14
    r9 = v5706;

    // 0x180b1d0a6: shr r9, 0x20
    r9 = t101;

    // 0x180b1d0aa: shr r9, cl
    r9 = t102;

    // 0x180b1d0ad: xor r9, r14
    r9 = t103;

    // 0x180b1d0b0: imul r9, rsi
    r9 = t104;

    // 0x180b1d0b4: xor r9, rax
    r9 = t105;

    // 0x180b1d0be: mov rax, r9
    rax = v5746;

    // 0x180b1d0c1: sub rax, r15
    rax = v5764;

    // 0x180b1d0c4: sub rax, r11
    rax = v5766;

    // 0x180b1d0c7: sub rax, r10
    rax = v5774;

    // 0x180b1d0ca: sub rax, rdi
    rax = v5782;

    // 0x180b1d0d7: add rcx, rax
    rcx = t106;

    // 0x180b1d0da: add rdx, qword ptr [rbp - 0x88]
    rdx = v3052;

    // 0x180b1d0e1: add rdx, rdi
    rdx = v5808;

    // 0x180b1d0f5: mov r13, r8
    r13 = v5695;

    // 0x180b1d0fc: add rax, rcx
    rax = v5826;

    // 0x180b1d10b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3186;

    // 0x180b1d10f: mov r10, rcx
    r10 = v5872;

    // 0x180b1d115: mov r11, rcx
    r11 = v5872;

    // 0x180b1d118: mov r14, rcx
    r14 = v5872;

    // 0x180b1d129: mov rcx, rdi
    rcx = v5901;

    // 0x180b1d137: mov rax, r9
    rax = v5914;

    // 0x180b1d145: add rax, rdx
    rax = v5927;

    // 0x180b1d148: mov rsi, rax
    rsi = v5931;

    // 0x180b1d14b: add rax, rcx
    rax = v5907;

    // 0x180b1d193: add r9, rax
    r9 = v6030;

    // 0x180b1d196: mov r10, rax
    r10 = v5941;

    // 0x180b1d1a9: mov rax, rdi
    rax = v6023;

    // 0x180b1d1cf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3472;

    // 0x180b1d1f2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3065;

    // 0x180b1d1f6: imul rdi, rcx
    rdi = t107;

    // 0x180b1d204: imul r8, rcx
    r8 = t108;

    // 0x180b1d208: sub rcx, rax
    rcx = t109;

    // 0x180b1d20b: mov r9, rcx
    r9 = v6169;

    // 0x180b1d20e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3968;

    // 0x180b1d216: add rax, r9
    rax = v6148;

    // 0x180b1d219: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4414;

    // 0x180b1d21d: or rdx, qword ptr [rbp - 0x70]
    rdx = v4220;

    // 0x180b1d221: sub rdi, rax
    rdi = t110;

    // 0x180b1d228: mov r10, rdx
    r10 = v6195;

    // 0x180b1d22f: add r9, rdi
    r9 = v6210;

    // 0x180b1d232: sub rcx, r9
    rcx = v6169;

    // 0x180b1d235: mov r9, qword ptr [rbp - 0x78]
    r9 = v3630;

    // 0x180b1d23c: sub r8, rax
    r8 = t111;

    // 0x180b1d23f: add rax, rdi
    rax = v6185;

    // 0x180b1d242: sub r9, rdi
    r9 = v6245;

    // 0x180b1d245: sub r8, rdi
    r8 = v6253;

    // 0x180b1d248: mov r15, qword ptr [rbp - 0x18]
    r15 = v4707;

    // 0x180b1d250: add rax, r9
    rax = v6261;

    // 0x180b1d253: sub rcx, r9
    rcx = v6235;

    // 0x180b1d256: sub r8, r9
    r8 = v6277;

    // 0x180b1d259: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4861;

    // 0x180b1d261: add rax, rcx
    rax = v6291;

    // 0x180b1d264: sub r8, rcx
    r8 = v6307;

    // 0x180b1d267: mov rcx, r13
    rcx = v5838;

    // 0x180b1d26a: or rcx, qword ptr [rbp - 0x10]
    rcx = v5221;

    // 0x180b1d276: add r8, rax
    r8 = v6321;

    // 0x180b1d279: or r10, rsi
    r10 = v6179;

    // 0x180b1d27c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3288;

    // 0x180b1d283: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3091;

    // 0x180b1d287: lea rdi, [rcx + r13]
    rdi = t112;

    // 0x180b1d28b: mov r9, r10
    r9 = v6369;

    // 0x180b1d292: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3268;

    // 0x180b1d299: add r11, r9
    r11 = v6388;

    // 0x180b1d29c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2794;

    // 0x180b1d2a3: mov rax, rsi
    rax = v6398;

    // 0x180b1d2b3: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x180b1d2ce: sub rdi, r9
    rdi = v6380;

    // 0x180b1d2d1: sub rdi, r11
    rdi = v6443;

    // 0x180b1d2d4: mov r15, rdi
    r15 = v6451;

    // 0x180b1d2db: add rcx, 0x10
    rcx = t113;

    // 0x180b1d2df: and rcx, r12
    rcx = t114;

    // 0x180b1d2e9: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5318;

    // 0x180b1d2f0: adc edx, 0
    rdx = t115;

    // 0x180b1d2f3: shl rdx, 0x21
    rdx = t116;

    // 0x180b1d2f7: or rdx, rcx
    rdx = t117;

    // 0x180b1d304: imul rax, rdx
    rax = t118;

    // 0x180b1d308: add rax, r13
    rax = t119;

    // 0x180b1d30b: sub rax, r11
    rax = v6519;

    // 0x180b1d30e: sub rax, r9
    rax = v6527;

    // 0x180b1d311: add r9, qword ptr [rbp - 0x100]
    r9 = v3323;

    // 0x180b1d318: add r9, r11
    r9 = v6543;

    // 0x180b1d31b: sub rax, r15
    rax = v6535;

    // 0x180b1d31e: sub rdi, r15
    rdi = v6451;

    // 0x180b1d321: add r9, r15
    r9 = v6551;

    // 0x180b1d324: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5221;

    // 0x180b1d32c: sub rdi, rax
    rdi = v6567;

    // 0x180b1d32f: add r9, rax
    r9 = v6575;

    // 0x180b1d337: add r9, rdi
    r9 = v6597;

    // 0x180b1d34a: mov rax, qword ptr [rbp - 0x110]
    rax = v3104;

    // 0x180b1d351: lea rcx, [rax + 0x10]
    rcx = t120;

    // 0x180b1d355: and rcx, r12
    rcx = t121;

    // 0x180b1d365: lea r14, [rbx + rax]
    r14 = t122;

    // 0x180b1d36d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3145;

    // 0x180b1d371: lea r13, [rbx + rsi]
    r13 = t123;

    // 0x180b1d375: sub r13, r10
    r13 = v6663;

    // 0x180b1d381: sub r14, r15
    r14 = v6655;

    // 0x180b1d384: mov rdi, r14
    rdi = v6679;

    // 0x180b1d38c: shr rax, 0x21
    rax = t124;

    // 0x180b1d394: adc eax, 0
    rax = t125;

    // 0x180b1d397: shl rax, 0x21
    rax = t126;

    // 0x180b1d39b: or rax, rcx
    rax = t127;

    // 0x180b1d39e: mov rcx, rax
    rcx = v6724;

    // 0x180b1d3ab: imul rax, rcx
    rax = t128;

    // 0x180b1d3af: add rax, rbx
    rax = t129;

    // 0x180b1d3b2: sub rax, r10
    rax = v6739;

    // 0x180b1d3b5: sub rax, r13
    rax = v6747;

    // 0x180b1d3b8: add r11, r15
    r11 = v6626;

    // 0x180b1d3bb: sub rax, rdi
    rax = v6755;

    // 0x180b1d3be: sub r14, rdi
    r14 = v6679;

    // 0x180b1d3c1: add r11, rdi
    r11 = v6763;

    // 0x180b1d3c8: sub r14, rax
    r14 = v6779;

    // 0x180b1d3cb: add r11, rax
    r11 = v6787;

    // 0x180b1d3db: mov r12, qword ptr [rbp - 0x20]
    r12 = v5695;

    // 0x180b1d3e3: add rdi, r14
    rdi = v6817;

    // 0x180b1d3f0: mov rax, qword ptr [rbp - 0x118]
    rax = v3117;

    // 0x180b1d3ff: add r10, rax
    r10 = v6841;

    // 0x180b1d40c: mov rax, qword ptr [rbp - 0x120]
    rax = v3132;

    // 0x180b1d413: imul r14, rax
    r14 = t130;

    // 0x180b1d421: imul r11, rax
    r11 = t131;

    // 0x180b1d425: mov rcx, rsi
    rcx = v6661;

    // 0x180b1d428: sub rax, rsi
    rax = t132;

    // 0x180b1d42b: mov r15, qword ptr [rbp - 0x50]
    r15 = v3968;

    // 0x180b1d42f: mov rbx, r15
    rbx = v6883;

    // 0x180b1d436: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5282;

    // 0x180b1d43d: sub rdx, rbx
    rdx = v6891;

    // 0x180b1d440: add r14, rdx
    r14 = t133;

    // 0x180b1d443: mov r13, rdx
    r13 = v6893;

    // 0x180b1d446: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6195;

    // 0x180b1d44e: add rbx, r14
    rbx = v6913;

    // 0x180b1d451: add rcx, rbx
    rcx = v6873;

    // 0x180b1d454: mov rdx, rcx
    rdx = v6925;

    // 0x180b1d457: sub rax, rbx
    rax = v6875;

    // 0x180b1d45a: add r11, r13
    r11 = t134;

    // 0x180b1d45d: sub r11, r14
    r11 = v6943;

    // 0x180b1d460: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4861;

    // 0x180b1d464: mov r14, rcx
    r14 = v6959;

    // 0x180b1d467: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4707;

    // 0x180b1d46b: or r14, rbx
    r14 = v6963;

    // 0x180b1d472: add rdx, rax
    rdx = v6933;

    // 0x180b1d475: sub r11, rax
    r11 = v6951;

    // 0x180b1d47d: add r11, rdx
    r11 = v6976;

    // 0x180b1d480: mov rax, qword ptr [rbp - 0x10]
    rax = v5221;

    // 0x180b1d484: or rax, rbx
    rax = v6963;

    // 0x180b1d487: or rax, rcx
    rax = v6959;

    // 0x180b1d48a: or rax, rsi
    rax = v6911;

    // 0x180b1d48d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3158;

    // 0x180b1d491: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3630;

    // 0x180b1d495: sub rcx, rsi
    rcx = v7027;

    // 0x180b1d498: or rax, r12
    rax = v6825;

    // 0x180b1d49b: or rax, r15
    rax = v6883;

    // 0x180b1d49e: mov r13, r15
    r13 = v6883;

    // 0x180b1d4a5: add rax, rsi
    rax = v7029;

    // 0x180b1d4a8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4350;

    // 0x180b1d4b6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2796;

    // 0x180b1d4c8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x180b1d4cf: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5851;

    // 0x180b1d4fd: mov r11, rsi
    r11 = v7096;

    // 0x180b1d50a: or rcx, r14
    rcx = v7195;

    // 0x180b1d50d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3171;

    // 0x180b1d523: add rax, qword ptr [rbp - 0xd0]
    rax = v4005;

    // 0x180b1d554: add rdx, rcx
    rdx = v7226;

    // 0x180b1d557: add rsi, rcx
    rsi = v7226;

    // 0x180b1d55a: mov r10, qword ptr [rbp - 0x10]
    r10 = v5221;

    // 0x180b1d562: add rax, rdx
    rax = v7260;

    // 0x180b1d565: sub rsi, rdx
    rsi = v7250;

    // 0x180b1d56c: add rsi, rax
    rsi = v7264;

    // 0x180b1d580: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3852;

    // 0x180b1d58a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4220;

    // 0x180b1d592: add rax, rcx
    rax = v7305;

    // 0x180b1d5a6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5746;

    // 0x180b1d5ad: sub rdx, rax
    rdx = t135;

    // 0x180b1d5b0: sub rdx, rcx
    rdx = v7345;

    // 0x180b1d5b3: mov rsi, rdx
    rsi = v7353;

    // 0x180b1d5c0: add rdx, rsi
    rdx = t136;

    // 0x180b1d5ca: add rax, rcx
    rax = v7373;

    // 0x180b1d5de: add rcx, rdx
    rcx = v7391;

    // 0x180b1d5f6: add rdx, qword ptr [rbp - 0x128]
    rdx = v3078;

    // 0x180b1d615: add rax, rsi
    rax = v7442;

    // 0x180b1d61c: sub rsi, rax
    rsi = v7438;

    // 0x180b1d629: add rdi, rsi
    rdi = v7464;

    // 0x180b1d631: sub rsi, rdi
    rsi = v7456;

    // 0x180b1d63e: add r8, rsi
    r8 = v7486;

    // 0x180b1d646: sub rsi, r8
    rsi = v7478;

    // 0x180b1d653: add rcx, rsi
    rcx = v7508;

    // 0x180b1d65b: sub rsi, rcx
    rsi = v7500;

    // 0x180b1d668: add r9, rsi
    r9 = v7530;

    // 0x180b1d66f: sub rsi, r9
    rsi = v7522;

    // 0x180b1d67c: add r10, rsi
    r10 = v7552;

    // 0x180b1d683: add rax, rdx
    rax = v7428;

    // 0x180b1d686: add rax, rdi
    rax = v7566;

    // 0x180b1d689: add rax, r8
    rax = v7574;

    // 0x180b1d68c: add rax, rcx
    rax = v7582;

    // 0x180b1d68f: add rax, r9
    rax = v7590;

    // 0x180b1d692: add rax, r10
    rax = v7598;

    // 0x180b1d6a5: mov r12, r11
    r12 = v7177;

    // 0x180b1d6af: pop rbp
    rbp = v2057;

    // 0x1803c9756: mov rsp, r12
    rsp = v7632;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6361;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6609;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6831;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6851;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6996;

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
    rax = v7059;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7284;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v3264;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v7860;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v7874;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v7874;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = v7896;

    // 0x1801a2b21: xor rbp, rdi
    rbp = v7910;

    // 0x1801a2b3f: neg r14
    r14 = 0x0;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b51: neg rbx
    rbx = 0x0;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b7b: xor r8, rdi
    r8 = v7991;

    // 0x1801a2b7e: xor r8, rdx
    r8 = v7993;

    // 0x1801a2b89: neg rsi
    rsi = 0x0;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = 0x0;

    // 0x1801a2ba0: sub rax, r10
    rax = v8032;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee7f = t144;
    *(uint8_t*)0x7fff001fee7e = t145;
    *(uint8_t*)0x7fff001fee7d = t146;
    *(uint8_t*)0x7fff001fee7c = t147;
    *(uint8_t*)0x7fff001fee7b = t148;
    *(uint8_t*)0x7fff001fee7a = t149;
    *(uint8_t*)0x7fff001fee79 = t150;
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
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001feebf = t158;
    *(uint8_t*)0x7fff001feebe = t159;
    *(uint8_t*)0x7fff001feebd = t160;
    *(uint8_t*)0x7fff001feebc = t161;
    *(uint8_t*)0x7fff001feebb = t162;
    *(uint8_t*)0x7fff001feeba = t163;
    *(uint8_t*)0x7fff001feeb9 = t164;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t165;
    *(uint8_t*)0x7fff001feec6 = t166;
    *(uint8_t*)0x7fff001feec5 = t167;
    *(uint8_t*)0x7fff001feec4 = t168;
    *(uint8_t*)0x7fff001feec3 = t169;
    *(uint8_t*)0x7fff001feec2 = t170;
    *(uint8_t*)0x7fff001feec1 = t171;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t172;
    *(uint8_t*)0x7fff001feee6 = t173;
    *(uint8_t*)0x7fff001feee5 = t174;
    *(uint8_t*)0x7fff001feee4 = t175;
    *(uint8_t*)0x7fff001feee3 = t176;
    *(uint8_t*)0x7fff001feee2 = t177;
    *(uint8_t*)0x7fff001feee1 = t178;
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
    *(uint8_t*)0x7fff001feeff = t179;
    *(uint8_t*)0x7fff001feefe = t180;
    *(uint8_t*)0x7fff001feefd = t181;
    *(uint8_t*)0x7fff001feefc = t182;
    *(uint8_t*)0x7fff001feefb = t183;
    *(uint8_t*)0x7fff001feefa = t184;
    *(uint8_t*)0x7fff001feef9 = t185;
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
    *(uint8_t*)0x7fff001fef0f = t186;
    *(uint8_t*)0x7fff001fef0e = t187;
    *(uint8_t*)0x7fff001fef0d = t188;
    *(uint8_t*)0x7fff001fef0c = t189;
    *(uint8_t*)0x7fff001fef0b = t190;
    *(uint8_t*)0x7fff001fef0a = t191;
    *(uint8_t*)0x7fff001fef09 = t192;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t193;
    *(uint8_t*)0x7fff001fef36 = t194;
    *(uint8_t*)0x7fff001fef35 = t195;
    *(uint8_t*)0x7fff001fef34 = t196;
    *(uint8_t*)0x7fff001fef33 = t197;
    *(uint8_t*)0x7fff001fef32 = t198;
    *(uint8_t*)0x7fff001fef31 = t199;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef7f = t207;
    *(uint8_t*)0x7fff001fef7e = t208;
    *(uint8_t*)0x7fff001fef7d = t209;
    *(uint8_t*)0x7fff001fef7c = t210;
    *(uint8_t*)0x7fff001fef7b = t211;
    *(uint8_t*)0x7fff001fef7a = t212;
    *(uint8_t*)0x7fff001fef79 = t213;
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
    *(uint8_t*)0x7fff001fefbf = t214;
    *(uint8_t*)0x7fff001fefbe = t215;
    *(uint8_t*)0x7fff001fefbd = t216;
    *(uint8_t*)0x7fff001fefbc = t217;
    *(uint8_t*)0x7fff001fefbb = t218;
    *(uint8_t*)0x7fff001fefba = t219;
    *(uint8_t*)0x7fff001fefb9 = t220;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6cef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815fe304: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815fe315: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b1c701: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b1c736: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc3de719bd686e6f5;

    // 0x180b1c739: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180b1c749: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc3de719bd686e6f6;

    // 0x180b1c775: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x180b1c7ba: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x8e81e1afe1e206e8;

    // 0x180b1c7e5: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2957;

    // 0x180b1c7f6: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x6590791ee595928e;

    // 0x180b1c7fd: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3026;

    // 0x180b1c804: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x180b1c80e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x84;
    *(uint8_t*)0x7fff001fedae = 0xbf;
    *(uint8_t*)0x7fff001fedad = 0x91;
    *(uint8_t*)0x7fff001fedac = 0x4a;
    *(uint8_t*)0x7fff001fedab = 0xd6;
    *(uint8_t*)0x7fff001fedaa = 0xf5;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v3052;

    // 0x180b1c819: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t221;
    *(uint8_t*)0x7fff001fedfe = t222;
    *(uint8_t*)0x7fff001fedfd = t223;
    *(uint8_t*)0x7fff001fedfc = t224;
    *(uint8_t*)0x7fff001fedfb = t225;
    *(uint8_t*)0x7fff001fedfa = t226;
    *(uint8_t*)0x7fff001fedf9 = t227;
    *(uint64_t*)0x7fff001fedf8 = v3065;

    // 0x180b1c821: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3078;

    // 0x180b1c82c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t228;
    *(uint8_t*)0x7fff001fedee = t229;
    *(uint8_t*)0x7fff001feded = t230;
    *(uint8_t*)0x7fff001fedec = t231;
    *(uint8_t*)0x7fff001fedeb = t232;
    *(uint8_t*)0x7fff001fedea = t233;
    *(uint8_t*)0x7fff001fede9 = t234;
    *(uint64_t*)0x7fff001fede8 = v3091;

    // 0x180b1c837: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t235;
    *(uint8_t*)0x7fff001fed26 = t236;
    *(uint8_t*)0x7fff001fed25 = t237;
    *(uint8_t*)0x7fff001fed24 = t238;
    *(uint8_t*)0x7fff001fed23 = t239;
    *(uint8_t*)0x7fff001fed22 = t240;
    *(uint8_t*)0x7fff001fed21 = t241;
    *(uint64_t*)0x7fff001fed20 = v3104;

    // 0x180b1c845: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3117;

    // 0x180b1c85a: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t242;
    *(uint8_t*)0x7fff001fed16 = t243;
    *(uint8_t*)0x7fff001fed15 = t244;
    *(uint8_t*)0x7fff001fed14 = t245;
    *(uint8_t*)0x7fff001fed13 = t246;
    *(uint8_t*)0x7fff001fed12 = t247;
    *(uint8_t*)0x7fff001fed11 = t248;
    *(uint64_t*)0x7fff001fed10 = v3132;

    // 0x180b1c868: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t249;
    *(uint8_t*)0x7fff001fedde = t250;
    *(uint8_t*)0x7fff001feddd = t251;
    *(uint8_t*)0x7fff001feddc = t252;
    *(uint8_t*)0x7fff001feddb = t253;
    *(uint8_t*)0x7fff001fedda = t254;
    *(uint8_t*)0x7fff001fedd9 = t255;
    *(uint64_t*)0x7fff001fedd8 = v3145;

    // 0x180b1c873: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3158;

    // 0x180b1c87e: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3171;

    // 0x180b1c890: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3186;

    // 0x180b1c897: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2794;

    // 0x180b1c8cc: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x8a;
    *(uint8_t*)0x7fff001fed3e = 0xf;
    *(uint8_t*)0x7fff001fed3d = 0xa5;
    *(uint8_t*)0x7fff001fed3c = 0xec;
    *(uint8_t*)0x7fff001fed3b = 0x45;
    *(uint8_t*)0x7fff001fed3a = 0xc5;
    *(uint8_t*)0x7fff001fed39 = 0x20;
    *(uint64_t*)0x7fff001fed38 = v3268;

    // 0x180b1c8e0: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v3288;

    // 0x180b1c8ff: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3323;

    // 0x180b1c909: mov qword ptr [rdi + r8], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3264;

    // 0x180b1c979: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t256;
    *(uint8_t*)0x7fff001fed76 = t257;
    *(uint8_t*)0x7fff001fed75 = t258;
    *(uint8_t*)0x7fff001fed74 = t259;
    *(uint8_t*)0x7fff001fed73 = t260;
    *(uint8_t*)0x7fff001fed72 = t261;
    *(uint8_t*)0x7fff001fed71 = t262;
    *(uint64_t*)0x7fff001fed70 = v3472;

    // 0x180b1c9a6: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1c9ad: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x180b1ca4e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3630;

    // 0x180b1ca98: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180b1ca9f: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x64;
    *(uint8_t*)0x7fff001fed2e = 0x44;
    *(uint8_t*)0x7fff001fed2d = 0xb5;
    *(uint8_t*)0x7fff001fed2c = 0xf8;
    *(uint8_t*)0x7fff001fed2b = 0x6b;
    *(uint8_t*)0x7fff001fed2a = 0x81;
    *(uint8_t*)0x7fff001fed29 = 0x85;
    *(uint64_t*)0x7fff001fed28 = v3852;

    // 0x180b1caf4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x640719fd7f2876e6;

    // 0x180b1cb04: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3968;

    // 0x180b1cbad: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xa;
    *(uint8_t*)0x7fff001fed5e = 0x4b;
    *(uint8_t*)0x7fff001fed5d = 0x10;
    *(uint8_t*)0x7fff001fed5c = 0xe6;
    *(uint8_t*)0x7fff001fed5b = 0x3;
    *(uint8_t*)0x7fff001fed5a = 0xef;
    *(uint8_t*)0x7fff001fed59 = 0xce;
    *(uint64_t*)0x7fff001fed58 = v4154;

    // 0x180b1cbcb: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xd6;
    *(uint8_t*)0x7fff001fed56 = 0xd0;
    *(uint8_t*)0x7fff001fed55 = 0xaf;
    *(uint8_t*)0x7fff001fed54 = 0xda;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0xb9;
    *(uint8_t*)0x7fff001fed51 = 0x19;
    *(uint64_t*)0x7fff001fed50 = v4194;

    // 0x180b1cbde: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4220;

    // 0x180b1cc0c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4005;

    // 0x180b1cc46: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xa8;
    *(uint8_t*)0x7fff001fed6e = 0x8d;
    *(uint8_t*)0x7fff001fed6d = 0xdb;
    *(uint8_t*)0x7fff001fed6c = 0xd5;
    *(uint8_t*)0x7fff001fed6b = 0x30;
    *(uint8_t*)0x7fff001fed6a = 0xcb;
    *(uint8_t*)0x7fff001fed69 = 0x15;
    *(uint64_t*)0x7fff001fed68 = v4350;

    // 0x180b1cc7d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4414;

    // 0x180b1cd50: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x3f;
    *(uint8_t*)0x7fff001fedf6 = 0x99;
    *(uint8_t*)0x7fff001fedf5 = 0xda;
    *(uint8_t*)0x7fff001fedf4 = 0xd0;
    *(uint8_t*)0x7fff001fedf3 = 0xcb;
    *(uint8_t*)0x7fff001fedf2 = 0x21;
    *(uint8_t*)0x7fff001fedf1 = 0xdd;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x180b1cd6a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4707;

    // 0x180b1cdb5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4a45b4b851708b29;

    // 0x180b1cdec: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4861;

    // 0x180b1cf19: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5221;

    // 0x180b1cf3e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t263;
    *(uint8_t*)0x7fff001fed9e = t264;
    *(uint8_t*)0x7fff001fed9d = t265;
    *(uint8_t*)0x7fff001fed9c = t266;
    *(uint8_t*)0x7fff001fed9b = t267;
    *(uint8_t*)0x7fff001fed9a = t268;
    *(uint8_t*)0x7fff001fed99 = t269;
    *(uint64_t*)0x7fff001fed98 = v5258;

    // 0x180b1cf4f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t270;
    *(uint8_t*)0x7fff001fed86 = t271;
    *(uint8_t*)0x7fff001fed85 = t272;
    *(uint8_t*)0x7fff001fed84 = t273;
    *(uint8_t*)0x7fff001fed83 = t274;
    *(uint8_t*)0x7fff001fed82 = t275;
    *(uint8_t*)0x7fff001fed81 = t276;
    *(uint64_t*)0x7fff001fed80 = v5282;

    // 0x180b1cf63: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t277;
    *(uint8_t*)0x7fff001fed96 = t278;
    *(uint8_t*)0x7fff001fed95 = t279;
    *(uint8_t*)0x7fff001fed94 = t280;
    *(uint8_t*)0x7fff001fed93 = t281;
    *(uint8_t*)0x7fff001fed92 = t282;
    *(uint8_t*)0x7fff001fed91 = t283;
    *(uint64_t*)0x7fff001fed90 = v5318;

    // 0x180b1cf74: cmp rcx, rbx
    *(bytes<0>*)<sym> = t284;

    // 0x180b1cf77: adc r14d, 0
    *(bytes<0>*)<sym> = t285;

    // 0x180b1cf7b: cmp rax, 1
    *(bytes<0>*)<sym> = t286;

    // 0x180b1cf7f: adc r14d, -1
    *(bytes<0>*)<sym> = t287;

    // 0x180b1cf83: sub r14d, esi
    *(bytes<0>*)<sym> = t288;

    // 0x180b1cff2: cmp r8, rcx
    *(bytes<0>*)<sym> = t289;

    // 0x180b1d035: cmp r12, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x180b1d077: cmp r13, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x180b1d0b7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t292;
    *(uint8_t*)0x7fff001feda6 = t293;
    *(uint8_t*)0x7fff001feda5 = t294;
    *(uint8_t*)0x7fff001feda4 = t295;
    *(uint8_t*)0x7fff001feda3 = t296;
    *(uint8_t*)0x7fff001feda2 = t297;
    *(uint8_t*)0x7fff001feda1 = t298;
    *(uint64_t*)0x7fff001feda0 = v5746;

    // 0x180b1d0f8: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5695;

    // 0x180b1d0ff: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa;
    *(uint8_t*)0x7fff001fed8e = 0x68;
    *(uint8_t*)0x7fff001fed8d = 0xe;
    *(uint8_t*)0x7fff001fed8c = 0xf2;
    *(uint8_t*)0x7fff001fed8b = 0x45;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x59;
    *(uint64_t*)0x7fff001fed88 = v5851;

    // 0x180b1d1b2: cmp rdx, rsi
    *(bytes<0>*)<sym> = v5927;

    // 0x180b1d1b8: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6023;

    // 0x180b1d1c0: cmp r9, r10
    *(bytes<0>*)<sym> = v6051;

    // 0x180b1d1d9: mov byte ptr [rcx + rdx], bl
    *(uint8_t*)0x7fff001fed00 = 0x0;

    // 0x180b1d22b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6195;

    // 0x180b1d26e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6339;

    // 0x180b1d2e2: cmp rcx, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t299;

    // 0x180b1d2f0: adc edx, 0
    *(bytes<0>*)<sym> = t300;

    // 0x180b1d390: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t301;

    // 0x180b1d394: adc eax, 0
    *(bytes<0>*)<sym> = t302;

    // 0x180b1d4d6: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = 0xa;
    *(uint8_t*)0x7fff001fee46 = 0x68;
    *(uint8_t*)0x7fff001fee45 = 0xe;
    *(uint8_t*)0x7fff001fee44 = 0xf2;
    *(uint8_t*)0x7fff001fee43 = 0x45;
    *(uint8_t*)0x7fff001fee42 = 0x1d;
    *(uint8_t*)0x7fff001fee41 = 0x59;
    *(uint64_t*)0x7fff001fee40 = v7098;

    // 0x180b1d4d9: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x27;
    *(uint8_t*)0x7fff001fee7e = 0xee;
    *(uint8_t*)0x7fff001fee7d = 0xbe;
    *(uint8_t*)0x7fff001fee7c = 0x65;
    *(uint8_t*)0x7fff001fee7b = 0x85;
    *(uint8_t*)0x7fff001fee7a = 0x82;
    *(uint8_t*)0x7fff001fee79 = 0x67;
    *(uint64_t*)0x7fff001fee78 = v6361;

    // 0x180b1d4dd: mov qword ptr [rsi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6609;

    // 0x180b1d4e1: mov qword ptr [rsi + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf1;
    *(uint64_t*)0x7fff001feec0 = v6831;

    // 0x180b1d4e8: mov qword ptr [rsi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6851;

    // 0x180b1d4ef: mov qword ptr [rsi + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t303;
    *(uint8_t*)0x7fff001fef0e = t304;
    *(uint8_t*)0x7fff001fef0d = t305;
    *(uint8_t*)0x7fff001fef0c = t306;
    *(uint8_t*)0x7fff001fef0b = t307;
    *(uint8_t*)0x7fff001fef0a = t308;
    *(uint8_t*)0x7fff001fef09 = t309;
    *(uint64_t*)0x7fff001fef08 = v6996;

    // 0x180b1d4f6: mov qword ptr [rsi + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7059;

    // 0x180b1d56f: mov qword ptr [r11 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v7284;

    // 0x180b1d5e1: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7403;

    // 0x1803c9759: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1803c975e;

    // 0x1803c9766: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1803c976b;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t310;
    *(uint8_t*)0x7fff001feff6 = t311;
    *(uint8_t*)0x7fff001feff5 = t312;
    *(uint8_t*)0x7fff001feff4 = t313;
    *(uint8_t*)0x7fff001feff3 = t314;
    *(uint8_t*)0x7fff001feff2 = t315;
    *(uint8_t*)0x7fff001feff1 = t316;
    *(uint64_t*)0x7fff001feff0 = v7682;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t317;
    *(uint8_t*)0x7fff001fefee = t318;
    *(uint8_t*)0x7fff001fefed = t319;
    *(uint8_t*)0x7fff001fefec = t320;
    *(uint8_t*)0x7fff001fefeb = t321;
    *(uint8_t*)0x7fff001fefea = t322;
    *(uint8_t*)0x7fff001fefe9 = t323;
    *(uint64_t*)0x7fff001fefe8 = v7686;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t324;
    *(uint8_t*)0x7fff001fefe6 = t325;
    *(uint8_t*)0x7fff001fefe5 = t326;
    *(uint8_t*)0x7fff001fefe4 = t327;
    *(uint8_t*)0x7fff001fefe3 = t328;
    *(uint8_t*)0x7fff001fefe2 = t329;
    *(uint8_t*)0x7fff001fefe1 = t330;
    *(uint64_t*)0x7fff001fefe0 = v7706;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7696;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t331;
    *(uint8_t*)0x7fff001fefd6 = t332;
    *(uint8_t*)0x7fff001fefd5 = t333;
    *(uint8_t*)0x7fff001fefd4 = t334;
    *(uint8_t*)0x7fff001fefd3 = t335;
    *(uint8_t*)0x7fff001fefd2 = t336;
    *(uint8_t*)0x7fff001fefd1 = t337;
    *(uint64_t*)0x7fff001fefd0 = v7702;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t338;
    *(uint8_t*)0x7fff001fefce = t339;
    *(uint8_t*)0x7fff001fefcd = t340;
    *(uint8_t*)0x7fff001fefcc = t341;
    *(uint8_t*)0x7fff001fefcb = t342;
    *(uint8_t*)0x7fff001fefca = t343;
    *(uint8_t*)0x7fff001fefc9 = t344;
    *(uint64_t*)0x7fff001fefc8 = v7660;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t345;
    *(uint8_t*)0x7fff001fefc6 = t346;
    *(uint8_t*)0x7fff001fefc5 = t347;
    *(uint8_t*)0x7fff001fefc4 = t348;
    *(uint8_t*)0x7fff001fefc3 = t349;
    *(uint8_t*)0x7fff001fefc2 = t350;
    *(uint8_t*)0x7fff001fefc1 = t351;
    *(uint64_t*)0x7fff001fefc0 = v7716;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t352;
    *(uint8_t*)0x7fff001fefbe = t353;
    *(uint8_t*)0x7fff001fefbd = t354;
    *(uint8_t*)0x7fff001fefbc = t355;
    *(uint8_t*)0x7fff001fefbb = t356;
    *(uint8_t*)0x7fff001fefba = t357;
    *(uint8_t*)0x7fff001fefb9 = t358;
    *(uint64_t*)0x7fff001fefb8 = v7694;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf1;
    *(uint64_t*)0x7fff001fef98 = v7676;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x20;
    *(uint32_t*)0x7fff001fef5c = 0x20;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = t359;
    *(uint8_t*)0x7fff001fef8e = t360;
    *(uint8_t*)0x7fff001fef8d = t361;
    *(uint8_t*)0x7fff001fef8c = t362;
    *(uint8_t*)0x7fff001fef8b = t363;
    *(uint8_t*)0x7fff001fef8a = t364;
    *(uint8_t*)0x7fff001fef89 = t365;
    *(uint64_t*)0x7fff001fef88 = v7688;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = 0x27;
    *(uint8_t*)0x7fff001fef86 = 0xee;
    *(uint8_t*)0x7fff001fef85 = 0xbe;
    *(uint8_t*)0x7fff001fef84 = 0x65;
    *(uint8_t*)0x7fff001fef83 = 0x85;
    *(uint8_t*)0x7fff001fef82 = 0x82;
    *(uint8_t*)0x7fff001fef81 = 0x67;
    *(uint64_t*)0x7fff001fef80 = v7666;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7979;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8028;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = 0xfc;
    *(uint8_t*)0x7fff001fef4e = 0xf;
    *(uint8_t*)0x7fff001fef4d = 0x9f;
    *(uint8_t*)0x7fff001fef4c = 0x7b;
    *(uint8_t*)0x7fff001fef4b = 0x47;
    *(uint8_t*)0x7fff001fef4a = 0x6c;
    *(uint8_t*)0x7fff001fef49 = 0x9f;
    *(uint64_t*)0x7fff001fef48 = v8000;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0xb92d03ea3cd46252: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = 0x80;
```
