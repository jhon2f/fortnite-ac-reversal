# Devirtualized pseudocode — chain driver_14047f203

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047f203` |
| seed | `0x3ace3ba99515992f` |
| insns_emulated | `3615` |
| expected_insns | `945` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xde6094d4e1c0cdad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 897 |
| raw mem_writes | 6291 |
| stmts after lifting | 2056 |
| constant-only writes before fold | 1183 |
| constant-only writes after fold  | 1183 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xde6094d4e1c0b94d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xde6094d4e1c0cdaf
```

## CSE common sub-expressions

```
    t1 = (v2820 - v2792)
    t2 = (v3767 & v3765)
    t3 = (0x2c + v3756)
    t4 = (v3776 & v3765)
    t5 = (v3785 >> 0x27)
    t6 = zext<?>(v3813)
    t7 = zext<?>(v3816)
    t8 = (v3817 << 0x27)
    t9 = (v3825 | v3778)
   t10 = (v3841 - v3832)
   t11 = (v5460 ^ v5456)
   t12 = (v5462 * v5456)
   t13 = (v5473 >> 0x3c)
   t14 = (v5482 >> 0x20)
   t15 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t16 = (v5491 ^ v5469)
   t17 = (v5518 * v5456)
   t18 = (v5531 ^ v5529)
   t19 = (v5533 * v5529)
   t20 = (v5544 >> 0x3c)
   t21 = (v5553 >> 0x20)
   t22 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
   t23 = (v5562 ^ v5540)
   t24 = (v5569 * v5529)
   t25 = (v5576 ^ v5525)
   t26 = (v5587 ^ v5580)
   t27 = (v5598 ^ v5596)
   t28 = (v5600 * v5596)
   t29 = (v5611 >> 0x3c)
   t30 = (v5620 >> 0x20)
   t31 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
   t32 = (v5629 ^ v5607)
   t33 = (v5636 * v5596)
   t34 = (v5643 ^ v5525)
   t35 = (v5656 ^ v5654)
   t36 = (v5658 * v5654)
   t37 = (v5669 >> 0x3c)
   t38 = (v5678 >> 0x20)
   t39 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
   t40 = (v5694 ^ v5647)
   t41 = (v5696 | v5589)
   t42 = (v5687 ^ v5665)
   t43 = (v5710 * v5654)
   t44 = (v5717 ^ v5525)
   t45 = (v5728 ^ v5721)
   t46 = (v5730 | v5703)
   t47 = concat(0x0, ((v5775 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5781)
   t49 = (v5793 ^ v5791)
   t50 = (v5795 * v5791)
   t51 = (v5806 >> 0x3c)
   t52 = (v5815 >> 0x20)
   t53 = (v5817 >> (zext<64>(extract<7:0>(v5808)) & 0x3f))
   t54 = (v5824 ^ v5802)
   t55 = (v5831 * v5791)
   t56 = (v5838 ^ v5525)
   t57 = (v5868 - v5860)
   t58 = (v5878 + v5870)
   t59 = (v5880 * v5789)
   t60 = (v5894 - v5888)
   t61 = (v6022 - v5888)
   t62 = (v6086 + v6038)
   t63 = (v6118 - v5888)
   t64 = (v6150 + v6142)
   t65 = (v6160 + v5888)
   t66 = (v6192 + v6184)
   t67 = (v6257 - v6250)
   t68 = (v6278 + v6250)
   t69 = (v6290 - v6282)
   t70 = (v6300 * v5789)
   t71 = -(v6282)
   t72 = (v6282 + v6315)
   t73 = (v6321 - v6315)
   t74 = (v6292 - v6315)
   t75 = (v6435 - v6437)
   t76 = (v6447 | v5768)
   t77 = (v6456 * v6439)
   t78 = (v6464 - v6437)
   t79 = (v6471 - v6458)
   t80 = (v6489 + v6481)
   t81 = (v6458 + v6479)
   t82 = (v6439 - v6458)
   t83 = -(v6684)
   t84 = (v6678 - v6684)
   t85 = (v6716 + v6708)
   t86 = (v6762 | v6764)
   t87 = (v6760 + v6764)
   t88 = (v6773 - v6766)
   t89 = (v6775 & v6787)
   t90 = (v6764 >> 0x27)
   t91 = zext<?>(v6819)
   t92 = zext<?>(v6835)
   t93 = (v6777 & v6787)
   t94 = zext<?>(v6859)
   t95 = (v6860 << 0x27)
   t96 = (v6879 | v6844)
   t97 = (v6893 - v6886)
   t98 = (v6920 * v6895)
   t99 = (v6927 + v6903)
  t100 = (v6997 * v6988)
  t101 = (v7005 + v6995)
  t102 = (v6706 + 0x18)
  t103 = (v7028 & v6787)
  t104 = zext<?>(v7053)
  t105 = (v7054 << 0x27)
  t106 = (v7075 | v7036)
  t107 = (v7089 * v7091)
  t108 = (v7091 - v7082)
  t109 = (v6909 * v7097)
  t110 = (v7093 - v7082)
  t111 = (v7082 + v7105)
  t112 = (v7109 - v7105)
  t113 = (v7097 - v7105)
  t114 = (v7197 - v7199)
  t115 = (v6449 * v7201)
  t116 = (v7213 - v7209)
  t117 = (v7229 + v7221)
  t118 = (v7209 + v7199)
  t119 = (v7201 - v7209)
  t120 = (v5963 - v7294)
  t121 = (v7304 + v7296)
  t122 = (v7294 + v3624)
  t123 = (v7324 + v7322)
  t124 = (v7395 * v6979)
  t125 = (v7385 - v7403)
  t126 = (v7415 + v7407)
  t127 = (v7437 + v7429)
  t128 = (v7459 + v7451)
  t129 = (v7481 + v7403)
  t130 = (v7521 + v7513)
  t131 = (v7523 + v6208)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2054)
  t147 = extract<55:48>(v2054)
  t148 = extract<47:40>(v2054)
  t149 = extract<39:32>(v2054)
  t150 = extract<31:24>(v2054)
  t151 = extract<23:16>(v2054)
  t152 = extract<15:8>(v2054)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2051)
  t168 = extract<55:48>(v2051)
  t169 = extract<47:40>(v2051)
  t170 = extract<39:32>(v2051)
  t171 = extract<31:24>(v2051)
  t172 = extract<23:16>(v2051)
  t173 = extract<15:8>(v2051)
  t174 = extract<63:56>(v2053)
  t175 = extract<55:48>(v2053)
  t176 = extract<47:40>(v2053)
  t177 = extract<39:32>(v2053)
  t178 = extract<31:24>(v2053)
  t179 = extract<23:16>(v2053)
  t180 = extract<15:8>(v2053)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v2403)
  t196 = extract<55:48>(v2403)
  t197 = extract<47:40>(v2403)
  t198 = extract<39:32>(v2403)
  t199 = extract<31:24>(v2403)
  t200 = extract<23:16>(v2403)
  t201 = extract<15:8>(v2403)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2049)
  t210 = extract<55:48>(v2049)
  t211 = extract<47:40>(v2049)
  t212 = extract<39:32>(v2049)
  t213 = extract<31:24>(v2049)
  t214 = extract<23:16>(v2049)
  t215 = extract<15:8>(v2049)
  t216 = extract<63:56>(v2792)
  t217 = extract<55:48>(v2792)
  t218 = extract<47:40>(v2792)
  t219 = extract<39:32>(v2792)
  t220 = extract<31:24>(v2792)
  t221 = extract<23:16>(v2792)
  t222 = extract<15:8>(v2792)
  t223 = extract<63:56>(v3609)
  t224 = extract<55:48>(v3609)
  t225 = extract<47:40>(v3609)
  t226 = extract<39:32>(v3609)
  t227 = extract<31:24>(v3609)
  t228 = extract<23:16>(v3609)
  t229 = extract<15:8>(v3609)
  t230 = extract<63:56>(v3637)
  t231 = extract<55:48>(v3637)
  t232 = extract<47:40>(v3637)
  t233 = extract<39:32>(v3637)
  t234 = extract<31:24>(v3637)
  t235 = extract<23:16>(v3637)
  t236 = extract<15:8>(v3637)
  t237 = extract<63:56>(v3650)
  t238 = extract<55:48>(v3650)
  t239 = extract<47:40>(v3650)
  t240 = extract<39:32>(v3650)
  t241 = extract<31:24>(v3650)
  t242 = extract<23:16>(v3650)
  t243 = extract<15:8>(v3650)
  t244 = extract<63:56>(v3663)
  t245 = extract<55:48>(v3663)
  t246 = extract<47:40>(v3663)
  t247 = extract<39:32>(v3663)
  t248 = extract<31:24>(v3663)
  t249 = extract<23:16>(v3663)
  t250 = extract<15:8>(v3663)
  t251 = extract<63:56>(v3691)
  t252 = extract<55:48>(v3691)
  t253 = extract<47:40>(v3691)
  t254 = extract<39:32>(v3691)
  t255 = extract<31:24>(v3691)
  t256 = extract<23:16>(v3691)
  t257 = extract<15:8>(v3691)
  t258 = extract<63:56>(v3704)
  t259 = extract<55:48>(v3704)
  t260 = extract<47:40>(v3704)
  t261 = extract<39:32>(v3704)
  t262 = extract<31:24>(v3704)
  t263 = extract<23:16>(v3704)
  t264 = extract<15:8>(v3704)
  t265 = extract<63:56>(v3717)
  t266 = extract<55:48>(v3717)
  t267 = extract<47:40>(v3717)
  t268 = extract<39:32>(v3717)
  t269 = extract<31:24>(v3717)
  t270 = extract<23:16>(v3717)
  t271 = extract<15:8>(v3717)
  t272 = extract<63:56>(v3730)
  t273 = extract<55:48>(v3730)
  t274 = extract<47:40>(v3730)
  t275 = extract<39:32>(v3730)
  t276 = extract<31:24>(v3730)
  t277 = extract<23:16>(v3730)
  t278 = extract<15:8>(v3730)
  t279 = extract<63:56>(v3743)
  t280 = extract<55:48>(v3743)
  t281 = extract<47:40>(v3743)
  t282 = extract<39:32>(v3743)
  t283 = extract<31:24>(v3743)
  t284 = extract<23:16>(v3743)
  t285 = extract<15:8>(v3743)
  t286 = extract<63:56>(v3787)
  t287 = extract<55:48>(v3787)
  t288 = extract<47:40>(v3787)
  t289 = extract<39:32>(v3787)
  t290 = extract<31:24>(v3787)
  t291 = extract<23:16>(v3787)
  t292 = extract<15:8>(v3787)
  t293 = (v3778 - v3769)
  t294 = extract<31:0>(v3787)
  t295 = (v3813 + zext<?>(v3807))
  t296 = extract<63:56>(v4779)
  t297 = extract<55:48>(v4779)
  t298 = extract<47:40>(v4779)
  t299 = extract<39:32>(v4779)
  t300 = extract<31:24>(v4779)
  t301 = extract<23:16>(v4779)
  t302 = extract<15:8>(v4779)
  t303 = (extract<31:0>(v5779) & 0x1)
  t304 = extract<63:56>(v5842)
  t305 = extract<55:48>(v5842)
  t306 = extract<47:40>(v5842)
  t307 = extract<39:32>(v5842)
  t308 = extract<31:24>(v5842)
  t309 = extract<23:16>(v5842)
  t310 = extract<15:8>(v5842)
  t311 = extract<63:56>(v6208)
  t312 = extract<55:48>(v6208)
  t313 = extract<47:40>(v6208)
  t314 = extract<39:32>(v6208)
  t315 = extract<31:24>(v6208)
  t316 = extract<23:16>(v6208)
  t317 = extract<15:8>(v6208)
  t318 = extract<63:56>(v5789)
  t319 = extract<55:48>(v5789)
  t320 = extract<47:40>(v5789)
  t321 = extract<39:32>(v5789)
  t322 = extract<31:24>(v5781)
  t323 = extract<23:16>(v5781)
  t324 = extract<15:8>(v5781)
  t325 = extract<63:56>(v6216)
  t326 = extract<55:48>(v6216)
  t327 = extract<47:40>(v6216)
  t328 = extract<39:32>(v6216)
  t329 = extract<31:24>(v6216)
  t330 = extract<23:16>(v6216)
  t331 = extract<15:8>(v6216)
  t332 = extract<63:56>(v6403)
  t333 = extract<55:48>(v6403)
  t334 = extract<47:40>(v6403)
  t335 = extract<39:32>(v6403)
  t336 = extract<31:24>(v6403)
  t337 = extract<23:16>(v6403)
  t338 = extract<15:8>(v6403)
  t339 = extract<63:56>(v6537)
  t340 = extract<55:48>(v6537)
  t341 = extract<47:40>(v6537)
  t342 = extract<39:32>(v6537)
  t343 = extract<31:24>(v6537)
  t344 = extract<23:16>(v6537)
  t345 = extract<15:8>(v6537)
  t346 = extract<31:0>(v6810)
  t347 = (v6796 - v6789)
  t348 = (extract<31:0>(v6810) + zext<?>(v6829))
  t349 = (v6796 - v6844)
  t350 = (v6835 - (v6819 + zext<?>(v6853)))
  t351 = extract<63:56>(v6752)
  t352 = extract<55:48>(v6752)
  t353 = extract<47:40>(v6752)
  t354 = extract<39:32>(v6752)
  t355 = extract<31:24>(v6752)
  t356 = extract<23:16>(v6752)
  t357 = extract<15:8>(v6752)
  t358 = extract<63:56>(v6931)
  t359 = extract<55:48>(v6931)
  t360 = extract<47:40>(v6931)
  t361 = extract<39:32>(v6931)
  t362 = extract<31:24>(v6931)
  t363 = extract<23:16>(v6931)
  t364 = extract<15:8>(v6931)
  t365 = extract<63:56>(v7009)
  t366 = extract<55:48>(v7009)
  t367 = extract<47:40>(v7009)
  t368 = extract<39:32>(v7009)
  t369 = extract<31:24>(v7009)
  t370 = extract<23:16>(v7009)
  t371 = extract<15:8>(v7009)
  t372 = (v7036 - 0x18)
  t373 = (extract<31:0>(v7051) + zext<?>(v7045))
  t374 = extract<63:56>(v7062)
  t375 = extract<55:48>(v7062)
  t376 = extract<47:40>(v7062)
  t377 = extract<39:32>(v7062)
  t378 = extract<31:24>(v7062)
  t379 = extract<23:16>(v7062)
  t380 = extract<15:8>(v7062)
  t381 = extract<63:56>(v7169)
  t382 = extract<55:48>(v7169)
  t383 = extract<47:40>(v7169)
  t384 = extract<39:32>(v7169)
  t385 = extract<31:24>(v7169)
  t386 = extract<23:16>(v7169)
  t387 = extract<15:8>(v7169)
  t388 = extract<63:56>(v7275)
  t389 = extract<55:48>(v7275)
  t390 = extract<47:40>(v7275)
  t391 = extract<39:32>(v7275)
  t392 = extract<31:24>(v7275)
  t393 = extract<23:16>(v7275)
  t394 = extract<15:8>(v7275)
  t395 = extract<63:56>(v7338)
  t396 = extract<55:48>(v7338)
  t397 = extract<47:40>(v7338)
  t398 = extract<39:32>(v7338)
  t399 = extract<31:24>(v7338)
  t400 = extract<23:16>(v7338)
  t401 = extract<15:8>(v7338)
  t402 = extract<7:0>(v7599)
  t403 = (0x2 * extract<7:0>(v7599))
  t404 = (0x3 * extract<7:0>(v7599))
  t405 = (0x4 * extract<7:0>(v7599))
  t406 = (0x5 * extract<7:0>(v7599))
  t407 = (0x6 * extract<7:0>(v7599))
  t408 = (0x7 * extract<7:0>(v7599))
  t409 = (0x8 * extract<7:0>(v7599))
  t410 = (0x9 * extract<7:0>(v7599))
  t411 = (0xa * extract<7:0>(v7599))
  t412 = (0xb * extract<7:0>(v7599))
  t413 = (0xc * extract<7:0>(v7599))
  t414 = (0xd * extract<7:0>(v7599))
  t415 = (0xe * extract<7:0>(v7599))
  t416 = (0xf * extract<7:0>(v7599))
  t417 = (0x10 * extract<7:0>(v7599))
  t418 = (0x11 * extract<7:0>(v7599))
  t419 = (0x12 * extract<7:0>(v7599))
  t420 = (0x13 * extract<7:0>(v7599))
  t421 = (0x14 * extract<7:0>(v7599))
  t422 = (0x15 * extract<7:0>(v7599))
  t423 = (0x16 * extract<7:0>(v7599))
  t424 = (0x17 * extract<7:0>(v7599))
  t425 = (0x18 * extract<7:0>(v7599))
  t426 = (0x19 * extract<7:0>(v7599))
  t427 = (0x1a * extract<7:0>(v7599))
  t428 = (0x1b * extract<7:0>(v7599))
  t429 = (0x1c * extract<7:0>(v7599))
  t430 = (0x1d * extract<7:0>(v7599))
  t431 = (0x1e * extract<7:0>(v7599))
  t432 = (0x1f * extract<7:0>(v7599))
  t433 = (0x20 * extract<7:0>(v7599))
  t434 = (0x21 * extract<7:0>(v7599))
  t435 = (0x22 * extract<7:0>(v7599))
  t436 = (0x23 * extract<7:0>(v7599))
  t437 = (0x24 * extract<7:0>(v7599))
  t438 = (0x25 * extract<7:0>(v7599))
  t439 = (0x26 * extract<7:0>(v7599))
  t440 = (0x27 * extract<7:0>(v7599))
  t441 = (0x28 * extract<7:0>(v7599))
  t442 = (0x29 * extract<7:0>(v7599))
  t443 = (0x2a * extract<7:0>(v7599))
  t444 = (0x2b * extract<7:0>(v7599))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142acdc55: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416bfa48: mov rbp, rsp
    rbp = v2770;

    // 0x1416bfa52: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1416bfa5e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1416bfa66: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1416bfa76: sub rsi, rax
    rsi = t1;

    // 0x1416bfaa8: imul rsi, rcx
    rsi = v2822;

    // 0x1416bfaee: mov rax, r8
    rax = v2805;

    // 0x1416bfaf1: xor r8, rdx
    r8 = v2955;

    // 0x1416bfaf8: mov rcx, r8
    rcx = v2966;

    // 0x1416bfaff: mov rdi, r8
    rdi = v2966;

    // 0x1416bfb13: mov r10, rax
    r10 = v2957;

    // 0x1416bfb16: xor r10, r9
    r10 = v2995;

    // 0x1416bfb1d: mov rcx, r10
    rcx = v3006;

    // 0x1416bfb24: mov r11, r10
    r11 = v3006;

    // 0x1416bfb5a: mov r8, rax
    r8 = v2957;

    // 0x1416bfb5d: xor r8, rdi
    r8 = v3073;

    // 0x1416bfb64: mov rcx, r8
    rcx = v3095;

    // 0x1416bfb6b: mov r9, r8
    r9 = v3095;

    // 0x1416bfb9a: mov r9, rax
    r9 = v2957;

    // 0x1416bfb9d: xor r9, rdi
    r9 = v3162;

    // 0x1416bfba4: mov rcx, r9
    rcx = v3173;

    // 0x1416bfbab: mov r10, r9
    r10 = v3173;

    // 0x1416bfbe4: mov r11, rax
    r11 = v3249;

    // 0x1416bfbee: mov rcx, r11
    rcx = v3262;

    // 0x1416bfbf5: mov r10, r11
    r10 = v3262;

    // 0x1416bfc10: mov r11, rax
    r11 = v3249;

    // 0x1416bfc1a: mov rcx, r11
    rcx = v3313;

    // 0x1416bfc21: mov rdx, r11
    rdx = v3313;

    // 0x1416bfc4c: mov rbx, rax
    rbx = v3249;

    // 0x1416bfc5d: mov rcx, rbx
    rcx = v3391;

    // 0x1416bfc64: mov r10, rbx
    r10 = v3391;

    // 0x1416bfc90: mov rcx, rax
    rcx = v3458;

    // 0x1416bfc97: mov r14, rax
    r14 = v3458;

    // 0x1416bfcd6: mov rdx, rcx
    rdx = v3541;

    // 0x1416bfcdd: or rdi, r15
    rdi = v3066;

    // 0x1416bfce0: or rdi, r8
    rdi = v3155;

    // 0x1416bfcec: or rax, rdx
    rax = v3584;

    // 0x1416bfcf9: imul rcx, rax
    rcx = v3593;

    // 0x1416bfd0a: imul rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416bfd1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416bfd25: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416bfd31: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1416bfd3d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1416bfd49: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1416bfd51: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1416bfd60: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1416bfd6f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1416bfd7b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1416bfd8a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1416bfd99: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1416bfda8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x1416bfdbd: mov rax, rdi
    rax = v3756;

    // 0x1416bfdc0: and rax, r9
    rax = t2;

    // 0x1416bfdc3: lea rsi, [rdi + 0x2c]
    rsi = t3;

    // 0x1416bfdc7: and rsi, r9
    rsi = t4;

    // 0x1416bfdca: mov r9, rdi
    r9 = v3756;

    // 0x1416bfdcd: shr r9, 0x27
    r9 = t5;

    // 0x1416bfddb: mov eax, r9d
    rax = t6;

    // 0x1416bfdde: adc eax, 0
    rax = t7;

    // 0x1416bfde1: shl rax, 0x27
    rax = t8;

    // 0x1416bfde5: or rax, rsi
    rax = t9;

    // 0x1416bfdec: mov rsi, rdx
    rsi = v3839;

    // 0x1416bfdef: sub rsi, rax
    rsi = t10;

    // 0x1416bfdf2: mov r10, qword ptr [rbp - 0x18]
    r10 = v2877;

    // 0x1416bfdf6: imul rsi, r10
    rsi = v3843;

    // 0x1416bfdfa: mov r13, qword ptr [rbp - 0x58]
    r13 = v2807;

    // 0x1416bfe1d: mov rax, rdx
    rax = v3839;

    // 0x1416bfe23: mov rsi, rax
    rsi = v3894;

    // 0x1416bfe36: imul rdi, r10
    rdi = v3914;

    // 0x1416bfe3a: mov rdx, r10
    rdx = v3851;

    // 0x1416bfe60: imul rsi, rdx
    rsi = v3963;

    // 0x1416bfe64: mov r14, rdx
    r14 = v3926;

    // 0x1416bfe84: mov r11, rax
    r11 = v4004;

    // 0x1416bfe99: or r8, r15
    r8 = v3066;

    // 0x1416bfec3: mov r11, qword ptr [rbp - 0x10]
    r11 = v3236;

    // 0x1416bff1f: imul rdi, r11
    rdi = v4024;

    // 0x1416bff40: imul rcx, r14
    rcx = v4210;

    // 0x1416bff54: imul rdx, r11
    rdx = v4220;

    // 0x1416bff5e: mov rcx, qword ptr [rbp - 8]
    rcx = v2942;

    // 0x1416bff66: add r9, rax
    r9 = v4262;

    // 0x1416bff72: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2957;

    // 0x1416bff76: mov rbx, rdi
    rbx = v4297;

    // 0x1416bffa3: mov rcx, r11
    rcx = v4357;

    // 0x1416bffb5: add rcx, rax
    rcx = v4370;

    // 0x1416bffbf: mov r8, r10
    r8 = v4393;

    // 0x1416bffc6: add r8, rcx
    r8 = v4385;

    // 0x1416c000b: mov rcx, r8
    rcx = v4406;

    // 0x1416c002c: mov rdx, rax
    rdx = v4489;

    // 0x1416c007f: mov rax, qword ptr [rbp - 0x60]
    rax = v2957;

    // 0x1416c00a5: mov rdx, r13
    rdx = v4434;

    // 0x1416c00ae: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4416;

    // 0x1416c00bc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3704;

    // 0x1416c00c4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4322;

    // 0x1416c0134: mov rax, qword ptr [rbp - 0x90]
    rax = v3678;

    // 0x1416c013b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4339;

    // 0x1416c015c: mov r12, qword ptr [rbp - 0x58]
    r12 = v2807;

    // 0x1416c0166: mov r15, qword ptr [rbp - 0x18]
    r15 = v2877;

    // 0x1416c016a: imul rsi, r15
    rsi = v5006;

    // 0x1416c018e: mov r14, qword ptr [rbp - 8]
    r14 = v2942;

    // 0x1416c0196: add rdx, rdi
    rdx = v5067;

    // 0x1416c01a3: mov r10, qword ptr [rbp - 0x78]
    r10 = v4063;

    // 0x1416c01a7: mov rdi, r10
    rdi = v5091;

    // 0x1416c01b1: mov rcx, rdi
    rcx = v5102;

    // 0x1416c01b8: mov rsi, rdi
    rsi = v5102;

    // 0x1416c01cf: mov r9, r10
    r9 = v5091;

    // 0x1416c01d9: mov rcx, r9
    rcx = v5149;

    // 0x1416c01e0: mov rdi, r9
    rdi = v5149;

    // 0x1416c0202: mov r9, r10
    r9 = v5091;

    // 0x1416c0205: mov r11, r10
    r11 = v5091;

    // 0x1416c020f: mov rcx, r9
    rcx = v5213;

    // 0x1416c0216: mov r10, r9
    r10 = v5213;

    // 0x1416c024e: mov r9, r11
    r9 = v5204;

    // 0x1416c0258: mov rcx, r9
    rcx = v5290;

    // 0x1416c025f: mov r10, r9
    r10 = v5290;

    // 0x1416c0293: mov r9, r11
    r9 = v5204;

    // 0x1416c029d: mov rcx, r9
    rcx = v5373;

    // 0x1416c02a4: mov r10, r9
    r10 = v5373;

    // 0x1416c02b8: mov r11, qword ptr [rbp - 0x38]
    r11 = v4276;

    // 0x1416c02dc: mov r9, rdx
    r9 = v5452;

    // 0x1416c02e9: mov r11, qword ptr [rbp - 0x40]
    r11 = v3663;

    // 0x1416c02ed: mov rsi, r11
    rsi = v5458;

    // 0x1416c02f0: xor rsi, rdx
    rsi = t11;

    // 0x1416c02f3: imul rsi, rdx
    rsi = t12;

    // 0x1416c02f7: mov rcx, rsi
    rcx = v5469;

    // 0x1416c02fa: shr rcx, 0x3c
    rcx = t13;

    // 0x1416c02fe: mov r8, rsi
    r8 = v5469;

    // 0x1416c0301: shr r8, 0x20
    r8 = t14;

    // 0x1416c0305: shr r8, cl
    r8 = t15;

    // 0x1416c030b: mov rbx, r9
    rbx = v5498;

    // 0x1416c0312: xor r8, rsi
    r8 = t16;

    // 0x1416c0315: imul r8, rdx
    r8 = t17;

    // 0x1416c0323: mov rsi, r11
    rsi = v5458;

    // 0x1416c0326: xor rsi, rdx
    rsi = t18;

    // 0x1416c0329: imul rsi, rdx
    rsi = t19;

    // 0x1416c032d: mov rcx, rsi
    rcx = v5540;

    // 0x1416c0330: shr rcx, 0x3c
    rcx = t20;

    // 0x1416c0334: mov rdi, rsi
    rdi = v5540;

    // 0x1416c0337: shr rdi, 0x20
    rdi = t21;

    // 0x1416c033b: shr rdi, cl
    rdi = t22;

    // 0x1416c033e: xor rdi, rsi
    rdi = t23;

    // 0x1416c0341: imul rdi, rdx
    rdi = t24;

    // 0x1416c0345: xor rdi, r8
    rdi = t25;

    // 0x1416c0352: xor rdx, rdi
    rdx = t26;

    // 0x1416c035f: mov r9, r11
    r9 = v5458;

    // 0x1416c0362: xor r9, rdi
    r9 = t27;

    // 0x1416c0365: imul r9, rdi
    r9 = t28;

    // 0x1416c0369: mov rcx, r9
    rcx = v5607;

    // 0x1416c036c: shr rcx, 0x3c
    rcx = t29;

    // 0x1416c0370: mov rsi, r9
    rsi = v5607;

    // 0x1416c0373: shr rsi, 0x20
    rsi = t30;

    // 0x1416c0377: shr rsi, cl
    rsi = t31;

    // 0x1416c037a: xor rsi, r9
    rsi = t32;

    // 0x1416c037d: imul rsi, rdi
    rsi = t33;

    // 0x1416c0381: xor rsi, r8
    rsi = t34;

    // 0x1416c038e: mov r9, r11
    r9 = v5458;

    // 0x1416c0391: xor r9, rdi
    r9 = t35;

    // 0x1416c0394: imul r9, rdi
    r9 = t36;

    // 0x1416c0398: mov rcx, r9
    rcx = v5665;

    // 0x1416c039b: shr rcx, 0x3c
    rcx = t37;

    // 0x1416c039f: mov r10, r9
    r10 = v5665;

    // 0x1416c03a2: shr r10, 0x20
    r10 = t38;

    // 0x1416c03a6: shr r10, cl
    r10 = t39;

    // 0x1416c03b3: xor rcx, rsi
    rcx = t40;

    // 0x1416c03b6: or rcx, rdx
    rcx = t41;

    // 0x1416c03b9: xor r10, r9
    r10 = t42;

    // 0x1416c03bc: imul r10, rdi
    r10 = t43;

    // 0x1416c03c0: xor r10, r8
    r10 = t44;

    // 0x1416c03cd: xor rsi, r10
    rsi = t45;

    // 0x1416c03d4: mov rbx, r12
    rbx = v5016;

    // 0x1416c03da: mov rdx, r15
    rdx = v5033;

    // 0x1416c03ea: sub rdi, rax
    rdi = v5754;

    // 0x1416c03ed: imul rdi, r9
    rdi = v5756;

    // 0x1416c03f1: mov r13, r9
    r13 = v5747;

    // 0x1416c03f4: or rsi, rcx
    rsi = t46;

    // 0x1416c03fc: sete cl
    rcx = t47;

    // 0x1416c03ff: and ecx, edx
    rcx = t48;

    // 0x1416c0401: mov rsi, rcx
    rsi = v5782;

    // 0x1416c040e: mov rdx, r11
    rdx = v5458;

    // 0x1416c0411: xor rdx, r9
    rdx = t49;

    // 0x1416c0414: imul rdx, r9
    rdx = t50;

    // 0x1416c0418: mov rcx, rdx
    rcx = v5802;

    // 0x1416c041b: shr rcx, 0x3c
    rcx = t51;

    // 0x1416c041f: mov r10, rdx
    r10 = v5802;

    // 0x1416c0422: shr r10, 0x20
    r10 = t52;

    // 0x1416c0426: shr r10, cl
    r10 = t53;

    // 0x1416c0429: xor r10, rdx
    r10 = t54;

    // 0x1416c042c: imul r10, r9
    r10 = t55;

    // 0x1416c0430: xor r10, r8
    r10 = t56;

    // 0x1416c0437: add rdi, rax
    rdi = v5764;

    // 0x1416c043a: mov rax, r10
    rax = v5842;

    // 0x1416c043d: sub rax, rdi
    rax = t57;

    // 0x1416c044a: add r8, rax
    r8 = t58;

    // 0x1416c044d: imul r8, rsi
    r8 = t59;

    // 0x1416c045e: sub r10, r8
    r10 = t60;

    // 0x1416c046b: mov r12, qword ptr [rbp - 0x60]
    r12 = v2957;

    // 0x1416c046f: mov r11, r12
    r11 = v5912;

    // 0x1416c0472: xor r11, r9
    r11 = v5910;

    // 0x1416c0479: mov rcx, r11
    rcx = v5923;

    // 0x1416c0480: mov r15, r11
    r15 = v5923;

    // 0x1416c0495: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4080;

    // 0x1416c0499: mov rax, r14
    rax = v5075;

    // 0x1416c04a4: mov r9, rbx
    r9 = v5741;

    // 0x1416c04b5: mov r11, r15
    r11 = v5963;

    // 0x1416c04bb: sub r11, r8
    r11 = t61;

    // 0x1416c04be: sub r11, r10
    r11 = v6030;

    // 0x1416c04cb: mov rax, qword ptr [rbp - 0xc0]
    rax = v3249;

    // 0x1416c04d9: mov rcx, rax
    rcx = v6057;

    // 0x1416c04e0: mov r14, rax
    r14 = v6057;

    // 0x1416c04f4: add rcx, r11
    rcx = t62;

    // 0x1416c050c: sub r14, r8
    r14 = t63;

    // 0x1416c050f: sub r14, r10
    r14 = v6126;

    // 0x1416c0512: sub r14, rcx
    r14 = v6134;

    // 0x1416c051f: add r11, r14
    r11 = t64;

    // 0x1416c0529: add rdi, r8
    rdi = t65;

    // 0x1416c052c: add rdi, r10
    rdi = v6168;

    // 0x1416c052f: add rdi, rcx
    rdi = v6176;

    // 0x1416c053c: add rax, rdi
    rax = t66;

    // 0x1416c053f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3541;

    // 0x1416c0547: add rax, r11
    rax = v6194;

    // 0x1416c054a: mov r11, rax
    r11 = v6208;

    // 0x1416c0551: mov rax, r9
    rax = v5994;

    // 0x1416c055c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4048;

    // 0x1416c0563: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3704;

    // 0x1416c0567: sub rcx, rdi
    rcx = t67;

    // 0x1416c056e: imul rcx, r13
    rcx = v6259;

    // 0x1416c0572: add rcx, rdi
    rcx = t68;

    // 0x1416c0575: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3637;

    // 0x1416c057c: sub rdx, rcx
    rdx = t69;

    // 0x1416c057f: mov rdi, rdx
    rdi = v6292;

    // 0x1416c0582: mov rbx, rsi
    rbx = v5789;

    // 0x1416c0589: imul rdi, rsi
    rdi = t70;

    // 0x1416c058d: mov r10, r12
    r10 = v5912;

    // 0x1416c0590: sub r10, rcx
    r10 = t71;

    // 0x1416c0593: add rcx, rdi
    rcx = t72;

    // 0x1416c0596: sub r10, rdi
    r10 = t73;

    // 0x1416c0599: sub rdx, rdi
    rdx = t74;

    // 0x1416c059c: mov rsi, qword ptr [rbp - 8]
    rsi = v6003;

    // 0x1416c05a4: add rcx, r10
    rcx = v6329;

    // 0x1416c05a7: sub rdx, r10
    rdx = v6345;

    // 0x1416c05aa: mov r9, qword ptr [rbp - 0x10]
    r9 = v5974;

    // 0x1416c05ae: mov rdi, r9
    rdi = v6375;

    // 0x1416c05b1: or rdi, r8
    rdi = v6202;

    // 0x1416c05b8: mov r14, rdi
    r14 = v6379;

    // 0x1416c05bf: add rdx, rcx
    rdx = v6359;

    // 0x1416c05c2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2673;

    // 0x1416c05d0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3650;

    // 0x1416c05d7: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3717;

    // 0x1416c05de: sub rdx, r11
    rdx = t75;

    // 0x1416c05e1: mov r10, rbx
    r10 = v6302;

    // 0x1416c05e4: or r10, r13
    r10 = t76;

    // 0x1416c05e7: mov rcx, r10
    rcx = v6449;

    // 0x1416c05ea: imul rcx, rdx
    rcx = t77;

    // 0x1416c05fb: sub rdi, r11
    rdi = t78;

    // 0x1416c05fe: mov rax, r11
    rax = v6437;

    // 0x1416c0601: sub rdi, rcx
    rdi = t79;

    // 0x1416c060e: add r11, rdi
    r11 = t80;

    // 0x1416c0611: lea rdi, [rcx + rax]
    rdi = t81;

    // 0x1416c0615: sub rdx, rcx
    rdx = t82;

    // 0x1416c0618: mov r13, rsi
    r13 = v6353;

    // 0x1416c061f: add rdi, r11
    rdi = v6499;

    // 0x1416c0622: mov rax, rdx
    rax = v6501;

    // 0x1416c0625: sub rax, r11
    rax = v6523;

    // 0x1416c062c: add rax, rdi
    rax = v6515;

    // 0x1416c063d: mov rsi, r12
    rsi = v5912;

    // 0x1416c0640: mov rbx, r12
    rbx = v5912;

    // 0x1416c0643: xor rbx, rdi
    rbx = v6556;

    // 0x1416c064a: mov rcx, rbx
    rcx = v6569;

    // 0x1416c0651: mov r11, rbx
    r11 = v6569;

    // 0x1416c0658: shr r11, cl
    r11 = v6584;

    // 0x1416c0668: mov r14, r12
    r14 = v5912;

    // 0x1416c066b: xor r14, rbx
    r14 = v6605;

    // 0x1416c0672: mov rcx, r14
    rcx = v6616;

    // 0x1416c0679: mov r12, r14
    r12 = v6616;

    // 0x1416c06ac: mov r11, rsi
    r11 = v6558;

    // 0x1416c06af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x1416c06b6: sub r11, rdx
    r11 = t83;

    // 0x1416c06bd: sub rdi, rdx
    rdi = t84;

    // 0x1416c06c0: mov r13, rdx
    r13 = v6684;

    // 0x1416c06c3: sub rdi, r11
    rdi = v6698;

    // 0x1416c06d0: add rcx, rdi
    rcx = t85;

    // 0x1416c06d7: add rcx, r11
    rcx = v6694;

    // 0x1416c06da: lea rdi, [rcx + rdx]
    rdi = v6684;

    // 0x1416c06e6: add rcx, rdi
    rcx = v6738;

    // 0x1416c06e9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4048;

    // 0x1416c06ed: mov r14, rdi
    r14 = v6760;

    // 0x1416c06f0: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3730;

    // 0x1416c06f7: or r14, rbx
    r14 = t86;

    // 0x1416c06fa: lea r11, [rdi + rbx]
    r11 = t87;

    // 0x1416c06fe: mov rax, r11
    rax = v6773;

    // 0x1416c0701: sub r11, r14
    r11 = t88;

    // 0x1416c0704: mov rdx, rdi
    rdx = v6760;

    // 0x1416c0714: and rax, r12
    rax = t89;

    // 0x1416c071b: shr rbx, 0x27
    rbx = t90;

    // 0x1416c0722: or r14d, ebx
    r14 = t91;

    // 0x1416c0728: adc edi, ebx
    rdi = t92;

    // 0x1416c072a: and r11, r12
    r11 = t93;

    // 0x1416c0730: sbb edi, r14d
    rdi = t94;

    // 0x1416c0737: shl rdi, 0x27
    rdi = t95;

    // 0x1416c073b: or rdi, r11
    rdi = t96;

    // 0x1416c073e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3691;

    // 0x1416c0745: sub r11, rdi
    r11 = t97;

    // 0x1416c0748: mov rax, rdi
    rax = v6886;

    // 0x1416c074b: mov rcx, r10
    rcx = v6449;

    // 0x1416c074e: mov r14, qword ptr [rbp - 8]
    r14 = v6003;

    // 0x1416c0752: or rcx, r14
    rcx = v6905;

    // 0x1416c0755: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6379;

    // 0x1416c0759: mov rdi, rdx
    rdi = v6916;

    // 0x1416c075c: or rdi, rcx
    rdi = v6909;

    // 0x1416c075f: imul rdi, r11
    rdi = t98;

    // 0x1416c0763: add rdi, rax
    rdi = t99;

    // 0x1416c076d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2807;

    // 0x1416c077c: or rdi, qword ptr [rbp - 0x108]
    rdi = v2847;

    // 0x1416c0783: or rdi, r14
    rdi = v6907;

    // 0x1416c0786: mov r14, qword ptr [rbp - 0x28]
    r14 = v5789;

    // 0x1416c078a: or rdi, r14
    rdi = v6979;

    // 0x1416c078d: or rdi, rdx
    rdi = v6981;

    // 0x1416c0790: mov rax, qword ptr [rbp - 0x48]
    rax = v4966;

    // 0x1416c0797: imul rsi, rdi
    rsi = t100;

    // 0x1416c079b: add rsi, rax
    rsi = t101;

    // 0x1416c07a5: add r13, 0x18
    r13 = t102;

    // 0x1416c07a9: and r13, r12
    r13 = t103;

    // 0x1416c07b0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3787;

    // 0x1416c07b7: adc ebx, 0
    rbx = t104;

    // 0x1416c07ba: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3609;

    // 0x1416c07c8: shl rbx, 0x27
    rbx = t105;

    // 0x1416c07cc: or rbx, r13
    rbx = t106;

    // 0x1416c07d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v3704;

    // 0x1416c07dd: imul rdi, r11
    rdi = t107;

    // 0x1416c07e1: sub r11, rbx
    r11 = t108;

    // 0x1416c07e4: imul rcx, r11
    rcx = t109;

    // 0x1416c07e8: sub rdi, rbx
    rdi = t110;

    // 0x1416c07eb: add rbx, rcx
    rbx = t111;

    // 0x1416c07ee: sub rdi, rcx
    rdi = t112;

    // 0x1416c07f1: sub r11, rcx
    r11 = t113;

    // 0x1416c07f4: mov r12, qword ptr [rbp - 0x10]
    r12 = v5974;

    // 0x1416c07fc: add rbx, rdi
    rbx = v7117;

    // 0x1416c07ff: sub r11, rdi
    r11 = v7133;

    // 0x1416c0802: mov r13, qword ptr [rbp - 0x68]
    r13 = v3541;

    // 0x1416c080a: add r11, rbx
    r11 = v7147;

    // 0x1416c0821: mov r11, qword ptr [rbp - 0x100]
    r11 = v3743;

    // 0x1416c0828: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4063;

    // 0x1416c082c: sub r11, rdx
    r11 = t114;

    // 0x1416c082f: imul r10, r11
    r10 = t115;

    // 0x1416c0836: sub rcx, r10
    rcx = t116;

    // 0x1416c0843: add rdi, rcx
    rdi = t117;

    // 0x1416c0846: lea rcx, [r10 + rdx]
    rcx = t118;

    // 0x1416c084a: sub r11, r10
    r11 = t119;

    // 0x1416c084d: mov r9, qword ptr [rbp - 8]
    r9 = v6003;

    // 0x1416c0855: add rcx, rdi
    rcx = v7239;

    // 0x1416c0858: sub r11, rdi
    r11 = v7241;

    // 0x1416c0860: add r11, rcx
    r11 = v7255;

    // 0x1416c086a: mov rax, qword ptr [rbp - 0x40]
    rax = v5842;

    // 0x1416c086e: sub r15, rax
    r15 = t120;

    // 0x1416c087b: add rcx, r15
    rcx = t121;

    // 0x1416c087e: add rax, qword ptr [rbp - 0x98]
    rax = t122;

    // 0x1416c0885: mov rdx, rax
    rdx = v7314;

    // 0x1416c0892: add rax, rdx
    rax = t123;

    // 0x1416c0899: add rax, rcx
    rax = v7326;

    // 0x1416c08ad: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5498;

    // 0x1416c08cd: add rcx, rsi
    rcx = v7371;

    // 0x1416c08d0: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7373;

    // 0x1416c08e5: imul rdi, r14
    rdi = t124;

    // 0x1416c08e9: sub rsi, rdi
    rsi = t125;

    // 0x1416c08f6: add rdx, rsi
    rdx = t126;

    // 0x1416c08fd: sub rsi, rdx
    rsi = v7407;

    // 0x1416c090a: add r9, rsi
    r9 = t127;

    // 0x1416c0911: sub rsi, r9
    rsi = v7429;

    // 0x1416c091e: add r10, rsi
    r10 = t128;

    // 0x1416c0925: add rax, qword ptr [rbp - 0x90]
    rax = v3678;

    // 0x1416c092f: add rax, rdi
    rax = t129;

    // 0x1416c0932: add rax, rdx
    rax = v7489;

    // 0x1416c0935: add rax, r9
    rax = v7497;

    // 0x1416c0938: add rax, r10
    rax = v7505;

    // 0x1416c0945: add rcx, rax
    rcx = t130;

    // 0x1416c0948: add rcx, qword ptr [rbp - 0x50]
    rcx = t131;

    // 0x1416c094c: mov r12, r8
    r12 = v6411;

    // 0x1416c0956: pop rbp
    rbp = v2057;

    // 0x1403d11c4: mov rsp, r12
    rsp = v7539;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6403;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6537;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6752;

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
    r9 = v6931;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7009;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7062;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7169;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7275;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d11d4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee77 = t139;
    *(uint8_t*)0x7fff001fee76 = t140;
    *(uint8_t*)0x7fff001fee75 = t141;
    *(uint8_t*)0x7fff001fee74 = t142;
    *(uint8_t*)0x7fff001fee73 = t143;
    *(uint8_t*)0x7fff001fee72 = t144;
    *(uint8_t*)0x7fff001fee71 = t145;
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
    *(uint8_t*)0x7fff001fee97 = t146;
    *(uint8_t*)0x7fff001fee96 = t147;
    *(uint8_t*)0x7fff001fee95 = t148;
    *(uint8_t*)0x7fff001fee94 = t149;
    *(uint8_t*)0x7fff001fee93 = t150;
    *(uint8_t*)0x7fff001fee92 = t151;
    *(uint8_t*)0x7fff001fee91 = t152;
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
    *(uint8_t*)0x7fff001feecf = t153;
    *(uint8_t*)0x7fff001feece = t154;
    *(uint8_t*)0x7fff001feecd = t155;
    *(uint8_t*)0x7fff001feecc = t156;
    *(uint8_t*)0x7fff001feecb = t157;
    *(uint8_t*)0x7fff001feeca = t158;
    *(uint8_t*)0x7fff001feec9 = t159;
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
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001fef2f = t167;
    *(uint8_t*)0x7fff001fef2e = t168;
    *(uint8_t*)0x7fff001fef2d = t169;
    *(uint8_t*)0x7fff001fef2c = t170;
    *(uint8_t*)0x7fff001fef2b = t171;
    *(uint8_t*)0x7fff001fef2a = t172;
    *(uint8_t*)0x7fff001fef29 = t173;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t174;
    *(uint8_t*)0x7fff001fef3e = t175;
    *(uint8_t*)0x7fff001fef3d = t176;
    *(uint8_t*)0x7fff001fef3c = t177;
    *(uint8_t*)0x7fff001fef3b = t178;
    *(uint8_t*)0x7fff001fef3a = t179;
    *(uint8_t*)0x7fff001fef39 = t180;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t181;
    *(uint8_t*)0x7fff001fef46 = t182;
    *(uint8_t*)0x7fff001fef45 = t183;
    *(uint8_t*)0x7fff001fef44 = t184;
    *(uint8_t*)0x7fff001fef43 = t185;
    *(uint8_t*)0x7fff001fef42 = t186;
    *(uint8_t*)0x7fff001fef41 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef97 = t195;
    *(uint8_t*)0x7fff001fef96 = t196;
    *(uint8_t*)0x7fff001fef95 = t197;
    *(uint8_t*)0x7fff001fef94 = t198;
    *(uint8_t*)0x7fff001fef93 = t199;
    *(uint8_t*)0x7fff001fef92 = t200;
    *(uint8_t*)0x7fff001fef91 = t201;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t202;
    *(uint8_t*)0x7fff001fef9e = t203;
    *(uint8_t*)0x7fff001fef9d = t204;
    *(uint8_t*)0x7fff001fef9c = t205;
    *(uint8_t*)0x7fff001fef9b = t206;
    *(uint8_t*)0x7fff001fef9a = t207;
    *(uint8_t*)0x7fff001fef99 = t208;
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
    *(uint8_t*)0x7fff001fefb7 = t209;
    *(uint8_t*)0x7fff001fefb6 = t210;
    *(uint8_t*)0x7fff001fefb5 = t211;
    *(uint8_t*)0x7fff001fefb4 = t212;
    *(uint8_t*)0x7fff001fefb3 = t213;
    *(uint8_t*)0x7fff001fefb2 = t214;
    *(uint8_t*)0x7fff001fefb1 = t215;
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

    // 0x14047f21a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142acdc66: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142acdc77: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416bfa47: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416bfa57: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t216;
    *(uint8_t*)0x7fff001fedae = t217;
    *(uint8_t*)0x7fff001fedad = t218;
    *(uint8_t*)0x7fff001fedac = t219;
    *(uint8_t*)0x7fff001fedab = t220;
    *(uint8_t*)0x7fff001fedaa = t221;
    *(uint8_t*)0x7fff001feda9 = t222;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1416bfa6e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x8f;
    *(uint8_t*)0x7fff001fedde = 0xe5;
    *(uint8_t*)0x7fff001feddd = 0x91;
    *(uint8_t*)0x7fff001feddc = 0x9;
    *(uint8_t*)0x7fff001feddb = 0x69;
    *(uint8_t*)0x7fff001fedda = 0xa8;
    *(uint8_t*)0x7fff001fedd9 = 0xe5;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1416bfa85: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2bd93d0cb3462b55;

    // 0x1416bfa8b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2847;

    // 0x1416bfa9e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2bd93d0cb3462b56;

    // 0x1416bfaa4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x1416bfac7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf5fb835b5247b509;

    // 0x1416bfada: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf5fb835b5247b50a;

    // 0x1416bfae0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2942;

    // 0x1416bfb56: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2957;

    // 0x1416bfb7f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x1416bfbd1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3236;

    // 0x1416bfc4f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3249;

    // 0x1416bfc78: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x7f;
    *(uint8_t*)0x7fff001fed7e = 0xa;
    *(uint8_t*)0x7fff001fed7d = 0x3a;
    *(uint8_t*)0x7fff001fed7c = 0xce;
    *(uint8_t*)0x7fff001fed7b = 0x1b;
    *(uint8_t*)0x7fff001fed7a = 0x56;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3349;

    // 0x1416bfcd9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3541;

    // 0x1416bfd13: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t223;
    *(uint8_t*)0x7fff001fed3e = t224;
    *(uint8_t*)0x7fff001fed3d = t225;
    *(uint8_t*)0x7fff001fed3c = t226;
    *(uint8_t*)0x7fff001fed3b = t227;
    *(uint8_t*)0x7fff001fed3a = t228;
    *(uint8_t*)0x7fff001fed39 = t229;
    *(uint64_t*)0x7fff001fed38 = v3609;

    // 0x1416bfd1e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xef;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x72;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0xbc;
    *(uint8_t*)0x7fff001fed99 = 0x29;
    *(uint64_t*)0x7fff001fed98 = v3624;

    // 0x1416bfd2a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t230;
    *(uint8_t*)0x7fff001fed6e = t231;
    *(uint8_t*)0x7fff001fed6d = t232;
    *(uint8_t*)0x7fff001fed6c = t233;
    *(uint8_t*)0x7fff001fed6b = t234;
    *(uint8_t*)0x7fff001fed6a = t235;
    *(uint8_t*)0x7fff001fed69 = t236;
    *(uint64_t*)0x7fff001fed68 = v3637;

    // 0x1416bfd36: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t237;
    *(uint8_t*)0x7fff001fed5e = t238;
    *(uint8_t*)0x7fff001fed5d = t239;
    *(uint8_t*)0x7fff001fed5c = t240;
    *(uint8_t*)0x7fff001fed5b = t241;
    *(uint8_t*)0x7fff001fed5a = t242;
    *(uint8_t*)0x7fff001fed59 = t243;
    *(uint64_t*)0x7fff001fed58 = v3650;

    // 0x1416bfd45: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t244;
    *(uint8_t*)0x7fff001fedf6 = t245;
    *(uint8_t*)0x7fff001fedf5 = t246;
    *(uint8_t*)0x7fff001fedf4 = t247;
    *(uint8_t*)0x7fff001fedf3 = t248;
    *(uint8_t*)0x7fff001fedf2 = t249;
    *(uint8_t*)0x7fff001fedf1 = t250;
    *(uint64_t*)0x7fff001fedf0 = v3663;

    // 0x1416bfd59: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3678;

    // 0x1416bfd68: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t251;
    *(uint8_t*)0x7fff001fed4e = t252;
    *(uint8_t*)0x7fff001fed4d = t253;
    *(uint8_t*)0x7fff001fed4c = t254;
    *(uint8_t*)0x7fff001fed4b = t255;
    *(uint8_t*)0x7fff001fed4a = t256;
    *(uint8_t*)0x7fff001fed49 = t257;
    *(uint64_t*)0x7fff001fed48 = v3691;

    // 0x1416bfd77: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t258;
    *(uint8_t*)0x7fff001fee16 = t259;
    *(uint8_t*)0x7fff001fee15 = t260;
    *(uint8_t*)0x7fff001fee14 = t261;
    *(uint8_t*)0x7fff001fee13 = t262;
    *(uint8_t*)0x7fff001fee12 = t263;
    *(uint8_t*)0x7fff001fee11 = t264;
    *(uint64_t*)0x7fff001fee10 = v3704;

    // 0x1416bfd83: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t265;
    *(uint8_t*)0x7fff001fed66 = t266;
    *(uint8_t*)0x7fff001fed65 = t267;
    *(uint8_t*)0x7fff001fed64 = t268;
    *(uint8_t*)0x7fff001fed63 = t269;
    *(uint8_t*)0x7fff001fed62 = t270;
    *(uint8_t*)0x7fff001fed61 = t271;
    *(uint64_t*)0x7fff001fed60 = v3717;

    // 0x1416bfd92: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t272;
    *(uint8_t*)0x7fff001fed56 = t273;
    *(uint8_t*)0x7fff001fed55 = t274;
    *(uint8_t*)0x7fff001fed54 = t275;
    *(uint8_t*)0x7fff001fed53 = t276;
    *(uint8_t*)0x7fff001fed52 = t277;
    *(uint8_t*)0x7fff001fed51 = t278;
    *(uint64_t*)0x7fff001fed50 = v3730;

    // 0x1416bfda1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t279;
    *(uint8_t*)0x7fff001fed36 = t280;
    *(uint8_t*)0x7fff001fed35 = t281;
    *(uint8_t*)0x7fff001fed34 = t282;
    *(uint8_t*)0x7fff001fed33 = t283;
    *(uint8_t*)0x7fff001fed32 = t284;
    *(uint8_t*)0x7fff001fed31 = t285;
    *(uint64_t*)0x7fff001fed30 = v3743;

    // 0x1416bfdd1: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t286;
    *(uint8_t*)0x7fff001fed46 = t287;
    *(uint8_t*)0x7fff001fed45 = t288;
    *(uint8_t*)0x7fff001fed44 = t289;
    *(uint8_t*)0x7fff001fed43 = t290;
    *(uint8_t*)0x7fff001fed42 = t291;
    *(uint8_t*)0x7fff001fed41 = t292;
    *(uint64_t*)0x7fff001fed40 = v3787;

    // 0x1416bfdd8: cmp rsi, rax
    *(bytes<0>*)<sym> = t293;

    // 0x1416bfddb: mov eax, r9d
    *(bytes<0>*)<sym> = t294;

    // 0x1416bfdde: adc eax, 0
    *(bytes<0>*)<sym> = t295;

    // 0x1416bfe0d: mov dword ptr [rsi + rax], edi
    *(uint32_t*)0x7fff001fedc0 = 0x49d5a0a0;

    // 0x1416bfeaa: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x49;
    *(uint8_t*)0x7fff001fedb2 = 0xd5;
    *(uint8_t*)0x7fff001fedb1 = 0xa0;
    *(uint64_t*)0x7fff001fedb0 = v4048;

    // 0x1416bfebc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x49;
    *(uint8_t*)0x7fff001fedba = 0xd5;
    *(uint8_t*)0x7fff001fedb9 = 0xa0;
    *(uint64_t*)0x7fff001fedb8 = v4063;

    // 0x1416bff07: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1416bff1b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4080;

    // 0x1416bff69: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4276;

    // 0x1416bff87: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4322;

    // 0x1416bff98: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4339;

    // 0x1416bffb1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4370;

    // 0x1416bffd6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4416;

    // 0x1416c001f: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0029: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0055: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x94;
    *(uint8_t*)0x7fff001fed94 = 0xd4;
    *(uint8_t*)0x7fff001fed93 = 0xe1;
    *(uint8_t*)0x7fff001fed92 = 0xc0;
    *(uint8_t*)0x7fff001fed91 = 0xb9;
    *(uint64_t*)0x7fff001fed90 = v4606;

    // 0x1416c005e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0067: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c00b5: cmp qword ptr [rbp - 0x28], r10
    *(bytes<0>*)<sym> = v4370;

    // 0x1416c00c8: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001fedc7 = t296;
    *(uint8_t*)0x7fff001fedc6 = t297;
    *(uint8_t*)0x7fff001fedc5 = t298;
    *(uint8_t*)0x7fff001fedc4 = t299;
    *(uint8_t*)0x7fff001fedc3 = t300;
    *(uint8_t*)0x7fff001fedc2 = t301;
    *(uint8_t*)0x7fff001fedc1 = t302;
    *(uint64_t*)0x7fff001fedc0 = v4779;

    // 0x1416c00cc: cmp r13, r10
    *(bytes<0>*)<sym> = v4434;

    // 0x1416c00f0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c00ff: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0130: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xde;
    *(uint8_t*)0x7fff001fedee = 0x60;
    *(uint8_t*)0x7fff001feded = 0x94;
    *(uint8_t*)0x7fff001fedec = 0xd4;
    *(uint8_t*)0x7fff001fedeb = 0xe1;
    *(uint8_t*)0x7fff001fedea = 0xc0;
    *(uint8_t*)0x7fff001fede9 = 0xb9;
    *(uint64_t*)0x7fff001fede8 = v4966;

    // 0x1416c02bc: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0xde;
    *(uint8_t*)0x7fff001ff00e = 0x60;
    *(uint8_t*)0x7fff001ff00d = 0x94;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0xe1;
    *(uint8_t*)0x7fff001ff00a = 0xc0;
    *(uint8_t*)0x7fff001ff009 = 0xb9;
    *(uint64_t*)0x7fff001ff008 = v5081;

    // 0x1416c02d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x61c8534509f31ff9;

    // 0x1416c030e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5498;

    // 0x1416c03ff: and ecx, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1416c0433: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t304;
    *(uint8_t*)0x7fff001fedf6 = t305;
    *(uint8_t*)0x7fff001fedf5 = t306;
    *(uint8_t*)0x7fff001fedf4 = t307;
    *(uint8_t*)0x7fff001fedf3 = t308;
    *(uint8_t*)0x7fff001fedf2 = t309;
    *(uint8_t*)0x7fff001fedf1 = t310;
    *(uint64_t*)0x7fff001fedf0 = v5842;

    // 0x1416c049e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5974;

    // 0x1416c04ad: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6003;

    // 0x1416c054d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t311;
    *(uint8_t*)0x7fff001fede6 = t312;
    *(uint8_t*)0x7fff001fede5 = t313;
    *(uint8_t*)0x7fff001fede4 = t314;
    *(uint8_t*)0x7fff001fede3 = t315;
    *(uint8_t*)0x7fff001fede2 = t316;
    *(uint8_t*)0x7fff001fede1 = t317;
    *(uint64_t*)0x7fff001fede0 = v6208;

    // 0x1416c056a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5768;

    // 0x1416c0585: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v5789;

    // 0x1416c05bb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6379;

    // 0x1416c05c9: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v6216;

    // 0x1416c05cc: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t332;
    *(uint8_t*)0x7fff001fee4e = t333;
    *(uint8_t*)0x7fff001fee4d = t334;
    *(uint8_t*)0x7fff001fee4c = t335;
    *(uint8_t*)0x7fff001fee4b = t336;
    *(uint8_t*)0x7fff001fee4a = t337;
    *(uint8_t*)0x7fff001fee49 = t338;
    *(uint64_t*)0x7fff001fee48 = v6403;

    // 0x1416c062f: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t339;
    *(uint8_t*)0x7fff001fee76 = t340;
    *(uint8_t*)0x7fff001fee75 = t341;
    *(uint8_t*)0x7fff001fee74 = t342;
    *(uint8_t*)0x7fff001fee73 = t343;
    *(uint8_t*)0x7fff001fee72 = t344;
    *(uint8_t*)0x7fff001fee71 = t345;
    *(uint64_t*)0x7fff001fee70 = v6537;

    // 0x1416c0722: or r14d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x1416c0725: cmp rax, rdx
    *(bytes<0>*)<sym> = t347;

    // 0x1416c0728: adc edi, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x1416c072d: cmp rax, r11
    *(bytes<0>*)<sym> = t349;

    // 0x1416c0730: sbb edi, r14d
    *(bytes<0>*)<sym> = t350;

    // 0x1416c0733: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
    *(uint64_t*)0x7fff001fee90 = v6752;

    // 0x1416c0766: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v6931;

    // 0x1416c079e: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
    *(uint64_t*)0x7fff001fef30 = v7009;

    // 0x1416c07ac: cmp r13, 0x18
    *(bytes<0>*)<sym> = t372;

    // 0x1416c07b7: adc ebx, 0
    *(bytes<0>*)<sym> = t373;

    // 0x1416c07c1: mov qword ptr [r8 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t374;
    *(uint8_t*)0x7fff001fef46 = t375;
    *(uint8_t*)0x7fff001fef45 = t376;
    *(uint8_t*)0x7fff001fef44 = t377;
    *(uint8_t*)0x7fff001fef43 = t378;
    *(uint8_t*)0x7fff001fef42 = t379;
    *(uint8_t*)0x7fff001fef41 = t380;
    *(uint64_t*)0x7fff001fef40 = v7062;

    // 0x1416c080d: mov qword ptr [r8 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t381;
    *(uint8_t*)0x7fff001fef66 = t382;
    *(uint8_t*)0x7fff001fef65 = t383;
    *(uint8_t*)0x7fff001fef64 = t384;
    *(uint8_t*)0x7fff001fef63 = t385;
    *(uint8_t*)0x7fff001fef62 = t386;
    *(uint8_t*)0x7fff001fef61 = t387;
    *(uint64_t*)0x7fff001fef60 = v7169;

    // 0x1416c0863: mov qword ptr [r8 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v7275;

    // 0x1416c089c: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t395;
    *(uint8_t*)0x7fff001fefde = t396;
    *(uint8_t*)0x7fff001fefdd = t397;
    *(uint8_t*)0x7fff001fefdc = t398;
    *(uint8_t*)0x7fff001fefdb = t399;
    *(uint8_t*)0x7fff001fefda = t400;
    *(uint8_t*)0x7fff001fefd9 = t401;
    *(uint64_t*)0x7fff001fefd8 = v7338;

    // 0x1403d11c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1403d11cc;

    // 0x1403d11d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1403d11d8;

    // 0xde6094d4e1c0b94d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t402;
    *(uint8_t*)0xde6094d4e1c0b94d = t402;

    // 0xde6094d4e1c0b94f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t403;
    *(uint8_t*)0xde6094d4e1c0b94d = t403;

    // 0xde6094d4e1c0b951: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t404;
    *(uint8_t*)0xde6094d4e1c0b94d = t404;

    // 0xde6094d4e1c0b953: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t405;
    *(uint8_t*)0xde6094d4e1c0b94d = t405;

    // 0xde6094d4e1c0b955: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t406;
    *(uint8_t*)0xde6094d4e1c0b94d = t406;

    // 0xde6094d4e1c0b957: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t407;
    *(uint8_t*)0xde6094d4e1c0b94d = t407;

    // 0xde6094d4e1c0b959: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t408;
    *(uint8_t*)0xde6094d4e1c0b94d = t408;

    // 0xde6094d4e1c0b95b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t409;
    *(uint8_t*)0xde6094d4e1c0b94d = t409;

    // 0xde6094d4e1c0b95d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t410;
    *(uint8_t*)0xde6094d4e1c0b94d = t410;

    // 0xde6094d4e1c0b95f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t411;
    *(uint8_t*)0xde6094d4e1c0b94d = t411;

    // 0xde6094d4e1c0b961: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t412;
    *(uint8_t*)0xde6094d4e1c0b94d = t412;

    // 0xde6094d4e1c0b963: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t413;
    *(uint8_t*)0xde6094d4e1c0b94d = t413;

    // 0xde6094d4e1c0b965: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t414;
    *(uint8_t*)0xde6094d4e1c0b94d = t414;

    // 0xde6094d4e1c0b967: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t415;
    *(uint8_t*)0xde6094d4e1c0b94d = t415;

    // 0xde6094d4e1c0b969: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t416;
    *(uint8_t*)0xde6094d4e1c0b94d = t416;

    // 0xde6094d4e1c0b96b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t417;
    *(uint8_t*)0xde6094d4e1c0b94d = t417;

    // 0xde6094d4e1c0b96d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t418;
    *(uint8_t*)0xde6094d4e1c0b94d = t418;

    // 0xde6094d4e1c0b96f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t419;
    *(uint8_t*)0xde6094d4e1c0b94d = t419;

    // 0xde6094d4e1c0b971: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t420;
    *(uint8_t*)0xde6094d4e1c0b94d = t420;

    // 0xde6094d4e1c0b973: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t421;
    *(uint8_t*)0xde6094d4e1c0b94d = t421;

    // 0xde6094d4e1c0b975: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t422;
    *(uint8_t*)0xde6094d4e1c0b94d = t422;

    // 0xde6094d4e1c0b977: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t423;
    *(uint8_t*)0xde6094d4e1c0b94d = t423;

    // 0xde6094d4e1c0b979: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t424;
    *(uint8_t*)0xde6094d4e1c0b94d = t424;

    // 0xde6094d4e1c0b97b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t425;
    *(uint8_t*)0xde6094d4e1c0b94d = t425;

    // 0xde6094d4e1c0b97d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t426;
    *(uint8_t*)0xde6094d4e1c0b94d = t426;

    // 0xde6094d4e1c0b97f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t427;
    *(uint8_t*)0xde6094d4e1c0b94d = t427;

    // 0xde6094d4e1c0b981: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t428;
    *(uint8_t*)0xde6094d4e1c0b94d = t428;

    // 0xde6094d4e1c0b983: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t429;
    *(uint8_t*)0xde6094d4e1c0b94d = t429;

    // 0xde6094d4e1c0b985: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t430;
    *(uint8_t*)0xde6094d4e1c0b94d = t430;

    // 0xde6094d4e1c0b987: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t431;
    *(uint8_t*)0xde6094d4e1c0b94d = t431;

    // 0xde6094d4e1c0b989: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t432;
    *(uint8_t*)0xde6094d4e1c0b94d = t432;

    // 0xde6094d4e1c0b98b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t433;
    *(uint8_t*)0xde6094d4e1c0b94d = t433;

    // 0xde6094d4e1c0b98d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t434;
    *(uint8_t*)0xde6094d4e1c0b94d = t434;

    // 0xde6094d4e1c0b98f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t435;
    *(uint8_t*)0xde6094d4e1c0b94d = t435;

    // 0xde6094d4e1c0b991: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t436;
    *(uint8_t*)0xde6094d4e1c0b94d = t436;

    // 0xde6094d4e1c0b993: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t437;
    *(uint8_t*)0xde6094d4e1c0b94d = t437;

    // 0xde6094d4e1c0b995: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t438;
    *(uint8_t*)0xde6094d4e1c0b94d = t438;

    // 0xde6094d4e1c0b997: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t439;
    *(uint8_t*)0xde6094d4e1c0b94d = t439;

    // 0xde6094d4e1c0b999: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t440;
    *(uint8_t*)0xde6094d4e1c0b94d = t440;

    // 0xde6094d4e1c0b99b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t441;
    *(uint8_t*)0xde6094d4e1c0b94d = t441;

    // 0xde6094d4e1c0b99d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t442;
    *(uint8_t*)0xde6094d4e1c0b94d = t442;

    // 0xde6094d4e1c0b99f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t443;
    *(uint8_t*)0xde6094d4e1c0b94d = t443;

    // 0xde6094d4e1c0b9a1: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t444;
    *(uint8_t*)0xde6094d4e1c0b94d = t444;
```
