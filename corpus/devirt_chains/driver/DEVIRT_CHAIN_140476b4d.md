# Devirtualized pseudocode — chain driver_140476b4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476b4d` |
| seed | `0xbf371b3740c7803c` |
| insns_emulated | `3648` |
| expected_insns | `1009` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b432eb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 954 |
| raw mem_writes | 6256 |
| stmts after lifting | 2140 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 712 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x7fff001ff130
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b432ed
```

## CSE common sub-expressions

```
    t1 = (v5204 ^ v5202)
    t2 = (v5206 * v5202)
    t3 = (v5217 >> 0x3c)
    t4 = (v5226 >> 0x20)
    t5 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
    t6 = (v5235 ^ v5213)
    t7 = (v5251 ^ v5249)
    t8 = (v5253 * v5249)
    t9 = (v5264 >> 0x3c)
   t10 = (v5273 >> 0x20)
   t11 = (v5275 >> (zext<64>(extract<7:0>(v5266)) & 0x3f))
   t12 = (v5242 * v5202)
   t13 = (v5282 ^ v5260)
   t14 = (v5293 * v5249)
   t15 = (v5289 ^ v5300)
   t16 = (v5313 ^ v5311)
   t17 = (v5315 * v5311)
   t18 = (v5326 >> 0x3c)
   t19 = (v5335 >> 0x20)
   t20 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t21 = (v5351 ^ v5304)
   t22 = (v5344 ^ v5322)
   t23 = (v5360 * v5311)
   t24 = (v5367 ^ v5300)
   t25 = (v5378 ^ v5371)
   t26 = (v5380 | v5353)
   t27 = concat(extract<63:8>(v5425), ((v5430 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5425), (((v5430 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v5443 ^ v5441)
   t30 = (v5458 * v5441)
   t31 = (v5469 >> 0x3c)
   t32 = (v5478 >> 0x20)
   t33 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t34 = (v5487 ^ v5465)
   t35 = (v5494 * v5441)
   t36 = (v5501 ^ v5300)
   t37 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t38 = (v5535 ^ v5533)
   t39 = (v5537 * v5533)
   t40 = (v5548 >> 0x3c)
   t41 = (v5557 >> 0x20)
   t42 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t43 = zext<?>(v5574)
   t44 = zext<?>(v5577)
   t45 = (v5566 ^ v5544)
   t46 = (v5587 * v5533)
   t47 = (v5594 ^ v5300)
   t48 = (v5598 - v5194)
   t49 = (v5605 - v5421)
   t50 = (v5621 + v5613)
   t51 = (v5623 * v5585)
   t52 = (v5421 + v5820)
   t53 = (v5846 + v5194)
   t54 = (v5856 - v5848)
   t55 = (v6066 - v5820)
   t56 = (v6090 + v6082)
   t57 = (v5848 + v4328)
   t58 = (v6116 + v6108)
   t59 = -(v6179)
   t60 = (v6193 * v6179)
   t61 = (v6195 - v6189)
   t62 = (v6207 + v6189)
   t63 = (v6211 + v6179)
   t64 = -(v6211)
   t65 = (v6229 - v6179)
   t66 = (v6301 | v6303)
   t67 = (v6231 + v6323)
   t68 = (v6325 * v6305)
   t69 = (v6219 + v6327)
   t70 = (v6231 - v6327)
   t71 = (v6221 - v6327)
   t72 = (v6434 + v6427)
   t73 = (v6585 | v6587)
   t74 = (v6589 | v6557)
   t75 = (v6575 + v6603)
   t76 = (v6596 * v6605)
   t77 = (v6611 * v6603)
   t78 = (v6613 + v6575)
   t79 = (v6617 - v6607)
   t80 = (v6607 + v6566)
   t81 = (v6641 + v6633)
   t82 = (v6516 ^ v4419)
   t83 = (v6679 - v6672)
   t84 = (v6689 | v6583)
   t85 = (v6681 * v6705)
   t86 = (v6712 + v6672)
   t87 = (v6746 - v6672)
   t88 = (v6748 * v6705)
   t89 = (v6756 + v6672)
   t90 = -(v7115)
   t91 = (v7139 * v7115)
   t92 = (v7141 - v7135)
   t93 = (v7153 + v7135)
   t94 = (v7115 + v7157)
   t95 = (v7182 | v7189)
   t96 = (v7191 | v7173)
   t97 = (v7173 | v7189)
   t98 = -(v7157)
   t99 = (v7212 * v7205)
  t100 = (v7220 + v7165)
  t101 = (v7315 * v7342)
  t102 = (v7334 - v7344)
  t103 = (v7356 + v7348)
  t104 = -(v7344)
  t105 = (v7439 - v7441)
  t106 = (v7198 * v7443)
  t107 = (v7451 + v7441)
  t108 = (v6427 - v7474)
  t109 = (v7490 * v7474)
  t110 = (v7537 * v6705)
  t111 = (v7601 - v7597)
  t112 = (v7617 + v7609)
  t113 = (v7619 * v7342)
  t114 = (v7627 + v7597)
  t115 = (v7589 - v7631)
  t116 = -(v7631)
  t117 = (v7805 * v5585)
  t118 = (v7795 - v7813)
  t119 = (v7825 + v7817)
  t120 = (v7839 + v7847)
  t121 = (v7877 + v7813)
  t122 = (v7901 + v6160)
  t123 = (v7917 + v7909)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v4341)
  t209 = extract<55:48>(v4341)
  t210 = extract<47:40>(v4341)
  t211 = extract<39:32>(v4341)
  t212 = extract<31:24>(v4341)
  t213 = extract<23:16>(v4341)
  t214 = extract<15:8>(v4341)
  t215 = extract<63:56>(v4354)
  t216 = extract<55:48>(v4354)
  t217 = extract<47:40>(v4354)
  t218 = extract<39:32>(v4354)
  t219 = extract<31:24>(v4354)
  t220 = extract<23:16>(v4354)
  t221 = extract<15:8>(v4354)
  t222 = extract<63:56>(v4367)
  t223 = extract<55:48>(v4367)
  t224 = extract<47:40>(v4367)
  t225 = extract<39:32>(v4367)
  t226 = extract<31:24>(v4367)
  t227 = extract<23:16>(v4367)
  t228 = extract<15:8>(v4367)
  t229 = extract<63:56>(v4380)
  t230 = extract<55:48>(v4380)
  t231 = extract<47:40>(v4380)
  t232 = extract<39:32>(v4380)
  t233 = extract<31:24>(v4380)
  t234 = extract<23:16>(v4380)
  t235 = extract<15:8>(v4380)
  t236 = extract<63:56>(v4393)
  t237 = extract<55:48>(v4393)
  t238 = extract<47:40>(v4393)
  t239 = extract<39:32>(v4393)
  t240 = extract<31:24>(v4393)
  t241 = extract<23:16>(v4393)
  t242 = extract<15:8>(v4393)
  t243 = extract<63:56>(v4406)
  t244 = extract<55:48>(v4406)
  t245 = extract<47:40>(v4406)
  t246 = extract<39:32>(v4406)
  t247 = extract<31:24>(v4406)
  t248 = extract<23:16>(v4406)
  t249 = extract<15:8>(v4406)
  t250 = extract<63:56>(v4419)
  t251 = extract<55:48>(v4419)
  t252 = extract<47:40>(v4419)
  t253 = extract<39:32>(v4419)
  t254 = extract<31:24>(v4419)
  t255 = extract<23:16>(v4419)
  t256 = extract<15:8>(v4419)
  t257 = extract<63:56>(v4434)
  t258 = extract<55:48>(v4434)
  t259 = extract<47:40>(v4434)
  t260 = extract<39:32>(v4434)
  t261 = extract<31:24>(v4434)
  t262 = extract<23:16>(v4434)
  t263 = extract<15:8>(v4434)
  t264 = extract<63:56>(v4432)
  t265 = extract<55:48>(v4432)
  t266 = extract<47:40>(v4432)
  t267 = extract<39:32>(v4432)
  t268 = extract<31:24>(v4432)
  t269 = extract<23:16>(v4432)
  t270 = extract<15:8>(v4432)
  t271 = (v5505 - v5512)
  t272 = (((v5430 == 1) ? 0x1 : 0x0) & 0x1)
  t273 = zext<?>(v5573)
  t274 = (extract<31:0>(v5531) & v5574)
  t275 = extract<63:56>(v5585)
  t276 = extract<55:48>(v5585)
  t277 = extract<47:40>(v5585)
  t278 = extract<39:32>(v5585)
  t279 = extract<31:24>(v5577)
  t280 = extract<23:16>(v5577)
  t281 = extract<15:8>(v5577)
  t282 = extract<63:56>(v6160)
  t283 = extract<55:48>(v6160)
  t284 = extract<47:40>(v6160)
  t285 = extract<39:32>(v6160)
  t286 = extract<31:24>(v6160)
  t287 = extract<23:16>(v6160)
  t288 = extract<15:8>(v6160)
  t289 = extract<63:56>(v6305)
  t290 = extract<55:48>(v6305)
  t291 = extract<47:40>(v6305)
  t292 = extract<39:32>(v6305)
  t293 = extract<31:24>(v6305)
  t294 = extract<23:16>(v6305)
  t295 = extract<15:8>(v6305)
  t296 = extract<63:56>(v6705)
  t297 = extract<55:48>(v6705)
  t298 = extract<47:40>(v6705)
  t299 = extract<39:32>(v6705)
  t300 = extract<31:24>(v6705)
  t301 = extract<23:16>(v6705)
  t302 = extract<15:8>(v6705)
  t303 = extract<63:56>(v6727)
  t304 = extract<55:48>(v6727)
  t305 = extract<47:40>(v6727)
  t306 = extract<39:32>(v6727)
  t307 = extract<31:24>(v6727)
  t308 = extract<23:16>(v6727)
  t309 = extract<15:8>(v6727)
  t310 = extract<63:56>(v6760)
  t311 = extract<55:48>(v6760)
  t312 = extract<47:40>(v6760)
  t313 = extract<39:32>(v6760)
  t314 = extract<31:24>(v6760)
  t315 = extract<23:16>(v6760)
  t316 = extract<15:8>(v6760)
  t317 = extract<63:56>(v7021)
  t318 = extract<55:48>(v7021)
  t319 = extract<47:40>(v7021)
  t320 = extract<39:32>(v7021)
  t321 = extract<31:24>(v7021)
  t322 = extract<23:16>(v7021)
  t323 = extract<15:8>(v7021)
  t324 = extract<63:56>(v6495)
  t325 = extract<55:48>(v6495)
  t326 = extract<47:40>(v6495)
  t327 = extract<39:32>(v6495)
  t328 = extract<31:24>(v6495)
  t329 = extract<23:16>(v6495)
  t330 = extract<15:8>(v6495)
  t331 = extract<63:56>(v7045)
  t332 = extract<55:48>(v7045)
  t333 = extract<47:40>(v7045)
  t334 = extract<39:32>(v7045)
  t335 = extract<31:24>(v7045)
  t336 = extract<23:16>(v7045)
  t337 = extract<15:8>(v7045)
  t338 = extract<63:56>(v6664)
  t339 = extract<55:48>(v6664)
  t340 = extract<47:40>(v6664)
  t341 = extract<39:32>(v6664)
  t342 = extract<31:24>(v6664)
  t343 = extract<23:16>(v6664)
  t344 = extract<15:8>(v6664)
  t345 = extract<63:56>(v7071)
  t346 = extract<55:48>(v7071)
  t347 = extract<47:40>(v7071)
  t348 = extract<39:32>(v7071)
  t349 = extract<31:24>(v7071)
  t350 = extract<23:16>(v7071)
  t351 = extract<15:8>(v7071)
  t352 = extract<63:56>(v7224)
  t353 = extract<55:48>(v7224)
  t354 = extract<47:40>(v7224)
  t355 = extract<39:32>(v7224)
  t356 = extract<31:24>(v7224)
  t357 = extract<23:16>(v7224)
  t358 = extract<15:8>(v7224)
  t359 = extract<63:56>(v7418)
  t360 = extract<55:48>(v7418)
  t361 = extract<47:40>(v7418)
  t362 = extract<39:32>(v7418)
  t363 = extract<31:24>(v7418)
  t364 = extract<23:16>(v7418)
  t365 = extract<15:8>(v7418)
  t366 = extract<63:56>(v7455)
  t367 = extract<55:48>(v7455)
  t368 = extract<47:40>(v7455)
  t369 = extract<39:32>(v7455)
  t370 = extract<31:24>(v7455)
  t371 = extract<23:16>(v7455)
  t372 = extract<15:8>(v7455)
  t373 = extract<63:56>(v7516)
  t374 = extract<55:48>(v7516)
  t375 = extract<47:40>(v7516)
  t376 = extract<39:32>(v7516)
  t377 = extract<31:24>(v7516)
  t378 = extract<23:16>(v7516)
  t379 = extract<15:8>(v7516)
  t380 = extract<63:56>(v7549)
  t381 = extract<55:48>(v7549)
  t382 = extract<47:40>(v7549)
  t383 = extract<39:32>(v7549)
  t384 = extract<31:24>(v7549)
  t385 = extract<23:16>(v7549)
  t386 = extract<15:8>(v7549)
  t387 = extract<63:56>(v7687)
  t388 = extract<55:48>(v7687)
  t389 = extract<47:40>(v7687)
  t390 = extract<39:32>(v7687)
  t391 = extract<31:24>(v7687)
  t392 = extract<23:16>(v7687)
  t393 = extract<15:8>(v7687)
  t394 = extract<7:0>(v7987)
  t395 = (0x2 * extract<7:0>(v7987))
  t396 = (0x3 * extract<7:0>(v7987))
  t397 = (0x4 * extract<7:0>(v7987))
  t398 = (0x5 * extract<7:0>(v7987))
  t399 = (0x6 * extract<7:0>(v7987))
  t400 = (0x7 * extract<7:0>(v7987))
  t401 = (0x8 * extract<7:0>(v7987))
  t402 = (0x9 * extract<7:0>(v7987))
  t403 = (0xa * extract<7:0>(v7987))
  t404 = (0xb * extract<7:0>(v7987))
  t405 = (0xc * extract<7:0>(v7987))
  t406 = (0xd * extract<7:0>(v7987))
  t407 = (0xe * extract<7:0>(v7987))
  t408 = (0xf * extract<7:0>(v7987))
  t409 = (0x10 * extract<7:0>(v7987))
  t410 = (0x11 * extract<7:0>(v7987))
  t411 = (0x12 * extract<7:0>(v7987))
  t412 = (0x13 * extract<7:0>(v7987))
  t413 = (0x14 * extract<7:0>(v7987))
  t414 = (0x15 * extract<7:0>(v7987))
  t415 = (0x16 * extract<7:0>(v7987))
  t416 = (0x17 * extract<7:0>(v7987))
  t417 = (0x18 * extract<7:0>(v7987))
  t418 = (0x19 * extract<7:0>(v7987))
  t419 = (0x1a * extract<7:0>(v7987))
  t420 = (0x1b * extract<7:0>(v7987))
  t421 = (0x1c * extract<7:0>(v7987))
  t422 = (0x1d * extract<7:0>(v7987))
  t423 = (0x1e * extract<7:0>(v7987))
  t424 = (0x1f * extract<7:0>(v7987))
  t425 = (0x20 * extract<7:0>(v7987))
  t426 = (0x21 * extract<7:0>(v7987))
  t427 = (0x22 * extract<7:0>(v7987))
  t428 = (0x23 * extract<7:0>(v7987))
  t429 = (0x24 * extract<7:0>(v7987))
  t430 = (0x25 * extract<7:0>(v7987))
  t431 = (0x26 * extract<7:0>(v7987))
  t432 = (0x27 * extract<7:0>(v7987))
  t433 = (0x28 * extract<7:0>(v7987))
  t434 = (0x29 * extract<7:0>(v7987))
  t435 = (0x2a * extract<7:0>(v7987))
  t436 = (0x2b * extract<7:0>(v7987))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff6d40: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bffb4f: mov rbp, rsp
    rbp = v2783;

    // 0x141bffb59: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141bffb61: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bffb69: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x141bffba0: mov rdx, rcx
    rdx = v2807;

    // 0x141bffba3: mov rdi, rcx
    rdi = v2807;

    // 0x141bffba6: xor rdx, rax
    rdx = v2843;

    // 0x141bffbad: mov rcx, rdx
    rcx = v2856;

    // 0x141bffbb4: mov rsi, rdx
    rsi = v2856;

    // 0x141bffbc8: mov r8, rsi
    r8 = v2900;

    // 0x141bffbd5: mov rdx, rdi
    rdx = v2847;

    // 0x141bffbd8: xor rdx, rax
    rdx = v2906;

    // 0x141bffbdf: mov rcx, rdx
    rcx = v2917;

    // 0x141bffbe6: mov rsi, rdx
    rsi = v2917;

    // 0x141bffbfa: mov r14, r8
    r14 = v2904;

    // 0x141bffc14: mov rsi, rdi
    rsi = v2847;

    // 0x141bffc1e: xor rsi, rax
    rsi = v2975;

    // 0x141bffc25: mov rcx, rsi
    rcx = v2997;

    // 0x141bffc2c: mov r8, rsi
    r8 = v2997;

    // 0x141bffc53: or rcx, rdx
    rcx = v2968;

    // 0x141bffc63: mov rsi, rdi
    rsi = v2847;

    // 0x141bffc66: xor rsi, rdx
    rsi = v3080;

    // 0x141bffc6d: mov rcx, rsi
    rcx = v3091;

    // 0x141bffc74: mov r8, rsi
    r8 = v3091;

    // 0x141bffca3: imul rdi, rcx
    rdi = v3120;

    // 0x141bffca7: mov r13, rcx
    r13 = v3154;

    // 0x141bffce7: mov rax, rcx
    rax = v3184;

    // 0x141bffd01: imul r11, rdx
    r11 = v3270;

    // 0x141bffd19: mov r14, r8
    r14 = v3301;

    // 0x141bffd1f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x141bffd23: mov r8, qword ptr [rsi + 0xa8]
    r8 = v2315;

    // 0x141bffd2a: mov rsi, r8
    rsi = v3315;

    // 0x141bffd2d: mov rbx, r8
    rbx = v3315;

    // 0x141bffd40: mov r9, rsi
    r9 = v3321;

    // 0x141bffd6a: add rdi, r8
    rdi = v3393;

    // 0x141bffd95: imul r12, r13
    r12 = v3443;

    // 0x141bffd9c: imul rdi, rdx
    rdi = v3474;

    // 0x141bffdd0: mov rdi, r14
    rdi = v3303;

    // 0x141bffdd7: add r12, rcx
    r12 = v3545;

    // 0x141bffe10: mov rcx, rbx
    rcx = v3319;

    // 0x141bffe2d: imul rsi, r13
    rsi = v3637;

    // 0x141bffe4e: imul r14, qword ptr [rbp - 8]
    r14 = v3679;

    // 0x141bffe6d: imul rsi, rax
    rsi = v3718;

    // 0x141bffe81: mov rdx, rax
    rdx = v3768;

    // 0x141bffe8f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2847;

    // 0x141bffe96: mov r10, rcx
    r10 = v3796;

    // 0x141bffec3: mov r13, rsi
    r13 = v3856;

    // 0x141bffed5: add r13, rax
    r13 = v3869;

    // 0x141bffedf: mov rbx, rdx
    rbx = v3892;

    // 0x141bffee6: add rbx, r13
    rbx = v3884;

    // 0x141bfff2c: mov r15, rdi
    r15 = v3922;

    // 0x141bfff81: mov r10, qword ptr [rbp - 0x88]
    r10 = v2847;

    // 0x141bfff88: mov rax, r10
    rax = v4123;

    // 0x141bfffa8: mov rcx, rdi
    rcx = v3922;

    // 0x141bfffee: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x141bffff2: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x141bffffc: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x141c00004: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x141c0000c: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x141c00014: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x141c0001f: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x141c0002d: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x141c0003b: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x141c00049: mov rbx, qword ptr [rdx + 0x158]
    rbx = v2059;

    // 0x141c00050: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x141c0005e: mov r9, qword ptr [rdx + 0x198]
    r9 = v2729;

    // 0x141c0006f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3405;

    // 0x141c00088: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3570;

    // 0x141c000bb: mov rax, qword ptr [rbp - 0xb0]
    rax = v2805;

    // 0x141c000c2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3838;

    // 0x141c000e3: mov r12, qword ptr [rbp - 0x78]
    r12 = v2809;

    // 0x141c000ed: mov r13, qword ptr [rbp - 0x30]
    r13 = v3184;

    // 0x141c000f1: imul rdx, r13
    rdx = v4563;

    // 0x141c0011a: add rax, rsi
    rax = v4624;

    // 0x141c0011d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3821;

    // 0x141c0012f: mov rdx, r9
    rdx = v4447;

    // 0x141c00139: mov rcx, rdx
    rcx = v4668;

    // 0x141c00140: mov rsi, rdx
    rsi = v4668;

    // 0x141c00154: mov r8, r9
    r8 = v4447;

    // 0x141c00157: mov r11, r9
    r11 = v4447;

    // 0x141c00161: mov rcx, r8
    rcx = v4710;

    // 0x141c00168: mov r9, r8
    r9 = v4710;

    // 0x141c0019a: mov rdi, r11
    rdi = v4701;

    // 0x141c001a4: mov rcx, rdi
    rcx = v4789;

    // 0x141c001ab: mov r8, rdi
    r8 = v4789;

    // 0x141c001d6: mov r8, r11
    r8 = v4701;

    // 0x141c001e7: mov rcx, r8
    rcx = v4867;

    // 0x141c001ee: mov r9, r8
    r9 = v4867;

    // 0x141c00222: mov r8, r11
    r8 = v4701;

    // 0x141c0022c: mov rcx, r8
    rcx = v4950;

    // 0x141c00233: mov r9, r8
    r9 = v4950;

    // 0x141c00262: mov rcx, qword ptr [rbp - 8]
    rcx = v3203;

    // 0x141c00268: mov r9, rax
    r9 = v5031;

    // 0x141c0026f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3165;

    // 0x141c00283: mov rsi, r10
    rsi = v4123;

    // 0x141c00286: xor rsi, rax
    rsi = v5071;

    // 0x141c0028d: mov rcx, rsi
    rcx = v5082;

    // 0x141c00294: mov r8, rsi
    r8 = v5082;

    // 0x141c0029b: shr r8, cl
    r8 = v5097;

    // 0x141c002b7: sub rcx, rdx
    rcx = v5140;

    // 0x141c002c1: imul rcx, r9
    rcx = v5150;

    // 0x141c002c5: add rcx, rdx
    rcx = v5158;

    // 0x141c002c8: mov rdx, r8
    rdx = v5122;

    // 0x141c002db: imul rax, rdi
    rax = v5182;

    // 0x141c002ec: mov rdi, rbx
    rdi = v4432;

    // 0x141c002ef: xor rdi, rsi
    rdi = t1;

    // 0x141c002f2: imul rdi, rsi
    rdi = t2;

    // 0x141c002f6: mov rcx, rdi
    rcx = v5213;

    // 0x141c002f9: shr rcx, 0x3c
    rcx = t3;

    // 0x141c002fd: mov rdx, rdi
    rdx = v5213;

    // 0x141c00300: shr rdx, 0x20
    rdx = t4;

    // 0x141c00304: shr rdx, cl
    rdx = t5;

    // 0x141c00307: xor rdx, rdi
    rdx = t6;

    // 0x141c00314: mov r9, rbx
    r9 = v4432;

    // 0x141c00317: xor r9, rdi
    r9 = t7;

    // 0x141c0031a: imul r9, rdi
    r9 = t8;

    // 0x141c0031e: mov rcx, r9
    rcx = v5260;

    // 0x141c00321: shr rcx, 0x3c
    rcx = t9;

    // 0x141c00325: mov r8, r9
    r8 = v5260;

    // 0x141c00328: shr r8, 0x20
    r8 = t10;

    // 0x141c0032c: shr r8, cl
    r8 = t11;

    // 0x141c0032f: imul rdx, rsi
    rdx = t12;

    // 0x141c00333: xor r8, r9
    r8 = t13;

    // 0x141c00336: imul r8, rdi
    r8 = t14;

    // 0x141c0033a: xor rdx, r8
    rdx = t15;

    // 0x141c00347: mov rdi, rbx
    rdi = v4432;

    // 0x141c0034a: xor rdi, rsi
    rdi = t16;

    // 0x141c0034d: imul rdi, rsi
    rdi = t17;

    // 0x141c00351: mov rcx, rdi
    rcx = v5322;

    // 0x141c00354: shr rcx, 0x3c
    rcx = t18;

    // 0x141c00358: mov r9, rdi
    r9 = v5322;

    // 0x141c0035b: shr r9, 0x20
    r9 = t19;

    // 0x141c0035f: shr r9, cl
    r9 = t20;

    // 0x141c0036c: xor rcx, rdx
    rcx = t21;

    // 0x141c0036f: xor r9, rdi
    r9 = t22;

    // 0x141c00372: imul r9, rsi
    r9 = t23;

    // 0x141c00376: xor r9, r8
    r9 = t24;

    // 0x141c00383: xor rdx, r9
    rdx = t25;

    // 0x141c00389: mov rdi, r13
    rdi = v4590;

    // 0x141c003a4: imul r9, rsi
    r9 = v5400;

    // 0x141c003a8: or rdx, rcx
    rdx = t26;

    // 0x141c003ab: sete dl
    rdx = t27;

    // 0x141c003ae: and dl, dil
    rdx = t28;

    // 0x141c003bb: mov rdi, rbx
    rdi = v4432;

    // 0x141c003be: mov r11, rbx
    r11 = v4432;

    // 0x141c003c8: xor rdi, rsi
    rdi = t29;

    // 0x141c003cb: imul rdi, rsi
    rdi = t30;

    // 0x141c003cf: mov rcx, rdi
    rcx = v5465;

    // 0x141c003d2: shr rcx, 0x3c
    rcx = t31;

    // 0x141c003d6: mov r10, rdi
    r10 = v5465;

    // 0x141c003d9: shr r10, 0x20
    r10 = t32;

    // 0x141c003dd: shr r10, cl
    r10 = t33;

    // 0x141c003e0: xor r10, rdi
    r10 = t34;

    // 0x141c003e3: imul r10, rsi
    r10 = t35;

    // 0x141c003e7: xor r10, r8
    r10 = t36;

    // 0x141c003f9: sete sil
    rsi = t37;

    // 0x141c003fd: mov rbx, rsi
    rbx = v5529;

    // 0x141c0040a: mov rdi, r11
    rdi = v5445;

    // 0x141c0040d: xor rdi, rsi
    rdi = t38;

    // 0x141c00410: imul rdi, rsi
    rdi = t39;

    // 0x141c00414: mov rcx, rdi
    rcx = v5544;

    // 0x141c00417: shr rcx, 0x3c
    rcx = t40;

    // 0x141c0041b: mov r10, rdi
    r10 = v5544;

    // 0x141c0041e: shr r10, 0x20
    r10 = t41;

    // 0x141c00422: shr r10, cl
    r10 = t42;

    // 0x141c00425: movzx ecx, dl
    rcx = t43;

    // 0x141c00428: and ebx, ecx
    rbx = t44;

    // 0x141c0042a: mov r13, rbx
    r13 = v5578;

    // 0x141c0042d: xor r10, rdi
    r10 = t45;

    // 0x141c00430: imul r10, rsi
    r10 = t46;

    // 0x141c00434: xor r10, r8
    r10 = t47;

    // 0x141c00437: sub r10, rax
    r10 = t48;

    // 0x141c0043a: sub r10, r9
    r10 = t49;

    // 0x141c00447: add rdx, r10
    rdx = t50;

    // 0x141c00454: mov r10, qword ptr [rbp - 0x38]
    r10 = v4470;

    // 0x141c00458: mov r8, r10
    r8 = v5633;

    // 0x141c0045b: xor r8, rdi
    r8 = v5631;

    // 0x141c00462: mov rcx, r8
    rcx = v5644;

    // 0x141c00469: mov rsi, r8
    rsi = v5644;

    // 0x141c0047d: mov r14, r10
    r14 = v5633;

    // 0x141c00480: mov rbx, r10
    rbx = v5633;

    // 0x141c00483: xor r14, r11
    r14 = v5673;

    // 0x141c0048a: mov rcx, r14
    rcx = v5686;

    // 0x141c00491: mov r10, r14
    r10 = v5686;

    // 0x141c004c3: mov r8, rbx
    r8 = v5677;

    // 0x141c004c6: xor r8, rsi
    r8 = v5753;

    // 0x141c004cd: mov rcx, r8
    rcx = v5764;

    // 0x141c004d4: mov r11, r8
    r11 = v5764;

    // 0x141c004f5: imul rdx, r13
    rdx = t51;

    // 0x141c00500: mov r11, qword ptr [rbp - 0x18]
    r11 = v3303;

    // 0x141c00507: lea rsi, [r9 + rdx]
    rsi = t52;

    // 0x141c0050b: add rsi, rax
    rsi = t53;

    // 0x141c00518: sub r14, rsi
    r14 = t54;

    // 0x141c0053b: mov r11, rbx
    r11 = v5677;

    // 0x141c0053e: xor r11, rdi
    r11 = v5899;

    // 0x141c00545: mov rcx, r11
    rcx = v5910;

    // 0x141c0054c: mov r15, r11
    r15 = v5910;

    // 0x141c00573: mov r15, rdi
    r15 = v5974;

    // 0x141c00580: mov r11, rbx
    r11 = v5677;

    // 0x141c00583: xor r11, rdi
    r11 = v5978;

    // 0x141c0058a: mov rcx, r11
    rcx = v5989;

    // 0x141c00591: mov rbx, r11
    rbx = v5989;

    // 0x141c005b0: mov rcx, rbx
    rcx = v6038;

    // 0x141c005b9: sub rcx, rdx
    rcx = t55;

    // 0x141c005bc: sub rcx, r14
    rcx = v6074;

    // 0x141c005c9: add rax, rcx
    rax = t56;

    // 0x141c005cc: add rsi, qword ptr [rbp - 0xa0]
    rsi = t57;

    // 0x141c005d3: add rsi, r14
    rsi = v6100;

    // 0x141c005e0: add rcx, rsi
    rcx = t58;

    // 0x141c005e3: mov rsi, rcx
    rsi = v6118;

    // 0x141c005f3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4453;

    // 0x141c005fa: mov rdx, rbx
    rdx = v6149;

    // 0x141c00600: add rsi, rax
    rsi = v6126;

    // 0x141c00607: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4341;

    // 0x141c0060b: sub rdx, rcx
    rdx = t59;

    // 0x141c0060e: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6181;

    // 0x141c0061d: imul r11, rcx
    r11 = t60;

    // 0x141c00621: sub r11, rdx
    r11 = t61;

    // 0x141c00624: imul r11, qword ptr [rbp - 0x40]
    r11 = v6199;

    // 0x141c00629: add r11, rdx
    r11 = t62;

    // 0x141c0062c: lea rax, [r11 + rcx]
    rax = t63;

    // 0x141c00630: neg r11
    r11 = t64;

    // 0x141c00633: mov rsi, r11
    rsi = v6221;

    // 0x141c00636: sub rsi, rcx
    rsi = t65;

    // 0x141c00643: mov rdx, rbx
    rdx = v6149;

    // 0x141c00649: add rdx, rdx
    rdx = v6243;

    // 0x141c0064c: add r9, rbx
    r9 = v6239;

    // 0x141c0064f: mov rdi, r9
    rdi = v6258;

    // 0x141c00652: sub r9, rdx
    r9 = v6258;

    // 0x141c0065f: mov r8, rbx
    r8 = v6149;

    // 0x141c0066b: mov r10, r13
    r10 = v5585;

    // 0x141c0066e: mov r12, qword ptr [rbp - 8]
    r12 = v5408;

    // 0x141c00672: or r10, r12
    r10 = t66;

    // 0x141c00679: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4432;

    // 0x141c00680: lea rdx, [rsi + rcx]
    rdx = t67;

    // 0x141c00684: imul rdx, r10
    rdx = t68;

    // 0x141c00688: add rax, rdx
    rax = t69;

    // 0x141c0068b: mov r10, rbx
    r10 = v6149;

    // 0x141c0068e: mov r13, rbx
    r13 = v6149;

    // 0x141c006c5: sub rsi, rdx
    rsi = t70;

    // 0x141c006c8: sub r11, rdx
    r11 = t71;

    // 0x141c006cb: add rsi, r13
    rsi = t72;

    // 0x141c006ce: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5866;

    // 0x141c006d6: add rax, rsi
    rax = v6331;

    // 0x141c006d9: sub r11, rsi
    r11 = v6442;

    // 0x141c006e7: add r11, rax
    r11 = v6464;

    // 0x141c006f4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2809;

    // 0x141c00719: mov rsi, r12
    rsi = v6303;

    // 0x141c0071c: or rsi, rax
    rsi = v6555;

    // 0x141c00739: mov r12, qword ptr [rbp - 0x20]
    r12 = v5585;

    // 0x141c0073d: mov rdi, r12
    rdi = v6583;

    // 0x141c00740: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5053;

    // 0x141c00744: or rdi, rcx
    rdi = t73;

    // 0x141c00747: or rdi, rsi
    rdi = t74;

    // 0x141c0074a: mov r10, qword ptr [rbp - 0x60]
    r10 = v4367;

    // 0x141c0074e: lea r8, [rdx + r10]
    r8 = t75;

    // 0x141c00752: imul rdi, r8
    rdi = t76;

    // 0x141c00760: imul r9, r10
    r9 = t77;

    // 0x141c00764: add r9, rdx
    r9 = t78;

    // 0x141c00767: sub r9, rdi
    r9 = t79;

    // 0x141c0076a: add rdi, rax
    rdi = t80;

    // 0x141c00777: add r8, rdi
    r8 = t81;

    // 0x141c0077a: mov r10, r15
    r10 = v6020;

    // 0x141c0077d: or r10, rbx
    r10 = v6458;

    // 0x141c00784: add r8, r9
    r8 = v6643;

    // 0x141c00787: xor r14, qword ptr [rbp - 0xa8]
    r14 = t82;

    // 0x141c0078e: mov rax, qword ptr [rbp - 0x80]
    rax = v4354;

    // 0x141c00792: sub rax, r14
    rax = t83;

    // 0x141c00798: mov r15, rcx
    r15 = v6587;

    // 0x141c0079b: or rsi, r12
    rsi = t84;

    // 0x141c0079e: or rsi, r10
    rsi = v6698;

    // 0x141c007a1: imul rax, rsi
    rax = t85;

    // 0x141c007a9: add rax, r14
    rax = t86;

    // 0x141c007b0: mov rax, qword ptr [rbp - 0x28]
    rax = v4380;

    // 0x141c007b4: sub rax, r14
    rax = t87;

    // 0x141c007b7: imul rax, rsi
    rax = t88;

    // 0x141c007bb: add rax, r14
    rax = t89;

    // 0x141c007c2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4453;

    // 0x141c007d2: mov rdi, rsi
    rdi = v6779;

    // 0x141c00816: or rsi, rax
    rsi = v6897;

    // 0x141c0084a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x141c0084e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6160;

    // 0x141c0085b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6727;

    // 0x141c0086c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6760;

    // 0x141c0088d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4393;

    // 0x141c00894: sub rsi, rdx
    rsi = t90;

    // 0x141c00897: add rsi, rdi
    rsi = v7117;

    // 0x141c0089a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5031;

    // 0x141c0089e: imul rsi, rbx
    rsi = v7125;

    // 0x141c008ac: imul rcx, rdx
    rcx = t91;

    // 0x141c008b0: sub rcx, rsi
    rcx = t92;

    // 0x141c008b3: imul rcx, r15
    rcx = v7145;

    // 0x141c008b7: add rcx, rsi
    rcx = t93;

    // 0x141c008ba: add rdx, rcx
    rdx = t94;

    // 0x141c008bd: or r10, qword ptr [rbp - 8]
    r10 = v5408;

    // 0x141c008c1: mov rax, rbx
    rax = v7133;

    // 0x141c008c4: or rax, r15
    rax = v7180;

    // 0x141c008c7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5585;

    // 0x141c008cb: or rax, rsi
    rax = t95;

    // 0x141c008ce: or rax, r10
    rax = t96;

    // 0x141c008d1: or r10, rsi
    r10 = t97;

    // 0x141c008d4: neg rcx
    rcx = t98;

    // 0x141c008d7: imul rcx, r10
    rcx = t99;

    // 0x141c008db: add rcx, rdx
    rcx = t100;

    // 0x141c008f0: imul rdi, rbx
    rdi = v7243;

    // 0x141c008fe: imul rbx, rcx
    rbx = v7249;

    // 0x141c00906: mov rcx, r15
    rcx = v6696;

    // 0x141c00909: mov r10, qword ptr [rbp - 0x70]
    r10 = v6537;

    // 0x141c0090d: or r10, r15
    r10 = v6696;

    // 0x141c0091e: imul r12, r15
    r12 = v7279;

    // 0x141c00922: mov r11, qword ptr [rbp - 0x88]
    r11 = v2847;

    // 0x141c00949: mov rcx, r8
    rcx = v7299;

    // 0x141c0094c: sub rcx, r11
    rcx = v7303;

    // 0x141c0094f: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4523;

    // 0x141c00956: add r14, rcx
    r14 = v7313;

    // 0x141c00963: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2809;

    // 0x141c0096a: add r9, rcx
    r9 = v7327;

    // 0x141c0096d: mov r15, qword ptr [rbp - 0x58]
    r15 = v6305;

    // 0x141c00971: imul r14, r15
    r14 = t101;

    // 0x141c00975: sub r9, r14
    r9 = t102;

    // 0x141c00982: add rcx, r9
    rcx = t103;

    // 0x141c00985: add rdx, r11
    rdx = v7285;

    // 0x141c00988: add rdx, r14
    rdx = v7344;

    // 0x141c0098b: sub r8, r14
    r8 = t104;

    // 0x141c0098e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5866;

    // 0x141c00996: add rdx, rcx
    rdx = v7374;

    // 0x141c00999: sub r8, rcx
    r8 = v7382;

    // 0x141c0099c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6020;

    // 0x141c009a7: add r8, rdx
    r8 = v7396;

    // 0x141c009aa: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x141c009b5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4406;

    // 0x141c009bc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4701;

    // 0x141c009c3: sub rcx, rdx
    rcx = t105;

    // 0x141c009c6: imul rax, rcx
    rax = t106;

    // 0x141c009ca: add rax, rdx
    rax = t107;

    // 0x141c009d4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4419;

    // 0x141c009db: sub r13, rcx
    r13 = t108;

    // 0x141c009e2: mov r8, rsi
    r8 = v7390;

    // 0x141c009ef: imul rax, rcx
    rax = t109;

    // 0x141c009f3: add rcx, r13
    rcx = v7474;

    // 0x141c009f6: sub rax, r13
    rax = v7492;

    // 0x141c009fd: add rax, rcx
    rax = v7496;

    // 0x141c00a07: mov rax, qword ptr [rbp - 0x98]
    rax = v4432;

    // 0x141c00a0e: sub rax, r11
    rax = v7535;

    // 0x141c00a11: imul rax, qword ptr [rbp - 0x60]
    rax = t110;

    // 0x141c00a16: add rax, r11
    rax = v7545;

    // 0x141c00a34: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4434;

    // 0x141c00a3b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4470;

    // 0x141c00a3f: sub rdx, rsi
    rdx = v7585;

    // 0x141c00a42: imul r10, rdx
    r10 = v7589;

    // 0x141c00a46: sub rax, rsi
    rax = v7577;

    // 0x141c00a49: sub rax, r10
    rax = t111;

    // 0x141c00a56: add rcx, rax
    rcx = t112;

    // 0x141c00a59: imul rcx, r15
    rcx = t113;

    // 0x141c00a5d: add rcx, r10
    rcx = t114;

    // 0x141c00a60: add rsi, rcx
    rsi = v7631;

    // 0x141c00a63: sub rdx, rcx
    rdx = t115;

    // 0x141c00a66: neg rcx
    rcx = t116;

    // 0x141c00a6d: add rsi, rcx
    rsi = v7639;

    // 0x141c00a70: sub rdx, rcx
    rdx = v7647;

    // 0x141c00a77: add rdx, rsi
    rdx = v7667;

    // 0x141c00a81: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5122;

    // 0x141c00a85: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6038;

    // 0x141c00aa0: mov rdx, rcx
    rdx = v7728;

    // 0x141c00ab4: add rcx, rax
    rcx = v7740;

    // 0x141c00abe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7251;

    // 0x141c00ad2: imul rax, qword ptr [rbp - 8]
    rax = v7783;

    // 0x141c00ae7: imul rcx, qword ptr [rbp - 0x20]
    rcx = t117;

    // 0x141c00aec: sub rsi, rcx
    rsi = t118;

    // 0x141c00af9: add rdx, rsi
    rdx = t119;

    // 0x141c00b00: sub rsi, rdx
    rsi = v7817;

    // 0x141c00b0d: add rsi, r8
    rsi = t120;

    // 0x141c00b21: add rdi, rcx
    rdi = t121;

    // 0x141c00b24: add rdi, rdx
    rdi = v7885;

    // 0x141c00b27: add rdi, rsi
    rdi = v7893;

    // 0x141c00b2a: add rdi, qword ptr [rbp - 0x18]
    rdi = t122;

    // 0x141c00b38: add rax, rdi
    rax = t123;

    // 0x141c00b3b: mov r12, r14
    r12 = v7426;

    // 0x141c00b45: pop rbp
    rbp = v2057;

    // 0x140421007: mov rsp, r12
    rsp = v7927;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6495;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7045;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6664;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7071;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7224;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7418;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7455;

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
    rbx = v7516;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7549;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7687;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140421017: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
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
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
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
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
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

    // 0x140476b64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff6d51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff6d5f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140ff6d74: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xba;
    *(uint8_t*)0x7fff001fefe6 = 0xbd;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0xf4;
    *(uint8_t*)0x7fff001fefe3 = 0xe0;
    *(uint8_t*)0x7fff001fefe2 = 0x9a;
    *(uint8_t*)0x7fff001fefe1 = 0xf8;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141bffb4e: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bffb7e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141bffc17: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2847;

    // 0x141bffc40: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2964;

    // 0x141bffc96: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bffcb6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6877ccefe69e646;

    // 0x141bffcc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2c27283addbc204c;

    // 0x141bffcce: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3203;

    // 0x141bffcdc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2c27283addbc204b;

    // 0x141bffcea: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3184;

    // 0x141bffd12: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xccca3f041e7c82b0;

    // 0x141bffd5c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141bffd6d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3405;

    // 0x141bffd91: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3165;

    // 0x141bffdd3: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3303;

    // 0x141bffdda: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3570;

    // 0x141bffdeb: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3319;

    // 0x141bffe66: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xba;
    *(uint8_t*)0x7fff001fedbe = 0xbd;
    *(uint8_t*)0x7fff001fedbd = 0x2d;
    *(uint8_t*)0x7fff001fedbc = 0xf4;
    *(uint8_t*)0x7fff001fedbb = 0xe0;
    *(uint8_t*)0x7fff001fedba = 0x9a;
    *(uint8_t*)0x7fff001fedb9 = 0xf8;
    *(uint64_t*)0x7fff001fedb8 = v2809;

    // 0x141bffea7: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3821;

    // 0x141bffeb8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3838;

    // 0x141bffed1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3869;

    // 0x141bfff49: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfff50: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x2b41ec9;

    // 0x141bfffb1: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v3869;

    // 0x141bfffb8: cmp rdi, r13
    *(bytes<0>*)<sym> = v3922;

    // 0x141bfffd3: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfffeb: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x96a85;

    // 0x141bffff5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xdf;
    *(uint8_t*)0x7fff001fed96 = 0xc4;
    *(uint8_t*)0x7fff001fed95 = 0xd1;
    *(uint8_t*)0x7fff001fed94 = 0x11;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0x6e;
    *(uint8_t*)0x7fff001fed91 = 0x64;
    *(uint64_t*)0x7fff001fed90 = v4328;

    // 0x141c00000: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t208;
    *(uint8_t*)0x7fff001fedde = t209;
    *(uint8_t*)0x7fff001feddd = t210;
    *(uint8_t*)0x7fff001feddc = t211;
    *(uint8_t*)0x7fff001feddb = t212;
    *(uint8_t*)0x7fff001fedda = t213;
    *(uint8_t*)0x7fff001fedd9 = t214;
    *(uint64_t*)0x7fff001fedd8 = v4341;

    // 0x141c00008: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t215;
    *(uint8_t*)0x7fff001fedb6 = t216;
    *(uint8_t*)0x7fff001fedb5 = t217;
    *(uint8_t*)0x7fff001fedb4 = t218;
    *(uint8_t*)0x7fff001fedb3 = t219;
    *(uint8_t*)0x7fff001fedb2 = t220;
    *(uint8_t*)0x7fff001fedb1 = t221;
    *(uint64_t*)0x7fff001fedb0 = v4354;

    // 0x141c00010: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t222;
    *(uint8_t*)0x7fff001fedd6 = t223;
    *(uint8_t*)0x7fff001fedd5 = t224;
    *(uint8_t*)0x7fff001fedd4 = t225;
    *(uint8_t*)0x7fff001fedd3 = t226;
    *(uint8_t*)0x7fff001fedd2 = t227;
    *(uint8_t*)0x7fff001fedd1 = t228;
    *(uint64_t*)0x7fff001fedd0 = v4367;

    // 0x141c0001b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t229;
    *(uint8_t*)0x7fff001fee0e = t230;
    *(uint8_t*)0x7fff001fee0d = t231;
    *(uint8_t*)0x7fff001fee0c = t232;
    *(uint8_t*)0x7fff001fee0b = t233;
    *(uint8_t*)0x7fff001fee0a = t234;
    *(uint8_t*)0x7fff001fee09 = t235;
    *(uint64_t*)0x7fff001fee08 = v4380;

    // 0x141c00026: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t236;
    *(uint8_t*)0x7fff001fed76 = t237;
    *(uint8_t*)0x7fff001fed75 = t238;
    *(uint8_t*)0x7fff001fed74 = t239;
    *(uint8_t*)0x7fff001fed73 = t240;
    *(uint8_t*)0x7fff001fed72 = t241;
    *(uint8_t*)0x7fff001fed71 = t242;
    *(uint64_t*)0x7fff001fed70 = v4393;

    // 0x141c00034: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t243;
    *(uint8_t*)0x7fff001fed5e = t244;
    *(uint8_t*)0x7fff001fed5d = t245;
    *(uint8_t*)0x7fff001fed5c = t246;
    *(uint8_t*)0x7fff001fed5b = t247;
    *(uint8_t*)0x7fff001fed5a = t248;
    *(uint8_t*)0x7fff001fed59 = t249;
    *(uint64_t*)0x7fff001fed58 = v4406;

    // 0x141c00042: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t250;
    *(uint8_t*)0x7fff001fed8e = t251;
    *(uint8_t*)0x7fff001fed8d = t252;
    *(uint8_t*)0x7fff001fed8c = t253;
    *(uint8_t*)0x7fff001fed8b = t254;
    *(uint8_t*)0x7fff001fed8a = t255;
    *(uint8_t*)0x7fff001fed89 = t256;
    *(uint64_t*)0x7fff001fed88 = v4419;

    // 0x141c00057: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t257;
    *(uint8_t*)0x7fff001fed56 = t258;
    *(uint8_t*)0x7fff001fed55 = t259;
    *(uint8_t*)0x7fff001fed54 = t260;
    *(uint8_t*)0x7fff001fed53 = t261;
    *(uint8_t*)0x7fff001fed52 = t262;
    *(uint8_t*)0x7fff001fed51 = t263;
    *(uint64_t*)0x7fff001fed50 = v4434;

    // 0x141c00077: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4453;

    // 0x141c00090: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4470;

    // 0x141c000b4: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xb7;
    *(uint8_t*)0x7fff001fed66 = 0x50;
    *(uint8_t*)0x7fff001fed65 = 0x25;
    *(uint8_t*)0x7fff001fed64 = 0xaa;
    *(uint8_t*)0x7fff001fed63 = 0x16;
    *(uint8_t*)0x7fff001fed62 = 0xb4;
    *(uint8_t*)0x7fff001fed61 = 0x1e;
    *(uint64_t*)0x7fff001fed60 = v4523;

    // 0x141c00121: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v4636;

    // 0x141c001d9: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xd1;
    *(uint8_t*)0x7fff001fed6e = 0xda;
    *(uint8_t*)0x7fff001fed6d = 0x6b;
    *(uint8_t*)0x7fff001fed6c = 0x97;
    *(uint8_t*)0x7fff001fed6b = 0x27;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x8a;
    *(uint64_t*)0x7fff001fed68 = v4701;

    // 0x141c00253: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6cba5ed4bcaddc4c;

    // 0x141c0026b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5031;

    // 0x141c00275: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5053;

    // 0x141c002a9: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x15;
    *(uint8_t*)0x7fff001fedce = 0xc3;
    *(uint8_t*)0x7fff001fedcd = 0xef;
    *(uint8_t*)0x7fff001fedcc = 0x5d;
    *(uint8_t*)0x7fff001fedcb = 0x49;
    *(uint8_t*)0x7fff001fedca = 0xed;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v5122;

    // 0x141c003a0: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5408;

    // 0x141c003c1: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t264;
    *(uint8_t*)0x7fff001fed9e = t265;
    *(uint8_t*)0x7fff001fed9d = t266;
    *(uint8_t*)0x7fff001fed9c = t267;
    *(uint8_t*)0x7fff001fed9b = t268;
    *(uint8_t*)0x7fff001fed9a = t269;
    *(uint8_t*)0x7fff001fed99 = t270;
    *(uint64_t*)0x7fff001fed98 = v4432;

    // 0x141c003f6: cmp r10, rcx
    *(bytes<0>*)<sym> = t271;

    // 0x141c00425: movzx ecx, dl
    *(bytes<0>*)<sym> = t272;
    *(bytes<0>*)<sym> = t273;

    // 0x141c00428: and ebx, ecx
    *(bytes<0>*)<sym> = t274;

    // 0x141c004f9: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t275;
    *(uint8_t*)0x7fff001fee16 = t276;
    *(uint8_t*)0x7fff001fee15 = t277;
    *(uint8_t*)0x7fff001fee14 = t278;
    *(uint8_t*)0x7fff001fee13 = t279;
    *(uint8_t*)0x7fff001fee12 = t280;
    *(uint8_t*)0x7fff001fee11 = t281;
    *(uint64_t*)0x7fff001fee10 = v5585;

    // 0x141c0051f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5866;

    // 0x141c0056c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x65346f02c405b402;

    // 0x141c005ac: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x8d;
    *(uint8_t*)0x7fff001fede6 = 0x32;
    *(uint8_t*)0x7fff001fede5 = 0x8d;
    *(uint8_t*)0x7fff001fede4 = 0xfd;
    *(uint8_t*)0x7fff001fede3 = 0x72;
    *(uint8_t*)0x7fff001fede2 = 0xe5;
    *(uint8_t*)0x7fff001fede1 = 0x4a;
    *(uint64_t*)0x7fff001fede0 = v6038;

    // 0x141c00603: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t282;
    *(uint8_t*)0x7fff001fee1e = t283;
    *(uint8_t*)0x7fff001fee1d = t284;
    *(uint8_t*)0x7fff001fee1c = t285;
    *(uint8_t*)0x7fff001fee1b = t286;
    *(uint8_t*)0x7fff001fee1a = t287;
    *(uint8_t*)0x7fff001fee19 = t288;
    *(uint64_t*)0x7fff001fee18 = v6160;

    // 0x141c00675: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v6305;

    // 0x141c006a3: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c006ad: cmp rdi, r8
    *(bytes<0>*)<sym> = v6287;

    // 0x141c006e0: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6020;

    // 0x141c00715: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6537;

    // 0x141c007a5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t296;
    *(uint8_t*)0x7fff001fedd6 = t297;
    *(uint8_t*)0x7fff001fedd5 = t298;
    *(uint8_t*)0x7fff001fedd4 = t299;
    *(uint8_t*)0x7fff001fedd3 = t300;
    *(uint8_t*)0x7fff001fedd2 = t301;
    *(uint8_t*)0x7fff001fedd1 = t302;
    *(uint64_t*)0x7fff001fedd0 = v6705;

    // 0x141c007ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t303;
    *(uint8_t*)0x7fff001fedb6 = t304;
    *(uint8_t*)0x7fff001fedb5 = t305;
    *(uint8_t*)0x7fff001fedb4 = t306;
    *(uint8_t*)0x7fff001fedb3 = t307;
    *(uint8_t*)0x7fff001fedb2 = t308;
    *(uint8_t*)0x7fff001fedb1 = t309;
    *(uint64_t*)0x7fff001fedb0 = v6727;

    // 0x141c007be: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t310;
    *(uint8_t*)0x7fff001fee0e = t311;
    *(uint8_t*)0x7fff001fee0d = t312;
    *(uint8_t*)0x7fff001fee0c = t313;
    *(uint8_t*)0x7fff001fee0b = t314;
    *(uint8_t*)0x7fff001fee0a = t315;
    *(uint8_t*)0x7fff001fee09 = t316;
    *(uint64_t*)0x7fff001fee08 = v6760;

    // 0x141c007ec: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c007f4: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x141c0081b: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c00828: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c00839: test r14d, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x141c00848: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x141c00852: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t317;
    *(uint8_t*)0x7fff001fee46 = t318;
    *(uint8_t*)0x7fff001fee45 = t319;
    *(uint8_t*)0x7fff001fee44 = t320;
    *(uint8_t*)0x7fff001fee43 = t321;
    *(uint8_t*)0x7fff001fee42 = t322;
    *(uint8_t*)0x7fff001fee41 = t323;
    *(uint64_t*)0x7fff001fee40 = v7021;

    // 0x141c00856: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x141c0085f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
    *(uint64_t*)0x7fff001fee70 = v7045;

    // 0x141c00864: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t338;
    *(uint8_t*)0x7fff001fee96 = t339;
    *(uint8_t*)0x7fff001fee95 = t340;
    *(uint8_t*)0x7fff001fee94 = t341;
    *(uint8_t*)0x7fff001fee93 = t342;
    *(uint8_t*)0x7fff001fee92 = t343;
    *(uint8_t*)0x7fff001fee91 = t344;
    *(uint64_t*)0x7fff001fee90 = v6664;

    // 0x141c00870: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t345;
    *(uint8_t*)0x7fff001feece = t346;
    *(uint8_t*)0x7fff001feecd = t347;
    *(uint8_t*)0x7fff001feecc = t348;
    *(uint8_t*)0x7fff001feecb = t349;
    *(uint8_t*)0x7fff001feeca = t350;
    *(uint8_t*)0x7fff001feec9 = t351;
    *(uint64_t*)0x7fff001feec8 = v7071;

    // 0x141c008de: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v7224;

    // 0x141c00902: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x72;
    *(uint8_t*)0x7fff001fee26 = 0xbd;
    *(uint8_t*)0x7fff001fee25 = 0xba;
    *(uint8_t*)0x7fff001fee24 = 0x62;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x5f;
    *(uint8_t*)0x7fff001fee21 = 0x34;
    *(uint64_t*)0x7fff001fee20 = v7251;

    // 0x141c009ae: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t359;
    *(uint8_t*)0x7fff001fef36 = t360;
    *(uint8_t*)0x7fff001fef35 = t361;
    *(uint8_t*)0x7fff001fef34 = t362;
    *(uint8_t*)0x7fff001fef33 = t363;
    *(uint8_t*)0x7fff001fef32 = t364;
    *(uint8_t*)0x7fff001fef31 = t365;
    *(uint64_t*)0x7fff001fef30 = v7418;

    // 0x141c009cd: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
    *(uint64_t*)0x7fff001fef40 = v7455;

    // 0x141c00a00: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t373;
    *(uint8_t*)0x7fff001fef96 = t374;
    *(uint8_t*)0x7fff001fef95 = t375;
    *(uint8_t*)0x7fff001fef94 = t376;
    *(uint8_t*)0x7fff001fef93 = t377;
    *(uint8_t*)0x7fff001fef92 = t378;
    *(uint8_t*)0x7fff001fef91 = t379;
    *(uint64_t*)0x7fff001fef90 = v7516;

    // 0x141c00a19: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
    *(uint64_t*)0x7fff001fef98 = v7549;

    // 0x141c00a7a: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
    *(uint64_t*)0x7fff001fefb0 = v7687;

    // 0x141c00ab7: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe7;
    *(uint8_t*)0x7fff001fefde = 0x5c;
    *(uint8_t*)0x7fff001fefdd = 0x3a;
    *(uint8_t*)0x7fff001fefdc = 0xa2;
    *(uint8_t*)0x7fff001fefdb = 0x74;
    *(uint8_t*)0x7fff001fefda = 0x37;
    *(uint8_t*)0x7fff001fefd9 = 0xa8;
    *(uint64_t*)0x7fff001fefd8 = v7752;

    // 0x14042100a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x14042100f;

    // 0x140421017: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x14042101b;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t394;
    *(uint8_t*)0xb75025aa16b41ec9 = t394;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t395;
    *(uint8_t*)0xb75025aa16b41ec9 = t395;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t396;
    *(uint8_t*)0xb75025aa16b41ec9 = t396;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t397;
    *(uint8_t*)0xb75025aa16b41ec9 = t397;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t398;
    *(uint8_t*)0xb75025aa16b41ec9 = t398;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t399;
    *(uint8_t*)0xb75025aa16b41ec9 = t399;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t400;
    *(uint8_t*)0xb75025aa16b41ec9 = t400;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t401;
    *(uint8_t*)0xb75025aa16b41ec9 = t401;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t402;
    *(uint8_t*)0xb75025aa16b41ec9 = t402;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t403;
    *(uint8_t*)0xb75025aa16b41ec9 = t403;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t404;
    *(uint8_t*)0xb75025aa16b41ec9 = t404;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t405;
    *(uint8_t*)0xb75025aa16b41ec9 = t405;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t406;
    *(uint8_t*)0xb75025aa16b41ec9 = t406;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t407;
    *(uint8_t*)0xb75025aa16b41ec9 = t407;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t408;
    *(uint8_t*)0xb75025aa16b41ec9 = t408;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t409;
    *(uint8_t*)0xb75025aa16b41ec9 = t409;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t410;
    *(uint8_t*)0xb75025aa16b41ec9 = t410;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t411;
    *(uint8_t*)0xb75025aa16b41ec9 = t411;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t412;
    *(uint8_t*)0xb75025aa16b41ec9 = t412;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t413;
    *(uint8_t*)0xb75025aa16b41ec9 = t413;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t414;
    *(uint8_t*)0xb75025aa16b41ec9 = t414;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t415;
    *(uint8_t*)0xb75025aa16b41ec9 = t415;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t416;
    *(uint8_t*)0xb75025aa16b41ec9 = t416;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t417;
    *(uint8_t*)0xb75025aa16b41ec9 = t417;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t418;
    *(uint8_t*)0xb75025aa16b41ec9 = t418;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t419;
    *(uint8_t*)0xb75025aa16b41ec9 = t419;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t420;
    *(uint8_t*)0xb75025aa16b41ec9 = t420;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t421;
    *(uint8_t*)0xb75025aa16b41ec9 = t421;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t422;
    *(uint8_t*)0xb75025aa16b41ec9 = t422;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t423;
    *(uint8_t*)0xb75025aa16b41ec9 = t423;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t424;
    *(uint8_t*)0xb75025aa16b41ec9 = t424;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t425;
    *(uint8_t*)0xb75025aa16b41ec9 = t425;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t426;
    *(uint8_t*)0xb75025aa16b41ec9 = t426;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t427;
    *(uint8_t*)0xb75025aa16b41ec9 = t427;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t428;
    *(uint8_t*)0xb75025aa16b41ec9 = t428;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t429;
    *(uint8_t*)0xb75025aa16b41ec9 = t429;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t430;
    *(uint8_t*)0xb75025aa16b41ec9 = t430;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t431;
    *(uint8_t*)0xb75025aa16b41ec9 = t431;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t432;
    *(uint8_t*)0xb75025aa16b41ec9 = t432;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t433;
    *(uint8_t*)0xb75025aa16b41ec9 = t433;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t434;
    *(uint8_t*)0xb75025aa16b41ec9 = t434;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t435;
    *(uint8_t*)0xb75025aa16b41ec9 = t435;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t436;
    *(uint8_t*)0xb75025aa16b41ec9 = t436;
```
