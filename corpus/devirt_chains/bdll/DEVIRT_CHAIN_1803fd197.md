# Devirtualized pseudocode — chain bdll_1803fd197

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd197` |
| seed | `0xb9929003445ea5d0` |
| insns_emulated | `1341` |
| expected_insns | `1115` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1197 |
| raw mem_writes | 1469 |
| stmts after lifting | 2666 |
| constant-only writes before fold | 1706 |
| constant-only writes after fold  | 1706 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 1056 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x1e7811899b895d08
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2978)
    t2 = -(v3573)
    t3 = (v3841 + v3573)
    t4 = (v4637 - v4600)
    t5 = (v4628 + v4639)
    t6 = (v4647 - v4622)
    t7 = (v4663 + v4655)
    t8 = (v4675 + v4639)
    t9 = (v4682 - v4622)
   t10 = (v4696 - v4692)
   t11 = (v4712 + v4704)
   t12 = (v4724 + v4692)
   t13 = (v4836 + v4635)
   t14 = (v4843 - v4810)
   t15 = (v4862 - v4830)
   t16 = (v4878 + v4870)
   t17 = (v4888 + v4898)
   t18 = (v5026 - v4612)
   t19 = (v5019 + v5028)
   t20 = (v5044 + v5036)
   t21 = (v5097 + v5028)
   t22 = (v5112 + v5104)
   t23 = (v5154 + v5028)
   t24 = (v5169 + v5161)
   t25 = (v5211 + v5028)
   t26 = (v5226 + v5218)
   t27 = (v7413 - v7411)
   t28 = (v7423 + v7415)
   t29 = (v7442 + v7411)
   t30 = (v7478 - v7480)
   t31 = (v7523 - v7480)
   t32 = (v7480 + v7515)
   t33 = (v7530 - v7515)
   t34 = (v7554 + v7546)
   t35 = (v7564 + v7538)
   t36 = (v7595 - v7587)
   t37 = (v7587 + v2945)
   t38 = (v7621 + v7613)
   t39 = (v7623 + v7631)
   t40 = (v7656 - v7663)
   t41 = (v7673 + v7665)
   t42 = (v7683 + v7663)
   t43 = (v8492 * v8490)
   t44 = (v8498 >> 0x20)
   t45 = (v8507 >> 0x3c)
   t46 = (v8500 >> (zext<64>(extract<7:0>(v8509)) & 0x3f))
   t47 = (v8516 ^ v8494)
   t48 = (v8523 * v8490)
   t49 = (v8530 ^ v8488)
   t50 = (v8555 * v8534)
   t51 = (v8561 ^ v8557)
   t52 = (v8482 << (zext<64>(extract<7:0>(v8563)) & 0x3f))
   t53 = (v8593 * v8534)
   t54 = (v8599 ^ v8488)
   t55 = (v8601 ^ v8595)
   t56 = (v8615 * v8534)
   t57 = (v8621 - v8617)
   t58 = (v8681 * v8679)
   t59 = (v8687 >> 0x20)
   t60 = (v8696 >> 0x3c)
   t61 = (v8689 >> (zext<64>(extract<7:0>(v8698)) & 0x3f))
   t62 = (v8683 ^ v8705)
   t63 = (v8720 * v8679)
   t64 = (v8727 ^ v8677)
   t65 = (v8744 * v8731)
   t66 = (v8750 ^ v8746)
   t67 = (v8740 * v8731)
   t68 = (v8677 ^ v8738)
   t69 = (v8772 ^ v8768)
   t70 = (v8742 * v8731)
   t71 = (v8790 - v8786)
   t72 = (v8903 * v8901)
   t73 = (v8909 >> 0x20)
   t74 = (v8918 >> 0x3c)
   t75 = (v8911 >> (zext<64>(extract<7:0>(v8920)) & 0x3f))
   t76 = (v8927 ^ v8905)
   t77 = (v8934 * v8901)
   t78 = (v8941 ^ v8899)
   t79 = (v8952 * v8945)
   t80 = -(v8954)
   t81 = (v8970 * v8945)
   t82 = -(v8972)
   t83 = (v8988 * v8945)
   t84 = -(v8990)
   t85 = (v9006 * v8945)
   t86 = -(v9008)
   t87 = (v9024 * v8945)
   t88 = (v9030 ^ v8899)
   t89 = (v9032 ^ v9026)
   t90 = (v9046 * v8945)
   t91 = (v9052 - v9048)
   t92 = (v9116 * v9114)
   t93 = (v9122 >> 0x20)
   t94 = (v9131 >> 0x3c)
   t95 = (v9124 >> (zext<64>(extract<7:0>(v9133)) & 0x3f))
   t96 = (v9140 ^ v9118)
   t97 = (v9147 * v9114)
   t98 = (v9154 ^ v9039)
   t99 = (v9165 * v9158)
  t100 = (v9171 ^ v9167)
  t101 = (v9180 * v9158)
  t102 = (v9186 ^ v9182)
  t103 = (v9195 * v9158)
  t104 = (v9201 ^ v9197)
  t105 = extract<63:56>(v2059)
  t106 = extract<55:48>(v2059)
  t107 = extract<47:40>(v2059)
  t108 = extract<39:32>(v2059)
  t109 = extract<31:24>(v2059)
  t110 = extract<23:16>(v2059)
  t111 = extract<15:8>(v2059)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2048)
  t127 = extract<55:48>(v2048)
  t128 = extract<47:40>(v2048)
  t129 = extract<39:32>(v2048)
  t130 = extract<31:24>(v2048)
  t131 = extract<23:16>(v2048)
  t132 = extract<15:8>(v2048)
  t133 = extract<63:56>(v2049)
  t134 = extract<55:48>(v2049)
  t135 = extract<47:40>(v2049)
  t136 = extract<39:32>(v2049)
  t137 = extract<31:24>(v2049)
  t138 = extract<23:16>(v2049)
  t139 = extract<15:8>(v2049)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2247)
  t162 = extract<55:48>(v2247)
  t163 = extract<47:40>(v2247)
  t164 = extract<39:32>(v2247)
  t165 = extract<31:24>(v2247)
  t166 = extract<23:16>(v2247)
  t167 = extract<15:8>(v2247)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2057)
  t183 = extract<55:48>(v2057)
  t184 = extract<47:40>(v2057)
  t185 = extract<39:32>(v2057)
  t186 = extract<31:24>(v2057)
  t187 = extract<23:16>(v2057)
  t188 = extract<15:8>(v2057)
  t189 = extract<63:56>(v2999)
  t190 = extract<55:48>(v2999)
  t191 = extract<47:40>(v2999)
  t192 = extract<39:32>(v2999)
  t193 = extract<31:24>(v2999)
  t194 = extract<23:16>(v2999)
  t195 = extract<15:8>(v2999)
  t196 = extract<63:56>(v3443)
  t197 = extract<55:48>(v3443)
  t198 = extract<47:40>(v3443)
  t199 = extract<39:32>(v3443)
  t200 = extract<31:24>(v3443)
  t201 = extract<23:16>(v3443)
  t202 = extract<15:8>(v3443)
  t203 = extract<63:56>(v3469)
  t204 = extract<55:48>(v3469)
  t205 = extract<47:40>(v3469)
  t206 = extract<39:32>(v3469)
  t207 = extract<31:24>(v3469)
  t208 = extract<23:16>(v3469)
  t209 = extract<15:8>(v3469)
  t210 = extract<63:56>(v3482)
  t211 = extract<55:48>(v3482)
  t212 = extract<47:40>(v3482)
  t213 = extract<39:32>(v3482)
  t214 = extract<31:24>(v3482)
  t215 = extract<23:16>(v3482)
  t216 = extract<15:8>(v3482)
  t217 = extract<63:56>(v3495)
  t218 = extract<55:48>(v3495)
  t219 = extract<47:40>(v3495)
  t220 = extract<39:32>(v3495)
  t221 = extract<31:24>(v3495)
  t222 = extract<23:16>(v3495)
  t223 = extract<15:8>(v3495)
  t224 = extract<63:56>(v3508)
  t225 = extract<55:48>(v3508)
  t226 = extract<47:40>(v3508)
  t227 = extract<39:32>(v3508)
  t228 = extract<31:24>(v3508)
  t229 = extract<23:16>(v3508)
  t230 = extract<15:8>(v3508)
  t231 = extract<63:56>(v3845)
  t232 = extract<55:48>(v3845)
  t233 = extract<47:40>(v3845)
  t234 = extract<39:32>(v3845)
  t235 = extract<31:24>(v3845)
  t236 = extract<23:16>(v3845)
  t237 = extract<15:8>(v3845)
  t238 = extract<63:56>(v4843)
  t239 = extract<55:48>(v4843)
  t240 = extract<47:40>(v4843)
  t241 = extract<39:32>(v4843)
  t242 = extract<31:24>(v4843)
  t243 = extract<23:16>(v4843)
  t244 = extract<15:8>(v4843)
  t245 = extract<63:56>(v4902)
  t246 = extract<55:48>(v4902)
  t247 = extract<47:40>(v4902)
  t248 = extract<39:32>(v4902)
  t249 = extract<31:24>(v4902)
  t250 = extract<23:16>(v4902)
  t251 = extract<15:8>(v4902)
  t252 = extract<63:56>(v4921)
  t253 = extract<55:48>(v4921)
  t254 = extract<47:40>(v4921)
  t255 = extract<39:32>(v4921)
  t256 = extract<31:24>(v4921)
  t257 = extract<23:16>(v4921)
  t258 = extract<15:8>(v4921)
  t259 = extract<63:56>(v5046)
  t260 = extract<55:48>(v5046)
  t261 = extract<47:40>(v5046)
  t262 = extract<39:32>(v5046)
  t263 = extract<31:24>(v5046)
  t264 = extract<23:16>(v5046)
  t265 = extract<15:8>(v5046)
  t266 = extract<63:56>(v5511)
  t267 = extract<55:48>(v5511)
  t268 = extract<47:40>(v5511)
  t269 = extract<39:32>(v5511)
  t270 = extract<31:24>(v5511)
  t271 = extract<23:16>(v5511)
  t272 = extract<15:8>(v5511)
  t273 = extract<63:56>(v5526)
  t274 = extract<55:48>(v5526)
  t275 = extract<47:40>(v5526)
  t276 = extract<39:32>(v5526)
  t277 = extract<31:24>(v5526)
  t278 = extract<23:16>(v5526)
  t279 = extract<15:8>(v5526)
  t280 = extract<63:56>(v5541)
  t281 = extract<55:48>(v5541)
  t282 = extract<47:40>(v5541)
  t283 = extract<39:32>(v5541)
  t284 = extract<31:24>(v5541)
  t285 = extract<23:16>(v5541)
  t286 = extract<15:8>(v5541)
  t287 = extract<63:56>(v5556)
  t288 = extract<55:48>(v5556)
  t289 = extract<47:40>(v5556)
  t290 = extract<39:32>(v5556)
  t291 = extract<31:24>(v5556)
  t292 = extract<23:16>(v5556)
  t293 = extract<15:8>(v5556)
  t294 = extract<63:56>(v7446)
  t295 = extract<55:48>(v7446)
  t296 = extract<47:40>(v7446)
  t297 = extract<39:32>(v7446)
  t298 = extract<31:24>(v7446)
  t299 = extract<23:16>(v7446)
  t300 = extract<15:8>(v7446)
  t301 = extract<63:56>(v7568)
  t302 = extract<55:48>(v7568)
  t303 = extract<47:40>(v7568)
  t304 = extract<39:32>(v7568)
  t305 = extract<31:24>(v7568)
  t306 = extract<23:16>(v7568)
  t307 = extract<15:8>(v7568)
  t308 = extract<63:56>(v7635)
  t309 = extract<55:48>(v7635)
  t310 = extract<47:40>(v7635)
  t311 = extract<39:32>(v7635)
  t312 = extract<31:24>(v7635)
  t313 = extract<23:16>(v7635)
  t314 = extract<15:8>(v7635)
  t315 = extract<63:56>(v7687)
  t316 = extract<55:48>(v7687)
  t317 = extract<47:40>(v7687)
  t318 = extract<39:32>(v7687)
  t319 = extract<31:24>(v7687)
  t320 = extract<23:16>(v7687)
  t321 = extract<15:8>(v7687)
  t322 = extract<63:56>(v8346)
  t323 = extract<55:48>(v8346)
  t324 = extract<47:40>(v8346)
  t325 = extract<39:32>(v8346)
  t326 = extract<31:24>(v8346)
  t327 = extract<23:16>(v8346)
  t328 = extract<15:8>(v8346)
  t329 = extract<63:56>(v8350)
  t330 = extract<55:48>(v8350)
  t331 = extract<47:40>(v8350)
  t332 = extract<39:32>(v8350)
  t333 = extract<31:24>(v8350)
  t334 = extract<23:16>(v8350)
  t335 = extract<15:8>(v8350)
  t336 = extract<63:56>(v8366)
  t337 = extract<55:48>(v8366)
  t338 = extract<47:40>(v8366)
  t339 = extract<39:32>(v8366)
  t340 = extract<31:24>(v8366)
  t341 = extract<23:16>(v8366)
  t342 = extract<15:8>(v8366)
  t343 = extract<63:56>(v8324)
  t344 = extract<55:48>(v8324)
  t345 = extract<47:40>(v8324)
  t346 = extract<39:32>(v8324)
  t347 = extract<31:24>(v8324)
  t348 = extract<23:16>(v8324)
  t349 = extract<15:8>(v8324)
  t350 = extract<63:56>(v8358)
  t351 = extract<55:48>(v8358)
  t352 = extract<47:40>(v8358)
  t353 = extract<39:32>(v8358)
  t354 = extract<31:24>(v8358)
  t355 = extract<23:16>(v8358)
  t356 = extract<15:8>(v8358)
  t357 = -(v8482)
  t358 = extract<63:56>(v8486)
  t359 = extract<55:48>(v8486)
  t360 = extract<47:40>(v8486)
  t361 = extract<39:32>(v8486)
  t362 = extract<31:24>(v8486)
  t363 = extract<23:16>(v8486)
  t364 = extract<15:8>(v8486)
  t365 = extract<63:56>(v8586)
  t366 = extract<55:48>(v8586)
  t367 = extract<47:40>(v8586)
  t368 = extract<39:32>(v8586)
  t369 = extract<31:24>(v8586)
  t370 = extract<23:16>(v8586)
  t371 = extract<15:8>(v8586)
  t372 = (v8631 - v8752)
  t373 = extract<63:56>(v8488)
  t374 = extract<55:48>(v8488)
  t375 = extract<47:40>(v8488)
  t376 = extract<39:32>(v8488)
  t377 = extract<31:24>(v8488)
  t378 = extract<23:16>(v8488)
  t379 = extract<15:8>(v8488)
  t380 = extract<63:56>(v8534)
  t381 = extract<55:48>(v8534)
  t382 = extract<47:40>(v8534)
  t383 = extract<39:32>(v8534)
  t384 = extract<31:24>(v8534)
  t385 = extract<23:16>(v8534)
  t386 = extract<15:8>(v8534)
  t387 = extract<63:56>(v8813)
  t388 = extract<55:48>(v8813)
  t389 = extract<47:40>(v8813)
  t390 = extract<39:32>(v8813)
  t391 = extract<31:24>(v8813)
  t392 = extract<23:16>(v8813)
  t393 = extract<15:8>(v8813)
  t394 = extract<63:56>(v8810)
  t395 = extract<55:48>(v8810)
  t396 = extract<47:40>(v8810)
  t397 = extract<39:32>(v8810)
  t398 = extract<31:24>(v8810)
  t399 = extract<23:16>(v8810)
  t400 = extract<15:8>(v8810)
  t401 = extract<63:56>(v8484)
  t402 = extract<55:48>(v8484)
  t403 = extract<47:40>(v8484)
  t404 = extract<39:32>(v8484)
  t405 = extract<31:24>(v8484)
  t406 = extract<23:16>(v8484)
  t407 = extract<15:8>(v8484)
  t408 = extract<63:56>(v8897)
  t409 = extract<55:48>(v8897)
  t410 = extract<47:40>(v8897)
  t411 = extract<39:32>(v8897)
  t412 = extract<31:24>(v8897)
  t413 = extract<23:16>(v8897)
  t414 = extract<15:8>(v8897)
  t415 = extract<63:56>(v8899)
  t416 = extract<55:48>(v8899)
  t417 = extract<47:40>(v8899)
  t418 = extract<39:32>(v8899)
  t419 = extract<31:24>(v8899)
  t420 = extract<23:16>(v8899)
  t421 = extract<15:8>(v8899)
  t422 = (v9188 & v9173)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1ee1e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811bcf8a: mov rbp, rsp
    rbp = v2770;

    // 0x1811bcf94: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1811bcfa3: sub rax, rcx
    rax = v2794;

    // 0x1811bcfa6: mov rdi, rax
    rdi = v2796;

    // 0x1811bcfad: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1811bcfff: imul r13, rdi
    r13 = v2804;

    // 0x1811bd030: mov r8, rdx
    r8 = v2817;

    // 0x1811bd04b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1811bd053: add rax, rdx
    rax = t1;

    // 0x1811bd067: mov rsi, rcx
    rsi = v2792;

    // 0x1811bd06a: mov rax, rcx
    rax = v2792;

    // 0x1811bd074: mov rdi, rcx
    rdi = v2792;

    // 0x1811bd086: mov r11, rax
    r11 = v3062;

    // 0x1811bd0a1: mov r10, rcx
    r10 = v2792;

    // 0x1811bd0a4: xor r10, r9
    r10 = v3096;

    // 0x1811bd0ab: mov rdx, r10
    rdx = v3107;

    // 0x1811bd0ba: mov r14, r10
    r14 = v3107;

    // 0x1811bd0c5: shr r14, cl
    r14 = v3139;

    // 0x1811bd0c8: or rdi, r11
    rdi = v3066;

    // 0x1811bd0cb: mov r15, r12
    r15 = v2673;

    // 0x1811bd0d8: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd0db: xor rdx, r12
    rdx = v3164;

    // 0x1811bd0e2: mov rbx, rdx
    rbx = v3175;

    // 0x1811bd0e9: mov r11, rdx
    r11 = v3175;

    // 0x1811bd0f4: shr r11, cl
    r11 = v3192;

    // 0x1811bd112: mov r10, rsi
    r10 = v3020;

    // 0x1811bd115: xor r10, r9
    r10 = v3237;

    // 0x1811bd11c: mov rdx, r10
    rdx = v3248;

    // 0x1811bd123: mov rbx, r10
    rbx = v3248;

    // 0x1811bd177: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd17a: xor rdx, r9
    rdx = v3347;

    // 0x1811bd181: mov rbx, rdx
    rbx = v3358;

    // 0x1811bd188: mov r12, rdx
    r12 = v3358;

    // 0x1811bd1b4: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1811bd1be: mov rcx, qword ptr [r15 + 0x38]
    rcx = v2050;

    // 0x1811bd1c9: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1811bd1d4: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x1811bd1df: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x1811bd1ed: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v2051;

    // 0x1811bd1fb: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2058;

    // 0x1811bd23b: mov r12, qword ptr [r15 + 0x178]
    r12 = v2057;

    // 0x1811bd272: mov r9, rcx
    r9 = v3616;

    // 0x1811bd28e: add r11, rdi
    r11 = v3155;

    // 0x1811bd29b: imul rdi, r8
    rdi = v3669;

    // 0x1811bd29f: mov r14, r8
    r14 = v3657;

    // 0x1811bd2b3: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd2bc: mov r10, rsi
    r10 = v3020;

    // 0x1811bd2c6: mov r13, rdx
    r13 = v3698;

    // 0x1811bd2da: add rax, rcx
    rax = v3752;

    // 0x1811bd2e0: mov rcx, rsi
    rcx = v3020;

    // 0x1811bd2ec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2866;

    // 0x1811bd2f0: imul rax, rdx
    rax = v3775;

    // 0x1811bd2fa: mov rax, rsi
    rax = v3020;

    // 0x1811bd2fd: sub rax, r12
    rax = t2;

    // 0x1811bd300: imul rax, rdx
    rax = v3833;

    // 0x1811bd304: add rax, r12
    rax = t3;

    // 0x1811bd307: mov r15, qword ptr [rbp - 0x48]
    r15 = v2836;

    // 0x1811bd30b: imul rcx, r15
    rcx = v3815;

    // 0x1811bd31a: sub rdi, rsi
    rdi = v3870;

    // 0x1811bd321: mov r8, qword ptr [rbp - 0x40]
    r8 = v2796;

    // 0x1811bd325: sub r8, rdi
    r8 = v3884;

    // 0x1811bd328: add rdi, rsi
    rdi = v3020;

    // 0x1811bd32b: imul r8, r14
    r8 = v3886;

    // 0x1811bd347: sub r12, rdi
    r12 = v3919;

    // 0x1811bd34a: add r12, rax
    r12 = v3951;

    // 0x1811bd350: imul r12, rdx
    r12 = v3967;

    // 0x1811bd354: mov r14, rdx
    r14 = v3809;

    // 0x1811bd357: lea r11, [rdi + r8]
    r11 = v3902;

    // 0x1811bd35e: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd36a: mov rax, rsi
    rax = v3020;

    // 0x1811bd37c: mov r13, rax
    r13 = v4028;

    // 0x1811bd383: or rbx, r13
    rbx = v3995;

    // 0x1811bd386: mov r13, rdx
    r13 = v3991;

    // 0x1811bd3a9: sub rax, rdi
    rax = v4094;

    // 0x1811bd3b0: add rax, rcx
    rax = v4101;

    // 0x1811bd3c3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2817;

    // 0x1811bd3ca: mov r9, rdx
    r9 = v3991;

    // 0x1811bd3cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3456;

    // 0x1811bd3d7: mov rsi, r9
    rsi = v4155;

    // 0x1811bd3fa: imul r8, r14
    r8 = v4175;

    // 0x1811bd401: imul rax, r15
    rax = v4132;

    // 0x1811bd40d: mov rdi, rdx
    rdi = v3991;

    // 0x1811bd417: mov rax, r8
    rax = v4228;

    // 0x1811bd42b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3044;

    // 0x1811bd43c: or rcx, rax
    rcx = v4247;

    // 0x1811bd446: mov rax, rbx
    rax = v4288;

    // 0x1811bd44c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3616;

    // 0x1811bd45b: mov rsi, r11
    rsi = v4306;

    // 0x1811bd461: add rcx, rax
    rcx = v4281;

    // 0x1811bd464: sub rsi, rax
    rsi = v4310;

    // 0x1811bd467: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd46e: imul rsi, r15
    rsi = v4326;

    // 0x1811bd491: or rcx, rax
    rcx = v4363;

    // 0x1811bd494: mov rax, rbx
    rax = v4288;

    // 0x1811bd49e: mov rsi, r11
    rsi = v4306;

    // 0x1811bd4a4: add rcx, rax
    rcx = v4395;

    // 0x1811bd4a7: sub rsi, rax
    rsi = v4418;

    // 0x1811bd4aa: imul rsi, r15
    rsi = v4434;

    // 0x1811bd4d7: or r10, r8
    r10 = v4472;

    // 0x1811bd4da: mov rax, r11
    rax = v4306;

    // 0x1811bd4e0: imul rax, qword ptr [rbp - 0x18]
    rax = v4511;

    // 0x1811bd4f9: mov rax, qword ptr [rbp - 0x40]
    rax = v3906;

    // 0x1811bd504: mov rcx, rax
    rcx = v4547;

    // 0x1811bd507: mov rax, r14
    rax = v4262;

    // 0x1811bd511: or rax, rcx
    rax = v4562;

    // 0x1811bd51b: add rbx, rax
    rbx = v4581;

    // 0x1811bd51e: mov r14, rax
    r14 = v4581;

    // 0x1811bd521: mov r10, r11
    r10 = v4306;

    // 0x1811bd524: mov r12, r11
    r12 = v4306;

    // 0x1811bd52a: imul r10, r15
    r10 = v4614;

    // 0x1811bd53b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3482;

    // 0x1811bd542: mov rcx, rdi
    rcx = v4635;

    // 0x1811bd545: sub rcx, rbx
    rcx = t4;

    // 0x1811bd548: add rax, rcx
    rax = t5;

    // 0x1811bd54b: sub rax, r10
    rax = t6;

    // 0x1811bd558: add rdx, rax
    rdx = t7;

    // 0x1811bd568: add rax, rcx
    rax = t8;

    // 0x1811bd56b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2866;

    // 0x1811bd56f: imul rdx, rsi
    rdx = v4665;

    // 0x1811bd573: sub rax, r10
    rax = t9;

    // 0x1811bd576: sub rax, rdx
    rax = t10;

    // 0x1811bd583: add rcx, rax
    rcx = t11;

    // 0x1811bd586: mov r11, rcx
    r11 = v4714;

    // 0x1811bd58c: add r10, rdx
    r10 = t12;

    // 0x1811bd5c0: imul rcx, rsi
    rcx = v4759;

    // 0x1811bd5cb: mov rax, r12
    rax = v4612;

    // 0x1811bd5ce: mov rdx, qword ptr [rbp - 8]
    rdx = v2924;

    // 0x1811bd5e2: imul rsi, r15
    rsi = v4822;

    // 0x1811bd5f3: add rax, rdi
    rax = t13;

    // 0x1811bd5fa: sub rax, rdx
    rax = t14;

    // 0x1811bd5fd: sub rax, rsi
    rax = t15;

    // 0x1811bd60a: add rcx, rax
    rcx = t16;

    // 0x1811bd610: mov r8, qword ptr [rbp - 0x48]
    r8 = v2836;

    // 0x1811bd614: imul rcx, r8
    rcx = v4880;

    // 0x1811bd618: add rsi, rcx
    rsi = t17;

    // 0x1811bd61f: imul r11, r8
    r11 = v4722;

    // 0x1811bd62e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3560;

    // 0x1811bd635: mov rax, qword ptr [rbp - 0x90]
    rax = v3991;

    // 0x1811bd63c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3547;

    // 0x1811bd643: imul rcx, r8
    rcx = v4961;

    // 0x1811bd647: imul rdx, r8
    rdx = v4949;

    // 0x1811bd659: mov r8, rax
    r8 = v4957;

    // 0x1811bd669: mov rsi, rdi
    rsi = v4635;

    // 0x1811bd66c: sub rsi, r12
    rsi = t18;

    // 0x1811bd66f: add rax, rsi
    rax = t19;

    // 0x1811bd67c: add rdx, rax
    rdx = t20;

    // 0x1811bd6ae: add rax, rsi
    rax = t21;

    // 0x1811bd6bb: add r15, rax
    r15 = t22;

    // 0x1811bd6e9: add rax, rsi
    rax = t23;

    // 0x1811bd6f6: add r11, rax
    r11 = t24;

    // 0x1811bd724: add rax, rsi
    rax = t25;

    // 0x1811bd731: add rdi, rax
    rdi = t26;

    // 0x1811bd73e: mov r9, r8
    r9 = v5015;

    // 0x1811bd741: xor r9, rsi
    r9 = v5236;

    // 0x1811bd748: mov rdx, r9
    rdx = v5247;

    // 0x1811bd74f: mov rax, r9
    rax = v5247;

    // 0x1811bd76c: mov r14, r8
    r14 = v5015;

    // 0x1811bd76f: xor r14, r9
    r14 = v5289;

    // 0x1811bd776: mov rdx, r14
    rdx = v5300;

    // 0x1811bd77d: mov r12, r14
    r12 = v5300;

    // 0x1811bd7a2: mov r13, r8
    r13 = v5015;

    // 0x1811bd7a5: xor r13, r9
    r13 = v5355;

    // 0x1811bd7ac: mov rdx, r13
    rdx = v5366;

    // 0x1811bd7b3: mov rsi, r13
    rsi = v5366;

    // 0x1811bd7e1: mov r12, r8
    r12 = v5015;

    // 0x1811bd7e4: xor r12, r9
    r12 = v5427;

    // 0x1811bd7eb: mov rdx, r12
    rdx = v5438;

    // 0x1811bd7f2: mov r13, r12
    r13 = v5438;

    // 0x1811bd823: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2836;

    // 0x1811bd827: mov r9, qword ptr [rbp - 8]
    r9 = v5046;

    // 0x1811bd82b: imul r9, rsi
    r9 = v5509;

    // 0x1811bd833: imul r15, rsi
    r15 = v5114;

    // 0x1811bd83b: imul r11, rsi
    r11 = v5171;

    // 0x1811bd846: imul rdi, rsi
    rdi = v5228;

    // 0x1811bd84e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2817;

    // 0x1811bd879: mov r12, r8
    r12 = v5015;

    // 0x1811bd87c: xor r12, r9
    r12 = v5613;

    // 0x1811bd883: mov rdx, r12
    rdx = v5624;

    // 0x1811bd88a: mov r13, r12
    r13 = v5624;

    // 0x1811bd8b3: mov r15, rcx
    r15 = v5692;

    // 0x1811bd8c0: mov r13, r8
    r13 = v5015;

    // 0x1811bd8c3: xor r13, r9
    r13 = v5696;

    // 0x1811bd8ca: mov rdx, r13
    rdx = v5707;

    // 0x1811bd8d7: mov r12, r13
    r12 = v5707;

    // 0x1811bd8e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4789;

    // 0x1811bd8e8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4921;

    // 0x1811bd90b: mov r11, r8
    r11 = v5015;

    // 0x1811bd90e: mov r9, r8
    r9 = v5015;

    // 0x1811bd911: xor r9, rsi
    r9 = v5801;

    // 0x1811bd918: mov rdx, r9
    rdx = v5814;

    // 0x1811bd91f: mov r8, r9
    r8 = v5814;

    // 0x1811bd939: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd951: sub rsi, r14
    rsi = v5884;

    // 0x1811bd954: imul rsi, rcx
    rsi = v5886;

    // 0x1811bd97c: mov r10, r11
    r10 = v5803;

    // 0x1811bd97f: mov r12, r11
    r12 = v5803;

    // 0x1811bd982: xor r10, r9
    r10 = v5933;

    // 0x1811bd989: mov rdx, r10
    rdx = v5946;

    // 0x1811bd990: mov r11, r10
    r11 = v5946;

    // 0x1811bd9d5: mov r10, r12
    r10 = v5937;

    // 0x1811bd9d8: xor r10, r9
    r10 = v6031;

    // 0x1811bd9df: mov rdx, r10
    rdx = v6042;

    // 0x1811bd9e6: mov r11, r10
    r11 = v6042;

    // 0x1811bd9fd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4902;

    // 0x1811bda3d: mov r10, r12
    r10 = v5937;

    // 0x1811bda40: xor r10, r9
    r10 = v6162;

    // 0x1811bda47: mov rdx, r10
    rdx = v6173;

    // 0x1811bda4e: mov r11, r10
    r11 = v6173;

    // 0x1811bda62: mov rax, qword ptr [rbp - 0x68]
    rax = v5076;

    // 0x1811bda66: mov rcx, qword ptr [rbp - 8]
    rcx = v5511;

    // 0x1811bda7c: add rsi, r14
    rsi = v5894;

    // 0x1811bda7f: mov rax, r11
    rax = v6234;

    // 0x1811bdaa0: add rcx, rsi
    rcx = v6252;

    // 0x1811bdaa3: mov r11, rcx
    r11 = v6304;

    // 0x1811bdab0: mov rbx, r12
    rbx = v5937;

    // 0x1811bdab3: mov rdi, r12
    rdi = v5937;

    // 0x1811bdab6: xor rdi, rsi
    rdi = v6314;

    // 0x1811bdabd: mov rdx, rdi
    rdx = v6327;

    // 0x1811bdac4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2817;

    // 0x1811bdacf: mov r14, rdi
    r14 = v6327;

    // 0x1811bdaed: mov rdi, r12
    rdi = v5937;

    // 0x1811bdaf0: xor rdi, rsi
    rdi = v6390;

    // 0x1811bdaf7: mov rdx, rdi
    rdx = v6401;

    // 0x1811bdafe: mov r8, rdi
    r8 = v6401;

    // 0x1811bdb0b: xor r8, rdi
    r8 = v6401;

    // 0x1811bdb12: mov r10, qword ptr [rbp - 0x58]
    r10 = v2866;

    // 0x1811bdb29: mov r13, r11
    r13 = v6312;

    // 0x1811bdb33: imul rdx, rcx
    rdx = v6458;

    // 0x1811bdb37: mov r11, rdx
    r11 = v6481;

    // 0x1811bdb5f: mov rdi, rbx
    rdi = v6316;

    // 0x1811bdb62: xor rdi, rsi
    rdi = v6522;

    // 0x1811bdb69: mov rdx, rdi
    rdx = v6533;

    // 0x1811bdb70: mov r8, rdi
    r8 = v6533;

    // 0x1811bdb7d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5133;

    // 0x1811bdb81: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5526;

    // 0x1811bdba5: mov rsi, rdx
    rsi = v6616;

    // 0x1811bdbb6: mov r8, rbx
    r8 = v6316;

    // 0x1811bdbb9: xor r8, rdi
    r8 = v6631;

    // 0x1811bdbc0: mov rdx, r8
    rdx = v6642;

    // 0x1811bdbc7: mov r9, r8
    r9 = v6642;

    // 0x1811bdbd4: xor r9, r8
    r9 = v6642;

    // 0x1811bdc06: mov r9, rbx
    r9 = v6316;

    // 0x1811bdc09: xor r9, rdi
    r9 = v6735;

    // 0x1811bdc10: mov rdx, r9
    rdx = v6746;

    // 0x1811bdc17: mov r10, r9
    r10 = v6746;

    // 0x1811bdc24: mov rax, qword ptr [rbp - 0x18]
    rax = v5190;

    // 0x1811bdc28: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5541;

    // 0x1811bdc33: xor r10, r9
    r10 = v6746;

    // 0x1811bdc4a: mov rax, r11
    rax = v6485;

    // 0x1811bdc5e: mov rsi, rbx
    rsi = v6316;

    // 0x1811bdc61: xor rbx, r9
    rbx = v6852;

    // 0x1811bdc68: mov rdx, rbx
    rdx = v6863;

    // 0x1811bdc6f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2817;

    // 0x1811bdc7e: mov r11, rbx
    r11 = v6863;

    // 0x1811bdca9: mov rbx, rsi
    rbx = v6854;

    // 0x1811bdcac: xor rbx, r9
    rbx = v6936;

    // 0x1811bdcb3: mov rdx, rbx
    rdx = v6947;

    // 0x1811bdcba: mov r10, rbx
    r10 = v6947;

    // 0x1811bdce8: mov r11, rsi
    r11 = v6854;

    // 0x1811bdceb: xor r11, r9
    r11 = v7007;

    // 0x1811bdcf2: mov rdx, r11
    rdx = v7018;

    // 0x1811bdcf9: mov rbx, r11
    rbx = v7018;

    // 0x1811bdd03: shr rbx, cl
    rbx = v7035;

    // 0x1811bdd2f: mov r14, qword ptr [rbp - 0x48]
    r14 = v2836;

    // 0x1811bdd36: lea r11, [rax + r15]
    r11 = v6839;

    // 0x1811bdd51: imul rbx, rdx
    rbx = v7125;

    // 0x1811bdd66: mov rax, qword ptr [rbp - 0x90]
    rax = v3991;

    // 0x1811bdd6d: mov rdx, rax
    rdx = v7161;

    // 0x1811bdd70: xor rdx, rsi
    rdx = v7159;

    // 0x1811bdd77: mov r8, rdx
    r8 = v7172;

    // 0x1811bdd7e: mov r9, rdx
    r9 = v7172;

    // 0x1811bdd8c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5556;

    // 0x1811bddcd: xor rax, r8
    rax = v7262;

    // 0x1811bddd4: mov rsi, rax
    rsi = v7271;

    // 0x1811bdddb: mov r9, rax
    r9 = v7271;

    // 0x1811bde00: sub r9, r15
    r9 = v7330;

    // 0x1811bde35: add rbx, rax
    rbx = v7391;

    // 0x1811bde38: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3443;

    // 0x1811bde3f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4843;

    // 0x1811bde43: sub rsi, rdx
    rsi = t27;

    // 0x1811bde50: add rax, rsi
    rax = t28;

    // 0x1811bde53: mov r13, r14
    r13 = v7366;

    // 0x1811bde56: or r13, qword ptr [rbp - 0x10]
    r13 = v7133;

    // 0x1811bde5a: imul rax, r13
    rax = v7425;

    // 0x1811bde5e: add rax, rdx
    rax = t29;

    // 0x1811bde61: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3162;

    // 0x1811bde71: mov r8, qword ptr [rbp - 0x108]
    r8 = v3469;

    // 0x1811bde78: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3508;

    // 0x1811bde7f: sub r8, rsi
    r8 = t30;

    // 0x1811bde82: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5866;

    // 0x1811bde8a: or rdi, qword ptr [rbp - 0x18]
    rdi = v7492;

    // 0x1811bde8e: mov rax, rdi
    rax = v7499;

    // 0x1811bde91: or rax, qword ptr [rbp - 0x20]
    rax = v7506;

    // 0x1811bde95: imul r8, rax
    r8 = v7482;

    // 0x1811bdea3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2817;

    // 0x1811bdeaa: sub rdx, rsi
    rdx = t31;

    // 0x1811bdead: add rsi, r8
    rsi = t32;

    // 0x1811bdeb0: sub rdx, r8
    rdx = t33;

    // 0x1811bdebd: add r8, rdx
    r8 = t34;

    // 0x1811bdec0: imul r8, r13
    r8 = v7556;

    // 0x1811bdec4: add r8, rsi
    r8 = t35;

    // 0x1811bdecc: imul rax, qword ptr [rbp - 0x138]
    rax = v2999;

    // 0x1811bded4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2978;

    // 0x1811bdedb: mov r9, qword ptr [rbp - 0x90]
    r9 = v3991;

    // 0x1811bdee2: add rdx, r9
    rdx = v7591;

    // 0x1811bdee5: sub rdx, rax
    rdx = t36;

    // 0x1811bdee8: mov rsi, rdx
    rsi = v7603;

    // 0x1811bdeeb: add rax, qword ptr [rbp - 0x148]
    rax = t37;

    // 0x1811bdefc: add rdx, rax
    rdx = t38;

    // 0x1811bdeff: imul rsi, r13
    rsi = v7611;

    // 0x1811bdf03: add rdx, rsi
    rdx = t39;

    // 0x1811bdf1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3495;

    // 0x1811bdf22: sub rax, rsi
    rax = t40;

    // 0x1811bdf2f: add rdx, rax
    rdx = t41;

    // 0x1811bdf32: imul rdx, r13
    rdx = v7675;

    // 0x1811bdf36: add rdx, rsi
    rdx = t42;

    // 0x1811bdf41: mov r8, qword ptr [rbp - 0x118]
    r8 = v3534;

    // 0x1811bdf48: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4608;

    // 0x1811bdf52: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3521;

    // 0x1811bdf5c: mov rdx, r10
    rdx = v7521;

    // 0x1811bdf62: mov rax, qword ptr [rbp - 0x98]
    rax = v3657;

    // 0x1811bdf6e: mov r10, qword ptr [rbp - 0x58]
    r10 = v2866;

    // 0x1811bdf8f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6616;

    // 0x1811bdf9d: imul rsi, rdx
    rsi = v7720;

    // 0x1811bdfa1: mov rax, rdx
    rax = v7833;

    // 0x1811bdfa4: mov rcx, rdx
    rcx = v7833;

    // 0x1811bdfa7: mul r8
    rax = v7710;

    // 0x1811bdfaa: add rdx, rsi
    rdx = v7840;

    // 0x1811bdfc3: or rdi, r13
    rdi = v7499;

    // 0x1811bdfc6: mov rax, r9
    rax = v7593;

    // 0x1811bdfcc: mov r8, qword ptr [rbp - 0x20]
    r8 = v6282;

    // 0x1811bdfd0: or rdi, r8
    rdi = v7899;

    // 0x1811bdfd3: imul rdi, rax
    rdi = v7908;

    // 0x1811bdfda: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3588;

    // 0x1811bdfe1: sub rdx, r9
    rdx = v7937;

    // 0x1811bdfe4: mov rax, qword ptr [rbp - 0x130]
    rax = v3575;

    // 0x1811bdfeb: sbb rax, 0
    rax = v7947;

    // 0x1811bdff3: mov rsi, rax
    rsi = v7957;

    // 0x1811bdff6: mov rax, rcx
    rax = v7846;

    // 0x1811bdffc: add rax, r9
    rax = v7593;

    // 0x1811be036: sub rdx, rax
    rdx = v8033;

    // 0x1811be039: add rax, qword ptr [rbp - 0xb8]
    rax = v3430;

    // 0x1811be04d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6468;

    // 0x1811be051: imul rdx, rcx
    rdx = v8035;

    // 0x1811be06a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5772;

    // 0x1811be08d: add rdx, rsi
    rdx = v8100;

    // 0x1811be090: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8102;

    // 0x1811be0a9: sub rsi, rdi
    rsi = v8114;

    // 0x1811be0b9: imul r9, rcx
    r9 = v8146;

    // 0x1811be0d2: sub rsi, r8
    rsi = v8158;

    // 0x1811be0e2: imul r10, qword ptr [rbp - 0x10]
    r10 = v8190;

    // 0x1811be0fb: add rax, qword ptr [rbp - 0xa8]
    rax = v3456;

    // 0x1811be105: add rax, rdi
    rax = v8232;

    // 0x1811be10b: add rax, r8
    rax = v8248;

    // 0x1811be111: add rax, r11
    rax = v8264;

    // 0x1811be12b: pop rbp
    rbp = v2057;

    // 0x1803ebc69: mov rsp, r12
    rsp = v7454;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7446;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7568;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7635;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7687;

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
    rax = v7929;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1802015a3: mov rdi, r9
    rdi = v8352;

    // 0x1802015a6: mov rbx, r8
    rbx = v8330;

    // 0x1802015a9: mov rsi, rdx
    rsi = v8340;

    // 0x1802015ac: mov r14, rcx
    r14 = v8338;

    // 0x1802015b9: mov rdx, rcx
    rdx = v8338;

    // 0x1802015bc: imul rdx, rax
    rdx = t43;

    // 0x1802015c0: mov r12, rdx
    r12 = v8494;

    // 0x1802015c3: shr r12, 0x20
    r12 = t44;

    // 0x1802015c7: mov rcx, rdx
    rcx = v8494;

    // 0x1802015ca: shr rcx, 0x3c
    rcx = t45;

    // 0x1802015ce: shr r12, cl
    r12 = t46;

    // 0x1802015d1: xor r12, rdx
    r12 = t47;

    // 0x1802015d4: imul r12, rax
    r12 = t48;

    // 0x1802015d8: xor r12, r14
    r12 = t49;

    // 0x1802015e2: mov r8, rdx
    r8 = v8543;

    // 0x1802015e5: sub r8, rax
    r8 = v8545;

    // 0x1802015f2: imul r9, r12
    r9 = t50;

    // 0x180201600: xor rcx, r9
    rcx = t51;

    // 0x18020160f: shl rdi, cl
    rdi = t52;

    // 0x18020161c: imul rax, r12
    rax = t53;

    // 0x18020162a: xor rcx, r14
    rcx = t54;

    // 0x18020162d: xor rcx, rax
    rcx = t55;

    // 0x18020163a: imul rax, r12
    rax = t56;

    // 0x180201645: sub r8, rax
    r8 = t57;

    // 0x180201648: mov rdx, rdi
    rdx = v8586;

    // 0x180005711: mov rax, rcx
    rax = v8608;

    // 0x18000571e: mov rsi, rcx
    rsi = v8608;

    // 0x180005721: imul rsi, r8
    rsi = t58;

    // 0x180005725: mov r9, rsi
    r9 = v8683;

    // 0x180005728: shr r9, 0x20
    r9 = t59;

    // 0x18000572c: mov rcx, rsi
    rcx = v8683;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t60;

    // 0x180005733: shr r9, cl
    r9 = t61;

    // 0x18000573f: xor rsi, r9
    rsi = t62;

    // 0x180005742: imul rsi, r8
    rsi = t63;

    // 0x180005746: xor rsi, rax
    rsi = t64;

    // 0x180005771: imul r10, rsi
    r10 = t65;

    // 0x18000577f: xor r11, r10
    r11 = t66;

    // 0x1800057f6: imul r8, rsi
    r8 = t67;

    // 0x1800057fa: xor rax, r9
    rax = t68;

    // 0x1800057fd: xor rax, r8
    rax = t69;

    // 0x180005800: imul rcx, rsi
    rcx = t70;

    // 0x18000580b: sub r8, rcx
    r8 = t71;

    // 0x18000580e: mov rcx, rax
    rcx = v8779;

    // 0x180005815: pop rdi
    rdi = v8586;

    // 0x180005816: pop rsi
    rsi = v8486;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8631;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8800;

    // 0x180185aad: mov rdx, rcx
    rdx = v8800;

    // 0x180185ab0: imul rdx, rax
    rdx = t72;

    // 0x180185ab4: mov r15, rdx
    r15 = v8905;

    // 0x180185ab7: shr r15, 0x20
    r15 = t73;

    // 0x180185abb: mov rcx, rdx
    rcx = v8905;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t74;

    // 0x180185ac2: shr r15, cl
    r15 = t75;

    // 0x180185ac5: xor r15, rdx
    r15 = t76;

    // 0x180185ac8: imul r15, rax
    r15 = t77;

    // 0x180185acc: xor r15, rbx
    r15 = t78;

    // 0x180185ad9: imul rax, r15
    rax = t79;

    // 0x180185ae4: neg rax
    rax = t80;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t81;

    // 0x180185b00: neg rax
    rax = t82;

    // 0x180185b11: imul rax, r15
    rax = t83;

    // 0x180185b1c: neg rax
    rax = t84;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t85;

    // 0x180185b38: neg rax
    rax = t86;

    // 0x180185b49: imul rax, r15
    rax = t87;

    // 0x180185b57: xor r8, rbx
    r8 = t88;

    // 0x180185b5a: xor r8, rax
    r8 = t89;

    // 0x180185b67: imul rax, r15
    rax = t90;

    // 0x180185b72: sub r9, rax
    r9 = t91;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v9022;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8986;

    // 0x18000fb89: mov rdx, r8
    rdx = v9039;

    // 0x18000fb8c: imul rdx, rax
    rdx = t92;

    // 0x18000fb90: mov r10, rdx
    r10 = v9118;

    // 0x18000fb93: shr r10, 0x20
    r10 = t93;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9118;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t94;

    // 0x18000fb9e: shr r10, cl
    r10 = t95;

    // 0x18000fba1: xor r10, rdx
    r10 = t96;

    // 0x18000fba4: imul r10, rax
    r10 = t97;

    // 0x18000fba8: xor r10, r8
    r10 = t98;

    // 0x18000fbb5: imul rax, r10
    rax = t99;

    // 0x18000fbc3: xor rcx, rax
    rcx = t100;

    // 0x18000fbd0: imul rax, r10
    rax = t101;

    // 0x18000fbde: xor r8, rax
    r8 = t102;

    // 0x18000fbeb: imul rax, r10
    rax = t103;

    // 0x18000fbf9: xor rsi, rax
    rsi = t104;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9173;

    // 0x18000fc04: mov rax, r10
    rax = v9210;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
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
    *(uint8_t*)0x7fff001fee7f = t112;
    *(uint8_t*)0x7fff001fee7e = t113;
    *(uint8_t*)0x7fff001fee7d = t114;
    *(uint8_t*)0x7fff001fee7c = t115;
    *(uint8_t*)0x7fff001fee7b = t116;
    *(uint8_t*)0x7fff001fee7a = t117;
    *(uint8_t*)0x7fff001fee79 = t118;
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
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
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
    *(uint8_t*)0x7fff001feebf = t126;
    *(uint8_t*)0x7fff001feebe = t127;
    *(uint8_t*)0x7fff001feebd = t128;
    *(uint8_t*)0x7fff001feebc = t129;
    *(uint8_t*)0x7fff001feebb = t130;
    *(uint8_t*)0x7fff001feeba = t131;
    *(uint8_t*)0x7fff001feeb9 = t132;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t133;
    *(uint8_t*)0x7fff001feec6 = t134;
    *(uint8_t*)0x7fff001feec5 = t135;
    *(uint8_t*)0x7fff001feec4 = t136;
    *(uint8_t*)0x7fff001feec3 = t137;
    *(uint8_t*)0x7fff001feec2 = t138;
    *(uint8_t*)0x7fff001feec1 = t139;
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
    *(uint8_t*)0x7fff001feee7 = t140;
    *(uint8_t*)0x7fff001feee6 = t141;
    *(uint8_t*)0x7fff001feee5 = t142;
    *(uint8_t*)0x7fff001feee4 = t143;
    *(uint8_t*)0x7fff001feee3 = t144;
    *(uint8_t*)0x7fff001feee2 = t145;
    *(uint8_t*)0x7fff001feee1 = t146;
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
    *(uint8_t*)0x7fff001feeff = t147;
    *(uint8_t*)0x7fff001feefe = t148;
    *(uint8_t*)0x7fff001feefd = t149;
    *(uint8_t*)0x7fff001feefc = t150;
    *(uint8_t*)0x7fff001feefb = t151;
    *(uint8_t*)0x7fff001feefa = t152;
    *(uint8_t*)0x7fff001feef9 = t153;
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
    *(uint8_t*)0x7fff001fef0f = t154;
    *(uint8_t*)0x7fff001fef0e = t155;
    *(uint8_t*)0x7fff001fef0d = t156;
    *(uint8_t*)0x7fff001fef0c = t157;
    *(uint8_t*)0x7fff001fef0b = t158;
    *(uint8_t*)0x7fff001fef0a = t159;
    *(uint8_t*)0x7fff001fef09 = t160;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t161;
    *(uint8_t*)0x7fff001fef36 = t162;
    *(uint8_t*)0x7fff001fef35 = t163;
    *(uint8_t*)0x7fff001fef34 = t164;
    *(uint8_t*)0x7fff001fef33 = t165;
    *(uint8_t*)0x7fff001fef32 = t166;
    *(uint8_t*)0x7fff001fef31 = t167;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t175;
    *(uint8_t*)0x7fff001fef7e = t176;
    *(uint8_t*)0x7fff001fef7d = t177;
    *(uint8_t*)0x7fff001fef7c = t178;
    *(uint8_t*)0x7fff001fef7b = t179;
    *(uint8_t*)0x7fff001fef7a = t180;
    *(uint8_t*)0x7fff001fef79 = t181;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t182;
    *(uint8_t*)0x7fff001fefbe = t183;
    *(uint8_t*)0x7fff001fefbd = t184;
    *(uint8_t*)0x7fff001fefbc = t185;
    *(uint8_t*)0x7fff001fefbb = t186;
    *(uint8_t*)0x7fff001fefba = t187;
    *(uint8_t*)0x7fff001fefb9 = t188;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fd1ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1ee2f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1ee40: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811bcf89: push rbp
    *(uint8_t*)0x7fff001fee37 = t182;
    *(uint8_t*)0x7fff001fee36 = t183;
    *(uint8_t*)0x7fff001fee35 = t184;
    *(uint8_t*)0x7fff001fee34 = t185;
    *(uint8_t*)0x7fff001fee33 = t186;
    *(uint8_t*)0x7fff001fee32 = t187;
    *(uint8_t*)0x7fff001fee31 = t188;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811bcfa9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1811bcfc1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x307882dab057c882;

    // 0x1811bcfc8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2836;

    // 0x1811bcfd9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x694f23c44407f8d2;

    // 0x1811bcfe0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2866;

    // 0x1811bcfee: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x694f23c44407f8d1;

    // 0x1811bcffb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x1811bd018: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2924;

    // 0x1811bd029: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x17;
    *(uint8_t*)0x7fff001fecee = 0x98;
    *(uint8_t*)0x7fff001feced = 0x3f;
    *(uint8_t*)0x7fff001fecec = 0xe5;
    *(uint8_t*)0x7fff001feceb = 0x34;
    *(uint8_t*)0x7fff001fecea = 0x8f;
    *(uint8_t*)0x7fff001fece9 = 0xb4;
    *(uint64_t*)0x7fff001fece8 = v2945;

    // 0x1811bd033: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xf7;
    *(uint8_t*)0x7fff001fee06 = 0x87;
    *(uint8_t*)0x7fff001fee05 = 0x30;
    *(uint8_t*)0x7fff001fee04 = 0x16;
    *(uint8_t*)0x7fff001fee03 = 0x52;
    *(uint8_t*)0x7fff001fee02 = 0xe;
    *(uint8_t*)0x7fff001fee01 = 0x5a;
    *(uint64_t*)0x7fff001fee00 = v2817;

    // 0x1811bd044: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x49;
    *(uint8_t*)0x7fff001fecf6 = 0x50;
    *(uint8_t*)0x7fff001fecf5 = 0x34;
    *(uint8_t*)0x7fff001fecf4 = 0x7f;
    *(uint8_t*)0x7fff001fecf3 = 0xf6;
    *(uint8_t*)0x7fff001fecf2 = 0xa6;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x1811bd056: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t189;
    *(uint8_t*)0x7fff001fecfe = t190;
    *(uint8_t*)0x7fff001fecfd = t191;
    *(uint8_t*)0x7fff001fecfc = t192;
    *(uint8_t*)0x7fff001fecfb = t193;
    *(uint8_t*)0x7fff001fecfa = t194;
    *(uint8_t*)0x7fff001fecf9 = t195;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1811bd070: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3024;

    // 0x1811bd07b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3044;

    // 0x1811bd08c: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd1aa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbe0d8a3364beab8c;

    // 0x1811bd1ad: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3162;

    // 0x1811bd1b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x6f;
    *(uint8_t*)0x7fff001fed7e = 0xaf;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0xc0;
    *(uint8_t*)0x7fff001fed7b = 0xa6;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0x13;
    *(uint64_t*)0x7fff001fed78 = v3430;

    // 0x1811bd1c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t196;
    *(uint8_t*)0x7fff001fed3e = t197;
    *(uint8_t*)0x7fff001fed3d = t198;
    *(uint8_t*)0x7fff001fed3c = t199;
    *(uint8_t*)0x7fff001fed3b = t200;
    *(uint8_t*)0x7fff001fed3a = t201;
    *(uint8_t*)0x7fff001fed39 = t202;
    *(uint64_t*)0x7fff001fed38 = v3443;

    // 0x1811bd1cd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3456;

    // 0x1811bd1d8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t203;
    *(uint8_t*)0x7fff001fed2e = t204;
    *(uint8_t*)0x7fff001fed2d = t205;
    *(uint8_t*)0x7fff001fed2c = t206;
    *(uint8_t*)0x7fff001fed2b = t207;
    *(uint8_t*)0x7fff001fed2a = t208;
    *(uint8_t*)0x7fff001fed29 = t209;
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x1811bd1e6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t210;
    *(uint8_t*)0x7fff001fedae = t211;
    *(uint8_t*)0x7fff001fedad = t212;
    *(uint8_t*)0x7fff001fedac = t213;
    *(uint8_t*)0x7fff001fedab = t214;
    *(uint8_t*)0x7fff001fedaa = t215;
    *(uint8_t*)0x7fff001feda9 = t216;
    *(uint64_t*)0x7fff001feda8 = v3482;

    // 0x1811bd1f4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t217;
    *(uint8_t*)0x7fff001fed26 = t218;
    *(uint8_t*)0x7fff001fed25 = t219;
    *(uint8_t*)0x7fff001fed24 = t220;
    *(uint8_t*)0x7fff001fed23 = t221;
    *(uint8_t*)0x7fff001fed22 = t222;
    *(uint8_t*)0x7fff001fed21 = t223;
    *(uint64_t*)0x7fff001fed20 = v3495;

    // 0x1811bd202: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t224;
    *(uint8_t*)0x7fff001fed36 = t225;
    *(uint8_t*)0x7fff001fed35 = t226;
    *(uint8_t*)0x7fff001fed34 = t227;
    *(uint8_t*)0x7fff001fed33 = t228;
    *(uint8_t*)0x7fff001fed32 = t229;
    *(uint8_t*)0x7fff001fed31 = t230;
    *(uint64_t*)0x7fff001fed30 = v3508;

    // 0x1811bd210: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3521;

    // 0x1811bd21e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3534;

    // 0x1811bd22c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3547;

    // 0x1811bd237: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3560;

    // 0x1811bd249: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3575;

    // 0x1811bd257: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3588;

    // 0x1811bd25e: mov qword ptr [r13 + rsi], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3020;

    // 0x1811bd275: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3616;

    // 0x1811bd286: cmp qword ptr [rbp - 0x30], rcx
    *(bytes<0>*)<sym> = 0x71a13b2f227c612e;

    // 0x1811bd2a2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3657;

    // 0x1811bd2c3: cmp rax, rdx
    *(bytes<0>*)<sym> = v3705;

    // 0x1811bd2c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x1811bd30f: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7 = t231;
    *(uint8_t*)0x6 = t232;
    *(uint8_t*)0x5 = t233;
    *(uint8_t*)0x4 = t234;
    *(uint8_t*)0x3 = t235;
    *(uint8_t*)0x2 = t236;
    *(uint8_t*)0x1 = t237;
    *(uint64_t*)0x0 = v3845;

    // 0x1811bd333: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3906;

    // 0x1811bd33a: cmp r12, r13
    *(bytes<0>*)<sym> = v3919;

    // 0x1811bd373: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd38f: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd405: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4205;

    // 0x1811bd410: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3991;

    // 0x1811bd427: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd483: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd4bb: mov dword ptr [rsi + rcx], eax
    *(uint8_t*)0x7fff001fed63 = 0xe6;
    *(uint8_t*)0x7fff001fed62 = 0x96;
    *(uint32_t*)0x7fff001fed60 = 0xe696dff2;

    // 0x1811bd4cb: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4472;

    // 0x1811bd4f4: mov word ptr [rax + r10], cx
    *(uint8_t*)0x7fff001fed61 = 0xcf;
    *(uint16_t*)0x7fff001fed60 = 0xcf75;

    // 0x1811bd500: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4547;

    // 0x1811bd5c7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4789;

    // 0x1811bd5f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t238;
    *(uint8_t*)0x7fff001fedf6 = t239;
    *(uint8_t*)0x7fff001fedf5 = t240;
    *(uint8_t*)0x7fff001fedf4 = t241;
    *(uint8_t*)0x7fff001fedf3 = t242;
    *(uint8_t*)0x7fff001fedf2 = t243;
    *(uint8_t*)0x7fff001fedf1 = t244;
    *(uint64_t*)0x7fff001fedf0 = v4843;

    // 0x1811bd61b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t245;
    *(uint8_t*)0x7fff001fedfe = t246;
    *(uint8_t*)0x7fff001fedfd = t247;
    *(uint8_t*)0x7fff001fedfc = t248;
    *(uint8_t*)0x7fff001fedfb = t249;
    *(uint8_t*)0x7fff001fedfa = t250;
    *(uint8_t*)0x7fff001fedf9 = t251;
    *(uint64_t*)0x7fff001fedf8 = v4902;

    // 0x1811bd623: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t252;
    *(uint8_t*)0x7fff001fedc6 = t253;
    *(uint8_t*)0x7fff001fedc5 = t254;
    *(uint8_t*)0x7fff001fedc4 = t255;
    *(uint8_t*)0x7fff001fedc3 = t256;
    *(uint8_t*)0x7fff001fedc2 = t257;
    *(uint8_t*)0x7fff001fedc1 = t258;
    *(uint64_t*)0x7fff001fedc0 = v4921;

    // 0x1811bd627: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4608;

    // 0x1811bd64e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4977;

    // 0x1811bd655: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x1811bd67f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t259;
    *(uint8_t*)0x7fff001fee2e = t260;
    *(uint8_t*)0x7fff001fee2d = t261;
    *(uint8_t*)0x7fff001fee2c = t262;
    *(uint8_t*)0x7fff001fee2b = t263;
    *(uint8_t*)0x7fff001fee2a = t264;
    *(uint8_t*)0x7fff001fee29 = t265;
    *(uint64_t*)0x7fff001fee28 = v5046;

    // 0x1811bd69d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5076;

    // 0x1811bd6d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5133;

    // 0x1811bd713: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5190;

    // 0x1811bd82f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t266;
    *(uint8_t*)0x7fff001fee2e = t267;
    *(uint8_t*)0x7fff001fee2d = t268;
    *(uint8_t*)0x7fff001fee2c = t269;
    *(uint8_t*)0x7fff001fee2b = t270;
    *(uint8_t*)0x7fff001fee2a = t271;
    *(uint8_t*)0x7fff001fee29 = t272;
    *(uint64_t*)0x7fff001fee28 = v5511;

    // 0x1811bd837: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t273;
    *(uint8_t*)0x7fff001fedd6 = t274;
    *(uint8_t*)0x7fff001fedd5 = t275;
    *(uint8_t*)0x7fff001fedd4 = t276;
    *(uint8_t*)0x7fff001fedd3 = t277;
    *(uint8_t*)0x7fff001fedd2 = t278;
    *(uint8_t*)0x7fff001fedd1 = t279;
    *(uint64_t*)0x7fff001fedd0 = v5526;

    // 0x1811bd83f: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t280;
    *(uint8_t*)0x7fff001fed4e = t281;
    *(uint8_t*)0x7fff001fed4d = t282;
    *(uint8_t*)0x7fff001fed4c = t283;
    *(uint8_t*)0x7fff001fed4b = t284;
    *(uint8_t*)0x7fff001fed4a = t285;
    *(uint8_t*)0x7fff001fed49 = t286;
    *(uint64_t*)0x7fff001fed48 = v5541;

    // 0x1811bd84a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v5556;

    // 0x1811bd860: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x3f;
    *(uint8_t*)0x7fff001fed82 = 0x80;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x3f800000;

    // 0x1811bd8ad: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3e3e764b3c030ae8;

    // 0x1811bd8ec: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v5757;

    // 0x1811bd8f3: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5772;

    // 0x1811bd943: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x1811bd967: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa02869a186e170c9;

    // 0x1811bd96f: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811bd9b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7a1db02de38d451e;

    // 0x1811bd9c8: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811bda01: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint8_t*)0x40 = 0x0;
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint128_t*)0x38 = 0x0;

    // 0x1811bda25: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb9e9d366ac40d024;

    // 0x1811bda2d: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1811bda6a: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint64_t*)0x48 = v6208;

    // 0x1811bda78: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0xf;
    *(uint8_t*)0x7fff001fedfe = 0x95;
    *(uint8_t*)0x7fff001fedfd = 0xba;
    *(uint8_t*)0x7fff001fedfc = 0xe7;
    *(uint8_t*)0x7fff001fedfb = 0x2c;
    *(uint8_t*)0x7fff001fedfa = 0xf0;
    *(uint8_t*)0x7fff001fedf9 = 0x2a;
    *(uint64_t*)0x7fff001fedf8 = v6234;

    // 0x1811bda98: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6282;

    // 0x1811bdb2f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6468;

    // 0x1811bdb49: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfae498b490d216ca;

    // 0x1811bdb52: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1811bdb85: mov qword ptr [rdx + r15], rcx
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint64_t*)0x50 = v6566;

    // 0x1811bdb9f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xacf65f20a92af973;

    // 0x1811bdba8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6616;

    // 0x1811bdbf3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6ef48c9addc0093a;

    // 0x1811bdbf9: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1811bdc2f: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint64_t*)0x58 = v6779;

    // 0x1811bdc40: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x6e;
    *(uint8_t*)0x7fff001fed5e = 0x3c;
    *(uint8_t*)0x7fff001fed5d = 0xe7;
    *(uint8_t*)0x7fff001fed5c = 0xd9;
    *(uint8_t*)0x7fff001fed5b = 0x57;
    *(uint8_t*)0x7fff001fed5a = 0x51;
    *(uint8_t*)0x7fff001fed59 = 0xa8;
    *(uint64_t*)0x7fff001fed58 = v6466;

    // 0x1811bdc4d: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0xc2;
    *(uint8_t*)0x7fff001fed55 = 0xa5;
    *(uint8_t*)0x7fff001fed54 = 0x27;
    *(uint8_t*)0x7fff001fed53 = 0x36;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0x12;
    *(uint64_t*)0x7fff001fed50 = v6485;

    // 0x1811bdd24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7080;

    // 0x1811bdd4d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7133;

    // 0x1811bdd9e: mov dword ptr [rcx + r13], r8d
    *(uint8_t*)0x23 = 0x3f;
    *(uint8_t*)0x22 = 0x80;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint32_t*)0x20 = 0x3f800000;

    // 0x1811bddbc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xee218a931dd5219;

    // 0x1811bde68: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xeb;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x41;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v7403;

    // 0x1811bde6c: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t294;
    *(uint8_t*)0x7fff001fee7e = t295;
    *(uint8_t*)0x7fff001fee7d = t296;
    *(uint8_t*)0x7fff001fee7c = t297;
    *(uint8_t*)0x7fff001fee7b = t298;
    *(uint8_t*)0x7fff001fee7a = t299;
    *(uint8_t*)0x7fff001fee79 = t300;
    *(uint64_t*)0x7fff001fee78 = v7446;

    // 0x1811bdec7: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t301;
    *(uint8_t*)0x7fff001feebe = t302;
    *(uint8_t*)0x7fff001feebd = t303;
    *(uint8_t*)0x7fff001feebc = t304;
    *(uint8_t*)0x7fff001feebb = t305;
    *(uint8_t*)0x7fff001feeba = t306;
    *(uint8_t*)0x7fff001feeb9 = t307;
    *(uint64_t*)0x7fff001feeb8 = v7568;

    // 0x1811bdf06: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t308;
    *(uint8_t*)0x7fff001feec6 = t309;
    *(uint8_t*)0x7fff001feec5 = t310;
    *(uint8_t*)0x7fff001feec4 = t311;
    *(uint8_t*)0x7fff001feec3 = t312;
    *(uint8_t*)0x7fff001feec2 = t313;
    *(uint8_t*)0x7fff001feec1 = t314;
    *(uint64_t*)0x7fff001feec0 = v7635;

    // 0x1811bdf39: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t315;
    *(uint8_t*)0x7fff001fef0e = t316;
    *(uint8_t*)0x7fff001fef0d = t317;
    *(uint8_t*)0x7fff001fef0c = t318;
    *(uint8_t*)0x7fff001fef0b = t319;
    *(uint8_t*)0x7fff001fef0a = t320;
    *(uint8_t*)0x7fff001fef09 = t321;
    *(uint64_t*)0x7fff001fef08 = v7687;

    // 0x1811bdfb3: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v7869;

    // 0x1811bdfbb: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v7861;

    // 0x1811be002: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7929;

    // 0x1811be00a: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7978;

    // 0x1811be012: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7970;

    // 0x1811be058: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8067;

    // 0x1803ebc6c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x1803ebc71;

    // 0x1803ebc79: call 0x180201596
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x1803ebc7e;

    // 0x180201596: push r15
    *(uint8_t*)0x7fff001feff7 = t322;
    *(uint8_t*)0x7fff001feff6 = t323;
    *(uint8_t*)0x7fff001feff5 = t324;
    *(uint8_t*)0x7fff001feff4 = t325;
    *(uint8_t*)0x7fff001feff3 = t326;
    *(uint8_t*)0x7fff001feff2 = t327;
    *(uint8_t*)0x7fff001feff1 = t328;
    *(uint64_t*)0x7fff001feff0 = v8346;

    // 0x180201598: push r14
    *(uint8_t*)0x7fff001fefef = t329;
    *(uint8_t*)0x7fff001fefee = t330;
    *(uint8_t*)0x7fff001fefed = t331;
    *(uint8_t*)0x7fff001fefec = t332;
    *(uint8_t*)0x7fff001fefeb = t333;
    *(uint8_t*)0x7fff001fefea = t334;
    *(uint8_t*)0x7fff001fefe9 = t335;
    *(uint64_t*)0x7fff001fefe8 = v8350;

    // 0x18020159a: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8360;

    // 0x18020159c: push rsi
    *(uint8_t*)0x7fff001fefdf = t336;
    *(uint8_t*)0x7fff001fefde = t337;
    *(uint8_t*)0x7fff001fefdd = t338;
    *(uint8_t*)0x7fff001fefdc = t339;
    *(uint8_t*)0x7fff001fefdb = t340;
    *(uint8_t*)0x7fff001fefda = t341;
    *(uint8_t*)0x7fff001fefd9 = t342;
    *(uint64_t*)0x7fff001fefd8 = v8366;

    // 0x18020159d: push rdi
    *(uint8_t*)0x7fff001fefd7 = t343;
    *(uint8_t*)0x7fff001fefd6 = t344;
    *(uint8_t*)0x7fff001fefd5 = t345;
    *(uint8_t*)0x7fff001fefd4 = t346;
    *(uint8_t*)0x7fff001fefd3 = t347;
    *(uint8_t*)0x7fff001fefd2 = t348;
    *(uint8_t*)0x7fff001fefd1 = t349;
    *(uint64_t*)0x7fff001fefd0 = v8324;

    // 0x18020159e: push rbx
    *(uint8_t*)0x7fff001fefcf = t350;
    *(uint8_t*)0x7fff001fefce = t351;
    *(uint8_t*)0x7fff001fefcd = t352;
    *(uint8_t*)0x7fff001fefcc = t353;
    *(uint8_t*)0x7fff001fefcb = t354;
    *(uint8_t*)0x7fff001fefca = t355;
    *(uint8_t*)0x7fff001fefc9 = t356;
    *(uint64_t*)0x7fff001fefc8 = v8358;

    // 0x180201606: cmp r8, rdi
    *(bytes<0>*)<sym> = t357;

    // 0x18020164b: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x20;
    *(uint8_t*)0x7fff001fef99 = 0x16;
    *(uint64_t*)0x7fff001fef98 = 0x18020164e;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v8486;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fef8f = t365;
    *(uint8_t*)0x7fff001fef8e = t366;
    *(uint8_t*)0x7fff001fef8d = t367;
    *(uint8_t*)0x7fff001fef8c = t368;
    *(uint8_t*)0x7fff001fef8b = t369;
    *(uint8_t*)0x7fff001fef8a = t370;
    *(uint8_t*)0x7fff001fef89 = t371;
    *(uint64_t*)0x7fff001fef88 = v8586;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v8631;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t372;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v8346;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef8f = t373;
    *(uint8_t*)0x7fff001fef8e = t374;
    *(uint8_t*)0x7fff001fef8d = t375;
    *(uint8_t*)0x7fff001fef8c = t376;
    *(uint8_t*)0x7fff001fef8b = t377;
    *(uint8_t*)0x7fff001fef8a = t378;
    *(uint8_t*)0x7fff001fef89 = t379;
    *(uint64_t*)0x7fff001fef88 = v8488;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef87 = t380;
    *(uint8_t*)0x7fff001fef86 = t381;
    *(uint8_t*)0x7fff001fef85 = t382;
    *(uint8_t*)0x7fff001fef84 = t383;
    *(uint8_t*)0x7fff001fef83 = t384;
    *(uint8_t*)0x7fff001fef82 = t385;
    *(uint8_t*)0x7fff001fef81 = t386;
    *(uint64_t*)0x7fff001fef80 = v8534;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef7f = t387;
    *(uint8_t*)0x7fff001fef7e = t388;
    *(uint8_t*)0x7fff001fef7d = t389;
    *(uint8_t*)0x7fff001fef7c = t390;
    *(uint8_t*)0x7fff001fef7b = t391;
    *(uint8_t*)0x7fff001fef7a = t392;
    *(uint8_t*)0x7fff001fef79 = t393;
    *(uint64_t*)0x7fff001fef78 = v8813;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef77 = t394;
    *(uint8_t*)0x7fff001fef76 = t395;
    *(uint8_t*)0x7fff001fef75 = t396;
    *(uint8_t*)0x7fff001fef74 = t397;
    *(uint8_t*)0x7fff001fef73 = t398;
    *(uint8_t*)0x7fff001fef72 = t399;
    *(uint8_t*)0x7fff001fef71 = t400;
    *(uint64_t*)0x7fff001fef70 = v8810;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef6f = t401;
    *(uint8_t*)0x7fff001fef6e = t402;
    *(uint8_t*)0x7fff001fef6d = t403;
    *(uint8_t*)0x7fff001fef6c = t404;
    *(uint8_t*)0x7fff001fef6b = t405;
    *(uint8_t*)0x7fff001fef6a = t406;
    *(uint8_t*)0x7fff001fef69 = t407;
    *(uint64_t*)0x7fff001fef68 = v8484;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x18;
    *(uint8_t*)0x7fff001fef39 = 0x5b;
    *(uint64_t*)0x7fff001fef38 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = t408;
    *(uint8_t*)0x7fff001fef36 = t409;
    *(uint8_t*)0x7fff001fef35 = t410;
    *(uint8_t*)0x7fff001fef34 = t411;
    *(uint8_t*)0x7fff001fef33 = t412;
    *(uint8_t*)0x7fff001fef32 = t413;
    *(uint8_t*)0x7fff001fef31 = t414;
    *(uint64_t*)0x7fff001fef30 = v8897;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8968;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = t415;
    *(uint8_t*)0x7fff001fef26 = t416;
    *(uint8_t*)0x7fff001fef25 = t417;
    *(uint8_t*)0x7fff001fef24 = t418;
    *(uint8_t*)0x7fff001fef23 = t419;
    *(uint8_t*)0x7fff001fef22 = t420;
    *(uint8_t*)0x7fff001fef21 = t421;
    *(uint64_t*)0x7fff001fef20 = v8899;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t422;
```
