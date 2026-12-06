# Devirtualized pseudocode — chain driver_1403f792c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f792c` |
| seed | `0xf991c1ff8b6f5211` |
| insns_emulated | `4000` |
| expected_insns | `751` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 702 |
| raw mem_writes | 7562 |
| stmts after lifting | 8264 |
| constant-only writes before fold | 7515 |
| constant-only writes after fold  | 7515 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6880 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff054
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18e8
```

## CSE common sub-expressions

```
    t1 = (v2840 + v3085)
    t2 = (v3453 - v3446)
    t3 = (v3469 + v3461)
    t4 = (v3517 - v3496)
    t5 = (v3533 + v3525)
    t6 = (v3543 + v3496)
    t7 = (v3551 + v3559)
    t8 = (v4067 ^ v4063)
    t9 = (v4069 * v4063)
   t10 = (v4080 >> 0x3c)
   t11 = (v4089 >> 0x20)
   t12 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t13 = (v4098 ^ v4076)
   t14 = (v4116 * v4063)
   t15 = (v4129 ^ v4127)
   t16 = (v4131 * v4127)
   t17 = (v4142 >> 0x3c)
   t18 = (v4151 >> 0x20)
   t19 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t20 = (v4160 ^ v4138)
   t21 = (v4167 * v4127)
   t22 = (v4174 ^ v4123)
   t23 = (v4187 ^ v4185)
   t24 = (v4189 * v4185)
   t25 = (v4200 >> 0x3c)
   t26 = (v4209 >> 0x20)
   t27 = (v4211 >> (zext<64>(extract<7:0>(v4202)) & 0x3f))
   t28 = (v4225 ^ v4178)
   t29 = (v4218 ^ v4196)
   t30 = (v4234 * v4185)
   t31 = (v4241 ^ v4123)
   t32 = (v4252 ^ v4245)
   t33 = (v4254 | v4227)
   t34 = (v4270 ^ v4268)
   t35 = (v4274 * v4268)
   t36 = (v4285 >> 0x3c)
   t37 = (v4294 >> 0x20)
   t38 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
   t39 = (v4303 ^ v4281)
   t40 = (v4310 * v4268)
   t41 = (v4317 ^ v4123)
   t42 = (v4328 ^ v4321)
   t43 = (v4330 | v4261)
   t44 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
   t45 = (v4450 ^ v4448)
   t46 = (v4452 * v4448)
   t47 = (v4463 >> 0x3c)
   t48 = (v4472 >> 0x20)
   t49 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t50 = (v4481 ^ v4459)
   t51 = (v4488 * v4448)
   t52 = (v4495 ^ v4123)
   t53 = zext<?>(v4506)
   t54 = (v4533 + v4499)
   t55 = (v4535 + v4525)
   t56 = (v4543 * v4507)
   t57 = (v4555 - v4551)
   t58 = (v4565 + v4557)
   t59 = (v4971 - v4551)
   t60 = (v4979 - v4703)
   t61 = (v4995 + v4987)
   t62 = (v5005 + v4551)
   t63 = (v5013 + v4703)
   t64 = (v5029 + v5021)
   t65 = concat(extract<63:8>(v5021), 0x0)
   t66 = zext<?>(v5041)
   t67 = concat(extract<63:8>(v5042), 0x0)
   t68 = (v5094 - v5096)
   t69 = (v5106 | v4352)
   t70 = (v5098 * v5108)
   t71 = (v5119 - v5096)
   t72 = (v5121 - v5115)
   t73 = (v5139 + v5115)
   t74 = (v5096 + v5143)
   t75 = -(v5143)
   t76 = (v5322 - v5315)
   t77 = (v5332 + v5324)
   t78 = (v5402 - v5404)
   t79 = (v5108 | v5137)
   t80 = (v5432 * v5449)
   t81 = (v5479 * v5481)
   t82 = (v5489 * v5440)
   t83 = (v5501 - v5497)
   t84 = (v5548 * v5550)
   t85 = (v5449 * v3481)
   t86 = (v5579 + v2813)
   t87 = (v5656 * v5658)
   t88 = (v5666 * v5440)
   t89 = (v5678 - v5674)
   t90 = (v5725 * v5727)
   t91 = (v5756 * v5758)
   t92 = (v5787 * v5789)
   t93 = zext<?>(v5891)
   t94 = (v5892 * v5853)
   t95 = extract<127:64>((zext<?>(v5892) * 0xa095e46fe27ccdec))
   t96 = (v5954 - v5908)
   t97 = -((v5912 + zext<?>(v5972)))
   t98 = (v5822 + v5908)
   t99 = ((v5912 + v6004) + zext<?>(v5998))
  t100 = (v6006 + zext<?>(v6016))
  t101 = (v6030 + v6014)
  t102 = ((v6040 + v6022) + zext<?>(v6034))
  t103 = zext<?>(v6072)
  t104 = (v6075 - v6073)
  t105 = (v4499 + v6193)
  t106 = (v6213 + v6205)
  t107 = (v6215 * v6223)
  t108 = (v6237 - v6229)
  t109 = (v6440 * v6223)
  t110 = (v6434 - v6448)
  t111 = (v6460 + v6452)
  t112 = (v6452 - v6470)
  t113 = (v6484 + v6482)
  t114 = (v6498 + v6448)
  t115 = (v6506 + v6470)
  t116 = (v6522 + v5075)
  t117 = (v6538 + v6530)
  t118 = zext<?>(v6628)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v2877)
  t204 = extract<55:48>(v2877)
  t205 = extract<47:40>(v2877)
  t206 = extract<39:32>(v2877)
  t207 = extract<31:24>(v2877)
  t208 = extract<23:16>(v2877)
  t209 = extract<15:8>(v2877)
  t210 = extract<63:56>(v2942)
  t211 = extract<55:48>(v2942)
  t212 = extract<47:40>(v2942)
  t213 = extract<39:32>(v2942)
  t214 = extract<31:24>(v2942)
  t215 = extract<23:16>(v2942)
  t216 = extract<15:8>(v2942)
  t217 = extract<63:56>(v2968)
  t218 = extract<55:48>(v2968)
  t219 = extract<47:40>(v2968)
  t220 = extract<39:32>(v2968)
  t221 = extract<31:24>(v2968)
  t222 = extract<23:16>(v2968)
  t223 = extract<15:8>(v2968)
  t224 = extract<63:56>(v2981)
  t225 = extract<55:48>(v2981)
  t226 = extract<47:40>(v2981)
  t227 = extract<39:32>(v2981)
  t228 = extract<31:24>(v2981)
  t229 = extract<23:16>(v2981)
  t230 = extract<15:8>(v2981)
  t231 = extract<63:56>(v3007)
  t232 = extract<55:48>(v3007)
  t233 = extract<47:40>(v3007)
  t234 = extract<39:32>(v3007)
  t235 = extract<31:24>(v3007)
  t236 = extract<23:16>(v3007)
  t237 = extract<15:8>(v3007)
  t238 = extract<63:56>(v3033)
  t239 = extract<55:48>(v3033)
  t240 = extract<47:40>(v3033)
  t241 = extract<39:32>(v3033)
  t242 = extract<31:24>(v3033)
  t243 = extract<23:16>(v3033)
  t244 = extract<15:8>(v3033)
  t245 = extract<63:56>(v3046)
  t246 = extract<55:48>(v3046)
  t247 = extract<47:40>(v3046)
  t248 = extract<39:32>(v3046)
  t249 = extract<31:24>(v3046)
  t250 = extract<23:16>(v3046)
  t251 = extract<15:8>(v3046)
  t252 = extract<63:56>(v3059)
  t253 = extract<55:48>(v3059)
  t254 = extract<47:40>(v3059)
  t255 = extract<39:32>(v3059)
  t256 = extract<31:24>(v3059)
  t257 = extract<23:16>(v3059)
  t258 = extract<15:8>(v3059)
  t259 = extract<63:56>(v3072)
  t260 = extract<55:48>(v3072)
  t261 = extract<47:40>(v3072)
  t262 = extract<39:32>(v3072)
  t263 = extract<31:24>(v3072)
  t264 = extract<23:16>(v3072)
  t265 = extract<15:8>(v3072)
  t266 = extract<63:56>(v3085)
  t267 = extract<55:48>(v3085)
  t268 = extract<47:40>(v3085)
  t269 = extract<39:32>(v3085)
  t270 = extract<31:24>(v3085)
  t271 = extract<23:16>(v3085)
  t272 = extract<15:8>(v3085)
  t273 = extract<63:56>(v3124)
  t274 = extract<55:48>(v3124)
  t275 = extract<47:40>(v3124)
  t276 = extract<39:32>(v3124)
  t277 = extract<31:24>(v3124)
  t278 = extract<23:16>(v3124)
  t279 = extract<15:8>(v3124)
  t280 = extract<63:56>(v3574)
  t281 = extract<55:48>(v3574)
  t282 = extract<47:40>(v3574)
  t283 = extract<39:32>(v3574)
  t284 = extract<31:24>(v3574)
  t285 = extract<23:16>(v3574)
  t286 = extract<15:8>(v3574)
  t287 = (extract<31:0>(v4446) & 0x1)
  t288 = extract<63:56>(v4507)
  t289 = extract<55:48>(v4507)
  t290 = extract<47:40>(v4507)
  t291 = extract<39:32>(v4507)
  t292 = extract<31:24>(v4506)
  t293 = extract<23:16>(v4506)
  t294 = extract<15:8>(v4506)
  t295 = extract<31:0>(v5039)
  t296 = extract<63:56>(v5075)
  t297 = extract<55:48>(v5075)
  t298 = extract<47:40>(v5075)
  t299 = extract<39:32>(v5075)
  t300 = extract<31:24>(v5075)
  t301 = extract<23:16>(v5075)
  t302 = extract<15:8>(v5075)
  t303 = extract<63:56>(v5171)
  t304 = extract<55:48>(v5171)
  t305 = extract<47:40>(v5171)
  t306 = extract<39:32>(v5171)
  t307 = extract<31:24>(v5171)
  t308 = extract<23:16>(v5171)
  t309 = extract<15:8>(v5171)
  t310 = extract<63:56>(v5460)
  t311 = extract<55:48>(v5460)
  t312 = extract<47:40>(v5460)
  t313 = extract<39:32>(v5460)
  t314 = extract<31:24>(v5460)
  t315 = extract<23:16>(v5460)
  t316 = extract<15:8>(v5460)
  t317 = extract<63:56>(v5529)
  t318 = extract<55:48>(v5529)
  t319 = extract<47:40>(v5529)
  t320 = extract<39:32>(v5529)
  t321 = extract<31:24>(v5529)
  t322 = extract<23:16>(v5529)
  t323 = extract<15:8>(v5529)
  t324 = extract<63:56>(v5560)
  t325 = extract<55:48>(v5560)
  t326 = extract<47:40>(v5560)
  t327 = extract<39:32>(v5560)
  t328 = extract<31:24>(v5560)
  t329 = extract<23:16>(v5560)
  t330 = extract<15:8>(v5560)
  t331 = extract<63:56>(v5583)
  t332 = extract<55:48>(v5583)
  t333 = extract<47:40>(v5583)
  t334 = extract<39:32>(v5583)
  t335 = extract<31:24>(v5583)
  t336 = extract<23:16>(v5583)
  t337 = extract<15:8>(v5583)
  t338 = extract<63:56>(v5706)
  t339 = extract<55:48>(v5706)
  t340 = extract<47:40>(v5706)
  t341 = extract<39:32>(v5706)
  t342 = extract<31:24>(v5706)
  t343 = extract<23:16>(v5706)
  t344 = extract<15:8>(v5706)
  t345 = extract<63:56>(v5737)
  t346 = extract<55:48>(v5737)
  t347 = extract<47:40>(v5737)
  t348 = extract<39:32>(v5737)
  t349 = extract<31:24>(v5737)
  t350 = extract<23:16>(v5737)
  t351 = extract<15:8>(v5737)
  t352 = extract<63:56>(v5768)
  t353 = extract<55:48>(v5768)
  t354 = extract<47:40>(v5768)
  t355 = extract<39:32>(v5768)
  t356 = extract<31:24>(v5768)
  t357 = extract<23:16>(v5768)
  t358 = extract<15:8>(v5768)
  t359 = extract<63:56>(v5799)
  t360 = extract<55:48>(v5799)
  t361 = extract<47:40>(v5799)
  t362 = extract<39:32>(v5799)
  t363 = extract<31:24>(v5799)
  t364 = extract<23:16>(v5799)
  t365 = extract<15:8>(v5799)
  t366 = (0x1 | v4506)
  t367 = extract<63:56>(v6032)
  t368 = extract<55:48>(v6032)
  t369 = extract<47:40>(v6032)
  t370 = extract<39:32>(v6032)
  t371 = extract<31:24>(v6032)
  t372 = extract<23:16>(v6032)
  t373 = extract<15:8>(v6032)
  t374 = extract<63:56>(v6042)
  t375 = extract<55:48>(v6042)
  t376 = extract<47:40>(v6042)
  t377 = extract<39:32>(v6042)
  t378 = extract<31:24>(v6042)
  t379 = extract<23:16>(v6042)
  t380 = extract<15:8>(v6042)
  t381 = extract<31:0>(v2968)
  t382 = extract<63:56>(v6089)
  t383 = extract<55:48>(v6089)
  t384 = extract<47:40>(v6089)
  t385 = extract<39:32>(v6089)
  t386 = extract<63:56>(v6251)
  t387 = extract<55:48>(v6251)
  t388 = extract<47:40>(v6251)
  t389 = extract<39:32>(v6251)
  t390 = extract<31:24>(v6251)
  t391 = extract<23:16>(v6251)
  t392 = extract<15:8>(v6251)
  t393 = concat(v6062, v6063, v6064, v6065, v6066, v6067, v6068, v6069, v6051, v6052, v6053, v6054, v6055, v6056, v6057, v6058)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142786431: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bf85b6: mov rbp, rsp
    rbp = v2770;

    // 0x142bf85c0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142bf85c8: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142bf85de: mov r15, rax
    r15 = v2809;

    // 0x142bf85e1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142bf8627: mov rdi, rdx
    rdi = v2846;

    // 0x142bf863a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142bf8643: imul r8, r13
    r8 = v2869;

    // 0x142bf864d: mov r8, r13
    r8 = v2834;

    // 0x142bf8650: imul r8, rdx
    r8 = v2846;

    // 0x142bf866c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142bf8684: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x142bf868d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142bf8699: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142bf86a8: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142bf86b7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142bf86c3: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142bf86d2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142bf86e1: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142bf86f0: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142bf86ff: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142bf872c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142bf878f: imul r8, r13
    r8 = v3199;

    // 0x142bf87d9: mov rdi, rsi
    rdi = v3284;

    // 0x142bf87dc: mov rdx, r14
    rdx = v2805;

    // 0x142bf87ff: imul r8, rdi
    r8 = v3317;

    // 0x142bf884f: imul r8, rdi
    r8 = v3408;

    // 0x142bf8873: add rcx, r11
    rcx = t1;

    // 0x142bf8876: sub rcx, r8
    rcx = t2;

    // 0x142bf8883: add rsi, rcx
    rsi = t3;

    // 0x142bf889b: imul rsi, r13
    rsi = v3471;

    // 0x142bf88b2: sub rax, rsi
    rax = t4;

    // 0x142bf88bf: add rcx, rax
    rcx = t5;

    // 0x142bf88c5: add r8, rsi
    r8 = t6;

    // 0x142bf88c8: imul rcx, rdi
    rcx = v3535;

    // 0x142bf88d0: add r8, rcx
    r8 = t7;

    // 0x142bf8901: mov r14, r9
    r14 = v2815;

    // 0x142bf890b: imul rcx, r13
    rcx = v3612;

    // 0x142bf8926: mov r10, rcx
    r10 = v3683;

    // 0x142bf8933: mov rsi, rbx
    rsi = v3163;

    // 0x142bf8936: xor rsi, rdx
    rsi = v3693;

    // 0x142bf893d: mov rcx, rsi
    rcx = v3704;

    // 0x142bf8944: mov rax, rsi
    rax = v3704;

    // 0x142bf895b: mov r9, rbx
    r9 = v3163;

    // 0x142bf895e: xor r9, r8
    r9 = v3740;

    // 0x142bf8965: mov rcx, r9
    rcx = v3751;

    // 0x142bf896c: mov rsi, r9
    rsi = v3751;

    // 0x142bf898e: mov r9, rbx
    r9 = v3163;

    // 0x142bf8991: xor r9, r8
    r9 = v3802;

    // 0x142bf8998: mov rcx, r9
    rcx = v3813;

    // 0x142bf899f: mov r11, r9
    r11 = v3813;

    // 0x142bf89d7: mov r9, rbx
    r9 = v3163;

    // 0x142bf89e1: xor r9, rsi
    r9 = v3879;

    // 0x142bf89e8: mov rcx, r9
    rcx = v3901;

    // 0x142bf89ef: mov r11, r9
    r11 = v3901;

    // 0x142bf8a10: imul r10, rdi
    r10 = v3691;

    // 0x142bf8a2b: xor rbx, r8
    rbx = v3988;

    // 0x142bf8a32: mov rcx, rbx
    rcx = v3997;

    // 0x142bf8a39: mov r11, rbx
    r11 = v3997;

    // 0x142bf8a6b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2981;

    // 0x142bf8a6f: mov r9, rdi
    r9 = v4065;

    // 0x142bf8a72: xor r9, r8
    r9 = t8;

    // 0x142bf8a75: imul r9, r8
    r9 = t9;

    // 0x142bf8a79: mov rcx, r9
    rcx = v4076;

    // 0x142bf8a7c: shr rcx, 0x3c
    rcx = t10;

    // 0x142bf8a80: mov rax, r9
    rax = v4076;

    // 0x142bf8a83: shr rax, 0x20
    rax = t11;

    // 0x142bf8a87: shr rax, cl
    rax = t12;

    // 0x142bf8a91: xor rax, r9
    rax = t13;

    // 0x142bf8a94: imul rax, r8
    rax = t14;

    // 0x142bf8aa2: mov r8, rdi
    r8 = v4065;

    // 0x142bf8aa5: xor r8, rsi
    r8 = t15;

    // 0x142bf8aa8: imul r8, rsi
    r8 = t16;

    // 0x142bf8aac: mov rcx, r8
    rcx = v4138;

    // 0x142bf8aaf: shr rcx, 0x3c
    rcx = t17;

    // 0x142bf8ab3: mov rdx, r8
    rdx = v4138;

    // 0x142bf8ab6: shr rdx, 0x20
    rdx = t18;

    // 0x142bf8aba: shr rdx, cl
    rdx = t19;

    // 0x142bf8abd: xor rdx, r8
    rdx = t20;

    // 0x142bf8ac0: imul rdx, rsi
    rdx = t21;

    // 0x142bf8ac4: xor rdx, rax
    rdx = t22;

    // 0x142bf8ad1: mov r8, rdi
    r8 = v4065;

    // 0x142bf8ad4: xor r8, rsi
    r8 = t23;

    // 0x142bf8ad7: imul r8, rsi
    r8 = t24;

    // 0x142bf8adb: mov rcx, r8
    rcx = v4196;

    // 0x142bf8ade: shr rcx, 0x3c
    rcx = t25;

    // 0x142bf8ae2: mov r9, r8
    r9 = v4196;

    // 0x142bf8ae5: shr r9, 0x20
    r9 = t26;

    // 0x142bf8ae9: shr r9, cl
    r9 = t27;

    // 0x142bf8af6: xor rcx, rdx
    rcx = t28;

    // 0x142bf8af9: xor r9, r8
    r9 = t29;

    // 0x142bf8afc: imul r9, rsi
    r9 = t30;

    // 0x142bf8b00: xor r9, rax
    r9 = t31;

    // 0x142bf8b0d: xor rdx, r9
    rdx = t32;

    // 0x142bf8b10: or rdx, rcx
    rdx = t33;

    // 0x142bf8b1d: mov r8, rdi
    r8 = v4065;

    // 0x142bf8b20: mov r11, rdi
    r11 = v4065;

    // 0x142bf8b23: xor r8, rsi
    r8 = t34;

    // 0x142bf8b26: imul r8, rsi
    r8 = t35;

    // 0x142bf8b2a: mov rcx, r8
    rcx = v4281;

    // 0x142bf8b2d: shr rcx, 0x3c
    rcx = t36;

    // 0x142bf8b31: mov r9, r8
    r9 = v4281;

    // 0x142bf8b34: shr r9, 0x20
    r9 = t37;

    // 0x142bf8b38: shr r9, cl
    r9 = t38;

    // 0x142bf8b3b: xor r9, r8
    r9 = t39;

    // 0x142bf8b3e: imul r9, rsi
    r9 = t40;

    // 0x142bf8b42: xor r9, rax
    r9 = t41;

    // 0x142bf8b4f: xor rcx, r9
    rcx = t42;

    // 0x142bf8b55: mov r9, r13
    r9 = v2834;

    // 0x142bf8b6d: sub r8, r15
    r8 = v4370;

    // 0x142bf8b70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x142bf8b74: add rsi, r15
    rsi = v4380;

    // 0x142bf8b8c: imul r8, rdi
    r8 = v4420;

    // 0x142bf8b92: or rcx, rdx
    rcx = t43;

    // 0x142bf8b95: sete dil
    rdi = t44;

    // 0x142bf8ba3: mov rsi, r11
    rsi = v4272;

    // 0x142bf8ba6: xor rsi, rdx
    rsi = t45;

    // 0x142bf8ba9: imul rsi, rdx
    rsi = t46;

    // 0x142bf8bad: mov rcx, rsi
    rcx = v4459;

    // 0x142bf8bb0: shr rcx, 0x3c
    rcx = t47;

    // 0x142bf8bb4: mov r13, rsi
    r13 = v4459;

    // 0x142bf8bb7: shr r13, 0x20
    r13 = t48;

    // 0x142bf8bbb: shr r13, cl
    r13 = t49;

    // 0x142bf8bbe: xor r13, rsi
    r13 = t50;

    // 0x142bf8bc1: imul r13, rdx
    r13 = t51;

    // 0x142bf8bc5: xor r13, rax
    r13 = t52;

    // 0x142bf8bc8: and edi, r9d
    rdi = t53;

    // 0x142bf8bdc: add r11, r13
    r11 = t54;

    // 0x142bf8bdf: add r11, r15
    r11 = t55;

    // 0x142bf8be2: imul r11, rdi
    r11 = t56;

    // 0x142bf8be6: mov rax, r15
    rax = v4525;

    // 0x142bf8be9: sub rax, r11
    rax = t57;

    // 0x142bf8bf6: add rdi, rax
    rdi = t58;

    // 0x142bf8c03: mov rax, qword ptr [rbp - 0x50]
    rax = v3020;

    // 0x142bf8c07: mov rbx, rax
    rbx = v4577;

    // 0x142bf8c0a: xor rbx, r9
    rbx = v4575;

    // 0x142bf8c11: mov rcx, rbx
    rcx = v4588;

    // 0x142bf8c18: mov rsi, rbx
    rsi = v4588;

    // 0x142bf8c1f: shr rsi, cl
    rsi = v4603;

    // 0x142bf8c2c: mov rdx, rax
    rdx = v4577;

    // 0x142bf8c2f: mov r10, rax
    r10 = v4577;

    // 0x142bf8c32: xor rdx, r14
    rdx = v4617;

    // 0x142bf8c39: mov rcx, rdx
    rcx = v4630;

    // 0x142bf8c40: mov rax, rdx
    rax = v4630;

    // 0x142bf8c58: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2815;

    // 0x142bf8c66: imul rdi, rcx
    rdi = v4567;

    // 0x142bf8c88: mov r9, r10
    r9 = v4621;

    // 0x142bf8c8b: xor r9, rdx
    r9 = v4726;

    // 0x142bf8c92: mov rcx, r9
    rcx = v4737;

    // 0x142bf8c99: mov rbx, r9
    rbx = v4737;

    // 0x142bf8cc8: mov r9, r10
    r9 = v4621;

    // 0x142bf8ccb: xor r9, rdx
    r9 = v4798;

    // 0x142bf8cd2: mov rcx, r9
    rcx = v4809;

    // 0x142bf8cd9: mov rbx, r9
    rbx = v4809;

    // 0x142bf8d04: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3574;

    // 0x142bf8d1e: mov r9, r10
    r9 = v4621;

    // 0x142bf8d21: xor r9, rdx
    r9 = v4887;

    // 0x142bf8d28: mov rcx, r9
    rcx = v4898;

    // 0x142bf8d2f: mov r10, r9
    r10 = v4898;

    // 0x142bf8d39: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3654;

    // 0x142bf8d3d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3957;

    // 0x142bf8d56: sub r15, r11
    r15 = t59;

    // 0x142bf8d59: sub r15, rdi
    r15 = t60;

    // 0x142bf8d66: add rcx, r15
    rcx = t61;

    // 0x142bf8d6d: add r8, r11
    r8 = t62;

    // 0x142bf8d70: add r8, rdi
    r8 = t63;

    // 0x142bf8d7d: add rdx, r8
    rdx = t64;

    // 0x142bf8d80: mov r8b, byte ptr [rbp - 2]
    r8 = t65;

    // 0x142bf8d84: mov esi, r8d
    rsi = t66;

    // 0x142bf8d87: and sil, r14b
    rsi = t67;

    // 0x142bf8d8e: and sil, r9b
    rsi = t67;

    // 0x142bf8d95: mov rax, qword ptr [rbp - 0x30]
    rax = v3286;

    // 0x142bf8da0: add rdx, rcx
    rdx = v5031;

    // 0x142bf8da7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2981;

    // 0x142bf8dab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2877;

    // 0x142bf8daf: sub rdx, rdi
    rdx = t68;

    // 0x142bf8db2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4507;

    // 0x142bf8db6: or rcx, qword ptr [rbp - 0x60]
    rcx = t69;

    // 0x142bf8dba: imul rdx, rcx
    rdx = t70;

    // 0x142bf8dbe: mov r11, qword ptr [rbp - 0x98]
    r11 = v3046;

    // 0x142bf8dc5: sub r11, rdi
    r11 = t71;

    // 0x142bf8dc8: sub r11, rdx
    r11 = t72;

    // 0x142bf8dcb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4690;

    // 0x142bf8dcf: imul r11, rbx
    r11 = v5129;

    // 0x142bf8dd3: add r11, rdx
    r11 = t73;

    // 0x142bf8dd6: add rdi, r11
    rdi = t74;

    // 0x142bf8dd9: neg r11
    r11 = t75;

    // 0x142bf8de0: add r11, rdi
    r11 = v5151;

    // 0x142bf8def: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2916;

    // 0x142bf8df6: mov rax, r9
    rax = v5202;

    // 0x142bf8dfd: mov r14, rdx
    r14 = v5195;

    // 0x142bf8e1f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2929;

    // 0x142bf8e2e: add r8, rdx
    r8 = v5232;

    // 0x142bf8e31: add r8, rdi
    r8 = v5225;

    // 0x142bf8e34: add rax, r9
    rax = v5202;

    // 0x142bf8e53: mov r14, qword ptr [rbp - 0x28]
    r14 = v2815;

    // 0x142bf8e5a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2942;

    // 0x142bf8e61: sub rsi, rax
    rsi = t76;

    // 0x142bf8e6e: add rdx, rsi
    rdx = t77;

    // 0x142bf8e8e: or r11, r10
    r11 = v5064;

    // 0x142bf8e95: add rdi, rdx
    rdi = v5344;

    // 0x142bf8e9d: mov rax, qword ptr [rbp - 0xe8]
    rax = v3007;

    // 0x142bf8ea4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2955;

    // 0x142bf8eab: sub rax, rdx
    rax = t78;

    // 0x142bf8eb2: add rax, rdx
    rax = v5404;

    // 0x142bf8eb5: mov r8, rax
    r8 = v5418;

    // 0x142bf8eb8: mov rax, rdx
    rax = v5404;

    // 0x142bf8ebb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3163;

    // 0x142bf8ec2: sub rax, rsi
    rax = v5428;

    // 0x142bf8ec5: or rcx, rbx
    rcx = t79;

    // 0x142bf8ec8: mov rdx, r10
    rdx = v5064;

    // 0x142bf8ecb: or rdx, rcx
    rdx = v5440;

    // 0x142bf8ece: imul rax, rdx
    rax = t80;

    // 0x142bf8ed2: add rax, rsi
    rax = v5456;

    // 0x142bf8ee4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2968;

    // 0x142bf8ee8: imul rax, rdi
    rax = t81;

    // 0x142bf8eec: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3240;

    // 0x142bf8ef3: sub rdi, rsi
    rdi = v5481;

    // 0x142bf8ef6: imul rdi, rcx
    rdi = t82;

    // 0x142bf8efa: sub rax, rsi
    rax = v5483;

    // 0x142bf8efd: sub rax, rdi
    rax = t83;

    // 0x142bf8f04: add rax, rdi
    rax = v5497;

    // 0x142bf8f07: add rax, rsi
    rax = v5521;

    // 0x142bf8f19: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2981;

    // 0x142bf8f1d: imul rax, rsi
    rax = t84;

    // 0x142bf8f25: add rax, rsi
    rax = v5550;

    // 0x142bf8f30: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t85;

    // 0x142bf8f38: add rdx, qword ptr [rbp - 0xb0]
    rdx = t86;

    // 0x142bf8f4f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3020;

    // 0x142bf8f6b: add rax, qword ptr [rbp - 0xd0]
    rax = v3359;

    // 0x142bf8f84: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3033;

    // 0x142bf8f8b: imul rax, rdx
    rax = t87;

    // 0x142bf8f8f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3167;

    // 0x142bf8f96: sub rdx, rsi
    rdx = v5658;

    // 0x142bf8f99: imul rdx, rcx
    rdx = t88;

    // 0x142bf8f9d: sub rax, rsi
    rax = v5660;

    // 0x142bf8fa0: sub rax, rdx
    rax = t89;

    // 0x142bf8fa7: add rax, rdx
    rax = v5674;

    // 0x142bf8faa: add rax, rsi
    rax = v5698;

    // 0x142bf8fbf: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3059;

    // 0x142bf8fc6: imul rax, rcx
    rax = t90;

    // 0x142bf8fce: add rax, rcx
    rax = v5727;

    // 0x142bf8fe3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3072;

    // 0x142bf8fea: imul rax, rcx
    rax = t91;

    // 0x142bf8ff2: add rax, rcx
    rax = v5758;

    // 0x142bf9007: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3085;

    // 0x142bf900e: imul rax, rcx
    rax = t92;

    // 0x142bf9016: add rax, rcx
    rax = v5789;

    // 0x142bf902b: mov rdx, r14
    rdx = v5313;

    // 0x142bf904b: mov rcx, r15
    rcx = v5831;

    // 0x142bf904e: mov r8, qword ptr [rbp - 0x118]
    r8 = v3111;

    // 0x142bf9055: add rcx, r8
    rcx = v5849;

    // 0x142bf9058: mov r9, r14
    r9 = v5841;

    // 0x142bf905b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3098;

    // 0x142bf9065: mov rax, qword ptr [rbp - 0x80]
    rax = v2834;

    // 0x142bf9071: or eax, dword ptr [rbp - 0x40]
    rax = t93;

    // 0x142bf9078: mul rcx
    rax = t94;
    rdx = t95;

    // 0x142bf907b: mov rdi, rax
    rdi = v5903;

    // 0x142bf907e: mov rcx, rdx
    rcx = v5904;

    // 0x142bf9081: or rcx, r9
    rcx = v5910;

    // 0x142bf908e: mov rax, r8
    rax = v5851;

    // 0x142bf90a2: add rdx, r9
    rdx = v5923;

    // 0x142bf90a9: add rsi, rdx
    rsi = v5934;

    // 0x142bf90ac: add rax, r15
    rax = v5831;

    // 0x142bf90b2: sub rax, rdi
    rax = t96;

    // 0x142bf90b5: sbb rsi, rcx
    rsi = t97;

    // 0x142bf90b8: mov r14, qword ptr [rbp - 0x20]
    r14 = v5195;

    // 0x142bf90c4: add rbx, rdi
    rbx = t98;

    // 0x142bf90d1: adc rcx, rdx
    rcx = t99;

    // 0x142bf90d4: add rbx, rax
    rbx = v5996;

    // 0x142bf90d7: adc rcx, rsi
    rcx = t100;

    // 0x142bf90e4: add rax, rbx
    rax = t101;

    // 0x142bf90f1: adc rdx, rcx
    rdx = t102;

    // 0x142bf9104: mov eax, dword ptr [rbp - 0x70]
    rax = t103;

    // 0x142bf9107: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3124;

    // 0x142bf910e: sub rcx, rax
    rcx = t104;

    // 0x142bf9115: add rcx, rax
    rcx = v6073;

    // 0x142bf9120: mov r8, qword ptr [rbp - 0x130]
    r8 = v3137;

    // 0x142bf9127: mov rax, r8
    rax = v6108;

    // 0x142bf9149: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3150;

    // 0x142bf9158: add rsi, rdx
    rsi = v6125;

    // 0x142bf915b: add rsi, rcx
    rsi = v6118;

    // 0x142bf915e: add rax, r8
    rax = v6108;

    // 0x142bf9174: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x142bf9178: add r13, rsi
    r13 = t105;

    // 0x142bf917b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4870;

    // 0x142bf917f: sub r13, rcx
    r13 = v6195;

    // 0x142bf918c: add rax, r13
    rax = t106;

    // 0x142bf918f: mov r8, qword ptr [rbp - 0x40]
    r8 = v4507;

    // 0x142bf9193: imul rax, r8
    rax = t107;

    // 0x142bf9197: add rax, rcx
    rax = v6225;

    // 0x142bf91a4: sub rcx, rax
    rcx = t108;

    // 0x142bf91ab: add rcx, rax
    rcx = v6229;

    // 0x142bf91e2: add rdx, rcx
    rdx = v6291;

    // 0x142bf91ed: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2994;

    // 0x142bf91f4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4401;

    // 0x142bf920e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4382;

    // 0x142bf9226: add rcx, rax
    rcx = v6364;

    // 0x142bf9254: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4352;

    // 0x142bf9258: imul rax, rsi
    rax = v6424;

    // 0x142bf9266: imul rsi, rcx
    rsi = v6432;

    // 0x142bf9277: imul rcx, r8
    rcx = t109;

    // 0x142bf927b: sub rsi, rcx
    rsi = t110;

    // 0x142bf9288: add rdx, rsi
    rdx = t111;

    // 0x142bf928b: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6462;

    // 0x142bf9290: sub rsi, rdx
    rsi = t112;

    // 0x142bf9293: mov r8, rsi
    r8 = v6474;

    // 0x142bf92a0: add rsi, r8
    rsi = t113;

    // 0x142bf92aa: add rax, rcx
    rax = t114;

    // 0x142bf92ad: add rax, rdx
    rax = t115;

    // 0x142bf92b0: add rax, rsi
    rax = v6514;

    // 0x142bf92b3: add rax, qword ptr [r12]
    rax = t116;

    // 0x142bf92c1: add rcx, rax
    rcx = t117;

    // 0x142bf92cb: pop rbp
    rbp = v2057;

    // 0x1403a8d07: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5171;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5383;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5460;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5529;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5560;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5637;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5706;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5737;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5768;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5799;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t118;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6089;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a8d17: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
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
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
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
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403f7943: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142786442: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142786453: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bf85b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bf85c4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xb2;
    *(uint8_t*)0x7fff001fedce = 0x44;
    *(uint8_t*)0x7fff001fedcd = 0x7b;
    *(uint8_t*)0x7fff001fedcc = 0x91;
    *(uint8_t*)0x7fff001fedcb = 0x53;
    *(uint8_t*)0x7fff001fedca = 0xdb;
    *(uint8_t*)0x7fff001fedc9 = 0x75;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x142bf85f6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3ebe62160932ba20;

    // 0x142bf863f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t203;
    *(uint8_t*)0x7fff001fee16 = t204;
    *(uint8_t*)0x7fff001fee15 = t205;
    *(uint8_t*)0x7fff001fee14 = t206;
    *(uint8_t*)0x7fff001fee13 = t207;
    *(uint8_t*)0x7fff001fee12 = t208;
    *(uint8_t*)0x7fff001fee11 = t209;
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x142bf8659: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2916;

    // 0x142bf8665: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2929;

    // 0x142bf8671: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t210;
    *(uint8_t*)0x7fff001fed76 = t211;
    *(uint8_t*)0x7fff001fed75 = t212;
    *(uint8_t*)0x7fff001fed74 = t213;
    *(uint8_t*)0x7fff001fed73 = t214;
    *(uint8_t*)0x7fff001fed72 = t215;
    *(uint8_t*)0x7fff001fed71 = t216;
    *(uint64_t*)0x7fff001fed70 = v2942;

    // 0x142bf867d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2955;

    // 0x142bf8689: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t217;
    *(uint8_t*)0x7fff001fedc6 = t218;
    *(uint8_t*)0x7fff001fedc5 = t219;
    *(uint8_t*)0x7fff001fedc4 = t220;
    *(uint8_t*)0x7fff001fedc3 = t221;
    *(uint8_t*)0x7fff001fedc2 = t222;
    *(uint8_t*)0x7fff001fedc1 = t223;
    *(uint64_t*)0x7fff001fedc0 = v2968;

    // 0x142bf8695: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t224;
    *(uint8_t*)0x7fff001fedfe = t225;
    *(uint8_t*)0x7fff001fedfd = t226;
    *(uint8_t*)0x7fff001fedfc = t227;
    *(uint8_t*)0x7fff001fedfb = t228;
    *(uint8_t*)0x7fff001fedfa = t229;
    *(uint8_t*)0x7fff001fedf9 = t230;
    *(uint64_t*)0x7fff001fedf8 = v2981;

    // 0x142bf86a1: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v2994;

    // 0x142bf86b0: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t231;
    *(uint8_t*)0x7fff001fed4e = t232;
    *(uint8_t*)0x7fff001fed4d = t233;
    *(uint8_t*)0x7fff001fed4c = t234;
    *(uint8_t*)0x7fff001fed4b = t235;
    *(uint8_t*)0x7fff001fed4a = t236;
    *(uint8_t*)0x7fff001fed49 = t237;
    *(uint64_t*)0x7fff001fed48 = v3007;

    // 0x142bf86bf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3020;

    // 0x142bf86cb: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t238;
    *(uint8_t*)0x7fff001fed36 = t239;
    *(uint8_t*)0x7fff001fed35 = t240;
    *(uint8_t*)0x7fff001fed34 = t241;
    *(uint8_t*)0x7fff001fed33 = t242;
    *(uint8_t*)0x7fff001fed32 = t243;
    *(uint8_t*)0x7fff001fed31 = t244;
    *(uint64_t*)0x7fff001fed30 = v3033;

    // 0x142bf86da: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t245;
    *(uint8_t*)0x7fff001fed9e = t246;
    *(uint8_t*)0x7fff001fed9d = t247;
    *(uint8_t*)0x7fff001fed9c = t248;
    *(uint8_t*)0x7fff001fed9b = t249;
    *(uint8_t*)0x7fff001fed9a = t250;
    *(uint8_t*)0x7fff001fed99 = t251;
    *(uint64_t*)0x7fff001fed98 = v3046;

    // 0x142bf86e9: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t252;
    *(uint8_t*)0x7fff001fed2e = t253;
    *(uint8_t*)0x7fff001fed2d = t254;
    *(uint8_t*)0x7fff001fed2c = t255;
    *(uint8_t*)0x7fff001fed2b = t256;
    *(uint8_t*)0x7fff001fed2a = t257;
    *(uint8_t*)0x7fff001fed29 = t258;
    *(uint64_t*)0x7fff001fed28 = v3059;

    // 0x142bf86f8: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t259;
    *(uint8_t*)0x7fff001fed26 = t260;
    *(uint8_t*)0x7fff001fed25 = t261;
    *(uint8_t*)0x7fff001fed24 = t262;
    *(uint8_t*)0x7fff001fed23 = t263;
    *(uint8_t*)0x7fff001fed22 = t264;
    *(uint8_t*)0x7fff001fed21 = t265;
    *(uint64_t*)0x7fff001fed20 = v3072;

    // 0x142bf8707: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t266;
    *(uint8_t*)0x7fff001fed56 = t267;
    *(uint8_t*)0x7fff001fed55 = t268;
    *(uint8_t*)0x7fff001fed54 = t269;
    *(uint8_t*)0x7fff001fed53 = t270;
    *(uint8_t*)0x7fff001fed52 = t271;
    *(uint8_t*)0x7fff001fed51 = t272;
    *(uint64_t*)0x7fff001fed50 = v3085;

    // 0x142bf8716: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3098;

    // 0x142bf8725: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3111;

    // 0x142bf8734: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t273;
    *(uint8_t*)0x7fff001fed0e = t274;
    *(uint8_t*)0x7fff001fed0d = t275;
    *(uint8_t*)0x7fff001fed0c = t276;
    *(uint8_t*)0x7fff001fed0b = t277;
    *(uint8_t*)0x7fff001fed0a = t278;
    *(uint8_t*)0x7fff001fed09 = t279;
    *(uint64_t*)0x7fff001fed08 = v3124;

    // 0x142bf8743: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3137;

    // 0x142bf8752: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3150;

    // 0x142bf876b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3167;

    // 0x142bf8796: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xe6;
    *(uint8_t*)0x7fff001fed86 = 0x5a;
    *(uint8_t*)0x7fff001fed85 = 0x69;
    *(uint8_t*)0x7fff001fed84 = 0x54;
    *(uint8_t*)0x7fff001fed83 = 0xe0;
    *(uint8_t*)0x7fff001fed82 = 0xd2;
    *(uint8_t*)0x7fff001fed81 = 0xb0;
    *(uint64_t*)0x7fff001fed80 = v2813;

    // 0x142bf87ae: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3240;

    // 0x142bf87bf: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x19a81e1edeb54a53;

    // 0x142bf87c2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142bf87d2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x19a81e1edeb54a54;

    // 0x142bf8813: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x67;
    *(uint8_t*)0x7fff001fed6e = 0xe7;
    *(uint8_t*)0x7fff001fed6d = 0x8f;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0x81;
    *(uint8_t*)0x7fff001fed6a = 0x8f;
    *(uint8_t*)0x7fff001fed69 = 0x39;
    *(uint64_t*)0x7fff001fed68 = v3338;

    // 0x142bf8827: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3359;

    // 0x142bf882e: mov qword ptr [r8 + r10], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v3359;

    // 0x142bf8862: mov dword ptr [r8 + r10], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x80;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x8000;

    // 0x142bf8894: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x19;
    *(uint8_t*)0x7fff001fed7e = 0xa6;
    *(uint8_t*)0x7fff001fed7d = 0x16;
    *(uint8_t*)0x7fff001fed7c = 0xaa;
    *(uint8_t*)0x7fff001fed7b = 0x1f;
    *(uint8_t*)0x7fff001fed7a = 0x4d;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v3481;

    // 0x142bf88cc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3286;

    // 0x142bf88d3: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v3574;

    // 0x142bf8904: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xd1;
    *(uint8_t*)0x7fff001fee0e = 0xcc;
    *(uint8_t*)0x7fff001fee0d = 0x5;
    *(uint8_t*)0x7fff001fee0c = 0xd;
    *(uint8_t*)0x7fff001fee0b = 0xe1;
    *(uint8_t*)0x7fff001fee0a = 0x3b;
    *(uint8_t*)0x7fff001fee09 = 0x7e;
    *(uint64_t*)0x7fff001fee08 = v2815;

    // 0x142bf8912: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3654;

    // 0x142bf89da: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3163;

    // 0x142bf8a14: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xcc;
    *(uint8_t*)0x7fff001fedbe = 0xe1;
    *(uint8_t*)0x7fff001fedbd = 0xbf;
    *(uint8_t*)0x7fff001fedbc = 0xae;
    *(uint8_t*)0x7fff001fedbb = 0x7;
    *(uint8_t*)0x7fff001fedba = 0x7a;
    *(uint8_t*)0x7fff001fedb9 = 0x6;
    *(uint64_t*)0x7fff001fedb8 = v3957;

    // 0x142bf8a5a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3104764fda1dd11a;

    // 0x142bf8b58: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2834;

    // 0x142bf8b5f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4352;

    // 0x142bf8b77: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xb2;
    *(uint8_t*)0x7fff001fedde = 0x44;
    *(uint8_t*)0x7fff001feddd = 0x7b;
    *(uint8_t*)0x7fff001feddc = 0x91;
    *(uint8_t*)0x7fff001feddb = 0x53;
    *(uint8_t*)0x7fff001fedda = 0xdb;
    *(uint8_t*)0x7fff001fedd9 = 0x75;
    *(uint64_t*)0x7fff001fedd8 = v4382;

    // 0x142bf8b7e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4401;

    // 0x142bf8bc8: and edi, r9d
    *(bytes<0>*)<sym> = t287;

    // 0x142bf8bcb: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t288;
    *(uint8_t*)0x7fff001fedf6 = t289;
    *(uint8_t*)0x7fff001fedf5 = t290;
    *(uint8_t*)0x7fff001fedf4 = t291;
    *(uint8_t*)0x7fff001fedf3 = t292;
    *(uint8_t*)0x7fff001fedf2 = t293;
    *(uint8_t*)0x7fff001fedf1 = t294;
    *(uint64_t*)0x7fff001fedf0 = v4507;

    // 0x142bf8c62: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4690;

    // 0x142bf8c77: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc105acfe851c9e87;

    // 0x142bf8cb7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe1915c83b42a17cc;

    // 0x142bf8cba: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142bf8cf7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c93492d07315e85;

    // 0x142bf8d0c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4870;

    // 0x142bf8d10: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bf8d41: mov qword ptr [rbx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4870;

    // 0x142bf8d4f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x5;
    *(uint8_t*)0x7fff001fee1e = 0xbb;
    *(uint8_t*)0x7fff001fee1d = 0x17;
    *(uint8_t*)0x7fff001fee1c = 0x5f;
    *(uint8_t*)0x7fff001fee1b = 0xe7;
    *(uint8_t*)0x7fff001fee1a = 0x93;
    *(uint8_t*)0x7fff001fee19 = 0x90;
    *(uint64_t*)0x7fff001fee18 = v4953;

    // 0x142bf8d84: mov esi, r8d
    *(bytes<0>*)<sym> = t295;

    // 0x142bf8da3: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t296;
    *(uint8_t*)0x7fff001fee46 = t297;
    *(uint8_t*)0x7fff001fee45 = t298;
    *(uint8_t*)0x7fff001fee44 = t299;
    *(uint8_t*)0x7fff001fee43 = t300;
    *(uint8_t*)0x7fff001fee42 = t301;
    *(uint8_t*)0x7fff001fee41 = t302;
    *(uint64_t*)0x7fff001fee40 = v5075;

    // 0x142bf8e00: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5195;

    // 0x142bf8e3a: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
    *(uint64_t*)0x7fff001fee48 = v5171;

    // 0x142bf8e3f: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5262;

    // 0x142bf8e44: mov qword ptr [r12 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v5270;

    // 0x142bf8e98: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5383;

    // 0x142bf8ed5: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t310;
    *(uint8_t*)0x7fff001fee8e = t311;
    *(uint8_t*)0x7fff001fee8d = t312;
    *(uint8_t*)0x7fff001fee8c = t313;
    *(uint8_t*)0x7fff001fee8b = t314;
    *(uint8_t*)0x7fff001fee8a = t315;
    *(uint8_t*)0x7fff001fee89 = t316;
    *(uint64_t*)0x7fff001fee88 = v5460;

    // 0x142bf8f0a: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
    *(uint64_t*)0x7fff001fee90 = v5529;

    // 0x142bf8f28: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
    *(uint64_t*)0x7fff001feec8 = v5560;

    // 0x142bf8f3f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t331;
    *(uint8_t*)0x7fff001feeee = t332;
    *(uint8_t*)0x7fff001feeed = t333;
    *(uint8_t*)0x7fff001feeec = t334;
    *(uint8_t*)0x7fff001feeeb = t335;
    *(uint8_t*)0x7fff001feeea = t336;
    *(uint8_t*)0x7fff001feee9 = t337;
    *(uint64_t*)0x7fff001feee8 = v5583;

    // 0x142bf8f47: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x60;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x4;
    *(uint64_t*)0x7fff001fef28 = v5426;

    // 0x142bf8f72: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v5637;

    // 0x142bf8fad: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v5706;

    // 0x142bf8fd1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
    *(uint64_t*)0x7fff001fef60 = v5737;

    // 0x142bf8ff5: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v5768;

    // 0x142bf9019: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
    *(uint64_t*)0x7fff001fef98 = v5799;

    // 0x142bf9071: or eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t366;

    // 0x142bf90f4: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t367;
    *(uint8_t*)0x7fff001fefa6 = t368;
    *(uint8_t*)0x7fff001fefa5 = t369;
    *(uint8_t*)0x7fff001fefa4 = t370;
    *(uint8_t*)0x7fff001fefa3 = t371;
    *(uint8_t*)0x7fff001fefa2 = t372;
    *(uint8_t*)0x7fff001fefa1 = t373;
    *(uint64_t*)0x7fff001fefa0 = v6032;

    // 0x142bf90fc: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t374;
    *(uint8_t*)0x7fff001fefae = t375;
    *(uint8_t*)0x7fff001fefad = t376;
    *(uint8_t*)0x7fff001fefac = t377;
    *(uint8_t*)0x7fff001fefab = t378;
    *(uint8_t*)0x7fff001fefaa = t379;
    *(uint8_t*)0x7fff001fefa9 = t380;
    *(uint64_t*)0x7fff001fefa8 = v6042;

    // 0x142bf9104: mov eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t381;

    // 0x142bf9118: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
    *(uint64_t*)0x7fff001fefb0 = v6089;

    // 0x142bf9164: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v6155;

    // 0x142bf916c: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6163;

    // 0x142bf91ae: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t386;
    *(uint8_t*)0x7fff001fefde = t387;
    *(uint8_t*)0x7fff001fefdd = t388;
    *(uint8_t*)0x7fff001fefdc = t389;
    *(uint8_t*)0x7fff001fefdb = t390;
    *(uint8_t*)0x7fff001fefda = t391;
    *(uint8_t*)0x7fff001fefd9 = t392;
    *(uint64_t*)0x7fff001fefd8 = v6251;

    // 0x142bf91e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x5f;
    *(uint8_t*)0x7fff001fefe6 = 0x29;
    *(uint8_t*)0x7fff001fefe5 = 0xe4;
    *(uint8_t*)0x7fff001fefe4 = 0x6f;
    *(uint8_t*)0x7fff001fefe3 = 0xb;
    *(uint8_t*)0x7fff001fefe2 = 0x84;
    *(uint8_t*)0x7fff001fefe1 = 0x55;
    *(uint64_t*)0x7fff001fefe0 = v6303;

    // 0x142bf9229: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x98;
    *(uint64_t*)0x7fff001fefe8 = v6376;

    // 0x142bf9242: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xbc;
    *(uint8_t*)0x7fff001feff6 = 0x11;
    *(uint8_t*)0x7fff001feff5 = 0xd8;
    *(uint8_t*)0x7fff001feff4 = 0x94;
    *(uint8_t*)0x7fff001feff3 = 0xdc;
    *(uint8_t*)0x7fff001feff2 = 0xfc;
    *(uint8_t*)0x7fff001feff1 = 0xf1;
    *(uint64_t*)0x7fff001feff0 = v6405;

    // 0x1403a8d0a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1403a8d0f;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t393;

    // 0x1403a8d17: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1403a8d1b;

    // 0x18e6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff054 = 0x10;
```
