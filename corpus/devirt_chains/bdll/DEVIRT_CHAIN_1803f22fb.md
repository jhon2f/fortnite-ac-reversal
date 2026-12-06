# Devirtualized pseudocode — chain bdll_1803f22fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f22fb` |
| seed | `0xb01222914bb8b2e8` |
| insns_emulated | `3589` |
| expected_insns | `880` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x79466efd95940994` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 852 |
| raw mem_writes | 6461 |
| stmts after lifting | 2161 |
| constant-only writes before fold | 1362 |
| constant-only writes after fold  | 1362 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001fefd0
   rdx = 0x8ec14c497d38fde1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x79466efd95940996
```

## CSE common sub-expressions

```
    t1 = (v3374 - v3119)
    t2 = (v3386 - v3367)
    t3 = (v3396 + v3388)
    t4 = (v3367 + v3376)
    t5 = (v3410 + v3406)
    t6 = (v3378 - v3443)
    t7 = (v3458 + v3450)
    t8 = (v3443 + v3376)
    t9 = (v3472 + v3468)
   t10 = (v3173 + v3533)
   t11 = (v3175 + v3533)
   t12 = (v4344 ^ v4340)
   t13 = (v4346 * v4340)
   t14 = (v4357 >> 0x3c)
   t15 = (v4366 >> 0x20)
   t16 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t17 = (v4375 ^ v4353)
   t18 = (v4391 ^ v4389)
   t19 = (v4393 * v4389)
   t20 = (v4404 >> 0x3c)
   t21 = (v4413 >> 0x20)
   t22 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t23 = (v4382 * v4340)
   t24 = (v4422 ^ v4400)
   t25 = (v4433 * v4389)
   t26 = (v4429 ^ v4440)
   t27 = (v4453 ^ v4451)
   t28 = (v4455 * v4451)
   t29 = (v4466 >> 0x3c)
   t30 = (v4475 >> 0x20)
   t31 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t32 = (v4491 ^ v4444)
   t33 = (v4484 ^ v4462)
   t34 = (v4500 * v4451)
   t35 = (v4507 ^ v4440)
   t36 = (v4518 ^ v4511)
   t37 = (v4520 | v4493)
   t38 = (v4536 ^ v4534)
   t39 = (v4538 * v4534)
   t40 = (v4549 >> 0x3c)
   t41 = (v4558 >> 0x20)
   t42 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t43 = (v4567 ^ v4545)
   t44 = (v4574 * v4534)
   t45 = (v4581 ^ v4440)
   t46 = (v4592 ^ v4585)
   t47 = (v4594 | v4527)
   t48 = concat(0x0, ((v4653 == 1) ? 0x1 : 0x0))
   t49 = (v4681 ^ v4679)
   t50 = (v4683 * v4679)
   t51 = (v4694 >> 0x3c)
   t52 = (v4703 >> 0x20)
   t53 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t54 = (v4712 ^ v4690)
   t55 = (v4719 * v4679)
   t56 = (v4726 ^ v4440)
   t57 = (v4766 + v4758)
   t58 = concat(extract<63:8>(v4730), 0x0)
   t59 = (v5284 ^ v5280)
   t60 = (v5286 * v5280)
   t61 = (v5297 >> 0x3c)
   t62 = (v5306 >> 0x20)
   t63 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t64 = (v5315 ^ v5293)
   t65 = (v5331 ^ v5329)
   t66 = (v5333 * v5329)
   t67 = (v5344 >> 0x3c)
   t68 = (v5353 >> 0x20)
   t69 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t70 = (v5322 * v5280)
   t71 = (v5362 ^ v5340)
   t72 = (v5373 * v5329)
   t73 = (v5369 ^ v5380)
   t74 = concat(0x36118d91a85d30, ((v5471 == 1) ? 0x1 : 0x0))
   t75 = (v5498 ^ v5496)
   t76 = (v5500 * v5496)
   t77 = (v5511 >> 0x3c)
   t78 = (v5520 >> 0x20)
   t79 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t80 = (v5529 ^ v5507)
   t81 = (v5553 * v5496)
   t82 = (v5560 ^ v5380)
   t83 = concat(0x0, ((v5586 == 1) ? 0x1 : 0x0))
   t84 = (v5603 ^ v5601)
   t85 = (v5605 * v5601)
   t86 = (v5616 >> 0x3c)
   t87 = (v5625 >> 0x20)
   t88 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t89 = (v5634 ^ v5612)
   t90 = (v5658 * v5601)
   t91 = concat(0x36118d91a85d30, (((v5471 == 1) ? 0x1 : 0x0) & ((v5586 == 1) ? 0x1 : 0x0)))
   t92 = (v5665 ^ v5380)
   t93 = concat(0x0, ((v5705 == 1) ? 0x1 : 0x0))
   t94 = (v5282 ^ v5709)
   t95 = (v5711 * v5709)
   t96 = (v5722 >> 0x3c)
   t97 = (v5731 >> 0x20)
   t98 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t99 = (v5740 ^ v5718)
  t100 = (v5747 * v5709)
  t101 = (v5754 ^ v5380)
  t102 = (v5797 + v5789)
  t103 = (v5902 - v5888)
  t104 = (v5966 + v5888)
  t105 = (v6472 - v6474)
  t106 = (v6465 - v6474)
  t107 = (v6626 - v6628)
  t108 = (v6638 + v6628)
  t109 = concat(0x0, (((v5705 == 1) ? 0x1 : 0x0) & ((v5471 == 1) ? 0x1 : 0x0)))
  t110 = (v6968 + v4730)
  t111 = (v7215 * v7337)
  t112 = (v7343 >> 0x20)
  t113 = (v7352 >> 0x3c)
  t114 = (v7345 >> (zext<64>(extract<7:0>(v7354)) & 0x3f))
  t115 = (v7361 ^ v7339)
  t116 = (v7368 * v7337)
  t117 = (v7375 ^ v7333)
  t118 = (v7386 * v7379)
  t119 = (v7392 ^ v7333)
  t120 = (v7394 ^ v7388)
  t121 = (v7408 * v7379)
  t122 = (v7414 - v7410)
  t123 = extract<63:56>(v2059)
  t124 = extract<55:48>(v2059)
  t125 = extract<47:40>(v2059)
  t126 = extract<39:32>(v2059)
  t127 = extract<31:24>(v2059)
  t128 = extract<23:16>(v2059)
  t129 = extract<15:8>(v2059)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2056)
  t138 = extract<55:48>(v2056)
  t139 = extract<47:40>(v2056)
  t140 = extract<39:32>(v2056)
  t141 = extract<31:24>(v2056)
  t142 = extract<23:16>(v2056)
  t143 = extract<15:8>(v2056)
  t144 = extract<63:56>(v2048)
  t145 = extract<55:48>(v2048)
  t146 = extract<47:40>(v2048)
  t147 = extract<39:32>(v2048)
  t148 = extract<31:24>(v2048)
  t149 = extract<23:16>(v2048)
  t150 = extract<15:8>(v2048)
  t151 = extract<63:56>(v2049)
  t152 = extract<55:48>(v2049)
  t153 = extract<47:40>(v2049)
  t154 = extract<39:32>(v2049)
  t155 = extract<31:24>(v2049)
  t156 = extract<23:16>(v2049)
  t157 = extract<15:8>(v2049)
  t158 = extract<63:56>(v2055)
  t159 = extract<55:48>(v2055)
  t160 = extract<47:40>(v2055)
  t161 = extract<39:32>(v2055)
  t162 = extract<31:24>(v2055)
  t163 = extract<23:16>(v2055)
  t164 = extract<15:8>(v2055)
  t165 = extract<63:56>(v2054)
  t166 = extract<55:48>(v2054)
  t167 = extract<47:40>(v2054)
  t168 = extract<39:32>(v2054)
  t169 = extract<31:24>(v2054)
  t170 = extract<23:16>(v2054)
  t171 = extract<15:8>(v2054)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2247)
  t180 = extract<55:48>(v2247)
  t181 = extract<47:40>(v2247)
  t182 = extract<39:32>(v2247)
  t183 = extract<31:24>(v2247)
  t184 = extract<23:16>(v2247)
  t185 = extract<15:8>(v2247)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2053)
  t194 = extract<55:48>(v2053)
  t195 = extract<47:40>(v2053)
  t196 = extract<39:32>(v2053)
  t197 = extract<31:24>(v2053)
  t198 = extract<23:16>(v2053)
  t199 = extract<15:8>(v2053)
  t200 = extract<63:56>(v2057)
  t201 = extract<55:48>(v2057)
  t202 = extract<47:40>(v2057)
  t203 = extract<39:32>(v2057)
  t204 = extract<31:24>(v2057)
  t205 = extract<23:16>(v2057)
  t206 = extract<15:8>(v2057)
  t207 = extract<63:56>(v3054)
  t208 = extract<55:48>(v3054)
  t209 = extract<47:40>(v3054)
  t210 = extract<39:32>(v3054)
  t211 = extract<31:24>(v3054)
  t212 = extract<23:16>(v3054)
  t213 = extract<15:8>(v3054)
  t214 = extract<63:56>(v3080)
  t215 = extract<55:48>(v3080)
  t216 = extract<47:40>(v3080)
  t217 = extract<39:32>(v3080)
  t218 = extract<31:24>(v3080)
  t219 = extract<23:16>(v3080)
  t220 = extract<15:8>(v3080)
  t221 = extract<63:56>(v3093)
  t222 = extract<55:48>(v3093)
  t223 = extract<47:40>(v3093)
  t224 = extract<39:32>(v3093)
  t225 = extract<31:24>(v3093)
  t226 = extract<23:16>(v3093)
  t227 = extract<15:8>(v3093)
  t228 = extract<63:56>(v3106)
  t229 = extract<55:48>(v3106)
  t230 = extract<47:40>(v3106)
  t231 = extract<39:32>(v3106)
  t232 = extract<31:24>(v3106)
  t233 = extract<23:16>(v3106)
  t234 = extract<15:8>(v3106)
  t235 = extract<63:56>(v3376)
  t236 = extract<55:48>(v3376)
  t237 = extract<47:40>(v3376)
  t238 = extract<39:32>(v3376)
  t239 = extract<31:24>(v3376)
  t240 = extract<23:16>(v3376)
  t241 = extract<15:8>(v3376)
  t242 = extract<63:56>(v3552)
  t243 = extract<55:48>(v3552)
  t244 = extract<47:40>(v3552)
  t245 = extract<39:32>(v3552)
  t246 = extract<31:24>(v3552)
  t247 = extract<23:16>(v3552)
  t248 = extract<15:8>(v3552)
  t249 = extract<63:56>(v3571)
  t250 = extract<55:48>(v3571)
  t251 = extract<47:40>(v3571)
  t252 = extract<39:32>(v3571)
  t253 = extract<31:24>(v3571)
  t254 = extract<23:16>(v3571)
  t255 = extract<15:8>(v3571)
  t256 = extract<63:56>(v4730)
  t257 = extract<55:48>(v4730)
  t258 = extract<47:40>(v4730)
  t259 = extract<39:32>(v4730)
  t260 = extract<31:24>(v4730)
  t261 = extract<23:16>(v4730)
  t262 = extract<15:8>(v4730)
  t263 = (v5456 - v5463)
  t264 = (v5564 - v5571)
  t265 = (v5683 - v5690)
  t266 = extract<63:56>(v5970)
  t267 = extract<55:48>(v5970)
  t268 = extract<47:40>(v5970)
  t269 = extract<39:32>(v5970)
  t270 = extract<31:24>(v5970)
  t271 = extract<23:16>(v5970)
  t272 = extract<15:8>(v5970)
  t273 = extract<63:56>(v6312)
  t274 = extract<55:48>(v6312)
  t275 = extract<47:40>(v6312)
  t276 = extract<39:32>(v6312)
  t277 = extract<31:24>(v6312)
  t278 = extract<23:16>(v6312)
  t279 = extract<15:8>(v6312)
  t280 = extract<63:56>(v6546)
  t281 = extract<55:48>(v6546)
  t282 = extract<47:40>(v6546)
  t283 = extract<39:32>(v6546)
  t284 = extract<31:24>(v6546)
  t285 = extract<23:16>(v6546)
  t286 = extract<15:8>(v6546)
  t287 = extract<63:56>(v6642)
  t288 = extract<55:48>(v6642)
  t289 = extract<47:40>(v6642)
  t290 = extract<39:32>(v6642)
  t291 = extract<31:24>(v6642)
  t292 = extract<23:16>(v6642)
  t293 = extract<15:8>(v6642)
  t294 = extract<63:56>(v7225)
  t295 = extract<55:48>(v7225)
  t296 = extract<47:40>(v7225)
  t297 = extract<39:32>(v7225)
  t298 = extract<31:24>(v7225)
  t299 = extract<23:16>(v7225)
  t300 = extract<15:8>(v7225)
  t301 = extract<63:56>(v7241)
  t302 = extract<55:48>(v7241)
  t303 = extract<47:40>(v7241)
  t304 = extract<39:32>(v7241)
  t305 = extract<31:24>(v7241)
  t306 = extract<23:16>(v7241)
  t307 = extract<15:8>(v7241)
  t308 = extract<63:56>(v7199)
  t309 = extract<55:48>(v7199)
  t310 = extract<47:40>(v7199)
  t311 = extract<39:32>(v7199)
  t312 = extract<31:24>(v7199)
  t313 = extract<23:16>(v7199)
  t314 = extract<15:8>(v7199)
  t315 = extract<63:56>(v7233)
  t316 = extract<55:48>(v7233)
  t317 = extract<47:40>(v7233)
  t318 = extract<39:32>(v7233)
  t319 = extract<31:24>(v7233)
  t320 = extract<23:16>(v7233)
  t321 = extract<15:8>(v7233)
  t322 = extract<7:0>(v7410)
  t323 = (0x2 * extract<7:0>(v7410))
  t324 = (0x3 * extract<7:0>(v7410))
  t325 = (0x4 * extract<7:0>(v7410))
  t326 = (0x5 * extract<7:0>(v7410))
  t327 = (0x6 * extract<7:0>(v7410))
  t328 = (0x7 * extract<7:0>(v7410))
  t329 = (0x8 * extract<7:0>(v7410))
  t330 = (0x9 * extract<7:0>(v7410))
  t331 = (0xa * extract<7:0>(v7410))
  t332 = (0xb * extract<7:0>(v7410))
  t333 = (0xc * extract<7:0>(v7410))
  t334 = (0xd * extract<7:0>(v7410))
  t335 = (0xe * extract<7:0>(v7410))
  t336 = (0xf * extract<7:0>(v7410))
  t337 = (0x10 * extract<7:0>(v7410))
  t338 = (0x11 * extract<7:0>(v7410))
  t339 = (0x12 * extract<7:0>(v7410))
  t340 = (0x13 * extract<7:0>(v7410))
  t341 = (0x14 * extract<7:0>(v7410))
  t342 = (0x15 * extract<7:0>(v7410))
  t343 = (0x16 * extract<7:0>(v7410))
  t344 = (0x17 * extract<7:0>(v7410))
  t345 = (0x18 * extract<7:0>(v7410))
  t346 = (0x19 * extract<7:0>(v7410))
  t347 = (0x1a * extract<7:0>(v7410))
  t348 = (0x1b * extract<7:0>(v7410))
  t349 = (0x1c * extract<7:0>(v7410))
  t350 = (0x1d * extract<7:0>(v7410))
  t351 = (0x1e * extract<7:0>(v7410))
  t352 = (0x1f * extract<7:0>(v7410))
  t353 = (0x20 * extract<7:0>(v7410))
  t354 = (0x21 * extract<7:0>(v7410))
  t355 = (0x22 * extract<7:0>(v7410))
  t356 = (0x23 * extract<7:0>(v7410))
  t357 = (0x24 * extract<7:0>(v7410))
  t358 = (0x25 * extract<7:0>(v7410))
  t359 = (0x26 * extract<7:0>(v7410))
  t360 = (0x27 * extract<7:0>(v7410))
  t361 = (0x28 * extract<7:0>(v7410))
  t362 = (0x29 * extract<7:0>(v7410))
  t363 = (0x2a * extract<7:0>(v7410))
  t364 = (0x2b * extract<7:0>(v7410))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810975f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180969bd3: mov rbp, rsp
    rbp = v2783;

    // 0x180969bdd: mov r13, r12
    r13 = v2673;

    // 0x180969be0: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180969c1b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180969c4b: mov r8, r12
    r8 = v2901;

    // 0x180969c51: mov rdi, r8
    rdi = v2905;

    // 0x180969c64: imul rax, rsi
    rax = v2925;

    // 0x180969c78: mov r10, rdi
    r10 = v2947;

    // 0x180969cc2: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x180969ccd: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x180969cd5: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2234;

    // 0x180969ce0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x180969cee: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180969cfc: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x180969d0a: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2247;

    // 0x180969d11: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x180969d46: mov r11, qword ptr [r13 + 0x78]
    r11 = v2048;

    // 0x180969d4a: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x180969d51: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x180969d6b: mov rdx, r8
    rdx = v2905;

    // 0x180969d7e: imul rdi, rsi
    rdi = v3219;

    // 0x180969dbd: mov rdx, r8
    rdx = v2905;

    // 0x180969de4: imul rdi, rsi
    rdi = v3300;

    // 0x180969e05: mov rdx, r12
    rdx = v2901;

    // 0x180969e08: mov r10, r9
    r10 = v3119;

    // 0x180969e0b: sub rdx, r9
    rdx = t1;

    // 0x180969e0e: mov rdi, rdx
    rdi = v3378;

    // 0x180969e11: sub rdi, rax
    rdi = t2;

    // 0x180969e1e: add r9, rdi
    r9 = t3;

    // 0x180969e21: imul r9, rsi
    r9 = v3398;

    // 0x180969e25: add rax, r10
    rax = t4;

    // 0x180969e2c: add rax, r9
    rax = t5;

    // 0x180969e4a: sub rdx, rax
    rdx = t6;

    // 0x180969e57: add rdi, rdx
    rdi = t7;

    // 0x180969e5a: imul rdi, rsi
    rdi = v3460;

    // 0x180969e5e: add rax, r10
    rax = t8;

    // 0x180969e61: add rax, rdi
    rax = t9;

    // 0x180969ea3: add r11, rdx
    r11 = t10;

    // 0x180969ead: add rbx, rdx
    rbx = t11;

    // 0x180969ec1: mov rax, r12
    rax = v2901;

    // 0x180969ecb: imul rax, rsi
    rax = v3622;

    // 0x180969ee1: mov r9, rax
    r9 = v3634;

    // 0x180969f20: mov rdi, rcx
    rdi = v3752;

    // 0x180969f34: mov rax, r8
    rax = v2905;

    // 0x180969f47: imul rdx, rsi
    rdx = v3793;

    // 0x180969f78: imul r12, rsi
    r12 = v3859;

    // 0x180969f80: imul rax, rsi
    rax = v3851;

    // 0x180969f98: mov r9, qword ptr [rbp - 0x68]
    r9 = v3121;

    // 0x180969f9c: mov rsi, r9
    rsi = v3915;

    // 0x180969f9f: xor rsi, rdx
    rsi = v3913;

    // 0x180969fa6: mov rcx, rsi
    rcx = v3926;

    // 0x180969fad: mov rax, rsi
    rax = v3926;

    // 0x180969fc1: mov r8, r9
    r8 = v3915;

    // 0x180969fc4: mov r10, r9
    r10 = v3915;

    // 0x180969fc7: xor r8, rdi
    r8 = v3955;

    // 0x180969fce: mov rcx, r8
    rcx = v3968;

    // 0x180969fd5: mov r9, r8
    r9 = v3968;

    // 0x18096a007: mov rdi, r10
    rdi = v3959;

    // 0x18096a00a: xor rdi, rdx
    rdi = v4036;

    // 0x18096a011: mov rcx, rdi
    rcx = v4047;

    // 0x18096a018: mov r8, rdi
    r8 = v4047;

    // 0x18096a01f: shr r8, cl
    r8 = v4062;

    // 0x18096a043: mov r8, r10
    r8 = v3959;

    // 0x18096a046: xor r8, rdx
    r8 = v4103;

    // 0x18096a04d: mov rcx, r8
    rcx = v4114;

    // 0x18096a054: mov r9, r8
    r9 = v4114;

    // 0x18096a05b: shr r9, cl
    r9 = v4129;

    // 0x18096a0ac: mov r8, r10
    r8 = v3959;

    // 0x18096a0af: xor r8, rdi
    r8 = v4227;

    // 0x18096a0b6: mov rcx, r8
    rcx = v4238;

    // 0x18096a0bd: mov r9, r8
    r9 = v4238;

    // 0x18096a10c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3054;

    // 0x18096a110: mov rdx, r11
    rdx = v4342;

    // 0x18096a113: xor rdx, r8
    rdx = t12;

    // 0x18096a116: imul rdx, r8
    rdx = t13;

    // 0x18096a11a: mov rcx, rdx
    rcx = v4353;

    // 0x18096a11d: shr rcx, 0x3c
    rcx = t14;

    // 0x18096a121: mov rdi, rdx
    rdi = v4353;

    // 0x18096a124: shr rdi, 0x20
    rdi = t15;

    // 0x18096a128: shr rdi, cl
    rdi = t16;

    // 0x18096a12b: xor rdi, rdx
    rdi = t17;

    // 0x18096a138: mov r10, r11
    r10 = v4342;

    // 0x18096a13b: xor r10, r9
    r10 = t18;

    // 0x18096a13e: imul r10, r9
    r10 = t19;

    // 0x18096a142: mov rcx, r10
    rcx = v4400;

    // 0x18096a145: shr rcx, 0x3c
    rcx = t20;

    // 0x18096a149: mov rdx, r10
    rdx = v4400;

    // 0x18096a14c: shr rdx, 0x20
    rdx = t21;

    // 0x18096a150: shr rdx, cl
    rdx = t22;

    // 0x18096a153: imul rdi, r8
    rdi = t23;

    // 0x18096a157: xor rdx, r10
    rdx = t24;

    // 0x18096a15a: imul rdx, r9
    rdx = t25;

    // 0x18096a15e: xor rdi, rdx
    rdi = t26;

    // 0x18096a16b: mov r9, r11
    r9 = v4342;

    // 0x18096a16e: xor r9, r8
    r9 = t27;

    // 0x18096a171: imul r9, r8
    r9 = t28;

    // 0x18096a175: mov rcx, r9
    rcx = v4462;

    // 0x18096a178: shr rcx, 0x3c
    rcx = t29;

    // 0x18096a17c: mov r10, r9
    r10 = v4462;

    // 0x18096a17f: shr r10, 0x20
    r10 = t30;

    // 0x18096a183: shr r10, cl
    r10 = t31;

    // 0x18096a190: xor rcx, rdi
    rcx = t32;

    // 0x18096a193: xor r10, r9
    r10 = t33;

    // 0x18096a196: imul r10, r8
    r10 = t34;

    // 0x18096a19a: xor r10, rdx
    r10 = t35;

    // 0x18096a1a7: xor rdi, r10
    rdi = t36;

    // 0x18096a1aa: or rdi, rcx
    rdi = t37;

    // 0x18096a1b7: mov r9, r11
    r9 = v4342;

    // 0x18096a1ba: xor r9, r8
    r9 = t38;

    // 0x18096a1bd: imul r9, r8
    r9 = t39;

    // 0x18096a1c1: mov rcx, r9
    rcx = v4545;

    // 0x18096a1c4: shr rcx, 0x3c
    rcx = t40;

    // 0x18096a1c8: mov r10, r9
    r10 = v4545;

    // 0x18096a1cb: shr r10, 0x20
    r10 = t41;

    // 0x18096a1cf: shr r10, cl
    r10 = t42;

    // 0x18096a1d2: xor r10, r9
    r10 = t43;

    // 0x18096a1d5: imul r10, r8
    r10 = t44;

    // 0x18096a1d9: xor r10, rdx
    r10 = t45;

    // 0x18096a1e6: xor rcx, r10
    rcx = t46;

    // 0x18096a205: sub r9, rsi
    r9 = v4634;

    // 0x18096a20c: or rcx, rdi
    rcx = t47;

    // 0x18096a214: sete cl
    rcx = t48;

    // 0x18096a219: mov r8, rcx
    r8 = v4659;

    // 0x18096a22a: mov rdi, r11
    rdi = v4342;

    // 0x18096a22d: xor rdi, rax
    rdi = t49;

    // 0x18096a230: imul rdi, rax
    rdi = t50;

    // 0x18096a234: mov rcx, rdi
    rcx = v4690;

    // 0x18096a237: shr rcx, 0x3c
    rcx = t51;

    // 0x18096a23b: mov r10, rdi
    r10 = v4690;

    // 0x18096a23e: shr r10, 0x20
    r10 = t52;

    // 0x18096a242: shr r10, cl
    r10 = t53;

    // 0x18096a245: xor r10, rdi
    r10 = t54;

    // 0x18096a248: imul r10, rax
    r10 = t55;

    // 0x18096a24c: xor r10, rdx
    r10 = t56;

    // 0x18096a256: add r9, rsi
    r9 = v4317;

    // 0x18096a259: mov rax, r10
    rax = v4730;

    // 0x18096a25c: sub rax, r9
    rax = v4756;

    // 0x18096a269: add rcx, rax
    rcx = t57;

    // 0x18096a270: mov rdi, rcx
    rdi = v4776;

    // 0x18096a27d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3439;

    // 0x18096a281: mov rsi, r8
    rsi = v4784;

    // 0x18096a28b: mov rcx, rsi
    rcx = v4795;

    // 0x18096a292: mov rdx, rsi
    rdx = v4795;

    // 0x18096a29c: add rdi, r9
    rdi = v4748;

    // 0x18096a29f: mov r11, rdi
    r11 = v4824;

    // 0x18096a2b3: mov rdi, r8
    rdi = v4784;

    // 0x18096a2b6: mov r9, r8
    r9 = v4784;

    // 0x18096a2c0: mov rcx, rdi
    rcx = v4858;

    // 0x18096a2c7: mov rax, rdi
    rax = v4858;

    // 0x18096a2db: mov r10b, byte ptr [rbp - 1]
    r10 = t58;

    // 0x18096a2f3: sub rsi, r11
    rsi = v4920;

    // 0x18096a2f6: mov r12, r11
    r12 = v4832;

    // 0x18096a307: mov r11, rsi
    r11 = v4945;

    // 0x18096a320: mov r8, rsi
    r8 = v4975;

    // 0x18096a334: mov rsi, r9
    rsi = v4849;

    // 0x18096a337: mov rbx, r9
    rbx = v4849;

    // 0x18096a341: mov rcx, rsi
    rcx = v5003;

    // 0x18096a348: mov rdi, rsi
    rdi = v5003;

    // 0x18096a37b: mov rsi, rbx
    rsi = v4994;

    // 0x18096a37e: mov r15, rbx
    r15 = v4994;

    // 0x18096a388: mov rcx, rsi
    rcx = v5079;

    // 0x18096a38f: mov rdi, rsi
    rdi = v5079;

    // 0x18096a3ce: mov rdi, r15
    rdi = v5070;

    // 0x18096a3d8: mov rcx, rdi
    rcx = v5181;

    // 0x18096a3df: mov r10, rdi
    r10 = v5181;

    // 0x18096a3f3: mov r15, r12
    r15 = v4930;

    // 0x18096a3fd: sub r10, r12
    r10 = v5221;

    // 0x18096a400: mov rdi, r11
    rdi = v4949;

    // 0x18096a40a: sub r10, r11
    r10 = v5241;

    // 0x18096a424: mov r12, qword ptr [rbp - 0x30]
    r12 = v3376;

    // 0x18096a428: mov r10, r12
    r10 = v5282;

    // 0x18096a42b: xor r10, r8
    r10 = t59;

    // 0x18096a42e: imul r10, r8
    r10 = t60;

    // 0x18096a432: mov rcx, r10
    rcx = v5293;

    // 0x18096a435: shr rcx, 0x3c
    rcx = t61;

    // 0x18096a439: mov rax, r10
    rax = v5293;

    // 0x18096a43c: shr rax, 0x20
    rax = t62;

    // 0x18096a440: shr rax, cl
    rax = t63;

    // 0x18096a443: xor rax, r10
    rax = t64;

    // 0x18096a450: mov r10, r12
    r10 = v5282;

    // 0x18096a453: xor r10, rsi
    r10 = t65;

    // 0x18096a456: imul r10, rsi
    r10 = t66;

    // 0x18096a45a: mov rcx, r10
    rcx = v5340;

    // 0x18096a45d: shr rcx, 0x3c
    rcx = t67;

    // 0x18096a461: mov rdx, r10
    rdx = v5340;

    // 0x18096a464: shr rdx, 0x20
    rdx = t68;

    // 0x18096a468: shr rdx, cl
    rdx = t69;

    // 0x18096a46b: imul rax, r8
    rax = t70;

    // 0x18096a46f: xor rdx, r10
    rdx = t71;

    // 0x18096a472: imul rdx, rsi
    rdx = t72;

    // 0x18096a495: add r8, r15
    r8 = v5228;

    // 0x18096a4a2: sub rdi, r8
    rdi = v5429;

    // 0x18096a4b3: xor rax, rdx
    rax = t73;

    // 0x18096a4c3: mov rax, qword ptr [rbp - 0x20]
    rax = v3752;

    // 0x18096a4c7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3867;

    // 0x18096a4d3: sete r9b
    r9 = t74;

    // 0x18096a4e5: mov r10, r12
    r10 = v5282;

    // 0x18096a4e8: xor r10, rax
    r10 = t75;

    // 0x18096a4eb: imul r10, rax
    r10 = t76;

    // 0x18096a4ef: mov rcx, r10
    rcx = v5507;

    // 0x18096a4f2: shr rcx, 0x3c
    rcx = t77;

    // 0x18096a4f6: mov rbx, r10
    rbx = v5507;

    // 0x18096a4f9: shr rbx, 0x20
    rbx = t78;

    // 0x18096a4fd: shr rbx, cl
    rbx = t79;

    // 0x18096a50a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3318;

    // 0x18096a50e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3813;

    // 0x18096a519: xor rbx, r10
    rbx = t80;

    // 0x18096a51c: imul rbx, rax
    rbx = t81;

    // 0x18096a520: xor rbx, rdx
    rbx = t82;

    // 0x18096a532: sete sil
    rsi = t83;

    // 0x18096a544: mov rbx, r12
    rbx = v5282;

    // 0x18096a547: xor rbx, rax
    rbx = t84;

    // 0x18096a54a: imul rbx, rax
    rbx = t85;

    // 0x18096a54e: mov rcx, rbx
    rcx = v5612;

    // 0x18096a551: shr rcx, 0x3c
    rcx = t86;

    // 0x18096a555: mov r10, rbx
    r10 = v5612;

    // 0x18096a558: shr r10, 0x20
    r10 = t87;

    // 0x18096a55c: shr r10, cl
    r10 = t88;

    // 0x18096a569: mov r13, qword ptr [rbp - 0x70]
    r13 = v4192;

    // 0x18096a56d: mov r15, qword ptr [rbp - 0x28]
    r15 = v3894;

    // 0x18096a575: xor r10, rbx
    r10 = t89;

    // 0x18096a578: imul r10, rax
    r10 = t90;

    // 0x18096a57c: and r9b, sil
    r9 = t91;

    // 0x18096a582: xor r10, rdx
    r10 = t92;

    // 0x18096a594: sete bl
    rbx = t93;

    // 0x18096a5a1: xor r12, r10
    r12 = t94;

    // 0x18096a5a4: imul r12, r10
    r12 = t95;

    // 0x18096a5a8: mov rcx, r12
    rcx = v5718;

    // 0x18096a5ab: shr rcx, 0x3c
    rcx = t96;

    // 0x18096a5af: mov r14, r12
    r14 = v5718;

    // 0x18096a5b2: shr r14, 0x20
    r14 = t97;

    // 0x18096a5b6: shr r14, cl
    r14 = t98;

    // 0x18096a5b9: xor r14, r12
    r14 = t99;

    // 0x18096a5bc: imul r14, r10
    r14 = t100;

    // 0x18096a5c0: xor r14, rdx
    r14 = t101;

    // 0x18096a5c3: sub r14, qword ptr [rbp - 0x98]
    r14 = v5758;

    // 0x18096a5ca: sub r14, qword ptr [rbp - 0xa0]
    r14 = v5765;

    // 0x18096a5d1: sub r14, r11
    r14 = v5773;

    // 0x18096a5d4: sub r14, rdi
    r14 = v5781;

    // 0x18096a5e1: add rcx, r14
    rcx = t102;

    // 0x18096a5e4: add r8, qword ptr [rbp - 0x90]
    r8 = v3041;

    // 0x18096a5eb: add r8, rdi
    r8 = v5807;

    // 0x18096a606: add rdx, rcx
    rdx = v5825;

    // 0x18096a609: mov rsi, rdx
    rsi = v5846;

    // 0x18096a610: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x18096a61c: mov rax, qword ptr [rbp - 0x80]
    rax = v2947;

    // 0x18096a623: or r10, qword ptr [rbp - 0xa8]
    r10 = v5439;

    // 0x18096a62a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3054;

    // 0x18096a62e: sub rdx, rax
    rdx = t103;

    // 0x18096a642: or r9, qword ptr [rbp - 0x88]
    r9 = v2877;

    // 0x18096a649: or r9, r10
    r9 = v5941;

    // 0x18096a64c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5386;

    // 0x18096a653: or r9, r15
    r9 = v5948;

    // 0x18096a656: mov rcx, rdx
    rcx = v5904;

    // 0x18096a659: imul rcx, r9
    rcx = v5964;

    // 0x18096a65d: add rcx, rax
    rcx = t104;

    // 0x18096a66e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3490;

    // 0x18096a675: mov r14, rdi
    r14 = v5991;

    // 0x18096a67f: mov rcx, r14
    rcx = v6002;

    // 0x18096a686: mov r8, r14
    r8 = v6002;

    // 0x18096a69a: mov r13, rdi
    r13 = v5991;

    // 0x18096a6a4: mov rcx, r13
    rcx = v6042;

    // 0x18096a6ab: mov rax, r13
    rax = v6042;

    // 0x18096a6dd: mov r11, rdi
    r11 = v5991;

    // 0x18096a6e7: mov rcx, r11
    rcx = v6120;

    // 0x18096a6ee: mov r14, r11
    r14 = v6120;

    // 0x18096a719: mov r14, rdi
    r14 = v5991;

    // 0x18096a723: mov rcx, r14
    rcx = v6187;

    // 0x18096a72a: mov r13, r14
    r13 = v6187;

    // 0x18096a74e: mov rax, qword ptr [rbp - 0x48]
    rax = v4621;

    // 0x18096a752: or rax, qword ptr [rbp - 0x60]
    rax = v4659;

    // 0x18096a75a: or rax, qword ptr [rbp - 0x78]
    rax = v4299;

    // 0x18096a75e: mov rdx, rax
    rdx = v6270;

    // 0x18096a761: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3552;

    // 0x18096a772: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2805;

    // 0x18096a77d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5970;

    // 0x18096a797: sub rdi, rdx
    rdi = v6334;

    // 0x18096a79a: add rdi, r11
    rdi = v6342;

    // 0x18096a79d: mov r8, rdi
    r8 = v6350;

    // 0x18096a7b1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4932;

    // 0x18096a7bc: mov r11, r14
    r11 = v6279;

    // 0x18096a7bf: sub r11, rdx
    r11 = v6376;

    // 0x18096a7c2: sub r11, r8
    r11 = v6378;

    // 0x18096a7c5: add rdx, rsi
    rdx = v6362;

    // 0x18096a7c8: add rdx, r8
    rdx = v6394;

    // 0x18096a7cb: mov r8, r10
    r8 = v5895;

    // 0x18096a7ce: mov rcx, r15
    rcx = v5955;

    // 0x18096a7d1: or r8, r15
    r8 = v5955;

    // 0x18096a7d8: add rdx, r11
    rdx = v6402;

    // 0x18096a7e0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x18096a7f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v2947;

    // 0x18096a7fa: mov r13, qword ptr [rbp - 0x120]
    r13 = v3080;

    // 0x18096a801: mov r11, qword ptr [rbp - 0x118]
    r11 = v3093;

    // 0x18096a808: sub r13, r11
    r13 = t105;

    // 0x18096a80b: mov rdx, rax
    rdx = v6270;

    // 0x18096a812: sub r14, r11
    r14 = t106;

    // 0x18096a815: add r11, rdx
    r11 = v6474;

    // 0x18096a818: sub r14, rdx
    r14 = v6490;

    // 0x18096a81b: sub r13, rdx
    r13 = v6476;

    // 0x18096a822: add r11, r14
    r11 = v6498;

    // 0x18096a825: sub r13, r14
    r13 = v6514;

    // 0x18096a82c: add r13, r11
    r13 = v6526;

    // 0x18096a837: or rax, rdi
    rax = v6370;

    // 0x18096a83a: or rax, rcx
    rax = v6412;

    // 0x18096a83d: mov r14, rcx
    r14 = v6412;

    // 0x18096a848: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3590;

    // 0x18096a84f: sub rdx, rax
    rdx = v6585;

    // 0x18096a852: add rax, rsi
    rax = v6362;

    // 0x18096a859: add rax, rdx
    rax = v6595;

    // 0x18096a864: mov rax, qword ptr [rbp - 0x128]
    rax = v3106;

    // 0x18096a86b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3439;

    // 0x18096a86f: sub rax, rcx
    rax = t107;

    // 0x18096a872: imul rax, r9
    rax = v6630;

    // 0x18096a876: add rax, rcx
    rax = t108;

    // 0x18096a881: mov rax, qword ptr [rbp - 0x68]
    rax = v3121;

    // 0x18096a899: imul rcx, r9
    rcx = v6673;

    // 0x18096a8a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v3147;

    // 0x18096a8b9: mov r11, qword ptr [rbp - 0x138]
    r11 = v3134;

    // 0x18096a8d3: and bl, byte ptr [rbp - 0x18]
    rbx = t109;

    // 0x18096a8d6: mov r13, r15
    r13 = v6444;

    // 0x18096a8e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5588;

    // 0x18096a8f9: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4975;

    // 0x18096a902: mov rax, qword ptr [rbp - 0x30]
    rax = v5921;

    // 0x18096a912: or rax, r8
    rax = v6809;

    // 0x18096a915: or rax, rsi
    rax = v6816;

    // 0x18096a918: or rax, rbx
    rax = v6823;

    // 0x18096a91b: imul r11, rax
    r11 = v6725;

    // 0x18096a91f: mul rdx
    rax = v6717;

    // 0x18096a922: add rdx, r11
    rdx = v6837;

    // 0x18096a94b: mov rax, qword ptr [rbp - 0x148]
    rax = v3160;

    // 0x18096a952: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5477;

    // 0x18096a959: imul rax, r9
    rax = v6907;

    // 0x18096a994: add rax, qword ptr [rbp - 0xd8]
    rax = t110;

    // 0x18096a9a0: mov r11, qword ptr [rbp - 0x160]
    r11 = v3067;

    // 0x18096a9a7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3041;

    // 0x18096a9be: add rcx, rax
    rcx = v6996;

    // 0x18096a9d3: mov r8, qword ptr [rbp - 0x78]
    r8 = v4299;

    // 0x18096a9e5: add rax, rcx
    rax = v7031;

    // 0x18096a9ed: sub rcx, rax
    rcx = v7027;

    // 0x18096a9fa: add rdx, rcx
    rdx = v7053;

    // 0x18096aa0f: sub rcx, rdx
    rcx = v7045;

    // 0x18096aa12: add rsi, rcx
    rsi = v7067;

    // 0x18096aa19: sub rcx, rsi
    rcx = v7073;

    // 0x18096aa26: add r9, rcx
    r9 = v7101;

    // 0x18096aa2d: add r8, r11
    r8 = v6982;

    // 0x18096aa30: add r8, rax
    r8 = v7115;

    // 0x18096aa33: add r8, rdx
    r8 = v7123;

    // 0x18096aa36: add r8, rsi
    r8 = v7131;

    // 0x18096aa39: add r8, r9
    r8 = v7139;

    // 0x18096aa54: pop rbp
    rbp = v2057;

    // 0x180408bcf: mov rsp, r12
    rsp = v6299;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6312;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6425;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6546;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6607;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6642;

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
    rax = v6685;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6919;

    // 0x180014911: mov rdi, rdx
    rdi = v7215;

    // 0x180014914: mov rsi, rcx
    rsi = v7213;

    // 0x180014921: imul rdx, rax
    rdx = t111;

    // 0x180014925: mov r14, rdx
    r14 = v7339;

    // 0x180014928: shr r14, 0x20
    r14 = t112;

    // 0x18001492c: mov rcx, rdx
    rcx = v7339;

    // 0x18001492f: shr rcx, 0x3c
    rcx = t113;

    // 0x180014933: shr r14, cl
    r14 = t114;

    // 0x180014936: xor r14, rdx
    r14 = t115;

    // 0x180014939: imul r14, rax
    r14 = t116;

    // 0x18001493d: xor r14, rdi
    r14 = t117;

    // 0x18001494a: imul rax, r14
    rax = t118;

    // 0x180014958: xor rdx, rdi
    rdx = t119;

    // 0x18001495b: xor rdx, rax
    rdx = t120;

    // 0x180014968: imul rax, r14
    rax = t121;

    // 0x180014973: sub r8, rax
    r8 = t122;

    // 0x180014976: lea rbx, [rsp + 0x20]
    rbx = 0x7fff001fefd0;

    // 0x18001497b: mov rcx, rbx
    rcx = v7424;

    // 0x18001497e: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t123;
    *(uint8_t*)0x7fff001fee4e = t124;
    *(uint8_t*)0x7fff001fee4d = t125;
    *(uint8_t*)0x7fff001fee4c = t126;
    *(uint8_t*)0x7fff001fee4b = t127;
    *(uint8_t*)0x7fff001fee4a = t128;
    *(uint8_t*)0x7fff001fee49 = t129;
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
    *(uint8_t*)0x7fff001fee7f = t130;
    *(uint8_t*)0x7fff001fee7e = t131;
    *(uint8_t*)0x7fff001fee7d = t132;
    *(uint8_t*)0x7fff001fee7c = t133;
    *(uint8_t*)0x7fff001fee7b = t134;
    *(uint8_t*)0x7fff001fee7a = t135;
    *(uint8_t*)0x7fff001fee79 = t136;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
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
    *(uint8_t*)0x7fff001feebf = t144;
    *(uint8_t*)0x7fff001feebe = t145;
    *(uint8_t*)0x7fff001feebd = t146;
    *(uint8_t*)0x7fff001feebc = t147;
    *(uint8_t*)0x7fff001feebb = t148;
    *(uint8_t*)0x7fff001feeba = t149;
    *(uint8_t*)0x7fff001feeb9 = t150;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t151;
    *(uint8_t*)0x7fff001feec6 = t152;
    *(uint8_t*)0x7fff001feec5 = t153;
    *(uint8_t*)0x7fff001feec4 = t154;
    *(uint8_t*)0x7fff001feec3 = t155;
    *(uint8_t*)0x7fff001feec2 = t156;
    *(uint8_t*)0x7fff001feec1 = t157;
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
    *(uint8_t*)0x7fff001feee7 = t158;
    *(uint8_t*)0x7fff001feee6 = t159;
    *(uint8_t*)0x7fff001feee5 = t160;
    *(uint8_t*)0x7fff001feee4 = t161;
    *(uint8_t*)0x7fff001feee3 = t162;
    *(uint8_t*)0x7fff001feee2 = t163;
    *(uint8_t*)0x7fff001feee1 = t164;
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
    *(uint8_t*)0x7fff001feeff = t165;
    *(uint8_t*)0x7fff001feefe = t166;
    *(uint8_t*)0x7fff001feefd = t167;
    *(uint8_t*)0x7fff001feefc = t168;
    *(uint8_t*)0x7fff001feefb = t169;
    *(uint8_t*)0x7fff001feefa = t170;
    *(uint8_t*)0x7fff001feef9 = t171;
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
    *(uint8_t*)0x7fff001fef0f = t172;
    *(uint8_t*)0x7fff001fef0e = t173;
    *(uint8_t*)0x7fff001fef0d = t174;
    *(uint8_t*)0x7fff001fef0c = t175;
    *(uint8_t*)0x7fff001fef0b = t176;
    *(uint8_t*)0x7fff001fef0a = t177;
    *(uint8_t*)0x7fff001fef09 = t178;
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
    *(uint8_t*)0x7fff001fef37 = t179;
    *(uint8_t*)0x7fff001fef36 = t180;
    *(uint8_t*)0x7fff001fef35 = t181;
    *(uint8_t*)0x7fff001fef34 = t182;
    *(uint8_t*)0x7fff001fef33 = t183;
    *(uint8_t*)0x7fff001fef32 = t184;
    *(uint8_t*)0x7fff001fef31 = t185;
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
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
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
    *(uint8_t*)0x7fff001fef7f = t193;
    *(uint8_t*)0x7fff001fef7e = t194;
    *(uint8_t*)0x7fff001fef7d = t195;
    *(uint8_t*)0x7fff001fef7c = t196;
    *(uint8_t*)0x7fff001fef7b = t197;
    *(uint8_t*)0x7fff001fef7a = t198;
    *(uint8_t*)0x7fff001fef79 = t199;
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
    *(uint8_t*)0x7fff001fefbf = t200;
    *(uint8_t*)0x7fff001fefbe = t201;
    *(uint8_t*)0x7fff001fefbd = t202;
    *(uint8_t*)0x7fff001fefbc = t203;
    *(uint8_t*)0x7fff001fefbb = t204;
    *(uint8_t*)0x7fff001fefba = t205;
    *(uint8_t*)0x7fff001fefb9 = t206;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f2312: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181097607: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181097615: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18109762a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180969bd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180969c01: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2ad4e60da8919916;

    // 0x180969c07: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180969c14: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa89510a9af95b788;

    // 0x180969c17: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180969c2f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa89510a9af95b787;

    // 0x180969c36: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2877;

    // 0x180969c7b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0xee;
    *(uint8_t*)0x7fff001fedb5 = 0x13;
    *(uint8_t*)0x7fff001fedb4 = 0x71;
    *(uint8_t*)0x7fff001fedb3 = 0x68;
    *(uint8_t*)0x7fff001fedb2 = 0x81;
    *(uint8_t*)0x7fff001fedb1 = 0x9e;
    *(uint64_t*)0x7fff001fedb0 = v2947;

    // 0x180969c8c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x9a;
    *(uint8_t*)0x7fff001fecf6 = 0x9;
    *(uint8_t*)0x7fff001fecf5 = 0x9;
    *(uint8_t*)0x7fff001fecf4 = 0x87;
    *(uint8_t*)0x7fff001fecf3 = 0x2b;
    *(uint8_t*)0x7fff001fecf2 = 0x3c;
    *(uint8_t*)0x7fff001fecf1 = 0x5;
    *(uint64_t*)0x7fff001fecf0 = v2970;

    // 0x180969ca2: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x35;
    *(uint8_t*)0x7fff001fece6 = 0xee;
    *(uint8_t*)0x7fff001fece5 = 0x4d;
    *(uint8_t*)0x7fff001fece4 = 0x71;
    *(uint8_t*)0x7fff001fece3 = 0xe7;
    *(uint8_t*)0x7fff001fece2 = 0x9c;
    *(uint8_t*)0x7fff001fece1 = 0x2f;
    *(uint64_t*)0x7fff001fece0 = v2997;

    // 0x180969cad: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3016;

    // 0x180969cc6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb1;
    *(uint8_t*)0x7fff001feda6 = 0xf1;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0x69;
    *(uint8_t*)0x7fff001feda2 = 0xf1;
    *(uint8_t*)0x7fff001feda1 = 0x66;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x180969cd1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
    *(uint64_t*)0x7fff001fee20 = v3054;

    // 0x180969cd9: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x180969ce7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t214;
    *(uint8_t*)0x7fff001fed16 = t215;
    *(uint8_t*)0x7fff001fed15 = t216;
    *(uint8_t*)0x7fff001fed14 = t217;
    *(uint8_t*)0x7fff001fed13 = t218;
    *(uint8_t*)0x7fff001fed12 = t219;
    *(uint8_t*)0x7fff001fed11 = t220;
    *(uint64_t*)0x7fff001fed10 = v3080;

    // 0x180969cf5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t221;
    *(uint8_t*)0x7fff001fed1e = t222;
    *(uint8_t*)0x7fff001fed1d = t223;
    *(uint8_t*)0x7fff001fed1c = t224;
    *(uint8_t*)0x7fff001fed1b = t225;
    *(uint8_t*)0x7fff001fed1a = t226;
    *(uint8_t*)0x7fff001fed19 = t227;
    *(uint64_t*)0x7fff001fed18 = v3093;

    // 0x180969d03: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t228;
    *(uint8_t*)0x7fff001fed0e = t229;
    *(uint8_t*)0x7fff001fed0d = t230;
    *(uint8_t*)0x7fff001fed0c = t231;
    *(uint8_t*)0x7fff001fed0b = t232;
    *(uint8_t*)0x7fff001fed0a = t233;
    *(uint8_t*)0x7fff001fed09 = t234;
    *(uint64_t*)0x7fff001fed08 = v3106;

    // 0x180969d18: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x180969d23: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3134;

    // 0x180969d31: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3147;

    // 0x180969d3f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3160;

    // 0x180969d58: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x35ee4d71e79c2f64;

    // 0x180969dac: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fecc0 = v3258;

    // 0x180969de0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3318;

    // 0x180969df5: mov dword ptr [rdi + rdx], eax
    *(uint32_t*)0x7fff001fecc0 = 0xa85d30a4;

    // 0x180969e28: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t235;
    *(uint8_t*)0x7fff001fee06 = t236;
    *(uint8_t*)0x7fff001fee05 = t237;
    *(uint8_t*)0x7fff001fee04 = t238;
    *(uint8_t*)0x7fff001fee03 = t239;
    *(uint8_t*)0x7fff001fee02 = t240;
    *(uint8_t*)0x7fff001fee01 = t241;
    *(uint64_t*)0x7fff001fee00 = v3376;

    // 0x180969e71: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xa8;
    *(uint8_t*)0x7fff001fed52 = 0x5d;
    *(uint8_t*)0x7fff001fed51 = 0x30;
    *(uint64_t*)0x7fff001fed50 = v3490;

    // 0x180969e88: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x2f;
    *(uint8_t*)0x7fff001fed36 = 0xc0;
    *(uint8_t*)0x7fff001fed35 = 0xfa;
    *(uint8_t*)0x7fff001fed34 = 0xb1;
    *(uint8_t*)0x7fff001fed33 = 0x7;
    *(uint8_t*)0x7fff001fed32 = 0x71;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v3512;

    // 0x180969e9c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xe0;
    *(uint8_t*)0x7fff001fed39 = 0xf;
    *(uint64_t*)0x7fff001fed38 = v3533;

    // 0x180969ea6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t242;
    *(uint8_t*)0x7fff001fed46 = t243;
    *(uint8_t*)0x7fff001fed45 = t244;
    *(uint8_t*)0x7fff001fed44 = t245;
    *(uint8_t*)0x7fff001fed43 = t246;
    *(uint8_t*)0x7fff001fed42 = t247;
    *(uint8_t*)0x7fff001fed41 = t248;
    *(uint64_t*)0x7fff001fed40 = v3552;

    // 0x180969eb0: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t249;
    *(uint8_t*)0x7fff001fed2e = t250;
    *(uint8_t*)0x7fff001fed2d = t251;
    *(uint8_t*)0x7fff001fed2c = t252;
    *(uint8_t*)0x7fff001fed2b = t253;
    *(uint8_t*)0x7fff001fed2a = t254;
    *(uint8_t*)0x7fff001fed29 = t255;
    *(uint64_t*)0x7fff001fed28 = v3571;

    // 0x180969eba: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0x32;
    *(uint8_t*)0x7fff001fed25 = 0x16;
    *(uint8_t*)0x7fff001fed24 = 0x61;
    *(uint8_t*)0x7fff001fed23 = 0x37;
    *(uint8_t*)0x7fff001fed22 = 0x43;
    *(uint8_t*)0x7fff001fed21 = 0x8f;
    *(uint64_t*)0x7fff001fed20 = v3590;

    // 0x180969ec4: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x36;
    *(uint8_t*)0x7fff001fedde = 0x11;
    *(uint8_t*)0x7fff001feddd = 0x8d;
    *(uint8_t*)0x7fff001feddc = 0x91;
    *(uint8_t*)0x7fff001feddb = 0xa8;
    *(uint8_t*)0x7fff001fedda = 0x5d;
    *(uint8_t*)0x7fff001fedd9 = 0x30;
    *(uint64_t*)0x7fff001fedd8 = v3439;

    // 0x180969eee: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x30;

    // 0x180969f02: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180969f23: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3752;

    // 0x180969f51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x28;
    *(uint8_t*)0x7fff001fed66 = 0x6c;
    *(uint8_t*)0x7fff001fed65 = 0x6c;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0x70;
    *(uint8_t*)0x7fff001fed62 = 0x78;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v3813;

    // 0x180969f7c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0xc9;
    *(uint8_t*)0x7fff001fee1e = 0xee;
    *(uint8_t*)0x7fff001fee1d = 0xf2;
    *(uint8_t*)0x7fff001fee1c = 0x6d;
    *(uint8_t*)0x7fff001fee1b = 0x57;
    *(uint8_t*)0x7fff001fee1a = 0xc2;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = v3867;

    // 0x180969f8a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3894;

    // 0x18096a082: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xc5;
    *(uint8_t*)0x7fff001fed4e = 0xea;
    *(uint8_t*)0x7fff001fed4d = 0x2a;
    *(uint8_t*)0x7fff001fed4c = 0x79;
    *(uint8_t*)0x7fff001fed4b = 0xc1;
    *(uint8_t*)0x7fff001fed4a = 0x1d;
    *(uint8_t*)0x7fff001fed49 = 0x26;
    *(uint64_t*)0x7fff001fed48 = v4172;

    // 0x18096a096: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x1e;
    *(uint8_t*)0x7fff001fedc6 = 0xc8;
    *(uint8_t*)0x7fff001fedc5 = 0xc9;
    *(uint8_t*)0x7fff001fedc4 = 0x70;
    *(uint8_t*)0x7fff001fedc3 = 0x56;
    *(uint8_t*)0x7fff001fedc2 = 0xde;
    *(uint8_t*)0x7fff001fedc1 = 0xd5;
    *(uint64_t*)0x7fff001fedc0 = v4192;

    // 0x18096a0db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x75b48a9fed554a31;

    // 0x18096a0e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4299;

    // 0x18096a0fc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe8b35d5cd96169f0;

    // 0x18096a1ec: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x27;
    *(uint8_t*)0x7fff001fedf6 = 0x53;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0x20;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0xb6;
    *(uint8_t*)0x7fff001fedf1 = 0xc0;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x18096a1f7: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4621;

    // 0x18096a21c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4659;

    // 0x18096a24f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t256;
    *(uint8_t*)0x7fff001fed5e = t257;
    *(uint8_t*)0x7fff001fed5d = t258;
    *(uint8_t*)0x7fff001fed5c = t259;
    *(uint8_t*)0x7fff001fed5b = t260;
    *(uint8_t*)0x7fff001fed5a = t261;
    *(uint8_t*)0x7fff001fed59 = t262;
    *(uint64_t*)0x7fff001fed58 = v4730;

    // 0x18096a2e2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x18096a2fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4932;

    // 0x18096a319: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x68665a403588f6c;

    // 0x18096a323: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4975;

    // 0x18096a366: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf425bda815b0ac3;

    // 0x18096a36d: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18096a3b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc4c6fbb7a650cd8c;

    // 0x18096a3c1: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18096a3f6: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4930;

    // 0x18096a403: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4949;

    // 0x18096a47c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5386;

    // 0x18096a4a8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5439;

    // 0x18096a4c0: cmp rax, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x18096a4cf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x36;
    *(uint8_t*)0x7fff001fee16 = 0x11;
    *(uint8_t*)0x7fff001fee15 = 0x8d;
    *(uint8_t*)0x7fff001fee14 = 0x91;
    *(uint8_t*)0x7fff001fee13 = 0xa8;
    *(uint8_t*)0x7fff001fee12 = 0x5d;
    *(uint8_t*)0x7fff001fee11 = 0x30;
    *(uint64_t*)0x7fff001fee10 = v5477;

    // 0x18096a515: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fecc0 = v5538;

    // 0x18096a52f: cmp rbx, rax
    *(bytes<0>*)<sym> = t264;

    // 0x18096a536: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5588;

    // 0x18096a571: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001fecc7 = 0x1e;
    *(uint8_t*)0x7fff001fecc6 = 0xc8;
    *(uint8_t*)0x7fff001fecc5 = 0xc9;
    *(uint8_t*)0x7fff001fecc4 = 0x70;
    *(uint8_t*)0x7fff001fecc3 = 0x56;
    *(uint8_t*)0x7fff001fecc2 = 0xde;
    *(uint8_t*)0x7fff001fecc1 = 0xd5;
    *(uint64_t*)0x7fff001fecc0 = v5643;

    // 0x18096a591: cmp r10, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x18096a60c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xd5;
    *(uint8_t*)0x7fff001fee0e = 0x2f;
    *(uint8_t*)0x7fff001fee0d = 0x66;
    *(uint8_t*)0x7fff001fee0c = 0x58;
    *(uint8_t*)0x7fff001fee0b = 0x15;
    *(uint8_t*)0x7fff001fee0a = 0x2a;
    *(uint8_t*)0x7fff001fee09 = 0xf7;
    *(uint64_t*)0x7fff001fee08 = v5846;

    // 0x18096a63a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5921;

    // 0x18096a660: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
    *(uint64_t*)0x7fff001fee20 = v5970;

    // 0x18096a756: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6252;

    // 0x18096a779: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0x2f;
    *(uint8_t*)0x7fff001fee45 = 0x66;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0x15;
    *(uint8_t*)0x7fff001fee42 = 0x2a;
    *(uint8_t*)0x7fff001fee41 = 0xf7;
    *(uint64_t*)0x7fff001fee40 = v5854;

    // 0x18096a781: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t273;
    *(uint8_t*)0x7fff001fee7e = t274;
    *(uint8_t*)0x7fff001fee7d = t275;
    *(uint8_t*)0x7fff001fee7c = t276;
    *(uint8_t*)0x7fff001fee7b = t277;
    *(uint8_t*)0x7fff001fee7a = t278;
    *(uint8_t*)0x7fff001fee79 = t279;
    *(uint64_t*)0x7fff001fee78 = v6312;

    // 0x18096a7db: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v6425;

    // 0x18096a82f: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
    *(uint64_t*)0x7fff001feec0 = v6546;

    // 0x18096a85c: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf0;
    *(uint64_t*)0x7fff001feee0 = v6607;

    // 0x18096a879: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t287;
    *(uint8_t*)0x7fff001fef0e = t288;
    *(uint8_t*)0x7fff001fef0d = t289;
    *(uint8_t*)0x7fff001fef0c = t290;
    *(uint8_t*)0x7fff001fef0b = t291;
    *(uint8_t*)0x7fff001fef0a = t292;
    *(uint8_t*)0x7fff001fef09 = t293;
    *(uint64_t*)0x7fff001fef08 = v6642;

    // 0x18096a933: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6685;

    // 0x18096a93b: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6862;

    // 0x18096a943: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6854;

    // 0x18096a960: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6919;

    // 0x18096a982: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6949;

    // 0x18096a9c1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7004;

    // 0x180408bd2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x180408bd7;

    // 0x180408bdf: call 0x180014908
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x180408be4;

    // 0x180014908: push r14
    *(uint8_t*)0x7fff001feff7 = t294;
    *(uint8_t*)0x7fff001feff6 = t295;
    *(uint8_t*)0x7fff001feff5 = t296;
    *(uint8_t*)0x7fff001feff4 = t297;
    *(uint8_t*)0x7fff001feff3 = t298;
    *(uint8_t*)0x7fff001feff2 = t299;
    *(uint8_t*)0x7fff001feff1 = t300;
    *(uint64_t*)0x7fff001feff0 = v7225;

    // 0x18001490a: push rsi
    *(uint8_t*)0x7fff001fefef = t301;
    *(uint8_t*)0x7fff001fefee = t302;
    *(uint8_t*)0x7fff001fefed = t303;
    *(uint8_t*)0x7fff001fefec = t304;
    *(uint8_t*)0x7fff001fefeb = t305;
    *(uint8_t*)0x7fff001fefea = t306;
    *(uint8_t*)0x7fff001fefe9 = t307;
    *(uint64_t*)0x7fff001fefe8 = v7241;

    // 0x18001490b: push rdi
    *(uint8_t*)0x7fff001fefe7 = t308;
    *(uint8_t*)0x7fff001fefe6 = t309;
    *(uint8_t*)0x7fff001fefe5 = t310;
    *(uint8_t*)0x7fff001fefe4 = t311;
    *(uint8_t*)0x7fff001fefe3 = t312;
    *(uint8_t*)0x7fff001fefe2 = t313;
    *(uint8_t*)0x7fff001fefe1 = t314;
    *(uint64_t*)0x7fff001fefe0 = v7199;

    // 0x18001490c: push rbx
    *(uint8_t*)0x7fff001fefdf = t315;
    *(uint8_t*)0x7fff001fefde = t316;
    *(uint8_t*)0x7fff001fefdd = t317;
    *(uint8_t*)0x7fff001fefdc = t318;
    *(uint8_t*)0x7fff001fefdb = t319;
    *(uint8_t*)0x7fff001fefda = t320;
    *(uint8_t*)0x7fff001fefd9 = t321;
    *(uint64_t*)0x7fff001fefd8 = v7233;

    // 0x18001497e: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x49;
    *(uint64_t*)0x7fff001fefa8 = 0x180014981;

    // 0x79466efd9593f520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x79466efd9593f522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x79466efd9593f524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x79466efd9593f526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x79466efd9593f528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x79466efd9593f52a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x79466efd9593f52c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x79466efd9593f52e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x79466efd9593f530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x79466efd9593f532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x79466efd9593f534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x79466efd9593f536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x79466efd9593f538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x79466efd9593f53a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x79466efd9593f53c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x79466efd9593f53e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x79466efd9593f540: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x79466efd9593f542: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x79466efd9593f544: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x79466efd9593f546: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x79466efd9593f548: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x79466efd9593f54a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x79466efd9593f54c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x79466efd9593f54e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x79466efd9593f550: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x79466efd9593f552: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x79466efd9593f554: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x79466efd9593f556: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x79466efd9593f558: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x79466efd9593f55a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x79466efd9593f55c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x79466efd9593f55e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x79466efd9593f560: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x79466efd9593f562: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x79466efd9593f564: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x79466efd9593f566: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x79466efd9593f568: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x79466efd9593f56a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x79466efd9593f56c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x79466efd9593f56e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x79466efd9593f570: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x79466efd9593f572: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x79466efd9593f574: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;
```
