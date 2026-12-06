# Devirtualized pseudocode — chain driver_140490636

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490636` |
| seed | `0x2a8496f8e980abaf` |
| insns_emulated | `4000` |
| expected_insns | `821` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3632441` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 7234 |
| stmts after lifting | 8016 |
| constant-only writes before fold | 7329 |
| constant-only writes after fold  | 7329 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 6778 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x14032bb38
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3632443
```

## CSE common sub-expressions

```
    t1 = (v3060 ^ v3058)
    t2 = (v3064 * v3058)
    t3 = (v3075 >> 0x3c)
    t4 = (v3084 >> 0x20)
    t5 = (v3086 >> (zext<64>(extract<7:0>(v3077)) & 0x3f))
    t6 = (v3093 ^ v3071)
    t7 = (v3100 * v3058)
    t8 = (v3113 ^ v3111)
    t9 = (v3117 * v3111)
   t10 = (v3128 >> 0x3c)
   t11 = (v3137 >> 0x20)
   t12 = (v3139 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
   t13 = (v3146 ^ v3124)
   t14 = (v3153 * v3111)
   t15 = (v3107 ^ v3160)
   t16 = (v3173 ^ v3164)
   t17 = (v3184 ^ v3182)
   t18 = (v3199 * v3182)
   t19 = (v3210 >> 0x3c)
   t20 = (v3219 >> 0x20)
   t21 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t22 = (v3228 ^ v3206)
   t23 = (v3235 * v3182)
   t24 = (v3242 ^ v3171)
   t25 = (v3266 ^ v3246)
   t26 = (v3268 | v3175)
   t27 = concat(extract<63:8>(v3171), ((v3280 == 1) ? 0x1 : 0x0))
   t28 = (v3286 ^ v3284)
   t29 = (v3288 * v3284)
   t30 = (v3299 >> 0x3c)
   t31 = (v3308 >> 0x20)
   t32 = (v3310 >> (zext<64>(extract<7:0>(v3301)) & 0x3f))
   t33 = (v3317 ^ v3295)
   t34 = (v3324 * v3284)
   t35 = concat(extract<63:8>(v3171), 0x0)
   t36 = (v3331 ^ v3253)
   t37 = concat(0x0, ((v3357 == 1) ? 0x1 : 0x0))
   t38 = (v3584 & v3575)
   t39 = (v3593 >> 0x27)
   t40 = (v3613 + 0x10)
   t41 = zext<?>(v3630)
   t42 = concat(0x0, (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0))
   t43 = (v3615 & v3575)
   t44 = zext<?>(v3671)
   t45 = (v3672 << 0x27)
   t46 = (v3680 | v3656)
   t47 = (v2978 - v3687)
   t48 = (v3702 + v3694)
   t49 = (v3863 - v3687)
   t50 = (v3865 - v3712)
   t51 = (v3712 + v3687)
   t52 = (v4310 & v4299)
   t53 = (v4319 + 0xc)
   t54 = (v4327 & v4299)
   t55 = zext<?>(v4349)
   t56 = concat(0x0, (((~(v4367) & ~(v4371)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4383)
   t58 = (v4384 << 0x27)
   t59 = (v4392 | v4335)
   t60 = (v4410 ^ v4406)
   t61 = (v4412 * v4406)
   t62 = (v4423 >> 0x3c)
   t63 = (v4432 >> 0x20)
   t64 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t65 = (v4450 ^ v4448)
   t66 = (v4452 * v4448)
   t67 = (v4463 >> 0x3c)
   t68 = (v4472 >> 0x20)
   t69 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t70 = (v4441 ^ v4419)
   t71 = (v4488 * v4406)
   t72 = (v4481 ^ v4459)
   t73 = (v4499 * v4448)
   t74 = (v4495 ^ v4506)
   t75 = (v4517 + v4510)
   t76 = (v4529 ^ v4527)
   t77 = (v4531 * v4527)
   t78 = (v4542 >> 0x3c)
   t79 = (v4551 >> 0x20)
   t80 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t81 = (v4560 ^ v4538)
   t82 = (v4567 * v4527)
   t83 = (v4574 ^ v4506)
   t84 = (v4585 ^ v4578)
   t85 = (v4596 ^ v4594)
   t86 = (v4598 * v4594)
   t87 = (v4609 >> 0x3c)
   t88 = (v4618 >> 0x20)
   t89 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t90 = (v4627 ^ v4605)
   t91 = (v4634 * v4594)
   t92 = (v4641 ^ v4506)
   t93 = (v4652 ^ v4645)
   t94 = (v4661 - v4399)
   t95 = (v4654 | v4587)
   t96 = concat(0x0, ((v4708 == 1) ? 0x1 : 0x0))
   t97 = (v4714 ^ v4712)
   t98 = (v4716 * v4712)
   t99 = (v4727 >> 0x3c)
  t100 = (v4723 >> 0x20)
  t101 = (v4738 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
  t102 = (v4745 ^ v4729)
  t103 = (v4756 * v4712)
  t104 = (v4763 ^ v4506)
  t105 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4837)
  t107 = (v4519 * v4845)
  t108 = (v5103 - v5077)
  t109 = (v5113 + v5077)
  t110 = (v5199 - v5206)
  t111 = (v5222 + v5214)
  t112 = (v5466 - v5278)
  t113 = (v5642 - v5278)
  t114 = (v5667 ^ v5665)
  t115 = (v5669 * v5665)
  t116 = (v5680 >> 0x3c)
  t117 = (v5689 >> 0x20)
  t118 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
  t119 = (v5705 + v5657)
  t120 = (v5698 ^ v5676)
  t121 = (v5715 * v5665)
  t122 = (v5722 ^ v3171)
  t123 = (v5747 - v5278)
  t124 = (v5784 - v5739)
  t125 = (v5806 + v5798)
  t126 = (v5739 + v3437)
  t127 = (v5832 + v5824)
  t128 = (v5918 + v5926)
  t129 = (v5928 - v5869)
  t130 = (v5969 * v5926)
  t131 = (v5975 * v5926)
  t132 = (v5971 + v5918)
  t133 = (v5977 + v5918)
  t134 = (v5981 - v5869)
  t135 = (v5989 - v5869)
  t136 = (v6087 * v6089)
  t137 = (v6129 * v6109)
  t138 = (v6345 - v6347)
  t139 = concat(extract<63:8>(v6386), 0x1)
  t140 = (v6468 + v6347)
  t141 = (v6574 + v5726)
  t142 = (v6637 * v6639)
  t143 = (v6645 * v6639)
  t144 = (v6651 + v6647)
  t145 = (v6647 - v6661)
  t146 = (v6673 + v6665)
  t147 = (v6695 + v6687)
  t148 = (v6717 + v6709)
  t149 = (v6739 + v6731)
  t150 = (v6641 + v3489)
  t151 = (v6753 + v6661)
  t152 = (v6801 + v6793)
  t153 = (v6803 + v5848)
  t154 = extract<63:56>(v2048)
  t155 = extract<55:48>(v2048)
  t156 = extract<47:40>(v2048)
  t157 = extract<39:32>(v2048)
  t158 = extract<31:24>(v2048)
  t159 = extract<23:16>(v2048)
  t160 = extract<15:8>(v2048)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2058)
  t176 = extract<55:48>(v2058)
  t177 = extract<47:40>(v2058)
  t178 = extract<39:32>(v2058)
  t179 = extract<31:24>(v2058)
  t180 = extract<23:16>(v2058)
  t181 = extract<15:8>(v2058)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2051)
  t190 = extract<55:48>(v2051)
  t191 = extract<47:40>(v2051)
  t192 = extract<39:32>(v2051)
  t193 = extract<31:24>(v2051)
  t194 = extract<23:16>(v2051)
  t195 = extract<15:8>(v2051)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2057)
  t211 = extract<55:48>(v2057)
  t212 = extract<47:40>(v2057)
  t213 = extract<39:32>(v2057)
  t214 = extract<31:24>(v2057)
  t215 = extract<23:16>(v2057)
  t216 = extract<15:8>(v2057)
  t217 = extract<63:56>(v2403)
  t218 = extract<55:48>(v2403)
  t219 = extract<47:40>(v2403)
  t220 = extract<39:32>(v2403)
  t221 = extract<31:24>(v2403)
  t222 = extract<23:16>(v2403)
  t223 = extract<15:8>(v2403)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2049)
  t232 = extract<55:48>(v2049)
  t233 = extract<47:40>(v2049)
  t234 = extract<39:32>(v2049)
  t235 = extract<31:24>(v2049)
  t236 = extract<23:16>(v2049)
  t237 = extract<15:8>(v2049)
  t238 = extract<63:56>(v3115)
  t239 = extract<55:48>(v3115)
  t240 = extract<47:40>(v3115)
  t241 = extract<39:32>(v3115)
  t242 = extract<31:24>(v3115)
  t243 = extract<23:16>(v3115)
  t244 = extract<15:8>(v3115)
  t245 = extract<63:56>(v3171)
  t246 = extract<55:48>(v3171)
  t247 = extract<47:40>(v3171)
  t248 = extract<39:32>(v3171)
  t249 = extract<31:24>(v3171)
  t250 = extract<23:16>(v3171)
  t251 = extract<15:8>(v3171)
  t252 = (v3342 - v3349)
  t253 = extract<63:56>(v3422)
  t254 = extract<55:48>(v3422)
  t255 = extract<47:40>(v3422)
  t256 = extract<39:32>(v3422)
  t257 = extract<31:24>(v3422)
  t258 = extract<23:16>(v3422)
  t259 = extract<15:8>(v3422)
  t260 = extract<63:56>(v3450)
  t261 = extract<55:48>(v3450)
  t262 = extract<47:40>(v3450)
  t263 = extract<39:32>(v3450)
  t264 = extract<31:24>(v3450)
  t265 = extract<23:16>(v3450)
  t266 = extract<15:8>(v3450)
  t267 = extract<63:56>(v3463)
  t268 = extract<55:48>(v3463)
  t269 = extract<47:40>(v3463)
  t270 = extract<39:32>(v3463)
  t271 = extract<31:24>(v3463)
  t272 = extract<23:16>(v3463)
  t273 = extract<15:8>(v3463)
  t274 = extract<63:56>(v3476)
  t275 = extract<55:48>(v3476)
  t276 = extract<47:40>(v3476)
  t277 = extract<39:32>(v3476)
  t278 = extract<31:24>(v3476)
  t279 = extract<23:16>(v3476)
  t280 = extract<15:8>(v3476)
  t281 = extract<63:56>(v3502)
  t282 = extract<55:48>(v3502)
  t283 = extract<47:40>(v3502)
  t284 = extract<39:32>(v3502)
  t285 = extract<31:24>(v3502)
  t286 = extract<23:16>(v3502)
  t287 = extract<15:8>(v3502)
  t288 = extract<63:56>(v3517)
  t289 = extract<55:48>(v3517)
  t290 = extract<47:40>(v3517)
  t291 = extract<39:32>(v3517)
  t292 = extract<31:24>(v3517)
  t293 = extract<23:16>(v3517)
  t294 = extract<15:8>(v3517)
  t295 = extract<63:56>(v3595)
  t296 = extract<55:48>(v3595)
  t297 = extract<47:40>(v3595)
  t298 = extract<39:32>(v3595)
  t299 = extract<31:24>(v3595)
  t300 = extract<23:16>(v3595)
  t301 = extract<15:8>(v3595)
  t302 = extract<31:0>(v3595)
  t303 = -(v3586)
  t304 = (v3656 - 0x10)
  t305 = ((extract<31:0>(v3654) + v3630) + zext<?>(v3665))
  t306 = -(v4312)
  t307 = (v4335 - v4312)
  t308 = ((extract<31:0>(v4373) + v4349) + zext<?>(v4377))
  t309 = (v4767 - v4774)
  t310 = (extract<31:0>(v4793) & extract<31:0>(v4710))
  t311 = extract<63:56>(v4838)
  t312 = extract<55:48>(v4838)
  t313 = extract<47:40>(v4838)
  t314 = extract<39:32>(v4838)
  t315 = extract<31:24>(v4837)
  t316 = extract<23:16>(v4837)
  t317 = extract<15:8>(v4837)
  t318 = extract<63:56>(v5848)
  t319 = extract<55:48>(v5848)
  t320 = extract<47:40>(v5848)
  t321 = extract<39:32>(v5848)
  t322 = extract<31:24>(v5848)
  t323 = extract<23:16>(v5848)
  t324 = extract<15:8>(v5848)
  t325 = extract<63:56>(v6386)
  t326 = extract<55:48>(v6386)
  t327 = extract<47:40>(v6386)
  t328 = extract<39:32>(v6386)
  t329 = extract<31:24>(v6386)
  t330 = extract<23:16>(v6386)
  t331 = extract<15:8>(v6386)
  t332 = extract<63:56>(v6099)
  t333 = extract<55:48>(v6099)
  t334 = extract<47:40>(v6099)
  t335 = extract<39:32>(v6099)
  t336 = extract<31:24>(v6099)
  t337 = extract<23:16>(v6099)
  t338 = extract<15:8>(v6099)
  t339 = extract<63:56>(v6153)
  t340 = extract<55:48>(v6153)
  t341 = extract<47:40>(v6153)
  t342 = extract<39:32>(v6153)
  t343 = extract<31:24>(v6153)
  t344 = extract<23:16>(v6153)
  t345 = extract<15:8>(v6153)
  t346 = extract<63:56>(v6472)
  t347 = extract<55:48>(v6472)
  t348 = extract<47:40>(v6472)
  t349 = extract<39:32>(v6472)
  t350 = extract<31:24>(v6472)
  t351 = extract<23:16>(v6472)
  t352 = extract<15:8>(v6472)
  t353 = extract<63:56>(v6553)
  t354 = extract<55:48>(v6553)
  t355 = extract<47:40>(v6553)
  t356 = extract<39:32>(v6553)
  t357 = extract<31:24>(v6553)
  t358 = extract<23:16>(v6553)
  t359 = extract<15:8>(v6553)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b94cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141da428e: mov rbp, rsp
    rbp = v2783;

    // 0x141da42ab: mov rax, rdx
    rax = v2805;

    // 0x141da42c2: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x141da4321: imul r14, rcx
    r14 = v2961;

    // 0x141da4353: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141da436f: mov r8, rcx
    r8 = v3045;

    // 0x141da4372: mov r9, rcx
    r9 = v3045;

    // 0x141da4375: xor r8, rdi
    r8 = t1;

    // 0x141da4378: imul r8, rdi
    r8 = t2;

    // 0x141da437c: mov rcx, r8
    rcx = v3071;

    // 0x141da437f: shr rcx, 0x3c
    rcx = t3;

    // 0x141da4383: mov rsi, r8
    rsi = v3071;

    // 0x141da4386: shr rsi, 0x20
    rsi = t4;

    // 0x141da438a: shr rsi, cl
    rsi = t5;

    // 0x141da438d: xor rsi, r8
    rsi = t6;

    // 0x141da4390: imul rsi, rdi
    rsi = t7;

    // 0x141da439e: mov r8, r9
    r8 = v3062;

    // 0x141da43a1: mov r15, r9
    r15 = v3062;

    // 0x141da43a4: xor r8, rdi
    r8 = t8;

    // 0x141da43a7: imul r8, rdi
    r8 = t9;

    // 0x141da43ab: mov rcx, r8
    rcx = v3124;

    // 0x141da43ae: shr rcx, 0x3c
    rcx = t10;

    // 0x141da43b2: mov r9, r8
    r9 = v3124;

    // 0x141da43b5: shr r9, 0x20
    r9 = t11;

    // 0x141da43b9: shr r9, cl
    r9 = t12;

    // 0x141da43bc: xor r9, r8
    r9 = t13;

    // 0x141da43bf: imul r9, rdi
    r9 = t14;

    // 0x141da43c3: xor rsi, r9
    rsi = t15;

    // 0x141da43c6: mov rbx, r9
    rbx = v3160;

    // 0x141da43d3: xor rdi, rsi
    rdi = t16;

    // 0x141da43e0: mov r8, r15
    r8 = v3115;

    // 0x141da43e3: mov r13, r15
    r13 = v3115;

    // 0x141da43ed: xor r8, rsi
    r8 = t17;

    // 0x141da43f0: imul r8, rsi
    r8 = t18;

    // 0x141da43f4: mov rcx, r8
    rcx = v3206;

    // 0x141da43f7: shr rcx, 0x3c
    rcx = t19;

    // 0x141da43fb: mov r9, r8
    r9 = v3206;

    // 0x141da43fe: shr r9, 0x20
    r9 = t20;

    // 0x141da4402: shr r9, cl
    r9 = t21;

    // 0x141da4405: xor r9, r8
    r9 = t22;

    // 0x141da4408: imul r9, rsi
    r9 = t23;

    // 0x141da440c: xor r9, rbx
    r9 = t24;

    // 0x141da440f: mov r15, rbx
    r15 = v3171;

    // 0x141da4423: xor rcx, r9
    rcx = t25;

    // 0x141da4426: or rcx, rdi
    rcx = t26;

    // 0x141da4429: sete bl
    rbx = t27;

    // 0x141da4436: mov rdi, r13
    rdi = v3186;

    // 0x141da4439: xor rdi, rsi
    rdi = t28;

    // 0x141da443c: imul rdi, rsi
    rdi = t29;

    // 0x141da4440: mov rcx, rdi
    rcx = v3295;

    // 0x141da4443: shr rcx, 0x3c
    rcx = t30;

    // 0x141da4447: mov r8, rdi
    r8 = v3295;

    // 0x141da444a: shr r8, 0x20
    r8 = t31;

    // 0x141da444e: shr r8, cl
    r8 = t32;

    // 0x141da4451: xor r8, rdi
    r8 = t33;

    // 0x141da4454: imul r8, rsi
    r8 = t34;

    // 0x141da4458: and bl, r11b
    rbx = t35;

    // 0x141da445b: xor r8, r15
    r8 = t36;

    // 0x141da4470: sete sil
    rsi = t37;

    // 0x141da4489: or rcx, rsi
    rcx = v3392;

    // 0x141da4496: imul rdx, rcx
    rdx = v3406;

    // 0x141da44a7: imul rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141da44b7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141da44bf: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141da44cb: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141da44d7: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141da44e3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141da44ef: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141da44fe: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141da4506: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141da4530: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141da453c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2881;

    // 0x141da4544: mov rdx, rcx
    rdx = v3571;

    // 0x141da4554: lea rsi, [rcx + r9]
    rsi = v3517;

    // 0x141da4558: and rsi, rbx
    rsi = t38;

    // 0x141da455b: mov r10, r9
    r10 = v3517;

    // 0x141da455e: shr r10, 0x27
    r10 = t39;

    // 0x141da4566: lea rdi, [rcx + r9]
    rdi = v3517;

    // 0x141da456a: add rdi, 0x10
    rdi = t40;

    // 0x141da4572: add ecx, r10d
    rcx = t41;

    // 0x141da457b: seta r11b
    r11 = t42;

    // 0x141da457f: and rdi, rbx
    rdi = t43;

    // 0x141da4586: adc r11d, ecx
    r11 = t44;

    // 0x141da4589: shl r11, 0x27
    r11 = t45;

    // 0x141da458d: or r11, rdi
    r11 = t46;

    // 0x141da4590: sub rax, r11
    rax = t47;

    // 0x141da459d: add r15, rax
    r15 = t48;

    // 0x141da45a0: imul r15, qword ptr [rbp - 0x10]
    r15 = v3704;

    // 0x141da45af: mov r14, qword ptr [rbp - 0x28]
    r14 = v2861;

    // 0x141da45cc: mov r10, rcx
    r10 = v3749;

    // 0x141da45d3: mov rsi, r8
    rsi = v3515;

    // 0x141da45e4: mov rax, rsi
    rax = v3766;

    // 0x141da45ea: mov rcx, rax
    rcx = v3777;

    // 0x141da4626: mov r12, rax
    r12 = v3835;

    // 0x141da4629: mov r8, rdx
    r8 = v3836;

    // 0x141da4633: sub r9, r11
    r9 = t49;

    // 0x141da4636: sub r9, r15
    r9 = t50;

    // 0x141da464a: add r12, rcx
    r12 = v3782;

    // 0x141da4680: mov rsi, r12
    rsi = v3894;

    // 0x141da468d: mov rdx, r12
    rdx = v3894;

    // 0x141da46bc: mov rdi, r12
    rdi = v3894;

    // 0x141da46ec: lea rdx, [r15 + r11]
    rdx = t51;

    // 0x141da470f: mov rax, r14
    rax = v4218;

    // 0x141da472f: mov r15, qword ptr [rbp - 0x10]
    r15 = v2946;

    // 0x141da4733: imul rcx, r15
    rcx = v4237;

    // 0x141da473e: mov rax, qword ptr [rbp - 0x18]
    rax = v2881;

    // 0x141da4742: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2986;

    // 0x141da4751: mov rax, rdi
    rax = v4284;

    // 0x141da4761: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3517;

    // 0x141da4765: lea rcx, [rdi + rdx]
    rcx = v4308;

    // 0x141da4769: and rcx, rsi
    rcx = t52;

    // 0x141da476c: add rdx, rdi
    rdx = v4308;

    // 0x141da476f: add rdx, 0xc
    rdx = t53;

    // 0x141da4773: and rdx, rsi
    rdx = t54;

    // 0x141da477a: add edi, dword ptr [rbp - 0x38]
    rdi = t55;

    // 0x141da4782: seta sil
    rsi = t56;

    // 0x141da4789: adc esi, edi
    rsi = t57;

    // 0x141da478b: shl rsi, 0x27
    rsi = t58;

    // 0x141da478f: or rsi, rdx
    rsi = t59;

    // 0x141da479c: mov r11, qword ptr [rbp - 0x30]
    r11 = v3476;

    // 0x141da47a0: mov r8, r11
    r8 = v4408;

    // 0x141da47a3: xor r8, rax
    r8 = t60;

    // 0x141da47a6: imul r8, rax
    r8 = t61;

    // 0x141da47aa: mov rcx, r8
    rcx = v4419;

    // 0x141da47ad: shr rcx, 0x3c
    rcx = t62;

    // 0x141da47b1: mov rdx, r8
    rdx = v4419;

    // 0x141da47b4: shr rdx, 0x20
    rdx = t63;

    // 0x141da47b8: shr rdx, cl
    rdx = t64;

    // 0x141da47c5: mov r10, r11
    r10 = v4408;

    // 0x141da47c8: xor r10, r9
    r10 = t65;

    // 0x141da47cb: imul r10, r9
    r10 = t66;

    // 0x141da47cf: mov rcx, r10
    rcx = v4459;

    // 0x141da47d2: shr rcx, 0x3c
    rcx = t67;

    // 0x141da47d6: mov rdi, r10
    rdi = v4459;

    // 0x141da47d9: shr rdi, 0x20
    rdi = t68;

    // 0x141da47dd: shr rdi, cl
    rdi = t69;

    // 0x141da47e0: xor rdx, r8
    rdx = t70;

    // 0x141da47e3: imul rdx, rax
    rdx = t71;

    // 0x141da47e7: xor rdi, r10
    rdi = t72;

    // 0x141da47ea: imul rdi, r9
    rdi = t73;

    // 0x141da47ee: xor rdx, rdi
    rdx = t74;

    // 0x141da47fb: add rax, rdx
    rax = t75;

    // 0x141da4808: mov r8, r11
    r8 = v4408;

    // 0x141da480b: xor r8, rdx
    r8 = t76;

    // 0x141da480e: imul r8, rdx
    r8 = t77;

    // 0x141da4812: mov rcx, r8
    rcx = v4538;

    // 0x141da4815: shr rcx, 0x3c
    rcx = t78;

    // 0x141da4819: mov r9, r8
    r9 = v4538;

    // 0x141da481c: shr r9, 0x20
    r9 = t79;

    // 0x141da4820: shr r9, cl
    r9 = t80;

    // 0x141da4823: xor r9, r8
    r9 = t81;

    // 0x141da4826: imul r9, rdx
    r9 = t82;

    // 0x141da482a: xor r9, rdi
    r9 = t83;

    // 0x141da4837: xor rdx, r9
    rdx = t84;

    // 0x141da4844: mov r9, r11
    r9 = v4408;

    // 0x141da4847: xor r9, r8
    r9 = t85;

    // 0x141da484a: imul r9, r8
    r9 = t86;

    // 0x141da484e: mov rcx, r9
    rcx = v4605;

    // 0x141da4851: shr rcx, 0x3c
    rcx = t87;

    // 0x141da4855: mov r10, r9
    r10 = v4605;

    // 0x141da4858: shr r10, 0x20
    r10 = t88;

    // 0x141da485c: shr r10, cl
    r10 = t89;

    // 0x141da485f: xor r10, r9
    r10 = t90;

    // 0x141da4862: imul r10, r8
    r10 = t91;

    // 0x141da4866: xor r10, rdi
    r10 = t92;

    // 0x141da4873: xor rcx, r10
    rcx = t93;

    // 0x141da487a: sub r8, rsi
    r8 = t94;

    // 0x141da487d: imul r8, r15
    r8 = v4663;

    // 0x141da4881: mov r10, r8
    r10 = v4671;

    // 0x141da4884: mov r13, qword ptr [rbp - 0x28]
    r13 = v2861;

    // 0x141da4895: or rcx, rdx
    rcx = t95;

    // 0x141da4898: sete bl
    rbx = t96;

    // 0x141da48a5: mov r9, r11
    r9 = v4408;

    // 0x141da48a8: xor r9, rdx
    r9 = t97;

    // 0x141da48ab: imul r9, rdx
    r9 = t98;

    // 0x141da48af: mov rcx, r9
    rcx = v4723;

    // 0x141da48b2: mov r11, r9
    r11 = v4723;

    // 0x141da48b5: shr rcx, 0x3c
    rcx = t99;

    // 0x141da48b9: shr r9, 0x20
    r9 = t100;

    // 0x141da48bd: shr r9, cl
    r9 = t101;

    // 0x141da48c4: xor r9, r11
    r9 = t102;

    // 0x141da48c7: imul r9, rdx
    r9 = t103;

    // 0x141da48cb: xor r9, rdi
    r9 = t104;

    // 0x141da48dd: sete dl
    rdx = t105;

    // 0x141da48e0: mov r8, rdx
    r8 = v4791;

    // 0x141da48ed: mov r11, qword ptr [rbp - 0x48]
    r11 = v2805;

    // 0x141da48f1: mov rdi, r11
    rdi = v4797;

    // 0x141da48fb: mov rcx, rdi
    rcx = v4808;

    // 0x141da4902: mov rdx, rdi
    rdx = v4808;

    // 0x141da490c: and r8d, ebx
    r8 = t106;

    // 0x141da490f: mov rbx, r8
    rbx = v4838;

    // 0x141da4927: mov r8, r11
    r8 = v4797;

    // 0x141da4931: mov rcx, r8
    rcx = v4880;

    // 0x141da4938: mov rsi, r8
    rsi = v4880;

    // 0x141da4963: mov r9, r11
    r9 = v4797;

    // 0x141da496d: mov rcx, r9
    rcx = v4947;

    // 0x141da4974: mov rdx, r9
    rdx = v4947;

    // 0x141da4992: mov r9, r11
    r9 = v4797;

    // 0x141da499c: mov rcx, r9
    rcx = v5005;

    // 0x141da49a3: mov r10, r9
    r10 = v5005;

    // 0x141da49d4: imul rax, rbx
    rax = t107;

    // 0x141da49db: mov rdi, r15
    rdi = v4255;

    // 0x141da49ef: sub r8, rax
    r8 = t108;

    // 0x141da49f2: imul r8, r9
    r8 = v5105;

    // 0x141da4a03: mov r15, rcx
    r15 = v5128;

    // 0x141da4a14: mov rdi, r11
    rdi = v4797;

    // 0x141da4a1e: mov rcx, rdi
    rcx = v5159;

    // 0x141da4a25: mov r9, rdi
    r9 = v5159;

    // 0x141da4a39: add r8, rax
    r8 = t109;

    // 0x141da4a3c: sub r9, r8
    r9 = t110;

    // 0x141da4a49: add r10, r9
    r10 = t111;

    // 0x141da4a5a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3556;

    // 0x141da4a5e: mov rsi, rdi
    rsi = v5238;

    // 0x141da4a68: mov rcx, rsi
    rcx = v5249;

    // 0x141da4a6f: mov rax, rsi
    rax = v5249;

    // 0x141da4a79: add r10, r8
    r10 = v5206;

    // 0x141da4a8d: mov rsi, rdi
    rsi = v5238;

    // 0x141da4a97: mov rcx, rsi
    rcx = v5308;

    // 0x141da4a9e: mov r8, rsi
    r8 = v5308;

    // 0x141da4abf: mov r15, rcx
    r15 = v5357;

    // 0x141da4ad0: mov rsi, rdi
    rsi = v5238;

    // 0x141da4ada: mov rcx, rsi
    rcx = v5388;

    // 0x141da4ae1: mov r8, rsi
    r8 = v5388;

    // 0x141da4b09: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3749;

    // 0x141da4b1a: sub rbx, r10
    rbx = t112;

    // 0x141da4b25: mov rcx, r15
    rcx = v5364;

    // 0x141da4b3b: mov r8, rdi
    r8 = v5238;

    // 0x141da4b3e: mov r12, rdi
    r12 = v5238;

    // 0x141da4b48: mov rcx, r8
    rcx = v5513;

    // 0x141da4b4f: mov r15, r8
    r15 = v5513;

    // 0x141da4b56: shr r15, cl
    r15 = v5528;

    // 0x141da4b93: mov rcx, r12
    rcx = v5602;

    // 0x141da4b9a: mov r15, r12
    r15 = v5602;

    // 0x141da4bae: sub r15, r10
    r15 = t113;

    // 0x141da4bb1: sub r15, rbx
    r15 = v5649;

    // 0x141da4bbe: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3115;

    // 0x141da4bc5: xor rdx, rax
    rdx = t114;

    // 0x141da4bc8: imul rdx, rax
    rdx = t115;

    // 0x141da4bcc: mov rcx, rdx
    rcx = v5676;

    // 0x141da4bcf: shr rcx, 0x3c
    rcx = t116;

    // 0x141da4bd3: mov r8, rdx
    r8 = v5676;

    // 0x141da4bd6: shr r8, 0x20
    r8 = t117;

    // 0x141da4bda: shr r8, cl
    r8 = t118;

    // 0x141da4be7: add rcx, r15
    rcx = t119;

    // 0x141da4bea: xor r8, rdx
    r8 = t120;

    // 0x141da4bed: imul r8, rax
    r8 = t121;

    // 0x141da4bf1: xor r8, qword ptr [rbp - 0x98]
    r8 = t122;

    // 0x141da4c00: add rax, r10
    rax = v5278;

    // 0x141da4c03: mov r15, r8
    r15 = v5726;

    // 0x141da4c06: sub r15, r10
    r15 = t123;

    // 0x141da4c09: sub r15, rbx
    r15 = v5749;

    // 0x141da4c0c: sub r15, rcx
    r15 = v5757;

    // 0x141da4c23: sub rcx, rax
    rcx = t124;

    // 0x141da4c2a: sub r15, rcx
    r15 = v5765;

    // 0x141da4c37: add rbx, r15
    rbx = t125;

    // 0x141da4c3a: add rax, qword ptr [rbp - 0x78]
    rax = t126;

    // 0x141da4c3e: add rax, rcx
    rax = v5816;

    // 0x141da4c4b: add rcx, rax
    rcx = t127;

    // 0x141da4c4e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3365;

    // 0x141da4c59: add rcx, rbx
    rcx = v5834;

    // 0x141da4c78: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2916;

    // 0x141da4c7c: or rdx, rax
    rdx = v5889;

    // 0x141da4c7f: mov rdi, rsi
    rdi = v5586;

    // 0x141da4c82: or rdi, r9
    rdi = v5476;

    // 0x141da4c8f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3489;

    // 0x141da4c96: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3450;

    // 0x141da4c9d: lea rax, [r9 + r13]
    rax = t128;

    // 0x141da4ca1: sub rax, r15
    rax = t129;

    // 0x141da4ca4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5128;

    // 0x141da4ca8: or rdx, rsi
    rdx = v5938;

    // 0x141da4cab: or rdx, rdi
    rdx = v5907;

    // 0x141da4cc0: imul rax, r13
    rax = t130;

    // 0x141da4cce: imul r12, r13
    r12 = t131;

    // 0x141da4cd2: add rax, r9
    rax = t132;

    // 0x141da4cd5: add r12, r9
    r12 = t133;

    // 0x141da4cd8: sub rax, r15
    rax = t134;

    // 0x141da4cdb: sub rax, rdx
    rax = v5997;

    // 0x141da4cde: sub r12, r15
    r12 = t135;

    // 0x141da4ce1: sub r12, rdx
    r12 = v6013;

    // 0x141da4ce7: add r15, rdx
    r15 = v6029;

    // 0x141da4cee: sub r12, rax
    r12 = v6021;

    // 0x141da4cf1: add r15, rax
    r15 = v6037;

    // 0x141da4d05: add r9, r12
    r9 = v6067;

    // 0x141da4d12: mov rax, qword ptr [rbp - 0xb8]
    rax = v3463;

    // 0x141da4d19: imul r15, rax
    r15 = t136;

    // 0x141da4d21: add r15, rax
    r15 = v6089;

    // 0x141da4d24: mov rax, r10
    rax = v5782;

    // 0x141da4d27: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3502;

    // 0x141da4d40: add r12, rdx
    r12 = v6109;

    // 0x141da4d4d: imul rcx, rdx
    rcx = t137;

    // 0x141da4d5f: add r13, rcx
    r13 = v6131;

    // 0x141da4d66: add r13, r12
    r13 = v6121;

    // 0x141da4d73: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3515;

    // 0x141da4d8c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4284;

    // 0x141da4d93: sub rdx, rbx
    rdx = v6163;

    // 0x141da4d96: mov rcx, rdx
    rcx = v6177;

    // 0x141da4d9e: add rbx, rcx
    rbx = v6187;

    // 0x141da4da1: sub r14, rbx
    r14 = v4218;

    // 0x141da4da4: imul r14, qword ptr [rbp - 0x18]
    r14 = v6199;

    // 0x141da4da9: add rcx, r14
    rcx = v6207;

    // 0x141da4daf: mov rcx, rdi
    rcx = v5907;

    // 0x141da4db2: or rcx, rsi
    rcx = v5938;

    // 0x141da4db9: sub r12, rbx
    r12 = v6165;

    // 0x141da4dbc: sub r12, rdx
    r12 = v6240;

    // 0x141da4dc2: sub rax, rbx
    rax = v6171;

    // 0x141da4dc5: sub rax, rdx
    rax = v6264;

    // 0x141da4dcb: add r14, rbx
    r14 = v6207;

    // 0x141da4dce: add r14, rdx
    r14 = v6288;

    // 0x141da4dd5: sub rax, r12
    rax = v6280;

    // 0x141da4dd8: add r14, r12
    r14 = v6296;

    // 0x141da4ddf: add r14, rax
    r14 = v6316;

    // 0x141da4de2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5562;

    // 0x141da4dea: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3517;

    // 0x141da4dee: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3556;

    // 0x141da4df2: sub rsi, rdi
    rsi = t138;

    // 0x141da4df5: mov rdx, r11
    rdx = v5842;

    // 0x141da4df8: or rdx, r10
    rdx = v5782;

    // 0x141da4dfe: mov rax, qword ptr [rbp - 0x28]
    rax = v5876;

    // 0x141da4e08: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x141da4e0f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5848;

    // 0x141da4e31: setne cl
    rcx = t139;

    // 0x141da4e34: or cl, bl
    rcx = t139;

    // 0x141da4e36: and cl, al
    rcx = t139;

    // 0x141da4e3b: or rcx, rdx
    rcx = v6459;

    // 0x141da4e3e: imul rcx, rsi
    rcx = v6349;

    // 0x141da4e42: add rcx, rdi
    rcx = t140;

    // 0x141da4e57: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3530;

    // 0x141da4e66: add rax, rcx
    rax = v6493;

    // 0x141da4e7b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3543;

    // 0x141da4e8a: add rax, rcx
    rax = v6524;

    // 0x141da4e95: mov rax, qword ptr [rbp - 0xe0]
    rax = v3422;

    // 0x141da4ebc: add rcx, rax
    rcx = v6572;

    // 0x141da4ebf: add rcx, r8
    rcx = t141;

    // 0x141da4ed0: add rax, qword ptr [rbp - 0x78]
    rax = v3437;

    // 0x141da4ee5: add rdx, rcx
    rdx = v6606;

    // 0x141da4efa: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4838;

    // 0x141da4efe: imul rax, rcx
    rax = t142;

    // 0x141da4f0c: imul rsi, rcx
    rsi = t143;

    // 0x141da4f1a: add rdx, rsi
    rdx = t144;

    // 0x141da4f1d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6653;

    // 0x141da4f22: sub rsi, rdx
    rsi = t145;

    // 0x141da4f2f: add r9, rsi
    r9 = t146;

    // 0x141da4f37: sub rsi, r9
    rsi = v6665;

    // 0x141da4f44: add rcx, rsi
    rcx = t147;

    // 0x141da4f4c: sub rsi, rcx
    rsi = v6687;

    // 0x141da4f59: add rdi, rsi
    rdi = t148;

    // 0x141da4f60: sub rsi, rdi
    rsi = v6709;

    // 0x141da4f6d: add r8, rsi
    r8 = t149;

    // 0x141da4f74: add rax, qword ptr [rbp - 0x70]
    rax = t150;

    // 0x141da4f78: add rax, rdx
    rax = t151;

    // 0x141da4f7b: add rax, r9
    rax = v6761;

    // 0x141da4f7e: add rax, rcx
    rax = v6769;

    // 0x141da4f81: add rax, rdi
    rax = v6777;

    // 0x141da4f84: add rax, r8
    rax = v6785;

    // 0x141da4f91: add rcx, rax
    rcx = t152;

    // 0x141da4f94: add rcx, qword ptr [rbp - 0x10]
    rcx = t153;

    // 0x141da4f9f: pop rbp
    rbp = v2057;

    // 0x1403edc43: mov rsp, r12
    rsp = v6384;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6079;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6099;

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
    r9 = v6153;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6328;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6472;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6503;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6534;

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
    rdx = v6553;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403edc53: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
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
    *(uint8_t*)0x7fff001fee77 = t161;
    *(uint8_t*)0x7fff001fee76 = t162;
    *(uint8_t*)0x7fff001fee75 = t163;
    *(uint8_t*)0x7fff001fee74 = t164;
    *(uint8_t*)0x7fff001fee73 = t165;
    *(uint8_t*)0x7fff001fee72 = t166;
    *(uint8_t*)0x7fff001fee71 = t167;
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
    *(uint8_t*)0x7fff001fee97 = t168;
    *(uint8_t*)0x7fff001fee96 = t169;
    *(uint8_t*)0x7fff001fee95 = t170;
    *(uint8_t*)0x7fff001fee94 = t171;
    *(uint8_t*)0x7fff001fee93 = t172;
    *(uint8_t*)0x7fff001fee92 = t173;
    *(uint8_t*)0x7fff001fee91 = t174;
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
    *(uint8_t*)0x7fff001feecf = t175;
    *(uint8_t*)0x7fff001feece = t176;
    *(uint8_t*)0x7fff001feecd = t177;
    *(uint8_t*)0x7fff001feecc = t178;
    *(uint8_t*)0x7fff001feecb = t179;
    *(uint8_t*)0x7fff001feeca = t180;
    *(uint8_t*)0x7fff001feec9 = t181;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001fef2f = t189;
    *(uint8_t*)0x7fff001fef2e = t190;
    *(uint8_t*)0x7fff001fef2d = t191;
    *(uint8_t*)0x7fff001fef2c = t192;
    *(uint8_t*)0x7fff001fef2b = t193;
    *(uint8_t*)0x7fff001fef2a = t194;
    *(uint8_t*)0x7fff001fef29 = t195;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t196;
    *(uint8_t*)0x7fff001fef3e = t197;
    *(uint8_t*)0x7fff001fef3d = t198;
    *(uint8_t*)0x7fff001fef3c = t199;
    *(uint8_t*)0x7fff001fef3b = t200;
    *(uint8_t*)0x7fff001fef3a = t201;
    *(uint8_t*)0x7fff001fef39 = t202;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t203;
    *(uint8_t*)0x7fff001fef46 = t204;
    *(uint8_t*)0x7fff001fef45 = t205;
    *(uint8_t*)0x7fff001fef44 = t206;
    *(uint8_t*)0x7fff001fef43 = t207;
    *(uint8_t*)0x7fff001fef42 = t208;
    *(uint8_t*)0x7fff001fef41 = t209;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t217;
    *(uint8_t*)0x7fff001fef96 = t218;
    *(uint8_t*)0x7fff001fef95 = t219;
    *(uint8_t*)0x7fff001fef94 = t220;
    *(uint8_t*)0x7fff001fef93 = t221;
    *(uint8_t*)0x7fff001fef92 = t222;
    *(uint8_t*)0x7fff001fef91 = t223;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t224;
    *(uint8_t*)0x7fff001fef9e = t225;
    *(uint8_t*)0x7fff001fef9d = t226;
    *(uint8_t*)0x7fff001fef9c = t227;
    *(uint8_t*)0x7fff001fef9b = t228;
    *(uint8_t*)0x7fff001fef9a = t229;
    *(uint8_t*)0x7fff001fef99 = t230;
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
    *(uint8_t*)0x7fff001fefb7 = t231;
    *(uint8_t*)0x7fff001fefb6 = t232;
    *(uint8_t*)0x7fff001fefb5 = t233;
    *(uint8_t*)0x7fff001fefb4 = t234;
    *(uint8_t*)0x7fff001fefb3 = t235;
    *(uint8_t*)0x7fff001fefb2 = t236;
    *(uint8_t*)0x7fff001fefb1 = t237;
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

    // 0x14049064d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b94dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b94ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401b94ff: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xbd;
    *(uint8_t*)0x7fff001fefe6 = 0x8;
    *(uint8_t*)0x7fff001fefe5 = 0x4e;
    *(uint8_t*)0x7fff001fefe4 = 0xc5;
    *(uint8_t*)0x7fff001fefe3 = 0xd5;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0x3f;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141da428d: push rbp
    *(uint8_t*)0x7fff001fee37 = t210;
    *(uint8_t*)0x7fff001fee36 = t211;
    *(uint8_t*)0x7fff001fee35 = t212;
    *(uint8_t*)0x7fff001fee34 = t213;
    *(uint8_t*)0x7fff001fee33 = t214;
    *(uint8_t*)0x7fff001fee32 = t215;
    *(uint8_t*)0x7fff001fee31 = t216;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141da429d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141da42bc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x40;

    // 0x141da42ca: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2861;

    // 0x141da42d5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x141da42e5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6fb12c0a50facc7d;

    // 0x141da42eb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2916;

    // 0x141da42fb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6fb12c0a50facc7e;

    // 0x141da4301: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2946;

    // 0x141da4325: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2986;

    // 0x141da4331: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x98;

    // 0x141da433e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc83d2d2be5963cd1;

    // 0x141da4350: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc83d2d2be5963cd2;

    // 0x141da4362: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141da43e6: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t238;
    *(uint8_t*)0x7fff001feda6 = t239;
    *(uint8_t*)0x7fff001feda5 = t240;
    *(uint8_t*)0x7fff001feda4 = t241;
    *(uint8_t*)0x7fff001feda3 = t242;
    *(uint8_t*)0x7fff001feda2 = t243;
    *(uint8_t*)0x7fff001feda1 = t244;
    *(uint64_t*)0x7fff001feda0 = v3115;

    // 0x141da4412: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t245;
    *(uint8_t*)0x7fff001fed9e = t246;
    *(uint8_t*)0x7fff001fed9d = t247;
    *(uint8_t*)0x7fff001fed9c = t248;
    *(uint8_t*)0x7fff001fed9b = t249;
    *(uint8_t*)0x7fff001fed9a = t250;
    *(uint8_t*)0x7fff001fed99 = t251;
    *(uint64_t*)0x7fff001fed98 = v3171;

    // 0x141da4468: cmp r8, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x141da4479: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3365;

    // 0x141da44b0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t253;
    *(uint8_t*)0x7fff001fed56 = t254;
    *(uint8_t*)0x7fff001fed55 = t255;
    *(uint8_t*)0x7fff001fed54 = t256;
    *(uint8_t*)0x7fff001fed53 = t257;
    *(uint8_t*)0x7fff001fed52 = t258;
    *(uint8_t*)0x7fff001fed51 = t259;
    *(uint64_t*)0x7fff001fed50 = v3422;

    // 0x141da44bb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xc1;
    *(uint8_t*)0x7fff001fedbe = 0x4;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x9d;
    *(uint8_t*)0x7fff001fedbb = 0x90;
    *(uint8_t*)0x7fff001fedba = 0x6d;
    *(uint8_t*)0x7fff001fedb9 = 0x91;
    *(uint64_t*)0x7fff001fedb8 = v3437;

    // 0x141da44c4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t260;
    *(uint8_t*)0x7fff001fed8e = t261;
    *(uint8_t*)0x7fff001fed8d = t262;
    *(uint8_t*)0x7fff001fed8c = t263;
    *(uint8_t*)0x7fff001fed8b = t264;
    *(uint8_t*)0x7fff001fed8a = t265;
    *(uint8_t*)0x7fff001fed89 = t266;
    *(uint64_t*)0x7fff001fed88 = v3450;

    // 0x141da44d0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t267;
    *(uint8_t*)0x7fff001fed7e = t268;
    *(uint8_t*)0x7fff001fed7d = t269;
    *(uint8_t*)0x7fff001fed7c = t270;
    *(uint8_t*)0x7fff001fed7b = t271;
    *(uint8_t*)0x7fff001fed7a = t272;
    *(uint8_t*)0x7fff001fed79 = t273;
    *(uint64_t*)0x7fff001fed78 = v3463;

    // 0x141da44df: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t274;
    *(uint8_t*)0x7fff001fee06 = t275;
    *(uint8_t*)0x7fff001fee05 = t276;
    *(uint8_t*)0x7fff001fee04 = t277;
    *(uint8_t*)0x7fff001fee03 = t278;
    *(uint8_t*)0x7fff001fee02 = t279;
    *(uint8_t*)0x7fff001fee01 = t280;
    *(uint64_t*)0x7fff001fee00 = v3476;

    // 0x141da44eb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3489;

    // 0x141da44f7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t281;
    *(uint8_t*)0x7fff001fed76 = t282;
    *(uint8_t*)0x7fff001fed75 = t283;
    *(uint8_t*)0x7fff001fed74 = t284;
    *(uint8_t*)0x7fff001fed73 = t285;
    *(uint8_t*)0x7fff001fed72 = t286;
    *(uint8_t*)0x7fff001fed71 = t287;
    *(uint64_t*)0x7fff001fed70 = v3502;

    // 0x141da450e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t288;
    *(uint8_t*)0x7fff001fedce = t289;
    *(uint8_t*)0x7fff001fedcd = t290;
    *(uint8_t*)0x7fff001fedcc = t291;
    *(uint8_t*)0x7fff001fedcb = t292;
    *(uint8_t*)0x7fff001fedca = t293;
    *(uint8_t*)0x7fff001fedc9 = t294;
    *(uint64_t*)0x7fff001fedc8 = v3517;

    // 0x141da451a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3530;

    // 0x141da4529: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3543;

    // 0x141da4538: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x65;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0x90;
    *(uint8_t*)0x7fff001fedd3 = 0xf2;
    *(uint8_t*)0x7fff001fedd2 = 0xcd;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v3556;

    // 0x141da4562: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t295;
    *(uint8_t*)0x7fff001fedfe = t296;
    *(uint8_t*)0x7fff001fedfd = t297;
    *(uint8_t*)0x7fff001fedfc = t298;
    *(uint8_t*)0x7fff001fedfb = t299;
    *(uint8_t*)0x7fff001fedfa = t300;
    *(uint8_t*)0x7fff001fedf9 = t301;
    *(uint64_t*)0x7fff001fedf8 = v3595;

    // 0x141da4572: add ecx, r10d
    *(bytes<0>*)<sym> = t302;

    // 0x141da4578: cmp rdx, rsi
    *(bytes<0>*)<sym> = t303;

    // 0x141da4582: cmp rdi, 0x10
    *(bytes<0>*)<sym> = t304;

    // 0x141da4586: adc r11d, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x141da45b3: cmp r14, rax
    *(bytes<0>*)<sym> = 0xef4a68b044c4e4b5;

    // 0x141da45b6: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141da45c6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xef4a68b044c4e4b6;

    // 0x141da45cf: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3749;

    // 0x141da45ff: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3515;

    // 0x141da461f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141da469c: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141da46a1: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x33630be7;

    // 0x141da46d4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141da46e5: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x24518626;

    // 0x141da473a: mov qword ptr [r9 + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v4261;

    // 0x141da474a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4284;

    // 0x141da477a: add edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t302;

    // 0x141da477f: cmp rax, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x141da4786: cmp rdx, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x141da4789: adc esi, edi
    *(bytes<0>*)<sym> = t308;

    // 0x141da48c0: mov byte ptr [r10 + rsi], r8b
    *(uint8_t*)0x7fff001fedb0 = 0xfb;

    // 0x141da48da: cmp r9, rcx
    *(bytes<0>*)<sym> = t309;

    // 0x141da490c: and r8d, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x141da4912: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t311;
    *(uint8_t*)0x7fff001fee06 = t312;
    *(uint8_t*)0x7fff001fee05 = t313;
    *(uint8_t*)0x7fff001fee04 = t314;
    *(uint8_t*)0x7fff001fee03 = t315;
    *(uint8_t*)0x7fff001fee02 = t316;
    *(uint8_t*)0x7fff001fee01 = t317;
    *(uint64_t*)0x7fff001fee00 = v4838;

    // 0x141da49e1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5085;

    // 0x141da4a06: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5128;

    // 0x141da4ac2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xde;
    *(uint8_t*)0x7fff001fedfe = 0xf2;
    *(uint8_t*)0x7fff001fedfd = 0xac;
    *(uint8_t*)0x7fff001fedfc = 0x70;
    *(uint8_t*)0x7fff001fedfb = 0x7;
    *(uint8_t*)0x7fff001fedfa = 0xde;
    *(uint8_t*)0x7fff001fedf9 = 0xc7;
    *(uint64_t*)0x7fff001fedf8 = v5357;

    // 0x141da4b02: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xf8;
    *(uint8_t*)0x7fff001fedee = 0x28;
    *(uint8_t*)0x7fff001feded = 0xc9;
    *(uint8_t*)0x7fff001fedec = 0xa2;
    *(uint8_t*)0x7fff001fedeb = 0xe1;
    *(uint8_t*)0x7fff001fedea = 0x79;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v5437;

    // 0x141da4b70: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xd5;
    *(uint8_t*)0x7fff001fedf6 = 0x68;
    *(uint8_t*)0x7fff001fedf5 = 0x66;
    *(uint8_t*)0x7fff001fedf4 = 0xbb;
    *(uint8_t*)0x7fff001fedf3 = 0x42;
    *(uint8_t*)0x7fff001fedf2 = 0x60;
    *(uint8_t*)0x7fff001fedf1 = 0x80;
    *(uint64_t*)0x7fff001fedf0 = v5562;

    // 0x141da4c5c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
    *(uint64_t*)0x7fff001fee20 = v5848;

    // 0x141da4c71: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5876;

    // 0x141da4cae: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5907;

    // 0x141da4e13: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v6386;

    // 0x141da4e17: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xbb;
    *(uint64_t*)0x7fff001fee48 = v6079;

    // 0x141da4e1c: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v6099;

    // 0x141da4e21: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v6153;

    // 0x141da4e29: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xb9;
    *(uint8_t*)0x7fff001fef36 = 0x14;
    *(uint8_t*)0x7fff001fef35 = 0x61;
    *(uint8_t*)0x7fff001fef34 = 0x89;
    *(uint8_t*)0x7fff001fef33 = 0xb3;
    *(uint8_t*)0x7fff001fef32 = 0x63;
    *(uint8_t*)0x7fff001fef31 = 0xb;
    *(uint64_t*)0x7fff001fef30 = v6328;

    // 0x141da4e45: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
    *(uint64_t*)0x7fff001fef40 = v6472;

    // 0x141da4e69: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6503;

    // 0x141da4e8d: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6534;

    // 0x141da4e9c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
    *(uint64_t*)0x7fff001fefb0 = v6553;

    // 0x141da4ee8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfc;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0x7a;
    *(uint8_t*)0x7fff001fefdb = 0xd3;
    *(uint8_t*)0x7fff001fefda = 0x6;
    *(uint8_t*)0x7fff001fefd9 = 0x98;
    *(uint64_t*)0x7fff001fefd8 = v6618;

    // 0x1403edc46: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x1403edc4b;

    // 0x1403edc53: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x1403edc57;

    // 0xb9146189b3632441: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = 0x82;
```
