# Devirtualized pseudocode — chain driver_1404292a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404292a9` |
| seed | `0xc070d9b844f0189e` |
| insns_emulated | `4000` |
| expected_insns | `947` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88601ab30712ac71` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 7079 |
| stmts after lifting | 7980 |
| constant-only writes before fold | 7134 |
| constant-only writes after fold  | 7134 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6578 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x88601ab307129513
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88601ab30712ac73
```

## CSE common sub-expressions

```
    t1 = (v2961 * v2792)
    t2 = zext<?>(v3942)
    t3 = (v4487 ^ v4483)
    t4 = (v4489 * v4483)
    t5 = (v4500 >> 0x3c)
    t6 = (v4509 >> 0x20)
    t7 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
    t8 = (v4527 ^ v4525)
    t9 = (v4531 * v4525)
   t10 = (v4542 >> 0x3c)
   t11 = (v4551 >> 0x20)
   t12 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t13 = (v4518 ^ v4496)
   t14 = (v4567 * v4483)
   t15 = (v4560 ^ v4538)
   t16 = (v4578 * v4525)
   t17 = (v4574 ^ v4585)
   t18 = (v4596 ^ v4589)
   t19 = (v4620 ^ v4618)
   t20 = (v4622 * v4618)
   t21 = (v4633 >> 0x3c)
   t22 = (v4642 >> 0x20)
   t23 = (v4644 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t24 = (v4651 ^ v4629)
   t25 = (v4658 * v4618)
   t26 = (v4665 ^ v4585)
   t27 = (v4676 ^ v4669)
   t28 = (v4700 ^ v4698)
   t29 = (v4702 * v4698)
   t30 = (v4713 >> 0x3c)
   t31 = (v4722 >> 0x20)
   t32 = (v4724 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
   t33 = (v4731 ^ v4709)
   t34 = (v4738 * v4698)
   t35 = (v4745 ^ v4585)
   t36 = (v4756 ^ v4749)
   t37 = (v4818 | v4605)
   t38 = (v4820 | v4765)
   t39 = concat(0x0, ((v4839 == 1) ? 0x1 : 0x0))
   t40 = (v4847 ^ v4845)
   t41 = (v4849 * v4845)
   t42 = (v4860 >> 0x3c)
   t43 = (v4869 >> 0x20)
   t44 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t45 = (v4878 ^ v4856)
   t46 = (v4903 * v4845)
   t47 = (v4910 ^ v4585)
   t48 = (v4937 + v4929)
   t49 = (v5937 >> 0x3e)
   t50 = (v6061 & v6057)
   t51 = (v6063 + v6063)
   t52 = (v6057 + v6059)
   t53 = (v6078 - v6070)
   t54 = (v6098 & v6096)
   t55 = (v6086 & v6096)
   t56 = (v6114 >> 0x26)
   t57 = (v6059 >> 0x25)
   t58 = zext<?>(v6130)
   t59 = (v6088 & v6096)
   t60 = concat(0x0, (((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v6164)
   t62 = zext<?>(v6180)
   t63 = zext<?>(v6189)
   t64 = zext<?>(v6198)
   t65 = (v6199 << 0x26)
   t66 = (v6207 | v6140)
   t67 = (v6221 | v4678)
   t68 = (v6234 - v6214)
   t69 = concat(extract<63:8>(v6165), 0x1)
   t70 = (v6223 | v4598)
   t71 = concat(extract<63:8>(v6253), ((v6258 == 0) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v6253), (((v6258 == 0) ? 0x1 : 0x0) | 0x1))
   t73 = concat(extract<63:8>(v6253), ((((v6258 == 0) ? 0x1 : 0x0) | 0x1) & 0x97))
   t74 = zext<?>(v6277)
   t75 = (v6236 * v6282)
   t76 = (v6289 + v6214)
   t77 = (v6312 - v6214)
   t78 = (v6314 * v6282)
   t79 = (v6322 + v6214)
   t80 = (v6363 * v6370)
   t81 = (v6378 * v6376)
   t82 = (v6380 + v2968)
   t83 = (v6372 * v6392)
   t84 = (v6398 * v6370)
   t85 = (v6370 * v6376)
   t86 = (v6400 + v3960)
   t87 = (v6408 + v6394)
   t88 = (v6404 + v6394)
   t89 = (v6479 >> 0x26)
   t90 = zext<?>(v6490)
   t91 = zext<?>(v6493)
   t92 = (0xffffffffffffffff + v6477)
   t93 = (v6501 & v6096)
   t94 = concat(0x0, ((v6523 == 0) ? 0x1 : 0x0))
   t95 = zext<?>(v6527)
   t96 = (v6477 & v6096)
   t97 = zext<?>(v6551)
   t98 = zext<?>(v6560)
   t99 = (v6561 << 0x26)
  t100 = (v6569 | v6536)
  t101 = (v6583 - v6576)
  t102 = (v6585 * v6282)
  t103 = (v6593 + v6576)
  t104 = (v6667 - v6660)
  t105 = (v6677 + v6669)
  t106 = (v6701 ^ v6697)
  t107 = (v6703 * v6697)
  t108 = (v6714 >> 0x3c)
  t109 = (v6723 >> 0x20)
  t110 = (v6725 >> (zext<64>(extract<7:0>(v6716)) & 0x3f))
  t111 = (v6679 * v6282)
  t112 = (v6689 + v6739)
  t113 = (v6732 ^ v6710)
  t114 = (v6751 * v6697)
  t115 = (v6764 ^ v6762)
  t116 = (v6766 * v6762)
  t117 = (v6777 >> 0x3c)
  t118 = (v6786 >> 0x20)
  t119 = (v6788 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
  t120 = (v6795 ^ v6773)
  t121 = (v6802 * v6762)
  t122 = (v6758 ^ v6809)
  t123 = (v6822 ^ v6820)
  t124 = (v6824 * v6820)
  t125 = (v6835 >> 0x3c)
  t126 = (v6844 >> 0x20)
  t127 = (v6846 >> (zext<64>(extract<7:0>(v6837)) & 0x3f))
  t128 = (v6860 ^ v6813)
  t129 = (v6853 ^ v6831)
  t130 = (v6869 * v6820)
  t131 = (v6876 ^ v6809)
  t132 = (v6699 ^ v6887)
  t133 = (v6889 * v6887)
  t134 = (v6900 >> 0x3c)
  t135 = (v6909 >> 0x20)
  t136 = (v6911 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
  t137 = (v6925 ^ v6880)
  t138 = (v6927 | v6862)
  t139 = (v6918 ^ v6896)
  t140 = (v6941 * v6887)
  t141 = (v6948 ^ v6809)
  t142 = (v6959 ^ v6952)
  t143 = (v6961 | v6934)
  t144 = concat(0x0, ((v6980 == 0) ? 0x1 : 0x0))
  t145 = (v7088 & 0xffffffffffffff00)
  t146 = (v7084 | v7090)
  t147 = (v7104 * v7097)
  t148 = (v7106 - v7086)
  t149 = (v7097 - v7086)
  t150 = (v7173 - v7175)
  t151 = (v7177 * v6282)
  t152 = (v7185 + v7175)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2792)
  t238 = extract<55:48>(v2792)
  t239 = extract<47:40>(v2792)
  t240 = extract<39:32>(v2792)
  t241 = extract<31:24>(v2792)
  t242 = extract<23:16>(v2792)
  t243 = extract<15:8>(v2792)
  t244 = extract<63:56>(v2968)
  t245 = extract<55:48>(v2968)
  t246 = extract<47:40>(v2968)
  t247 = extract<39:32>(v2968)
  t248 = extract<31:24>(v2968)
  t249 = extract<23:16>(v2968)
  t250 = extract<15:8>(v2968)
  t251 = extract<63:56>(v2998)
  t252 = extract<55:48>(v2998)
  t253 = extract<47:40>(v2998)
  t254 = extract<39:32>(v2998)
  t255 = extract<31:24>(v2998)
  t256 = extract<23:16>(v2998)
  t257 = extract<15:8>(v2998)
  t258 = extract<63:56>(v3011)
  t259 = extract<55:48>(v3011)
  t260 = extract<47:40>(v3011)
  t261 = extract<39:32>(v3011)
  t262 = extract<31:24>(v3011)
  t263 = extract<23:16>(v3011)
  t264 = extract<15:8>(v3011)
  t265 = extract<63:56>(v3037)
  t266 = extract<55:48>(v3037)
  t267 = extract<47:40>(v3037)
  t268 = extract<39:32>(v3037)
  t269 = extract<31:24>(v3037)
  t270 = extract<23:16>(v3037)
  t271 = extract<15:8>(v3037)
  t272 = extract<63:56>(v3052)
  t273 = extract<55:48>(v3052)
  t274 = extract<47:40>(v3052)
  t275 = extract<39:32>(v3052)
  t276 = extract<31:24>(v3052)
  t277 = extract<23:16>(v3052)
  t278 = extract<15:8>(v3052)
  t279 = extract<63:56>(v3067)
  t280 = extract<55:48>(v3067)
  t281 = extract<47:40>(v3067)
  t282 = extract<39:32>(v3067)
  t283 = extract<31:24>(v3067)
  t284 = extract<23:16>(v3067)
  t285 = extract<15:8>(v3067)
  t286 = extract<63:56>(v3080)
  t287 = extract<55:48>(v3080)
  t288 = extract<47:40>(v3080)
  t289 = extract<39:32>(v3080)
  t290 = extract<31:24>(v3080)
  t291 = extract<23:16>(v3080)
  t292 = extract<15:8>(v3080)
  t293 = extract<63:56>(v3093)
  t294 = extract<55:48>(v3093)
  t295 = extract<47:40>(v3093)
  t296 = extract<39:32>(v3093)
  t297 = extract<31:24>(v3093)
  t298 = extract<23:16>(v3093)
  t299 = extract<15:8>(v3093)
  t300 = extract<63:56>(v2972)
  t301 = extract<55:48>(v2972)
  t302 = extract<47:40>(v2972)
  t303 = extract<39:32>(v2972)
  t304 = extract<31:24>(v2972)
  t305 = extract<23:16>(v2972)
  t306 = extract<15:8>(v2972)
  t307 = extract<63:56>(v3925)
  t308 = extract<55:48>(v3925)
  t309 = extract<47:40>(v3925)
  t310 = extract<39:32>(v3925)
  t311 = extract<31:24>(v3925)
  t312 = extract<23:16>(v3925)
  t313 = extract<15:8>(v3925)
  t314 = extract<31:0>(v2972)
  t315 = extract<63:56>(v3943)
  t316 = extract<55:48>(v3943)
  t317 = extract<47:40>(v3943)
  t318 = extract<39:32>(v3943)
  t319 = extract<63:56>(v3960)
  t320 = extract<55:48>(v3960)
  t321 = extract<47:40>(v3960)
  t322 = extract<39:32>(v3960)
  t323 = extract<31:24>(v3960)
  t324 = extract<23:16>(v3960)
  t325 = extract<15:8>(v3960)
  t326 = extract<63:56>(v4598)
  t327 = extract<55:48>(v4598)
  t328 = extract<47:40>(v4598)
  t329 = extract<39:32>(v4598)
  t330 = extract<31:24>(v4598)
  t331 = extract<23:16>(v4598)
  t332 = extract<15:8>(v4598)
  t333 = extract<63:56>(v4678)
  t334 = extract<55:48>(v4678)
  t335 = extract<47:40>(v4678)
  t336 = extract<39:32>(v4678)
  t337 = extract<31:24>(v4678)
  t338 = extract<23:16>(v4678)
  t339 = extract<15:8>(v4678)
  t340 = extract<63:56>(v4758)
  t341 = extract<55:48>(v4758)
  t342 = extract<47:40>(v4758)
  t343 = extract<39:32>(v4758)
  t344 = extract<31:24>(v4758)
  t345 = extract<23:16>(v4758)
  t346 = extract<15:8>(v4758)
  t347 = (extract<31:0>(v6123) & 0x66d920)
  t348 = (v6140 - v6107)
  t349 = (extract<31:0>(v6162) | v6130)
  t350 = (v6107 - v6100)
  t351 = (extract<31:0>(v6116) + zext<?>(v6174))
  t352 = (v6180 - v6164)
  t353 = (v6189 + 0x2336c90)
  t354 = ((((v6258 == 0) ? 0x1 : 0x0) | 0x1) & 0x97)
  t355 = zext<?>(v6276)
  t356 = extract<63:56>(v6293)
  t357 = extract<55:48>(v6293)
  t358 = extract<47:40>(v6293)
  t359 = extract<39:32>(v6293)
  t360 = extract<31:24>(v6293)
  t361 = extract<23:16>(v6293)
  t362 = extract<15:8>(v6293)
  t363 = extract<63:56>(v6326)
  t364 = extract<55:48>(v6326)
  t365 = extract<47:40>(v6326)
  t366 = extract<39:32>(v6326)
  t367 = extract<31:24>(v6326)
  t368 = extract<23:16>(v6326)
  t369 = extract<15:8>(v6326)
  t370 = extract<63:56>(v6458)
  t371 = extract<55:48>(v6458)
  t372 = extract<47:40>(v6458)
  t373 = extract<39:32>(v6458)
  t374 = extract<31:24>(v6458)
  t375 = extract<23:16>(v6458)
  t376 = extract<15:8>(v6458)
  t377 = extract<31:0>(v6481)
  t378 = (v6490 | 0x3ff)
  t379 = (v6503 - v6096)
  t380 = (extract<31:0>(v6525) + extract<31:0>(v6481))
  t381 = (v6503 - v6536)
  t382 = (v6527 - (v6493 + zext<?>(v6545)))
  t383 = (v6551 + 0x3ff)
  t384 = extract<63:56>(v6597)
  t385 = extract<55:48>(v6597)
  t386 = extract<47:40>(v6597)
  t387 = extract<39:32>(v6597)
  t388 = extract<31:24>(v6597)
  t389 = extract<23:16>(v6597)
  t390 = extract<15:8>(v6597)
  t391 = extract<63:56>(v7008)
  t392 = extract<55:48>(v7008)
  t393 = extract<47:40>(v7008)
  t394 = extract<39:32>(v7008)
  t395 = extract<31:24>(v7008)
  t396 = extract<23:16>(v7008)
  t397 = extract<15:8>(v7008)
  t398 = extract<63:56>(v7021)
  t399 = extract<55:48>(v7021)
  t400 = extract<47:40>(v7021)
  t401 = extract<39:32>(v7021)
  t402 = extract<31:24>(v7021)
  t403 = extract<23:16>(v7021)
  t404 = extract<15:8>(v7021)
  t405 = extract<63:56>(v7034)
  t406 = extract<55:48>(v7034)
  t407 = extract<47:40>(v7034)
  t408 = extract<39:32>(v7034)
  t409 = extract<31:24>(v7034)
  t410 = extract<23:16>(v7034)
  t411 = extract<15:8>(v7034)
  t412 = extract<63:56>(v7047)
  t413 = extract<55:48>(v7047)
  t414 = extract<47:40>(v7047)
  t415 = extract<39:32>(v7047)
  t416 = extract<31:24>(v7047)
  t417 = extract<23:16>(v7047)
  t418 = extract<15:8>(v7047)
  t419 = extract<63:56>(v6743)
  t420 = extract<55:48>(v6743)
  t421 = extract<47:40>(v6743)
  t422 = extract<39:32>(v6743)
  t423 = extract<31:24>(v6743)
  t424 = extract<23:16>(v6743)
  t425 = extract<15:8>(v6743)
  t426 = extract<63:56>(v7154)
  t427 = extract<55:48>(v7154)
  t428 = extract<47:40>(v7154)
  t429 = extract<39:32>(v7154)
  t430 = extract<31:24>(v7154)
  t431 = extract<23:16>(v7154)
  t432 = extract<15:8>(v7154)
  t433 = extract<63:56>(v7189)
  t434 = extract<55:48>(v7189)
  t435 = extract<47:40>(v7189)
  t436 = extract<39:32>(v7189)
  t437 = extract<31:24>(v7189)
  t438 = extract<23:16>(v7189)
  t439 = extract<15:8>(v7189)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a160cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420b16b4: mov rbp, rsp
    rbp = v2770;

    // 0x1420b16be: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1420b16c7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1420b16cf: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1420b1725: mov r13, rdi
    r13 = v2835;

    // 0x1420b1736: mov rcx, rdi
    rcx = v2905;

    // 0x1420b1739: mov rbx, rdi
    rbx = v2905;

    // 0x1420b173f: mov rdi, rcx
    rdi = v2911;

    // 0x1420b1752: imul r8, rdx
    r8 = v2931;

    // 0x1420b1769: imul rdi, r9
    rdi = t1;

    // 0x1420b176d: mov r8, rdi
    r8 = v2968;

    // 0x1420b1774: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1420b177f: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1420b1788: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1420b179a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1420b17a9: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1420b17b1: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1420b17bd: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1420b17c5: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1420b17d4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1420b17e3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1420b1814: mov rdi, rbx
    rdi = v2909;

    // 0x1420b1817: mov r14, rbx
    r14 = v2909;

    // 0x1420b181d: mov rsi, rdi
    rsi = v3143;

    // 0x1420b1830: imul r8, rdx
    r8 = v3163;

    // 0x1420b184e: mov rbx, r8
    rbx = v3208;

    // 0x1420b185e: mov r8, rax
    r8 = v2805;

    // 0x1420b1874: mov r8, rsi
    r8 = v3241;

    // 0x1420b1894: imul rsi, rdx
    rsi = v3270;

    // 0x1420b18fa: add r14, rdi
    r14 = v3405;

    // 0x1420b190f: sub rcx, rax
    rcx = v3319;

    // 0x1420b191f: add r15, rax
    r15 = v3327;

    // 0x1420b1926: add r15, rdx
    r15 = v3468;

    // 0x1420b1929: mov rsi, r11
    rsi = v3065;

    // 0x1420b193a: mov rax, rsi
    rax = v3490;

    // 0x1420b1940: mov rcx, rax
    rcx = v3501;

    // 0x1420b197c: mov rdi, rax
    rdi = v3551;

    // 0x1420b197f: add rdi, rcx
    rdi = v3506;

    // 0x1420b19ae: mov r11, rdi
    r11 = v3589;

    // 0x1420b19b1: mov rcx, rdi
    rcx = v3589;

    // 0x1420b1a01: mov r10, rcx
    r10 = v3662;

    // 0x1420b1a0b: mov rsi, rcx
    rsi = v3662;

    // 0x1420b1a4f: mov r8, qword ptr [r8 + r12]
    r8 = v2972;

    // 0x1420b1a61: mov r9, qword ptr [rbp - 0x20]
    r9 = v3572;

    // 0x1420b1a65: mov r8d, dword ptr [r9 + r8]
    r8 = t2;

    // 0x1420b1a7e: mov r8, qword ptr [r8 + r14]
    r8 = v2972;

    // 0x1420b1ad5: mov r14, qword ptr [rbp - 8]
    r14 = v2854;

    // 0x1420b1add: add rcx, rsi
    rcx = v4027;

    // 0x1420b1af8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3065;

    // 0x1420b1afc: mov rsi, rdx
    rsi = v4109;

    // 0x1420b1aff: xor rsi, rax
    rsi = v4107;

    // 0x1420b1b06: mov rcx, rsi
    rcx = v4120;

    // 0x1420b1b0d: mov r9, rsi
    r9 = v4120;

    // 0x1420b1b21: mov r8, rdx
    r8 = v4109;

    // 0x1420b1b24: mov rbx, rdx
    rbx = v4109;

    // 0x1420b1b27: xor r8, rdi
    r8 = v4149;

    // 0x1420b1b2e: mov rcx, r8
    rcx = v4162;

    // 0x1420b1b35: mov rdx, r8
    rdx = v4162;

    // 0x1420b1b57: mov rdi, rbx
    rdi = v4153;

    // 0x1420b1b5a: xor rdi, rsi
    rdi = v4213;

    // 0x1420b1b61: mov rcx, rdi
    rcx = v4224;

    // 0x1420b1b68: mov rax, rdi
    rax = v4224;

    // 0x1420b1b86: mov rdi, rbx
    rdi = v4153;

    // 0x1420b1b89: xor rdi, rsi
    rdi = v4271;

    // 0x1420b1b90: mov rcx, rdi
    rcx = v4282;

    // 0x1420b1b97: mov r8, rdi
    r8 = v4282;

    // 0x1420b1bef: mov r8, rbx
    r8 = v4153;

    // 0x1420b1bf2: xor r8, rdi
    r8 = v4391;

    // 0x1420b1bf9: mov rcx, r8
    rcx = v4402;

    // 0x1420b1c00: mov r9, r8
    r9 = v4402;

    // 0x1420b1c2b: mov r11, rcx
    r11 = v4463;

    // 0x1420b1c3c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2968;

    // 0x1420b1c40: mov r8, rdx
    r8 = v4485;

    // 0x1420b1c43: xor r8, rdi
    r8 = t3;

    // 0x1420b1c46: imul r8, rdi
    r8 = t4;

    // 0x1420b1c4a: mov rcx, r8
    rcx = v4496;

    // 0x1420b1c4d: shr rcx, 0x3c
    rcx = t5;

    // 0x1420b1c51: mov rsi, r8
    rsi = v4496;

    // 0x1420b1c54: shr rsi, 0x20
    rsi = t6;

    // 0x1420b1c58: shr rsi, cl
    rsi = t7;

    // 0x1420b1c65: mov r10, rdx
    r10 = v4485;

    // 0x1420b1c68: mov r15, rdx
    r15 = v4485;

    // 0x1420b1c6b: xor r10, r9
    r10 = t8;

    // 0x1420b1c6e: imul r10, r9
    r10 = t9;

    // 0x1420b1c72: mov rcx, r10
    rcx = v4538;

    // 0x1420b1c75: shr rcx, 0x3c
    rcx = t10;

    // 0x1420b1c79: mov rdx, r10
    rdx = v4538;

    // 0x1420b1c7c: shr rdx, 0x20
    rdx = t11;

    // 0x1420b1c80: shr rdx, cl
    rdx = t12;

    // 0x1420b1c83: xor rsi, r8
    rsi = t13;

    // 0x1420b1c86: imul rsi, rdi
    rsi = t14;

    // 0x1420b1c8a: xor rdx, r10
    rdx = t15;

    // 0x1420b1c8d: imul rdx, r9
    rdx = t16;

    // 0x1420b1c91: xor rsi, rdx
    rsi = t17;

    // 0x1420b1c9e: xor rcx, rsi
    rcx = t18;

    // 0x1420b1ca1: mov r12, rcx
    r12 = v4598;

    // 0x1420b1cb5: mov rdi, r15
    rdi = v4529;

    // 0x1420b1cb8: xor rdi, rsi
    rdi = t19;

    // 0x1420b1cbb: imul rdi, rsi
    rdi = t20;

    // 0x1420b1cbf: mov rcx, rdi
    rcx = v4629;

    // 0x1420b1cc2: shr rcx, 0x3c
    rcx = t21;

    // 0x1420b1cc6: mov r8, rdi
    r8 = v4629;

    // 0x1420b1cc9: shr r8, 0x20
    r8 = t22;

    // 0x1420b1ccd: shr r8, cl
    r8 = t23;

    // 0x1420b1cd0: xor r8, rdi
    r8 = t24;

    // 0x1420b1cd3: imul r8, rsi
    r8 = t25;

    // 0x1420b1cd7: xor r8, rdx
    r8 = t26;

    // 0x1420b1ce4: xor rcx, r8
    rcx = t27;

    // 0x1420b1ce7: mov r13, rcx
    r13 = v4678;

    // 0x1420b1cfb: mov rdi, r15
    rdi = v4529;

    // 0x1420b1cfe: xor rdi, rsi
    rdi = t28;

    // 0x1420b1d01: imul rdi, rsi
    rdi = t29;

    // 0x1420b1d05: mov rcx, rdi
    rcx = v4709;

    // 0x1420b1d08: shr rcx, 0x3c
    rcx = t30;

    // 0x1420b1d0c: mov r8, rdi
    r8 = v4709;

    // 0x1420b1d0f: shr r8, 0x20
    r8 = t31;

    // 0x1420b1d13: shr r8, cl
    r8 = t32;

    // 0x1420b1d16: xor r8, rdi
    r8 = t33;

    // 0x1420b1d19: imul r8, rsi
    r8 = t34;

    // 0x1420b1d1d: xor r8, rdx
    r8 = t35;

    // 0x1420b1d2a: xor rcx, r8
    rcx = t36;

    // 0x1420b1d2d: mov r8, rcx
    r8 = v4758;

    // 0x1420b1d3b: mov r9, qword ptr [rbp - 0x40]
    r9 = v2807;

    // 0x1420b1d56: sub rsi, rax
    rsi = v4804;

    // 0x1420b1d5d: mov rcx, r13
    rcx = v4685;

    // 0x1420b1d60: or rcx, r12
    rcx = t37;

    // 0x1420b1d65: or rcx, r8
    rcx = t38;

    // 0x1420b1d68: sete dil
    rdi = t39;

    // 0x1420b1d6c: mov r11, rdi
    r11 = v4841;

    // 0x1420b1d79: mov r8, r15
    r8 = v4529;

    // 0x1420b1d7c: xor r8, rdi
    r8 = t40;

    // 0x1420b1d7f: imul r8, rdi
    r8 = t41;

    // 0x1420b1d83: mov rcx, r8
    rcx = v4856;

    // 0x1420b1d86: shr rcx, 0x3c
    rcx = t42;

    // 0x1420b1d8a: mov r10, r8
    r10 = v4856;

    // 0x1420b1d8d: shr r10, 0x20
    r10 = t43;

    // 0x1420b1d91: shr r10, cl
    r10 = t44;

    // 0x1420b1d9b: xor r10, r8
    r10 = t45;

    // 0x1420b1d9e: imul r10, rdi
    r10 = t46;

    // 0x1420b1da2: xor r10, rdx
    r10 = t47;

    // 0x1420b1da5: add rsi, rax
    rsi = v4778;

    // 0x1420b1da8: sub r10, rsi
    r10 = v4914;

    // 0x1420b1db5: add r14, r10
    r14 = t48;

    // 0x1420b1dc2: mov rdi, rbx
    rdi = v4153;

    // 0x1420b1dc5: xor rdi, rdx
    rdi = v4947;

    // 0x1420b1dcc: mov rcx, rdi
    rcx = v4958;

    // 0x1420b1dd3: mov rax, rdi
    rax = v4958;

    // 0x1420b1de1: add r14, rsi
    r14 = v4921;

    // 0x1420b1df5: mov rdi, rbx
    rdi = v4153;

    // 0x1420b1df8: mov r11, rbx
    r11 = v4153;

    // 0x1420b1dfb: xor rdi, rsi
    rdi = v5010;

    // 0x1420b1e02: mov rcx, rdi
    rcx = v5023;

    // 0x1420b1e09: mov rdx, rdi
    rdx = v5023;

    // 0x1420b1e27: mov rdi, rbx
    rdi = v4153;

    // 0x1420b1e2a: xor rdi, rsi
    rdi = v5070;

    // 0x1420b1e31: mov rcx, rdi
    rcx = v5081;

    // 0x1420b1e38: mov r8, rdi
    r8 = v5081;

    // 0x1420b1e69: mov r15, r9
    r15 = v4782;

    // 0x1420b1e6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2835;

    // 0x1420b1e7d: sub r8, r14
    r8 = v5159;

    // 0x1420b1e9e: mov rdi, r11
    rdi = v5014;

    // 0x1420b1ea1: xor rdi, rsi
    rdi = v5202;

    // 0x1420b1ea8: mov rcx, rdi
    rcx = v5213;

    // 0x1420b1eaf: mov r10, rdi
    r10 = v5213;

    // 0x1420b1ede: mov r9, rsi
    r9 = v5276;

    // 0x1420b1eef: mov rsi, r11
    rsi = v5014;

    // 0x1420b1ef2: xor rsi, rdx
    rsi = v5296;

    // 0x1420b1ef9: mov rcx, rsi
    rcx = v5307;

    // 0x1420b1f00: mov rdi, rsi
    rdi = v5307;

    // 0x1420b1f1b: mov rax, rdi
    rax = v5347;

    // 0x1420b1f1e: sub rax, r14
    rax = v5365;

    // 0x1420b1f21: sub rax, r8
    rax = v5367;

    // 0x1420b1f3b: mov rdi, r11
    rdi = v5014;

    // 0x1420b1f3e: xor rdi, rdx
    rdi = v5393;

    // 0x1420b1f45: mov rcx, rdi
    rcx = v5404;

    // 0x1420b1f4c: mov rax, rdi
    rax = v5404;

    // 0x1420b1f60: mov rbx, r11
    rbx = v5014;

    // 0x1420b1f63: xor rbx, r10
    rbx = v5433;

    // 0x1420b1f6a: mov rcx, rbx
    rcx = v5444;

    // 0x1420b1f71: mov r12, rbx
    r12 = v5444;

    // 0x1420b1fa3: mov r10, r11
    r10 = v5014;

    // 0x1420b1fa6: xor r10, rdx
    r10 = v5511;

    // 0x1420b1fad: mov rcx, r10
    rcx = v5522;

    // 0x1420b1fb4: mov rbx, r10
    rbx = v5522;

    // 0x1420b1fdc: mov r9, qword ptr [rbp - 0x18]
    r9 = v3210;

    // 0x1420b1fe7: add rdx, r14
    rdx = v4991;

    // 0x1420b1ff4: sub r13, rdx
    r13 = v5603;

    // 0x1420b2017: mov r9, r11
    r9 = v5014;

    // 0x1420b201a: mov rbx, r11
    rbx = v5014;

    // 0x1420b201d: xor rbx, rdi
    rbx = v5646;

    // 0x1420b2024: mov rcx, rbx
    rcx = v5659;

    // 0x1420b202b: mov r12, rbx
    r12 = v5659;

    // 0x1420b2052: mov r11, rdi
    r11 = v5723;

    // 0x1420b205f: mov rdi, r9
    rdi = v5648;

    // 0x1420b2062: xor rdi, r12
    rdi = v5727;

    // 0x1420b2069: mov rcx, rdi
    rcx = v5738;

    // 0x1420b2070: mov r9, rdi
    r9 = v5738;

    // 0x1420b208b: mov rax, r9
    rax = v5787;

    // 0x1420b208e: sub rax, r14
    rax = v5794;

    // 0x1420b2091: sub rax, r8
    rax = v5796;

    // 0x1420b2094: sub rax, rsi
    rax = v5804;

    // 0x1420b2097: sub rax, r13
    rax = v5812;

    // 0x1420b20a7: add rdx, qword ptr [rbp - 0xa0]
    rdx = v2985;

    // 0x1420b20ae: add rdx, r13
    rdx = v5838;

    // 0x1420b20c2: mov rdi, r11
    rdi = v5769;

    // 0x1420b20c9: add rax, rcx
    rax = v5856;

    // 0x1420b20d3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2998;

    // 0x1420b20d7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3662;

    // 0x1420b20de: sub rbx, rsi
    rbx = v5900;

    // 0x1420b20e1: mov rax, qword ptr [rbp - 0x80]
    rax = v4463;

    // 0x1420b20e9: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1420b20f6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3925;

    // 0x1420b20fd: shr rdx, cl
    rdx = t49;

    // 0x1420b2100: sub rdx, rsi
    rdx = v5939;

    // 0x1420b2103: add rsi, rax
    rsi = v5914;

    // 0x1420b2106: sub rdx, rax
    rdx = v5946;

    // 0x1420b2109: sub rbx, rax
    rbx = v5904;

    // 0x1420b210c: mov rax, qword ptr [rbp - 8]
    rax = v4885;

    // 0x1420b2110: or rax, qword ptr [rbp - 0x88]
    rax = v4786;

    // 0x1420b211f: add rsi, rdx
    rsi = v5998;

    // 0x1420b2122: sub rbx, rdx
    rbx = v5970;

    // 0x1420b2125: mov r10, r15
    r10 = v5613;

    // 0x1420b2128: mov r11, qword ptr [rbp - 0x70]
    r11 = v5169;

    // 0x1420b212c: or r10, r11
    r10 = v6020;

    // 0x1420b212f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5276;

    // 0x1420b2133: or r10, rcx
    r10 = v6029;

    // 0x1420b2136: or r10, rdi
    r10 = v5868;

    // 0x1420b213d: add rbx, rsi
    rbx = v6002;

    // 0x1420b214a: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3037;

    // 0x1420b2151: mov rax, r12
    rax = v6059;

    // 0x1420b2154: and rax, rdx
    rax = t50;

    // 0x1420b2157: add rax, rax
    rax = t51;

    // 0x1420b215a: add rdx, r12
    rdx = t52;

    // 0x1420b215d: mov rdi, rdx
    rdi = v6078;

    // 0x1420b2160: sub rdx, rax
    rdx = t53;

    // 0x1420b216d: mov r8, r12
    r8 = v6059;

    // 0x1420b2170: and r8, rsi
    r8 = t54;

    // 0x1420b2173: and rdi, rsi
    rdi = t55;

    // 0x1420b2176: mov rax, r12
    rax = v6059;

    // 0x1420b2179: shr rax, 0x26
    rax = t56;

    // 0x1420b217d: shr r12, 0x25
    r12 = t57;

    // 0x1420b2181: and r12d, 0x66d920
    r12 = t58;

    // 0x1420b2188: mov r13, r12
    r13 = v6131;

    // 0x1420b218b: and rdx, rsi
    rdx = t59;

    // 0x1420b2194: seta r12b
    r12 = t60;

    // 0x1420b2198: or r12d, r13d
    r12 = t61;

    // 0x1420b219e: adc eax, 0
    rax = t62;

    // 0x1420b21a1: sub eax, r12d
    rax = t63;

    // 0x1420b21a4: add eax, 0x2336c90
    rax = t64;

    // 0x1420b21a9: shl rax, 0x26
    rax = t65;

    // 0x1420b21ad: or rax, rdx
    rax = t66;

    // 0x1420b21b0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4758;

    // 0x1420b21b7: or rdi, qword ptr [rbp - 0xb8]
    rdi = t67;

    // 0x1420b21c3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3011;

    // 0x1420b21c7: sub r8, rax
    r8 = t68;

    // 0x1420b21ca: mov r12b, byte ptr [rbp - 0x38]
    r12 = t69;

    // 0x1420b21d1: or rdi, qword ptr [rbp - 0xc0]
    rdi = t70;

    // 0x1420b21d8: setne dil
    rdi = t71;

    // 0x1420b21dc: or dil, r12b
    rdi = t72;

    // 0x1420b21df: and dil, dl
    rdi = t73;

    // 0x1420b21e2: movzx edx, dil
    rdx = t74;

    // 0x1420b21e6: mov rdi, r10
    rdi = v6038;

    // 0x1420b21e9: or rdi, rdx
    rdi = v6278;

    // 0x1420b21ec: imul r8, rdi
    r8 = t75;

    // 0x1420b21f0: add r8, rax
    r8 = t76;

    // 0x1420b21f7: mov r8, qword ptr [rbp - 0x50]
    r8 = v3024;

    // 0x1420b21fb: sub r8, rax
    r8 = t77;

    // 0x1420b21fe: imul r8, rdi
    r8 = t78;

    // 0x1420b2202: add r8, rax
    r8 = t79;

    // 0x1420b2209: or rcx, r11
    rcx = v6020;

    // 0x1420b2210: or rdx, rcx
    rdx = v6278;

    // 0x1420b2213: mov r13, qword ptr [rbp - 0x58]
    r13 = v2792;

    // 0x1420b2217: imul rdx, r13
    rdx = t80;

    // 0x1420b2225: mov r8, rdx
    r8 = v6372;

    // 0x1420b2228: imul r8, r15
    r8 = t81;

    // 0x1420b222c: add r8, qword ptr [rbp - 0x78]
    r8 = t82;

    // 0x1420b223a: imul rdx, r12
    rdx = t83;

    // 0x1420b2242: imul r12, r13
    r12 = t84;

    // 0x1420b2246: imul r13, r15
    r13 = t85;

    // 0x1420b224a: add r12, qword ptr [rbp - 0x20]
    r12 = t86;

    // 0x1420b224e: add r12, rdx
    r12 = t87;

    // 0x1420b2251: add r13, rdx
    r13 = t88;

    // 0x1420b2259: add r8, r12
    r8 = v6384;

    // 0x1420b225c: mov rax, r13
    rax = v6424;

    // 0x1420b225f: sub rax, r12
    rax = v6444;

    // 0x1420b2267: add rax, r8
    rax = v6436;

    // 0x1420b226e: mov rax, qword ptr [rbp - 0x90]
    rax = v3925;

    // 0x1420b2275: mov rdx, rax
    rdx = v6477;

    // 0x1420b2278: shr rdx, 0x26
    rdx = t89;

    // 0x1420b2282: mov r15d, edx
    r15 = t90;

    // 0x1420b2285: or r15d, r8d
    r15 = t91;

    // 0x1420b2288: lea r12, [rax - 1]
    r12 = t92;

    // 0x1420b228c: and r12, rsi
    r12 = t93;

    // 0x1420b2295: setne r13b
    r13 = t94;

    // 0x1420b2299: add r13d, edx
    r13 = t95;

    // 0x1420b229c: and rax, rsi
    rax = t96;

    // 0x1420b22a2: sbb r13d, r15d
    r13 = t97;

    // 0x1420b22a5: add r13d, r8d
    r13 = t98;

    // 0x1420b22a8: shl r13, 0x26
    r13 = t99;

    // 0x1420b22ac: or r13, rax
    r13 = t100;

    // 0x1420b22af: mov rax, qword ptr [rbp - 0x60]
    rax = v3052;

    // 0x1420b22b3: sub rax, r13
    rax = t101;

    // 0x1420b22b6: imul rax, rdi
    rax = t102;

    // 0x1420b22ba: add rax, r13
    rax = t103;

    // 0x1420b22c1: or r10, qword ptr [rbp - 0x30]
    r10 = v5980;

    // 0x1420b22c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3065;

    // 0x1420b22c9: mov rax, qword ptr [rbp - 0xd8]
    rax = v4027;

    // 0x1420b22d7: add rcx, rax
    rcx = v6625;

    // 0x1420b22eb: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3067;

    // 0x1420b22f2: sub rsi, rcx
    rsi = t104;

    // 0x1420b22ff: add rdx, rsi
    rdx = t105;

    // 0x1420b2319: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3943;

    // 0x1420b2320: mov r15, r14
    r15 = v6699;

    // 0x1420b2323: xor r15, r10
    r15 = t106;

    // 0x1420b2326: imul r15, r10
    r15 = t107;

    // 0x1420b232a: mov rcx, r15
    rcx = v6710;

    // 0x1420b232d: shr rcx, 0x3c
    rcx = t108;

    // 0x1420b2331: mov r8, r15
    r8 = v6710;

    // 0x1420b2334: shr r8, 0x20
    r8 = t109;

    // 0x1420b2338: shr r8, cl
    r8 = t110;

    // 0x1420b233b: imul rdx, rdi
    rdx = t111;

    // 0x1420b233f: add rsi, rdx
    rsi = t112;

    // 0x1420b2342: xor r8, r15
    r8 = t113;

    // 0x1420b2345: imul r8, r10
    r8 = t114;

    // 0x1420b2353: mov r15, r14
    r15 = v6699;

    // 0x1420b2356: xor r15, r10
    r15 = t115;

    // 0x1420b2359: imul r15, r10
    r15 = t116;

    // 0x1420b235d: mov rcx, r15
    rcx = v6773;

    // 0x1420b2360: shr rcx, 0x3c
    rcx = t117;

    // 0x1420b2364: mov rdx, r15
    rdx = v6773;

    // 0x1420b2367: shr rdx, 0x20
    rdx = t118;

    // 0x1420b236b: shr rdx, cl
    rdx = t119;

    // 0x1420b236e: xor rdx, r15
    rdx = t120;

    // 0x1420b2371: imul rdx, r10
    rdx = t121;

    // 0x1420b2375: xor r8, rdx
    r8 = t122;

    // 0x1420b2382: mov r12, r14
    r12 = v6699;

    // 0x1420b2385: xor r12, r15
    r12 = t123;

    // 0x1420b2388: imul r12, r15
    r12 = t124;

    // 0x1420b238c: mov rcx, r12
    rcx = v6831;

    // 0x1420b238f: shr rcx, 0x3c
    rcx = t125;

    // 0x1420b2393: mov r10, r12
    r10 = v6831;

    // 0x1420b2396: shr r10, 0x20
    r10 = t126;

    // 0x1420b239a: shr r10, cl
    r10 = t127;

    // 0x1420b23a7: xor r13, r8
    r13 = t128;

    // 0x1420b23aa: xor r10, r12
    r10 = t129;

    // 0x1420b23ad: imul r10, r15
    r10 = t130;

    // 0x1420b23b1: xor r10, rdx
    r10 = t131;

    // 0x1420b23be: xor r14, r8
    r14 = t132;

    // 0x1420b23c1: imul r14, r8
    r14 = t133;

    // 0x1420b23c5: mov rcx, r14
    rcx = v6896;

    // 0x1420b23c8: shr rcx, 0x3c
    rcx = t134;

    // 0x1420b23cc: mov r15, r14
    r15 = v6896;

    // 0x1420b23cf: shr r15, 0x20
    r15 = t135;

    // 0x1420b23d3: shr r15, cl
    r15 = t136;

    // 0x1420b23e0: xor r12, r10
    r12 = t137;

    // 0x1420b23e3: or r12, r13
    r12 = t138;

    // 0x1420b23e6: xor r15, r14
    r15 = t139;

    // 0x1420b23e9: imul r15, r8
    r15 = t140;

    // 0x1420b23ed: xor r15, rdx
    r15 = t141;

    // 0x1420b23fa: xor rdx, r15
    rdx = t142;

    // 0x1420b23ff: or rdx, r12
    rdx = t143;

    // 0x1420b2402: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1420b2409: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5881;

    // 0x1420b2419: mov rax, qword ptr [rbp - 0x48]
    rax = v6293;

    // 0x1420b2422: mov rax, qword ptr [rbp - 0x50]
    rax = v6326;

    // 0x1420b242b: mov rax, qword ptr [rbp - 0x58]
    rax = v6458;

    // 0x1420b2434: mov rax, qword ptr [rbp - 0x60]
    rax = v6597;

    // 0x1420b2440: mov rax, qword ptr [rbp - 0x28]
    rax = v6639;

    // 0x1420b2454: setne cl
    rcx = t144;

    // 0x1420b2457: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3080;

    // 0x1420b245e: mov rdx, rsi
    rdx = v7086;

    // 0x1420b2461: and rdx, 0xffffffffffffff00
    rdx = t145;

    // 0x1420b2468: or rcx, rdx
    rcx = t146;

    // 0x1420b2475: imul rdx, rcx
    rdx = t147;

    // 0x1420b2479: sub rdx, rsi
    rdx = t148;

    // 0x1420b247c: mov r10, qword ptr [rbp - 0x10]
    r10 = v5613;

    // 0x1420b2484: sub rcx, rsi
    rcx = t149;

    // 0x1420b2487: add rsi, rdx
    rsi = v7086;

    // 0x1420b248a: sub rcx, rdx
    rcx = v7124;

    // 0x1420b248d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5769;

    // 0x1420b2495: add rcx, rsi
    rcx = v7132;

    // 0x1420b24a0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3093;

    // 0x1420b24a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3960;

    // 0x1420b24ab: sub rcx, rdx
    rcx = t150;

    // 0x1420b24ae: imul rcx, rdi
    rcx = t151;

    // 0x1420b24b2: add rcx, rdx
    rcx = t152;

    // 0x1420b24c7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4347;

    // 0x1420b24d6: add rcx, rdx
    rcx = v7210;

    // 0x1420b24d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v5347;

    // 0x1420b2502: sub rdi, rdx
    rdi = v7258;

    // 0x1420b250c: sub r9, rdx
    r9 = v7278;

    // 0x1420b250f: sub r9, rdi
    r9 = v7286;

    // 0x1420b2526: add rcx, rdx
    rcx = v7312;

    // 0x1420b252d: add rcx, rdi
    rcx = v7320;

    // 0x1420b253d: add rdx, rsi
    rdx = v7342;

    // 0x1420b2552: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4463;

    // 0x1420b2572: add rsi, rdx
    rsi = v7383;

    // 0x1420b257d: sub rdx, rsi
    rdx = v7379;

    // 0x1420b258a: add rdi, rdx
    rdi = v7405;

    // 0x1420b2592: sub rdx, rdi
    rdx = v7397;

    // 0x1420b259f: lea r9, [rdx + r8]
    r9 = v7427;

    // 0x1420b25a8: sub rdx, r9
    rdx = v7419;

    // 0x1420b25b5: add rax, rdx
    rax = v7443;

    // 0x1420b25bc: sub rdx, rax
    rdx = v7435;

    // 0x1420b25bf: add rdx, r8
    rdx = v7427;

    // 0x1420b25c6: add rcx, qword ptr [rbp - 0x98]
    rcx = v3050;

    // 0x1420b25cd: add rcx, rsi
    rcx = v7477;

    // 0x1420b25d0: add rcx, rdi
    rcx = v7485;

    // 0x1420b25d3: add rcx, r9
    rcx = v7493;

    // 0x1420b25d6: add rcx, rax
    rcx = v7501;

    // 0x1420b25d9: add rcx, rdx
    rcx = v7509;

    // 0x1420b25f3: pop rbp
    rbp = v2057;

    // 0x1404601f9: mov rsp, r12
    rsp = v6982;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6049;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7008;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7021;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7034;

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
    r9 = v7047;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7060;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6743;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7154;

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
    rdx = v7189;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140460209: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1404292c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a160e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a160f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420b16b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420b16c3: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t237;
    *(uint8_t*)0x7fff001fedde = t238;
    *(uint8_t*)0x7fff001feddd = t239;
    *(uint8_t*)0x7fff001feddc = t240;
    *(uint8_t*)0x7fff001feddb = t241;
    *(uint8_t*)0x7fff001fedda = t242;
    *(uint8_t*)0x7fff001fedd9 = t243;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1420b16f0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd071bc28e82efc98;

    // 0x1420b1704: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe194248a5d1f03d4;

    // 0x1420b170b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2854;

    // 0x1420b1719: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe194248a5d1f03d3;

    // 0x1420b1728: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x1420b1770: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t244;
    *(uint8_t*)0x7fff001fedbe = t245;
    *(uint8_t*)0x7fff001fedbd = t246;
    *(uint8_t*)0x7fff001fedbc = t247;
    *(uint8_t*)0x7fff001fedbb = t248;
    *(uint8_t*)0x7fff001fedba = t249;
    *(uint8_t*)0x7fff001fedb9 = t250;
    *(uint64_t*)0x7fff001fedb8 = v2968;

    // 0x1420b1778: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xdc;
    *(uint8_t*)0x7fff001fed96 = 0x22;
    *(uint8_t*)0x7fff001fed95 = 0xe;
    *(uint8_t*)0x7fff001fed94 = 0xe2;
    *(uint8_t*)0x7fff001fed93 = 0x6e;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0xe0;
    *(uint64_t*)0x7fff001fed90 = v2985;

    // 0x1420b1784: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t251;
    *(uint8_t*)0x7fff001fee06 = t252;
    *(uint8_t*)0x7fff001fee05 = t253;
    *(uint8_t*)0x7fff001fee04 = t254;
    *(uint8_t*)0x7fff001fee03 = t255;
    *(uint8_t*)0x7fff001fee02 = t256;
    *(uint8_t*)0x7fff001fee01 = t257;
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x1420b178d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t258;
    *(uint8_t*)0x7fff001fedee = t259;
    *(uint8_t*)0x7fff001feded = t260;
    *(uint8_t*)0x7fff001fedec = t261;
    *(uint8_t*)0x7fff001fedeb = t262;
    *(uint8_t*)0x7fff001fedea = t263;
    *(uint8_t*)0x7fff001fede9 = t264;
    *(uint64_t*)0x7fff001fede8 = v3011;

    // 0x1420b1796: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3024;

    // 0x1420b17a2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t265;
    *(uint8_t*)0x7fff001fed46 = t266;
    *(uint8_t*)0x7fff001fed45 = t267;
    *(uint8_t*)0x7fff001fed44 = t268;
    *(uint8_t*)0x7fff001fed43 = t269;
    *(uint8_t*)0x7fff001fed42 = t270;
    *(uint8_t*)0x7fff001fed41 = t271;
    *(uint64_t*)0x7fff001fed40 = v3037;

    // 0x1420b17b9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t272;
    *(uint8_t*)0x7fff001fedd6 = t273;
    *(uint8_t*)0x7fff001fedd5 = t274;
    *(uint8_t*)0x7fff001fedd4 = t275;
    *(uint8_t*)0x7fff001fedd3 = t276;
    *(uint8_t*)0x7fff001fedd2 = t277;
    *(uint8_t*)0x7fff001fedd1 = t278;
    *(uint64_t*)0x7fff001fedd0 = v3052;

    // 0x1420b17cd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t279;
    *(uint8_t*)0x7fff001fed3e = t280;
    *(uint8_t*)0x7fff001fed3d = t281;
    *(uint8_t*)0x7fff001fed3c = t282;
    *(uint8_t*)0x7fff001fed3b = t283;
    *(uint8_t*)0x7fff001fed3a = t284;
    *(uint8_t*)0x7fff001fed39 = t285;
    *(uint64_t*)0x7fff001fed38 = v3067;

    // 0x1420b17dc: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t286;
    *(uint8_t*)0x7fff001fed2e = t287;
    *(uint8_t*)0x7fff001fed2d = t288;
    *(uint8_t*)0x7fff001fed2c = t289;
    *(uint8_t*)0x7fff001fed2b = t290;
    *(uint8_t*)0x7fff001fed2a = t291;
    *(uint8_t*)0x7fff001fed29 = t292;
    *(uint64_t*)0x7fff001fed28 = v3080;

    // 0x1420b17eb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t293;
    *(uint8_t*)0x7fff001fed26 = t294;
    *(uint8_t*)0x7fff001fed25 = t295;
    *(uint8_t*)0x7fff001fed24 = t296;
    *(uint8_t*)0x7fff001fed23 = t297;
    *(uint8_t*)0x7fff001fed22 = t298;
    *(uint8_t*)0x7fff001fed21 = t299;
    *(uint64_t*)0x7fff001fed20 = v3093;

    // 0x1420b17fc: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed1f = t300;
    *(uint8_t*)0x7fff001fed1e = t301;
    *(uint8_t*)0x7fff001fed1d = t302;
    *(uint8_t*)0x7fff001fed1c = t303;
    *(uint8_t*)0x7fff001fed1b = t304;
    *(uint8_t*)0x7fff001fed1a = t305;
    *(uint8_t*)0x7fff001fed19 = t306;
    *(uint64_t*)0x7fff001fed18 = v2972;

    // 0x1420b1800: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1420b1847: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x7b66b9b8f7994e1c;

    // 0x1420b18b2: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x5c;
    *(uint8_t*)0x7fff001fedf6 = 0xa1;
    *(uint8_t*)0x7fff001fedf5 = 0xad;
    *(uint8_t*)0x7fff001fedf4 = 0xe1;
    *(uint8_t*)0x7fff001fedf3 = 0x70;
    *(uint8_t*)0x7fff001fedf2 = 0x87;
    *(uint8_t*)0x7fff001fedf1 = 0xeb;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1420b18cc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3050;

    // 0x1420b18f2: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3210;

    // 0x1420b195b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3065;

    // 0x1420b1978: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3572;

    // 0x1420b19c5: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b19cf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b19fa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3662;

    // 0x1420b1a1f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a26: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a42: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a53: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t307;
    *(uint8_t*)0x7fff001feda6 = t308;
    *(uint8_t*)0x7fff001feda5 = t309;
    *(uint8_t*)0x7fff001feda4 = t310;
    *(uint8_t*)0x7fff001feda3 = t311;
    *(uint8_t*)0x7fff001feda2 = t312;
    *(uint8_t*)0x7fff001feda1 = t313;
    *(uint64_t*)0x7fff001feda0 = v3925;

    // 0x1420b1a65: mov r8d, dword ptr [r9 + r8]
    *(bytes<0>*)<sym> = t314;

    // 0x1420b1a69: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t315;
    *(uint8_t*)0x7fff001fed56 = t316;
    *(uint8_t*)0x7fff001fed55 = t317;
    *(uint8_t*)0x7fff001fed54 = t318;
    *(uint8_t*)0x7fff001fed53 = t304;
    *(uint8_t*)0x7fff001fed52 = t305;
    *(uint8_t*)0x7fff001fed51 = t306;
    *(uint64_t*)0x7fff001fed50 = v3943;

    // 0x1420b1a82: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t319;
    *(uint8_t*)0x7fff001fee16 = t320;
    *(uint8_t*)0x7fff001fee15 = t321;
    *(uint8_t*)0x7fff001fee14 = t322;
    *(uint8_t*)0x7fff001fee13 = t323;
    *(uint8_t*)0x7fff001fee12 = t324;
    *(uint8_t*)0x7fff001fee11 = t325;
    *(uint64_t*)0x7fff001fee10 = v3960;

    // 0x1420b1aa9: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0x60;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0xb3;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0x12;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v4027;

    // 0x1420b1aea: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0x60;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xb3;
    *(uint8_t*)0x7fff001ff00b = 0x7;
    *(uint8_t*)0x7fff001ff00a = 0x12;
    *(uint8_t*)0x7fff001ff009 = 0x95;
    *(uint64_t*)0x7fff001ff008 = v4086;

    // 0x1420b1bc8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x9e;
    *(uint8_t*)0x7fff001fed4e = 0x89;
    *(uint8_t*)0x7fff001fed4d = 0x1a;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x5d;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v4347;

    // 0x1420b1c1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x76334e05058f1d72;

    // 0x1420b1c2e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4463;

    // 0x1420b1ca4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t326;
    *(uint8_t*)0x7fff001fed76 = t327;
    *(uint8_t*)0x7fff001fed75 = t328;
    *(uint8_t*)0x7fff001fed74 = t329;
    *(uint8_t*)0x7fff001fed73 = t330;
    *(uint8_t*)0x7fff001fed72 = t331;
    *(uint8_t*)0x7fff001fed71 = t332;
    *(uint64_t*)0x7fff001fed70 = v4598;

    // 0x1420b1cea: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t333;
    *(uint8_t*)0x7fff001fed7e = t334;
    *(uint8_t*)0x7fff001fed7d = t335;
    *(uint8_t*)0x7fff001fed7c = t336;
    *(uint8_t*)0x7fff001fed7b = t337;
    *(uint8_t*)0x7fff001fed7a = t338;
    *(uint8_t*)0x7fff001fed79 = t339;
    *(uint64_t*)0x7fff001fed78 = v4678;

    // 0x1420b1d30: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t340;
    *(uint8_t*)0x7fff001fed86 = t341;
    *(uint8_t*)0x7fff001fed85 = t342;
    *(uint8_t*)0x7fff001fed84 = t343;
    *(uint8_t*)0x7fff001fed83 = t344;
    *(uint8_t*)0x7fff001fed82 = t345;
    *(uint8_t*)0x7fff001fed81 = t346;
    *(uint64_t*)0x7fff001fed80 = v4758;

    // 0x1420b1d45: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4786;

    // 0x1420b1d97: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4885;

    // 0x1420b1e83: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5169;

    // 0x1420b1ecd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa09ef00862ced5e8;

    // 0x1420b1ee1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5276;

    // 0x1420b1f14: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x1a;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0xbe;
    *(uint8_t*)0x7fff001fed6c = 0xcd;
    *(uint8_t*)0x7fff001fed6b = 0xa8;
    *(uint8_t*)0x7fff001fed6a = 0x31;
    *(uint8_t*)0x7fff001fed69 = 0x6e;
    *(uint64_t*)0x7fff001fed68 = v5347;

    // 0x1420b1fff: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5613;

    // 0x1420b204b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2d2f1af15f1ed092;

    // 0x1420b20c5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5769;

    // 0x1420b20cc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1d;
    *(uint8_t*)0x7fff001fed8e = 0x72;
    *(uint8_t*)0x7fff001fed8d = 0xdc;
    *(uint8_t*)0x7fff001fed8c = 0xe7;
    *(uint8_t*)0x7fff001fed8b = 0x1a;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0x83;
    *(uint64_t*)0x7fff001fed88 = v5881;

    // 0x1420b2117: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5980;

    // 0x1420b2181: and r12d, 0x66d920
    *(bytes<0>*)<sym> = t347;

    // 0x1420b2191: cmp rdx, rdi
    *(bytes<0>*)<sym> = t348;

    // 0x1420b2198: or r12d, r13d
    *(bytes<0>*)<sym> = t349;

    // 0x1420b219b: cmp rdi, r8
    *(bytes<0>*)<sym> = t350;

    // 0x1420b219e: adc eax, 0
    *(bytes<0>*)<sym> = t351;

    // 0x1420b21a1: sub eax, r12d
    *(bytes<0>*)<sym> = t352;

    // 0x1420b21a4: add eax, 0x2336c90
    *(bytes<0>*)<sym> = t353;

    // 0x1420b21e2: movzx edx, dil
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x1420b21f3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t356;
    *(uint8_t*)0x7fff001fedee = t357;
    *(uint8_t*)0x7fff001feded = t358;
    *(uint8_t*)0x7fff001fedec = t359;
    *(uint8_t*)0x7fff001fedeb = t360;
    *(uint8_t*)0x7fff001fedea = t361;
    *(uint8_t*)0x7fff001fede9 = t362;
    *(uint64_t*)0x7fff001fede8 = v6293;

    // 0x1420b2205: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t363;
    *(uint8_t*)0x7fff001fede6 = t364;
    *(uint8_t*)0x7fff001fede5 = t365;
    *(uint8_t*)0x7fff001fede4 = t366;
    *(uint8_t*)0x7fff001fede3 = t367;
    *(uint8_t*)0x7fff001fede2 = t368;
    *(uint8_t*)0x7fff001fede1 = t369;
    *(uint64_t*)0x7fff001fede0 = v6326;

    // 0x1420b220c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6345;

    // 0x1420b226a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t370;
    *(uint8_t*)0x7fff001fedde = t371;
    *(uint8_t*)0x7fff001feddd = t372;
    *(uint8_t*)0x7fff001feddc = t373;
    *(uint8_t*)0x7fff001feddb = t374;
    *(uint8_t*)0x7fff001fedda = t375;
    *(uint8_t*)0x7fff001fedd9 = t376;
    *(uint64_t*)0x7fff001fedd8 = v6458;

    // 0x1420b2282: mov r15d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1420b2285: or r15d, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1420b2292: cmp r12, rsi
    *(bytes<0>*)<sym> = t379;

    // 0x1420b2299: add r13d, edx
    *(bytes<0>*)<sym> = t380;

    // 0x1420b229f: cmp r12, rax
    *(bytes<0>*)<sym> = t381;

    // 0x1420b22a2: sbb r13d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x1420b22a5: add r13d, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x1420b22bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v6597;

    // 0x1420b22da: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x88;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0xb3;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x95;
    *(uint64_t*)0x7fff001fee08 = v6639;

    // 0x1420b2410: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x1d;
    *(uint8_t*)0x7fff001fee46 = 0x72;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0xe7;
    *(uint8_t*)0x7fff001fee43 = 0x1a;
    *(uint8_t*)0x7fff001fee42 = 0x1;
    *(uint8_t*)0x7fff001fee41 = 0x83;
    *(uint64_t*)0x7fff001fee40 = v6984;

    // 0x1420b2414: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6049;

    // 0x1420b241d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t391;
    *(uint8_t*)0x7fff001fee76 = t392;
    *(uint8_t*)0x7fff001fee75 = t393;
    *(uint8_t*)0x7fff001fee74 = t394;
    *(uint8_t*)0x7fff001fee73 = t395;
    *(uint8_t*)0x7fff001fee72 = t396;
    *(uint8_t*)0x7fff001fee71 = t397;
    *(uint64_t*)0x7fff001fee70 = v7008;

    // 0x1420b2426: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t398;
    *(uint8_t*)0x7fff001fee8e = t399;
    *(uint8_t*)0x7fff001fee8d = t400;
    *(uint8_t*)0x7fff001fee8c = t401;
    *(uint8_t*)0x7fff001fee8b = t402;
    *(uint8_t*)0x7fff001fee8a = t403;
    *(uint8_t*)0x7fff001fee89 = t404;
    *(uint64_t*)0x7fff001fee88 = v7021;

    // 0x1420b242f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
    *(uint64_t*)0x7fff001fee90 = v7034;

    // 0x1420b2438: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v7047;

    // 0x1420b2444: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x88;
    *(uint8_t*)0x7fff001fef36 = 0x60;
    *(uint8_t*)0x7fff001fef35 = 0x1a;
    *(uint8_t*)0x7fff001fef34 = 0xb3;
    *(uint8_t*)0x7fff001fef33 = 0x7;
    *(uint8_t*)0x7fff001fef32 = 0x12;
    *(uint8_t*)0x7fff001fef31 = 0x95;
    *(uint64_t*)0x7fff001fef30 = v7060;

    // 0x1420b244c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
    *(uint64_t*)0x7fff001fef40 = v6743;

    // 0x1420b2498: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
    *(uint64_t*)0x7fff001fef60 = v7154;

    // 0x1420b24b5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
    *(uint64_t*)0x7fff001fefb0 = v7189;

    // 0x1420b2540: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc;
    *(uint8_t*)0x7fff001fefde = 0xb4;
    *(uint8_t*)0x7fff001fefdd = 0x79;
    *(uint8_t*)0x7fff001fefdc = 0xe;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0xab;
    *(uint64_t*)0x7fff001fefd8 = v7350;

    // 0x1404601fc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x140460201;

    // 0x140460209: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x14046020d;

    // 0x88601ab30712ac71: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = 0x10;
```
