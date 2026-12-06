# Devirtualized pseudocode — chain bdll_1803a0e03

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a0e03` |
| seed | `0xf386149bb404c26c` |
| insns_emulated | `1163` |
| expected_insns | `1071` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 1378 |
| stmts after lifting | 2399 |
| constant-only writes before fold | 1500 |
| constant-only writes after fold  | 1500 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 741 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x7771ff192d454fa3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2853)
    t2 = (v2988 - v2975)
    t3 = (v3004 + v2996)
    t4 = (v2975 + v2853)
    t5 = (v3219 + v3069)
    t6 = (v3221 + v3298)
    t7 = (v3679 - v3683)
    t8 = (v3965 - v3681)
    t9 = (v3957 - v3977)
   t10 = (v3989 + v3981)
   t11 = (v4012 + v3967)
   t12 = (v4027 + v4019)
   t13 = (v4056 - v4064)
   t14 = (v4140 + v4079)
   t15 = (v3977 + v4409)
   t16 = (v4978 + v4976)
   t17 = (v5546 ^ v5542)
   t18 = (v5548 * v5542)
   t19 = (v5559 >> 0x3c)
   t20 = (v5568 >> 0x20)
   t21 = (v5570 >> (zext<64>(extract<7:0>(v5561)) & 0x3f))
   t22 = (v5577 ^ v5555)
   t23 = (v5594 * v5542)
   t24 = (v5607 ^ v5605)
   t25 = (v5609 * v5605)
   t26 = (v5620 >> 0x3c)
   t27 = (v5629 >> 0x20)
   t28 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
   t29 = (v5638 ^ v5616)
   t30 = (v5645 * v5605)
   t31 = (v5601 ^ v5652)
   t32 = (v5665 ^ v5663)
   t33 = (v5669 * v5663)
   t34 = (v5680 >> 0x3c)
   t35 = (v5689 >> 0x20)
   t36 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
   t37 = (v5705 ^ v5656)
   t38 = (v5698 ^ v5676)
   t39 = (v5714 * v5663)
   t40 = (v5721 ^ v5652)
   t41 = (v5732 ^ v5725)
   t42 = (v5734 | v5707)
   t43 = (v5750 ^ v5748)
   t44 = (v5754 * v5748)
   t45 = (v5765 >> 0x3c)
   t46 = (v5774 >> 0x20)
   t47 = (v5776 >> (zext<64>(extract<7:0>(v5767)) & 0x3f))
   t48 = (v5783 ^ v5761)
   t49 = (v5790 * v5748)
   t50 = (v5797 ^ v5652)
   t51 = (v5808 ^ v5801)
   t52 = (v5810 | v5741)
   t53 = concat(0x0, ((v5892 == 1) ? 0x1 : 0x0))
   t54 = (v5752 ^ v5898)
   t55 = (v5900 * v5898)
   t56 = (v5911 >> 0x3c)
   t57 = (v5920 >> 0x20)
   t58 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
   t59 = (v5929 ^ v5907)
   t60 = (v5954 * v5898)
   t61 = (v5961 ^ v5652)
   t62 = (v5983 - v5100)
   t63 = (v5985 - v5338)
   t64 = (v6017 + v6009)
   t65 = (v6076 - v6078)
   t66 = (v6102 - v6094)
   t67 = (v6080 - v6116)
   t68 = (v6112 + v6094)
   t69 = -(v6132)
   t70 = -(v6213)
   t71 = (v6142 - v6172)
   t72 = (v6215 - v6172)
   t73 = (v6526 + v6541)
   t74 = (v6551 + v6541)
   t75 = (v6172 + v6132)
   t76 = (v6739 - v6757)
   t77 = (v7016 - v6979)
   t78 = (v7034 + v7026)
   t79 = (v7270 - v7242)
   t80 = (v7498 + v7500)
   t81 = (v7510 - v7494)
   t82 = (v7478 - v7528)
   t83 = (v7590 - v7624)
   t84 = (v7598 - v7624)
   t85 = (v7614 + v7624)
   t86 = (v7776 + v3128)
   t87 = (v7799 - v7797)
   t88 = (v7831 - v7797)
   t89 = (v7906 - v7884)
   t90 = (v7934 + v7922)
   t91 = (v7965 + v7855)
   t92 = (v7975 - v7855)
   t93 = (v8044 + v8046)
   t94 = (v8074 - v8070)
   t95 = (v8118 - v8090)
   t96 = (v8126 + v8090)
   t97 = (v8210 * v8212)
   t98 = (v8547 * v8545)
   t99 = (v8553 >> 0x20)
  t100 = (v8562 >> 0x3c)
  t101 = (v8555 >> (zext<64>(extract<7:0>(v8564)) & 0x3f))
  t102 = (v8571 ^ v8549)
  t103 = (v8578 * v8545)
  t104 = (v8585 ^ v8543)
  t105 = (v8596 * v8589)
  t106 = (v8602 ^ v8598)
  t107 = (v8589 * v8619)
  t108 = (v8625 ^ v8621)
  t109 = (v8644 * v8541)
  t110 = extract<127:64>((zext<?>(v8644) * 0x3c74bc63))
  t111 = extract<63:0>(bvudiv(concat(v8647, v8646), zext<?>(v8433)))
  t112 = extract<63:0>(bvurem(concat(v8647, v8646), zext<?>(v8433)))
  t113 = extract<63:56>(v2059)
  t114 = extract<55:48>(v2059)
  t115 = extract<47:40>(v2059)
  t116 = extract<39:32>(v2059)
  t117 = extract<31:24>(v2059)
  t118 = extract<23:16>(v2059)
  t119 = extract<15:8>(v2059)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2247)
  t170 = extract<55:48>(v2247)
  t171 = extract<47:40>(v2247)
  t172 = extract<39:32>(v2247)
  t173 = extract<31:24>(v2247)
  t174 = extract<23:16>(v2247)
  t175 = extract<15:8>(v2247)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2805)
  t198 = extract<55:48>(v2805)
  t199 = extract<47:40>(v2805)
  t200 = extract<39:32>(v2805)
  t201 = extract<31:24>(v2805)
  t202 = extract<23:16>(v2805)
  t203 = extract<15:8>(v2805)
  t204 = extract<63:56>(v3102)
  t205 = extract<55:48>(v3102)
  t206 = extract<47:40>(v3102)
  t207 = extract<39:32>(v3102)
  t208 = extract<31:24>(v3102)
  t209 = extract<23:16>(v3102)
  t210 = extract<15:8>(v3102)
  t211 = extract<63:56>(v3115)
  t212 = extract<55:48>(v3115)
  t213 = extract<47:40>(v3115)
  t214 = extract<39:32>(v3115)
  t215 = extract<31:24>(v3115)
  t216 = extract<23:16>(v3115)
  t217 = extract<15:8>(v3115)
  t218 = extract<63:56>(v3128)
  t219 = extract<55:48>(v3128)
  t220 = extract<47:40>(v3128)
  t221 = extract<39:32>(v3128)
  t222 = extract<31:24>(v3128)
  t223 = extract<23:16>(v3128)
  t224 = extract<15:8>(v3128)
  t225 = extract<63:56>(v3141)
  t226 = extract<55:48>(v3141)
  t227 = extract<47:40>(v3141)
  t228 = extract<39:32>(v3141)
  t229 = extract<31:24>(v3141)
  t230 = extract<23:16>(v3141)
  t231 = extract<15:8>(v3141)
  t232 = extract<63:56>(v3167)
  t233 = extract<55:48>(v3167)
  t234 = extract<47:40>(v3167)
  t235 = extract<39:32>(v3167)
  t236 = extract<31:24>(v3167)
  t237 = extract<23:16>(v3167)
  t238 = extract<15:8>(v3167)
  t239 = extract<63:56>(v3180)
  t240 = extract<55:48>(v3180)
  t241 = extract<47:40>(v3180)
  t242 = extract<39:32>(v3180)
  t243 = extract<31:24>(v3180)
  t244 = extract<23:16>(v3180)
  t245 = extract<15:8>(v3180)
  t246 = extract<63:56>(v3206)
  t247 = extract<55:48>(v3206)
  t248 = extract<47:40>(v3206)
  t249 = extract<39:32>(v3206)
  t250 = extract<31:24>(v3206)
  t251 = extract<23:16>(v3206)
  t252 = extract<15:8>(v3206)
  t253 = extract<63:56>(v3238)
  t254 = extract<55:48>(v3238)
  t255 = extract<47:40>(v3238)
  t256 = extract<39:32>(v3238)
  t257 = extract<31:24>(v3238)
  t258 = extract<23:16>(v3238)
  t259 = extract<15:8>(v3238)
  t260 = extract<63:56>(v3317)
  t261 = extract<55:48>(v3317)
  t262 = extract<47:40>(v3317)
  t263 = extract<39:32>(v3317)
  t264 = extract<31:24>(v3317)
  t265 = extract<23:16>(v3317)
  t266 = extract<15:8>(v3317)
  t267 = extract<63:56>(v3991)
  t268 = extract<55:48>(v3991)
  t269 = extract<47:40>(v3991)
  t270 = extract<39:32>(v3991)
  t271 = extract<31:24>(v3991)
  t272 = extract<23:16>(v3991)
  t273 = extract<15:8>(v3991)
  t274 = extract<63:56>(v4064)
  t275 = extract<55:48>(v4064)
  t276 = extract<47:40>(v4064)
  t277 = extract<39:32>(v4064)
  t278 = extract<31:24>(v4064)
  t279 = extract<23:16>(v4064)
  t280 = extract<15:8>(v4064)
  t281 = extract<63:56>(v4411)
  t282 = extract<55:48>(v4411)
  t283 = extract<47:40>(v4411)
  t284 = extract<39:32>(v4411)
  t285 = extract<31:24>(v4411)
  t286 = extract<23:16>(v4411)
  t287 = extract<15:8>(v4411)
  t288 = extract<63:56>(v5965)
  t289 = extract<55:48>(v5965)
  t290 = extract<47:40>(v5965)
  t291 = extract<39:32>(v5965)
  t292 = extract<31:24>(v5965)
  t293 = extract<23:16>(v5965)
  t294 = extract<15:8>(v5965)
  t295 = extract<63:56>(v6611)
  t296 = extract<55:48>(v6611)
  t297 = extract<47:40>(v6611)
  t298 = extract<39:32>(v6611)
  t299 = extract<31:24>(v6611)
  t300 = extract<23:16>(v6611)
  t301 = extract<15:8>(v6611)
  t302 = extract<63:56>(v6770)
  t303 = extract<55:48>(v6770)
  t304 = extract<47:40>(v6770)
  t305 = extract<39:32>(v6770)
  t306 = extract<31:24>(v6770)
  t307 = extract<23:16>(v6770)
  t308 = extract<15:8>(v6770)
  t309 = extract<63:56>(v7036)
  t310 = extract<55:48>(v7036)
  t311 = extract<47:40>(v7036)
  t312 = extract<39:32>(v7036)
  t313 = extract<31:24>(v7036)
  t314 = extract<23:16>(v7036)
  t315 = extract<15:8>(v7036)
  t316 = extract<63:56>(v7676)
  t317 = extract<55:48>(v7676)
  t318 = extract<47:40>(v7676)
  t319 = extract<39:32>(v7676)
  t320 = extract<31:24>(v7676)
  t321 = extract<23:16>(v7676)
  t322 = extract<15:8>(v7676)
  t323 = extract<63:56>(v7801)
  t324 = extract<55:48>(v7801)
  t325 = extract<47:40>(v7801)
  t326 = extract<39:32>(v7801)
  t327 = extract<31:24>(v7801)
  t328 = extract<23:16>(v7801)
  t329 = extract<15:8>(v7801)
  t330 = extract<63:56>(v7942)
  t331 = extract<55:48>(v7942)
  t332 = extract<47:40>(v7942)
  t333 = extract<39:32>(v7942)
  t334 = extract<31:24>(v7942)
  t335 = extract<23:16>(v7942)
  t336 = extract<15:8>(v7942)
  t337 = extract<63:56>(v8019)
  t338 = extract<55:48>(v8019)
  t339 = extract<47:40>(v8019)
  t340 = extract<39:32>(v8019)
  t341 = extract<31:24>(v8019)
  t342 = extract<23:16>(v8019)
  t343 = extract<15:8>(v8019)
  t344 = extract<63:56>(v8154)
  t345 = extract<55:48>(v8154)
  t346 = extract<47:40>(v8154)
  t347 = extract<39:32>(v8154)
  t348 = extract<31:24>(v8154)
  t349 = extract<23:16>(v8154)
  t350 = extract<15:8>(v8154)
  t351 = extract<63:56>(v8191)
  t352 = extract<55:48>(v8191)
  t353 = extract<47:40>(v8191)
  t354 = extract<39:32>(v8191)
  t355 = extract<31:24>(v8191)
  t356 = extract<23:16>(v8191)
  t357 = extract<15:8>(v8191)
  t358 = extract<63:56>(v8222)
  t359 = extract<55:48>(v8222)
  t360 = extract<47:40>(v8222)
  t361 = extract<39:32>(v8222)
  t362 = extract<31:24>(v8222)
  t363 = extract<23:16>(v8222)
  t364 = extract<15:8>(v8222)
  t365 = extract<63:56>(v8469)
  t366 = extract<55:48>(v8469)
  t367 = extract<47:40>(v8469)
  t368 = extract<39:32>(v8469)
  t369 = extract<31:24>(v8469)
  t370 = extract<23:16>(v8469)
  t371 = extract<15:8>(v8469)
  t372 = extract<63:56>(v8427)
  t373 = extract<55:48>(v8427)
  t374 = extract<47:40>(v8427)
  t375 = extract<39:32>(v8427)
  t376 = extract<31:24>(v8427)
  t377 = extract<23:16>(v8427)
  t378 = extract<15:8>(v8427)
  t379 = extract<63:56>(v8461)
  t380 = extract<55:48>(v8461)
  t381 = extract<47:40>(v8461)
  t382 = extract<39:32>(v8461)
  t383 = extract<31:24>(v8461)
  t384 = extract<23:16>(v8461)
  t385 = extract<15:8>(v8461)
  t386 = (v8455 & v8604)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814f8d17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f2718d: mov rbp, rsp
    rbp = v2770;

    // 0x180f27197: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x180f271a3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180f271b2: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180f27208: mov r11, rcx
    r11 = v2851;

    // 0x180f2720f: sub rdi, rsi
    rdi = t1;

    // 0x180f27243: imul rdi, rcx
    rdi = v2907;

    // 0x180f27257: sub rdx, rdi
    rdx = t2;

    // 0x180f27264: add r8, rdx
    r8 = t3;

    // 0x180f2727b: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180f2728d: mov rdx, r10
    rdx = v3047;

    // 0x180f27290: mov rbx, r10
    rbx = v3047;

    // 0x180f272a3: add rdi, rsi
    rdi = t4;

    // 0x180f272aa: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180f272b5: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180f272c1: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180f272ca: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180f272d9: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180f272f4: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180f27303: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180f27312: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f2731e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f2732a: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x180f2732f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f27346: add r10, r9
    r10 = t5;

    // 0x180f27382: add rcx, rax
    rcx = t6;

    // 0x180f27389: add r11, r9
    r11 = v3069;

    // 0x180f27398: mov r9, rdi
    r9 = v3225;

    // 0x180f273a1: mov r10, r9
    r10 = v3357;

    // 0x180f273be: or r8, r9
    r8 = v3370;

    // 0x180f273c3: mov r9, r10
    r9 = v3368;

    // 0x180f273c6: mov r11, r10
    r11 = v3368;

    // 0x180f273f4: or rdi, r9
    rdi = v3481;

    // 0x180f273f7: mov r8, r11
    r8 = v3434;

    // 0x180f2740e: btr rdi, 0x3f
    rdi = v3502;

    // 0x180f27413: or rdi, rax
    rdi = v3545;

    // 0x180f2742d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2792;

    // 0x180f2743a: mov r8, r15
    r8 = v2932;

    // 0x180f2743d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2851;

    // 0x180f27441: or r8, rdx
    r8 = v3585;

    // 0x180f2744b: mov rax, rcx
    rax = v3594;

    // 0x180f27480: mov rax, rcx
    rax = v3594;

    // 0x180f27486: mov r9, rax
    r9 = v3651;

    // 0x180f27499: mov r9, rcx
    r9 = v3594;

    // 0x180f2749c: mov r10, rcx
    r10 = v3594;

    // 0x180f2749f: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3128;

    // 0x180f274a6: sub r9, rbx
    r9 = t7;

    // 0x180f274b4: add r15, r11
    r15 = v3701;

    // 0x180f27531: imul r9, rcx
    r9 = v3841;

    // 0x180f27555: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2962;

    // 0x180f27559: imul r8, rbx
    r8 = v3880;

    // 0x180f2757a: add r9, rdi
    r9 = v3928;

    // 0x180f2758d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3206;

    // 0x180f27591: sub rsi, r10
    rsi = t8;

    // 0x180f27594: mov r11, rbx
    r11 = v3888;

    // 0x180f27597: imul r11, rsi
    r11 = v3967;

    // 0x180f2759b: sub rax, r11
    rax = t9;

    // 0x180f275a8: add rdx, rax
    rdx = t10;

    // 0x180f275bc: add rax, rsi
    rax = t11;

    // 0x180f275c9: add rsi, rax
    rsi = t12;

    // 0x180f275d9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3034;

    // 0x180f275e6: imul rsi, rbx
    rsi = v4029;

    // 0x180f275ee: sub rdx, rsi
    rdx = t13;

    // 0x180f27602: mov r8, qword ptr [rbp - 0x70]
    r8 = v3193;

    // 0x180f27606: mov r13, r8
    r13 = v4100;

    // 0x180f27609: xor r13, r12
    r13 = v4098;

    // 0x180f27610: mov rcx, r13
    rcx = v4111;

    // 0x180f27617: mov rsi, r13
    rsi = v4111;

    // 0x180f2762b: add r10, rdx
    r10 = t14;

    // 0x180f2763f: mov r12, r8
    r12 = v4100;

    // 0x180f27642: xor r12, rdx
    r12 = v4161;

    // 0x180f27649: mov rcx, r12
    rcx = v4172;

    // 0x180f27650: mov rax, r12
    rax = v4172;

    // 0x180f2765d: mov rdi, rax
    rdi = v4201;

    // 0x180f2766a: mov rax, r8
    rax = v4100;

    // 0x180f2766d: xor rax, r13
    rax = v4210;

    // 0x180f27674: mov rcx, rax
    rcx = v4221;

    // 0x180f2767b: mov r12, rax
    r12 = v4221;

    // 0x180f2769d: mov rdx, r8
    rdx = v4100;

    // 0x180f276a0: xor rdx, rax
    rdx = v4272;

    // 0x180f276a7: mov rcx, rdx
    rcx = v4283;

    // 0x180f276ae: mov r13, rdx
    r13 = v4283;

    // 0x180f27704: sub r13, r8
    r13 = v4370;

    // 0x180f27707: imul r13, rbx
    r13 = v4389;

    // 0x180f2770b: add r13, r8
    r13 = v4397;

    // 0x180f27715: add r11, rdx
    r11 = t15;

    // 0x180f2771c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2851;

    // 0x180f27720: mov r11, qword ptr [rbp - 0x10]
    r11 = v3991;

    // 0x180f2775d: mov rdx, r8
    rdx = v4100;

    // 0x180f27760: xor rdx, rdi
    rdx = v4508;

    // 0x180f27767: mov rcx, rdx
    rcx = v4519;

    // 0x180f2776e: mov rax, rdx
    rax = v4519;

    // 0x180f27794: mov rdi, rdx
    rdi = v4583;

    // 0x180f277a1: mov rsi, r8
    rsi = v4100;

    // 0x180f277a4: xor rsi, rdx
    rsi = v4587;

    // 0x180f277ab: mov rcx, rsi
    rcx = v4598;

    // 0x180f277b2: mov rax, rsi
    rax = v4598;

    // 0x180f277c6: mov r11, qword ptr [rbp - 0x28]
    r11 = v3739;

    // 0x180f277d0: mov rbx, rdi
    rbx = v4642;

    // 0x180f277eb: mov rdi, r8
    rdi = v4100;

    // 0x180f277ee: xor rdi, rsi
    rdi = v4673;

    // 0x180f277f5: mov rcx, rdi
    rcx = v4684;

    // 0x180f277fc: mov rdx, rdi
    rdx = v4684;

    // 0x180f2781a: mov rdi, r8
    rdi = v4100;

    // 0x180f2781d: xor rdi, rsi
    rdi = v4731;

    // 0x180f27824: mov rcx, rdi
    rcx = v4742;

    // 0x180f2782b: mov r10, rdi
    r10 = v4742;

    // 0x180f27869: mov r11, qword ptr [rbp - 0x38]
    r11 = v3798;

    // 0x180f2787e: sub r10, r12
    r10 = v4846;

    // 0x180f27881: imul r10, rsi
    r10 = v4848;

    // 0x180f27895: mov rdi, r8
    rdi = v4100;

    // 0x180f27898: xor rdi, rsi
    rdi = v4869;

    // 0x180f2789f: mov rcx, rdi
    rcx = v4880;

    // 0x180f278a6: mov rbx, rdi
    rbx = v4880;

    // 0x180f278c5: mov rsi, r11
    rsi = v4826;

    // 0x180f278db: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4434;

    // 0x180f278df: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4411;

    // 0x180f278e3: mov rcx, qword ptr [rcx + rdx]
    rcx = v3632;

    // 0x180f278f2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4064;

    // 0x180f278f6: lea rcx, [rdx + rcx]
    rcx = t16;

    // 0x180f278fa: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4449;

    // 0x180f27910: mov r9, rdx
    r9 = v4992;

    // 0x180f27921: mov rsi, r8
    rsi = v4100;

    // 0x180f27924: xor rsi, rdx
    rsi = v5012;

    // 0x180f2792b: mov rcx, rsi
    rcx = v5023;

    // 0x180f27932: mov r8, rsi
    r8 = v5023;

    // 0x180f27946: add r10, r12
    r10 = v4856;

    // 0x180f2795d: add rdi, r10
    rdi = v5070;

    // 0x180f2796a: mov r8, r11
    r8 = v4984;

    // 0x180f2796d: xor r8, rdx
    r8 = v5108;

    // 0x180f27974: mov rcx, r8
    rcx = v5119;

    // 0x180f2797b: mov rax, r8
    rax = v5119;

    // 0x180f2798f: mov r9, r11
    r9 = v4984;

    // 0x180f27992: xor r9, rsi
    r9 = v5148;

    // 0x180f27999: mov rcx, r9
    rcx = v5159;

    // 0x180f279a0: mov r10, r9
    r10 = v5159;

    // 0x180f279d2: mov rsi, r11
    rsi = v4984;

    // 0x180f279d5: xor rsi, rdx
    rsi = v5226;

    // 0x180f279dc: mov rcx, rsi
    rcx = v5237;

    // 0x180f279e3: mov r9, rsi
    r9 = v5237;

    // 0x180f27a0b: mov r10, qword ptr [rbp - 0x20]
    r10 = v2962;

    // 0x180f27a26: imul rdx, rsi
    rdx = v5317;

    // 0x180f27a3a: mov r8, r11
    r8 = v4984;

    // 0x180f27a41: xor r8, rsi
    r8 = v5351;

    // 0x180f27a48: mov rcx, r8
    rcx = v5373;

    // 0x180f27a4f: mov r9, r8
    r9 = v5373;

    // 0x180f27a84: mov r8, r11
    r8 = v4984;

    // 0x180f27a87: xor r8, rsi
    r8 = v5446;

    // 0x180f27a8e: mov rcx, r8
    rcx = v5457;

    // 0x180f27a95: mov r10, r8
    r10 = v5457;

    // 0x180f27ab6: mov r8, r10
    r8 = v5506;

    // 0x180f27ac9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3128;

    // 0x180f27ad0: mov r10, r11
    r10 = v5544;

    // 0x180f27ad3: xor r10, rsi
    r10 = t17;

    // 0x180f27ad6: imul r10, rsi
    r10 = t18;

    // 0x180f27ada: mov rcx, r10
    rcx = v5555;

    // 0x180f27add: shr rcx, 0x3c
    rcx = t19;

    // 0x180f27ae1: mov r9, r10
    r9 = v5555;

    // 0x180f27ae4: shr r9, 0x20
    r9 = t20;

    // 0x180f27ae8: shr r9, cl
    r9 = t21;

    // 0x180f27af8: xor r9, r10
    r9 = t22;

    // 0x180f27afb: imul r9, rsi
    r9 = t23;

    // 0x180f27b09: mov r10, r11
    r10 = v5544;

    // 0x180f27b0c: xor r10, rsi
    r10 = t24;

    // 0x180f27b0f: imul r10, rsi
    r10 = t25;

    // 0x180f27b13: mov rcx, r10
    rcx = v5616;

    // 0x180f27b16: shr rcx, 0x3c
    rcx = t26;

    // 0x180f27b1a: mov r8, r10
    r8 = v5616;

    // 0x180f27b1d: shr r8, 0x20
    r8 = t27;

    // 0x180f27b21: shr r8, cl
    r8 = t28;

    // 0x180f27b24: xor r8, r10
    r8 = t29;

    // 0x180f27b27: imul r8, rsi
    r8 = t30;

    // 0x180f27b2b: xor r9, r8
    r9 = t31;

    // 0x180f27b38: mov r10, r11
    r10 = v5544;

    // 0x180f27b3b: mov r12, r11
    r12 = v5544;

    // 0x180f27b3e: xor r10, rsi
    r10 = t32;

    // 0x180f27b41: imul r10, rsi
    r10 = t33;

    // 0x180f27b45: mov rcx, r10
    rcx = v5676;

    // 0x180f27b48: shr rcx, 0x3c
    rcx = t34;

    // 0x180f27b4c: mov r11, r10
    r11 = v5676;

    // 0x180f27b4f: shr r11, 0x20
    r11 = t35;

    // 0x180f27b53: shr r11, cl
    r11 = t36;

    // 0x180f27b60: xor rcx, r9
    rcx = t37;

    // 0x180f27b63: xor r11, r10
    r11 = t38;

    // 0x180f27b66: imul r11, rsi
    r11 = t39;

    // 0x180f27b6a: xor r11, r8
    r11 = t40;

    // 0x180f27b77: xor rbx, r11
    rbx = t41;

    // 0x180f27b7a: or rbx, rcx
    rbx = t42;

    // 0x180f27b87: mov r9, r12
    r9 = v5667;

    // 0x180f27b8a: mov r11, r12
    r11 = v5667;

    // 0x180f27b8d: xor r9, rsi
    r9 = t43;

    // 0x180f27b90: imul r9, rsi
    r9 = t44;

    // 0x180f27b94: mov rcx, r9
    rcx = v5761;

    // 0x180f27b97: shr rcx, 0x3c
    rcx = t45;

    // 0x180f27b9b: mov r10, r9
    r10 = v5761;

    // 0x180f27b9e: shr r10, 0x20
    r10 = t46;

    // 0x180f27ba2: shr r10, cl
    r10 = t47;

    // 0x180f27ba5: xor r10, r9
    r10 = t48;

    // 0x180f27ba8: imul r10, rsi
    r10 = t49;

    // 0x180f27bac: xor r10, r8
    r10 = t50;

    // 0x180f27bb9: xor rcx, r10
    rcx = t51;

    // 0x180f27bc4: mov r12, qword ptr [rbp - 0x18]
    r12 = v2851;

    // 0x180f27bce: lea r9, [rdx + rax]
    r9 = v5338;

    // 0x180f27bf3: or rcx, rbx
    rcx = t52;

    // 0x180f27bf6: sete sil
    rsi = t53;

    // 0x180f27bfa: mov rbx, rsi
    rbx = v5894;

    // 0x180f27c07: xor r11, rsi
    r11 = t54;

    // 0x180f27c0a: imul r11, rsi
    r11 = t55;

    // 0x180f27c0e: mov rcx, r11
    rcx = v5907;

    // 0x180f27c11: shr rcx, 0x3c
    rcx = t56;

    // 0x180f27c15: mov r14, r11
    r14 = v5907;

    // 0x180f27c18: shr r14, 0x20
    r14 = t57;

    // 0x180f27c1c: shr r14, cl
    r14 = t58;

    // 0x180f27c29: xor r14, r11
    r14 = t59;

    // 0x180f27c2c: imul r14, rsi
    r14 = t60;

    // 0x180f27c30: xor r14, r8
    r14 = t61;

    // 0x180f27c37: mov rcx, r14
    rcx = v5965;

    // 0x180f27c3a: sub rcx, rdi
    rcx = t62;

    // 0x180f27c3d: sub rcx, rdx
    rcx = t63;

    // 0x180f27c40: sub rcx, rax
    rcx = v5993;

    // 0x180f27c43: sub rcx, r10
    rcx = v6001;

    // 0x180f27c50: add rax, rcx
    rax = t64;

    // 0x180f27c5a: add r9, r10
    r9 = v6027;

    // 0x180f27c6e: add rcx, rax
    rcx = v6045;

    // 0x180f27c75: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3115;

    // 0x180f27c79: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3154;

    // 0x180f27c7d: sub rdx, rsi
    rdx = t65;

    // 0x180f27c80: mov rax, qword ptr [rbp - 0xb0]
    rax = v4642;

    // 0x180f27c8b: add rsi, rax
    rsi = v6078;

    // 0x180f27c8e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3167;

    // 0x180f27c95: sub rcx, rsi
    rcx = t66;

    // 0x180f27c98: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6104;

    // 0x180f27c9d: add rax, rcx
    rax = v6112;

    // 0x180f27ca0: sub rdx, rax
    rdx = t67;

    // 0x180f27ca3: add rcx, rsi
    rcx = t68;

    // 0x180f27ca6: mov rax, rdx
    rax = v6124;

    // 0x180f27ca9: mov r13, rdx
    r13 = v6124;

    // 0x180f27cb1: mov r10, qword ptr [rbp - 0x58]
    r10 = v4984;

    // 0x180f27cb5: mov rdx, r10
    rdx = v6148;

    // 0x180f27cb8: sub rdx, rcx
    rdx = t69;

    // 0x180f27cbb: sub rdx, rax
    rdx = v6152;

    // 0x180f27cbe: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6160;

    // 0x180f27cc3: add rdx, rax
    rdx = v6168;

    // 0x180f27ce0: mov rax, rcx
    rax = v6132;

    // 0x180f27ce3: neg rax
    rax = t70;

    // 0x180f27ce6: sub r13, rdx
    r13 = t71;

    // 0x180f27d0c: mov r8, r10
    r8 = v6148;

    // 0x180f27d19: mov r14, r10
    r14 = v6148;

    // 0x180f27d54: mov rsi, r10
    rsi = v6148;

    // 0x180f27da7: sub rax, rdx
    rax = t72;

    // 0x180f27daa: sub rax, r13
    rax = v6533;

    // 0x180f27dbb: add rsi, rax
    rsi = t73;

    // 0x180f27dbe: add rdi, rax
    rdi = t74;

    // 0x180f27dc1: add rdx, rcx
    rdx = t75;

    // 0x180f27dc4: add rdx, r13
    rdx = v6571;

    // 0x180f27dcf: sub rdi, rsi
    rdi = v6563;

    // 0x180f27dd2: add rdx, rsi
    rdx = v6579;

    // 0x180f27ddd: add rdx, rdi
    rdx = v6599;

    // 0x180f27de0: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x180f27de7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6057;

    // 0x180f27dfc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2818;

    // 0x180f27e3c: mov rax, rcx
    rax = v6704;

    // 0x180f27e43: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3719;

    // 0x180f27e51: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4642;

    // 0x180f27e58: mov rcx, r15
    rcx = v6735;

    // 0x180f27e5b: mov r13, qword ptr [rbp - 0x40]
    r13 = v3317;

    // 0x180f27e63: sub rax, rcx
    rax = v6712;

    // 0x180f27e66: imul rax, qword ptr [rbp - 0x28]
    rax = v6745;

    // 0x180f27e6b: lea rsi, [rcx + rax]
    rsi = v6753;

    // 0x180f27e76: sub r13, rsi
    r13 = t76;

    // 0x180f27e82: sub rdx, rcx
    rdx = v6727;

    // 0x180f27e88: sub rdx, r13
    rdx = v6801;

    // 0x180f27e98: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3298;

    // 0x180f27e9f: mov r8, qword ptr [rbp - 0x60]
    r8 = v4963;

    // 0x180f27ea7: sub r12, rcx
    r12 = v6831;

    // 0x180f27ebb: sub r10, rcx
    r10 = v6847;

    // 0x180f27ed5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6191;

    // 0x180f27ee6: or rbx, qword ptr [rbp - 0xa8]
    rbx = v2932;

    // 0x180f27eed: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5488;

    // 0x180f27ef1: or rbx, rdx
    rbx = v6923;

    // 0x180f27ef4: mov r8, qword ptr [rbp - 0x70]
    r8 = v3193;

    // 0x180f27ef8: lea rcx, [rax + r8]
    rcx = v6881;

    // 0x180f27f20: add rbx, rax
    rbx = v6881;

    // 0x180f27f23: add r14, rax
    r14 = v6881;

    // 0x180f27f26: mov rax, qword ptr [rbp - 0xe8]
    rax = v4464;

    // 0x180f27f2d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5506;

    // 0x180f27f4c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5965;

    // 0x180f27f50: sub rcx, rax
    rcx = t77;

    // 0x180f27f53: sub rcx, r8
    rcx = v7018;

    // 0x180f27f60: add rax, rcx
    rax = t78;

    // 0x180f27f7f: add rcx, rax
    rcx = v7061;

    // 0x180f27f82: mov r8, qword ptr [rbp - 0x28]
    r8 = v4828;

    // 0x180f27f86: imul rcx, r8
    rcx = v7063;

    // 0x180f27fad: sub rax, rcx
    rax = v7088;

    // 0x180f27fbd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5325;

    // 0x180f27fc1: imul r11, rsi
    r11 = v7131;

    // 0x180f27fe4: sub rax, rcx
    rax = v7156;

    // 0x180f27ff4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5863;

    // 0x180f28006: sub rax, rcx
    rax = v7189;

    // 0x180f28016: imul r9, rsi
    r9 = v6819;

    // 0x180f28021: mov rax, qword ptr [rbp - 0x40]
    rax = v6770;

    // 0x180f2802c: sub rax, r13
    rax = v7257;

    // 0x180f2802f: sub rax, r9
    rax = t79;

    // 0x180f2803a: sub r12, r13
    r12 = v6863;

    // 0x180f28040: sub r12, rax
    r12 = v7309;

    // 0x180f28047: sub r10, r13
    r10 = v6871;

    // 0x180f2804d: sub r10, rax
    r10 = v7337;

    // 0x180f28050: sub r10, r12
    r10 = v7345;

    // 0x180f28053: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5936;

    // 0x180f28066: or r9, r13
    r9 = v7369;

    // 0x180f28069: mov rax, qword ptr [rbp - 0x48]
    rax = v6936;

    // 0x180f2806d: sub rbx, rax
    rbx = v6963;

    // 0x180f2807b: sub r14, rax
    r14 = v6971;

    // 0x180f2807e: sub r14, rbx
    r14 = v7408;

    // 0x180f2808c: mov rax, qword ptr [rbp - 0x18]
    rax = v7036;

    // 0x180f280a0: or r13, r11
    r13 = v7207;

    // 0x180f280a3: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3238;

    // 0x180f280ae: mov r14, qword ptr [rbp - 0x50]
    r14 = v6666;

    // 0x180f280b2: sub r14, r15
    r14 = v7484;

    // 0x180f280b5: imul r14, r8
    r14 = v7486;

    // 0x180f280b9: mov rax, qword ptr [rbp - 0x130]
    rax = v3180;

    // 0x180f280c0: mov r8, qword ptr [rbp - 0x120]
    r8 = v3069;

    // 0x180f280c7: add rax, r8
    rax = t80;

    // 0x180f280ca: sub rax, r15
    rax = v7502;

    // 0x180f280cd: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3336;

    // 0x180f280d4: sub rdi, r15
    rdi = v7518;

    // 0x180f280d7: lea rcx, [r15 + r14]
    rcx = v7494;

    // 0x180f280db: sub rax, r14
    rax = t81;

    // 0x180f280eb: mov r14, qword ptr [rbp - 0x100]
    r14 = v3034;

    // 0x180f280fc: sub rdx, rcx
    rdx = t82;

    // 0x180f280ff: mov rsi, rdx
    rsi = v7566;

    // 0x180f28102: mov r8, qword ptr [rbp - 0x10]
    r8 = v4992;

    // 0x180f2810a: sub rax, rsi
    rax = v7530;

    // 0x180f2810d: sub rdx, rsi
    rdx = v7566;

    // 0x180f28110: sub rdi, rsi
    rdi = v7538;

    // 0x180f28116: add rcx, rsi
    rcx = v7606;

    // 0x180f28119: mov r11, qword ptr [rbp - 0x38]
    r11 = v5325;

    // 0x180f2811d: imul rax, r11
    rax = v7582;

    // 0x180f28121: sub rdx, rax
    rdx = t83;

    // 0x180f28124: sub rdi, rax
    rdi = t84;

    // 0x180f28127: add rcx, rax
    rcx = t85;

    // 0x180f2812f: sub rdi, rdx
    rdi = v7636;

    // 0x180f28132: add rcx, rdx
    rcx = v7644;

    // 0x180f28139: add rcx, rdi
    rcx = v7664;

    // 0x180f2813c: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x180f2815b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6757;

    // 0x180f28165: add rcx, qword ptr [rbp - 0x148]
    rcx = v7717;

    // 0x180f28173: add rcx, qword ptr [rbp - 0x40]
    rcx = v7733;

    // 0x180f28177: add rcx, r12
    rcx = v7741;

    // 0x180f2817a: add rcx, r10
    rcx = v7749;

    // 0x180f28184: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3298;

    // 0x180f2818b: add r15, qword ptr [rbp - 0xb8]
    r15 = t86;

    // 0x180f28196: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4642;

    // 0x180f281a0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3102;

    // 0x180f281a7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3141;

    // 0x180f281ae: sub rdi, rdx
    rdi = t87;

    // 0x180f281bf: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4963;

    // 0x180f281c3: sub rdi, rdx
    rdi = t88;

    // 0x180f281c6: sub rdi, rcx
    rdi = v7833;

    // 0x180f281c9: mov r10, r11
    r10 = v7622;

    // 0x180f281cc: imul rdi, r11
    rdi = v7841;

    // 0x180f281d0: mov r11, rdi
    r11 = v7851;

    // 0x180f281d3: or r10, r8
    r10 = v7849;

    // 0x180f281d6: mov rdx, r14
    rdx = v7788;

    // 0x180f281d9: mov rax, r15
    rax = v7778;

    // 0x180f281e0: mov r8, qword ptr [rbp - 0x80]
    r8 = v6704;

    // 0x180f281e4: sub r8, rdx
    r8 = v7872;

    // 0x180f281e7: mov r12, qword ptr [rbp - 0x28]
    r12 = v4828;

    // 0x180f281eb: imul r8, r12
    r8 = v7874;

    // 0x180f281ef: mov rdi, r13
    rdi = v7471;

    // 0x180f281f2: or rdi, r10
    rdi = v7857;

    // 0x180f281f5: mov r15, qword ptr [rbp - 0x20]
    r15 = v5488;

    // 0x180f281f9: or rdi, r15
    rdi = v7890;

    // 0x180f281fc: sub rax, rdx
    rax = v7866;

    // 0x180f281ff: sub rax, r8
    rax = t89;

    // 0x180f28202: imul rax, rdi
    rax = v7914;

    // 0x180f28206: add rdx, rsi
    rdx = v7707;

    // 0x180f2820c: add rdx, rax
    rdx = t90;

    // 0x180f2820f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2673;

    // 0x180f2821d: mov rax, qword ptr [rbp - 0x118]
    rax = v3102;

    // 0x180f28224: add rax, rcx
    rax = v7963;

    // 0x180f28227: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7801;

    // 0x180f2822e: sub rdx, rcx
    rdx = v7973;

    // 0x180f28231: add rax, r11
    rax = t91;

    // 0x180f28234: sub rdx, r11
    rdx = t92;

    // 0x180f28237: mov rcx, r15
    rcx = v7897;

    // 0x180f2823a: or r10, r15
    r10 = v7857;

    // 0x180f2823d: or rcx, r13
    rcx = v7471;

    // 0x180f28244: add rdx, rax
    rdx = v7983;

    // 0x180f2825c: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2805;

    // 0x180f28263: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3069;

    // 0x180f2826a: add rcx, rdx
    rcx = t93;

    // 0x180f28271: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6666;

    // 0x180f28275: sub rsi, r14
    rsi = v8060;

    // 0x180f28278: imul rsi, r12
    rsi = v8062;

    // 0x180f2827c: sub rcx, r14
    rcx = v8048;

    // 0x180f2827f: sub rcx, rsi
    rcx = t94;

    // 0x180f28282: imul rcx, r10
    rcx = v8082;

    // 0x180f28286: add rdx, qword ptr [rbp - 0x58]
    rdx = v8046;

    // 0x180f2828a: sub rdx, r14
    rdx = v8094;

    // 0x180f2828d: add r14, rbx
    r14 = v7558;

    // 0x180f28296: sub rdx, rcx
    rdx = t95;

    // 0x180f28299: add r14, rcx
    r14 = t96;

    // 0x180f282a0: add r14, rdx
    r14 = v8142;

    // 0x180f282a3: mov r12, r8
    r12 = v7950;

    // 0x180f282ad: mov rax, qword ptr [rbp - 0x128]
    rax = v3167;

    // 0x180f282b4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3368;

    // 0x180f282bb: sub rax, rcx
    rax = v8175;

    // 0x180f282be: imul r9, rax
    r9 = v8179;

    // 0x180f282c2: add r9, rcx
    r9 = v8187;

    // 0x180f282d6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3180;

    // 0x180f282dd: imul rax, rcx
    rax = t97;

    // 0x180f282e5: add rax, rcx
    rax = v8212;

    // 0x180f282ef: mov rax, qword ptr [rbp - 0x48]
    rax = v6936;

    // 0x180f282f3: add rax, qword ptr [rbp - 0x160]
    rax = v4370;

    // 0x180f282fa: add rax, qword ptr [rbp - 0x158]
    rax = v8243;

    // 0x180f28301: add rax, qword ptr [rbp - 0x150]
    rax = v8251;

    // 0x180f2830f: mov rax, qword ptr [rbp - 0xe8]
    rax = v4464;

    // 0x180f2831d: add rax, qword ptr [rbp - 0x70]
    rax = v8280;

    // 0x180f28321: mov rcx, rax
    rcx = v8288;

    // 0x180f28331: add rax, qword ptr [rbp - 0x18]
    rax = v8300;

    // 0x180f2833c: add rdi, qword ptr [rbp - 0x108]
    rdi = v2792;

    // 0x180f2834a: add rdi, qword ptr [rbp - 0x98]
    rdi = v8335;

    // 0x180f28358: add rdi, qword ptr [rbp - 0x30]
    rdi = v8351;

    // 0x180f2835c: add rdi, qword ptr [rbp - 0x88]
    rdi = v8359;

    // 0x180f28363: add rdi, qword ptr [rbp - 0x78]
    rdi = v8367;

    // 0x180f2837f: pop rbp
    rbp = v2057;

    // 0x1803c98e8: mov rsp, r12
    rsp = v8162;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6611;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7676;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7757;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7942;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8019;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8154;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8191;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8222;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8259;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8443;

    // 0x18014a178: mov rax, rcx
    rax = v8441;

    // 0x18014a185: mov rsi, rcx
    rsi = v8441;

    // 0x18014a188: imul rsi, r11
    rsi = t98;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8549;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t99;

    // 0x18014a193: mov rcx, rsi
    rcx = v8549;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t100;

    // 0x18014a19a: shr rdx, cl
    rdx = t101;

    // 0x18014a19d: xor rdx, rsi
    rdx = t102;

    // 0x18014a1a0: imul rdx, r11
    rdx = t103;

    // 0x18014a1a4: xor rdx, rax
    rdx = t104;

    // 0x18014a1b1: imul rax, rdx
    rax = t105;

    // 0x18014a1bf: xor rcx, rax
    rcx = t106;

    // 0x18014a1d1: imul rdx, rax
    rdx = t107;

    // 0x18014a1df: xor rsi, rdx
    rsi = t108;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8604;

    // 0x18014a1ea: mov rax, r11
    rax = v8634;

    // 0x18014a1ed: mul r10
    rax = t109;
    rdx = t110;

    // 0x18014a1f0: div r8
    rax = t111;
    rdx = t112;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee7f = t120;
    *(uint8_t*)0x7fff001fee7e = t121;
    *(uint8_t*)0x7fff001fee7d = t122;
    *(uint8_t*)0x7fff001fee7c = t123;
    *(uint8_t*)0x7fff001fee7b = t124;
    *(uint8_t*)0x7fff001fee7a = t125;
    *(uint8_t*)0x7fff001fee79 = t126;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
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
    *(uint8_t*)0x7fff001feebf = t134;
    *(uint8_t*)0x7fff001feebe = t135;
    *(uint8_t*)0x7fff001feebd = t136;
    *(uint8_t*)0x7fff001feebc = t137;
    *(uint8_t*)0x7fff001feebb = t138;
    *(uint8_t*)0x7fff001feeba = t139;
    *(uint8_t*)0x7fff001feeb9 = t140;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t141;
    *(uint8_t*)0x7fff001feec6 = t142;
    *(uint8_t*)0x7fff001feec5 = t143;
    *(uint8_t*)0x7fff001feec4 = t144;
    *(uint8_t*)0x7fff001feec3 = t145;
    *(uint8_t*)0x7fff001feec2 = t146;
    *(uint8_t*)0x7fff001feec1 = t147;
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
    *(uint8_t*)0x7fff001feee7 = t148;
    *(uint8_t*)0x7fff001feee6 = t149;
    *(uint8_t*)0x7fff001feee5 = t150;
    *(uint8_t*)0x7fff001feee4 = t151;
    *(uint8_t*)0x7fff001feee3 = t152;
    *(uint8_t*)0x7fff001feee2 = t153;
    *(uint8_t*)0x7fff001feee1 = t154;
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
    *(uint8_t*)0x7fff001feeff = t155;
    *(uint8_t*)0x7fff001feefe = t156;
    *(uint8_t*)0x7fff001feefd = t157;
    *(uint8_t*)0x7fff001feefc = t158;
    *(uint8_t*)0x7fff001feefb = t159;
    *(uint8_t*)0x7fff001feefa = t160;
    *(uint8_t*)0x7fff001feef9 = t161;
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
    *(uint8_t*)0x7fff001fef0f = t162;
    *(uint8_t*)0x7fff001fef0e = t163;
    *(uint8_t*)0x7fff001fef0d = t164;
    *(uint8_t*)0x7fff001fef0c = t165;
    *(uint8_t*)0x7fff001fef0b = t166;
    *(uint8_t*)0x7fff001fef0a = t167;
    *(uint8_t*)0x7fff001fef09 = t168;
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
    *(uint8_t*)0x7fff001fef37 = t169;
    *(uint8_t*)0x7fff001fef36 = t170;
    *(uint8_t*)0x7fff001fef35 = t171;
    *(uint8_t*)0x7fff001fef34 = t172;
    *(uint8_t*)0x7fff001fef33 = t173;
    *(uint8_t*)0x7fff001fef32 = t174;
    *(uint8_t*)0x7fff001fef31 = t175;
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
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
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
    *(uint8_t*)0x7fff001fef7f = t183;
    *(uint8_t*)0x7fff001fef7e = t184;
    *(uint8_t*)0x7fff001fef7d = t185;
    *(uint8_t*)0x7fff001fef7c = t186;
    *(uint8_t*)0x7fff001fef7b = t187;
    *(uint8_t*)0x7fff001fef7a = t188;
    *(uint8_t*)0x7fff001fef79 = t189;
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
    *(uint8_t*)0x7fff001fefbf = t190;
    *(uint8_t*)0x7fff001fefbe = t191;
    *(uint8_t*)0x7fff001fefbd = t192;
    *(uint8_t*)0x7fff001fefbc = t193;
    *(uint8_t*)0x7fff001fefbb = t194;
    *(uint8_t*)0x7fff001fefba = t195;
    *(uint8_t*)0x7fff001fefb9 = t196;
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

    // 0x1803a0e1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814f8d28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814f8d39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f2718c: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f2719c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x180f271ab: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t197;
    *(uint8_t*)0x7fff001fecb6 = t198;
    *(uint8_t*)0x7fff001fecb5 = t199;
    *(uint8_t*)0x7fff001fecb4 = t200;
    *(uint8_t*)0x7fff001fecb3 = t201;
    *(uint8_t*)0x7fff001fecb2 = t202;
    *(uint8_t*)0x7fff001fecb1 = t203;
    *(uint64_t*)0x7fff001fecb0 = v2805;

    // 0x180f271c4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf0bfcfb977e8fea5;

    // 0x180f271d7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf0bfcfb977e8fea6;

    // 0x180f2720b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x180f2721f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x2a545dba98c9d2a1;

    // 0x180f27226: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2932;

    // 0x180f27239: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x2a545dba98c9d2a2;

    // 0x180f2723f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2962;

    // 0x180f27274: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x5b;
    *(uint8_t*)0x7fff001fed46 = 0x28;
    *(uint8_t*)0x7fff001fed45 = 0x4e;
    *(uint8_t*)0x7fff001fed44 = 0x3b;
    *(uint8_t*)0x7fff001fed43 = 0x55;
    *(uint8_t*)0x7fff001fed42 = 0x3c;
    *(uint8_t*)0x7fff001fed41 = 0x4c;
    *(uint64_t*)0x7fff001fed40 = v3016;

    // 0x180f27283: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3034;

    // 0x180f272ae: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x74;
    *(uint8_t*)0x7fff001fecfe = 0x5b;
    *(uint8_t*)0x7fff001fecfd = 0xe9;
    *(uint8_t*)0x7fff001fecfc = 0xc7;
    *(uint8_t*)0x7fff001fecfb = 0x7e;
    *(uint8_t*)0x7fff001fecfa = 0x17;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v3089;

    // 0x180f272ba: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t204;
    *(uint8_t*)0x7fff001fed1e = t205;
    *(uint8_t*)0x7fff001fed1d = t206;
    *(uint8_t*)0x7fff001fed1c = t207;
    *(uint8_t*)0x7fff001fed1b = t208;
    *(uint8_t*)0x7fff001fed1a = t209;
    *(uint8_t*)0x7fff001fed19 = t210;
    *(uint64_t*)0x7fff001fed18 = v3102;

    // 0x180f272c6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t211;
    *(uint8_t*)0x7fff001fede6 = t212;
    *(uint8_t*)0x7fff001fede5 = t213;
    *(uint8_t*)0x7fff001fede4 = t214;
    *(uint8_t*)0x7fff001fede3 = t215;
    *(uint8_t*)0x7fff001fede2 = t216;
    *(uint8_t*)0x7fff001fede1 = t217;
    *(uint64_t*)0x7fff001fede0 = v3115;

    // 0x180f272d2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t218;
    *(uint8_t*)0x7fff001fed7e = t219;
    *(uint8_t*)0x7fff001fed7d = t220;
    *(uint8_t*)0x7fff001fed7c = t221;
    *(uint8_t*)0x7fff001fed7b = t222;
    *(uint8_t*)0x7fff001fed7a = t223;
    *(uint8_t*)0x7fff001fed79 = t224;
    *(uint64_t*)0x7fff001fed78 = v3128;

    // 0x180f272e1: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t225;
    *(uint8_t*)0x7fff001fed6e = t226;
    *(uint8_t*)0x7fff001fed6d = t227;
    *(uint8_t*)0x7fff001fed6c = t228;
    *(uint8_t*)0x7fff001fed6b = t229;
    *(uint8_t*)0x7fff001fed6a = t230;
    *(uint8_t*)0x7fff001fed69 = t231;
    *(uint64_t*)0x7fff001fed68 = v3141;

    // 0x180f272f0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3154;

    // 0x180f272fc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t232;
    *(uint8_t*)0x7fff001fed0e = t233;
    *(uint8_t*)0x7fff001fed0d = t234;
    *(uint8_t*)0x7fff001fed0c = t235;
    *(uint8_t*)0x7fff001fed0b = t236;
    *(uint8_t*)0x7fff001fed0a = t237;
    *(uint8_t*)0x7fff001fed09 = t238;
    *(uint64_t*)0x7fff001fed08 = v3167;

    // 0x180f2730b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t239;
    *(uint8_t*)0x7fff001fed06 = t240;
    *(uint8_t*)0x7fff001fed05 = t241;
    *(uint8_t*)0x7fff001fed04 = t242;
    *(uint8_t*)0x7fff001fed03 = t243;
    *(uint8_t*)0x7fff001fed02 = t244;
    *(uint8_t*)0x7fff001fed01 = t245;
    *(uint64_t*)0x7fff001fed00 = v3180;

    // 0x180f2731a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3193;

    // 0x180f27326: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
    *(uint64_t*)0x7fff001fee20 = v3206;

    // 0x180f2733f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x9d;
    *(uint8_t*)0x7fff001fed16 = 0xf3;
    *(uint8_t*)0x7fff001fed15 = 0x84;
    *(uint8_t*)0x7fff001fed14 = 0xd1;
    *(uint8_t*)0x7fff001fed13 = 0x3;
    *(uint8_t*)0x7fff001fed12 = 0x74;
    *(uint8_t*)0x7fff001fed11 = 0x4b;
    *(uint64_t*)0x7fff001fed10 = v3069;

    // 0x180f27349: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t253;
    *(uint8_t*)0x7fff001fecc6 = t254;
    *(uint8_t*)0x7fff001fecc5 = t255;
    *(uint8_t*)0x7fff001fecc4 = t256;
    *(uint8_t*)0x7fff001fecc3 = t257;
    *(uint8_t*)0x7fff001fecc2 = t258;
    *(uint8_t*)0x7fff001fecc1 = t259;
    *(uint64_t*)0x7fff001fecc0 = v3238;

    // 0x180f2735d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x88;
    *(uint8_t*)0x7fff001fed26 = 0x64;
    *(uint8_t*)0x7fff001fed25 = 0xe5;
    *(uint8_t*)0x7fff001fed24 = 0x41;
    *(uint8_t*)0x7fff001fed23 = 0xe2;
    *(uint8_t*)0x7fff001fed22 = 0x9b;
    *(uint8_t*)0x7fff001fed21 = 0x10;
    *(uint64_t*)0x7fff001fed20 = v3259;

    // 0x180f27367: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3277;

    // 0x180f2737b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xa1;
    *(uint8_t*)0x7fff001fed3e = 0xeb;
    *(uint8_t*)0x7fff001fed3d = 0x93;
    *(uint8_t*)0x7fff001fed3c = 0x31;
    *(uint8_t*)0x7fff001fed3b = 0xc;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0xd5;
    *(uint64_t*)0x7fff001fed38 = v3298;

    // 0x180f27385: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t260;
    *(uint8_t*)0x7fff001fedf6 = t261;
    *(uint8_t*)0x7fff001fedf5 = t262;
    *(uint8_t*)0x7fff001fedf4 = t263;
    *(uint8_t*)0x7fff001fedf3 = t264;
    *(uint8_t*)0x7fff001fedf2 = t265;
    *(uint8_t*)0x7fff001fedf1 = t266;
    *(uint64_t*)0x7fff001fedf0 = v3317;

    // 0x180f2738c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x9d;
    *(uint8_t*)0x7fff001fecce = 0xf3;
    *(uint8_t*)0x7fff001feccd = 0x84;
    *(uint8_t*)0x7fff001feccc = 0xd1;
    *(uint8_t*)0x7fff001feccb = 0x3;
    *(uint8_t*)0x7fff001fecca = 0x74;
    *(uint8_t*)0x7fff001fecc9 = 0x4b;
    *(uint64_t*)0x7fff001fecc8 = v3336;

    // 0x180f273b0: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x18;

    // 0x180f273c9: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3368;

    // 0x180f273da: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f273fe: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f27455: mov qword ptr [rax + rdi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x34;
    *(uint8_t*)0x19 = 0xe;
    *(uint64_t*)0x18 = v3575;

    // 0x180f274c4: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3719;

    // 0x180f274d8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3739;

    // 0x180f274f3: cmp r14, r11
    *(bytes<0>*)<sym> = 0x4406e92ab0291951;

    // 0x180f27506: cmp r14, r11
    *(bytes<0>*)<sym> = 0x4406e92ab0291952;

    // 0x180f2750c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3798;

    // 0x180f27510: mov qword ptr [r9 + rbx], rdi
    *(uint8_t*)0x7 = 0x37;
    *(uint8_t*)0x6 = 0x13;
    *(uint8_t*)0x5 = 0xba;
    *(uint8_t*)0x4 = 0x60;
    *(uint8_t*)0x3 = 0xe5;
    *(uint8_t*)0x2 = 0xe2;
    *(uint8_t*)0x1 = 0x5d;
    *(uint64_t*)0x0 = v3632;

    // 0x180f275ab: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
    *(uint64_t*)0x7fff001fee20 = v3991;

    // 0x180f275ea: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t274;
    *(uint8_t*)0x7fff001fedce = t275;
    *(uint8_t*)0x7fff001fedcd = t276;
    *(uint8_t*)0x7fff001fedcc = t277;
    *(uint8_t*)0x7fff001fedcb = t278;
    *(uint8_t*)0x7fff001fedca = t279;
    *(uint8_t*)0x7fff001fedc9 = t280;
    *(uint64_t*)0x7fff001fedc8 = v4064;

    // 0x180f275f1: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180f276e9: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4350;

    // 0x180f276fd: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0xf1;
    *(uint8_t*)0x7fff001fecd2 = 0x17;
    *(uint8_t*)0x7fff001fecd1 = 0x78;
    *(uint64_t*)0x7fff001fecd0 = v4370;

    // 0x180f27718: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t281;
    *(uint8_t*)0x7fff001fedd6 = t282;
    *(uint8_t*)0x7fff001fedd5 = t283;
    *(uint8_t*)0x7fff001fedd4 = t284;
    *(uint8_t*)0x7fff001fedd3 = t285;
    *(uint8_t*)0x7fff001fedd2 = t286;
    *(uint8_t*)0x7fff001fedd1 = t287;
    *(uint64_t*)0x7fff001fedd0 = v4411;

    // 0x180f27728: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4434;

    // 0x180f27730: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4449;

    // 0x180f27737: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb5;
    *(uint8_t*)0x7fff001fed4e = 0x81;
    *(uint8_t*)0x7fff001fed4d = 0x6a;
    *(uint8_t*)0x7fff001fed4c = 0xcc;
    *(uint8_t*)0x7fff001fed4b = 0x49;
    *(uint8_t*)0x7fff001fed4a = 0x69;
    *(uint8_t*)0x7fff001fed49 = 0x5;
    *(uint64_t*)0x7fff001fed48 = v4464;

    // 0x180f2778e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xecfa62b2140328c3;

    // 0x180f277ca: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x180330fef = 0x0;
    *(uint8_t*)0x180330fee = 0x0;
    *(uint8_t*)0x180330fed = 0x0;
    *(uint8_t*)0x180330fec = 0x0;
    *(uint8_t*)0x180330feb = 0x3c;
    *(uint8_t*)0x180330fea = 0x74;
    *(uint8_t*)0x180330fe9 = 0xbc;
    *(uint64_t*)0x180330fe8 = v4629;

    // 0x180f277d3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4642;

    // 0x180f27870: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4828;

    // 0x180f278ba: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x180330ff7 = 0x0;
    *(uint8_t*)0x180330ff6 = 0x0;
    *(uint8_t*)0x180330ff5 = 0x0;
    *(uint8_t*)0x180330ff4 = 0x0;
    *(uint8_t*)0x180330ff3 = 0xf1;
    *(uint8_t*)0x180330ff2 = 0x17;
    *(uint8_t*)0x180330ff1 = 0x78;
    *(uint64_t*)0x180330ff0 = v4401;

    // 0x180f278d8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe61ad9c5dc2a616c;

    // 0x180f278e7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x37;
    *(uint8_t*)0x7fff001fedd6 = 0x13;
    *(uint8_t*)0x7fff001fedd5 = 0xba;
    *(uint8_t*)0x7fff001fedd4 = 0x60;
    *(uint8_t*)0x7fff001fedd3 = 0xe5;
    *(uint8_t*)0x7fff001fedd2 = 0xe2;
    *(uint8_t*)0x7fff001fedd1 = 0x5d;
    *(uint64_t*)0x7fff001fedd0 = v4963;

    // 0x180f27913: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4992;

    // 0x180f27a07: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x180f27a22: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5325;

    // 0x180f27a3d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4984;

    // 0x180f27a73: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa75b5458c0553eaf;

    // 0x180f27aaf: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5506;

    // 0x180f27bc0: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5488;

    // 0x180f27be6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5863;

    // 0x180f27c22: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5936;

    // 0x180f27c33: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t288;
    *(uint8_t*)0x7fff001fee1e = t289;
    *(uint8_t*)0x7fff001fee1d = t290;
    *(uint8_t*)0x7fff001fee1c = t291;
    *(uint8_t*)0x7fff001fee1b = t292;
    *(uint8_t*)0x7fff001fee1a = t293;
    *(uint8_t*)0x7fff001fee19 = t294;
    *(uint64_t*)0x7fff001fee18 = v5965;

    // 0x180f27c71: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x30;
    *(uint8_t*)0x7fff001fedce = 0x81;
    *(uint8_t*)0x7fff001fedcd = 0x82;
    *(uint8_t*)0x7fff001fedcc = 0x38;
    *(uint8_t*)0x7fff001fedcb = 0xd;
    *(uint8_t*)0x7fff001fedca = 0xb4;
    *(uint8_t*)0x7fff001fedc9 = 0x37;
    *(uint64_t*)0x7fff001fedc8 = v6057;

    // 0x180f27cd6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6191;

    // 0x180f27d2a: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f27d31: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x2b2cce;

    // 0x180f27d68: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f27d82: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x6d9c3;

    // 0x180f27deb: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0x82;
    *(uint8_t*)0x7fff001fee44 = 0x38;
    *(uint8_t*)0x7fff001fee43 = 0xd;
    *(uint8_t*)0x7fff001fee42 = 0xb4;
    *(uint8_t*)0x7fff001fee41 = 0x37;
    *(uint64_t*)0x7fff001fee40 = v6621;

    // 0x180f27dee: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t295;
    *(uint8_t*)0x7fff001fee7e = t296;
    *(uint8_t*)0x7fff001fee7d = t297;
    *(uint8_t*)0x7fff001fee7c = t298;
    *(uint8_t*)0x7fff001fee7b = t299;
    *(uint8_t*)0x7fff001fee7a = t300;
    *(uint8_t*)0x7fff001fee79 = t301;
    *(uint64_t*)0x7fff001fee78 = v6611;

    // 0x180f27e17: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xc4;
    *(uint8_t*)0x7fff001fede6 = 0x80;
    *(uint8_t*)0x7fff001fede5 = 0x40;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0x13;
    *(uint8_t*)0x7fff001fede2 = 0x8d;
    *(uint8_t*)0x7fff001fede1 = 0x17;
    *(uint64_t*)0x7fff001fede0 = v6666;

    // 0x180f27e3f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0x57;
    *(uint8_t*)0x7fff001fedb5 = 0xcf;
    *(uint8_t*)0x7fff001fedb4 = 0x63;
    *(uint8_t*)0x7fff001fedb3 = 0xfc;
    *(uint8_t*)0x7fff001fedb2 = 0xd3;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v6704;

    // 0x180f27e6f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xe9;
    *(uint8_t*)0x7fff001fed96 = 0x57;
    *(uint8_t*)0x7fff001fed95 = 0xcf;
    *(uint8_t*)0x7fff001fed94 = 0x63;
    *(uint8_t*)0x7fff001fed93 = 0xfc;
    *(uint8_t*)0x7fff001fed92 = 0xd3;
    *(uint8_t*)0x7fff001fed91 = 0xe3;
    *(uint64_t*)0x7fff001fed90 = v6757;

    // 0x180f27e79: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t302;
    *(uint8_t*)0x7fff001fedf6 = t303;
    *(uint8_t*)0x7fff001fedf5 = t304;
    *(uint8_t*)0x7fff001fedf4 = t305;
    *(uint8_t*)0x7fff001fedf3 = t306;
    *(uint8_t*)0x7fff001fedf2 = t307;
    *(uint8_t*)0x7fff001fedf1 = t308;
    *(uint64_t*)0x7fff001fedf0 = v6770;

    // 0x180f27ed9: or byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x7a;

    // 0x180f27f00: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6936;

    // 0x180f27f48: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7001;

    // 0x180f27f63: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t309;
    *(uint8_t*)0x7fff001fee1e = t310;
    *(uint8_t*)0x7fff001fee1d = t311;
    *(uint8_t*)0x7fff001fee1c = t312;
    *(uint8_t*)0x7fff001fee1b = t313;
    *(uint8_t*)0x7fff001fee1a = t314;
    *(uint8_t*)0x7fff001fee19 = t315;
    *(uint64_t*)0x7fff001fee18 = v7036;

    // 0x180f27f8a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x45;
    *(uint8_t*)0x7fff001fed8e = 0xef;
    *(uint8_t*)0x7fff001fed8d = 0xd;
    *(uint8_t*)0x7fff001fed8c = 0x9a;
    *(uint8_t*)0x7fff001fed8b = 0x2f;
    *(uint8_t*)0x7fff001fed8a = 0x9f;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v7073;

    // 0x180f27fa6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7106;

    // 0x180f27fc5: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xa2;
    *(uint8_t*)0x7fff001feda6 = 0x8d;
    *(uint8_t*)0x7fff001feda5 = 0xe3;
    *(uint8_t*)0x7fff001feda4 = 0xa0;
    *(uint8_t*)0x7fff001feda3 = 0xb4;
    *(uint8_t*)0x7fff001feda2 = 0x9;
    *(uint8_t*)0x7fff001feda1 = 0x37;
    *(uint64_t*)0x7fff001feda0 = v7141;

    // 0x180f27fe0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7174;

    // 0x180f27fff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7209;

    // 0x180f2801a: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xb8;
    *(uint8_t*)0x7fff001fecf6 = 0x93;
    *(uint8_t*)0x7fff001fecf5 = 0xc3;
    *(uint8_t*)0x7fff001fecf4 = 0xcd;
    *(uint8_t*)0x7fff001fecf3 = 0x4c;
    *(uint8_t*)0x7fff001fecf2 = 0x5d;
    *(uint8_t*)0x7fff001fecf1 = 0xae;
    *(uint64_t*)0x7fff001fecf0 = v7242;

    // 0x180f28025: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6789;

    // 0x180f28036: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7286;

    // 0x180f28074: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7393;

    // 0x180f28085: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7424;

    // 0x180f28094: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7441;

    // 0x180f2809c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7456;

    // 0x180f28143: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t316;
    *(uint8_t*)0x7fff001feebe = t317;
    *(uint8_t*)0x7fff001feebd = t318;
    *(uint8_t*)0x7fff001feebc = t319;
    *(uint8_t*)0x7fff001feebb = t320;
    *(uint8_t*)0x7fff001feeba = t321;
    *(uint8_t*)0x7fff001feeb9 = t322;
    *(uint64_t*)0x7fff001feeb8 = v7676;

    // 0x180f2817d: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x3c;
    *(uint8_t*)0x7fff001feec2 = 0x74;
    *(uint8_t*)0x7fff001feec1 = 0xbc;
    *(uint64_t*)0x7fff001feec0 = v7757;

    // 0x180f281b1: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t323;
    *(uint8_t*)0x7fff001fed6e = t324;
    *(uint8_t*)0x7fff001fed6d = t325;
    *(uint8_t*)0x7fff001fed6c = t326;
    *(uint8_t*)0x7fff001fed6b = t327;
    *(uint8_t*)0x7fff001fed6a = t328;
    *(uint8_t*)0x7fff001fed69 = t329;
    *(uint64_t*)0x7fff001fed68 = v7801;

    // 0x180f28216: mov qword ptr [r8 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t330;
    *(uint8_t*)0x7fff001feee6 = t331;
    *(uint8_t*)0x7fff001feee5 = t332;
    *(uint8_t*)0x7fff001feee4 = t333;
    *(uint8_t*)0x7fff001feee3 = t334;
    *(uint8_t*)0x7fff001feee2 = t335;
    *(uint8_t*)0x7fff001feee1 = t336;
    *(uint64_t*)0x7fff001feee0 = v7942;

    // 0x180f28247: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t337;
    *(uint8_t*)0x7fff001fef0e = t338;
    *(uint8_t*)0x7fff001fef0d = t339;
    *(uint8_t*)0x7fff001fef0c = t340;
    *(uint8_t*)0x7fff001fef0b = t341;
    *(uint8_t*)0x7fff001fef0a = t342;
    *(uint8_t*)0x7fff001fef09 = t343;
    *(uint64_t*)0x7fff001fef08 = v8019;

    // 0x180f282a6: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t344;
    *(uint8_t*)0x7fff001fef36 = t345;
    *(uint8_t*)0x7fff001fef35 = t346;
    *(uint8_t*)0x7fff001fef34 = t347;
    *(uint8_t*)0x7fff001fef33 = t348;
    *(uint8_t*)0x7fff001fef32 = t349;
    *(uint8_t*)0x7fff001fef31 = t350;
    *(uint64_t*)0x7fff001fef30 = v8154;

    // 0x180f282c5: mov qword ptr [r8 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
    *(uint64_t*)0x7fff001fef60 = v8191;

    // 0x180f282e8: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t358;
    *(uint8_t*)0x7fff001fef7e = t359;
    *(uint8_t*)0x7fff001fef7d = t360;
    *(uint8_t*)0x7fff001fef7c = t361;
    *(uint8_t*)0x7fff001fef7b = t362;
    *(uint8_t*)0x7fff001fef7a = t363;
    *(uint8_t*)0x7fff001fef79 = t364;
    *(uint64_t*)0x7fff001fef78 = v8222;

    // 0x180f28308: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xf1;
    *(uint8_t*)0x7fff001fefb2 = 0x17;
    *(uint8_t*)0x7fff001fefb1 = 0x78;
    *(uint64_t*)0x7fff001fefb0 = v8259;

    // 0x180f28335: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x76;
    *(uint8_t*)0x7fff001fefde = 0x62;
    *(uint8_t*)0x7fff001fefdd = 0x36;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0xdc;
    *(uint8_t*)0x7fff001fefda = 0x2a;
    *(uint8_t*)0x7fff001fefd9 = 0x23;
    *(uint64_t*)0x7fff001fefd8 = v8308;

    // 0x1803c98eb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1803c98f0;

    // 0x1803c98f8: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1803c98fd;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t365;
    *(uint8_t*)0x7fff001feff6 = t366;
    *(uint8_t*)0x7fff001feff5 = t367;
    *(uint8_t*)0x7fff001feff4 = t368;
    *(uint8_t*)0x7fff001feff3 = t369;
    *(uint8_t*)0x7fff001feff2 = t370;
    *(uint8_t*)0x7fff001feff1 = t371;
    *(uint64_t*)0x7fff001feff0 = v8469;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t372;
    *(uint8_t*)0x7fff001fefee = t373;
    *(uint8_t*)0x7fff001fefed = t374;
    *(uint8_t*)0x7fff001fefec = t375;
    *(uint8_t*)0x7fff001fefeb = t376;
    *(uint8_t*)0x7fff001fefea = t377;
    *(uint8_t*)0x7fff001fefe9 = t378;
    *(uint64_t*)0x7fff001fefe8 = v8427;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t379;
    *(uint8_t*)0x7fff001fefe6 = t380;
    *(uint8_t*)0x7fff001fefe5 = t381;
    *(uint8_t*)0x7fff001fefe4 = t382;
    *(uint8_t*)0x7fff001fefe3 = t383;
    *(uint8_t*)0x7fff001fefe2 = t384;
    *(uint8_t*)0x7fff001fefe1 = t385;
    *(uint64_t*)0x7fff001fefe0 = v8461;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8455;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t386;
```
