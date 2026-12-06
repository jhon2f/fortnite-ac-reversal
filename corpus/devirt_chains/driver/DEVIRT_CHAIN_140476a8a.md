# Devirtualized pseudocode — chain driver_140476a8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476a8a` |
| seed | `0xdd3ef83cda329c39` |
| insns_emulated | `1280` |
| expected_insns | `1149` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1157 |
| raw mem_writes | 1291 |
| stmts after lifting | 2448 |
| constant-only writes before fold | 1548 |
| constant-only writes after fold  | 1548 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 860 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2846 - v2905)
    t2 = (v2907 + v2898)
    t3 = (v2923 + v2915)
    t4 = (v4930 ^ v4926)
    t5 = (v4932 * v4926)
    t6 = (v4943 >> 0x3c)
    t7 = (v4952 >> 0x20)
    t8 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
    t9 = (v4970 ^ v4968)
   t10 = (v4972 * v4968)
   t11 = (v4983 >> 0x3c)
   t12 = (v4992 >> 0x20)
   t13 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t14 = (v4961 ^ v4939)
   t15 = (v5008 * v4926)
   t16 = (v5001 ^ v4979)
   t17 = (v5019 * v4968)
   t18 = (v5026 ^ v5015)
   t19 = (v5037 ^ v5030)
   t20 = (v5048 ^ v5046)
   t21 = (v5050 * v5046)
   t22 = (v5061 >> 0x3c)
   t23 = (v5070 >> 0x20)
   t24 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t25 = (v5079 ^ v5057)
   t26 = (v5086 * v5046)
   t27 = (v5093 ^ v5015)
   t28 = (v5104 ^ v5097)
   t29 = (v5106 | v5039)
   t30 = concat(0x0, ((v5129 == 1) ? 0x1 : 0x0))
   t31 = (v5135 ^ v5133)
   t32 = (v5137 * v5133)
   t33 = (v5148 >> 0x3c)
   t34 = (v5157 >> 0x20)
   t35 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t36 = (v5166 ^ v5144)
   t37 = (v5173 * v5133)
   t38 = (v5180 ^ v5015)
   t39 = concat(0x0, ((v5199 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5205)
   t41 = (v5228 ^ v5226)
   t42 = (v5230 * v5226)
   t43 = (v5241 >> 0x3c)
   t44 = (v5250 >> 0x20)
   t45 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
   t46 = (v5259 ^ v5237)
   t47 = (v5266 * v5226)
   t48 = (v5273 ^ v5015)
   t49 = (v5292 + v5284)
   t50 = (v5294 * v5213)
   t51 = (v5325 - v5306)
   t52 = (v5390 - v5306)
   t53 = (v5405 + v5397)
   t54 = (v5698 - v5375)
   t55 = (v5819 - v5306)
   t56 = (v5821 - v5375)
   t57 = (v5845 + v5837)
   t58 = (v5855 + v5306)
   t59 = (v6167 - v6159)
   t60 = (v6159 + v6179)
   t61 = (v6222 - v6214)
   t62 = (v6232 + v5306)
   t63 = (v5855 + v6234)
   t64 = (v6261 + v6179)
   t65 = (v6277 + v6269)
   t66 = (v6340 - v6333)
   t67 = (v6473 - v6492)
   t68 = (v6555 - v6548)
   t69 = (v6565 + v6557)
   t70 = (v6616 - v6632)
   t71 = zext<?>(v6691)
   t72 = zext<?>(v6699)
   t73 = zext<?>(v6706)
   t74 = zext<?>(v6717)
   t75 = zext<?>(v6720)
   t76 = zext<?>(v6728)
   t77 = zext<?>(v6736)
   t78 = (v6744 >> 0x18)
   t79 = zext<?>(v6755)
   t80 = zext<?>(v6758)
   t81 = zext<?>(v6775)
   t82 = zext<?>(v6778)
   t83 = concat(0x0, (((~(v6795) & ~(v6799)) == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((~(v6812) & ~(v6816)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6820)
   t86 = zext<?>(v6831)
   t87 = zext<?>(v6840)
   t88 = (v6841 << 0x18)
   t89 = (v6737 | v6851)
   t90 = zext<?>(v6865)
   t91 = zext<?>(v6873)
   t92 = (v6881 >> 0x30)
   t93 = zext<?>(v6901)
   t94 = concat(0x0, (((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6926)
   t96 = concat(0x0, ((v6947 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6951)
   t98 = zext<?>(v6959)
   t99 = concat(0x0, (((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7001)
  t101 = zext<?>(v7010)
  t102 = concat(0x0, ((v7031 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7035)
  t104 = zext<?>(v7043)
  t105 = zext<?>(v7051)
  t106 = zext<?>(v7060)
  t107 = zext<?>(v7069)
  t108 = zext<?>(v7078)
  t109 = (v7079 << 0x30)
  t110 = (v6858 & v7094)
  t111 = (v7096 | v7087)
  t112 = (v7135 - v7103)
  t113 = (v7151 & v7153)
  t114 = (v7125 & v7153)
  t115 = (v7169 >> 0x23)
  t116 = zext<?>(v7187)
  t117 = zext<?>(v7203)
  t118 = zext<?>(v7227)
  t119 = (v7228 << 0x23)
  t120 = (v7260 - v7103)
  t121 = (v7293 + v7303)
  t122 = (v7285 - v7303)
  t123 = (v7114 - v7103)
  t124 = (v7536 + v7103)
  t125 = (v7746 * v7736)
  t126 = (v8188 - v7795)
  t127 = (v8198 + v8190)
  t128 = (v8169 + v8200)
  t129 = (v8215 + v8208)
  t130 = (v8200 + v3115)
  t131 = (v8261 - v7795)
  t132 = (v8293 + v8285)
  t133 = (v8303 + v7795)
  t134 = (v8335 + v8327)
  t135 = (v8376 - v5306)
  t136 = (v8378 + v3128)
  t137 = (v8394 - v8259)
  t138 = (v8410 + v8402)
  t139 = (v8420 + v7885)
  t140 = (v8440 + v8438)
  t141 = (v8620 + v8027)
  t142 = extract<127:64>(zext<?>(v8973))
  t143 = extract<63:0>(bvudiv(concat(v9086, v9085), 0x0))
  t144 = extract<63:0>(bvurem(concat(v9086, v9085), 0x0))
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2056)
  t174 = extract<55:48>(v2056)
  t175 = extract<47:40>(v2056)
  t176 = extract<39:32>(v2056)
  t177 = extract<31:24>(v2056)
  t178 = extract<23:16>(v2056)
  t179 = extract<15:8>(v2056)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2055)
  t195 = extract<55:48>(v2055)
  t196 = extract<47:40>(v2055)
  t197 = extract<39:32>(v2055)
  t198 = extract<31:24>(v2055)
  t199 = extract<23:16>(v2055)
  t200 = extract<15:8>(v2055)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v2403)
  t209 = extract<55:48>(v2403)
  t210 = extract<47:40>(v2403)
  t211 = extract<39:32>(v2403)
  t212 = extract<31:24>(v2403)
  t213 = extract<23:16>(v2403)
  t214 = extract<15:8>(v2403)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2981)
  t230 = extract<55:48>(v2981)
  t231 = extract<47:40>(v2981)
  t232 = extract<39:32>(v2981)
  t233 = extract<31:24>(v2981)
  t234 = extract<23:16>(v2981)
  t235 = extract<15:8>(v2981)
  t236 = extract<63:56>(v2998)
  t237 = extract<55:48>(v2998)
  t238 = extract<47:40>(v2998)
  t239 = extract<39:32>(v2998)
  t240 = extract<31:24>(v2998)
  t241 = extract<23:16>(v2998)
  t242 = extract<15:8>(v2998)
  t243 = extract<63:56>(v3024)
  t244 = extract<55:48>(v3024)
  t245 = extract<47:40>(v3024)
  t246 = extract<39:32>(v3024)
  t247 = extract<31:24>(v3024)
  t248 = extract<23:16>(v3024)
  t249 = extract<15:8>(v3024)
  t250 = extract<63:56>(v3050)
  t251 = extract<55:48>(v3050)
  t252 = extract<47:40>(v3050)
  t253 = extract<39:32>(v3050)
  t254 = extract<31:24>(v3050)
  t255 = extract<23:16>(v3050)
  t256 = extract<15:8>(v3050)
  t257 = extract<63:56>(v3076)
  t258 = extract<55:48>(v3076)
  t259 = extract<47:40>(v3076)
  t260 = extract<39:32>(v3076)
  t261 = extract<31:24>(v3076)
  t262 = extract<23:16>(v3076)
  t263 = extract<15:8>(v3076)
  t264 = extract<63:56>(v3089)
  t265 = extract<55:48>(v3089)
  t266 = extract<47:40>(v3089)
  t267 = extract<39:32>(v3089)
  t268 = extract<31:24>(v3089)
  t269 = extract<23:16>(v3089)
  t270 = extract<15:8>(v3089)
  t271 = extract<63:56>(v3102)
  t272 = extract<55:48>(v3102)
  t273 = extract<47:40>(v3102)
  t274 = extract<39:32>(v3102)
  t275 = extract<31:24>(v3102)
  t276 = extract<23:16>(v3102)
  t277 = extract<15:8>(v3102)
  t278 = (v5184 - v5191)
  t279 = (extract<31:0>(v5203) & extract<31:0>(v5131))
  t280 = extract<63:56>(v5206)
  t281 = extract<55:48>(v5206)
  t282 = extract<47:40>(v5206)
  t283 = extract<39:32>(v5206)
  t284 = extract<31:24>(v5205)
  t285 = extract<23:16>(v5205)
  t286 = extract<15:8>(v5205)
  t287 = extract<63:56>(v5407)
  t288 = extract<55:48>(v5407)
  t289 = extract<47:40>(v5407)
  t290 = extract<39:32>(v5407)
  t291 = extract<31:24>(v5407)
  t292 = extract<23:16>(v5407)
  t293 = extract<15:8>(v5407)
  t294 = extract<63:56>(v5306)
  t295 = extract<55:48>(v5306)
  t296 = extract<47:40>(v5306)
  t297 = extract<39:32>(v5306)
  t298 = extract<31:24>(v5306)
  t299 = extract<23:16>(v5306)
  t300 = extract<15:8>(v5306)
  t301 = extract<63:56>(v6234)
  t302 = extract<55:48>(v6234)
  t303 = extract<47:40>(v6234)
  t304 = extract<39:32>(v6234)
  t305 = extract<31:24>(v6234)
  t306 = extract<23:16>(v6234)
  t307 = extract<15:8>(v6234)
  t308 = extract<63:56>(v6293)
  t309 = extract<55:48>(v6293)
  t310 = extract<47:40>(v6293)
  t311 = extract<39:32>(v6293)
  t312 = extract<31:24>(v6293)
  t313 = extract<23:16>(v6293)
  t314 = extract<15:8>(v6293)
  t315 = (0x9554834 | extract<31:0>(v6689))
  t316 = extract<31:0>((v6329 + v6689))
  t317 = (v6699 - v6691)
  t318 = extract<31:0>(v6689)
  t319 = (v6717 & 0xffffff)
  t320 = (v6699 & 0xffffff)
  t321 = (v6706 & 0xffffff)
  t322 = extract<31:0>(v6748)
  t323 = (v6755 & 0xffffff)
  t324 = extract<31:0>((v6768 + v6748))
  t325 = (extract<31:0>(v6748) | 0x2a00d09)
  t326 = (v6720 - v6728)
  t327 = (v6736 - v6728)
  t328 = (v6775 + extract<31:0>(v6801))
  t329 = (v6820 - v6778)
  t330 = (v6831 - extract<31:0>(v6818))
  t331 = (v6820 & 0xffffff)
  t332 = (v6840 & 0xffffff)
  t333 = (0x6b02 | extract<31:0>(v6883))
  t334 = (v6758 - v6865)
  t335 = (0x2a00d09 + extract<31:0>(v6801))
  t336 = (v6926 & 0xffffff)
  t337 = (extract<31:0>(v6949) & extract<31:0>(v6801))
  t338 = (v6951 | extract<31:0>(v6924))
  t339 = (v6873 - v6865)
  t340 = (v6778 + extract<31:0>(v6818))
  t341 = -(v7001)
  t342 = (v7010 & 0xffffff)
  t343 = (extract<31:0>(v7033) & extract<31:0>(v6818))
  t344 = (v7035 | extract<31:0>(v6999))
  t345 = (v7043 + v6901)
  t346 = (0x6b02 + extract<31:0>(v6883))
  t347 = (v7060 + v6959)
  t348 = (v7069 - v7051)
  t349 = extract<31:0>(v7171)
  t350 = (v7162 - v7155)
  t351 = (extract<31:0>(v7171) + zext<?>(v7197))
  t352 = (v7203 - (v7187 + zext<?>(v7221)))
  t353 = extract<63:56>(v7329)
  t354 = extract<55:48>(v7329)
  t355 = extract<47:40>(v7329)
  t356 = extract<39:32>(v7329)
  t357 = extract<31:24>(v7329)
  t358 = extract<23:16>(v7329)
  t359 = extract<15:8>(v7329)
  t360 = extract<63:56>(v7540)
  t361 = extract<55:48>(v7540)
  t362 = extract<47:40>(v7540)
  t363 = extract<39:32>(v7540)
  t364 = extract<31:24>(v7540)
  t365 = extract<23:16>(v7540)
  t366 = extract<15:8>(v7540)
  t367 = extract<63:56>(v8027)
  t368 = extract<55:48>(v8027)
  t369 = extract<47:40>(v8027)
  t370 = extract<39:32>(v8027)
  t371 = extract<31:24>(v8027)
  t372 = extract<23:16>(v8027)
  t373 = extract<15:8>(v8027)
  t374 = extract<63:56>(v8066)
  t375 = extract<55:48>(v8066)
  t376 = extract<47:40>(v8066)
  t377 = extract<39:32>(v8066)
  t378 = extract<31:24>(v8066)
  t379 = extract<23:16>(v8066)
  t380 = extract<15:8>(v8066)
  t381 = extract<63:56>(v8101)
  t382 = extract<55:48>(v8101)
  t383 = extract<47:40>(v8101)
  t384 = extract<39:32>(v8101)
  t385 = extract<31:24>(v8101)
  t386 = extract<23:16>(v8101)
  t387 = extract<15:8>(v8101)
  t388 = extract<63:56>(v8351)
  t389 = extract<55:48>(v8351)
  t390 = extract<47:40>(v8351)
  t391 = extract<39:32>(v8351)
  t392 = extract<31:24>(v8351)
  t393 = extract<23:16>(v8351)
  t394 = extract<15:8>(v8351)
  t395 = extract<63:56>(v8454)
  t396 = extract<55:48>(v8454)
  t397 = extract<47:40>(v8454)
  t398 = extract<39:32>(v8454)
  t399 = extract<31:24>(v8454)
  t400 = extract<23:16>(v8454)
  t401 = extract<15:8>(v8454)
  t402 = extract<63:56>(v8674)
  t403 = extract<55:48>(v8674)
  t404 = extract<47:40>(v8674)
  t405 = extract<39:32>(v8674)
  t406 = extract<31:24>(v8674)
  t407 = extract<23:16>(v8674)
  t408 = extract<15:8>(v8674)
  t409 = extract<63:56>(v8682)
  t410 = extract<55:48>(v8682)
  t411 = extract<47:40>(v8682)
  t412 = extract<39:32>(v8682)
  t413 = extract<31:24>(v8682)
  t414 = extract<23:16>(v8682)
  t415 = extract<15:8>(v8682)
  t416 = extract<63:56>(v8714)
  t417 = extract<55:48>(v8714)
  t418 = extract<47:40>(v8714)
  t419 = extract<39:32>(v8714)
  t420 = extract<31:24>(v8714)
  t421 = extract<23:16>(v8714)
  t422 = extract<15:8>(v8714)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eb190a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14145f4ac: mov rbp, rsp
    rbp = v2809;

    // 0x14145f4b6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14145f4c1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14145f4c9: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14145f4d1: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x14145f4fd: mov rdi, rsi
    rdi = v2881;

    // 0x14145f518: sub rcx, rsi
    rcx = t1;

    // 0x14145f51b: add rcx, rax
    rcx = t2;

    // 0x14145f528: add rax, rcx
    rax = t3;

    // 0x14145f556: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14145f55f: imul rax, rdi
    rax = v2925;

    // 0x14145f563: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14145f575: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14145f581: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14145f58d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14145f599: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14145f5a8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14145f5b7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14145f5c6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14145f5d5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14145f5e1: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x14145f5f0: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x14145f600: mov rax, rdx
    rax = v2844;

    // 0x14145f61b: mov r14, rdi
    r14 = v3154;

    // 0x14145f643: mov r15, rdi
    r15 = v3154;

    // 0x14145f66a: mov rdx, rdi
    rdx = v3154;

    // 0x14145f66d: xor rdx, r12
    rdx = v3302;

    // 0x14145f674: mov rcx, rdx
    rcx = v3313;

    // 0x14145f67b: mov rax, rdx
    rax = v3313;

    // 0x14145f699: mov r12, rdi
    r12 = v3154;

    // 0x14145f69c: xor r12, rdx
    r12 = v3360;

    // 0x14145f6a3: mov rcx, r12
    rcx = v3371;

    // 0x14145f6aa: mov r14, r12
    r14 = v3371;

    // 0x14145f6d5: mov rdx, rdi
    rdx = v3154;

    // 0x14145f6df: xor rdx, rsi
    rdx = v3427;

    // 0x14145f6e6: mov rcx, rdx
    rcx = v3449;

    // 0x14145f6ed: mov rax, rdx
    rax = v3449;

    // 0x14145f70b: xor rdi, r8
    rdi = v3496;

    // 0x14145f712: mov rcx, rdi
    rcx = v3505;

    // 0x14145f719: mov rsi, rdi
    rsi = v3505;

    // 0x14145f784: add r14, r11
    r14 = v3616;

    // 0x14145f787: imul r14, qword ptr [rbp - 0x10]
    r14 = v3669;

    // 0x14145f7c8: mov r11, r10
    r11 = v2848;

    // 0x14145f7cb: mov r10, qword ptr [rbp - 0x60]
    r10 = v2944;

    // 0x14145f7cf: mov rcx, r10
    rcx = v3752;

    // 0x14145f7ec: mov r8, qword ptr [rbp - 0x78]
    r8 = v3141;

    // 0x14145f7f0: mov rsi, r8
    rsi = v3776;

    // 0x14145f7fa: mov rcx, rsi
    rcx = v3787;

    // 0x14145f801: mov r12, rsi
    r12 = v3787;

    // 0x14145f818: mov rdi, r8
    rdi = v3776;

    // 0x14145f822: mov rcx, rdi
    rcx = v3834;

    // 0x14145f829: mov r9, rdi
    r9 = v3834;

    // 0x14145f864: mov rdi, r8
    rdi = v3776;

    // 0x14145f86e: mov rcx, rdi
    rcx = v3925;

    // 0x14145f875: mov rbx, rdi
    rbx = v3925;

    // 0x14145f8b7: mov rsi, r8
    rsi = v3776;

    // 0x14145f8c1: mov rcx, rsi
    rcx = v4028;

    // 0x14145f8c8: mov rdi, rsi
    rdi = v4028;

    // 0x14145f8ff: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3169;

    // 0x14145f917: add rcx, r15
    rcx = v4133;

    // 0x14145f91a: mov rdx, rcx
    rdx = v4145;

    // 0x14145f93d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3728;

    // 0x14145f941: imul rdx, r10
    rdx = v4153;

    // 0x14145f948: mov rdi, rdx
    rdi = v4192;

    // 0x14145f958: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3652;

    // 0x14145f960: add rdx, rcx
    rdx = v4208;

    // 0x14145f963: mov r15, rdx
    r15 = v4222;

    // 0x14145f97a: mov r12, qword ptr [rbp - 0x30]
    r12 = v3037;

    // 0x14145f981: mov rcx, rdx
    rcx = v4245;

    // 0x14145f984: mov r8, rdx
    r8 = v4245;

    // 0x14145f99e: mov rcx, r12
    rcx = v4243;

    // 0x14145f9a7: mov r12, rcx
    r12 = v4279;

    // 0x14145f9bb: add rcx, rdx
    rcx = v4299;

    // 0x14145f9ed: imul rcx, r10
    rcx = v4311;

    // 0x14145fa0c: add rcx, rdx
    rcx = v4419;

    // 0x14145fa0f: mov rbx, rcx
    rbx = v4431;

    // 0x14145fa57: mov r8, rcx
    r8 = v4498;

    // 0x14145fa64: mov r14, qword ptr [rbp - 0x40]
    r14 = v3115;

    // 0x14145fa68: mov rdi, r14
    rdi = v4510;

    // 0x14145fa72: mov rcx, rdi
    rcx = v4521;

    // 0x14145fa79: mov rdx, rdi
    rdx = v4521;

    // 0x14145fa80: shr rdx, cl
    rdx = v4536;

    // 0x14145fa83: mov r12, qword ptr [rbp - 0x10]
    r12 = v2881;

    // 0x14145fa87: imul rsi, r12
    rsi = v4480;

    // 0x14145faa6: mov rdi, r14
    rdi = v4510;

    // 0x14145fab0: mov rcx, rdi
    rcx = v4597;

    // 0x14145fab7: mov rax, rdi
    rax = v4597;

    // 0x14145fad5: mov r11, r14
    r11 = v4510;

    // 0x14145fadf: mov rcx, r11
    rcx = v4655;

    // 0x14145fae6: mov rsi, r11
    rsi = v4655;

    // 0x14145fb11: mov r8, r14
    r8 = v4510;

    // 0x14145fb1b: mov rcx, r8
    rcx = v4723;

    // 0x14145fb22: mov r11, r8
    r11 = v4723;

    // 0x14145fb50: imul r15, r12
    r15 = v4230;

    // 0x14145fb5b: imul rbx, r12
    rbx = v4439;

    // 0x14145fb78: mov r8, r14
    r8 = v4510;

    // 0x14145fb82: mov rcx, r8
    rcx = v4845;

    // 0x14145fb89: mov r11, r8
    r11 = v4845;

    // 0x14145fbb4: mov r11, rax
    r11 = v4906;

    // 0x14145fbc8: mov r14, qword ptr [rbp - 0x38]
    r14 = v3024;

    // 0x14145fbcc: mov rsi, r14
    rsi = v4928;

    // 0x14145fbcf: xor rsi, rdx
    rsi = t4;

    // 0x14145fbd2: imul rsi, rdx
    rsi = t5;

    // 0x14145fbd6: mov rcx, rsi
    rcx = v4939;

    // 0x14145fbd9: shr rcx, 0x3c
    rcx = t6;

    // 0x14145fbdd: mov rax, rsi
    rax = v4939;

    // 0x14145fbe0: shr rax, 0x20
    rax = t7;

    // 0x14145fbe4: shr rax, cl
    rax = t8;

    // 0x14145fbf1: mov r8, r14
    r8 = v4928;

    // 0x14145fbf4: xor r8, r15
    r8 = t9;

    // 0x14145fbf7: imul r8, r15
    r8 = t10;

    // 0x14145fbfb: mov rcx, r8
    rcx = v4979;

    // 0x14145fbfe: shr rcx, 0x3c
    rcx = t11;

    // 0x14145fc02: mov rbx, r8
    rbx = v4979;

    // 0x14145fc05: shr rbx, 0x20
    rbx = t12;

    // 0x14145fc09: shr rbx, cl
    rbx = t13;

    // 0x14145fc0c: xor rax, rsi
    rax = t14;

    // 0x14145fc0f: imul rax, rdx
    rax = t15;

    // 0x14145fc13: xor rbx, r8
    rbx = t16;

    // 0x14145fc16: imul rbx, r15
    rbx = t17;

    // 0x14145fc1a: xor rbx, rax
    rbx = t18;

    // 0x14145fc27: xor rsi, rbx
    rsi = t19;

    // 0x14145fc34: mov r8, r14
    r8 = v4928;

    // 0x14145fc37: xor r8, rdx
    r8 = t20;

    // 0x14145fc3a: imul r8, rdx
    r8 = t21;

    // 0x14145fc3e: mov rcx, r8
    rcx = v5057;

    // 0x14145fc41: shr rcx, 0x3c
    rcx = t22;

    // 0x14145fc45: mov rbx, r8
    rbx = v5057;

    // 0x14145fc48: shr rbx, 0x20
    rbx = t23;

    // 0x14145fc4c: shr rbx, cl
    rbx = t24;

    // 0x14145fc4f: xor rbx, r8
    rbx = t25;

    // 0x14145fc52: imul rbx, rdx
    rbx = t26;

    // 0x14145fc56: xor rbx, rax
    rbx = t27;

    // 0x14145fc63: xor rcx, rbx
    rcx = t28;

    // 0x14145fc6c: or rcx, rsi
    rcx = t29;

    // 0x14145fc6f: sete dl
    rdx = t30;

    // 0x14145fc7c: mov r8, r14
    r8 = v4928;

    // 0x14145fc7f: xor r8, rsi
    r8 = t31;

    // 0x14145fc82: imul r8, rsi
    r8 = t32;

    // 0x14145fc86: mov rcx, r8
    rcx = v5144;

    // 0x14145fc89: shr rcx, 0x3c
    rcx = t33;

    // 0x14145fc8d: mov rbx, r8
    rbx = v5144;

    // 0x14145fc90: shr rbx, 0x20
    rbx = t34;

    // 0x14145fc94: shr rbx, cl
    rbx = t35;

    // 0x14145fc97: xor rbx, r8
    rbx = t36;

    // 0x14145fc9a: imul rbx, rsi
    rbx = t37;

    // 0x14145fc9e: xor rbx, rax
    rbx = t38;

    // 0x14145fcb3: sete cl
    rcx = t39;

    // 0x14145fcb6: and ecx, edx
    rcx = t40;

    // 0x14145fcb8: mov r8, rcx
    r8 = v5206;

    // 0x14145fccc: mov r11, r14
    r11 = v4928;

    // 0x14145fccf: xor r11, rdx
    r11 = t41;

    // 0x14145fcd2: imul r11, rdx
    r11 = t42;

    // 0x14145fcd6: mov rcx, r11
    rcx = v5237;

    // 0x14145fcd9: shr rcx, 0x3c
    rcx = t43;

    // 0x14145fcdd: mov rsi, r11
    rsi = v5237;

    // 0x14145fce0: shr rsi, 0x20
    rsi = t44;

    // 0x14145fce4: shr rsi, cl
    rsi = t45;

    // 0x14145fce7: xor rsi, r11
    rsi = t46;

    // 0x14145fcea: imul rsi, rdx
    rsi = t47;

    // 0x14145fcee: xor rsi, rax
    rsi = t48;

    // 0x14145fcf1: sub rsi, rdi
    rsi = v5277;

    // 0x14145fcfe: add r14, rsi
    r14 = t49;

    // 0x14145fd01: imul r14, r8
    r14 = t50;

    // 0x14145fd05: add r14, rdi
    r14 = v5302;

    // 0x14145fd08: mov r15, qword ptr [rbp - 0x88]
    r15 = v3750;

    // 0x14145fd1f: sub rsi, r14
    rsi = t51;

    // 0x14145fd2c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3141;

    // 0x14145fd37: mov rcx, rdi
    rcx = v5346;

    // 0x14145fd3e: mov r8, rdi
    r8 = v5346;

    // 0x14145fd48: imul rsi, rax
    rsi = v5327;

    // 0x14145fd56: sub r8, r14
    r8 = t52;

    // 0x14145fd63: add rax, r8
    rax = t53;

    // 0x14145fd66: mov rbx, rax
    rbx = v5407;

    // 0x14145fd7a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3011;

    // 0x14145fd7e: mov rax, r11
    rax = v5430;

    // 0x14145fd88: mov rcx, rax
    rcx = v5441;

    // 0x14145fd8f: mov rdx, rax
    rdx = v5441;

    // 0x14145fda6: mov r9, r11
    r9 = v5430;

    // 0x14145fdb0: mov rcx, r9
    rcx = v5488;

    // 0x14145fdb7: mov rax, r9
    rax = v5488;

    // 0x14145fdd9: mov r8, r11
    r8 = v5430;

    // 0x14145fde3: mov rcx, r8
    rcx = v5550;

    // 0x14145fdea: mov r9, r8
    r9 = v5550;

    // 0x14145fe25: mov r8, r11
    r8 = v5430;

    // 0x14145fe2f: mov rcx, r8
    rcx = v5633;

    // 0x14145fe36: mov r9, r8
    r9 = v5633;

    // 0x14145fe57: mov r12, r13
    r12 = v4114;

    // 0x14145fe5d: mov r9, rbx
    r9 = v5415;

    // 0x14145fe60: sub r9, rsi
    r9 = t54;

    // 0x14145fe74: mov r8, rdi
    r8 = v5737;

    // 0x14145fe81: mov rdi, r11
    rdi = v5430;

    // 0x14145fe8b: mov rcx, rdi
    rcx = v5752;

    // 0x14145fe92: mov rbx, rdi
    rbx = v5752;

    // 0x14145fe9f: mov r13, r8
    r13 = v5781;

    // 0x14145feb0: mov rax, rbx
    rax = v5801;

    // 0x14145feb3: sub rax, r14
    rax = t55;

    // 0x14145feb6: sub rax, rsi
    rax = t56;

    // 0x14145feb9: sub rax, r9
    rax = v5829;

    // 0x14145fec6: add r10, rax
    r10 = t57;

    // 0x14145fec9: add r9, rsi
    r9 = v5375;

    // 0x14145fed6: mov rax, r11
    rax = v5430;

    // 0x14145fee0: mov rcx, rax
    rcx = v5874;

    // 0x14145fee7: mov rdx, rax
    rdx = v5874;

    // 0x14145fefe: mov r8, r11
    r8 = v5430;

    // 0x14145ff08: mov rcx, r8
    rcx = v5921;

    // 0x14145ff0f: mov rax, r8
    rax = v5921;

    // 0x14145ff31: mov r8, r11
    r8 = v5430;

    // 0x14145ff3b: mov rcx, r8
    rcx = v5983;

    // 0x14145ff42: mov rsi, r8
    rsi = v5983;

    // 0x14145ff74: mov rcx, r11
    rcx = v6048;

    // 0x14145ff7b: mov rdx, r11
    rdx = v6048;

    // 0x14145ffb4: mov r8, qword ptr [rbp - 0x10]
    r8 = v2881;

    // 0x14145ffc5: lea rsi, [r9 + r14]
    rsi = t58;

    // 0x14145ffc9: add rsi, r10
    rsi = v6157;

    // 0x14145ffd6: sub rdi, rsi
    rdi = t59;

    // 0x14145ffdc: imul rdi, rdx
    rdi = v6169;

    // 0x14145ffe0: mov r11, rdx
    r11 = v6177;

    // 0x14145ffe9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3652;

    // 0x14145fff5: mov rdx, rax
    rdx = v6205;

    // 0x14145fff8: add rsi, rdi
    rsi = t60;

    // 0x141460005: sub rax, rsi
    rax = t61;

    // 0x141460008: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2831;

    // 0x14146000f: add rcx, r14
    rcx = t62;

    // 0x141460019: add r9, rcx
    r9 = t63;

    // 0x14146001c: add r9, r10
    r9 = v6253;

    // 0x14146001f: add r9, rdi
    r9 = t64;

    // 0x14146002c: add rcx, r9
    rcx = t65;

    // 0x141460033: mov r9, rdx
    r9 = v6212;

    // 0x141460036: add rcx, rax
    rcx = v6279;

    // 0x141460049: mov r8, qword ptr [rbp - 0x40]
    r8 = v3115;

    // 0x14146004d: mov rax, r8
    rax = v6329;

    // 0x141460053: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2981;

    // 0x141460057: sub rdi, rax
    rdi = t66;

    // 0x14146006c: or rcx, qword ptr [rbp - 0x98]
    rcx = v3698;

    // 0x141460073: or rcx, r12
    rcx = v5691;

    // 0x14146007a: mov r12, rcx
    r12 = v6388;

    // 0x14146007d: or r12, r13
    r12 = v5788;

    // 0x141460080: mov rdx, r12
    rdx = v6408;

    // 0x141460090: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4354;

    // 0x14146009a: add rax, rdx
    rax = v6333;

    // 0x14146009d: sub rsi, rdx
    rsi = v6447;

    // 0x1414600a0: mov rcx, rdi
    rcx = v6342;

    // 0x1414600a3: sub rcx, rdx
    rcx = v6471;

    // 0x1414600aa: imul rsi, r11
    rsi = v6463;

    // 0x1414600b1: sub rcx, rsi
    rcx = t67;

    // 0x1414600bc: add rcx, rax
    rcx = v6496;

    // 0x1414600d0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2998;

    // 0x1414600d4: sub rdx, rcx
    rdx = t68;

    // 0x1414600e1: add rax, rdx
    rax = t69;

    // 0x1414600e4: mov rdx, r12
    rdx = v6408;

    // 0x1414600fb: sub rsi, rdx
    rsi = v6590;

    // 0x14146010b: sub rax, rdx
    rax = v6567;

    // 0x14146010e: add rdx, rcx
    rdx = v6548;

    // 0x141460111: imul rdi, r11
    rdi = v6608;

    // 0x141460115: sub rax, rdi
    rax = t70;

    // 0x14146012c: add rcx, rax
    rcx = v6654;

    // 0x141460133: mov rcx, r8
    rcx = v6329;

    // 0x141460138: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3089;

    // 0x14146013f: or eax, edx
    rax = t71;

    // 0x141460141: lea r15d, [r8 + rdx]
    r15 = t72;

    // 0x141460145: mov rsi, r8
    rsi = v6329;

    // 0x141460148: mov edi, r15d
    rdi = t72;

    // 0x14146014b: sub r15d, eax
    r15 = t73;

    // 0x141460154: mov eax, edx
    rax = t74;

    // 0x141460156: and eax, r13d
    rax = t75;

    // 0x141460159: and edi, r13d
    rdi = t76;

    // 0x14146015c: and r15d, r13d
    r15 = t77;

    // 0x14146015f: mov rcx, rdx
    rcx = v6689;

    // 0x141460162: mov r11, rdx
    r11 = v6689;

    // 0x141460165: shr rcx, 0x18
    rcx = t78;

    // 0x141460169: mov r14d, ecx
    r14 = t79;

    // 0x14146016c: and r14d, r13d
    r14 = t80;

    // 0x14146016f: mov rdx, r8
    rdx = v6329;

    // 0x141460176: lea r8d, [rdx + rcx]
    r8 = t81;

    // 0x14146017a: or ecx, edx
    rcx = t82;

    // 0x141460180: seta bl
    rbx = t83;

    // 0x141460189: seta r9b
    r9 = t84;

    // 0x14146018d: add r8d, ebx
    r8 = t85;

    // 0x141460190: mov edi, r8d
    rdi = t85;

    // 0x141460193: sub r8d, ecx
    r8 = t86;

    // 0x141460196: sub r8d, r9d
    r8 = t87;

    // 0x141460199: mov r10d, r8d
    r10 = t87;

    // 0x14146019c: shl r8, 0x18
    r8 = t88;

    // 0x1414601a0: or r15, r8
    r15 = t89;

    // 0x1414601a3: and edi, r13d
    rdi = t90;

    // 0x1414601a6: and r10d, r13d
    r10 = t91;

    // 0x1414601a9: mov r8, r11
    r8 = v6746;

    // 0x1414601ac: shr r8, 0x30
    r8 = t92;

    // 0x1414601b0: mov rax, rsi
    rax = v6702;

    // 0x1414601ba: or r11d, r8d
    r11 = t93;

    // 0x1414601c2: seta sil
    rsi = t94;

    // 0x1414601c6: add edx, ebx
    rdx = t95;

    // 0x1414601d1: sete r14b
    r14 = t96;

    // 0x1414601d5: and r14d, ebx
    r14 = t97;

    // 0x1414601d8: or r14d, esi
    r14 = t98;

    // 0x1414601e0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4367;

    // 0x1414601e4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4788;

    // 0x1414601f3: seta dl
    rdx = t99;

    // 0x1414601f6: add ecx, r9d
    rcx = t100;

    // 0x1414601f9: neg ecx
    rcx = t101;

    // 0x141460203: sete sil
    rsi = t102;

    // 0x141460207: and esi, r9d
    rsi = t103;

    // 0x14146020a: or esi, edx
    rsi = t104;

    // 0x14146020c: add esi, r11d
    rsi = t105;

    // 0x14146020f: add eax, r8d
    rax = t106;

    // 0x141460212: add eax, r14d
    rax = t107;

    // 0x141460215: sub eax, esi
    rax = t108;

    // 0x141460217: shl rax, 0x30
    rax = t109;

    // 0x141460225: and r15, rcx
    r15 = t110;

    // 0x141460228: or r15, rax
    r15 = t111;

    // 0x14146022b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4354;

    // 0x14146022f: mov rax, r11
    rax = v7110;

    // 0x141460232: mov r8, qword ptr [rbp - 0x90]
    r8 = v3089;

    // 0x141460239: or rax, r8
    rax = v7114;

    // 0x14146023c: lea rcx, [r11 + r8]
    rcx = v7114;

    // 0x141460240: mov rdx, rcx
    rdx = v7123;

    // 0x141460246: mov r9, qword ptr [rbp - 0x80]
    r9 = v3050;

    // 0x14146024a: sub r9, r15
    r9 = t112;

    // 0x14146024d: mov rax, r9
    rax = v7137;

    // 0x141460254: mov rsi, r8
    rsi = v7114;

    // 0x141460261: and rsi, r10
    rsi = t113;

    // 0x141460264: and rdx, r10
    rdx = t114;

    // 0x141460267: mov rdi, r8
    rdi = v7114;

    // 0x14146026a: shr rdi, 0x23
    rdi = t115;

    // 0x141460275: or ebx, edi
    rbx = t116;

    // 0x14146027a: adc r11d, edi
    r11 = t117;

    // 0x141460283: sbb r11d, ebx
    r11 = t118;

    // 0x141460286: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4390;

    // 0x14146028a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4556;

    // 0x141460291: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4803;

    // 0x14146029c: shl r11, 0x23
    r11 = t119;

    // 0x1414602a0: or r11, rcx
    r11 = v7253;

    // 0x1414602a3: sub r11, r15
    r11 = t120;

    // 0x1414602a6: sub r11, rax
    r11 = v7267;

    // 0x1414602a9: mov rcx, r9
    rcx = v7137;

    // 0x1414602ac: sub rcx, rax
    rcx = v7283;

    // 0x1414602af: add rax, r15
    rax = v7103;

    // 0x1414602b2: mov r9, qword ptr [rbp - 0x28]
    r9 = v6183;

    // 0x1414602b6: imul r11, r9
    r11 = v7275;

    // 0x1414602ba: add rax, r11
    rax = t121;

    // 0x1414602bd: sub rcx, r11
    rcx = t122;

    // 0x1414602c0: mov r10, qword ptr [rbp - 0x18]
    r10 = v6291;

    // 0x1414602c8: add rcx, rax
    rcx = v7307;

    // 0x1414602cf: mov rax, qword ptr [rbp - 0x118]
    rax = v3901;

    // 0x1414602dd: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3988;

    // 0x1414602f1: mov rax, qword ptr [rbp - 0x128]
    rax = v3063;

    // 0x1414602fc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3128;

    // 0x141460306: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3698;

    // 0x14146030d: or rdi, r9
    rdi = v7301;

    // 0x141460310: or rdi, qword ptr [rbp - 0x38]
    rdi = v7386;

    // 0x141460317: imul rsi, rax
    rsi = v7376;

    // 0x141460328: mov r9, r10
    r9 = v7323;

    // 0x14146032b: add rdx, rsi
    rdx = v7427;

    // 0x14146032e: mov rax, qword ptr [rbp - 0xb8]
    rax = v6350;

    // 0x141460338: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3076;

    // 0x14146033f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3154;

    // 0x141460346: sub rcx, rsi
    rcx = v7458;

    // 0x141460352: or rax, r10
    rax = v7323;

    // 0x141460359: add rax, rsi
    rax = v7460;

    // 0x14146035c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6363;

    // 0x141460360: or rcx, qword ptr [rbp - 0x30]
    rcx = v5691;

    // 0x141460364: or rcx, rdi
    rcx = v7393;

    // 0x141460367: sub r8, r15
    r8 = t123;

    // 0x14146036a: or rcx, r10
    rcx = v7514;

    // 0x14146036d: imul rcx, r8
    rcx = v7521;

    // 0x141460371: add rcx, r15
    rcx = t124;

    // 0x141460378: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3102;

    // 0x14146037f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6986;

    // 0x141460383: sub rcx, rsi
    rcx = v7559;

    // 0x141460391: add r12, rsi
    r12 = v7561;

    // 0x14146039e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3115;

    // 0x1414603a2: mov r8, r10
    r8 = v7599;

    // 0x1414603ac: mov rcx, r8
    rcx = v7610;

    // 0x1414603b3: mov rsi, r8
    rsi = v7610;

    // 0x1414603df: mov r8, r10
    r8 = v7599;

    // 0x1414603e9: mov rcx, r8
    rcx = v7670;

    // 0x1414603f0: mov r10, r8
    r10 = v7670;

    // 0x141460421: mov r15, qword ptr [rbp - 0x100]
    r15 = v4906;

    // 0x141460428: or r15, qword ptr [rbp - 0xe8]
    r15 = v5206;

    // 0x141460439: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3141;

    // 0x14146043d: mov r8, rbx
    r8 = v7755;

    // 0x141460447: mov rcx, r8
    rcx = v7766;

    // 0x14146044e: mov rdi, r8
    rdi = v7766;

    // 0x141460458: imul r15, r10
    r15 = t125;

    // 0x14146046d: mov rcx, rbx
    rcx = v7808;

    // 0x141460474: mov r11, rbx
    r11 = v7808;

    // 0x1414604a9: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2844;

    // 0x1414604bd: mov r11, r14
    r11 = v7885;

    // 0x1414604ca: mov rdi, rbx
    rdi = v7877;

    // 0x1414604e9: mov r10, r14
    r10 = v7885;

    // 0x1414604fd: mov r8, qword ptr [rbp - 0x140]
    r8 = v2673;

    // 0x141460504: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6293;

    // 0x14146050e: mov r13, qword ptr [rbp - 0x70]
    r13 = v6527;

    // 0x141460516: mov r13, qword ptr [rbp - 0x68]
    r13 = v6666;

    // 0x14146051e: mov r13, qword ptr [rbp - 0x80]
    r13 = v7329;

    // 0x141460537: mov rax, qword ptr [rbp - 0x10]
    rax = v7540;

    // 0x141460549: mov r12, r8
    r12 = v8025;

    // 0x141460573: mov r10, qword ptr [rbp - 0x148]
    r10 = v3188;

    // 0x14146057a: mov rdx, r10
    rdx = v8176;

    // 0x141460580: mov rsi, rdx
    rsi = v8180;

    // 0x141460583: sub rsi, r15
    rsi = t126;

    // 0x141460590: add rax, rsi
    rax = t127;

    // 0x141460597: add rcx, rax
    rcx = t128;

    // 0x14146059a: add rcx, r8
    rcx = t129;

    // 0x14146059d: add rax, qword ptr [rbp - 0x40]
    rax = t130;

    // 0x1414605a1: mov r8, qword ptr [rbp - 0x30]
    r8 = v5691;

    // 0x1414605a9: sub rax, rcx
    rax = v8231;

    // 0x1414605ac: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5788;

    // 0x1414605b4: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2831;

    // 0x1414605be: sub rdx, r15
    rdx = t131;

    // 0x1414605c1: sub rdx, rcx
    rdx = v8269;

    // 0x1414605c4: sub rdx, rax
    rdx = v8277;

    // 0x1414605d1: add rsi, rdx
    rsi = t132;

    // 0x1414605d7: add r9, r15
    r9 = t133;

    // 0x1414605da: add r9, rcx
    r9 = v8311;

    // 0x1414605dd: add r9, rax
    r9 = v8319;

    // 0x1414605ea: add rax, r9
    rax = t134;

    // 0x1414605ed: mov r9, qword ptr [rbp - 0x18]
    r9 = v6291;

    // 0x1414605f5: add rax, rsi
    rax = v8337;

    // 0x141460600: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5407;

    // 0x14146060b: mov rcx, r10
    rcx = v8176;

    // 0x14146060e: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t135;

    // 0x141460615: add rcx, qword ptr [rbp - 0xa0]
    rcx = t136;

    // 0x14146061c: sub rcx, rdx
    rcx = v8386;

    // 0x14146061f: sub rcx, rdi
    rcx = t137;

    // 0x14146062c: add rax, rcx
    rax = t138;

    // 0x14146062f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6234;

    // 0x141460636: add rcx, r14
    rcx = t139;

    // 0x141460639: add rcx, rdx
    rcx = v8422;

    // 0x14146063c: mov rdx, rcx
    rdx = v8430;

    // 0x141460649: add rcx, rdx
    rcx = t140;

    // 0x141460650: add rcx, rax
    rcx = v8442;

    // 0x141460685: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6388;

    // 0x1414606a5: add rcx, rax
    rcx = v8524;

    // 0x1414606ac: sub rax, rcx
    rax = v8520;

    // 0x1414606b9: add rdx, rax
    rdx = v8546;

    // 0x1414606bc: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8548;

    // 0x1414606d5: mov rax, rdi
    rax = v8514;

    // 0x1414606d8: add rax, r14
    rax = v7885;

    // 0x1414606db: add rax, rcx
    rax = v8584;

    // 0x1414606e1: add rax, rsi
    rax = v8600;

    // 0x1414606e4: mov rcx, rax
    rcx = v8608;

    // 0x1414606f4: add rax, r11
    rax = t141;

    // 0x1414606fe: pop rbp
    rbp = v2057;

    // 0x140407b4b: mov rsp, r12
    rsp = v8125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8040;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8053;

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
    r9 = v8066;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7441;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7497;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8101;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7589;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8668;

    // 0x14014ff7b: mov rax, rcx
    rax = v8662;

    // 0x14014ff88: mov r10, rsi
    r10 = v8796;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8804;

    // 0x14014ff96: mov rcx, r10
    rcx = v8804;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8718;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8692;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8860;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v8923;

    // 0x140097d94: mov rax, rcx
    rax = v8900;

    // 0x140097da1: mov r10, rcx
    r10 = v8900;

    // 0x140097da8: mov rsi, r10
    rsi = v8981;

    // 0x140097daf: mov rcx, r10
    rcx = v8981;

    // 0x140097db6: shr rsi, cl
    rsi = v8987;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v9036;

    // 0x140097e1c: mov rax, r10
    rax = v9073;

    // 0x140097e1f: mul r9
    rax = v8973;
    rdx = t142;

    // 0x140097e22: div r8
    rax = t143;
    rdx = t144;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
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
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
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
    *(uint8_t*)0x7fff001feecf = t166;
    *(uint8_t*)0x7fff001feece = t167;
    *(uint8_t*)0x7fff001feecd = t168;
    *(uint8_t*)0x7fff001feecc = t169;
    *(uint8_t*)0x7fff001feecb = t170;
    *(uint8_t*)0x7fff001feeca = t171;
    *(uint8_t*)0x7fff001feec9 = t172;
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
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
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
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t187;
    *(uint8_t*)0x7fff001fef3e = t188;
    *(uint8_t*)0x7fff001fef3d = t189;
    *(uint8_t*)0x7fff001fef3c = t190;
    *(uint8_t*)0x7fff001fef3b = t191;
    *(uint8_t*)0x7fff001fef3a = t192;
    *(uint8_t*)0x7fff001fef39 = t193;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t194;
    *(uint8_t*)0x7fff001fef46 = t195;
    *(uint8_t*)0x7fff001fef45 = t196;
    *(uint8_t*)0x7fff001fef44 = t197;
    *(uint8_t*)0x7fff001fef43 = t198;
    *(uint8_t*)0x7fff001fef42 = t199;
    *(uint8_t*)0x7fff001fef41 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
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

    // 0x140476aa1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eb191b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eb1929: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140eb193b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140eb194d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140eb1962: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14145f4ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14145f4ba: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x8a;
    *(uint8_t*)0x7fff001fed86 = 0xa2;
    *(uint8_t*)0x7fff001fed85 = 0x7;
    *(uint8_t*)0x7fff001fed84 = 0x38;
    *(uint8_t*)0x7fff001fed83 = 0x7c;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0xce;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x14145f4e3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x29830d7d79daf59;

    // 0x14145f4e6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14145f4f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x29830d7d79daf5a;

    // 0x14145f500: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2881;

    // 0x14145f542: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2944;

    // 0x14145f55b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t229;
    *(uint8_t*)0x7fff001fedc6 = t230;
    *(uint8_t*)0x7fff001fedc5 = t231;
    *(uint8_t*)0x7fff001fedc4 = t232;
    *(uint8_t*)0x7fff001fedc3 = t233;
    *(uint8_t*)0x7fff001fedc2 = t234;
    *(uint8_t*)0x7fff001fedc1 = t235;
    *(uint64_t*)0x7fff001fedc0 = v2981;

    // 0x14145f568: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t236;
    *(uint8_t*)0x7fff001fedce = t237;
    *(uint8_t*)0x7fff001fedcd = t238;
    *(uint8_t*)0x7fff001fedcc = t239;
    *(uint8_t*)0x7fff001fedcb = t240;
    *(uint8_t*)0x7fff001fedca = t241;
    *(uint8_t*)0x7fff001fedc9 = t242;
    *(uint64_t*)0x7fff001fedc8 = v2998;

    // 0x14145f571: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x14145f57d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t243;
    *(uint8_t*)0x7fff001fedfe = t244;
    *(uint8_t*)0x7fff001fedfd = t245;
    *(uint8_t*)0x7fff001fedfc = t246;
    *(uint8_t*)0x7fff001fedfb = t247;
    *(uint8_t*)0x7fff001fedfa = t248;
    *(uint8_t*)0x7fff001fedf9 = t249;
    *(uint64_t*)0x7fff001fedf8 = v3024;

    // 0x14145f589: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3037;

    // 0x14145f595: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t250;
    *(uint8_t*)0x7fff001fedb6 = t251;
    *(uint8_t*)0x7fff001fedb5 = t252;
    *(uint8_t*)0x7fff001fedb4 = t253;
    *(uint8_t*)0x7fff001fedb3 = t254;
    *(uint8_t*)0x7fff001fedb2 = t255;
    *(uint8_t*)0x7fff001fedb1 = t256;
    *(uint64_t*)0x7fff001fedb0 = v3050;

    // 0x14145f5a1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3063;

    // 0x14145f5b0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t257;
    *(uint8_t*)0x7fff001fed06 = t258;
    *(uint8_t*)0x7fff001fed05 = t259;
    *(uint8_t*)0x7fff001fed04 = t260;
    *(uint8_t*)0x7fff001fed03 = t261;
    *(uint8_t*)0x7fff001fed02 = t262;
    *(uint8_t*)0x7fff001fed01 = t263;
    *(uint64_t*)0x7fff001fed00 = v3076;

    // 0x14145f5bf: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t264;
    *(uint8_t*)0x7fff001feda6 = t265;
    *(uint8_t*)0x7fff001feda5 = t266;
    *(uint8_t*)0x7fff001feda4 = t267;
    *(uint8_t*)0x7fff001feda3 = t268;
    *(uint8_t*)0x7fff001feda2 = t269;
    *(uint8_t*)0x7fff001feda1 = t270;
    *(uint64_t*)0x7fff001feda0 = v3089;

    // 0x14145f5ce: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t271;
    *(uint8_t*)0x7fff001fecfe = t272;
    *(uint8_t*)0x7fff001fecfd = t273;
    *(uint8_t*)0x7fff001fecfc = t274;
    *(uint8_t*)0x7fff001fecfb = t275;
    *(uint8_t*)0x7fff001fecfa = t276;
    *(uint8_t*)0x7fff001fecf9 = t277;
    *(uint64_t*)0x7fff001fecf8 = v3102;

    // 0x14145f5dd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x6b;
    *(uint8_t*)0x7fff001fedf6 = 0x2;
    *(uint8_t*)0x7fff001fedf5 = 0xa0;
    *(uint8_t*)0x7fff001fedf4 = 0xd;
    *(uint8_t*)0x7fff001fedf3 = 0x9;
    *(uint8_t*)0x7fff001fedf2 = 0x55;
    *(uint8_t*)0x7fff001fedf1 = 0x48;
    *(uint64_t*)0x7fff001fedf0 = v3115;

    // 0x14145f5e9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0x71;
    *(uint8_t*)0x7fff001fed95 = 0x52;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0xd8;
    *(uint8_t*)0x7fff001fed92 = 0x21;
    *(uint8_t*)0x7fff001fed91 = 0xaa;
    *(uint64_t*)0x7fff001fed90 = v3128;

    // 0x14145f5f8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9a;
    *(uint8_t*)0x7fff001fedbe = 0x9e;
    *(uint8_t*)0x7fff001fedbd = 0x15;
    *(uint8_t*)0x7fff001fedbc = 0xe1;
    *(uint8_t*)0x7fff001fedbb = 0xf7;
    *(uint8_t*)0x7fff001fedba = 0xac;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint64_t*)0x7fff001fedb8 = v3141;

    // 0x14145f603: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x14145f60d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3169;

    // 0x14145f614: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xfe;
    *(uint8_t*)0x7fff001feceb = 0xbf;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xc2;
    *(uint64_t*)0x7fff001fece8 = v3188;

    // 0x14145f633: cmp rax, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145f659: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x14145f6d8: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3154;

    // 0x14145f77c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3652;

    // 0x14145f798: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6a80270a528d0309;

    // 0x14145f79e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3698;

    // 0x14145f7b1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6a80270a528d030a;

    // 0x14145f7b7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3728;

    // 0x14145f853: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3901;

    // 0x14145f89c: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3988;

    // 0x14145f8eb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x451f503b6f69a136;

    // 0x14145f8f1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4099;

    // 0x14145f9e2: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4354;

    // 0x14145f9e9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4367;

    // 0x14145f9f4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xee;
    *(uint8_t*)0x7fff001fedd6 = 0xf6;
    *(uint8_t*)0x7fff001fedd5 = 0x97;
    *(uint8_t*)0x7fff001fedd4 = 0xb9;
    *(uint8_t*)0x7fff001fedd3 = 0x4b;
    *(uint8_t*)0x7fff001fedd2 = 0xf0;
    *(uint8_t*)0x7fff001fedd1 = 0x7c;
    *(uint64_t*)0x7fff001fedd0 = v4390;

    // 0x14145fa1c: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xd8;
    *(uint8_t*)0x7fff001fedae = 0x27;
    *(uint8_t*)0x7fff001fedad = 0xdc;
    *(uint8_t*)0x7fff001fedac = 0xf6;
    *(uint8_t*)0x7fff001fedab = 0xc0;
    *(uint8_t*)0x7fff001fedaa = 0xb7;
    *(uint8_t*)0x7fff001feda9 = 0xa2;
    *(uint64_t*)0x7fff001feda8 = v3750;

    // 0x14145fa8e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4556;

    // 0x14145fb54: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x4d;
    *(uint8_t*)0x7fff001fed5e = 0x1;
    *(uint8_t*)0x7fff001fed5d = 0xd5;
    *(uint8_t*)0x7fff001fed5c = 0xb2;
    *(uint8_t*)0x7fff001fed5b = 0xeb;
    *(uint8_t*)0x7fff001fed5a = 0xf5;
    *(uint8_t*)0x7fff001fed59 = 0x84;
    *(uint64_t*)0x7fff001fed58 = v4788;

    // 0x14145fb5f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x11;
    *(uint8_t*)0x7fff001fed56 = 0x9;
    *(uint8_t*)0x7fff001fed55 = 0xe8;
    *(uint8_t*)0x7fff001fed54 = 0x45;
    *(uint8_t*)0x7fff001fed53 = 0xb4;
    *(uint8_t*)0x7fff001fed52 = 0x2f;
    *(uint8_t*)0x7fff001fed51 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v4803;

    // 0x14145fba7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8d09a5d6ab8ef88b;

    // 0x14145fbb7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4906;

    // 0x14145fcab: cmp rbx, rcx
    *(bytes<0>*)<sym> = t278;

    // 0x14145fcb6: and ecx, edx
    *(bytes<0>*)<sym> = t279;

    // 0x14145fcbb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t280;
    *(uint8_t*)0x7fff001fed4e = t281;
    *(uint8_t*)0x7fff001fed4d = t282;
    *(uint8_t*)0x7fff001fed4c = t283;
    *(uint8_t*)0x7fff001fed4b = t284;
    *(uint8_t*)0x7fff001fed4a = t285;
    *(uint8_t*)0x7fff001fed49 = t286;
    *(uint64_t*)0x7fff001fed48 = v5206;

    // 0x14145fd69: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t287;
    *(uint8_t*)0x7fff001fed46 = t288;
    *(uint8_t*)0x7fff001fed45 = t289;
    *(uint8_t*)0x7fff001fed44 = t290;
    *(uint8_t*)0x7fff001fed43 = t291;
    *(uint8_t*)0x7fff001fed42 = t292;
    *(uint8_t*)0x7fff001fed41 = t293;
    *(uint64_t*)0x7fff001fed40 = v5407;

    // 0x14145fe67: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5691;

    // 0x14145feac: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xa4;
    *(uint8_t*)0x7fff001fedee = 0x19;
    *(uint8_t*)0x7fff001feded = 0x66;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0x5f;
    *(uint64_t*)0x7fff001fede8 = v5801;

    // 0x14145ffac: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5788;

    // 0x14145ffbe: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t294;
    *(uint8_t*)0x7fff001fed6e = t295;
    *(uint8_t*)0x7fff001fed6d = t296;
    *(uint8_t*)0x7fff001fed6c = t297;
    *(uint8_t*)0x7fff001fed6b = t298;
    *(uint8_t*)0x7fff001fed6a = t299;
    *(uint8_t*)0x7fff001fed69 = t300;
    *(uint64_t*)0x7fff001fed68 = v5306;

    // 0x141460012: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t301;
    *(uint8_t*)0x7fff001fed66 = t302;
    *(uint8_t*)0x7fff001fed65 = t303;
    *(uint8_t*)0x7fff001fed64 = t304;
    *(uint8_t*)0x7fff001fed63 = t305;
    *(uint8_t*)0x7fff001fed62 = t306;
    *(uint8_t*)0x7fff001fed61 = t307;
    *(uint64_t*)0x7fff001fed60 = v6234;

    // 0x141460039: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t308;
    *(uint8_t*)0x7fff001fed76 = t309;
    *(uint8_t*)0x7fff001fed75 = t310;
    *(uint8_t*)0x7fff001fed74 = t311;
    *(uint8_t*)0x7fff001fed73 = t312;
    *(uint8_t*)0x7fff001fed72 = t313;
    *(uint8_t*)0x7fff001fed71 = t314;
    *(uint64_t*)0x7fff001fed70 = v6293;

    // 0x14146005e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6350;

    // 0x141460068: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6363;

    // 0x141460076: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6388;

    // 0x1414600a6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6183;

    // 0x1414600b4: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6291;

    // 0x1414600bf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6527;

    // 0x14146012f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x6e;
    *(uint8_t*)0x7fff001fedce = 0xe;
    *(uint8_t*)0x7fff001fedcd = 0xf6;
    *(uint8_t*)0x7fff001fedcc = 0x51;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0x70;
    *(uint8_t*)0x7fff001fedc9 = 0x10;
    *(uint64_t*)0x7fff001fedc8 = v6666;

    // 0x14146013f: or eax, edx
    *(bytes<0>*)<sym> = t315;

    // 0x141460141: lea r15d, [r8 + rdx]
    *(bytes<0>*)<sym> = t316;

    // 0x14146014b: sub r15d, eax
    *(bytes<0>*)<sym> = t317;

    // 0x141460154: mov eax, edx
    *(bytes<0>*)<sym> = t318;

    // 0x141460156: and eax, r13d
    *(bytes<0>*)<sym> = t319;

    // 0x141460159: and edi, r13d
    *(bytes<0>*)<sym> = t320;

    // 0x14146015c: and r15d, r13d
    *(bytes<0>*)<sym> = t321;

    // 0x141460169: mov r14d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x14146016c: and r14d, r13d
    *(bytes<0>*)<sym> = t323;

    // 0x141460176: lea r8d, [rdx + rcx]
    *(bytes<0>*)<sym> = t324;

    // 0x14146017a: or ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x14146017e: cmp eax, edi
    *(bytes<0>*)<sym> = t326;

    // 0x141460186: cmp r15d, edi
    *(bytes<0>*)<sym> = t327;

    // 0x14146018d: add r8d, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x141460193: sub r8d, ecx
    *(bytes<0>*)<sym> = t329;

    // 0x141460196: sub r8d, r9d
    *(bytes<0>*)<sym> = t330;

    // 0x1414601a3: and edi, r13d
    *(bytes<0>*)<sym> = t331;

    // 0x1414601a6: and r10d, r13d
    *(bytes<0>*)<sym> = t332;

    // 0x1414601ba: or r11d, r8d
    *(bytes<0>*)<sym> = t333;

    // 0x1414601bf: cmp r14d, edi
    *(bytes<0>*)<sym> = t334;

    // 0x1414601c6: add edx, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x1414601cb: test edx, 0xffffff
    *(bytes<0>*)<sym> = t336;

    // 0x1414601d5: and r14d, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x1414601d8: or r14d, esi
    *(bytes<0>*)<sym> = t338;

    // 0x1414601dd: cmp r10d, edi
    *(bytes<0>*)<sym> = t339;

    // 0x1414601ef: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6986;

    // 0x1414601f6: add ecx, r9d
    *(bytes<0>*)<sym> = t340;

    // 0x1414601f9: neg ecx
    *(bytes<0>*)<sym> = t341;

    // 0x1414601fd: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t342;

    // 0x141460207: and esi, r9d
    *(bytes<0>*)<sym> = t343;

    // 0x14146020a: or esi, edx
    *(bytes<0>*)<sym> = t344;

    // 0x14146020c: add esi, r11d
    *(bytes<0>*)<sym> = t345;

    // 0x14146020f: add eax, r8d
    *(bytes<0>*)<sym> = t346;

    // 0x141460212: add eax, r14d
    *(bytes<0>*)<sym> = t347;

    // 0x141460215: sub eax, esi
    *(bytes<0>*)<sym> = t348;

    // 0x141460275: or ebx, edi
    *(bytes<0>*)<sym> = t349;

    // 0x141460277: cmp rdx, rsi
    *(bytes<0>*)<sym> = t350;

    // 0x14146027a: adc r11d, edi
    *(bytes<0>*)<sym> = t351;

    // 0x141460280: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7162;

    // 0x141460283: sbb r11d, ebx
    *(bytes<0>*)<sym> = t352;

    // 0x141460298: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7238;

    // 0x1414602cb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t353;
    *(uint8_t*)0x7fff001fedb6 = t354;
    *(uint8_t*)0x7fff001fedb5 = t355;
    *(uint8_t*)0x7fff001fedb4 = t356;
    *(uint8_t*)0x7fff001fedb3 = t357;
    *(uint8_t*)0x7fff001fedb2 = t358;
    *(uint8_t*)0x7fff001fedb1 = t359;
    *(uint64_t*)0x7fff001fedb0 = v7329;

    // 0x141460374: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v7540;

    // 0x1414604d3: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffdcb929;

    // 0x1414604fa: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xff1d27a7;

    // 0x14146050b: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t367;
    *(uint8_t*)0x7fff001fee46 = t368;
    *(uint8_t*)0x7fff001fee45 = t369;
    *(uint8_t*)0x7fff001fee44 = t370;
    *(uint8_t*)0x7fff001fee43 = t371;
    *(uint8_t*)0x7fff001fee42 = t372;
    *(uint8_t*)0x7fff001fee41 = t373;
    *(uint64_t*)0x7fff001fee40 = v8027;

    // 0x141460512: mov qword ptr [r8 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8040;

    // 0x14146051a: mov qword ptr [r8 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x6e;
    *(uint8_t*)0x7fff001fee76 = 0xe;
    *(uint8_t*)0x7fff001fee75 = 0xf6;
    *(uint8_t*)0x7fff001fee74 = 0x51;
    *(uint8_t*)0x7fff001fee73 = 0x5c;
    *(uint8_t*)0x7fff001fee72 = 0x70;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v8053;

    // 0x141460522: mov qword ptr [r8 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v8066;

    // 0x141460529: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7441;

    // 0x141460530: mov qword ptr [r8 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v7497;

    // 0x14146053b: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v8101;

    // 0x141460542: mov qword ptr [r8 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7589;

    // 0x141460553: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0xe2d859;

    // 0x1414605f8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t388;
    *(uint8_t*)0x7fff001fefde = t389;
    *(uint8_t*)0x7fff001fefdd = t390;
    *(uint8_t*)0x7fff001fefdc = t391;
    *(uint8_t*)0x7fff001fefdb = t392;
    *(uint8_t*)0x7fff001fefda = t393;
    *(uint8_t*)0x7fff001fefd9 = t394;
    *(uint64_t*)0x7fff001fefd8 = v8351;

    // 0x141460653: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t395;
    *(uint8_t*)0x7fff001fefe6 = t396;
    *(uint8_t*)0x7fff001fefe5 = t397;
    *(uint8_t*)0x7fff001fefe4 = t398;
    *(uint8_t*)0x7fff001fefe3 = t399;
    *(uint8_t*)0x7fff001fefe2 = t400;
    *(uint8_t*)0x7fff001fefe1 = t401;
    *(uint64_t*)0x7fff001fefe0 = v8454;

    // 0x14146066c: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8483;

    // 0x140407b4e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140407b53;

    // 0x140407b5b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140407b5f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t402;
    *(uint8_t*)0x7fff001feff6 = t403;
    *(uint8_t*)0x7fff001feff5 = t404;
    *(uint8_t*)0x7fff001feff4 = t405;
    *(uint8_t*)0x7fff001feff3 = t406;
    *(uint8_t*)0x7fff001feff2 = t407;
    *(uint8_t*)0x7fff001feff1 = t408;
    *(uint64_t*)0x7fff001feff0 = v8674;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t409;
    *(uint8_t*)0x7fff001fefee = t410;
    *(uint8_t*)0x7fff001fefed = t411;
    *(uint8_t*)0x7fff001fefec = t412;
    *(uint8_t*)0x7fff001fefeb = t413;
    *(uint8_t*)0x7fff001fefea = t414;
    *(uint8_t*)0x7fff001fefe9 = t415;
    *(uint64_t*)0x7fff001fefe8 = v8682;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t416;
    *(uint8_t*)0x7fff001fefe6 = t417;
    *(uint8_t*)0x7fff001fefe5 = t418;
    *(uint8_t*)0x7fff001fefe4 = t419;
    *(uint8_t*)0x7fff001fefe3 = t420;
    *(uint8_t*)0x7fff001fefe2 = t421;
    *(uint8_t*)0x7fff001fefe1 = t422;
    *(uint64_t*)0x7fff001fefe0 = v8714;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8712;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0xe;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x51;
    *(uint8_t*)0x7fff001fefa3 = 0x5c;
    *(uint8_t*)0x7fff001fefa2 = 0x70;
    *(uint8_t*)0x7fff001fefa1 = 0x10;
    *(uint64_t*)0x7fff001fefa0 = v8796;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8833;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0xe1;
    *(uint8_t*)0x7fff001fef95 = 0x72;
    *(uint8_t*)0x7fff001fef94 = 0x3a;
    *(uint8_t*)0x7fff001fef93 = 0xc;
    *(uint8_t*)0x7fff001fef92 = 0x47;
    *(uint8_t*)0x7fff001fef91 = 0x6b;
    *(uint64_t*)0x7fff001fef90 = v8846;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
