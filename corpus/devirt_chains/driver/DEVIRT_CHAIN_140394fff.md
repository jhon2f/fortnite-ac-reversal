# Devirtualized pseudocode — chain driver_140394fff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394fff` |
| seed | `0x99152f855eee9bc4` |
| insns_emulated | `3213` |
| expected_insns | `726` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 736 |
| raw mem_writes | 5793 |
| stmts after lifting | 1837 |
| constant-only writes before fold | 1016 |
| constant-only writes after fold  | 1016 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 503 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258bc
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2929)
    t2 = zext<?>(v2932)
    t3 = (v2903 * v2933)
    t4 = (v2921 + v2940)
    t5 = (v2975 * v2933)
    t6 = (v2993 + v3001)
    t7 = (v3036 * v2933)
    t8 = (v3054 + v3062)
    t9 = (v3170 * v2933)
   t10 = (v3188 + v3196)
   t11 = (v3239 * v2933)
   t12 = (v3261 + v3269)
   t13 = (v3273 - v3281)
   t14 = (v3293 + v3285)
   t15 = (v3346 * v2933)
   t16 = (v3373 + v3381)
   t17 = (v3412 * v2933)
   t18 = (v3453 + v3449)
   t19 = (v3461 - v3469)
   t20 = (v3481 + v3473)
   t21 = (v3491 + v3469)
   t22 = (v3499 + v3509)
   t23 = (v3542 * v2933)
   t24 = (v3569 + v3588)
   t25 = (v3619 * v2933)
   t26 = (v3631 + v3627)
   t27 = (v3639 - v3647)
   t28 = (v3659 + v3651)
   t29 = (v3671 + v3647)
   t30 = (v3679 + v3687)
   t31 = (v3281 + v4309)
   t32 = concat(0x0, (0x1 & v3585))
   t33 = zext<?>(v4639)
   t34 = (v4630 * v4640)
   t35 = (v4847 - v4657)
   t36 = (v4876 + v4855)
   t37 = (v4466 + v5086)
   t38 = (v5101 - v5099)
   t39 = (v5307 - v4657)
   t40 = (v5323 - v5124)
   t41 = (v5339 + v5331)
   t42 = (v5099 + v5124)
   t43 = (v5391 - v5383)
   t44 = (v5401 + v5086)
   t45 = (v5409 + v5124)
   t46 = (v5433 + v5425)
   t47 = zext<?>(v5444)
   t48 = (v5393 * v5445)
   t49 = (v5435 + v5447)
   t50 = (v5493 * v5476)
   t51 = -(v5495)
   t52 = (v5476 - v5495)
   t53 = (v5553 + v5561)
   t54 = (v5545 - v5561)
   t55 = (v5590 * v5583)
   t56 = (v5592 + v5565)
   t57 = (v5648 - v5650)
   t58 = (v5652 * v5660)
   t59 = (v5667 + v5650)
   t60 = (v5793 * v5660)
   t61 = (v5845 * v5660)
   t62 = (v5855 + v5863)
   t63 = (v5890 * v5660)
   t64 = -(v5921)
   t65 = (v5933 + v5921)
   t66 = (v5945 - v5937)
   t67 = (v5486 * v5947)
   t68 = -(v5937)
   t69 = (v5937 + v5955)
   t70 = (v5961 - v5955)
   t71 = (v5947 - v5955)
   t72 = (v5969 + v5995)
   t73 = (v5985 - v5995)
   t74 = (v6007 * v5583)
   t75 = (v6015 + v5999)
   t76 = (v6042 * v6044)
   t77 = (v6040 - v6046)
   t78 = (v6068 + v6060)
   t79 = (v6070 + v5298)
   t80 = (v6092 + v6038)
   t81 = (v6116 + v6108)
   t82 = (v6100 * v6126)
   t83 = (v6118 + v6128)
   t84 = (v6208 * v6044)
   t85 = (v6198 - v6210)
   t86 = (v6222 + v6214)
   t87 = (v6244 + v6236)
   t88 = (v6236 - v6254)
   t89 = (v6266 + v6258)
   t90 = (v6280 + v6206)
   t91 = (v6288 * v6126)
   t92 = (v6308 + v6210)
   t93 = (v6324 + v6254)
   t94 = (v6340 + v6296)
   t95 = (v6356 + v6348)
   t96 = (v6358 + v5464)
   t97 = (v6540 * v6538)
   t98 = (v6546 >> 0x20)
   t99 = (v6555 >> 0x3c)
  t100 = (v6548 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t101 = (v6564 ^ v6542)
  t102 = (v6573 * v6538)
  t103 = (v6580 ^ v6534)
  t104 = (v6536 << 0x30)
  t105 = (v6591 | v6430)
  t106 = (v6605 * v6584)
  t107 = -(v6607)
  t108 = (v6623 * v6584)
  t109 = (v6629 ^ v6534)
  t110 = (v6631 ^ v6625)
  t111 = (v6645 * v6584)
  t112 = (v6651 - v6647)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2794)
  t198 = extract<55:48>(v2794)
  t199 = extract<47:40>(v2794)
  t200 = extract<39:32>(v2794)
  t201 = extract<31:24>(v2794)
  t202 = extract<23:16>(v2794)
  t203 = extract<15:8>(v2794)
  t204 = extract<31:0>(v2794)
  t205 = (v2929 >> 0x1f)
  t206 = extract<63:56>(v3085)
  t207 = extract<55:48>(v3085)
  t208 = extract<47:40>(v3085)
  t209 = extract<39:32>(v3085)
  t210 = extract<31:24>(v3085)
  t211 = extract<23:16>(v3085)
  t212 = extract<15:8>(v3085)
  t213 = extract<63:56>(v3100)
  t214 = extract<55:48>(v3100)
  t215 = extract<47:40>(v3100)
  t216 = extract<39:32>(v3100)
  t217 = extract<31:24>(v3100)
  t218 = extract<23:16>(v3100)
  t219 = extract<15:8>(v3100)
  t220 = extract<63:56>(v3115)
  t221 = extract<55:48>(v3115)
  t222 = extract<47:40>(v3115)
  t223 = extract<39:32>(v3115)
  t224 = extract<31:24>(v3115)
  t225 = extract<23:16>(v3115)
  t226 = extract<15:8>(v3115)
  t227 = extract<63:56>(v3295)
  t228 = extract<55:48>(v3295)
  t229 = extract<47:40>(v3295)
  t230 = extract<39:32>(v3295)
  t231 = extract<31:24>(v3295)
  t232 = extract<23:16>(v3295)
  t233 = extract<15:8>(v3295)
  t234 = extract<63:56>(v2933)
  t235 = extract<55:48>(v2933)
  t236 = extract<47:40>(v2933)
  t237 = extract<39:32>(v2933)
  t238 = extract<31:24>(v2932)
  t239 = extract<23:16>(v2932)
  t240 = extract<15:8>(v2932)
  t241 = extract<63:56>(v3691)
  t242 = extract<55:48>(v3691)
  t243 = extract<47:40>(v3691)
  t244 = extract<39:32>(v3691)
  t245 = extract<31:24>(v3691)
  t246 = extract<23:16>(v3691)
  t247 = extract<15:8>(v3691)
  t248 = extract<63:56>(v4231)
  t249 = extract<55:48>(v4231)
  t250 = extract<47:40>(v4231)
  t251 = extract<39:32>(v4231)
  t252 = extract<31:24>(v4231)
  t253 = extract<23:16>(v4231)
  t254 = extract<15:8>(v4231)
  t255 = extract<63:56>(v4244)
  t256 = extract<55:48>(v4244)
  t257 = extract<47:40>(v4244)
  t258 = extract<39:32>(v4244)
  t259 = extract<31:24>(v4244)
  t260 = extract<23:16>(v4244)
  t261 = extract<15:8>(v4244)
  t262 = extract<63:56>(v4257)
  t263 = extract<55:48>(v4257)
  t264 = extract<47:40>(v4257)
  t265 = extract<39:32>(v4257)
  t266 = extract<31:24>(v4257)
  t267 = extract<23:16>(v4257)
  t268 = extract<15:8>(v4257)
  t269 = extract<63:56>(v4270)
  t270 = extract<55:48>(v4270)
  t271 = extract<47:40>(v4270)
  t272 = extract<39:32>(v4270)
  t273 = extract<31:24>(v4270)
  t274 = extract<23:16>(v4270)
  t275 = extract<15:8>(v4270)
  t276 = extract<63:56>(v4283)
  t277 = extract<55:48>(v4283)
  t278 = extract<47:40>(v4283)
  t279 = extract<39:32>(v4283)
  t280 = extract<31:24>(v4283)
  t281 = extract<23:16>(v4283)
  t282 = extract<15:8>(v4283)
  t283 = extract<63:56>(v4296)
  t284 = extract<55:48>(v4296)
  t285 = extract<47:40>(v4296)
  t286 = extract<39:32>(v4296)
  t287 = extract<31:24>(v4296)
  t288 = extract<23:16>(v4296)
  t289 = extract<15:8>(v4296)
  t290 = (0x1 & v3585)
  t291 = zext<?>(v4638)
  t292 = extract<63:56>(v4640)
  t293 = extract<55:48>(v4640)
  t294 = extract<47:40>(v4640)
  t295 = extract<39:32>(v4640)
  t296 = extract<31:24>(v4639)
  t297 = extract<23:16>(v4639)
  t298 = extract<15:8>(v4639)
  t299 = extract<63:56>(v4657)
  t300 = extract<55:48>(v4657)
  t301 = extract<47:40>(v4657)
  t302 = extract<39:32>(v4657)
  t303 = extract<31:24>(v4657)
  t304 = extract<23:16>(v4657)
  t305 = extract<15:8>(v4657)
  t306 = extract<63:56>(v5086)
  t307 = extract<55:48>(v5086)
  t308 = extract<47:40>(v5086)
  t309 = extract<39:32>(v5086)
  t310 = extract<31:24>(v5086)
  t311 = extract<23:16>(v5086)
  t312 = extract<15:8>(v5086)
  t313 = zext<?>(v5443)
  t314 = extract<63:56>(v5445)
  t315 = extract<55:48>(v5445)
  t316 = extract<47:40>(v5445)
  t317 = extract<39:32>(v5445)
  t318 = extract<31:24>(v5444)
  t319 = extract<23:16>(v5444)
  t320 = extract<15:8>(v5444)
  t321 = extract<63:56>(v5464)
  t322 = extract<55:48>(v5464)
  t323 = extract<47:40>(v5464)
  t324 = extract<39:32>(v5464)
  t325 = extract<31:24>(v5464)
  t326 = extract<23:16>(v5464)
  t327 = extract<15:8>(v5464)
  t328 = extract<63:56>(v5596)
  t329 = extract<55:48>(v5596)
  t330 = extract<47:40>(v5596)
  t331 = extract<39:32>(v5596)
  t332 = extract<31:24>(v5596)
  t333 = extract<23:16>(v5596)
  t334 = extract<15:8>(v5596)
  t335 = extract<63:56>(v5671)
  t336 = extract<55:48>(v5671)
  t337 = extract<47:40>(v5671)
  t338 = extract<39:32>(v5671)
  t339 = extract<31:24>(v5671)
  t340 = extract<23:16>(v5671)
  t341 = extract<15:8>(v5671)
  t342 = extract<63:56>(v5805)
  t343 = extract<55:48>(v5805)
  t344 = extract<47:40>(v5805)
  t345 = extract<39:32>(v5805)
  t346 = extract<31:24>(v5805)
  t347 = extract<23:16>(v5805)
  t348 = extract<15:8>(v5805)
  t349 = extract<63:56>(v5867)
  t350 = extract<55:48>(v5867)
  t351 = extract<47:40>(v5867)
  t352 = extract<39:32>(v5867)
  t353 = extract<31:24>(v5867)
  t354 = extract<23:16>(v5867)
  t355 = extract<15:8>(v5867)
  t356 = extract<63:56>(v5902)
  t357 = extract<55:48>(v5902)
  t358 = extract<47:40>(v5902)
  t359 = extract<39:32>(v5902)
  t360 = extract<31:24>(v5902)
  t361 = extract<23:16>(v5902)
  t362 = extract<15:8>(v5902)
  t363 = extract<63:56>(v6019)
  t364 = extract<55:48>(v6019)
  t365 = extract<47:40>(v6019)
  t366 = extract<39:32>(v6019)
  t367 = extract<31:24>(v6019)
  t368 = extract<23:16>(v6019)
  t369 = extract<15:8>(v6019)
  t370 = extract<63:56>(v6132)
  t371 = extract<55:48>(v6132)
  t372 = extract<47:40>(v6132)
  t373 = extract<39:32>(v6132)
  t374 = extract<31:24>(v6132)
  t375 = extract<23:16>(v6132)
  t376 = extract<15:8>(v6132)
  t377 = extract<63:56>(v6412)
  t378 = extract<55:48>(v6412)
  t379 = extract<47:40>(v6412)
  t380 = extract<39:32>(v6412)
  t381 = extract<31:24>(v6412)
  t382 = extract<23:16>(v6412)
  t383 = extract<15:8>(v6412)
  t384 = extract<63:56>(v6420)
  t385 = extract<55:48>(v6420)
  t386 = extract<47:40>(v6420)
  t387 = extract<39:32>(v6420)
  t388 = extract<31:24>(v6420)
  t389 = extract<23:16>(v6420)
  t390 = extract<15:8>(v6420)
  t391 = extract<63:56>(v6452)
  t392 = extract<55:48>(v6452)
  t393 = extract<47:40>(v6452)
  t394 = extract<39:32>(v6452)
  t395 = extract<31:24>(v6452)
  t396 = extract<23:16>(v6452)
  t397 = extract<15:8>(v6452)
  t398 = extract<63:56>(v6450)
  t399 = extract<55:48>(v6450)
  t400 = extract<47:40>(v6450)
  t401 = extract<39:32>(v6450)
  t402 = extract<31:24>(v6450)
  t403 = extract<23:16>(v6450)
  t404 = extract<15:8>(v6450)
  t405 = extract<7:0>(v6598)
  t406 = (0x2 * extract<7:0>(v6598))
  t407 = (0x3 * extract<7:0>(v6598))
  t408 = (0x4 * extract<7:0>(v6598))
  t409 = (0x5 * extract<7:0>(v6598))
  t410 = (0x6 * extract<7:0>(v6598))
  t411 = (0x7 * extract<7:0>(v6598))
  t412 = (0x8 * extract<7:0>(v6598))
  t413 = (0x9 * extract<7:0>(v6598))
  t414 = (0xa * extract<7:0>(v6598))
  t415 = (0xb * extract<7:0>(v6598))
  t416 = (0xc * extract<7:0>(v6598))
  t417 = (0xd * extract<7:0>(v6598))
  t418 = (0xe * extract<7:0>(v6598))
  t419 = (0xf * extract<7:0>(v6598))
  t420 = (0x10 * extract<7:0>(v6598))
  t421 = (0x11 * extract<7:0>(v6598))
  t422 = (0x12 * extract<7:0>(v6598))
  t423 = (0x13 * extract<7:0>(v6598))
  t424 = (0x14 * extract<7:0>(v6598))
  t425 = (0x15 * extract<7:0>(v6598))
  t426 = (0x16 * extract<7:0>(v6598))
  t427 = (0x17 * extract<7:0>(v6598))
  t428 = (0x18 * extract<7:0>(v6598))
  t429 = (0x19 * extract<7:0>(v6598))
  t430 = (0x1a * extract<7:0>(v6598))
  t431 = (0x1b * extract<7:0>(v6598))
  t432 = (0x1c * extract<7:0>(v6598))
  t433 = (0x1d * extract<7:0>(v6598))
  t434 = (0x1e * extract<7:0>(v6598))
  t435 = (0x1f * extract<7:0>(v6598))
  t436 = (0x20 * extract<7:0>(v6598))
  t437 = (0x21 * extract<7:0>(v6598))
  t438 = (0x22 * extract<7:0>(v6598))
  t439 = (0x23 * extract<7:0>(v6598))
  t440 = (0x24 * extract<7:0>(v6598))
  t441 = (0x25 * extract<7:0>(v6598))
  t442 = (0x26 * extract<7:0>(v6598))
  t443 = (0x27 * extract<7:0>(v6598))
  t444 = (0x28 * extract<7:0>(v6598))
  t445 = (0x29 * extract<7:0>(v6598))
  t446 = (0x2a * extract<7:0>(v6598))
  t447 = (0x2b * extract<7:0>(v6598))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14241b7d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406a6593: mov rbp, rsp
    rbp = v2770;

    // 0x1406a659d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406a65a5: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1406a65b4: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1406a65eb: mov rax, r15
    rax = v2792;

    // 0x1406a6605: mov rsi, r8
    rsi = v2879;

    // 0x1406a660b: mov rdi, rsi
    rdi = v2883;

    // 0x1406a662e: mov ecx, r11d
    rcx = t1;

    // 0x1406a6631: shr ecx, 0x1f
    rcx = t2;

    // 0x1406a6634: imul r9, rcx
    r9 = t3;

    // 0x1406a6638: add rdi, r9
    rdi = t4;

    // 0x1406a663b: mov r14, rdi
    r14 = v2944;

    // 0x1406a664b: mov rdi, rsi
    rdi = v2883;

    // 0x1406a666e: imul r9, rcx
    r9 = t5;

    // 0x1406a6672: add rdi, r9
    rdi = t6;

    // 0x1406a6675: mov r13, rdi
    r13 = v3005;

    // 0x1406a6685: mov rdi, rsi
    rdi = v2883;

    // 0x1406a66a8: imul r11, rcx
    r11 = t7;

    // 0x1406a66ac: add rdi, r11
    rdi = t8;

    // 0x1406a66b3: imul r14, rbx
    r14 = v2952;

    // 0x1406a66bb: imul r13, rbx
    r13 = v3013;

    // 0x1406a66c3: imul rdi, rbx
    rdi = v3066;

    // 0x1406a66ea: mov rdx, rsi
    rdx = v2883;

    // 0x1406a670d: imul r14, rcx
    r14 = t9;

    // 0x1406a6711: add r9, r14
    r9 = t10;

    // 0x1406a6721: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1406a672c: mov r11, r8
    r11 = v3219;

    // 0x1406a673f: mov r11, rdx
    r11 = v3217;

    // 0x1406a6742: mov r13, rdx
    r13 = v3217;

    // 0x1406a674f: imul r14, rcx
    r14 = t11;

    // 0x1406a6753: add r11, r14
    r11 = t12;

    // 0x1406a6756: imul r9, rbx
    r9 = v3200;

    // 0x1406a675a: sub r11, r9
    r11 = t13;

    // 0x1406a6767: add rax, r11
    rax = t14;

    // 0x1406a677b: mov rax, rsi
    rax = v2883;

    // 0x1406a67af: imul r12, rcx
    r12 = t15;

    // 0x1406a67b3: add r11, r12
    r11 = t16;

    // 0x1406a67d3: mov r8, r13
    r8 = v3249;

    // 0x1406a67e3: imul r12, rcx
    r12 = t17;

    // 0x1406a67ea: add r8, r12
    r8 = t18;

    // 0x1406a67ed: imul r11, rbx
    r11 = v3385;

    // 0x1406a67f1: sub r8, r11
    r8 = t19;

    // 0x1406a67fe: add r14, r8
    r14 = t20;

    // 0x1406a6804: add rdi, r11
    rdi = t21;

    // 0x1406a6807: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2856;

    // 0x1406a680b: imul r14, rdx
    r14 = v3483;

    // 0x1406a680f: add rdi, r14
    rdi = t22;

    // 0x1406a681f: mov r8, rsi
    r8 = v2883;

    // 0x1406a6853: imul r12, rcx
    r12 = t23;

    // 0x1406a6857: add r8, r12
    r8 = t24;

    // 0x1406a6877: imul r12, rcx
    r12 = t25;

    // 0x1406a687e: add r11, r12
    r11 = t26;

    // 0x1406a6881: imul r8, rbx
    r8 = v3592;

    // 0x1406a6885: sub r11, r8
    r11 = t27;

    // 0x1406a6892: add rsi, r11
    rsi = t28;

    // 0x1406a6895: mov rcx, rax
    rcx = v3552;

    // 0x1406a689b: add rcx, r8
    rcx = t29;

    // 0x1406a689e: imul rsi, rdx
    rsi = v3661;

    // 0x1406a68a2: add rcx, rsi
    rcx = t30;

    // 0x1406a68d7: imul r8, rbx
    r8 = v3749;

    // 0x1406a690e: imul r11, rdx
    r11 = v3788;

    // 0x1406a6912: mov r14, rdx
    r14 = v3507;

    // 0x1406a691c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x1406a6920: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x1406a6931: mov r11, rax
    r11 = v3849;

    // 0x1406a6934: xor r11, r8
    r11 = v3851;

    // 0x1406a693b: mov rcx, r11
    rcx = v3862;

    // 0x1406a6942: mov rsi, r11
    rsi = v3862;

    // 0x1406a6959: mov r12, rax
    r12 = v3849;

    // 0x1406a695c: mov r10, rax
    r10 = v3849;

    // 0x1406a695f: xor r12, r11
    r12 = v3898;

    // 0x1406a6966: mov rcx, r12
    rcx = v3911;

    // 0x1406a696d: mov rax, r12
    rax = v3911;

    // 0x1406a698c: mov r11, r10
    r11 = v3902;

    // 0x1406a698f: xor r11, r8
    r11 = v3955;

    // 0x1406a6996: mov rcx, r11
    rcx = v3966;

    // 0x1406a699d: mov r12, r11
    r12 = v3966;

    // 0x1406a69c8: mov r12, r10
    r12 = v3902;

    // 0x1406a69d2: xor r12, r11
    r12 = v4022;

    // 0x1406a69d9: mov rcx, r12
    rcx = v4044;

    // 0x1406a69e0: mov r13, r12
    r13 = v4044;

    // 0x1406a6a01: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3295;

    // 0x1406a6a05: imul rdx, r14
    rdx = v4100;

    // 0x1406a6a34: mov rax, r10
    rax = v3902;

    // 0x1406a6a37: xor rax, r8
    rax = v4150;

    // 0x1406a6a3e: mov rcx, rax
    rcx = v4161;

    // 0x1406a6a45: mov r12, rax
    r12 = v4161;

    // 0x1406a6a66: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1406a6a6d: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x1406a6a75: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x1406a6a80: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x1406a6a8e: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x1406a6a9c: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x1406a6aaa: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x1406a6abc: mov rax, qword ptr [rbp - 0x18]
    rax = v3085;

    // 0x1406a6ac4: mov rax, qword ptr [rbp - 0x10]
    rax = v3100;

    // 0x1406a6acc: mov rax, qword ptr [rbp - 8]
    rax = v3115;

    // 0x1406a6adb: lea rax, [r9 + rcx]
    rax = t31;

    // 0x1406a6b0b: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x1406a6b14: mov rdi, rax
    rdi = v4392;

    // 0x1406a6b28: sub r9, r13
    r9 = v4412;

    // 0x1406a6b35: mov rsi, r8
    rsi = v4360;

    // 0x1406a6b38: xor rsi, rdx
    rsi = v4422;

    // 0x1406a6b3f: mov rcx, rsi
    rcx = v4433;

    // 0x1406a6b46: mov rax, rsi
    rax = v4433;

    // 0x1406a6b50: imul r9, rdi
    r9 = v4414;

    // 0x1406a6b54: add r9, r13
    r9 = v4462;

    // 0x1406a6b68: mov rdi, r8
    rdi = v4360;

    // 0x1406a6b6b: xor rdi, rsi
    rdi = v4485;

    // 0x1406a6b72: mov rcx, rdi
    rcx = v4496;

    // 0x1406a6b79: mov rdx, rdi
    rdx = v4496;

    // 0x1406a6b97: mov rdi, r8
    rdi = v4360;

    // 0x1406a6b9a: xor rdi, rsi
    rdi = v4543;

    // 0x1406a6ba1: mov rcx, rdi
    rcx = v4554;

    // 0x1406a6ba8: mov r11, rdi
    r11 = v4554;

    // 0x1406a6baf: shr r11, cl
    r11 = v4569;

    // 0x1406a6bd8: and sil, byte ptr [rbp - 0x20]
    rsi = t32;

    // 0x1406a6be9: movzx esi, sil
    rsi = t33;

    // 0x1406a6bf1: imul rdi, rsi
    rdi = t34;

    // 0x1406a6bf5: mov r11, rdi
    r11 = v4653;

    // 0x1406a6c0a: mov r10, r8
    r10 = v4360;

    // 0x1406a6c11: mov rdi, r8
    rdi = v4360;

    // 0x1406a6c14: xor rdi, rsi
    rdi = v4675;

    // 0x1406a6c1b: mov rcx, rdi
    rcx = v4699;

    // 0x1406a6c22: mov rbx, rdi
    rbx = v4699;

    // 0x1406a6c49: mov r8, rsi
    r8 = v4763;

    // 0x1406a6c56: mov rdi, r10
    rdi = v4677;

    // 0x1406a6c59: xor rdi, rsi
    rdi = v4767;

    // 0x1406a6c60: mov rcx, rdi
    rcx = v4778;

    // 0x1406a6c67: mov rbx, rdi
    rbx = v4778;

    // 0x1406a6c77: mov r10, r8
    r10 = v4809;

    // 0x1406a6c8b: sub rbx, r11
    rbx = t35;

    // 0x1406a6c8e: mov rdi, r11
    rdi = v4657;

    // 0x1406a6c9f: add r11, rbx
    r11 = t36;

    // 0x1406a6cac: mov rbx, r15
    rbx = v4313;

    // 0x1406a6caf: xor rbx, r8
    rbx = v4886;

    // 0x1406a6cb6: mov rcx, rbx
    rcx = v4897;

    // 0x1406a6cbd: mov rdx, rbx
    rdx = v4897;

    // 0x1406a6cd1: mov rax, r15
    rax = v4313;

    // 0x1406a6cd4: xor rax, r13
    rax = v4926;

    // 0x1406a6cdb: mov rcx, rax
    rcx = v4937;

    // 0x1406a6ce2: mov rsi, rax
    rsi = v4937;

    // 0x1406a6d14: mov rdx, r15
    rdx = v4313;

    // 0x1406a6d17: xor rdx, rax
    rdx = v5004;

    // 0x1406a6d1e: mov rcx, rdx
    rcx = v5015;

    // 0x1406a6d25: mov r8, rdx
    r8 = v5015;

    // 0x1406a6d4d: mov rax, r14
    rax = v3826;

    // 0x1406a6d53: lea rdx, [rdi + r11]
    rdx = v4863;

    // 0x1406a6d5b: lea rdi, [r9 + rdx]
    rdi = t37;

    // 0x1406a6d69: sub rdx, rdi
    rdx = t38;

    // 0x1406a6d74: imul rdx, r8
    rdx = v5103;

    // 0x1406a6d88: mov r10, r15
    r10 = v4313;

    // 0x1406a6d8b: xor r10, r8
    r10 = v5137;

    // 0x1406a6d92: mov rcx, r10
    rcx = v5148;

    // 0x1406a6d99: mov r13, r10
    r13 = v5148;

    // 0x1406a6dad: mov r14, qword ptr [rbp - 0x30]
    r14 = v3828;

    // 0x1406a6db1: mov r12, qword ptr [rbp - 0x80]
    r12 = v3691;

    // 0x1406a6dc2: mov r8, rax
    r8 = v5077;

    // 0x1406a6de4: xor r15, r10
    r15 = v5240;

    // 0x1406a6deb: mov rcx, r15
    rcx = v5249;

    // 0x1406a6df2: mov r14, r15
    r14 = v5249;

    // 0x1406a6e0b: mov rcx, r14
    rcx = v5298;

    // 0x1406a6e11: sub rcx, qword ptr [rbp - 0x58]
    rcx = t39;

    // 0x1406a6e15: sub rcx, r11
    rcx = v5315;

    // 0x1406a6e18: sub rcx, rdx
    rcx = t40;

    // 0x1406a6e25: add rsi, rcx
    rsi = t41;

    // 0x1406a6e28: mov rcx, r8
    rcx = v5212;

    // 0x1406a6e2b: and cl, byte ptr [rbp - 0x20]
    rcx = t32;

    // 0x1406a6e32: mov rbx, rax
    rbx = v5280;

    // 0x1406a6e39: add rdi, rdx
    rdi = t42;

    // 0x1406a6e3c: add rdi, rsi
    rdi = v5375;

    // 0x1406a6e49: sub rax, rdi
    rax = t43;

    // 0x1406a6e50: add r9, qword ptr [rbp - 0x60]
    r9 = t44;

    // 0x1406a6e54: add r9, rdx
    r9 = t45;

    // 0x1406a6e57: add r9, rsi
    r9 = v5417;

    // 0x1406a6e64: add r10, r9
    r10 = t46;

    // 0x1406a6e67: movzx ecx, cl
    rcx = t47;

    // 0x1406a6e6a: imul rax, rcx
    rax = t48;

    // 0x1406a6e6e: mov r11, rcx
    r11 = v5445;

    // 0x1406a6e75: add r10, rax
    r10 = t49;

    // 0x1406a6e78: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4231;

    // 0x1406a6e7c: mov r12, qword ptr [rbp - 0x40]
    r12 = v4360;

    // 0x1406a6e80: sub rdi, r12
    rdi = v5472;

    // 0x1406a6e83: mov rax, qword ptr [rbp - 0x10]
    rax = v4809;

    // 0x1406a6e87: or rax, qword ptr [rbp - 0x18]
    rax = v4640;

    // 0x1406a6e8b: mov rdx, rax
    rdx = v5486;

    // 0x1406a6e8e: imul rdx, rdi
    rdx = t50;

    // 0x1406a6e92: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x1406a6e9f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4345;

    // 0x1406a6ea3: mov rsi, r8
    rsi = v5518;

    // 0x1406a6ea9: sub rsi, r12
    rsi = v5522;

    // 0x1406a6eac: sub rsi, rdx
    rsi = t51;

    // 0x1406a6eaf: sub rdi, rdx
    rdi = t52;

    // 0x1406a6eb2: add rdx, r12
    rdx = v5495;

    // 0x1406a6eb5: imul rsi, qword ptr [rbp - 8]
    rsi = v5537;

    // 0x1406a6eba: add rdx, rsi
    rdx = t53;

    // 0x1406a6ebd: sub rdi, rsi
    rdi = t54;

    // 0x1406a6ec0: mov rcx, rbx
    rcx = v5362;

    // 0x1406a6ec3: or rcx, r11
    rcx = v5451;

    // 0x1406a6ec6: mov rsi, rdi
    rsi = v5573;

    // 0x1406a6ec9: imul rsi, rcx
    rsi = t55;

    // 0x1406a6ecd: add rsi, rdx
    rsi = t56;

    // 0x1406a6ed0: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1406a6ee8: or rdx, qword ptr [rbp - 0xe0]
    rdx = v2826;

    // 0x1406a6eef: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4244;

    // 0x1406a6ef6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4283;

    // 0x1406a6efd: sub rsi, rdi
    rsi = t57;

    // 0x1406a6f00: or rdx, rcx
    rdx = v5583;

    // 0x1406a6f03: imul rsi, rdx
    rsi = t58;

    // 0x1406a6f07: add rsi, rdi
    rsi = t59;

    // 0x1406a6f0f: mov rsi, r8
    rsi = v5518;

    // 0x1406a6f2d: and r11, r15
    r11 = v5712;

    // 0x1406a6f4d: or r13, r15
    r13 = v5746;

    // 0x1406a6f50: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4270;

    // 0x1406a6f57: sub rsi, r13
    rsi = v5791;

    // 0x1406a6f5a: imul rsi, rdx
    rsi = t60;

    // 0x1406a6f5e: add rsi, r13
    rsi = v5801;

    // 0x1406a6f76: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3902;

    // 0x1406a6f9a: imul rdi, rdx
    rdi = t61;

    // 0x1406a6f9e: add r11, rdi
    r11 = t62;

    // 0x1406a6fa9: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1406a6fb0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4330;

    // 0x1406a6fb7: sub rsi, rdi
    rsi = v5886;

    // 0x1406a6fba: imul rsi, rdx
    rsi = t63;

    // 0x1406a6fbe: add rsi, rdi
    rsi = v5898;

    // 0x1406a6fc9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4257;

    // 0x1406a6fd0: sub r8, rdx
    r8 = t64;

    // 0x1406a6fd3: mov r11, qword ptr [rbp - 0x98]
    r11 = v4392;

    // 0x1406a6fda: imul r8, r11
    r8 = v5923;

    // 0x1406a6fde: add r8, rdx
    r8 = t65;

    // 0x1406a6fe1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4296;

    // 0x1406a6fe8: sub rdx, r8
    rdx = t66;

    // 0x1406a6feb: imul rax, rdx
    rax = t67;

    // 0x1406a6fef: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4360;

    // 0x1406a6ff3: sub rdi, r8
    rdi = t68;

    // 0x1406a6ff6: add r8, rax
    r8 = t69;

    // 0x1406a6ff9: sub rdi, rax
    rdi = t70;

    // 0x1406a6ffc: sub rdx, rax
    rdx = t71;

    // 0x1406a6fff: mov r15, qword ptr [rbp - 8]
    r15 = v5111;

    // 0x1406a7003: imul rdi, r15
    rdi = v5977;

    // 0x1406a7007: add r8, rdi
    r8 = t72;

    // 0x1406a700a: sub rdx, rdi
    rdx = t73;

    // 0x1406a700d: imul rdx, rcx
    rdx = t74;

    // 0x1406a7011: add rdx, r8
    rdx = t75;

    // 0x1406a7026: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4218;

    // 0x1406a702e: mov r8, qword ptr [rbp - 0x18]
    r8 = v4640;

    // 0x1406a7032: imul rcx, r8
    rcx = t76;

    // 0x1406a7043: sub rsi, rcx
    rsi = t77;

    // 0x1406a7050: add rdi, rsi
    rdi = t78;

    // 0x1406a7053: add rdi, r14
    rdi = t79;

    // 0x1406a7056: mov r13, qword ptr [rbp - 0x30]
    r13 = v5280;

    // 0x1406a705e: sub rsi, rdi
    rsi = v6060;

    // 0x1406a7061: add rsi, rax
    rsi = t80;

    // 0x1406a7064: add rdi, rcx
    rdi = v6046;

    // 0x1406a7071: add rax, rdi
    rax = t81;

    // 0x1406a7074: mov r9, qword ptr [rbp - 0x20]
    r9 = v5445;

    // 0x1406a7078: imul rsi, r9
    rsi = t82;

    // 0x1406a707c: add rax, rsi
    rax = t83;

    // 0x1406a70a0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4366;

    // 0x1406a70c3: add rdx, rcx
    rdx = v6184;

    // 0x1406a70c6: imul rdx, r11
    rdx = v6186;

    // 0x1406a70db: imul rsi, r8
    rsi = t84;

    // 0x1406a70df: sub rcx, rsi
    rcx = t85;

    // 0x1406a70ec: add rdi, rcx
    rdi = t86;

    // 0x1406a70f4: sub rcx, rdi
    rcx = v6214;

    // 0x1406a7101: add rbx, rcx
    rbx = t87;

    // 0x1406a7104: imul rbx, r15
    rbx = v6246;

    // 0x1406a7108: sub rcx, rbx
    rcx = t88;

    // 0x1406a7115: add r14, rcx
    r14 = t89;

    // 0x1406a711c: sub rcx, r14
    rcx = v6258;

    // 0x1406a711f: add rcx, r11
    rcx = t90;

    // 0x1406a7122: imul rcx, r9
    rcx = t91;

    // 0x1406a7126: add rax, qword ptr [rbp - 0xd8]
    rax = v3249;

    // 0x1406a7130: add rax, rsi
    rax = t92;

    // 0x1406a7133: add rax, rdi
    rax = v6316;

    // 0x1406a7136: add rax, rbx
    rax = t93;

    // 0x1406a7139: add rax, r14
    rax = v6332;

    // 0x1406a713c: add rax, rcx
    rax = t94;

    // 0x1406a7149: add rcx, rax
    rcx = t95;

    // 0x1406a714c: add rcx, r10
    rcx = t96;

    // 0x1406a7156: pop rbp
    rbp = v2057;

    // 0x1403b49c4: mov rsp, r12
    rsp = v5604;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5596;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5671;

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
    r9 = v5805;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5867;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5902;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6019;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6406;

    // 0x14014ff7b: mov rax, rcx
    rax = v6400;

    // 0x14014ff88: mov r10, rsi
    r10 = v6534;

    // 0x14014ff8b: imul r10, r8
    r10 = t97;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6542;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t98;

    // 0x14014ff96: mov rcx, r10
    rcx = v6542;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t99;

    // 0x14014ff9d: shr rbx, cl
    rbx = t100;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6456;

    // 0x14014ffa3: xor rbx, r10
    rbx = t101;

    // 0x14014ffa6: imul rbx, r8
    rbx = t102;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t103;

    // 0x14014ffad: shl rax, 0x30
    rax = t104;

    // 0x14014ffb1: or rax, r9
    rax = t105;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t106;

    // 0x14014ffc9: neg rcx
    rcx = t107;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t108;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t109;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t110;

    // 0x14014fff8: imul rdx, rbx
    rdx = t111;

    // 0x140150003: sub r9, rdx
    r9 = t112;

    // 0x140150006: mov rdx, rax
    rdx = v6598;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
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

    // 0x140395016: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14241b7e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14241b7f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406a6592: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406a65ad: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t197;
    *(uint8_t*)0x7fff001fed4e = t198;
    *(uint8_t*)0x7fff001fed4d = t199;
    *(uint8_t*)0x7fff001fed4c = t200;
    *(uint8_t*)0x7fff001fed4b = t201;
    *(uint8_t*)0x7fff001fed4a = t202;
    *(uint8_t*)0x7fff001fed49 = t203;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1406a65c8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3a5bc25efae05c73;

    // 0x1406a65ce: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2826;

    // 0x1406a65e1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3a5bc25efae05c74;

    // 0x1406a662e: mov ecx, r11d
    *(bytes<0>*)<sym> = t204;

    // 0x1406a6631: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t205;

    // 0x1406a66af: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2856;

    // 0x1406a66b7: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t206;
    *(uint8_t*)0x7fff001fee1e = t207;
    *(uint8_t*)0x7fff001fee1d = t208;
    *(uint8_t*)0x7fff001fee1c = t209;
    *(uint8_t*)0x7fff001fee1b = t210;
    *(uint8_t*)0x7fff001fee1a = t211;
    *(uint8_t*)0x7fff001fee19 = t212;
    *(uint64_t*)0x7fff001fee18 = v3085;

    // 0x1406a66bf: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
    *(uint64_t*)0x7fff001fee20 = v3100;

    // 0x1406a66c7: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t220;
    *(uint8_t*)0x7fff001fee2e = t221;
    *(uint8_t*)0x7fff001fee2d = t222;
    *(uint8_t*)0x7fff001fee2c = t223;
    *(uint8_t*)0x7fff001fee2b = t224;
    *(uint8_t*)0x7fff001fee2a = t225;
    *(uint8_t*)0x7fff001fee29 = t226;
    *(uint64_t*)0x7fff001fee28 = v3115;

    // 0x1406a66d7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x6c56e050616bad0c;

    // 0x1406a676a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t227;
    *(uint8_t*)0x7fff001fee0e = t228;
    *(uint8_t*)0x7fff001fee0d = t229;
    *(uint8_t*)0x7fff001fee0c = t230;
    *(uint8_t*)0x7fff001fee0b = t231;
    *(uint8_t*)0x7fff001fee0a = t232;
    *(uint8_t*)0x7fff001fee09 = t233;
    *(uint64_t*)0x7fff001fee08 = v3295;

    // 0x1406a6781: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1406a67d6: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3249;

    // 0x1406a684f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t234;
    *(uint8_t*)0x7fff001fee16 = t235;
    *(uint8_t*)0x7fff001fee15 = t236;
    *(uint8_t*)0x7fff001fee14 = t237;
    *(uint8_t*)0x7fff001fee13 = t238;
    *(uint8_t*)0x7fff001fee12 = t239;
    *(uint8_t*)0x7fff001fee11 = t240;
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x1406a68a5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t241;
    *(uint8_t*)0x7fff001fedb6 = t242;
    *(uint8_t*)0x7fff001fedb5 = t243;
    *(uint8_t*)0x7fff001fedb4 = t244;
    *(uint8_t*)0x7fff001fedb3 = t245;
    *(uint8_t*)0x7fff001fedb2 = t246;
    *(uint8_t*)0x7fff001fedb1 = t247;
    *(uint64_t*)0x7fff001fedb0 = v3691;

    // 0x1406a68c3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xde;
    *(uint8_t*)0x7fff001fedfe = 0x85;
    *(uint8_t*)0x7fff001fedfd = 0xa5;
    *(uint8_t*)0x7fff001fedfc = 0x9a;
    *(uint8_t*)0x7fff001fedfb = 0x66;
    *(uint8_t*)0x7fff001fedfa = 0x9f;
    *(uint8_t*)0x7fff001fedf9 = 0x49;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1406a6918: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3828;

    // 0x1406a69cb: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3902;

    // 0x1406a6a0c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xde;
    *(uint8_t*)0x7fff001fed64 = 0xaa;
    *(uint8_t*)0x7fff001fed63 = 0x6a;
    *(uint8_t*)0x7fff001fed62 = 0x93;
    *(uint8_t*)0x7fff001fed61 = 0x85;
    *(uint64_t*)0x7fff001fed60 = v4106;

    // 0x1406a6a63: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8981139a90831014;

    // 0x1406a6a69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0x1c;
    *(uint8_t*)0x7fff001fee0d = 0xc3;
    *(uint8_t*)0x7fff001fee0c = 0xbd;
    *(uint8_t*)0x7fff001fee0b = 0xca;
    *(uint8_t*)0x7fff001fee0a = 0x24;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4218;

    // 0x1406a6a71: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t248;
    *(uint8_t*)0x7fff001fedc6 = t249;
    *(uint8_t*)0x7fff001fedc5 = t250;
    *(uint8_t*)0x7fff001fedc4 = t251;
    *(uint8_t*)0x7fff001fedc3 = t252;
    *(uint8_t*)0x7fff001fedc2 = t253;
    *(uint8_t*)0x7fff001fedc1 = t254;
    *(uint64_t*)0x7fff001fedc0 = v4231;

    // 0x1406a6a79: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x1406a6a87: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t262;
    *(uint8_t*)0x7fff001fed86 = t263;
    *(uint8_t*)0x7fff001fed85 = t264;
    *(uint8_t*)0x7fff001fed84 = t265;
    *(uint8_t*)0x7fff001fed83 = t266;
    *(uint8_t*)0x7fff001fed82 = t267;
    *(uint8_t*)0x7fff001fed81 = t268;
    *(uint64_t*)0x7fff001fed80 = v4257;

    // 0x1406a6a95: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t269;
    *(uint8_t*)0x7fff001fed96 = t270;
    *(uint8_t*)0x7fff001fed95 = t271;
    *(uint8_t*)0x7fff001fed94 = t272;
    *(uint8_t*)0x7fff001fed93 = t273;
    *(uint8_t*)0x7fff001fed92 = t274;
    *(uint8_t*)0x7fff001fed91 = t275;
    *(uint64_t*)0x7fff001fed90 = v4270;

    // 0x1406a6aa3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t276;
    *(uint8_t*)0x7fff001fedae = t277;
    *(uint8_t*)0x7fff001fedad = t278;
    *(uint8_t*)0x7fff001fedac = t279;
    *(uint8_t*)0x7fff001fedab = t280;
    *(uint8_t*)0x7fff001fedaa = t281;
    *(uint8_t*)0x7fff001feda9 = t282;
    *(uint64_t*)0x7fff001feda8 = v4283;

    // 0x1406a6ab1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t283;
    *(uint8_t*)0x7fff001fed76 = t284;
    *(uint8_t*)0x7fff001fed75 = t285;
    *(uint8_t*)0x7fff001fed74 = t286;
    *(uint8_t*)0x7fff001fed73 = t287;
    *(uint8_t*)0x7fff001fed72 = t288;
    *(uint8_t*)0x7fff001fed71 = t289;
    *(uint64_t*)0x7fff001fed70 = v4296;

    // 0x1406a6ac8: mov qword ptr [rax + rcx], r15
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v4313;

    // 0x1406a6ad4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4330;

    // 0x1406a6ae3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4345;

    // 0x1406a6b00: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4366;

    // 0x1406a6b17: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4392;

    // 0x1406a6be9: movzx esi, sil
    *(bytes<0>*)<sym> = t290;
    *(bytes<0>*)<sym> = t291;

    // 0x1406a6bed: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t292;
    *(uint8_t*)0x7fff001fee1e = t293;
    *(uint8_t*)0x7fff001fee1d = t294;
    *(uint8_t*)0x7fff001fee1c = t295;
    *(uint8_t*)0x7fff001fee1b = t296;
    *(uint8_t*)0x7fff001fee1a = t297;
    *(uint8_t*)0x7fff001fee19 = t298;
    *(uint64_t*)0x7fff001fee18 = v4640;

    // 0x1406a6c0d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4360;

    // 0x1406a6c42: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x887732a0f5b04807;

    // 0x1406a6c7a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4809;

    // 0x1406a6c91: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t299;
    *(uint8_t*)0x7fff001fedde = t300;
    *(uint8_t*)0x7fff001feddd = t301;
    *(uint8_t*)0x7fff001feddc = t302;
    *(uint8_t*)0x7fff001feddb = t303;
    *(uint8_t*)0x7fff001fedda = t304;
    *(uint8_t*)0x7fff001fedd9 = t305;
    *(uint64_t*)0x7fff001fedd8 = v4657;

    // 0x1406a6d57: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t306;
    *(uint8_t*)0x7fff001fedd6 = t307;
    *(uint8_t*)0x7fff001fedd5 = t308;
    *(uint8_t*)0x7fff001fedd4 = t309;
    *(uint8_t*)0x7fff001fedd3 = t310;
    *(uint8_t*)0x7fff001fedd2 = t311;
    *(uint8_t*)0x7fff001fedd1 = t312;
    *(uint64_t*)0x7fff001fedd0 = v5086;

    // 0x1406a6d70: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5111;

    // 0x1406a6db5: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5179;

    // 0x1406a6dd4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa2ac7db3f45d6a47;

    // 0x1406a6e35: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5280;

    // 0x1406a6e67: movzx ecx, cl
    *(bytes<0>*)<sym> = t290;
    *(bytes<0>*)<sym> = t313;

    // 0x1406a6e71: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v5445;

    // 0x1406a6ed4: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t321;
    *(uint8_t*)0x7fff001fee46 = t322;
    *(uint8_t*)0x7fff001fee45 = t323;
    *(uint8_t*)0x7fff001fee44 = t324;
    *(uint8_t*)0x7fff001fee43 = t325;
    *(uint8_t*)0x7fff001fee42 = t326;
    *(uint8_t*)0x7fff001fee41 = t327;
    *(uint64_t*)0x7fff001fee40 = v5464;

    // 0x1406a6ed8: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
    *(uint64_t*)0x7fff001fee48 = v5596;

    // 0x1406a6f0a: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
    *(uint64_t*)0x7fff001fee70 = v5671;

    // 0x1406a6f33: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a6f40: cmp r11, r15
    *(bytes<0>*)<sym> = v5714;

    // 0x1406a6f61: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t342;
    *(uint8_t*)0x7fff001fef2e = t343;
    *(uint8_t*)0x7fff001fef2d = t344;
    *(uint8_t*)0x7fff001fef2c = t345;
    *(uint8_t*)0x7fff001fef2b = t346;
    *(uint8_t*)0x7fff001fef2a = t347;
    *(uint8_t*)0x7fff001fef29 = t348;
    *(uint64_t*)0x7fff001fef28 = v5805;

    // 0x1406a6fa1: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
    *(uint64_t*)0x7fff001fef30 = v5867;

    // 0x1406a6fc1: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
    *(uint64_t*)0x7fff001fef40 = v5902;

    // 0x1406a7014: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v6019;

    // 0x1406a707f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v6132;

    // 0x1406a708e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6151;

    // 0x1403b49c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403b49cc;

    // 0x1403b49d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1403b49d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t377;
    *(uint8_t*)0x7fff001feff6 = t378;
    *(uint8_t*)0x7fff001feff5 = t379;
    *(uint8_t*)0x7fff001feff4 = t380;
    *(uint8_t*)0x7fff001feff3 = t381;
    *(uint8_t*)0x7fff001feff2 = t382;
    *(uint8_t*)0x7fff001feff1 = t383;
    *(uint64_t*)0x7fff001feff0 = v6412;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t384;
    *(uint8_t*)0x7fff001fefee = t385;
    *(uint8_t*)0x7fff001fefed = t386;
    *(uint8_t*)0x7fff001fefec = t387;
    *(uint8_t*)0x7fff001fefeb = t388;
    *(uint8_t*)0x7fff001fefea = t389;
    *(uint8_t*)0x7fff001fefe9 = t390;
    *(uint64_t*)0x7fff001fefe8 = v6420;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t391;
    *(uint8_t*)0x7fff001fefe6 = t392;
    *(uint8_t*)0x7fff001fefe5 = t393;
    *(uint8_t*)0x7fff001fefe4 = t394;
    *(uint8_t*)0x7fff001fefe3 = t395;
    *(uint8_t*)0x7fff001fefe2 = t396;
    *(uint8_t*)0x7fff001fefe1 = t397;
    *(uint64_t*)0x7fff001fefe0 = v6452;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t398;
    *(uint8_t*)0x7fff001fefde = t399;
    *(uint8_t*)0x7fff001fefdd = t400;
    *(uint8_t*)0x7fff001fefdc = t401;
    *(uint8_t*)0x7fff001fefdb = t402;
    *(uint8_t*)0x7fff001fefda = t403;
    *(uint8_t*)0x7fff001fefd9 = t404;
    *(uint64_t*)0x7fff001fefd8 = v6450;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;
```
