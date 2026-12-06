# Devirtualized pseudocode — chain bdll_1803eeb69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eeb69` |
| seed | `0x30c3f7c0dbd65554` |
| insns_emulated | `991` |
| expected_insns | `899` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 1074 |
| stmts after lifting | 1962 |
| constant-only writes before fold | 1137 |
| constant-only writes after fold  | 1137 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 542 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2861 - v2857)
    t2 = (v3593 - v2949)
    t3 = (v3721 + v3728)
    t4 = (v3730 - v3712)
    t5 = (v3757 + v3749)
    t6 = (v4030 + v4021)
    t7 = (v4046 + v4038)
    t8 = (v4273 - v4275)
    t9 = (v4275 - v3637)
   t10 = (v4312 + v4302)
   t11 = (v4329 + v4319)
   t12 = (v4341 + v4327)
   t13 = (v4379 + v4360)
   t14 = (v4405 ^ v4401)
   t15 = (v4407 * v4401)
   t16 = (v4418 >> 0x3c)
   t17 = (v4427 >> 0x20)
   t18 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t19 = (v4436 ^ v4414)
   t20 = (v4452 ^ v4450)
   t21 = (v4456 * v4450)
   t22 = (v4467 >> 0x3c)
   t23 = (v4476 >> 0x20)
   t24 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t25 = (v4443 * v4401)
   t26 = (v4485 ^ v4463)
   t27 = (v4496 * v4450)
   t28 = (v4509 ^ v4507)
   t29 = (v4511 * v4507)
   t30 = (v4522 >> 0x3c)
   t31 = (v4531 >> 0x20)
   t32 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t33 = (v4540 ^ v4518)
   t34 = (v4547 * v4507)
   t35 = (v4503 ^ v4492)
   t36 = (v4609 + v4591)
   t37 = (v4554 ^ v4492)
   t38 = (v4626 ^ v4619)
   t39 = concat(0x0, ((v4640 == 0) ? 0x1 : 0x0))
   t40 = (v4653 ^ v4651)
   t41 = (v4657 * v4651)
   t42 = (v4668 >> 0x3c)
   t43 = (v4677 >> 0x20)
   t44 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t45 = (v4686 ^ v4664)
   t46 = (v4693 * v4651)
   t47 = (v4700 ^ v4492)
   t48 = (v4711 ^ v4704)
   t49 = concat(0x0, ((v4725 == 0) ? 0x1 : 0x0))
   t50 = (v4720 | v4635)
   t51 = concat(0x0, ((v4748 == 1) ? 0x1 : 0x0))
   t52 = (v4754 ^ v4752)
   t53 = (v4756 * v4752)
   t54 = (v4767 >> 0x3c)
   t55 = (v4776 >> 0x20)
   t56 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t57 = (v4785 ^ v4763)
   t58 = (v4792 * v4752)
   t59 = (v4799 ^ v4492)
   t60 = concat(0x0, ((v4825 == 0) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4840)
   t63 = (v4611 * v4848)
   t64 = (v5091 - v5052)
   t65 = (v5273 - v5280)
   t66 = (v5296 + v5288)
   t67 = (v5534 - v5310)
   t68 = (v5748 - v5310)
   t69 = (v5783 ^ v5779)
   t70 = (v5785 * v5779)
   t71 = (v5796 >> 0x3c)
   t72 = (v5805 >> 0x20)
   t73 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
   t74 = (v5821 + v5758)
   t75 = (v5814 ^ v5792)
   t76 = (v5831 * v5779)
   t77 = (v5844 ^ v5842)
   t78 = (v5846 * v5842)
   t79 = (v5857 >> 0x3c)
   t80 = (v5866 >> 0x20)
   t81 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
   t82 = (v5875 ^ v5853)
   t83 = (v5882 * v5842)
   t84 = (v5838 ^ v5889)
   t85 = (v5900 ^ v5893)
   t86 = (v5911 ^ v5909)
   t87 = (v5913 * v5909)
   t88 = (v5924 >> 0x3c)
   t89 = (v5933 >> 0x20)
   t90 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
   t91 = (v5942 ^ v5920)
   t92 = (v5949 * v5909)
   t93 = (v5956 ^ v5889)
   t94 = (v5969 ^ v5967)
   t95 = (v5971 * v5967)
   t96 = (v5982 >> 0x3c)
   t97 = (v5991 >> 0x20)
   t98 = (v5993 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
   t99 = (v6007 ^ v5960)
  t100 = (v6009 | v5902)
  t101 = (v6000 ^ v5978)
  t102 = (v6023 * v5967)
  t103 = (v6030 ^ v5889)
  t104 = (v6041 ^ v6034)
  t105 = (v6090 - v6082)
  t106 = (v6043 | v6016)
  t107 = concat(0x0, ((v6129 == 1) ? 0x1 : 0x0))
  t108 = (v6139 ^ v6137)
  t109 = (v6141 * v6137)
  t110 = (v6152 >> 0x3c)
  t111 = (v6161 >> 0x20)
  t112 = (v6163 >> (zext<64>(extract<7:0>(v6154)) & 0x3f))
  t113 = (v6170 ^ v6148)
  t114 = (v6184 * v6137)
  t115 = (v6191 ^ v5889)
  t116 = (v6195 - v5310)
  t117 = (v6234 + v6226)
  t118 = (v6082 + v2792)
  t119 = (v6260 + v6252)
  t120 = (v6308 - v5781)
  t121 = (v6322 * v6312)
  t122 = (v6310 + v6324)
  t123 = (v6133 - v6328)
  t124 = (v6312 - v6381)
  t125 = -(v6409)
  t126 = (v6476 - v6474)
  t127 = zext<?>(v6519)
  t128 = zext<?>(v6522)
  t129 = zext<?>(v6530)
  t130 = zext<?>(v6533)
  t131 = zext<?>(v6557)
  t132 = (v6565 * v6478)
  t133 = (v6572 + v6474)
  t134 = (v6595 * v6320)
  t135 = (v6603 + v6599)
  t136 = (v6625 + v6617)
  t137 = (v6660 * v6597)
  t138 = (v6670 - v6664)
  t139 = (v6700 - v6692)
  t140 = (v6720 + v6718)
  t141 = (v6760 - v6744)
  t142 = -(v6776)
  t143 = (v6825 - v6827)
  t144 = (v6837 * v6839)
  t145 = (v6839 * v6829)
  t146 = (v6827 + v6845)
  t147 = (v6857 - v6849)
  t148 = (v6829 - v6871)
  t149 = (v6889 - v6849)
  t150 = (v6924 + v6916)
  t151 = (v7051 - v7049)
  t152 = (v7061 + v7053)
  t153 = (v7049 + v2792)
  t154 = (v7079 + v7071)
  t155 = (v7120 + v7112)
  t156 = (v7142 + v7134)
  t157 = (v7164 + v7156)
  t158 = (v7186 + v7178)
  t159 = (v6841 + v2818)
  t160 = (v7256 + v7248)
  t161 = (v7258 + v6287)
  t162 = (v7420 * v7418)
  t163 = (v7426 >> 0x20)
  t164 = (v7435 >> 0x3c)
  t165 = (v7428 >> (zext<64>(extract<7:0>(v7437)) & 0x3f))
  t166 = (v7444 ^ v7422)
  t167 = (v7451 * v7418)
  t168 = (v7458 ^ v7416)
  t169 = (v7469 * v7462)
  t170 = (v7475 ^ v7471)
  t171 = (v7462 * v7492)
  t172 = (v7498 ^ v7494)
  t173 = (v7517 * v7414)
  t174 = extract<127:64>((zext<?>(v7517) * zext<?>(v7414)))
  t175 = extract<63:0>(bvudiv(concat(v7520, v7519), zext<?>(v7306)))
  t176 = extract<63:0>(bvurem(concat(v7520, v7519), zext<?>(v7306)))
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2049)
  t206 = extract<55:48>(v2049)
  t207 = extract<47:40>(v2049)
  t208 = extract<39:32>(v2049)
  t209 = extract<31:24>(v2049)
  t210 = extract<23:16>(v2049)
  t211 = extract<15:8>(v2049)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2247)
  t234 = extract<55:48>(v2247)
  t235 = extract<47:40>(v2247)
  t236 = extract<39:32>(v2247)
  t237 = extract<31:24>(v2247)
  t238 = extract<23:16>(v2247)
  t239 = extract<15:8>(v2247)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2805)
  t262 = extract<55:48>(v2805)
  t263 = extract<47:40>(v2805)
  t264 = extract<39:32>(v2805)
  t265 = extract<31:24>(v2805)
  t266 = extract<23:16>(v2805)
  t267 = extract<15:8>(v2805)
  t268 = extract<63:56>(v2831)
  t269 = extract<55:48>(v2831)
  t270 = extract<47:40>(v2831)
  t271 = extract<39:32>(v2831)
  t272 = extract<31:24>(v2831)
  t273 = extract<23:16>(v2831)
  t274 = extract<15:8>(v2831)
  t275 = extract<63:56>(v2844)
  t276 = extract<55:48>(v2844)
  t277 = extract<47:40>(v2844)
  t278 = extract<39:32>(v2844)
  t279 = extract<31:24>(v2844)
  t280 = extract<23:16>(v2844)
  t281 = extract<15:8>(v2844)
  t282 = extract<63:56>(v2951)
  t283 = extract<55:48>(v2951)
  t284 = extract<47:40>(v2951)
  t285 = extract<39:32>(v2951)
  t286 = extract<31:24>(v2951)
  t287 = extract<23:16>(v2951)
  t288 = extract<15:8>(v2951)
  t289 = extract<63:56>(v2964)
  t290 = extract<55:48>(v2964)
  t291 = extract<47:40>(v2964)
  t292 = extract<39:32>(v2964)
  t293 = extract<31:24>(v2964)
  t294 = extract<23:16>(v2964)
  t295 = extract<15:8>(v2964)
  t296 = extract<63:56>(v2990)
  t297 = extract<55:48>(v2990)
  t298 = extract<47:40>(v2990)
  t299 = extract<39:32>(v2990)
  t300 = extract<31:24>(v2990)
  t301 = extract<23:16>(v2990)
  t302 = extract<15:8>(v2990)
  t303 = extract<63:56>(v3003)
  t304 = extract<55:48>(v3003)
  t305 = extract<47:40>(v3003)
  t306 = extract<39:32>(v3003)
  t307 = extract<31:24>(v3003)
  t308 = extract<23:16>(v3003)
  t309 = extract<15:8>(v3003)
  t310 = extract<63:56>(v3029)
  t311 = extract<55:48>(v3029)
  t312 = extract<47:40>(v3029)
  t313 = extract<39:32>(v3029)
  t314 = extract<31:24>(v3029)
  t315 = extract<23:16>(v3029)
  t316 = extract<15:8>(v3029)
  t317 = extract<63:56>(v3730)
  t318 = extract<55:48>(v3730)
  t319 = extract<47:40>(v3730)
  t320 = extract<39:32>(v3730)
  t321 = extract<31:24>(v3730)
  t322 = extract<23:16>(v3730)
  t323 = extract<15:8>(v3730)
  t324 = extract<63:56>(v4048)
  t325 = extract<55:48>(v4048)
  t326 = extract<47:40>(v4048)
  t327 = extract<39:32>(v4048)
  t328 = extract<31:24>(v4048)
  t329 = extract<23:16>(v4048)
  t330 = extract<15:8>(v4048)
  t331 = extract<63:56>(v4591)
  t332 = extract<55:48>(v4591)
  t333 = extract<47:40>(v4591)
  t334 = extract<39:32>(v4591)
  t335 = extract<31:24>(v4591)
  t336 = extract<23:16>(v4591)
  t337 = extract<15:8>(v4591)
  t338 = ((v4640 == 0) ? 0x1 : 0x0)
  t339 = extract<31:0>(v4642)
  t340 = ((v4725 == 0) ? 0x1 : 0x0)
  t341 = extract<31:0>(v4727)
  t342 = (v4803 - v4810)
  t343 = ((v4825 == 0) ? 0x1 : 0x0)
  t344 = extract<31:0>(v4827)
  t345 = (extract<31:0>(v4838) & extract<31:0>(v4750))
  t346 = extract<63:56>(v4841)
  t347 = extract<55:48>(v4841)
  t348 = extract<47:40>(v4841)
  t349 = extract<39:32>(v4841)
  t350 = extract<31:24>(v4840)
  t351 = extract<23:16>(v4840)
  t352 = extract<15:8>(v4840)
  t353 = extract<63:56>(v6287)
  t354 = extract<55:48>(v6287)
  t355 = extract<47:40>(v6287)
  t356 = extract<39:32>(v6287)
  t357 = extract<31:24>(v6287)
  t358 = extract<23:16>(v6287)
  t359 = extract<15:8>(v6287)
  t360 = extract<63:56>(v6295)
  t361 = extract<55:48>(v6295)
  t362 = extract<47:40>(v6295)
  t363 = extract<39:32>(v6295)
  t364 = extract<31:24>(v6295)
  t365 = extract<23:16>(v6295)
  t366 = extract<15:8>(v6295)
  t367 = extract<63:56>(v6457)
  t368 = extract<55:48>(v6457)
  t369 = extract<47:40>(v6457)
  t370 = extract<39:32>(v6457)
  t371 = extract<31:24>(v6457)
  t372 = extract<23:16>(v6457)
  t373 = extract<15:8>(v6457)
  t374 = (v6519 | extract<31:0>(v4727))
  t375 = (v6530 | v6522)
  t376 = (0x1 & v6533)
  t377 = extract<63:56>(v6576)
  t378 = extract<55:48>(v6576)
  t379 = extract<47:40>(v6576)
  t380 = extract<39:32>(v6576)
  t381 = extract<31:24>(v6576)
  t382 = extract<23:16>(v6576)
  t383 = extract<15:8>(v6576)
  t384 = extract<63:56>(v6806)
  t385 = extract<55:48>(v6806)
  t386 = extract<47:40>(v6806)
  t387 = extract<39:32>(v6806)
  t388 = extract<31:24>(v6806)
  t389 = extract<23:16>(v6806)
  t390 = extract<15:8>(v6806)
  t391 = extract<63:56>(v6954)
  t392 = extract<55:48>(v6954)
  t393 = extract<47:40>(v6954)
  t394 = extract<39:32>(v6954)
  t395 = extract<31:24>(v6954)
  t396 = extract<23:16>(v6954)
  t397 = extract<15:8>(v6954)
  t398 = extract<63:56>(v7093)
  t399 = extract<55:48>(v7093)
  t400 = extract<47:40>(v7093)
  t401 = extract<39:32>(v7093)
  t402 = extract<31:24>(v7093)
  t403 = extract<23:16>(v7093)
  t404 = extract<15:8>(v7093)
  t405 = extract<63:56>(v7342)
  t406 = extract<55:48>(v7342)
  t407 = extract<47:40>(v7342)
  t408 = extract<39:32>(v7342)
  t409 = extract<31:24>(v7342)
  t410 = extract<23:16>(v7342)
  t411 = extract<15:8>(v7342)
  t412 = extract<63:56>(v7300)
  t413 = extract<55:48>(v7300)
  t414 = extract<47:40>(v7300)
  t415 = extract<39:32>(v7300)
  t416 = extract<31:24>(v7300)
  t417 = extract<23:16>(v7300)
  t418 = extract<15:8>(v7300)
  t419 = extract<63:56>(v7334)
  t420 = extract<55:48>(v7334)
  t421 = extract<47:40>(v7334)
  t422 = extract<39:32>(v7334)
  t423 = extract<31:24>(v7334)
  t424 = extract<23:16>(v7334)
  t425 = extract<15:8>(v7334)
  t426 = (v7328 & v7477)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18096ad06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805df50e: mov rbp, rsp
    rbp = v2770;

    // 0x1805df518: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805df520: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805df529: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805df532: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805df53e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805df54d: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1805df555: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1805df561: sub r10, r8
    r10 = t1;

    // 0x1805df576: mov rax, rdx
    rax = v2888;

    // 0x1805df59e: mov r9, rax
    r9 = v2890;

    // 0x1805df5a8: imul r10, rax
    r10 = v2863;

    // 0x1805df5ac: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1805df5b4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1805df5c0: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1805df5de: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1805df5ea: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1805df5f9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1805df605: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1805df62a: mov r14, r15
    r14 = v3042;

    // 0x1805df645: or r10, r14
    r10 = v3059;

    // 0x1805df64b: mov r14, r15
    r14 = v3042;

    // 0x1805df672: or r11, r14
    r11 = v3159;

    // 0x1805df675: mov r10, r15
    r10 = v3042;

    // 0x1805df68b: btr r11, 0x3f
    r11 = v3180;

    // 0x1805df697: add r11, rax
    r11 = v3227;

    // 0x1805df6cf: mov r14, r15
    r14 = v3042;

    // 0x1805df6ea: or r8, r14
    r8 = v3291;

    // 0x1805df6ed: mov r14, r15
    r14 = v3042;

    // 0x1805df714: add r10, rax
    r10 = v3396;

    // 0x1805df717: sub r10, r11
    r10 = v3404;

    // 0x1805df71e: add r10, r11
    r10 = v3243;

    // 0x1805df74b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2818;

    // 0x1805df763: add r8, r11
    r8 = v3480;

    // 0x1805df766: lea rax, [r10 + rbp]
    rax = v2782;

    // 0x1805df771: mov r11, r9
    r11 = v2930;

    // 0x1805df7b7: add r8, r10
    r8 = v3573;

    // 0x1805df7ba: mov rax, rdx
    rax = v3225;

    // 0x1805df7bd: sub rax, rdi
    rax = t2;

    // 0x1805df7c0: imul rax, qword ptr [rbp - 0x10]
    rax = v3595;

    // 0x1805df7d6: mov rdi, r14
    rdi = v3468;

    // 0x1805df7dc: mov r13, rdx
    r13 = v3225;

    // 0x1805df7ff: mov r9, rsi
    r9 = v2909;

    // 0x1805df806: sub rax, r8
    rax = v3666;

    // 0x1805df81a: add rdi, r8
    rdi = v3676;

    // 0x1805df837: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2990;

    // 0x1805df83b: add r8, rdx
    r8 = t3;

    // 0x1805df845: sub r8, rax
    r8 = t4;

    // 0x1805df852: add r10, r8
    r10 = t5;

    // 0x1805df869: lea rax, [rdi + rbp]
    rax = v2782;

    // 0x1805df874: mov rsi, r11
    rsi = v3518;

    // 0x1805df87f: add r10, r8
    r10 = v3769;

    // 0x1805df8b4: add rdi, rax
    rdi = v3837;

    // 0x1805df8e8: sub rax, r8
    rax = v3923;

    // 0x1805df8fb: add rdi, r8
    rdi = v3949;

    // 0x1805df902: add rdi, r10
    rdi = v3957;

    // 0x1805df90f: mov r8, rcx
    r8 = v2859;

    // 0x1805df915: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3016;

    // 0x1805df919: sub rax, rcx
    rax = v3981;

    // 0x1805df93d: mov r11, r8
    r11 = v3979;

    // 0x1805df940: sub rdx, rcx
    rdx = v3728;

    // 0x1805df943: add rdx, rax
    rdx = t6;

    // 0x1805df950: add r8, rdx
    r8 = t7;

    // 0x1805df957: mov rax, r10
    rax = v4000;

    // 0x1805df95a: mov r10, r9
    r10 = v3674;

    // 0x1805df961: sub r8, rax
    r8 = v4048;

    // 0x1805df968: add r8, rax
    r8 = v4071;

    // 0x1805df976: add r8, rax
    r8 = v4095;

    // 0x1805df994: mov rax, r13
    rax = v3637;

    // 0x1805df9c2: sub rax, r8
    rax = v4191;

    // 0x1805df9d5: add rdi, r8
    rdi = v4217;

    // 0x1805df9dc: mov r14, rsi
    r14 = v3806;

    // 0x1805df9e3: add rdi, r9
    rdi = v4225;

    // 0x1805df9fa: mov rax, r13
    rax = v3637;

    // 0x1805df9fd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3029;

    // 0x1805dfa01: sub rax, rcx
    rax = t8;

    // 0x1805dfa04: imul rax, qword ptr [rbp - 0x10]
    rax = v4277;

    // 0x1805dfa09: mov rax, qword ptr [rax + rcx]
    rax = v3816;

    // 0x1805dfa11: sub rcx, r13
    rcx = t9;

    // 0x1805dfa21: add rax, rcx
    rax = t10;

    // 0x1805dfa24: mov rdx, rcx
    rdx = v4302;

    // 0x1805dfa31: add rcx, rax
    rcx = t11;

    // 0x1805dfa41: add rax, rdx
    rax = t12;

    // 0x1805dfa48: sub rax, rcx
    rax = v4348;

    // 0x1805dfa5c: add r12, rax
    r12 = t13;

    // 0x1805dfa63: add r12, rcx
    r12 = v4356;

    // 0x1805dfa70: mov r8, qword ptr [rbp - 0x28]
    r8 = v2951;

    // 0x1805dfa74: mov rax, r8
    rax = v4403;

    // 0x1805dfa77: xor rax, rdx
    rax = t14;

    // 0x1805dfa7a: imul rax, rdx
    rax = t15;

    // 0x1805dfa7e: mov rcx, rax
    rcx = v4414;

    // 0x1805dfa81: shr rcx, 0x3c
    rcx = t16;

    // 0x1805dfa85: mov rsi, rax
    rsi = v4414;

    // 0x1805dfa88: shr rsi, 0x20
    rsi = t17;

    // 0x1805dfa8c: shr rsi, cl
    rsi = t18;

    // 0x1805dfa8f: xor rsi, rax
    rsi = t19;

    // 0x1805dfa9c: mov rdi, r8
    rdi = v4403;

    // 0x1805dfa9f: mov r9, r8
    r9 = v4403;

    // 0x1805dfaa2: xor rdi, rax
    rdi = t20;

    // 0x1805dfaa5: imul rdi, rax
    rdi = t21;

    // 0x1805dfaa9: mov rcx, rdi
    rcx = v4463;

    // 0x1805dfaac: shr rcx, 0x3c
    rcx = t22;

    // 0x1805dfab0: mov r8, rdi
    r8 = v4463;

    // 0x1805dfab3: shr r8, 0x20
    r8 = t23;

    // 0x1805dfab7: shr r8, cl
    r8 = t24;

    // 0x1805dfaba: imul rsi, rdx
    rsi = t25;

    // 0x1805dfabe: xor r8, rdi
    r8 = t26;

    // 0x1805dfac1: imul r8, rax
    r8 = t27;

    // 0x1805dfacf: mov rdx, r9
    rdx = v4454;

    // 0x1805dfad2: xor rdx, rax
    rdx = t28;

    // 0x1805dfad5: imul rdx, rax
    rdx = t29;

    // 0x1805dfad9: mov rcx, rdx
    rcx = v4518;

    // 0x1805dfadc: shr rcx, 0x3c
    rcx = t30;

    // 0x1805dfae0: mov rdi, rdx
    rdi = v4518;

    // 0x1805dfae3: shr rdi, 0x20
    rdi = t31;

    // 0x1805dfae7: shr rdi, cl
    rdi = t32;

    // 0x1805dfaea: xor rdi, rdx
    rdi = t33;

    // 0x1805dfaed: imul rdi, rax
    rdi = t34;

    // 0x1805dfaf1: lea rax, [r12 + rbp]
    rax = v2782;

    // 0x1805dfb04: xor r8, rsi
    r8 = t35;

    // 0x1805dfb18: add rdx, r8
    rdx = t36;

    // 0x1805dfb1b: xor rdi, rsi
    rdi = t37;

    // 0x1805dfb2a: xor r8, rdi
    r8 = t38;

    // 0x1805dfb2d: setne al
    rax = t39;

    // 0x1805dfb3d: mov rdi, r9
    rdi = v4454;

    // 0x1805dfb40: mov r14, r9
    r14 = v4454;

    // 0x1805dfb43: xor rdi, rax
    rdi = t40;

    // 0x1805dfb46: imul rdi, rax
    rdi = t41;

    // 0x1805dfb4a: mov rcx, rdi
    rcx = v4664;

    // 0x1805dfb4d: shr rcx, 0x3c
    rcx = t42;

    // 0x1805dfb51: mov r9, rdi
    r9 = v4664;

    // 0x1805dfb54: shr r9, 0x20
    r9 = t43;

    // 0x1805dfb58: shr r9, cl
    r9 = t44;

    // 0x1805dfb5b: xor r9, rdi
    r9 = t45;

    // 0x1805dfb5e: imul r9, rax
    r9 = t46;

    // 0x1805dfb62: xor r9, rsi
    r9 = t47;

    // 0x1805dfb71: xor rax, r9
    rax = t48;

    // 0x1805dfb74: setne cl
    rcx = t49;

    // 0x1805dfb7c: or rax, r8
    rax = t50;

    // 0x1805dfb7f: sete dil
    rdi = t51;

    // 0x1805dfb8d: mov r8, r14
    r8 = v4655;

    // 0x1805dfb90: xor r8, rax
    r8 = t52;

    // 0x1805dfb93: imul r8, rax
    r8 = t53;

    // 0x1805dfb97: mov rcx, r8
    rcx = v4763;

    // 0x1805dfb9a: shr rcx, 0x3c
    rcx = t54;

    // 0x1805dfb9e: mov r9, r8
    r9 = v4763;

    // 0x1805dfba1: shr r9, 0x20
    r9 = t55;

    // 0x1805dfba5: shr r9, cl
    r9 = t56;

    // 0x1805dfba8: xor r9, r8
    r9 = t57;

    // 0x1805dfbab: imul r9, rax
    r9 = t58;

    // 0x1805dfbaf: xor r9, rsi
    r9 = t59;

    // 0x1805dfbc1: setne cl
    rcx = t60;

    // 0x1805dfbcc: sete al
    rax = t61;

    // 0x1805dfbcf: and eax, edi
    rax = t62;

    // 0x1805dfbd1: mov r13, rax
    r13 = v4841;

    // 0x1805dfbe2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4289;

    // 0x1805dfbe6: mov r9, rsi
    r9 = v4863;

    // 0x1805dfbf0: mov rcx, r9
    rcx = v4874;

    // 0x1805dfbf7: mov rdi, r9
    rdi = v4874;

    // 0x1805dfc0b: mov r10, rsi
    r10 = v4863;

    // 0x1805dfc0e: mov r14, rsi
    r14 = v4863;

    // 0x1805dfc18: mov rcx, r10
    rcx = v4916;

    // 0x1805dfc1f: mov rsi, r10
    rsi = v4916;

    // 0x1805dfc51: mov r10, r14
    r10 = v4907;

    // 0x1805dfc54: mov rdi, r14
    rdi = v4907;

    // 0x1805dfc5e: mov rcx, rdi
    rcx = v4996;

    // 0x1805dfc65: mov r9, rdi
    r9 = v4996;

    // 0x1805dfc86: imul rdx, r13
    rdx = t63;

    // 0x1805dfc8d: mov r14, r11
    r14 = v4028;

    // 0x1805dfc94: mov r11, qword ptr [rbp - 0x18]
    r11 = v3674;

    // 0x1805dfcac: sub rdi, rdx
    rdi = t64;

    // 0x1805dfcc3: mov r9, r10
    r9 = v4985;

    // 0x1805dfcc6: mov r13, r10
    r13 = v4985;

    // 0x1805dfcd0: mov rcx, r9
    rcx = v5127;

    // 0x1805dfcd7: mov r10, r9
    r10 = v5127;

    // 0x1805dfd00: mov r10, rcx
    r10 = v5198;

    // 0x1805dfd0d: mov r8, r13
    r8 = v5118;

    // 0x1805dfd17: mov rcx, r8
    rcx = v5213;

    // 0x1805dfd1e: mov r9, r8
    r9 = v5213;

    // 0x1805dfd40: add rdi, rdx
    rdi = v5052;

    // 0x1805dfd43: sub r9, rdi
    r9 = t65;

    // 0x1805dfd50: add r11, r9
    r11 = t66;

    // 0x1805dfd57: add r11, rdi
    r11 = v5280;

    // 0x1805dfd64: mov rsi, r15
    rsi = v3042;

    // 0x1805dfd67: xor rsi, rdx
    rsi = v5318;

    // 0x1805dfd6e: mov rcx, rsi
    rcx = v5329;

    // 0x1805dfd75: mov rax, rsi
    rax = v5329;

    // 0x1805dfd8c: mov rdi, r15
    rdi = v3042;

    // 0x1805dfd8f: xor rdi, rsi
    rdi = v5365;

    // 0x1805dfd96: mov rcx, rdi
    rcx = v5376;

    // 0x1805dfd9d: mov r13, rdi
    r13 = v5376;

    // 0x1805dfdbf: mov rsi, r15
    rsi = v3042;

    // 0x1805dfdc2: xor rsi, rdx
    rsi = v5427;

    // 0x1805dfdc9: mov rcx, rsi
    rcx = v5438;

    // 0x1805dfdd0: mov rdi, rsi
    rdi = v5438;

    // 0x1805dfe1b: sub rsi, r11
    rsi = t67;

    // 0x1805dfe2c: mov r8, rsi
    r8 = v5557;

    // 0x1805dfe2f: mov rax, rcx
    rax = v5469;

    // 0x1805dfe42: mov rsi, r15
    rsi = v3042;

    // 0x1805dfe45: xor rsi, rdx
    rsi = v5574;

    // 0x1805dfe4c: mov rcx, rsi
    rcx = v5585;

    // 0x1805dfe53: mov rdi, rsi
    rdi = v5585;

    // 0x1805dfe82: mov rdi, rcx
    rdi = v5666;

    // 0x1805dfe8f: xor r15, rdx
    r15 = v5670;

    // 0x1805dfe96: mov rcx, r15
    rcx = v5679;

    // 0x1805dfe9d: mov rsi, r15
    rsi = v5679;

    // 0x1805dfea4: shr rsi, cl
    rsi = v5694;

    // 0x1805dfeac: mov rbx, rdi
    rbx = v5710;

    // 0x1805dfec0: mov rax, rsi
    rax = v5730;

    // 0x1805dfec3: sub rax, r11
    rax = t68;

    // 0x1805dfec6: sub rax, r8
    rax = v5750;

    // 0x1805dfec9: mov r10, r8
    r10 = v5561;

    // 0x1805dfedd: mov r14, qword ptr [rbp - 0x28]
    r14 = v2951;

    // 0x1805dfee1: mov rdi, r14
    rdi = v5781;

    // 0x1805dfee4: xor rdi, rdx
    rdi = t69;

    // 0x1805dfee7: imul rdi, rdx
    rdi = t70;

    // 0x1805dfeeb: mov rcx, rdi
    rcx = v5792;

    // 0x1805dfeee: shr rcx, 0x3c
    rcx = t71;

    // 0x1805dfef2: mov rsi, rdi
    rsi = v5792;

    // 0x1805dfef5: shr rsi, 0x20
    rsi = t72;

    // 0x1805dfef9: shr rsi, cl
    rsi = t73;

    // 0x1805dff06: add r13, rax
    r13 = t74;

    // 0x1805dff09: xor rsi, rdi
    rsi = t75;

    // 0x1805dff0c: imul rsi, rdx
    rsi = t76;

    // 0x1805dff1a: mov rdi, r14
    rdi = v5781;

    // 0x1805dff1d: xor rdi, rax
    rdi = t77;

    // 0x1805dff20: imul rdi, rax
    rdi = t78;

    // 0x1805dff24: mov rcx, rdi
    rcx = v5853;

    // 0x1805dff27: shr rcx, 0x3c
    rcx = t79;

    // 0x1805dff2b: mov r9, rdi
    r9 = v5853;

    // 0x1805dff2e: shr r9, 0x20
    r9 = t80;

    // 0x1805dff32: shr r9, cl
    r9 = t81;

    // 0x1805dff35: xor r9, rdi
    r9 = t82;

    // 0x1805dff38: imul r9, rax
    r9 = t83;

    // 0x1805dff3c: xor rsi, r9
    rsi = t84;

    // 0x1805dff49: xor rdi, rsi
    rdi = t85;

    // 0x1805dff56: mov r15, r14
    r15 = v5781;

    // 0x1805dff59: xor r15, rax
    r15 = t86;

    // 0x1805dff5c: imul r15, rax
    r15 = t87;

    // 0x1805dff60: mov rcx, r15
    rcx = v5920;

    // 0x1805dff63: shr rcx, 0x3c
    rcx = t88;

    // 0x1805dff67: mov rsi, r15
    rsi = v5920;

    // 0x1805dff6a: shr rsi, 0x20
    rsi = t89;

    // 0x1805dff6e: shr rsi, cl
    rsi = t90;

    // 0x1805dff71: xor rsi, r15
    rsi = t91;

    // 0x1805dff74: imul rsi, rax
    rsi = t92;

    // 0x1805dff78: xor rsi, r9
    rsi = t93;

    // 0x1805dff85: mov rax, r14
    rax = v5781;

    // 0x1805dff88: xor rax, r8
    rax = t94;

    // 0x1805dff8b: imul rax, r8
    rax = t95;

    // 0x1805dff8f: mov rcx, rax
    rcx = v5978;

    // 0x1805dff92: shr rcx, 0x3c
    rcx = t96;

    // 0x1805dff96: mov r15, rax
    r15 = v5978;

    // 0x1805dff99: shr r15, 0x20
    r15 = t97;

    // 0x1805dff9d: shr r15, cl
    r15 = t98;

    // 0x1805dffaa: xor rcx, rsi
    rcx = t99;

    // 0x1805dffad: or rcx, rdi
    rcx = t100;

    // 0x1805dffb0: xor r15, rax
    r15 = t101;

    // 0x1805dffb3: imul r15, r8
    r15 = t102;

    // 0x1805dffb7: xor r15, r9
    r15 = t103;

    // 0x1805dffc4: xor rsi, r15
    rsi = t104;

    // 0x1805dffc7: mov r15, rbx
    r15 = v5717;

    // 0x1805dffd5: mov rax, qword ptr [rbp - 0x68]
    rax = v4028;

    // 0x1805dffdc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3806;

    // 0x1805dffe7: add rdx, r11
    rdx = v5310;

    // 0x1805dfff4: sub rdi, rdx
    rdi = t105;

    // 0x1805e0006: or rsi, rcx
    rsi = t106;

    // 0x1805e0009: mov rax, qword ptr [rbp - 0x40]
    rax = v4560;

    // 0x1805e000d: mov rsi, qword ptr [r12 + rax]
    rsi = v3816;

    // 0x1805e0011: sete r10b
    r10 = t107;

    // 0x1805e001f: mov rax, r14
    rax = v5781;

    // 0x1805e0022: xor rax, r8
    rax = t108;

    // 0x1805e0025: imul rax, r8
    rax = t109;

    // 0x1805e0029: mov rcx, rax
    rcx = v6148;

    // 0x1805e002c: shr rcx, 0x3c
    rcx = t110;

    // 0x1805e0030: mov r12, rax
    r12 = v6148;

    // 0x1805e0033: shr r12, 0x20
    r12 = t111;

    // 0x1805e0037: shr r12, cl
    r12 = t112;

    // 0x1805e003d: xor r12, rax
    r12 = t113;

    // 0x1805e0040: imul r12, r8
    r12 = t114;

    // 0x1805e0044: xor r12, r9
    r12 = t115;

    // 0x1805e0047: sub r12, r11
    r12 = t116;

    // 0x1805e004a: sub r12, qword ptr [rbp - 0x88]
    r12 = v6202;

    // 0x1805e0051: sub r12, r13
    r12 = v6210;

    // 0x1805e0054: sub r12, rdi
    r12 = v6218;

    // 0x1805e0061: add rax, r12
    rax = t117;

    // 0x1805e0064: add rdx, qword ptr [rbp - 0x80]
    rdx = t118;

    // 0x1805e0068: add rdx, rdi
    rdx = v6244;

    // 0x1805e0075: add rcx, rdx
    rcx = t119;

    // 0x1805e007c: mov r9, r10
    r9 = v6177;

    // 0x1805e0083: add rcx, rax
    rcx = v6262;

    // 0x1805e0086: mov rax, rcx
    rax = v6287;

    // 0x1805e008d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x1805e0091: mov r8, r14
    r8 = v5781;

    // 0x1805e0094: sub rdi, r14
    rdi = t120;

    // 0x1805e0097: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4841;

    // 0x1805e009b: mov rdx, rcx
    rdx = v6320;

    // 0x1805e009e: imul rdx, rdi
    rdx = t121;

    // 0x1805e00a2: add r8, rdx
    r8 = t122;

    // 0x1805e00a5: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5544;

    // 0x1805e00ac: mov r14, rbx
    r14 = v6336;

    // 0x1805e00af: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5073;

    // 0x1805e00b6: or r14, r10
    r14 = v6340;

    // 0x1805e00b9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5244;

    // 0x1805e00c0: or r14, r11
    r14 = v6349;

    // 0x1805e00c3: sub rsi, r8
    rsi = t123;

    // 0x1805e00ce: add rdx, rsi
    rdx = v6324;

    // 0x1805e00d1: add rsi, r8
    rsi = v6328;

    // 0x1805e00d4: sub rdi, rdx
    rdi = t124;

    // 0x1805e00db: add rdx, rdi
    rdx = v6381;

    // 0x1805e00de: add rsi, rdi
    rsi = v6389;

    // 0x1805e00e1: or r9, qword ptr [rbp - 0x18]
    r9 = v6100;

    // 0x1805e00e5: neg rdx
    rdx = t125;

    // 0x1805e00ec: mov r8, r9
    r8 = v6425;

    // 0x1805e00f3: add rsi, rdx
    rsi = v6417;

    // 0x1805e00f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5648;

    // 0x1805e0104: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2831;

    // 0x1805e010b: mov r9, qword ptr [rbp - 0x100]
    r9 = v3003;

    // 0x1805e0112: sub r9, rdi
    r9 = t126;

    // 0x1805e011c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1805e012f: mov eax, dword ptr [rbp - 0x5c]
    rax = t127;

    // 0x1805e0132: or eax, dword ptr [rbp - 0x58]
    rax = t128;

    // 0x1805e0135: mov esi, dword ptr [rbp - 0x54]
    rsi = t129;

    // 0x1805e0138: or esi, eax
    rsi = t130;

    // 0x1805e013d: or esi, r14d
    rsi = t130;

    // 0x1805e0143: and edx, esi
    rdx = t131;

    // 0x1805e0145: or rdx, r8
    rdx = v6558;

    // 0x1805e0148: imul rdx, r9
    rdx = t132;

    // 0x1805e014c: add rdx, rdi
    rdx = t133;

    // 0x1805e015e: mov rdx, rcx
    rdx = v6320;

    // 0x1805e0161: imul rsi, rcx
    rsi = t134;

    // 0x1805e016f: add r15, rsi
    r15 = t135;

    // 0x1805e0176: sub rsi, r15
    rsi = v6599;

    // 0x1805e0183: add r13, rsi
    r13 = t136;

    // 0x1805e0186: mov r9, r11
    r9 = v6349;

    // 0x1805e018d: or r9, r10
    r9 = v6340;

    // 0x1805e0190: mov r10, qword ptr [rbp - 0x120]
    r10 = v2844;

    // 0x1805e0197: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4260;

    // 0x1805e019e: sub r10, rcx
    r10 = v6648;

    // 0x1805e01a1: mov rdi, r10
    rdi = v6652;

    // 0x1805e01a4: mov r14, r10
    r14 = v6652;

    // 0x1805e01a7: imul rdi, rdx
    rdi = t137;

    // 0x1805e01ab: mov rax, qword ptr [rbp - 0xf0]
    rax = v3769;

    // 0x1805e01b2: sub rax, rcx
    rax = v6668;

    // 0x1805e01b5: sub rax, rdi
    rax = t138;

    // 0x1805e01bc: lea r10, [rdi + rcx]
    r10 = v6664;

    // 0x1805e01c0: add rdi, rax
    rdi = v6664;

    // 0x1805e01c3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3730;

    // 0x1805e01ca: sub r11, rdi
    r11 = t139;

    // 0x1805e01cd: sub r11, rcx
    r11 = v6702;

    // 0x1805e01d0: mov rcx, r11
    rcx = v6710;

    // 0x1805e01dd: add r11, rcx
    r11 = t140;

    // 0x1805e01e0: add rax, r10
    rax = v6690;

    // 0x1805e01e3: mov r8, rbx
    r8 = v6336;

    // 0x1805e01ea: add rdi, r11
    rdi = v6692;

    // 0x1805e01ed: add rax, r11
    rax = v6730;

    // 0x1805e01f0: mov r10, r14
    r10 = v6662;

    // 0x1805e01f3: sub r10, rdi
    r10 = t141;

    // 0x1805e01f6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5717;

    // 0x1805e0201: add rdi, r10
    rdi = v6744;

    // 0x1805e0204: add rax, r10
    rax = v6752;

    // 0x1805e0207: neg rdi
    rdi = t142;

    // 0x1805e020a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6425;

    // 0x1805e0212: add rax, rdi
    rax = v6784;

    // 0x1805e021d: mov r11, qword ptr [rbp - 0x118]
    r11 = v2964;

    // 0x1805e0224: mov r14, qword ptr [rbp - 0x110]
    r14 = v2977;

    // 0x1805e022b: sub r11, r14
    r11 = t143;

    // 0x1805e0238: mov r10, qword ptr [rbp - 0x20]
    r10 = v4841;

    // 0x1805e023c: imul rdi, r10
    rdi = t144;

    // 0x1805e0240: imul r10, r11
    r10 = t145;

    // 0x1805e0244: add r14, r10
    r14 = t146;

    // 0x1805e0247: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4289;

    // 0x1805e024b: sub rcx, r14
    rcx = t147;

    // 0x1805e0253: add r10, rcx
    r10 = v6845;

    // 0x1805e0256: sub r11, r10
    r11 = t148;

    // 0x1805e026b: sub rax, r14
    rax = t149;

    // 0x1805e026e: sub rax, r11
    rax = v6900;

    // 0x1805e0271: sub rax, rcx
    rax = v6908;

    // 0x1805e027e: add r10, rax
    r10 = t150;

    // 0x1805e0281: add rcx, r14
    rcx = v6849;

    // 0x1805e0284: add rcx, r11
    rcx = v6934;

    // 0x1805e028b: add rcx, r10
    rcx = v6942;

    // 0x1805e029e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4048;

    // 0x1805e02a2: sub rcx, r9
    rcx = v6977;

    // 0x1805e02a5: mov r10, r8
    r10 = v6738;

    // 0x1805e02ac: add rcx, r9
    rcx = v6973;

    // 0x1805e02af: mov rax, qword ptr [rbp - 0x70]
    rax = v3016;

    // 0x1805e02b3: add rax, rcx
    rax = v6993;

    // 0x1805e02b6: or rdx, rbx
    rdx = v6770;

    // 0x1805e02c0: add rcx, rax
    rcx = v7003;

    // 0x1805e02cb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4591;

    // 0x1805e02d2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5730;

    // 0x1805e02d9: sub r8, rcx
    r8 = t151;

    // 0x1805e02e6: add rax, r8
    rax = t152;

    // 0x1805e02e9: add rcx, qword ptr [rbp - 0x80]
    rcx = t153;

    // 0x1805e02f7: add r8, rcx
    r8 = t154;

    // 0x1805e02fe: add r8, rax
    r8 = v7081;

    // 0x1805e0309: sub rsi, r13
    rsi = v6617;

    // 0x1805e0316: add rax, rsi
    rax = t155;

    // 0x1805e031d: sub rsi, rax
    rsi = v7112;

    // 0x1805e032a: add r8, rsi
    r8 = t156;

    // 0x1805e0331: sub rsi, r8
    rsi = v7134;

    // 0x1805e033e: add r9, rsi
    r9 = t157;

    // 0x1805e0346: sub rsi, r9
    rsi = v7156;

    // 0x1805e0353: add r10, rsi
    r10 = t158;

    // 0x1805e035b: add rdi, qword ptr [rbp - 0x78]
    rdi = t159;

    // 0x1805e035f: add rdi, r15
    rdi = v7200;

    // 0x1805e0362: add rdi, r13
    rdi = v7208;

    // 0x1805e0365: add rdi, rax
    rdi = v7216;

    // 0x1805e0368: add rdi, r8
    rdi = v7224;

    // 0x1805e036b: add rdi, r9
    rdi = v7232;

    // 0x1805e036e: add rdi, r10
    rdi = v7240;

    // 0x1805e037b: add rax, rdi
    rax = t160;

    // 0x1805e037e: add rax, qword ptr [rbp - 0x40]
    rax = t161;

    // 0x1805e0389: pop rbp
    rbp = v2057;

    // 0x180403a0a: mov rsp, r12
    rsp = v6493;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6457;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6576;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6806;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6954;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7030;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7316;

    // 0x18014a178: mov rax, rcx
    rax = v7314;

    // 0x18014a185: mov rsi, rcx
    rsi = v7314;

    // 0x18014a188: imul rsi, r11
    rsi = t162;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7422;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t163;

    // 0x18014a193: mov rcx, rsi
    rcx = v7422;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t164;

    // 0x18014a19a: shr rdx, cl
    rdx = t165;

    // 0x18014a19d: xor rdx, rsi
    rdx = t166;

    // 0x18014a1a0: imul rdx, r11
    rdx = t167;

    // 0x18014a1a4: xor rdx, rax
    rdx = t168;

    // 0x18014a1b1: imul rax, rdx
    rax = t169;

    // 0x18014a1bf: xor rcx, rax
    rcx = t170;

    // 0x18014a1d1: imul rdx, rax
    rdx = t171;

    // 0x18014a1df: xor rsi, rdx
    rsi = t172;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7477;

    // 0x18014a1ea: mov rax, r11
    rax = v7507;

    // 0x18014a1ed: mul r10
    rax = t173;
    rdx = t174;

    // 0x18014a1f0: div r8
    rax = t175;
    rdx = t176;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee7f = t184;
    *(uint8_t*)0x7fff001fee7e = t185;
    *(uint8_t*)0x7fff001fee7d = t186;
    *(uint8_t*)0x7fff001fee7c = t187;
    *(uint8_t*)0x7fff001fee7b = t188;
    *(uint8_t*)0x7fff001fee7a = t189;
    *(uint8_t*)0x7fff001fee79 = t190;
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
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001feebf = t198;
    *(uint8_t*)0x7fff001feebe = t199;
    *(uint8_t*)0x7fff001feebd = t200;
    *(uint8_t*)0x7fff001feebc = t201;
    *(uint8_t*)0x7fff001feebb = t202;
    *(uint8_t*)0x7fff001feeba = t203;
    *(uint8_t*)0x7fff001feeb9 = t204;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t205;
    *(uint8_t*)0x7fff001feec6 = t206;
    *(uint8_t*)0x7fff001feec5 = t207;
    *(uint8_t*)0x7fff001feec4 = t208;
    *(uint8_t*)0x7fff001feec3 = t209;
    *(uint8_t*)0x7fff001feec2 = t210;
    *(uint8_t*)0x7fff001feec1 = t211;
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
    *(uint8_t*)0x7fff001feee7 = t212;
    *(uint8_t*)0x7fff001feee6 = t213;
    *(uint8_t*)0x7fff001feee5 = t214;
    *(uint8_t*)0x7fff001feee4 = t215;
    *(uint8_t*)0x7fff001feee3 = t216;
    *(uint8_t*)0x7fff001feee2 = t217;
    *(uint8_t*)0x7fff001feee1 = t218;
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
    *(uint8_t*)0x7fff001feeff = t219;
    *(uint8_t*)0x7fff001feefe = t220;
    *(uint8_t*)0x7fff001feefd = t221;
    *(uint8_t*)0x7fff001feefc = t222;
    *(uint8_t*)0x7fff001feefb = t223;
    *(uint8_t*)0x7fff001feefa = t224;
    *(uint8_t*)0x7fff001feef9 = t225;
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
    *(uint8_t*)0x7fff001fef0f = t226;
    *(uint8_t*)0x7fff001fef0e = t227;
    *(uint8_t*)0x7fff001fef0d = t228;
    *(uint8_t*)0x7fff001fef0c = t229;
    *(uint8_t*)0x7fff001fef0b = t230;
    *(uint8_t*)0x7fff001fef0a = t231;
    *(uint8_t*)0x7fff001fef09 = t232;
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
    *(uint8_t*)0x7fff001fef37 = t233;
    *(uint8_t*)0x7fff001fef36 = t234;
    *(uint8_t*)0x7fff001fef35 = t235;
    *(uint8_t*)0x7fff001fef34 = t236;
    *(uint8_t*)0x7fff001fef33 = t237;
    *(uint8_t*)0x7fff001fef32 = t238;
    *(uint8_t*)0x7fff001fef31 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef7f = t247;
    *(uint8_t*)0x7fff001fef7e = t248;
    *(uint8_t*)0x7fff001fef7d = t249;
    *(uint8_t*)0x7fff001fef7c = t250;
    *(uint8_t*)0x7fff001fef7b = t251;
    *(uint8_t*)0x7fff001fef7a = t252;
    *(uint8_t*)0x7fff001fef79 = t253;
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
    *(uint8_t*)0x7fff001fefbf = t254;
    *(uint8_t*)0x7fff001fefbe = t255;
    *(uint8_t*)0x7fff001fefbd = t256;
    *(uint8_t*)0x7fff001fefbc = t257;
    *(uint8_t*)0x7fff001fefbb = t258;
    *(uint8_t*)0x7fff001fefba = t259;
    *(uint8_t*)0x7fff001fefb9 = t260;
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

    // 0x1803eeb80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18096ad17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18096ad28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805df50d: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805df51c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x75;
    *(uint8_t*)0x7fff001fedb6 = 0x6d;
    *(uint8_t*)0x7fff001fedb5 = 0xdb;
    *(uint8_t*)0x7fff001fedb4 = 0xcb;
    *(uint8_t*)0x7fff001fedb3 = 0x67;
    *(uint8_t*)0x7fff001fedb2 = 0x43;
    *(uint8_t*)0x7fff001fedb1 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1805df525: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1805df52e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1805df537: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t268;
    *(uint8_t*)0x7fff001fed2e = t269;
    *(uint8_t*)0x7fff001fed2d = t270;
    *(uint8_t*)0x7fff001fed2c = t271;
    *(uint8_t*)0x7fff001fed2b = t272;
    *(uint8_t*)0x7fff001fed2a = t273;
    *(uint8_t*)0x7fff001fed29 = t274;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x1805df546: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t275;
    *(uint8_t*)0x7fff001fed16 = t276;
    *(uint8_t*)0x7fff001fed15 = t277;
    *(uint8_t*)0x7fff001fed14 = t278;
    *(uint8_t*)0x7fff001fed13 = t279;
    *(uint8_t*)0x7fff001fed12 = t280;
    *(uint8_t*)0x7fff001fed11 = t281;
    *(uint64_t*)0x7fff001fed10 = v2844;

    // 0x1805df570: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8c7fd7a44e250c2a;

    // 0x1805df585: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xe479970f67ef1a9e;

    // 0x1805df596: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xe479970f67ef1a9d;

    // 0x1805df5a4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x1805df5bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t282;
    *(uint8_t*)0x7fff001fee0e = t283;
    *(uint8_t*)0x7fff001fee0d = t284;
    *(uint8_t*)0x7fff001fee0c = t285;
    *(uint8_t*)0x7fff001fee0b = t286;
    *(uint8_t*)0x7fff001fee0a = t287;
    *(uint8_t*)0x7fff001fee09 = t288;
    *(uint64_t*)0x7fff001fee08 = v2951;

    // 0x1805df5c8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t289;
    *(uint8_t*)0x7fff001fed1e = t290;
    *(uint8_t*)0x7fff001fed1d = t291;
    *(uint8_t*)0x7fff001fed1c = t292;
    *(uint8_t*)0x7fff001fed1b = t293;
    *(uint8_t*)0x7fff001fed1a = t294;
    *(uint8_t*)0x7fff001fed19 = t295;
    *(uint64_t*)0x7fff001fed18 = v2964;

    // 0x1805df5d7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2977;

    // 0x1805df5e6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t296;
    *(uint8_t*)0x7fff001fedee = t297;
    *(uint8_t*)0x7fff001feded = t298;
    *(uint8_t*)0x7fff001fedec = t299;
    *(uint8_t*)0x7fff001fedeb = t300;
    *(uint8_t*)0x7fff001fedea = t301;
    *(uint8_t*)0x7fff001fede9 = t302;
    *(uint64_t*)0x7fff001fede8 = v2990;

    // 0x1805df5f2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t303;
    *(uint8_t*)0x7fff001fed36 = t304;
    *(uint8_t*)0x7fff001fed35 = t305;
    *(uint8_t*)0x7fff001fed34 = t306;
    *(uint8_t*)0x7fff001fed33 = t307;
    *(uint8_t*)0x7fff001fed32 = t308;
    *(uint8_t*)0x7fff001fed31 = t309;
    *(uint64_t*)0x7fff001fed30 = v3003;

    // 0x1805df601: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3016;

    // 0x1805df60d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t310;
    *(uint8_t*)0x7fff001fee16 = t311;
    *(uint8_t*)0x7fff001fee15 = t312;
    *(uint8_t*)0x7fff001fee14 = t313;
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint64_t*)0x7fff001fee10 = v3029;

    // 0x1805df637: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1805df657: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805df67c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805df6a8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa016a7f6e468c7e9;

    // 0x1805df6ab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1805df6bb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa016a7f6e468c7ea;

    // 0x1805df6dc: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1805df6f4: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805df778: mov qword ptr [r10 + rax], r8
    *(uint64_t*)0x7fff001fee00 = v3492;

    // 0x1805df7c5: mov qword ptr [rax + rdi], r8
    *(uint64_t*)0x7fff001fee00 = v3585;

    // 0x1805df83e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t317;
    *(uint8_t*)0x7fff001fed3e = t318;
    *(uint8_t*)0x7fff001fed3d = t319;
    *(uint8_t*)0x7fff001fed3c = t320;
    *(uint8_t*)0x7fff001fed3b = t321;
    *(uint8_t*)0x7fff001fed3a = t322;
    *(uint8_t*)0x7fff001fed39 = t323;
    *(uint64_t*)0x7fff001fed38 = v3730;

    // 0x1805df862: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xd9;
    *(uint8_t*)0x7fff001fed46 = 0x40;
    *(uint8_t*)0x7fff001fed45 = 0xf0;
    *(uint8_t*)0x7fff001fed44 = 0x45;
    *(uint8_t*)0x7fff001fed43 = 0x6d;
    *(uint8_t*)0x7fff001fed42 = 0x95;
    *(uint8_t*)0x7fff001fed41 = 0x40;
    *(uint64_t*)0x7fff001fed40 = v3769;

    // 0x1805df882: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0x7fff001fee07 = 0xd9;
    *(uint8_t*)0x7fff001fee06 = 0x40;
    *(uint8_t*)0x7fff001fee05 = 0xf0;
    *(uint8_t*)0x7fff001fee04 = 0x45;
    *(uint8_t*)0x7fff001fee03 = 0x6d;
    *(uint8_t*)0x7fff001fee02 = 0x95;
    *(uint8_t*)0x7fff001fee01 = 0x40;
    *(uint64_t*)0x7fff001fee00 = v3816;

    // 0x1805df929: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xd8;
    *(uint8_t*)0x7fff001fed4e = 0xc1;
    *(uint8_t*)0x7fff001fed4d = 0x10;
    *(uint8_t*)0x7fff001fed4c = 0x87;
    *(uint8_t*)0x7fff001fed4b = 0x30;
    *(uint8_t*)0x7fff001fed4a = 0x4d;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4000;

    // 0x1805df953: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t324;
    *(uint8_t*)0x7fff001fedee = t325;
    *(uint8_t*)0x7fff001feded = t326;
    *(uint8_t*)0x7fff001fedec = t327;
    *(uint8_t*)0x7fff001fedeb = t328;
    *(uint8_t*)0x7fff001fedea = t329;
    *(uint8_t*)0x7fff001fede9 = t330;
    *(uint64_t*)0x7fff001fede8 = v4048;

    // 0x1805df983: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x18031fc5f = 0x0;
    *(uint8_t*)0x18031fc5e = 0x0;
    *(uint8_t*)0x18031fc5d = 0x0;
    *(uint8_t*)0x18031fc5c = 0x0;
    *(uint8_t*)0x18031fc5b = 0x0;
    *(uint8_t*)0x18031fc5a = 0x0;
    *(uint8_t*)0x18031fc59 = 0x0;
    *(uint64_t*)0x18031fc58 = v4109;

    // 0x1805df9ae: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3674;

    // 0x1805df9df: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3806;

    // 0x1805df9f3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4260;

    // 0x1805dfa0d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xd9;
    *(uint8_t*)0x7fff001fee26 = 0x40;
    *(uint8_t*)0x7fff001fee25 = 0xf0;
    *(uint8_t*)0x7fff001fee24 = 0x45;
    *(uint8_t*)0x7fff001fee23 = 0x6d;
    *(uint8_t*)0x7fff001fee22 = 0x95;
    *(uint8_t*)0x7fff001fee21 = 0x40;
    *(uint64_t*)0x7fff001fee20 = v4289;

    // 0x1805dfa4b: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1805dfaf9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4560;

    // 0x1805dfb07: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v4591;

    // 0x1805dfb30: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t338;
    *(uint32_t*)0x7fff001fedd4 = t339;

    // 0x1805dfb77: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t340;
    *(uint32_t*)0x7fff001fedd8 = t341;

    // 0x1805dfbbe: cmp r9, rax
    *(bytes<0>*)<sym> = t342;

    // 0x1805dfbc4: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t343;
    *(uint32_t*)0x7fff001feddc = t344;

    // 0x1805dfbcf: and eax, edi
    *(bytes<0>*)<sym> = t345;

    // 0x1805dfbd4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t346;
    *(uint8_t*)0x7fff001fee16 = t347;
    *(uint8_t*)0x7fff001fee15 = t348;
    *(uint8_t*)0x7fff001fee14 = t349;
    *(uint8_t*)0x7fff001fee13 = t350;
    *(uint8_t*)0x7fff001fee12 = t351;
    *(uint8_t*)0x7fff001fee11 = t352;
    *(uint64_t*)0x7fff001fee10 = v4841;

    // 0x1805dfc90: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x55;
    *(uint8_t*)0x7fff001fedce = 0xed;
    *(uint8_t*)0x7fff001fedcd = 0x68;
    *(uint8_t*)0x7fff001fedcc = 0x43;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0x1d;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v4028;

    // 0x1805dfc9b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5073;

    // 0x1805dfcfa: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa32315e268502cb2;

    // 0x1805dfd2f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5244;

    // 0x1805dfde7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0x6a;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0x8f;
    *(uint8_t*)0x7fff001fed8b = 0xeb;
    *(uint8_t*)0x7fff001fed8a = 0xc1;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v5469;

    // 0x1805dfe05: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x6b;
    *(uint8_t*)0x7fff001fed86 = 0xec;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0x90;
    *(uint8_t*)0x7fff001fed83 = 0xe;
    *(uint8_t*)0x7fff001fed82 = 0xf4;
    *(uint8_t*)0x7fff001fed81 = 0x2d;
    *(uint64_t*)0x7fff001fed80 = v5507;

    // 0x1805dfe21: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5544;

    // 0x1805dfe78: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x3b;
    *(uint8_t*)0x7fff001fed96 = 0xac;
    *(uint8_t*)0x7fff001fed95 = 0x1b;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0x72;
    *(uint8_t*)0x7fff001fed92 = 0x84;
    *(uint8_t*)0x7fff001fed91 = 0x31;
    *(uint64_t*)0x7fff001fed90 = v5648;

    // 0x1805dfeb9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xf6;
    *(uint8_t*)0x7fff001fed6d = 0xef;
    *(uint8_t*)0x7fff001fed6c = 0xc6;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x98;
    *(uint8_t*)0x7fff001fed69 = 0x89;
    *(uint64_t*)0x7fff001fed68 = v5730;

    // 0x1805dfecc: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5561;

    // 0x1805dffca: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5717;

    // 0x1805dfffb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6100;

    // 0x1805e007f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6177;

    // 0x1805e0089: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t353;
    *(uint8_t*)0x7fff001fedf6 = t354;
    *(uint8_t*)0x7fff001fedf5 = t355;
    *(uint8_t*)0x7fff001fedf4 = t356;
    *(uint8_t*)0x7fff001fedf3 = t357;
    *(uint8_t*)0x7fff001fedf2 = t358;
    *(uint8_t*)0x7fff001fedf1 = t359;
    *(uint64_t*)0x7fff001fedf0 = v6287;

    // 0x1805e00ca: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6351;

    // 0x1805e00ef: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6425;

    // 0x1805e0123: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v6295;

    // 0x1805e0127: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t367;
    *(uint8_t*)0x7fff001fee7e = t368;
    *(uint8_t*)0x7fff001fee7d = t369;
    *(uint8_t*)0x7fff001fee7c = t370;
    *(uint8_t*)0x7fff001fee7b = t371;
    *(uint8_t*)0x7fff001fee7a = t372;
    *(uint8_t*)0x7fff001fee79 = t373;
    *(uint64_t*)0x7fff001fee78 = v6457;

    // 0x1805e012f: mov eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t339;

    // 0x1805e0132: or eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t374;

    // 0x1805e0135: mov esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t344;

    // 0x1805e0138: or esi, eax
    *(bytes<0>*)<sym> = t375;

    // 0x1805e0143: and edx, esi
    *(bytes<0>*)<sym> = t376;

    // 0x1805e014f: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t377;
    *(uint8_t*)0x7fff001feebe = t378;
    *(uint8_t*)0x7fff001feebd = t379;
    *(uint8_t*)0x7fff001feebc = t380;
    *(uint8_t*)0x7fff001feebb = t381;
    *(uint8_t*)0x7fff001feeba = t382;
    *(uint8_t*)0x7fff001feeb9 = t383;
    *(uint64_t*)0x7fff001feeb8 = v6576;

    // 0x1805e0215: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t384;
    *(uint8_t*)0x7fff001feec6 = t385;
    *(uint8_t*)0x7fff001feec5 = t386;
    *(uint8_t*)0x7fff001feec4 = t387;
    *(uint8_t*)0x7fff001feec3 = t388;
    *(uint8_t*)0x7fff001feec2 = t389;
    *(uint8_t*)0x7fff001feec1 = t390;
    *(uint64_t*)0x7fff001feec0 = v6806;

    // 0x1805e028e: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t391;
    *(uint8_t*)0x7fff001fef0e = t392;
    *(uint8_t*)0x7fff001fef0d = t393;
    *(uint8_t*)0x7fff001fef0c = t394;
    *(uint8_t*)0x7fff001fef0b = t395;
    *(uint8_t*)0x7fff001fef0a = t396;
    *(uint8_t*)0x7fff001fef09 = t397;
    *(uint64_t*)0x7fff001fef08 = v6954;

    // 0x1805e02c3: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7030;

    // 0x1805e0301: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t398;
    *(uint8_t*)0x7fff001fefde = t399;
    *(uint8_t*)0x7fff001fefdd = t400;
    *(uint8_t*)0x7fff001fefdc = t401;
    *(uint8_t*)0x7fff001fefdb = t402;
    *(uint8_t*)0x7fff001fefda = t403;
    *(uint8_t*)0x7fff001fefd9 = t404;
    *(uint64_t*)0x7fff001fefd8 = v7093;

    // 0x180403a0d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x180403a12;

    // 0x180403a1a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x180403a1f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t405;
    *(uint8_t*)0x7fff001feff6 = t406;
    *(uint8_t*)0x7fff001feff5 = t407;
    *(uint8_t*)0x7fff001feff4 = t408;
    *(uint8_t*)0x7fff001feff3 = t409;
    *(uint8_t*)0x7fff001feff2 = t410;
    *(uint8_t*)0x7fff001feff1 = t411;
    *(uint64_t*)0x7fff001feff0 = v7342;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t412;
    *(uint8_t*)0x7fff001fefee = t413;
    *(uint8_t*)0x7fff001fefed = t414;
    *(uint8_t*)0x7fff001fefec = t415;
    *(uint8_t*)0x7fff001fefeb = t416;
    *(uint8_t*)0x7fff001fefea = t417;
    *(uint8_t*)0x7fff001fefe9 = t418;
    *(uint64_t*)0x7fff001fefe8 = v7300;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t419;
    *(uint8_t*)0x7fff001fefe6 = t420;
    *(uint8_t*)0x7fff001fefe5 = t421;
    *(uint8_t*)0x7fff001fefe4 = t422;
    *(uint8_t*)0x7fff001fefe3 = t423;
    *(uint8_t*)0x7fff001fefe2 = t424;
    *(uint8_t*)0x7fff001fefe1 = t425;
    *(uint64_t*)0x7fff001fefe0 = v7334;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7328;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t426;
```
