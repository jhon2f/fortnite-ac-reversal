# Devirtualized pseudocode — chain bdll_1803ddf19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ddf19` |
| seed | `0x8b844ba67d7de77b` |
| insns_emulated | `4000` |
| expected_insns | `2947` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x20c12be74af70132` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1380 |
| raw mem_writes | 6294 |
| stmts after lifting | 2798 |
| constant-only writes before fold | 1697 |
| constant-only writes after fold  | 1697 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 961 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xfeed422b32105bbe
   rcx = 0xfeed422b32105bbe
   rdx = 0x110
   r12 = 0x600000000400
   r13 = 0x110
   rsp = 0x7fff001feff8
   rip = 0x20c12be74af70134
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = (v2832 + v2822)
    t3 = (v2847 + v2839)
    t4 = (v3281 - v3233)
    t5 = (v3233 + v2820)
    t6 = (v3525 + v2822)
    t7 = (v3540 + v3532)
    t8 = (v3273 - v3550)
    t9 = (v3550 + v2820)
   t10 = (v3576 - v2792)
   t11 = (v4158 - v4160)
   t12 = (v4768 - v4751)
   t13 = (v4770 + v4761)
   t14 = (v4798 + v4790)
   t15 = (v5388 ^ v5384)
   t16 = (v5390 * v5384)
   t17 = (v5401 >> 0x3c)
   t18 = (v5410 >> 0x20)
   t19 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
   t20 = (v5419 ^ v5397)
   t21 = (v5434 * v5384)
   t22 = (v5447 ^ v5445)
   t23 = (v5449 * v5445)
   t24 = (v5460 >> 0x3c)
   t25 = (v5469 >> 0x20)
   t26 = (v5471 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
   t27 = (v5478 ^ v5456)
   t28 = (v5485 * v5445)
   t29 = (v5441 ^ v5492)
   t30 = (v5503 ^ v5496)
   t31 = (v5514 ^ v5512)
   t32 = (v5516 * v5512)
   t33 = (v5527 >> 0x3c)
   t34 = (v5536 >> 0x20)
   t35 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t36 = (v5545 ^ v5523)
   t37 = (v5552 * v5512)
   t38 = (v5559 ^ v5492)
   t39 = (v5572 ^ v5570)
   t40 = (v5574 * v5570)
   t41 = (v5585 >> 0x3c)
   t42 = (v5594 >> 0x20)
   t43 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t44 = (v5610 ^ v5563)
   t45 = (v5612 | v5505)
   t46 = (v5603 ^ v5581)
   t47 = (v5626 * v5570)
   t48 = (v5633 ^ v5492)
   t49 = (v5644 ^ v5637)
   t50 = (v5646 | v5619)
   t51 = concat(0x0, ((v5701 == 1) ? 0x1 : 0x0))
   t52 = (v5707 ^ v5705)
   t53 = (v5709 * v5705)
   t54 = (v5720 >> 0x3c)
   t55 = (v5729 >> 0x20)
   t56 = (v5731 >> (zext<64>(extract<7:0>(v5722)) & 0x3f))
   t57 = (v5738 ^ v5716)
   t58 = (v5745 * v5705)
   t59 = (v5752 ^ v5492)
   t60 = (v5774 - v5426)
   t61 = (v5792 + v5784)
   t62 = (v7169 * v7171)
   t63 = (v7173 & 0xffffffffffffff00)
   t64 = (v7191 * v7184)
   t65 = (v7193 - v7171)
   t66 = (v7222 * v7197)
   t67 = (v7284 - v7291)
   t68 = (v7301 + v7293)
   t69 = (v7322 - v7291)
   t70 = (v7349 - v7343)
   t71 = (v7367 + v7343)
   t72 = (v7347 + v7371)
   t73 = -(v7371)
   t74 = (v7465 * v7461)
   t75 = (v7489 * v7463)
   t76 = (v7495 * v7463)
   t77 = (v7491 + v7506)
   t78 = (v7481 - v7506)
   t79 = (v7502 - v7506)
   t80 = (v7510 + v7534)
   t81 = (v7526 - v7534)
   t82 = (v7566 - v7568)
   t83 = (v7568 + v7578)
   t84 = concat(extract<63:8>(v8671), 0x1)
   t85 = concat(extract<63:8>(v8671), 0x0)
   t86 = (v8823 - v8825)
   t87 = (v8825 + v8837)
   t88 = (v8837 + v7578)
   t89 = -(v8849)
   t90 = (v9136 - v8749)
   t91 = (v9171 * v9173)
   t92 = (v9187 * v9185)
   t93 = (v9189 + v9175)
   t94 = (v9181 * v9169)
   t95 = (v9205 * v9173)
   t96 = (v9209 + v9201)
   t97 = (v9207 * v9185)
   t98 = (v9229 + v9201)
   t99 = (v9193 + v9243)
  t100 = (v9233 - v9243)
  t101 = (v9296 * v9298)
  t102 = (v9310 * v9308)
  t103 = (v9312 + v9300)
  t104 = (v9304 * v9294)
  t105 = (v9328 * v9298)
  t106 = (v9330 + v9324)
  t107 = (v9334 + v8815)
  t108 = (v9298 * v9308)
  t109 = (v9350 + v9324)
  t110 = (v9316 + v9362)
  t111 = (v9354 - v9362)
  t112 = (v9576 + v5756)
  t113 = -(v9645)
  t114 = (v10152 * v10150)
  t115 = (v10158 >> 0x20)
  t116 = (v10167 >> 0x3c)
  t117 = (v10160 >> (zext<64>(extract<7:0>(v10169)) & 0x3f))
  t118 = (v10154 ^ v10176)
  t119 = (v10191 * v10150)
  t120 = (v10198 ^ v10148)
  t121 = (v10215 * v10202)
  t122 = (v10221 ^ v10217)
  t123 = (v10211 * v10202)
  t124 = (v10148 ^ v10209)
  t125 = (v10243 ^ v10239)
  t126 = (v10213 * v10202)
  t127 = (v10261 - v10257)
  t128 = extract<63:56>(v2059)
  t129 = extract<55:48>(v2059)
  t130 = extract<47:40>(v2059)
  t131 = extract<39:32>(v2059)
  t132 = extract<31:24>(v2059)
  t133 = extract<23:16>(v2059)
  t134 = extract<15:8>(v2059)
  t135 = extract<63:56>(v2050)
  t136 = extract<55:48>(v2050)
  t137 = extract<47:40>(v2050)
  t138 = extract<39:32>(v2050)
  t139 = extract<31:24>(v2050)
  t140 = extract<23:16>(v2050)
  t141 = extract<15:8>(v2050)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2051)
  t178 = extract<55:48>(v2051)
  t179 = extract<47:40>(v2051)
  t180 = extract<39:32>(v2051)
  t181 = extract<31:24>(v2051)
  t182 = extract<23:16>(v2051)
  t183 = extract<15:8>(v2051)
  t184 = extract<63:56>(v2247)
  t185 = extract<55:48>(v2247)
  t186 = extract<47:40>(v2247)
  t187 = extract<39:32>(v2247)
  t188 = extract<31:24>(v2247)
  t189 = extract<23:16>(v2247)
  t190 = extract<15:8>(v2247)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2792)
  t213 = extract<55:48>(v2792)
  t214 = extract<47:40>(v2792)
  t215 = extract<39:32>(v2792)
  t216 = extract<31:24>(v2792)
  t217 = extract<23:16>(v2792)
  t218 = extract<15:8>(v2792)
  t219 = extract<63:56>(v3365)
  t220 = extract<55:48>(v3365)
  t221 = extract<47:40>(v3365)
  t222 = extract<39:32>(v3365)
  t223 = extract<31:24>(v3365)
  t224 = extract<23:16>(v3365)
  t225 = extract<15:8>(v3365)
  t226 = extract<63:56>(v3378)
  t227 = extract<55:48>(v3378)
  t228 = extract<47:40>(v3378)
  t229 = extract<39:32>(v3378)
  t230 = extract<31:24>(v3378)
  t231 = extract<23:16>(v3378)
  t232 = extract<15:8>(v3378)
  t233 = extract<63:56>(v3391)
  t234 = extract<55:48>(v3391)
  t235 = extract<47:40>(v3391)
  t236 = extract<39:32>(v3391)
  t237 = extract<31:24>(v3391)
  t238 = extract<23:16>(v3391)
  t239 = extract<15:8>(v3391)
  t240 = extract<63:56>(v3404)
  t241 = extract<55:48>(v3404)
  t242 = extract<47:40>(v3404)
  t243 = extract<39:32>(v3404)
  t244 = extract<31:24>(v3404)
  t245 = extract<23:16>(v3404)
  t246 = extract<15:8>(v3404)
  t247 = extract<63:56>(v3417)
  t248 = extract<55:48>(v3417)
  t249 = extract<47:40>(v3417)
  t250 = extract<39:32>(v3417)
  t251 = extract<31:24>(v3417)
  t252 = extract<23:16>(v3417)
  t253 = extract<15:8>(v3417)
  t254 = extract<63:56>(v3430)
  t255 = extract<55:48>(v3430)
  t256 = extract<47:40>(v3430)
  t257 = extract<39:32>(v3430)
  t258 = extract<31:24>(v3430)
  t259 = extract<23:16>(v3430)
  t260 = extract<15:8>(v3430)
  t261 = extract<63:56>(v3456)
  t262 = extract<55:48>(v3456)
  t263 = extract<47:40>(v3456)
  t264 = extract<39:32>(v3456)
  t265 = extract<31:24>(v3456)
  t266 = extract<23:16>(v3456)
  t267 = extract<15:8>(v3456)
  t268 = extract<63:56>(v3469)
  t269 = extract<55:48>(v3469)
  t270 = extract<47:40>(v3469)
  t271 = extract<39:32>(v3469)
  t272 = extract<31:24>(v3469)
  t273 = extract<23:16>(v3469)
  t274 = extract<15:8>(v3469)
  t275 = extract<63:56>(v3495)
  t276 = extract<55:48>(v3495)
  t277 = extract<47:40>(v3495)
  t278 = extract<39:32>(v3495)
  t279 = extract<31:24>(v3495)
  t280 = extract<23:16>(v3495)
  t281 = extract<15:8>(v3495)
  t282 = extract<63:56>(v3508)
  t283 = extract<55:48>(v3508)
  t284 = extract<47:40>(v3508)
  t285 = extract<39:32>(v3508)
  t286 = extract<31:24>(v3508)
  t287 = extract<23:16>(v3508)
  t288 = extract<15:8>(v3508)
  t289 = extract<63:56>(v5756)
  t290 = extract<55:48>(v5756)
  t291 = extract<47:40>(v5756)
  t292 = extract<39:32>(v5756)
  t293 = extract<31:24>(v5756)
  t294 = extract<23:16>(v5756)
  t295 = extract<15:8>(v5756)
  t296 = extract<63:56>(v7261)
  t297 = extract<55:48>(v7261)
  t298 = extract<47:40>(v7261)
  t299 = extract<39:32>(v7261)
  t300 = extract<31:24>(v7261)
  t301 = extract<23:16>(v7261)
  t302 = extract<15:8>(v7261)
  t303 = extract<63:56>(v7578)
  t304 = extract<55:48>(v7578)
  t305 = extract<47:40>(v7578)
  t306 = extract<39:32>(v7578)
  t307 = extract<31:24>(v7578)
  t308 = extract<23:16>(v7578)
  t309 = extract<15:8>(v7578)
  t310 = extract<63:56>(v7593)
  t311 = extract<55:48>(v7593)
  t312 = extract<47:40>(v7593)
  t313 = extract<39:32>(v7593)
  t314 = extract<31:24>(v7593)
  t315 = extract<23:16>(v7593)
  t316 = extract<15:8>(v7593)
  t317 = extract<63:56>(v8671)
  t318 = extract<55:48>(v8671)
  t319 = extract<47:40>(v8671)
  t320 = extract<39:32>(v8671)
  t321 = extract<31:24>(v8671)
  t322 = extract<23:16>(v8671)
  t323 = extract<15:8>(v8671)
  t324 = extract<63:56>(v7453)
  t325 = extract<55:48>(v7453)
  t326 = extract<47:40>(v7453)
  t327 = extract<39:32>(v7453)
  t328 = extract<31:24>(v7453)
  t329 = extract<23:16>(v7453)
  t330 = extract<15:8>(v7453)
  t331 = extract<63:56>(v7558)
  t332 = extract<55:48>(v7558)
  t333 = extract<47:40>(v7558)
  t334 = extract<39:32>(v7558)
  t335 = extract<31:24>(v7558)
  t336 = extract<23:16>(v7558)
  t337 = extract<15:8>(v7558)
  t338 = extract<63:56>(v8871)
  t339 = extract<55:48>(v8871)
  t340 = extract<47:40>(v8871)
  t341 = extract<39:32>(v8871)
  t342 = extract<31:24>(v8871)
  t343 = extract<23:16>(v8871)
  t344 = extract<15:8>(v8871)
  t345 = extract<63:56>(v8924)
  t346 = extract<55:48>(v8924)
  t347 = extract<47:40>(v8924)
  t348 = extract<39:32>(v8924)
  t349 = extract<31:24>(v8924)
  t350 = extract<23:16>(v8924)
  t351 = extract<15:8>(v8924)
  t352 = extract<63:56>(v9267)
  t353 = extract<55:48>(v9267)
  t354 = extract<47:40>(v9267)
  t355 = extract<39:32>(v9267)
  t356 = extract<31:24>(v9267)
  t357 = extract<23:16>(v9267)
  t358 = extract<15:8>(v9267)
  t359 = extract<63:56>(v9386)
  t360 = extract<55:48>(v9386)
  t361 = extract<47:40>(v9386)
  t362 = extract<39:32>(v9386)
  t363 = extract<31:24>(v9386)
  t364 = extract<23:16>(v9386)
  t365 = extract<15:8>(v9386)
  t366 = extract<63:56>(v9828)
  t367 = extract<55:48>(v9828)
  t368 = extract<47:40>(v9828)
  t369 = extract<39:32>(v9828)
  t370 = extract<31:24>(v9828)
  t371 = extract<23:16>(v9828)
  t372 = extract<15:8>(v9828)
  t373 = extract<63:56>(v10080)
  t374 = extract<55:48>(v10080)
  t375 = extract<47:40>(v10080)
  t376 = extract<39:32>(v10080)
  t377 = extract<31:24>(v10080)
  t378 = extract<23:16>(v10080)
  t379 = extract<15:8>(v10080)
  t380 = extract<63:56>(v10038)
  t381 = extract<55:48>(v10038)
  t382 = extract<47:40>(v10038)
  t383 = extract<39:32>(v10038)
  t384 = extract<31:24>(v10038)
  t385 = extract<23:16>(v10038)
  t386 = extract<15:8>(v10038)
  t387 = (v10054 - v10223)
  t388 = extract<7:0>(v10250)
  t389 = (0x2 * extract<7:0>(v10250))
  t390 = (0x3 * extract<7:0>(v10250))
  t391 = (0x4 * extract<7:0>(v10250))
  t392 = (0x5 * extract<7:0>(v10250))
  t393 = (0x6 * extract<7:0>(v10250))
  t394 = (0x7 * extract<7:0>(v10250))
  t395 = (0x8 * extract<7:0>(v10250))
  t396 = (0x9 * extract<7:0>(v10250))
  t397 = (0xa * extract<7:0>(v10250))
  t398 = (0xb * extract<7:0>(v10250))
  t399 = (0xc * extract<7:0>(v10250))
  t400 = (0xd * extract<7:0>(v10250))
  t401 = (0xe * extract<7:0>(v10250))
  t402 = (0xf * extract<7:0>(v10250))
  t403 = (0x10 * extract<7:0>(v10250))
  t404 = (0x11 * extract<7:0>(v10250))
  t405 = (0x12 * extract<7:0>(v10250))
  t406 = (0x13 * extract<7:0>(v10250))
  t407 = (0x14 * extract<7:0>(v10250))
  t408 = (0x15 * extract<7:0>(v10250))
  t409 = (0x16 * extract<7:0>(v10250))
  t410 = (0x17 * extract<7:0>(v10250))
  t411 = (0x18 * extract<7:0>(v10250))
  t412 = (0x19 * extract<7:0>(v10250))
  t413 = (0x1a * extract<7:0>(v10250))
  t414 = (0x1b * extract<7:0>(v10250))
  t415 = (0x1c * extract<7:0>(v10250))
  t416 = (0x1d * extract<7:0>(v10250))
  t417 = (0x1e * extract<7:0>(v10250))
  t418 = (0x1f * extract<7:0>(v10250))
  t419 = (0x20 * extract<7:0>(v10250))
  t420 = (0x21 * extract<7:0>(v10250))
  t421 = (0x22 * extract<7:0>(v10250))
  t422 = (0x23 * extract<7:0>(v10250))
  t423 = (0x24 * extract<7:0>(v10250))
  t424 = (0x25 * extract<7:0>(v10250))
  t425 = (0x26 * extract<7:0>(v10250))
  t426 = (0x27 * extract<7:0>(v10250))
  t427 = (0x28 * extract<7:0>(v10250))
  t428 = (0x29 * extract<7:0>(v10250))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18154811e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18109a826: mov rbp, rsp
    rbp = v2770;

    // 0x18109a830: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18109a83c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18109a84b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18109a85a: sub rax, rbx
    rax = t1;

    // 0x18109a86a: add rcx, rax
    rcx = t2;

    // 0x18109a877: add rdx, rcx
    rdx = t3;

    // 0x18109a886: mov rdi, rcx
    rdi = v2857;

    // 0x18109a889: mov r9, rcx
    r9 = v2857;

    // 0x18109a88c: xor rdi, rsi
    rdi = v2859;

    // 0x18109a893: mov rcx, rdi
    rcx = v2872;

    // 0x18109a89a: mov r8, rdi
    r8 = v2872;

    // 0x18109a8a7: mov r11, r8
    r11 = v2901;

    // 0x18109a8b4: mov r8, r9
    r8 = v2863;

    // 0x18109a8b7: mov r10, r9
    r10 = v2863;

    // 0x18109a8ba: xor r8, rdi
    r8 = v2910;

    // 0x18109a8c1: mov rcx, r8
    rcx = v2923;

    // 0x18109a8c8: mov r9, r8
    r9 = v2923;

    // 0x18109a8f2: mov r14, rcx
    r14 = v2990;

    // 0x18109a906: mov r8, r10
    r8 = v2914;

    // 0x18109a910: xor r8, rsi
    r8 = v3005;

    // 0x18109a917: mov rcx, r8
    rcx = v3027;

    // 0x18109a91e: mov r9, r8
    r9 = v3027;

    // 0x18109a949: mov r15, rsi
    r15 = v3101;

    // 0x18109a955: or rcx, rdi
    rcx = v2983;

    // 0x18109a966: mov r8, r10
    r8 = v2914;

    // 0x18109a969: xor r8, rdi
    r8 = v3132;

    // 0x18109a970: mov rcx, r8
    rcx = v3143;

    // 0x18109a977: mov r9, r8
    r9 = v3143;

    // 0x18109a97e: shr r9, cl
    r9 = v3158;

    // 0x18109a99e: mov r9, rdi
    r9 = v3207;

    // 0x18109a9b2: imul rdx, rcx
    rdx = v2849;

    // 0x18109a9b6: mov r8, rcx
    r8 = v3226;

    // 0x18109a9d0: mov rdi, rsi
    rdi = v3267;

    // 0x18109a9dd: mov rsi, rcx
    rsi = v3273;

    // 0x18109a9e0: sub rsi, rdx
    rsi = t4;

    // 0x18109a9e3: add rdx, rbx
    rdx = t5;

    // 0x18109a9ea: mov r10, rdi
    r10 = v3269;

    // 0x18109a9fb: imul rdi, r8
    rdi = v3316;

    // 0x18109aa12: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18109aa1d: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x18109aa26: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18109aa2f: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18109aa3b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18109aa4a: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x18109aa59: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18109aa68: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18109aa74: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18109aa83: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18109aaa1: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18109aab0: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x18109aad0: add rdx, rax
    rdx = t6;

    // 0x18109aadd: add rax, rdx
    rax = t7;

    // 0x18109aae0: imul rax, r8
    rax = v3542;

    // 0x18109aae4: sub rcx, rax
    rcx = t8;

    // 0x18109aae7: add rax, rbx
    rax = t9;

    // 0x18109aaf2: mov r11, rbx
    r11 = v2820;

    // 0x18109aaf5: sub r11, qword ptr [rbp - 0x10]
    r11 = t10;

    // 0x18109aaf9: or r15, r14
    r15 = v2992;

    // 0x18109ab03: mov rdx, r15
    rdx = v3586;

    // 0x18109ab06: or rdx, r9
    rdx = v3209;

    // 0x18109ab09: mov r13, rdx
    r13 = v3606;

    // 0x18109ab1d: mov r10, rsi
    r10 = v3521;

    // 0x18109ab20: mov rdx, rsi
    rdx = v3521;

    // 0x18109ab26: mov rsi, rcx
    rsi = v3574;

    // 0x18109ab2f: mov rdi, r10
    rdi = v3628;

    // 0x18109ab39: sub rdi, rcx
    rdi = v3656;

    // 0x18109ab60: or r15, rdi
    r15 = v3691;

    // 0x18109ab6d: mov rdi, r15
    rdi = v3747;

    // 0x18109ab70: xor rdi, rsi
    rdi = v3754;

    // 0x18109ab77: mov rcx, rdi
    rcx = v3765;

    // 0x18109ab7e: mov rdx, rdi
    rdx = v3765;

    // 0x18109ab85: shr rdx, cl
    rdx = v3780;

    // 0x18109ab99: mov rdi, r15
    rdi = v3747;

    // 0x18109ab9c: xor rdi, rsi
    rdi = v3805;

    // 0x18109aba3: mov rcx, rdi
    rcx = v3816;

    // 0x18109abaa: mov r14, rdi
    r14 = v3816;

    // 0x18109abee: mov rsi, r15
    rsi = v3747;

    // 0x18109abf1: xor rsi, rdx
    rsi = v3909;

    // 0x18109abf8: mov rcx, rsi
    rcx = v3920;

    // 0x18109abff: mov rdi, rsi
    rdi = v3920;

    // 0x18109ac2d: mov rax, rdx
    rax = v4000;

    // 0x18109ac41: mov rsi, r15
    rsi = v3747;

    // 0x18109ac44: xor rsi, rdx
    rsi = v4015;

    // 0x18109ac4b: mov rcx, rsi
    rcx = v4026;

    // 0x18109ac52: mov rdi, rsi
    rdi = v4026;

    // 0x18109ac8b: or rax, r8
    rax = v3896;

    // 0x18109ac95: mov r12, r13
    r12 = v3613;

    // 0x18109ac98: or r12, rdx
    r12 = v4105;

    // 0x18109ac9b: or r12, rax
    r12 = v4118;

    // 0x18109aca9: mov rcx, r9
    rcx = v4156;

    // 0x18109acac: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x18109acb0: sub rcx, r8
    rcx = t11;

    // 0x18109acb3: sub rcx, r11
    rcx = v4162;

    // 0x18109acb6: mov rdi, qword ptr [rbp - 8]
    rdi = v3269;

    // 0x18109acbe: add rcx, r11
    rcx = v4152;

    // 0x18109accd: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x18109acdc: lea rax, [rcx + r8]
    rax = v4160;

    // 0x18109acf8: mov r8, qword ptr [rbp - 0x20]
    r8 = v3443;

    // 0x18109ad1e: sub rax, rcx
    rax = v4294;

    // 0x18109ad24: add r13, rcx
    r13 = v4310;

    // 0x18109ad2b: add r13, rax
    r13 = v4318;

    // 0x18109ad37: mov rdi, rsi
    rdi = v4238;

    // 0x18109ad3e: mov rax, rsi
    rax = v4238;

    // 0x18109ad51: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3628;

    // 0x18109ad58: sub rdx, rdi
    rdx = v4387;

    // 0x18109ad78: or r10, rdx
    r10 = v4404;

    // 0x18109ad85: mov rcx, r10
    rcx = v4476;

    // 0x18109ad96: mov rax, r10
    rax = v4485;

    // 0x18109ad9c: mov r8, rax
    r8 = v4496;

    // 0x18109ad9f: mov r9, rdx
    r9 = v4497;

    // 0x18109adc0: mov rax, rcx
    rax = v4507;

    // 0x18109adc6: add rdi, r9
    rdi = v4503;

    // 0x18109adc9: add rax, r8
    rax = v4501;

    // 0x18109ade2: mov rdx, rax
    rdx = v4535;

    // 0x18109adf2: mov rdi, rax
    rdi = v4535;

    // 0x18109adf5: mov rcx, rsi
    rcx = v4378;

    // 0x18109ae16: or rcx, rsi
    rcx = v4633;

    // 0x18109ae19: mov rdi, rcx
    rdi = v4676;

    // 0x18109ae4c: sub rax, rbx
    rax = v4727;

    // 0x18109ae4f: add rdx, rbx
    rdx = v4735;

    // 0x18109ae5f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x18109ae63: sub rsi, rdx
    rsi = t12;

    // 0x18109ae66: add rsi, rcx
    rsi = t13;

    // 0x18109ae6e: sub rsi, rax
    rsi = v4778;

    // 0x18109ae7b: add rcx, rsi
    rcx = t14;

    // 0x18109ae7e: add rdx, rax
    rdx = v4751;

    // 0x18109ae86: add rdx, rcx
    rdx = v4808;

    // 0x18109ae97: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2914;

    // 0x18109ae9e: xor rdx, rax
    rdx = v4839;

    // 0x18109aea5: mov rcx, rdx
    rcx = v4850;

    // 0x18109aeac: mov r8, rdx
    r8 = v4850;

    // 0x18109aec7: xor r15, rax
    r15 = v4890;

    // 0x18109aece: mov rcx, r15
    rcx = v4899;

    // 0x18109aed5: mov r10, r15
    r10 = v4899;

    // 0x18109af09: mov r15, qword ptr [rbp - 0x98]
    r15 = v3237;

    // 0x18109af10: imul rax, r15
    rax = v4976;

    // 0x18109af21: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2805;

    // 0x18109af28: mov rbx, r12
    rbx = v5000;

    // 0x18109af2b: xor rbx, r11
    rbx = v4998;

    // 0x18109af32: mov rcx, rbx
    rcx = v5011;

    // 0x18109af39: mov rdx, rbx
    rdx = v5011;

    // 0x18109af64: mov r11, r12
    r11 = v5000;

    // 0x18109af67: xor r11, r8
    r11 = v5069;

    // 0x18109af6e: mov rcx, r11
    rcx = v5080;

    // 0x18109af75: mov r10, r11
    r10 = v5080;

    // 0x18109af93: mov rbx, r12
    rbx = v5000;

    // 0x18109af96: xor rbx, r11
    rbx = v5127;

    // 0x18109af9d: mov rcx, rbx
    rcx = v5138;

    // 0x18109afa4: mov r14, rbx
    r14 = v5138;

    // 0x18109afe5: mov rbx, r12
    rbx = v5000;

    // 0x18109afe8: xor rbx, r11
    rbx = v5223;

    // 0x18109afef: mov rcx, rbx
    rcx = v5234;

    // 0x18109aff6: mov r14, rbx
    r14 = v5234;

    // 0x18109b03f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4090;

    // 0x18109b04f: imul r9, rcx
    r9 = v5050;

    // 0x18109b05d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3430;

    // 0x18109b064: mov r10, rdi
    r10 = v5386;

    // 0x18109b067: xor r10, rdx
    r10 = t15;

    // 0x18109b06a: imul r10, rdx
    r10 = t16;

    // 0x18109b06e: mov rcx, r10
    rcx = v5397;

    // 0x18109b071: shr rcx, 0x3c
    rcx = t17;

    // 0x18109b075: mov r8, r10
    r8 = v5397;

    // 0x18109b078: shr r8, 0x20
    r8 = t18;

    // 0x18109b07c: shr r8, cl
    r8 = t19;

    // 0x18109b082: xor r8, r10
    r8 = t20;

    // 0x18109b085: imul r8, rdx
    r8 = t21;

    // 0x18109b093: mov r10, rdi
    r10 = v5386;

    // 0x18109b096: xor r10, rax
    r10 = t22;

    // 0x18109b099: imul r10, rax
    r10 = t23;

    // 0x18109b09d: mov rcx, r10
    rcx = v5456;

    // 0x18109b0a0: shr rcx, 0x3c
    rcx = t24;

    // 0x18109b0a4: mov rdx, r10
    rdx = v5456;

    // 0x18109b0a7: shr rdx, 0x20
    rdx = t25;

    // 0x18109b0ab: shr rdx, cl
    rdx = t26;

    // 0x18109b0ae: xor rdx, r10
    rdx = t27;

    // 0x18109b0b1: imul rdx, rax
    rdx = t28;

    // 0x18109b0b5: xor r8, rdx
    r8 = t29;

    // 0x18109b0c2: xor rax, r8
    rax = t30;

    // 0x18109b0cf: mov r11, rdi
    r11 = v5386;

    // 0x18109b0d2: xor r11, r10
    r11 = t31;

    // 0x18109b0d5: imul r11, r10
    r11 = t32;

    // 0x18109b0d9: mov rcx, r11
    rcx = v5523;

    // 0x18109b0dc: shr rcx, 0x3c
    rcx = t33;

    // 0x18109b0e0: mov r8, r11
    r8 = v5523;

    // 0x18109b0e3: shr r8, 0x20
    r8 = t34;

    // 0x18109b0e7: shr r8, cl
    r8 = t35;

    // 0x18109b0ea: xor r8, r11
    r8 = t36;

    // 0x18109b0ed: imul r8, r10
    r8 = t37;

    // 0x18109b0f1: xor r8, rdx
    r8 = t38;

    // 0x18109b0fe: mov r11, rdi
    r11 = v5386;

    // 0x18109b101: xor r11, r10
    r11 = t39;

    // 0x18109b104: imul r11, r10
    r11 = t40;

    // 0x18109b108: mov rcx, r11
    rcx = v5581;

    // 0x18109b10b: shr rcx, 0x3c
    rcx = t41;

    // 0x18109b10f: mov rbx, r11
    rbx = v5581;

    // 0x18109b112: shr rbx, 0x20
    rbx = t42;

    // 0x18109b116: shr rbx, cl
    rbx = t43;

    // 0x18109b123: xor rcx, r8
    rcx = t44;

    // 0x18109b126: or rcx, rax
    rcx = t45;

    // 0x18109b129: xor rbx, r11
    rbx = t46;

    // 0x18109b12c: imul rbx, r10
    rbx = t47;

    // 0x18109b130: xor rbx, rdx
    rbx = t48;

    // 0x18109b13d: xor r8, rbx
    r8 = t49;

    // 0x18109b140: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x18109b144: mov r13, qword ptr [rbp - 8]
    r13 = v3269;

    // 0x18109b163: or r8, rcx
    r8 = t50;

    // 0x18109b166: sete r15b
    r15 = t51;

    // 0x18109b174: mov r10, rdi
    r10 = v5386;

    // 0x18109b177: xor r10, r8
    r10 = t52;

    // 0x18109b17a: imul r10, r8
    r10 = t53;

    // 0x18109b17e: mov rcx, r10
    rcx = v5716;

    // 0x18109b181: shr rcx, 0x3c
    rcx = t54;

    // 0x18109b185: mov rax, r10
    rax = v5716;

    // 0x18109b188: shr rax, 0x20
    rax = t55;

    // 0x18109b18c: shr rax, cl
    rax = t56;

    // 0x18109b18f: xor rax, r10
    rax = t57;

    // 0x18109b192: imul rax, r8
    rax = t58;

    // 0x18109b196: xor rax, rdx
    rax = t59;

    // 0x18109b1a0: mov rcx, rax
    rcx = v5756;

    // 0x18109b1a3: sub rcx, r9
    rcx = t60;

    // 0x18109b1a6: sub rcx, r11
    rcx = v5776;

    // 0x18109b1b3: add rsi, rcx
    rsi = t61;

    // 0x18109b1c0: mov rax, qword ptr [rbp - 0xb0]
    rax = v2914;

    // 0x18109b1c7: mov r10, rax
    r10 = v5804;

    // 0x18109b1ca: xor r10, r8
    r10 = v5802;

    // 0x18109b1d1: mov rcx, r10
    rcx = v5815;

    // 0x18109b1d8: mov rdx, r10
    rdx = v5815;

    // 0x18109b1df: shr rdx, cl
    rdx = v5830;

    // 0x18109b1ef: mov r14, rax
    r14 = v5804;

    // 0x18109b1f2: xor r14, rbx
    r14 = v5851;

    // 0x18109b1f9: mov rcx, r14
    rcx = v5862;

    // 0x18109b200: mov r10, r14
    r10 = v5862;

    // 0x18109b222: mov rbx, rax
    rbx = v5804;

    // 0x18109b225: xor rbx, r8
    rbx = v5913;

    // 0x18109b22c: mov rcx, rbx
    rcx = v5924;

    // 0x18109b233: mov r14, rbx
    r14 = v5924;

    // 0x18109b261: mov rdi, r13
    rdi = v5655;

    // 0x18109b26f: or r8, rcx
    r8 = v5955;

    // 0x18109b27f: mov r15, rax
    r15 = v5804;

    // 0x18109b282: mov r10, rax
    r10 = v5804;

    // 0x18109b285: xor r10, r8
    r10 = v6022;

    // 0x18109b28c: mov rcx, r10
    rcx = v6035;

    // 0x18109b293: mov r14, r10
    r14 = v6035;

    // 0x18109b2ca: mov r10, r15
    r10 = v6024;

    // 0x18109b2cd: xor r10, r8
    r10 = v6110;

    // 0x18109b2d4: mov rcx, r10
    rcx = v6121;

    // 0x18109b2db: mov r14, r10
    r14 = v6121;

    // 0x18109b2f9: mov rcx, r14
    rcx = v6179;

    // 0x18109b2ff: sub rcx, r11
    rcx = v6199;

    // 0x18109b306: sub rcx, rsi
    rcx = v6207;

    // 0x18109b322: lea rcx, [rax + r9]
    rcx = v5426;

    // 0x18109b326: add rcx, r8
    rcx = v6261;

    // 0x18109b340: mov rdx, r12
    rdx = v5000;

    // 0x18109b343: mov r15, r12
    r15 = v5000;

    // 0x18109b346: xor r15, r14
    r15 = v6281;

    // 0x18109b34d: mov rcx, r15
    rcx = v6294;

    // 0x18109b354: mov rbx, r15
    rbx = v6294;

    // 0x18109b35b: shr rbx, cl
    rbx = v6309;

    // 0x18109b368: mov rax, rdx
    rax = v6283;

    // 0x18109b36b: xor rax, r12
    rax = v6323;

    // 0x18109b372: mov rcx, rax
    rcx = v6334;

    // 0x18109b379: mov r13, rax
    r13 = v6334;

    // 0x18109b3ab: mov r15, rdx
    r15 = v6283;

    // 0x18109b3ae: xor r15, rax
    r15 = v6401;

    // 0x18109b3b5: mov rcx, r15
    rcx = v6412;

    // 0x18109b3bc: mov r12, r15
    r12 = v6412;

    // 0x18109b3dd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x18109b3e1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4211;

    // 0x18109b3ef: mov r13, rcx
    r13 = v6479;

    // 0x18109b406: mov r15, rdx
    r15 = v6283;

    // 0x18109b409: xor r15, rax
    r15 = v6503;

    // 0x18109b410: mov rcx, r15
    rcx = v6514;

    // 0x18109b417: mov r12, r15
    r12 = v6514;

    // 0x18109b444: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4820;

    // 0x18109b45a: xor rdx, rsi
    rdx = v6586;

    // 0x18109b461: mov rcx, rdx
    rcx = v6595;

    // 0x18109b468: mov r15, rdx
    r15 = v6595;

    // 0x18109b489: sub r15, r11
    r15 = v6662;

    // 0x18109b48c: sub r15, qword ptr [rbp - 0x40]
    r15 = v6670;

    // 0x18109b490: sub r15, r8
    r15 = v6678;

    // 0x18109b493: sub r15, r10
    r15 = v6686;

    // 0x18109b4aa: add r9, qword ptr [rbp - 8]
    r9 = v6712;

    // 0x18109b4ae: add r9, r8
    r9 = v6720;

    // 0x18109b4b1: add r9, r10
    r9 = v6728;

    // 0x18109b4c5: mov rsi, rdi
    rsi = v6626;

    // 0x18109b4c8: add rax, rcx
    rax = v6746;

    // 0x18109b4d9: mov r10, qword ptr [rbp - 0x48]
    r10 = v4238;

    // 0x18109b4dd: mov rcx, r10
    rcx = v6781;

    // 0x18109b4e3: mov rdx, r12
    rdx = v6582;

    // 0x18109b4ec: mov rdi, r10
    rdi = v6781;

    // 0x18109b4ef: sub rdi, r12
    rdi = v6809;

    // 0x18109b4f9: mov rax, r12
    rax = v6582;

    // 0x18109b516: or r10, rdi
    r10 = v6819;

    // 0x18109b523: mov rdx, r10
    rdx = v6889;

    // 0x18109b526: xor rdx, rax
    rdx = v6896;

    // 0x18109b52d: mov rcx, rdx
    rcx = v6907;

    // 0x18109b534: mov rdi, rdx
    rdi = v6907;

    // 0x18109b54f: mov r8, r10
    r8 = v6889;

    // 0x18109b552: xor r8, rdx
    r8 = v6947;

    // 0x18109b559: mov rcx, r8
    rcx = v6958;

    // 0x18109b560: mov rax, r8
    rax = v6958;

    // 0x18109b58b: mov r8, r10
    r8 = v6889;

    // 0x18109b58e: xor r8, rdi
    r8 = v7014;

    // 0x18109b595: mov rcx, r8
    rcx = v7025;

    // 0x18109b59c: mov r9, r8
    r9 = v7025;

    // 0x18109b5c7: xor r10, r8
    r10 = v7081;

    // 0x18109b5ce: mov rcx, r10
    rcx = v7090;

    // 0x18109b5d5: mov r9, r10
    r9 = v7090;

    // 0x18109b5df: or rdi, rdx
    rdi = v7007;

    // 0x18109b5fb: or rax, rdi
    rax = v7119;

    // 0x18109b60b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3365;

    // 0x18109b60f: imul rax, rdx
    rax = t62;

    // 0x18109b613: and rax, 0xffffffffffffff00
    rax = t63;

    // 0x18109b619: or rcx, rax
    rcx = v7177;

    // 0x18109b626: imul rax, rcx
    rax = t64;

    // 0x18109b62a: mov rcx, rdx
    rcx = v7171;

    // 0x18109b62d: sub rax, rdx
    rax = t65;

    // 0x18109b645: imul rdx, rcx
    rdx = t66;

    // 0x18109b649: add rcx, rax
    rcx = v7197;

    // 0x18109b64c: sub rdx, rax
    rdx = v7224;

    // 0x18109b64f: mov r8, rsi
    r8 = v6758;

    // 0x18109b65a: add rdx, rcx
    rdx = v7228;

    // 0x18109b66b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x18109b672: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3378;

    // 0x18109b676: sub rax, rdx
    rax = t67;

    // 0x18109b683: add rcx, rax
    rcx = t68;

    // 0x18109b6a4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3237;

    // 0x18109b6ab: imul rcx, rsi
    rcx = v7303;

    // 0x18109b6af: mov rax, rdx
    rax = v7291;

    // 0x18109b6b2: sub r15, rdx
    r15 = t69;

    // 0x18109b6b5: sub r15, rcx
    r15 = t70;

    // 0x18109b6b8: mov r9, qword ptr [rbp - 0x28]
    r9 = v5362;

    // 0x18109b6bc: imul r15, r9
    r15 = v7357;

    // 0x18109b6c0: add r15, rcx
    r15 = t71;

    // 0x18109b6c3: add rax, r15
    rax = t72;

    // 0x18109b6c6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5657;

    // 0x18109b6ca: or rcx, r13
    rcx = v6485;

    // 0x18109b6cd: or rcx, qword ptr [rbp - 0x20]
    rcx = v5991;

    // 0x18109b6d5: or rcx, r8
    rcx = v7244;

    // 0x18109b6d8: or rcx, qword ptr [rbp - 0x30]
    rcx = v6150;

    // 0x18109b6dc: neg r15
    r15 = t73;

    // 0x18109b6e3: mov r10, rcx
    r10 = v7421;

    // 0x18109b6ea: add r15, rax
    r15 = v7379;

    // 0x18109b6f7: mov r8, qword ptr [rbp - 0x88]
    r8 = v3391;

    // 0x18109b6fe: mov rax, r8
    rax = v7463;

    // 0x18109b701: imul rax, r11
    rax = t74;

    // 0x18109b705: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3628;

    // 0x18109b70c: add rcx, rax
    rcx = v7467;

    // 0x18109b70f: add rax, r12
    rax = v7467;

    // 0x18109b71c: imul rdx, r8
    rdx = t75;

    // 0x18109b723: imul r11, r8
    r11 = t76;

    // 0x18109b727: imul rcx, rsi
    rcx = v7473;

    // 0x18109b72b: add rdx, rcx
    rdx = t77;

    // 0x18109b72e: sub rax, rcx
    rax = t78;

    // 0x18109b731: sub r11, rcx
    r11 = t79;

    // 0x18109b734: imul rax, r9
    rax = v7518;

    // 0x18109b738: add rdx, rax
    rdx = t80;

    // 0x18109b73b: sub r11, rax
    r11 = t81;

    // 0x18109b742: add r11, rdx
    r11 = v7538;

    // 0x18109b745: mov rax, qword ptr [rbp - 0xb8]
    rax = v3482;

    // 0x18109b74c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3404;

    // 0x18109b753: sub rax, rcx
    rax = t82;

    // 0x18109b756: imul rax, rsi
    rax = v7570;

    // 0x18109b761: add rcx, rax
    rcx = t83;

    // 0x18109b76b: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4554;

    // 0x18109b772: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4535;

    // 0x18109b77e: mov rax, r14
    rax = v7616;

    // 0x18109b792: mov rcx, r13
    rcx = v7634;

    // 0x18109b798: mov r8, rdx
    r8 = v7614;

    // 0x18109b79b: mov rsi, rdx
    rsi = v7614;

    // 0x18109b7a2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4591;

    // 0x18109b7b3: mov r9, r8
    r9 = v7649;

    // 0x18109b7cf: mov r12, r8
    r12 = v7718;

    // 0x18109b7d6: or r12, rcx
    r12 = v7638;

    // 0x18109b7d9: mov rcx, r12
    rcx = v7735;

    // 0x18109b7ee: and rcx, r10
    rcx = v7625;

    // 0x18109b7fa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4650;

    // 0x18109b823: mov rcx, rdi
    rcx = v7282;

    // 0x18109b839: mov rax, rsi
    rax = v7890;

    // 0x18109b83c: xor rax, r10
    rax = v7897;

    // 0x18109b843: mov rcx, rax
    rcx = v7908;

    // 0x18109b84a: mov rdi, rax
    rdi = v7908;

    // 0x18109b861: mov rdx, rsi
    rdx = v7890;

    // 0x18109b864: xor rdx, r9
    rdx = v7944;

    // 0x18109b86b: mov rcx, rdx
    rcx = v7955;

    // 0x18109b872: mov rax, rdx
    rax = v7955;

    // 0x18109b894: mov r9, rsi
    r9 = v7890;

    // 0x18109b897: xor r9, rdx
    r9 = v8006;

    // 0x18109b89e: mov rcx, r9
    rcx = v8017;

    // 0x18109b8a5: mov r10, r9
    r10 = v8017;

    // 0x18109b8e0: xor rsi, rdx
    rsi = v8089;

    // 0x18109b8e7: mov rcx, rsi
    rcx = v8098;

    // 0x18109b8ee: mov r9, rsi
    r9 = v8098;

    // 0x18109b939: add r13, rax
    r13 = v8199;

    // 0x18109b94c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7658;

    // 0x18109b961: sub rax, r14
    rax = v8236;

    // 0x18109b97c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4554;

    // 0x18109b983: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4535;

    // 0x18109b9c3: mov r9, r12
    r9 = v7735;

    // 0x18109b9c6: xor r9, rdi
    r9 = v8385;

    // 0x18109b9cd: mov rcx, r9
    rcx = v8396;

    // 0x18109b9d4: mov rax, r9
    rax = v8396;

    // 0x18109b9f2: mov r9, r12
    r9 = v7735;

    // 0x18109b9f5: xor r9, rdi
    r9 = v8443;

    // 0x18109b9fc: mov rcx, r9
    rcx = v8454;

    // 0x18109ba03: mov r10, r9
    r10 = v8454;

    // 0x18109ba0a: shr r10, cl
    r10 = v8469;

    // 0x18109ba2e: mov r10, r12
    r10 = v7735;

    // 0x18109ba31: xor r10, rdi
    r10 = v8510;

    // 0x18109ba38: mov rcx, r10
    rcx = v8521;

    // 0x18109ba3f: mov rbx, r10
    rbx = v8521;

    // 0x18109ba6a: xor r12, rdi
    r12 = v8577;

    // 0x18109ba71: mov rcx, r12
    rcx = v8586;

    // 0x18109ba78: mov rbx, r12
    rbx = v8586;

    // 0x18109ba9f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2673;

    // 0x18109baa6: mov rax, qword ptr [rbp - 8]
    rax = v6760;

    // 0x18109baad: mov rax, qword ptr [rbp - 0x48]
    rax = v7261;

    // 0x18109bac0: setne al
    rax = t84;

    // 0x18109bac3: and al, sil
    rax = t85;

    // 0x18109bac6: mov rcx, r13
    rcx = v8294;

    // 0x18109bad5: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4676;

    // 0x18109badc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7322;

    // 0x18109bae3: sub rdx, r8
    rdx = v8753;

    // 0x18109baea: add rdx, r8
    rdx = v8195;

    // 0x18109baed: add rdx, r12
    rdx = v8749;

    // 0x18109bb16: add r13, rcx
    r13 = v8811;

    // 0x18109bb19: mov rcx, r13
    rcx = v8815;

    // 0x18109bb1c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7593;

    // 0x18109bb23: sub rcx, rdx
    rcx = t86;

    // 0x18109bb26: mov r8, qword ptr [rbp - 0x28]
    r8 = v5362;

    // 0x18109bb2a: imul rcx, r8
    rcx = v8827;

    // 0x18109bb2e: add rdx, rcx
    rdx = t87;

    // 0x18109bb31: add rcx, qword ptr [rbp - 0xb8]
    rcx = t88;

    // 0x18109bb38: neg rcx
    rcx = t89;

    // 0x18109bb3b: mov rax, qword ptr [rbp - 0x40]
    rax = v7421;

    // 0x18109bb43: add rcx, rdx
    rcx = v8841;

    // 0x18109bb4d: mov rcx, rax
    rcx = v8865;

    // 0x18109bb50: mov r10, qword ptr [rbp - 0x98]
    r10 = v3237;

    // 0x18109bb57: or rcx, r10
    rcx = v8892;

    // 0x18109bb67: imul rdx, rcx
    rdx = v8908;

    // 0x18109bb78: imul rcx, qword ptr [rbp - 0x150]
    rcx = v3417;

    // 0x18109bb87: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3628;

    // 0x18109bb8e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3430;

    // 0x18109bb95: sub r15, rdi
    r15 = v8941;

    // 0x18109bba5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5210;

    // 0x18109bbab: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3207;

    // 0x18109bbb2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3586;

    // 0x18109bbbd: mov r14, rdx
    r14 = v8970;

    // 0x18109bbc0: mov r8, qword ptr [rbp - 0x128]
    r8 = v3896;

    // 0x18109bbca: mov rdx, rcx
    rdx = v8999;

    // 0x18109bbcd: mov r11, qword ptr [rbp - 0x130]
    r11 = v4000;

    // 0x18109bbd7: mov r9, qword ptr [rbp - 0x120]
    r9 = v4105;

    // 0x18109bbe3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3606;

    // 0x18109bbec: or rdx, rax
    rdx = v8865;

    // 0x18109bbf3: add rdx, rdi
    rdx = v8939;

    // 0x18109bbfd: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2990;

    // 0x18109bc04: or rcx, r14
    rcx = v8995;

    // 0x18109bc07: or rcx, qword ptr [rbp - 0x78]
    rcx = v7396;

    // 0x18109bc0b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3101;

    // 0x18109bc12: or rdx, rsi
    rdx = v8977;

    // 0x18109bc15: or rdx, qword ptr [rbp - 0x18]
    rdx = v6758;

    // 0x18109bc19: mov r14, qword ptr [rbp - 0x30]
    r14 = v6150;

    // 0x18109bc1d: or rdx, r14
    rdx = v9099;

    // 0x18109bc20: or rdx, rcx
    rdx = v9076;

    // 0x18109bc23: or rdx, r8
    rdx = v8997;

    // 0x18109bc26: or r11, r9
    r11 = v9012;

    // 0x18109bc29: or r11, rdx
    r11 = v9115;

    // 0x18109bc2c: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3456;

    // 0x18109bc33: sub rcx, r12
    rcx = t90;

    // 0x18109bc3a: add rcx, r12
    rcx = v8749;

    // 0x18109bc52: mov r9, qword ptr [rbp - 0x170]
    r9 = v3469;

    // 0x18109bc59: imul rsi, r9
    rsi = t91;

    // 0x18109bc5d: mov rdi, r10
    rdi = v8892;

    // 0x18109bc60: imul rdi, r9
    rdi = v9173;

    // 0x18109bc6e: mov rcx, rdi
    rcx = v9181;

    // 0x18109bc71: imul rcx, r8
    rcx = t92;

    // 0x18109bc75: add rcx, rsi
    rcx = t93;

    // 0x18109bc78: imul rdi, rdx
    rdi = t94;

    // 0x18109bc80: mov rsi, r9
    rsi = v9173;

    // 0x18109bc83: imul rdx, r9
    rdx = t95;

    // 0x18109bc87: add rdx, rdi
    rdx = t96;

    // 0x18109bc8a: add rdx, qword ptr [rbp - 0x118]
    rdx = v9213;

    // 0x18109bc91: imul rsi, r8
    rsi = t97;

    // 0x18109bc95: add rsi, rdi
    rsi = t98;

    // 0x18109bc98: mov r12, qword ptr [rbp - 0x28]
    r12 = v5362;

    // 0x18109bc9c: imul rdx, r12
    rdx = v9221;

    // 0x18109bca0: add rcx, rdx
    rcx = t99;

    // 0x18109bca3: sub rsi, rdx
    rsi = t100;

    // 0x18109bcaa: add rsi, rcx
    rsi = v9247;

    // 0x18109bcbe: imul rdx, r10
    rdx = v9286;

    // 0x18109bcc2: mov rcx, r10
    rcx = v8892;

    // 0x18109bcd3: mov r10, qword ptr [rbp - 0x178]
    r10 = v3495;

    // 0x18109bcda: imul rdi, r10
    rdi = t101;

    // 0x18109bcde: imul rcx, r10
    rcx = v9298;

    // 0x18109bcec: mov r9, rcx
    r9 = v9304;

    // 0x18109bcef: imul r9, r8
    r9 = t102;

    // 0x18109bcf3: add r9, rdi
    r9 = t103;

    // 0x18109bcf6: imul rcx, rsi
    rcx = t104;

    // 0x18109bcfe: imul rsi, r10
    rsi = t105;

    // 0x18109bd02: add rsi, rcx
    rsi = t106;

    // 0x18109bd05: add rsi, r13
    rsi = t107;

    // 0x18109bd08: imul r10, r8
    r10 = t108;

    // 0x18109bd0c: add r10, rcx
    r10 = t109;

    // 0x18109bd0f: imul rsi, r12
    rsi = v9342;

    // 0x18109bd13: add r9, rsi
    r9 = t110;

    // 0x18109bd16: sub r10, rsi
    r10 = t111;

    // 0x18109bd1d: add r10, r9
    r10 = v9366;

    // 0x18109bd27: mov rax, qword ptr [rbp - 0xd8]
    rax = v2805;

    // 0x18109bd2e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4535;

    // 0x18109bd35: sub rax, rcx
    rax = v9405;

    // 0x18109bd3c: add rax, rcx
    rax = v9407;

    // 0x18109bd50: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2914;

    // 0x18109bd57: mov rsi, r8
    rsi = v9442;

    // 0x18109bd5a: xor rsi, rax
    rsi = v9440;

    // 0x18109bd61: mov rcx, rsi
    rcx = v9453;

    // 0x18109bd68: mov rdi, rsi
    rdi = v9453;

    // 0x18109bd83: mov rsi, r8
    rsi = v9442;

    // 0x18109bd86: xor rsi, rax
    rsi = v9493;

    // 0x18109bd8d: mov rcx, rsi
    rcx = v9504;

    // 0x18109bd90: mov r8, rsi
    r8 = v9504;

    // 0x18109bdcd: mov r15, qword ptr [rbp - 0x10]
    r15 = v5657;

    // 0x18109bddf: add rsi, rdi
    rsi = v9574;

    // 0x18109bde2: add rsi, qword ptr [rbp - 0x90]
    rsi = t112;

    // 0x18109bdf6: imul rax, r12
    rax = v9594;

    // 0x18109bdfa: mov r8, qword ptr [rbp - 0x20]
    r8 = v5991;

    // 0x18109be02: or r8, r15
    r8 = v9568;

    // 0x18109be05: mov r12, r15
    r12 = v9568;

    // 0x18109be1c: mov r11, r8
    r11 = v9612;

    // 0x18109be1f: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3508;

    // 0x18109be46: add r8, rbx
    r8 = v9645;

    // 0x18109be49: mov r11, r10
    r11 = v9659;

    // 0x18109be4c: sub r11, rbx
    r11 = t113;

    // 0x18109be5c: add rbx, r11
    rbx = v9673;

    // 0x18109be6d: sub rdi, rsi
    rdi = v9570;

    // 0x18109be70: add r9, rdi
    r9 = v9701;

    // 0x18109be73: mov r13, r14
    r13 = v9099;

    // 0x18109be7a: mov r11, rdi
    r11 = v9709;

    // 0x18109be7d: sub r11, r9
    r11 = v9731;

    // 0x18109be8a: add r14, r11
    r14 = v9741;

    // 0x18109be8d: add rdi, qword ptr [rbp - 0x60]
    rdi = v6644;

    // 0x18109be91: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6485;

    // 0x18109be9c: sub rdi, r9
    rdi = v9751;

    // 0x18109be9f: sub rdi, r14
    rdi = v9765;

    // 0x18109beaf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6758;

    // 0x18109beb7: or rdi, rcx
    rdi = v9759;

    // 0x18109bebe: add r8, rbx
    r8 = v9663;

    // 0x18109bec1: sub r10, rbx
    r10 = v9659;

    // 0x18109bec8: add r10, r8
    r10 = v9808;

    // 0x18109becb: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x18109bee7: add r8, qword ptr [rbp - 0xf8]
    r8 = v3352;

    // 0x18109beee: add r8, rsi
    r8 = v9855;

    // 0x18109bef1: add r8, r9
    r8 = v9863;

    // 0x18109bef4: add r8, r14
    r8 = v9871;

    // 0x18109bf04: add rsi, r11
    rsi = v9889;

    // 0x18109bf0e: mov r12, rcx
    r12 = v9836;

    // 0x18109bf11: sub rdx, r15
    rdx = v9621;

    // 0x18109bf25: sub rdx, rsi
    rdx = v9918;

    // 0x18109bf40: add rax, r15
    rax = v9962;

    // 0x18109bf43: add rax, rsi
    rax = v9970;

    // 0x18109bf46: add rax, r8
    rax = v9978;

    // 0x18109bf61: pop rbp
    rbp = v2057;

    // 0x180391db1: mov rsp, r12
    rsp = v9916;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8671;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7453;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7558;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8871;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8924;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9048;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9150;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9267;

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
    r13 = v9386;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9421;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9828;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180005711: mov rax, rcx
    rax = v10052;

    // 0x18000571e: mov rsi, rcx
    rsi = v10052;

    // 0x180005721: imul rsi, r8
    rsi = t114;

    // 0x180005725: mov r9, rsi
    r9 = v10154;

    // 0x180005728: shr r9, 0x20
    r9 = t115;

    // 0x18000572c: mov rcx, rsi
    rcx = v10154;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t116;

    // 0x180005733: shr r9, cl
    r9 = t117;

    // 0x18000573f: xor rsi, r9
    rsi = t118;

    // 0x180005742: imul rsi, r8
    rsi = t119;

    // 0x180005746: xor rsi, rax
    rsi = t120;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = t121;

    // 0x18000577f: xor r11, r10
    r11 = t122;

    // 0x1800057f6: imul r8, rsi
    r8 = t123;

    // 0x1800057fa: xor rax, r9
    rax = t124;

    // 0x1800057fd: xor rax, r8
    rax = t125;

    // 0x180005800: imul rcx, rsi
    rcx = t126;

    // 0x18000580b: sub r8, rcx
    r8 = t127;

    // 0x18000580e: mov rcx, rax
    rcx = v10250;

    // 0x180005815: pop rdi
    rdi = v10038;

    // 0x180005816: pop rsi
    rsi = v10080;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t128;
    *(uint8_t*)0x7fff001fee4e = t129;
    *(uint8_t*)0x7fff001fee4d = t130;
    *(uint8_t*)0x7fff001fee4c = t131;
    *(uint8_t*)0x7fff001fee4b = t132;
    *(uint8_t*)0x7fff001fee4a = t133;
    *(uint8_t*)0x7fff001fee49 = t134;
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
    *(uint8_t*)0x7fff001fee7f = t135;
    *(uint8_t*)0x7fff001fee7e = t136;
    *(uint8_t*)0x7fff001fee7d = t137;
    *(uint8_t*)0x7fff001fee7c = t138;
    *(uint8_t*)0x7fff001fee7b = t139;
    *(uint8_t*)0x7fff001fee7a = t140;
    *(uint8_t*)0x7fff001fee79 = t141;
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
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001feebf = t149;
    *(uint8_t*)0x7fff001feebe = t150;
    *(uint8_t*)0x7fff001feebd = t151;
    *(uint8_t*)0x7fff001feebc = t152;
    *(uint8_t*)0x7fff001feebb = t153;
    *(uint8_t*)0x7fff001feeba = t154;
    *(uint8_t*)0x7fff001feeb9 = t155;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t156;
    *(uint8_t*)0x7fff001feec6 = t157;
    *(uint8_t*)0x7fff001feec5 = t158;
    *(uint8_t*)0x7fff001feec4 = t159;
    *(uint8_t*)0x7fff001feec3 = t160;
    *(uint8_t*)0x7fff001feec2 = t161;
    *(uint8_t*)0x7fff001feec1 = t162;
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
    *(uint8_t*)0x7fff001feee7 = t163;
    *(uint8_t*)0x7fff001feee6 = t164;
    *(uint8_t*)0x7fff001feee5 = t165;
    *(uint8_t*)0x7fff001feee4 = t166;
    *(uint8_t*)0x7fff001feee3 = t167;
    *(uint8_t*)0x7fff001feee2 = t168;
    *(uint8_t*)0x7fff001feee1 = t169;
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
    *(uint8_t*)0x7fff001feeff = t170;
    *(uint8_t*)0x7fff001feefe = t171;
    *(uint8_t*)0x7fff001feefd = t172;
    *(uint8_t*)0x7fff001feefc = t173;
    *(uint8_t*)0x7fff001feefb = t174;
    *(uint8_t*)0x7fff001feefa = t175;
    *(uint8_t*)0x7fff001feef9 = t176;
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
    *(uint8_t*)0x7fff001fef0f = t177;
    *(uint8_t*)0x7fff001fef0e = t178;
    *(uint8_t*)0x7fff001fef0d = t179;
    *(uint8_t*)0x7fff001fef0c = t180;
    *(uint8_t*)0x7fff001fef0b = t181;
    *(uint8_t*)0x7fff001fef0a = t182;
    *(uint8_t*)0x7fff001fef09 = t183;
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
    *(uint8_t*)0x7fff001fef37 = t184;
    *(uint8_t*)0x7fff001fef36 = t185;
    *(uint8_t*)0x7fff001fef35 = t186;
    *(uint8_t*)0x7fff001fef34 = t187;
    *(uint8_t*)0x7fff001fef33 = t188;
    *(uint8_t*)0x7fff001fef32 = t189;
    *(uint8_t*)0x7fff001fef31 = t190;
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
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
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
    *(uint8_t*)0x7fff001fef7f = t198;
    *(uint8_t*)0x7fff001fef7e = t199;
    *(uint8_t*)0x7fff001fef7d = t200;
    *(uint8_t*)0x7fff001fef7c = t201;
    *(uint8_t*)0x7fff001fef7b = t202;
    *(uint8_t*)0x7fff001fef7a = t203;
    *(uint8_t*)0x7fff001fef79 = t204;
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
    *(uint8_t*)0x7fff001fefbf = t205;
    *(uint8_t*)0x7fff001fefbe = t206;
    *(uint8_t*)0x7fff001fefbd = t207;
    *(uint8_t*)0x7fff001fefbc = t208;
    *(uint8_t*)0x7fff001fefbb = t209;
    *(uint8_t*)0x7fff001fefba = t210;
    *(uint8_t*)0x7fff001fefb9 = t211;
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

    // 0x1803ddf30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18154812f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181548140: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18109a825: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18109a838: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x18109a844: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x18109a8f5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2990;

    // 0x18109a909: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2914;

    // 0x18109a932: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2952;

    // 0x18109a94c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3101;

    // 0x18109a997: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109a9a1: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3207;

    // 0x18109a9c5: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x37;
    *(uint8_t*)0x7fff001fedfe = 0xa4;
    *(uint8_t*)0x7fff001fedfd = 0x7b;
    *(uint8_t*)0x7fff001fedfc = 0x59;
    *(uint8_t*)0x7fff001fedfb = 0xeb;
    *(uint8_t*)0x7fff001fedfa = 0xcc;
    *(uint8_t*)0x7fff001fedf9 = 0x28;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x18109a9c9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf953568ebff75430;

    // 0x18109a9ed: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3269;

    // 0x18109a9ff: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3237;

    // 0x18109aa0b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x4d;
    *(uint8_t*)0x7fff001fecae = 0xc6;
    *(uint8_t*)0x7fff001fecad = 0x43;
    *(uint8_t*)0x7fff001fecac = 0x9c;
    *(uint8_t*)0x7fff001fecab = 0xc2;
    *(uint8_t*)0x7fff001fecaa = 0xcb;
    *(uint8_t*)0x7fff001feca9 = 0x37;
    *(uint64_t*)0x7fff001feca8 = v3333;

    // 0x18109aa16: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x24;
    *(uint8_t*)0x7fff001fed3e = 0xd9;
    *(uint8_t*)0x7fff001fed3d = 0x67;
    *(uint8_t*)0x7fff001fed3c = 0xe1;
    *(uint8_t*)0x7fff001fed3b = 0x92;
    *(uint8_t*)0x7fff001fed3a = 0x23;
    *(uint8_t*)0x7fff001fed39 = 0x17;
    *(uint64_t*)0x7fff001fed38 = v3352;

    // 0x18109aa22: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t219;
    *(uint8_t*)0x7fff001fedce = t220;
    *(uint8_t*)0x7fff001fedcd = t221;
    *(uint8_t*)0x7fff001fedcc = t222;
    *(uint8_t*)0x7fff001fedcb = t223;
    *(uint8_t*)0x7fff001fedca = t224;
    *(uint8_t*)0x7fff001fedc9 = t225;
    *(uint64_t*)0x7fff001fedc8 = v3365;

    // 0x18109aa2b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t226;
    *(uint8_t*)0x7fff001fedbe = t227;
    *(uint8_t*)0x7fff001fedbd = t228;
    *(uint8_t*)0x7fff001fedbc = t229;
    *(uint8_t*)0x7fff001fedbb = t230;
    *(uint8_t*)0x7fff001fedba = t231;
    *(uint8_t*)0x7fff001fedb9 = t232;
    *(uint64_t*)0x7fff001fedb8 = v3378;

    // 0x18109aa34: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t233;
    *(uint8_t*)0x7fff001fedae = t234;
    *(uint8_t*)0x7fff001fedad = t235;
    *(uint8_t*)0x7fff001fedac = t236;
    *(uint8_t*)0x7fff001fedab = t237;
    *(uint8_t*)0x7fff001fedaa = t238;
    *(uint8_t*)0x7fff001feda9 = t239;
    *(uint64_t*)0x7fff001feda8 = v3391;

    // 0x18109aa43: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t240;
    *(uint8_t*)0x7fff001fed76 = t241;
    *(uint8_t*)0x7fff001fed75 = t242;
    *(uint8_t*)0x7fff001fed74 = t243;
    *(uint8_t*)0x7fff001fed73 = t244;
    *(uint8_t*)0x7fff001fed72 = t245;
    *(uint8_t*)0x7fff001fed71 = t246;
    *(uint64_t*)0x7fff001fed70 = v3404;

    // 0x18109aa52: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t247;
    *(uint8_t*)0x7fff001fece6 = t248;
    *(uint8_t*)0x7fff001fece5 = t249;
    *(uint8_t*)0x7fff001fece4 = t250;
    *(uint8_t*)0x7fff001fece3 = t251;
    *(uint8_t*)0x7fff001fece2 = t252;
    *(uint8_t*)0x7fff001fece1 = t253;
    *(uint64_t*)0x7fff001fece0 = v3417;

    // 0x18109aa61: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t254;
    *(uint8_t*)0x7fff001fed66 = t255;
    *(uint8_t*)0x7fff001fed65 = t256;
    *(uint8_t*)0x7fff001fed64 = t257;
    *(uint8_t*)0x7fff001fed63 = t258;
    *(uint8_t*)0x7fff001fed62 = t259;
    *(uint8_t*)0x7fff001fed61 = t260;
    *(uint64_t*)0x7fff001fed60 = v3430;

    // 0x18109aa70: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3443;

    // 0x18109aa7c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t261;
    *(uint8_t*)0x7fff001fecce = t262;
    *(uint8_t*)0x7fff001feccd = t263;
    *(uint8_t*)0x7fff001feccc = t264;
    *(uint8_t*)0x7fff001feccb = t265;
    *(uint8_t*)0x7fff001fecca = t266;
    *(uint8_t*)0x7fff001fecc9 = t267;
    *(uint64_t*)0x7fff001fecc8 = v3456;

    // 0x18109aa8b: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t268;
    *(uint8_t*)0x7fff001fecc6 = t269;
    *(uint8_t*)0x7fff001fecc5 = t270;
    *(uint8_t*)0x7fff001fecc4 = t271;
    *(uint8_t*)0x7fff001fecc3 = t272;
    *(uint8_t*)0x7fff001fecc2 = t273;
    *(uint8_t*)0x7fff001fecc1 = t274;
    *(uint64_t*)0x7fff001fecc0 = v3469;

    // 0x18109aa9a: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3482;

    // 0x18109aaa9: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t275;
    *(uint8_t*)0x7fff001fecbe = t276;
    *(uint8_t*)0x7fff001fecbd = t277;
    *(uint8_t*)0x7fff001fecbc = t278;
    *(uint8_t*)0x7fff001fecbb = t279;
    *(uint8_t*)0x7fff001fecba = t280;
    *(uint8_t*)0x7fff001fecb9 = t281;
    *(uint64_t*)0x7fff001fecb8 = v3495;

    // 0x18109aab8: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t282;
    *(uint8_t*)0x7fff001fecb6 = t283;
    *(uint8_t*)0x7fff001fecb5 = t284;
    *(uint8_t*)0x7fff001fecb4 = t285;
    *(uint8_t*)0x7fff001fecb3 = t286;
    *(uint8_t*)0x7fff001fecb2 = t287;
    *(uint8_t*)0x7fff001fecb1 = t288;
    *(uint64_t*)0x7fff001fecb0 = v3508;

    // 0x18109aafc: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3586;

    // 0x18109ab0c: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3606;

    // 0x18109ab32: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3628;

    // 0x18109ab47: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3691;

    // 0x18109ab51: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18109abcd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109abd3: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x18109abdd: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3896;

    // 0x18109ac21: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109ac27: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x18109ac30: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4000;

    // 0x18109ac72: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109ac78: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4090;

    // 0x18109ac84: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4105;

    // 0x18109ac8e: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18109acd1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7975c2909933c352;

    // 0x18109acd8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4211;

    // 0x18109ad17: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4275;

    // 0x18109ad3a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4238;

    // 0x18109ad62: cmp rdx, rax
    *(bytes<0>*)<sym> = v4404;

    // 0x18109ad69: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18109ad7b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4458;

    // 0x18109adcc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4535;

    // 0x18109add6: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4554;

    // 0x18109adeb: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4591;

    // 0x18109adfb: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4613;

    // 0x18109ae06: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4633;

    // 0x18109ae0e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4650;

    // 0x18109ae1c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4676;

    // 0x18109ae89: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4820;

    // 0x18109afd7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5210;

    // 0x18109b00a: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v4683;

    // 0x18109b028: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xee;
    *(uint8_t*)0x7fff001fed26 = 0x4b;
    *(uint8_t*)0x7fff001fed25 = 0x8f;
    *(uint8_t*)0x7fff001fed24 = 0xf9;
    *(uint8_t*)0x7fff001fed23 = 0xcd;
    *(uint8_t*)0x7fff001fed22 = 0x7e;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v5303;

    // 0x18109b04b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5362;

    // 0x18109b14b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5657;

    // 0x18109b199: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t289;
    *(uint8_t*)0x7fff001feda6 = t290;
    *(uint8_t*)0x7fff001feda5 = t291;
    *(uint8_t*)0x7fff001feda4 = t292;
    *(uint8_t*)0x7fff001feda3 = t293;
    *(uint8_t*)0x7fff001feda2 = t294;
    *(uint8_t*)0x7fff001feda1 = t295;
    *(uint64_t*)0x7fff001feda0 = v5756;

    // 0x18109b267: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5991;

    // 0x18109b2b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109b2e7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6150;

    // 0x18109b2f5: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x36;
    *(uint8_t*)0x7fff001fedb6 = 0xc5;
    *(uint8_t*)0x7fff001fedb5 = 0x9b;
    *(uint8_t*)0x7fff001fedb4 = 0x76;
    *(uint8_t*)0x7fff001fedb3 = 0xfc;
    *(uint8_t*)0x7fff001fedb2 = 0xc6;
    *(uint8_t*)0x7fff001fedb1 = 0x7d;
    *(uint64_t*)0x7fff001fedb0 = v6179;

    // 0x18109b302: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6009;

    // 0x18109b31e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6248;

    // 0x18109b437: cmp r12, rax
    *(bytes<0>*)<sym> = 0x79c95c05db53e92d;

    // 0x18109b482: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0x1b;
    *(uint8_t*)0x7fff001fedd5 = 0x56;
    *(uint8_t*)0x7fff001fedd4 = 0xae;
    *(uint8_t*)0x7fff001fedd3 = 0xcf;
    *(uint8_t*)0x7fff001fedd2 = 0x10;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v6644;

    // 0x18109b4cb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x72;
    *(uint8_t*)0x7fff001fee2e = 0x7c;
    *(uint8_t*)0x7fff001fee2d = 0xba;
    *(uint8_t*)0x7fff001fee2c = 0xeb;
    *(uint8_t*)0x7fff001fee2b = 0xfb;
    *(uint8_t*)0x7fff001fee2a = 0x3b;
    *(uint8_t*)0x7fff001fee29 = 0xa7;
    *(uint64_t*)0x7fff001fee28 = v6760;

    // 0x18109b500: cmp rdi, rcx
    *(bytes<0>*)<sym> = v6819;

    // 0x18109b507: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18109b630: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6485;

    // 0x18109b652: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6758;

    // 0x18109b65d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t296;
    *(uint8_t*)0x7fff001fedee = t297;
    *(uint8_t*)0x7fff001feded = t298;
    *(uint8_t*)0x7fff001fedec = t299;
    *(uint8_t*)0x7fff001fedeb = t300;
    *(uint8_t*)0x7fff001fedea = t301;
    *(uint8_t*)0x7fff001fede9 = t302;
    *(uint64_t*)0x7fff001fede8 = v7261;

    // 0x18109b6a0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0xf0;
    *(uint8_t*)0x7fff001fedcd = 0xf0;
    *(uint8_t*)0x7fff001fedcc = 0xf0;
    *(uint8_t*)0x7fff001fedcb = 0xf0;
    *(uint8_t*)0x7fff001fedca = 0xf0;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v7322;

    // 0x18109b6d1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7396;

    // 0x18109b6e6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7421;

    // 0x18109b75a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t303;
    *(uint8_t*)0x7fff001fed7e = t304;
    *(uint8_t*)0x7fff001fed7d = t305;
    *(uint8_t*)0x7fff001fed7c = t306;
    *(uint8_t*)0x7fff001fed7b = t307;
    *(uint8_t*)0x7fff001fed7a = t308;
    *(uint8_t*)0x7fff001fed79 = t309;
    *(uint64_t*)0x7fff001fed78 = v7578;

    // 0x18109b764: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t310;
    *(uint8_t*)0x7fff001fed76 = t311;
    *(uint8_t*)0x7fff001fed75 = t312;
    *(uint8_t*)0x7fff001fed74 = t313;
    *(uint8_t*)0x7fff001fed73 = t314;
    *(uint8_t*)0x7fff001fed72 = t315;
    *(uint8_t*)0x7fff001fed71 = t316;
    *(uint64_t*)0x7fff001fed70 = v7593;

    // 0x18109b7ac: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7658;

    // 0x18109b7b6: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7649;

    // 0x18109b7c0: cmp qword ptr [rbp - 0x50], rcx
    *(bytes<0>*)<sym> = v4613;

    // 0x18109b7c8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7705;

    // 0x18109b7e3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v7744;

    // 0x18109b7f1: cmp rcx, rax
    *(bytes<0>*)<sym> = v7765;

    // 0x18109b811: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18109b949: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109b997: cmp rax, r14
    *(bytes<0>*)<sym> = v8261;

    // 0x18109b9a0: cmp r14, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18109baaa: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0x72;
    *(uint8_t*)0x7fff001fee46 = 0x7c;
    *(uint8_t*)0x7fff001fee45 = 0xba;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0xfb;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v8658;

    // 0x18109bab1: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v8671;

    // 0x18109bab5: mov qword ptr [rbx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t324;
    *(uint8_t*)0x7fff001fee7e = t325;
    *(uint8_t*)0x7fff001fee7d = t326;
    *(uint8_t*)0x7fff001fee7c = t327;
    *(uint8_t*)0x7fff001fee7b = t328;
    *(uint8_t*)0x7fff001fee7a = t329;
    *(uint8_t*)0x7fff001fee79 = t330;
    *(uint64_t*)0x7fff001fee78 = v7453;

    // 0x18109bab9: mov qword ptr [rbx + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t331;
    *(uint8_t*)0x7fff001feebe = t332;
    *(uint8_t*)0x7fff001feebd = t333;
    *(uint8_t*)0x7fff001feebc = t334;
    *(uint8_t*)0x7fff001feebb = t335;
    *(uint8_t*)0x7fff001feeba = t336;
    *(uint8_t*)0x7fff001feeb9 = t337;
    *(uint64_t*)0x7fff001feeb8 = v7558;

    // 0x18109bb46: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t338;
    *(uint8_t*)0x7fff001feec6 = t339;
    *(uint8_t*)0x7fff001feec5 = t340;
    *(uint8_t*)0x7fff001feec4 = t341;
    *(uint8_t*)0x7fff001feec3 = t342;
    *(uint8_t*)0x7fff001feec2 = t343;
    *(uint8_t*)0x7fff001feec1 = t344;
    *(uint64_t*)0x7fff001feec0 = v8871;

    // 0x18109bb80: mov qword ptr [rbx + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t345;
    *(uint8_t*)0x7fff001feee6 = t346;
    *(uint8_t*)0x7fff001feee5 = t347;
    *(uint8_t*)0x7fff001feee4 = t348;
    *(uint8_t*)0x7fff001feee3 = t349;
    *(uint8_t*)0x7fff001feee2 = t350;
    *(uint8_t*)0x7fff001feee1 = t351;
    *(uint64_t*)0x7fff001feee0 = v8924;

    // 0x18109bb9a: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v5303;

    // 0x18109bbf6: mov qword ptr [rbx + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v9048;

    // 0x18109bc3d: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9150;

    // 0x18109bcad: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t352;
    *(uint8_t*)0x7fff001fef36 = t353;
    *(uint8_t*)0x7fff001fef35 = t354;
    *(uint8_t*)0x7fff001fef34 = t355;
    *(uint8_t*)0x7fff001fef33 = t356;
    *(uint8_t*)0x7fff001fef32 = t357;
    *(uint8_t*)0x7fff001fef31 = t358;
    *(uint64_t*)0x7fff001fef30 = v9267;

    // 0x18109bd20: mov qword ptr [rbx + 0x138], r10
    *(uint8_t*)0x7fff001fef7f = t359;
    *(uint8_t*)0x7fff001fef7e = t360;
    *(uint8_t*)0x7fff001fef7d = t361;
    *(uint8_t*)0x7fff001fef7c = t362;
    *(uint8_t*)0x7fff001fef7b = t363;
    *(uint8_t*)0x7fff001fef7a = t364;
    *(uint8_t*)0x7fff001fef79 = t365;
    *(uint64_t*)0x7fff001fef78 = v9386;

    // 0x18109bd3f: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9421;

    // 0x18109bed2: mov qword ptr [rcx + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = t366;
    *(uint8_t*)0x7fff001fefbe = t367;
    *(uint8_t*)0x7fff001fefbd = t368;
    *(uint8_t*)0x7fff001fefbc = t369;
    *(uint8_t*)0x7fff001fefbb = t370;
    *(uint8_t*)0x7fff001fefba = t371;
    *(uint8_t*)0x7fff001fefb9 = t372;
    *(uint64_t*)0x7fff001fefb8 = v9828;

    // 0x18109bf07: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xbc;
    *(uint8_t*)0x7fff001fefde = 0xb1;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0x76;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0xe2;
    *(uint8_t*)0x7fff001fefd9 = 0x38;
    *(uint64_t*)0x7fff001fefd8 = v9897;

    // 0x180391db4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x180391db9;

    // 0x180391dc1: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x180391dc6;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = t373;
    *(uint8_t*)0x7fff001feff6 = t374;
    *(uint8_t*)0x7fff001feff5 = t375;
    *(uint8_t*)0x7fff001feff4 = t376;
    *(uint8_t*)0x7fff001feff3 = t377;
    *(uint8_t*)0x7fff001feff2 = t378;
    *(uint8_t*)0x7fff001feff1 = t379;
    *(uint64_t*)0x7fff001feff0 = v10080;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = t380;
    *(uint8_t*)0x7fff001fefee = t381;
    *(uint8_t*)0x7fff001fefed = t382;
    *(uint8_t*)0x7fff001fefec = t383;
    *(uint8_t*)0x7fff001fefeb = t384;
    *(uint8_t*)0x7fff001fefea = t385;
    *(uint8_t*)0x7fff001fefe9 = t386;
    *(uint64_t*)0x7fff001fefe8 = v10038;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v10054;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t387;

    // 0x20c12be74af6edd6: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t388;
    *(uint8_t*)0xfeed422b32105bbe = t388;

    // 0x20c12be74af6edd8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t389;
    *(uint8_t*)0xfeed422b32105bbe = t389;

    // 0x20c12be74af6edda: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t390;
    *(uint8_t*)0xfeed422b32105bbe = t390;

    // 0x20c12be74af6eddc: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t391;
    *(uint8_t*)0xfeed422b32105bbe = t391;

    // 0x20c12be74af6edde: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t392;
    *(uint8_t*)0xfeed422b32105bbe = t392;

    // 0x20c12be74af6ede0: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t393;
    *(uint8_t*)0xfeed422b32105bbe = t393;

    // 0x20c12be74af6ede2: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t394;
    *(uint8_t*)0xfeed422b32105bbe = t394;

    // 0x20c12be74af6ede4: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t395;
    *(uint8_t*)0xfeed422b32105bbe = t395;

    // 0x20c12be74af6ede6: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t396;
    *(uint8_t*)0xfeed422b32105bbe = t396;

    // 0x20c12be74af6ede8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t397;
    *(uint8_t*)0xfeed422b32105bbe = t397;

    // 0x20c12be74af6edea: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t398;
    *(uint8_t*)0xfeed422b32105bbe = t398;

    // 0x20c12be74af6edec: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t399;
    *(uint8_t*)0xfeed422b32105bbe = t399;

    // 0x20c12be74af6edee: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t400;
    *(uint8_t*)0xfeed422b32105bbe = t400;

    // 0x20c12be74af6edf0: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t401;
    *(uint8_t*)0xfeed422b32105bbe = t401;

    // 0x20c12be74af6edf2: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t402;
    *(uint8_t*)0xfeed422b32105bbe = t402;

    // 0x20c12be74af6edf4: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t403;
    *(uint8_t*)0xfeed422b32105bbe = t403;

    // 0x20c12be74af6edf6: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t404;
    *(uint8_t*)0xfeed422b32105bbe = t404;

    // 0x20c12be74af6edf8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t405;
    *(uint8_t*)0xfeed422b32105bbe = t405;

    // 0x20c12be74af6edfa: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t406;
    *(uint8_t*)0xfeed422b32105bbe = t406;

    // 0x20c12be74af6edfc: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t407;
    *(uint8_t*)0xfeed422b32105bbe = t407;

    // 0x20c12be74af6edfe: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t408;
    *(uint8_t*)0xfeed422b32105bbe = t408;

    // 0x20c12be74af6ee00: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t409;
    *(uint8_t*)0xfeed422b32105bbe = t409;

    // 0x20c12be74af6ee02: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t410;
    *(uint8_t*)0xfeed422b32105bbe = t410;

    // 0x20c12be74af6ee04: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t411;
    *(uint8_t*)0xfeed422b32105bbe = t411;

    // 0x20c12be74af6ee06: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t412;
    *(uint8_t*)0xfeed422b32105bbe = t412;

    // 0x20c12be74af6ee08: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t413;
    *(uint8_t*)0xfeed422b32105bbe = t413;

    // 0x20c12be74af6ee0a: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t414;
    *(uint8_t*)0xfeed422b32105bbe = t414;

    // 0x20c12be74af6ee0c: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t415;
    *(uint8_t*)0xfeed422b32105bbe = t415;

    // 0x20c12be74af6ee0e: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t416;
    *(uint8_t*)0xfeed422b32105bbe = t416;

    // 0x20c12be74af6ee10: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t417;
    *(uint8_t*)0xfeed422b32105bbe = t417;

    // 0x20c12be74af6ee12: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t418;
    *(uint8_t*)0xfeed422b32105bbe = t418;

    // 0x20c12be74af6ee14: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t419;
    *(uint8_t*)0xfeed422b32105bbe = t419;

    // 0x20c12be74af6ee16: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t420;
    *(uint8_t*)0xfeed422b32105bbe = t420;

    // 0x20c12be74af6ee18: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t421;
    *(uint8_t*)0xfeed422b32105bbe = t421;

    // 0x20c12be74af6ee1a: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t422;
    *(uint8_t*)0xfeed422b32105bbe = t422;

    // 0x20c12be74af6ee1c: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t423;
    *(uint8_t*)0xfeed422b32105bbe = t423;

    // 0x20c12be74af6ee1e: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t424;
    *(uint8_t*)0xfeed422b32105bbe = t424;

    // 0x20c12be74af6ee20: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t425;
    *(uint8_t*)0xfeed422b32105bbe = t425;

    // 0x20c12be74af6ee22: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t426;
    *(uint8_t*)0xfeed422b32105bbe = t426;

    // 0x20c12be74af6ee24: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t427;
    *(uint8_t*)0xfeed422b32105bbe = t427;

    // 0x20c12be74af6ee26: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t428;
    *(uint8_t*)0xfeed422b32105bbe = t428;
```
