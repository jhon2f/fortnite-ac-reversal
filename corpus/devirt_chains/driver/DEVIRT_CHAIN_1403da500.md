# Devirtualized pseudocode — chain driver_1403da500

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da500` |
| seed | `0xab42215a031b6841` |
| insns_emulated | `972` |
| expected_insns | `840` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 858 |
| raw mem_writes | 1266 |
| stmts after lifting | 2124 |
| constant-only writes before fold | 1273 |
| constant-only writes after fold  | 1273 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 641 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4063 ^ v4061)
    t2 = (v4065 * v4061)
    t3 = (v4076 >> 0x3c)
    t4 = (v4085 >> 0x20)
    t5 = (v4087 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
    t6 = (v4103 ^ v4101)
    t7 = (v4105 * v4101)
    t8 = (v4116 >> 0x3c)
    t9 = (v4125 >> 0x20)
   t10 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t11 = (v4094 ^ v4072)
   t12 = (v4141 * v4061)
   t13 = (v4134 ^ v4112)
   t14 = (v4152 * v4101)
   t15 = (v4159 ^ v4148)
   t16 = (v4170 ^ v4163)
   t17 = (v4181 ^ v4179)
   t18 = (v4183 * v4179)
   t19 = (v4194 >> 0x3c)
   t20 = (v4203 >> 0x20)
   t21 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
   t22 = (v4212 ^ v4190)
   t23 = (v4219 * v4179)
   t24 = (v4226 ^ v4148)
   t25 = (v4237 ^ v4230)
   t26 = (v4248 ^ v4246)
   t27 = (v4263 * v4246)
   t28 = (v4274 >> 0x3c)
   t29 = (v4283 >> 0x20)
   t30 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
   t31 = (v4239 | v4172)
   t32 = (v4292 ^ v4270)
   t33 = (v4306 * v4246)
   t34 = (v4313 ^ v4148)
   t35 = (v4324 ^ v4317)
   t36 = (v4326 | v4299)
   t37 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4386)
   t39 = (v4409 ^ v4407)
   t40 = (v4411 * v4407)
   t41 = (v4422 >> 0x3c)
   t42 = (v4431 >> 0x20)
   t43 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t44 = (v4440 ^ v4418)
   t45 = (v4447 * v4407)
   t46 = (v4454 ^ v4148)
   t47 = (v4484 - v4476)
   t48 = (v4494 + v4486)
   t49 = (v4496 * v4394)
   t50 = (v4544 + v4476)
   t51 = (v4786 - v4548)
   t52 = (v4896 - v4548)
   t53 = (v4898 - v4809)
   t54 = (v4925 + v4917)
   t55 = (v5155 + v4548)
   t56 = (v5165 - v5157)
   t57 = (v5392 - v4548)
   t58 = (v5394 - v4809)
   t59 = (v5410 - v5188)
   t60 = (v5426 + v5418)
   t61 = (v5157 + v3873)
   t62 = (v5436 + v5188)
   t63 = (v5452 + v5444)
   t64 = (v5514 * v5516)
   t65 = (v5522 | v5524)
   t66 = (v5535 | v5526)
   t67 = (v5549 * v5516)
   t68 = (v5570 * v5568)
   t69 = (v5572 + v5518)
   t70 = (v5564 * v5512)
   t71 = (v5588 * v5516)
   t72 = (v5590 * v5568)
   t73 = (v5592 + v5600)
   t74 = (v5602 + v5584)
   t75 = (v5596 + v5584)
   t76 = (v5576 + v5628)
   t77 = (v5618 - v5628)
   t78 = (v5684 * v5686)
   t79 = (v5692 * v5686)
   t80 = (v5705 * v5703)
   t81 = (v5707 + v5688)
   t82 = (v5699 * v5682)
   t83 = (v5723 * v5686)
   t84 = (v5686 * v5703)
   t85 = (v5725 + v5719)
   t86 = (v5729 + v5719)
   t87 = (v5711 + v5749)
   t88 = (v5741 - v5749)
   t89 = (v5778 | v5771)
   t90 = -(v5789)
   t91 = (v5810 + v5753)
   t92 = (v5833 * v5780)
   t93 = (v5839 + v5835)
   t94 = (v5841 * v2794)
   t95 = (v5799 + v5789)
   t96 = (v5861 * v5780)
   t97 = (v5867 + v5863)
   t98 = (v5869 * v5600)
   t99 = (v5983 * v5977)
  t100 = (v6002 - v5985)
  t101 = -(zext<?>(v6037))
  t102 = (v5944 - v5985)
  t103 = -(zext<?>(v6086))
  t104 = (v6084 - v6057)
  t105 = (v6092 - (v6055 + zext<?>(v6102)))
  t106 = (v6126 + v5985)
  t107 = (v6134 + zext<?>(v6157))
  t108 = (v6155 + v6061)
  t109 = ((v6163 + v6055) + zext<?>(v6184))
  t110 = (v6182 + v6120)
  t111 = ((v6190 + v6116) + zext<?>(v6211))
  t112 = (v6249 * v6251)
  t113 = (v6257 * v6251)
  t114 = (v6265 * v6263)
  t115 = (v6269 + v6253)
  t116 = (v6314 * v6251)
  t117 = (v6267 * v6247)
  t118 = (v6368 + v6316)
  t119 = (v6408 + v6424)
  t120 = (v6251 * v6263)
  t121 = (v6431 + v6404)
  t122 = (v6439 + v6404)
  t123 = (v6273 + v6459)
  t124 = (v6451 - v6459)
  t125 = (v6544 - v6536)
  t126 = (v6554 + v6546)
  t127 = (v6556 * v6564)
  t128 = (v6572 - v6566)
  t129 = (v6596 - v6566)
  t130 = (v6604 - v6590)
  t131 = (v6622 + v6620)
  t132 = (v6640 - v6566)
  t133 = (v6648 - v6590)
  t134 = (v6674 + v6672)
  t135 = (v6684 + v6566)
  t136 = (v6692 + v6590)
  t137 = (v6720 + v6712)
  t138 = (v6779 * v6564)
  t139 = (v6769 - v6787)
  t140 = (v6799 + v6791)
  t141 = (v6791 - v6809)
  t142 = (v6761 + v6813)
  t143 = (v6841 + v6833)
  t144 = (v6833 - v6851)
  t145 = (v6863 + v6855)
  t146 = (v6885 + v6787)
  t147 = (v6893 + v6809)
  t148 = (v6909 + v6851)
  t149 = (v6933 + v6925)
  t150 = (v6935 + v5468)
  t151 = zext<?>(v7033)
  t152 = (v7036 * v7118)
  t153 = (v7124 >> 0x20)
  t154 = (v7133 >> 0x3c)
  t155 = (v7126 >> (zext<64>(extract<7:0>(v7135)) & 0x3f))
  t156 = (v7142 ^ v7120)
  t157 = (v7149 * v7118)
  t158 = (v7156 ^ v7114)
  t159 = (v7167 * v7160)
  t160 = (v7173 ^ v7169)
  t161 = concat(extract<63:8>(v7175), 0x0)
  t162 = concat(extract<63:8>(v7175), 0x8)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3886)
  t248 = extract<55:48>(v3886)
  t249 = extract<47:40>(v3886)
  t250 = extract<39:32>(v3886)
  t251 = extract<31:24>(v3886)
  t252 = extract<23:16>(v3886)
  t253 = extract<15:8>(v3886)
  t254 = extract<63:56>(v3903)
  t255 = extract<55:48>(v3903)
  t256 = extract<47:40>(v3903)
  t257 = extract<39:32>(v3903)
  t258 = extract<31:24>(v3903)
  t259 = extract<23:16>(v3903)
  t260 = extract<15:8>(v3903)
  t261 = extract<63:56>(v3916)
  t262 = extract<55:48>(v3916)
  t263 = extract<47:40>(v3916)
  t264 = extract<39:32>(v3916)
  t265 = extract<31:24>(v3916)
  t266 = extract<23:16>(v3916)
  t267 = extract<15:8>(v3916)
  t268 = extract<63:56>(v3955)
  t269 = extract<55:48>(v3955)
  t270 = extract<47:40>(v3955)
  t271 = extract<39:32>(v3955)
  t272 = extract<31:24>(v3955)
  t273 = extract<23:16>(v3955)
  t274 = extract<15:8>(v3955)
  t275 = extract<63:56>(v3901)
  t276 = extract<55:48>(v3901)
  t277 = extract<47:40>(v3901)
  t278 = extract<39:32>(v3901)
  t279 = extract<31:24>(v3901)
  t280 = extract<23:16>(v3901)
  t281 = extract<15:8>(v3901)
  t282 = (extract<31:0>(v4384) & 0x1)
  t283 = extract<63:56>(v4387)
  t284 = extract<55:48>(v4387)
  t285 = extract<47:40>(v4387)
  t286 = extract<39:32>(v4387)
  t287 = extract<31:24>(v4386)
  t288 = extract<23:16>(v4386)
  t289 = extract<15:8>(v4386)
  t290 = extract<63:56>(v4458)
  t291 = extract<55:48>(v4458)
  t292 = extract<47:40>(v4458)
  t293 = extract<39:32>(v4458)
  t294 = extract<31:24>(v4458)
  t295 = extract<23:16>(v4458)
  t296 = extract<15:8>(v4458)
  t297 = extract<63:56>(v4548)
  t298 = extract<55:48>(v4548)
  t299 = extract<47:40>(v4548)
  t300 = extract<39:32>(v4548)
  t301 = extract<31:24>(v4548)
  t302 = extract<23:16>(v4548)
  t303 = extract<15:8>(v4548)
  t304 = extract<63:56>(v5468)
  t305 = extract<55:48>(v5468)
  t306 = extract<47:40>(v5468)
  t307 = extract<39:32>(v5468)
  t308 = extract<31:24>(v5468)
  t309 = extract<23:16>(v5468)
  t310 = extract<15:8>(v5468)
  t311 = extract<63:56>(v5542)
  t312 = extract<55:48>(v5542)
  t313 = extract<47:40>(v5542)
  t314 = extract<39:32>(v5542)
  t315 = extract<31:24>(v5542)
  t316 = extract<23:16>(v5542)
  t317 = extract<15:8>(v5542)
  t318 = extract<63:56>(v5663)
  t319 = extract<55:48>(v5663)
  t320 = extract<47:40>(v5663)
  t321 = extract<39:32>(v5663)
  t322 = extract<31:24>(v5663)
  t323 = extract<23:16>(v5663)
  t324 = extract<15:8>(v5663)
  t325 = extract<63:56>(v5814)
  t326 = extract<55:48>(v5814)
  t327 = extract<47:40>(v5814)
  t328 = extract<39:32>(v5814)
  t329 = extract<31:24>(v5814)
  t330 = extract<23:16>(v5814)
  t331 = extract<15:8>(v5814)
  t332 = extract<63:56>(v5960)
  t333 = extract<55:48>(v5960)
  t334 = extract<47:40>(v5960)
  t335 = extract<39:32>(v5960)
  t336 = extract<31:24>(v5960)
  t337 = extract<23:16>(v5960)
  t338 = extract<15:8>(v5960)
  t339 = extract<63:56>(v6020)
  t340 = extract<55:48>(v6020)
  t341 = extract<47:40>(v6020)
  t342 = extract<39:32>(v6020)
  t343 = extract<31:24>(v6020)
  t344 = extract<23:16>(v6020)
  t345 = extract<15:8>(v6020)
  t346 = extract<63:56>(v6142)
  t347 = extract<55:48>(v6142)
  t348 = extract<47:40>(v6142)
  t349 = extract<39:32>(v6142)
  t350 = extract<31:24>(v6142)
  t351 = extract<23:16>(v6142)
  t352 = extract<15:8>(v6142)
  t353 = extract<63:56>(v5849)
  t354 = extract<55:48>(v5849)
  t355 = extract<47:40>(v5849)
  t356 = extract<39:32>(v5849)
  t357 = extract<31:24>(v5849)
  t358 = extract<23:16>(v5849)
  t359 = extract<15:8>(v5849)
  t360 = extract<63:56>(v5853)
  t361 = extract<55:48>(v5853)
  t362 = extract<47:40>(v5853)
  t363 = extract<39:32>(v5853)
  t364 = extract<31:24>(v5853)
  t365 = extract<23:16>(v5853)
  t366 = extract<15:8>(v5853)
  t367 = extract<63:56>(v5877)
  t368 = extract<55:48>(v5877)
  t369 = extract<47:40>(v5877)
  t370 = extract<39:32>(v5877)
  t371 = extract<31:24>(v5877)
  t372 = extract<23:16>(v5877)
  t373 = extract<15:8>(v5877)
  t374 = extract<63:56>(v6209)
  t375 = extract<55:48>(v6209)
  t376 = extract<47:40>(v6209)
  t377 = extract<39:32>(v6209)
  t378 = extract<31:24>(v6209)
  t379 = extract<23:16>(v6209)
  t380 = extract<15:8>(v6209)
  t381 = extract<63:56>(v6217)
  t382 = extract<55:48>(v6217)
  t383 = extract<47:40>(v6217)
  t384 = extract<39:32>(v6217)
  t385 = extract<31:24>(v6217)
  t386 = extract<23:16>(v6217)
  t387 = extract<15:8>(v6217)
  t388 = extract<63:56>(v6485)
  t389 = extract<55:48>(v6485)
  t390 = extract<47:40>(v6485)
  t391 = extract<39:32>(v6485)
  t392 = extract<31:24>(v6485)
  t393 = extract<23:16>(v6485)
  t394 = extract<15:8>(v6485)
  t395 = extract<63:56>(v6730)
  t396 = extract<55:48>(v6730)
  t397 = extract<47:40>(v6730)
  t398 = extract<39:32>(v6730)
  t399 = extract<31:24>(v6730)
  t400 = extract<23:16>(v6730)
  t401 = extract<15:8>(v6730)
  t402 = concat(v6394, v6395, v6396, v6397, v6398, v6399, v6400, v6401, v6237, v6238, v6239, v6240, v6241, v6242, v6243, v6244)
  t403 = extract<63:56>(v6991)
  t404 = extract<55:48>(v6991)
  t405 = extract<47:40>(v6991)
  t406 = extract<39:32>(v6991)
  t407 = extract<31:24>(v6991)
  t408 = extract<23:16>(v6991)
  t409 = extract<15:8>(v6991)
  t410 = extract<63:56>(v6999)
  t411 = extract<55:48>(v6999)
  t412 = extract<47:40>(v6999)
  t413 = extract<39:32>(v6999)
  t414 = extract<31:24>(v6999)
  t415 = extract<23:16>(v6999)
  t416 = extract<15:8>(v6999)
  t417 = extract<63:56>(v7031)
  t418 = extract<55:48>(v7031)
  t419 = extract<47:40>(v7031)
  t420 = extract<39:32>(v7031)
  t421 = extract<31:24>(v7031)
  t422 = extract<23:16>(v7031)
  t423 = extract<15:8>(v7031)
  t424 = extract<63:56>(v7029)
  t425 = extract<55:48>(v7029)
  t426 = extract<47:40>(v7029)
  t427 = extract<39:32>(v7029)
  t428 = extract<31:24>(v7029)
  t429 = extract<23:16>(v7029)
  t430 = extract<15:8>(v7029)
  t431 = (v7175 - 0x40)
  t432 = (v7175 - 0x320)
  t433 = extract<63:56>(v7175)
  t434 = extract<55:48>(v7175)
  t435 = extract<47:40>(v7175)
  t436 = extract<39:32>(v7175)
  t437 = extract<31:24>(v7175)
  t438 = extract<23:16>(v7175)
  t439 = extract<15:8>(v7175)
  t440 = extract<63:56>(v7182)
  t441 = extract<55:48>(v7182)
  t442 = extract<47:40>(v7182)
  t443 = extract<39:32>(v7182)
  t444 = extract<31:24>(v7182)
  t445 = extract<23:16>(v7182)
  t446 = extract<15:8>(v7182)
  t447 = extract<63:56>(v7203)
  t448 = extract<55:48>(v7203)
  t449 = extract<47:40>(v7203)
  t450 = extract<39:32>(v7203)
  t451 = extract<31:24>(v7203)
  t452 = extract<23:16>(v7203)
  t453 = extract<15:8>(v7203)
  t454 = extract<63:56>(v7114)
  t455 = extract<55:48>(v7114)
  t456 = extract<47:40>(v7114)
  t457 = extract<39:32>(v7114)
  t458 = extract<31:24>(v7114)
  t459 = extract<23:16>(v7114)
  t460 = extract<15:8>(v7114)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223b359: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142487ab5: mov rbp, rsp
    rbp = v2770;

    // 0x142487abf: mov r13, r12
    r13 = v2673;

    // 0x142487ac2: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142487aca: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142487b0e: imul rsi, rax
    rsi = v2845;

    // 0x142487b25: mov r9, rdi
    r9 = v2874;

    // 0x142487b48: imul rcx, rdi
    rcx = v2905;

    // 0x142487b7b: imul rdx, rbx
    rdx = v2964;

    // 0x142487bac: mov r8, rdx
    r8 = v3013;

    // 0x142487beb: mov rdx, rcx
    rdx = v3074;

    // 0x142487bf2: imul rdx, rax
    rdx = v3093;

    // 0x142487bf6: imul rdi, rax
    rdi = v3053;

    // 0x142487c0a: mov rax, r8
    rax = v3037;

    // 0x142487c49: mov rcx, r10
    rcx = v3156;

    // 0x142487c4f: mov r8, r14
    r8 = v3177;

    // 0x142487c52: sbb r8, rdx
    r8 = v3206;

    // 0x142487c5d: imul rcx, r9
    rcx = v3198;

    // 0x142487c8c: adc rdx, r8
    rdx = v3290;

    // 0x142487ca0: mov r8, r15
    r8 = v2794;

    // 0x142487ceb: mov r8, qword ptr [r13 + 0xc0]
    r8 = v2390;

    // 0x142487d0d: mov r13, qword ptr [r13 + 0xf0]
    r13 = v2406;

    // 0x142487d1e: mov r10, r13
    r10 = v3453;

    // 0x142487d21: xor r10, r8
    r10 = v3455;

    // 0x142487d28: mov rcx, r10
    rcx = v3466;

    // 0x142487d2f: mov r15, r10
    r15 = v3466;

    // 0x142487d43: mov r14, r13
    r14 = v3453;

    // 0x142487d46: xor r14, r11
    r14 = v3495;

    // 0x142487d4d: mov rcx, r14
    rcx = v3506;

    // 0x142487d54: mov r9, r14
    r9 = v3506;

    // 0x142487d76: mov r10, r13
    r10 = v3453;

    // 0x142487d79: xor r10, r8
    r10 = v3557;

    // 0x142487d80: mov rcx, r10
    rcx = v3568;

    // 0x142487d87: mov r14, r10
    r14 = v3568;

    // 0x142487d9f: imul rax, rbx
    rax = v3356;

    // 0x142487da7: imul r12, rbx
    r12 = v3383;

    // 0x142487df0: mov r14, r13
    r14 = v3453;

    // 0x142487df3: xor r14, r10
    r14 = v3713;

    // 0x142487dfa: mov rcx, r14
    rcx = v3735;

    // 0x142487e01: mov r15, r14
    r15 = v3735;

    // 0x142487e4d: xor r13, rdi
    r13 = v3833;

    // 0x142487e54: mov rcx, r13
    rcx = v3842;

    // 0x142487e5b: mov r15, r13
    r15 = v3842;

    // 0x142487e65: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x142487e69: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x142487e73: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x142487e7f: mov rax, qword ptr [rbx + 0x88]
    rax = v2058;

    // 0x142487e86: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x142487e94: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x142487ebe: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x142487f0a: mov rbx, rcx
    rbx = v4041;

    // 0x142487f1e: mov r9, rax
    r9 = v3901;

    // 0x142487f21: xor r9, rdi
    r9 = t1;

    // 0x142487f24: imul r9, rdi
    r9 = t2;

    // 0x142487f28: mov rcx, r9
    rcx = v4072;

    // 0x142487f2b: shr rcx, 0x3c
    rcx = t3;

    // 0x142487f2f: mov rsi, r9
    rsi = v4072;

    // 0x142487f32: shr rsi, 0x20
    rsi = t4;

    // 0x142487f36: shr rsi, cl
    rsi = t5;

    // 0x142487f43: mov r11, rax
    r11 = v3901;

    // 0x142487f46: xor r11, r10
    r11 = t6;

    // 0x142487f49: imul r11, r10
    r11 = t7;

    // 0x142487f4d: mov rcx, r11
    rcx = v4112;

    // 0x142487f50: shr rcx, 0x3c
    rcx = t8;

    // 0x142487f54: mov r15, r11
    r15 = v4112;

    // 0x142487f57: shr r15, 0x20
    r15 = t9;

    // 0x142487f5b: shr r15, cl
    r15 = t10;

    // 0x142487f5e: xor rsi, r9
    rsi = t11;

    // 0x142487f61: imul rsi, rdi
    rsi = t12;

    // 0x142487f65: xor r15, r11
    r15 = t13;

    // 0x142487f68: imul r15, r10
    r15 = t14;

    // 0x142487f6c: xor r15, rsi
    r15 = t15;

    // 0x142487f79: xor rdi, r15
    rdi = t16;

    // 0x142487f86: mov r10, rax
    r10 = v3901;

    // 0x142487f89: xor r10, r9
    r10 = t17;

    // 0x142487f8c: imul r10, r9
    r10 = t18;

    // 0x142487f90: mov rcx, r10
    rcx = v4190;

    // 0x142487f93: shr rcx, 0x3c
    rcx = t19;

    // 0x142487f97: mov r11, r10
    r11 = v4190;

    // 0x142487f9a: shr r11, 0x20
    r11 = t20;

    // 0x142487f9e: shr r11, cl
    r11 = t21;

    // 0x142487fa1: xor r11, r10
    r11 = t22;

    // 0x142487fa4: imul r11, r9
    r11 = t23;

    // 0x142487fa8: xor r11, rsi
    r11 = t24;

    // 0x142487fb5: xor r9, r11
    r9 = t25;

    // 0x142487fc2: mov r11, rax
    r11 = v3901;

    // 0x142487fc5: mov r13, rax
    r13 = v3901;

    // 0x142487fcc: xor r11, r10
    r11 = t26;

    // 0x142487fcf: imul r11, r10
    r11 = t27;

    // 0x142487fd3: mov rcx, r11
    rcx = v4270;

    // 0x142487fd6: shr rcx, 0x3c
    rcx = t28;

    // 0x142487fda: mov r15, r11
    r15 = v4270;

    // 0x142487fdd: shr r15, 0x20
    r15 = t29;

    // 0x142487fe1: shr r15, cl
    r15 = t30;

    // 0x142487fe4: or r9, rdi
    r9 = t31;

    // 0x142487fe7: xor r15, r11
    r15 = t32;

    // 0x142487fea: imul r15, r10
    r15 = t33;

    // 0x142487fee: xor r15, rsi
    r15 = t34;

    // 0x142487ffb: xor rcx, r15
    rcx = t35;

    // 0x142488002: mov r12, qword ptr [rbp - 0x68]
    r12 = v2796;

    // 0x142488009: mov r10, qword ptr [rbp - 8]
    r10 = v2824;

    // 0x14248801e: sub rdi, r8
    rdi = v4361;

    // 0x142488021: imul rdi, rax
    rdi = v4363;

    // 0x142488025: or rcx, r9
    rcx = t36;

    // 0x14248802d: sete al
    rax = t37;

    // 0x142488030: and eax, r10d
    rax = t38;

    // 0x142488033: mov r11, rax
    r11 = v4387;

    // 0x142488044: mov r9, r13
    r9 = v4250;

    // 0x142488047: xor r9, rax
    r9 = t39;

    // 0x14248804a: imul r9, rax
    r9 = t40;

    // 0x14248804e: mov rcx, r9
    rcx = v4418;

    // 0x142488051: shr rcx, 0x3c
    rcx = t41;

    // 0x142488055: mov r10, r9
    r10 = v4418;

    // 0x142488058: shr r10, 0x20
    r10 = t42;

    // 0x14248805c: shr r10, cl
    r10 = t43;

    // 0x14248805f: xor r10, r9
    r10 = t44;

    // 0x142488062: imul r10, rax
    r10 = t45;

    // 0x142488066: xor r10, rsi
    r10 = t46;

    // 0x142488070: add rdi, r8
    rdi = v4371;

    // 0x142488073: mov rax, r10
    rax = v4458;

    // 0x142488076: sub rax, rdi
    rax = t47;

    // 0x142488083: add r9, rax
    r9 = t48;

    // 0x142488090: mov r8, rdx
    r8 = v3899;

    // 0x14248809a: mov rcx, r8
    rcx = v4515;

    // 0x1424880a1: mov rsi, r8
    rsi = v4515;

    // 0x1424880ab: imul r9, r11
    r9 = t49;

    // 0x1424880af: add r9, rdi
    r9 = t50;

    // 0x1424880c3: mov r8, rdx
    r8 = v3899;

    // 0x1424880cd: mov rcx, r8
    rcx = v4578;

    // 0x1424880d4: mov rax, r8
    rax = v4578;

    // 0x1424880f2: mov r8, rdx
    r8 = v3899;

    // 0x1424880fc: mov rcx, r8
    rcx = v4636;

    // 0x142488103: mov r10, r8
    r10 = v4636;

    // 0x14248813e: mov r8, rdx
    r8 = v3899;

    // 0x142488148: mov rcx, r8
    rcx = v4719;

    // 0x14248814f: mov r10, r8
    r10 = v4719;

    // 0x142488170: mov r13, qword ptr [rbp - 0x80]
    r13 = v2876;

    // 0x142488184: sub r8, r9
    r8 = t51;

    // 0x14248818f: imul r8, rdi
    r8 = v4788;

    // 0x1424881ae: mov rcx, rdx
    rcx = v4838;

    // 0x1424881b5: mov rdi, rdx
    rdi = v4838;

    // 0x1424881d0: mov rax, rdi
    rax = v4878;

    // 0x1424881d3: sub rax, r9
    rax = t52;

    // 0x1424881dd: sub rax, r8
    rax = t53;

    // 0x1424881ea: add rdi, rax
    rdi = t54;

    // 0x1424881f7: mov r14, qword ptr [rbp - 0x28]
    r14 = v3453;

    // 0x1424881fb: mov rsi, r14
    rsi = v4937;

    // 0x1424881fe: xor rsi, rdx
    rsi = v4935;

    // 0x142488205: mov rcx, rsi
    rcx = v4948;

    // 0x14248820c: mov rax, rsi
    rax = v4948;

    // 0x142488220: mov rbx, r14
    rbx = v4937;

    // 0x142488223: xor rbx, r10
    rbx = v4977;

    // 0x14248822a: mov rcx, rbx
    rcx = v4988;

    // 0x142488231: mov r15, rbx
    r15 = v4988;

    // 0x142488263: mov rsi, r14
    rsi = v4937;

    // 0x142488266: xor rsi, rdx
    rsi = v5055;

    // 0x14248826d: mov rcx, rsi
    rcx = v5066;

    // 0x142488274: mov rbx, rsi
    rbx = v5066;

    // 0x1424882a3: mov r11, qword ptr [rbp - 0x88]
    r11 = v2934;

    // 0x1424882ad: lea rdx, [r8 + rdi]
    rdx = v4809;

    // 0x1424882b1: add rdx, r9
    rdx = t55;

    // 0x1424882be: sub rsi, rdx
    rsi = t56;

    // 0x1424882c8: imul rsi, rbx
    rsi = v5167;

    // 0x1424882dd: mov r13, r14
    r13 = v4937;

    // 0x1424882e0: mov r9, r14
    r9 = v4937;

    // 0x1424882e3: xor r13, rbx
    r13 = v5201;

    // 0x1424882ea: mov rcx, r13
    rcx = v5214;

    // 0x1424882f1: mov r12, r13
    r12 = v5214;

    // 0x142488302: mov r14, qword ptr [rbp - 0x18]
    r14 = v3619;

    // 0x14248830e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3434;

    // 0x142488312: mov r14, qword ptr [rbp - 0x10]
    r14 = v3634;

    // 0x142488345: mov r14, r11
    r14 = v5316;

    // 0x142488352: xor r9, rbx
    r9 = v5325;

    // 0x142488359: mov rcx, r9
    rcx = v5334;

    // 0x142488360: mov r11, r9
    r11 = v5334;

    // 0x142488378: mov rax, r11
    rax = v5374;

    // 0x14248837b: sub rax, qword ptr [rbp - 0xa0]
    rax = t57;

    // 0x142488382: sub rax, r8
    rax = t58;

    // 0x142488385: sub rax, rdi
    rax = v5402;

    // 0x142488388: sub rax, rsi
    rax = t59;

    // 0x142488395: add rdi, rax
    rdi = t60;

    // 0x142488398: add rdx, qword ptr [rbp - 0x98]
    rdx = t61;

    // 0x14248839f: add rdx, rsi
    rdx = t62;

    // 0x1424883ac: add rax, rdx
    rax = t63;

    // 0x1424883b3: mov r15, r14
    r15 = v5323;

    // 0x1424883b6: add rax, rdi
    rax = v5454;

    // 0x1424883bd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3798;

    // 0x1424883c1: mov r10, qword ptr [rbp - 0x60]
    r10 = v4796;

    // 0x1424883c5: or rcx, r10
    rcx = v5487;

    // 0x1424883cf: or rcx, qword ptr [rbp - 0xa8]
    rcx = v5498;

    // 0x1424883e4: mov r14, qword ptr [rbp - 0x48]
    r14 = v3886;

    // 0x1424883e8: imul rdi, r14
    rdi = t64;

    // 0x1424883ec: mov rax, qword ptr [rbp - 8]
    rax = v4387;

    // 0x1424883f0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4343;

    // 0x1424883f4: or rax, rbx
    rax = t65;

    // 0x1424883f7: mov r12, qword ptr [rbp - 0x38]
    r12 = v5122;

    // 0x1424883fb: or rcx, r12
    rcx = v5505;

    // 0x1424883fe: or rcx, rax
    rcx = t66;

    // 0x142488401: mov r8, rcx
    r8 = v5542;

    // 0x142488404: mov r13, rcx
    r13 = v5542;

    // 0x14248840b: imul r8, r14
    r8 = t67;

    // 0x142488419: mov rdx, r8
    rdx = v5564;

    // 0x14248841c: imul rdx, r9
    rdx = t68;

    // 0x142488420: add rdx, rdi
    rdx = t69;

    // 0x142488423: imul r8, rsi
    r8 = t70;

    // 0x14248842b: mov rcx, r14
    rcx = v5516;

    // 0x14248842e: imul rsi, r14
    rsi = t71;

    // 0x142488432: imul rcx, r9
    rcx = t72;

    // 0x142488436: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3916;

    // 0x14248843d: add rsi, r9
    rsi = t73;

    // 0x142488440: add rsi, r8
    rsi = t74;

    // 0x142488443: add rcx, r8
    rcx = t75;

    // 0x142488446: mov r11, qword ptr [rbp - 0x30]
    r11 = v5175;

    // 0x14248844a: imul rsi, r11
    rsi = v5610;

    // 0x14248844e: add rdx, rsi
    rdx = t76;

    // 0x142488451: sub rcx, rsi
    rcx = t77;

    // 0x14248845c: add rcx, rdx
    rcx = v5632;

    // 0x142488471: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3901;

    // 0x142488475: imul rdi, rcx
    rdi = t78;

    // 0x142488479: or rax, qword ptr [rbp - 0x90]
    rax = v5526;

    // 0x142488480: imul rax, rcx
    rax = t79;

    // 0x14248848e: mov rdx, rax
    rdx = v5699;

    // 0x142488491: imul rdx, r8
    rdx = t80;

    // 0x142488495: add rdx, rdi
    rdx = t81;

    // 0x142488498: imul rax, rsi
    rax = t82;

    // 0x1424884a6: imul rsi, rcx
    rsi = t83;

    // 0x1424884aa: imul rcx, r8
    rcx = t84;

    // 0x1424884ae: add rsi, rax
    rsi = t85;

    // 0x1424884b1: add rcx, rax
    rcx = t86;

    // 0x1424884b4: imul rsi, r10
    rsi = v5733;

    // 0x1424884b8: add rdx, rsi
    rdx = t87;

    // 0x1424884bb: sub rcx, rsi
    rcx = t88;

    // 0x1424884be: mov rdi, r15
    rdi = v5466;

    // 0x1424884c1: or rdi, r11
    rdi = v5626;

    // 0x1424884c4: mov rsi, r13
    rsi = v5551;

    // 0x1424884c7: or rsi, rdi
    rsi = t89;

    // 0x1424884ca: mov r15, qword ptr [rbp - 0x18]
    r15 = v5247;

    // 0x1424884ce: mov rax, qword ptr [rbp - 0xc8]
    rax = v3903;

    // 0x1424884d5: sub r15, rax
    r15 = t90;

    // 0x1424884d8: imul r15, rdi
    r15 = v5791;

    // 0x1424884dc: or rdi, r12
    rdi = v5771;

    // 0x1424884df: imul rcx, rdi
    rcx = v5761;

    // 0x1424884e3: add rcx, rdx
    rcx = t91;

    // 0x1424884f4: imul rdi, rsi
    rdi = t92;

    // 0x142488502: add r11, rdi
    r11 = t93;

    // 0x142488505: imul r11, qword ptr [rbp - 0xf0]
    r11 = t94;

    // 0x14248850d: add r15, rax
    r15 = t95;

    // 0x14248851a: imul rdi, rsi
    rdi = t96;

    // 0x142488528: add r14, rdi
    r14 = t97;

    // 0x14248852b: imul r14, r9
    r14 = t98;

    // 0x14248852f: mov r13, qword ptr [rbp - 0x100]
    r13 = v3074;

    // 0x142488536: imul r13, rbx
    r13 = v5881;

    // 0x14248853a: mov r12, qword ptr [rbp - 0x58]
    r12 = v3053;

    // 0x14248853e: imul r12, rbx
    r12 = v5887;

    // 0x142488542: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3942;

    // 0x14248855a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3929;

    // 0x14248856b: sbb rsi, r13
    rsi = v5907;

    // 0x14248857e: mov rax, qword ptr [rbp - 0x20]
    rax = v5468;

    // 0x142488582: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x142488589: mov r8, rsi
    r8 = v5952;

    // 0x14248858c: mov rax, qword ptr [rbp - 8]
    rax = v4387;

    // 0x142488594: mov r9, rdi
    r9 = v5944;

    // 0x142488597: imul r9, rax
    r9 = t99;

    // 0x14248859b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2876;

    // 0x14248859f: mov r10, qword ptr [rbp - 0x68]
    r10 = v2796;

    // 0x1424885a6: mov rax, qword ptr [rbp - 0x110]
    rax = v3156;

    // 0x1424885b0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3177;

    // 0x1424885b7: sbb rcx, r13
    rcx = v6010;

    // 0x1424885ba: mov r12, qword ptr [rbp - 0x48]
    r12 = v5663;

    // 0x1424885c2: mov r12, rdx
    r12 = v5962;

    // 0x1424885c5: sub rax, r9
    rax = t100;

    // 0x1424885c8: sbb rcx, r8
    rcx = t101;

    // 0x1424885cb: imul rcx, rbx
    rcx = v6043;

    // 0x1424885cf: mov rdx, rcx
    rdx = v6051;

    // 0x1424885d2: imul rax, rbx
    rax = v6035;

    // 0x1424885d6: mov rcx, rax
    rcx = v6057;

    // 0x1424885e8: sub rdi, r9
    rdi = t102;

    // 0x1424885eb: sbb rsi, r8
    rsi = t103;

    // 0x1424885ee: sub rdi, rax
    rdi = t104;

    // 0x1424885f1: sbb rsi, rdx
    rsi = t105;

    // 0x1424885f4: imul rsi, r10
    rsi = v6108;

    // 0x1424885f8: imul rdi, r10
    rdi = v6100;

    // 0x1424885fc: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5889;

    // 0x14248860e: mov rax, qword ptr [rbp - 0x40]
    rax = v5814;

    // 0x14248861a: add rbx, r9
    rbx = t106;

    // 0x14248861d: adc r13, r8
    r13 = t107;

    // 0x142488628: add rbx, rcx
    rbx = t108;

    // 0x14248862b: adc r13, rdx
    r13 = t109;

    // 0x142488636: add rbx, rdi
    rbx = t110;

    // 0x142488639: adc r13, rsi
    r13 = t111;

    // 0x14248865a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3955;

    // 0x142488661: imul rdi, rcx
    rdi = t112;

    // 0x142488665: mov r8, qword ptr [rbp - 0x50]
    r8 = v5542;

    // 0x142488669: imul r8, rcx
    r8 = t113;

    // 0x142488677: mov rax, r8
    rax = v6259;

    // 0x14248867a: mov r15, r8
    r15 = v6259;

    // 0x14248867d: imul rax, rdx
    rax = t114;

    // 0x142488681: add rax, rdi
    rax = t115;

    // 0x142488684: mov r11, qword ptr [rbp - 0x18]
    r11 = v5247;

    // 0x142488692: add r8, r8
    r8 = v6285;

    // 0x14248869f: lea rdi, [r11 + rbx]
    rdi = v6300;

    // 0x1424886a3: mov r14, rdi
    r14 = v6302;

    // 0x1424886a6: sub rdi, r8
    rdi = v6302;

    // 0x1424886ad: imul r8, rcx
    r8 = t116;

    // 0x1424886be: mov r9, r11
    r9 = v6281;

    // 0x1424886e0: mov r14, r12
    r14 = v6033;

    // 0x1424886eb: imul r15, rsi
    r15 = t117;

    // 0x1424886ef: add rdi, r8
    rdi = t118;

    // 0x1424886fd: add rdi, r9
    rdi = t119;

    // 0x142488700: imul rcx, rdx
    rcx = t120;

    // 0x142488704: add rdi, r15
    rdi = t121;

    // 0x142488707: add rcx, r15
    rcx = t122;

    // 0x14248870a: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6443;

    // 0x14248870f: add rax, rdi
    rax = t123;

    // 0x142488712: sub rcx, rdi
    rcx = t124;

    // 0x142488715: mov r12, qword ptr [rbp - 0x10]
    r12 = v5466;

    // 0x14248871d: add rcx, rax
    rcx = v6463;

    // 0x142488738: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4041;

    // 0x14248874d: sub rax, rdx
    rax = v6520;

    // 0x142488750: mov r13, qword ptr [rbp - 0x70]
    r13 = v4343;

    // 0x142488754: imul rax, r13
    rax = v6522;

    // 0x142488758: add rax, rdx
    rax = v6532;

    // 0x14248875b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4458;

    // 0x142488762: sub rsi, rax
    rsi = t125;

    // 0x14248876f: add rdx, rsi
    rdx = t126;

    // 0x142488772: mov rbx, qword ptr [rbp - 8]
    rbx = v4387;

    // 0x142488776: imul rdx, rbx
    rdx = t127;

    // 0x142488787: sub rsi, rdx
    rsi = t128;

    // 0x14248878a: mov r15, qword ptr [rbp - 0x60]
    r15 = v4796;

    // 0x14248878e: imul rsi, r15
    rsi = v6580;

    // 0x142488792: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4878;

    // 0x14248879c: sub rdi, rdx
    rdi = t129;

    // 0x14248879f: sub rdi, rsi
    rdi = t130;

    // 0x1424887a2: mov r8, rdi
    r8 = v6612;

    // 0x1424887af: add rdi, r8
    rdi = t131;

    // 0x1424887b2: mov r10, qword ptr [rbp - 0x38]
    r10 = v5122;

    // 0x1424887ba: mov r8, qword ptr [rbp - 0x28]
    r8 = v5374;

    // 0x1424887c1: sub r8, rdx
    r8 = t132;

    // 0x1424887c4: sub r8, rsi
    r8 = t133;

    // 0x1424887c7: sub r8, rdi
    r8 = v6656;

    // 0x1424887ca: mov r11, r8
    r11 = v6664;

    // 0x1424887d7: add r8, r11
    r8 = t134;

    // 0x1424887e1: add rax, rdx
    rax = t135;

    // 0x1424887e4: add rax, rsi
    rax = t136;

    // 0x1424887eb: add rax, rdi
    rax = v6700;

    // 0x1424887f8: add rdx, rax
    rdx = t137;

    // 0x1424887fb: add rdx, r8
    rdx = v6722;

    // 0x14248882b: lea rsi, [rdi + rdx]
    rsi = v6761;

    // 0x14248882f: imul rsi, r13
    rsi = v6763;

    // 0x142488843: imul r8, rbx
    r8 = t138;

    // 0x142488847: sub rdi, r8
    rdi = t139;

    // 0x142488854: add r9, rdi
    r9 = t140;

    // 0x142488857: imul r9, r15
    r9 = v6801;

    // 0x14248885b: sub rdi, r9
    rdi = t141;

    // 0x14248885e: add rdx, rdi
    rdx = t142;

    // 0x142488865: sub rdi, rdx
    rdi = v6813;

    // 0x142488872: add r10, rdi
    r10 = t143;

    // 0x142488875: imul r10, qword ptr [rbp - 0x30]
    r10 = v6843;

    // 0x14248887a: sub rdi, r10
    rdi = t144;

    // 0x142488887: add r11, rdi
    r11 = t145;

    // 0x14248888e: add rax, qword ptr [rbp - 0x130]
    rax = v3411;

    // 0x142488898: add rax, r8
    rax = t146;

    // 0x14248889b: add rax, r9
    rax = t147;

    // 0x14248889e: add rax, rdx
    rax = v6901;

    // 0x1424888a1: add rax, r10
    rax = t148;

    // 0x1424888a4: add rax, r11
    rax = v6917;

    // 0x1424888b1: add rdx, rax
    rdx = t149;

    // 0x1424888b4: add rdx, qword ptr [rbp - 0x20]
    rdx = t150;

    // 0x1424888b8: mov r12, r14
    r12 = v6391;

    // 0x1424888c2: pop rbp
    rbp = v2057;

    // 0x1404296ca: mov rsp, r12
    rsp = v6951;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6020;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6142;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5853;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v5877;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t151;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6485;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010917d: mov rbx, rdx
    rbx = v7036;

    // 0x140109180: mov rsi, rcx
    rsi = v6979;

    // 0x14010918d: imul rdx, rax
    rdx = t152;

    // 0x140109191: mov r14, rdx
    r14 = v7120;

    // 0x140109194: shr r14, 0x20
    r14 = t153;

    // 0x140109198: mov rcx, rdx
    rcx = v7120;

    // 0x14010919b: shr rcx, 0x3c
    rcx = t154;

    // 0x14010919f: shr r14, cl
    r14 = t155;

    // 0x1401091a2: xor r14, rdx
    r14 = t156;

    // 0x1401091a5: imul r14, rax
    r14 = t157;

    // 0x1401091a9: xor r14, rbx
    r14 = t158;

    // 0x1401091b6: imul rax, r14
    rax = t159;

    // 0x1401091c4: xor r8, rax
    r8 = t160;

    // 0x1401091c7: mov rcx, rsi
    rcx = v7116;

    // 0x14027c200: mov rax, rcx
    rax = v7182;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t161;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t162;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x1403da517: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223b36a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223b37b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142487ab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142487aeb: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x61310322562831cc;

    // 0x142487b1e: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x527d84436b3b7e4a;

    // 0x142487b58: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe6b351bba177a22;

    // 0x142487b82: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2794;

    // 0x142487bd3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3053;

    // 0x142487be4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v3074;

    // 0x142487bee: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2824;

    // 0x142487c0d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x58;
    *(uint8_t*)0x7fff001fed3e = 0xb9;
    *(uint8_t*)0x7fff001fed3d = 0xba;
    *(uint8_t*)0x7fff001fed3c = 0x35;
    *(uint8_t*)0x7fff001fed3b = 0x45;
    *(uint8_t*)0x7fff001fed3a = 0x3e;
    *(uint8_t*)0x7fff001fed39 = 0x9b;
    *(uint64_t*)0x7fff001fed38 = v3037;

    // 0x142487c2e: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xc;
    *(uint8_t*)0x7fff001fed26 = 0xd2;
    *(uint8_t*)0x7fff001fed25 = 0xfd;
    *(uint8_t*)0x7fff001fed24 = 0x6d;
    *(uint8_t*)0x7fff001fed23 = 0xba;
    *(uint8_t*)0x7fff001fed22 = 0x78;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v3156;

    // 0x142487c42: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3177;

    // 0x142487c55: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2876;

    // 0x142487c71: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xca;
    *(uint8_t*)0x7fff001fed16 = 0x8f;
    *(uint8_t*)0x7fff001fed15 = 0x58;
    *(uint8_t*)0x7fff001fed14 = 0x3e;
    *(uint8_t*)0x7fff001fed13 = 0xc0;
    *(uint8_t*)0x7fff001fed12 = 0xf4;
    *(uint8_t*)0x7fff001fed11 = 0xd8;
    *(uint64_t*)0x7fff001fed10 = v3244;

    // 0x142487c7c: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v3263;

    // 0x142487c99: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xf8;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0x87;
    *(uint8_t*)0x7fff001fedcc = 0x4f;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0x8d;
    *(uint8_t*)0x7fff001fedc9 = 0x50;
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x142487ce7: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142487cf2: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3411;

    // 0x142487d09: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3434;

    // 0x142487d98: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2934;

    // 0x142487da3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3619;

    // 0x142487dab: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3634;

    // 0x142487db2: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xa1;
    *(uint8_t*)0x7fff001fed1e = 0x3a;
    *(uint8_t*)0x7fff001fed1d = 0x4a;
    *(uint8_t*)0x7fff001fed1c = 0xdf;
    *(uint8_t*)0x7fff001fed1b = 0x4c;
    *(uint8_t*)0x7fff001fed1a = 0x99;
    *(uint8_t*)0x7fff001fed19 = 0xa4;
    *(uint64_t*)0x7fff001fed18 = v3649;

    // 0x142487ddb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3700;

    // 0x142487dec: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3453;

    // 0x142487e27: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3798;

    // 0x142487e6c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x69;
    *(uint8_t*)0x7fff001fed9e = 0xfd;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x31;
    *(uint8_t*)0x7fff001fed9b = 0x58;
    *(uint8_t*)0x7fff001fed9a = 0xbc;
    *(uint8_t*)0x7fff001fed99 = 0xc5;
    *(uint64_t*)0x7fff001fed98 = v3873;

    // 0x142487e77: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t247;
    *(uint8_t*)0x7fff001fedee = t248;
    *(uint8_t*)0x7fff001feded = t249;
    *(uint8_t*)0x7fff001fedec = t250;
    *(uint8_t*)0x7fff001fedeb = t251;
    *(uint8_t*)0x7fff001fedea = t252;
    *(uint8_t*)0x7fff001fede9 = t253;
    *(uint64_t*)0x7fff001fede8 = v3886;

    // 0x142487e8d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t254;
    *(uint8_t*)0x7fff001fed6e = t255;
    *(uint8_t*)0x7fff001fed6d = t256;
    *(uint8_t*)0x7fff001fed6c = t257;
    *(uint8_t*)0x7fff001fed6b = t258;
    *(uint8_t*)0x7fff001fed6a = t259;
    *(uint8_t*)0x7fff001fed69 = t260;
    *(uint64_t*)0x7fff001fed68 = v3903;

    // 0x142487e9b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t261;
    *(uint8_t*)0x7fff001fed7e = t262;
    *(uint8_t*)0x7fff001fed7d = t263;
    *(uint8_t*)0x7fff001fed7c = t264;
    *(uint8_t*)0x7fff001fed7b = t265;
    *(uint8_t*)0x7fff001fed7a = t266;
    *(uint8_t*)0x7fff001fed79 = t267;
    *(uint64_t*)0x7fff001fed78 = v3916;

    // 0x142487ea9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3929;

    // 0x142487eb7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3942;

    // 0x142487ec5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t268;
    *(uint8_t*)0x7fff001fed4e = t269;
    *(uint8_t*)0x7fff001fed4d = t270;
    *(uint8_t*)0x7fff001fed4c = t271;
    *(uint8_t*)0x7fff001fed4b = t272;
    *(uint8_t*)0x7fff001fed4a = t273;
    *(uint8_t*)0x7fff001fed49 = t274;
    *(uint64_t*)0x7fff001fed48 = v3955;

    // 0x142487ed6: movdqu xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint8_t*)0x7fff001fecf7 = 0xd7;
    *(uint8_t*)0x7fff001fecf6 = 0x62;
    *(uint8_t*)0x7fff001fecf5 = 0x55;
    *(uint8_t*)0x7fff001fecf4 = 0xac;
    *(uint8_t*)0x7fff001fecf3 = 0x7b;
    *(uint8_t*)0x7fff001fecf2 = 0x6d;
    *(uint8_t*)0x7fff001fecf1 = 0x27;
    *(uint128_t*)0x7fff001fecf0 = 0xffffffffffffffffd76255ac7b6d27d6;

    // 0x142487ef1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4661c3749b64b672;

    // 0x142487ef8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4024;

    // 0x142487f0d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4041;

    // 0x142487fc8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t275;
    *(uint8_t*)0x7fff001fedf6 = t276;
    *(uint8_t*)0x7fff001fedf5 = t277;
    *(uint8_t*)0x7fff001fedf4 = t278;
    *(uint8_t*)0x7fff001fedf3 = t279;
    *(uint8_t*)0x7fff001fedf2 = t280;
    *(uint8_t*)0x7fff001fedf1 = t281;
    *(uint64_t*)0x7fff001fedf0 = v3901;

    // 0x142488010: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4343;

    // 0x142488030: and eax, r10d
    *(bytes<0>*)<sym> = t282;

    // 0x142488036: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t283;
    *(uint8_t*)0x7fff001fee2e = t284;
    *(uint8_t*)0x7fff001fee2d = t285;
    *(uint8_t*)0x7fff001fee2c = t286;
    *(uint8_t*)0x7fff001fee2b = t287;
    *(uint8_t*)0x7fff001fee2a = t288;
    *(uint8_t*)0x7fff001fee29 = t289;
    *(uint64_t*)0x7fff001fee28 = v4387;

    // 0x142488069: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t290;
    *(uint8_t*)0x7fff001fed56 = t291;
    *(uint8_t*)0x7fff001fed55 = t292;
    *(uint8_t*)0x7fff001fed54 = t293;
    *(uint8_t*)0x7fff001fed53 = t294;
    *(uint8_t*)0x7fff001fed52 = t295;
    *(uint8_t*)0x7fff001fed51 = t296;
    *(uint64_t*)0x7fff001fed50 = v4458;

    // 0x14248818b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4796;

    // 0x1424881c9: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x43;
    *(uint8_t*)0x7fff001fed86 = 0xc6;
    *(uint8_t*)0x7fff001fed85 = 0x51;
    *(uint8_t*)0x7fff001fed84 = 0x74;
    *(uint8_t*)0x7fff001fed83 = 0xfe;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0xdf;
    *(uint64_t*)0x7fff001fed80 = v4878;

    // 0x1424881d6: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v4548;

    // 0x142488298: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5122;

    // 0x1424882c4: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5175;

    // 0x14248830a: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5247;

    // 0x142488316: mov qword ptr [r14 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0x91;
    *(uint64_t*)0x7fff001ff008 = v5260;

    // 0x142488331: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb4df4707c328c102;

    // 0x142488374: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x1f;
    *(uint8_t*)0x7fff001fee0e = 0xa;
    *(uint8_t*)0x7fff001fee0d = 0x63;
    *(uint8_t*)0x7fff001fee0c = 0x2b;
    *(uint8_t*)0x7fff001fee0b = 0x47;
    *(uint8_t*)0x7fff001fee0a = 0x36;
    *(uint8_t*)0x7fff001fee09 = 0x46;
    *(uint64_t*)0x7fff001fee08 = v5374;

    // 0x1424883b9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t304;
    *(uint8_t*)0x7fff001fee16 = t305;
    *(uint8_t*)0x7fff001fee15 = t306;
    *(uint8_t*)0x7fff001fee14 = t307;
    *(uint8_t*)0x7fff001fee13 = t308;
    *(uint8_t*)0x7fff001fee12 = t309;
    *(uint8_t*)0x7fff001fee11 = t310;
    *(uint64_t*)0x7fff001fee10 = v5468;

    // 0x142488407: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t311;
    *(uint8_t*)0x7fff001fede6 = t312;
    *(uint8_t*)0x7fff001fede5 = t313;
    *(uint8_t*)0x7fff001fede4 = t314;
    *(uint8_t*)0x7fff001fede3 = t315;
    *(uint8_t*)0x7fff001fede2 = t316;
    *(uint8_t*)0x7fff001fede1 = t317;
    *(uint64_t*)0x7fff001fede0 = v5542;

    // 0x142488458: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5466;

    // 0x14248845f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t318;
    *(uint8_t*)0x7fff001fedee = t319;
    *(uint8_t*)0x7fff001feded = t320;
    *(uint8_t*)0x7fff001fedec = t321;
    *(uint8_t*)0x7fff001fedeb = t322;
    *(uint8_t*)0x7fff001fedea = t323;
    *(uint8_t*)0x7fff001fede9 = t324;
    *(uint64_t*)0x7fff001fede8 = v5663;

    // 0x1424884e6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v5814;

    // 0x142488567: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x39;
    *(uint8_t*)0x7fff001feddd = 0xac;
    *(uint8_t*)0x7fff001feddc = 0x31;
    *(uint8_t*)0x7fff001feddb = 0xba;
    *(uint8_t*)0x7fff001fedda = 0x3c;
    *(uint8_t*)0x7fff001fedd9 = 0x82;
    *(uint64_t*)0x7fff001fedd8 = v5889;

    // 0x142488586: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t332;
    *(uint8_t*)0x7fff001fee46 = t333;
    *(uint8_t*)0x7fff001fee45 = t334;
    *(uint8_t*)0x7fff001fee44 = t335;
    *(uint8_t*)0x7fff001fee43 = t336;
    *(uint8_t*)0x7fff001fee42 = t337;
    *(uint8_t*)0x7fff001fee41 = t338;
    *(uint64_t*)0x7fff001fee40 = v5960;

    // 0x1424885be: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v6020;

    // 0x142488612: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
    *(uint64_t*)0x7fff001feec8 = v6142;

    // 0x142488620: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t353;
    *(uint8_t*)0x7fff001feeee = t354;
    *(uint8_t*)0x7fff001feeed = t355;
    *(uint8_t*)0x7fff001feeec = t356;
    *(uint8_t*)0x7fff001feeeb = t357;
    *(uint8_t*)0x7fff001feeea = t358;
    *(uint8_t*)0x7fff001feee9 = t359;
    *(uint64_t*)0x7fff001feee8 = v5849;

    // 0x14248862e: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v5853;

    // 0x14248863c: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v5877;

    // 0x142488644: mov qword ptr [r12 + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = t374;
    *(uint8_t*)0x7fff001fefa6 = t375;
    *(uint8_t*)0x7fff001fefa5 = t376;
    *(uint8_t*)0x7fff001fefa4 = t377;
    *(uint8_t*)0x7fff001fefa3 = t378;
    *(uint8_t*)0x7fff001fefa2 = t379;
    *(uint8_t*)0x7fff001fefa1 = t380;
    *(uint64_t*)0x7fff001fefa0 = v6209;

    // 0x1424886d0: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424886da: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424886e3: mov qword ptr [r12 + 0x168], r13
    *(uint8_t*)0x7fff001fefaf = t381;
    *(uint8_t*)0x7fff001fefae = t382;
    *(uint8_t*)0x7fff001fefad = t383;
    *(uint8_t*)0x7fff001fefac = t384;
    *(uint8_t*)0x7fff001fefab = t385;
    *(uint8_t*)0x7fff001fefaa = t386;
    *(uint8_t*)0x7fff001fefa9 = t387;
    *(uint64_t*)0x7fff001fefa8 = v6217;

    // 0x142488720: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v6485;

    // 0x1424887fe: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t395;
    *(uint8_t*)0x7fff001fefde = t396;
    *(uint8_t*)0x7fff001fefdd = t397;
    *(uint8_t*)0x7fff001fefdc = t398;
    *(uint8_t*)0x7fff001fefdb = t399;
    *(uint8_t*)0x7fff001fefda = t400;
    *(uint8_t*)0x7fff001fefd9 = t401;
    *(uint64_t*)0x7fff001fefd8 = v6730;

    // 0x1404296cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1404296d2;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t402;

    // 0x1404296da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1404296de;

    // 0x140109174: push r14
    *(uint8_t*)0x7fff001feff7 = t403;
    *(uint8_t*)0x7fff001feff6 = t404;
    *(uint8_t*)0x7fff001feff5 = t405;
    *(uint8_t*)0x7fff001feff4 = t406;
    *(uint8_t*)0x7fff001feff3 = t407;
    *(uint8_t*)0x7fff001feff2 = t408;
    *(uint8_t*)0x7fff001feff1 = t409;
    *(uint64_t*)0x7fff001feff0 = v6991;

    // 0x140109176: push rsi
    *(uint8_t*)0x7fff001fefef = t410;
    *(uint8_t*)0x7fff001fefee = t411;
    *(uint8_t*)0x7fff001fefed = t412;
    *(uint8_t*)0x7fff001fefec = t413;
    *(uint8_t*)0x7fff001fefeb = t414;
    *(uint8_t*)0x7fff001fefea = t415;
    *(uint8_t*)0x7fff001fefe9 = t416;
    *(uint64_t*)0x7fff001fefe8 = v6999;

    // 0x140109177: push rdi
    *(uint8_t*)0x7fff001fefe7 = t417;
    *(uint8_t*)0x7fff001fefe6 = t418;
    *(uint8_t*)0x7fff001fefe5 = t419;
    *(uint8_t*)0x7fff001fefe4 = t420;
    *(uint8_t*)0x7fff001fefe3 = t421;
    *(uint8_t*)0x7fff001fefe2 = t422;
    *(uint8_t*)0x7fff001fefe1 = t423;
    *(uint64_t*)0x7fff001fefe0 = v7031;

    // 0x140109178: push rbx
    *(uint8_t*)0x7fff001fefdf = t424;
    *(uint8_t*)0x7fff001fefde = t425;
    *(uint8_t*)0x7fff001fefdd = t426;
    *(uint8_t*)0x7fff001fefdc = t427;
    *(uint8_t*)0x7fff001fefdb = t428;
    *(uint8_t*)0x7fff001fefda = t429;
    *(uint8_t*)0x7fff001fefd9 = t430;
    *(uint64_t*)0x7fff001fefd8 = v7029;

    // 0x1401091cc: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0x91;
    *(uint64_t*)0x7fff001fefa8 = 0x1401091d1;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t431;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t432;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t417;
    *(uint8_t*)0x7fff001fefa6 = t418;
    *(uint8_t*)0x7fff001fefa5 = t419;
    *(uint8_t*)0x7fff001fefa4 = t420;
    *(uint8_t*)0x7fff001fefa3 = t421;
    *(uint8_t*)0x7fff001fefa2 = t422;
    *(uint8_t*)0x7fff001fefa1 = t423;
    *(uint64_t*)0x7fff001fefa0 = v7031;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v7207;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t433;
    *(uint8_t*)0x7fff001fef8e = t434;
    *(uint8_t*)0x7fff001fef8d = t435;
    *(uint8_t*)0x7fff001fef8c = t436;
    *(uint8_t*)0x7fff001fef8b = t437;
    *(uint8_t*)0x7fff001fef8a = t438;
    *(uint8_t*)0x7fff001fef89 = t439;
    *(uint64_t*)0x7fff001fef88 = v7175;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7209;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t440;
    *(uint8_t*)0x7fff001fef7e = t441;
    *(uint8_t*)0x7fff001fef7d = t442;
    *(uint8_t*)0x7fff001fef7c = t443;
    *(uint8_t*)0x7fff001fef7b = t444;
    *(uint8_t*)0x7fff001fef7a = t445;
    *(uint8_t*)0x7fff001fef79 = t446;
    *(uint64_t*)0x7fff001fef78 = v7182;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t447;
    *(uint8_t*)0x7fff001fef76 = t448;
    *(uint8_t*)0x7fff001fef75 = t449;
    *(uint8_t*)0x7fff001fef74 = t450;
    *(uint8_t*)0x7fff001fef73 = t451;
    *(uint8_t*)0x7fff001fef72 = t452;
    *(uint8_t*)0x7fff001fef71 = t453;
    *(uint64_t*)0x7fff001fef70 = v7203;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = t454;
    *(uint8_t*)0x7fff001fef36 = t455;
    *(uint8_t*)0x7fff001fef35 = t456;
    *(uint8_t*)0x7fff001fef34 = t457;
    *(uint8_t*)0x7fff001fef33 = t458;
    *(uint8_t*)0x7fff001fef32 = t459;
    *(uint8_t*)0x7fff001fef31 = t460;
    *(uint64_t*)0x7fff001fef30 = v7114;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
