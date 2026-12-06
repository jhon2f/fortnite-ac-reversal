# Devirtualized pseudocode — chain adll_18221cb81

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221cb81` |
| seed | `0x3fe18edd4a43d2e` |
| insns_emulated | `1025` |
| expected_insns | `934` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 1081 |
| stmts after lifting | 2004 |
| constant-only writes before fold | 1184 |
| constant-only writes after fold  | 1184 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 574 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xa2a23019da158d1f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = (v2943 + v2924)
    t3 = (v2964 + v2885)
    t4 = (v3759 - v2820)
    t5 = (v3939 + v3050)
    t6 = (v3946 - v3930)
    t7 = (v3986 + v3965)
    t8 = (v4020 - v3996)
    t9 = (v4036 + v4028)
   t10 = (v3996 + v3973)
   t11 = (v4054 + v4046)
   t12 = (v4056 + v4064)
   t13 = (v4447 - v2820)
   t14 = (v4459 + v4449)
   t15 = (v4474 + v4466)
   t16 = (v4501 + v4449)
   t17 = (v4508 - v4495)
   t18 = (v4524 + v4516)
   t19 = (v4540 + v4449)
   t20 = (v2820 + v4495)
   t21 = (v4547 - v4495)
   t22 = (v4568 + v4584)
   t23 = (v4576 - v4584)
   t24 = (v4604 + v4596)
   t25 = (v4983 ^ v4979)
   t26 = (v4985 * v4979)
   t27 = (v4996 >> 0x3c)
   t28 = (v5005 >> 0x20)
   t29 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
   t30 = (v5014 ^ v4992)
   t31 = (v5039 * v4979)
   t32 = (v5052 ^ v5050)
   t33 = (v5054 * v5050)
   t34 = (v5065 >> 0x3c)
   t35 = (v5074 >> 0x20)
   t36 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t37 = (v5083 ^ v5061)
   t38 = (v5090 * v5050)
   t39 = (v5046 ^ v5097)
   t40 = (v5108 ^ v5101)
   t41 = (v5119 ^ v5117)
   t42 = (v5121 * v5117)
   t43 = (v5132 >> 0x3c)
   t44 = (v5141 >> 0x20)
   t45 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t46 = (v5150 ^ v5128)
   t47 = (v5157 * v5117)
   t48 = (v5164 ^ v5097)
   t49 = (v5175 ^ v5168)
   t50 = (v5177 | v5110)
   t51 = concat(0x0, ((v5231 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, (((v5231 == 1) ? 0x1 : 0x0) & 0x1))
   t53 = (v5244 ^ v5242)
   t54 = (v5246 * v5242)
   t55 = (v5257 >> 0x3c)
   t56 = (v5266 >> 0x20)
   t57 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
   t58 = (v5275 ^ v5253)
   t59 = (v5282 * v5242)
   t60 = (v5289 ^ v5097)
   t61 = concat(0x0, ((v5315 == 1) ? 0x1 : 0x0))
   t62 = (v4981 ^ v5323)
   t63 = (v5325 * v5323)
   t64 = (v5336 >> 0x3c)
   t65 = (v5345 >> 0x20)
   t66 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t67 = zext<?>(v5362)
   t68 = zext<?>(v5365)
   t69 = (v5354 ^ v5332)
   t70 = (v5373 * v5323)
   t71 = (v5380 ^ v5097)
   t72 = (v5384 - v5391)
   t73 = (v5407 + v5399)
   t74 = (v5409 * v5366)
   t75 = (v5459 + v5391)
   t76 = -(v5631)
   t77 = (v5641 - v5465)
   t78 = (v5865 - v5664)
   t79 = (v5877 + v5867)
   t80 = (v5633 - v5664)
   t81 = (v5913 + v5905)
   t82 = (v6294 - v5465)
   t83 = (v6296 - v5664)
   t84 = (v6304 - v6119)
   t85 = (v6328 + v6320)
   t86 = (v5465 + v2985)
   t87 = (v6338 + v5664)
   t88 = (v6354 + v6119)
   t89 = (v6370 + v6362)
   t90 = (v6450 * v5463)
   t91 = (v6458 | v6423)
   t92 = (v6517 + v6515)
   t93 = (v6519 + v2885)
   t94 = (v6535 | v5651)
   t95 = (v6544 | v6117)
   t96 = (v6527 * v6564)
   t97 = (v6571 + v6494)
   t98 = (v6594 - v6596)
   t99 = (v6606 * v6598)
  t100 = (v6612 - v6596)
  t101 = (v6596 + v6608)
  t102 = (v6614 - v6608)
  t103 = (v6598 - v6608)
  t104 = (v6652 + v6676)
  t105 = (v6668 - v6676)
  t106 = (v6742 + v6734)
  t107 = (v6744 * v6564)
  t108 = (v6752 + v6766)
  t109 = (v6801 * v6537)
  t110 = (v6807 - v6803)
  t111 = (v6809 + v6730)
  t112 = (v6793 - v6803)
  t113 = (v6803 + v6766)
  t114 = (v6855 - v6871)
  t115 = (v6863 + v6871)
  t116 = (v6926 * v6475)
  t117 = (v6938 + v6924)
  t118 = (v6940 - v6934)
  t119 = (v6958 + v6956)
  t120 = (v6974 - v6934)
  t121 = (v6976 - v6970)
  t122 = (v6984 + v6992)
  t123 = (v7004 - v6934)
  t124 = (v7020 - v6970)
  t125 = (v7044 + v7036)
  t126 = (v6934 + v6494)
  t127 = (v7054 + v6970)
  t128 = (v7070 - v7086)
  t129 = (v7078 + v7086)
  t130 = (v7133 - v7131)
  t131 = (v6537 * v7135)
  t132 = (v7147 - v7131)
  t133 = (v7131 + v7143)
  t134 = (v7149 - v7143)
  t135 = (v7135 - v7143)
  t136 = (v7187 + v7211)
  t137 = (v7203 - v7211)
  t138 = (v6475 * v4254)
  t139 = (v6440 - v7260)
  t140 = (v7270 + v7262)
  t141 = (v7262 - v7280)
  t142 = (v7292 + v7284)
  t143 = -(v7256)
  t144 = (v7315 + v7325)
  t145 = (v7325 + v3685)
  t146 = (v7345 - v7341)
  t147 = (v7361 + v7353)
  t148 = (v7341 + v7256)
  t149 = (v7371 + v7379)
  t150 = -(v7383)
  t151 = (v7509 + v7501)
  t152 = (v7501 - v7519)
  t153 = (v7531 + v7523)
  t154 = (v7553 + v7260)
  t155 = (v7561 + v7280)
  t156 = (v7577 + v7519)
  t157 = (v7601 + v7593)
  t158 = (v7603 + v6386)
  t159 = (v7763 * v7761)
  t160 = (v7769 >> 0x20)
  t161 = (v7778 >> 0x3c)
  t162 = (v7771 >> (zext<64>(extract<7:0>(v7780)) & 0x3f))
  t163 = (v7787 ^ v7765)
  t164 = (v7794 * v7761)
  t165 = (v7801 ^ v7653)
  t166 = (v7812 * v7805)
  t167 = (v7818 ^ v7814)
  t168 = (v7805 * v7835)
  t169 = (v7841 ^ v7837)
  t170 = (v7860 * v7759)
  t171 = extract<127:64>((zext<?>(v7860) * zext<?>(v7759)))
  t172 = extract<63:0>(bvudiv(concat(v7863, v7862), zext<?>(v7663)))
  t173 = extract<63:0>(bvurem(concat(v7863, v7862), zext<?>(v7663)))
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2057)
  t231 = extract<55:48>(v2057)
  t232 = extract<47:40>(v2057)
  t233 = extract<39:32>(v2057)
  t234 = extract<31:24>(v2057)
  t235 = extract<23:16>(v2057)
  t236 = extract<15:8>(v2057)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2792)
  t252 = extract<55:48>(v2792)
  t253 = extract<47:40>(v2792)
  t254 = extract<39:32>(v2792)
  t255 = extract<31:24>(v2792)
  t256 = extract<23:16>(v2792)
  t257 = extract<15:8>(v2792)
  t258 = extract<63:56>(v2945)
  t259 = extract<55:48>(v2945)
  t260 = extract<47:40>(v2945)
  t261 = extract<39:32>(v2945)
  t262 = extract<31:24>(v2945)
  t263 = extract<23:16>(v2945)
  t264 = extract<15:8>(v2945)
  t265 = extract<63:56>(v2966)
  t266 = extract<55:48>(v2966)
  t267 = extract<47:40>(v2966)
  t268 = extract<39:32>(v2966)
  t269 = extract<31:24>(v2966)
  t270 = extract<23:16>(v2966)
  t271 = extract<15:8>(v2966)
  t272 = extract<63:56>(v2998)
  t273 = extract<55:48>(v2998)
  t274 = extract<47:40>(v2998)
  t275 = extract<39:32>(v2998)
  t276 = extract<31:24>(v2998)
  t277 = extract<23:16>(v2998)
  t278 = extract<15:8>(v2998)
  t279 = extract<63:56>(v3024)
  t280 = extract<55:48>(v3024)
  t281 = extract<47:40>(v3024)
  t282 = extract<39:32>(v3024)
  t283 = extract<31:24>(v3024)
  t284 = extract<23:16>(v3024)
  t285 = extract<15:8>(v3024)
  t286 = extract<63:56>(v3037)
  t287 = extract<55:48>(v3037)
  t288 = extract<47:40>(v3037)
  t289 = extract<39:32>(v3037)
  t290 = extract<31:24>(v3037)
  t291 = extract<23:16>(v3037)
  t292 = extract<15:8>(v3037)
  t293 = extract<63:56>(v3050)
  t294 = extract<55:48>(v3050)
  t295 = extract<47:40>(v3050)
  t296 = extract<39:32>(v3050)
  t297 = extract<31:24>(v3050)
  t298 = extract<23:16>(v3050)
  t299 = extract<15:8>(v3050)
  t300 = extract<63:56>(v3063)
  t301 = extract<55:48>(v3063)
  t302 = extract<47:40>(v3063)
  t303 = extract<39:32>(v3063)
  t304 = extract<31:24>(v3063)
  t305 = extract<23:16>(v3063)
  t306 = extract<15:8>(v3063)
  t307 = extract<63:56>(v3076)
  t308 = extract<55:48>(v3076)
  t309 = extract<47:40>(v3076)
  t310 = extract<39:32>(v3076)
  t311 = extract<31:24>(v3076)
  t312 = extract<23:16>(v3076)
  t313 = extract<15:8>(v3076)
  t314 = extract<63:56>(v3946)
  t315 = extract<55:48>(v3946)
  t316 = extract<47:40>(v3946)
  t317 = extract<39:32>(v3946)
  t318 = extract<31:24>(v3946)
  t319 = extract<23:16>(v3946)
  t320 = extract<15:8>(v3946)
  t321 = extract<63:56>(v4068)
  t322 = extract<55:48>(v4068)
  t323 = extract<47:40>(v4068)
  t324 = extract<39:32>(v4068)
  t325 = extract<31:24>(v4068)
  t326 = extract<23:16>(v4068)
  t327 = extract<15:8>(v4068)
  t328 = (v5293 - v5300)
  t329 = (((v5231 == 1) ? 0x1 : 0x0) & 0x1)
  t330 = zext<?>(v5361)
  t331 = (extract<31:0>(v5321) & v5362)
  t332 = extract<63:56>(v6386)
  t333 = extract<55:48>(v6386)
  t334 = extract<47:40>(v6386)
  t335 = extract<39:32>(v6386)
  t336 = extract<31:24>(v6386)
  t337 = extract<23:16>(v6386)
  t338 = extract<15:8>(v6386)
  t339 = extract<63:56>(v6460)
  t340 = extract<55:48>(v6460)
  t341 = extract<47:40>(v6460)
  t342 = extract<39:32>(v6460)
  t343 = extract<31:24>(v6460)
  t344 = extract<23:16>(v6460)
  t345 = extract<15:8>(v6460)
  t346 = extract<63:56>(v6394)
  t347 = extract<55:48>(v6394)
  t348 = extract<47:40>(v6394)
  t349 = extract<39:32>(v6394)
  t350 = extract<31:24>(v6394)
  t351 = extract<23:16>(v6394)
  t352 = extract<15:8>(v6394)
  t353 = extract<63:56>(v6575)
  t354 = extract<55:48>(v6575)
  t355 = extract<47:40>(v6575)
  t356 = extract<39:32>(v6575)
  t357 = extract<31:24>(v6575)
  t358 = extract<23:16>(v6575)
  t359 = extract<15:8>(v6575)
  t360 = extract<63:56>(v6711)
  t361 = extract<55:48>(v6711)
  t362 = extract<47:40>(v6711)
  t363 = extract<39:32>(v6711)
  t364 = extract<31:24>(v6711)
  t365 = extract<23:16>(v6711)
  t366 = extract<15:8>(v6711)
  t367 = extract<63:56>(v6774)
  t368 = extract<55:48>(v6774)
  t369 = extract<47:40>(v6774)
  t370 = extract<39:32>(v6774)
  t371 = extract<31:24>(v6774)
  t372 = extract<23:16>(v6774)
  t373 = extract<15:8>(v6774)
  t374 = extract<63:56>(v6895)
  t375 = extract<55:48>(v6895)
  t376 = extract<47:40>(v6895)
  t377 = extract<39:32>(v6895)
  t378 = extract<31:24>(v6895)
  t379 = extract<23:16>(v6895)
  t380 = extract<15:8>(v6895)
  t381 = extract<63:56>(v7112)
  t382 = extract<55:48>(v7112)
  t383 = extract<47:40>(v7112)
  t384 = extract<39:32>(v7112)
  t385 = extract<31:24>(v7112)
  t386 = extract<23:16>(v7112)
  t387 = extract<15:8>(v7112)
  t388 = extract<63:56>(v7237)
  t389 = extract<55:48>(v7237)
  t390 = extract<47:40>(v7237)
  t391 = extract<39:32>(v7237)
  t392 = extract<31:24>(v7237)
  t393 = extract<23:16>(v7237)
  t394 = extract<15:8>(v7237)
  t395 = extract<63:56>(v7413)
  t396 = extract<55:48>(v7413)
  t397 = extract<47:40>(v7413)
  t398 = extract<39:32>(v7413)
  t399 = extract<31:24>(v7413)
  t400 = extract<23:16>(v7413)
  t401 = extract<15:8>(v7413)
  t402 = extract<63:56>(v7689)
  t403 = extract<55:48>(v7689)
  t404 = extract<47:40>(v7689)
  t405 = extract<39:32>(v7689)
  t406 = extract<31:24>(v7689)
  t407 = extract<23:16>(v7689)
  t408 = extract<15:8>(v7689)
  t409 = extract<63:56>(v7679)
  t410 = extract<55:48>(v7679)
  t411 = extract<47:40>(v7679)
  t412 = extract<39:32>(v7679)
  t413 = extract<31:24>(v7679)
  t414 = extract<23:16>(v7679)
  t415 = extract<15:8>(v7679)
  t416 = extract<63:56>(v7645)
  t417 = extract<55:48>(v7645)
  t418 = extract<47:40>(v7645)
  t419 = extract<39:32>(v7645)
  t420 = extract<31:24>(v7645)
  t421 = extract<23:16>(v7645)
  t422 = extract<15:8>(v7645)
  t423 = (v7701 & v7820)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x180050bde: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822a22f5: mov rbp, rsp
    rbp = v2770;

    // 0x1822a22ff: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1822a230b: mov r8, qword ptr [r12 + 0x148]
    r8 = v2484;

    // 0x1822a231a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1822a2329: sub rsi, rdx
    rsi = t1;

    // 0x1822a233e: imul rsi, rax
    rsi = v2822;

    // 0x1822a2342: mov r15, rax
    r15 = v2847;

    // 0x1822a235c: mov rcx, r8
    rcx = v2875;

    // 0x1822a2384: mov rdi, qword ptr [r12 + 0x68]
    rdi = v2050;

    // 0x1822a2389: add rdi, r8
    rdi = t2;

    // 0x1822a2393: mov rdi, qword ptr [r12 + 0x160]
    rdi = v2048;

    // 0x1822a239b: add rdi, rcx
    rdi = t3;

    // 0x1822a23a5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1822a23ad: mov rcx, qword ptr [r12 + 8]
    rcx = v2056;

    // 0x1822a23bf: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x1822a23cb: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822a23d4: mov rdi, qword ptr [r12 + 0xd8]
    rdi = v2059;

    // 0x1822a23e0: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822a23ec: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x1822a23fb: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x1822a2407: mov r13, qword ptr [r12 + 0x190]
    r13 = v2652;

    // 0x1822a2421: mov rsi, r11
    rsi = v3104;

    // 0x1822a2433: mov r9, rsi
    r9 = v3143;

    // 0x1822a243a: or r8, r9
    r8 = v3110;

    // 0x1822a243d: mov r9, r11
    r9 = v3104;

    // 0x1822a246b: add rsi, r14
    rsi = v3223;

    // 0x1822a246e: imul rsi, r15
    rsi = v3231;

    // 0x1822a2472: mov rcx, r15
    rcx = v2853;

    // 0x1822a248a: mov r14, rax
    r14 = v3270;

    // 0x1822a249a: mov r9, r11
    r9 = v3104;

    // 0x1822a24b5: or rdi, r9
    rdi = v3285;

    // 0x1822a24b8: mov r9, r11
    r9 = v3104;

    // 0x1822a24df: add r8, rdi
    r8 = v3383;

    // 0x1822a2509: mov r9, r11
    r9 = v3104;

    // 0x1822a251f: add rdi, r9
    rdi = v3465;

    // 0x1822a2522: add rsi, r8
    rsi = v3245;

    // 0x1822a2525: sub rdi, r8
    rdi = v3480;

    // 0x1822a2552: imul rbx, r14
    rbx = v3532;

    // 0x1822a2589: imul r15, rax
    r15 = v3571;

    // 0x1822a25c9: imul r8, r14
    r8 = v3671;

    // 0x1822a2604: imul r9, rax
    r9 = v3721;

    // 0x1822a260b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2998;

    // 0x1822a260f: sub rdi, rdx
    rdi = t4;

    // 0x1822a2612: imul rdi, rcx
    rdi = v3761;

    // 0x1822a2627: mov rdi, r13
    rdi = v3102;

    // 0x1822a2644: imul r8, rcx
    r8 = v3824;

    // 0x1822a267f: imul r9, r14
    r9 = v3863;

    // 0x1822a26b0: add r8, qword ptr [rbp - 0x50]
    r8 = t5;

    // 0x1822a26bb: sub r8, rbx
    r8 = t6;

    // 0x1822a26be: mov r15, rbx
    r15 = v3930;

    // 0x1822a26d2: add r9, r8
    r9 = t7;

    // 0x1822a26d5: imul r9, r14
    r9 = v3988;

    // 0x1822a26f0: sub r8, r9
    r8 = t8;

    // 0x1822a26fd: add rbx, r8
    rbx = t9;

    // 0x1822a2700: add r9, r15
    r9 = t10;

    // 0x1822a270d: add r8, r9
    r8 = t11;

    // 0x1822a2710: imul rbx, rax
    rbx = v4038;

    // 0x1822a2714: add r8, rbx
    r8 = t12;

    // 0x1822a2717: imul rdi, rax
    rdi = v3920;

    // 0x1822a2749: imul rsi, rcx
    rsi = v4119;

    // 0x1822a276d: imul r8, r14
    r8 = v4158;

    // 0x1822a2797: imul r9, rax
    r9 = v4197;

    // 0x1822a27ab: mov r9, qword ptr [rbp - 0x38]
    r9 = v3089;

    // 0x1822a27af: sub rdi, r9
    rdi = v4235;

    // 0x1822a27bf: mov r13, r8
    r13 = v4254;

    // 0x1822a27e3: mov rbx, r9
    rbx = v4242;

    // 0x1822a27e6: mov r15, r9
    r15 = v4242;

    // 0x1822a27f3: mov rdi, r13
    rdi = v4262;

    // 0x1822a27f6: imul rdi, rcx
    rdi = v4317;

    // 0x1822a27fa: mov r9, rbx
    r9 = v4298;

    // 0x1822a2813: add rdi, r15
    rdi = v4319;

    // 0x1822a2816: mov r15, r14
    r15 = v3272;

    // 0x1822a281d: imul r8, r14
    r8 = v4333;

    // 0x1822a2834: imul r8, rax
    r8 = v4401;

    // 0x1822a2838: mov r14, rax
    r14 = v3427;

    // 0x1822a2850: mov rax, qword ptr [rbp - 0x10]
    rax = v3037;

    // 0x1822a2854: sub rax, rdx
    rax = t13;

    // 0x1822a2864: add rdi, rax
    rdi = t14;

    // 0x1822a2871: add rsi, rdi
    rsi = t15;

    // 0x1822a2878: imul rsi, rcx
    rsi = v4476;

    // 0x1822a2889: add rdi, rax
    rdi = t16;

    // 0x1822a288c: sub rdi, rsi
    rdi = t17;

    // 0x1822a2899: add r8, rdi
    r8 = t18;

    // 0x1822a289c: imul rcx, rax
    rcx = v4449;

    // 0x1822a28ad: add r9, rax
    r9 = t19;

    // 0x1822a28b0: mov rcx, qword ptr [rcx + rdx]
    rcx = v3751;

    // 0x1822a28bb: add rdx, rsi
    rdx = t20;

    // 0x1822a28be: sub r9, rsi
    r9 = t21;

    // 0x1822a28c1: imul r8, r15
    r8 = v4526;

    // 0x1822a28c5: add rdx, r8
    rdx = t22;

    // 0x1822a28c8: sub r9, r8
    r9 = t23;

    // 0x1822a28d5: add rsi, r9
    rsi = t24;

    // 0x1822a28e2: mov r13, qword ptr [rbp - 0x30]
    r13 = v3011;

    // 0x1822a28e6: mov r8, r13
    r8 = v4616;

    // 0x1822a28f0: mov rcx, r8
    rcx = v4627;

    // 0x1822a28f7: mov rbx, r8
    rbx = v4627;

    // 0x1822a290e: mov r15, r13
    r15 = v4616;

    // 0x1822a2918: mov rcx, r15
    rcx = v4674;

    // 0x1822a291f: mov r8, r15
    r8 = v4674;

    // 0x1822a2941: mov r15, r13
    r15 = v4616;

    // 0x1822a294b: mov rcx, r15
    rcx = v4736;

    // 0x1822a2959: mov r12, r15
    r12 = v4736;

    // 0x1822a2991: mov r15, r13
    r15 = v4616;

    // 0x1822a299b: mov rcx, r15
    rcx = v4824;

    // 0x1822a29a2: mov r12, r15
    r12 = v4824;

    // 0x1822a29c3: imul rsi, r14
    rsi = v4606;

    // 0x1822a29d9: mov r15, r13
    r15 = v4616;

    // 0x1822a29e3: mov rcx, r15
    rcx = v4911;

    // 0x1822a29ea: mov r12, r15
    r12 = v4911;

    // 0x1822a2a12: mov r13, r8
    r13 = v4975;

    // 0x1822a2a1f: mov rax, qword ptr [rbp - 0x28]
    rax = v3063;

    // 0x1822a2a23: mov r15, rax
    r15 = v4981;

    // 0x1822a2a26: xor r15, r9
    r15 = t25;

    // 0x1822a2a29: imul r15, r9
    r15 = t26;

    // 0x1822a2a2d: mov rcx, r15
    rcx = v4992;

    // 0x1822a2a30: shr rcx, 0x3c
    rcx = t27;

    // 0x1822a2a34: mov r8, r15
    r8 = v4992;

    // 0x1822a2a37: shr r8, 0x20
    r8 = t28;

    // 0x1822a2a3b: shr r8, cl
    r8 = t29;

    // 0x1822a2a45: xor r8, r15
    r8 = t30;

    // 0x1822a2a48: imul r8, r9
    r8 = t31;

    // 0x1822a2a56: mov r15, rax
    r15 = v4981;

    // 0x1822a2a59: xor r15, r9
    r15 = t32;

    // 0x1822a2a5c: imul r15, r9
    r15 = t33;

    // 0x1822a2a60: mov rcx, r15
    rcx = v5061;

    // 0x1822a2a63: shr rcx, 0x3c
    rcx = t34;

    // 0x1822a2a67: mov rbx, r15
    rbx = v5061;

    // 0x1822a2a6a: shr rbx, 0x20
    rbx = t35;

    // 0x1822a2a6e: shr rbx, cl
    rbx = t36;

    // 0x1822a2a71: xor rbx, r15
    rbx = t37;

    // 0x1822a2a74: imul rbx, r9
    rbx = t38;

    // 0x1822a2a78: xor r8, rbx
    r8 = t39;

    // 0x1822a2a85: xor r9, r8
    r9 = t40;

    // 0x1822a2a92: mov r15, rax
    r15 = v4981;

    // 0x1822a2a95: xor r15, r8
    r15 = t41;

    // 0x1822a2a98: imul r15, r8
    r15 = t42;

    // 0x1822a2a9c: mov rcx, r15
    rcx = v5128;

    // 0x1822a2a9f: shr rcx, 0x3c
    rcx = t43;

    // 0x1822a2aa3: mov r12, r15
    r12 = v5128;

    // 0x1822a2aa6: shr r12, 0x20
    r12 = t44;

    // 0x1822a2aaa: shr r12, cl
    r12 = t45;

    // 0x1822a2aad: xor r12, r15
    r12 = t46;

    // 0x1822a2ab0: imul r12, r8
    r12 = t47;

    // 0x1822a2ab4: xor r12, rbx
    r12 = t48;

    // 0x1822a2ac1: xor rcx, r12
    rcx = t49;

    // 0x1822a2ac8: mov r14, qword ptr [rbp - 8]
    r14 = v3243;

    // 0x1822a2adc: sub r8, rdi
    r8 = v5199;

    // 0x1822a2aea: imul r8, r15
    r8 = v5201;

    // 0x1822a2aee: or rcx, r9
    rcx = t50;

    // 0x1822a2af1: sete r15b
    r15 = t51;

    // 0x1822a2af5: and r15b, r14b
    r15 = t52;

    // 0x1822a2b02: mov r9, rax
    r9 = v4981;

    // 0x1822a2b05: xor r9, r13
    r9 = t53;

    // 0x1822a2b08: imul r9, r13
    r9 = t54;

    // 0x1822a2b0c: mov rcx, r9
    rcx = v5253;

    // 0x1822a2b0f: shr rcx, 0x3c
    rcx = t55;

    // 0x1822a2b13: mov r12, r9
    r12 = v5253;

    // 0x1822a2b16: shr r12, 0x20
    r12 = t56;

    // 0x1822a2b1a: shr r12, cl
    r12 = t57;

    // 0x1822a2b1d: xor r12, r9
    r12 = t58;

    // 0x1822a2b20: imul r12, r13
    r12 = t59;

    // 0x1822a2b24: xor r12, rbx
    r12 = t60;

    // 0x1822a2b3b: sete r9b
    r9 = t61;

    // 0x1822a2b3f: mov r13, r9
    r13 = v5319;

    // 0x1822a2b4c: xor rax, rsi
    rax = t62;

    // 0x1822a2b4f: imul rax, rsi
    rax = t63;

    // 0x1822a2b53: mov rcx, rax
    rcx = v5332;

    // 0x1822a2b56: shr rcx, 0x3c
    rcx = t64;

    // 0x1822a2b5a: mov r9, rax
    r9 = v5332;

    // 0x1822a2b5d: shr r9, 0x20
    r9 = t65;

    // 0x1822a2b61: shr r9, cl
    r9 = t66;

    // 0x1822a2b64: movzx ecx, r15b
    rcx = t67;

    // 0x1822a2b68: and r13d, ecx
    r13 = t68;

    // 0x1822a2b6b: xor r9, rax
    r9 = t69;

    // 0x1822a2b6e: imul r9, rsi
    r9 = t70;

    // 0x1822a2b72: xor r9, rbx
    r9 = t71;

    // 0x1822a2b75: add r8, rdi
    r8 = v5222;

    // 0x1822a2b78: sub r9, r8
    r9 = t72;

    // 0x1822a2b85: add rsi, r9
    rsi = t73;

    // 0x1822a2b92: mov r9, r12
    r9 = v5317;

    // 0x1822a2b95: mov rdi, r12
    rdi = v5317;

    // 0x1822a2b98: xor rdi, rax
    rdi = v5417;

    // 0x1822a2b9f: mov rcx, rdi
    rcx = v5430;

    // 0x1822a2ba6: mov rdx, rdi
    rdx = v5430;

    // 0x1822a2bb0: imul rsi, r13
    rsi = t74;

    // 0x1822a2bb4: mov r12, r13
    r12 = v5366;

    // 0x1822a2bb7: add rsi, r8
    rsi = t75;

    // 0x1822a2bcb: mov r8, r9
    r8 = v5419;

    // 0x1822a2bce: xor r8, rdi
    r8 = v5484;

    // 0x1822a2bd5: mov rcx, r8
    rcx = v5495;

    // 0x1822a2bdc: mov rax, r8
    rax = v5495;

    // 0x1822a2bfa: mov r8, r9
    r8 = v5419;

    // 0x1822a2bfd: mov r15, r9
    r15 = v5419;

    // 0x1822a2c00: xor r8, rdi
    r8 = v5542;

    // 0x1822a2c07: mov rcx, r8
    rcx = v5555;

    // 0x1822a2c0e: mov r9, r8
    r9 = v5555;

    // 0x1822a2c3f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3272;

    // 0x1822a2c46: mov rax, rsi
    rax = v5465;

    // 0x1822a2c49: neg rax
    rax = t76;

    // 0x1822a2c56: sub r9, rsi
    r9 = t77;

    // 0x1822a2c61: imul r9, r8
    r9 = v5643;

    // 0x1822a2c76: mov rbx, r15
    rbx = v5546;

    // 0x1822a2c79: mov r13, r15
    r13 = v5546;

    // 0x1822a2c83: xor rbx, r8
    rbx = v5677;

    // 0x1822a2c8a: mov rcx, rbx
    rcx = v5701;

    // 0x1822a2c91: mov r15, rbx
    r15 = v5701;

    // 0x1822a2cbc: mov r15, r8
    r15 = v5772;

    // 0x1822a2cc9: mov rbx, r13
    rbx = v5681;

    // 0x1822a2ccc: xor rbx, r8
    rbx = v5776;

    // 0x1822a2cd3: mov rcx, rbx
    rcx = v5787;

    // 0x1822a2cda: mov r14, rbx
    r14 = v5787;

    // 0x1822a2cfd: mov rcx, rax
    rcx = v5633;

    // 0x1822a2d00: sub rcx, r9
    rcx = t78;

    // 0x1822a2d10: add rdi, rcx
    rdi = t79;

    // 0x1822a2d17: sub rax, r9
    rax = t80;

    // 0x1822a2d1a: sub rax, rdi
    rax = v5897;

    // 0x1822a2d27: add r8, rax
    r8 = t81;

    // 0x1822a2d34: mov rax, r11
    rax = v3104;

    // 0x1822a2d37: xor rax, rdx
    rax = v5923;

    // 0x1822a2d3e: mov rcx, rax
    rcx = v5934;

    // 0x1822a2d45: mov r15, rax
    r15 = v5934;

    // 0x1822a2d5c: mov rax, r11
    rax = v3104;

    // 0x1822a2d5f: xor rax, rbx
    rax = v5970;

    // 0x1822a2d66: mov rcx, rax
    rcx = v5981;

    // 0x1822a2d6d: mov r13, rax
    r13 = v5981;

    // 0x1822a2d74: shr r13, cl
    r13 = v5996;

    // 0x1822a2d8f: mov rdx, r11
    rdx = v3104;

    // 0x1822a2d92: xor rdx, rax
    rdx = v6032;

    // 0x1822a2d99: mov rcx, rdx
    rcx = v6043;

    // 0x1822a2da0: mov rbx, rdx
    rbx = v6043;

    // 0x1822a2dce: mov r14, qword ptr [rbp - 0x18]
    r14 = v3427;

    // 0x1822a2dd9: imul r8, r15
    r8 = v5915;

    // 0x1822a2ded: mov rbx, r11
    rbx = v3104;

    // 0x1822a2df0: xor rbx, rax
    rbx = v6132;

    // 0x1822a2df7: mov rcx, rbx
    rcx = v6143;

    // 0x1822a2dfe: mov r10, rbx
    r10 = v6143;

    // 0x1822a2e27: mov rbx, rcx
    rbx = v6214;

    // 0x1822a2e34: xor r11, rax
    r11 = v6218;

    // 0x1822a2e3b: mov rcx, r11
    rcx = v6227;

    // 0x1822a2e42: mov r10, r11
    r10 = v6227;

    // 0x1822a2e49: shr r10, cl
    r10 = v6242;

    // 0x1822a2e5f: mov rax, r10
    rax = v6276;

    // 0x1822a2e62: sub rax, rsi
    rax = t82;

    // 0x1822a2e65: sub rax, r9
    rax = t83;

    // 0x1822a2e68: sub rax, r8
    rax = t84;

    // 0x1822a2e6b: sub rax, rdi
    rax = v6312;

    // 0x1822a2e78: add rcx, rax
    rcx = t85;

    // 0x1822a2e7b: add rsi, qword ptr [rbp - 0x58]
    rsi = t86;

    // 0x1822a2e7f: add rsi, r9
    rsi = t87;

    // 0x1822a2e82: add rsi, rdi
    rsi = v6346;

    // 0x1822a2e85: add rsi, r8
    rsi = t88;

    // 0x1822a2e92: add rax, rsi
    rax = t89;

    // 0x1822a2e99: mov rdx, rbx
    rdx = v6258;

    // 0x1822a2e9c: add rax, rcx
    rax = v6372;

    // 0x1822a2e9f: mov rcx, rax
    rcx = v6386;

    // 0x1822a2ebf: add rsi, r10
    rsi = v6413;

    // 0x1822a2ec2: mov rax, qword ptr [rbp - 0x90]
    rax = v5209;

    // 0x1822a2ec9: imul rsi, rax
    rsi = v6415;

    // 0x1822a2ee1: mov rbx, r12
    rbx = v5463;

    // 0x1822a2ee4: imul rdi, r12
    rdi = t90;

    // 0x1822a2eec: or rbx, rax
    rbx = t91;

    // 0x1822a2ef9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2805;

    // 0x1822a2f0a: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x1822a2f1f: mov rax, qword ptr [rbp - 0x40]
    rax = v2998;

    // 0x1822a2f23: add rax, rcx
    rax = t92;

    // 0x1822a2f26: add rax, qword ptr [rbp - 0x48]
    rax = t93;

    // 0x1822a2f2a: mov rdi, rbx
    rdi = v6475;

    // 0x1822a2f2d: or rdi, qword ptr [rbp - 8]
    rdi = t94;

    // 0x1822a2f31: mov r9, rdi
    r9 = v6537;

    // 0x1822a2f34: or r9, r15
    r9 = t95;

    // 0x1822a2f37: mov rsi, rdx
    rsi = v6384;

    // 0x1822a2f3a: or r9, rdx
    r9 = v6546;

    // 0x1822a2f3d: mov r14, qword ptr [rbp - 0x80]
    r14 = v5818;

    // 0x1822a2f41: or r9, r14
    r9 = v6555;

    // 0x1822a2f44: imul rax, r9
    rax = t96;

    // 0x1822a2f48: add rax, r8
    rax = t97;

    // 0x1822a2f50: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3011;

    // 0x1822a2f54: mov rax, qword ptr [rbp - 0x50]
    rax = v3050;

    // 0x1822a2f58: sub rdx, rax
    rdx = t98;

    // 0x1822a2f5b: mov r13, rdi
    r13 = v6537;

    // 0x1822a2f5e: imul r13, rdx
    r13 = t99;

    // 0x1822a2f62: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3024;

    // 0x1822a2f69: sub rcx, rax
    rcx = t100;

    // 0x1822a2f6c: add rax, r13
    rax = t101;

    // 0x1822a2f6f: sub rcx, r13
    rcx = t102;

    // 0x1822a2f72: sub rdx, r13
    rdx = t103;

    // 0x1822a2f75: mov r13, r14
    r13 = v6562;

    // 0x1822a2f7c: add rax, r13
    rax = v6622;

    // 0x1822a2f7f: sub rdx, r13
    rdx = v6638;

    // 0x1822a2f82: sub rcx, r13
    rcx = v6630;

    // 0x1822a2f85: imul rdx, r15
    rdx = v6660;

    // 0x1822a2f89: add rax, rdx
    rax = t104;

    // 0x1822a2f8c: sub rcx, rdx
    rcx = t105;

    // 0x1822a2f97: add rcx, rax
    rcx = v6680;

    // 0x1822a2fa9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2924;

    // 0x1822a2fb3: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2792;

    // 0x1822a2fba: add rcx, rdx
    rcx = t106;

    // 0x1822a2fbd: imul rcx, r9
    rcx = t107;

    // 0x1822a2fd5: add rcx, r9
    rcx = t108;

    // 0x1822a2fdd: add rdx, qword ptr [rbp - 0x88]
    rdx = v6734;

    // 0x1822a2fe4: mov r13, rdx
    r13 = v6793;

    // 0x1822a2fe7: imul r13, rdi
    r13 = t109;

    // 0x1822a2feb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2945;

    // 0x1822a2ff2: sub rcx, r13
    rcx = t110;

    // 0x1822a2ff5: add rcx, rax
    rcx = t111;

    // 0x1822a2ff8: sub rdx, r13
    rdx = t112;

    // 0x1822a2ffb: add r13, r9
    r13 = t113;

    // 0x1822a2ffe: mov rax, r14
    rax = v6562;

    // 0x1822a3005: sub rdx, rax
    rdx = v6825;

    // 0x1822a3008: sub rcx, rax
    rcx = v6817;

    // 0x1822a300b: add r13, rax
    r13 = v6833;

    // 0x1822a300e: imul rdx, r15
    rdx = v6847;

    // 0x1822a3012: sub rcx, rdx
    rcx = t114;

    // 0x1822a3015: add r13, rdx
    r13 = t115;

    // 0x1822a301c: add r13, rcx
    r13 = v6883;

    // 0x1822a3035: mov rax, qword ptr [rbp - 0x48]
    rax = v2885;

    // 0x1822a303c: imul r9, rbx
    r9 = t116;

    // 0x1822a3040: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3946;

    // 0x1822a3047: add rcx, rax
    rcx = t117;

    // 0x1822a304a: sub rcx, r9
    rcx = t118;

    // 0x1822a304d: mov rdx, rcx
    rdx = v6948;

    // 0x1822a305a: add rcx, rdx
    rcx = t119;

    // 0x1822a305d: mov rsi, qword ptr [rbp - 8]
    rsi = v5651;

    // 0x1822a3061: imul rcx, rsi
    rcx = v6960;

    // 0x1822a3065: mov r13, qword ptr [rbp - 0x120]
    r13 = v2966;

    // 0x1822a306c: sub r13, r9
    r13 = t120;

    // 0x1822a306f: sub r13, rcx
    r13 = t121;

    // 0x1822a307c: add r13, rdx
    r13 = t122;

    // 0x1822a307f: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4002;

    // 0x1822a3089: mov rdx, r14
    rdx = v6562;

    // 0x1822a3090: mov rax, r13
    rax = v6994;

    // 0x1822a3093: sub r11, r9
    r11 = t123;

    // 0x1822a3096: sub r11, rcx
    r11 = t124;

    // 0x1822a3099: sub r11, rdx
    r11 = v7028;

    // 0x1822a30a6: add r13, r11
    r13 = t125;

    // 0x1822a30a9: add r9, r8
    r9 = t126;

    // 0x1822a30ac: add r9, rcx
    r9 = t127;

    // 0x1822a30af: sub rax, rdx
    rax = v7018;

    // 0x1822a30b2: add r9, rdx
    r9 = v7062;

    // 0x1822a30b5: imul r13, r15
    r13 = v7046;

    // 0x1822a30b9: sub rax, r13
    rax = t128;

    // 0x1822a30bc: add r9, r13
    r9 = t129;

    // 0x1822a30bf: mov r11, qword ptr [rbp - 0x60]
    r11 = v6553;

    // 0x1822a30c7: add r9, rax
    r9 = v7098;

    // 0x1822a30d2: mov rax, qword ptr [rbp - 0x28]
    rax = v3063;

    // 0x1822a30d6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4555;

    // 0x1822a30dd: sub rdx, rax
    rdx = t130;

    // 0x1822a30e0: imul rdi, rdx
    rdi = t131;

    // 0x1822a30e4: mov r8, qword ptr [rbp - 0x128]
    r8 = v3076;

    // 0x1822a30eb: sub r8, rax
    r8 = t132;

    // 0x1822a30ee: add rax, rdi
    rax = t133;

    // 0x1822a30f1: sub r8, rdi
    r8 = t134;

    // 0x1822a30f4: sub rdx, rdi
    rdx = t135;

    // 0x1822a30f7: mov rcx, r14
    rcx = v6562;

    // 0x1822a30fe: add rax, rcx
    rax = v7157;

    // 0x1822a3101: sub rdx, rcx
    rdx = v7173;

    // 0x1822a3104: sub r8, rcx
    r8 = v7165;

    // 0x1822a3107: imul rdx, r15
    rdx = v7195;

    // 0x1822a310b: mov r9, r15
    r9 = v6117;

    // 0x1822a310e: add rax, rdx
    rax = t136;

    // 0x1822a3111: sub r8, rdx
    r8 = t137;

    // 0x1822a3118: add r8, rax
    r8 = v7217;

    // 0x1822a3123: imul rbx, qword ptr [rbp - 0xa8]
    rbx = t138;

    // 0x1822a312b: mov r15, qword ptr [rbp - 0x68]
    r15 = v6460;

    // 0x1822a312f: sub r10, r15
    r10 = t139;

    // 0x1822a313c: add rcx, r10
    rcx = t140;

    // 0x1822a313f: imul rcx, rsi
    rcx = v7272;

    // 0x1822a3143: sub r10, rcx
    r10 = t141;

    // 0x1822a3150: add rdi, r10
    rdi = t142;

    // 0x1822a3157: or r14, rsi
    r14 = v6968;

    // 0x1822a316b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4298;

    // 0x1822a3172: sub rdx, rbx
    rdx = t143;

    // 0x1822a3175: add r8, rdx
    r8 = t144;

    // 0x1822a3178: imul r8, r14
    r8 = v7333;

    // 0x1822a317c: add rdx, qword ptr [rbp - 0xd8]
    rdx = t145;

    // 0x1822a3183: sub rdx, r8
    rdx = t146;

    // 0x1822a3190: add rax, rdx
    rax = t147;

    // 0x1822a3193: add r8, rbx
    r8 = t148;

    // 0x1822a3196: imul rax, r9
    rax = v7363;

    // 0x1822a319a: add r8, rax
    r8 = t149;

    // 0x1822a319d: mov rax, qword ptr [rbp - 0x38]
    rax = v3089;

    // 0x1822a31a1: add rax, r8
    rax = v7383;

    // 0x1822a31a4: neg r8
    r8 = t150;

    // 0x1822a31ab: add r8, rax
    r8 = v7393;

    // 0x1822a31b6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5847;

    // 0x1822a31ba: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6276;

    // 0x1822a31e3: add rsi, rax
    rsi = v7464;

    // 0x1822a31fd: sub r10, rdi
    r10 = v7284;

    // 0x1822a320a: add rax, r10
    rax = t151;

    // 0x1822a320d: imul rax, r9
    rax = v7511;

    // 0x1822a3211: sub r10, rax
    r10 = t152;

    // 0x1822a321e: add r8, r10
    r8 = t153;

    // 0x1822a3225: add rsi, qword ptr [rbp - 0xd0]
    rsi = v3102;

    // 0x1822a3230: add rsi, r15
    rsi = t154;

    // 0x1822a3233: add rsi, rcx
    rsi = t155;

    // 0x1822a3236: add rsi, rdi
    rsi = v7569;

    // 0x1822a3239: add rsi, rax
    rsi = t156;

    // 0x1822a323c: add rsi, r8
    rsi = v7585;

    // 0x1822a3249: add rax, rsi
    rax = t157;

    // 0x1822a324c: add rax, qword ptr [rbp - 0x78]
    rax = t158;

    // 0x1822a3257: pop rbp
    rbp = v2057;

    // 0x18221f9c1: mov rsp, r12
    rsp = v6502;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6575;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6711;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6774;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6895;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7112;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7237;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7413;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7699;

    // 0x18005c632: mov rsi, rdx
    rsi = v7653;

    // 0x18005c635: imul rsi, r11
    rsi = t159;

    // 0x18005c639: mov rax, rsi
    rax = v7765;

    // 0x18005c63c: shr rax, 0x20
    rax = t160;

    // 0x18005c640: mov rcx, rsi
    rcx = v7765;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t161;

    // 0x18005c647: shr rax, cl
    rax = t162;

    // 0x18005c64a: xor rax, rsi
    rax = t163;

    // 0x18005c64d: imul rax, r11
    rax = t164;

    // 0x18005c651: xor rax, rdx
    rax = t165;

    // 0x18005c65e: imul rdx, rax
    rdx = t166;

    // 0x18005c66c: xor rcx, rdx
    rcx = t167;

    // 0x18005c67e: imul rax, rdx
    rax = t168;

    // 0x18005c68c: xor rsi, rax
    rsi = t169;

    // 0x18005c68f: mov r11, rcx
    r11 = v7820;

    // 0x18005c697: mov rax, r11
    rax = v7850;

    // 0x18005c69a: mul r10
    rax = t170;
    rdx = t171;

    // 0x18005c69d: div r8
    rax = t172;
    rdx = t173;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t174;
    *(uint8_t*)0x7fff001fee4e = t175;
    *(uint8_t*)0x7fff001fee4d = t176;
    *(uint8_t*)0x7fff001fee4c = t177;
    *(uint8_t*)0x7fff001fee4b = t178;
    *(uint8_t*)0x7fff001fee4a = t179;
    *(uint8_t*)0x7fff001fee49 = t180;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t181;
    *(uint8_t*)0x7fff001fee6e = t182;
    *(uint8_t*)0x7fff001fee6d = t183;
    *(uint8_t*)0x7fff001fee6c = t184;
    *(uint8_t*)0x7fff001fee6b = t185;
    *(uint8_t*)0x7fff001fee6a = t186;
    *(uint8_t*)0x7fff001fee69 = t187;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t195;
    *(uint8_t*)0x7fff001fee7e = t196;
    *(uint8_t*)0x7fff001fee7d = t197;
    *(uint8_t*)0x7fff001fee7c = t198;
    *(uint8_t*)0x7fff001fee7b = t199;
    *(uint8_t*)0x7fff001fee7a = t200;
    *(uint8_t*)0x7fff001fee79 = t201;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t209;
    *(uint8_t*)0x7fff001feeae = t210;
    *(uint8_t*)0x7fff001feead = t211;
    *(uint8_t*)0x7fff001feeac = t212;
    *(uint8_t*)0x7fff001feeab = t213;
    *(uint8_t*)0x7fff001feeaa = t214;
    *(uint8_t*)0x7fff001feea9 = t215;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t216;
    *(uint8_t*)0x7fff001fef1e = t217;
    *(uint8_t*)0x7fff001fef1d = t218;
    *(uint8_t*)0x7fff001fef1c = t219;
    *(uint8_t*)0x7fff001fef1b = t220;
    *(uint8_t*)0x7fff001fef1a = t221;
    *(uint8_t*)0x7fff001fef19 = t222;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t223;
    *(uint8_t*)0x7fff001fef5e = t224;
    *(uint8_t*)0x7fff001fef5d = t225;
    *(uint8_t*)0x7fff001fef5c = t226;
    *(uint8_t*)0x7fff001fef5b = t227;
    *(uint8_t*)0x7fff001fef5a = t228;
    *(uint8_t*)0x7fff001fef59 = t229;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t230;
    *(uint8_t*)0x7fff001fef76 = t231;
    *(uint8_t*)0x7fff001fef75 = t232;
    *(uint8_t*)0x7fff001fef74 = t233;
    *(uint8_t*)0x7fff001fef73 = t234;
    *(uint8_t*)0x7fff001fef72 = t235;
    *(uint8_t*)0x7fff001fef71 = t236;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t237;
    *(uint8_t*)0x7fff001fefa6 = t238;
    *(uint8_t*)0x7fff001fefa5 = t239;
    *(uint8_t*)0x7fff001fefa4 = t240;
    *(uint8_t*)0x7fff001fefa3 = t241;
    *(uint8_t*)0x7fff001fefa2 = t242;
    *(uint8_t*)0x7fff001fefa1 = t243;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t244;
    *(uint8_t*)0x7fff001fefae = t245;
    *(uint8_t*)0x7fff001fefad = t246;
    *(uint8_t*)0x7fff001fefac = t247;
    *(uint8_t*)0x7fff001fefab = t248;
    *(uint8_t*)0x7fff001fefaa = t249;
    *(uint8_t*)0x7fff001fefa9 = t250;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221cb98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180050bef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180050c00: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822a22f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t230;
    *(uint8_t*)0x7fff001fee36 = t231;
    *(uint8_t*)0x7fff001fee35 = t232;
    *(uint8_t*)0x7fff001fee34 = t233;
    *(uint8_t*)0x7fff001fee33 = t234;
    *(uint8_t*)0x7fff001fee32 = t235;
    *(uint8_t*)0x7fff001fee31 = t236;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822a2304: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t251;
    *(uint8_t*)0x7fff001fed1e = t252;
    *(uint8_t*)0x7fff001fed1d = t253;
    *(uint8_t*)0x7fff001fed1c = t254;
    *(uint8_t*)0x7fff001fed1b = t255;
    *(uint8_t*)0x7fff001fed1a = t256;
    *(uint8_t*)0x7fff001fed19 = t257;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x1822a2313: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1822a2338: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa7fa6ebdb4ab9d86;

    // 0x1822a2352: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x3a;
    *(uint8_t*)0x7fff001fed4e = 0xae;
    *(uint8_t*)0x7fff001fed4d = 0x69;
    *(uint8_t*)0x7fff001fed4c = 0xeb;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0x71;
    *(uint8_t*)0x7fff001fed49 = 0xe9;
    *(uint64_t*)0x7fff001fed48 = v2857;

    // 0x1822a2362: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xc5;
    *(uint8_t*)0x7fff001fedee = 0x51;
    *(uint8_t*)0x7fff001feded = 0x16;
    *(uint8_t*)0x7fff001fedec = 0x15;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x6e;
    *(uint8_t*)0x7fff001fede9 = 0x26;
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x1822a2373: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x33;
    *(uint8_t*)0x7fff001fed2e = 0x18;
    *(uint8_t*)0x7fff001fed2d = 0x77;
    *(uint8_t*)0x7fff001fed2c = 0x29;
    *(uint8_t*)0x7fff001fed2b = 0xcb;
    *(uint8_t*)0x7fff001fed2a = 0x84;
    *(uint8_t*)0x7fff001fed29 = 0x71;
    *(uint64_t*)0x7fff001fed28 = v2906;

    // 0x1822a237d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xcc;
    *(uint8_t*)0x7fff001fed36 = 0xe7;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0xd7;
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0x5b;
    *(uint8_t*)0x7fff001fed31 = 0x9e;
    *(uint64_t*)0x7fff001fed30 = v2924;

    // 0x1822a238c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t258;
    *(uint8_t*)0x7fff001fed26 = t259;
    *(uint8_t*)0x7fff001fed25 = t260;
    *(uint8_t*)0x7fff001fed24 = t261;
    *(uint8_t*)0x7fff001fed23 = t262;
    *(uint8_t*)0x7fff001fed22 = t263;
    *(uint8_t*)0x7fff001fed21 = t264;
    *(uint64_t*)0x7fff001fed20 = v2945;

    // 0x1822a239e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t265;
    *(uint8_t*)0x7fff001fed16 = t266;
    *(uint8_t*)0x7fff001fed15 = t267;
    *(uint8_t*)0x7fff001fed14 = t268;
    *(uint8_t*)0x7fff001fed13 = t269;
    *(uint8_t*)0x7fff001fed12 = t270;
    *(uint8_t*)0x7fff001fed11 = t271;
    *(uint64_t*)0x7fff001fed10 = v2966;

    // 0x1822a23a9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x35;
    *(uint8_t*)0x7fff001fedde = 0x98;
    *(uint8_t*)0x7fff001feddd = 0x39;
    *(uint8_t*)0x7fff001feddc = 0xdc;
    *(uint8_t*)0x7fff001feddb = 0xae;
    *(uint8_t*)0x7fff001fedda = 0x53;
    *(uint8_t*)0x7fff001fedd9 = 0xd6;
    *(uint64_t*)0x7fff001fedd8 = v2985;

    // 0x1822a23b2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t272;
    *(uint8_t*)0x7fff001fedf6 = t273;
    *(uint8_t*)0x7fff001fedf5 = t274;
    *(uint8_t*)0x7fff001fedf4 = t275;
    *(uint8_t*)0x7fff001fedf3 = t276;
    *(uint8_t*)0x7fff001fedf2 = t277;
    *(uint8_t*)0x7fff001fedf1 = t278;
    *(uint64_t*)0x7fff001fedf0 = v2998;

    // 0x1822a23bb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v3011;

    // 0x1822a23c4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t279;
    *(uint8_t*)0x7fff001fed3e = t280;
    *(uint8_t*)0x7fff001fed3d = t281;
    *(uint8_t*)0x7fff001fed3c = t282;
    *(uint8_t*)0x7fff001fed3b = t283;
    *(uint8_t*)0x7fff001fed3a = t284;
    *(uint8_t*)0x7fff001fed39 = t285;
    *(uint64_t*)0x7fff001fed38 = v3024;

    // 0x1822a23d0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
    *(uint64_t*)0x7fff001fee20 = v3037;

    // 0x1822a23dc: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t293;
    *(uint8_t*)0x7fff001fede6 = t294;
    *(uint8_t*)0x7fff001fede5 = t295;
    *(uint8_t*)0x7fff001fede4 = t296;
    *(uint8_t*)0x7fff001fede3 = t297;
    *(uint8_t*)0x7fff001fede2 = t298;
    *(uint8_t*)0x7fff001fede1 = t299;
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x1822a23e8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t300;
    *(uint8_t*)0x7fff001fee0e = t301;
    *(uint8_t*)0x7fff001fee0d = t302;
    *(uint8_t*)0x7fff001fee0c = t303;
    *(uint8_t*)0x7fff001fee0b = t304;
    *(uint8_t*)0x7fff001fee0a = t305;
    *(uint8_t*)0x7fff001fee09 = t306;
    *(uint64_t*)0x7fff001fee08 = v3063;

    // 0x1822a23f4: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t307;
    *(uint8_t*)0x7fff001fed0e = t308;
    *(uint8_t*)0x7fff001fed0d = t309;
    *(uint8_t*)0x7fff001fed0c = t310;
    *(uint8_t*)0x7fff001fed0b = t311;
    *(uint8_t*)0x7fff001fed0a = t312;
    *(uint8_t*)0x7fff001fed09 = t313;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x1822a2403: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3089;

    // 0x1822a242a: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a2447: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a2484: cmp r10, r8
    *(bytes<0>*)<sym> = 0x5c8a246b2f0c3364;

    // 0x1822a24a7: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822a24bf: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a24f2: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x1c9db4b29189c4b0;

    // 0x1822a2510: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a2594: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3c;
    *(uint64_t*)0x18 = v3609;

    // 0x1822a25b2: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xae;
    *(uint8_t*)0x7fff001fed56 = 0x3;
    *(uint8_t*)0x7fff001fed55 = 0x48;
    *(uint8_t*)0x7fff001fed54 = 0x86;
    *(uint8_t*)0x7fff001fed53 = 0xc2;
    *(uint8_t*)0x7fff001fed52 = 0xac;
    *(uint8_t*)0x7fff001fed51 = 0x8e;
    *(uint64_t*)0x7fff001fed50 = v3643;

    // 0x1822a25da: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0x6b;
    *(uint8_t*)0x7fff001fed5c = 0x87;
    *(uint8_t*)0x7fff001fed5b = 0x89;
    *(uint8_t*)0x7fff001fed5a = 0x29;
    *(uint8_t*)0x7fff001fed59 = 0x5;
    *(uint64_t*)0x7fff001fed58 = v3685;

    // 0x1822a2616: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7 = 0x14;
    *(uint8_t*)0x6 = 0xda;
    *(uint8_t*)0x5 = 0x5f;
    *(uint8_t*)0x4 = 0x1c;
    *(uint8_t*)0x3 = 0xcb;
    *(uint8_t*)0x2 = 0x76;
    *(uint8_t*)0x1 = 0x5c;
    *(uint64_t*)0x0 = v3751;

    // 0x1822a262a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v3102;

    // 0x1822a26b4: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t314;
    *(uint8_t*)0x7fff001fed6e = t315;
    *(uint8_t*)0x7fff001fed6d = t316;
    *(uint8_t*)0x7fff001fed6c = t317;
    *(uint8_t*)0x7fff001fed6b = t318;
    *(uint8_t*)0x7fff001fed6a = t319;
    *(uint8_t*)0x7fff001fed69 = t320;
    *(uint64_t*)0x7fff001fed68 = v3946;

    // 0x1822a26c1: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x19;
    *(uint8_t*)0x7fff001fed7e = 0x66;
    *(uint8_t*)0x7fff001fed7d = 0x6;
    *(uint8_t*)0x7fff001fed7c = 0xfc;
    *(uint8_t*)0x7fff001fed7b = 0xf7;
    *(uint8_t*)0x7fff001fed7a = 0x39;
    *(uint8_t*)0x7fff001fed79 = 0x8a;
    *(uint64_t*)0x7fff001fed78 = v3930;

    // 0x1822a26e6: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x5f;
    *(uint8_t*)0x7fff001fed76 = 0x29;
    *(uint8_t*)0x7fff001fed75 = 0xb3;
    *(uint8_t*)0x7fff001fed74 = 0x32;
    *(uint8_t*)0x7fff001fed73 = 0xdd;
    *(uint8_t*)0x7fff001fed72 = 0xa2;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v4002;

    // 0x1822a271b: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x1821d3c47 = t321;
    *(uint8_t*)0x1821d3c46 = t322;
    *(uint8_t*)0x1821d3c45 = t323;
    *(uint8_t*)0x1821d3c44 = t324;
    *(uint8_t*)0x1821d3c43 = t325;
    *(uint8_t*)0x1821d3c42 = t326;
    *(uint8_t*)0x1821d3c41 = t327;
    *(uint64_t*)0x1821d3c40 = v4068;

    // 0x1822a27c2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x70;
    *(uint8_t*)0x7fff001fed8e = 0x5b;
    *(uint8_t*)0x7fff001fed8d = 0xec;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xb0;
    *(uint8_t*)0x7fff001fed8a = 0x13;
    *(uint8_t*)0x7fff001fed89 = 0x87;
    *(uint64_t*)0x7fff001fed88 = v4254;

    // 0x1822a27ec: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4298;

    // 0x1822a2819: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3272;

    // 0x1822a283b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3427;

    // 0x1822a284c: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x1821d3c4f = 0x0;
    *(uint8_t*)0x1821d3c4e = 0x0;
    *(uint8_t*)0x1821d3c4d = 0x0;
    *(uint8_t*)0x1821d3c4c = 0x0;
    *(uint8_t*)0x1821d3c4b = 0x5;
    *(uint8_t*)0x1821d3c4a = 0x33;
    *(uint8_t*)0x1821d3c49 = 0x1c;
    *(uint64_t*)0x1821d3c48 = v4426;

    // 0x1822a2874: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3243;

    // 0x1822a28b4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x14;
    *(uint8_t*)0x7fff001fed96 = 0xda;
    *(uint8_t*)0x7fff001fed95 = 0x5f;
    *(uint8_t*)0x7fff001fed94 = 0x1c;
    *(uint8_t*)0x7fff001fed93 = 0xcb;
    *(uint8_t*)0x7fff001fed92 = 0x76;
    *(uint8_t*)0x7fff001fed91 = 0x5c;
    *(uint64_t*)0x7fff001fed90 = v4555;

    // 0x1822a2952: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1822a2a0b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x14ffbb0e4e3b4de2;

    // 0x1822a2a41: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5021;

    // 0x1822a2ae3: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5209;

    // 0x1822a2b34: cmp r12, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x1822a2b64: movzx ecx, r15b
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x1822a2b68: and r13d, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x1822a2c5d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5651;

    // 0x1822a2c7c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5546;

    // 0x1822a2cb5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2956c9eb0695454e;

    // 0x1822a2ceb: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5818;

    // 0x1822a2cf9: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x3b;
    *(uint8_t*)0x7fff001fee16 = 0x7;
    *(uint8_t*)0x7fff001fee15 = 0xe3;
    *(uint8_t*)0x7fff001fee14 = 0x90;
    *(uint8_t*)0x7fff001fee13 = 0x12;
    *(uint8_t*)0x7fff001fee12 = 0x2e;
    *(uint8_t*)0x7fff001fee11 = 0xb5;
    *(uint64_t*)0x7fff001fee10 = v5847;

    // 0x1822a2e21: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf6aa231969da6748;

    // 0x1822a2e5b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x8d;
    *(uint8_t*)0x7fff001fee1e = 0xc7;
    *(uint8_t*)0x7fff001fee1d = 0x2;
    *(uint8_t*)0x7fff001fee1c = 0x9b;
    *(uint8_t*)0x7fff001fee1b = 0xce;
    *(uint8_t*)0x7fff001fee1a = 0x4;
    *(uint8_t*)0x7fff001fee19 = 0x2d;
    *(uint64_t*)0x7fff001fee18 = v6276;

    // 0x1822a2ea2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t332;
    *(uint8_t*)0x7fff001fedbe = t333;
    *(uint8_t*)0x7fff001fedbd = t334;
    *(uint8_t*)0x7fff001fedbc = t335;
    *(uint8_t*)0x7fff001fedbb = t336;
    *(uint8_t*)0x7fff001fedba = t337;
    *(uint8_t*)0x7fff001fedb9 = t338;
    *(uint64_t*)0x7fff001fedb8 = v6386;

    // 0x1822a2ecd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xa8;
    *(uint8_t*)0x7fff001fedc6 = 0xc0;
    *(uint8_t*)0x7fff001fedc5 = 0x25;
    *(uint8_t*)0x7fff001fedc4 = 0x7a;
    *(uint8_t*)0x7fff001fedc3 = 0x8b;
    *(uint8_t*)0x7fff001fedc2 = 0xeb;
    *(uint8_t*)0x7fff001fedc1 = 0xbc;
    *(uint64_t*)0x7fff001fedc0 = v6425;

    // 0x1822a2ee8: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t339;
    *(uint8_t*)0x7fff001fedce = t340;
    *(uint8_t*)0x7fff001fedcd = t341;
    *(uint8_t*)0x7fff001fedcc = t342;
    *(uint8_t*)0x7fff001fedcb = t343;
    *(uint8_t*)0x7fff001fedca = t344;
    *(uint8_t*)0x7fff001fedc9 = t345;
    *(uint64_t*)0x7fff001fedc8 = v6460;

    // 0x1822a2f11: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t346;
    *(uint8_t*)0x7fff001fee46 = t347;
    *(uint8_t*)0x7fff001fee45 = t348;
    *(uint8_t*)0x7fff001fee44 = t349;
    *(uint8_t*)0x7fff001fee43 = t350;
    *(uint8_t*)0x7fff001fee42 = t351;
    *(uint8_t*)0x7fff001fee41 = t352;
    *(uint64_t*)0x7fff001fee40 = v6394;

    // 0x1822a2f4b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v6575;

    // 0x1822a2f93: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6553;

    // 0x1822a2f9a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
    *(uint64_t*)0x7fff001fee70 = v6711;

    // 0x1822a2fd8: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
    *(uint64_t*)0x7fff001fee90 = v6774;

    // 0x1822a301f: mov qword ptr [r12 + 0x68], r13
    *(uint8_t*)0x7fff001feeaf = t374;
    *(uint8_t*)0x7fff001feeae = t375;
    *(uint8_t*)0x7fff001feead = t376;
    *(uint8_t*)0x7fff001feeac = t377;
    *(uint8_t*)0x7fff001feeab = t378;
    *(uint8_t*)0x7fff001feeaa = t379;
    *(uint8_t*)0x7fff001feea9 = t380;
    *(uint64_t*)0x7fff001feea8 = v6895;

    // 0x1822a30ca: mov qword ptr [r12 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = t381;
    *(uint8_t*)0x7fff001fefa6 = t382;
    *(uint8_t*)0x7fff001fefa5 = t383;
    *(uint8_t*)0x7fff001fefa4 = t384;
    *(uint8_t*)0x7fff001fefa3 = t385;
    *(uint8_t*)0x7fff001fefa2 = t386;
    *(uint8_t*)0x7fff001fefa1 = t387;
    *(uint64_t*)0x7fff001fefa0 = v7112;

    // 0x1822a311b: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t388;
    *(uint8_t*)0x7fff001fefae = t389;
    *(uint8_t*)0x7fff001fefad = t390;
    *(uint8_t*)0x7fff001fefac = t391;
    *(uint8_t*)0x7fff001fefab = t392;
    *(uint8_t*)0x7fff001fefaa = t393;
    *(uint8_t*)0x7fff001fefa9 = t394;
    *(uint64_t*)0x7fff001fefa8 = v7237;

    // 0x1822a31ae: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t395;
    *(uint8_t*)0x7fff001fefce = t396;
    *(uint8_t*)0x7fff001fefcd = t397;
    *(uint8_t*)0x7fff001fefcc = t398;
    *(uint8_t*)0x7fff001fefcb = t399;
    *(uint8_t*)0x7fff001fefca = t400;
    *(uint8_t*)0x7fff001fefc9 = t401;
    *(uint64_t*)0x7fff001fefc8 = v7413;

    // 0x1822a31e6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xee;
    *(uint8_t*)0x7fff001fefde = 0x52;
    *(uint8_t*)0x7fff001fefdd = 0xa;
    *(uint8_t*)0x7fff001fefdc = 0x50;
    *(uint8_t*)0x7fff001fefdb = 0x66;
    *(uint8_t*)0x7fff001fefda = 0xeb;
    *(uint8_t*)0x7fff001fefd9 = 0xa2;
    *(uint64_t*)0x7fff001fefd8 = v7476;

    // 0x18221f9c4: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x18221f9c9;

    // 0x18221f9d1: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x18221f9d6;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t402;
    *(uint8_t*)0x7fff001feff6 = t403;
    *(uint8_t*)0x7fff001feff5 = t404;
    *(uint8_t*)0x7fff001feff4 = t405;
    *(uint8_t*)0x7fff001feff3 = t406;
    *(uint8_t*)0x7fff001feff2 = t407;
    *(uint8_t*)0x7fff001feff1 = t408;
    *(uint64_t*)0x7fff001feff0 = v7689;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t409;
    *(uint8_t*)0x7fff001fefee = t410;
    *(uint8_t*)0x7fff001fefed = t411;
    *(uint8_t*)0x7fff001fefec = t412;
    *(uint8_t*)0x7fff001fefeb = t413;
    *(uint8_t*)0x7fff001fefea = t414;
    *(uint8_t*)0x7fff001fefe9 = t415;
    *(uint64_t*)0x7fff001fefe8 = v7679;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t416;
    *(uint8_t*)0x7fff001fefe6 = t417;
    *(uint8_t*)0x7fff001fefe5 = t418;
    *(uint8_t*)0x7fff001fefe4 = t419;
    *(uint8_t*)0x7fff001fefe3 = t420;
    *(uint8_t*)0x7fff001fefe2 = t421;
    *(uint8_t*)0x7fff001fefe1 = t422;
    *(uint64_t*)0x7fff001fefe0 = v7645;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7701;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t423;
```
