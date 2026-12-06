# Devirtualized pseudocode — chain driver_1403f045a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f045a` |
| seed | `0xb100d6fd9cc206fd` |
| insns_emulated | `3555` |
| expected_insns | `970` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcdd337c23154c9e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 927 |
| raw mem_writes | 6090 |
| stmts after lifting | 2055 |
| constant-only writes before fold | 1138 |
| constant-only writes after fold  | 1138 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xcdd337c23154b62c
   rcx = 0x10
   rdx = 0x7fff001ff040
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcdd337c23154c9e4
```

## CSE common sub-expressions

```
    t1 = (v4687 ^ v4683)
    t2 = (v4689 * v4683)
    t3 = (v4700 >> 0x3c)
    t4 = (v4709 >> 0x20)
    t5 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
    t6 = (v4727 ^ v4725)
    t7 = (v4729 * v4725)
    t8 = (v4740 >> 0x3c)
    t9 = (v4749 >> 0x20)
   t10 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t11 = (v4718 ^ v4696)
   t12 = (v4765 * v4683)
   t13 = (v4758 ^ v4736)
   t14 = (v4776 * v4725)
   t15 = (v4772 ^ v4783)
   t16 = (v4794 + v4787)
   t17 = (v4806 ^ v4804)
   t18 = (v4808 * v4804)
   t19 = (v4819 >> 0x3c)
   t20 = (v4828 >> 0x20)
   t21 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
   t22 = (v4837 ^ v4815)
   t23 = (v4844 * v4804)
   t24 = (v4851 ^ v4783)
   t25 = (v4862 ^ v4855)
   t26 = (v4873 ^ v4871)
   t27 = (v4875 * v4871)
   t28 = (v4886 >> 0x3c)
   t29 = (v4895 >> 0x20)
   t30 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t31 = (v4904 ^ v4882)
   t32 = (v4911 * v4871)
   t33 = (v4918 ^ v4783)
   t34 = (v4929 ^ v4922)
   t35 = (v4931 | v4864)
   t36 = concat(0x0, ((v4950 == 1) ? 0x1 : 0x0))
   t37 = (v4956 ^ v4954)
   t38 = (v4958 * v4954)
   t39 = (v4969 >> 0x3c)
   t40 = (v4978 >> 0x20)
   t41 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t42 = (v4987 ^ v4965)
   t43 = (v4994 * v4954)
   t44 = (v5001 ^ v4783)
   t45 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5030)
   t47 = (v5031 * v4796)
   t48 = (v5266 - v5042)
   t49 = (v5268 + 0x4b5a4)
   t50 = (v5276 + v5297)
   t51 = (v5494 - v5501)
   t52 = (v5511 + v5503)
   t53 = (v5616 - v5623)
   t54 = (v5639 + v5631)
   t55 = (v5657 ^ v5653)
   t56 = (v5659 * v5653)
   t57 = (v5670 >> 0x3c)
   t58 = (v5679 >> 0x20)
   t59 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t60 = (v5695 - v5623)
   t61 = (v5688 ^ v5666)
   t62 = (v5713 * v5653)
   t63 = (v5726 ^ v5724)
   t64 = (v5728 * v5724)
   t65 = (v5739 >> 0x3c)
   t66 = (v5748 >> 0x20)
   t67 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t68 = (v5757 ^ v5735)
   t69 = (v5764 * v5724)
   t70 = (v5771 ^ v5720)
   t71 = (v5784 ^ v5782)
   t72 = (v5786 * v5782)
   t73 = (v5797 >> 0x3c)
   t74 = (v5806 >> 0x20)
   t75 = (v5808 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
   t76 = (v5822 ^ v5775)
   t77 = (v5815 ^ v5793)
   t78 = (v5831 * v5782)
   t79 = (v5838 ^ v5720)
   t80 = (v5849 ^ v5842)
   t81 = (v5851 | v5824)
   t82 = (v5867 ^ v5865)
   t83 = (v5869 * v5865)
   t84 = (v5880 >> 0x3c)
   t85 = (v5889 >> 0x20)
   t86 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t87 = (v5898 ^ v5876)
   t88 = (v5905 * v5865)
   t89 = (v5912 ^ v5720)
   t90 = (v5923 ^ v5916)
   t91 = (v5925 | v5858)
   t92 = concat(0x0, ((v5961 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5965)
   t94 = (v5975 ^ v5973)
   t95 = (v5977 * v5973)
   t96 = (v5988 >> 0x3c)
   t97 = (v5997 >> 0x20)
   t98 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
   t99 = (v6006 ^ v5984)
  t100 = (v6013 * v5973)
  t101 = (v6020 ^ v5720)
  t102 = (v6031 - v5623)
  t103 = (v6041 - v5945)
  t104 = (v6057 + v6049)
  t105 = (v6067 + v6069)
  t106 = (v5297 + v6071)
  t107 = (v6106 + v5945)
  t108 = (v6122 + v6114)
  t109 = (v6059 * v5966)
  t110 = (v6124 + v6132)
  t111 = (v6155 | v5943)
  t112 = (v6197 * v6199)
  t113 = (v6278 * v6199)
  t114 = (v6302 + v6284)
  t115 = (v6329 + v6321)
  t116 = (v6199 * v6232)
  t117 = (v6351 - v6367)
  t118 = (v6359 + v6367)
  t119 = (v6371 * v5966)
  t120 = (v6379 + v6387)
  t121 = (v6188 | v3622)
  t122 = (v6408 | v6399)
  t123 = (v6433 - v6435)
  t124 = (v6437 * v6415)
  t125 = (v6445 + v6435)
  t126 = zext<?>(v6472)
  t127 = zext<?>(v6480)
  t128 = zext<?>(v6495)
  t129 = zext<?>(v6498)
  t130 = zext<?>(v6506)
  t131 = (v6521 >> 0x1f)
  t132 = zext<?>(v6530)
  t133 = zext<?>(v6533)
  t134 = zext<?>(v6550)
  t135 = zext<?>(v6553)
  t136 = concat(0x0, (((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6605)
  t138 = zext<?>(v6621)
  t139 = zext<?>(v6630)
  t140 = (v6622 << 0x1f)
  t141 = (v6470 >> 0x3e)
  t142 = concat(0x0, extract<7:0>(v6652))
  t143 = concat(extract<63:8>(v6534), 0x0)
  t144 = concat(extract<63:8>(v6391), (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6765)
  t146 = zext<?>(v6774)
  t147 = concat(extract<63:8>(v6752), ((v6788 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6788 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6788 == 1) ? 0x1 : 0x0)) | (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6788 == 1) ? 0x1 : 0x0)) | (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6652)))
  t151 = concat(0x0, (extract<7:0>(v6652) - ((((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6788 == 1) ? 0x1 : 0x0)) | (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6652))))
  t152 = (v6838 & v6645)
  t153 = zext<?>(v6848)
  t154 = (v6849 << 0x3e)
  t155 = (v6840 | v6851)
  t156 = (v6865 - v6858)
  t157 = (v6867 * v6415)
  t158 = (v6875 + v6858)
  t159 = concat(extract<63:8>(v6858), 0x22)
  t160 = (v6927 * v6916)
  t161 = (v6935 + v6925)
  t162 = (v6962 - v6969)
  t163 = (v6979 + v6971)
  t164 = (v7117 - v6969)
  t165 = (v7126 - v7002)
  t166 = (v7142 + v7134)
  t167 = (v7124 + v7158)
  t168 = -(v7158)
  t169 = (v7174 * v6168)
  t170 = (v7182 + v7166)
  t171 = (v7214 - v7216)
  t172 = (v7218 + v7207)
  t173 = -(v7216)
  t174 = (v7258 + v7248)
  t175 = (v7216 + v7274)
  t176 = -(v7274)
  t177 = (v7290 * v5966)
  t178 = (v7298 + v7282)
  t179 = (v7366 * v5966)
  t180 = (v7376 + v7384)
  t181 = (v6024 - v5042)
  t182 = (v7407 - v7415)
  t183 = (v7425 + v7417)
  t184 = (v7435 + v7415)
  t185 = (v7445 + v7437)
  t186 = (v7427 * v5966)
  t187 = (v7447 + v7455)
  t188 = (v7560 * v5966)
  t189 = (v7596 + v7568)
  t190 = (v7612 + v7604)
  t191 = (v7614 + v6136)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v3306)
  t277 = extract<55:48>(v3306)
  t278 = extract<47:40>(v3306)
  t279 = extract<39:32>(v3306)
  t280 = extract<31:24>(v3306)
  t281 = extract<23:16>(v3306)
  t282 = extract<15:8>(v3306)
  t283 = extract<63:56>(v3319)
  t284 = extract<55:48>(v3319)
  t285 = extract<47:40>(v3319)
  t286 = extract<39:32>(v3319)
  t287 = extract<31:24>(v3319)
  t288 = extract<23:16>(v3319)
  t289 = extract<15:8>(v3319)
  t290 = extract<63:56>(v3332)
  t291 = extract<55:48>(v3332)
  t292 = extract<47:40>(v3332)
  t293 = extract<39:32>(v3332)
  t294 = extract<31:24>(v3332)
  t295 = extract<23:16>(v3332)
  t296 = extract<15:8>(v3332)
  t297 = extract<63:56>(v3345)
  t298 = extract<55:48>(v3345)
  t299 = extract<47:40>(v3345)
  t300 = extract<39:32>(v3345)
  t301 = extract<31:24>(v3345)
  t302 = extract<23:16>(v3345)
  t303 = extract<15:8>(v3345)
  t304 = extract<63:56>(v3360)
  t305 = extract<55:48>(v3360)
  t306 = extract<47:40>(v3360)
  t307 = extract<39:32>(v3360)
  t308 = extract<31:24>(v3360)
  t309 = extract<23:16>(v3360)
  t310 = extract<15:8>(v3360)
  t311 = extract<63:56>(v3373)
  t312 = extract<55:48>(v3373)
  t313 = extract<47:40>(v3373)
  t314 = extract<39:32>(v3373)
  t315 = extract<31:24>(v3373)
  t316 = extract<23:16>(v3373)
  t317 = extract<15:8>(v3373)
  t318 = extract<63:56>(v3386)
  t319 = extract<55:48>(v3386)
  t320 = extract<47:40>(v3386)
  t321 = extract<39:32>(v3386)
  t322 = extract<31:24>(v3386)
  t323 = extract<23:16>(v3386)
  t324 = extract<15:8>(v3386)
  t325 = extract<63:56>(v3399)
  t326 = extract<55:48>(v3399)
  t327 = extract<47:40>(v3399)
  t328 = extract<39:32>(v3399)
  t329 = extract<31:24>(v3399)
  t330 = extract<23:16>(v3399)
  t331 = extract<15:8>(v3399)
  t332 = (v5005 - v5012)
  t333 = (extract<31:0>(v5028) & extract<31:0>(v4952))
  t334 = extract<63:56>(v5042)
  t335 = extract<55:48>(v5042)
  t336 = extract<47:40>(v5042)
  t337 = extract<39:32>(v5042)
  t338 = extract<31:24>(v5042)
  t339 = extract<23:16>(v5042)
  t340 = extract<15:8>(v5042)
  t341 = (extract<31:0>(v5963) & 0x1)
  t342 = extract<63:56>(v6071)
  t343 = extract<55:48>(v6071)
  t344 = extract<47:40>(v6071)
  t345 = extract<39:32>(v6071)
  t346 = extract<31:24>(v6071)
  t347 = extract<23:16>(v6071)
  t348 = extract<15:8>(v6071)
  t349 = extract<63:56>(v6136)
  t350 = extract<55:48>(v6136)
  t351 = extract<47:40>(v6136)
  t352 = extract<39:32>(v6136)
  t353 = extract<31:24>(v6136)
  t354 = extract<23:16>(v6136)
  t355 = extract<15:8>(v6136)
  t356 = extract<63:56>(v6168)
  t357 = extract<55:48>(v6168)
  t358 = extract<47:40>(v6168)
  t359 = extract<39:32>(v6168)
  t360 = extract<31:24>(v6168)
  t361 = extract<23:16>(v6168)
  t362 = extract<15:8>(v6168)
  t363 = extract<63:56>(v6415)
  t364 = extract<55:48>(v6415)
  t365 = extract<47:40>(v6415)
  t366 = extract<39:32>(v6415)
  t367 = extract<31:24>(v6415)
  t368 = extract<23:16>(v6415)
  t369 = extract<15:8>(v6415)
  t370 = extract<63:56>(v6449)
  t371 = extract<55:48>(v6449)
  t372 = extract<47:40>(v6449)
  t373 = extract<39:32>(v6449)
  t374 = extract<31:24>(v6449)
  t375 = extract<23:16>(v6449)
  t376 = extract<15:8>(v6449)
  t377 = extract<31:0>(v6470)
  t378 = (v6495 & 0x7fffffff)
  t379 = (v6480 & 0x7fffffff)
  t380 = extract<31:0>(v6523)
  t381 = (v6530 & 0x7fffffff)
  t382 = -(v6506)
  t383 = (v6550 & 0x7fffffff)
  t384 = -(extract<31:0>(v6593))
  t385 = (0x7fffffff & v6621)
  t386 = (v6630 - v6605)
  t387 = extract<63:56>(v6726)
  t388 = extract<55:48>(v6726)
  t389 = extract<47:40>(v6726)
  t390 = extract<39:32>(v6726)
  t391 = extract<31:24>(v6726)
  t392 = extract<23:16>(v6726)
  t393 = extract<15:8>(v6726)
  t394 = extract<63:56>(v6391)
  t395 = extract<55:48>(v6391)
  t396 = extract<47:40>(v6391)
  t397 = extract<39:32>(v6391)
  t398 = extract<31:24>(v6391)
  t399 = extract<23:16>(v6391)
  t400 = extract<15:8>(v6391)
  t401 = extract<63:56>(v6752)
  t402 = extract<55:48>(v6752)
  t403 = extract<47:40>(v6752)
  t404 = extract<39:32>(v6752)
  t405 = extract<31:24>(v6752)
  t406 = extract<23:16>(v6752)
  t407 = extract<15:8>(v6752)
  t408 = (v6553 + extract<31:0>(v6593))
  t409 = -(v6765)
  t410 = (v6774 & 0x7fffffff)
  t411 = (extract<7:0>(v6652) - ((((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6788 == 1) ? 0x1 : 0x0)) | (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6652)))
  t412 = zext<?>(v6847)
  t413 = extract<63:56>(v6879)
  t414 = extract<55:48>(v6879)
  t415 = extract<47:40>(v6879)
  t416 = extract<39:32>(v6879)
  t417 = extract<31:24>(v6879)
  t418 = extract<23:16>(v6879)
  t419 = extract<15:8>(v6879)
  t420 = extract<63:56>(v6939)
  t421 = extract<55:48>(v6939)
  t422 = extract<47:40>(v6939)
  t423 = extract<39:32>(v6939)
  t424 = extract<31:24>(v6939)
  t425 = extract<23:16>(v6939)
  t426 = extract<15:8>(v6939)
  t427 = extract<63:56>(v7186)
  t428 = extract<55:48>(v7186)
  t429 = extract<47:40>(v7186)
  t430 = extract<39:32>(v7186)
  t431 = extract<31:24>(v7186)
  t432 = extract<23:16>(v7186)
  t433 = extract<15:8>(v7186)
  t434 = extract<63:56>(v7302)
  t435 = extract<55:48>(v7302)
  t436 = extract<47:40>(v7302)
  t437 = extract<39:32>(v7302)
  t438 = extract<31:24>(v7302)
  t439 = extract<23:16>(v7302)
  t440 = extract<15:8>(v7302)
  t441 = extract<63:56>(v7388)
  t442 = extract<55:48>(v7388)
  t443 = extract<47:40>(v7388)
  t444 = extract<39:32>(v7388)
  t445 = extract<31:24>(v7388)
  t446 = extract<23:16>(v7388)
  t447 = extract<15:8>(v7388)
  t448 = extract<63:56>(v7459)
  t449 = extract<55:48>(v7459)
  t450 = extract<47:40>(v7459)
  t451 = extract<39:32>(v7459)
  t452 = extract<31:24>(v7459)
  t453 = extract<23:16>(v7459)
  t454 = extract<15:8>(v7459)
  t455 = extract<7:0>(v7688)
  t456 = (0x2 * extract<7:0>(v7688))
  t457 = (0x3 * extract<7:0>(v7688))
  t458 = (0x4 * extract<7:0>(v7688))
  t459 = (0x5 * extract<7:0>(v7688))
  t460 = (0x6 * extract<7:0>(v7688))
  t461 = (0x7 * extract<7:0>(v7688))
  t462 = (0x8 * extract<7:0>(v7688))
  t463 = (0x9 * extract<7:0>(v7688))
  t464 = (0xa * extract<7:0>(v7688))
  t465 = (0xb * extract<7:0>(v7688))
  t466 = (0xc * extract<7:0>(v7688))
  t467 = (0xd * extract<7:0>(v7688))
  t468 = (0xe * extract<7:0>(v7688))
  t469 = (0xf * extract<7:0>(v7688))
  t470 = (0x10 * extract<7:0>(v7688))
  t471 = (0x11 * extract<7:0>(v7688))
  t472 = (0x12 * extract<7:0>(v7688))
  t473 = (0x13 * extract<7:0>(v7688))
  t474 = (0x14 * extract<7:0>(v7688))
  t475 = (0x15 * extract<7:0>(v7688))
  t476 = (0x16 * extract<7:0>(v7688))
  t477 = (0x17 * extract<7:0>(v7688))
  t478 = (0x18 * extract<7:0>(v7688))
  t479 = (0x19 * extract<7:0>(v7688))
  t480 = (0x1a * extract<7:0>(v7688))
  t481 = (0x1b * extract<7:0>(v7688))
  t482 = (0x1c * extract<7:0>(v7688))
  t483 = (0x1d * extract<7:0>(v7688))
  t484 = (0x1e * extract<7:0>(v7688))
  t485 = (0x1f * extract<7:0>(v7688))
  t486 = (0x20 * extract<7:0>(v7688))
  t487 = (0x21 * extract<7:0>(v7688))
  t488 = (0x22 * extract<7:0>(v7688))
  t489 = (0x23 * extract<7:0>(v7688))
  t490 = (0x24 * extract<7:0>(v7688))
  t491 = (0x25 * extract<7:0>(v7688))
  t492 = (0x26 * extract<7:0>(v7688))
  t493 = (0x27 * extract<7:0>(v7688))
  t494 = (0x28 * extract<7:0>(v7688))
  t495 = (0x29 * extract<7:0>(v7688))
  t496 = (0x2a * extract<7:0>(v7688))
  t497 = (0x2b * extract<7:0>(v7688))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142819b0d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424edc68: mov rbp, rsp
    rbp = v2770;

    // 0x1424edc72: mov r13, r12
    r13 = v2673;

    // 0x1424edc75: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1424edc81: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1424edc8d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1424edcbb: mov r10, rsi
    r10 = v2849;

    // 0x1424edcbe: xor r10, r9
    r10 = v2851;

    // 0x1424edcc5: mov rcx, r10
    rcx = v2862;

    // 0x1424edccc: mov rdi, r10
    rdi = v2862;

    // 0x1424edcf4: mov r10, rsi
    r10 = v2849;

    // 0x1424edcf7: xor r10, r9
    r10 = v2912;

    // 0x1424edcfe: mov rcx, r10
    rcx = v2923;

    // 0x1424edd05: mov r8, r10
    r8 = v2923;

    // 0x1424edd23: mov r10, rsi
    r10 = v2849;

    // 0x1424edd26: xor r10, r9
    r10 = v2970;

    // 0x1424edd2d: mov rcx, r10
    rcx = v2981;

    // 0x1424edd34: mov r11, r10
    r11 = v2981;

    // 0x1424edd64: or rcx, r14
    rcx = v3012;

    // 0x1424edd74: xor rsi, r8
    rsi = v3062;

    // 0x1424edd7b: mov rcx, rsi
    rcx = v3071;

    // 0x1424edd82: mov r9, rsi
    r9 = v3071;

    // 0x1424eddab: imul rsi, rdx
    rsi = v2893;

    // 0x1424eddbd: mov r11, r15
    r11 = v2820;

    // 0x1424eddda: mov r8, rdi
    r8 = v3183;

    // 0x1424ede20: or rdx, r8
    rdx = v3185;

    // 0x1424ede23: imul rdi, rdx
    rdi = v3263;

    // 0x1424ede2e: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x1424ede36: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x1424ede41: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1424ede49: mov rsi, qword ptr [r13 + 0x50]
    rsi = v2054;

    // 0x1424ede51: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x1424ede5f: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1424ede66: mov rsi, qword ptr [r13 + 0xe8]
    rsi = v2051;

    // 0x1424ede74: mov rsi, qword ptr [r13 + 0x120]
    rsi = v2057;

    // 0x1424ede82: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x1424ede90: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x1424edea8: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x1424edeb0: or r8, rcx
    r8 = v3412;

    // 0x1424edebd: mov rdi, r8
    rdi = v3434;

    // 0x1424edec0: mov r10, r8
    r10 = v3434;

    // 0x1424edec3: xor rdi, rsi
    rdi = v3441;

    // 0x1424edeca: mov rcx, rdi
    rcx = v3454;

    // 0x1424eded1: mov rbx, rdi
    rbx = v3454;

    // 0x1424edee5: mov r9, r10
    r9 = v3445;

    // 0x1424edee8: mov r14, r10
    r14 = v3445;

    // 0x1424edeeb: xor r9, r8
    r9 = v3483;

    // 0x1424edef2: mov rcx, r9
    rcx = v3496;

    // 0x1424edef9: mov r10, r9
    r10 = v3496;

    // 0x1424edf1b: mov r13, r11
    r13 = v3152;

    // 0x1424edf24: mov r11, rax
    r11 = v3358;

    // 0x1424edf54: mov rax, r8
    rax = v3622;

    // 0x1424edf68: mov r9, r14
    r9 = v3487;

    // 0x1424edf6f: mov r8, r14
    r8 = v3487;

    // 0x1424edf72: xor r8, rdi
    r8 = v3637;

    // 0x1424edf79: mov rcx, r8
    rcx = v3661;

    // 0x1424edf80: mov r10, r8
    r10 = v3661;

    // 0x1424edfb4: mov r14, rcx
    r14 = v3746;

    // 0x1424edfc5: mov r8, r9
    r8 = v3639;

    // 0x1424edfc8: xor r8, rdi
    r8 = v3761;

    // 0x1424edfcf: mov rcx, r8
    rcx = v3772;

    // 0x1424edfd6: mov r10, r8
    r10 = v3772;

    // 0x1424edfe7: mov rcx, r14
    rcx = v3748;

    // 0x1424ee014: or rcx, rdi
    rcx = v3814;

    // 0x1424ee01b: imul rdi, rcx
    rdi = v3870;

    // 0x1424ee026: mov r8, r9
    r8 = v3876;

    // 0x1424ee03c: imul rsi, rdx
    rsi = v3896;

    // 0x1424ee063: imul r12, rcx
    r12 = v3962;

    // 0x1424ee06a: imul rsi, rdx
    rsi = v3982;

    // 0x1424ee085: mov r8, r13
    r8 = v3549;

    // 0x1424ee08b: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x1424ee0ad: imul rsi, rcx
    rsi = v4070;

    // 0x1424ee0b1: mov rcx, r13
    rcx = v4040;

    // 0x1424ee0b4: mov rdi, r9
    rdi = v3876;

    // 0x1424ee0da: mov r10, r8
    r10 = v4031;

    // 0x1424ee0e4: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4112;

    // 0x1424ee100: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x1424ee104: mov rax, r8
    rax = v4191;

    // 0x1424ee11f: mov rdi, rax
    rdi = v4208;

    // 0x1424ee122: mov rsi, rdx
    rsi = v4209;

    // 0x1424ee127: mov r9, qword ptr [rbp - 0x18]
    r9 = v3183;

    // 0x1424ee12b: imul r11, r9
    r11 = v4183;

    // 0x1424ee156: mov r8, rdx
    r8 = v4252;

    // 0x1424ee159: mov rcx, rax
    rcx = v4251;

    // 0x1424ee15c: add rcx, rdi
    rcx = v4213;

    // 0x1424ee18b: mov rdx, rcx
    rdx = v4260;

    // 0x1424ee197: mov r13, rcx
    r13 = v4260;

    // 0x1424ee1cb: mov rax, rcx
    rax = v4260;

    // 0x1424ee235: mov rax, rcx
    rax = v4615;

    // 0x1424ee255: imul rcx, r9
    rcx = v4653;

    // 0x1424ee266: mov r12, qword ptr [rbp - 0x28]
    r12 = v3319;

    // 0x1424ee26a: mov r8, r12
    r8 = v4685;

    // 0x1424ee26d: xor r8, rdx
    r8 = t1;

    // 0x1424ee270: imul r8, rdx
    r8 = t2;

    // 0x1424ee274: mov rcx, r8
    rcx = v4696;

    // 0x1424ee277: shr rcx, 0x3c
    rcx = t3;

    // 0x1424ee27b: mov rdi, r8
    rdi = v4696;

    // 0x1424ee27e: shr rdi, 0x20
    rdi = t4;

    // 0x1424ee282: shr rdi, cl
    rdi = t5;

    // 0x1424ee28f: mov rbx, r12
    rbx = v4685;

    // 0x1424ee292: xor rbx, r10
    rbx = t6;

    // 0x1424ee295: imul rbx, r10
    rbx = t7;

    // 0x1424ee299: mov rcx, rbx
    rcx = v4736;

    // 0x1424ee29c: shr rcx, 0x3c
    rcx = t8;

    // 0x1424ee2a0: mov rsi, rbx
    rsi = v4736;

    // 0x1424ee2a3: shr rsi, 0x20
    rsi = t9;

    // 0x1424ee2a7: shr rsi, cl
    rsi = t10;

    // 0x1424ee2aa: xor rdi, r8
    rdi = t11;

    // 0x1424ee2ad: imul rdi, rdx
    rdi = t12;

    // 0x1424ee2b1: xor rsi, rbx
    rsi = t13;

    // 0x1424ee2b4: imul rsi, r10
    rsi = t14;

    // 0x1424ee2b8: xor rdi, rsi
    rdi = t15;

    // 0x1424ee2c5: add rdx, rdi
    rdx = t16;

    // 0x1424ee2d2: mov r8, r12
    r8 = v4685;

    // 0x1424ee2d5: xor r8, rdi
    r8 = t17;

    // 0x1424ee2d8: imul r8, rdi
    r8 = t18;

    // 0x1424ee2dc: mov rcx, r8
    rcx = v4815;

    // 0x1424ee2df: shr rcx, 0x3c
    rcx = t19;

    // 0x1424ee2e3: mov r10, r8
    r10 = v4815;

    // 0x1424ee2e6: shr r10, 0x20
    r10 = t20;

    // 0x1424ee2ea: shr r10, cl
    r10 = t21;

    // 0x1424ee2ed: xor r10, r8
    r10 = t22;

    // 0x1424ee2f0: imul r10, rdi
    r10 = t23;

    // 0x1424ee2f4: xor r10, rsi
    r10 = t24;

    // 0x1424ee301: xor r8, r10
    r8 = t25;

    // 0x1424ee30e: mov r10, r12
    r10 = v4685;

    // 0x1424ee311: xor r10, rdi
    r10 = t26;

    // 0x1424ee314: imul r10, rdi
    r10 = t27;

    // 0x1424ee318: mov rcx, r10
    rcx = v4882;

    // 0x1424ee31b: shr rcx, 0x3c
    rcx = t28;

    // 0x1424ee31f: mov rbx, r10
    rbx = v4882;

    // 0x1424ee322: shr rbx, 0x20
    rbx = t29;

    // 0x1424ee326: shr rbx, cl
    rbx = t30;

    // 0x1424ee329: xor rbx, r10
    rbx = t31;

    // 0x1424ee32c: imul rbx, rdi
    rbx = t32;

    // 0x1424ee330: xor rbx, rsi
    rbx = t33;

    // 0x1424ee33d: xor rcx, rbx
    rcx = t34;

    // 0x1424ee342: or rcx, r8
    rcx = t35;

    // 0x1424ee345: sete dil
    rdi = t36;

    // 0x1424ee353: mov r10, r12
    r10 = v4685;

    // 0x1424ee356: xor r10, r8
    r10 = t37;

    // 0x1424ee359: imul r10, r8
    r10 = t38;

    // 0x1424ee35d: mov rcx, r10
    rcx = v4965;

    // 0x1424ee360: shr rcx, 0x3c
    rcx = t39;

    // 0x1424ee364: mov rbx, r10
    rbx = v4965;

    // 0x1424ee367: shr rbx, 0x20
    rbx = t40;

    // 0x1424ee36b: shr rbx, cl
    rbx = t41;

    // 0x1424ee36e: xor rbx, r10
    rbx = t42;

    // 0x1424ee371: imul rbx, r8
    rbx = t43;

    // 0x1424ee375: xor rbx, rsi
    rbx = t44;

    // 0x1424ee398: sete cl
    rcx = t45;

    // 0x1424ee39b: and ecx, edi
    rcx = t46;

    // 0x1424ee39d: imul rcx, rdx
    rcx = t47;

    // 0x1424ee3a1: mov r10, rcx
    r10 = v5038;

    // 0x1424ee3ae: mov rdi, r13
    rdi = v5024;

    // 0x1424ee3b1: xor rdi, rdx
    rdi = v5044;

    // 0x1424ee3b8: mov rcx, rdi
    rcx = v5055;

    // 0x1424ee3bf: mov rsi, rdi
    rsi = v5055;

    // 0x1424ee3d6: mov r9, r13
    r9 = v5024;

    // 0x1424ee3d9: xor r9, r8
    r9 = v5091;

    // 0x1424ee3e0: mov rcx, r9
    rcx = v5102;

    // 0x1424ee3e7: mov rdi, r9
    rdi = v5102;

    // 0x1424ee409: mov r8, r13
    r8 = v5024;

    // 0x1424ee40c: xor r8, rdx
    r8 = v5153;

    // 0x1424ee413: mov rcx, r8
    rcx = v5164;

    // 0x1424ee41a: mov r9, r8
    r9 = v5164;

    // 0x1424ee448: mov r12, qword ptr [rbp - 0x58]
    r12 = v4031;

    // 0x1424ee458: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3215;

    // 0x1424ee470: sub rdx, r10
    rdx = t48;

    // 0x1424ee473: mov r14, r10
    r14 = v5042;

    // 0x1424ee47a: add rdx, 0x4b5a4
    rdx = t49;

    // 0x1424ee481: imul rdx, r8
    rdx = v5289;

    // 0x1424ee492: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4010;

    // 0x1424ee4af: mov r9, r13
    r9 = v5024;

    // 0x1424ee4b2: xor r9, r8
    r9 = v5327;

    // 0x1424ee4b9: mov rcx, r9
    rcx = v5338;

    // 0x1424ee4c0: mov r10, r9
    r10 = v5338;

    // 0x1424ee4ca: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4154;

    // 0x1424ee4dc: mov r9, rbx
    r9 = v5246;

    // 0x1424ee4fd: mov r10, rcx
    r10 = v5423;

    // 0x1424ee50e: mov rdi, r13
    rdi = v5024;

    // 0x1424ee511: xor rdi, rax
    rdi = v5443;

    // 0x1424ee518: mov rcx, rdi
    rcx = v5454;

    // 0x1424ee51f: mov r8, rdi
    r8 = v5454;

    // 0x1424ee533: lea rdi, [r14 + rdx]
    rdi = t50;

    // 0x1424ee537: sub r8, rdi
    r8 = t51;

    // 0x1424ee544: add r11, r8
    r11 = t52;

    // 0x1424ee54b: mov rax, qword ptr [rbp - 0x88]
    rax = v3830;

    // 0x1424ee562: mov r8, qword ptr [rbp - 0x30]
    r8 = v3609;

    // 0x1424ee577: mov r9, qword ptr [rbp - 0x38]
    r9 = v3487;

    // 0x1424ee57b: xor r9, rax
    r9 = v5565;

    // 0x1424ee582: mov rcx, r9
    rcx = v5576;

    // 0x1424ee589: mov rsi, r9
    rsi = v5576;

    // 0x1424ee5a1: add rdi, r11
    rdi = v5501;

    // 0x1424ee5a4: sub rsi, rdi
    rsi = t53;

    // 0x1424ee5b1: add r9, rsi
    r9 = t54;

    // 0x1424ee5c2: mov r14, qword ptr [rbp - 0x40]
    r14 = v3332;

    // 0x1424ee5c6: mov r10, r14
    r10 = v5655;

    // 0x1424ee5c9: xor r10, r8
    r10 = t55;

    // 0x1424ee5cc: imul r10, r8
    r10 = t56;

    // 0x1424ee5d0: mov rcx, r10
    rcx = v5666;

    // 0x1424ee5d3: shr rcx, 0x3c
    rcx = t57;

    // 0x1424ee5d7: mov rax, r10
    rax = v5666;

    // 0x1424ee5da: shr rax, 0x20
    rax = t58;

    // 0x1424ee5de: shr rax, cl
    rax = t59;

    // 0x1424ee5eb: sub rsi, rdi
    rsi = t60;

    // 0x1424ee5ee: sub rsi, r9
    rsi = v5697;

    // 0x1424ee5f1: xor rax, r10
    rax = t61;

    // 0x1424ee5f4: imul rax, r8
    rax = t62;

    // 0x1424ee602: mov rbx, r14
    rbx = v5655;

    // 0x1424ee605: xor rbx, r10
    rbx = t63;

    // 0x1424ee608: imul rbx, r10
    rbx = t64;

    // 0x1424ee60c: mov rcx, rbx
    rcx = v5735;

    // 0x1424ee60f: shr rcx, 0x3c
    rcx = t65;

    // 0x1424ee613: mov r8, rbx
    r8 = v5735;

    // 0x1424ee616: shr r8, 0x20
    r8 = t66;

    // 0x1424ee61a: shr r8, cl
    r8 = t67;

    // 0x1424ee61d: xor r8, rbx
    r8 = t68;

    // 0x1424ee620: imul r8, r10
    r8 = t69;

    // 0x1424ee624: xor r8, rax
    r8 = t70;

    // 0x1424ee631: mov rbx, r14
    rbx = v5655;

    // 0x1424ee634: xor rbx, r10
    rbx = t71;

    // 0x1424ee637: imul rbx, r10
    rbx = t72;

    // 0x1424ee63b: mov rcx, rbx
    rcx = v5793;

    // 0x1424ee63e: shr rcx, 0x3c
    rcx = t73;

    // 0x1424ee642: mov r15, rbx
    r15 = v5793;

    // 0x1424ee645: shr r15, 0x20
    r15 = t74;

    // 0x1424ee649: shr r15, cl
    r15 = t75;

    // 0x1424ee656: xor rcx, r8
    rcx = t76;

    // 0x1424ee659: xor r15, rbx
    r15 = t77;

    // 0x1424ee65c: imul r15, r10
    r15 = t78;

    // 0x1424ee660: xor r15, rax
    r15 = t79;

    // 0x1424ee66d: xor r8, r15
    r8 = t80;

    // 0x1424ee670: or r8, rcx
    r8 = t81;

    // 0x1424ee67d: mov rbx, r14
    rbx = v5655;

    // 0x1424ee680: xor rbx, r10
    rbx = t82;

    // 0x1424ee683: imul rbx, r10
    rbx = t83;

    // 0x1424ee687: mov rcx, rbx
    rcx = v5876;

    // 0x1424ee68a: shr rcx, 0x3c
    rcx = t84;

    // 0x1424ee68e: mov r15, rbx
    r15 = v5876;

    // 0x1424ee691: shr r15, 0x20
    r15 = t85;

    // 0x1424ee695: shr r15, cl
    r15 = t86;

    // 0x1424ee698: xor r15, rbx
    r15 = t87;

    // 0x1424ee69b: imul r15, r10
    r15 = t88;

    // 0x1424ee69f: xor r15, rax
    r15 = t89;

    // 0x1424ee6ac: xor rcx, r15
    rcx = t90;

    // 0x1424ee6af: mov r10, qword ptr [rbp - 0x18]
    r10 = v3183;

    // 0x1424ee6bc: imul rsi, rbx
    rsi = v5705;

    // 0x1424ee6c3: or rcx, r8
    rcx = t91;

    // 0x1424ee6c6: sete r15b
    r15 = t92;

    // 0x1424ee6ca: and r15d, r10d
    r15 = t93;

    // 0x1424ee6d7: mov r10, r14
    r10 = v5655;

    // 0x1424ee6da: xor r10, r8
    r10 = t94;

    // 0x1424ee6dd: imul r10, r8
    r10 = t95;

    // 0x1424ee6e1: mov rcx, r10
    rcx = v5984;

    // 0x1424ee6e4: shr rcx, 0x3c
    rcx = t96;

    // 0x1424ee6e8: mov r14, r10
    r14 = v5984;

    // 0x1424ee6eb: shr r14, 0x20
    r14 = t97;

    // 0x1424ee6ef: shr r14, cl
    r14 = t98;

    // 0x1424ee6f2: xor r14, r10
    r14 = t99;

    // 0x1424ee6f5: imul r14, r8
    r14 = t100;

    // 0x1424ee6f9: xor r14, rax
    r14 = t101;

    // 0x1424ee6fc: mov rax, r14
    rax = v6024;

    // 0x1424ee6ff: sub rax, rdi
    rax = t102;

    // 0x1424ee702: sub rax, r9
    rax = v6033;

    // 0x1424ee705: sub rax, rsi
    rax = t103;

    // 0x1424ee712: add rcx, rax
    rcx = t104;

    // 0x1424ee715: mov rax, qword ptr [rbp - 0x78]
    rax = v3293;

    // 0x1424ee719: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5042;

    // 0x1424ee71d: add rax, rdi
    rax = t105;

    // 0x1424ee724: add rdx, rax
    rdx = t106;

    // 0x1424ee727: add rdx, r11
    rdx = v6090;

    // 0x1424ee72a: add rdx, r9
    rdx = v6098;

    // 0x1424ee72d: add rdx, rsi
    rdx = t107;

    // 0x1424ee73a: add rax, rdx
    rax = t108;

    // 0x1424ee73d: imul rcx, r15
    rcx = t109;

    // 0x1424ee741: add rax, rcx
    rax = t110;

    // 0x1424ee748: mov rdx, r15
    rdx = v5966;

    // 0x1424ee74f: or rdx, rbx
    rdx = t111;

    // 0x1424ee756: mov rax, qword ptr [rbp - 0xd8]
    rax = v3240;

    // 0x1424ee75d: or rdx, rax
    rdx = v6168;

    // 0x1424ee76e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3306;

    // 0x1424ee775: imul rdi, r10
    rdi = t112;

    // 0x1424ee782: or rsi, qword ptr [rbp - 0x20]
    rsi = v5423;

    // 0x1424ee794: mov r9, rsi
    r9 = v6228;

    // 0x1424ee79b: add r9, rdi
    r9 = v6201;

    // 0x1424ee7ab: mov rax, r13
    rax = v5024;

    // 0x1424ee7b5: imul rcx, r10
    rcx = t113;

    // 0x1424ee7b9: add rcx, rsi
    rcx = v6280;

    // 0x1424ee7bc: add rax, rcx
    rax = v6284;

    // 0x1424ee7cc: add rdi, rcx
    rdi = t114;

    // 0x1424ee7d4: sub rdi, rax
    rdi = v6309;

    // 0x1424ee7e1: add rcx, rdi
    rcx = t115;

    // 0x1424ee7e4: imul r10, r8
    r10 = t116;

    // 0x1424ee7e8: sub rsi, rax
    rsi = v6248;

    // 0x1424ee7eb: add rsi, r10
    rsi = v6339;

    // 0x1424ee7ee: add rax, r9
    rax = v6240;

    // 0x1424ee7f1: imul rcx, rbx
    rcx = v6331;

    // 0x1424ee7f5: sub rsi, rcx
    rsi = t117;

    // 0x1424ee7f8: add rax, rcx
    rax = t118;

    // 0x1424ee7fb: imul rsi, r15
    rsi = t119;

    // 0x1424ee7ff: add rax, rsi
    rax = t120;

    // 0x1424ee802: or rdx, qword ptr [rbp - 0xc8]
    rdx = t121;

    // 0x1424ee809: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3746;

    // 0x1424ee814: or rsi, rdx
    rsi = t122;

    // 0x1424ee81b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3319;

    // 0x1424ee81f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3386;

    // 0x1424ee826: sub rcx, rdx
    rcx = t123;

    // 0x1424ee829: imul rcx, rsi
    rcx = t124;

    // 0x1424ee82d: add rcx, rdx
    rcx = t125;

    // 0x1424ee837: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3345;

    // 0x1424ee83e: or ecx, r10d
    rcx = t126;

    // 0x1424ee841: lea r8d, [r10 + r13]
    r8 = t127;

    // 0x1424ee845: mov edx, r8d
    rdx = t127;

    // 0x1424ee850: mov r11d, r10d
    r11 = t128;

    // 0x1424ee853: and r11d, ecx
    r11 = t129;

    // 0x1424ee856: and edx, ecx
    rdx = t130;

    // 0x1424ee85b: mov rsi, r10
    rsi = v6470;

    // 0x1424ee85e: shr rsi, 0x1f
    rsi = t131;

    // 0x1424ee862: mov r9d, esi
    r9 = t132;

    // 0x1424ee865: and r9d, ecx
    r9 = t133;

    // 0x1424ee868: mov r12, r13
    r12 = v5024;

    // 0x1424ee86f: lea ebx, [r12 + rsi]
    rbx = t134;

    // 0x1424ee873: or esi, r12d
    rsi = t135;

    // 0x1424ee885: seta r11b
    r11 = t136;

    // 0x1424ee889: add ebx, edi
    rbx = t134;

    // 0x1424ee88b: mov edx, ebx
    rdx = t134;

    // 0x1424ee88d: and edx, ecx
    rdx = t137;

    // 0x1424ee891: sub ebx, r11d
    rbx = t138;

    // 0x1424ee894: and ecx, ebx
    rcx = t139;

    // 0x1424ee896: shl rbx, 0x1f
    rbx = t140;

    // 0x1424ee89a: or r8, rbx
    r8 = v6638;

    // 0x1424ee89d: shr r10, 0x3e
    r10 = t141;

    // 0x1424ee8a8: or bl, r10b
    rbx = t142;

    // 0x1424ee8ae: seta r9b
    r9 = t143;

    // 0x1424ee8c8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x1424ee8cf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6136;

    // 0x1424ee8dc: seta al
    rax = t144;

    // 0x1424ee8df: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6449;

    // 0x1424ee8e8: add esi, r11d
    rsi = t145;

    // 0x1424ee8eb: neg esi
    rsi = t146;

    // 0x1424ee8f3: sete cl
    rcx = t147;

    // 0x1424ee8f6: add r13b, r10b
    r13 = t142;

    // 0x1424ee8f9: add r13b, dil
    r13 = t142;

    // 0x1424ee8fc: and r11b, cl
    r11 = t148;

    // 0x1424ee8ff: or r11b, al
    r11 = t149;

    // 0x1424ee902: add r11b, bl
    r11 = t150;

    // 0x1424ee905: sub r13b, r11b
    r13 = t151;

    // 0x1424ee912: and rax, r8
    rax = t152;

    // 0x1424ee915: movzx ecx, r13b
    rcx = t153;

    // 0x1424ee919: shl rcx, 0x3e
    rcx = t154;

    // 0x1424ee91d: or rax, rcx
    rax = t155;

    // 0x1424ee920: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3360;

    // 0x1424ee927: sub rcx, rax
    rcx = t156;

    // 0x1424ee92a: imul rcx, qword ptr [rbp - 0x48]
    rcx = t157;

    // 0x1424ee92f: add rcx, rax
    rcx = t158;

    // 0x1424ee93a: mov al, byte ptr [rbp - 1]
    rax = t159;

    // 0x1424ee93d: or al, byte ptr [rbp - 2]
    rax = t159;

    // 0x1424ee946: or rax, r15
    rax = v5966;

    // 0x1424ee949: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x1424ee94d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4615;

    // 0x1424ee957: imul rcx, rax
    rcx = t160;

    // 0x1424ee95b: add rcx, rdx
    rcx = t161;

    // 0x1424ee970: mov r13, qword ptr [rbp - 0x58]
    r13 = v4031;

    // 0x1424ee977: mov r9, qword ptr [rbp - 0x100]
    r9 = v3373;

    // 0x1424ee97e: sub rax, r9
    rax = t162;

    // 0x1424ee98b: add rcx, rax
    rcx = t163;

    // 0x1424ee98e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5423;

    // 0x1424ee992: mov rax, rbx
    rax = v6989;

    // 0x1424ee995: mov r10, qword ptr [rbp - 0x90]
    r10 = v5248;

    // 0x1424ee99c: or rax, r10
    rax = v6993;

    // 0x1424ee99f: imul rax, rcx
    rax = v6981;

    // 0x1424ee9ad: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3412;

    // 0x1424ee9b4: mov rdi, r11
    rdi = v7008;

    // 0x1424ee9b7: xor rdi, rdx
    rdi = v7006;

    // 0x1424ee9be: mov rcx, rdi
    rcx = v7019;

    // 0x1424ee9c5: mov rsi, rdi
    rsi = v7019;

    // 0x1424ee9dc: xor r11, rdi
    r11 = v7055;

    // 0x1424ee9e3: mov rcx, r11
    rcx = v7064;

    // 0x1424ee9ea: mov r8, r11
    r8 = v7064;

    // 0x1424eea0f: mov rdi, r9
    rdi = v6969;

    // 0x1424eea12: sub rcx, r9
    rcx = t164;

    // 0x1424eea15: sub rcx, rax
    rcx = t165;

    // 0x1424eea22: add rdx, rcx
    rdx = t166;

    // 0x1424eea25: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5547;

    // 0x1424eea2d: add rdx, rax
    rdx = v7002;

    // 0x1424eea30: add rdi, rdx
    rdi = t167;

    // 0x1424eea33: neg rdx
    rdx = t168;

    // 0x1424eea36: imul rdx, qword ptr [rbp - 0x40]
    rdx = t169;

    // 0x1424eea3b: add rdx, rdi
    rdx = t170;

    // 0x1424eea53: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x1424eea57: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3399;

    // 0x1424eea5e: sub rcx, rdx
    rcx = t171;

    // 0x1424eea61: add rcx, rax
    rcx = t172;

    // 0x1424eea64: mov rax, qword ptr [rbp - 0xa8]
    rax = v5312;

    // 0x1424eea6b: sub rax, rdx
    rax = t173;

    // 0x1424eea72: sub rcx, rax
    rcx = v7226;

    // 0x1424eea75: mov rdi, rax
    rdi = v7244;

    // 0x1424eea82: add rax, rcx
    rax = t174;

    // 0x1424eea85: mov r9, qword ptr [rbp - 0x38]
    r9 = v5943;

    // 0x1424eea89: imul rax, r9
    rax = v7260;

    // 0x1424eea8d: add rax, rdi
    rax = v7270;

    // 0x1424eea90: add rdx, rax
    rdx = t175;

    // 0x1424eea93: neg rax
    rax = t176;

    // 0x1424eea96: imul rax, r15
    rax = t177;

    // 0x1424eea9a: add rax, rdx
    rax = t178;

    // 0x1424eeab2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3293;

    // 0x1424eeac6: mov rdi, r10
    rdi = v6993;

    // 0x1424eeac9: imul rcx, r10
    rcx = v7342;

    // 0x1424eeaea: imul rax, r15
    rax = t179;

    // 0x1424eeaee: add rdx, rax
    rdx = t180;

    // 0x1424eeaf9: sub r14, qword ptr [rbp - 0x60]
    r14 = t181;

    // 0x1424eeafd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3566;

    // 0x1424eeb01: sub r14, r8
    r14 = t182;

    // 0x1424eeb0e: add rax, r14
    rax = t183;

    // 0x1424eeb11: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6071;

    // 0x1424eeb15: add rdx, r8
    rdx = t184;

    // 0x1424eeb22: add rcx, rdx
    rcx = t185;

    // 0x1424eeb25: imul rax, r15
    rax = t186;

    // 0x1424eeb29: add rcx, rax
    rcx = t187;

    // 0x1424eeb3e: imul rax, r10
    rax = v7478;

    // 0x1424eeb4c: imul rdi, rcx
    rdi = v7484;

    // 0x1424eeb61: sub rdi, rcx
    rdi = v7486;

    // 0x1424eeb75: sub rdi, rdx
    rdi = v7504;

    // 0x1424eeb85: imul rsi, r9
    rsi = v7536;

    // 0x1424eeb8c: mov r9, rdi
    r9 = v7548;

    // 0x1424eeb9c: imul rdi, r15
    rdi = t188;

    // 0x1424eeba3: add rax, rcx
    rax = v7572;

    // 0x1424eeba6: add rax, rdx
    rax = v7580;

    // 0x1424eebac: add rax, rdi
    rax = t189;

    // 0x1424eebb9: add rcx, rax
    rcx = t190;

    // 0x1424eebbc: add rcx, qword ptr [rbp - 0x10]
    rcx = t191;

    // 0x1424eebc7: pop rbp
    rbp = v2057;

    // 0x14042e19a: mov rsp, r12
    rsp = v6724;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6391;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6752;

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
    r9 = v6879;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6939;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7186;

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
    rdx = v7302;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042e1aa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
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
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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

    // 0x1403f0471: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142819b1e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142819b2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424edc67: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424edc7d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1424edc89: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1424edda2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424eddc0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x57e64c4e0b9b005d;

    // 0x1424eddc3: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1424eddd3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x57e64c4e0b9b005e;

    // 0x1424edddd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3183;

    // 0x1424edded: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xee7fd0f6d1eaa070;

    // 0x1424eddf3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3215;

    // 0x1424ede01: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xee7fd0f6d1eaa06f;

    // 0x1424ede0c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3240;

    // 0x1424ede27: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1424ede32: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x5a;
    *(uint8_t*)0x7fff001fedbe = 0x3b;
    *(uint8_t*)0x7fff001fedbd = 0xc7;
    *(uint8_t*)0x7fff001fedbc = 0x8;
    *(uint8_t*)0x7fff001fedbb = 0x16;
    *(uint8_t*)0x7fff001fedba = 0x9c;
    *(uint8_t*)0x7fff001fedb9 = 0xe;
    *(uint64_t*)0x7fff001fedb8 = v3293;

    // 0x1424ede3a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t276;
    *(uint8_t*)0x7fff001fed66 = t277;
    *(uint8_t*)0x7fff001fed65 = t278;
    *(uint8_t*)0x7fff001fed64 = t279;
    *(uint8_t*)0x7fff001fed63 = t280;
    *(uint8_t*)0x7fff001fed62 = t281;
    *(uint8_t*)0x7fff001fed61 = t282;
    *(uint64_t*)0x7fff001fed60 = v3306;

    // 0x1424ede45: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t283;
    *(uint8_t*)0x7fff001fee0e = t284;
    *(uint8_t*)0x7fff001fee0d = t285;
    *(uint8_t*)0x7fff001fee0c = t286;
    *(uint8_t*)0x7fff001fee0b = t287;
    *(uint8_t*)0x7fff001fee0a = t288;
    *(uint8_t*)0x7fff001fee09 = t289;
    *(uint64_t*)0x7fff001fee08 = v3319;

    // 0x1424ede4d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t290;
    *(uint8_t*)0x7fff001fedf6 = t291;
    *(uint8_t*)0x7fff001fedf5 = t292;
    *(uint8_t*)0x7fff001fedf4 = t293;
    *(uint8_t*)0x7fff001fedf3 = t294;
    *(uint8_t*)0x7fff001fedf2 = t295;
    *(uint8_t*)0x7fff001fedf1 = t296;
    *(uint64_t*)0x7fff001fedf0 = v3332;

    // 0x1424ede58: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t297;
    *(uint8_t*)0x7fff001fed4e = t298;
    *(uint8_t*)0x7fff001fed4d = t299;
    *(uint8_t*)0x7fff001fed4c = t300;
    *(uint8_t*)0x7fff001fed4b = t301;
    *(uint8_t*)0x7fff001fed4a = t302;
    *(uint8_t*)0x7fff001fed49 = t303;
    *(uint64_t*)0x7fff001fed48 = v3345;

    // 0x1424ede6d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t304;
    *(uint8_t*)0x7fff001fed46 = t305;
    *(uint8_t*)0x7fff001fed45 = t306;
    *(uint8_t*)0x7fff001fed44 = t307;
    *(uint8_t*)0x7fff001fed43 = t308;
    *(uint8_t*)0x7fff001fed42 = t309;
    *(uint8_t*)0x7fff001fed41 = t310;
    *(uint64_t*)0x7fff001fed40 = v3360;

    // 0x1424ede7b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t311;
    *(uint8_t*)0x7fff001fed36 = t312;
    *(uint8_t*)0x7fff001fed35 = t313;
    *(uint8_t*)0x7fff001fed34 = t314;
    *(uint8_t*)0x7fff001fed33 = t315;
    *(uint8_t*)0x7fff001fed32 = t316;
    *(uint8_t*)0x7fff001fed31 = t317;
    *(uint64_t*)0x7fff001fed30 = v3373;

    // 0x1424ede89: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t318;
    *(uint8_t*)0x7fff001fed56 = t319;
    *(uint8_t*)0x7fff001fed55 = t320;
    *(uint8_t*)0x7fff001fed54 = t321;
    *(uint8_t*)0x7fff001fed53 = t322;
    *(uint8_t*)0x7fff001fed52 = t323;
    *(uint8_t*)0x7fff001fed51 = t324;
    *(uint64_t*)0x7fff001fed50 = v3386;

    // 0x1424ede97: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t325;
    *(uint8_t*)0x7fff001fed2e = t326;
    *(uint8_t*)0x7fff001fed2d = t327;
    *(uint8_t*)0x7fff001fed2c = t328;
    *(uint8_t*)0x7fff001fed2b = t329;
    *(uint8_t*)0x7fff001fed2a = t330;
    *(uint8_t*)0x7fff001fed29 = t331;
    *(uint64_t*)0x7fff001fed28 = v3399;

    // 0x1424edea1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3412;

    // 0x1424edf46: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39e2ed5bbe6b339;

    // 0x1424edf4c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3609;

    // 0x1424edf57: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3622;

    // 0x1424edf6b: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3487;

    // 0x1424edf94: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xe8;
    *(uint8_t*)0x7fff001fed96 = 0x7d;
    *(uint8_t*)0x7fff001fed95 = 0xb0;
    *(uint8_t*)0x7fff001fed94 = 0x36;
    *(uint8_t*)0x7fff001fed93 = 0x75;
    *(uint8_t*)0x7fff001fed92 = 0xdd;
    *(uint8_t*)0x7fff001fed91 = 0x82;
    *(uint64_t*)0x7fff001fed90 = v3532;

    // 0x1424edfaa: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x84;
    *(uint8_t*)0x7fff001fed9d = 0x53;
    *(uint8_t*)0x7fff001fed9c = 0xe5;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0xba;
    *(uint8_t*)0x7fff001fed99 = 0xe4;
    *(uint64_t*)0x7fff001fed98 = v3728;

    // 0x1424edfb7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3746;

    // 0x1424edffd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x94;
    *(uint8_t*)0x7fff001fedae = 0x22;
    *(uint8_t*)0x7fff001fedad = 0x20;
    *(uint8_t*)0x7fff001fedac = 0x9c;
    *(uint8_t*)0x7fff001fedab = 0xc7;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0x62;
    *(uint64_t*)0x7fff001feda8 = v3830;

    // 0x1424ee00d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x1424ee035: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3566;

    // 0x1424ee077: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4010;

    // 0x1424ee0dd: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xf7;
    *(uint8_t*)0x7fff001fedde = 0x99;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0x6b;
    *(uint8_t*)0x7fff001feddb = 0x55;
    *(uint8_t*)0x7fff001fedda = 0x73;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v4031;

    // 0x1424ee0ec: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xed;
    *(uint64_t*)0x7fff001fedb0 = v4154;

    // 0x1424ee1a8: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ee1ae: cmp esi, edi
    *(bytes<0>*)<sym> = 0x154b62c;

    // 0x1424ee1e8: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ee1f6: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ee209: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x19be118;

    // 0x1424ee22a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xcd;
    *(uint8_t*)0x7fff001fed86 = 0xd3;
    *(uint8_t*)0x7fff001fed85 = 0x37;
    *(uint8_t*)0x7fff001fed84 = 0xc2;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0x54;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v4615;

    // 0x1424ee382: cmp rbx, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x1424ee39b: and ecx, edi
    *(bytes<0>*)<sym> = t333;

    // 0x1424ee452: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x1424ee45f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5248;

    // 0x1424ee476: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t334;
    *(uint8_t*)0x7fff001fedd6 = t335;
    *(uint8_t*)0x7fff001fedd5 = t336;
    *(uint8_t*)0x7fff001fedd4 = t337;
    *(uint8_t*)0x7fff001fedd3 = t338;
    *(uint8_t*)0x7fff001fedd2 = t339;
    *(uint8_t*)0x7fff001fedd1 = t340;
    *(uint64_t*)0x7fff001fedd0 = v5042;

    // 0x1424ee49a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5312;

    // 0x1424ee4ce: mov qword ptr [r11 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xcd;
    *(uint8_t*)0x7fff001ff00e = 0xd3;
    *(uint8_t*)0x7fff001ff00d = 0x37;
    *(uint8_t*)0x7fff001ff00c = 0xc2;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v4675;

    // 0x1424ee4ec: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfa47cb80f9e686ff;

    // 0x1424ee500: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5423;

    // 0x1424ee569: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5547;

    // 0x1424ee6ca: and r15d, r10d
    *(bytes<0>*)<sym> = t341;

    // 0x1424ee720: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t342;
    *(uint8_t*)0x7fff001fee1e = t343;
    *(uint8_t*)0x7fff001fee1d = t344;
    *(uint8_t*)0x7fff001fee1c = t345;
    *(uint8_t*)0x7fff001fee1b = t346;
    *(uint8_t*)0x7fff001fee1a = t347;
    *(uint8_t*)0x7fff001fee19 = t348;
    *(uint64_t*)0x7fff001fee18 = v6071;

    // 0x1424ee744: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v6136;

    // 0x1424ee74b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5943;

    // 0x1424ee752: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t356;
    *(uint8_t*)0x7fff001fedf6 = t357;
    *(uint8_t*)0x7fff001fedf5 = t358;
    *(uint8_t*)0x7fff001fedf4 = t359;
    *(uint8_t*)0x7fff001fedf3 = t360;
    *(uint8_t*)0x7fff001fedf2 = t361;
    *(uint8_t*)0x7fff001fedf1 = t362;
    *(uint64_t*)0x7fff001fedf0 = v6168;

    // 0x1424ee817: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t363;
    *(uint8_t*)0x7fff001fedee = t364;
    *(uint8_t*)0x7fff001feded = t365;
    *(uint8_t*)0x7fff001fedec = t366;
    *(uint8_t*)0x7fff001fedeb = t367;
    *(uint8_t*)0x7fff001fedea = t368;
    *(uint8_t*)0x7fff001fede9 = t369;
    *(uint64_t*)0x7fff001fede8 = v6415;

    // 0x1424ee830: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t370;
    *(uint8_t*)0x7fff001fee0e = t371;
    *(uint8_t*)0x7fff001fee0d = t372;
    *(uint8_t*)0x7fff001fee0c = t373;
    *(uint8_t*)0x7fff001fee0b = t374;
    *(uint8_t*)0x7fff001fee0a = t375;
    *(uint8_t*)0x7fff001fee09 = t376;
    *(uint64_t*)0x7fff001fee08 = v6449;

    // 0x1424ee83e: or ecx, r10d
    *(bytes<0>*)<sym> = t377;

    // 0x1424ee841: lea r8d, [r10 + r13]
    *(bytes<0>*)<sym> = t377;

    // 0x1424ee850: mov r11d, r10d
    *(bytes<0>*)<sym> = t377;

    // 0x1424ee853: and r11d, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x1424ee856: and edx, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x1424ee862: mov r9d, esi
    *(bytes<0>*)<sym> = t380;

    // 0x1424ee865: and r9d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x1424ee86f: lea ebx, [r12 + rsi]
    *(bytes<0>*)<sym> = t380;

    // 0x1424ee873: or esi, r12d
    *(bytes<0>*)<sym> = t380;

    // 0x1424ee878: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ee882: cmp r8d, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1424ee88d: and edx, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x1424ee891: sub ebx, r11d
    *(bytes<0>*)<sym> = t384;

    // 0x1424ee894: and ecx, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x1424ee8ab: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ee8b5: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ee8c6: cmp ecx, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1424ee8d3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x1424ee8d7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v6391;

    // 0x1424ee8e3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v6752;

    // 0x1424ee8e8: add esi, r11d
    *(bytes<0>*)<sym> = t408;

    // 0x1424ee8eb: neg esi
    *(bytes<0>*)<sym> = t409;

    // 0x1424ee8ed: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t410;

    // 0x1424ee915: movzx ecx, r13b
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x1424ee932: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v6879;

    // 0x1424ee95e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t420;
    *(uint8_t*)0x7fff001fef36 = t421;
    *(uint8_t*)0x7fff001fef35 = t422;
    *(uint8_t*)0x7fff001fef34 = t423;
    *(uint8_t*)0x7fff001fef33 = t424;
    *(uint8_t*)0x7fff001fef32 = t425;
    *(uint8_t*)0x7fff001fef31 = t426;
    *(uint64_t*)0x7fff001fef30 = v6939;

    // 0x1424eea3e: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t427;
    *(uint8_t*)0x7fff001fef66 = t428;
    *(uint8_t*)0x7fff001fef65 = t429;
    *(uint8_t*)0x7fff001fef64 = t430;
    *(uint8_t*)0x7fff001fef63 = t431;
    *(uint8_t*)0x7fff001fef62 = t432;
    *(uint8_t*)0x7fff001fef61 = t433;
    *(uint64_t*)0x7fff001fef60 = v7186;

    // 0x1424eea9d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v7302;

    // 0x1424eeaf1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v7388;

    // 0x1424eeb2c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t448;
    *(uint8_t*)0x7fff001fefe6 = t449;
    *(uint8_t*)0x7fff001fefe5 = t450;
    *(uint8_t*)0x7fff001fefe4 = t451;
    *(uint8_t*)0x7fff001fefe3 = t452;
    *(uint8_t*)0x7fff001fefe2 = t453;
    *(uint8_t*)0x7fff001fefe1 = t454;
    *(uint64_t*)0x7fff001fefe0 = v7459;

    // 0x14042e19d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x14042e1a2;

    // 0x14042e1aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14042e1ae;

    // 0xcdd337c23154b62c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t455;
    *(uint8_t*)0xcdd337c23154b62c = t455;

    // 0xcdd337c23154b62e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t456;
    *(uint8_t*)0xcdd337c23154b62c = t456;

    // 0xcdd337c23154b630: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t457;
    *(uint8_t*)0xcdd337c23154b62c = t457;

    // 0xcdd337c23154b632: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t458;
    *(uint8_t*)0xcdd337c23154b62c = t458;

    // 0xcdd337c23154b634: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t459;
    *(uint8_t*)0xcdd337c23154b62c = t459;

    // 0xcdd337c23154b636: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t460;
    *(uint8_t*)0xcdd337c23154b62c = t460;

    // 0xcdd337c23154b638: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t461;
    *(uint8_t*)0xcdd337c23154b62c = t461;

    // 0xcdd337c23154b63a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t462;
    *(uint8_t*)0xcdd337c23154b62c = t462;

    // 0xcdd337c23154b63c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t463;
    *(uint8_t*)0xcdd337c23154b62c = t463;

    // 0xcdd337c23154b63e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t464;
    *(uint8_t*)0xcdd337c23154b62c = t464;

    // 0xcdd337c23154b640: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t465;
    *(uint8_t*)0xcdd337c23154b62c = t465;

    // 0xcdd337c23154b642: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t466;
    *(uint8_t*)0xcdd337c23154b62c = t466;

    // 0xcdd337c23154b644: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t467;
    *(uint8_t*)0xcdd337c23154b62c = t467;

    // 0xcdd337c23154b646: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t468;
    *(uint8_t*)0xcdd337c23154b62c = t468;

    // 0xcdd337c23154b648: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t469;
    *(uint8_t*)0xcdd337c23154b62c = t469;

    // 0xcdd337c23154b64a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t470;
    *(uint8_t*)0xcdd337c23154b62c = t470;

    // 0xcdd337c23154b64c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t471;
    *(uint8_t*)0xcdd337c23154b62c = t471;

    // 0xcdd337c23154b64e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t472;
    *(uint8_t*)0xcdd337c23154b62c = t472;

    // 0xcdd337c23154b650: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t473;
    *(uint8_t*)0xcdd337c23154b62c = t473;

    // 0xcdd337c23154b652: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t474;
    *(uint8_t*)0xcdd337c23154b62c = t474;

    // 0xcdd337c23154b654: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t475;
    *(uint8_t*)0xcdd337c23154b62c = t475;

    // 0xcdd337c23154b656: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t476;
    *(uint8_t*)0xcdd337c23154b62c = t476;

    // 0xcdd337c23154b658: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t477;
    *(uint8_t*)0xcdd337c23154b62c = t477;

    // 0xcdd337c23154b65a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t478;
    *(uint8_t*)0xcdd337c23154b62c = t478;

    // 0xcdd337c23154b65c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t479;
    *(uint8_t*)0xcdd337c23154b62c = t479;

    // 0xcdd337c23154b65e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t480;
    *(uint8_t*)0xcdd337c23154b62c = t480;

    // 0xcdd337c23154b660: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t481;
    *(uint8_t*)0xcdd337c23154b62c = t481;

    // 0xcdd337c23154b662: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t482;
    *(uint8_t*)0xcdd337c23154b62c = t482;

    // 0xcdd337c23154b664: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t483;
    *(uint8_t*)0xcdd337c23154b62c = t483;

    // 0xcdd337c23154b666: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t484;
    *(uint8_t*)0xcdd337c23154b62c = t484;

    // 0xcdd337c23154b668: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t485;
    *(uint8_t*)0xcdd337c23154b62c = t485;

    // 0xcdd337c23154b66a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t486;
    *(uint8_t*)0xcdd337c23154b62c = t486;

    // 0xcdd337c23154b66c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t487;
    *(uint8_t*)0xcdd337c23154b62c = t487;

    // 0xcdd337c23154b66e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t488;
    *(uint8_t*)0xcdd337c23154b62c = t488;

    // 0xcdd337c23154b670: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t489;
    *(uint8_t*)0xcdd337c23154b62c = t489;

    // 0xcdd337c23154b672: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t490;
    *(uint8_t*)0xcdd337c23154b62c = t490;

    // 0xcdd337c23154b674: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t491;
    *(uint8_t*)0xcdd337c23154b62c = t491;

    // 0xcdd337c23154b676: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t492;
    *(uint8_t*)0xcdd337c23154b62c = t492;

    // 0xcdd337c23154b678: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t493;
    *(uint8_t*)0xcdd337c23154b62c = t493;

    // 0xcdd337c23154b67a: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t494;
    *(uint8_t*)0xcdd337c23154b62c = t494;

    // 0xcdd337c23154b67c: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t495;
    *(uint8_t*)0xcdd337c23154b62c = t495;

    // 0xcdd337c23154b67e: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t496;
    *(uint8_t*)0xcdd337c23154b62c = t496;

    // 0xcdd337c23154b680: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = t497;
    *(uint8_t*)0xcdd337c23154b62c = t497;
```
