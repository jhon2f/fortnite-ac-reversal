# Devirtualized pseudocode — chain driver_14040c7fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c7fd` |
| seed | `0xc05889c1cddc266` |
| insns_emulated | `3603` |
| expected_insns | `2661` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3529c7966ea3fba7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 6295 |
| stmts after lifting | 2065 |
| constant-only writes before fold | 1126 |
| constant-only writes after fold  | 1126 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 571 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x3529c7966ea3e74b
   rcx = 0xcb5de11223d1067c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x3529c7966ea3fba9
```

## CSE common sub-expressions

```
    t1 = (v4605 ^ v4601)
    t2 = (v4607 * v4601)
    t3 = (v4618 >> 0x3c)
    t4 = (v4627 >> 0x20)
    t5 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
    t6 = (v4636 ^ v4614)
    t7 = (v4661 * v4601)
    t8 = (v4674 ^ v4672)
    t9 = (v4676 * v4672)
   t10 = (v4687 >> 0x3c)
   t11 = (v4696 >> 0x20)
   t12 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t13 = (v4705 ^ v4683)
   t14 = (v4712 * v4672)
   t15 = (v4668 ^ v4719)
   t16 = (v4730 ^ v4723)
   t17 = (v4741 ^ v4739)
   t18 = (v4743 * v4739)
   t19 = (v4754 >> 0x3c)
   t20 = (v4763 >> 0x20)
   t21 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t22 = (v4772 ^ v4750)
   t23 = (v4779 * v4739)
   t24 = (v4786 ^ v4719)
   t25 = (v4797 ^ v4790)
   t26 = (v4799 | v4732)
   t27 = concat(0x0, ((v4836 == 1) ? 0x1 : 0x0))
   t28 = (v4853 ^ v4851)
   t29 = (v4855 * v4851)
   t30 = (v4866 >> 0x3c)
   t31 = (v4875 >> 0x20)
   t32 = (v4877 >> (zext<64>(extract<7:0>(v4868)) & 0x3f))
   t33 = (v4884 ^ v4862)
   t34 = (v4895 * v4851)
   t35 = (v4902 ^ v4719)
   t36 = (v4913 ^ v4906)
   t37 = concat(0x0, ((v4920 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4937)
   t39 = (v4603 ^ v4958)
   t40 = (v4960 * v4958)
   t41 = (v4971 >> 0x3c)
   t42 = (v4980 >> 0x20)
   t43 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t44 = (v4989 ^ v4967)
   t45 = (v4996 * v4958)
   t46 = (v5003 ^ v4719)
   t47 = (v5025 - v4820)
   t48 = (v5035 + v5027)
   t49 = (v5037 * v4945)
   t50 = (v5116 + v4820)
   t51 = (v5098 - v5120)
   t52 = (v5136 + v5128)
   t53 = (v5120 + v5204)
   t54 = (v5221 - v5219)
   t55 = (v5197 - v5120)
   t56 = (v5248 - v5204)
   t57 = (v5256 - v5244)
   t58 = (v5312 + v5264)
   t59 = (v5689 - v5120)
   t60 = (v5691 - v5204)
   t61 = (v5699 - v5244)
   t62 = (v5707 - v5404)
   t63 = (v5723 + v5715)
   t64 = (v5219 + v3321)
   t65 = (v5733 + v5244)
   t66 = (v5741 + v5404)
   t67 = (v5757 + v5749)
   t68 = zext<?>(v5794)
   t69 = zext<?>(v5799)
   t70 = zext<?>(v5807)
   t71 = zext<?>(v5810)
   t72 = zext<?>(v5818)
   t73 = zext<?>(v5827)
   t74 = zext<?>(v5830)
   t75 = zext<?>(v5838)
   t76 = zext<?>(v5847)
   t77 = zext<?>(v5850)
   t78 = zext<?>(v5859)
   t79 = (v5867 >> 0x1b)
   t80 = zext<?>(v5876)
   t81 = zext<?>(v5879)
   t82 = (v5889 >> 0x1a)
   t83 = zext<?>(v5898)
   t84 = concat(0x0, (((~(v5915) & ~(v5919)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v5931)
   t86 = zext<?>(v5942)
   t87 = zext<?>(v5951)
   t88 = (v5952 << 0x1b)
   t89 = (v5860 | v5962)
   t90 = zext<?>(v5976)
   t91 = zext<?>(v5984)
   t92 = (v5992 >> 0x36)
   t93 = (v6001 >> 0x35)
   t94 = zext<?>(v6010)
   t95 = concat(0x0, (((~(v6027) & ~(v6031)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6035)
   t97 = zext<?>(v6044)
   t98 = concat(0x0, ((v6065 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6069)
  t100 = zext<?>(v6077)
  t101 = zext<?>(v6085)
  t102 = concat(extract<63:16>(v5994), (extract<15:0>(v5994) + zext<?>(v6095)))
  t103 = zext<?>(v6126)
  t104 = (v5969 & v6135)
  t105 = zext<?>(v6144)
  t106 = (v6145 << 0x36)
  t107 = (v6137 | v6153)
  t108 = (v6167 * v6169)
  t109 = (v6171 - v6160)
  t110 = (v6160 + v6185)
  t111 = (v6169 - v6189)
  t112 = (v6197 * v4938)
  t113 = (v6185 + v6205)
  t114 = (v6175 - v6209)
  t115 = (v6225 & v5792)
  t116 = (v6227 + v6227)
  t117 = (v5792 + v6242)
  t118 = (v6244 - v6234)
  t119 = (v6189 + v6205)
  t120 = (v6271 + v6267)
  t121 = (v6246 & v6281)
  t122 = (v6290 >> 0x26)
  t123 = (v6299 >> 0x25)
  t124 = zext<?>(v6308)
  t125 = zext<?>(v6324)
  t126 = (v6248 & v6281)
  t127 = zext<?>(v6348)
  t128 = zext<?>(v6357)
  t129 = (v6358 << 0x26)
  t130 = (v6366 | v6333)
  t131 = (v6380 - v6189)
  t132 = (v6382 - v6205)
  t133 = (v6390 - v6267)
  t134 = (v6217 - v6267)
  t135 = (v6273 + v6416)
  t136 = (v6406 - v6416)
  t137 = (v5792 - v6373)
  t138 = (v6513 | v4831)
  t139 = concat(0x0, ((v6520 == 0) ? 0x1 : 0x0))
  t140 = zext<?>(v6563)
  t141 = zext<?>(v6573)
  t142 = (v6841 * v6672)
  t143 = (v6835 - v6851)
  t144 = (v6855 + v6863)
  t145 = (v6873 - v6816)
  t146 = (v6875 + v6883)
  t147 = (v6867 | v6672)
  t148 = (v6893 | v6833)
  t149 = (v6900 * v6885)
  t150 = (v6816 + v6907)
  t151 = -(v6911)
  t152 = (v6921 + v6883)
  t153 = (v6885 - v6939)
  t154 = (v6943 - v6907)
  t155 = (v6939 + v6911)
  t156 = (v6967 + v6959)
  t157 = (v7008 * v6849)
  t158 = (v7002 + v7016)
  t159 = (v7028 - v7020)
  t160 = (v7038 + v7030)
  t161 = (v7052 - v7020)
  t162 = (v7054 - v7048)
  t163 = (v7074 - v7020)
  t164 = (v7076 - v7048)
  t165 = (v7084 - v7070)
  t166 = (v7100 + v7092)
  t167 = (v7016 + v7004)
  t168 = (v7110 + v7048)
  t169 = (v7118 + v7070)
  t170 = (v7134 + v7126)
  t171 = (v7169 + v5007)
  t172 = (v6855 - v6869)
  t173 = (v7204 + v7196)
  t174 = (v7196 - v7214)
  t175 = (v7226 + v7220)
  t176 = (v7246 + v6851)
  t177 = (v7254 + v6869)
  t178 = (v7262 + v7214)
  t179 = (v7286 + v7278)
  t180 = (v7288 + v5773)
  t181 = (v7526 * v7524)
  t182 = (v7532 >> 0x20)
  t183 = (v7541 >> 0x3c)
  t184 = (v7534 >> (zext<64>(extract<7:0>(v7543)) & 0x3f))
  t185 = (v7550 ^ v7528)
  t186 = (v7557 * v7524)
  t187 = (v7564 ^ v7516)
  t188 = (v7522 * v7568)
  t189 = (v7516 ^ v7518)
  t190 = (v7588 ^ v7584)
  t191 = (v7520 * v7568)
  t192 = (v7606 - v7602)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v3334)
  t278 = extract<55:48>(v3334)
  t279 = extract<47:40>(v3334)
  t280 = extract<39:32>(v3334)
  t281 = extract<31:24>(v3334)
  t282 = extract<23:16>(v3334)
  t283 = extract<15:8>(v3334)
  t284 = extract<63:56>(v3347)
  t285 = extract<55:48>(v3347)
  t286 = extract<47:40>(v3347)
  t287 = extract<39:32>(v3347)
  t288 = extract<31:24>(v3347)
  t289 = extract<23:16>(v3347)
  t290 = extract<15:8>(v3347)
  t291 = extract<63:56>(v3375)
  t292 = extract<55:48>(v3375)
  t293 = extract<47:40>(v3375)
  t294 = extract<39:32>(v3375)
  t295 = extract<31:24>(v3375)
  t296 = extract<23:16>(v3375)
  t297 = extract<15:8>(v3375)
  t298 = extract<63:56>(v3388)
  t299 = extract<55:48>(v3388)
  t300 = extract<47:40>(v3388)
  t301 = extract<39:32>(v3388)
  t302 = extract<31:24>(v3388)
  t303 = extract<23:16>(v3388)
  t304 = extract<15:8>(v3388)
  t305 = extract<63:56>(v4831)
  t306 = extract<55:48>(v4831)
  t307 = extract<47:40>(v4831)
  t308 = extract<39:32>(v4831)
  t309 = extract<31:24>(v4831)
  t310 = extract<23:16>(v4831)
  t311 = extract<15:8>(v4831)
  t312 = extract<63:56>(v4915)
  t313 = extract<55:48>(v4915)
  t314 = extract<47:40>(v4915)
  t315 = extract<39:32>(v4915)
  t316 = extract<31:24>(v4915)
  t317 = extract<23:16>(v4915)
  t318 = extract<15:8>(v4915)
  t319 = (extract<31:0>(v4935) & extract<31:0>(v4849))
  t320 = extract<63:56>(v4938)
  t321 = extract<55:48>(v4938)
  t322 = extract<47:40>(v4938)
  t323 = extract<39:32>(v4938)
  t324 = extract<31:24>(v4937)
  t325 = extract<23:16>(v4937)
  t326 = extract<15:8>(v4937)
  t327 = extract<63:56>(v5007)
  t328 = extract<55:48>(v5007)
  t329 = extract<47:40>(v5007)
  t330 = extract<39:32>(v5007)
  t331 = extract<31:24>(v5007)
  t332 = extract<23:16>(v5007)
  t333 = extract<15:8>(v5007)
  t334 = extract<63:56>(v5773)
  t335 = extract<55:48>(v5773)
  t336 = extract<47:40>(v5773)
  t337 = extract<39:32>(v5773)
  t338 = extract<31:24>(v5773)
  t339 = extract<23:16>(v5773)
  t340 = extract<15:8>(v5773)
  t341 = extract<31:0>(v5792)
  t342 = (v5794 & 0x7ffffff)
  t343 = (v5807 & 0x326e49d)
  t344 = (v5810 + v5810)
  t345 = extract<31:0>((0x726e49d + v5792))
  t346 = (v5827 & 0x7ffffff)
  t347 = -(v5818)
  t348 = extract<31:0>((v5792 + v5839))
  t349 = (v5847 + 0x726e49d)
  t350 = (v5850 & 0x7ffffff)
  t351 = extract<31:0>(v5869)
  t352 = (v5876 & 0x7ffffff)
  t353 = (extract<31:0>(v5891) & 0x661faa5)
  t354 = (v5859 - v5830)
  t355 = (v5830 - v5799)
  t356 = ((extract<31:0>(v5869) + 0x330fd52) + zext<?>(v5925))
  t357 = (v5931 - v5898)
  t358 = (v5942 - extract<31:0>(v5921))
  t359 = (v5951 & 0x7ffffff)
  t360 = (v5931 & 0x7ffffff)
  t361 = (extract<31:0>(v6003) & 0x194)
  t362 = (v5976 - v5984)
  t363 = (v5898 + extract<31:0>(v5921))
  t364 = -(v6035)
  t365 = (v6044 & 0x7ffffff)
  t366 = (extract<31:0>(v6067) & extract<31:0>(v5921))
  t367 = (v6069 | extract<31:0>(v6033))
  t368 = (v6077 | v6010)
  t369 = (v5984 - v5879)
  t370 = (extract<31:0>(v6101) - v6085)
  t371 = (v6126 + 0xca)
  t372 = (extract<31:0>(v6301) & 0x28f7221)
  t373 = (v6283 - v6242)
  t374 = (extract<31:0>(v6292) + zext<?>(v6318))
  t375 = (v6283 - v6333)
  t376 = (v6324 - (v6308 + zext<?>(v6342)))
  t377 = (v6348 + 0x347b910)
  t378 = extract<63:56>(v6524)
  t379 = extract<55:48>(v6524)
  t380 = extract<47:40>(v6524)
  t381 = extract<39:32>(v6524)
  t382 = extract<31:24>(v6524)
  t383 = extract<23:16>(v6524)
  t384 = extract<15:8>(v6524)
  t385 = extract<63:56>(v6442)
  t386 = extract<55:48>(v6442)
  t387 = extract<47:40>(v6442)
  t388 = extract<39:32>(v6442)
  t389 = extract<31:24>(v6442)
  t390 = extract<23:16>(v6442)
  t391 = extract<15:8>(v6442)
  t392 = extract<63:56>(v6498)
  t393 = extract<55:48>(v6498)
  t394 = extract<47:40>(v6498)
  t395 = extract<39:32>(v6498)
  t396 = extract<31:24>(v6498)
  t397 = extract<23:16>(v6498)
  t398 = extract<15:8>(v6498)
  t399 = (extract<31:0>(v6559) & 0x1)
  t400 = (0x1 | v6563)
  t401 = extract<63:56>(v6981)
  t402 = extract<55:48>(v6981)
  t403 = extract<47:40>(v6981)
  t404 = extract<39:32>(v6981)
  t405 = extract<31:24>(v6981)
  t406 = extract<23:16>(v6981)
  t407 = extract<15:8>(v6981)
  t408 = extract<63:56>(v7148)
  t409 = extract<55:48>(v7148)
  t410 = extract<47:40>(v7148)
  t411 = extract<39:32>(v7148)
  t412 = extract<31:24>(v7148)
  t413 = extract<23:16>(v7148)
  t414 = extract<15:8>(v7148)
  t415 = extract<63:56>(v7177)
  t416 = extract<55:48>(v7177)
  t417 = extract<47:40>(v7177)
  t418 = extract<39:32>(v7177)
  t419 = extract<31:24>(v7177)
  t420 = extract<23:16>(v7177)
  t421 = extract<15:8>(v7177)
  t422 = extract<63:56>(v7368)
  t423 = extract<55:48>(v7368)
  t424 = extract<47:40>(v7368)
  t425 = extract<39:32>(v7368)
  t426 = extract<31:24>(v7368)
  t427 = extract<23:16>(v7368)
  t428 = extract<15:8>(v7368)
  t429 = extract<63:56>(v7344)
  t430 = extract<55:48>(v7344)
  t431 = extract<47:40>(v7344)
  t432 = extract<39:32>(v7344)
  t433 = extract<31:24>(v7344)
  t434 = extract<23:16>(v7344)
  t435 = extract<15:8>(v7344)
  t436 = extract<63:56>(v7366)
  t437 = extract<55:48>(v7366)
  t438 = extract<47:40>(v7366)
  t439 = extract<39:32>(v7366)
  t440 = extract<31:24>(v7366)
  t441 = extract<23:16>(v7366)
  t442 = extract<15:8>(v7366)
  t443 = extract<63:56>(v7352)
  t444 = extract<55:48>(v7352)
  t445 = extract<47:40>(v7352)
  t446 = extract<39:32>(v7352)
  t447 = extract<31:24>(v7352)
  t448 = extract<23:16>(v7352)
  t449 = extract<15:8>(v7352)
  t450 = extract<63:56>(v7384)
  t451 = extract<55:48>(v7384)
  t452 = extract<47:40>(v7384)
  t453 = extract<39:32>(v7384)
  t454 = extract<31:24>(v7384)
  t455 = extract<23:16>(v7384)
  t456 = extract<15:8>(v7384)
  t457 = extract<63:56>(v7374)
  t458 = extract<55:48>(v7374)
  t459 = extract<47:40>(v7374)
  t460 = extract<39:32>(v7374)
  t461 = extract<31:24>(v7374)
  t462 = extract<23:16>(v7374)
  t463 = extract<15:8>(v7374)
  t464 = extract<63:56>(v7382)
  t465 = extract<55:48>(v7382)
  t466 = extract<47:40>(v7382)
  t467 = extract<39:32>(v7382)
  t468 = extract<31:24>(v7382)
  t469 = extract<23:16>(v7382)
  t470 = extract<15:8>(v7382)
  t471 = extract<7:0>(v7608)
  t472 = (0x2 * extract<7:0>(v7608))
  t473 = (0x3 * extract<7:0>(v7608))
  t474 = (0x4 * extract<7:0>(v7608))
  t475 = (0x5 * extract<7:0>(v7608))
  t476 = (0x6 * extract<7:0>(v7608))
  t477 = (0x7 * extract<7:0>(v7608))
  t478 = (0x8 * extract<7:0>(v7608))
  t479 = (0x9 * extract<7:0>(v7608))
  t480 = (0xa * extract<7:0>(v7608))
  t481 = (0xb * extract<7:0>(v7608))
  t482 = (0xc * extract<7:0>(v7608))
  t483 = (0xd * extract<7:0>(v7608))
  t484 = (0xe * extract<7:0>(v7608))
  t485 = (0xf * extract<7:0>(v7608))
  t486 = (0x10 * extract<7:0>(v7608))
  t487 = (0x11 * extract<7:0>(v7608))
  t488 = (0x12 * extract<7:0>(v7608))
  t489 = (0x13 * extract<7:0>(v7608))
  t490 = (0x14 * extract<7:0>(v7608))
  t491 = (0x15 * extract<7:0>(v7608))
  t492 = (0x16 * extract<7:0>(v7608))
  t493 = (0x17 * extract<7:0>(v7608))
  t494 = (0x18 * extract<7:0>(v7608))
  t495 = (0x19 * extract<7:0>(v7608))
  t496 = (0x1a * extract<7:0>(v7608))
  t497 = (0x1b * extract<7:0>(v7608))
  t498 = (0x1c * extract<7:0>(v7608))
  t499 = (0x1d * extract<7:0>(v7608))
  t500 = (0x1e * extract<7:0>(v7608))
  t501 = (0x1f * extract<7:0>(v7608))
  t502 = (0x20 * extract<7:0>(v7608))
  t503 = (0x21 * extract<7:0>(v7608))
  t504 = (0x22 * extract<7:0>(v7608))
  t505 = (0x23 * extract<7:0>(v7608))
  t506 = (0x24 * extract<7:0>(v7608))
  t507 = (0x25 * extract<7:0>(v7608))
  t508 = (0x26 * extract<7:0>(v7608))
  t509 = (0x27 * extract<7:0>(v7608))
  t510 = (0x28 * extract<7:0>(v7608))
  t511 = (0x29 * extract<7:0>(v7608))
  t512 = (0x2a * extract<7:0>(v7608))
  t513 = (0x2b * extract<7:0>(v7608))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14113f683: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408accb5: mov rbp, rsp
    rbp = v2770;

    // 0x1408accbf: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1408accc7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1408accd9: mov rcx, rax
    rcx = v2792;

    // 0x1408accdc: mov r8, rax
    r8 = v2792;

    // 0x1408acced: mov rax, rcx
    rax = v2835;

    // 0x1408accf4: or rsi, rax
    rsi = v2800;

    // 0x1408accf7: mov rdi, r8
    rdi = v2809;

    // 0x1408accfa: mov r9, r8
    r9 = v2809;

    // 0x1408acd2b: xor r8, rdi
    r8 = v2917;

    // 0x1408acd32: mov rcx, r8
    rcx = v2926;

    // 0x1408acd39: mov rdx, r8
    rdx = v2926;

    // 0x1408acd43: or rsi, rax
    rsi = v2910;

    // 0x1408acd57: mov r8, r9
    r8 = v2861;

    // 0x1408acd5a: xor r8, rdi
    r8 = v2973;

    // 0x1408acd61: mov rcx, r8
    rcx = v2984;

    // 0x1408acd68: mov rax, r8
    rax = v2984;

    // 0x1408acd93: mov r8, r9
    r8 = v2861;

    // 0x1408acd96: mov r11, r9
    r11 = v2861;

    // 0x1408acd9d: xor r8, rdx
    r8 = v3040;

    // 0x1408acda4: mov rcx, r8
    rcx = v3064;

    // 0x1408acdab: mov r9, r8
    r9 = v3064;

    // 0x1408acdd2: or rcx, rdi
    rcx = v3033;

    // 0x1408acde2: mov r8, r11
    r8 = v3044;

    // 0x1408acde5: xor r8, rdi
    r8 = v3147;

    // 0x1408acdec: mov rcx, r8
    rcx = v3158;

    // 0x1408acdf3: mov r9, r8
    r9 = v3158;

    // 0x1408ace28: mov rcx, r8
    rcx = v3226;

    // 0x1408ace2e: imul rcx, r9
    rcx = v3230;

    // 0x1408ace6b: imul rdi, rdx
    rdi = v3309;

    // 0x1408ace6f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1408ace77: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1408ace83: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1408ace92: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1408ace9e: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1408acea6: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1408aceb2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1408acecf: mov r11, rax
    r11 = v3401;

    // 0x1408aced2: xor r11, rdi
    r11 = v3403;

    // 0x1408aced9: mov rcx, r11
    rcx = v3414;

    // 0x1408acee0: mov r10, r11
    r10 = v3414;

    // 0x1408acef7: mov r14, rax
    r14 = v3401;

    // 0x1408acefa: xor r14, rbx
    r14 = v3450;

    // 0x1408acf01: mov rcx, r14
    rcx = v3461;

    // 0x1408acf08: mov r11, r14
    r11 = v3461;

    // 0x1408acf0f: shr r11, cl
    r11 = v3476;

    // 0x1408acf2a: mov rbx, rax
    rbx = v3401;

    // 0x1408acf2d: xor rbx, rdi
    rbx = v3512;

    // 0x1408acf34: mov rcx, rbx
    rcx = v3523;

    // 0x1408acf3b: mov r14, rbx
    r14 = v3523;

    // 0x1408acf69: mov rdi, r8
    rdi = v3226;

    // 0x1408acf6c: sub rdi, rax
    rdi = v3588;

    // 0x1408acf71: or r11, rcx
    r11 = v3554;

    // 0x1408acf81: mov r14, rax
    r14 = v3401;

    // 0x1408acf84: xor r14, r11
    r14 = v3614;

    // 0x1408acf8b: mov rcx, r14
    rcx = v3625;

    // 0x1408acf92: mov r15, r14
    r15 = v3625;

    // 0x1408acfc2: or rsi, r9
    rsi = v3686;

    // 0x1408acfc5: imul rdi, rsi
    rdi = v3590;

    // 0x1408acfd1: sub rcx, rax
    rcx = v3715;

    // 0x1408acfd7: add rdi, rax
    rdi = v3711;

    // 0x1408acfda: imul rcx, rdx
    rcx = v3736;

    // 0x1408acfec: mov r14, qword ptr [rbp - 0x38]
    r14 = v2794;

    // 0x1408acff3: mov rdi, r8
    rdi = v3226;

    // 0x1408ad009: imul r11, rsi
    r11 = v3789;

    // 0x1408ad03b: imul rbx, rdx
    rbx = v3828;

    // 0x1408ad042: mov r9, qword ptr [rbp - 0x40]
    r9 = v2861;

    // 0x1408ad046: mov rdi, r9
    rdi = v3886;

    // 0x1408ad050: sub rdi, rax
    rdi = v3888;

    // 0x1408ad05e: add rdi, rax
    rdi = v3756;

    // 0x1408ad07c: mov rdx, r14
    rdx = v3760;

    // 0x1408ad07f: mov rdi, r13
    rdi = v3373;

    // 0x1408ad092: mov rbx, r9
    rbx = v3886;

    // 0x1408ad095: xor rbx, r11
    rbx = v3974;

    // 0x1408ad09c: mov rcx, rbx
    rcx = v3985;

    // 0x1408ad0a3: mov r13, rbx
    r13 = v3985;

    // 0x1408ad0cb: mov rbx, r9
    rbx = v3886;

    // 0x1408ad0ce: xor rbx, r11
    rbx = v4035;

    // 0x1408ad0d5: mov rcx, rbx
    rcx = v4046;

    // 0x1408ad0dc: mov rdi, rbx
    rdi = v4046;

    // 0x1408ad0fa: mov rbx, r9
    rbx = v3886;

    // 0x1408ad0fd: xor rbx, r11
    rbx = v4093;

    // 0x1408ad104: mov rcx, rbx
    rcx = v4104;

    // 0x1408ad10b: mov r14, rbx
    r14 = v4104;

    // 0x1408ad147: mov rdi, r8
    rdi = v3226;

    // 0x1408ad153: or rcx, rax
    rcx = v4135;

    // 0x1408ad16a: xor r9, r11
    r9 = v4219;

    // 0x1408ad171: mov rcx, r9
    rcx = v4239;

    // 0x1408ad178: mov r14, r9
    r14 = v4239;

    // 0x1408ad1aa: imul r15, rax
    r15 = v4016;

    // 0x1408ad1c2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3360;

    // 0x1408ad1e9: mov r9, rdx
    r9 = v3954;

    // 0x1408ad1fc: imul rsi, r11
    rsi = v4377;

    // 0x1408ad200: imul rdi, rax
    rdi = v4406;

    // 0x1408ad20d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3295;

    // 0x1408ad211: imul rdi, rdx
    rdi = v4430;

    // 0x1408ad25a: mov rsi, rax
    rsi = v4517;

    // 0x1408ad267: mov r11, qword ptr [rbp - 0x68]
    r11 = v3401;

    // 0x1408ad26b: xor r11, rdi
    r11 = v4527;

    // 0x1408ad272: mov rcx, r11
    rcx = v4538;

    // 0x1408ad279: mov rax, r11
    rax = v4538;

    // 0x1408ad283: imul r8, rdx
    r8 = v4499;

    // 0x1408ad2a2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3375;

    // 0x1408ad2a6: mov r11, rsi
    r11 = v4603;

    // 0x1408ad2a9: xor r11, rdi
    r11 = t1;

    // 0x1408ad2ac: imul r11, rdi
    r11 = t2;

    // 0x1408ad2b0: mov rcx, r11
    rcx = v4614;

    // 0x1408ad2b3: shr rcx, 0x3c
    rcx = t3;

    // 0x1408ad2b7: mov r8, r11
    r8 = v4614;

    // 0x1408ad2ba: shr r8, 0x20
    r8 = t4;

    // 0x1408ad2be: shr r8, cl
    r8 = t5;

    // 0x1408ad2cb: xor r8, r11
    r8 = t6;

    // 0x1408ad2ce: imul r8, rdi
    r8 = t7;

    // 0x1408ad2dc: mov r11, rsi
    r11 = v4603;

    // 0x1408ad2df: xor r11, r10
    r11 = t8;

    // 0x1408ad2e2: imul r11, r10
    r11 = t9;

    // 0x1408ad2e6: mov rcx, r11
    rcx = v4683;

    // 0x1408ad2e9: shr rcx, 0x3c
    rcx = t10;

    // 0x1408ad2ed: mov rdi, r11
    rdi = v4683;

    // 0x1408ad2f0: shr rdi, 0x20
    rdi = t11;

    // 0x1408ad2f4: shr rdi, cl
    rdi = t12;

    // 0x1408ad2f7: xor rdi, r11
    rdi = t13;

    // 0x1408ad2fa: imul rdi, r10
    rdi = t14;

    // 0x1408ad2fe: xor r8, rdi
    r8 = t15;

    // 0x1408ad30b: xor r10, r8
    r10 = t16;

    // 0x1408ad318: mov r11, rsi
    r11 = v4603;

    // 0x1408ad31b: xor r11, r8
    r11 = t17;

    // 0x1408ad31e: imul r11, r8
    r11 = t18;

    // 0x1408ad322: mov rcx, r11
    rcx = v4750;

    // 0x1408ad325: shr rcx, 0x3c
    rcx = t19;

    // 0x1408ad329: mov rbx, r11
    rbx = v4750;

    // 0x1408ad32c: shr rbx, 0x20
    rbx = t20;

    // 0x1408ad330: shr rbx, cl
    rbx = t21;

    // 0x1408ad333: xor rbx, r11
    rbx = t22;

    // 0x1408ad336: imul rbx, r8
    rbx = t23;

    // 0x1408ad33a: xor rbx, rdi
    rbx = t24;

    // 0x1408ad347: xor rcx, rbx
    rcx = t25;

    // 0x1408ad34a: imul r15, rdx
    r15 = v4332;

    // 0x1408ad35b: imul r8, qword ptr [rbp - 0x20]
    r8 = v4812;

    // 0x1408ad362: or rcx, r10
    rcx = t26;

    // 0x1408ad36c: sete bl
    rbx = t27;

    // 0x1408ad379: mov r11, rsi
    r11 = v4603;

    // 0x1408ad37c: xor r11, r10
    r11 = t28;

    // 0x1408ad37f: imul r11, r10
    r11 = t29;

    // 0x1408ad383: mov rcx, r11
    rcx = v4862;

    // 0x1408ad386: shr rcx, 0x3c
    rcx = t30;

    // 0x1408ad38a: mov r14, r11
    r14 = v4862;

    // 0x1408ad38d: shr r14, 0x20
    r14 = t31;

    // 0x1408ad391: shr r14, cl
    r14 = t32;

    // 0x1408ad39c: xor r14, r11
    r14 = t33;

    // 0x1408ad39f: imul r14, r10
    r14 = t34;

    // 0x1408ad3a3: xor r14, rdi
    r14 = t35;

    // 0x1408ad3b0: xor rax, r14
    rax = t36;

    // 0x1408ad3bf: sete al
    rax = t37;

    // 0x1408ad3c2: and eax, ebx
    rax = t38;

    // 0x1408ad3c4: mov r10, rax
    r10 = v4938;

    // 0x1408ad3d5: xor rsi, r9
    rsi = t39;

    // 0x1408ad3d8: imul rsi, r9
    rsi = t40;

    // 0x1408ad3dc: mov rcx, rsi
    rcx = v4967;

    // 0x1408ad3df: shr rcx, 0x3c
    rcx = t41;

    // 0x1408ad3e3: mov rax, rsi
    rax = v4967;

    // 0x1408ad3e6: shr rax, 0x20
    rax = t42;

    // 0x1408ad3ea: shr rax, cl
    rax = t43;

    // 0x1408ad3ed: xor rax, rsi
    rax = t44;

    // 0x1408ad3f0: imul rax, r9
    rax = t45;

    // 0x1408ad3f4: xor rax, rdi
    rax = t46;

    // 0x1408ad3fe: mov rcx, rax
    rcx = v5007;

    // 0x1408ad401: sub rcx, r8
    rcx = t47;

    // 0x1408ad40e: add rbx, rcx
    rbx = t48;

    // 0x1408ad41b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2861;

    // 0x1408ad41f: mov r9, rdi
    r9 = v5047;

    // 0x1408ad422: xor r9, rsi
    r9 = v5045;

    // 0x1408ad429: mov rcx, r9
    rcx = v5058;

    // 0x1408ad430: mov rax, r9
    rax = v5058;

    // 0x1408ad44c: imul rbx, r10
    rbx = t49;

    // 0x1408ad450: add rbx, r8
    rbx = t50;

    // 0x1408ad453: sub rax, rbx
    rax = t51;

    // 0x1408ad460: add r15, rax
    r15 = t52;

    // 0x1408ad46d: mov rsi, rdi
    rsi = v5047;

    // 0x1408ad470: xor rsi, rax
    rsi = v5146;

    // 0x1408ad477: mov rcx, rsi
    rcx = v5157;

    // 0x1408ad47e: mov r11, rsi
    r11 = v5157;

    // 0x1408ad492: imul r15, qword ptr [rbp - 0x48]
    r15 = v5138;

    // 0x1408ad497: mov rsi, rdx
    rsi = v4446;

    // 0x1408ad49f: lea rdi, [rbx + r15]
    rdi = t53;

    // 0x1408ad4ad: sub r9, rdi
    r9 = t54;

    // 0x1408ad4b7: imul r9, rax
    r9 = v5223;

    // 0x1408ad4bb: sub r11, rbx
    r11 = t55;

    // 0x1408ad4be: sub r11, r15
    r11 = t56;

    // 0x1408ad4c1: sub r11, r9
    r11 = t57;

    // 0x1408ad4ce: mov rdx, r12
    rdx = v4893;

    // 0x1408ad4d1: xor r12, r14
    r12 = v5272;

    // 0x1408ad4d8: mov rcx, r12
    rcx = v5283;

    // 0x1408ad4df: mov rax, r12
    rax = v5283;

    // 0x1408ad4e6: shr rax, cl
    rax = v5298;

    // 0x1408ad4f3: add r8, r11
    r8 = t58;

    // 0x1408ad507: mov r14, rdx
    r14 = v5274;

    // 0x1408ad50a: xor r14, r11
    r14 = v5333;

    // 0x1408ad511: mov rcx, r14
    rcx = v5344;

    // 0x1408ad518: mov r12, r14
    r12 = v5344;

    // 0x1408ad529: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4310;

    // 0x1408ad533: imul r8, rcx
    r8 = v5314;

    // 0x1408ad558: mov r12, rdx
    r12 = v5274;

    // 0x1408ad55b: xor r12, r14
    r12 = v5434;

    // 0x1408ad562: mov rcx, r12
    rcx = v5445;

    // 0x1408ad569: mov r13, r12
    r13 = v5445;

    // 0x1408ad59d: mov r12, rdx
    r12 = v5274;

    // 0x1408ad5a4: xor r12, r14
    r12 = v5518;

    // 0x1408ad5ab: mov rcx, r12
    rcx = v5540;

    // 0x1408ad5b2: mov r13, r12
    r13 = v5540;

    // 0x1408ad5b9: shr r13, cl
    r13 = v5555;

    // 0x1408ad5e4: mov r13, rdx
    r13 = v5274;

    // 0x1408ad5e7: xor r13, r12
    r13 = v5606;

    // 0x1408ad5ee: mov rcx, r13
    rcx = v5617;

    // 0x1408ad5f5: mov rdx, r13
    rdx = v5617;

    // 0x1408ad613: mov rax, rdx
    rax = v5671;

    // 0x1408ad616: sub rax, rbx
    rax = t59;

    // 0x1408ad619: sub rax, r15
    rax = t60;

    // 0x1408ad61c: sub rax, r9
    rax = t61;

    // 0x1408ad61f: sub rax, r8
    rax = t62;

    // 0x1408ad62c: add rdx, rax
    rdx = t63;

    // 0x1408ad62f: add rdi, qword ptr [rbp - 0x78]
    rdi = t64;

    // 0x1408ad633: add rdi, r9
    rdi = t65;

    // 0x1408ad636: add rdi, r8
    rdi = t66;

    // 0x1408ad643: add rax, rdi
    rax = t67;

    // 0x1408ad64a: mov r14, r10
    r14 = v5653;

    // 0x1408ad64d: add rax, rdx
    rax = v5759;

    // 0x1408ad654: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3347;

    // 0x1408ad65b: mov r9d, r10d
    r9 = t68;

    // 0x1408ad663: and r9d, edi
    r9 = t69;

    // 0x1408ad666: mov eax, r10d
    rax = t70;

    // 0x1408ad669: and eax, 0x326e49d
    rax = t71;

    // 0x1408ad66e: add eax, eax
    rax = t72;

    // 0x1408ad670: lea ebx, [r10 + 0x726e49d]
    rbx = t73;

    // 0x1408ad677: and ebx, edi
    rbx = t74;

    // 0x1408ad679: neg eax
    rax = t75;

    // 0x1408ad67b: lea ecx, [r10 + rax]
    rcx = t76;

    // 0x1408ad67f: add ecx, 0x726e49d
    rcx = t77;

    // 0x1408ad685: and ecx, edi
    rcx = t78;

    // 0x1408ad687: mov rdx, r10
    rdx = v5792;

    // 0x1408ad68a: shr rdx, 0x1b
    rdx = t79;

    // 0x1408ad68e: mov esi, edx
    rsi = t80;

    // 0x1408ad690: and esi, edi
    rsi = t81;

    // 0x1408ad697: mov rdi, r10
    rdi = v5792;

    // 0x1408ad69a: shr rdi, 0x1a
    rdi = t82;

    // 0x1408ad69e: and edi, 0x661faa5
    rdi = t83;

    // 0x1408ad6a9: seta r8b
    r8 = t84;

    // 0x1408ad6b0: adc edx, 0x330fd52
    rdx = t85;

    // 0x1408ad6b6: mov r9d, edx
    r9 = t85;

    // 0x1408ad6b9: sub r9d, edi
    r9 = t86;

    // 0x1408ad6bc: sub r9d, r8d
    r9 = t87;

    // 0x1408ad6bf: mov ebx, r9d
    rbx = t87;

    // 0x1408ad6c2: shl r9, 0x1b
    r9 = t88;

    // 0x1408ad6c6: or rcx, r9
    rcx = t89;

    // 0x1408ad6c9: and ebx, eax
    rbx = t90;

    // 0x1408ad6cb: and edx, eax
    rdx = t91;

    // 0x1408ad6cd: mov r9, r10
    r9 = v5792;

    // 0x1408ad6d0: shr r9, 0x36
    r9 = t92;

    // 0x1408ad6d4: mov r11, r10
    r11 = v5792;

    // 0x1408ad6d7: shr r11, 0x35
    r11 = t93;

    // 0x1408ad6db: and r11d, 0x194
    r11 = t94;

    // 0x1408ad6e7: seta r12b
    r12 = t95;

    // 0x1408ad6eb: add edi, r8d
    rdi = t96;

    // 0x1408ad6ee: neg edi
    rdi = t97;

    // 0x1408ad6f8: sete bl
    rbx = t98;

    // 0x1408ad6fb: and ebx, r8d
    rbx = t99;

    // 0x1408ad6fe: or ebx, r12d
    rbx = t100;

    // 0x1408ad701: or ebx, r11d
    rbx = t101;

    // 0x1408ad706: adc r9w, 0
    r9 = t102;

    // 0x1408ad715: mov rax, qword ptr [rbp - 0x98]
    rax = v4452;

    // 0x1408ad71c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4571;

    // 0x1408ad727: sub r9d, ebx
    r9 = t103;

    // 0x1408ad734: and rcx, rax
    rcx = t104;

    // 0x1408ad737: add r9d, 0xca
    r9 = t105;

    // 0x1408ad73e: shl r9, 0x36
    r9 = t106;

    // 0x1408ad742: or rcx, r9
    rcx = t107;

    // 0x1408ad74f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3334;

    // 0x1408ad756: imul rdx, r11
    rdx = t108;

    // 0x1408ad75a: sub rdx, rcx
    rdx = t109;

    // 0x1408ad75d: mov rsi, rdx
    rsi = v6175;

    // 0x1408ad760: imul rsi, qword ptr [rbp - 0x20]
    rsi = v6183;

    // 0x1408ad765: add rcx, rsi
    rcx = t110;

    // 0x1408ad768: sub r11, rcx
    r11 = t111;

    // 0x1408ad76b: imul r11, qword ptr [rbp - 0x58]
    r11 = t112;

    // 0x1408ad770: add rsi, r11
    rsi = t113;

    // 0x1408ad773: sub rdx, rsi
    rdx = t114;

    // 0x1408ad780: and rsi, r10
    rsi = t115;

    // 0x1408ad783: add rsi, rsi
    rsi = t116;

    // 0x1408ad790: lea r9, [r10 + rbx]
    r9 = t117;

    // 0x1408ad794: mov r12, r9
    r12 = v6244;

    // 0x1408ad797: sub r9, rsi
    r9 = t118;

    // 0x1408ad79a: mov r15, qword ptr [rbp - 0x48]
    r15 = v3219;

    // 0x1408ad7a2: mov r8, rdx
    r8 = v6217;

    // 0x1408ad7a5: imul r8, r15
    r8 = v6265;

    // 0x1408ad7a9: lea rdi, [rcx + r11]
    rdi = t119;

    // 0x1408ad7ad: add rdi, r8
    rdi = t120;

    // 0x1408ad7ba: and r12, r13
    r12 = t121;

    // 0x1408ad7bd: mov rsi, r10
    rsi = v5792;

    // 0x1408ad7c0: shr rsi, 0x26
    rsi = t122;

    // 0x1408ad7c4: mov rax, r10
    rax = v5792;

    // 0x1408ad7c7: shr rax, 0x25
    rax = t123;

    // 0x1408ad7cb: and eax, 0x28f7221
    rax = t124;

    // 0x1408ad7d3: adc esi, 0
    rsi = t125;

    // 0x1408ad7d6: and r9, r13
    r9 = t126;

    // 0x1408ad7dc: sbb esi, eax
    rsi = t127;

    // 0x1408ad7de: add esi, 0x347b910
    rsi = t128;

    // 0x1408ad7e4: shl rsi, 0x26
    rsi = t129;

    // 0x1408ad7e8: or rsi, r9
    rsi = t130;

    // 0x1408ad7eb: mov rax, rsi
    rax = v6373;

    // 0x1408ad7ee: sub rax, rcx
    rax = t131;

    // 0x1408ad7f1: sub rax, r11
    rax = t132;

    // 0x1408ad7f4: sub rax, r8
    rax = t133;

    // 0x1408ad7f7: sub rdx, r8
    rdx = t134;

    // 0x1408ad7fa: mov r11, qword ptr [rbp - 0x30]
    r11 = v5386;

    // 0x1408ad7fe: imul rax, r11
    rax = v6398;

    // 0x1408ad802: add rdi, rax
    rdi = t135;

    // 0x1408ad805: sub rdx, rax
    rdx = t136;

    // 0x1408ad808: mov rbx, r14
    rbx = v5771;

    // 0x1408ad80f: add rdx, rdi
    rdx = v6420;

    // 0x1408ad812: mov rax, qword ptr [rbp - 0xb0]
    rax = v4288;

    // 0x1408ad819: or rax, qword ptr [rbp - 0xb8]
    rax = v4135;

    // 0x1408ad820: sub r10, rsi
    r10 = t137;

    // 0x1408ad823: or rax, qword ptr [rbp - 0xc0]
    rax = v4173;

    // 0x1408ad833: mov rcx, rax
    rcx = v6483;

    // 0x1408ad836: or rcx, r14
    rcx = v5771;

    // 0x1408ad83d: add rcx, rsi
    rcx = v6373;

    // 0x1408ad842: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4915;

    // 0x1408ad849: or rdi, qword ptr [rbp - 0xa0]
    rdi = t138;

    // 0x1408ad850: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1408ad857: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5773;

    // 0x1408ad86c: setne sil
    rsi = t139;

    // 0x1408ad870: mov r13, qword ptr [rbp - 0x20]
    r13 = v3686;

    // 0x1408ad874: and esi, r13d
    rsi = t140;

    // 0x1408ad87a: or ecx, esi
    rcx = t141;

    // 0x1408ad88a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3360;

    // 0x1408ad896: add rax, rdx
    rax = v6597;

    // 0x1408ad8ab: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3401;

    // 0x1408ad8b3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3756;

    // 0x1408ad8ba: sub rcx, rdx
    rcx = v6630;

    // 0x1408ad8c1: add rdx, rcx
    rdx = v6644;

    // 0x1408ad8c4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3901;

    // 0x1408ad8cb: sub rsi, rcx
    rsi = v6656;

    // 0x1408ad8ce: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2861;

    // 0x1408ad8d6: mov r9, qword ptr [rbp - 0x58]
    r9 = v4938;

    // 0x1408ad8de: sub rdi, rdx
    rdi = v6668;

    // 0x1408ad8eb: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x1408ad8f2: sub rax, rdx
    rax = v6690;

    // 0x1408ad8f9: sub rdi, rsi
    rdi = v6678;

    // 0x1408ad8fc: sub rax, rsi
    rax = v6697;

    // 0x1408ad8ff: mov rdx, rdi
    rdx = v6707;

    // 0x1408ad906: mov r14, r15
    r14 = v6258;

    // 0x1408ad909: sub rax, rdx
    rax = v6715;

    // 0x1408ad919: add rcx, rdx
    rcx = v6725;

    // 0x1408ad91c: mov rax, rdi
    rax = v6707;

    // 0x1408ad91f: sub rax, rdx
    rax = v6757;

    // 0x1408ad922: imul rsi, r11
    rsi = v6741;

    // 0x1408ad926: mov r10, r11
    r10 = v6414;

    // 0x1408ad929: add rcx, rsi
    rcx = v6767;

    // 0x1408ad933: add rax, rcx
    rax = v6773;

    // 0x1408ad93e: mov rsi, r12
    rsi = v6522;

    // 0x1408ad95f: mov r12, r13
    r12 = v6561;

    // 0x1408ad962: imul r15, r13
    r15 = v6825;

    // 0x1408ad973: mov rdi, r9
    rdi = v6672;

    // 0x1408ad976: imul rdx, r9
    rdx = t142;

    // 0x1408ad97a: sub r15, rdx
    r15 = t143;

    // 0x1408ad987: lea r13, [r15 + rcx]
    r13 = t144;

    // 0x1408ad98b: mov r11, r14
    r11 = v6729;

    // 0x1408ad98e: imul r13, r14
    r13 = v6865;

    // 0x1408ad992: mov r8, qword ptr [rbp - 0x100]
    r8 = v3388;

    // 0x1408ad999: sub r8, rax
    r8 = t145;

    // 0x1408ad9a6: add r8, rcx
    r8 = t146;

    // 0x1408ad9a9: or r11, r9
    r11 = t147;

    // 0x1408ad9ac: or r11, r12
    r11 = t148;

    // 0x1408ad9af: imul r11, r8
    r11 = t149;

    // 0x1408ad9b3: add rax, r11
    rax = t150;

    // 0x1408ad9b6: mov r9, qword ptr [rbp - 0x80]
    r9 = v5274;

    // 0x1408ad9ba: sub r9, rax
    r9 = t151;

    // 0x1408ad9bd: add r9, rcx
    r9 = t152;

    // 0x1408ad9c0: mov r12, r10
    r12 = v6771;

    // 0x1408ad9c3: imul r9, r10
    r9 = v6929;

    // 0x1408ad9c7: sub r8, r9
    r8 = t153;

    // 0x1408ad9ca: sub r8, r11
    r8 = t154;

    // 0x1408ad9cd: add r9, rax
    r9 = t155;

    // 0x1408ad9da: add rax, r9
    rax = t156;

    // 0x1408ad9e1: add rax, r8
    rax = v6969;

    // 0x1408ad9eb: mov r14, qword ptr [rbp - 0x78]
    r14 = v3321;

    // 0x1408ad9ef: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4643;

    // 0x1408ada07: imul rcx, rdi
    rcx = t157;

    // 0x1408ada0b: add r10, rcx
    r10 = t158;

    // 0x1408ada0e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5098;

    // 0x1408ada15: sub rdi, r10
    rdi = t159;

    // 0x1408ada22: add r8, rdi
    r8 = t160;

    // 0x1408ada25: imul r8, qword ptr [rbp - 0x48]
    r8 = v7040;

    // 0x1408ada34: sub r11, r10
    r11 = t161;

    // 0x1408ada37: sub r11, r8
    r11 = t162;

    // 0x1408ada3a: imul r11, qword ptr [rbp - 0x18]
    r11 = v7062;

    // 0x1408ada3f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5671;

    // 0x1408ada43: sub rdi, r10
    rdi = t163;

    // 0x1408ada46: sub rdi, r8
    rdi = t164;

    // 0x1408ada49: sub rdi, r11
    rdi = t165;

    // 0x1408ada56: add r9, rdi
    r9 = t166;

    // 0x1408ada59: add rcx, rax
    rcx = t167;

    // 0x1408ada5c: add rcx, r8
    rcx = t168;

    // 0x1408ada5f: add rcx, r11
    rcx = t169;

    // 0x1408ada6c: add rax, rcx
    rax = t170;

    // 0x1408ada73: add rax, r9
    rax = v7136;

    // 0x1408ada8a: add rax, qword ptr [rbp - 0xc8]
    rax = t171;

    // 0x1408ada98: sub r15, r13
    r15 = t172;

    // 0x1408adaa5: add rax, r15
    rax = t173;

    // 0x1408adaa8: imul rax, r12
    rax = v7206;

    // 0x1408adaac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3686;

    // 0x1408adaba: imul rcx, r8
    rcx = v7220;

    // 0x1408adabe: sub r15, rax
    r15 = t174;

    // 0x1408adac1: add r15, r8
    r15 = t175;

    // 0x1408adacc: add rcx, rdx
    rcx = t176;

    // 0x1408adacf: add rcx, r13
    rcx = t177;

    // 0x1408adad2: add rcx, rax
    rcx = t178;

    // 0x1408adad5: add rcx, r15
    rcx = v7270;

    // 0x1408adae2: add rax, rcx
    rax = t179;

    // 0x1408adae5: add rax, qword ptr [rbp - 0x10]
    rax = t180;

    // 0x1408adae9: mov r12, rsi
    r12 = v6812;

    // 0x1408adaf3: pop rbp
    rbp = v2057;

    // 0x1403ac854: mov rsp, r12
    rsp = v7304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6442;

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
    rsi = v6498;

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
    rax = v6793;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v6981;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004edf7: mov rsi, rdx
    rsi = v7388;

    // 0x14004edfa: mov rdi, rcx
    rdi = v7332;

    // 0x14004edfd: movabs r9, 0xeeffc3ec6e56cfd8
    r9 = 0xeeffc3ec6e56cfd8;

    // 0x14004ee25: mov rdx, rcx
    rdx = v7332;

    // 0x14004ee28: imul rdx, rax
    rdx = t181;

    // 0x14004ee2c: mov rbp, rdx
    rbp = v7528;

    // 0x14004ee2f: shr rbp, 0x20
    rbp = t182;

    // 0x14004ee33: mov rcx, rdx
    rcx = v7528;

    // 0x14004ee36: shr rcx, 0x3c
    rcx = t183;

    // 0x14004ee3a: shr rbp, cl
    rbp = t184;

    // 0x14004ee3d: xor rbp, rdx
    rbp = t185;

    // 0x14004ee40: imul rbp, rax
    rbp = t186;

    // 0x14004ee44: xor rbp, rdi
    rbp = t187;

    // 0x14004efde: imul r10, rbp
    r10 = t188;

    // 0x14004efe2: xor rdi, r9
    rdi = t189;

    // 0x14004efe5: xor rdi, r10
    rdi = t190;

    // 0x14004efe8: imul r8, rbp
    r8 = t191;

    // 0x14004eff3: sub rax, r8
    rax = t192;

    // 0x14004eff6: mov rcx, rdi
    rcx = v7595;

    // 0x14004eff9: mov rdx, rsi
    rdx = v7514;

    // 0x14004effc: call rax
    rsp = 0x7fff001fef68;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040c814: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14113f694: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14113f6a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408accb4: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408acce5: cmp esi, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408acd03: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408acd99: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2861;

    // 0x1408acdbf: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3020;

    // 0x1408ace11: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ace32: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3219;

    // 0x1408ace40: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xe9;
    *(uint8_t*)0x7fff001fedfe = 0x86;
    *(uint8_t*)0x7fff001fedfd = 0x8c;
    *(uint8_t*)0x7fff001fedfc = 0x68;
    *(uint8_t*)0x7fff001fedfb = 0x84;
    *(uint8_t*)0x7fff001fedfa = 0xae;
    *(uint8_t*)0x7fff001fedf9 = 0x35;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1408ace44: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1d073ea7bbed7425;

    // 0x1408ace47: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1408ace57: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x1d073ea7bbed7426;

    // 0x1408ace73: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x84;
    *(uint8_t*)0x7fff001fedbe = 0xac;
    *(uint8_t*)0x7fff001fedbd = 0xbe;
    *(uint8_t*)0x7fff001fedbc = 0x42;
    *(uint8_t*)0x7fff001fedbb = 0x4a;
    *(uint8_t*)0x7fff001fedba = 0x84;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v3321;

    // 0x1408ace7c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t277;
    *(uint8_t*)0x7fff001fed3e = t278;
    *(uint8_t*)0x7fff001fed3d = t279;
    *(uint8_t*)0x7fff001fed3c = t280;
    *(uint8_t*)0x7fff001fed3b = t281;
    *(uint8_t*)0x7fff001fed3a = t282;
    *(uint8_t*)0x7fff001fed39 = t283;
    *(uint64_t*)0x7fff001fed38 = v3334;

    // 0x1408ace8b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t284;
    *(uint8_t*)0x7fff001fed56 = t285;
    *(uint8_t*)0x7fff001fed55 = t286;
    *(uint8_t*)0x7fff001fed54 = t287;
    *(uint8_t*)0x7fff001fed53 = t288;
    *(uint8_t*)0x7fff001fed52 = t289;
    *(uint8_t*)0x7fff001fed51 = t290;
    *(uint64_t*)0x7fff001fed50 = v3347;

    // 0x1408ace9a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3360;

    // 0x1408aceae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
    *(uint64_t*)0x7fff001fee20 = v3375;

    // 0x1408aceba: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t298;
    *(uint8_t*)0x7fff001fed36 = t299;
    *(uint8_t*)0x7fff001fed35 = t300;
    *(uint8_t*)0x7fff001fed34 = t301;
    *(uint8_t*)0x7fff001fed33 = t302;
    *(uint8_t*)0x7fff001fed32 = t303;
    *(uint8_t*)0x7fff001fed31 = t304;
    *(uint64_t*)0x7fff001fed30 = v3388;

    // 0x1408acfb0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408acfbe: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3686;

    // 0x1408acfcd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3401;

    // 0x1408ad030: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3373;

    // 0x1408ad037: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3295;

    // 0x1408ad049: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3756;

    // 0x1408ad053: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3901;

    // 0x1408ad06b: mov qword ptr [r11 + rcx], rdi
    *(uint8_t*)0x1403374ff = 0x0;
    *(uint8_t*)0x1403374fe = 0x0;
    *(uint8_t*)0x1403374fd = 0x0;
    *(uint8_t*)0x1403374fc = 0x0;
    *(uint8_t*)0x1403374fb = 0x0;
    *(uint8_t*)0x1403374fa = 0x0;
    *(uint8_t*)0x1403374f9 = 0x0;
    *(uint64_t*)0x1403374f8 = v3924;

    // 0x1408ad122: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4135;

    // 0x1408ad140: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4173;

    // 0x1408ad163: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1408ad199: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4288;

    // 0x1408ad1ae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4310;

    // 0x1408ad218: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xc3;
    *(uint8_t*)0x7fff001fed9e = 0x59;
    *(uint8_t*)0x7fff001fed9d = 0xc3;
    *(uint8_t*)0x7fff001fed9c = 0xfd;
    *(uint8_t*)0x7fff001fed9b = 0x2c;
    *(uint8_t*)0x7fff001fed9a = 0xd3;
    *(uint8_t*)0x7fff001fed99 = 0xbb;
    *(uint64_t*)0x7fff001fed98 = v4452;

    // 0x1408ad28a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x4;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v4571;

    // 0x1408ad2c4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x45;
    *(uint8_t*)0x7fff001fed5e = 0xe9;
    *(uint8_t*)0x7fff001fed5d = 0x44;
    *(uint8_t*)0x7fff001fed5c = 0x2d;
    *(uint8_t*)0x7fff001fed5b = 0xac;
    *(uint8_t*)0x7fff001fed5a = 0x64;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v4643;

    // 0x1408ad365: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t305;
    *(uint8_t*)0x7fff001fed96 = t306;
    *(uint8_t*)0x7fff001fed95 = t307;
    *(uint8_t*)0x7fff001fed94 = t308;
    *(uint8_t*)0x7fff001fed93 = t309;
    *(uint8_t*)0x7fff001fed92 = t310;
    *(uint8_t*)0x7fff001fed91 = t311;
    *(uint64_t*)0x7fff001fed90 = v4831;

    // 0x1408ad3b3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t312;
    *(uint8_t*)0x7fff001feda6 = t313;
    *(uint8_t*)0x7fff001feda5 = t314;
    *(uint8_t*)0x7fff001feda4 = t315;
    *(uint8_t*)0x7fff001feda3 = t316;
    *(uint8_t*)0x7fff001feda2 = t317;
    *(uint8_t*)0x7fff001feda1 = t318;
    *(uint64_t*)0x7fff001feda0 = v4915;

    // 0x1408ad3c2: and eax, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x1408ad3c7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t320;
    *(uint8_t*)0x7fff001fedde = t321;
    *(uint8_t*)0x7fff001feddd = t322;
    *(uint8_t*)0x7fff001feddc = t323;
    *(uint8_t*)0x7fff001feddb = t324;
    *(uint8_t*)0x7fff001fedda = t325;
    *(uint8_t*)0x7fff001fedd9 = t326;
    *(uint64_t*)0x7fff001fedd8 = v4938;

    // 0x1408ad3f7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t327;
    *(uint8_t*)0x7fff001fed6e = t328;
    *(uint8_t*)0x7fff001fed6d = t329;
    *(uint8_t*)0x7fff001fed6c = t330;
    *(uint8_t*)0x7fff001fed6b = t331;
    *(uint8_t*)0x7fff001fed6a = t332;
    *(uint8_t*)0x7fff001fed69 = t333;
    *(uint64_t*)0x7fff001fed68 = v5007;

    // 0x1408ad445: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x30;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x5e;
    *(uint8_t*)0x7fff001fed8c = 0x1f;
    *(uint8_t*)0x7fff001fed8b = 0x28;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x43;
    *(uint64_t*)0x7fff001fed88 = v5098;

    // 0x1408ad4b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5231;

    // 0x1408ad52f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5386;

    // 0x1408ad547: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6ff567e46c1479cf;

    // 0x1408ad58c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6e6537ff992a8ee0;

    // 0x1408ad5a0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5274;

    // 0x1408ad5d3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9efe6c720a4faaa3;

    // 0x1408ad60f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x6f;
    *(uint8_t*)0x7fff001fee0e = 0x49;
    *(uint8_t*)0x7fff001fee0d = 0x73;
    *(uint8_t*)0x7fff001fee0c = 0x52;
    *(uint8_t*)0x7fff001fee0b = 0x6c;
    *(uint8_t*)0x7fff001fee0a = 0x9a;
    *(uint8_t*)0x7fff001fee09 = 0xe7;
    *(uint64_t*)0x7fff001fee08 = v5671;

    // 0x1408ad650: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v5773;

    // 0x1408ad65b: mov r9d, r10d
    *(bytes<0>*)<sym> = t341;

    // 0x1408ad663: and r9d, edi
    *(bytes<0>*)<sym> = t342;

    // 0x1408ad666: mov eax, r10d
    *(bytes<0>*)<sym> = t341;

    // 0x1408ad669: and eax, 0x326e49d
    *(bytes<0>*)<sym> = t343;

    // 0x1408ad66e: add eax, eax
    *(bytes<0>*)<sym> = t344;

    // 0x1408ad670: lea ebx, [r10 + 0x726e49d]
    *(bytes<0>*)<sym> = t345;

    // 0x1408ad677: and ebx, edi
    *(bytes<0>*)<sym> = t346;

    // 0x1408ad679: neg eax
    *(bytes<0>*)<sym> = t347;

    // 0x1408ad67b: lea ecx, [r10 + rax]
    *(bytes<0>*)<sym> = t348;

    // 0x1408ad67f: add ecx, 0x726e49d
    *(bytes<0>*)<sym> = t349;

    // 0x1408ad685: and ecx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x1408ad68e: mov esi, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1408ad690: and esi, edi
    *(bytes<0>*)<sym> = t352;

    // 0x1408ad69e: and edi, 0x661faa5
    *(bytes<0>*)<sym> = t353;

    // 0x1408ad6a7: cmp ecx, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x1408ad6ad: cmp ebx, r9d
    *(bytes<0>*)<sym> = t355;

    // 0x1408ad6b0: adc edx, 0x330fd52
    *(bytes<0>*)<sym> = t356;

    // 0x1408ad6b9: sub r9d, edi
    *(bytes<0>*)<sym> = t357;

    // 0x1408ad6bc: sub r9d, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x1408ad6c9: and ebx, eax
    *(bytes<0>*)<sym> = t359;

    // 0x1408ad6cb: and edx, eax
    *(bytes<0>*)<sym> = t360;

    // 0x1408ad6db: and r11d, 0x194
    *(bytes<0>*)<sym> = t361;

    // 0x1408ad6e5: cmp ebx, edx
    *(bytes<0>*)<sym> = t362;

    // 0x1408ad6eb: add edi, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x1408ad6ee: neg edi
    *(bytes<0>*)<sym> = t364;

    // 0x1408ad6f2: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t365;

    // 0x1408ad6fb: and ebx, r8d
    *(bytes<0>*)<sym> = t366;

    // 0x1408ad6fe: or ebx, r12d
    *(bytes<0>*)<sym> = t367;

    // 0x1408ad701: or ebx, r11d
    *(bytes<0>*)<sym> = t368;

    // 0x1408ad704: cmp edx, esi
    *(bytes<0>*)<sym> = t369;

    // 0x1408ad723: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v6113;

    // 0x1408ad727: sub r9d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x1408ad737: add r9d, 0xca
    *(bytes<0>*)<sym> = t371;

    // 0x1408ad7cb: and eax, 0x28f7221
    *(bytes<0>*)<sym> = t372;

    // 0x1408ad7d0: cmp r12, rbx
    *(bytes<0>*)<sym> = t373;

    // 0x1408ad7d3: adc esi, 0
    *(bytes<0>*)<sym> = t374;

    // 0x1408ad7d9: cmp r12, r9
    *(bytes<0>*)<sym> = t375;

    // 0x1408ad7dc: sbb esi, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1408ad7de: add esi, 0x347b910
    *(bytes<0>*)<sym> = t377;

    // 0x1408ad85b: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6524;

    // 0x1408ad85f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v6442;

    // 0x1408ad864: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t392;
    *(uint8_t*)0x7fff001feece = t393;
    *(uint8_t*)0x7fff001feecd = t394;
    *(uint8_t*)0x7fff001feecc = t395;
    *(uint8_t*)0x7fff001feecb = t396;
    *(uint8_t*)0x7fff001feeca = t397;
    *(uint8_t*)0x7fff001feec9 = t398;
    *(uint64_t*)0x7fff001feec8 = v6498;

    // 0x1408ad874: and esi, r13d
    *(bytes<0>*)<sym> = t399;

    // 0x1408ad87a: or ecx, esi
    *(bytes<0>*)<sym> = t400;

    // 0x1408ad899: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6607;

    // 0x1408ad936: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xd1;
    *(uint8_t*)0x7fff001fef36 = 0xee;
    *(uint8_t*)0x7fff001fef35 = 0x44;
    *(uint8_t*)0x7fff001fef34 = 0x22;
    *(uint8_t*)0x7fff001fef33 = 0xa3;
    *(uint8_t*)0x7fff001fef32 = 0xd9;
    *(uint8_t*)0x7fff001fef31 = 0x92;
    *(uint64_t*)0x7fff001fef30 = v6793;

    // 0x1408ad9e4: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t401;
    *(uint8_t*)0x7fff001fefb6 = t402;
    *(uint8_t*)0x7fff001fefb5 = t403;
    *(uint8_t*)0x7fff001fefb4 = t404;
    *(uint8_t*)0x7fff001fefb3 = t405;
    *(uint8_t*)0x7fff001fefb2 = t406;
    *(uint8_t*)0x7fff001fefb1 = t407;
    *(uint64_t*)0x7fff001fefb0 = v6981;

    // 0x1408ada76: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t408;
    *(uint8_t*)0x7fff001fefde = t409;
    *(uint8_t*)0x7fff001fefdd = t410;
    *(uint8_t*)0x7fff001fefdc = t411;
    *(uint8_t*)0x7fff001fefdb = t412;
    *(uint8_t*)0x7fff001fefda = t413;
    *(uint8_t*)0x7fff001fefd9 = t414;
    *(uint64_t*)0x7fff001fefd8 = v7148;

    // 0x1408ada91: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t415;
    *(uint8_t*)0x7fff001fefe6 = t416;
    *(uint8_t*)0x7fff001fefe5 = t417;
    *(uint8_t*)0x7fff001fefe4 = t418;
    *(uint8_t*)0x7fff001fefe3 = t419;
    *(uint8_t*)0x7fff001fefe2 = t420;
    *(uint8_t*)0x7fff001fefe1 = t421;
    *(uint64_t*)0x7fff001fefe0 = v7177;

    // 0x1403ac857: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac85c;

    // 0x1403ac864: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac868;

    // 0x14004ede7: push r15
    *(uint8_t*)0x7fff001feff7 = t422;
    *(uint8_t*)0x7fff001feff6 = t423;
    *(uint8_t*)0x7fff001feff5 = t424;
    *(uint8_t*)0x7fff001feff4 = t425;
    *(uint8_t*)0x7fff001feff3 = t426;
    *(uint8_t*)0x7fff001feff2 = t427;
    *(uint8_t*)0x7fff001feff1 = t428;
    *(uint64_t*)0x7fff001feff0 = v7368;

    // 0x14004ede9: push r14
    *(uint8_t*)0x7fff001fefef = t429;
    *(uint8_t*)0x7fff001fefee = t430;
    *(uint8_t*)0x7fff001fefed = t431;
    *(uint8_t*)0x7fff001fefec = t432;
    *(uint8_t*)0x7fff001fefeb = t433;
    *(uint8_t*)0x7fff001fefea = t434;
    *(uint8_t*)0x7fff001fefe9 = t435;
    *(uint64_t*)0x7fff001fefe8 = v7344;

    // 0x14004edeb: push r13
    *(uint8_t*)0x7fff001fefe7 = t436;
    *(uint8_t*)0x7fff001fefe6 = t437;
    *(uint8_t*)0x7fff001fefe5 = t438;
    *(uint8_t*)0x7fff001fefe4 = t439;
    *(uint8_t*)0x7fff001fefe3 = t440;
    *(uint8_t*)0x7fff001fefe2 = t441;
    *(uint8_t*)0x7fff001fefe1 = t442;
    *(uint64_t*)0x7fff001fefe0 = v7366;

    // 0x14004eded: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7342;

    // 0x14004edef: push rsi
    *(uint8_t*)0x7fff001fefd7 = t443;
    *(uint8_t*)0x7fff001fefd6 = t444;
    *(uint8_t*)0x7fff001fefd5 = t445;
    *(uint8_t*)0x7fff001fefd4 = t446;
    *(uint8_t*)0x7fff001fefd3 = t447;
    *(uint8_t*)0x7fff001fefd2 = t448;
    *(uint8_t*)0x7fff001fefd1 = t449;
    *(uint64_t*)0x7fff001fefd0 = v7352;

    // 0x14004edf0: push rdi
    *(uint8_t*)0x7fff001fefcf = t450;
    *(uint8_t*)0x7fff001fefce = t451;
    *(uint8_t*)0x7fff001fefcd = t452;
    *(uint8_t*)0x7fff001fefcc = t453;
    *(uint8_t*)0x7fff001fefcb = t454;
    *(uint8_t*)0x7fff001fefca = t455;
    *(uint8_t*)0x7fff001fefc9 = t456;
    *(uint64_t*)0x7fff001fefc8 = v7384;

    // 0x14004edf1: push rbp
    *(uint8_t*)0x7fff001fefc7 = t457;
    *(uint8_t*)0x7fff001fefc6 = t458;
    *(uint8_t*)0x7fff001fefc5 = t459;
    *(uint8_t*)0x7fff001fefc4 = t460;
    *(uint8_t*)0x7fff001fefc3 = t461;
    *(uint8_t*)0x7fff001fefc2 = t462;
    *(uint8_t*)0x7fff001fefc1 = t463;
    *(uint64_t*)0x7fff001fefc0 = v7374;

    // 0x14004edf2: push rbx
    *(uint8_t*)0x7fff001fefbf = t464;
    *(uint8_t*)0x7fff001fefbe = t465;
    *(uint8_t*)0x7fff001fefbd = t466;
    *(uint8_t*)0x7fff001fefbc = t467;
    *(uint8_t*)0x7fff001fefbb = t468;
    *(uint8_t*)0x7fff001fefba = t469;
    *(uint8_t*)0x7fff001fefb9 = t470;
    *(uint64_t*)0x7fff001fefb8 = v7382;

    // 0x14004ee47: cmp qword ptr [rsi + 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004effc: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x4;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = 0x14004effe;

    // 0x3529c7966ea3e74b: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t471;
    *(uint8_t*)0x3529c7966ea3e74b = t471;

    // 0x3529c7966ea3e74d: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t472;
    *(uint8_t*)0x3529c7966ea3e74b = t472;

    // 0x3529c7966ea3e74f: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t473;
    *(uint8_t*)0x3529c7966ea3e74b = t473;

    // 0x3529c7966ea3e751: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t474;
    *(uint8_t*)0x3529c7966ea3e74b = t474;

    // 0x3529c7966ea3e753: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t475;
    *(uint8_t*)0x3529c7966ea3e74b = t475;

    // 0x3529c7966ea3e755: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t476;
    *(uint8_t*)0x3529c7966ea3e74b = t476;

    // 0x3529c7966ea3e757: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t477;
    *(uint8_t*)0x3529c7966ea3e74b = t477;

    // 0x3529c7966ea3e759: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t478;
    *(uint8_t*)0x3529c7966ea3e74b = t478;

    // 0x3529c7966ea3e75b: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t479;
    *(uint8_t*)0x3529c7966ea3e74b = t479;

    // 0x3529c7966ea3e75d: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t480;
    *(uint8_t*)0x3529c7966ea3e74b = t480;

    // 0x3529c7966ea3e75f: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t481;
    *(uint8_t*)0x3529c7966ea3e74b = t481;

    // 0x3529c7966ea3e761: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t482;
    *(uint8_t*)0x3529c7966ea3e74b = t482;

    // 0x3529c7966ea3e763: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t483;
    *(uint8_t*)0x3529c7966ea3e74b = t483;

    // 0x3529c7966ea3e765: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t484;
    *(uint8_t*)0x3529c7966ea3e74b = t484;

    // 0x3529c7966ea3e767: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t485;
    *(uint8_t*)0x3529c7966ea3e74b = t485;

    // 0x3529c7966ea3e769: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t486;
    *(uint8_t*)0x3529c7966ea3e74b = t486;

    // 0x3529c7966ea3e76b: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t487;
    *(uint8_t*)0x3529c7966ea3e74b = t487;

    // 0x3529c7966ea3e76d: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t488;
    *(uint8_t*)0x3529c7966ea3e74b = t488;

    // 0x3529c7966ea3e76f: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t489;
    *(uint8_t*)0x3529c7966ea3e74b = t489;

    // 0x3529c7966ea3e771: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t490;
    *(uint8_t*)0x3529c7966ea3e74b = t490;

    // 0x3529c7966ea3e773: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t491;
    *(uint8_t*)0x3529c7966ea3e74b = t491;

    // 0x3529c7966ea3e775: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t492;
    *(uint8_t*)0x3529c7966ea3e74b = t492;

    // 0x3529c7966ea3e777: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t493;
    *(uint8_t*)0x3529c7966ea3e74b = t493;

    // 0x3529c7966ea3e779: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t494;
    *(uint8_t*)0x3529c7966ea3e74b = t494;

    // 0x3529c7966ea3e77b: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t495;
    *(uint8_t*)0x3529c7966ea3e74b = t495;

    // 0x3529c7966ea3e77d: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t496;
    *(uint8_t*)0x3529c7966ea3e74b = t496;

    // 0x3529c7966ea3e77f: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t497;
    *(uint8_t*)0x3529c7966ea3e74b = t497;

    // 0x3529c7966ea3e781: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t498;
    *(uint8_t*)0x3529c7966ea3e74b = t498;

    // 0x3529c7966ea3e783: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t499;
    *(uint8_t*)0x3529c7966ea3e74b = t499;

    // 0x3529c7966ea3e785: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t500;
    *(uint8_t*)0x3529c7966ea3e74b = t500;

    // 0x3529c7966ea3e787: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t501;
    *(uint8_t*)0x3529c7966ea3e74b = t501;

    // 0x3529c7966ea3e789: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t502;
    *(uint8_t*)0x3529c7966ea3e74b = t502;

    // 0x3529c7966ea3e78b: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t503;
    *(uint8_t*)0x3529c7966ea3e74b = t503;

    // 0x3529c7966ea3e78d: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t504;
    *(uint8_t*)0x3529c7966ea3e74b = t504;

    // 0x3529c7966ea3e78f: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t505;
    *(uint8_t*)0x3529c7966ea3e74b = t505;

    // 0x3529c7966ea3e791: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t506;
    *(uint8_t*)0x3529c7966ea3e74b = t506;

    // 0x3529c7966ea3e793: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t507;
    *(uint8_t*)0x3529c7966ea3e74b = t507;

    // 0x3529c7966ea3e795: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t508;
    *(uint8_t*)0x3529c7966ea3e74b = t508;

    // 0x3529c7966ea3e797: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t509;
    *(uint8_t*)0x3529c7966ea3e74b = t509;

    // 0x3529c7966ea3e799: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t510;
    *(uint8_t*)0x3529c7966ea3e74b = t510;

    // 0x3529c7966ea3e79b: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t511;
    *(uint8_t*)0x3529c7966ea3e74b = t511;

    // 0x3529c7966ea3e79d: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t512;
    *(uint8_t*)0x3529c7966ea3e74b = t512;

    // 0x3529c7966ea3e79f: add byte ptr [rax], al
    *(uint8_t*)0x3529c7966ea3e74b = t513;
    *(uint8_t*)0x3529c7966ea3e74b = t513;
```
