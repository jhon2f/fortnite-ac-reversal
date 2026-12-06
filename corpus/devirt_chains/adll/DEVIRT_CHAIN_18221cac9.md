# Devirtualized pseudocode — chain adll_18221cac9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221cac9` |
| seed | `0xdffbb9cfd6c60e00` |
| insns_emulated | `973` |
| expected_insns | `882` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 1173 |
| stmts after lifting | 2036 |
| constant-only writes before fold | 1149 |
| constant-only writes after fold  | 1149 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xaaa0c6f2782ea67f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = concat(extract<63:8>(v2059), 0x0)
    t3 = zext<?>(v3073)
    t4 = concat(extract<63:8>(v3074), 0x0)
    t5 = (v3358 + v3448)
    t6 = (v3456 + v3488)
    t7 = (v3360 + v3515)
    t8 = (v3362 + v3409)
    t9 = (v3667 - v3669)
   t10 = (v4153 - v4151)
   t11 = (v4155 - v4182)
   t12 = (v4197 + v4189)
   t13 = (v4182 + v4151)
   t14 = (v4761 ^ v4757)
   t15 = (v4763 * v4757)
   t16 = (v4774 >> 0x3c)
   t17 = (v4783 >> 0x20)
   t18 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t19 = (v4801 ^ v4799)
   t20 = (v4803 * v4799)
   t21 = (v4814 >> 0x3c)
   t22 = (v4823 >> 0x20)
   t23 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t24 = (v4792 ^ v4770)
   t25 = (v4839 * v4757)
   t26 = (v4832 ^ v4810)
   t27 = (v4850 * v4799)
   t28 = (v4857 ^ v4846)
   t29 = (v4868 ^ v4861)
   t30 = (v4879 ^ v4877)
   t31 = (v4883 * v4877)
   t32 = (v4894 >> 0x3c)
   t33 = (v4903 >> 0x20)
   t34 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t35 = (v4912 ^ v4890)
   t36 = (v4919 * v4877)
   t37 = (v4926 ^ v4846)
   t38 = (v4937 ^ v4930)
   t39 = (v4939 | v4870)
   t40 = concat(extract<63:8>(v4861), ((v5000 == 1) ? 0x1 : 0x0))
   t41 = (v5017 ^ v5015)
   t42 = (v5021 * v5015)
   t43 = (v5032 >> 0x3c)
   t44 = (v5041 >> 0x20)
   t45 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
   t46 = concat(extract<63:8>(v4861), (((v5000 == 1) ? 0x1 : 0x0) & 0x1))
   t47 = (v5050 ^ v5028)
   t48 = (v5064 * v5015)
   t49 = (v5071 ^ v4846)
   t50 = (v5082 ^ v5075)
   t51 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5107)
   t53 = zext<?>(v5110)
   t54 = (v5131 ^ v5129)
   t55 = (v5133 * v5129)
   t56 = (v5144 >> 0x3c)
   t57 = (v5153 >> 0x20)
   t58 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
   t59 = (v5162 ^ v5140)
   t60 = (v5169 * v5129)
   t61 = (v5176 ^ v4846)
   t62 = (v5198 - v4749)
   t63 = (v5200 - v4991)
   t64 = (v5216 + v5208)
   t65 = (v5218 * v5111)
   t66 = (v4991 + v5415)
   t67 = (v5430 + v4749)
   t68 = (v5440 - v5432)
   t69 = (v5582 - v5584)
   t70 = (v5622 - v5609)
   t71 = -(v5647)
   t72 = (v5663 - v5584)
   t73 = (v5665 + v3705)
   t74 = (v5796 - v5415)
   t75 = (v5820 + v5812)
   t76 = (v5432 + v3226)
   t77 = (v5846 + v5838)
   t78 = (v5945 + v5943)
   t79 = (v5947 + v3409)
   t80 = (v5985 | v5972)
   t81 = (v5999 * v5955)
   t82 = (v6005 - v6001)
   t83 = (v5955 - v6001)
   t84 = (v6001 + v5930)
   t85 = (v6065 - v6067)
   t86 = (v6083 - v6067)
   t87 = (v6101 + v6105)
   t88 = (v6069 - v6107)
   t89 = (v5983 * v6123)
   t90 = (v6107 + v6131)
   t91 = (v6123 - v6131)
   t92 = (v6115 + v6131)
   t93 = -(v6135)
   t94 = (v6199 + v6201)
   t95 = (v6203 + v3448)
   t96 = (v5992 * v6211)
   t97 = (v6270 - v6266)
   t98 = (v6211 - v6266)
   t99 = (v6266 + v6258)
  t100 = (v6338 - v6334)
  t101 = (v6360 - v6348)
  t102 = (v6362 - v6356)
  t103 = (v6370 + v6378)
  t104 = (v6240 - v6348)
  t105 = (v6348 + v6258)
  t106 = (v6388 - v6356)
  t107 = (v6396 + v6356)
  t108 = (v6420 * v5111)
  t109 = (v6404 - v6422)
  t110 = (v6380 - v6422)
  t111 = (v6412 + v6422)
  t112 = (v6484 + v6486)
  t113 = (v6576 - v6562)
  t114 = (v6578 - v6572)
  t115 = (v6586 + v6594)
  t116 = (v6636 * v6638)
  t117 = (v6620 - v6640)
  t118 = (v6596 - v6640)
  t119 = (v6628 + v6640)
  t120 = (v6713 + v5609)
  t121 = (v5655 - v6725)
  t122 = (v6715 + v6725)
  t123 = (v6745 + v6729)
  t124 = (v6755 * v6638)
  t125 = (v6729 - v6757)
  t126 = (v6747 - v6757)
  t127 = (v6737 + v6757)
  t128 = concat(extract<63:8>(v6638), 0x0)
  t129 = (v6852 | v4995)
  t130 = concat(0x5213a769671723, ((v6859 == 0) ? 0x1 : 0x0))
  t131 = (v7022 * v5111)
  t132 = concat(0x5213a769671723, (((v6859 == 0) ? 0x1 : 0x0) & 0xfa))
  t133 = (v7012 - v7030)
  t134 = (v7056 + v7048)
  t135 = concat(0x0, (((v6859 == 0) ? 0x1 : 0x0) & 0xfa))
  t136 = zext<?>(v7082)
  t137 = (v7087 * v6829)
  t138 = (v7094 + v3705)
  t139 = (v7119 + v5180)
  t140 = (v7160 + v7152)
  t141 = (v7198 + v7030)
  t142 = (v7230 + v7222)
  t143 = (v7232 + v6863)
  t144 = (v7392 * v7390)
  t145 = (v7398 >> 0x20)
  t146 = (v7407 >> 0x3c)
  t147 = (v7400 >> (zext<64>(extract<7:0>(v7409)) & 0x3f))
  t148 = (v7416 ^ v7394)
  t149 = (v7423 * v7390)
  t150 = (v7430 ^ v7282)
  t151 = (v7441 * v7434)
  t152 = (v7447 ^ v7443)
  t153 = (v7434 * v7464)
  t154 = (v7470 ^ v7466)
  t155 = (v7489 * v7388)
  t156 = extract<127:64>((zext<?>(v7489) * zext<?>(v7388)))
  t157 = extract<63:0>(bvudiv(concat(v7492, v7491), zext<?>(v7292)))
  t158 = extract<63:0>(bvurem(concat(v7492, v7491), zext<?>(v7292)))
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2055)
  t167 = extract<55:48>(v2055)
  t168 = extract<47:40>(v2055)
  t169 = extract<39:32>(v2055)
  t170 = extract<31:24>(v2055)
  t171 = extract<23:16>(v2055)
  t172 = extract<15:8>(v2055)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2792)
  t237 = extract<55:48>(v2792)
  t238 = extract<47:40>(v2792)
  t239 = extract<39:32>(v2792)
  t240 = extract<31:24>(v2792)
  t241 = extract<23:16>(v2792)
  t242 = extract<15:8>(v2792)
  t243 = extract<31:0>(v2891)
  t244 = extract<63:56>(v3239)
  t245 = extract<55:48>(v3239)
  t246 = extract<47:40>(v3239)
  t247 = extract<39:32>(v3239)
  t248 = extract<31:24>(v3239)
  t249 = extract<23:16>(v3239)
  t250 = extract<15:8>(v3239)
  t251 = extract<63:56>(v3252)
  t252 = extract<55:48>(v3252)
  t253 = extract<47:40>(v3252)
  t254 = extract<39:32>(v3252)
  t255 = extract<31:24>(v3252)
  t256 = extract<23:16>(v3252)
  t257 = extract<15:8>(v3252)
  t258 = extract<63:56>(v3265)
  t259 = extract<55:48>(v3265)
  t260 = extract<47:40>(v3265)
  t261 = extract<39:32>(v3265)
  t262 = extract<31:24>(v3265)
  t263 = extract<23:16>(v3265)
  t264 = extract<15:8>(v3265)
  t265 = extract<63:56>(v3278)
  t266 = extract<55:48>(v3278)
  t267 = extract<47:40>(v3278)
  t268 = extract<39:32>(v3278)
  t269 = extract<31:24>(v3278)
  t270 = extract<23:16>(v3278)
  t271 = extract<15:8>(v3278)
  t272 = extract<63:56>(v3291)
  t273 = extract<55:48>(v3291)
  t274 = extract<47:40>(v3291)
  t275 = extract<39:32>(v3291)
  t276 = extract<31:24>(v3291)
  t277 = extract<23:16>(v3291)
  t278 = extract<15:8>(v3291)
  t279 = extract<63:56>(v3304)
  t280 = extract<55:48>(v3304)
  t281 = extract<47:40>(v3304)
  t282 = extract<39:32>(v3304)
  t283 = extract<31:24>(v3304)
  t284 = extract<23:16>(v3304)
  t285 = extract<15:8>(v3304)
  t286 = extract<63:56>(v3330)
  t287 = extract<55:48>(v3330)
  t288 = extract<47:40>(v3330)
  t289 = extract<39:32>(v3330)
  t290 = extract<31:24>(v3330)
  t291 = extract<23:16>(v3330)
  t292 = extract<15:8>(v3330)
  t293 = extract<63:56>(v3456)
  t294 = extract<55:48>(v3456)
  t295 = extract<47:40>(v3456)
  t296 = extract<39:32>(v3456)
  t297 = extract<31:24>(v3456)
  t298 = extract<23:16>(v3456)
  t299 = extract<15:8>(v3456)
  t300 = extract<63:56>(v3534)
  t301 = extract<55:48>(v3534)
  t302 = extract<47:40>(v3534)
  t303 = extract<39:32>(v3534)
  t304 = extract<31:24>(v3534)
  t305 = extract<23:16>(v3534)
  t306 = extract<15:8>(v3534)
  t307 = extract<63:56>(v3553)
  t308 = extract<55:48>(v3553)
  t309 = extract<47:40>(v3553)
  t310 = extract<39:32>(v3553)
  t311 = extract<31:24>(v3553)
  t312 = extract<23:16>(v3553)
  t313 = extract<15:8>(v3553)
  t314 = extract<63:56>(v4219)
  t315 = extract<55:48>(v4219)
  t316 = extract<47:40>(v4219)
  t317 = extract<39:32>(v4219)
  t318 = extract<31:24>(v4219)
  t319 = extract<23:16>(v4219)
  t320 = extract<15:8>(v4219)
  t321 = extract<63:56>(v4995)
  t322 = extract<55:48>(v4995)
  t323 = extract<47:40>(v4995)
  t324 = extract<39:32>(v4995)
  t325 = extract<31:24>(v4995)
  t326 = extract<23:16>(v4995)
  t327 = extract<15:8>(v4995)
  t328 = extract<63:56>(v5084)
  t329 = extract<55:48>(v5084)
  t330 = extract<47:40>(v5084)
  t331 = extract<39:32>(v5084)
  t332 = extract<31:24>(v5084)
  t333 = extract<23:16>(v5084)
  t334 = extract<15:8>(v5084)
  t335 = (((v5000 == 1) ? 0x1 : 0x0) & 0x1)
  t336 = zext<?>(v5106)
  t337 = (extract<31:0>(v5104) & v5107)
  t338 = extract<63:56>(v5111)
  t339 = extract<55:48>(v5111)
  t340 = extract<47:40>(v5111)
  t341 = extract<39:32>(v5111)
  t342 = extract<31:24>(v5110)
  t343 = extract<23:16>(v5110)
  t344 = extract<15:8>(v5110)
  t345 = extract<63:56>(v5180)
  t346 = extract<55:48>(v5180)
  t347 = extract<47:40>(v5180)
  t348 = extract<39:32>(v5180)
  t349 = extract<31:24>(v5180)
  t350 = extract<23:16>(v5180)
  t351 = extract<15:8>(v5180)
  t352 = extract<63:56>(v5586)
  t353 = extract<55:48>(v5586)
  t354 = extract<47:40>(v5586)
  t355 = extract<39:32>(v5586)
  t356 = extract<31:24>(v5586)
  t357 = extract<23:16>(v5586)
  t358 = extract<15:8>(v5586)
  t359 = extract<63:56>(v5609)
  t360 = extract<55:48>(v5609)
  t361 = extract<47:40>(v5609)
  t362 = extract<39:32>(v5609)
  t363 = extract<31:24>(v5609)
  t364 = extract<23:16>(v5609)
  t365 = extract<15:8>(v5609)
  t366 = extract<63:56>(v5632)
  t367 = extract<55:48>(v5632)
  t368 = extract<47:40>(v5632)
  t369 = extract<39:32>(v5632)
  t370 = extract<31:24>(v5632)
  t371 = extract<23:16>(v5632)
  t372 = extract<15:8>(v5632)
  t373 = extract<63:56>(v5677)
  t374 = extract<55:48>(v5677)
  t375 = extract<47:40>(v5677)
  t376 = extract<39:32>(v5677)
  t377 = extract<31:24>(v5677)
  t378 = extract<23:16>(v5677)
  t379 = extract<15:8>(v5677)
  t380 = extract<63:56>(v5862)
  t381 = extract<55:48>(v5862)
  t382 = extract<47:40>(v5862)
  t383 = extract<39:32>(v5862)
  t384 = extract<31:24>(v5862)
  t385 = extract<23:16>(v5862)
  t386 = extract<15:8>(v5862)
  t387 = extract<63:56>(v6863)
  t388 = extract<55:48>(v6863)
  t389 = extract<47:40>(v6863)
  t390 = extract<39:32>(v6863)
  t391 = extract<31:24>(v6863)
  t392 = extract<23:16>(v6863)
  t393 = extract<15:8>(v6863)
  t394 = extract<63:56>(v6057)
  t395 = extract<55:48>(v6057)
  t396 = extract<47:40>(v6057)
  t397 = extract<39:32>(v6057)
  t398 = extract<31:24>(v6057)
  t399 = extract<23:16>(v6057)
  t400 = extract<15:8>(v6057)
  t401 = extract<63:56>(v6191)
  t402 = extract<55:48>(v6191)
  t403 = extract<47:40>(v6191)
  t404 = extract<39:32>(v6191)
  t405 = extract<31:24>(v6191)
  t406 = extract<23:16>(v6191)
  t407 = extract<15:8>(v6191)
  t408 = extract<63:56>(v6322)
  t409 = extract<55:48>(v6322)
  t410 = extract<47:40>(v6322)
  t411 = extract<39:32>(v6322)
  t412 = extract<31:24>(v6322)
  t413 = extract<23:16>(v6322)
  t414 = extract<15:8>(v6322)
  t415 = extract<63:56>(v6476)
  t416 = extract<55:48>(v6476)
  t417 = extract<47:40>(v6476)
  t418 = extract<39:32>(v6476)
  t419 = extract<31:24>(v6476)
  t420 = extract<23:16>(v6476)
  t421 = extract<15:8>(v6476)
  t422 = extract<63:56>(v6705)
  t423 = extract<55:48>(v6705)
  t424 = extract<47:40>(v6705)
  t425 = extract<39:32>(v6705)
  t426 = extract<31:24>(v6705)
  t427 = extract<23:16>(v6705)
  t428 = extract<15:8>(v6705)
  t429 = extract<63:56>(v6809)
  t430 = extract<55:48>(v6809)
  t431 = extract<47:40>(v6809)
  t432 = extract<39:32>(v6809)
  t433 = extract<31:24>(v6809)
  t434 = extract<23:16>(v6809)
  t435 = extract<15:8>(v6809)
  t436 = (((v6859 == 0) ? 0x1 : 0x0) & 0xfa)
  t437 = zext<?>(v7081)
  t438 = extract<63:56>(v7098)
  t439 = extract<55:48>(v7098)
  t440 = extract<47:40>(v7098)
  t441 = extract<39:32>(v7098)
  t442 = extract<31:24>(v7098)
  t443 = extract<23:16>(v7098)
  t444 = extract<15:8>(v7098)
  t445 = extract<63:56>(v7127)
  t446 = extract<55:48>(v7127)
  t447 = extract<47:40>(v7127)
  t448 = extract<39:32>(v7127)
  t449 = extract<31:24>(v7127)
  t450 = extract<23:16>(v7127)
  t451 = extract<15:8>(v7127)
  t452 = extract<63:56>(v7318)
  t453 = extract<55:48>(v7318)
  t454 = extract<47:40>(v7318)
  t455 = extract<39:32>(v7318)
  t456 = extract<31:24>(v7318)
  t457 = extract<23:16>(v7318)
  t458 = extract<15:8>(v7318)
  t459 = extract<63:56>(v7308)
  t460 = extract<55:48>(v7308)
  t461 = extract<47:40>(v7308)
  t462 = extract<39:32>(v7308)
  t463 = extract<31:24>(v7308)
  t464 = extract<23:16>(v7308)
  t465 = extract<15:8>(v7308)
  t466 = extract<63:56>(v7274)
  t467 = extract<55:48>(v7274)
  t468 = extract<47:40>(v7274)
  t469 = extract<39:32>(v7274)
  t470 = extract<31:24>(v7274)
  t471 = extract<23:16>(v7274)
  t472 = extract<15:8>(v7274)
  t473 = (v7330 & v7449)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822605a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182270a52: mov rbp, rsp
    rbp = v2770;

    // 0x182270a5c: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x182270a61: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x182270a70: sub rdx, r13
    rdx = t1;

    // 0x182270a8c: mov r9, rcx
    r9 = v2834;

    // 0x182270abb: setb dil
    rdi = t2;

    // 0x182270acd: mov r8, rax
    r8 = v2879;

    // 0x182270ad7: mov rcx, r8
    rcx = v2908;

    // 0x182270ade: mov r15, r8
    r15 = v2908;

    // 0x182270af2: mov r11, rax
    r11 = v2879;

    // 0x182270afc: mov rcx, r11
    rcx = v2948;

    // 0x182270b03: mov rbx, r11
    rbx = v2948;

    // 0x182270b35: mov r10, rax
    r10 = v2879;

    // 0x182270b46: mov rcx, r10
    rcx = v3037;

    // 0x182270b4d: mov r11, r10
    r11 = v3037;

    // 0x182270b5a: mov ecx, edi
    rcx = t3;

    // 0x182270b5c: or cl, r9b
    rcx = t4;

    // 0x182270b90: mov r10, rax
    r10 = v2879;

    // 0x182270b9a: mov rcx, r10
    rcx = v3147;

    // 0x182270ba1: mov r11, r10
    r11 = v3147;

    // 0x182270bd3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x182270bde: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x182270bea: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182270bf3: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182270bff: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182270c08: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x182270c17: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x182270c23: mov rbx, qword ptr [r12 + 0x148]
    rbx = v2484;

    // 0x182270c32: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x182270c3e: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x182270c4a: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x182270c52: mov r11, qword ptr [r12 + 0x68]
    r11 = v2050;

    // 0x182270c57: mov rdi, qword ptr [r12 + 0x118]
    rdi = v2058;

    // 0x182270c5f: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x182270c8d: mov r13, rbx
    r13 = v3317;

    // 0x182270c93: mov r8, r13
    r8 = v3399;

    // 0x182270cb7: add r11, r13
    r11 = t5;

    // 0x182270cba: mov rax, r13
    rax = v3448;

    // 0x182270cd5: lea r13, [r11 + rbx]
    r13 = t6;

    // 0x182270ce4: sub rax, r13
    rax = v3464;

    // 0x182270cee: add rdi, rax
    rdi = t7;

    // 0x182270cf8: add rsi, r8
    rsi = t8;

    // 0x182270d11: or rcx, rdx
    rcx = v3370;

    // 0x182270d2b: mov r11, r10
    r11 = v3356;

    // 0x182270d3b: mov rdx, rdi
    rdx = v3638;

    // 0x182270d41: mov r9, qword ptr [rbp - 0x18]
    r9 = v3103;

    // 0x182270d4d: mov rcx, rdi
    rcx = v3638;

    // 0x182270d50: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3239;

    // 0x182270d57: sub rcx, rsi
    rcx = t9;

    // 0x182270d97: mov rcx, rdi
    rcx = v3638;

    // 0x182270d9d: mov rdx, rcx
    rdx = v3746;

    // 0x182270db7: mov rax, r11
    rax = v3620;

    // 0x182270dba: add r8, r10
    r8 = v3778;

    // 0x182270deb: mov r13, r14
    r13 = v2794;

    // 0x182270e3b: imul r8, rdx
    r8 = v3900;

    // 0x182270e5f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2866;

    // 0x182270e63: imul r11, rsi
    r11 = v3939;

    // 0x182270e99: add r8, r14
    r8 = v4007;

    // 0x182270ea9: mov r11, qword ptr [rbp - 0x40]
    r11 = v3343;

    // 0x182270ece: add r11, r14
    r11 = v4058;

    // 0x182270f02: imul rcx, r10
    rcx = v4110;

    // 0x182270f1a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3278;

    // 0x182270f1e: mov r8, rdi
    r8 = v3638;

    // 0x182270f21: sub r8, rsi
    r8 = t10;

    // 0x182270f24: mov rcx, r9
    rcx = v3650;

    // 0x182270f3c: sub r8, rdi
    r8 = t11;

    // 0x182270f49: add rcx, r8
    rcx = t12;

    // 0x182270f50: add rdi, rsi
    rdi = t13;

    // 0x182270f53: add rdi, rcx
    rdi = v4211;

    // 0x182270f67: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2879;

    // 0x182270f75: mov rcx, rdi
    rcx = v4249;

    // 0x182270f7c: mov r10, rdi
    r10 = v4249;

    // 0x182270fa7: mov r11, rax
    r11 = v4149;

    // 0x182270faa: xor r11, r10
    r11 = v4306;

    // 0x182270fb1: mov rcx, r11
    rcx = v4317;

    // 0x182270fb8: mov r9, r11
    r9 = v4317;

    // 0x182270fcc: mov r14, rax
    r14 = v4149;

    // 0x182270fcf: xor r14, rbx
    r14 = v4346;

    // 0x182270fd6: mov rcx, r14
    rcx = v4357;

    // 0x182270fdd: mov rdi, r14
    rdi = v4357;

    // 0x18227100f: mov r8, rax
    r8 = v4149;

    // 0x182271012: mov r10, rax
    r10 = v4149;

    // 0x182271015: xor r10, r9
    r10 = v4424;

    // 0x18227101c: mov rcx, r10
    rcx = v4437;

    // 0x182271023: mov rbx, r10
    rbx = v4437;

    // 0x18227105f: sub r10, rsi
    r10 = v4517;

    // 0x182271062: imul r10, rax
    r10 = v4519;

    // 0x182271076: mov r11, r8
    r11 = v4426;

    // 0x182271080: xor r11, r9
    r11 = v4540;

    // 0x182271087: mov rcx, r11
    rcx = v4562;

    // 0x18227108e: mov r14, r11
    r14 = v4562;

    // 0x1822710cc: mov r9, r8
    r9 = v4426;

    // 0x1822710cf: xor r9, rdx
    r9 = v4650;

    // 0x1822710d6: mov rcx, r9
    rcx = v4661;

    // 0x1822710dd: mov r11, r9
    r11 = v4661;

    // 0x1822710f1: add r10, rsi
    r10 = v4527;

    // 0x18227110f: add r12, r10
    r12 = v4708;

    // 0x18227111c: mov rax, qword ptr [rbp - 0x28]
    rax = v3304;

    // 0x182271120: mov rdi, rax
    rdi = v4759;

    // 0x182271123: xor rdi, rsi
    rdi = t14;

    // 0x182271126: imul rdi, rsi
    rdi = t15;

    // 0x18227112a: mov rcx, rdi
    rcx = v4770;

    // 0x18227112d: shr rcx, 0x3c
    rcx = t16;

    // 0x182271131: mov rdx, rdi
    rdx = v4770;

    // 0x182271134: shr rdx, 0x20
    rdx = t17;

    // 0x182271138: shr rdx, cl
    rdx = t18;

    // 0x182271145: mov r11, rax
    r11 = v4759;

    // 0x182271148: xor r11, r10
    r11 = t19;

    // 0x18227114b: imul r11, r10
    r11 = t20;

    // 0x18227114f: mov rcx, r11
    rcx = v4810;

    // 0x182271152: shr rcx, 0x3c
    rcx = t21;

    // 0x182271156: mov rbx, r11
    rbx = v4810;

    // 0x182271159: shr rbx, 0x20
    rbx = t22;

    // 0x18227115d: shr rbx, cl
    rbx = t23;

    // 0x182271160: xor rdx, rdi
    rdx = t24;

    // 0x182271163: imul rdx, rsi
    rdx = t25;

    // 0x182271167: xor rbx, r11
    rbx = t26;

    // 0x18227116a: imul rbx, r10
    rbx = t27;

    // 0x18227116e: xor rbx, rdx
    rbx = t28;

    // 0x18227117b: xor rsi, rbx
    rsi = t29;

    // 0x182271188: mov r10, rax
    r10 = v4759;

    // 0x18227118b: mov r8, rax
    r8 = v4759;

    // 0x18227118e: xor r10, rdi
    r10 = t30;

    // 0x182271191: imul r10, rdi
    r10 = t31;

    // 0x182271195: mov rcx, r10
    rcx = v4890;

    // 0x182271198: shr rcx, 0x3c
    rcx = t32;

    // 0x18227119c: mov r11, r10
    r11 = v4890;

    // 0x18227119f: shr r11, 0x20
    r11 = t33;

    // 0x1822711a3: shr r11, cl
    r11 = t34;

    // 0x1822711a6: xor r11, r10
    r11 = t35;

    // 0x1822711a9: imul r11, rdi
    r11 = t36;

    // 0x1822711ad: xor r11, rdx
    r11 = t37;

    // 0x1822711ba: xor rdi, r11
    rdi = t38;

    // 0x1822711bd: mov r9, qword ptr [rbp - 0x10]
    r9 = v2866;

    // 0x1822711df: imul r11, rax
    r11 = v4970;

    // 0x1822711e3: or rdi, rsi
    rdi = t39;

    // 0x1822711ed: sete bl
    rbx = t40;

    // 0x1822711fa: mov rdi, r8
    rdi = v4881;

    // 0x1822711fd: mov r14, r8
    r14 = v4881;

    // 0x182271200: xor rdi, rsi
    rdi = t41;

    // 0x182271203: imul rdi, rsi
    rdi = t42;

    // 0x182271207: mov rcx, rdi
    rcx = v5028;

    // 0x18227120a: shr rcx, 0x3c
    rcx = t43;

    // 0x18227120e: mov r10, rdi
    r10 = v5028;

    // 0x182271211: shr r10, 0x20
    r10 = t44;

    // 0x182271215: shr r10, cl
    r10 = t45;

    // 0x182271218: and bl, r9b
    rbx = t46;

    // 0x18227121b: xor r10, rdi
    r10 = t47;

    // 0x18227121e: imul r10, rsi
    r10 = t48;

    // 0x182271222: xor r10, rdx
    r10 = t49;

    // 0x18227122f: xor rax, r10
    rax = t50;

    // 0x18227123f: sete r8b
    r8 = t51;

    // 0x182271243: movzx eax, bl
    rax = t52;

    // 0x182271246: and r8d, eax
    r8 = t53;

    // 0x182271257: mov rsi, r14
    rsi = v5019;

    // 0x18227125a: xor rsi, rax
    rsi = t54;

    // 0x18227125d: imul rsi, rax
    rsi = t55;

    // 0x182271261: mov rcx, rsi
    rcx = v5140;

    // 0x182271264: shr rcx, 0x3c
    rcx = t56;

    // 0x182271268: mov rdi, rsi
    rdi = v5140;

    // 0x18227126b: shr rdi, 0x20
    rdi = t57;

    // 0x18227126f: shr rdi, cl
    rdi = t58;

    // 0x182271272: xor rdi, rsi
    rdi = t59;

    // 0x182271275: imul rdi, rax
    rdi = t60;

    // 0x182271279: xor rdi, rdx
    rdi = t61;

    // 0x182271283: mov rax, rdi
    rax = v5180;

    // 0x182271286: sub rax, r12
    rax = t62;

    // 0x182271289: sub rax, r11
    rax = t63;

    // 0x182271296: add r9, rax
    r9 = t64;

    // 0x1822712a3: mov r15, qword ptr [rbp - 0x40]
    r15 = v3343;

    // 0x1822712a7: mov rax, r15
    rax = v5228;

    // 0x1822712aa: xor rax, rdi
    rax = v5226;

    // 0x1822712b1: mov rcx, rax
    rcx = v5239;

    // 0x1822712b8: mov rdx, rax
    rdx = v5239;

    // 0x1822712cf: mov rbx, r15
    rbx = v5228;

    // 0x1822712d2: xor rbx, r10
    rbx = v5275;

    // 0x1822712d9: mov rcx, rbx
    rcx = v5286;

    // 0x1822712e0: mov rsi, rbx
    rsi = v5286;

    // 0x182271302: mov r10, r15
    r10 = v5228;

    // 0x182271305: mov r14, r15
    r14 = v5228;

    // 0x182271308: xor r10, rax
    r10 = v5337;

    // 0x18227130f: mov rcx, r10
    rcx = v5350;

    // 0x182271316: mov rbx, r10
    rbx = v5350;

    // 0x182271344: imul r9, r8
    r9 = t65;

    // 0x18227134b: mov rax, qword ptr [rbp - 0x38]
    rax = v2834;

    // 0x182271351: lea rdx, [r11 + r9]
    rdx = t66;

    // 0x182271355: add rdx, r12
    rdx = t67;

    // 0x182271362: sub rdi, rdx
    rdi = t68;

    // 0x182271383: xor r14, r10
    r14 = v5483;

    // 0x18227138a: mov rcx, r14
    rcx = v5492;

    // 0x182271391: mov r15, r14
    r15 = v5492;

    // 0x1822713b7: mov r15, rax
    r15 = v5556;

    // 0x1822713ba: mov r13, qword ptr [rbp - 0x60]
    r13 = v4632;

    // 0x1822713be: mov r14, qword ptr [rbp - 0x88]
    r14 = v4499;

    // 0x1822713c5: or r13, r14
    r13 = v5562;

    // 0x1822713cf: mov r10, qword ptr [rbp - 0x68]
    r10 = v3330;

    // 0x1822713d3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3304;

    // 0x1822713d7: sub r10, rcx
    r10 = t69;

    // 0x1822713e3: lea rax, [r10 + rcx]
    rax = v5584;

    // 0x1822713eb: mov r8, qword ptr [rbp - 0x70]
    r8 = v3252;

    // 0x1822713ef: sub r8, rax
    r8 = t70;

    // 0x1822713f2: imul r8, r13
    r8 = v5624;

    // 0x1822713fa: add r10, r8
    r10 = v5632;

    // 0x1822713fd: neg r10
    r10 = t71;

    // 0x182271400: mov r8, r10
    r8 = v5655;

    // 0x182271403: sub r8, rcx
    r8 = t72;

    // 0x182271406: mov rax, qword ptr [rbp - 0x48]
    rax = v4165;

    // 0x18227140a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3278;

    // 0x18227140e: add r8, qword ptr [rax + rcx]
    r8 = t73;

    // 0x182271420: mov rax, qword ptr [rbp - 0x78]
    rax = v3515;

    // 0x182271424: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4219;

    // 0x18227142b: add rax, qword ptr [rcx + r8]
    rax = v5698;

    // 0x182271443: mov r13, qword ptr [rbp - 0x40]
    r13 = v3343;

    // 0x182271447: xor r13, rbx
    r13 = v5730;

    // 0x18227144e: mov rcx, r13
    rcx = v5741;

    // 0x182271455: mov rax, r13
    rax = v5741;

    // 0x18227146f: sub rax, r9
    rax = t74;

    // 0x182271472: sub rax, rdi
    rax = v5804;

    // 0x18227147f: add rcx, rax
    rcx = t75;

    // 0x182271482: add rdx, qword ptr [rbp - 0xb0]
    rdx = t76;

    // 0x182271489: add rdx, rdi
    rdx = v5830;

    // 0x182271496: add rax, rdx
    rax = t77;

    // 0x18227149d: mov r13, r15
    r13 = v5723;

    // 0x1822714a0: add rax, rcx
    rax = v5848;

    // 0x1822714b1: mov r15, qword ptr [rbp - 0x80]
    r15 = v3835;

    // 0x1822714b8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3379;

    // 0x1822714e0: mov rbx, rax
    rbx = v5922;

    // 0x1822714f1: mov rax, qword ptr [rbp - 0x90]
    rax = v3239;

    // 0x1822714f8: add rax, rcx
    rax = t78;

    // 0x1822714fb: add rax, qword ptr [rbp - 0xa8]
    rax = t79;

    // 0x182271502: mov r9, r14
    r9 = v5562;

    // 0x182271509: or r9, qword ptr [rbp - 0x60]
    r9 = v5965;

    // 0x18227150d: mov r11, qword ptr [rbp - 0x20]
    r11 = v3208;

    // 0x182271511: mov rsi, r11
    rsi = v5979;

    // 0x182271514: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5111;

    // 0x182271518: or rsi, rcx
    rsi = v5983;

    // 0x18227151b: or rsi, r9
    rsi = t80;

    // 0x18227151e: mov r14, rsi
    r14 = v5992;

    // 0x182271521: imul r14, rax
    r14 = t81;

    // 0x182271525: mov rdx, r8
    rdx = v5904;

    // 0x182271528: sub rdx, r14
    rdx = t82;

    // 0x18227152b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5450;

    // 0x182271533: sub rax, r14
    rax = t83;

    // 0x182271536: sub rax, rdx
    rax = v6021;

    // 0x182271539: add r14, rbx
    r14 = t84;

    // 0x18227153c: add r14, rdx
    r14 = v6037;

    // 0x182271543: add r14, rax
    r14 = v6045;

    // 0x182271546: mov rax, qword ptr [rbp - 0x100]
    rax = v3265;

    // 0x18227154d: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3291;

    // 0x182271554: sub rax, rbx
    rax = t85;

    // 0x182271557: mov rdx, r11
    rdx = v5979;

    // 0x18227155e: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2879;

    // 0x182271565: sub r12, rbx
    r12 = t86;

    // 0x182271568: sub r12, rdx
    r12 = v6085;

    // 0x18227156b: imul r12, r9
    r12 = v6093;

    // 0x18227156f: lea r9, [rdx + rbx]
    r9 = v6067;

    // 0x182271573: add rdx, r12
    rdx = v6101;

    // 0x182271576: add r12, r9
    r12 = t87;

    // 0x182271579: sub rax, rdx
    rax = t88;

    // 0x18227157c: imul rcx, rax
    rcx = t89;

    // 0x182271580: add rdx, rcx
    rdx = t90;

    // 0x182271583: sub rax, rcx
    rax = t91;

    // 0x182271586: add r12, rcx
    r12 = t92;

    // 0x182271589: neg rdx
    rdx = t93;

    // 0x182271590: sub rax, rdx
    rax = v6143;

    // 0x182271593: add r12, rdx
    r12 = v6151;

    // 0x18227159a: add r12, rax
    r12 = v6179;

    // 0x18227159d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2792;

    // 0x1822715ae: add rbx, rax
    rbx = t94;

    // 0x1822715b1: add rbx, qword ptr [rbp - 0xf0]
    rbx = t95;

    // 0x1822715c5: mov rax, qword ptr [rbp - 0x108]
    rax = v3430;

    // 0x1822715f0: imul rsi, rbx
    rsi = t96;

    // 0x1822715f4: mov r11, rdx
    r11 = v6240;

    // 0x1822715f7: sub r11, rsi
    r11 = t97;

    // 0x1822715fe: sub rbx, rsi
    rbx = t98;

    // 0x182271601: sub rbx, r11
    rbx = v6284;

    // 0x182271604: add rsi, r9
    rsi = t99;

    // 0x182271607: add rsi, r11
    rsi = v6300;

    // 0x18227160e: mov rcx, r13
    rcx = v5860;

    // 0x182271611: add rsi, rbx
    rsi = v6308;

    // 0x182271614: mov r11, qword ptr [rbp - 0x118]
    r11 = v3534;

    // 0x18227161b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5564;

    // 0x182271622: imul r11, r15
    r11 = v6330;

    // 0x182271626: mov rax, qword ptr [rbp - 0x78]
    rax = v5702;

    // 0x18227162a: sub rax, r11
    rax = t100;

    // 0x18227162d: add r11, qword ptr [rbp - 0x128]
    r11 = v6334;

    // 0x182271634: imul rax, qword ptr [rbp - 0x18]
    rax = v6340;

    // 0x182271639: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3456;

    // 0x182271640: sub rbx, r11
    rbx = t101;

    // 0x182271643: sub rbx, rax
    rbx = t102;

    // 0x182271650: add rbx, r13
    rbx = t103;

    // 0x182271653: sub rdx, r11
    rdx = t104;

    // 0x182271656: add r11, r9
    r11 = t105;

    // 0x182271659: sub rdx, rax
    rdx = t106;

    // 0x18227165c: add r11, rax
    r11 = t107;

    // 0x18227165f: mov r9, rbx
    r9 = v6380;

    // 0x182271662: imul r9, qword ptr [rbp - 0x10]
    r9 = t108;

    // 0x182271667: sub rdx, r9
    rdx = t109;

    // 0x18227166a: sub rbx, r9
    rbx = t110;

    // 0x18227166d: add r11, r9
    r11 = t111;

    // 0x182271674: sub rbx, rdx
    rbx = v6434;

    // 0x182271677: add r11, rdx
    r11 = v6442;

    // 0x18227167e: mov rdi, rcx
    rdi = v6320;

    // 0x182271681: add r11, rbx
    r11 = v6462;

    // 0x182271684: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3553;

    // 0x182271695: lea r9, [rbx + rcx]
    r9 = t112;

    // 0x18227169e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3409;

    // 0x1822716a5: mov rax, qword ptr [rbp - 0x120]
    rax = v3798;

    // 0x1822716af: sub rdx, r9
    rdx = v6494;

    // 0x1822716b2: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4426;

    // 0x1822716b9: add r13, rcx
    r13 = v6486;

    // 0x1822716bf: imul r13, r15
    r13 = v6524;

    // 0x1822716c3: sub rax, r9
    rax = v6498;

    // 0x1822716d6: add r13, r9
    r13 = v6532;

    // 0x1822716d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4978;

    // 0x1822716dd: imul rdx, rcx
    rdx = v6554;

    // 0x1822716e1: mov r9, rbx
    r9 = v6484;

    // 0x1822716e4: sub r9, r13
    r9 = t113;

    // 0x1822716e7: sub r9, rdx
    r9 = t114;

    // 0x1822716f4: add r9, rax
    r9 = t115;

    // 0x182271701: add r13, rdx
    r13 = v6572;

    // 0x182271704: mov rax, r9
    rax = v6596;

    // 0x182271707: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5111;

    // 0x18227170b: imul rax, rbx
    rax = t116;

    // 0x18227170f: sub r8, rax
    r8 = t117;

    // 0x182271712: sub r9, rax
    r9 = t118;

    // 0x182271715: add r13, rax
    r13 = t119;

    // 0x182271718: mov r15, qword ptr [rbp - 0x58]
    r15 = v5450;

    // 0x182271720: sub r9, r8
    r9 = v6652;

    // 0x182271723: add r13, r8
    r13 = v6660;

    // 0x18227172e: add r13, r9
    r13 = v6682;

    // 0x182271731: mov r8, qword ptr [rbp - 0x70]
    r8 = v5632;

    // 0x182271735: add r8, qword ptr [rbp - 0x38]
    r8 = t120;

    // 0x182271739: mov rax, qword ptr [rbp - 0x28]
    rax = v5677;

    // 0x18227173d: imul rax, rcx
    rax = v6723;

    // 0x182271741: sub r10, rax
    r10 = t121;

    // 0x182271744: add r8, rax
    r8 = t122;

    // 0x182271747: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5586;

    // 0x18227174b: add rdx, r10
    rdx = t123;

    // 0x18227174e: mov rax, rdx
    rax = v6747;

    // 0x182271751: imul rax, rbx
    rax = t124;

    // 0x182271755: sub r10, rax
    r10 = t125;

    // 0x182271758: sub rdx, rax
    rdx = t126;

    // 0x18227175b: add r8, rax
    r8 = t127;

    // 0x182271762: sub rdx, r10
    rdx = v6769;

    // 0x182271765: add r8, r10
    r8 = v6777;

    // 0x18227176c: add r8, rdx
    r8 = v6797;

    // 0x18227176f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3343;

    // 0x182271787: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3835;

    // 0x18227178f: mov bl, byte ptr [rbp - 1]
    rbx = t128;

    // 0x182271794: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5084;

    // 0x18227179b: or rdi, qword ptr [rbp - 0xd0]
    rdi = t129;

    // 0x1822717a2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2673;

    // 0x1822717a9: mov r15, qword ptr [rbp - 0x30]
    r15 = v5862;

    // 0x1822717ce: mov r12, rdi
    r12 = v6861;

    // 0x1822717d1: setne cl
    rcx = t130;

    // 0x1822717de: mov r14, qword ptr [rbp - 0x20]
    r14 = v3208;

    // 0x1822717f0: add rsi, rdi
    rsi = v6954;

    // 0x1822717f3: imul rsi, qword ptr [rbp - 0x88]
    rsi = v6956;

    // 0x182271810: sub rdi, r8
    rdi = v6968;

    // 0x182271820: imul r9, qword ptr [rbp - 0x18]
    r9 = v7000;

    // 0x182271835: imul r10, qword ptr [rbp - 0x10]
    r10 = t131;

    // 0x18227183a: or cl, bl
    rcx = t130;

    // 0x18227183c: and cl, dl
    rcx = t132;

    // 0x18227183e: sub rdi, r10
    rdi = t133;

    // 0x18227184b: add rdx, rdi
    rdx = t134;

    // 0x18227184e: mov r11, qword ptr [rbp - 0x58]
    r11 = v5450;

    // 0x182271859: or bl, cl
    rbx = t135;

    // 0x18227185b: movzx ecx, bl
    rcx = t136;

    // 0x18227185e: mov r11, qword ptr [rbp - 0x48]
    r11 = v6474;

    // 0x182271862: or rcx, r11
    rcx = v7083;

    // 0x182271865: imul rcx, rax
    rcx = t137;

    // 0x182271869: add rcx, qword ptr [rbp - 0x150]
    rcx = t138;

    // 0x182271889: add rax, qword ptr [rbp - 0xe0]
    rax = t139;

    // 0x1822718a6: sub rdi, rdx
    rdi = v7048;

    // 0x1822718b3: add rcx, rdi
    rcx = t140;

    // 0x1822718ba: add rax, qword ptr [rbp - 0x140]
    rax = v3786;

    // 0x1822718c4: add rax, r8
    rax = v7182;

    // 0x1822718ca: add rax, r10
    rax = t141;

    // 0x1822718cd: add rax, rdx
    rax = v7206;

    // 0x1822718d0: add rax, rcx
    rax = v7214;

    // 0x1822718dd: add rcx, rax
    rcx = t142;

    // 0x1822718e0: add rcx, r15
    rcx = t143;

    // 0x1822718ea: pop rbp
    rbp = v2057;

    // 0x18221f051: mov rsp, r12
    rsp = v6942;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6057;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6191;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6322;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6476;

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
    rcx = v6705;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6809;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7098;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7328;

    // 0x18005c632: mov rsi, rdx
    rsi = v7282;

    // 0x18005c635: imul rsi, r11
    rsi = t144;

    // 0x18005c639: mov rax, rsi
    rax = v7394;

    // 0x18005c63c: shr rax, 0x20
    rax = t145;

    // 0x18005c640: mov rcx, rsi
    rcx = v7394;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t146;

    // 0x18005c647: shr rax, cl
    rax = t147;

    // 0x18005c64a: xor rax, rsi
    rax = t148;

    // 0x18005c64d: imul rax, r11
    rax = t149;

    // 0x18005c651: xor rax, rdx
    rax = t150;

    // 0x18005c65e: imul rdx, rax
    rdx = t151;

    // 0x18005c66c: xor rcx, rdx
    rcx = t152;

    // 0x18005c67e: imul rax, rdx
    rax = t153;

    // 0x18005c68c: xor rsi, rax
    rsi = t154;

    // 0x18005c68f: mov r11, rcx
    r11 = v7449;

    // 0x18005c697: mov rax, r11
    rax = v7479;

    // 0x18005c69a: mul r10
    rax = t155;
    rdx = t156;

    // 0x18005c69d: div r8
    rax = t157;
    rdx = t158;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee6f = t166;
    *(uint8_t*)0x7fff001fee6e = t167;
    *(uint8_t*)0x7fff001fee6d = t168;
    *(uint8_t*)0x7fff001fee6c = t169;
    *(uint8_t*)0x7fff001fee6b = t170;
    *(uint8_t*)0x7fff001fee6a = t171;
    *(uint8_t*)0x7fff001fee69 = t172;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t173;
    *(uint8_t*)0x7fff001fee76 = t174;
    *(uint8_t*)0x7fff001fee75 = t175;
    *(uint8_t*)0x7fff001fee74 = t176;
    *(uint8_t*)0x7fff001fee73 = t177;
    *(uint8_t*)0x7fff001fee72 = t178;
    *(uint8_t*)0x7fff001fee71 = t179;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t180;
    *(uint8_t*)0x7fff001fee7e = t181;
    *(uint8_t*)0x7fff001fee7d = t182;
    *(uint8_t*)0x7fff001fee7c = t183;
    *(uint8_t*)0x7fff001fee7b = t184;
    *(uint8_t*)0x7fff001fee7a = t185;
    *(uint8_t*)0x7fff001fee79 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feeaf = t194;
    *(uint8_t*)0x7fff001feeae = t195;
    *(uint8_t*)0x7fff001feead = t196;
    *(uint8_t*)0x7fff001feeac = t197;
    *(uint8_t*)0x7fff001feeab = t198;
    *(uint8_t*)0x7fff001feeaa = t199;
    *(uint8_t*)0x7fff001feea9 = t200;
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
    *(uint8_t*)0x7fff001fef1f = t201;
    *(uint8_t*)0x7fff001fef1e = t202;
    *(uint8_t*)0x7fff001fef1d = t203;
    *(uint8_t*)0x7fff001fef1c = t204;
    *(uint8_t*)0x7fff001fef1b = t205;
    *(uint8_t*)0x7fff001fef1a = t206;
    *(uint8_t*)0x7fff001fef19 = t207;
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
    *(uint8_t*)0x7fff001fef5f = t208;
    *(uint8_t*)0x7fff001fef5e = t209;
    *(uint8_t*)0x7fff001fef5d = t210;
    *(uint8_t*)0x7fff001fef5c = t211;
    *(uint8_t*)0x7fff001fef5b = t212;
    *(uint8_t*)0x7fff001fef5a = t213;
    *(uint8_t*)0x7fff001fef59 = t214;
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
    *(uint8_t*)0x7fff001fef77 = t215;
    *(uint8_t*)0x7fff001fef76 = t216;
    *(uint8_t*)0x7fff001fef75 = t217;
    *(uint8_t*)0x7fff001fef74 = t218;
    *(uint8_t*)0x7fff001fef73 = t219;
    *(uint8_t*)0x7fff001fef72 = t220;
    *(uint8_t*)0x7fff001fef71 = t221;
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
    *(uint8_t*)0x7fff001fefa7 = t222;
    *(uint8_t*)0x7fff001fefa6 = t223;
    *(uint8_t*)0x7fff001fefa5 = t224;
    *(uint8_t*)0x7fff001fefa4 = t225;
    *(uint8_t*)0x7fff001fefa3 = t226;
    *(uint8_t*)0x7fff001fefa2 = t227;
    *(uint8_t*)0x7fff001fefa1 = t228;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t229;
    *(uint8_t*)0x7fff001fefae = t230;
    *(uint8_t*)0x7fff001fefad = t231;
    *(uint8_t*)0x7fff001fefac = t232;
    *(uint8_t*)0x7fff001fefab = t233;
    *(uint8_t*)0x7fff001fefaa = t234;
    *(uint8_t*)0x7fff001fefa9 = t235;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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

    // 0x18221cae0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822605b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822605c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182270a51: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182270a73: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t236;
    *(uint8_t*)0x7fff001fed26 = t237;
    *(uint8_t*)0x7fff001fed25 = t238;
    *(uint8_t*)0x7fff001fed24 = t239;
    *(uint8_t*)0x7fff001fed23 = t240;
    *(uint8_t*)0x7fff001fed22 = t241;
    *(uint8_t*)0x7fff001fed21 = t242;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x182270a86: cmp r14, rax
    *(bytes<0>*)<sym> = 0xde937d50c9efe3ca;

    // 0x182270a8f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2834;

    // 0x182270a9f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x441b56f8de2ea2c;

    // 0x182270aa5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x182270ab8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x441b56f8de2ea2b;

    // 0x182270abf: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x182270b38: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v2879;

    // 0x182270b5a: mov ecx, edi
    *(bytes<0>*)<sym> = t243;

    // 0x182270b76: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3103;

    // 0x182270bbf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdf2b5c221eb41593;

    // 0x182270bcf: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3208;

    // 0x182270bd7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf3;
    *(uint8_t*)0x7fff001fed86 = 0x61;
    *(uint8_t*)0x7fff001fed85 = 0x5a;
    *(uint8_t*)0x7fff001fed84 = 0xcd;
    *(uint8_t*)0x7fff001fed83 = 0x49;
    *(uint8_t*)0x7fff001fed82 = 0x9e;
    *(uint8_t*)0x7fff001fed81 = 0x8a;
    *(uint64_t*)0x7fff001fed80 = v3226;

    // 0x182270be3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t244;
    *(uint8_t*)0x7fff001feda6 = t245;
    *(uint8_t*)0x7fff001feda5 = t246;
    *(uint8_t*)0x7fff001feda4 = t247;
    *(uint8_t*)0x7fff001feda3 = t248;
    *(uint8_t*)0x7fff001feda2 = t249;
    *(uint8_t*)0x7fff001feda1 = t250;
    *(uint64_t*)0x7fff001feda0 = v3239;

    // 0x182270bef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t251;
    *(uint8_t*)0x7fff001fedc6 = t252;
    *(uint8_t*)0x7fff001fedc5 = t253;
    *(uint8_t*)0x7fff001fedc4 = t254;
    *(uint8_t*)0x7fff001fedc3 = t255;
    *(uint8_t*)0x7fff001fedc2 = t256;
    *(uint8_t*)0x7fff001fedc1 = t257;
    *(uint64_t*)0x7fff001fedc0 = v3252;

    // 0x182270bf8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t258;
    *(uint8_t*)0x7fff001fed36 = t259;
    *(uint8_t*)0x7fff001fed35 = t260;
    *(uint8_t*)0x7fff001fed34 = t261;
    *(uint8_t*)0x7fff001fed33 = t262;
    *(uint8_t*)0x7fff001fed32 = t263;
    *(uint8_t*)0x7fff001fed31 = t264;
    *(uint64_t*)0x7fff001fed30 = v3265;

    // 0x182270c04: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t265;
    *(uint8_t*)0x7fff001fee06 = t266;
    *(uint8_t*)0x7fff001fee05 = t267;
    *(uint8_t*)0x7fff001fee04 = t268;
    *(uint8_t*)0x7fff001fee03 = t269;
    *(uint8_t*)0x7fff001fee02 = t270;
    *(uint8_t*)0x7fff001fee01 = t271;
    *(uint64_t*)0x7fff001fee00 = v3278;

    // 0x182270c10: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t272;
    *(uint8_t*)0x7fff001fed3e = t273;
    *(uint8_t*)0x7fff001fed3d = t274;
    *(uint8_t*)0x7fff001fed3c = t275;
    *(uint8_t*)0x7fff001fed3b = t276;
    *(uint8_t*)0x7fff001fed3a = t277;
    *(uint8_t*)0x7fff001fed39 = t278;
    *(uint64_t*)0x7fff001fed38 = v3291;

    // 0x182270c1f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t279;
    *(uint8_t*)0x7fff001fee0e = t280;
    *(uint8_t*)0x7fff001fee0d = t281;
    *(uint8_t*)0x7fff001fee0c = t282;
    *(uint8_t*)0x7fff001fee0b = t283;
    *(uint8_t*)0x7fff001fee0a = t284;
    *(uint8_t*)0x7fff001fee09 = t285;
    *(uint64_t*)0x7fff001fee08 = v3304;

    // 0x182270c2b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3317;

    // 0x182270c3a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t286;
    *(uint8_t*)0x7fff001fedce = t287;
    *(uint8_t*)0x7fff001fedcd = t288;
    *(uint8_t*)0x7fff001fedcc = t289;
    *(uint8_t*)0x7fff001fedcb = t290;
    *(uint8_t*)0x7fff001fedca = t291;
    *(uint8_t*)0x7fff001fedc9 = t292;
    *(uint64_t*)0x7fff001fedc8 = v3330;

    // 0x182270c46: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3343;

    // 0x182270c89: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3379;

    // 0x182270c99: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x68;
    *(uint8_t*)0x7fff001fed8e = 0x6b;
    *(uint8_t*)0x7fff001fed8d = 0xba;
    *(uint8_t*)0x7fff001fed8c = 0xf3;
    *(uint8_t*)0x7fff001fed8b = 0xdb;
    *(uint8_t*)0x7fff001fed8a = 0xaa;
    *(uint8_t*)0x7fff001fed89 = 0x94;
    *(uint64_t*)0x7fff001fed88 = v3409;

    // 0x182270cad: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x50;
    *(uint8_t*)0x7fff001fed2e = 0xb1;
    *(uint8_t*)0x7fff001fed2d = 0x71;
    *(uint8_t*)0x7fff001fed2c = 0x92;
    *(uint8_t*)0x7fff001fed2b = 0x9c;
    *(uint8_t*)0x7fff001fed2a = 0x1c;
    *(uint8_t*)0x7fff001fed29 = 0xb;
    *(uint64_t*)0x7fff001fed28 = v3430;

    // 0x182270cbd: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xaf;
    *(uint8_t*)0x7fff001fed46 = 0x4e;
    *(uint8_t*)0x7fff001fed45 = 0xe;
    *(uint8_t*)0x7fff001fed44 = 0x6e;
    *(uint8_t*)0x7fff001fed43 = 0x63;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3448;

    // 0x182270cc4: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t293;
    *(uint8_t*)0x7fff001fed06 = t294;
    *(uint8_t*)0x7fff001fed05 = t295;
    *(uint8_t*)0x7fff001fed04 = t296;
    *(uint8_t*)0x7fff001fed03 = t297;
    *(uint8_t*)0x7fff001fed02 = t298;
    *(uint8_t*)0x7fff001fed01 = t299;
    *(uint64_t*)0x7fff001fed00 = v3456;

    // 0x182270cdd: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3492;

    // 0x182270cea: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3515;

    // 0x182270cf1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t300;
    *(uint8_t*)0x7fff001fed1e = t301;
    *(uint8_t*)0x7fff001fed1d = t302;
    *(uint8_t*)0x7fff001fed1c = t303;
    *(uint8_t*)0x7fff001fed1b = t304;
    *(uint8_t*)0x7fff001fed1a = t305;
    *(uint8_t*)0x7fff001fed19 = t306;
    *(uint64_t*)0x7fff001fed18 = v3534;

    // 0x182270cfb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t307;
    *(uint8_t*)0x7fff001fecfe = t308;
    *(uint8_t*)0x7fff001fecfd = t309;
    *(uint8_t*)0x7fff001fecfc = t310;
    *(uint8_t*)0x7fff001fecfb = t311;
    *(uint8_t*)0x7fff001fecfa = t312;
    *(uint8_t*)0x7fff001fecf9 = t313;
    *(uint64_t*)0x7fff001fecf8 = v3553;

    // 0x182270d06: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182270d49: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3c;
    *(uint64_t*)0x18 = v3630;

    // 0x182270d6b: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x4d;
    *(uint8_t*)0x7fff001fecee = 0x3a;
    *(uint8_t*)0x7fff001feced = 0x25;
    *(uint8_t*)0x7fff001fecec = 0x11;
    *(uint8_t*)0x7fff001feceb = 0x86;
    *(uint8_t*)0x7fff001fecea = 0x52;
    *(uint8_t*)0x7fff001fece9 = 0x30;
    *(uint64_t*)0x7fff001fece8 = v3685;

    // 0x182270d7f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xc9;
    *(uint8_t*)0x7fff001fece6 = 0xcd;
    *(uint8_t*)0x7fff001fece5 = 0xd6;
    *(uint8_t*)0x7fff001fece4 = 0x4a;
    *(uint8_t*)0x7fff001fece3 = 0x63;
    *(uint8_t*)0x7fff001fece2 = 0xd;
    *(uint8_t*)0x7fff001fece1 = 0xda;
    *(uint64_t*)0x7fff001fece0 = v3705;

    // 0x182270d86: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7 = 0xc9;
    *(uint8_t*)0x6 = 0xcd;
    *(uint8_t*)0x5 = 0xd6;
    *(uint8_t*)0x4 = 0x4a;
    *(uint8_t*)0x3 = 0x63;
    *(uint8_t*)0x2 = 0xd;
    *(uint8_t*)0x1 = 0xda;
    *(uint64_t*)0x0 = v3705;

    // 0x182270dca: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x67;
    *(uint8_t*)0x7fff001fed16 = 0x95;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0x42;
    *(uint8_t*)0x7fff001fed13 = 0x1d;
    *(uint8_t*)0x7fff001fed12 = 0xb;
    *(uint8_t*)0x7fff001fed11 = 0xbb;
    *(uint64_t*)0x7fff001fed10 = v3798;

    // 0x182270df8: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x11b5e0b42eef0493;

    // 0x182270e0a: cmp r13, r14
    *(bytes<0>*)<sym> = 0x11b5e0b42eef0494;

    // 0x182270e1a: mov qword ptr [r14 + r8], r11
    *(uint8_t*)0x1821d3c87 = 0x0;
    *(uint8_t*)0x1821d3c86 = 0x0;
    *(uint8_t*)0x1821d3c85 = 0x0;
    *(uint8_t*)0x1821d3c84 = 0x0;
    *(uint8_t*)0x1821d3c83 = 0x42;
    *(uint8_t*)0x1821d3c82 = 0xba;
    *(uint8_t*)0x1821d3c81 = 0x80;
    *(uint64_t*)0x1821d3c80 = v3818;

    // 0x182270e8a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xbd;
    *(uint64_t*)0x7fff001fecf0 = v3786;

    // 0x182270edb: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x1821d3c8f = 0x0;
    *(uint8_t*)0x1821d3c8e = 0x0;
    *(uint8_t*)0x1821d3c8d = 0x0;
    *(uint8_t*)0x1821d3c8c = 0x0;
    *(uint8_t*)0x1821d3c8b = 0x2d;
    *(uint8_t*)0x1821d3c8a = 0x3c;
    *(uint8_t*)0x1821d3c89 = 0x8a;
    *(uint64_t*)0x1821d3c88 = v4070;

    // 0x182270f2b: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4165;

    // 0x182270f56: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t314;
    *(uint8_t*)0x7fff001fed76 = t315;
    *(uint8_t*)0x7fff001fed75 = t316;
    *(uint8_t*)0x7fff001fed74 = t317;
    *(uint8_t*)0x7fff001fed73 = t318;
    *(uint8_t*)0x7fff001fed72 = t319;
    *(uint8_t*)0x7fff001fed71 = t320;
    *(uint64_t*)0x7fff001fed70 = v4219;

    // 0x18227104e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4499;

    // 0x182271079: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4426;

    // 0x1822710ae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeece83be05a509c9;

    // 0x1822710be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4632;

    // 0x1822710f7: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1822711c7: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x52;
    *(uint8_t*)0x7fff001fedb6 = 0x13;
    *(uint8_t*)0x7fff001fedb5 = 0xa7;
    *(uint8_t*)0x7fff001fedb4 = 0x69;
    *(uint8_t*)0x7fff001fedb3 = 0x67;
    *(uint8_t*)0x7fff001fedb2 = 0x17;
    *(uint8_t*)0x7fff001fedb1 = 0x23;
    *(uint64_t*)0x7fff001fedb0 = v3835;

    // 0x1822711db: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4978;

    // 0x1822711e6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t321;
    *(uint8_t*)0x7fff001fed66 = t322;
    *(uint8_t*)0x7fff001fed65 = t323;
    *(uint8_t*)0x7fff001fed64 = t324;
    *(uint8_t*)0x7fff001fed63 = t325;
    *(uint8_t*)0x7fff001fed62 = t326;
    *(uint8_t*)0x7fff001fed61 = t327;
    *(uint64_t*)0x7fff001fed60 = v4995;

    // 0x182271232: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t328;
    *(uint8_t*)0x7fff001fed6e = t329;
    *(uint8_t*)0x7fff001fed6d = t330;
    *(uint8_t*)0x7fff001fed6c = t331;
    *(uint8_t*)0x7fff001fed6b = t332;
    *(uint8_t*)0x7fff001fed6a = t333;
    *(uint8_t*)0x7fff001fed69 = t334;
    *(uint64_t*)0x7fff001fed68 = v5084;

    // 0x182271243: movzx eax, bl
    *(bytes<0>*)<sym> = t335;
    *(bytes<0>*)<sym> = t336;

    // 0x182271246: and r8d, eax
    *(bytes<0>*)<sym> = t337;

    // 0x182271249: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
    *(uint64_t*)0x7fff001fee20 = v5111;

    // 0x18227127c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t345;
    *(uint8_t*)0x7fff001fed56 = t346;
    *(uint8_t*)0x7fff001fed55 = t347;
    *(uint8_t*)0x7fff001fed54 = t348;
    *(uint8_t*)0x7fff001fed53 = t349;
    *(uint8_t*)0x7fff001fed52 = t350;
    *(uint8_t*)0x7fff001fed51 = t351;
    *(uint64_t*)0x7fff001fed50 = v5180;

    // 0x182271369: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5450;

    // 0x1822713b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x14875593562fd39;

    // 0x1822713c8: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5564;

    // 0x1822713da: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t352;
    *(uint8_t*)0x7fff001fedce = t353;
    *(uint8_t*)0x7fff001fedcd = t354;
    *(uint8_t*)0x7fff001fedcc = t355;
    *(uint8_t*)0x7fff001fedcb = t356;
    *(uint8_t*)0x7fff001fedca = t357;
    *(uint8_t*)0x7fff001fedc9 = t358;
    *(uint64_t*)0x7fff001fedc8 = v5586;

    // 0x1822713e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t359;
    *(uint8_t*)0x7fff001fedfe = t360;
    *(uint8_t*)0x7fff001fedfd = t361;
    *(uint8_t*)0x7fff001fedfc = t362;
    *(uint8_t*)0x7fff001fedfb = t363;
    *(uint8_t*)0x7fff001fedfa = t364;
    *(uint8_t*)0x7fff001fedf9 = t365;
    *(uint64_t*)0x7fff001fedf8 = v5609;

    // 0x1822713f6: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v5632;

    // 0x182271412: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v5677;

    // 0x18227142f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xc2;
    *(uint8_t*)0x7fff001fedbe = 0x4c;
    *(uint8_t*)0x7fff001fedbd = 0x1;
    *(uint8_t*)0x7fff001fedbc = 0x64;
    *(uint8_t*)0x7fff001fedbb = 0xf7;
    *(uint8_t*)0x7fff001fedba = 0x9b;
    *(uint8_t*)0x7fff001fedb9 = 0x5c;
    *(uint64_t*)0x7fff001fedb8 = v5702;

    // 0x1822714a3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t380;
    *(uint8_t*)0x7fff001fee06 = t381;
    *(uint8_t*)0x7fff001fee05 = t382;
    *(uint8_t*)0x7fff001fee04 = t383;
    *(uint8_t*)0x7fff001fee03 = t384;
    *(uint8_t*)0x7fff001fee02 = t385;
    *(uint8_t*)0x7fff001fee01 = t386;
    *(uint64_t*)0x7fff001fee00 = v5862;

    // 0x1822714e3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xc1;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0xfe;
    *(uint8_t*)0x7fff001fede4 = 0xa2;
    *(uint8_t*)0x7fff001fede3 = 0xf8;
    *(uint8_t*)0x7fff001fede2 = 0x57;
    *(uint8_t*)0x7fff001fede1 = 0x43;
    *(uint64_t*)0x7fff001fede0 = v5922;

    // 0x182271726: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6474;

    // 0x1822717ad: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v6863;

    // 0x1822717b0: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v6057;

    // 0x1822717b4: mov qword ptr [rdi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v6191;

    // 0x1822717b8: mov qword ptr [rdi + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v6322;

    // 0x1822717bc: mov qword ptr [rdi + 0x68], r11
    *(uint8_t*)0x7fff001feeaf = t415;
    *(uint8_t*)0x7fff001feeae = t416;
    *(uint8_t*)0x7fff001feead = t417;
    *(uint8_t*)0x7fff001feeac = t418;
    *(uint8_t*)0x7fff001feeab = t419;
    *(uint8_t*)0x7fff001feeaa = t420;
    *(uint8_t*)0x7fff001feea9 = t421;
    *(uint64_t*)0x7fff001feea8 = v6476;

    // 0x1822717c0: mov qword ptr [rdi + 0x160], r13
    *(uint8_t*)0x7fff001fefa7 = t422;
    *(uint8_t*)0x7fff001fefa6 = t423;
    *(uint8_t*)0x7fff001fefa5 = t424;
    *(uint8_t*)0x7fff001fefa4 = t425;
    *(uint8_t*)0x7fff001fefa3 = t426;
    *(uint8_t*)0x7fff001fefa2 = t427;
    *(uint8_t*)0x7fff001fefa1 = t428;
    *(uint64_t*)0x7fff001fefa0 = v6705;

    // 0x1822717c7: mov qword ptr [rdi + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t429;
    *(uint8_t*)0x7fff001fefae = t430;
    *(uint8_t*)0x7fff001fefad = t431;
    *(uint8_t*)0x7fff001fefac = t432;
    *(uint8_t*)0x7fff001fefab = t433;
    *(uint8_t*)0x7fff001fefaa = t434;
    *(uint8_t*)0x7fff001fefa9 = t435;
    *(uint64_t*)0x7fff001fefa8 = v6809;

    // 0x18227185b: movzx ecx, bl
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x182271870: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t438;
    *(uint8_t*)0x7fff001fefce = t439;
    *(uint8_t*)0x7fff001fefcd = t440;
    *(uint8_t*)0x7fff001fefcc = t441;
    *(uint8_t*)0x7fff001fefcb = t442;
    *(uint8_t*)0x7fff001fefca = t443;
    *(uint8_t*)0x7fff001fefc9 = t444;
    *(uint64_t*)0x7fff001fefc8 = v7098;

    // 0x182271890: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t445;
    *(uint8_t*)0x7fff001fefde = t446;
    *(uint8_t*)0x7fff001fefdd = t447;
    *(uint8_t*)0x7fff001fefdc = t448;
    *(uint8_t*)0x7fff001fefdb = t449;
    *(uint8_t*)0x7fff001fefda = t450;
    *(uint8_t*)0x7fff001fefd9 = t451;
    *(uint64_t*)0x7fff001fefd8 = v7127;

    // 0x18221f054: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x18221f059;

    // 0x18221f061: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x18221f066;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v7318;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v7308;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t466;
    *(uint8_t*)0x7fff001fefe6 = t467;
    *(uint8_t*)0x7fff001fefe5 = t468;
    *(uint8_t*)0x7fff001fefe4 = t469;
    *(uint8_t*)0x7fff001fefe3 = t470;
    *(uint8_t*)0x7fff001fefe2 = t471;
    *(uint8_t*)0x7fff001fefe1 = t472;
    *(uint64_t*)0x7fff001fefe0 = v7274;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7330;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t473;
```
