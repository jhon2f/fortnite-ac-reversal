# Devirtualized pseudocode — chain driver_1403c1d8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1d8a` |
| seed | `0x7468dd8f354f32e6` |
| insns_emulated | `3543` |
| expected_insns | `1180` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ed822d5d1cf4506` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1074 |
| raw mem_writes | 6046 |
| stmts after lifting | 2602 |
| constant-only writes before fold | 1349 |
| constant-only writes after fold  | 1349 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x2ed822d5d1cf330c
   rcx = 0x0
   rdx = 0x7fff001ff110
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2ed822d5d1cf4508
```

## CSE common sub-expressions

```
    t1 = (v4865 ^ v4863)
    t2 = (v4869 * v4863)
    t3 = (v4880 >> 0x3c)
    t4 = (v4889 >> 0x20)
    t5 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
    t6 = (v4898 ^ v4876)
    t7 = (v4913 * v4863)
    t8 = (v4926 ^ v4924)
    t9 = (v4930 * v4924)
   t10 = (v4941 >> 0x3c)
   t11 = (v4950 >> 0x20)
   t12 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
   t13 = (v4959 ^ v4937)
   t14 = (v4867 ^ v4975)
   t15 = (v4977 * v4975)
   t16 = (v4988 >> 0x3c)
   t17 = (v4997 >> 0x20)
   t18 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t19 = (v4973 * v4924)
   t20 = (v5006 ^ v4984)
   t21 = (v5017 * v4975)
   t22 = (v5024 ^ v4920)
   t23 = (v5037 ^ v5035)
   t24 = (v5050 * v5035)
   t25 = (v5061 >> 0x3c)
   t26 = (v5070 >> 0x20)
   t27 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t28 = (v5086 ^ v5028)
   t29 = (v5079 ^ v5057)
   t30 = (v5095 * v5035)
   t31 = (v5102 ^ v4920)
   t32 = (v5113 ^ v5106)
   t33 = (v5013 ^ v4920)
   t34 = (v5184 + v5166)
   t35 = (v5115 | v5088)
   t36 = concat(0x0, ((v5206 == 1) ? 0x1 : 0x0))
   t37 = (v5212 ^ v5210)
   t38 = (v5214 * v5210)
   t39 = (v5225 >> 0x3c)
   t40 = (v5234 >> 0x20)
   t41 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
   t42 = (v5243 ^ v5221)
   t43 = (v5250 * v5210)
   t44 = (v5257 ^ v4920)
   t45 = concat(0x0, ((v5283 == 1) ? 0x1 : 0x0))
   t46 = (v5293 ^ v5291)
   t47 = (v5295 * v5291)
   t48 = (v5306 >> 0x3c)
   t49 = (v5315 >> 0x20)
   t50 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
   t51 = zext<?>(v5331)
   t52 = (v5324 ^ v5302)
   t53 = (v5352 * v5291)
   t54 = (v5365 ^ v5363)
   t55 = (v5367 * v5363)
   t56 = (v5378 >> 0x3c)
   t57 = (v5387 >> 0x20)
   t58 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
   t59 = (v5396 ^ v5374)
   t60 = (v5403 * v5363)
   t61 = (v5410 ^ v5359)
   t62 = (v5423 ^ v5421)
   t63 = (v5425 * v5421)
   t64 = (v5436 >> 0x3c)
   t65 = (v5445 >> 0x20)
   t66 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
   t67 = (v5461 ^ v5414)
   t68 = (v5454 ^ v5432)
   t69 = (v5483 * v5421)
   t70 = (v5490 ^ v5359)
   t71 = (v5503 ^ v5501)
   t72 = (v5516 * v5501)
   t73 = (v5527 >> 0x3c)
   t74 = (v5536 >> 0x20)
   t75 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t76 = (v5552 ^ v5494)
   t77 = (v5545 ^ v5523)
   t78 = (v5572 * v5501)
   t79 = (v5579 ^ v5359)
   t80 = (v5590 ^ v5583)
   t81 = (v5186 * v5339)
   t82 = (v5640 - v5612)
   t83 = (v5554 | v5470)
   t84 = (v5654 | v5599)
   t85 = concat(0x0, ((v5666 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5672)
   t87 = (v5289 ^ v5693)
   t88 = (v5695 * v5693)
   t89 = (v5706 >> 0x3c)
   t90 = (v5715 >> 0x20)
   t91 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
   t92 = (v5724 ^ v5702)
   t93 = (v5731 * v5693)
   t94 = (v5738 ^ v5359)
   t95 = (v5650 + v5612)
   t96 = (v5768 - v5760)
   t97 = (v5778 + v5770)
   t98 = (v5788 * v5680)
   t99 = zext<?>(v6121)
  t100 = zext<?>(v6130)
  t101 = zext<?>(v6142)
  t102 = (v5760 + v6064)
  t103 = (v6174 - v6172)
  t104 = -(v6172)
  t105 = zext<?>(v6207)
  t106 = concat(extract<63:16>(v6208), extract<15:0>(v6207))
  t107 = zext<?>(v6231)
  t108 = zext<?>(v6239)
  t109 = (v6249 ^ v6247)
  t110 = (v6251 * v6247)
  t111 = (v6262 >> 0x3c)
  t112 = (v6271 >> 0x20)
  t113 = (v6273 >> (zext<64>(extract<7:0>(v6264)) & 0x3f))
  t114 = (v6280 ^ v6258)
  t115 = (v6296 ^ v6294)
  t116 = (v6298 * v6294)
  t117 = (v6309 >> 0x3c)
  t118 = (v6318 >> 0x20)
  t119 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t120 = (v6287 * v6247)
  t121 = (v6327 ^ v6305)
  t122 = (v6338 * v6294)
  t123 = (v6334 ^ v6345)
  t124 = concat(0x0, ((v6371 == 1) ? 0x1 : 0x0))
  t125 = (v6388 ^ v6386)
  t126 = (v6390 * v6386)
  t127 = (v6401 >> 0x3c)
  t128 = (v6410 >> 0x20)
  t129 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
  t130 = (v6419 ^ v6397)
  t131 = (v6426 * v6386)
  t132 = (v6433 ^ v6345)
  t133 = concat(extract<63:8>(v6437), ((v6452 == 1) ? 0x1 : 0x0))
  t134 = (v6462 ^ v6460)
  t135 = (v6464 * v6460)
  t136 = (v6475 >> 0x3c)
  t137 = (v6484 >> 0x20)
  t138 = (v6486 >> (zext<64>(extract<7:0>(v6477)) & 0x3f))
  t139 = (v6493 ^ v6471)
  t140 = (v6500 * v6460)
  t141 = zext<?>(v6511)
  t142 = concat(extract<63:8>(v6512), (((v6371 == 1) ? 0x1 : 0x0) & ((v6452 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v6512), ((((v6371 == 1) ? 0x1 : 0x0) & ((v6452 == 1) ? 0x1 : 0x0)) & 0x1))
  t144 = (v6507 ^ v6345)
  t145 = concat(0x0, ((v6550 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6554)
  t147 = (v6240 ^ v6564)
  t148 = (v6566 * v6564)
  t149 = (v6577 >> 0x3c)
  t150 = (v6586 >> 0x20)
  t151 = (v6588 >> (zext<64>(extract<7:0>(v6579)) & 0x3f))
  t152 = (v6595 ^ v6573)
  t153 = (v6602 * v6564)
  t154 = (v6609 ^ v6345)
  t155 = (v6631 - v6196)
  t156 = (v6652 + v6613)
  t157 = (v6654 + v6644)
  t158 = zext<?>(v6671)
  t159 = zext<?>(v6674)
  t160 = (v6662 * v6675)
  t161 = (v6184 - v6196)
  t162 = (v6697 - v6693)
  t163 = (v6713 + v6705)
  t164 = (v6729 ^ v6727)
  t165 = (v6731 * v6727)
  t166 = (v6742 >> 0x3c)
  t167 = (v6751 >> 0x20)
  t168 = (v6753 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
  t169 = (v6769 ^ v6767)
  t170 = (v6771 * v6767)
  t171 = (v6782 >> 0x3c)
  t172 = (v6791 >> 0x20)
  t173 = (v6793 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t174 = (v6760 ^ v6738)
  t175 = (v6807 * v6727)
  t176 = (v6800 ^ v6778)
  t177 = (v6818 * v6767)
  t178 = (v6825 ^ v6814)
  t179 = (v6878 ^ v6876)
  t180 = (v6880 * v6876)
  t181 = (v6891 >> 0x3c)
  t182 = (v6900 >> 0x20)
  t183 = (v6902 >> (zext<64>(extract<7:0>(v6893)) & 0x3f))
  t184 = (v6909 ^ v6887)
  t185 = (v6916 * v6876)
  t186 = (v6923 ^ v6814)
  t187 = (v6956 ^ v6954)
  t188 = (v6958 * v6954)
  t189 = (v6969 >> 0x3c)
  t190 = (v6978 >> 0x20)
  t191 = (v6980 >> (zext<64>(extract<7:0>(v6971)) & 0x3f))
  t192 = (v6987 ^ v6965)
  t193 = (v7132 * v6954)
  t194 = (v7139 ^ v6814)
  t195 = concat(0x7fff001fee, ((v7158 == 1) ? 0x1 : 0x0))
  t196 = (v7221 ^ v7219)
  t197 = (v7223 * v7219)
  t198 = (v7234 >> 0x3c)
  t199 = (v7243 >> 0x20)
  t200 = (v7245 >> (zext<64>(extract<7:0>(v7236)) & 0x3f))
  t201 = (v7252 ^ v7230)
  t202 = (v7265 * v7219)
  t203 = (v7272 ^ v6814)
  t204 = (v7276 - v5760)
  t205 = (v7283 - v7291)
  t206 = (v7293 - v7301)
  t207 = (v7303 - v6851)
  t208 = (v7311 - v6693)
  t209 = (v7327 + v7319)
  t210 = (v5760 + v6994)
  t211 = (v7337 + v7291)
  t212 = (v7345 + v7301)
  t213 = (v7353 + v6693)
  t214 = (v7361 + v6851)
  t215 = (v7377 + v7369)
  t216 = concat(extract<63:8>(v7291), ((v6942 == 1) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v7291), (((v6942 == 1) ? 0x1 : 0x0) & ((v6870 == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v7291), ((((v6942 == 1) ? 0x1 : 0x0) & ((v6870 == 1) ? 0x1 : 0x0)) & ((v7158 == 1) ? 0x1 : 0x0)))
  t219 = zext<?>(v7404)
  t220 = zext<?>(v7407)
  t221 = (v7329 * v7408)
  t222 = (v7379 + v7426)
  t223 = (v7451 - v7453)
  t224 = (v7408 | v6838)
  t225 = (v7455 * v7463)
  t226 = (v7470 + v7453)
  t227 = (v7493 | v5554)
  t228 = (v7495 | v5463)
  t229 = concat(0xf46cd238b33c2d, ((v7519 == 0) ? 0x1 : 0x0))
  t230 = concat(0x6bcb15, (0x1c & ((v7519 == 0) ? 0x1 : 0x0)))
  t231 = (v7616 | v7463)
  t232 = zext<?>(v7626)
  t233 = (v7642 | v7627)
  t234 = (v7644 | v7618)
  t235 = (v7504 * v7651)
  t236 = (v7681 * v7651)
  t237 = -(v7712)
  t238 = (v7722 | v5622)
  t239 = (v7714 * v7724)
  t240 = (v7712 + v7742)
  t241 = -(v7746)
  t242 = (v7746 + v7762)
  t243 = (v7762 + v7742)
  t244 = -(v7774)
  t245 = (v7782 * v7618)
  t246 = (v7790 + v7766)
  t247 = (v7815 * v7651)
  t248 = (v7819 + v2796)
  t249 = concat(0x7fff001fee, (((v7158 == 1) ? 0x1 : 0x0) & ((v6942 == 1) ? 0x1 : 0x0)))
  t250 = concat(0x7fff001fee, ((((v7158 == 1) ? 0x1 : 0x0) & ((v6942 == 1) ? 0x1 : 0x0)) & ((v6870 == 1) ? 0x1 : 0x0)))
  t251 = zext<?>(v7883)
  t252 = zext<?>(v7886)
  t253 = (v7907 | v7887)
  t254 = zext<?>(v7921)
  t255 = concat(extract<63:8>(v7922), (((v6550 == 1) ? 0x1 : 0x0) & ((v6452 == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v7922), ((((v6550 == 1) ? 0x1 : 0x0) & ((v6452 == 1) ? 0x1 : 0x0)) & 0x1))
  t257 = zext<?>(v7939)
  t258 = zext<?>(v7944)
  t259 = (v7914 | v7627)
  t260 = (v7952 | v7945)
  t261 = (v8040 + v5166)
  t262 = (v8048 * v8056)
  t263 = (v8062 * v8056)
  t264 = (v8068 * v8056)
  t265 = zext<?>(v8104)
  t266 = (v8109 * v8125)
  t267 = -(v8127)
  t268 = (v8131 + v8173)
  t269 = (v8153 - v8173)
  t270 = (v8163 - v8173)
  t271 = (v8193 + v3603)
  t272 = (v8185 * v8209)
  t273 = (v8177 + v8211)
  t274 = (v8201 - v8211)
  t275 = (v8223 * v8231)
  t276 = (v8233 + v8215)
  t277 = (v8260 * v7651)
  t278 = (v8295 * v7651)
  t279 = (v8330 * v7651)
  t280 = (v8365 * v7651)
  t281 = (v8407 - v8409)
  t282 = (v8411 + v8400)
  t283 = (v8427 + v8419)
  t284 = (v8429 * v8231)
  t285 = (v8437 + v8409)
  t286 = -(v8058)
  t287 = (v8470 + v8462)
  t288 = (v8480 + v6613)
  t289 = (v8472 * v8125)
  t290 = (v8494 - v8058)
  t291 = (v8496 - v8490)
  t292 = (v8512 + v8504)
  t293 = (v8504 - v8522)
  t294 = (v8482 + v8526)
  t295 = (v8490 + v8058)
  t296 = (v8542 + v8522)
  t297 = (v8558 + v8550)
  t298 = (v8534 * v8209)
  t299 = (v8560 + v8568)
  t300 = (v8602 * v8125)
  t301 = (v8614 + v8610)
  t302 = (v8663 + v8647)
  t303 = (v8665 - v8659)
  t304 = (v8681 + v8673)
  t305 = (v8683 * v5673)
  t306 = (v8697 + v8691)
  t307 = (v8735 + v8070)
  t308 = (v8737 * v8125)
  t309 = (v8070 - v8745)
  t310 = (v8757 + v8749)
  t311 = (v8749 - v8767)
  t312 = (v8779 + v8771)
  t313 = (v8781 * v8209)
  t314 = (v8771 - v8789)
  t315 = (v8801 + v8793)
  t316 = (v8793 - v8811)
  t317 = (v8823 + v8815)
  t318 = (v8825 * v7408)
  t319 = (v8064 + v8645)
  t320 = (v8837 + v8745)
  t321 = (v8845 + v8767)
  t322 = (v8853 + v8789)
  t323 = (v8861 + v8811)
  t324 = (v8869 + v8833)
  t325 = (v8885 + v8877)
  t326 = (v8887 + v7430)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v4928)
  t412 = extract<55:48>(v4928)
  t413 = extract<47:40>(v4928)
  t414 = extract<39:32>(v4928)
  t415 = extract<31:24>(v4928)
  t416 = extract<23:16>(v4928)
  t417 = extract<15:8>(v4928)
  t418 = extract<63:56>(v5166)
  t419 = extract<55:48>(v5166)
  t420 = extract<47:40>(v5166)
  t421 = extract<39:32>(v5166)
  t422 = extract<31:24>(v5166)
  t423 = extract<23:16>(v5166)
  t424 = extract<15:8>(v5166)
  t425 = (v5261 - v5268)
  t426 = (extract<31:0>(v5287) & extract<31:0>(v5208))
  t427 = extract<63:56>(v5332)
  t428 = extract<55:48>(v5332)
  t429 = extract<47:40>(v5332)
  t430 = extract<39:32>(v5332)
  t431 = extract<31:24>(v5331)
  t432 = extract<23:16>(v5331)
  t433 = extract<15:8>(v5331)
  t434 = extract<63:56>(v5463)
  t435 = extract<55:48>(v5463)
  t436 = extract<47:40>(v5463)
  t437 = extract<39:32>(v5463)
  t438 = extract<31:24>(v5463)
  t439 = extract<23:16>(v5463)
  t440 = extract<15:8>(v5463)
  t441 = extract<63:56>(v5289)
  t442 = extract<55:48>(v5289)
  t443 = extract<47:40>(v5289)
  t444 = extract<39:32>(v5289)
  t445 = extract<31:24>(v5289)
  t446 = extract<23:16>(v5289)
  t447 = extract<15:8>(v5289)
  t448 = extract<63:56>(v5554)
  t449 = extract<55:48>(v5554)
  t450 = extract<47:40>(v5554)
  t451 = extract<39:32>(v5554)
  t452 = extract<31:24>(v5554)
  t453 = extract<23:16>(v5554)
  t454 = extract<15:8>(v5554)
  t455 = extract<63:56>(v5592)
  t456 = extract<55:48>(v5592)
  t457 = extract<47:40>(v5592)
  t458 = extract<39:32>(v5592)
  t459 = extract<31:24>(v5592)
  t460 = extract<23:16>(v5592)
  t461 = extract<15:8>(v5592)
  t462 = (extract<31:0>(v5670) & 0x1)
  t463 = extract<63:56>(v5673)
  t464 = extract<55:48>(v5673)
  t465 = extract<47:40>(v5673)
  t466 = extract<39:32>(v5673)
  t467 = extract<31:24>(v5672)
  t468 = extract<23:16>(v5672)
  t469 = extract<15:8>(v5672)
  t470 = extract<63:56>(v5742)
  t471 = extract<55:48>(v5742)
  t472 = extract<47:40>(v5742)
  t473 = extract<39:32>(v5742)
  t474 = extract<31:24>(v5742)
  t475 = extract<23:16>(v5742)
  t476 = extract<15:8>(v5742)
  t477 = extract<63:56>(v6064)
  t478 = extract<55:48>(v6064)
  t479 = extract<47:40>(v6064)
  t480 = extract<39:32>(v6064)
  t481 = extract<31:24>(v6064)
  t482 = extract<23:16>(v6064)
  t483 = extract<15:8>(v6064)
  t484 = (0xaf3dae81 * extract<31:0>(v4928))
  t485 = (v6121 & 0x1ffff)
  t486 = (v6121 >> 0x11)
  t487 = (extract<31:0>(v6223) << 0x11)
  t488 = (v6231 | v6142)
  t489 = (v6349 - v6356)
  t490 = (v6437 - v6444)
  t491 = ((v6452 == 1) ? 0x1 : 0x0)
  t492 = extract<31:0>(v6373)
  t493 = (v6528 - v6535)
  t494 = extract<31:0>(v6552)
  t495 = ((v6550 == 1) ? 0x1 : 0x0)
  t496 = extract<63:56>(v6613)
  t497 = extract<55:48>(v6613)
  t498 = extract<47:40>(v6613)
  t499 = extract<39:32>(v6613)
  t500 = extract<31:24>(v6613)
  t501 = extract<23:16>(v6613)
  t502 = extract<15:8>(v6613)
  t503 = extract<63:56>(v6196)
  t504 = extract<55:48>(v6196)
  t505 = extract<47:40>(v6196)
  t506 = extract<39:32>(v6196)
  t507 = extract<31:24>(v6196)
  t508 = extract<23:16>(v6196)
  t509 = extract<15:8>(v6196)
  t510 = ((((v6371 == 1) ? 0x1 : 0x0) & ((v6452 == 1) ? 0x1 : 0x0)) & 0x1)
  t511 = zext<?>(v6670)
  t512 = (v6671 & v6554)
  t513 = extract<63:56>(v6675)
  t514 = extract<55:48>(v6675)
  t515 = extract<47:40>(v6675)
  t516 = extract<39:32>(v6675)
  t517 = extract<31:24>(v6674)
  t518 = extract<23:16>(v6674)
  t519 = extract<15:8>(v6674)
  t520 = (v6855 - v6862)
  t521 = ((v6870 == 1) ? 0x1 : 0x0)
  t522 = (v6927 - v6934)
  t523 = extract<63:56>(v7046)
  t524 = extract<55:48>(v7046)
  t525 = extract<47:40>(v7046)
  t526 = extract<39:32>(v7046)
  t527 = extract<31:24>(v7046)
  t528 = extract<23:16>(v7046)
  t529 = extract<15:8>(v7046)
  t530 = extract<63:56>(v7059)
  t531 = extract<55:48>(v7059)
  t532 = extract<47:40>(v7059)
  t533 = extract<39:32>(v7059)
  t534 = extract<31:24>(v7059)
  t535 = extract<23:16>(v7059)
  t536 = extract<15:8>(v7059)
  t537 = extract<63:56>(v7072)
  t538 = extract<55:48>(v7072)
  t539 = extract<47:40>(v7072)
  t540 = extract<39:32>(v7072)
  t541 = extract<31:24>(v7072)
  t542 = extract<23:16>(v7072)
  t543 = extract<15:8>(v7072)
  t544 = extract<63:56>(v7085)
  t545 = extract<55:48>(v7085)
  t546 = extract<47:40>(v7085)
  t547 = extract<39:32>(v7085)
  t548 = extract<31:24>(v7085)
  t549 = extract<23:16>(v7085)
  t550 = extract<15:8>(v7085)
  t551 = extract<63:56>(v7098)
  t552 = extract<55:48>(v7098)
  t553 = extract<47:40>(v7098)
  t554 = extract<39:32>(v7098)
  t555 = extract<31:24>(v7098)
  t556 = extract<23:16>(v7098)
  t557 = extract<15:8>(v7098)
  t558 = (v7143 - v7150)
  t559 = ((((v6942 == 1) ? 0x1 : 0x0) & ((v6870 == 1) ? 0x1 : 0x0)) & ((v7158 == 1) ? 0x1 : 0x0))
  t560 = zext<?>(v7403)
  t561 = (v7404 & 0x1)
  t562 = extract<63:56>(v7408)
  t563 = extract<55:48>(v7408)
  t564 = extract<47:40>(v7408)
  t565 = extract<39:32>(v7408)
  t566 = extract<31:24>(v7407)
  t567 = extract<23:16>(v7407)
  t568 = extract<15:8>(v7407)
  t569 = extract<63:56>(v7430)
  t570 = extract<55:48>(v7430)
  t571 = extract<47:40>(v7430)
  t572 = extract<39:32>(v7430)
  t573 = extract<31:24>(v7430)
  t574 = extract<23:16>(v7430)
  t575 = extract<15:8>(v7430)
  t576 = extract<63:56>(v7463)
  t577 = extract<55:48>(v7463)
  t578 = extract<47:40>(v7463)
  t579 = extract<39:32>(v7463)
  t580 = extract<31:24>(v7463)
  t581 = extract<23:16>(v7463)
  t582 = extract<15:8>(v7463)
  t583 = extract<63:56>(v7438)
  t584 = extract<55:48>(v7438)
  t585 = extract<47:40>(v7438)
  t586 = extract<39:32>(v7438)
  t587 = extract<31:24>(v7438)
  t588 = extract<23:16>(v7438)
  t589 = extract<15:8>(v7438)
  t590 = extract<63:56>(v7485)
  t591 = extract<55:48>(v7485)
  t592 = extract<47:40>(v7485)
  t593 = extract<39:32>(v7485)
  t594 = extract<31:24>(v7485)
  t595 = extract<23:16>(v7485)
  t596 = extract<15:8>(v7485)
  t597 = (0x1c & ((v7519 == 0) ? 0x1 : 0x0))
  t598 = zext<?>(v7625)
  t599 = extract<63:56>(v7627)
  t600 = extract<55:48>(v7627)
  t601 = extract<47:40>(v7627)
  t602 = extract<39:32>(v7627)
  t603 = extract<31:24>(v7626)
  t604 = extract<23:16>(v7626)
  t605 = extract<15:8>(v7626)
  t606 = extract<63:56>(v7662)
  t607 = extract<55:48>(v7662)
  t608 = extract<47:40>(v7662)
  t609 = extract<39:32>(v7662)
  t610 = extract<31:24>(v7662)
  t611 = extract<23:16>(v7662)
  t612 = extract<15:8>(v7662)
  t613 = extract<63:56>(v7693)
  t614 = extract<55:48>(v7693)
  t615 = extract<47:40>(v7693)
  t616 = extract<39:32>(v7693)
  t617 = extract<31:24>(v7693)
  t618 = extract<23:16>(v7693)
  t619 = extract<15:8>(v7693)
  t620 = extract<63:56>(v7724)
  t621 = extract<55:48>(v7724)
  t622 = extract<47:40>(v7724)
  t623 = extract<39:32>(v7724)
  t624 = extract<31:24>(v7724)
  t625 = extract<23:16>(v7724)
  t626 = extract<15:8>(v7724)
  t627 = extract<63:56>(v7794)
  t628 = extract<55:48>(v7794)
  t629 = extract<47:40>(v7794)
  t630 = extract<39:32>(v7794)
  t631 = extract<31:24>(v7794)
  t632 = extract<23:16>(v7794)
  t633 = extract<15:8>(v7794)
  t634 = ((((v7158 == 1) ? 0x1 : 0x0) & ((v6942 == 1) ? 0x1 : 0x0)) & ((v6870 == 1) ? 0x1 : 0x0))
  t635 = zext<?>(v7882)
  t636 = (v7883 & 0x1)
  t637 = ((((v6550 == 1) ? 0x1 : 0x0) & ((v6452 == 1) ? 0x1 : 0x0)) & 0x1)
  t638 = zext<?>(v7938)
  t639 = (extract<31:0>(v7942) & v7939)
  t640 = extract<63:56>(v7823)
  t641 = extract<55:48>(v7823)
  t642 = extract<47:40>(v7823)
  t643 = extract<39:32>(v7823)
  t644 = extract<31:24>(v7823)
  t645 = extract<23:16>(v7823)
  t646 = extract<15:8>(v7823)
  t647 = (extract<31:0>(v8102) * 0xf4137b0b)
  t648 = extract<63:56>(v8237)
  t649 = extract<55:48>(v8237)
  t650 = extract<47:40>(v8237)
  t651 = extract<39:32>(v8237)
  t652 = extract<31:24>(v8237)
  t653 = extract<23:16>(v8237)
  t654 = extract<15:8>(v8237)
  t655 = extract<63:56>(v8272)
  t656 = extract<55:48>(v8272)
  t657 = extract<47:40>(v8272)
  t658 = extract<39:32>(v8272)
  t659 = extract<31:24>(v8272)
  t660 = extract<23:16>(v8272)
  t661 = extract<15:8>(v8272)
  t662 = extract<63:56>(v8307)
  t663 = extract<55:48>(v8307)
  t664 = extract<47:40>(v8307)
  t665 = extract<39:32>(v8307)
  t666 = extract<31:24>(v8307)
  t667 = extract<23:16>(v8307)
  t668 = extract<15:8>(v8307)
  t669 = extract<63:56>(v8342)
  t670 = extract<55:48>(v8342)
  t671 = extract<47:40>(v8342)
  t672 = extract<39:32>(v8342)
  t673 = extract<31:24>(v8342)
  t674 = extract<23:16>(v8342)
  t675 = extract<15:8>(v8342)
  t676 = extract<63:56>(v8377)
  t677 = extract<55:48>(v8377)
  t678 = extract<47:40>(v8377)
  t679 = extract<39:32>(v8377)
  t680 = extract<31:24>(v8377)
  t681 = extract<23:16>(v8377)
  t682 = extract<15:8>(v8377)
  t683 = extract<63:56>(v8441)
  t684 = extract<55:48>(v8441)
  t685 = extract<47:40>(v8441)
  t686 = extract<39:32>(v8441)
  t687 = extract<31:24>(v8441)
  t688 = extract<23:16>(v8441)
  t689 = extract<15:8>(v8441)
  t690 = extract<63:56>(v8572)
  t691 = extract<55:48>(v8572)
  t692 = extract<47:40>(v8572)
  t693 = extract<39:32>(v8572)
  t694 = extract<31:24>(v8572)
  t695 = extract<23:16>(v8572)
  t696 = extract<15:8>(v8572)
  t697 = extract<63:56>(v8616)
  t698 = extract<55:48>(v8616)
  t699 = extract<47:40>(v8616)
  t700 = extract<39:32>(v8616)
  t701 = extract<31:24>(v8616)
  t702 = extract<23:16>(v8616)
  t703 = extract<15:8>(v8616)
  t704 = extract<63:56>(v8705)
  t705 = extract<55:48>(v8705)
  t706 = extract<47:40>(v8705)
  t707 = extract<39:32>(v8705)
  t708 = extract<31:24>(v8705)
  t709 = extract<23:16>(v8705)
  t710 = extract<15:8>(v8705)
  t711 = extract<7:0>(v8961)
  t712 = (0x2 * extract<7:0>(v8961))
  t713 = (0x3 * extract<7:0>(v8961))
  t714 = (0x4 * extract<7:0>(v8961))
  t715 = (0x5 * extract<7:0>(v8961))
  t716 = (0x6 * extract<7:0>(v8961))
  t717 = (0x7 * extract<7:0>(v8961))
  t718 = (0x8 * extract<7:0>(v8961))
  t719 = (0x9 * extract<7:0>(v8961))
  t720 = (0xa * extract<7:0>(v8961))
  t721 = (0xb * extract<7:0>(v8961))
  t722 = (0xc * extract<7:0>(v8961))
  t723 = (0xd * extract<7:0>(v8961))
  t724 = (0xe * extract<7:0>(v8961))
  t725 = (0xf * extract<7:0>(v8961))
  t726 = (0x10 * extract<7:0>(v8961))
  t727 = (0x11 * extract<7:0>(v8961))
  t728 = (0x12 * extract<7:0>(v8961))
  t729 = (0x13 * extract<7:0>(v8961))
  t730 = (0x14 * extract<7:0>(v8961))
  t731 = (0x15 * extract<7:0>(v8961))
  t732 = (0x16 * extract<7:0>(v8961))
  t733 = (0x17 * extract<7:0>(v8961))
  t734 = (0x18 * extract<7:0>(v8961))
  t735 = (0x19 * extract<7:0>(v8961))
  t736 = (0x1a * extract<7:0>(v8961))
  t737 = (0x1b * extract<7:0>(v8961))
  t738 = (0x1c * extract<7:0>(v8961))
  t739 = (0x1d * extract<7:0>(v8961))
  t740 = (0x1e * extract<7:0>(v8961))
  t741 = (0x1f * extract<7:0>(v8961))
  t742 = (0x20 * extract<7:0>(v8961))
  t743 = (0x21 * extract<7:0>(v8961))
  t744 = (0x22 * extract<7:0>(v8961))
  t745 = (0x23 * extract<7:0>(v8961))
  t746 = (0x24 * extract<7:0>(v8961))
  t747 = (0x25 * extract<7:0>(v8961))
  t748 = (0x26 * extract<7:0>(v8961))
  t749 = (0x27 * extract<7:0>(v8961))
  t750 = (0x28 * extract<7:0>(v8961))
  t751 = (0x29 * extract<7:0>(v8961))
  t752 = (0x2a * extract<7:0>(v8961))
  t753 = (0x2b * extract<7:0>(v8961))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141855ec7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d09637: mov rbp, rsp
    rbp = v2770;

    // 0x141d09641: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141d09677: mov r11, rcx
    r11 = v2796;

    // 0x141d0967a: mov r9, rcx
    r9 = v2796;

    // 0x141d0969c: mov rdx, rax
    rdx = v2895;

    // 0x141d096a6: mov rdx, r9
    rdx = v2842;

    // 0x141d096ad: mov r9, rdx
    r9 = v2915;

    // 0x141d096d7: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141d09748: imul rdx, rax
    rdx = v3098;

    // 0x141d0974c: mov r9, rdx
    r9 = v3130;

    // 0x141d09765: mov r15, rdx
    r15 = v3164;

    // 0x141d0978b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141d0979f: mov rdx, rax
    rdx = v3211;

    // 0x141d097b3: mov rbx, rcx
    rbx = v3249;

    // 0x141d097c1: mov rsi, rdi
    rsi = v3262;

    // 0x141d097cf: add rsi, r12
    rsi = v3275;

    // 0x141d097d2: mov r8, rsi
    r8 = v3279;

    // 0x141d097d5: add rsi, rbx
    rsi = v3255;

    // 0x141d097f2: mov rbx, rsi
    rbx = v3289;

    // 0x141d097f8: add rbx, rbx
    rbx = v3317;

    // 0x141d097fb: add rsi, r13
    rsi = v3313;

    // 0x141d097fe: mov r13, rsi
    r13 = v3332;

    // 0x141d09801: sub rsi, rbx
    rsi = v3332;

    // 0x141d09814: imul r9, r15
    r9 = v3203;

    // 0x141d0981f: mov r9, r15
    r9 = v3166;

    // 0x141d09850: mov rax, qword ptr [rbp - 0xb0]
    rax = v3211;

    // 0x141d09865: mov rdx, r14
    rdx = v3306;

    // 0x141d098b8: mov rax, rdx
    rax = v3603;

    // 0x141d098df: imul rcx, r9
    rcx = v3633;

    // 0x141d098ed: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2796;

    // 0x141d0991a: mov r8, qword ptr [rbp - 0x30]
    r8 = v2915;

    // 0x141d09943: mov rax, r15
    rax = v3795;

    // 0x141d09949: mov r12, qword ptr [rbp - 0x28]
    r12 = v3117;

    // 0x141d0994d: imul rax, r12
    rax = v3799;

    // 0x141d09989: mov rax, r15
    rax = v3795;

    // 0x141d0998f: imul rax, r12
    rax = v3926;

    // 0x141d099cb: mov rax, r15
    rax = v3795;

    // 0x141d099d1: imul rax, r12
    rax = v4051;

    // 0x141d09a0d: mov rax, r15
    rax = v3795;

    // 0x141d09a13: imul rax, r12
    rax = v4176;

    // 0x141d09a35: mov rdx, rax
    rdx = v4227;

    // 0x141d09a5f: mov rax, r15
    rax = v3795;

    // 0x141d09a65: imul rax, r12
    rax = v4310;

    // 0x141d09aa7: mov rax, r15
    rax = v3795;

    // 0x141d09aad: imul rax, r12
    rax = v4435;

    // 0x141d09aef: mov rax, r15
    rax = v3795;

    // 0x141d09af5: imul rax, r12
    rax = v4560;

    // 0x141d09b37: mov rax, r15
    rax = v3795;

    // 0x141d09b3d: imul rax, r12
    rax = v4685;

    // 0x141d09b65: mov rax, r8
    rax = v3749;

    // 0x141d09b78: mov rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x141d09b8c: mov r12, qword ptr [rbp - 0x10]
    r12 = v2989;

    // 0x141d09b96: mov r15, qword ptr [rbp - 0x40]
    r15 = v3049;

    // 0x141d09b9a: imul rsi, r15
    rsi = v4794;

    // 0x141d09bae: imul r14, qword ptr [rbp - 0xa8]
    r14 = v4847;

    // 0x141d09bb6: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2673;

    // 0x141d09bbd: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x141d09bce: mov rdi, rcx
    rdi = v4861;

    // 0x141d09bd1: mov r8, rcx
    r8 = v4861;

    // 0x141d09bd4: xor rdi, rax
    rdi = t1;

    // 0x141d09bd7: imul rdi, rax
    rdi = t2;

    // 0x141d09bdb: mov rcx, rdi
    rcx = v4876;

    // 0x141d09bde: shr rcx, 0x3c
    rcx = t3;

    // 0x141d09be2: mov rdx, rdi
    rdx = v4876;

    // 0x141d09be5: shr rdx, 0x20
    rdx = t4;

    // 0x141d09be9: shr rdx, cl
    rdx = t5;

    // 0x141d09bef: xor rdx, rdi
    rdx = t6;

    // 0x141d09bf2: imul rdx, rax
    rdx = t7;

    // 0x141d09c00: mov rsi, r8
    rsi = v4867;

    // 0x141d09c03: mov r11, r8
    r11 = v4867;

    // 0x141d09c06: xor rsi, rax
    rsi = t8;

    // 0x141d09c09: imul rsi, rax
    rsi = t9;

    // 0x141d09c0d: mov rcx, rsi
    rcx = v4937;

    // 0x141d09c10: shr rcx, 0x3c
    rcx = t10;

    // 0x141d09c14: mov rdi, rsi
    rdi = v4937;

    // 0x141d09c17: shr rdi, 0x20
    rdi = t11;

    // 0x141d09c1b: shr rdi, cl
    rdi = t12;

    // 0x141d09c1e: xor rdi, rsi
    rdi = t13;

    // 0x141d09c21: mov r10, rdi
    r10 = v4966;

    // 0x141d09c2e: xor r8, rdi
    r8 = t14;

    // 0x141d09c31: imul r8, rdi
    r8 = t15;

    // 0x141d09c35: mov rcx, r8
    rcx = v4984;

    // 0x141d09c38: shr rcx, 0x3c
    rcx = t16;

    // 0x141d09c3c: mov rsi, r8
    rsi = v4984;

    // 0x141d09c3f: shr rsi, 0x20
    rsi = t17;

    // 0x141d09c43: shr rsi, cl
    rsi = t18;

    // 0x141d09c46: imul r10, rax
    r10 = t19;

    // 0x141d09c4a: xor rsi, r8
    rsi = t20;

    // 0x141d09c4d: imul rsi, rdi
    rsi = t21;

    // 0x141d09c51: xor rsi, rdx
    rsi = t22;

    // 0x141d09c5e: mov rdi, r11
    rdi = v4928;

    // 0x141d09c65: xor rdi, rax
    rdi = t23;

    // 0x141d09c68: imul rdi, rax
    rdi = t24;

    // 0x141d09c6c: mov rcx, rdi
    rcx = v5057;

    // 0x141d09c6f: shr rcx, 0x3c
    rcx = t25;

    // 0x141d09c73: mov r8, rdi
    r8 = v5057;

    // 0x141d09c76: shr r8, 0x20
    r8 = t26;

    // 0x141d09c7a: shr r8, cl
    r8 = t27;

    // 0x141d09c87: xor rcx, rsi
    rcx = t28;

    // 0x141d09c8a: xor r8, rdi
    r8 = t29;

    // 0x141d09c8d: imul r8, rax
    r8 = t30;

    // 0x141d09c91: xor r8, rdx
    r8 = t31;

    // 0x141d09c9e: xor rdi, r8
    rdi = t32;

    // 0x141d09cb5: imul r14, r9
    r14 = v5143;

    // 0x141d09cc0: xor r10, rdx
    r10 = t33;

    // 0x141d09cd4: add rbx, r10
    rbx = t34;

    // 0x141d09cd9: or rdi, rcx
    rdi = t35;

    // 0x141d09cdc: sete sil
    rsi = t36;

    // 0x141d09cea: mov r8, r11
    r8 = v4928;

    // 0x141d09ced: xor r8, rdi
    r8 = t37;

    // 0x141d09cf0: imul r8, rdi
    r8 = t38;

    // 0x141d09cf4: mov rcx, r8
    rcx = v5221;

    // 0x141d09cf7: shr rcx, 0x3c
    rcx = t39;

    // 0x141d09cfb: mov r9, r8
    r9 = v5221;

    // 0x141d09cfe: shr r9, 0x20
    r9 = t40;

    // 0x141d09d02: shr r9, cl
    r9 = t41;

    // 0x141d09d05: xor r9, r8
    r9 = t42;

    // 0x141d09d08: imul r9, rdi
    r9 = t43;

    // 0x141d09d0c: xor r9, rdx
    r9 = t44;

    // 0x141d09d1e: sete dl
    rdx = t45;

    // 0x141d09d21: mov r9, rdx
    r9 = v5285;

    // 0x141d09d24: mov r14, qword ptr [r13 + 8]
    r14 = v2048;

    // 0x141d09d32: mov r8, r14
    r8 = v5289;

    // 0x141d09d35: xor r8, rdi
    r8 = t46;

    // 0x141d09d38: imul r8, rdi
    r8 = t47;

    // 0x141d09d3c: mov rcx, r8
    rcx = v5302;

    // 0x141d09d3f: shr rcx, 0x3c
    rcx = t48;

    // 0x141d09d43: mov rdx, r8
    rdx = v5302;

    // 0x141d09d46: shr rdx, 0x20
    rdx = t49;

    // 0x141d09d4a: shr rdx, cl
    rdx = t50;

    // 0x141d09d4d: and r9d, esi
    r9 = t51;

    // 0x141d09d50: mov r10, r9
    r10 = v5332;

    // 0x141d09d5a: xor rdx, r8
    rdx = t52;

    // 0x141d09d5d: imul rdx, rdi
    rdx = t53;

    // 0x141d09d6b: mov r8, r14
    r8 = v5289;

    // 0x141d09d6e: xor r8, rsi
    r8 = t54;

    // 0x141d09d71: imul r8, rsi
    r8 = t55;

    // 0x141d09d75: mov rcx, r8
    rcx = v5374;

    // 0x141d09d78: shr rcx, 0x3c
    rcx = t56;

    // 0x141d09d7c: mov rdi, r8
    rdi = v5374;

    // 0x141d09d7f: shr rdi, 0x20
    rdi = t57;

    // 0x141d09d83: shr rdi, cl
    rdi = t58;

    // 0x141d09d86: xor rdi, r8
    rdi = t59;

    // 0x141d09d89: imul rdi, rsi
    rdi = t60;

    // 0x141d09d8d: xor rdi, rdx
    rdi = t61;

    // 0x141d09d9a: mov r9, r14
    r9 = v5289;

    // 0x141d09d9d: xor r9, r8
    r9 = t62;

    // 0x141d09da0: imul r9, r8
    r9 = t63;

    // 0x141d09da4: mov rcx, r9
    rcx = v5432;

    // 0x141d09da7: shr rcx, 0x3c
    rcx = t64;

    // 0x141d09dab: mov rsi, r9
    rsi = v5432;

    // 0x141d09dae: shr rsi, 0x20
    rsi = t65;

    // 0x141d09db2: shr rsi, cl
    rsi = t66;

    // 0x141d09dbf: xor rcx, rdi
    rcx = t67;

    // 0x141d09dc2: mov r11, rcx
    r11 = v5463;

    // 0x141d09dcc: xor rsi, r9
    rsi = t68;

    // 0x141d09dcf: imul rsi, r8
    rsi = t69;

    // 0x141d09dd3: xor rsi, rdx
    rsi = t70;

    // 0x141d09de0: mov r8, r14
    r8 = v5289;

    // 0x141d09dea: xor r8, rdi
    r8 = t71;

    // 0x141d09ded: imul r8, rdi
    r8 = t72;

    // 0x141d09df1: mov rcx, r8
    rcx = v5523;

    // 0x141d09df4: shr rcx, 0x3c
    rcx = t73;

    // 0x141d09df8: mov r9, r8
    r9 = v5523;

    // 0x141d09dfb: shr r9, 0x20
    r9 = t74;

    // 0x141d09dff: shr r9, cl
    r9 = t75;

    // 0x141d09e0c: xor rax, rsi
    rax = t76;

    // 0x141d09e16: xor r9, r8
    r9 = t77;

    // 0x141d09e19: imul r9, rdi
    r9 = t78;

    // 0x141d09e1d: xor r9, rdx
    r9 = t79;

    // 0x141d09e2a: xor rcx, r9
    rcx = t80;

    // 0x141d09e2d: mov rdi, rcx
    rdi = v5592;

    // 0x141d09e37: imul rbx, r10
    rbx = t81;

    // 0x141d09e3b: mov r8, r12
    r8 = v4814;

    // 0x141d09e41: mov rsi, r15
    rsi = v4831;

    // 0x141d09e54: sub r15, rbx
    r15 = t82;

    // 0x141d09e57: imul r15, rcx
    r15 = v5642;

    // 0x141d09e5b: or rax, r11
    rax = t83;

    // 0x141d09e5e: or rax, rdi
    rax = t84;

    // 0x141d09e66: sete cl
    rcx = t85;

    // 0x141d09e69: and ecx, esi
    rcx = t86;

    // 0x141d09e6b: mov r11, rcx
    r11 = v5673;

    // 0x141d09e7c: xor r14, rsi
    r14 = t87;

    // 0x141d09e7f: imul r14, rsi
    r14 = t88;

    // 0x141d09e83: mov rcx, r14
    rcx = v5702;

    // 0x141d09e86: shr rcx, 0x3c
    rcx = t89;

    // 0x141d09e8a: mov r9, r14
    r9 = v5702;

    // 0x141d09e8d: shr r9, 0x20
    r9 = t90;

    // 0x141d09e91: shr r9, cl
    r9 = t91;

    // 0x141d09e94: xor r9, r14
    r9 = t92;

    // 0x141d09e97: imul r9, rsi
    r9 = t93;

    // 0x141d09e9b: xor r9, rdx
    r9 = t94;

    // 0x141d09ea5: add r15, rbx
    r15 = t95;

    // 0x141d09ea8: mov rax, r9
    rax = v5742;

    // 0x141d09eab: sub rax, r15
    rax = t96;

    // 0x141d09eb8: add rcx, rax
    rcx = t97;

    // 0x141d09ebb: mov r14, rcx
    r14 = v5780;

    // 0x141d09ecc: mov rsi, rax
    rsi = v5790;

    // 0x141d09ecf: mov rbx, rax
    rbx = v5790;

    // 0x141d09ed9: mov rcx, rsi
    rcx = v5805;

    // 0x141d09ee0: mov rax, rsi
    rax = v5805;

    // 0x141d09ef4: mov r9, rbx
    r9 = v5796;

    // 0x141d09efe: mov rcx, r9
    rcx = v5845;

    // 0x141d09f05: mov r10, r9
    r10 = v5845;

    // 0x141d09f3e: mov rdi, rbx
    rdi = v5796;

    // 0x141d09f48: mov rcx, rdi
    rcx = v5934;

    // 0x141d09f4f: mov r9, rdi
    r9 = v5934;

    // 0x141d09f7a: mov r9, rbx
    r9 = v5796;

    // 0x141d09f84: mov rcx, r9
    rcx = v6001;

    // 0x141d09f8b: mov r10, r9
    r10 = v6001;

    // 0x141d09faf: imul r14, r11
    r14 = t98;

    // 0x141d09fd9: imul edx, dword ptr [rbp - 0x28]
    rdx = t99;

    // 0x141d09fe2: mov ecx, edx
    rcx = t99;

    // 0x141d09fe4: and ecx, eax
    rcx = t100;

    // 0x141d09fe6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3211;

    // 0x141d09fed: lea esi, [rdx + r8]
    rsi = t99;

    // 0x141d09ff1: and esi, eax
    rsi = t101;

    // 0x141d09ff3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3019;

    // 0x141d0a006: lea rax, [r15 + r14]
    rax = t102;

    // 0x141d0a014: sub r9, rax
    r9 = t103;

    // 0x141d0a017: neg rax
    rax = t104;

    // 0x141d0a01a: imul r9, rdi
    r9 = v6176;

    // 0x141d0a01e: mov r14, r9
    r14 = v6192;

    // 0x141d0a027: shr edx, 0x11
    rdx = t105;

    // 0x141d0a02c: adc dx, di
    rdx = t106;

    // 0x141d0a02f: shl edx, 0x11
    rdx = t107;

    // 0x141d0a032: or edx, esi
    rdx = t108;

    // 0x141d0a03e: mov rsi, rdx
    rsi = v6240;

    // 0x141d0a041: xor rsi, r9
    rsi = t109;

    // 0x141d0a044: imul rsi, r9
    rsi = t110;

    // 0x141d0a048: mov rcx, rsi
    rcx = v6258;

    // 0x141d0a04b: shr rcx, 0x3c
    rcx = t111;

    // 0x141d0a04f: mov rdi, rsi
    rdi = v6258;

    // 0x141d0a052: shr rdi, 0x20
    rdi = t112;

    // 0x141d0a056: shr rdi, cl
    rdi = t113;

    // 0x141d0a059: xor rdi, rsi
    rdi = t114;

    // 0x141d0a066: mov rbx, rdx
    rbx = v6240;

    // 0x141d0a069: xor rbx, r11
    rbx = t115;

    // 0x141d0a06c: imul rbx, r11
    rbx = t116;

    // 0x141d0a070: mov rcx, rbx
    rcx = v6305;

    // 0x141d0a073: shr rcx, 0x3c
    rcx = t117;

    // 0x141d0a077: mov rsi, rbx
    rsi = v6305;

    // 0x141d0a07a: shr rsi, 0x20
    rsi = t118;

    // 0x141d0a07e: shr rsi, cl
    rsi = t119;

    // 0x141d0a081: imul rdi, r9
    rdi = t120;

    // 0x141d0a085: xor rsi, rbx
    rsi = t121;

    // 0x141d0a088: imul rsi, r11
    rsi = t122;

    // 0x141d0a08c: xor rdi, rsi
    rdi = t123;

    // 0x141d0a09f: sete r8b
    r8 = t124;

    // 0x141d0a0b4: mov r9, rdx
    r9 = v6240;

    // 0x141d0a0b7: xor r9, rdi
    r9 = t125;

    // 0x141d0a0ba: imul r9, rdi
    r9 = t126;

    // 0x141d0a0be: mov rcx, r9
    rcx = v6397;

    // 0x141d0a0c1: shr rcx, 0x3c
    rcx = t127;

    // 0x141d0a0c5: mov r11, r9
    r11 = v6397;

    // 0x141d0a0c8: shr r11, 0x20
    r11 = t128;

    // 0x141d0a0cc: shr r11, cl
    r11 = t129;

    // 0x141d0a0cf: xor r11, r9
    r11 = t130;

    // 0x141d0a0d2: imul r11, rdi
    r11 = t131;

    // 0x141d0a0d6: xor r11, rsi
    r11 = t132;

    // 0x141d0a0e6: sete r11b
    r11 = t133;

    // 0x141d0a0f8: mov r9, rdx
    r9 = v6240;

    // 0x141d0a0fb: xor r9, rdi
    r9 = t134;

    // 0x141d0a0fe: imul r9, rdi
    r9 = t135;

    // 0x141d0a102: mov rcx, r9
    rcx = v6471;

    // 0x141d0a105: shr rcx, 0x3c
    rcx = t136;

    // 0x141d0a109: mov r12, r9
    r12 = v6471;

    // 0x141d0a10c: shr r12, 0x20
    r12 = t137;

    // 0x141d0a110: shr r12, cl
    r12 = t138;

    // 0x141d0a113: xor r12, r9
    r12 = t139;

    // 0x141d0a116: imul r12, rdi
    r12 = t140;

    // 0x141d0a11a: mov ebx, r8d
    rbx = t141;

    // 0x141d0a11d: and bl, r11b
    rbx = t142;

    // 0x141d0a120: and bl, r10b
    rbx = t143;

    // 0x141d0a123: xor r12, rsi
    r12 = t144;

    // 0x141d0a135: sete dil
    rdi = t145;

    // 0x141d0a139: mov r10d, edi
    r10 = t146;

    // 0x141d0a14c: xor rdx, rdi
    rdx = t147;

    // 0x141d0a14f: imul rdx, rdi
    rdx = t148;

    // 0x141d0a153: mov rcx, rdx
    rcx = v6573;

    // 0x141d0a156: shr rcx, 0x3c
    rcx = t149;

    // 0x141d0a15a: mov r9, rdx
    r9 = v6573;

    // 0x141d0a15d: shr r9, 0x20
    r9 = t150;

    // 0x141d0a161: shr r9, cl
    r9 = t151;

    // 0x141d0a164: xor r9, rdx
    r9 = t152;

    // 0x141d0a167: imul r9, rdi
    r9 = t153;

    // 0x141d0a16b: xor r9, rsi
    r9 = t154;

    // 0x141d0a175: mov rcx, rax
    rcx = v6184;

    // 0x141d0a17f: sub rcx, r14
    rcx = t155;

    // 0x141d0a18c: add r8, r9
    r8 = t156;

    // 0x141d0a18f: add r8, rcx
    r8 = t157;

    // 0x141d0a192: movzx ecx, bl
    rcx = t158;

    // 0x141d0a195: and ecx, r10d
    rcx = t159;

    // 0x141d0a19c: imul r8, rcx
    r8 = t160;

    // 0x141d0a1a0: sub rax, r14
    rax = t161;

    // 0x141d0a1a3: sub rax, r8
    rax = t162;

    // 0x141d0a1b0: add r9, rax
    r9 = t163;

    // 0x141d0a1b3: mov r12, r13
    r12 = v4859;

    // 0x141d0a1b6: mov rdi, qword ptr [r13 + 0x50]
    rdi = v2054;

    // 0x141d0a1c4: mov rbx, rdi
    rbx = v6725;

    // 0x141d0a1c7: xor rbx, r10
    rbx = t164;

    // 0x141d0a1ca: imul rbx, r10
    rbx = t165;

    // 0x141d0a1ce: mov rcx, rbx
    rcx = v6738;

    // 0x141d0a1d1: shr rcx, 0x3c
    rcx = t166;

    // 0x141d0a1d5: mov rax, rbx
    rax = v6738;

    // 0x141d0a1d8: shr rax, 0x20
    rax = t167;

    // 0x141d0a1dc: shr rax, cl
    rax = t168;

    // 0x141d0a1e9: mov rsi, rdi
    rsi = v6725;

    // 0x141d0a1ec: xor rsi, r13
    rsi = t169;

    // 0x141d0a1ef: imul rsi, r13
    rsi = t170;

    // 0x141d0a1f3: mov rcx, rsi
    rcx = v6778;

    // 0x141d0a1f6: shr rcx, 0x3c
    rcx = t171;

    // 0x141d0a1fa: mov rdx, rsi
    rdx = v6778;

    // 0x141d0a1fd: shr rdx, 0x20
    rdx = t172;

    // 0x141d0a201: shr rdx, cl
    rdx = t173;

    // 0x141d0a204: xor rax, rbx
    rax = t174;

    // 0x141d0a207: imul rax, r10
    rax = t175;

    // 0x141d0a20b: xor rdx, rsi
    rdx = t176;

    // 0x141d0a20e: imul rdx, r13
    rdx = t177;

    // 0x141d0a212: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3381;

    // 0x141d0a223: imul r9, rcx
    r9 = v6715;

    // 0x141d0a227: xor rdx, rax
    rdx = t178;

    // 0x141d0a245: mov rsi, rdi
    rsi = v6725;

    // 0x141d0a248: xor rsi, rdx
    rsi = t179;

    // 0x141d0a24b: imul rsi, rdx
    rsi = t180;

    // 0x141d0a24f: mov rcx, rsi
    rcx = v6887;

    // 0x141d0a252: shr rcx, 0x3c
    rcx = t181;

    // 0x141d0a256: mov r10, rsi
    r10 = v6887;

    // 0x141d0a259: shr r10, 0x20
    r10 = t182;

    // 0x141d0a25d: shr r10, cl
    r10 = t183;

    // 0x141d0a260: xor r10, rsi
    r10 = t184;

    // 0x141d0a263: imul r10, rdx
    r10 = t185;

    // 0x141d0a267: xor r10, rax
    r10 = t186;

    // 0x141d0a277: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2982;

    // 0x141d0a27b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3130;

    // 0x141d0a291: mov r10, rdi
    r10 = v6725;

    // 0x141d0a294: xor r10, rsi
    r10 = t187;

    // 0x141d0a297: imul r10, rsi
    r10 = t188;

    // 0x141d0a29b: mov rcx, r10
    rcx = v6965;

    // 0x141d0a29e: shr rcx, 0x3c
    rcx = t189;

    // 0x141d0a2a2: mov rbx, r10
    rbx = v6965;

    // 0x141d0a2a5: shr rbx, 0x20
    rbx = t190;

    // 0x141d0a2a9: shr rbx, cl
    rbx = t191;

    // 0x141d0a2ac: mov r14, qword ptr [r12]
    r14 = v2710;

    // 0x141d0a2b7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141d0a2e4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141d0a2f3: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141d0a2ff: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141d0a30e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141d0a31d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d0a32c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3366;

    // 0x141d0a333: mov r13, qword ptr [rbp - 0x88]
    r13 = v3666;

    // 0x141d0a33e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3777;

    // 0x141d0a342: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3809;

    // 0x141d0a34b: xor rbx, r10
    rbx = t192;

    // 0x141d0a34e: imul rbx, rsi
    rbx = t193;

    // 0x141d0a352: xor rbx, rax
    rbx = t194;

    // 0x141d0a362: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3906;

    // 0x141d0a366: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3934;

    // 0x141d0a372: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4031;

    // 0x141d0a376: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4059;

    // 0x141d0a382: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4156;

    // 0x141d0a386: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4184;

    // 0x141d0a395: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4290;

    // 0x141d0a39c: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v4318;

    // 0x141d0a3a7: sete r12b
    r12 = t195;

    // 0x141d0a3b5: mov r10, rdi
    r10 = v6725;

    // 0x141d0a3b8: xor r10, rsi
    r10 = t196;

    // 0x141d0a3bb: imul r10, rsi
    r10 = t197;

    // 0x141d0a3bf: mov rcx, r10
    rcx = v7230;

    // 0x141d0a3c2: shr rcx, 0x3c
    rcx = t198;

    // 0x141d0a3c6: mov r13, r10
    r13 = v7230;

    // 0x141d0a3c9: shr r13, 0x20
    r13 = t199;

    // 0x141d0a3cd: shr r13, cl
    r13 = t200;

    // 0x141d0a3d0: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4415;

    // 0x141d0a3d7: mov r11, qword ptr [rbp - 0x180]
    r11 = v4443;

    // 0x141d0a3e2: xor r13, r10
    r13 = t201;

    // 0x141d0a3e5: imul r13, rsi
    r13 = t202;

    // 0x141d0a3e9: xor r13, rax
    r13 = t203;

    // 0x141d0a3ec: sub r13, r15
    r13 = t204;

    // 0x141d0a3ef: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6064;

    // 0x141d0a3f6: sub r13, rsi
    r13 = t205;

    // 0x141d0a3f9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6196;

    // 0x141d0a400: sub r13, rcx
    r13 = t206;

    // 0x141d0a403: sub r13, r9
    r13 = t207;

    // 0x141d0a406: sub r13, r8
    r13 = t208;

    // 0x141d0a413: add rax, r13
    rax = t209;

    // 0x141d0a416: add r15, r14
    r15 = t210;

    // 0x141d0a419: add r15, rsi
    r15 = t211;

    // 0x141d0a41c: add r15, rcx
    r15 = t212;

    // 0x141d0a41f: add r15, r8
    r15 = t213;

    // 0x141d0a422: add r15, r9
    r15 = t214;

    // 0x141d0a42f: add r8, r15
    r8 = t215;

    // 0x141d0a432: mov sil, byte ptr [rbp - 0x18]
    rsi = t216;

    // 0x141d0a436: and sil, byte ptr [rbp - 1]
    rsi = t217;

    // 0x141d0a43a: and sil, r12b
    rsi = t218;

    // 0x141d0a43d: movzx r13d, sil
    r13 = t219;

    // 0x141d0a441: and r13d, dword ptr [rbp - 0xa0]
    r13 = t220;

    // 0x141d0a44f: imul rax, r13
    rax = t221;

    // 0x141d0a453: add r8, rax
    r8 = t222;

    // 0x141d0a456: mov r10, r8
    r10 = v7430;

    // 0x141d0a460: mov rax, qword ptr [rbp - 0x20]
    rax = v7059;

    // 0x141d0a464: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5289;

    // 0x141d0a46b: sub rax, rsi
    rax = t223;

    // 0x141d0a46e: or r13, qword ptr [rbp - 0x38]
    r13 = t224;

    // 0x141d0a472: imul rax, r13
    rax = t225;

    // 0x141d0a47a: add rax, rsi
    rax = t226;

    // 0x141d0a47d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5592;

    // 0x141d0a484: or rsi, qword ptr [rbp - 0x150]
    rsi = t227;

    // 0x141d0a48b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5796;

    // 0x141d0a492: sub rcx, rdx
    rcx = v7502;

    // 0x141d0a495: mov r15, rdx
    r15 = v7263;

    // 0x141d0a498: or rsi, qword ptr [rbp - 0x158]
    rsi = t228;

    // 0x141d0a49f: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4540;

    // 0x141d0a4a6: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v4568;

    // 0x141d0a4b5: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4665;

    // 0x141d0a4bc: mov r8, qword ptr [rbp - 0x188]
    r8 = v4693;

    // 0x141d0a4c7: mov r8, qword ptr [rbp - 0x170]
    r8 = v5124;

    // 0x141d0a4ce: mov r9, qword ptr [rbp - 0x168]
    r9 = v5151;

    // 0x141d0a4dd: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2673;

    // 0x141d0a4eb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2989;

    // 0x141d0a4f4: setne r9b
    r9 = t229;

    // 0x141d0a4ff: or r9b, r8b
    r9 = t229;

    // 0x141d0a505: and al, r9b
    rax = t230;

    // 0x141d0a508: mov r9, qword ptr [rbp - 0x30]
    r9 = v6675;

    // 0x141d0a50c: or r9, r13
    r9 = t231;

    // 0x141d0a50f: movzx eax, al
    rax = t232;

    // 0x141d0a516: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6154;

    // 0x141d0a51d: mov r13, r10
    r13 = v7640;

    // 0x141d0a520: or r13, rax
    r13 = t233;

    // 0x141d0a523: or r13, r9
    r13 = t234;

    // 0x141d0a526: imul rcx, r13
    rcx = t235;

    // 0x141d0a52a: add rcx, r15
    rcx = v7658;

    // 0x141d0a531: sub rdi, rsi
    rdi = v6725;

    // 0x141d0a534: imul rdi, r13
    rdi = t236;

    // 0x141d0a538: add rdi, rsi
    rdi = v7689;

    // 0x141d0a53f: mov rax, qword ptr [rbp - 0x28]
    rax = v4928;

    // 0x141d0a543: sub rbx, rax
    rbx = t237;

    // 0x141d0a546: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5673;

    // 0x141d0a54a: or rcx, qword ptr [rbp - 0x48]
    rcx = t238;

    // 0x141d0a555: imul rbx, rcx
    rbx = t239;

    // 0x141d0a559: add rax, rbx
    rax = t240;

    // 0x141d0a55c: sub rdx, rax
    rdx = t241;

    // 0x141d0a55f: imul rdx, r10
    rdx = v7754;

    // 0x141d0a563: add rax, rdx
    rax = t242;

    // 0x141d0a566: add rdx, rbx
    rdx = t243;

    // 0x141d0a569: neg rdx
    rdx = t244;

    // 0x141d0a56c: imul rdx, r9
    rdx = t245;

    // 0x141d0a570: add rdx, rax
    rdx = t246;

    // 0x141d0a58c: imul rdi, r13
    rdi = t247;

    // 0x141d0a590: add rdi, qword ptr [rbp - 0xd8]
    rdi = t248;

    // 0x141d0a5a1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7033;

    // 0x141d0a5a8: sub r8, r9
    r8 = v7835;

    // 0x141d0a5b0: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7020;

    // 0x141d0a5b7: sbb rsi, r10
    rsi = v7847;

    // 0x141d0a5ba: and r12b, byte ptr [rbp - 0x18]
    r12 = t249;

    // 0x141d0a5be: and r12b, byte ptr [rbp - 1]
    r12 = t250;

    // 0x141d0a5c5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3381;

    // 0x141d0a5ce: movzx ebx, r12b
    rbx = t251;

    // 0x141d0a5d2: and ebx, eax
    rbx = t252;

    // 0x141d0a5d4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3019;

    // 0x141d0a5e6: or rcx, rdx
    rcx = v7905;

    // 0x141d0a5e9: or rcx, rbx
    rcx = t253;

    // 0x141d0a5ec: mov edx, dword ptr [rbp - 0xbc]
    rdx = t254;

    // 0x141d0a5f2: and dl, byte ptr [rbp - 2]
    rdx = t255;

    // 0x141d0a5f5: and dl, al
    rdx = t256;

    // 0x141d0a5f7: movzx edx, dl
    rdx = t257;

    // 0x141d0a5fa: mov rax, qword ptr [rbp - 0x108]
    rax = v6373;

    // 0x141d0a601: and eax, edx
    rax = t258;

    // 0x141d0a603: or rcx, qword ptr [rbp - 0x50]
    rcx = t259;

    // 0x141d0a607: or rcx, rax
    rcx = t260;

    // 0x141d0a60a: mov rax, rcx
    rax = v7959;

    // 0x141d0a614: add rcx, rdx
    rcx = v7973;

    // 0x141d0a617: add rax, r9
    rax = v7833;

    // 0x141d0a632: mov r12, r11
    r12 = v7561;

    // 0x141d0a63f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6994;

    // 0x141d0a649: add rax, qword ptr [rbp - 0x1d0]
    rax = t261;

    // 0x141d0a650: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5332;

    // 0x141d0a657: imul rax, rdi
    rax = t262;

    // 0x141d0a665: imul rcx, rdi
    rcx = t263;

    // 0x141d0a673: imul rdx, rdi
    rdx = t264;

    // 0x141d0a677: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3211;

    // 0x141d0a69e: mov rdi, r10
    rdi = v8088;

    // 0x141d0a6a1: sub rdi, rbx
    rdi = v8092;

    // 0x141d0a6a4: mov r8, qword ptr [rbp - 0x118]
    r8 = v7072;

    // 0x141d0a6ab: imul r11d, r8d, 0xf4137b0b
    r11 = t265;

    // 0x141d0a6b2: add rdi, r11
    rdi = v8105;

    // 0x141d0a6b5: add r9, rbx
    r9 = v8074;

    // 0x141d0a6b8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7724;

    // 0x141d0a6bf: imul rdi, rsi
    rdi = t266;

    // 0x141d0a6c3: add r9, rdi
    r9 = v8127;

    // 0x141d0a6c6: sub r10, rdi
    r10 = t267;

    // 0x141d0a6d7: add rdi, r10
    rdi = v8139;

    // 0x141d0a6da: mov r11, r10
    r11 = v8139;

    // 0x141d0a6dd: sub r10, rbx
    r10 = v8139;

    // 0x141d0a6e0: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6154;

    // 0x141d0a6e7: imul r11, r15
    r11 = v8161;

    // 0x141d0a6eb: add r9, r11
    r9 = t268;

    // 0x141d0a6ee: sub rdi, r11
    rdi = t269;

    // 0x141d0a6f1: sub r10, r11
    r10 = t270;

    // 0x141d0a6f4: add r10, qword ptr [rbp - 0x1d8]
    r10 = t271;

    // 0x141d0a6fb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6675;

    // 0x141d0a6ff: imul rdi, rbx
    rdi = t272;

    // 0x141d0a703: add r9, rdi
    r9 = t273;

    // 0x141d0a706: sub r10, rdi
    r10 = t274;

    // 0x141d0a709: mov r11, qword ptr [rbp - 0x58]
    r11 = v7463;

    // 0x141d0a70d: imul r10, r11
    r10 = t275;

    // 0x141d0a711: add r10, r9
    r10 = t276;

    // 0x141d0a71c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7046;

    // 0x141d0a723: mov r9, qword ptr [rbp - 0x68]
    r9 = v7525;

    // 0x141d0a727: sub rdi, r9
    rdi = v8256;

    // 0x141d0a72a: imul rdi, r13
    rdi = t277;

    // 0x141d0a72e: add rdi, r9
    rdi = v8268;

    // 0x141d0a739: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7059;

    // 0x141d0a73d: mov r9, qword ptr [rbp - 0x70]
    r9 = v7181;

    // 0x141d0a741: sub rdi, r9
    rdi = v8291;

    // 0x141d0a744: imul rdi, r13
    rdi = t278;

    // 0x141d0a748: add rdi, r9
    rdi = v8303;

    // 0x141d0a753: mov rdi, r8
    rdi = v8102;

    // 0x141d0a756: mov r8, qword ptr [rbp - 0x78]
    r8 = v7164;

    // 0x141d0a75a: sub rdi, r8
    rdi = v8326;

    // 0x141d0a75d: imul rdi, r13
    rdi = t279;

    // 0x141d0a761: add rdi, r8
    rdi = v8338;

    // 0x141d0a76c: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7085;

    // 0x141d0a773: mov r8, qword ptr [rbp - 0x80]
    r8 = v7198;

    // 0x141d0a777: sub rdi, r8
    rdi = v8361;

    // 0x141d0a77a: imul rdi, r13
    rdi = t280;

    // 0x141d0a77e: add rdi, r8
    rdi = v8373;

    // 0x141d0a793: mov r13, qword ptr [rbp - 0x10]
    r13 = v2989;

    // 0x141d0a79a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2792;

    // 0x141d0a7a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v7098;

    // 0x141d0a7a8: sub r9, r8
    r9 = t281;

    // 0x141d0a7ab: add r9, rdi
    r9 = t282;

    // 0x141d0a7b8: add rdi, r9
    rdi = t283;

    // 0x141d0a7bb: imul rdi, r11
    rdi = t284;

    // 0x141d0a7bf: add rdi, r8
    rdi = t285;

    // 0x141d0a7ca: mov r8, qword ptr [rbp - 0x60]
    r8 = v7548;

    // 0x141d0a7ce: sub r8, rax
    r8 = t286;

    // 0x141d0a7db: add rdi, r8
    rdi = t287;

    // 0x141d0a7e8: add r8, qword ptr [rbp - 0x160]
    r8 = t288;

    // 0x141d0a7ef: imul rdi, rsi
    rdi = t289;

    // 0x141d0a7f3: mov r9, r14
    r9 = v8038;

    // 0x141d0a7f6: sub r9, rax
    r9 = t290;

    // 0x141d0a7f9: sub r9, rdi
    r9 = t291;

    // 0x141d0a806: add r10, r9
    r10 = t292;

    // 0x141d0a809: imul r10, r15
    r10 = v8514;

    // 0x141d0a80d: sub r9, r10
    r9 = t293;

    // 0x141d0a810: add r8, r9
    r8 = t294;

    // 0x141d0a813: add rdi, rax
    rdi = t295;

    // 0x141d0a816: add rdi, r10
    rdi = t296;

    // 0x141d0a823: add rax, rdi
    rax = t297;

    // 0x141d0a826: imul r8, rbx
    r8 = t298;

    // 0x141d0a82a: add rax, r8
    rax = t299;

    // 0x141d0a84f: imul rdi, rsi
    rdi = t300;

    // 0x141d0a85d: add rax, rdi
    rax = t301;

    // 0x141d0a875: mov r10, qword ptr [rbp - 0x140]
    r10 = v7007;

    // 0x141d0a88d: imul r8, qword ptr [rbp - 0x48]
    r8 = v8651;

    // 0x141d0a892: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v5742;

    // 0x141d0a899: add r9, rdi
    r9 = t302;

    // 0x141d0a89c: sub r9, r8
    r9 = t303;

    // 0x141d0a8a9: add rdi, r9
    rdi = t304;

    // 0x141d0a8ac: imul rdi, qword ptr [rbp - 0x40]
    rdi = t305;

    // 0x141d0a8be: add r9, rdi
    r9 = t306;

    // 0x141d0a8db: add rax, rdx
    rax = t307;

    // 0x141d0a8de: imul rax, rsi
    rax = t308;

    // 0x141d0a8e2: sub rdx, rax
    rdx = t309;

    // 0x141d0a8ef: add rsi, rdx
    rsi = t310;

    // 0x141d0a8f2: imul rsi, r15
    rsi = v8759;

    // 0x141d0a8f6: sub rdx, rsi
    rdx = t311;

    // 0x141d0a903: add rdi, rdx
    rdi = t312;

    // 0x141d0a906: imul rdi, rbx
    rdi = t313;

    // 0x141d0a90a: sub rdx, rdi
    rdx = t314;

    // 0x141d0a917: add r8, rdx
    r8 = t315;

    // 0x141d0a91a: imul r8, qword ptr [rbp - 0x38]
    r8 = v8803;

    // 0x141d0a91f: sub rdx, r8
    rdx = t316;

    // 0x141d0a92c: add r9, rdx
    r9 = t317;

    // 0x141d0a92f: imul r9, qword ptr [rbp - 0x90]
    r9 = t318;

    // 0x141d0a937: add rcx, r10
    rcx = t319;

    // 0x141d0a93a: add rcx, rax
    rcx = t320;

    // 0x141d0a93d: add rcx, rsi
    rcx = t321;

    // 0x141d0a940: add rcx, rdi
    rcx = t322;

    // 0x141d0a943: add rcx, r8
    rcx = t323;

    // 0x141d0a946: add rcx, r9
    rcx = t324;

    // 0x141d0a953: add rax, rcx
    rax = t325;

    // 0x141d0a956: add rax, qword ptr [rbp - 0x88]
    rax = t326;

    // 0x141d0a964: pop rbp
    rbp = v2057;

    // 0x14042c0db: mov rsp, r12
    rsp = v8034;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7485;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7662;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7693;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7794;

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
    rax = v8237;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8272;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8307;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8342;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8377;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8441;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042c0eb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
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
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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

    // 0x1403c1da1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141855ed8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141855ee9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d09636: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d09657: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141d09669: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x69b000;

    // 0x141d0967d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0xa9;
    *(uint8_t*)0x7fff001fed5d = 0x4e;
    *(uint8_t*)0x7fff001fed5c = 0xb0;
    *(uint8_t*)0x7fff001fed5b = 0x74;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0xb0;
    *(uint64_t*)0x7fff001fed58 = v2796;

    // 0x141d0968e: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x1d60e8;

    // 0x141d09693: cmp edi, eax
    *(bytes<0>*)<sym> = 0x69b000;

    // 0x141d096b0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2915;

    // 0x141d096b6: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x1d60e8;

    // 0x141d096df: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141d096f2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5fa81788e9744a1e;

    // 0x141d096f8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3019;

    // 0x141d0970c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7450ef32fcd4ed46;

    // 0x141d09713: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x141d09721: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7450ef32fcd4ed45;

    // 0x141d09724: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xfb;
    *(uint8_t*)0x7fff001fee26 = 0x9e;
    *(uint8_t*)0x7fff001fee25 = 0xa7;
    *(uint8_t*)0x7fff001fee24 = 0xe2;
    *(uint8_t*)0x7fff001fee23 = 0x6b;
    *(uint8_t*)0x7fff001fee22 = 0xcb;
    *(uint8_t*)0x7fff001fee21 = 0x15;
    *(uint64_t*)0x7fff001fee20 = v2989;

    // 0x141d0973d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x141d09744: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x141d0974f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xae;
    *(uint8_t*)0x7fff001fee1e = 0x57;
    *(uint8_t*)0x7fff001fee1d = 0x31;
    *(uint8_t*)0x7fff001fee1c = 0x4e;
    *(uint8_t*)0x7fff001fee1b = 0x8b;
    *(uint8_t*)0x7fff001fee1a = 0xb6;
    *(uint8_t*)0x7fff001fee19 = 0x39;
    *(uint64_t*)0x7fff001fee18 = v3130;

    // 0x141d0975f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x29a97b1cd2d49f6;

    // 0x141d09793: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3211;

    // 0x141d09818: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3366;

    // 0x141d09832: cmp rsi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0986e: cmp r12, r8
    *(bytes<0>*)<sym> = v3275;

    // 0x141d09874: cmp r14, r8
    *(bytes<0>*)<sym> = v3306;

    // 0x141d0989c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d098b1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x2e;
    *(uint8_t*)0x7fff001fec5e = 0xd8;
    *(uint8_t*)0x7fff001fec5d = 0x22;
    *(uint8_t*)0x7fff001fec5c = 0xd5;
    *(uint8_t*)0x7fff001fec5b = 0xd1;
    *(uint8_t*)0x7fff001fec5a = 0xcf;
    *(uint8_t*)0x7fff001fec59 = 0x33;
    *(uint64_t*)0x7fff001fec58 = v3603;

    // 0x141d098d8: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3381;

    // 0x141d098e6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3666;

    // 0x141d09901: cmp edx, edi
    *(bytes<0>*)<sym> = 0x280;

    // 0x141d09918: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09938: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3777;

    // 0x141d09951: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3809;

    // 0x141d0995f: cmp edx, edi
    *(bytes<0>*)<sym> = 0x298;

    // 0x141d09973: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09985: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3906;

    // 0x141d09993: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3934;

    // 0x141d099a1: cmp edx, edi
    *(bytes<0>*)<sym> = 0x2a0;

    // 0x141d099b5: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d099c7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4031;

    // 0x141d099d5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4059;

    // 0x141d099e3: cmp edx, edi
    *(bytes<0>*)<sym> = 0x2a8;

    // 0x141d099f7: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09a09: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4156;

    // 0x141d09a17: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xae;
    *(uint8_t*)0x7fff001fec76 = 0x57;
    *(uint8_t*)0x7fff001fec75 = 0x31;
    *(uint8_t*)0x7fff001fec74 = 0x4e;
    *(uint8_t*)0x7fff001fec73 = 0x8b;
    *(uint8_t*)0x7fff001fec72 = 0xb6;
    *(uint8_t*)0x7fff001fec71 = 0x39;
    *(uint64_t*)0x7fff001fec70 = v4184;

    // 0x141d09a2c: cmp esi, eax
    *(bytes<0>*)<sym> = 0x69b000;

    // 0x141d09a41: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x1d60e8;

    // 0x141d09a58: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x51;
    *(uint8_t*)0x7fff001fec8e = 0xa9;
    *(uint8_t*)0x7fff001fec8d = 0x4e;
    *(uint8_t*)0x7fff001fec8c = 0xb0;
    *(uint8_t*)0x7fff001fec8b = 0x74;
    *(uint8_t*)0x7fff001fec8a = 0x69;
    *(uint8_t*)0x7fff001fec89 = 0xb2;
    *(uint64_t*)0x7fff001fec88 = v4290;

    // 0x141d09a69: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xae;
    *(uint8_t*)0x7fff001fec96 = 0x57;
    *(uint8_t*)0x7fff001fec95 = 0x31;
    *(uint8_t*)0x7fff001fec94 = 0x4e;
    *(uint8_t*)0x7fff001fec93 = 0x8b;
    *(uint8_t*)0x7fff001fec92 = 0xb6;
    *(uint8_t*)0x7fff001fec91 = 0x39;
    *(uint64_t*)0x7fff001fec90 = v4318;

    // 0x141d09a7a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x2b8;

    // 0x141d09a8e: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09aa0: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x51;
    *(uint8_t*)0x7fff001feca6 = 0xa9;
    *(uint8_t*)0x7fff001feca5 = 0x4e;
    *(uint8_t*)0x7fff001feca4 = 0xb0;
    *(uint8_t*)0x7fff001feca3 = 0x74;
    *(uint8_t*)0x7fff001feca2 = 0x69;
    *(uint8_t*)0x7fff001feca1 = 0xb2;
    *(uint64_t*)0x7fff001feca0 = v4415;

    // 0x141d09ab1: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xae;
    *(uint8_t*)0x7fff001fecb6 = 0x57;
    *(uint8_t*)0x7fff001fecb5 = 0x31;
    *(uint8_t*)0x7fff001fecb4 = 0x4e;
    *(uint8_t*)0x7fff001fecb3 = 0x8b;
    *(uint8_t*)0x7fff001fecb2 = 0xb6;
    *(uint8_t*)0x7fff001fecb1 = 0x39;
    *(uint64_t*)0x7fff001fecb0 = v4443;

    // 0x141d09ac2: cmp esi, edi
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x141d09ad6: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09ae8: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x51;
    *(uint8_t*)0x7fff001fec7e = 0xa9;
    *(uint8_t*)0x7fff001fec7d = 0x4e;
    *(uint8_t*)0x7fff001fec7c = 0xb0;
    *(uint8_t*)0x7fff001fec7b = 0x74;
    *(uint8_t*)0x7fff001fec7a = 0x69;
    *(uint8_t*)0x7fff001fec79 = 0xb2;
    *(uint64_t*)0x7fff001fec78 = v4540;

    // 0x141d09af9: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xae;
    *(uint8_t*)0x7fff001fec86 = 0x57;
    *(uint8_t*)0x7fff001fec85 = 0x31;
    *(uint8_t*)0x7fff001fec84 = 0x4e;
    *(uint8_t*)0x7fff001fec83 = 0x8b;
    *(uint8_t*)0x7fff001fec82 = 0xb6;
    *(uint8_t*)0x7fff001fec81 = 0x39;
    *(uint64_t*)0x7fff001fec80 = v4568;

    // 0x141d09b0a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x2c8;

    // 0x141d09b1e: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09b30: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x51;
    *(uint8_t*)0x7fff001fec9e = 0xa9;
    *(uint8_t*)0x7fff001fec9d = 0x4e;
    *(uint8_t*)0x7fff001fec9c = 0xb0;
    *(uint8_t*)0x7fff001fec9b = 0x74;
    *(uint8_t*)0x7fff001fec9a = 0x69;
    *(uint8_t*)0x7fff001fec99 = 0xb2;
    *(uint64_t*)0x7fff001fec98 = v4665;

    // 0x141d09b41: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xae;
    *(uint8_t*)0x7fff001fecae = 0x57;
    *(uint8_t*)0x7fff001fecad = 0x31;
    *(uint8_t*)0x7fff001fecac = 0x4e;
    *(uint8_t*)0x7fff001fecab = 0x8b;
    *(uint8_t*)0x7fff001fecaa = 0xb6;
    *(uint8_t*)0x7fff001feca9 = 0x39;
    *(uint64_t*)0x7fff001feca8 = v4693;

    // 0x141d09b52: cmp esi, edi
    *(bytes<0>*)<sym> = 0x2d0;

    // 0x141d09b62: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d09c61: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v4928;

    // 0x141d09cab: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xb;
    *(uint8_t*)0x7fff001fecc6 = 0x93;
    *(uint8_t*)0x7fff001fecc5 = 0xad;
    *(uint8_t*)0x7fff001fecc4 = 0xc6;
    *(uint8_t*)0x7fff001fecc3 = 0x4c;
    *(uint8_t*)0x7fff001fecc2 = 0xe3;
    *(uint8_t*)0x7fff001fecc1 = 0xbe;
    *(uint64_t*)0x7fff001fecc0 = v5124;

    // 0x141d09cb9: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0xf4;
    *(uint8_t*)0x7fff001fecce = 0x6c;
    *(uint8_t*)0x7fff001feccd = 0xd2;
    *(uint8_t*)0x7fff001feccc = 0x38;
    *(uint8_t*)0x7fff001feccb = 0xb3;
    *(uint8_t*)0x7fff001fecca = 0x3c;
    *(uint8_t*)0x7fff001fecc9 = 0x2d;
    *(uint64_t*)0x7fff001fecc8 = v5151;

    // 0x141d09cc3: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = t418;
    *(uint8_t*)0x7fff001fec66 = t419;
    *(uint8_t*)0x7fff001fec65 = t420;
    *(uint8_t*)0x7fff001fec64 = t421;
    *(uint8_t*)0x7fff001fec63 = t422;
    *(uint8_t*)0x7fff001fec62 = t423;
    *(uint8_t*)0x7fff001fec61 = t424;
    *(uint64_t*)0x7fff001fec60 = v5166;

    // 0x141d09d1b: cmp r9, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x141d09d4d: and r9d, esi
    *(bytes<0>*)<sym> = t426;

    // 0x141d09d53: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t427;
    *(uint8_t*)0x7fff001fecbe = t428;
    *(uint8_t*)0x7fff001fecbd = t429;
    *(uint8_t*)0x7fff001fecbc = t430;
    *(uint8_t*)0x7fff001fecbb = t431;
    *(uint8_t*)0x7fff001fecba = t432;
    *(uint8_t*)0x7fff001fecb9 = t433;
    *(uint64_t*)0x7fff001fecb8 = v5332;

    // 0x141d09dc5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t434;
    *(uint8_t*)0x7fff001fecde = t435;
    *(uint8_t*)0x7fff001fecdd = t436;
    *(uint8_t*)0x7fff001fecdc = t437;
    *(uint8_t*)0x7fff001fecdb = t438;
    *(uint8_t*)0x7fff001fecda = t439;
    *(uint8_t*)0x7fff001fecd9 = t440;
    *(uint64_t*)0x7fff001fecd8 = v5463;

    // 0x141d09de3: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t441;
    *(uint8_t*)0x7fff001fecfe = t442;
    *(uint8_t*)0x7fff001fecfd = t443;
    *(uint8_t*)0x7fff001fecfc = t444;
    *(uint8_t*)0x7fff001fecfb = t445;
    *(uint8_t*)0x7fff001fecfa = t446;
    *(uint8_t*)0x7fff001fecf9 = t447;
    *(uint64_t*)0x7fff001fecf8 = v5289;

    // 0x141d09e0f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t448;
    *(uint8_t*)0x7fff001fece6 = t449;
    *(uint8_t*)0x7fff001fece5 = t450;
    *(uint8_t*)0x7fff001fece4 = t451;
    *(uint8_t*)0x7fff001fece3 = t452;
    *(uint8_t*)0x7fff001fece2 = t453;
    *(uint8_t*)0x7fff001fece1 = t454;
    *(uint64_t*)0x7fff001fece0 = v5554;

    // 0x141d09e30: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t455;
    *(uint8_t*)0x7fff001fecee = t456;
    *(uint8_t*)0x7fff001feced = t457;
    *(uint8_t*)0x7fff001fecec = t458;
    *(uint8_t*)0x7fff001feceb = t459;
    *(uint8_t*)0x7fff001fecea = t460;
    *(uint8_t*)0x7fff001fece9 = t461;
    *(uint64_t*)0x7fff001fece8 = v5592;

    // 0x141d09e46: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5622;

    // 0x141d09e69: and ecx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x141d09e6e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v5673;

    // 0x141d09e9e: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = t470;
    *(uint8_t*)0x7fff001fec6e = t471;
    *(uint8_t*)0x7fff001fec6d = t472;
    *(uint8_t*)0x7fff001fec6c = t473;
    *(uint8_t*)0x7fff001fec6b = t474;
    *(uint8_t*)0x7fff001fec6a = t475;
    *(uint8_t*)0x7fff001fec69 = t476;
    *(uint64_t*)0x7fff001fec68 = v5742;

    // 0x141d09f37: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v5796;

    // 0x141d09fb3: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t477;
    *(uint8_t*)0x7fff001fed36 = t478;
    *(uint8_t*)0x7fff001fed35 = t479;
    *(uint8_t*)0x7fff001fed34 = t480;
    *(uint8_t*)0x7fff001fed33 = t481;
    *(uint8_t*)0x7fff001fed32 = t482;
    *(uint8_t*)0x7fff001fed31 = t483;
    *(uint64_t*)0x7fff001fed30 = v6064;

    // 0x141d09fc4: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x141d09fd9: imul edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t484;

    // 0x141d09fe4: and ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x141d09ff1: and esi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x141d09fff: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6154;

    // 0x141d0a027: shr edx, 0x11
    *(bytes<0>*)<sym> = t486;

    // 0x141d0a02a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0a02f: shl edx, 0x11
    *(bytes<0>*)<sym> = t487;

    // 0x141d0a032: or edx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x141d0a09c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x141d0a0a3: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6373;

    // 0x141d0a0e3: cmp r11, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x141d0a0ea: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t491;
    *(uint8_t*)0x7fff001fee2e = t491;

    // 0x141d0a11a: mov ebx, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x141d0a132: cmp r12, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x141d0a139: mov r10d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x141d0a13c: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint32_t*)0x7fff001fed74 = t494;

    // 0x141d0a16e: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t496;
    *(uint8_t*)0x7fff001fecd6 = t497;
    *(uint8_t*)0x7fff001fecd5 = t498;
    *(uint8_t*)0x7fff001fecd4 = t499;
    *(uint8_t*)0x7fff001fecd3 = t500;
    *(uint8_t*)0x7fff001fecd2 = t501;
    *(uint8_t*)0x7fff001fecd1 = t502;
    *(uint64_t*)0x7fff001fecd0 = v6613;

    // 0x141d0a178: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t503;
    *(uint8_t*)0x7fff001fed56 = t504;
    *(uint8_t*)0x7fff001fed55 = t505;
    *(uint8_t*)0x7fff001fed54 = t506;
    *(uint8_t*)0x7fff001fed53 = t507;
    *(uint8_t*)0x7fff001fed52 = t508;
    *(uint8_t*)0x7fff001fed51 = t509;
    *(uint64_t*)0x7fff001fed50 = v6196;

    // 0x141d0a192: movzx ecx, bl
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x141d0a195: and ecx, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x141d0a198: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v6675;

    // 0x141d0a21f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6838;

    // 0x141d0a234: cmp rdx, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x141d0a237: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t521;
    *(uint8_t*)0x7fff001fee2f = t521;

    // 0x141d0a274: cmp r10, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x141d0a2b0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x1e;
    *(uint8_t*)0x7fff001fed3e = 0x20;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x72;
    *(uint8_t*)0x7fff001fed3b = 0xd5;
    *(uint8_t*)0x7fff001fed3a = 0xea;
    *(uint8_t*)0x7fff001fed39 = 0x77;
    *(uint64_t*)0x7fff001fed38 = v6994;

    // 0x141d0a2bf: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7007;

    // 0x141d0a2ce: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7020;

    // 0x141d0a2dd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7033;

    // 0x141d0a2ec: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t523;
    *(uint8_t*)0x7fff001fed16 = t524;
    *(uint8_t*)0x7fff001fed15 = t525;
    *(uint8_t*)0x7fff001fed14 = t526;
    *(uint8_t*)0x7fff001fed13 = t527;
    *(uint8_t*)0x7fff001fed12 = t528;
    *(uint8_t*)0x7fff001fed11 = t529;
    *(uint64_t*)0x7fff001fed10 = v7046;

    // 0x141d0a2fb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t530;
    *(uint8_t*)0x7fff001fee16 = t531;
    *(uint8_t*)0x7fff001fee15 = t532;
    *(uint8_t*)0x7fff001fee14 = t533;
    *(uint8_t*)0x7fff001fee13 = t534;
    *(uint8_t*)0x7fff001fee12 = t535;
    *(uint8_t*)0x7fff001fee11 = t536;
    *(uint64_t*)0x7fff001fee10 = v7059;

    // 0x141d0a307: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t537;
    *(uint8_t*)0x7fff001fed1e = t538;
    *(uint8_t*)0x7fff001fed1d = t539;
    *(uint8_t*)0x7fff001fed1c = t540;
    *(uint8_t*)0x7fff001fed1b = t541;
    *(uint8_t*)0x7fff001fed1a = t542;
    *(uint8_t*)0x7fff001fed19 = t543;
    *(uint64_t*)0x7fff001fed18 = v7072;

    // 0x141d0a316: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t544;
    *(uint8_t*)0x7fff001fed0e = t545;
    *(uint8_t*)0x7fff001fed0d = t546;
    *(uint8_t*)0x7fff001fed0c = t547;
    *(uint8_t*)0x7fff001fed0b = t548;
    *(uint8_t*)0x7fff001fed0a = t549;
    *(uint8_t*)0x7fff001fed09 = t550;
    *(uint64_t*)0x7fff001fed08 = v7085;

    // 0x141d0a325: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t551;
    *(uint8_t*)0x7fff001fed06 = t552;
    *(uint8_t*)0x7fff001fed05 = t553;
    *(uint8_t*)0x7fff001fed04 = t554;
    *(uint8_t*)0x7fff001fed03 = t555;
    *(uint8_t*)0x7fff001fed02 = t556;
    *(uint8_t*)0x7fff001fed01 = t557;
    *(uint64_t*)0x7fff001fed00 = v7098;

    // 0x141d0a33a: mov qword ptr [rcx + rdx], r13
    *(uint8_t*)0x7fff001ff00f = 0x2e;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0x22;
    *(uint8_t*)0x7fff001ff00c = 0xd5;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x33;
    *(uint64_t*)0x7fff001ff008 = v7113;

    // 0x141d0a35f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x141d0a36e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7164;

    // 0x141d0a37e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7181;

    // 0x141d0a391: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7198;

    // 0x141d0a43d: movzx r13d, sil
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x141d0a441: and r13d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t561;

    // 0x141d0a448: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t562;
    *(uint8_t*)0x7fff001feda6 = t563;
    *(uint8_t*)0x7fff001feda5 = t564;
    *(uint8_t*)0x7fff001feda4 = t565;
    *(uint8_t*)0x7fff001feda3 = t566;
    *(uint8_t*)0x7fff001feda2 = t567;
    *(uint8_t*)0x7fff001feda1 = t568;
    *(uint64_t*)0x7fff001feda0 = v7408;

    // 0x141d0a459: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t569;
    *(uint8_t*)0x7fff001fedae = t570;
    *(uint8_t*)0x7fff001fedad = t571;
    *(uint8_t*)0x7fff001fedac = t572;
    *(uint8_t*)0x7fff001fedab = t573;
    *(uint8_t*)0x7fff001fedaa = t574;
    *(uint8_t*)0x7fff001feda9 = t575;
    *(uint64_t*)0x7fff001feda8 = v7430;

    // 0x141d0a476: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v7463;

    // 0x141d0a4b1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7525;

    // 0x141d0a4d9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7548;

    // 0x141d0a4e4: mov qword ptr [r11], r10
    *(uint8_t*)0x7fff001fee47 = t583;
    *(uint8_t*)0x7fff001fee46 = t584;
    *(uint8_t*)0x7fff001fee45 = t585;
    *(uint8_t*)0x7fff001fee44 = t586;
    *(uint8_t*)0x7fff001fee43 = t587;
    *(uint8_t*)0x7fff001fee42 = t588;
    *(uint8_t*)0x7fff001fee41 = t589;
    *(uint64_t*)0x7fff001fee40 = v7438;

    // 0x141d0a4e7: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t590;
    *(uint8_t*)0x7fff001fee4e = t591;
    *(uint8_t*)0x7fff001fee4d = t592;
    *(uint8_t*)0x7fff001fee4c = t593;
    *(uint8_t*)0x7fff001fee4b = t594;
    *(uint8_t*)0x7fff001fee4a = t595;
    *(uint8_t*)0x7fff001fee49 = t596;
    *(uint64_t*)0x7fff001fee48 = v7485;

    // 0x141d0a50f: movzx eax, al
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x141d0a512: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t599;
    *(uint8_t*)0x7fff001fede6 = t600;
    *(uint8_t*)0x7fff001fede5 = t601;
    *(uint8_t*)0x7fff001fede4 = t602;
    *(uint8_t*)0x7fff001fede3 = t603;
    *(uint8_t*)0x7fff001fede2 = t604;
    *(uint8_t*)0x7fff001fede1 = t605;
    *(uint64_t*)0x7fff001fede0 = v7627;

    // 0x141d0a52d: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t606;
    *(uint8_t*)0x7fff001fee8e = t607;
    *(uint8_t*)0x7fff001fee8d = t608;
    *(uint8_t*)0x7fff001fee8c = t609;
    *(uint8_t*)0x7fff001fee8b = t610;
    *(uint8_t*)0x7fff001fee8a = t611;
    *(uint8_t*)0x7fff001fee89 = t612;
    *(uint64_t*)0x7fff001fee88 = v7662;

    // 0x141d0a53b: mov qword ptr [r11 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t613;
    *(uint8_t*)0x7fff001fee96 = t614;
    *(uint8_t*)0x7fff001fee95 = t615;
    *(uint8_t*)0x7fff001fee94 = t616;
    *(uint8_t*)0x7fff001fee93 = t617;
    *(uint8_t*)0x7fff001fee92 = t618;
    *(uint8_t*)0x7fff001fee91 = t619;
    *(uint64_t*)0x7fff001fee90 = v7693;

    // 0x141d0a54e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t620;
    *(uint8_t*)0x7fff001fed9e = t621;
    *(uint8_t*)0x7fff001fed9d = t622;
    *(uint8_t*)0x7fff001fed9c = t623;
    *(uint8_t*)0x7fff001fed9b = t624;
    *(uint8_t*)0x7fff001fed9a = t625;
    *(uint8_t*)0x7fff001fed99 = t626;
    *(uint64_t*)0x7fff001fed98 = v7724;

    // 0x141d0a573: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t627;
    *(uint8_t*)0x7fff001feece = t628;
    *(uint8_t*)0x7fff001feecd = t629;
    *(uint8_t*)0x7fff001feecc = t630;
    *(uint8_t*)0x7fff001feecb = t631;
    *(uint8_t*)0x7fff001feeca = t632;
    *(uint8_t*)0x7fff001feec9 = t633;
    *(uint64_t*)0x7fff001feec8 = v7794;

    // 0x141d0a5ce: movzx ebx, r12b
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x141d0a5d2: and ebx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x141d0a5ec: mov edx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t494;

    // 0x141d0a5f7: movzx edx, dl
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x141d0a601: and eax, edx
    *(bytes<0>*)<sym> = t639;

    // 0x141d0a61d: mov qword ptr [r11 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t640;
    *(uint8_t*)0x7fff001feeee = t641;
    *(uint8_t*)0x7fff001feeed = t642;
    *(uint8_t*)0x7fff001feeec = t643;
    *(uint8_t*)0x7fff001feeeb = t644;
    *(uint8_t*)0x7fff001feeea = t645;
    *(uint8_t*)0x7fff001feee9 = t646;
    *(uint64_t*)0x7fff001feee8 = v7823;

    // 0x141d0a624: mov qword ptr [r11 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7993;

    // 0x141d0a62b: mov qword ptr [r11 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7985;

    // 0x141d0a6ab: imul r11d, r8d, 0xf4137b0b
    *(bytes<0>*)<sym> = t647;

    // 0x141d0a714: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t648;
    *(uint8_t*)0x7fff001fef36 = t649;
    *(uint8_t*)0x7fff001fef35 = t650;
    *(uint8_t*)0x7fff001fef34 = t651;
    *(uint8_t*)0x7fff001fef33 = t652;
    *(uint8_t*)0x7fff001fef32 = t653;
    *(uint8_t*)0x7fff001fef31 = t654;
    *(uint64_t*)0x7fff001fef30 = v8237;

    // 0x141d0a731: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v8272;

    // 0x141d0a74b: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
    *(uint64_t*)0x7fff001fef60 = v8307;

    // 0x141d0a764: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t669;
    *(uint8_t*)0x7fff001fef96 = t670;
    *(uint8_t*)0x7fff001fef95 = t671;
    *(uint8_t*)0x7fff001fef94 = t672;
    *(uint8_t*)0x7fff001fef93 = t673;
    *(uint8_t*)0x7fff001fef92 = t674;
    *(uint8_t*)0x7fff001fef91 = t675;
    *(uint64_t*)0x7fff001fef90 = v8342;

    // 0x141d0a781: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t676;
    *(uint8_t*)0x7fff001fef9e = t677;
    *(uint8_t*)0x7fff001fef9d = t678;
    *(uint8_t*)0x7fff001fef9c = t679;
    *(uint8_t*)0x7fff001fef9b = t680;
    *(uint8_t*)0x7fff001fef9a = t681;
    *(uint8_t*)0x7fff001fef99 = t682;
    *(uint64_t*)0x7fff001fef98 = v8377;

    // 0x141d0a7c2: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t683;
    *(uint8_t*)0x7fff001fefb6 = t684;
    *(uint8_t*)0x7fff001fefb5 = t685;
    *(uint8_t*)0x7fff001fefb4 = t686;
    *(uint8_t*)0x7fff001fefb3 = t687;
    *(uint8_t*)0x7fff001fefb2 = t688;
    *(uint8_t*)0x7fff001fefb1 = t689;
    *(uint64_t*)0x7fff001fefb0 = v8441;

    // 0x141d0a82d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t690;
    *(uint8_t*)0x7fff001fefde = t691;
    *(uint8_t*)0x7fff001fefdd = t692;
    *(uint8_t*)0x7fff001fefdc = t693;
    *(uint8_t*)0x7fff001fefdb = t694;
    *(uint8_t*)0x7fff001fefda = t695;
    *(uint8_t*)0x7fff001fefd9 = t696;
    *(uint64_t*)0x7fff001fefd8 = v8572;

    // 0x141d0a860: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t697;
    *(uint8_t*)0x7fff001fefe6 = t698;
    *(uint8_t*)0x7fff001fefe5 = t699;
    *(uint8_t*)0x7fff001fefe4 = t700;
    *(uint8_t*)0x7fff001fefe3 = t701;
    *(uint8_t*)0x7fff001fefe2 = t702;
    *(uint8_t*)0x7fff001fefe1 = t703;
    *(uint64_t*)0x7fff001fefe0 = v8616;

    // 0x141d0a8c1: mov qword ptr [r12 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = t704;
    *(uint8_t*)0x7fff001fefee = t705;
    *(uint8_t*)0x7fff001fefed = t706;
    *(uint8_t*)0x7fff001fefec = t707;
    *(uint8_t*)0x7fff001fefeb = t708;
    *(uint8_t*)0x7fff001fefea = t709;
    *(uint8_t*)0x7fff001fefe9 = t710;
    *(uint64_t*)0x7fff001fefe8 = v8705;

    // 0x141d0a8c9: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xdb;
    *(uint8_t*)0x7fff001feff6 = 0xcb;
    *(uint8_t*)0x7fff001feff5 = 0xba;
    *(uint8_t*)0x7fff001feff4 = 0xd;
    *(uint8_t*)0x7fff001feff3 = 0x25;
    *(uint8_t*)0x7fff001feff2 = 0x8f;
    *(uint8_t*)0x7fff001feff1 = 0xe8;
    *(uint64_t*)0x7fff001feff0 = v8637;

    // 0x14042c0de: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x14042c0e3;

    // 0x14042c0eb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x14042c0ef;

    // 0x2ed822d5d1cf330c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t711;
    *(uint8_t*)0x2ed822d5d1cf330c = t711;

    // 0x2ed822d5d1cf330e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t712;
    *(uint8_t*)0x2ed822d5d1cf330c = t712;

    // 0x2ed822d5d1cf3310: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t713;
    *(uint8_t*)0x2ed822d5d1cf330c = t713;

    // 0x2ed822d5d1cf3312: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t714;
    *(uint8_t*)0x2ed822d5d1cf330c = t714;

    // 0x2ed822d5d1cf3314: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t715;
    *(uint8_t*)0x2ed822d5d1cf330c = t715;

    // 0x2ed822d5d1cf3316: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t716;
    *(uint8_t*)0x2ed822d5d1cf330c = t716;

    // 0x2ed822d5d1cf3318: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t717;
    *(uint8_t*)0x2ed822d5d1cf330c = t717;

    // 0x2ed822d5d1cf331a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t718;
    *(uint8_t*)0x2ed822d5d1cf330c = t718;

    // 0x2ed822d5d1cf331c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t719;
    *(uint8_t*)0x2ed822d5d1cf330c = t719;

    // 0x2ed822d5d1cf331e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t720;
    *(uint8_t*)0x2ed822d5d1cf330c = t720;

    // 0x2ed822d5d1cf3320: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t721;
    *(uint8_t*)0x2ed822d5d1cf330c = t721;

    // 0x2ed822d5d1cf3322: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t722;
    *(uint8_t*)0x2ed822d5d1cf330c = t722;

    // 0x2ed822d5d1cf3324: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t723;
    *(uint8_t*)0x2ed822d5d1cf330c = t723;

    // 0x2ed822d5d1cf3326: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t724;
    *(uint8_t*)0x2ed822d5d1cf330c = t724;

    // 0x2ed822d5d1cf3328: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t725;
    *(uint8_t*)0x2ed822d5d1cf330c = t725;

    // 0x2ed822d5d1cf332a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t726;
    *(uint8_t*)0x2ed822d5d1cf330c = t726;

    // 0x2ed822d5d1cf332c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t727;
    *(uint8_t*)0x2ed822d5d1cf330c = t727;

    // 0x2ed822d5d1cf332e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t728;
    *(uint8_t*)0x2ed822d5d1cf330c = t728;

    // 0x2ed822d5d1cf3330: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t729;
    *(uint8_t*)0x2ed822d5d1cf330c = t729;

    // 0x2ed822d5d1cf3332: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t730;
    *(uint8_t*)0x2ed822d5d1cf330c = t730;

    // 0x2ed822d5d1cf3334: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t731;
    *(uint8_t*)0x2ed822d5d1cf330c = t731;

    // 0x2ed822d5d1cf3336: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t732;
    *(uint8_t*)0x2ed822d5d1cf330c = t732;

    // 0x2ed822d5d1cf3338: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t733;
    *(uint8_t*)0x2ed822d5d1cf330c = t733;

    // 0x2ed822d5d1cf333a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t734;
    *(uint8_t*)0x2ed822d5d1cf330c = t734;

    // 0x2ed822d5d1cf333c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t735;
    *(uint8_t*)0x2ed822d5d1cf330c = t735;

    // 0x2ed822d5d1cf333e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t736;
    *(uint8_t*)0x2ed822d5d1cf330c = t736;

    // 0x2ed822d5d1cf3340: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t737;
    *(uint8_t*)0x2ed822d5d1cf330c = t737;

    // 0x2ed822d5d1cf3342: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t738;
    *(uint8_t*)0x2ed822d5d1cf330c = t738;

    // 0x2ed822d5d1cf3344: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t739;
    *(uint8_t*)0x2ed822d5d1cf330c = t739;

    // 0x2ed822d5d1cf3346: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t740;
    *(uint8_t*)0x2ed822d5d1cf330c = t740;

    // 0x2ed822d5d1cf3348: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t741;
    *(uint8_t*)0x2ed822d5d1cf330c = t741;

    // 0x2ed822d5d1cf334a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t742;
    *(uint8_t*)0x2ed822d5d1cf330c = t742;

    // 0x2ed822d5d1cf334c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t743;
    *(uint8_t*)0x2ed822d5d1cf330c = t743;

    // 0x2ed822d5d1cf334e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t744;
    *(uint8_t*)0x2ed822d5d1cf330c = t744;

    // 0x2ed822d5d1cf3350: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t745;
    *(uint8_t*)0x2ed822d5d1cf330c = t745;

    // 0x2ed822d5d1cf3352: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t746;
    *(uint8_t*)0x2ed822d5d1cf330c = t746;

    // 0x2ed822d5d1cf3354: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t747;
    *(uint8_t*)0x2ed822d5d1cf330c = t747;

    // 0x2ed822d5d1cf3356: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t748;
    *(uint8_t*)0x2ed822d5d1cf330c = t748;

    // 0x2ed822d5d1cf3358: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t749;
    *(uint8_t*)0x2ed822d5d1cf330c = t749;

    // 0x2ed822d5d1cf335a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t750;
    *(uint8_t*)0x2ed822d5d1cf330c = t750;

    // 0x2ed822d5d1cf335c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t751;
    *(uint8_t*)0x2ed822d5d1cf330c = t751;

    // 0x2ed822d5d1cf335e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t752;
    *(uint8_t*)0x2ed822d5d1cf330c = t752;

    // 0x2ed822d5d1cf3360: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t753;
    *(uint8_t*)0x2ed822d5d1cf330c = t753;
```
