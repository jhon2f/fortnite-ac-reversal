# Devirtualized pseudocode — chain driver_1403c8deb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c8deb` |
| seed | `0x69d68c0e7f5e516e` |
| insns_emulated | `4000` |
| expected_insns | `873` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bfd6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 811 |
| raw mem_writes | 7330 |
| stmts after lifting | 8141 |
| constant-only writes before fold | 7316 |
| constant-only writes after fold  | 7316 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 6690 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bfd6c
```

## CSE common sub-expressions

```
    t1 = (v2798 * v2794)
    t2 = (v2815 * v2861)
    t3 = (v2863 + v2867)
    t4 = (v3674 ^ v3672)
    t5 = (v3676 * v3672)
    t6 = (v3687 >> 0x3c)
    t7 = (v3696 >> 0x20)
    t8 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
    t9 = (v3705 ^ v3683)
   t10 = (v3712 * v3672)
   t11 = (v3725 ^ v3723)
   t12 = (v3727 * v3723)
   t13 = (v3738 >> 0x3c)
   t14 = (v3747 >> 0x20)
   t15 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
   t16 = (v3756 ^ v3734)
   t17 = (v3763 * v3723)
   t18 = (v3719 ^ v3770)
   t19 = (v3783 ^ v3781)
   t20 = (v3796 * v3781)
   t21 = (v3807 >> 0x3c)
   t22 = (v3816 >> 0x20)
   t23 = (v3818 >> (zext<64>(extract<7:0>(v3809)) & 0x3f))
   t24 = (v3832 ^ v3774)
   t25 = (v3825 ^ v3803)
   t26 = (v3841 * v3781)
   t27 = (v3848 ^ v3770)
   t28 = (v3870 ^ v3852)
   t29 = (v3872 | v3834)
   t30 = (v3670 ^ v3886)
   t31 = (v3888 * v3886)
   t32 = (v3899 >> 0x3c)
   t33 = (v3908 >> 0x20)
   t34 = (v3910 >> (zext<64>(extract<7:0>(v3901)) & 0x3f))
   t35 = (v3917 ^ v3895)
   t36 = (v3924 * v3886)
   t37 = (v3931 ^ v3770)
   t38 = (v3942 ^ v3935)
   t39 = (v3944 | v3879)
   t40 = concat(0x0, ((v3985 == 1) ? 0x1 : 0x0))
   t41 = (v4245 + v4281)
   t42 = (v4294 - v4152)
   t43 = (v4313 - v4261)
   t44 = (v5009 ^ v5007)
   t45 = (v5013 * v5007)
   t46 = (v5024 >> 0x3c)
   t47 = (v5033 >> 0x20)
   t48 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
   t49 = (v5042 ^ v5020)
   t50 = (v5058 ^ v5056)
   t51 = (v5060 * v5056)
   t52 = (v5071 >> 0x3c)
   t53 = (v5080 >> 0x20)
   t54 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t55 = (v5049 * v5007)
   t56 = (v5089 ^ v5067)
   t57 = (v5100 * v5056)
   t58 = (v5107 ^ v5096)
   t59 = (v5120 ^ v5118)
   t60 = (v5122 * v5118)
   t61 = (v5133 >> 0x3c)
   t62 = (v5142 >> 0x20)
   t63 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
   t64 = (v5158 + v5111)
   t65 = (v5151 ^ v5129)
   t66 = (v5168 * v5118)
   t67 = (v5175 ^ v5096)
   t68 = (v5186 ^ v5179)
   t69 = (v5197 ^ v5195)
   t70 = (v5210 * v5195)
   t71 = (v5221 >> 0x3c)
   t72 = (v5230 >> 0x20)
   t73 = (v5232 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
   t74 = (v5239 ^ v5217)
   t75 = (v5246 * v5195)
   t76 = (v5253 ^ v5096)
   t77 = (v5264 ^ v5257)
   t78 = (v5266 | v5188)
   t79 = concat(0x0, ((v5285 == 1) ? 0x1 : 0x0))
   t80 = (v5291 ^ v5289)
   t81 = (v5293 * v5289)
   t82 = (v5304 >> 0x3c)
   t83 = (v5313 >> 0x20)
   t84 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
   t85 = (v5322 ^ v5300)
   t86 = (v5329 * v5289)
   t87 = (v5336 ^ v5096)
   t88 = concat(0x0, ((v5355 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5460)
   t90 = (v5160 * v5468)
   t91 = (v5545 - v5541)
   t92 = (v5557 + v5541)
   t93 = (v5534 - v5561)
   t94 = (v5577 + v5569)
   t95 = (v5657 - v5631)
   t96 = (v5650 - v5631)
   t97 = (v5689 + v5681)
   t98 = (v5701 ^ v5699)
   t99 = (v5703 * v5699)
  t100 = (v5714 >> 0x3c)
  t101 = (v5723 >> 0x20)
  t102 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t103 = (v5732 ^ v5710)
  t104 = (v5739 * v5699)
  t105 = (v5746 ^ v3770)
  t106 = (v5750 - v5631)
  t107 = (v5813 + v5805)
  t108 = (v5631 + v5368)
  t109 = (v5855 + v5847)
  t110 = (v5934 - v5928)
  t111 = (v5985 * v5981)
  t112 = (v5987 + v5011)
  t113 = (v6035 * v5983)
  t114 = (v6052 + v6037)
  t115 = (v6419 & v6075)
  t116 = (v6408 >> 0x21)
  t117 = zext<?>(v6461)
  t118 = zext<?>(v6477)
  t119 = zext<?>(v6501)
  t120 = (v6502 << 0x21)
  t121 = (v6541 - v6534)
  t122 = (v6551 + v6534)
  t123 = (v6653 * v2794)
  t124 = (v6664 + v2800)
  t125 = (v6676 * v5407)
  t126 = (v6687 + v6037)
  t127 = -(v6735)
  t128 = concat(extract<63:8>(v6934), 0x1)
  t129 = (v7034 * v7036)
  t130 = (v7042 + v7038)
  t131 = (v7038 - v7052)
  t132 = (v7064 + v7056)
  t133 = (v7078 + v7086)
  t134 = (v7036 * v7094)
  t135 = (v7094 + v7100)
  t136 = (v7086 + v7120)
  t137 = (v7148 + v7140)
  t138 = (v7096 + v4152)
  t139 = (v7162 + v7052)
  t140 = (v7210 + v6788)
  t141 = (v7226 + v7218)
  t142 = extract<63:56>(v2048)
  t143 = extract<55:48>(v2048)
  t144 = extract<47:40>(v2048)
  t145 = extract<39:32>(v2048)
  t146 = extract<31:24>(v2048)
  t147 = extract<23:16>(v2048)
  t148 = extract<15:8>(v2048)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2058)
  t164 = extract<55:48>(v2058)
  t165 = extract<47:40>(v2058)
  t166 = extract<39:32>(v2058)
  t167 = extract<31:24>(v2058)
  t168 = extract<23:16>(v2058)
  t169 = extract<15:8>(v2058)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2051)
  t178 = extract<55:48>(v2051)
  t179 = extract<47:40>(v2051)
  t180 = extract<39:32>(v2051)
  t181 = extract<31:24>(v2051)
  t182 = extract<23:16>(v2051)
  t183 = extract<15:8>(v2051)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v2403)
  t206 = extract<55:48>(v2403)
  t207 = extract<47:40>(v2403)
  t208 = extract<39:32>(v2403)
  t209 = extract<31:24>(v2403)
  t210 = extract<23:16>(v2403)
  t211 = extract<15:8>(v2403)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2049)
  t220 = extract<55:48>(v2049)
  t221 = extract<47:40>(v2049)
  t222 = extract<39:32>(v2049)
  t223 = extract<31:24>(v2049)
  t224 = extract<23:16>(v2049)
  t225 = extract<15:8>(v2049)
  t226 = extract<63:56>(v2800)
  t227 = extract<55:48>(v2800)
  t228 = extract<47:40>(v2800)
  t229 = extract<39:32>(v2800)
  t230 = extract<31:24>(v2800)
  t231 = extract<23:16>(v2800)
  t232 = extract<15:8>(v2800)
  t233 = extract<63:56>(v2794)
  t234 = extract<55:48>(v2794)
  t235 = extract<47:40>(v2794)
  t236 = extract<39:32>(v2794)
  t237 = extract<31:24>(v2794)
  t238 = extract<23:16>(v2794)
  t239 = extract<15:8>(v2794)
  t240 = extract<63:56>(v2877)
  t241 = extract<55:48>(v2877)
  t242 = extract<47:40>(v2877)
  t243 = extract<39:32>(v2877)
  t244 = extract<31:24>(v2877)
  t245 = extract<23:16>(v2877)
  t246 = extract<15:8>(v2877)
  t247 = extract<63:56>(v3670)
  t248 = extract<55:48>(v3670)
  t249 = extract<47:40>(v3670)
  t250 = extract<39:32>(v3670)
  t251 = extract<31:24>(v3670)
  t252 = extract<23:16>(v3670)
  t253 = extract<15:8>(v3670)
  t254 = extract<63:56>(v3770)
  t255 = extract<55:48>(v3770)
  t256 = extract<47:40>(v3770)
  t257 = extract<39:32>(v3770)
  t258 = extract<31:24>(v3770)
  t259 = extract<23:16>(v3770)
  t260 = extract<15:8>(v3770)
  t261 = extract<63:56>(v4204)
  t262 = extract<55:48>(v4204)
  t263 = extract<47:40>(v4204)
  t264 = extract<39:32>(v4204)
  t265 = extract<31:24>(v4204)
  t266 = extract<23:16>(v4204)
  t267 = extract<15:8>(v4204)
  t268 = extract<63:56>(v4219)
  t269 = extract<55:48>(v4219)
  t270 = extract<47:40>(v4219)
  t271 = extract<39:32>(v4219)
  t272 = extract<31:24>(v4219)
  t273 = extract<23:16>(v4219)
  t274 = extract<15:8>(v4219)
  t275 = extract<63:56>(v4281)
  t276 = extract<55:48>(v4281)
  t277 = extract<47:40>(v4281)
  t278 = extract<39:32>(v4281)
  t279 = extract<31:24>(v4281)
  t280 = extract<23:16>(v4281)
  t281 = extract<15:8>(v4281)
  t282 = extract<63:56>(v5011)
  t283 = extract<55:48>(v5011)
  t284 = extract<47:40>(v5011)
  t285 = extract<39:32>(v5011)
  t286 = extract<31:24>(v5011)
  t287 = extract<23:16>(v5011)
  t288 = extract<15:8>(v5011)
  t289 = (v5340 - v5347)
  t290 = extract<63:56>(v5381)
  t291 = extract<55:48>(v5381)
  t292 = extract<47:40>(v5381)
  t293 = extract<39:32>(v5381)
  t294 = extract<31:24>(v5381)
  t295 = extract<23:16>(v5381)
  t296 = extract<15:8>(v5381)
  t297 = extract<63:56>(v5394)
  t298 = extract<55:48>(v5394)
  t299 = extract<47:40>(v5394)
  t300 = extract<39:32>(v5394)
  t301 = extract<31:24>(v5394)
  t302 = extract<23:16>(v5394)
  t303 = extract<15:8>(v5394)
  t304 = extract<63:56>(v5407)
  t305 = extract<55:48>(v5407)
  t306 = extract<47:40>(v5407)
  t307 = extract<39:32>(v5407)
  t308 = extract<31:24>(v5407)
  t309 = extract<23:16>(v5407)
  t310 = extract<15:8>(v5407)
  t311 = extract<63:56>(v5420)
  t312 = extract<55:48>(v5420)
  t313 = extract<47:40>(v5420)
  t314 = extract<39:32>(v5420)
  t315 = extract<31:24>(v5420)
  t316 = extract<23:16>(v5420)
  t317 = extract<15:8>(v5420)
  t318 = extract<63:56>(v5433)
  t319 = extract<55:48>(v5433)
  t320 = extract<47:40>(v5433)
  t321 = extract<39:32>(v5433)
  t322 = extract<31:24>(v5433)
  t323 = extract<23:16>(v5433)
  t324 = extract<15:8>(v5433)
  t325 = (extract<31:0>(v5458) & extract<31:0>(v5287))
  t326 = extract<63:56>(v5461)
  t327 = extract<55:48>(v5461)
  t328 = extract<47:40>(v5461)
  t329 = extract<39:32>(v5461)
  t330 = extract<31:24>(v5460)
  t331 = extract<23:16>(v5460)
  t332 = extract<15:8>(v5460)
  t333 = extract<63:56>(v5899)
  t334 = extract<55:48>(v5899)
  t335 = extract<47:40>(v5899)
  t336 = extract<39:32>(v5899)
  t337 = extract<31:24>(v5899)
  t338 = extract<23:16>(v5899)
  t339 = extract<15:8>(v5899)
  t340 = extract<63:56>(v6037)
  t341 = extract<55:48>(v6037)
  t342 = extract<47:40>(v6037)
  t343 = extract<39:32>(v6037)
  t344 = extract<31:24>(v6037)
  t345 = extract<23:16>(v6037)
  t346 = extract<15:8>(v6037)
  t347 = extract<63:56>(v6056)
  t348 = extract<55:48>(v6056)
  t349 = extract<47:40>(v6056)
  t350 = extract<39:32>(v6056)
  t351 = extract<31:24>(v6056)
  t352 = extract<23:16>(v6056)
  t353 = extract<15:8>(v6056)
  t354 = extract<31:0>(v6445)
  t355 = (extract<31:0>(v6445) + zext<?>(v6471))
  t356 = (v6477 - (v6461 + zext<?>(v6495)))
  t357 = extract<63:56>(v6555)
  t358 = extract<55:48>(v6555)
  t359 = extract<47:40>(v6555)
  t360 = extract<39:32>(v6555)
  t361 = extract<31:24>(v6555)
  t362 = extract<23:16>(v6555)
  t363 = extract<15:8>(v6555)
  t364 = extract<63:56>(v6788)
  t365 = extract<55:48>(v6788)
  t366 = extract<47:40>(v6788)
  t367 = extract<39:32>(v6788)
  t368 = extract<31:24>(v6788)
  t369 = extract<23:16>(v6788)
  t370 = extract<15:8>(v6788)
  t371 = extract<63:56>(v6814)
  t372 = extract<55:48>(v6814)
  t373 = extract<47:40>(v6814)
  t374 = extract<39:32>(v6814)
  t375 = extract<31:24>(v6814)
  t376 = extract<23:16>(v6814)
  t377 = extract<15:8>(v6814)
  t378 = extract<63:56>(v6357)
  t379 = extract<55:48>(v6357)
  t380 = extract<47:40>(v6357)
  t381 = extract<39:32>(v6357)
  t382 = extract<31:24>(v6357)
  t383 = extract<23:16>(v6357)
  t384 = extract<15:8>(v6357)
  t385 = extract<63:56>(v6377)
  t386 = extract<55:48>(v6377)
  t387 = extract<47:40>(v6377)
  t388 = extract<39:32>(v6377)
  t389 = extract<31:24>(v6377)
  t390 = extract<23:16>(v6377)
  t391 = extract<15:8>(v6377)
  t392 = extract<63:56>(v6875)
  t393 = extract<55:48>(v6875)
  t394 = extract<47:40>(v6875)
  t395 = extract<39:32>(v6875)
  t396 = extract<31:24>(v6875)
  t397 = extract<23:16>(v6875)
  t398 = extract<15:8>(v6875)
  t399 = extract<63:56>(v6668)
  t400 = extract<55:48>(v6668)
  t401 = extract<47:40>(v6668)
  t402 = extract<39:32>(v6668)
  t403 = extract<31:24>(v6668)
  t404 = extract<23:16>(v6668)
  t405 = extract<15:8>(v6668)
  t406 = extract<63:56>(v6691)
  t407 = extract<55:48>(v6691)
  t408 = extract<47:40>(v6691)
  t409 = extract<39:32>(v6691)
  t410 = extract<31:24>(v6691)
  t411 = extract<23:16>(v6691)
  t412 = extract<15:8>(v6691)
  t413 = extract<63:56>(v6921)
  t414 = extract<55:48>(v6921)
  t415 = extract<47:40>(v6921)
  t416 = extract<39:32>(v6921)
  t417 = extract<31:24>(v6921)
  t418 = extract<23:16>(v6921)
  t419 = extract<15:8>(v6921)
  t420 = extract<63:56>(v6934)
  t421 = extract<55:48>(v6934)
  t422 = extract<47:40>(v6934)
  t423 = extract<39:32>(v6934)
  t424 = extract<31:24>(v6934)
  t425 = extract<23:16>(v6934)
  t426 = extract<15:8>(v6934)
  t427 = extract<63:56>(v6978)
  t428 = extract<55:48>(v6978)
  t429 = extract<47:40>(v6978)
  t430 = extract<39:32>(v6978)
  t431 = extract<31:24>(v6978)
  t432 = extract<23:16>(v6978)
  t433 = extract<15:8>(v6978)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022385d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427fc1fa: mov rbp, rsp
    rbp = v2770;

    // 0x1427fc209: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1427fc211: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1427fc223: imul rcx, rax
    rcx = t1;

    // 0x1427fc22e: mov rcx, rax
    rcx = v2794;

    // 0x1427fc265: imul rcx, rax
    rcx = t2;

    // 0x1427fc270: add rcx, r8
    rcx = t3;

    // 0x1427fc273: imul rcx, rdx
    rcx = v2869;

    // 0x1427fc277: mov rsi, rdx
    rsi = v2859;

    // 0x1427fc2b2: mov rdi, rbx
    rdi = v2792;

    // 0x1427fc2bc: mov rcx, rdi
    rcx = v2954;

    // 0x1427fc2c3: mov rax, rdi
    rax = v2954;

    // 0x1427fc2d7: mov r10, rbx
    r10 = v2792;

    // 0x1427fc2e1: mov rcx, r10
    rcx = v2994;

    // 0x1427fc2e8: mov r11, r10
    r11 = v2994;

    // 0x1427fc310: mov r10, rcx
    r10 = v3054;

    // 0x1427fc324: mov rdi, rbx
    rdi = v2792;

    // 0x1427fc32e: mov rcx, rdi
    rcx = v3085;

    // 0x1427fc335: mov r9, rdi
    r9 = v3085;

    // 0x1427fc35a: mov r11, rcx
    r11 = v3145;

    // 0x1427fc36e: mov rdi, rbx
    rdi = v2792;

    // 0x1427fc378: mov rcx, rdi
    rcx = v3176;

    // 0x1427fc37f: mov r9, rdi
    r9 = v3176;

    // 0x1427fc386: shr r9, cl
    r9 = v3191;

    // 0x1427fc3ac: mov r14, rsi
    r14 = v2881;

    // 0x1427fc3b7: mov rcx, r11
    rcx = v3152;

    // 0x1427fc3c5: mov r10, rdx
    r10 = v3299;

    // 0x1427fc3d2: mov r9, rbx
    r9 = v2792;

    // 0x1427fc3dc: mov rcx, r9
    rcx = v3314;

    // 0x1427fc3e3: mov rdx, r9
    rdx = v3314;

    // 0x1427fc3fe: mov r9, rbx
    r9 = v2792;

    // 0x1427fc408: mov rcx, r9
    rcx = v3365;

    // 0x1427fc40f: mov rax, r9
    rax = v3365;

    // 0x1427fc423: mov rsi, rax
    rsi = v3401;

    // 0x1427fc430: mov r11, rbx
    r11 = v2792;

    // 0x1427fc433: mov rax, rbx
    rax = v2792;

    // 0x1427fc441: mov rcx, r11
    rcx = v3438;

    // 0x1427fc448: mov rdi, r11
    rdi = v3438;

    // 0x1427fc44f: shr rdi, cl
    rdi = v3453;

    // 0x1427fc45f: mov rbx, rcx
    rbx = v3469;

    // 0x1427fc481: mov r9, rax
    r9 = v3418;

    // 0x1427fc48b: mov rcx, r9
    rcx = v3529;

    // 0x1427fc492: mov r11, r9
    r11 = v3529;

    // 0x1427fc4d5: mov r14, qword ptr [rbp - 0x18]
    r14 = v2930;

    // 0x1427fc4eb: mov r10, rdi
    r10 = v3666;

    // 0x1427fc4ee: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1427fc4fd: mov r11, rdx
    r11 = v3670;

    // 0x1427fc500: xor r11, r9
    r11 = t4;

    // 0x1427fc503: imul r11, r9
    r11 = t5;

    // 0x1427fc507: mov rcx, r11
    rcx = v3683;

    // 0x1427fc50a: shr rcx, 0x3c
    rcx = t6;

    // 0x1427fc50e: mov rdi, r11
    rdi = v3683;

    // 0x1427fc511: shr rdi, 0x20
    rdi = t7;

    // 0x1427fc515: shr rdi, cl
    rdi = t8;

    // 0x1427fc518: xor rdi, r11
    rdi = t9;

    // 0x1427fc51b: imul rdi, r9
    rdi = t10;

    // 0x1427fc529: mov r11, rdx
    r11 = v3670;

    // 0x1427fc52c: xor r11, r9
    r11 = t11;

    // 0x1427fc52f: imul r11, r9
    r11 = t12;

    // 0x1427fc533: mov rcx, r11
    rcx = v3734;

    // 0x1427fc536: shr rcx, 0x3c
    rcx = t13;

    // 0x1427fc53a: mov rax, r11
    rax = v3734;

    // 0x1427fc53d: shr rax, 0x20
    rax = t14;

    // 0x1427fc541: shr rax, cl
    rax = t15;

    // 0x1427fc544: xor rax, r11
    rax = t16;

    // 0x1427fc547: imul rax, r9
    rax = t17;

    // 0x1427fc54b: xor rdi, rax
    rdi = t18;

    // 0x1427fc558: mov r11, rdx
    r11 = v3670;

    // 0x1427fc562: xor r11, r9
    r11 = t19;

    // 0x1427fc565: imul r11, r9
    r11 = t20;

    // 0x1427fc569: mov rcx, r11
    rcx = v3803;

    // 0x1427fc56c: shr rcx, 0x3c
    rcx = t21;

    // 0x1427fc570: mov rbx, r11
    rbx = v3803;

    // 0x1427fc573: shr rbx, 0x20
    rbx = t22;

    // 0x1427fc577: shr rbx, cl
    rbx = t23;

    // 0x1427fc584: xor rcx, rdi
    rcx = t24;

    // 0x1427fc587: xor rbx, r11
    rbx = t25;

    // 0x1427fc58a: imul rbx, r9
    rbx = t26;

    // 0x1427fc58e: xor rbx, rax
    rbx = t27;

    // 0x1427fc59f: xor rdi, rbx
    rdi = t28;

    // 0x1427fc5a2: or rdi, rcx
    rdi = t29;

    // 0x1427fc5af: xor rdx, r9
    rdx = t30;

    // 0x1427fc5b2: imul rdx, r9
    rdx = t31;

    // 0x1427fc5b6: mov rcx, rdx
    rcx = v3895;

    // 0x1427fc5b9: shr rcx, 0x3c
    rcx = t32;

    // 0x1427fc5bd: mov rbx, rdx
    rbx = v3895;

    // 0x1427fc5c0: shr rbx, 0x20
    rbx = t33;

    // 0x1427fc5c4: shr rbx, cl
    rbx = t34;

    // 0x1427fc5c7: xor rbx, rdx
    rbx = t35;

    // 0x1427fc5ca: imul rbx, r9
    rbx = t36;

    // 0x1427fc5ce: xor rbx, rax
    rbx = t37;

    // 0x1427fc5db: xor rcx, rbx
    rcx = t38;

    // 0x1427fc5e8: mov r11, r13
    r11 = v2911;

    // 0x1427fc5f1: or rcx, rdi
    rcx = t39;

    // 0x1427fc5f9: sete al
    rax = t40;

    // 0x1427fc60d: mov r9, rax
    r9 = v3991;

    // 0x1427fc610: or r9, rdi
    r9 = v4009;

    // 0x1427fc625: or rcx, qword ptr [rbp - 0x68]
    rcx = v3616;

    // 0x1427fc629: or rcx, r9
    rcx = v4024;

    // 0x1427fc62c: or rcx, r10
    rcx = v3951;

    // 0x1427fc636: mov rax, rcx
    rax = v4069;

    // 0x1427fc639: or rax, qword ptr [rbp - 0x28]
    rax = v3245;

    // 0x1427fc64e: imul rcx, rax
    rcx = v4107;

    // 0x1427fc65f: mov r9, rdx
    r9 = v4115;

    // 0x1427fc66c: imul rcx, rax
    rcx = v4125;

    // 0x1427fc67d: mov r10, rdx
    r10 = v4133;

    // 0x1427fc68d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1427fc698: mov rcx, r8
    rcx = v4154;

    // 0x1427fc6ab: mov rax, qword ptr [rbp - 0x10]
    rax = v2881;

    // 0x1427fc6af: imul rdx, rax
    rdx = v4174;

    // 0x1427fc6b9: imul r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1427fc6c9: imul r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1427fc6f6: imul r8, rax
    r8 = v4253;

    // 0x1427fc6fa: mov r10, rax
    r10 = v4182;

    // 0x1427fc70e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1427fc71d: add rcx, rax
    rcx = t41;

    // 0x1427fc727: sub rcx, rdi
    rcx = t42;

    // 0x1427fc72a: sub rcx, r8
    rcx = t43;

    // 0x1427fc737: add r9, rcx
    r9 = v4341;

    // 0x1427fc748: mov r14, r15
    r14 = v2796;

    // 0x1427fc75b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1427fc76d: mov rax, rdx
    rax = v4388;

    // 0x1427fc7a0: imul rdi, r10
    rdi = v4427;

    // 0x1427fc7e9: add r8, rdx
    r8 = v4540;

    // 0x1427fc7f3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1427fc800: mov rcx, rdx
    rcx = v4567;

    // 0x1427fc806: mov r15, rdx
    r15 = v4567;

    // 0x1427fc81e: mov rax, rbx
    rax = v4607;

    // 0x1427fc82c: mov rsi, rdi
    rsi = v4620;

    // 0x1427fc83a: add rsi, r10
    rsi = v4633;

    // 0x1427fc83d: mov r11, rsi
    r11 = v4637;

    // 0x1427fc840: add rsi, rax
    rsi = v4613;

    // 0x1427fc850: add rax, rax
    rax = v4657;

    // 0x1427fc85d: add r8, rsi
    r8 = v4672;

    // 0x1427fc860: mov r9, r8
    r9 = v4674;

    // 0x1427fc863: sub r8, rax
    r8 = v4674;

    // 0x1427fc87f: mov rax, rdx
    rax = v4567;

    // 0x1427fc8ad: mov rdi, rsi
    rdi = v4647;

    // 0x1427fc8c0: mov r15, r12
    r15 = v2673;

    // 0x1427fc8c3: mov r12, rcx
    r12 = v4777;

    // 0x1427fc90f: mov rax, r12
    rax = v4937;

    // 0x1427fc922: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4964;

    // 0x1427fc93e: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x1427fc94c: mov rsi, rax
    rsi = v5005;

    // 0x1427fc94f: mov r8, rax
    r8 = v5005;

    // 0x1427fc952: xor rsi, rdx
    rsi = t44;

    // 0x1427fc955: imul rsi, rdx
    rsi = t45;

    // 0x1427fc959: mov rcx, rsi
    rcx = v5020;

    // 0x1427fc95c: shr rcx, 0x3c
    rcx = t46;

    // 0x1427fc960: mov rax, rsi
    rax = v5020;

    // 0x1427fc963: shr rax, 0x20
    rax = t47;

    // 0x1427fc967: shr rax, cl
    rax = t48;

    // 0x1427fc96a: xor rax, rsi
    rax = t49;

    // 0x1427fc977: mov r9, r8
    r9 = v5011;

    // 0x1427fc97a: xor r9, rdi
    r9 = t50;

    // 0x1427fc97d: imul r9, rdi
    r9 = t51;

    // 0x1427fc981: mov rcx, r9
    rcx = v5067;

    // 0x1427fc984: shr rcx, 0x3c
    rcx = t52;

    // 0x1427fc988: mov rsi, r9
    rsi = v5067;

    // 0x1427fc98b: shr rsi, 0x20
    rsi = t53;

    // 0x1427fc98f: shr rsi, cl
    rsi = t54;

    // 0x1427fc992: imul rax, rdx
    rax = t55;

    // 0x1427fc996: xor rsi, r9
    rsi = t56;

    // 0x1427fc999: imul rsi, rdi
    rsi = t57;

    // 0x1427fc99d: xor rsi, rax
    rsi = t58;

    // 0x1427fc9aa: mov rdi, r8
    rdi = v5011;

    // 0x1427fc9ad: xor rdi, rdx
    rdi = t59;

    // 0x1427fc9b0: imul rdi, rdx
    rdi = t60;

    // 0x1427fc9b4: mov rcx, rdi
    rcx = v5129;

    // 0x1427fc9b7: shr rcx, 0x3c
    rcx = t61;

    // 0x1427fc9bb: mov r9, rdi
    r9 = v5129;

    // 0x1427fc9be: shr r9, 0x20
    r9 = t62;

    // 0x1427fc9c2: shr r9, cl
    r9 = t63;

    // 0x1427fc9cf: add rbx, rsi
    rbx = t64;

    // 0x1427fc9d2: xor r9, rdi
    r9 = t65;

    // 0x1427fc9d5: imul r9, rdx
    r9 = t66;

    // 0x1427fc9d9: xor r9, rax
    r9 = t67;

    // 0x1427fc9e6: xor rsi, r9
    rsi = t68;

    // 0x1427fc9f3: mov rdi, r8
    rdi = v5011;

    // 0x1427fc9fd: xor rdi, rdx
    rdi = t69;

    // 0x1427fca00: imul rdi, rdx
    rdi = t70;

    // 0x1427fca04: mov rcx, rdi
    rcx = v5217;

    // 0x1427fca07: shr rcx, 0x3c
    rcx = t71;

    // 0x1427fca0b: mov r9, rdi
    r9 = v5217;

    // 0x1427fca0e: shr r9, 0x20
    r9 = t72;

    // 0x1427fca12: shr r9, cl
    r9 = t73;

    // 0x1427fca15: xor r9, rdi
    r9 = t74;

    // 0x1427fca18: imul r9, rdx
    r9 = t75;

    // 0x1427fca1c: xor r9, rax
    r9 = t76;

    // 0x1427fca29: xor rcx, r9
    rcx = t77;

    // 0x1427fca2e: or rcx, rsi
    rcx = t78;

    // 0x1427fca31: sete dl
    rdx = t79;

    // 0x1427fca3e: mov rdi, r8
    rdi = v5011;

    // 0x1427fca41: xor rdi, rsi
    rdi = t80;

    // 0x1427fca44: imul rdi, rsi
    rdi = t81;

    // 0x1427fca48: mov rcx, rdi
    rcx = v5300;

    // 0x1427fca4b: shr rcx, 0x3c
    rcx = t82;

    // 0x1427fca4f: mov r9, rdi
    r9 = v5300;

    // 0x1427fca52: shr r9, 0x20
    r9 = t83;

    // 0x1427fca56: shr r9, cl
    r9 = t84;

    // 0x1427fca59: xor r9, rdi
    r9 = t85;

    // 0x1427fca5c: imul r9, rsi
    r9 = t86;

    // 0x1427fca60: xor r9, rax
    r9 = t87;

    // 0x1427fca77: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x1427fca7e: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x1427fca86: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x1427fca91: mov rax, qword ptr [r15 + 0x100]
    rax = v2055;

    // 0x1427fca9c: mov rax, qword ptr [r15 + 0x150]
    rax = v2403;

    // 0x1427fcaaa: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x1427fcab8: mov rax, qword ptr [rbp - 0xc0]
    rax = v2800;

    // 0x1427fcabf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2877;

    // 0x1427fcada: sete al
    rax = t88;

    // 0x1427fcadd: and eax, edx
    rax = t89;

    // 0x1427fcadf: mov rdi, rax
    rdi = v5461;

    // 0x1427fcaf0: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x1427fcaf4: mov rdx, r14
    rdx = v5483;

    // 0x1427fcafe: mov rcx, rdx
    rcx = v5494;

    // 0x1427fcb05: mov rsi, rdx
    rsi = v5494;

    // 0x1427fcb1a: imul rbx, rdi
    rbx = t90;

    // 0x1427fcb28: sub rax, rbx
    rax = t91;

    // 0x1427fcb2b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3245;

    // 0x1427fcb2f: imul rax, rdi
    rax = v5547;

    // 0x1427fcb33: add rax, rbx
    rax = t92;

    // 0x1427fcb36: sub rsi, rax
    rsi = t93;

    // 0x1427fcb43: add rbx, rsi
    rbx = t94;

    // 0x1427fcb55: mov rsi, r14
    rsi = v5483;

    // 0x1427fcb5f: mov rcx, rsi
    rcx = v5602;

    // 0x1427fcb66: mov r11, rsi
    r11 = v5602;

    // 0x1427fcb70: add rbx, rax
    rbx = v5561;

    // 0x1427fcb88: sub r10, rbx
    r10 = t95;

    // 0x1427fcb8b: mov r13, r10
    r13 = v5659;

    // 0x1427fcb96: sub r11, rbx
    r11 = t96;

    // 0x1427fcb99: sub r11, r13
    r11 = v5673;

    // 0x1427fcba6: add rax, r11
    rax = t97;

    // 0x1427fcbb3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3670;

    // 0x1427fcbba: xor rsi, rdx
    rsi = t98;

    // 0x1427fcbbd: imul rsi, rdx
    rsi = t99;

    // 0x1427fcbc1: mov rcx, rsi
    rcx = v5710;

    // 0x1427fcbc4: shr rcx, 0x3c
    rcx = t100;

    // 0x1427fcbc8: mov r11, rsi
    r11 = v5710;

    // 0x1427fcbcb: shr r11, 0x20
    r11 = t101;

    // 0x1427fcbcf: shr r11, cl
    r11 = t102;

    // 0x1427fcbd2: xor r11, rsi
    r11 = t103;

    // 0x1427fcbd5: imul r11, rdx
    r11 = t104;

    // 0x1427fcbd9: xor r11, qword ptr [rbp - 0x38]
    r11 = t105;

    // 0x1427fcbe5: sub r10, r13
    r10 = v5659;

    // 0x1427fcbe8: sub r10, rax
    r10 = v5761;

    // 0x1427fcbf3: sub r11, rbx
    r11 = t106;

    // 0x1427fcbf6: sub r11, r13
    r11 = v5781;

    // 0x1427fcbf9: sub r11, rax
    r11 = v5789;

    // 0x1427fcbfc: sub r11, r10
    r11 = v5797;

    // 0x1427fcc09: add rdx, r11
    rdx = t107;

    // 0x1427fcc0c: add rbx, qword ptr [rbp - 0x80]
    rbx = t108;

    // 0x1427fcc10: add rbx, r13
    rbx = v5823;

    // 0x1427fcc13: add rbx, rax
    rbx = v5831;

    // 0x1427fcc16: add rbx, r10
    rbx = v5839;

    // 0x1427fcc23: add rax, rbx
    rax = t109;

    // 0x1427fcc26: mov r8, rax
    r8 = v5857;

    // 0x1427fcc2e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2796;

    // 0x1427fcc3a: mov rax, r9
    rax = v5454;

    // 0x1427fcc40: add r8, rdx
    r8 = v5865;

    // 0x1427fcc47: mov rcx, r14
    rcx = v5483;

    // 0x1427fcc4a: sub rcx, rax
    rcx = v5918;

    // 0x1427fcc4d: imul rcx, rdi
    rcx = v5920;

    // 0x1427fcc51: mov r14, qword ptr [rbp - 0x10]
    r14 = v5381;

    // 0x1427fcc55: sub r14, rax
    r14 = v5932;

    // 0x1427fcc58: add rax, rcx
    rax = v5928;

    // 0x1427fcc5b: sub r14, rcx
    r14 = t110;

    // 0x1427fcc66: add r14, rax
    r14 = v5942;

    // 0x1427fcc77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5407;

    // 0x1427fcc7b: mov rdx, rcx
    rdx = v5983;

    // 0x1427fcc7e: imul rdx, r11
    rdx = t111;

    // 0x1427fcc82: add rdx, qword ptr [rbp - 0xc8]
    rdx = t112;

    // 0x1427fcc91: add rax, rax
    rax = v6001;

    // 0x1427fcc94: mov r14, r15
    r14 = v5450;

    // 0x1427fcc97: sub r14, rax
    r14 = v6016;

    // 0x1427fccab: imul rax, rcx
    rax = t113;

    // 0x1427fccb3: imul rdx, qword ptr [rbp - 0x88]
    rdx = v5991;

    // 0x1427fccbb: add rdx, rax
    rdx = t114;

    // 0x1427fcccc: mov rdi, r15
    rdi = v5450;

    // 0x1427fccdf: add rdx, r14
    rdx = v6090;

    // 0x1427fcce2: mov rcx, rdx
    rcx = v6098;

    // 0x1427fcce8: mov rsi, r15
    rsi = v5450;

    // 0x1427fccef: mov r8, r15
    r8 = v5450;

    // 0x1427fccfd: add r15, rbx
    r15 = v6088;

    // 0x1427fcd0b: add r14, rbx
    r14 = v6088;

    // 0x1427fcd32: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4349;

    // 0x1427fcd4c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2792;

    // 0x1427fcd53: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4089;

    // 0x1427fcd5a: imul rcx, rsi
    rcx = v6283;

    // 0x1427fcd71: or rax, qword ptr [rbp - 0x60]
    rax = v6327;

    // 0x1427fcd7f: imul rcx, rax
    rcx = v6341;

    // 0x1427fcd90: imul r14, qword ptr [rbp - 0x90]
    r14 = v3670;

    // 0x1427fcda2: imul rcx, rax
    rcx = v6361;

    // 0x1427fcdb3: imul rax, qword ptr [rbp - 0x108]
    rax = v4281;

    // 0x1427fcdbb: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4394;

    // 0x1427fcdbf: imul rcx, rsi
    rcx = v6381;

    // 0x1427fcdce: mov rdx, r9
    rdx = v5454;

    // 0x1427fcdd1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5420;

    // 0x1427fcdd8: or rdx, r15
    rdx = v6408;

    // 0x1427fcddb: lea rcx, [r9 + r15]
    rcx = v6408;

    // 0x1427fcddf: mov rdi, rcx
    rdi = v6417;

    // 0x1427fcde5: mov rdx, r9
    rdx = v5454;

    // 0x1427fcdeb: and rdi, r13
    rdi = t115;

    // 0x1427fcdee: shr r15, 0x21
    r15 = t116;

    // 0x1427fcdf9: or r8d, r15d
    r8 = t117;

    // 0x1427fcdff: adc r9d, r15d
    r9 = t118;

    // 0x1427fce08: sbb r9d, r8d
    r9 = t119;

    // 0x1427fce15: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4548;

    // 0x1427fce1c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4986;

    // 0x1427fce27: shl r9, 0x21
    r9 = t120;

    // 0x1427fce2b: or r9, rcx
    r9 = v6527;

    // 0x1427fce2e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5394;

    // 0x1427fce32: sub rcx, r9
    rcx = t121;

    // 0x1427fce35: imul rcx, rsi
    rcx = v6543;

    // 0x1427fce39: add rcx, r9
    rcx = t122;

    // 0x1427fce5e: add rdi, qword ptr [rbp - 0xf0]
    rdi = v6585;

    // 0x1427fce65: imul r12, qword ptr [rbp - 0x28]
    r12 = v6593;

    // 0x1427fce85: add rdx, rdi
    rdx = v6635;

    // 0x1427fce95: imul r15, qword ptr [rbp - 0x158]
    r15 = t123;

    // 0x1427fce9d: imul r15, rsi
    r15 = v6660;

    // 0x1427fcea1: add r15, qword ptr [rbp - 0xc0]
    r15 = t124;

    // 0x1427fceab: imul r11, qword ptr [rbp - 0x70]
    r11 = t125;

    // 0x1427fceb0: imul r11, rsi
    r11 = v6683;

    // 0x1427fceb4: add r11, qword ptr [rbp - 0x30]
    r11 = t126;

    // 0x1427fceb8: mov r9, qword ptr [rbp - 0x140]
    r9 = v3225;

    // 0x1427fced8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5433;

    // 0x1427fcedf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6238;

    // 0x1427fcee3: sub rsi, rdi
    rsi = t127;

    // 0x1427fcef0: mov r9, qword ptr [rbp - 0x128]
    r9 = v3598;

    // 0x1427fcf0b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4802;

    // 0x1427fcf12: mov r13, qword ptr [rbp - 0x48]
    r13 = v5899;

    // 0x1427fcf1a: mov r8, qword ptr [rbp - 0x10]
    r8 = v5962;

    // 0x1427fcf23: mov r8, qword ptr [rbp - 0x38]
    r8 = v6056;

    // 0x1427fcf2c: mov r8, qword ptr [rbp - 0x20]
    r8 = v6297;

    // 0x1427fcf42: mov rax, qword ptr [rbp - 0x58]
    rax = v6387;

    // 0x1427fcf4e: mov rax, qword ptr [rbp - 0x18]
    rax = v6555;

    // 0x1427fcf72: mov rax, qword ptr [rbp - 0x118]
    rax = v4204;

    // 0x1427fcf81: mov rax, qword ptr [rbp - 0x110]
    rax = v4219;

    // 0x1427fcf90: setne al
    rax = t128;

    // 0x1427fcf93: or al, bl
    rax = t128;

    // 0x1427fcf9d: or rcx, qword ptr [rbp - 0x120]
    rcx = v4024;

    // 0x1427fcfa8: add rcx, rdi
    rcx = v6735;

    // 0x1427fcfbd: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4009;

    // 0x1427fcfd6: add rcx, rax
    rcx = v7007;

    // 0x1427fcfeb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5461;

    // 0x1427fcfef: imul rcx, rdx
    rcx = t129;

    // 0x1427fcffd: add rax, rcx
    rax = t130;

    // 0x1427fd000: imul rax, qword ptr [rbp - 0x28]
    rax = v7044;

    // 0x1427fd005: sub rcx, rax
    rcx = t131;

    // 0x1427fd012: add rsi, rcx
    rsi = t132;

    // 0x1427fd01a: sub rcx, rsi
    rcx = v7056;

    // 0x1427fd027: lea r8, [rcx + rdi]
    r8 = t133;

    // 0x1427fd03d: imul rdx, r9
    rdx = t134;

    // 0x1427fd041: sub rcx, r8
    rcx = v7078;

    // 0x1427fd044: add r9, rcx
    r9 = t135;

    // 0x1427fd04f: sub rcx, r9
    rcx = v7100;

    // 0x1427fd052: add rdi, rcx
    rdi = t136;

    // 0x1427fd059: sub rcx, rdi
    rcx = v7120;

    // 0x1427fd066: add r10, rcx
    r10 = t137;

    // 0x1427fd06e: add rdx, qword ptr [rbp - 0xa0]
    rdx = t138;

    // 0x1427fd075: add rdx, rax
    rdx = t139;

    // 0x1427fd078: add rdx, rsi
    rdx = v7170;

    // 0x1427fd07b: add rdx, r8
    rdx = v7178;

    // 0x1427fd07e: add rdx, r9
    rdx = v7186;

    // 0x1427fd081: add rdx, rdi
    rdx = v7194;

    // 0x1427fd084: add rdx, r10
    rdx = v7202;

    // 0x1427fd087: add rdx, r13
    rdx = t140;

    // 0x1427fd094: add rax, rdx
    rax = t141;

    // 0x1427fd09e: pop rbp
    rbp = v2057;

    // 0x1403f8593: mov rsp, r12
    rsp = v6786;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6801;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6814;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6827;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6357;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6377;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6875;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6643;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6668;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6691;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6921;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6934;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6978;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f85a3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee77 = t149;
    *(uint8_t*)0x7fff001fee76 = t150;
    *(uint8_t*)0x7fff001fee75 = t151;
    *(uint8_t*)0x7fff001fee74 = t152;
    *(uint8_t*)0x7fff001fee73 = t153;
    *(uint8_t*)0x7fff001fee72 = t154;
    *(uint8_t*)0x7fff001fee71 = t155;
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
    *(uint8_t*)0x7fff001fee97 = t156;
    *(uint8_t*)0x7fff001fee96 = t157;
    *(uint8_t*)0x7fff001fee95 = t158;
    *(uint8_t*)0x7fff001fee94 = t159;
    *(uint8_t*)0x7fff001fee93 = t160;
    *(uint8_t*)0x7fff001fee92 = t161;
    *(uint8_t*)0x7fff001fee91 = t162;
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
    *(uint8_t*)0x7fff001feecf = t163;
    *(uint8_t*)0x7fff001feece = t164;
    *(uint8_t*)0x7fff001feecd = t165;
    *(uint8_t*)0x7fff001feecc = t166;
    *(uint8_t*)0x7fff001feecb = t167;
    *(uint8_t*)0x7fff001feeca = t168;
    *(uint8_t*)0x7fff001feec9 = t169;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001fef2f = t177;
    *(uint8_t*)0x7fff001fef2e = t178;
    *(uint8_t*)0x7fff001fef2d = t179;
    *(uint8_t*)0x7fff001fef2c = t180;
    *(uint8_t*)0x7fff001fef2b = t181;
    *(uint8_t*)0x7fff001fef2a = t182;
    *(uint8_t*)0x7fff001fef29 = t183;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t184;
    *(uint8_t*)0x7fff001fef3e = t185;
    *(uint8_t*)0x7fff001fef3d = t186;
    *(uint8_t*)0x7fff001fef3c = t187;
    *(uint8_t*)0x7fff001fef3b = t188;
    *(uint8_t*)0x7fff001fef3a = t189;
    *(uint8_t*)0x7fff001fef39 = t190;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t191;
    *(uint8_t*)0x7fff001fef46 = t192;
    *(uint8_t*)0x7fff001fef45 = t193;
    *(uint8_t*)0x7fff001fef44 = t194;
    *(uint8_t*)0x7fff001fef43 = t195;
    *(uint8_t*)0x7fff001fef42 = t196;
    *(uint8_t*)0x7fff001fef41 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef97 = t205;
    *(uint8_t*)0x7fff001fef96 = t206;
    *(uint8_t*)0x7fff001fef95 = t207;
    *(uint8_t*)0x7fff001fef94 = t208;
    *(uint8_t*)0x7fff001fef93 = t209;
    *(uint8_t*)0x7fff001fef92 = t210;
    *(uint8_t*)0x7fff001fef91 = t211;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t212;
    *(uint8_t*)0x7fff001fef9e = t213;
    *(uint8_t*)0x7fff001fef9d = t214;
    *(uint8_t*)0x7fff001fef9c = t215;
    *(uint8_t*)0x7fff001fef9b = t216;
    *(uint8_t*)0x7fff001fef9a = t217;
    *(uint8_t*)0x7fff001fef99 = t218;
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
    *(uint8_t*)0x7fff001fefb7 = t219;
    *(uint8_t*)0x7fff001fefb6 = t220;
    *(uint8_t*)0x7fff001fefb5 = t221;
    *(uint8_t*)0x7fff001fefb4 = t222;
    *(uint8_t*)0x7fff001fefb3 = t223;
    *(uint8_t*)0x7fff001fefb2 = t224;
    *(uint8_t*)0x7fff001fefb1 = t225;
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

    // 0x1403c8e02: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022386e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022387f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427fc1f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427fc227: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t226;
    *(uint8_t*)0x7fff001fed76 = t227;
    *(uint8_t*)0x7fff001fed75 = t228;
    *(uint8_t*)0x7fff001fed74 = t229;
    *(uint8_t*)0x7fff001fed73 = t230;
    *(uint8_t*)0x7fff001fed72 = t231;
    *(uint8_t*)0x7fff001fed71 = t232;
    *(uint64_t*)0x7fff001fed70 = v2800;

    // 0x1427fc231: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t233;
    *(uint8_t*)0x7fff001fecde = t234;
    *(uint8_t*)0x7fff001fecdd = t235;
    *(uint8_t*)0x7fff001fecdc = t236;
    *(uint8_t*)0x7fff001fecdb = t237;
    *(uint8_t*)0x7fff001fecda = t238;
    *(uint8_t*)0x7fff001fecd9 = t239;
    *(uint64_t*)0x7fff001fecd8 = v2794;

    // 0x1427fc242: cmp r15, rax
    *(bytes<0>*)<sym> = 0x43fc5c81ef9e973f;

    // 0x1427fc245: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1427fc255: cmp r15, rax
    *(bytes<0>*)<sym> = 0x43fc5c81ef9e9740;

    // 0x1427fc27a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t240;
    *(uint8_t*)0x7fff001fede6 = t241;
    *(uint8_t*)0x7fff001fede5 = t242;
    *(uint8_t*)0x7fff001fede4 = t243;
    *(uint8_t*)0x7fff001fede3 = t244;
    *(uint8_t*)0x7fff001fede2 = t245;
    *(uint8_t*)0x7fff001fede1 = t246;
    *(uint64_t*)0x7fff001fede0 = v2877;

    // 0x1427fc28b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb89340ff0754a1d6;

    // 0x1427fc29e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfed35b43d0fad8fa;

    // 0x1427fc2a4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2930;

    // 0x1427fc313: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xb1;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0xda;
    *(uint8_t*)0x7fff001fece4 = 0x4b;
    *(uint8_t*)0x7fff001fece3 = 0xe;
    *(uint8_t*)0x7fff001fece2 = 0xe3;
    *(uint8_t*)0x7fff001fece1 = 0x89;
    *(uint64_t*)0x7fff001fece0 = v3054;

    // 0x1427fc349: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3030;

    // 0x1427fc35d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xa1;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x3d;
    *(uint8_t*)0x7fff001fecec = 0xbf;
    *(uint8_t*)0x7fff001feceb = 0xc1;
    *(uint8_t*)0x7fff001fecea = 0x9c;
    *(uint8_t*)0x7fff001fece9 = 0xf9;
    *(uint64_t*)0x7fff001fece8 = v3145;

    // 0x1427fc3a0: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x85;
    *(uint8_t*)0x7fff001fecf6 = 0x53;
    *(uint8_t*)0x7fff001fecf5 = 0x4c;
    *(uint8_t*)0x7fff001fecf4 = 0xc1;
    *(uint8_t*)0x7fff001fecf3 = 0x77;
    *(uint8_t*)0x7fff001fecf2 = 0x5;
    *(uint8_t*)0x7fff001fecf1 = 0x7f;
    *(uint64_t*)0x7fff001fecf0 = v3225;

    // 0x1427fc3af: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2881;

    // 0x1427fc3b3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3245;

    // 0x1427fc436: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1427fc462: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x9b;
    *(uint8_t*)0x7fff001fecfe = 0x7;
    *(uint8_t*)0x7fff001fecfd = 0x64;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x26;
    *(uint8_t*)0x7fff001fecfa = 0xb8;
    *(uint8_t*)0x7fff001fecf9 = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v3469;

    // 0x1427fc473: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3412;

    // 0x1427fc4a9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x72;
    *(uint8_t*)0x7fff001fed06 = 0x6f;
    *(uint8_t*)0x7fff001fed05 = 0x6;
    *(uint8_t*)0x7fff001fed04 = 0xc7;
    *(uint8_t*)0x7fff001fed03 = 0x14;
    *(uint8_t*)0x7fff001fed02 = 0x9b;
    *(uint8_t*)0x7fff001fed01 = 0x14;
    *(uint64_t*)0x7fff001fed00 = v3560;

    // 0x1427fc4c7: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x7c;
    *(uint8_t*)0x7fff001fed0e = 0xda;
    *(uint8_t*)0x7fff001fed0d = 0x79;
    *(uint8_t*)0x7fff001fed0c = 0xf2;
    *(uint8_t*)0x7fff001fed0b = 0xd;
    *(uint8_t*)0x7fff001fed0a = 0x74;
    *(uint8_t*)0x7fff001fed09 = 0x5c;
    *(uint64_t*)0x7fff001fed08 = v3598;

    // 0x1427fc4d1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3616;

    // 0x1427fc55b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t247;
    *(uint8_t*)0x7fff001feda6 = t248;
    *(uint8_t*)0x7fff001feda5 = t249;
    *(uint8_t*)0x7fff001feda4 = t250;
    *(uint8_t*)0x7fff001feda3 = t251;
    *(uint8_t*)0x7fff001feda2 = t252;
    *(uint8_t*)0x7fff001feda1 = t253;
    *(uint64_t*)0x7fff001feda0 = v3670;

    // 0x1427fc591: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t254;
    *(uint8_t*)0x7fff001fedfe = t255;
    *(uint8_t*)0x7fff001fedfd = t256;
    *(uint8_t*)0x7fff001fedfc = t257;
    *(uint8_t*)0x7fff001fedfb = t258;
    *(uint8_t*)0x7fff001fedfa = t259;
    *(uint8_t*)0x7fff001fedf9 = t260;
    *(uint64_t*)0x7fff001fedf8 = v3770;

    // 0x1427fc5e1: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3951;

    // 0x1427fc5ff: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3991;

    // 0x1427fc606: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4009;

    // 0x1427fc613: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4024;

    // 0x1427fc61e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4042;

    // 0x1427fc62f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4069;

    // 0x1427fc63d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4089;

    // 0x1427fc6c2: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t261;
    *(uint8_t*)0x7fff001fed1e = t262;
    *(uint8_t*)0x7fff001fed1d = t263;
    *(uint8_t*)0x7fff001fed1c = t264;
    *(uint8_t*)0x7fff001fed1b = t265;
    *(uint8_t*)0x7fff001fed1a = t266;
    *(uint8_t*)0x7fff001fed19 = t267;
    *(uint64_t*)0x7fff001fed18 = v4204;

    // 0x1427fc6d2: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t268;
    *(uint8_t*)0x7fff001fed26 = t269;
    *(uint8_t*)0x7fff001fed25 = t270;
    *(uint8_t*)0x7fff001fed24 = t271;
    *(uint8_t*)0x7fff001fed23 = t272;
    *(uint8_t*)0x7fff001fed22 = t273;
    *(uint8_t*)0x7fff001fed21 = t274;
    *(uint64_t*)0x7fff001fed20 = v4219;

    // 0x1427fc707: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xb89340ff0754a1d5;

    // 0x1427fc70a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1427fc716: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t275;
    *(uint8_t*)0x7fff001fed2e = t276;
    *(uint8_t*)0x7fff001fed2d = t277;
    *(uint8_t*)0x7fff001fed2c = t278;
    *(uint8_t*)0x7fff001fed2b = t279;
    *(uint8_t*)0x7fff001fed2a = t280;
    *(uint8_t*)0x7fff001fed29 = t281;
    *(uint64_t*)0x7fff001fed28 = v4281;

    // 0x1427fc720: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4152;

    // 0x1427fc73a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4349;

    // 0x1427fc774: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4394;

    // 0x1427fc799: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb0;
    *(uint8_t*)0x7fff001fed3e = 0x62;
    *(uint8_t*)0x7fff001fed3d = 0x54;
    *(uint8_t*)0x7fff001fed3c = 0xd3;
    *(uint8_t*)0x7fff001fed3b = 0xe;
    *(uint8_t*)0x7fff001fed3a = 0xf;
    *(uint8_t*)0x7fff001fed39 = 0x30;
    *(uint64_t*)0x7fff001fed38 = v4437;

    // 0x1427fc7ae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfed35b43d0fad8f9;

    // 0x1427fc7b1: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x86;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0xb1;
    *(uint8_t*)0x7fff001fedbc = 0xde;
    *(uint8_t*)0x7fff001fedbb = 0x8d;
    *(uint8_t*)0x7fff001fedba = 0x54;
    *(uint8_t*)0x7fff001fedb9 = 0xfe;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x1427fc7b5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1427fc7ec: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x62;
    *(uint8_t*)0x7fff001fed36 = 0xb0;
    *(uint8_t*)0x7fff001fed35 = 0x22;
    *(uint8_t*)0x7fff001fed34 = 0xd6;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0xe9;
    *(uint8_t*)0x7fff001fed31 = 0xd0;
    *(uint64_t*)0x7fff001fed30 = v4548;

    // 0x1427fc809: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4567;

    // 0x1427fc8cc: cmp r10, r11
    *(bytes<0>*)<sym> = v4633;

    // 0x1427fc8d2: cmp rcx, r11
    *(bytes<0>*)<sym> = v4777;

    // 0x1427fc8eb: cmp r9, rdi
    *(bytes<0>*)<sym> = v4795;

    // 0x1427fc8f4: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427fc937: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x8c;
    *(uint8_t*)0x7fff001fed4e = 0x6;
    *(uint8_t*)0x7fff001fed4d = 0x26;
    *(uint8_t*)0x7fff001fed4c = 0xd6;
    *(uint8_t*)0x7fff001fed4b = 0x46;
    *(uint8_t*)0x7fff001fed4a = 0x2b;
    *(uint8_t*)0x7fff001fed49 = 0xe5;
    *(uint64_t*)0x7fff001fed48 = v4986;

    // 0x1427fc9f6: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v5011;

    // 0x1427fca6d: cmp r9, rax
    *(bytes<0>*)<sym> = t289;

    // 0x1427fca70: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v4802;

    // 0x1427fca7a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xa0;
    *(uint8_t*)0x7fff001fedb6 = 0xe;
    *(uint8_t*)0x7fff001fedb5 = 0xc;
    *(uint8_t*)0x7fff001fedb4 = 0xbc;
    *(uint8_t*)0x7fff001fedb3 = 0x5f;
    *(uint8_t*)0x7fff001fedb2 = 0x22;
    *(uint8_t*)0x7fff001fedb1 = 0x38;
    *(uint64_t*)0x7fff001fedb0 = v5368;

    // 0x1427fca82: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v5381;

    // 0x1427fca8d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t297;
    *(uint8_t*)0x7fff001fee1e = t298;
    *(uint8_t*)0x7fff001fee1d = t299;
    *(uint8_t*)0x7fff001fee1c = t300;
    *(uint8_t*)0x7fff001fee1b = t301;
    *(uint8_t*)0x7fff001fee1a = t302;
    *(uint8_t*)0x7fff001fee19 = t303;
    *(uint64_t*)0x7fff001fee18 = v5394;

    // 0x1427fca98: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t304;
    *(uint8_t*)0x7fff001fedc6 = t305;
    *(uint8_t*)0x7fff001fedc5 = t306;
    *(uint8_t*)0x7fff001fedc4 = t307;
    *(uint8_t*)0x7fff001fedc3 = t308;
    *(uint8_t*)0x7fff001fedc2 = t309;
    *(uint8_t*)0x7fff001fedc1 = t310;
    *(uint64_t*)0x7fff001fedc0 = v5407;

    // 0x1427fcaa3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t311;
    *(uint8_t*)0x7fff001fed66 = t312;
    *(uint8_t*)0x7fff001fed65 = t313;
    *(uint8_t*)0x7fff001fed64 = t314;
    *(uint8_t*)0x7fff001fed63 = t315;
    *(uint8_t*)0x7fff001fed62 = t316;
    *(uint8_t*)0x7fff001fed61 = t317;
    *(uint64_t*)0x7fff001fed60 = v5420;

    // 0x1427fcab1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t318;
    *(uint8_t*)0x7fff001fed5e = t319;
    *(uint8_t*)0x7fff001fed5d = t320;
    *(uint8_t*)0x7fff001fed5c = t321;
    *(uint8_t*)0x7fff001fed5b = t322;
    *(uint8_t*)0x7fff001fed5a = t323;
    *(uint8_t*)0x7fff001fed59 = t324;
    *(uint64_t*)0x7fff001fed58 = v5433;

    // 0x1427fcadd: and eax, edx
    *(bytes<0>*)<sym> = t325;

    // 0x1427fcae2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t326;
    *(uint8_t*)0x7fff001fede6 = t327;
    *(uint8_t*)0x7fff001fede5 = t328;
    *(uint8_t*)0x7fff001fede4 = t329;
    *(uint8_t*)0x7fff001fede3 = t330;
    *(uint8_t*)0x7fff001fede2 = t331;
    *(uint8_t*)0x7fff001fede1 = t332;
    *(uint64_t*)0x7fff001fede0 = v5461;

    // 0x1427fcc43: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t333;
    *(uint8_t*)0x7fff001fedee = t334;
    *(uint8_t*)0x7fff001feded = t335;
    *(uint8_t*)0x7fff001fedec = t336;
    *(uint8_t*)0x7fff001fedeb = t337;
    *(uint8_t*)0x7fff001fedea = t338;
    *(uint8_t*)0x7fff001fede9 = t339;
    *(uint64_t*)0x7fff001fede8 = v5899;

    // 0x1427fcc69: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v5962;

    // 0x1427fccaf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint8_t*)0x7fff001fee03 = t344;
    *(uint8_t*)0x7fff001fee02 = t345;
    *(uint8_t*)0x7fff001fee01 = t346;
    *(uint64_t*)0x7fff001fee00 = v6037;

    // 0x1427fccbe: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t347;
    *(uint8_t*)0x7fff001fedfe = t348;
    *(uint8_t*)0x7fff001fedfd = t349;
    *(uint8_t*)0x7fff001fedfc = t350;
    *(uint8_t*)0x7fff001fedfb = t351;
    *(uint8_t*)0x7fff001fedfa = t352;
    *(uint8_t*)0x7fff001fedf9 = t353;
    *(uint64_t*)0x7fff001fedf8 = v6056;

    // 0x1427fcd05: cmp rdi, r15
    *(bytes<0>*)<sym> = 0xffffffffe30db6be;

    // 0x1427fcd16: cmp r14, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427fcd20: cmp edx, 0x5dd345f1
    *(bytes<0>*)<sym> = 0xe7924a1;

    // 0x1427fcd3a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6238;

    // 0x1427fcd61: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v6297;

    // 0x1427fcdca: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v6387;

    // 0x1427fcdf9: or r8d, r15d
    *(bytes<0>*)<sym> = t354;

    // 0x1427fcdfc: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6438;

    // 0x1427fcdff: adc r9d, r15d
    *(bytes<0>*)<sym> = t355;

    // 0x1427fce05: cmp rdi, rcx
    *(bytes<0>*)<sym> = v6438;

    // 0x1427fce08: sbb r9d, r8d
    *(bytes<0>*)<sym> = t356;

    // 0x1427fce23: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v6514;

    // 0x1427fce3c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v6555;

    // 0x1427fcf16: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t364;
    *(uint8_t*)0x7fff001fee46 = t365;
    *(uint8_t*)0x7fff001fee45 = t366;
    *(uint8_t*)0x7fff001fee44 = t367;
    *(uint8_t*)0x7fff001fee43 = t368;
    *(uint8_t*)0x7fff001fee42 = t369;
    *(uint8_t*)0x7fff001fee41 = t370;
    *(uint64_t*)0x7fff001fee40 = v6788;

    // 0x1427fcf1e: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v6801;

    // 0x1427fcf27: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
    *(uint64_t*)0x7fff001fee70 = v6814;

    // 0x1427fcf30: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6827;

    // 0x1427fcf35: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
    *(uint64_t*)0x7fff001fee90 = v6357;

    // 0x1427fcf3a: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
    *(uint64_t*)0x7fff001feec8 = v6377;

    // 0x1427fcf46: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6862;

    // 0x1427fcf52: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v6875;

    // 0x1427fcf5a: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x8c;
    *(uint8_t*)0x7fff001fef36 = 0x6;
    *(uint8_t*)0x7fff001fef35 = 0x26;
    *(uint8_t*)0x7fff001fef34 = 0xd6;
    *(uint8_t*)0x7fff001fef33 = 0x46;
    *(uint8_t*)0x7fff001fef32 = 0x2b;
    *(uint8_t*)0x7fff001fef31 = 0xe5;
    *(uint64_t*)0x7fff001fef30 = v6643;

    // 0x1427fcf62: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v6668;

    // 0x1427fcf6a: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t406;
    *(uint8_t*)0x7fff001fef46 = t407;
    *(uint8_t*)0x7fff001fef45 = t408;
    *(uint8_t*)0x7fff001fef44 = t409;
    *(uint8_t*)0x7fff001fef43 = t410;
    *(uint8_t*)0x7fff001fef42 = t411;
    *(uint8_t*)0x7fff001fef41 = t412;
    *(uint64_t*)0x7fff001fef40 = v6691;

    // 0x1427fcf79: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
    *(uint64_t*)0x7fff001fef60 = v6921;

    // 0x1427fcf88: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t420;
    *(uint8_t*)0x7fff001fef9e = t421;
    *(uint8_t*)0x7fff001fef9d = t422;
    *(uint8_t*)0x7fff001fef9c = t423;
    *(uint8_t*)0x7fff001fef9b = t424;
    *(uint8_t*)0x7fff001fef9a = t425;
    *(uint8_t*)0x7fff001fef99 = t426;
    *(uint64_t*)0x7fff001fef98 = v6934;

    // 0x1427fcfab: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t427;
    *(uint8_t*)0x7fff001fefb6 = t428;
    *(uint8_t*)0x7fff001fefb5 = t429;
    *(uint8_t*)0x7fff001fefb4 = t430;
    *(uint8_t*)0x7fff001fefb3 = t431;
    *(uint8_t*)0x7fff001fefb2 = t432;
    *(uint8_t*)0x7fff001fefb1 = t433;
    *(uint64_t*)0x7fff001fefb0 = v6978;

    // 0x1427fcfd9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4d;
    *(uint8_t*)0x7fff001fefde = 0x9e;
    *(uint8_t*)0x7fff001fefdd = 0xfc;
    *(uint8_t*)0x7fff001fefdc = 0xd;
    *(uint8_t*)0x7fff001fefdb = 0xda;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v7015;

    // 0x1403f8596: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1403f859b;

    // 0x1403f85a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1403f85a7;

    // 0x8c0626d6462bfd6a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = 0x30;
```
