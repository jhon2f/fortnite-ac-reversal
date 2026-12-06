# Devirtualized pseudocode — chain driver_1403998ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403998ce` |
| seed | `0xfaead3b017ff077f` |
| insns_emulated | `3698` |
| expected_insns | `1278` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ccff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1196 |
| raw mem_writes | 6070 |
| stmts after lifting | 2634 |
| constant-only writes before fold | 1425 |
| constant-only writes after fold  | 1425 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 799 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd01
```

## CSE common sub-expressions

```
    t1 = (v4637 ^ v4635)
    t2 = (v4639 * v4635)
    t3 = (v4650 >> 0x3c)
    t4 = (v4659 >> 0x20)
    t5 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
    t6 = (v4668 ^ v4646)
    t7 = (v4699 * v4635)
    t8 = (v4712 ^ v4710)
    t9 = (v4714 * v4710)
   t10 = (v4725 >> 0x3c)
   t11 = (v4734 >> 0x20)
   t12 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t13 = (v4743 ^ v4721)
   t14 = (v4750 * v4710)
   t15 = (v4757 ^ v4706)
   t16 = (v4770 ^ v4768)
   t17 = (v4772 * v4768)
   t18 = (v4783 >> 0x3c)
   t19 = (v4792 >> 0x20)
   t20 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t21 = (v4808 ^ v4761)
   t22 = (v4801 ^ v4779)
   t23 = (v4817 * v4768)
   t24 = (v4824 ^ v4706)
   t25 = (v4835 ^ v4828)
   t26 = (v4837 | v4810)
   t27 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t28 = (v4872 ^ v4870)
   t29 = (v4874 * v4870)
   t30 = (v4885 >> 0x3c)
   t31 = (v4894 >> 0x20)
   t32 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t33 = (v4903 ^ v4881)
   t34 = (v5046 * v4870)
   t35 = (v5053 ^ v4706)
   t36 = concat(0x0, ((v5072 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5158)
   t38 = zext<?>(v5208)
   t39 = (v4846 * v5216)
   t40 = (v5441 - v5398)
   t41 = (v5451 + v5398)
   t42 = (v5667 - v5659)
   t43 = (v5677 + v5669)
   t44 = (v5921 - v5731)
   t45 = (v6152 - v5731)
   t46 = (v6154 - v5944)
   t47 = (v6170 + v6162)
   t48 = (v6182 ^ v6180)
   t49 = (v6184 * v6180)
   t50 = (v6195 >> 0x3c)
   t51 = (v6204 >> 0x20)
   t52 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
   t53 = (v6222 ^ v6220)
   t54 = (v6224 * v6220)
   t55 = (v6235 >> 0x3c)
   t56 = (v6244 >> 0x20)
   t57 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
   t58 = (v6213 ^ v6191)
   t59 = (v6260 * v6180)
   t60 = (v6253 ^ v6231)
   t61 = (v6271 * v6220)
   t62 = (v6278 ^ v6267)
   t63 = (v6289 ^ v6282)
   t64 = (v6300 ^ v6298)
   t65 = (v6302 * v6298)
   t66 = (v6313 >> 0x3c)
   t67 = (v6322 >> 0x20)
   t68 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
   t69 = (v6331 ^ v6309)
   t70 = (v6338 * v6298)
   t71 = (v6345 ^ v6267)
   t72 = (v6356 ^ v6349)
   t73 = (v6367 ^ v6365)
   t74 = (v6369 * v6365)
   t75 = (v6380 >> 0x3c)
   t76 = (v6389 >> 0x20)
   t77 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
   t78 = (v6358 | v6291)
   t79 = (v6398 ^ v6376)
   t80 = (v6412 * v6365)
   t81 = (v6419 ^ v6267)
   t82 = (v6430 ^ v6423)
   t83 = (v6456 + v5731)
   t84 = (v6466 - v6458)
   t85 = (v6432 | v6405)
   t86 = concat(0x0, ((v6498 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6504)
   t88 = (v6527 ^ v6525)
   t89 = (v6529 * v6525)
   t90 = (v6540 >> 0x3c)
   t91 = (v6549 >> 0x20)
   t92 = (v6551 >> (zext<64>(extract<7:0>(v6542)) & 0x3f))
   t93 = (v6558 ^ v6536)
   t94 = (v6565 * v6525)
   t95 = (v6572 ^ v6267)
   t96 = (v6594 - v5731)
   t97 = (v6596 - v5944)
   t98 = (v6612 - v6489)
   t99 = (v6628 + v6620)
  t100 = (v6458 + v4912)
  t101 = (v6638 + v6489)
  t102 = (v6630 * v6512)
  t103 = (v6646 + v6654)
  t104 = zext<?>(v6679)
  t105 = zext<?>(v6682)
  t106 = zext<?>(v6690)
  t107 = zext<?>(v6699)
  t108 = zext<?>(v6704)
  t109 = zext<?>(v6712)
  t110 = zext<?>(v6721)
  t111 = zext<?>(v6724)
  t112 = zext<?>(v6733)
  t113 = (v6741 >> 0x17)
  t114 = (v6750 >> 0x16)
  t115 = zext<?>(v6759)
  t116 = concat(0x0, ((v6776 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6816)
  t119 = zext<?>(v6827)
  t120 = zext<?>(v6832)
  t121 = zext<?>(v6840)
  t122 = zext<?>(v6849)
  t123 = zext<?>(v6858)
  t124 = (v6850 << 0x17)
  t125 = (v6734 | v6866)
  t126 = (v6891 >> 0x2e)
  t127 = (v4633 >> 0x2d)
  t128 = zext<?>(v6907)
  t129 = concat(0x0, ((v6924 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((v6944 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6948)
  t132 = zext<?>(v6956)
  t133 = zext<?>(v6964)
  t134 = zext<?>(v6972)
  t135 = concat(0x0, ((v6993 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6997)
  t137 = concat(0x0, (((~(v7014) & ~(v7018)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v7022)
  t139 = zext<?>(v7030)
  t140 = zext<?>(v7038)
  t141 = zext<?>(v7047)
  t142 = (v6873 & v7056)
  t143 = zext<?>(v7065)
  t144 = (v7066 << 0x2e)
  t145 = (v7058 | v7074)
  t146 = (v7088 - v7081)
  t147 = (v7098 * v5209)
  t148 = (v7081 + v7102)
  t149 = (v7155 - v7106)
  t150 = (v7102 + v7170)
  t151 = (v7100 - v7174)
  t152 = (v7214 - v7106)
  t153 = (v7216 - v7210)
  t154 = (v7224 - v7170)
  t155 = (v7170 + v7106)
  t156 = (v7240 + v7210)
  t157 = (v7256 | v6476)
  t158 = (v7232 * v7258)
  t159 = (v7248 + v7265)
  t160 = zext<?>(v7281)
  t161 = zext<?>(v7284)
  t162 = zext<?>(v7292)
  t163 = zext<?>(v7301)
  t164 = zext<?>(v7306)
  t165 = zext<?>(v7314)
  t166 = zext<?>(v7323)
  t167 = zext<?>(v7326)
  t168 = zext<?>(v7335)
  t169 = (v7343 >> 0x1a)
  t170 = (v7352 >> 0x19)
  t171 = zext<?>(v7361)
  t172 = concat(0x0, ((v7378 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7403)
  t175 = zext<?>(v7414)
  t176 = zext<?>(v7419)
  t177 = zext<?>(v7428)
  t178 = (v7429 << 0x1a)
  t179 = (v7336 | v7439)
  t180 = zext<?>(v7453)
  t181 = zext<?>(v7461)
  t182 = (v7469 >> 0x34)
  t183 = (v7478 >> 0x33)
  t184 = zext<?>(v7487)
  t185 = concat(0x0, ((v7507 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7511)
  t187 = concat(0x0, ((v7528 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7536)
  t189 = zext<?>(v7551)
  t190 = concat(0x0, ((v7557 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7561)
  t192 = concat(0x0, (((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7586)
  t194 = zext<?>(v7594)
  t195 = zext<?>(v7602)
  t196 = zext<?>(v7611)
  t197 = zext<?>(v7620)
  t198 = (v7621 << 0x34)
  t199 = (v7446 & v7636)
  t200 = (v7638 | v7629)
  t201 = (v7661 | v7258)
  t202 = concat(extract<63:8>(v7629), 0xca)
  t203 = zext<?>(v7690)
  t204 = concat(extract<63:8>(v7691), 0xca)
  t205 = concat(extract<63:8>(v7691), 0x1)
  t206 = (v7754 - v7645)
  t207 = (v7756 * v7747)
  t208 = (v7764 + v7645)
  t209 = concat(extract<63:8>(v7768), 0x1)
  t210 = concat(extract<63:8>(v7768), 0x0)
  t211 = (v7840 * v7833)
  t212 = (v7842 + v7789)
  t213 = (v7645 - v7279)
  t214 = (v7890 - v7279)
  t215 = (v7892 - v7886)
  t216 = (v7908 + v7886)
  t217 = (v7279 + v7912)
  t218 = -(v7912)
  t219 = (v7928 * v7258)
  t220 = (v7936 + v7920)
  t221 = (v8013 - v7997)
  t222 = (v8015 * v7846)
  t223 = (v8023 + v7997)
  t224 = (0xfffffffffffde951 + (v8168 + v8170))
  t225 = (v8296 - v8289)
  t226 = (v8298 * v7747)
  t227 = (v8306 + v8289)
  t228 = zext<?>(v8387)
  t229 = (v8388 + v8377)
  t230 = (v8400 - v8426)
  t231 = (v8408 - v8426)
  t232 = (v8416 + v8426)
  t233 = (v8438 - v8456)
  t234 = (v8446 + v8456)
  t235 = (v8476 + v8468)
  t236 = (v8460 * v8486)
  t237 = (v8478 + v8488)
  t238 = (v8633 - v8385)
  t239 = (v8645 + v8637)
  t240 = (v8647 * v8655)
  t241 = (v8661 * v8385)
  t242 = (v8663 - v8657)
  t243 = (v8657 + v8385)
  t244 = (v8657 + v8677)
  t245 = -(v8683)
  t246 = (v8699 - v8385)
  t247 = (v8701 + v5078)
  t248 = (v8717 * v8385)
  t249 = (v8677 + v8681)
  t250 = (v8691 - v8731)
  t251 = (v8723 + v8731)
  t252 = (v8719 + v8735)
  t253 = (v8751 - v8759)
  t254 = (v8743 + v8759)
  t255 = (v8765 * v8486)
  t256 = (v8773 + v8781)
  t257 = (v8804 - v8806)
  t258 = (v8808 * v7833)
  t259 = (v8816 + v8806)
  t260 = (v8867 & 0xffffffffffffff00)
  t261 = (v8876 | v8869)
  t262 = (v8865 - v8878)
  t263 = (v8893 * v8885)
  t264 = (v8903 - v8878)
  t265 = (v8905 - v8897)
  t266 = (v8878 + v8897)
  t267 = (v8885 - v8897)
  t268 = (v8925 + v8921)
  t269 = (v8933 - v8921)
  t270 = (v8949 * v7670)
  t271 = (v8957 + v8941)
  t272 = (v9038 - v9030)
  t273 = (v9040 - v9048)
  t274 = (v9060 + v9052)
  t275 = (v9062 * v8486)
  t276 = (v9088 + v9096)
  t277 = (v9232 * v8895)
  t278 = (v9251 + v9236)
  t279 = (v9236 - v9261)
  t280 = (v9273 + v9265)
  t281 = (v9295 + v9287)
  t282 = (v9287 - v9305)
  t283 = (v9317 + v9309)
  t284 = (v9234 * v9331)
  t285 = (v9309 - v9327)
  t286 = (v9337 + v9331)
  t287 = (v9345 * v8486)
  t288 = (v9333 + v9204)
  t289 = (v9357 + v9261)
  t290 = (v9373 + v9305)
  t291 = (v9381 + v9327)
  t292 = (v9389 + v9353)
  t293 = (v9405 + v9397)
  t294 = (v9407 + v8172)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v4925)
  t380 = extract<55:48>(v4925)
  t381 = extract<47:40>(v4925)
  t382 = extract<39:32>(v4925)
  t383 = extract<31:24>(v4925)
  t384 = extract<23:16>(v4925)
  t385 = extract<15:8>(v4925)
  t386 = extract<63:56>(v4938)
  t387 = extract<55:48>(v4938)
  t388 = extract<47:40>(v4938)
  t389 = extract<39:32>(v4938)
  t390 = extract<31:24>(v4938)
  t391 = extract<23:16>(v4938)
  t392 = extract<15:8>(v4938)
  t393 = extract<63:56>(v4964)
  t394 = extract<55:48>(v4964)
  t395 = extract<47:40>(v4964)
  t396 = extract<39:32>(v4964)
  t397 = extract<31:24>(v4964)
  t398 = extract<23:16>(v4964)
  t399 = extract<15:8>(v4964)
  t400 = extract<63:56>(v4977)
  t401 = extract<55:48>(v4977)
  t402 = extract<47:40>(v4977)
  t403 = extract<39:32>(v4977)
  t404 = extract<31:24>(v4977)
  t405 = extract<23:16>(v4977)
  t406 = extract<15:8>(v4977)
  t407 = extract<63:56>(v4990)
  t408 = extract<55:48>(v4990)
  t409 = extract<47:40>(v4990)
  t410 = extract<39:32>(v4990)
  t411 = extract<31:24>(v4990)
  t412 = extract<23:16>(v4990)
  t413 = extract<15:8>(v4990)
  t414 = extract<63:56>(v5003)
  t415 = extract<55:48>(v5003)
  t416 = extract<47:40>(v5003)
  t417 = extract<39:32>(v5003)
  t418 = extract<31:24>(v5003)
  t419 = extract<23:16>(v5003)
  t420 = extract<15:8>(v5003)
  t421 = extract<63:56>(v5016)
  t422 = extract<55:48>(v5016)
  t423 = extract<47:40>(v5016)
  t424 = extract<39:32>(v5016)
  t425 = extract<31:24>(v5016)
  t426 = extract<23:16>(v5016)
  t427 = extract<15:8>(v5016)
  t428 = (v5057 - v5064)
  t429 = (extract<31:0>(v5156) & extract<31:0>(v4868))
  t430 = (v5158 | 0x1)
  t431 = extract<63:56>(v5209)
  t432 = extract<55:48>(v5209)
  t433 = extract<47:40>(v5209)
  t434 = extract<39:32>(v5209)
  t435 = extract<31:24>(v5208)
  t436 = extract<23:16>(v5208)
  t437 = extract<15:8>(v5208)
  t438 = (extract<31:0>(v6502) & 0x1)
  t439 = extract<63:56>(v6505)
  t440 = extract<55:48>(v6505)
  t441 = extract<47:40>(v6505)
  t442 = extract<39:32>(v6505)
  t443 = extract<31:24>(v6504)
  t444 = extract<23:16>(v6504)
  t445 = extract<15:8>(v6504)
  t446 = extract<63:56>(v6576)
  t447 = extract<55:48>(v6576)
  t448 = extract<47:40>(v6576)
  t449 = extract<39:32>(v6576)
  t450 = extract<31:24>(v6576)
  t451 = extract<23:16>(v6576)
  t452 = extract<15:8>(v6576)
  t453 = extract<63:56>(v6658)
  t454 = extract<55:48>(v6658)
  t455 = extract<47:40>(v6658)
  t456 = extract<39:32>(v6658)
  t457 = extract<31:24>(v6658)
  t458 = extract<23:16>(v6658)
  t459 = extract<15:8>(v6658)
  t460 = extract<31:0>(v4633)
  t461 = (v6679 & 0x457c7)
  t462 = (v6682 + v6682)
  t463 = extract<31:0>((v4633 + v6677))
  t464 = (v6699 & 0x7fffff)
  t465 = -(v6690)
  t466 = extract<31:0>((v4633 + v6713))
  t467 = (v6721 + 0x457c7)
  t468 = (v6724 & 0x7fffff)
  t469 = (extract<31:0>(v6752) & 0x3481c0)
  t470 = (v6704 - 0x457c7)
  t471 = (v6733 - v6704)
  t472 = (extract<31:0>(v6743) + extract<31:0>(v6782))
  t473 = extract<31:0>((v6817 + v6825))
  t474 = (v6827 & 0x7fffff)
  t475 = (v6827 - v6759)
  t476 = (v6840 - extract<31:0>(v6799))
  t477 = (0x7fffff & v6849)
  t478 = extract<63:56>(v4633)
  t479 = extract<55:48>(v4633)
  t480 = extract<47:40>(v4633)
  t481 = extract<39:32>(v4633)
  t482 = extract<31:24>(v4633)
  t483 = extract<23:16>(v4633)
  t484 = extract<15:8>(v4633)
  t485 = (extract<31:0>(v6900) & 0x22c24)
  t486 = (v6832 - 0x1a40e0)
  t487 = (v6816 & 0x7fffff)
  t488 = (extract<31:0>(v6946) & extract<31:0>(v6782))
  t489 = (v6948 | extract<31:0>(v6930))
  t490 = (v6759 | extract<31:0>(v6799))
  t491 = -(v6964)
  t492 = (v6972 & 0x7fffff)
  t493 = (extract<31:0>(v6995) & extract<31:0>(v6799))
  t494 = (v6858 - v6832)
  t495 = (extract<31:0>(v7020) | v6997)
  t496 = (v7022 | v6907)
  t497 = (v6956 + extract<31:0>(v6893))
  t498 = (v7038 - v7030)
  t499 = (v7047 + 0x11612)
  t500 = extract<31:0>(v7279)
  t501 = (v7281 & 0x82a8c)
  t502 = (v7284 + v7284)
  t503 = extract<31:0>((v7279 + v7277))
  t504 = (v7301 & 0x3ffffff)
  t505 = -(v7292)
  t506 = extract<31:0>((v7279 + v7315))
  t507 = (v7323 + 0x82a8c)
  t508 = (v7326 & 0x3ffffff)
  t509 = (extract<31:0>(v7354) & 0x8860ba)
  t510 = (v7306 - 0x82a8c)
  t511 = (v7335 - v7306)
  t512 = (extract<31:0>(v7345) + extract<31:0>(v7384))
  t513 = extract<31:0>((v7404 + v7412))
  t514 = (v7414 - v7361)
  t515 = (v7419 - extract<31:0>(v7401))
  t516 = (v7414 & 0x3ffffff)
  t517 = (v7428 & 0x3ffffff)
  t518 = (extract<31:0>(v7480) & 0x7c8)
  t519 = (v7403 & 0x3ffffff)
  t520 = (extract<31:0>(v7509) & extract<31:0>(v7384))
  t521 = (v7453 - 0x44305d)
  t522 = (extract<31:0>(v7534) | v7511)
  t523 = (v7361 | extract<31:0>(v7401))
  t524 = (extract<31:0>(v7559) & extract<31:0>(v7401))
  t525 = (v7461 - v7453)
  t526 = (extract<31:0>(v7584) | v7561)
  t527 = (v7586 | v7487)
  t528 = (v7536 + extract<31:0>(v7471))
  t529 = (v7602 - v7594)
  t530 = (v7611 + 0x3e4)
  t531 = extract<63:56>(v7670)
  t532 = extract<55:48>(v7670)
  t533 = extract<47:40>(v7670)
  t534 = extract<39:32>(v7670)
  t535 = extract<31:24>(v7670)
  t536 = extract<23:16>(v7670)
  t537 = extract<15:8>(v7670)
  t538 = extract<31:0>(v7688)
  t539 = extract<63:56>(v7768)
  t540 = extract<55:48>(v7768)
  t541 = extract<47:40>(v7768)
  t542 = extract<39:32>(v7768)
  t543 = extract<31:24>(v7768)
  t544 = extract<23:16>(v7768)
  t545 = extract<15:8>(v7768)
  t546 = extract<63:56>(v7833)
  t547 = extract<55:48>(v7833)
  t548 = extract<47:40>(v7833)
  t549 = extract<39:32>(v7833)
  t550 = extract<31:24>(v7833)
  t551 = extract<23:16>(v7833)
  t552 = extract<15:8>(v7833)
  t553 = extract<63:56>(v7859)
  t554 = extract<55:48>(v7859)
  t555 = extract<47:40>(v7859)
  t556 = extract<39:32>(v7859)
  t557 = extract<31:24>(v7859)
  t558 = extract<23:16>(v7859)
  t559 = extract<15:8>(v7859)
  t560 = extract<63:56>(v8172)
  t561 = extract<55:48>(v8172)
  t562 = extract<47:40>(v8172)
  t563 = extract<39:32>(v8172)
  t564 = extract<31:24>(v8172)
  t565 = extract<23:16>(v8172)
  t566 = extract<15:8>(v8172)
  t567 = extract<63:56>(v7269)
  t568 = extract<55:48>(v7269)
  t569 = extract<47:40>(v7269)
  t570 = extract<39:32>(v7269)
  t571 = extract<31:24>(v7269)
  t572 = extract<23:16>(v7269)
  t573 = extract<15:8>(v7269)
  t574 = extract<63:56>(v8209)
  t575 = extract<55:48>(v8209)
  t576 = extract<47:40>(v8209)
  t577 = extract<39:32>(v8209)
  t578 = extract<31:24>(v8209)
  t579 = extract<23:16>(v8209)
  t580 = extract<15:8>(v8209)
  t581 = extract<63:56>(v8222)
  t582 = extract<55:48>(v8222)
  t583 = extract<47:40>(v8222)
  t584 = extract<39:32>(v8222)
  t585 = extract<31:24>(v8222)
  t586 = extract<23:16>(v8222)
  t587 = extract<15:8>(v8222)
  t588 = extract<63:56>(v8027)
  t589 = extract<55:48>(v8027)
  t590 = extract<47:40>(v8027)
  t591 = extract<39:32>(v8027)
  t592 = extract<31:24>(v8027)
  t593 = extract<23:16>(v8027)
  t594 = extract<15:8>(v8027)
  t595 = extract<63:56>(v7940)
  t596 = extract<55:48>(v7940)
  t597 = extract<47:40>(v7940)
  t598 = extract<39:32>(v7940)
  t599 = extract<31:24>(v7940)
  t600 = extract<23:16>(v7940)
  t601 = extract<15:8>(v7940)
  t602 = extract<63:56>(v8310)
  t603 = extract<55:48>(v8310)
  t604 = extract<47:40>(v8310)
  t605 = extract<39:32>(v8310)
  t606 = extract<31:24>(v8310)
  t607 = extract<23:16>(v8310)
  t608 = extract<15:8>(v8310)
  t609 = (extract<31:0>(v8385) * 0xd3cde8f7)
  t610 = extract<63:56>(v8534)
  t611 = extract<55:48>(v8534)
  t612 = extract<47:40>(v8534)
  t613 = extract<39:32>(v8534)
  t614 = extract<31:24>(v8534)
  t615 = extract<23:16>(v8534)
  t616 = extract<15:8>(v8534)
  t617 = extract<63:56>(v8785)
  t618 = extract<55:48>(v8785)
  t619 = extract<47:40>(v8785)
  t620 = extract<39:32>(v8785)
  t621 = extract<31:24>(v8785)
  t622 = extract<23:16>(v8785)
  t623 = extract<15:8>(v8785)
  t624 = extract<63:56>(v8820)
  t625 = extract<55:48>(v8820)
  t626 = extract<47:40>(v8820)
  t627 = extract<39:32>(v8820)
  t628 = extract<31:24>(v8820)
  t629 = extract<23:16>(v8820)
  t630 = extract<15:8>(v8820)
  t631 = extract<63:56>(v8961)
  t632 = extract<55:48>(v8961)
  t633 = extract<47:40>(v8961)
  t634 = extract<39:32>(v8961)
  t635 = extract<31:24>(v8961)
  t636 = extract<23:16>(v8961)
  t637 = extract<15:8>(v8961)
  t638 = extract<63:56>(v9100)
  t639 = extract<55:48>(v9100)
  t640 = extract<47:40>(v9100)
  t641 = extract<39:32>(v9100)
  t642 = extract<31:24>(v9100)
  t643 = extract<23:16>(v9100)
  t644 = extract<15:8>(v9100)
  t645 = extract<7:0>(v9481)
  t646 = (0x2 * extract<7:0>(v9481))
  t647 = (0x3 * extract<7:0>(v9481))
  t648 = (0x4 * extract<7:0>(v9481))
  t649 = (0x5 * extract<7:0>(v9481))
  t650 = (0x6 * extract<7:0>(v9481))
  t651 = (0x7 * extract<7:0>(v9481))
  t652 = (0x8 * extract<7:0>(v9481))
  t653 = (0x9 * extract<7:0>(v9481))
  t654 = (0xa * extract<7:0>(v9481))
  t655 = (0xb * extract<7:0>(v9481))
  t656 = (0xc * extract<7:0>(v9481))
  t657 = (0xd * extract<7:0>(v9481))
  t658 = (0xe * extract<7:0>(v9481))
  t659 = (0xf * extract<7:0>(v9481))
  t660 = (0x10 * extract<7:0>(v9481))
  t661 = (0x11 * extract<7:0>(v9481))
  t662 = (0x12 * extract<7:0>(v9481))
  t663 = (0x13 * extract<7:0>(v9481))
  t664 = (0x14 * extract<7:0>(v9481))
  t665 = (0x15 * extract<7:0>(v9481))
  t666 = (0x16 * extract<7:0>(v9481))
  t667 = (0x17 * extract<7:0>(v9481))
  t668 = (0x18 * extract<7:0>(v9481))
  t669 = (0x19 * extract<7:0>(v9481))
  t670 = (0x1a * extract<7:0>(v9481))
  t671 = (0x1b * extract<7:0>(v9481))
  t672 = (0x1c * extract<7:0>(v9481))
  t673 = (0x1d * extract<7:0>(v9481))
  t674 = (0x1e * extract<7:0>(v9481))
  t675 = (0x1f * extract<7:0>(v9481))
  t676 = (0x20 * extract<7:0>(v9481))
  t677 = (0x21 * extract<7:0>(v9481))
  t678 = (0x22 * extract<7:0>(v9481))
  t679 = (0x23 * extract<7:0>(v9481))
  t680 = (0x24 * extract<7:0>(v9481))
  t681 = (0x25 * extract<7:0>(v9481))
  t682 = (0x26 * extract<7:0>(v9481))
  t683 = (0x27 * extract<7:0>(v9481))
  t684 = (0x28 * extract<7:0>(v9481))
  t685 = (0x29 * extract<7:0>(v9481))
  t686 = (0x2a * extract<7:0>(v9481))
  t687 = (0x2b * extract<7:0>(v9481))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140232f86: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e370c8: mov rbp, rsp
    rbp = v2770;

    // 0x140e370d2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e370da: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140e37116: mov r8, rsi
    r8 = v2841;

    // 0x140e3713c: mov r13, rax
    r13 = v2870;

    // 0x140e37142: mov rsi, r13
    rsi = v2874;

    // 0x140e37155: imul rdi, rcx
    rdi = v2894;

    // 0x140e3718e: mov rsi, r13
    rsi = v2874;

    // 0x140e371a1: imul rdi, rcx
    rdi = v2984;

    // 0x140e371bc: mov rsi, r13
    rsi = v2874;

    // 0x140e371cf: imul rdi, rcx
    rdi = v3044;

    // 0x140e371ea: mov rsi, r13
    rsi = v2874;

    // 0x140e371fd: imul rdi, rcx
    rdi = v3104;

    // 0x140e37218: mov rsi, r13
    rsi = v2874;

    // 0x140e3722b: imul rdi, rcx
    rdi = v3164;

    // 0x140e37260: mov r9, rsi
    r9 = v3234;

    // 0x140e37263: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e37299: mov rsi, r11
    rsi = v2792;

    // 0x140e3729f: imul rdi, r9
    rdi = v3289;

    // 0x140e372cb: imul r15, r8
    r15 = v3349;

    // 0x140e372ff: imul rcx, r9
    rcx = v3399;

    // 0x140e37313: imul rdx, r8
    rdx = v3438;

    // 0x140e3731a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140e37336: mov rdi, rax
    rdi = v3471;

    // 0x140e37339: mov r9, rax
    r9 = v3471;

    // 0x140e3733c: xor rdi, rsi
    rdi = v3473;

    // 0x140e37343: mov rcx, rdi
    rcx = v3486;

    // 0x140e3734a: mov rax, rdi
    rax = v3486;

    // 0x140e37361: mov r8, r9
    r8 = v3477;

    // 0x140e37364: xor r8, rdi
    r8 = v3522;

    // 0x140e3736b: mov rcx, r8
    rcx = v3533;

    // 0x140e37372: mov r12, r8
    r12 = v3533;

    // 0x140e37394: mov rdi, r9
    rdi = v3477;

    // 0x140e37397: mov r10, r9
    r10 = v3477;

    // 0x140e373a1: xor rdi, rsi
    rdi = v3584;

    // 0x140e373a8: mov rcx, rdi
    rcx = v3608;

    // 0x140e373af: mov r8, rdi
    r8 = v3608;

    // 0x140e373f1: imul r15, r14
    r15 = v3694;

    // 0x140e3740a: imul rdx, r14
    rdx = v3738;

    // 0x140e37412: mov r15, r14
    r15 = v2822;

    // 0x140e37442: or r9, rcx
    r9 = v3639;

    // 0x140e37453: mov r9, r10
    r9 = v3588;

    // 0x140e37456: xor r9, r8
    r9 = v3827;

    // 0x140e3745d: mov rcx, r9
    rcx = v3838;

    // 0x140e37464: mov r10, r9
    r10 = v3838;

    // 0x140e37493: imul rax, rcx
    rax = v3803;

    // 0x140e374b8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3942;

    // 0x140e374d6: imul r13, qword ptr [rbp - 0x20]
    r13 = v3970;

    // 0x140e374fa: imul rdi, r15
    rdi = v4017;

    // 0x140e3753b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3458;

    // 0x140e37542: mov rsi, r14
    rsi = v4129;

    // 0x140e37548: mov rcx, r14
    rcx = v4129;

    // 0x140e37559: mov rax, rdi
    rax = v4156;

    // 0x140e37567: mov r9, rdx
    r9 = v4169;

    // 0x140e37579: add r9, r10
    r9 = v4182;

    // 0x140e3757c: mov r10, r9
    r10 = v4197;

    // 0x140e3757f: add r9, rax
    r9 = v4162;

    // 0x140e3758c: mov r13, r9
    r13 = v4207;

    // 0x140e37592: mov rax, r9
    rax = v4207;

    // 0x140e37595: mov rbx, r9
    rbx = v4207;

    // 0x140e37598: add r9, r11
    r9 = v4215;

    // 0x140e3759b: add r13, r13
    r13 = v4219;

    // 0x140e3759e: mov r11, r9
    r11 = v4230;

    // 0x140e375a1: sub r9, r13
    r9 = v4230;

    // 0x140e375cb: imul r15, qword ptr [rbp - 0x10]
    r15 = v4119;

    // 0x140e375f0: mov rdi, rax
    rdi = v4334;

    // 0x140e3764b: mov rax, rdi
    rax = v4506;

    // 0x140e37675: mov rax, qword ptr [rbp - 0xd0]
    rax = v3477;

    // 0x140e3767c: xor rax, rdx
    rax = v4570;

    // 0x140e37683: mov rcx, rax
    rcx = v4581;

    // 0x140e3768a: mov rdi, rax
    rdi = v4581;

    // 0x140e37694: imul rsi, qword ptr [rbp - 0x28]
    rsi = v4552;

    // 0x140e3769f: mov r8, rdi
    r8 = v4622;

    // 0x140e376a2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2673;

    // 0x140e376a9: mov r11, qword ptr [r10 + 0x88]
    r11 = v2058;

    // 0x140e376ba: mov rdi, r11
    rdi = v4633;

    // 0x140e376bd: xor rdi, rsi
    rdi = t1;

    // 0x140e376c0: imul rdi, rsi
    rdi = t2;

    // 0x140e376c4: mov rcx, rdi
    rcx = v4646;

    // 0x140e376c7: shr rcx, 0x3c
    rcx = t3;

    // 0x140e376cb: mov rax, rdi
    rax = v4646;

    // 0x140e376ce: shr rax, 0x20
    rax = t4;

    // 0x140e376d2: shr rax, cl
    rax = t5;

    // 0x140e376dc: mov r9, r8
    r9 = v4679;

    // 0x140e376e6: xor rax, rdi
    rax = t6;

    // 0x140e376e9: imul rax, rsi
    rax = t7;

    // 0x140e376f7: mov rdi, r11
    rdi = v4633;

    // 0x140e376fa: xor rdi, rsi
    rdi = t8;

    // 0x140e376fd: imul rdi, rsi
    rdi = t9;

    // 0x140e37701: mov rcx, rdi
    rcx = v4721;

    // 0x140e37704: shr rcx, 0x3c
    rcx = t10;

    // 0x140e37708: mov rdx, rdi
    rdx = v4721;

    // 0x140e3770b: shr rdx, 0x20
    rdx = t11;

    // 0x140e3770f: shr rdx, cl
    rdx = t12;

    // 0x140e37712: xor rdx, rdi
    rdx = t13;

    // 0x140e37715: imul rdx, rsi
    rdx = t14;

    // 0x140e37719: xor rdx, rax
    rdx = t15;

    // 0x140e37726: mov rdi, r11
    rdi = v4633;

    // 0x140e37729: xor rdi, rsi
    rdi = t16;

    // 0x140e3772c: imul rdi, rsi
    rdi = t17;

    // 0x140e37730: mov rcx, rdi
    rcx = v4779;

    // 0x140e37733: shr rcx, 0x3c
    rcx = t18;

    // 0x140e37737: mov r8, rdi
    r8 = v4779;

    // 0x140e3773a: shr r8, 0x20
    r8 = t19;

    // 0x140e3773e: shr r8, cl
    r8 = t20;

    // 0x140e3774b: xor rcx, rdx
    rcx = t21;

    // 0x140e3774e: xor r8, rdi
    r8 = t22;

    // 0x140e37751: imul r8, rsi
    r8 = t23;

    // 0x140e37755: xor r8, rax
    r8 = t24;

    // 0x140e37762: xor rdi, r8
    rdi = t25;

    // 0x140e37774: or rdi, rcx
    rdi = t26;

    // 0x140e37777: sete sil
    rsi = t27;

    // 0x140e37785: mov r8, r11
    r8 = v4633;

    // 0x140e37788: xor r8, rdi
    r8 = t28;

    // 0x140e3778b: imul r8, rdi
    r8 = t29;

    // 0x140e3778f: mov rcx, r8
    rcx = v4881;

    // 0x140e37792: shr rcx, 0x3c
    rcx = t30;

    // 0x140e37796: mov r9, r8
    r9 = v4881;

    // 0x140e37799: shr r9, 0x20
    r9 = t31;

    // 0x140e3779d: shr r9, cl
    r9 = t32;

    // 0x140e377a0: mov rcx, r10
    rcx = v4631;

    // 0x140e377a3: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x140e377ad: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x140e377b5: mov r10, qword ptr [rcx + 0x30]
    r10 = v2050;

    // 0x140e377c8: mov r10, qword ptr [rcx + 0x50]
    r10 = v2054;

    // 0x140e377d3: mov r10, qword ptr [rcx + 0xe8]
    r10 = v2051;

    // 0x140e377e1: mov r10, qword ptr [rcx + 0x150]
    r10 = v2403;

    // 0x140e377ef: mov r10, qword ptr [rcx + 0x158]
    r10 = v2059;

    // 0x140e377fd: mov r10, qword ptr [rcx + 0x170]
    r10 = v2049;

    // 0x140e37815: mov r10, qword ptr [rbp - 0x60]
    r10 = v2914;

    // 0x140e37819: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2944;

    // 0x140e37821: xor r9, r8
    r9 = t33;

    // 0x140e37824: imul r9, rdi
    r9 = t34;

    // 0x140e37828: xor r9, rax
    r9 = t35;

    // 0x140e37842: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3004;

    // 0x140e37846: mov rax, qword ptr [rax + rcx]
    rax = v5033;

    // 0x140e3785b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3064;

    // 0x140e3785f: mov rax, qword ptr [rax + rcx]
    rax = v5033;

    // 0x140e37874: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3124;

    // 0x140e37878: mov r15, qword ptr [rax + rcx]
    r15 = v5033;

    // 0x140e37886: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3184;

    // 0x140e3788d: mov rax, qword ptr [rax + rcx]
    rax = v5033;

    // 0x140e37898: mov rax, qword ptr [rbp - 0x88]
    rax = v3675;

    // 0x140e3789f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3702;

    // 0x140e378a3: mov rax, qword ptr [rcx + rax]
    rax = v5033;

    // 0x140e378ab: mov rax, qword ptr [rbp - 0x80]
    rax = v3719;

    // 0x140e378af: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3746;

    // 0x140e378b3: mov r10, qword ptr [rcx + rax]
    r10 = v5033;

    // 0x140e378bc: sete al
    rax = t36;

    // 0x140e378bf: and eax, esi
    rax = t37;

    // 0x140e378c1: mov r8, rax
    r8 = v5159;

    // 0x140e378ce: mov rdi, r10
    rdi = v5152;

    // 0x140e378d8: mov rcx, rdi
    rcx = v5179;

    // 0x140e378df: mov rsi, rdi
    rsi = v5179;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    r8 = t38;

    // 0x140e378ed: mov r9, r8
    r9 = v5209;

    // 0x140e37905: mov rdi, r10
    rdi = v5152;

    // 0x140e3790f: mov rcx, rdi
    rcx = v5251;

    // 0x140e37916: mov r8, rdi
    r8 = v5251;

    // 0x140e37937: mov rbx, rax
    rbx = v5300;

    // 0x140e3794b: mov rdi, r10
    rdi = v5152;

    // 0x140e37955: mov rcx, rdi
    rcx = v5331;

    // 0x140e3795c: mov r8, rdi
    r8 = v5331;

    // 0x140e37981: imul rdx, r9
    rdx = t39;

    // 0x140e37985: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x140e37996: mov r14, rax
    r14 = v5402;

    // 0x140e37999: mov r12, qword ptr [rbp - 0x10]
    r12 = v3236;

    // 0x140e379ae: sub rax, rdx
    rax = t40;

    // 0x140e379b1: imul rax, rcx
    rax = v5443;

    // 0x140e379b5: mov rcx, rbx
    rcx = v5307;

    // 0x140e379c8: mov r8, r10
    r8 = v5152;

    // 0x140e379d9: mov rcx, r8
    rcx = v5488;

    // 0x140e379e0: mov r9, r8
    r9 = v5488;

    // 0x140e379e7: shr r9, cl
    r9 = v5503;

    // 0x140e379f1: mov rcx, r12
    rcx = v5421;

    // 0x140e37a1b: mov r9, rdi
    r9 = v5570;

    // 0x140e37a2c: mov r8, r10
    r8 = v5152;

    // 0x140e37a36: mov rcx, r8
    rcx = v5601;

    // 0x140e37a3d: mov r10, r8
    r10 = v5601;

    // 0x140e37a58: add rax, rdx
    rax = t41;

    // 0x140e37a5b: mov rcx, r10
    rcx = v5641;

    // 0x140e37a5e: sub rcx, rax
    rcx = t42;

    // 0x140e37a6b: add rdi, rcx
    rdi = t43;

    // 0x140e37a7c: mov r8, r15
    r8 = v5112;

    // 0x140e37a86: mov rcx, r8
    rcx = v5702;

    // 0x140e37a8d: mov rdx, r8
    rdx = v5702;

    // 0x140e37a97: add rdi, rax
    rdi = v5659;

    // 0x140e37aab: mov r8, r15
    r8 = v5112;

    // 0x140e37ab5: mov rcx, r8
    rcx = v5761;

    // 0x140e37abc: mov rsi, r8
    rsi = v5761;

    // 0x140e37add: mov rbx, rax
    rbx = v5810;

    // 0x140e37af1: mov rdx, r15
    rdx = v5112;

    // 0x140e37afb: mov rcx, rdx
    rcx = v5841;

    // 0x140e37b02: mov r8, rdx
    r8 = v5841;

    // 0x140e37b09: shr r8, cl
    r8 = v5856;

    // 0x140e37b2d: mov r12, r14
    r12 = v5419;

    // 0x140e37b30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2843;

    // 0x140e37b40: sub rdx, rdi
    rdx = t44;

    // 0x140e37b4a: imul rdx, rax
    rdx = v5923;

    // 0x140e37b4e: mov rax, rbx
    rax = v5817;

    // 0x140e37b63: mov r9, r15
    r9 = v5112;

    // 0x140e37b66: mov rbx, r15
    rbx = v5112;

    // 0x140e37b77: mov rcx, r9
    rcx = v5990;

    // 0x140e37b7e: mov r10, r9
    r10 = v5990;

    // 0x140e37bb3: mov r15, rcx
    r15 = v6063;

    // 0x140e37bc4: mov r8, rbx
    r8 = v5970;

    // 0x140e37bce: mov rcx, r8
    rcx = v6094;

    // 0x140e37bd5: mov r9, r8
    r9 = v6094;

    // 0x140e37bed: mov rax, r9
    rax = v6134;

    // 0x140e37bf0: sub rax, rdi
    rax = t45;

    // 0x140e37bf3: sub rax, rdx
    rax = t46;

    // 0x140e37c00: add r9, rax
    r9 = t47;

    // 0x140e37c0d: mov r8, r11
    r8 = v4633;

    // 0x140e37c10: xor r8, rax
    r8 = t48;

    // 0x140e37c13: imul r8, rax
    r8 = t49;

    // 0x140e37c17: mov rcx, r8
    rcx = v6191;

    // 0x140e37c1a: shr rcx, 0x3c
    rcx = t50;

    // 0x140e37c1e: mov rsi, r8
    rsi = v6191;

    // 0x140e37c21: shr rsi, 0x20
    rsi = t51;

    // 0x140e37c25: shr rsi, cl
    rsi = t52;

    // 0x140e37c32: mov rbx, r11
    rbx = v4633;

    // 0x140e37c35: xor rbx, r10
    rbx = t53;

    // 0x140e37c38: imul rbx, r10
    rbx = t54;

    // 0x140e37c3c: mov rcx, rbx
    rcx = v6231;

    // 0x140e37c3f: shr rcx, 0x3c
    rcx = t55;

    // 0x140e37c43: mov r14, rbx
    r14 = v6231;

    // 0x140e37c46: shr r14, 0x20
    r14 = t56;

    // 0x140e37c4a: shr r14, cl
    r14 = t57;

    // 0x140e37c4d: xor rsi, r8
    rsi = t58;

    // 0x140e37c50: imul rsi, rax
    rsi = t59;

    // 0x140e37c54: xor r14, rbx
    r14 = t60;

    // 0x140e37c57: imul r14, r10
    r14 = t61;

    // 0x140e37c5b: xor r14, rsi
    r14 = t62;

    // 0x140e37c68: xor rax, r14
    rax = t63;

    // 0x140e37c75: mov r10, r11
    r10 = v4633;

    // 0x140e37c78: xor r10, r8
    r10 = t64;

    // 0x140e37c7b: imul r10, r8
    r10 = t65;

    // 0x140e37c7f: mov rcx, r10
    rcx = v6309;

    // 0x140e37c82: shr rcx, 0x3c
    rcx = t66;

    // 0x140e37c86: mov rbx, r10
    rbx = v6309;

    // 0x140e37c89: shr rbx, 0x20
    rbx = t67;

    // 0x140e37c8d: shr rbx, cl
    rbx = t68;

    // 0x140e37c90: xor rbx, r10
    rbx = t69;

    // 0x140e37c93: imul rbx, r8
    rbx = t70;

    // 0x140e37c97: xor rbx, rsi
    rbx = t71;

    // 0x140e37ca4: xor r8, rbx
    r8 = t72;

    // 0x140e37cb1: mov rbx, r11
    rbx = v4633;

    // 0x140e37cb4: xor rbx, r10
    rbx = t73;

    // 0x140e37cb7: imul rbx, r10
    rbx = t74;

    // 0x140e37cbb: mov rcx, rbx
    rcx = v6376;

    // 0x140e37cbe: shr rcx, 0x3c
    rcx = t75;

    // 0x140e37cc2: mov r14, rbx
    r14 = v6376;

    // 0x140e37cc5: shr r14, 0x20
    r14 = t76;

    // 0x140e37cc9: shr r14, cl
    r14 = t77;

    // 0x140e37ccc: or r8, rax
    r8 = t78;

    // 0x140e37ccf: xor r14, rbx
    r14 = t79;

    // 0x140e37cd2: imul r14, r10
    r14 = t80;

    // 0x140e37cd6: xor r14, rsi
    r14 = t81;

    // 0x140e37ce3: xor rcx, r14
    rcx = t82;

    // 0x140e37cea: mov r15, r12
    r15 = v5910;

    // 0x140e37cf0: mov r14, qword ptr [rbp - 0x28]
    r14 = v2822;

    // 0x140e37cf7: lea r12, [rdx + r9]
    r12 = v5944;

    // 0x140e37cfb: add r12, rdi
    r12 = t83;

    // 0x140e37d08: sub rax, r12
    rax = t84;

    // 0x140e37d13: imul rax, r10
    rax = v6468;

    // 0x140e37d17: or rcx, r8
    rcx = t85;

    // 0x140e37d1f: sete cl
    rcx = t86;

    // 0x140e37d22: and ecx, r14d
    rcx = t87;

    // 0x140e37d25: mov rbx, rcx
    rbx = v6505;

    // 0x140e37d36: mov r10, r11
    r10 = v4633;

    // 0x140e37d39: xor r10, r8
    r10 = t88;

    // 0x140e37d3c: imul r10, r8
    r10 = t89;

    // 0x140e37d40: mov rcx, r10
    rcx = v6536;

    // 0x140e37d43: shr rcx, 0x3c
    rcx = t90;

    // 0x140e37d47: mov r14, r10
    r14 = v6536;

    // 0x140e37d4a: shr r14, 0x20
    r14 = t91;

    // 0x140e37d4e: shr r14, cl
    r14 = t92;

    // 0x140e37d51: xor r14, r10
    r14 = t93;

    // 0x140e37d54: imul r14, r8
    r14 = t94;

    // 0x140e37d58: xor r14, rsi
    r14 = t95;

    // 0x140e37d5f: mov rcx, r14
    rcx = v6576;

    // 0x140e37d62: sub rcx, rdi
    rcx = t96;

    // 0x140e37d65: sub rcx, rdx
    rcx = t97;

    // 0x140e37d68: sub rcx, r9
    rcx = v6604;

    // 0x140e37d6b: sub rcx, rax
    rcx = t98;

    // 0x140e37d78: add rdx, rcx
    rdx = t99;

    // 0x140e37d7b: add r12, qword ptr [rbp - 0xb0]
    r12 = t100;

    // 0x140e37d82: add r12, rax
    r12 = t101;

    // 0x140e37d85: imul rdx, rbx
    rdx = t102;

    // 0x140e37d89: add r12, rdx
    r12 = t103;

    // 0x140e37d98: mov ecx, r11d
    rcx = t104;

    // 0x140e37d9b: and ecx, esi
    rcx = t105;

    // 0x140e37d9d: add ecx, ecx
    rcx = t106;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    r8 = t107;

    // 0x140e37da8: and r8d, eax
    r8 = t108;

    // 0x140e37dab: neg ecx
    rcx = t109;

    // 0x140e37dad: lea edx, [r11 + rcx]
    rdx = t110;

    // 0x140e37db1: add edx, 0x457c7
    rdx = t111;

    // 0x140e37db7: and edx, eax
    rdx = t112;

    // 0x140e37db9: mov rdi, r11
    rdi = v4633;

    // 0x140e37dbc: shr rdi, 0x17
    rdi = t113;

    // 0x140e37dc0: mov rcx, r11
    rcx = v4633;

    // 0x140e37dc3: shr rcx, 0x16
    rcx = t114;

    // 0x140e37dc7: and ecx, 0x3481c0
    rcx = t115;

    // 0x140e37dd2: setb bl
    rbx = t116;

    // 0x140e37dda: seta sil
    rsi = t117;

    // 0x140e37de8: mov r9, qword ptr [rbp - 0x40]
    r9 = v4061;

    // 0x140e37df0: add edi, ebx
    rdi = t118;

    // 0x140e37df8: lea r9d, [rdi + r10]
    r9 = t119;

    // 0x140e37dfc: mov r8d, r9d
    r8 = t119;

    // 0x140e37dff: and r8d, eax
    r8 = t120;

    // 0x140e37e02: sub r9d, ecx
    r9 = t121;

    // 0x140e37e05: sub r9d, esi
    r9 = t122;

    // 0x140e37e08: and eax, r9d
    rax = t123;

    // 0x140e37e0b: shl r9, 0x17
    r9 = t124;

    // 0x140e37e0f: or rdx, r9
    rdx = t125;

    // 0x140e37e19: mov r9, r11
    r9 = v4633;

    // 0x140e37e1c: shr r9, 0x2e
    r9 = t126;

    // 0x140e37e20: shr r11, 0x2d
    r11 = t127;

    // 0x140e37e24: and r11d, 0x22c24
    r11 = t128;

    // 0x140e37e31: setb r13b
    r13 = t129;

    // 0x140e37e3e: sete r14b
    r14 = t130;

    // 0x140e37e42: and r14d, ebx
    r14 = t131;

    // 0x140e37e45: or r14d, r13d
    r14 = t132;

    // 0x140e37e48: or ecx, esi
    rcx = t133;

    // 0x140e37e4a: neg ecx
    rcx = t134;

    // 0x140e37e54: sete dil
    rdi = t135;

    // 0x140e37e58: and edi, esi
    rdi = t136;

    // 0x140e37e5f: seta cl
    rcx = t137;

    // 0x140e37e62: or ecx, edi
    rcx = t138;

    // 0x140e37e64: or ecx, r11d
    rcx = t139;

    // 0x140e37e67: add r14d, r9d
    r14 = t140;

    // 0x140e37e6a: sub r14d, ecx
    r14 = t141;

    // 0x140e37e77: and rdx, rax
    rdx = t142;

    // 0x140e37e7a: add r14d, 0x11612
    r14 = t143;

    // 0x140e37e81: shl r14, 0x2e
    r14 = t144;

    // 0x140e37e85: or rdx, r14
    rdx = t145;

    // 0x140e37e88: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4925;

    // 0x140e37e8c: sub rcx, rdx
    rcx = t146;

    // 0x140e37e8f: mov rax, rcx
    rax = v7090;

    // 0x140e37e92: mov rsi, rcx
    rsi = v7090;

    // 0x140e37e95: imul rax, qword ptr [rbp - 0x58]
    rax = t147;

    // 0x140e37e9a: add rdx, rax
    rdx = t148;

    // 0x140e37e9d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5570;

    // 0x140e37ea1: or rcx, qword ptr [rbp - 0x60]
    rcx = v5423;

    // 0x140e37ea5: mov rdi, rcx
    rdi = v7116;

    // 0x140e37eb5: mov r11, qword ptr [rbp - 0x18]
    r11 = v5135;

    // 0x140e37ebc: sub r11, rdx
    r11 = t149;

    // 0x140e37ebf: imul r11, rdi
    r11 = v7162;

    // 0x140e37ec3: add rax, r11
    rax = t150;

    // 0x140e37ec6: sub rsi, rax
    rsi = t151;

    // 0x140e37ec9: mov rax, qword ptr [rbp - 0x20]
    rax = v6063;

    // 0x140e37ecd: or rax, qword ptr [rbp - 0x10]
    rax = v5931;

    // 0x140e37ed5: imul rsi, rax
    rsi = v7182;

    // 0x140e37ed9: mov rax, qword ptr [rbp - 0xc0]
    rax = v5003;

    // 0x140e37ee0: sub rax, rdx
    rax = t152;

    // 0x140e37ee3: sub rax, rsi
    rax = t153;

    // 0x140e37ee6: sub rax, r11
    rax = t154;

    // 0x140e37ee9: add r11, rdx
    r11 = t155;

    // 0x140e37eec: add r11, rsi
    r11 = t156;

    // 0x140e37eef: mov r15, qword ptr [rbp - 0x28]
    r15 = v6505;

    // 0x140e37ef3: or r15, qword ptr [rbp - 0x48]
    r15 = t157;

    // 0x140e37ef7: imul rax, r15
    rax = t158;

    // 0x140e37efb: add r11, rax
    r11 = t159;

    // 0x140e37f03: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4633;

    // 0x140e37f0a: mov eax, r9d
    rax = t160;

    // 0x140e37f0d: and eax, edx
    rax = t161;

    // 0x140e37f0f: add eax, eax
    rax = t162;

    // 0x140e37f11: lea esi, [r9 + rdx]
    rsi = t163;

    // 0x140e37f1b: and esi, r13d
    rsi = t164;

    // 0x140e37f1e: neg eax
    rax = t165;

    // 0x140e37f20: lea r8d, [r9 + rax]
    r8 = t166;

    // 0x140e37f24: add r8d, 0x82a8c
    r8 = t167;

    // 0x140e37f2b: and r8d, r13d
    r8 = t168;

    // 0x140e37f2e: mov rdi, r9
    rdi = v7279;

    // 0x140e37f31: shr rdi, 0x1a
    rdi = t169;

    // 0x140e37f35: mov rcx, r9
    rcx = v7279;

    // 0x140e37f38: shr rcx, 0x19
    rcx = t170;

    // 0x140e37f3c: and ecx, 0x8860ba
    rcx = t171;

    // 0x140e37f47: setb r12b
    r12 = t172;

    // 0x140e37f50: seta dl
    rdx = t173;

    // 0x140e37f53: add edi, r12d
    rdi = t174;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    r10 = t175;

    // 0x140e37f5f: mov r14d, r10d
    r14 = t175;

    // 0x140e37f62: sub r10d, ecx
    r10 = t176;

    // 0x140e37f65: sub r10d, edx
    r10 = t177;

    // 0x140e37f68: mov esi, r10d
    rsi = t177;

    // 0x140e37f6b: shl r10, 0x1a
    r10 = t178;

    // 0x140e37f6f: or r8, r10
    r8 = t179;

    // 0x140e37f72: and r14d, r13d
    r14 = t180;

    // 0x140e37f75: and esi, r13d
    rsi = t181;

    // 0x140e37f78: mov r13, r9
    r13 = v7279;

    // 0x140e37f7b: shr r13, 0x34
    r13 = t182;

    // 0x140e37f7f: mov r10, r9
    r10 = v7279;

    // 0x140e37f82: shr r10, 0x33
    r10 = t183;

    // 0x140e37f86: and r10d, 0x7c8
    r10 = t184;

    // 0x140e37f95: sete al
    rax = t185;

    // 0x140e37f98: and eax, r12d
    rax = t186;

    // 0x140e37fa0: setb dil
    rdi = t187;

    // 0x140e37fa4: or edi, eax
    rdi = t188;

    // 0x140e37fa8: or ecx, edx
    rcx = t189;

    // 0x140e37faa: sete al
    rax = t190;

    // 0x140e37fad: and eax, edx
    rax = t191;

    // 0x140e37fb4: seta cl
    rcx = t192;

    // 0x140e37fb7: or ecx, eax
    rcx = t193;

    // 0x140e37fb9: or ecx, r10d
    rcx = t194;

    // 0x140e37fbc: add edi, r13d
    rdi = t195;

    // 0x140e37fbf: sub edi, ecx
    rdi = t196;

    // 0x140e37fc1: add edi, 0x3e4
    rdi = t197;

    // 0x140e37fc7: shl rdi, 0x34
    rdi = t198;

    // 0x140e37fd5: and r8, rax
    r8 = t199;

    // 0x140e37fd8: or r8, rdi
    r8 = t200;

    // 0x140e37fdb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5546;

    // 0x140e37fe9: mov r13, qword ptr [rbp - 0x10]
    r13 = v5931;

    // 0x140e37fed: or r13, r15
    r13 = t201;

    // 0x140e37ff0: or r13, qword ptr [rbp - 0x20]
    r13 = v7663;

    // 0x140e37ff8: mov dil, byte ptr [rbp - 0x70]
    rdi = t202;

    // 0x140e37ffc: mov eax, edi
    rax = t203;

    // 0x140e38001: or al, bl
    rax = t204;

    // 0x140e3800f: setne al
    rax = t205;

    // 0x140e38012: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6039;

    // 0x140e38020: or al, bl
    rax = t205;

    // 0x140e38027: or rdx, r13
    rdx = v7670;

    // 0x140e3802a: mov rax, qword ptr [rbp - 0xa8]
    rax = v4938;

    // 0x140e38031: sub rax, r8
    rax = t206;

    // 0x140e38034: imul rax, rdx
    rax = t207;

    // 0x140e38038: add rax, r8
    rax = t208;

    // 0x140e38042: mov r13, qword ptr [rbp - 0x30]
    r13 = v4951;

    // 0x140e38046: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5118;

    // 0x140e38056: or dil, bl
    rdi = t202;

    // 0x140e38060: setne al
    rax = t209;

    // 0x140e38063: or al, bl
    rax = t209;

    // 0x140e38065: and al, dil
    rax = t210;

    // 0x140e3806b: or rax, r15
    rax = v7258;

    // 0x140e3806e: mov rdi, r13
    rdi = v7791;

    // 0x140e38071: imul rdi, rax
    rdi = t211;

    // 0x140e38075: mov r10, rax
    r10 = v7833;

    // 0x140e3807f: add rdi, rsi
    rdi = t212;

    // 0x140e38086: sub r8, r9
    r8 = t213;

    // 0x140e38089: imul r8, qword ptr [rbp - 0x40]
    r8 = v7878;

    // 0x140e3808e: mov r13, qword ptr [rbp - 0x108]
    r13 = v5112;

    // 0x140e38095: sub r13, r9
    r13 = t214;

    // 0x140e38098: sub r13, r8
    r13 = t215;

    // 0x140e3809b: imul r13, qword ptr [rbp - 0x38]
    r13 = v7900;

    // 0x140e380a0: add r13, r8
    r13 = t216;

    // 0x140e380a3: add r9, r13
    r9 = t217;

    // 0x140e380a6: neg r13
    r13 = t218;

    // 0x140e380a9: imul r13, r15
    r13 = t219;

    // 0x140e380ad: add r13, r9
    r13 = t220;

    // 0x140e380b0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5135;

    // 0x140e380b4: mov r14, rdi
    r14 = v7948;

    // 0x140e380d6: mov r9, rdi
    r9 = v7948;

    // 0x140e380e2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4964;

    // 0x140e380e9: sub rdi, r9
    rdi = t221;

    // 0x140e380ec: imul rdi, r10
    rdi = t222;

    // 0x140e380f0: add rdi, r9
    rdi = t223;

    // 0x140e38156: mov rax, qword ptr [rbp - 0xf0]
    rax = v6658;

    // 0x140e3815d: lea rax, [r8 + rax - 0x216af]
    rax = t224;

    // 0x140e38169: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x140e38179: mov rax, qword ptr [rbp - 0xa8]
    rax = v7768;

    // 0x140e38185: mov rax, qword ptr [rbp - 0x30]
    rax = v7859;

    // 0x140e381b4: or rsi, r9
    rsi = v8267;

    // 0x140e381b7: mov r8, qword ptr [rbp - 0x138]
    r8 = v4977;

    // 0x140e381be: sub r8, rsi
    r8 = t225;

    // 0x140e381c1: imul r8, rdx
    r8 = t226;

    // 0x140e381c5: add r8, rsi
    r8 = t227;

    // 0x140e381e1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3458;

    // 0x140e381eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5570;

    // 0x140e381ef: or rcx, rbx
    rcx = v8348;

    // 0x140e38200: mov r10, r9
    r10 = v8340;

    // 0x140e38207: sub rdx, rcx
    rdx = v8357;

    // 0x140e3820a: mov r8, rdx
    r8 = v8367;

    // 0x140e38210: mov r14, qword ptr [rbp - 0x140]
    r14 = v4990;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    r9 = t228;

    // 0x140e3821e: add r9, r8
    r9 = t229;

    // 0x140e3822b: add rcx, rsi
    rcx = v8331;

    // 0x140e3822e: mov r13, qword ptr [rbp - 0x38]
    r13 = v7192;

    // 0x140e38232: imul r9, r13
    r9 = v8392;

    // 0x140e38236: sub r8, r9
    r8 = t230;

    // 0x140e38239: sub rdx, r9
    rdx = t231;

    // 0x140e3823c: add rcx, r9
    rcx = t232;

    // 0x140e3823f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6476;

    // 0x140e38243: imul r8, rdi
    r8 = v8430;

    // 0x140e38247: sub rdx, r8
    rdx = t233;

    // 0x140e3824a: add rcx, r8
    rcx = t234;

    // 0x140e38257: add r8, rcx
    r8 = t235;

    // 0x140e3825a: mov r15, qword ptr [rbp - 0x28]
    r15 = v6505;

    // 0x140e3825e: imul rdx, r15
    rdx = t236;

    // 0x140e3826c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3477;

    // 0x140e38273: mov r10, r11
    r10 = v8494;

    // 0x140e38276: xor r10, r9
    r10 = v8492;

    // 0x140e3827d: mov rcx, r10
    rcx = v8505;

    // 0x140e38284: mov rsi, r10
    rsi = v8505;

    // 0x140e3828b: shr rsi, cl
    rsi = v8520;

    // 0x140e3828e: add r8, rdx
    r8 = t237;

    // 0x140e382aa: mov r9, r11
    r9 = v8494;

    // 0x140e382ad: xor r9, rdx
    r9 = v8564;

    // 0x140e382b4: mov rcx, r9
    rcx = v8575;

    // 0x140e382bb: mov r8, r9
    r8 = v8575;

    // 0x140e382c2: shr r8, cl
    r8 = v8590;

    // 0x140e382ea: sub rsi, r14
    rsi = t238;

    // 0x140e382f7: add rdx, rsi
    rdx = t239;

    // 0x140e382fa: mov r10, qword ptr [rbp - 0x58]
    r10 = v5209;

    // 0x140e382fe: imul rdx, r10
    rdx = t240;

    // 0x140e3830c: imul rcx, r14
    rcx = t241;

    // 0x140e38310: sub rcx, rdx
    rcx = t242;

    // 0x140e38313: mov rax, qword ptr [rbp - 0x40]
    rax = v7116;

    // 0x140e38317: imul rcx, rax
    rcx = v8667;

    // 0x140e3831b: lea rsi, [rdx + r14]
    rsi = t243;

    // 0x140e3831f: add rdx, rcx
    rdx = t244;

    // 0x140e38322: neg rdx
    rdx = t245;

    // 0x140e38325: mov r8, rdx
    r8 = v8691;

    // 0x140e38328: sub r8, r14
    r8 = t246;

    // 0x140e3832b: add r8, qword ptr [rbp - 0x148]
    r8 = t247;

    // 0x140e3833c: imul r9, r14
    r9 = t248;

    // 0x140e38340: add rcx, rsi
    rcx = t249;

    // 0x140e38343: imul r8, r13
    r8 = v8709;

    // 0x140e38347: sub rdx, r8
    rdx = t250;

    // 0x140e3834a: add rcx, r8
    rcx = t251;

    // 0x140e3834d: add r9, rdx
    r9 = t252;

    // 0x140e38350: imul rdx, rdi
    rdx = v8735;

    // 0x140e38354: mov r14, rdi
    r14 = v8454;

    // 0x140e38357: sub r9, rdx
    r9 = t253;

    // 0x140e3835a: add rcx, rdx
    rcx = t254;

    // 0x140e3835d: imul r9, r15
    r9 = t255;

    // 0x140e38361: add rcx, r9
    rcx = t256;

    // 0x140e3836c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5003;

    // 0x140e38373: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5095;

    // 0x140e3837a: sub rcx, rdx
    rcx = t257;

    // 0x140e3837d: imul rcx, qword ptr [rbp - 0x98]
    rcx = t258;

    // 0x140e38385: add rcx, rdx
    rcx = t259;

    // 0x140e3839a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x140e383aa: mov r8, qword ptr [rbp - 0x160]
    r8 = v5016;

    // 0x140e383b1: mov rsi, r8
    rsi = v8865;

    // 0x140e383b4: and rsi, 0xffffffffffffff00
    rsi = t260;

    // 0x140e383be: or rdx, rsi
    rdx = t261;

    // 0x140e383c1: sub r8, rdx
    r8 = t262;

    // 0x140e383c4: mov rsi, r10
    rsi = v8655;

    // 0x140e383c7: mov r11, r10
    r11 = v8655;

    // 0x140e383ca: imul rsi, r8
    rsi = t263;

    // 0x140e383ce: mov r10, qword ptr [rbp - 0x88]
    r10 = v5152;

    // 0x140e383d5: mov rdi, r10
    rdi = v8901;

    // 0x140e383d8: sub rdi, rdx
    rdi = t264;

    // 0x140e383db: sub rdi, rsi
    rdi = t265;

    // 0x140e383de: imul rdi, rax
    rdi = v8913;

    // 0x140e383e2: add rdx, rsi
    rdx = t266;

    // 0x140e383e5: sub r8, rsi
    r8 = t267;

    // 0x140e383e8: add rdx, rdi
    rdx = t268;

    // 0x140e383eb: sub r8, rdi
    r8 = t269;

    // 0x140e383ee: imul r8, qword ptr [rbp - 0x10]
    r8 = t270;

    // 0x140e383f3: add r8, rdx
    r8 = t271;

    // 0x140e383fe: mov r8, qword ptr [rbp - 0x168]
    r8 = v4679;

    // 0x140e38405: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4912;

    // 0x140e38421: mov rdi, r10
    rdi = v8901;

    // 0x140e38427: sub rdi, rsi
    rdi = v9002;

    // 0x140e3842a: mov r10, rdi
    r10 = v9010;

    // 0x140e3843a: add r8, rsi
    r8 = v8980;

    // 0x140e3843d: mov r10, qword ptr [rbp - 0x78]
    r10 = v6576;

    // 0x140e38441: sub r10, r8
    r10 = t272;

    // 0x140e38444: imul rdi, r13
    rdi = v9022;

    // 0x140e38448: sub r10, rdi
    r10 = t273;

    // 0x140e38455: add r8, r10
    r8 = t274;

    // 0x140e38458: add rsi, rdx
    rsi = v8984;

    // 0x140e3846b: imul r8, r15
    r8 = t275;

    // 0x140e3846f: add rdx, r8
    rdx = t276;

    // 0x140e3847a: mov rsi, r9
    rsi = v8982;

    // 0x140e38480: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5641;

    // 0x140e384a7: imul rdx, r13
    rdx = v9141;

    // 0x140e384c9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3238;

    // 0x140e384e0: add rdx, rcx
    rdx = v9216;

    // 0x140e384ed: mov r9, r11
    r9 = v8895;

    // 0x140e384f0: imul rcx, r11
    rcx = t277;

    // 0x140e38506: add rdx, rcx
    rdx = t278;

    // 0x140e38509: imul rdx, qword ptr [rbp - 0x60]
    rdx = v9253;

    // 0x140e3850e: sub rcx, rdx
    rcx = t279;

    // 0x140e3851b: add rsi, rcx
    rsi = t280;

    // 0x140e38522: sub rcx, rsi
    rcx = v9265;

    // 0x140e3852f: add rdi, rcx
    rdi = t281;

    // 0x140e38532: imul rdi, r13
    rdi = v9297;

    // 0x140e38536: sub rcx, rdi
    rcx = t282;

    // 0x140e38543: add r8, rcx
    r8 = t283;

    // 0x140e38546: imul r8, r14
    r8 = v9319;

    // 0x140e38554: imul r9, rax
    r9 = t284;

    // 0x140e38558: sub rcx, r8
    rcx = t285;

    // 0x140e3855b: add rcx, rax
    rcx = t286;

    // 0x140e3855e: imul rcx, r15
    rcx = t287;

    // 0x140e38562: add r9, r10
    r9 = t288;

    // 0x140e38565: add r9, rdx
    r9 = t289;

    // 0x140e38568: add r9, rsi
    r9 = v9365;

    // 0x140e3856b: add r9, rdi
    r9 = t290;

    // 0x140e3856e: add r9, r8
    r9 = t291;

    // 0x140e38571: add r9, rcx
    r9 = t292;

    // 0x140e3857e: add rcx, r9
    rcx = t293;

    // 0x140e38581: add rcx, qword ptr [rbp - 0x18]
    rcx = t294;

    // 0x140e3858c: pop rbp
    rbp = v2057;

    // 0x1403a2204: mov rsp, r12
    rsp = v8185;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7269;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8209;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8222;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8027;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7940;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8310;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8534;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8785;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8820;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8961;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a2214: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x1403998e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140232f97: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140232fa8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e370c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e370fc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xeb1d9b95ec9dd20;

    // 0x140e3710f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x30021c8c2d0dac7a;

    // 0x140e37123: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x30021c8c2d0dac79;

    // 0x140e3715f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2914;

    // 0x140e3717d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2944;

    // 0x140e371ab: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3004;

    // 0x140e371d9: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3064;

    // 0x140e37207: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3124;

    // 0x140e37235: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3184;

    // 0x140e37246: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x73c63e6dd748b5c1;

    // 0x140e37249: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e37259: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x73c63e6dd748b5c2;

    // 0x140e3726b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140e37272: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3238;

    // 0x140e372a3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3236;

    // 0x140e372c7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x140e37322: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3458;

    // 0x140e3739a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3477;

    // 0x140e373e7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3675;

    // 0x140e373f5: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3702;

    // 0x140e37403: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3719;

    // 0x140e3740e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x31;
    *(uint8_t*)0x7fff001fedc6 = 0x2;
    *(uint8_t*)0x7fff001fedc5 = 0x12;
    *(uint8_t*)0x7fff001fedc4 = 0x1a;
    *(uint8_t*)0x7fff001fedc3 = 0x84;
    *(uint8_t*)0x7fff001fedc2 = 0x3c;
    *(uint8_t*)0x7fff001fedc1 = 0x4f;
    *(uint64_t*)0x7fff001fedc0 = v3746;

    // 0x140e37415: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2822;

    // 0x140e37482: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e3748f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3899;

    // 0x140e37501: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4061;

    // 0x140e3750f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xc0;
    *(uint8_t*)0x7fff001fed96 = 0x1;
    *(uint8_t*)0x7fff001fed95 = 0x6b;
    *(uint8_t*)0x7fff001fed94 = 0x7d;
    *(uint8_t*)0x7fff001fed93 = 0x82;
    *(uint8_t*)0x7fff001fed92 = 0xe6;
    *(uint8_t*)0x7fff001fed91 = 0xf6;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x140e37575: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4182;

    // 0x140e375f9: cmp qword ptr [rbp - 0x30], r10
    *(bytes<0>*)<sym> = v4182;

    // 0x140e37601: cmp rax, r10
    *(bytes<0>*)<sym> = v4334;

    // 0x140e37610: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e37626: cmp r11, rbx
    *(bytes<0>*)<sym> = v4350;

    // 0x140e3763a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xb4;
    *(uint8_t*)0x7fff001fecde = 0x73;
    *(uint8_t*)0x7fff001fecdd = 0xee;
    *(uint8_t*)0x7fff001fecdc = 0x7a;
    *(uint8_t*)0x7fff001fecdb = 0xc7;
    *(uint8_t*)0x7fff001fecda = 0xc8;
    *(uint8_t*)0x7fff001fecd9 = 0xba;
    *(uint64_t*)0x7fff001fecd8 = v4506;

    // 0x140e376df: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x51;
    *(uint8_t*)0x7fff001fecce = 0x27;
    *(uint8_t*)0x7fff001feccd = 0x8c;
    *(uint8_t*)0x7fff001feccc = 0x1b;
    *(uint8_t*)0x7fff001feccb = 0xe7;
    *(uint8_t*)0x7fff001fecca = 0x62;
    *(uint8_t*)0x7fff001fecc9 = 0xb2;
    *(uint64_t*)0x7fff001fecc8 = v4679;

    // 0x140e377a6: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x85;
    *(uint8_t*)0x7fff001fed86 = 0xe8;
    *(uint8_t*)0x7fff001fed85 = 0x7;
    *(uint8_t*)0x7fff001fed84 = 0x16;
    *(uint8_t*)0x7fff001fed83 = 0xf;
    *(uint8_t*)0x7fff001fed82 = 0xbf;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v4912;

    // 0x140e377b1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v4925;

    // 0x140e377b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t386;
    *(uint8_t*)0x7fff001fed8e = t387;
    *(uint8_t*)0x7fff001fed8d = t388;
    *(uint8_t*)0x7fff001fed8c = t389;
    *(uint8_t*)0x7fff001fed8b = t390;
    *(uint8_t*)0x7fff001fed8a = t391;
    *(uint8_t*)0x7fff001fed89 = t392;
    *(uint64_t*)0x7fff001fed88 = v4938;

    // 0x140e377c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4951;

    // 0x140e377cc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v4964;

    // 0x140e377da: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t400;
    *(uint8_t*)0x7fff001fecfe = t401;
    *(uint8_t*)0x7fff001fecfd = t402;
    *(uint8_t*)0x7fff001fecfc = t403;
    *(uint8_t*)0x7fff001fecfb = t404;
    *(uint8_t*)0x7fff001fecfa = t405;
    *(uint8_t*)0x7fff001fecf9 = t406;
    *(uint64_t*)0x7fff001fecf8 = v4977;

    // 0x140e377e8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t407;
    *(uint8_t*)0x7fff001fecf6 = t408;
    *(uint8_t*)0x7fff001fecf5 = t409;
    *(uint8_t*)0x7fff001fecf4 = t410;
    *(uint8_t*)0x7fff001fecf3 = t411;
    *(uint8_t*)0x7fff001fecf2 = t412;
    *(uint8_t*)0x7fff001fecf1 = t413;
    *(uint64_t*)0x7fff001fecf0 = v4990;

    // 0x140e377f6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t414;
    *(uint8_t*)0x7fff001fed76 = t415;
    *(uint8_t*)0x7fff001fed75 = t416;
    *(uint8_t*)0x7fff001fed74 = t417;
    *(uint8_t*)0x7fff001fed73 = t418;
    *(uint8_t*)0x7fff001fed72 = t419;
    *(uint8_t*)0x7fff001fed71 = t420;
    *(uint64_t*)0x7fff001fed70 = v5003;

    // 0x140e37804: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t421;
    *(uint8_t*)0x7fff001fecd6 = t422;
    *(uint8_t*)0x7fff001fecd5 = t423;
    *(uint8_t*)0x7fff001fecd4 = t424;
    *(uint8_t*)0x7fff001fecd3 = t425;
    *(uint8_t*)0x7fff001fecd2 = t426;
    *(uint8_t*)0x7fff001fecd1 = t427;
    *(uint64_t*)0x7fff001fecd0 = v5016;

    // 0x140e3781d: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fed57 = 0xb0;
    *(uint8_t*)0x7fff001fed56 = 0xfe;
    *(uint8_t*)0x7fff001fed55 = 0xd;
    *(uint8_t*)0x7fff001fed54 = 0xda;
    *(uint8_t*)0x7fff001fed53 = 0x7c;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0xac;
    *(uint64_t*)0x7fff001fed50 = v5033;

    // 0x140e37835: cmp r9, rax
    *(bytes<0>*)<sym> = t428;

    // 0x140e3784a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xb0;
    *(uint8_t*)0x7fff001fecee = 0xfe;
    *(uint8_t*)0x7fff001feced = 0xd;
    *(uint8_t*)0x7fff001fecec = 0xda;
    *(uint8_t*)0x7fff001feceb = 0x7c;
    *(uint8_t*)0x7fff001fecea = 0x43;
    *(uint8_t*)0x7fff001fece9 = 0xac;
    *(uint64_t*)0x7fff001fece8 = v5078;

    // 0x140e37863: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xb0;
    *(uint8_t*)0x7fff001fece6 = 0xfe;
    *(uint8_t*)0x7fff001fece5 = 0xd;
    *(uint8_t*)0x7fff001fece4 = 0xda;
    *(uint8_t*)0x7fff001fece3 = 0x7c;
    *(uint8_t*)0x7fff001fece2 = 0x43;
    *(uint8_t*)0x7fff001fece1 = 0xac;
    *(uint64_t*)0x7fff001fece0 = v5095;

    // 0x140e37891: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xb0;
    *(uint8_t*)0x7fff001fed0e = 0xfe;
    *(uint8_t*)0x7fff001fed0d = 0xd;
    *(uint8_t*)0x7fff001fed0c = 0xda;
    *(uint8_t*)0x7fff001fed0b = 0x7c;
    *(uint8_t*)0x7fff001fed0a = 0x43;
    *(uint8_t*)0x7fff001fed09 = 0xac;
    *(uint64_t*)0x7fff001fed08 = v5118;

    // 0x140e378a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x140e378bf: and eax, esi
    *(bytes<0>*)<sym> = t429;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t430;

    // 0x140e378f0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v5209;

    // 0x140e3793a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x80;
    *(uint8_t*)0x7fff001fed16 = 0xaa;
    *(uint8_t*)0x7fff001fed15 = 0xa3;
    *(uint8_t*)0x7fff001fed14 = 0xdd;
    *(uint8_t*)0x7fff001fed13 = 0x61;
    *(uint8_t*)0x7fff001fed12 = 0xa0;
    *(uint8_t*)0x7fff001fed11 = 0x2f;
    *(uint64_t*)0x7fff001fed10 = v5300;

    // 0x140e3797d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x83;
    *(uint8_t*)0x7fff001fedce = 0xf7;
    *(uint8_t*)0x7fff001fedcd = 0x41;
    *(uint8_t*)0x7fff001fedcc = 0xb;
    *(uint8_t*)0x7fff001fedcb = 0xf0;
    *(uint8_t*)0x7fff001fedca = 0xdb;
    *(uint8_t*)0x7fff001fedc9 = 0xb;
    *(uint64_t*)0x7fff001fedc8 = v5380;

    // 0x140e379a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5423;

    // 0x140e379cb: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xb0;
    *(uint8_t*)0x7fff001fedae = 0xfe;
    *(uint8_t*)0x7fff001fedad = 0xd;
    *(uint8_t*)0x7fff001fedac = 0xda;
    *(uint8_t*)0x7fff001fedab = 0x7c;
    *(uint8_t*)0x7fff001fedaa = 0x43;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v5152;

    // 0x140e37a06: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x1b;
    *(uint8_t*)0x7fff001fed1e = 0x6c;
    *(uint8_t*)0x7fff001fed1d = 0xbb;
    *(uint8_t*)0x7fff001fed1c = 0x25;
    *(uint8_t*)0x7fff001fed1b = 0xd6;
    *(uint8_t*)0x7fff001fed1a = 0xca;
    *(uint8_t*)0x7fff001fed19 = 0x56;
    *(uint64_t*)0x7fff001fed18 = v5546;

    // 0x140e37a1e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5570;

    // 0x140e37a51: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xe3;
    *(uint8_t*)0x7fff001feda6 = 0xf9;
    *(uint8_t*)0x7fff001feda5 = 0xc8;
    *(uint8_t*)0x7fff001feda4 = 0x12;
    *(uint8_t*)0x7fff001feda3 = 0xd6;
    *(uint8_t*)0x7fff001feda2 = 0x62;
    *(uint8_t*)0x7fff001feda1 = 0x69;
    *(uint64_t*)0x7fff001feda0 = v5641;

    // 0x140e37ae0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x76;
    *(uint8_t*)0x7fff001fed26 = 0x34;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0x28;
    *(uint8_t*)0x7fff001fed23 = 0xd4;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0xc6;
    *(uint64_t*)0x7fff001fed20 = v5810;

    // 0x140e37b23: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x2d;
    *(uint8_t*)0x7fff001fed36 = 0x9e;
    *(uint8_t*)0x7fff001fed35 = 0x8f;
    *(uint8_t*)0x7fff001fed34 = 0xc;
    *(uint8_t*)0x7fff001fed33 = 0xe4;
    *(uint8_t*)0x7fff001fed32 = 0xa;
    *(uint8_t*)0x7fff001fed31 = 0x12;
    *(uint64_t*)0x7fff001fed30 = v5890;

    // 0x140e37b46: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5931;

    // 0x140e37b69: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xb0;
    *(uint8_t*)0x7fff001fed2e = 0xfe;
    *(uint8_t*)0x7fff001fed2d = 0xd;
    *(uint8_t*)0x7fff001fed2c = 0xda;
    *(uint8_t*)0x7fff001fed2b = 0x7c;
    *(uint8_t*)0x7fff001fed2a = 0x43;
    *(uint8_t*)0x7fff001fed29 = 0xac;
    *(uint64_t*)0x7fff001fed28 = v5112;

    // 0x140e37b9f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x59;
    *(uint8_t*)0x7fff001fed3e = 0xb1;
    *(uint8_t*)0x7fff001fed3d = 0xcf;
    *(uint8_t*)0x7fff001fed3c = 0x9a;
    *(uint8_t*)0x7fff001fed3b = 0x5d;
    *(uint8_t*)0x7fff001fed3a = 0xd0;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v6039;

    // 0x140e37bb6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6063;

    // 0x140e37be9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xf9;
    *(uint8_t*)0x7fff001fedb6 = 0x29;
    *(uint8_t*)0x7fff001fedb5 = 0x21;
    *(uint8_t*)0x7fff001fedb4 = 0x39;
    *(uint8_t*)0x7fff001fedb3 = 0x19;
    *(uint8_t*)0x7fff001fedb2 = 0x24;
    *(uint8_t*)0x7fff001fedb1 = 0x7;
    *(uint64_t*)0x7fff001fedb0 = v6134;

    // 0x140e37d0f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6476;

    // 0x140e37d22: and ecx, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x140e37d28: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t439;
    *(uint8_t*)0x7fff001fee0e = t440;
    *(uint8_t*)0x7fff001fee0d = t441;
    *(uint8_t*)0x7fff001fee0c = t442;
    *(uint8_t*)0x7fff001fee0b = t443;
    *(uint8_t*)0x7fff001fee0a = t444;
    *(uint8_t*)0x7fff001fee09 = t445;
    *(uint64_t*)0x7fff001fee08 = v6505;

    // 0x140e37d5b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t446;
    *(uint8_t*)0x7fff001fedbe = t447;
    *(uint8_t*)0x7fff001fedbd = t448;
    *(uint8_t*)0x7fff001fedbc = t449;
    *(uint8_t*)0x7fff001fedbb = t450;
    *(uint8_t*)0x7fff001fedba = t451;
    *(uint8_t*)0x7fff001fedb9 = t452;
    *(uint64_t*)0x7fff001fedb8 = v6576;

    // 0x140e37d8c: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v6658;

    // 0x140e37d98: mov ecx, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x140e37d9b: and ecx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140e37d9d: add ecx, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    *(bytes<0>*)<sym> = t463;

    // 0x140e37da8: and r8d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x140e37dab: neg ecx
    *(bytes<0>*)<sym> = t465;

    // 0x140e37dad: lea edx, [r11 + rcx]
    *(bytes<0>*)<sym> = t466;

    // 0x140e37db1: add edx, 0x457c7
    *(bytes<0>*)<sym> = t467;

    // 0x140e37db7: and edx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x140e37dc7: and ecx, 0x3481c0
    *(bytes<0>*)<sym> = t469;

    // 0x140e37dcf: cmp r8d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x140e37dd7: cmp edx, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x140e37dec: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4614;

    // 0x140e37df0: add edi, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x140e37df8: lea r9d, [rdi + r10]
    *(bytes<0>*)<sym> = t473;

    // 0x140e37dff: and r8d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x140e37e02: sub r9d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x140e37e05: sub r9d, esi
    *(bytes<0>*)<sym> = t476;

    // 0x140e37e08: and eax, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x140e37e12: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t478;
    *(uint8_t*)0x7fff001fed4e = t479;
    *(uint8_t*)0x7fff001fed4d = t480;
    *(uint8_t*)0x7fff001fed4c = t481;
    *(uint8_t*)0x7fff001fed4b = t482;
    *(uint8_t*)0x7fff001fed4a = t483;
    *(uint8_t*)0x7fff001fed49 = t484;
    *(uint64_t*)0x7fff001fed48 = v4633;

    // 0x140e37e24: and r11d, 0x22c24
    *(bytes<0>*)<sym> = t485;

    // 0x140e37e2e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x140e37e38: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t487;

    // 0x140e37e42: and r14d, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x140e37e45: or r14d, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x140e37e48: or ecx, esi
    *(bytes<0>*)<sym> = t490;

    // 0x140e37e4a: neg ecx
    *(bytes<0>*)<sym> = t491;

    // 0x140e37e4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t492;

    // 0x140e37e58: and edi, esi
    *(bytes<0>*)<sym> = t493;

    // 0x140e37e5c: cmp eax, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x140e37e62: or ecx, edi
    *(bytes<0>*)<sym> = t495;

    // 0x140e37e64: or ecx, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x140e37e67: add r14d, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x140e37e6a: sub r14d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x140e37e7a: add r14d, 0x11612
    *(bytes<0>*)<sym> = t499;

    // 0x140e37ea8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7116;

    // 0x140e37ed1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7192;

    // 0x140e37f0a: mov eax, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x140e37f0d: and eax, edx
    *(bytes<0>*)<sym> = t501;

    // 0x140e37f0f: add eax, eax
    *(bytes<0>*)<sym> = t502;

    // 0x140e37f11: lea esi, [r9 + rdx]
    *(bytes<0>*)<sym> = t503;

    // 0x140e37f1b: and esi, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x140e37f1e: neg eax
    *(bytes<0>*)<sym> = t505;

    // 0x140e37f20: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t506;

    // 0x140e37f24: add r8d, 0x82a8c
    *(bytes<0>*)<sym> = t507;

    // 0x140e37f2b: and r8d, r13d
    *(bytes<0>*)<sym> = t508;

    // 0x140e37f3c: and ecx, 0x8860ba
    *(bytes<0>*)<sym> = t509;

    // 0x140e37f45: cmp esi, edx
    *(bytes<0>*)<sym> = t510;

    // 0x140e37f4d: cmp r8d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x140e37f53: add edi, r12d
    *(bytes<0>*)<sym> = t512;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    *(bytes<0>*)<sym> = t513;

    // 0x140e37f62: sub r10d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x140e37f65: sub r10d, edx
    *(bytes<0>*)<sym> = t515;

    // 0x140e37f72: and r14d, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x140e37f75: and esi, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x140e37f86: and r10d, 0x7c8
    *(bytes<0>*)<sym> = t518;

    // 0x140e37f8f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t519;

    // 0x140e37f98: and eax, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x140e37f9d: cmp r14d, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x140e37fa4: or edi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140e37fa8: or ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x140e37fad: and eax, edx
    *(bytes<0>*)<sym> = t524;

    // 0x140e37fb1: cmp esi, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x140e37fb7: or ecx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140e37fb9: or ecx, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x140e37fbc: add edi, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x140e37fbf: sub edi, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x140e37fc1: add edi, 0x3e4
    *(bytes<0>*)<sym> = t530;

    // 0x140e37ff4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v7670;

    // 0x140e37ffc: mov eax, edi
    *(bytes<0>*)<sym> = t538;

    // 0x140e3803b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t539;
    *(uint8_t*)0x7fff001fed8e = t540;
    *(uint8_t*)0x7fff001fed8d = t541;
    *(uint8_t*)0x7fff001fed8c = t542;
    *(uint8_t*)0x7fff001fed8b = t543;
    *(uint8_t*)0x7fff001fed8a = t544;
    *(uint8_t*)0x7fff001fed89 = t545;
    *(uint64_t*)0x7fff001fed88 = v7768;

    // 0x140e38078: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t546;
    *(uint8_t*)0x7fff001fed9e = t547;
    *(uint8_t*)0x7fff001fed9d = t548;
    *(uint8_t*)0x7fff001fed9c = t549;
    *(uint8_t*)0x7fff001fed9b = t550;
    *(uint8_t*)0x7fff001fed9a = t551;
    *(uint8_t*)0x7fff001fed99 = t552;
    *(uint64_t*)0x7fff001fed98 = v7833;

    // 0x140e38082: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t553;
    *(uint8_t*)0x7fff001fee06 = t554;
    *(uint8_t*)0x7fff001fee05 = t555;
    *(uint8_t*)0x7fff001fee04 = t556;
    *(uint8_t*)0x7fff001fee03 = t557;
    *(uint8_t*)0x7fff001fee02 = t558;
    *(uint8_t*)0x7fff001fee01 = t559;
    *(uint64_t*)0x7fff001fee00 = v7859;

    // 0x140e38115: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140e3812d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfc400000;

    // 0x140e3813a: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3c00000;

    // 0x140e38149: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x400000;

    // 0x140e38165: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t560;
    *(uint8_t*)0x7fff001fee1e = t561;
    *(uint8_t*)0x7fff001fee1d = t562;
    *(uint8_t*)0x7fff001fee1c = t563;
    *(uint8_t*)0x7fff001fee1b = t564;
    *(uint8_t*)0x7fff001fee1a = t565;
    *(uint8_t*)0x7fff001fee19 = t566;
    *(uint64_t*)0x7fff001fee18 = v8172;

    // 0x140e38170: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t560;
    *(uint8_t*)0x7fff001fee46 = t561;
    *(uint8_t*)0x7fff001fee45 = t562;
    *(uint8_t*)0x7fff001fee44 = t563;
    *(uint8_t*)0x7fff001fee43 = t564;
    *(uint8_t*)0x7fff001fee42 = t565;
    *(uint8_t*)0x7fff001fee41 = t566;
    *(uint64_t*)0x7fff001fee40 = v8172;

    // 0x140e38174: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v7269;

    // 0x140e38180: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t574;
    *(uint8_t*)0x7fff001fee76 = t575;
    *(uint8_t*)0x7fff001fee75 = t576;
    *(uint8_t*)0x7fff001fee74 = t577;
    *(uint8_t*)0x7fff001fee73 = t578;
    *(uint8_t*)0x7fff001fee72 = t579;
    *(uint8_t*)0x7fff001fee71 = t580;
    *(uint64_t*)0x7fff001fee70 = v8209;

    // 0x140e38189: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t581;
    *(uint8_t*)0x7fff001fee8e = t582;
    *(uint8_t*)0x7fff001fee8d = t583;
    *(uint8_t*)0x7fff001fee8c = t584;
    *(uint8_t*)0x7fff001fee8b = t585;
    *(uint8_t*)0x7fff001fee8a = t586;
    *(uint8_t*)0x7fff001fee89 = t587;
    *(uint64_t*)0x7fff001fee88 = v8222;

    // 0x140e3818e: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t588;
    *(uint8_t*)0x7fff001fee96 = t589;
    *(uint8_t*)0x7fff001fee95 = t590;
    *(uint8_t*)0x7fff001fee94 = t591;
    *(uint8_t*)0x7fff001fee93 = t592;
    *(uint8_t*)0x7fff001fee92 = t593;
    *(uint8_t*)0x7fff001fee91 = t594;
    *(uint64_t*)0x7fff001fee90 = v8027;

    // 0x140e38193: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t595;
    *(uint8_t*)0x7fff001feece = t596;
    *(uint8_t*)0x7fff001feecd = t597;
    *(uint8_t*)0x7fff001feecc = t598;
    *(uint8_t*)0x7fff001feecb = t599;
    *(uint8_t*)0x7fff001feeca = t600;
    *(uint8_t*)0x7fff001feec9 = t601;
    *(uint64_t*)0x7fff001feec8 = v7940;

    // 0x140e381c8: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t602;
    *(uint8_t*)0x7fff001fef2e = t603;
    *(uint8_t*)0x7fff001fef2d = t604;
    *(uint8_t*)0x7fff001fef2c = t605;
    *(uint8_t*)0x7fff001fef2b = t606;
    *(uint8_t*)0x7fff001fef2a = t607;
    *(uint8_t*)0x7fff001fef29 = t608;
    *(uint64_t*)0x7fff001fef28 = v8310;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    *(bytes<0>*)<sym> = t609;

    // 0x140e38291: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t610;
    *(uint8_t*)0x7fff001fef36 = t611;
    *(uint8_t*)0x7fff001fef35 = t612;
    *(uint8_t*)0x7fff001fef34 = t613;
    *(uint8_t*)0x7fff001fef33 = t614;
    *(uint8_t*)0x7fff001fef32 = t615;
    *(uint8_t*)0x7fff001fef31 = t616;
    *(uint64_t*)0x7fff001fef30 = v8534;

    // 0x140e38364: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t617;
    *(uint8_t*)0x7fff001fef96 = t618;
    *(uint8_t*)0x7fff001fef95 = t619;
    *(uint8_t*)0x7fff001fef94 = t620;
    *(uint8_t*)0x7fff001fef93 = t621;
    *(uint8_t*)0x7fff001fef92 = t622;
    *(uint8_t*)0x7fff001fef91 = t623;
    *(uint64_t*)0x7fff001fef90 = v8785;

    // 0x140e38388: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t624;
    *(uint8_t*)0x7fff001fef9e = t625;
    *(uint8_t*)0x7fff001fef9d = t626;
    *(uint8_t*)0x7fff001fef9c = t627;
    *(uint8_t*)0x7fff001fef9b = t628;
    *(uint8_t*)0x7fff001fef9a = t629;
    *(uint8_t*)0x7fff001fef99 = t630;
    *(uint64_t*)0x7fff001fef98 = v8820;

    // 0x140e383f6: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t631;
    *(uint8_t*)0x7fff001fefb6 = t632;
    *(uint8_t*)0x7fff001fefb5 = t633;
    *(uint8_t*)0x7fff001fefb4 = t634;
    *(uint8_t*)0x7fff001fefb3 = t635;
    *(uint8_t*)0x7fff001fefb2 = t636;
    *(uint8_t*)0x7fff001fefb1 = t637;
    *(uint64_t*)0x7fff001fefb0 = v8961;

    // 0x140e38472: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v9100;

    // 0x140e384ae: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x50;
    *(uint8_t*)0x7fff001fefe6 = 0xfa;
    *(uint8_t*)0x7fff001fefe5 = 0xe;
    *(uint8_t*)0x7fff001fefe4 = 0x25;
    *(uint8_t*)0x7fff001fefe3 = 0x7c;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0x53;
    *(uint64_t*)0x7fff001fefe0 = v9171;

    // 0x140e384f4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x70;
    *(uint64_t*)0x7fff001fefe8 = v9224;

    // 0x1403a2207: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1403a220c;

    // 0x1403a2214: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2218;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t658;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t658;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t683;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t683;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t684;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t684;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t685;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t685;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t686;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t686;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t687;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t687;
```
