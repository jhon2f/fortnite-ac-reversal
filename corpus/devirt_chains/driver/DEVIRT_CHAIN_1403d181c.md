# Devirtualized pseudocode — chain driver_1403d181c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d181c` |
| seed | `0xed665eee7576b923` |
| insns_emulated | `3352` |
| expected_insns | `800` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b6e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 770 |
| raw mem_writes | 5880 |
| stmts after lifting | 1754 |
| constant-only writes before fold | 1051 |
| constant-only writes after fold  | 1051 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 544 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b6e2
```

## CSE common sub-expressions

```
    t1 = (v4501 ^ v4499)
    t2 = (v4503 * v4499)
    t3 = (v4514 >> 0x3c)
    t4 = (v4523 >> 0x20)
    t5 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
    t6 = (v4532 ^ v4510)
    t7 = (v4548 ^ v4546)
    t8 = (v4550 * v4546)
    t9 = (v4561 >> 0x3c)
   t10 = (v4570 >> 0x20)
   t11 = (v4572 >> (zext<64>(extract<7:0>(v4563)) & 0x3f))
   t12 = (v4539 * v4499)
   t13 = (v4579 ^ v4557)
   t14 = (v4590 * v4546)
   t15 = (v4597 ^ v4586)
   t16 = (v4610 ^ v4608)
   t17 = (v4612 * v4608)
   t18 = (v4623 >> 0x3c)
   t19 = (v4632 >> 0x20)
   t20 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t21 = (v4648 ^ v4601)
   t22 = (v4641 ^ v4619)
   t23 = (v4657 * v4608)
   t24 = (v4664 ^ v4586)
   t25 = (v4675 ^ v4668)
   t26 = (v4677 | v4650)
   t27 = concat(0x5aa25c, ((v4744 == 1) ? 0x1 : 0x0))
   t28 = (v4750 ^ v4748)
   t29 = (v4763 * v4748)
   t30 = (v4774 >> 0x3c)
   t31 = (v4783 >> 0x20)
   t32 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t33 = (v4792 ^ v4770)
   t34 = (v4857 * v4748)
   t35 = concat(0x5aa25c, (((v4744 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v4864 ^ v4586)
   t37 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4897)
   t39 = zext<?>(v4900)
   t40 = (v4497 ^ v4921)
   t41 = (v4923 * v4921)
   t42 = (v4934 >> 0x3c)
   t43 = (v4943 >> 0x20)
   t44 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
   t45 = (v4952 ^ v4930)
   t46 = (v4959 * v4921)
   t47 = (v4966 ^ v4586)
   t48 = (v4996 - v4489)
   t49 = (v4998 - v4735)
   t50 = (v5014 + v5006)
   t51 = (v5016 * v4908)
   t52 = (v5024 + v4735)
   t53 = (v4710 + v5028)
   t54 = (v5046 ^ v5042)
   t55 = (v5048 * v5042)
   t56 = (v5059 >> 0x3c)
   t57 = (v5068 >> 0x20)
   t58 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
   t59 = (v5084 - v5032)
   t60 = (v5077 ^ v5055)
   t61 = (v5094 * v5042)
   t62 = (v5107 ^ v5105)
   t63 = (v5109 * v5105)
   t64 = (v5120 >> 0x3c)
   t65 = (v5129 >> 0x20)
   t66 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t67 = (v5138 ^ v5116)
   t68 = (v5145 * v5105)
   t69 = (v5101 ^ v5152)
   t70 = (v5163 ^ v5156)
   t71 = (v5174 ^ v5172)
   t72 = (v5178 * v5172)
   t73 = (v5189 >> 0x3c)
   t74 = (v5198 >> 0x20)
   t75 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
   t76 = (v5207 ^ v5185)
   t77 = (v5214 * v5172)
   t78 = (v5221 ^ v5152)
   t79 = (v5232 ^ v5225)
   t80 = (v5234 | v5165)
   t81 = concat(0x0, ((v5276 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((v5276 == 1) ? 0x1 : 0x0) & 0x1))
   t83 = (v5289 ^ v5287)
   t84 = (v5291 * v5287)
   t85 = (v5302 >> 0x3c)
   t86 = (v5311 >> 0x20)
   t87 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
   t88 = (v5320 ^ v5298)
   t89 = (v5327 * v5287)
   t90 = (v5334 ^ v5152)
   t91 = concat(0x0, ((v5360 == 1) ? 0x1 : 0x0))
   t92 = (v5368 ^ v5366)
   t93 = (v5370 * v5366)
   t94 = (v5381 >> 0x3c)
   t95 = (v5390 >> 0x20)
   t96 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t97 = zext<?>(v5407)
   t98 = zext<?>(v5410)
   t99 = (v5399 ^ v5377)
  t100 = (v5418 * v5366)
  t101 = (v5425 ^ v5152)
  t102 = (v5446 - v4489)
  t103 = (v5448 - v5030)
  t104 = (v5456 - v5024)
  t105 = (v5464 - v5267)
  t106 = (v5480 + v5472)
  t107 = (v5511 + v5040)
  t108 = (v5519 + v5267)
  t109 = (v5535 + v5527)
  t110 = (v5482 * v5411)
  t111 = (v5537 + v5556)
  t112 = (v5590 - v5588)
  t113 = (v5609 * v5592)
  t114 = (v5616 + v5588)
  t115 = (v6087 | v6089)
  t116 = -(v6115)
  t117 = (v6161 | v6091)
  t118 = (v6168 * v6071)
  t119 = (v6061 + v6175)
  t120 = (v6079 - v6175)
  t121 = (v6071 - v6175)
  t122 = (v6179 + v6205)
  t123 = (v6217 - v6205)
  t124 = (v6219 * v6227)
  t125 = (v6229 + v6209)
  t126 = (v6254 - v6127)
  t127 = (v6350 - v6316)
  t128 = (v6352 - v6346)
  t129 = (v6368 + v6360)
  t130 = (v6370 * v6414)
  t131 = (v6414 * v6420)
  t132 = (v6420 - v6428)
  t133 = (v6440 + v6432)
  t134 = (v6454 | v6227)
  t135 = (v6456 | v6091)
  t136 = (v6470 + v6274)
  t137 = -(v6274)
  t138 = (v6480 * v6463)
  t139 = (v6488 + v6472)
  t140 = (v5438 - v6316)
  t141 = (v6513 - v6346)
  t142 = (v6521 - v6416)
  t143 = (v6537 + v6529)
  t144 = (v6555 + v6416)
  t145 = (v6571 + v6563)
  t146 = (v6539 * v6227)
  t147 = (v6573 + v6581)
  t148 = (v6432 - v6450)
  t149 = (v6643 + v6635)
  t150 = (v6645 * v6227)
  t151 = (v6665 + v6428)
  t152 = (v6673 + v6450)
  t153 = (v6681 + v6653)
  t154 = (v6697 + v6689)
  t155 = (v6699 + v5560)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2403)
  t220 = extract<55:48>(v2403)
  t221 = extract<47:40>(v2403)
  t222 = extract<39:32>(v2403)
  t223 = extract<31:24>(v2403)
  t224 = extract<23:16>(v2403)
  t225 = extract<15:8>(v2403)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v4497)
  t241 = extract<55:48>(v4497)
  t242 = extract<47:40>(v4497)
  t243 = extract<39:32>(v4497)
  t244 = extract<31:24>(v4497)
  t245 = extract<23:16>(v4497)
  t246 = extract<15:8>(v4497)
  t247 = extract<63:56>(v4814)
  t248 = extract<55:48>(v4814)
  t249 = extract<47:40>(v4814)
  t250 = extract<39:32>(v4814)
  t251 = extract<31:24>(v4814)
  t252 = extract<23:16>(v4814)
  t253 = extract<15:8>(v4814)
  t254 = extract<63:56>(v4827)
  t255 = extract<55:48>(v4827)
  t256 = extract<47:40>(v4827)
  t257 = extract<39:32>(v4827)
  t258 = extract<31:24>(v4827)
  t259 = extract<23:16>(v4827)
  t260 = extract<15:8>(v4827)
  t261 = (v4875 - v4882)
  t262 = (((v4744 == 1) ? 0x1 : 0x0) & 0x1)
  t263 = zext<?>(v4896)
  t264 = (extract<31:0>(v4894) & v4897)
  t265 = extract<63:56>(v4901)
  t266 = extract<55:48>(v4901)
  t267 = extract<47:40>(v4901)
  t268 = extract<39:32>(v4901)
  t269 = extract<31:24>(v4900)
  t270 = extract<23:16>(v4900)
  t271 = extract<15:8>(v4900)
  t272 = extract<63:56>(v4977)
  t273 = extract<55:48>(v4977)
  t274 = extract<47:40>(v4977)
  t275 = extract<39:32>(v4977)
  t276 = extract<31:24>(v4977)
  t277 = extract<23:16>(v4977)
  t278 = extract<15:8>(v4977)
  t279 = (v5338 - v5345)
  t280 = (((v5276 == 1) ? 0x1 : 0x0) & 0x1)
  t281 = zext<?>(v5406)
  t282 = (extract<31:0>(v5364) & v5407)
  t283 = extract<63:56>(v5411)
  t284 = extract<55:48>(v5411)
  t285 = extract<47:40>(v5411)
  t286 = extract<39:32>(v5411)
  t287 = extract<31:24>(v5410)
  t288 = extract<23:16>(v5410)
  t289 = extract<15:8>(v5410)
  t290 = extract<63:56>(v5560)
  t291 = extract<55:48>(v5560)
  t292 = extract<47:40>(v5560)
  t293 = extract<39:32>(v5560)
  t294 = extract<31:24>(v5560)
  t295 = extract<23:16>(v5560)
  t296 = extract<15:8>(v5560)
  t297 = extract<63:56>(v5972)
  t298 = extract<55:48>(v5972)
  t299 = extract<47:40>(v5972)
  t300 = extract<39:32>(v5972)
  t301 = extract<31:24>(v5972)
  t302 = extract<23:16>(v5972)
  t303 = extract<15:8>(v5972)
  t304 = extract<63:56>(v5620)
  t305 = extract<55:48>(v5620)
  t306 = extract<47:40>(v5620)
  t307 = extract<39:32>(v5620)
  t308 = extract<31:24>(v5620)
  t309 = extract<23:16>(v5620)
  t310 = extract<15:8>(v5620)
  t311 = extract<63:56>(v6091)
  t312 = extract<55:48>(v6091)
  t313 = extract<47:40>(v6091)
  t314 = extract<39:32>(v6091)
  t315 = extract<31:24>(v6091)
  t316 = extract<23:16>(v6091)
  t317 = extract<15:8>(v6091)
  t318 = extract<63:56>(v6233)
  t319 = extract<55:48>(v6233)
  t320 = extract<47:40>(v6233)
  t321 = extract<39:32>(v6233)
  t322 = extract<31:24>(v6233)
  t323 = extract<23:16>(v6233)
  t324 = extract<15:8>(v6233)
  t325 = extract<63:56>(v6492)
  t326 = extract<55:48>(v6492)
  t327 = extract<47:40>(v6492)
  t328 = extract<39:32>(v6492)
  t329 = extract<31:24>(v6492)
  t330 = extract<23:16>(v6492)
  t331 = extract<15:8>(v6492)
  t332 = extract<63:56>(v6585)
  t333 = extract<55:48>(v6585)
  t334 = extract<47:40>(v6585)
  t335 = extract<39:32>(v6585)
  t336 = extract<31:24>(v6585)
  t337 = extract<23:16>(v6585)
  t338 = extract<15:8>(v6585)
  t339 = extract<7:0>(v6773)
  t340 = (0x2 * extract<7:0>(v6773))
  t341 = (0x3 * extract<7:0>(v6773))
  t342 = (0x4 * extract<7:0>(v6773))
  t343 = (0x5 * extract<7:0>(v6773))
  t344 = (0x6 * extract<7:0>(v6773))
  t345 = (0x7 * extract<7:0>(v6773))
  t346 = (0x8 * extract<7:0>(v6773))
  t347 = (0x9 * extract<7:0>(v6773))
  t348 = (0xa * extract<7:0>(v6773))
  t349 = (0xb * extract<7:0>(v6773))
  t350 = (0xc * extract<7:0>(v6773))
  t351 = (0xd * extract<7:0>(v6773))
  t352 = (0xe * extract<7:0>(v6773))
  t353 = (0xf * extract<7:0>(v6773))
  t354 = (0x10 * extract<7:0>(v6773))
  t355 = (0x11 * extract<7:0>(v6773))
  t356 = (0x12 * extract<7:0>(v6773))
  t357 = (0x13 * extract<7:0>(v6773))
  t358 = (0x14 * extract<7:0>(v6773))
  t359 = (0x15 * extract<7:0>(v6773))
  t360 = (0x16 * extract<7:0>(v6773))
  t361 = (0x17 * extract<7:0>(v6773))
  t362 = (0x18 * extract<7:0>(v6773))
  t363 = (0x19 * extract<7:0>(v6773))
  t364 = (0x1a * extract<7:0>(v6773))
  t365 = (0x1b * extract<7:0>(v6773))
  t366 = (0x1c * extract<7:0>(v6773))
  t367 = (0x1d * extract<7:0>(v6773))
  t368 = (0x1e * extract<7:0>(v6773))
  t369 = (0x1f * extract<7:0>(v6773))
  t370 = (0x20 * extract<7:0>(v6773))
  t371 = (0x21 * extract<7:0>(v6773))
  t372 = (0x22 * extract<7:0>(v6773))
  t373 = (0x23 * extract<7:0>(v6773))
  t374 = (0x24 * extract<7:0>(v6773))
  t375 = (0x25 * extract<7:0>(v6773))
  t376 = (0x26 * extract<7:0>(v6773))
  t377 = (0x27 * extract<7:0>(v6773))
  t378 = (0x28 * extract<7:0>(v6773))
  t379 = (0x29 * extract<7:0>(v6773))
  t380 = (0x2a * extract<7:0>(v6773))
  t381 = (0x2b * extract<7:0>(v6773))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017b955: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140899ab5: mov rbp, rsp
    rbp = v2770;

    // 0x140899abf: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140899ac7: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140899acf: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140899b19: mov rcx, r11
    rcx = v2853;

    // 0x140899b2c: imul rax, rdx
    rax = v2884;

    // 0x140899b53: mov rsi, rdx
    rsi = v2927;

    // 0x140899b7a: imul rdx, rsi
    rdx = v2969;

    // 0x140899b99: mov rcx, r8
    rcx = v2794;

    // 0x140899baa: mov rax, rcx
    rax = v3031;

    // 0x140899bb0: mov rsi, rax
    rsi = v3042;

    // 0x140899bd8: mov r8, rdx
    r8 = v3080;

    // 0x140899bdb: add rax, rsi
    rax = v3047;

    // 0x140899c09: mov r12, rax
    r12 = v3086;

    // 0x140899c10: mov rsi, rax
    rsi = v3086;

    // 0x140899c50: mov rdx, rax
    rdx = v3086;

    // 0x140899cd9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3508;

    // 0x140899cf5: mov r15, qword ptr [rbp - 0x40]
    r15 = v2838;

    // 0x140899d06: imul rax, rcx
    rax = v3560;

    // 0x140899d0a: mov rbx, rcx
    rbx = v3553;

    // 0x140899d11: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x140899d62: imul rax, rcx
    rax = v3646;

    // 0x140899d7e: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x140899d82: mov rdi, rax
    rdi = v3698;

    // 0x140899d85: xor rdi, rdx
    rdi = v3696;

    // 0x140899d8c: mov rcx, rdi
    rcx = v3709;

    // 0x140899d93: mov rsi, rdi
    rsi = v3709;

    // 0x140899da7: mov r9, rax
    r9 = v3698;

    // 0x140899daa: mov r10, rax
    r10 = v3698;

    // 0x140899dad: xor r9, r8
    r9 = v3738;

    // 0x140899db4: mov rcx, r9
    rcx = v3751;

    // 0x140899dbb: mov rax, r9
    rax = v3751;

    // 0x140899ded: mov rdi, r10
    rdi = v3742;

    // 0x140899df0: xor rdi, rsi
    rdi = v3819;

    // 0x140899df7: mov rcx, rdi
    rcx = v3830;

    // 0x140899dfe: mov r8, rdi
    r8 = v3830;

    // 0x140899e29: mov r8, r10
    r8 = v3742;

    // 0x140899e2c: xor r8, rsi
    r8 = v3886;

    // 0x140899e33: mov rcx, r8
    rcx = v3897;

    // 0x140899e3a: mov r9, r8
    r9 = v3897;

    // 0x140899e6e: mov r8, r10
    r8 = v3742;

    // 0x140899e71: xor r8, rdi
    r8 = v3969;

    // 0x140899e78: mov rcx, r8
    rcx = v3980;

    // 0x140899e7f: mov r9, r8
    r9 = v3980;

    // 0x140899eae: mov r10, rax
    r10 = v4048;

    // 0x140899ebf: mov rdx, rax
    rdx = v4054;

    // 0x140899ec9: mov rcx, rdx
    rcx = v4067;

    // 0x140899ed0: mov rsi, rdx
    rsi = v4067;

    // 0x140899ee7: mov r9, rax
    r9 = v4054;

    // 0x140899ef1: mov rcx, r9
    rcx = v4114;

    // 0x140899ef8: mov rdx, r9
    rdx = v4114;

    // 0x140899f1a: mov r8, rax
    r8 = v4054;

    // 0x140899f24: mov rcx, r8
    rcx = v4176;

    // 0x140899f2b: mov r9, r8
    r9 = v4176;

    // 0x140899f59: mov rsi, r10
    rsi = v4052;

    // 0x140899f5f: mov r11, rsi
    r11 = v4243;

    // 0x140899f73: sub rsi, r10
    rsi = v4264;

    // 0x140899f76: imul rsi, rbx
    rsi = v4266;

    // 0x140899f8a: mov r8, rax
    r8 = v4054;

    // 0x140899f94: mov rcx, r8
    rcx = v4298;

    // 0x140899f9b: mov r9, r8
    r9 = v4298;

    // 0x140899fac: mov r8, r15
    r8 = v3551;

    // 0x140899fd1: mov r9, rdi
    r9 = v4370;

    // 0x140899fec: mov rcx, rax
    rcx = v4399;

    // 0x140899ff3: mov r8, rax
    r8 = v4399;

    // 0x14089a00e: mov rax, r11
    rax = v4251;

    // 0x14089a028: add rdx, rsi
    rdx = v4274;

    // 0x14089a02b: mov r15, qword ptr [r14 + 0x88]
    r15 = v2058;

    // 0x14089a03c: mov rdi, r15
    rdi = v4497;

    // 0x14089a03f: xor rdi, rax
    rdi = t1;

    // 0x14089a042: imul rdi, rax
    rdi = t2;

    // 0x14089a046: mov rcx, rdi
    rcx = v4510;

    // 0x14089a049: shr rcx, 0x3c
    rcx = t3;

    // 0x14089a04d: mov rsi, rdi
    rsi = v4510;

    // 0x14089a050: shr rsi, 0x20
    rsi = t4;

    // 0x14089a054: shr rsi, cl
    rsi = t5;

    // 0x14089a057: xor rsi, rdi
    rsi = t6;

    // 0x14089a064: mov r9, r15
    r9 = v4497;

    // 0x14089a067: xor r9, r8
    r9 = t7;

    // 0x14089a06a: imul r9, r8
    r9 = t8;

    // 0x14089a06e: mov rcx, r9
    rcx = v4557;

    // 0x14089a071: shr rcx, 0x3c
    rcx = t9;

    // 0x14089a075: mov rdi, r9
    rdi = v4557;

    // 0x14089a078: shr rdi, 0x20
    rdi = t10;

    // 0x14089a07c: shr rdi, cl
    rdi = t11;

    // 0x14089a07f: imul rsi, rax
    rsi = t12;

    // 0x14089a083: xor rdi, r9
    rdi = t13;

    // 0x14089a086: imul rdi, r8
    rdi = t14;

    // 0x14089a08a: xor rdi, rsi
    rdi = t15;

    // 0x14089a097: mov r8, r15
    r8 = v4497;

    // 0x14089a09a: xor r8, rax
    r8 = t16;

    // 0x14089a09d: imul r8, rax
    r8 = t17;

    // 0x14089a0a1: mov rcx, r8
    rcx = v4619;

    // 0x14089a0a4: shr rcx, 0x3c
    rcx = t18;

    // 0x14089a0a8: mov r9, r8
    r9 = v4619;

    // 0x14089a0ab: shr r9, 0x20
    r9 = t19;

    // 0x14089a0af: shr r9, cl
    r9 = t20;

    // 0x14089a0bc: xor rcx, rdi
    rcx = t21;

    // 0x14089a0bf: xor r9, r8
    r9 = t22;

    // 0x14089a0c2: imul r9, rax
    r9 = t23;

    // 0x14089a0c6: xor r9, rsi
    r9 = t24;

    // 0x14089a0d3: xor rdi, r9
    rdi = t25;

    // 0x14089a0d6: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x14089a0e1: mov r9, r10
    r9 = v4052;

    // 0x14089a0e8: lea r11, [rdx + r10]
    r11 = v4489;

    // 0x14089a101: imul r13, r8
    r13 = v4714;

    // 0x14089a105: or rdi, rcx
    rdi = t26;

    // 0x14089a108: sete bl
    rbx = t27;

    // 0x14089a115: mov r8, r15
    r8 = v4497;

    // 0x14089a11c: xor r8, rdi
    r8 = t28;

    // 0x14089a11f: imul r8, rdi
    r8 = t29;

    // 0x14089a123: mov rcx, r8
    rcx = v4770;

    // 0x14089a126: shr rcx, 0x3c
    rcx = t30;

    // 0x14089a12a: mov r10, r8
    r10 = v4770;

    // 0x14089a12d: shr r10, 0x20
    r10 = t31;

    // 0x14089a131: shr r10, cl
    r10 = t32;

    // 0x14089a134: mov rcx, r14
    rcx = v3579;

    // 0x14089a137: mov r14, qword ptr [r14]
    r14 = v2710;

    // 0x14089a13e: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x14089a146: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x14089a15b: mov r14, qword ptr [rbp - 0x28]
    r14 = v2997;

    // 0x14089a15f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3530;

    // 0x14089a167: xor r10, r8
    r10 = t33;

    // 0x14089a16a: imul r10, rdi
    r10 = t34;

    // 0x14089a16e: and bl, al
    rbx = t35;

    // 0x14089a170: xor r10, rsi
    r10 = t36;

    // 0x14089a185: sete dil
    rdi = t37;

    // 0x14089a189: movzx ecx, bl
    rcx = t38;

    // 0x14089a18c: and edi, ecx
    rdi = t39;

    // 0x14089a18e: mov rax, rdi
    rax = v4901;

    // 0x14089a19f: xor r15, rdi
    r15 = t40;

    // 0x14089a1a2: imul r15, rdi
    r15 = t41;

    // 0x14089a1a6: mov rcx, r15
    rcx = v4930;

    // 0x14089a1a9: shr rcx, 0x3c
    rcx = t42;

    // 0x14089a1ad: mov r10, r15
    r10 = v4930;

    // 0x14089a1b0: shr r10, 0x20
    r10 = t43;

    // 0x14089a1b4: shr r10, cl
    r10 = t44;

    // 0x14089a1b7: xor r10, r15
    r10 = t45;

    // 0x14089a1ba: imul r10, rdi
    r10 = t46;

    // 0x14089a1be: xor r10, rsi
    r10 = t47;

    // 0x14089a1c1: sub r10, r9
    r10 = v4970;

    // 0x14089a1c8: mov rcx, r10
    rcx = v4977;

    // 0x14089a1cb: sub rcx, rdx
    rcx = t48;

    // 0x14089a1ce: sub rcx, r13
    rcx = t49;

    // 0x14089a1db: add rdi, rcx
    rdi = t50;

    // 0x14089a1de: imul rdi, rax
    rdi = t51;

    // 0x14089a1e2: lea rax, [rdi + r13]
    rax = t52;

    // 0x14089a1e6: mov r9, r13
    r9 = v4735;

    // 0x14089a1e9: add r11, rax
    r11 = t53;

    // 0x14089a1ec: mov r13, rax
    r13 = v5028;

    // 0x14089a1f9: mov r14, qword ptr [rbp - 0x18]
    r14 = v4827;

    // 0x14089a1fd: mov rbx, r14
    rbx = v5044;

    // 0x14089a200: xor rbx, r10
    rbx = t54;

    // 0x14089a203: imul rbx, r10
    rbx = t55;

    // 0x14089a207: mov rcx, rbx
    rcx = v5055;

    // 0x14089a20a: shr rcx, 0x3c
    rcx = t56;

    // 0x14089a20e: mov r8, rbx
    r8 = v5055;

    // 0x14089a211: shr r8, 0x20
    r8 = t57;

    // 0x14089a215: shr r8, cl
    r8 = t58;

    // 0x14089a222: sub rsi, r11
    rsi = t59;

    // 0x14089a225: xor r8, rbx
    r8 = t60;

    // 0x14089a228: imul r8, r10
    r8 = t61;

    // 0x14089a236: mov rbx, r14
    rbx = v5044;

    // 0x14089a239: xor rbx, r10
    rbx = t62;

    // 0x14089a23c: imul rbx, r10
    rbx = t63;

    // 0x14089a240: mov rcx, rbx
    rcx = v5116;

    // 0x14089a243: shr rcx, 0x3c
    rcx = t64;

    // 0x14089a247: mov rax, rbx
    rax = v5116;

    // 0x14089a24a: shr rax, 0x20
    rax = t65;

    // 0x14089a24e: shr rax, cl
    rax = t66;

    // 0x14089a251: xor rax, rbx
    rax = t67;

    // 0x14089a254: imul rax, r10
    rax = t68;

    // 0x14089a258: xor r8, rax
    r8 = t69;

    // 0x14089a265: xor r10, r8
    r10 = t70;

    // 0x14089a272: mov rbx, r14
    rbx = v5044;

    // 0x14089a275: mov r15, r14
    r15 = v5044;

    // 0x14089a278: xor rbx, r8
    rbx = t71;

    // 0x14089a27b: imul rbx, r8
    rbx = t72;

    // 0x14089a27f: mov rcx, rbx
    rcx = v5185;

    // 0x14089a282: shr rcx, 0x3c
    rcx = t73;

    // 0x14089a286: mov r14, rbx
    r14 = v5185;

    // 0x14089a289: shr r14, 0x20
    r14 = t74;

    // 0x14089a28d: shr r14, cl
    r14 = t75;

    // 0x14089a290: xor r14, rbx
    r14 = t76;

    // 0x14089a293: imul r14, r8
    r14 = t77;

    // 0x14089a297: xor r14, rax
    r14 = t78;

    // 0x14089a2a4: xor rcx, r14
    rcx = t79;

    // 0x14089a2a7: mov r8, qword ptr [rbp - 0x30]
    r8 = v2796;

    // 0x14089a2ae: mov r14, qword ptr [rbp - 0x10]
    r14 = v2927;

    // 0x14089a2bd: imul rsi, r8
    rsi = v5086;

    // 0x14089a2c1: or rcx, r10
    rcx = t80;

    // 0x14089a2c4: sete r8b
    r8 = t81;

    // 0x14089a2c8: and r8b, r14b
    r8 = t82;

    // 0x14089a2d5: mov r14, r15
    r14 = v5176;

    // 0x14089a2d8: xor r14, r10
    r14 = t83;

    // 0x14089a2db: imul r14, r10
    r14 = t84;

    // 0x14089a2df: mov rcx, r14
    rcx = v5298;

    // 0x14089a2e2: shr rcx, 0x3c
    rcx = t85;

    // 0x14089a2e6: mov r12, r14
    r12 = v5298;

    // 0x14089a2e9: shr r12, 0x20
    r12 = t86;

    // 0x14089a2ed: shr r12, cl
    r12 = t87;

    // 0x14089a2f0: xor r12, r14
    r12 = t88;

    // 0x14089a2f3: imul r12, r10
    r12 = t89;

    // 0x14089a2f7: xor r12, rax
    r12 = t90;

    // 0x14089a30a: sete r10b
    r10 = t91;

    // 0x14089a30e: mov r14, r10
    r14 = v5362;

    // 0x14089a31b: mov r12, r15
    r12 = v5176;

    // 0x14089a31e: xor r12, r10
    r12 = t92;

    // 0x14089a321: imul r12, r10
    r12 = t93;

    // 0x14089a325: mov rcx, r12
    rcx = v5377;

    // 0x14089a328: shr rcx, 0x3c
    rcx = t94;

    // 0x14089a32c: mov r15, r12
    r15 = v5377;

    // 0x14089a32f: shr r15, 0x20
    r15 = t95;

    // 0x14089a333: shr r15, cl
    r15 = t96;

    // 0x14089a336: movzx ecx, r8b
    rcx = t97;

    // 0x14089a33a: and r14d, ecx
    r14 = t98;

    // 0x14089a33d: xor r15, r12
    r15 = t99;

    // 0x14089a340: imul r15, r10
    r15 = t100;

    // 0x14089a344: xor r15, rax
    r15 = t101;

    // 0x14089a347: mov r8, qword ptr [rbp - 0x20]
    r8 = v4052;

    // 0x14089a34b: sub r15, r8
    r15 = v5429;

    // 0x14089a34e: mov rax, r15
    rax = v5438;

    // 0x14089a351: sub rax, rdx
    rax = t102;

    // 0x14089a354: sub rax, r9
    rax = t103;

    // 0x14089a357: sub rax, rdi
    rax = t104;

    // 0x14089a35a: sub rax, rsi
    rax = t105;

    // 0x14089a367: add rcx, rax
    rcx = t106;

    // 0x14089a36a: mov rax, qword ptr [rbp - 0x40]
    rax = v4801;

    // 0x14089a36e: add rax, r8
    rax = v5490;

    // 0x14089a378: add rdx, r13
    rdx = t107;

    // 0x14089a37b: add rdx, rsi
    rdx = t108;

    // 0x14089a388: add rax, rdx
    rax = t109;

    // 0x14089a38f: imul rcx, r14
    rcx = t110;

    // 0x14089a393: add rax, rcx
    rax = t111;

    // 0x14089a39f: mov r13, qword ptr [rbp - 0x60]
    r13 = v4497;

    // 0x14089a3a3: mov rax, qword ptr [rbp - 0x68]
    rax = v4814;

    // 0x14089a3a7: sub rax, r13
    rax = t112;

    // 0x14089a3b0: or rdi, r14
    rdi = v5411;

    // 0x14089a3b3: imul rdi, rax
    rdi = t113;

    // 0x14089a3b7: add rdi, r13
    rdi = t114;

    // 0x14089a3ba: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x14089a3be: mov rax, rdx
    rax = v5628;

    // 0x14089a3e0: mov r13, rdx
    r13 = v5628;

    // 0x14089a3f1: add rsi, rcx
    rsi = v5641;

    // 0x14089a41d: mov rax, rsi
    rax = v5662;

    // 0x14089a424: mov r9, rsi
    r9 = v5662;

    // 0x14089a468: mov r10, rsi
    r10 = v5662;

    // 0x14089a4b2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3677;

    // 0x14089a4bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x14089a4c1: mov r8, qword ptr [rbp - 0x10]
    r8 = v5560;

    // 0x14089a50d: add r13, r11
    r13 = v6067;

    // 0x14089a517: mov rax, qword ptr [rbp - 0x28]
    rax = v4901;

    // 0x14089a51b: mov r10, qword ptr [rbp - 0x78]
    r10 = v4722;

    // 0x14089a51f: or rax, r10
    rax = t115;

    // 0x14089a534: mov r14, qword ptr [rbp - 0x18]
    r14 = v4827;

    // 0x14089a538: sub r9, r14
    r9 = t116;

    // 0x14089a53b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3553;

    // 0x14089a53f: imul r9, rcx
    r9 = v6117;

    // 0x14089a54d: sub rdx, qword ptr [rbp - 0x20]
    rdx = v6131;

    // 0x14089a551: imul rdx, rcx
    rdx = v6133;

    // 0x14089a566: imul rbx, rcx
    rbx = v6147;

    // 0x14089a56a: mov r8, qword ptr [rbp - 0x88]
    r8 = v4370;

    // 0x14089a571: or rcx, r8
    rcx = v6125;

    // 0x14089a574: or rcx, rax
    rcx = t117;

    // 0x14089a577: imul rcx, r13
    rcx = t118;

    // 0x14089a57b: add rsi, rcx
    rsi = t119;

    // 0x14089a57e: sub r11, rcx
    r11 = t120;

    // 0x14089a581: sub r13, rcx
    r13 = t121;

    // 0x14089a584: mov rax, qword ptr [rbp - 0x30]
    rax = v5254;

    // 0x14089a588: imul r11, rax
    r11 = v6187;

    // 0x14089a58c: add rsi, r11
    rsi = t122;

    // 0x14089a58f: mov rcx, r13
    rcx = v6195;

    // 0x14089a592: sub rcx, r11
    rcx = t123;

    // 0x14089a595: mov r13, qword ptr [rbp - 0x70]
    r13 = v5411;

    // 0x14089a599: imul rcx, r13
    rcx = t124;

    // 0x14089a59d: add rcx, rsi
    rcx = t125;

    // 0x14089a5a0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x14089a5ab: sub rdi, r14
    rdi = t116;

    // 0x14089a5ae: sub rdi, r9
    rdi = t126;

    // 0x14089a5b5: add rdi, r9
    rdi = v6127;

    // 0x14089a5b8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4243;

    // 0x14089a5c2: mov r12, qword ptr [rbp - 0x40]
    r12 = v4801;

    // 0x14089a5da: add rsi, rdx
    rsi = v6141;

    // 0x14089a5dd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4052;

    // 0x14089a5e1: add rdx, rsi
    rdx = v6316;

    // 0x14089a5f1: mov r11, r10
    r11 = v6089;

    // 0x14089a5f4: imul rcx, r10
    rcx = v6336;

    // 0x14089a5f8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4977;

    // 0x14089a5fc: sub rdx, rsi
    rdx = t127;

    // 0x14089a5ff: sub rdx, rcx
    rdx = t128;

    // 0x14089a60c: add r10, rdx
    r10 = t129;

    // 0x14089a620: sub rbx, rdx
    rbx = v6155;

    // 0x14089a630: imul r9, r11
    r9 = v6402;

    // 0x14089a634: mov r14, qword ptr [rbp - 0x28]
    r14 = v4901;

    // 0x14089a638: imul r10, r14
    r10 = t130;

    // 0x14089a63f: imul r14, rbx
    r14 = t131;

    // 0x14089a643: sub rbx, r14
    rbx = t132;

    // 0x14089a650: add r8, rbx
    r8 = t133;

    // 0x14089a653: imul r8, rax
    r8 = v6442;

    // 0x14089a657: mov r11, rax
    r11 = v6203;

    // 0x14089a65a: or r11, r13
    r11 = t134;

    // 0x14089a65d: or r11, qword ptr [rbp - 0x38]
    r11 = t135;

    // 0x14089a661: mov rax, qword ptr [rbp - 0x18]
    rax = v4827;

    // 0x14089a665: add rax, rdi
    rax = t136;

    // 0x14089a668: neg rdi
    rdi = t137;

    // 0x14089a66b: imul rdi, r11
    rdi = t138;

    // 0x14089a66f: add rdi, rax
    rdi = t139;

    // 0x14089a672: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x14089a67d: sub r15, rsi
    r15 = t140;

    // 0x14089a680: sub r15, rcx
    r15 = t141;

    // 0x14089a683: sub r15, r10
    r15 = t142;

    // 0x14089a690: add rax, r15
    rax = t143;

    // 0x14089a69a: add rsi, r10
    rsi = t144;

    // 0x14089a6a7: add rcx, rsi
    rcx = t145;

    // 0x14089a6aa: imul rax, r13
    rax = t146;

    // 0x14089a6ae: add rcx, rax
    rcx = t147;

    // 0x14089a6d3: mov r12, r11
    r12 = v6500;

    // 0x14089a6d6: sub rbx, r8
    rbx = t148;

    // 0x14089a6e3: add rax, rbx
    rax = t149;

    // 0x14089a6e6: imul rax, r13
    rax = t150;

    // 0x14089a6ea: add rdx, qword ptr [rbp - 0xb0]
    rdx = v3581;

    // 0x14089a6f4: add rdx, r14
    rdx = t151;

    // 0x14089a6f7: add rdx, r8
    rdx = t152;

    // 0x14089a6fa: add rdx, rax
    rdx = t153;

    // 0x14089a707: add rax, rdx
    rax = t154;

    // 0x14089a70a: add rax, qword ptr [rbp - 0x10]
    rax = t155;

    // 0x14089a715: pop rbp
    rbp = v2057;

    // 0x1403f1de1: mov rsp, r12
    rsp = v6633;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5620;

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
    rax = v6233;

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
    rdi = v6492;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f1df1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feecf = t177;
    *(uint8_t*)0x7fff001feece = t178;
    *(uint8_t*)0x7fff001feecd = t179;
    *(uint8_t*)0x7fff001feecc = t180;
    *(uint8_t*)0x7fff001feecb = t181;
    *(uint8_t*)0x7fff001feeca = t182;
    *(uint8_t*)0x7fff001feec9 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t198;
    *(uint8_t*)0x7fff001fef3e = t199;
    *(uint8_t*)0x7fff001fef3d = t200;
    *(uint8_t*)0x7fff001fef3c = t201;
    *(uint8_t*)0x7fff001fef3b = t202;
    *(uint8_t*)0x7fff001fef3a = t203;
    *(uint8_t*)0x7fff001fef39 = t204;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef97 = t219;
    *(uint8_t*)0x7fff001fef96 = t220;
    *(uint8_t*)0x7fff001fef95 = t221;
    *(uint8_t*)0x7fff001fef94 = t222;
    *(uint8_t*)0x7fff001fef93 = t223;
    *(uint8_t*)0x7fff001fef92 = t224;
    *(uint8_t*)0x7fff001fef91 = t225;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t226;
    *(uint8_t*)0x7fff001fef9e = t227;
    *(uint8_t*)0x7fff001fef9d = t228;
    *(uint8_t*)0x7fff001fef9c = t229;
    *(uint8_t*)0x7fff001fef9b = t230;
    *(uint8_t*)0x7fff001fef9a = t231;
    *(uint8_t*)0x7fff001fef99 = t232;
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
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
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

    // 0x1403d1833: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017b966: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017b977: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140899ab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140899aee: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8ea33620a2d6dda1;

    // 0x140899b01: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8ea33620a2d6dda2;

    // 0x140899b07: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2838;

    // 0x140899b15: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x140899b3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde4d405e7d7a6e9;

    // 0x140899b3d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140899b4d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde4d405e7d7a6ea;

    // 0x140899b56: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2927;

    // 0x140899b87: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x140899b95: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140899c05: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140899c20: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c29: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c6a: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c80: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c8c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899cc2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x51;
    *(uint8_t*)0x7fff001fed8e = 0x5a;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0x96;
    *(uint8_t*)0x7fff001fed8a = 0x27;
    *(uint8_t*)0x7fff001fed89 = 0xa3;
    *(uint64_t*)0x7fff001fed88 = v3480;

    // 0x140899cee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3530;

    // 0x140899d0d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3553;

    // 0x140899d1c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x55;
    *(uint8_t*)0x7fff001fed86 = 0x3e;
    *(uint8_t*)0x7fff001fed85 = 0xde;
    *(uint8_t*)0x7fff001fed84 = 0x72;
    *(uint8_t*)0x7fff001fed83 = 0x56;
    *(uint8_t*)0x7fff001fed82 = 0xfa;
    *(uint8_t*)0x7fff001fed81 = 0x8f;
    *(uint64_t*)0x7fff001fed80 = v3581;

    // 0x140899d2d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140899d3e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x33debee0830fb0da;

    // 0x140899d6d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x6e;
    *(uint8_t*)0x7fff001fed95 = 0x42;
    *(uint8_t*)0x7fff001fed94 = 0xf6;
    *(uint8_t*)0x7fff001fed93 = 0x45;
    *(uint8_t*)0x7fff001fed92 = 0xc7;
    *(uint8_t*)0x7fff001fed91 = 0xf1;
    *(uint64_t*)0x7fff001fed90 = v3677;

    // 0x140899e9d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7863aeea56ff7d15;

    // 0x140899f62: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4243;

    // 0x140899fbf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3e08e28d2fb2a5e2;

    // 0x140899fd4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4370;

    // 0x14089a007: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xe9;
    *(uint8_t*)0x7fff001fed9e = 0xc5;
    *(uint8_t*)0x7fff001fed9d = 0x39;
    *(uint8_t*)0x7fff001fed9c = 0x57;
    *(uint8_t*)0x7fff001fed9b = 0xb8;
    *(uint8_t*)0x7fff001fed9a = 0x40;
    *(uint8_t*)0x7fff001fed99 = 0xd3;
    *(uint64_t*)0x7fff001fed98 = v4439;

    // 0x14089a0e4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4052;

    // 0x14089a0fd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4722;

    // 0x14089a118: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t240;
    *(uint8_t*)0x7fff001fedd6 = t241;
    *(uint8_t*)0x7fff001fedd5 = t242;
    *(uint8_t*)0x7fff001fedd4 = t243;
    *(uint8_t*)0x7fff001fedd3 = t244;
    *(uint8_t*)0x7fff001fedd2 = t245;
    *(uint8_t*)0x7fff001fedd1 = t246;
    *(uint64_t*)0x7fff001fedd0 = v4497;

    // 0x14089a13a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x12;
    *(uint8_t*)0x7fff001fedf6 = 0x8f;
    *(uint8_t*)0x7fff001fedf5 = 0x36;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x8b;
    *(uint8_t*)0x7fff001fedf2 = 0xc4;
    *(uint8_t*)0x7fff001fedf1 = 0x55;
    *(uint64_t*)0x7fff001fedf0 = v4801;

    // 0x14089a142: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v4814;

    // 0x14089a14d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t254;
    *(uint8_t*)0x7fff001fee1e = t255;
    *(uint8_t*)0x7fff001fee1d = t256;
    *(uint8_t*)0x7fff001fee1c = t257;
    *(uint8_t*)0x7fff001fee1b = t258;
    *(uint8_t*)0x7fff001fee1a = t259;
    *(uint8_t*)0x7fff001fee19 = t260;
    *(uint64_t*)0x7fff001fee18 = v4827;

    // 0x14089a163: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4844;

    // 0x14089a17d: cmp r10, rcx
    *(bytes<0>*)<sym> = t261;

    // 0x14089a189: movzx ecx, bl
    *(bytes<0>*)<sym> = t262;
    *(bytes<0>*)<sym> = t263;

    // 0x14089a18c: and edi, ecx
    *(bytes<0>*)<sym> = t264;

    // 0x14089a191: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v4901;

    // 0x14089a1c4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t272;
    *(uint8_t*)0x7fff001fede6 = t273;
    *(uint8_t*)0x7fff001fede5 = t274;
    *(uint8_t*)0x7fff001fede4 = t275;
    *(uint8_t*)0x7fff001fede3 = t276;
    *(uint8_t*)0x7fff001fede2 = t277;
    *(uint8_t*)0x7fff001fede1 = t278;
    *(uint64_t*)0x7fff001fede0 = v4977;

    // 0x14089a2b9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5254;

    // 0x14089a307: cmp r12, rcx
    *(bytes<0>*)<sym> = t279;

    // 0x14089a336: movzx ecx, r8b
    *(bytes<0>*)<sym> = t280;
    *(bytes<0>*)<sym> = t281;

    // 0x14089a33a: and r14d, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x14089a371: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x12;
    *(uint8_t*)0x7fff001fedde = 0x8f;
    *(uint8_t*)0x7fff001feddd = 0x36;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x8b;
    *(uint8_t*)0x7fff001fedda = 0xc4;
    *(uint8_t*)0x7fff001fedd9 = 0x55;
    *(uint64_t*)0x7fff001fedd8 = v5492;

    // 0x14089a38b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t283;
    *(uint8_t*)0x7fff001fedc6 = t284;
    *(uint8_t*)0x7fff001fedc5 = t285;
    *(uint8_t*)0x7fff001fedc4 = t286;
    *(uint8_t*)0x7fff001fedc3 = t287;
    *(uint8_t*)0x7fff001fedc2 = t288;
    *(uint8_t*)0x7fff001fedc1 = t289;
    *(uint64_t*)0x7fff001fedc0 = v5411;

    // 0x14089a396: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v5560;

    // 0x14089a434: cmp r10d, 0xd2424a
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a440: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a47b: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a487: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a497: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a4a5: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a4c5: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t297;
    *(uint8_t*)0x7fff001fee46 = t298;
    *(uint8_t*)0x7fff001fee45 = t299;
    *(uint8_t*)0x7fff001fee44 = t300;
    *(uint8_t*)0x7fff001fee43 = t301;
    *(uint8_t*)0x7fff001fee42 = t302;
    *(uint8_t*)0x7fff001fee41 = t303;
    *(uint64_t*)0x7fff001fee40 = v5972;

    // 0x14089a4c8: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
    *(uint64_t*)0x7fff001fee48 = v5620;

    // 0x14089a522: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v6091;

    // 0x14089a5a4: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
    *(uint64_t*)0x7fff001fef30 = v6233;

    // 0x14089a676: mov qword ptr [r11 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
    *(uint64_t*)0x7fff001fef98 = v6492;

    // 0x14089a6b1: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t332;
    *(uint8_t*)0x7fff001fefde = t333;
    *(uint8_t*)0x7fff001fefdd = t334;
    *(uint8_t*)0x7fff001fefdc = t335;
    *(uint8_t*)0x7fff001fefdb = t336;
    *(uint8_t*)0x7fff001fefda = t337;
    *(uint8_t*)0x7fff001fefd9 = t338;
    *(uint64_t*)0x7fff001fefd8 = v6585;

    // 0x14089a6cc: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x38;
    *(uint8_t*)0x7fff001fefe6 = 0xc3;
    *(uint8_t*)0x7fff001fefe5 = 0x2f;
    *(uint8_t*)0x7fff001fefe4 = 0x40;
    *(uint8_t*)0x7fff001fefe3 = 0xc4;
    *(uint8_t*)0x7fff001fefe2 = 0xb8;
    *(uint8_t*)0x7fff001fefe1 = 0x77;
    *(uint64_t*)0x7fff001fefe0 = v6614;

    // 0x1403f1de4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1de9;

    // 0x1403f1df1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x1403f1df5;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t339;
    *(uint8_t*)0x515a08d09627a36c = t339;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t340;
    *(uint8_t*)0x515a08d09627a36c = t340;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t341;
    *(uint8_t*)0x515a08d09627a36c = t341;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t342;
    *(uint8_t*)0x515a08d09627a36c = t342;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t343;
    *(uint8_t*)0x515a08d09627a36c = t343;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t344;
    *(uint8_t*)0x515a08d09627a36c = t344;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t345;
    *(uint8_t*)0x515a08d09627a36c = t345;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t346;
    *(uint8_t*)0x515a08d09627a36c = t346;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t347;
    *(uint8_t*)0x515a08d09627a36c = t347;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t348;
    *(uint8_t*)0x515a08d09627a36c = t348;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t349;
    *(uint8_t*)0x515a08d09627a36c = t349;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t350;
    *(uint8_t*)0x515a08d09627a36c = t350;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t351;
    *(uint8_t*)0x515a08d09627a36c = t351;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t352;
    *(uint8_t*)0x515a08d09627a36c = t352;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t353;
    *(uint8_t*)0x515a08d09627a36c = t353;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t354;
    *(uint8_t*)0x515a08d09627a36c = t354;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t355;
    *(uint8_t*)0x515a08d09627a36c = t355;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t356;
    *(uint8_t*)0x515a08d09627a36c = t356;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t357;
    *(uint8_t*)0x515a08d09627a36c = t357;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t358;
    *(uint8_t*)0x515a08d09627a36c = t358;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t359;
    *(uint8_t*)0x515a08d09627a36c = t359;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t360;
    *(uint8_t*)0x515a08d09627a36c = t360;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t361;
    *(uint8_t*)0x515a08d09627a36c = t361;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t362;
    *(uint8_t*)0x515a08d09627a36c = t362;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t363;
    *(uint8_t*)0x515a08d09627a36c = t363;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t364;
    *(uint8_t*)0x515a08d09627a36c = t364;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t365;
    *(uint8_t*)0x515a08d09627a36c = t365;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t366;
    *(uint8_t*)0x515a08d09627a36c = t366;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t367;
    *(uint8_t*)0x515a08d09627a36c = t367;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t368;
    *(uint8_t*)0x515a08d09627a36c = t368;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t369;
    *(uint8_t*)0x515a08d09627a36c = t369;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t370;
    *(uint8_t*)0x515a08d09627a36c = t370;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t371;
    *(uint8_t*)0x515a08d09627a36c = t371;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t372;
    *(uint8_t*)0x515a08d09627a36c = t372;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t373;
    *(uint8_t*)0x515a08d09627a36c = t373;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t374;
    *(uint8_t*)0x515a08d09627a36c = t374;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t375;
    *(uint8_t*)0x515a08d09627a36c = t375;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t376;
    *(uint8_t*)0x515a08d09627a36c = t376;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t377;
    *(uint8_t*)0x515a08d09627a36c = t377;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t378;
    *(uint8_t*)0x515a08d09627a36c = t378;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t379;
    *(uint8_t*)0x515a08d09627a36c = t379;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t380;
    *(uint8_t*)0x515a08d09627a36c = t380;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t381;
    *(uint8_t*)0x515a08d09627a36c = t381;
```
