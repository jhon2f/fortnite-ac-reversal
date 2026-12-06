# Devirtualized pseudocode — chain driver_1403ed798

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ed798` |
| seed | `0xd40e9f71b88ddb18` |
| insns_emulated | `4000` |
| expected_insns | `2143` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad437f52cea46716` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2037 |
| raw mem_writes | 5351 |
| stmts after lifting | 3952 |
| constant-only writes before fold | 2258 |
| constant-only writes after fold  | 2258 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 1588 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xaecb2b2da0a5bb45
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xad437f52cea46718
```

## CSE common sub-expressions

```
    t1 = (v5441 & v5439)
    t2 = (v5443 + v5443)
    t3 = (v5437 + v5439)
    t4 = (v5458 - v5450)
    t5 = (v5460 & v5470)
    t6 = (v5462 & v5470)
    t7 = (v5486 >> 0x28)
    t8 = (v5495 >> 0x27)
    t9 = zext<?>(v5504)
   t10 = concat(0x0, (((~(v5521) & ~(v5525)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5529)
   t12 = zext<?>(v5545)
   t13 = zext<?>(v5554)
   t14 = zext<?>(v5563)
   t15 = (v5564 << 0x28)
   t16 = (v5572 | v5479)
   t17 = (v5647 - v5579)
   t18 = (v5661 - v5579)
   t19 = (v5579 + v5657)
   t20 = (v5668 - v5657)
   t21 = (v5649 - v5657)
   t22 = (v5676 + v5702)
   t23 = (v5692 - v5702)
   t24 = (v5839 + v5706)
   t25 = (v5875 - v5868)
   t26 = (v5885 + v5868)
   t27 = zext<?>(v5930)
   t28 = zext<?>(v5933)
   t29 = zext<?>(v5943)
   t30 = zext<?>(v5946)
   t31 = zext<?>(v5954)
   t32 = zext<?>(v5963)
   t33 = zext<?>(v5972)
   t34 = zext<?>(v5980)
   t35 = zext<?>(v5989)
   t36 = zext<?>(v5992)
   t37 = zext<?>(v6003)
   t38 = (v6011 >> 0x1d)
   t39 = zext<?>(v6020)
   t40 = zext<?>(v6023)
   t41 = (v6038 >> 0x1c)
   t42 = zext<?>(v6047)
   t43 = concat(0x0, (((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v6138)
   t45 = zext<?>(v6149)
   t46 = zext<?>(v6158)
   t47 = (v6159 << 0x1d)
   t48 = (v6004 | v6169)
   t49 = zext<?>(v6185)
   t50 = zext<?>(v6193)
   t51 = (v6201 >> 0x3a)
   t52 = (v5437 >> 0x39)
   t53 = concat(extract<63:8>(v6210), (extract<7:0>(v6210) & 0x3))
   t54 = zext<?>(v6224)
   t55 = zext<?>(v6232)
   t56 = concat(0x1fffff, ((v6246 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, ((((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)))
   t58 = concat(extract<63:8>(v6186), (((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0))
   t59 = concat(extract<63:8>(v6186), ((((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0) | ((((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0))))
   t60 = concat(extract<63:8>(v6186), (((((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0) | ((((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6210) & 0x3)))
   t61 = concat(extract<63:8>(v6203), (extract<7:0>(v6203) + zext<?>(v6284)))
   t62 = (v6346 & v6176)
   t63 = concat(extract<63:8>(v6203), ((extract<7:0>(v6203) + zext<?>(v6284)) - (((((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0) | ((((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6210) & 0x3))))
   t64 = concat(extract<63:8>(v6203), (((extract<7:0>(v6203) + zext<?>(v6284)) - (((((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0) | ((((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6210) & 0x3))) + 0x1))
   t65 = zext<?>(v6371)
   t66 = (v6372 << 0x3a)
   t67 = (v6348 | v6374)
   t68 = (v6072 - v6381)
   t69 = (v6398 + v6381)
   t70 = (v6578 + v6580)
   t71 = (v6582 + v6549)
   t72 = (v6549 - v6598)
   t73 = (v6776 + v6784)
   t74 = (v6759 + v6784)
   t75 = (v6806 - v6802)
   t76 = (v6822 + v6814)
   t77 = (v6784 + v6832)
   t78 = (v6842 * v6580)
   t79 = (v6580 * v6766)
   t80 = (v6844 + v6834)
   t81 = (v6848 + v6834)
   t82 = (v6598 + v6543)
   t83 = (v6852 - v6802)
   t84 = (v6860 - v6802)
   t85 = (v6868 + v6802)
   t86 = (v6914 - v6932)
   t87 = (v6922 + v6932)
   t88 = (v6952 + v6944)
   t89 = (v9210 ^ v9208)
   t90 = (v9212 * v9208)
   t91 = (v9223 >> 0x3c)
   t92 = (v9232 >> 0x20)
   t93 = (v9234 >> (zext<64>(extract<7:0>(v9225)) & 0x3f))
   t94 = (v9241 ^ v9219)
   t95 = (v9272 * v9208)
   t96 = (v9285 ^ v9283)
   t97 = (v9287 * v9283)
   t98 = (v9298 >> 0x3c)
   t99 = (v9307 >> 0x20)
  t100 = (v9309 >> (zext<64>(extract<7:0>(v9300)) & 0x3f))
  t101 = (v9316 ^ v9294)
  t102 = (v9323 * v9283)
  t103 = (v9330 ^ v9279)
  t104 = (v9343 ^ v9341)
  t105 = (v9345 * v9341)
  t106 = (v9356 >> 0x3c)
  t107 = (v9365 >> 0x20)
  t108 = (v9367 >> (zext<64>(extract<7:0>(v9358)) & 0x3f))
  t109 = (v9381 ^ v9334)
  t110 = (v9374 ^ v9352)
  t111 = (v9390 * v9341)
  t112 = (v9397 ^ v9279)
  t113 = (v9408 ^ v9401)
  t114 = (v9410 | v9383)
  t115 = concat(0x0, ((v9439 == 1) ? 0x1 : 0x0))
  t116 = (v9445 ^ v9443)
  t117 = (v9447 * v9443)
  t118 = (v9458 >> 0x3c)
  t119 = (v9467 >> 0x20)
  t120 = (v9469 >> (zext<64>(extract<7:0>(v9460)) & 0x3f))
  t121 = (v9476 ^ v9454)
  t122 = (v9619 * v9443)
  t123 = (v9626 ^ v9279)
  t124 = concat(0x0, ((v9645 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v9731)
  t126 = zext<?>(v9781)
  t127 = (v9419 * v9789)
  t128 = (v10014 - v9971)
  t129 = (v10024 + v9971)
  t130 = (v10240 - v10232)
  t131 = (v10250 + v10242)
  t132 = (v10494 - v10304)
  t133 = (v10725 - v10304)
  t134 = (v10743 + v10735)
  t135 = (v10755 ^ v10753)
  t136 = (v10757 * v10753)
  t137 = (v10768 >> 0x3c)
  t138 = (v10777 >> 0x20)
  t139 = (v10779 >> (zext<64>(extract<7:0>(v10770)) & 0x3f))
  t140 = (v10795 ^ v10793)
  t141 = (v10797 * v10793)
  t142 = (v10808 >> 0x3c)
  t143 = (v10817 >> 0x20)
  t144 = (v10819 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
  t145 = (v10786 ^ v10764)
  t146 = (v10833 * v10753)
  t147 = (v10826 ^ v10804)
  t148 = (v10844 * v10793)
  t149 = (v10851 ^ v10840)
  t150 = (v10862 ^ v10855)
  t151 = (v10873 ^ v10871)
  t152 = (v10875 * v10871)
  t153 = (v10886 >> 0x3c)
  t154 = (v10895 >> 0x20)
  t155 = (v10897 >> (zext<64>(extract<7:0>(v10888)) & 0x3f))
  t156 = (v10904 ^ v10882)
  t157 = (v10911 * v10871)
  t158 = (v10918 ^ v10840)
  t159 = (v10929 ^ v10922)
  t160 = (v10940 ^ v10938)
  t161 = (v10942 * v10938)
  t162 = (v10953 >> 0x3c)
  t163 = (v10962 >> 0x20)
  t164 = (v10964 >> (zext<64>(extract<7:0>(v10955)) & 0x3f))
  t165 = (v10931 | v10864)
  t166 = (v10971 ^ v10949)
  t167 = (v10985 * v10938)
  t168 = (v10992 ^ v10840)
  t169 = (v11003 ^ v10996)
  t170 = (v11039 - v11031)
  t171 = (v11005 | v10978)
  t172 = concat(0x0, ((v11071 == 1) ? 0x1 : 0x0))
  t173 = (v11099 ^ v11097)
  t174 = (v11101 * v11097)
  t175 = (v11112 >> 0x3c)
  t176 = (v11121 >> 0x20)
  t177 = (v11123 >> (zext<64>(extract<7:0>(v11114)) & 0x3f))
  t178 = (v11130 ^ v11108)
  t179 = (v11137 * v11097)
  t180 = (v11144 ^ v10840)
  t181 = (v11166 - v10304)
  t182 = (v11200 + v11192)
  t183 = (v11031 + v9485)
  t184 = zext<?>(v11251)
  t185 = zext<?>(v11254)
  t186 = zext<?>(v11262)
  t187 = zext<?>(v11271)
  t188 = zext<?>(v11276)
  t189 = zext<?>(v11284)
  t190 = zext<?>(v11293)
  t191 = zext<?>(v11296)
  t192 = zext<?>(v11305)
  t193 = (v11313 >> 0x17)
  t194 = (v11322 >> 0x16)
  t195 = zext<?>(v11331)
  t196 = concat(0x0, ((v11348 == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((~(v11365) & ~(v11369)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v11388)
  t199 = zext<?>(v11399)
  t200 = zext<?>(v11404)
  t201 = zext<?>(v11412)
  t202 = zext<?>(v11421)
  t203 = zext<?>(v11430)
  t204 = (v11422 << 0x17)
  t205 = (v11306 | v11438)
  t206 = (v11463 >> 0x2e)
  t207 = (v9206 >> 0x2d)
  t208 = zext<?>(v11479)
  t209 = concat(0x0, ((v11496 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((v11516 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v11520)
  t212 = zext<?>(v11528)
  t213 = zext<?>(v11536)
  t214 = zext<?>(v11544)
  t215 = concat(0x0, ((v11565 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v11569)
  t217 = concat(0x0, (((~(v11586) & ~(v11590)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v11594)
  t219 = zext<?>(v11602)
  t220 = zext<?>(v11610)
  t221 = zext<?>(v11619)
  t222 = (v11445 & v11628)
  t223 = zext<?>(v11637)
  t224 = (v11638 << 0x2e)
  t225 = (v11630 | v11646)
  t226 = (v11660 - v11653)
  t227 = (v11670 * v9782)
  t228 = (v11653 + v11674)
  t229 = -(v11678)
  t230 = (v11674 + v11742)
  t231 = (v11672 - v11746)
  t232 = (v11786 - v11678)
  t233 = (v11796 - v11742)
  t234 = (v11742 + v11678)
  t235 = zext<?>(v11853)
  t236 = zext<?>(v11856)
  t237 = zext<?>(v11864)
  t238 = zext<?>(v11873)
  t239 = zext<?>(v11878)
  t240 = zext<?>(v11886)
  t241 = zext<?>(v11895)
  t242 = zext<?>(v11898)
  t243 = zext<?>(v11907)
  t244 = (v11915 >> 0x1a)
  t245 = (v11924 >> 0x19)
  t246 = zext<?>(v11933)
  t247 = concat(0x0, ((v11950 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, (((~(v11967) & ~(v11971)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v11975)
  t250 = zext<?>(v11986)
  t251 = zext<?>(v11991)
  t252 = zext<?>(v12000)
  t253 = (v12001 << 0x1a)
  t254 = (v11908 | v12011)
  t255 = zext<?>(v12025)
  t256 = zext<?>(v12033)
  t257 = (v12041 >> 0x34)
  t258 = (v12050 >> 0x33)
  t259 = zext<?>(v12059)
  t260 = concat(0x0, ((v12079 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v12083)
  t262 = concat(0x0, ((v12100 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v12108)
  t264 = zext<?>(v12123)
  t265 = concat(0x0, ((v12129 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v12133)
  t267 = concat(0x0, (((~(v12150) & ~(v12154)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v12158)
  t269 = zext<?>(v12166)
  t270 = zext<?>(v12174)
  t271 = zext<?>(v12183)
  t272 = zext<?>(v12192)
  t273 = (v12193 << 0x34)
  t274 = (v12018 & v12208)
  t275 = (v12210 | v12201)
  t276 = concat(extract<63:8>(v12201), 0x4)
  t277 = zext<?>(v12262)
  t278 = concat(extract<63:8>(v12263), 0x4)
  t279 = concat(extract<63:8>(v12263), 0x1)
  t280 = (v12326 - v12217)
  t281 = concat(extract<63:8>(v12201), 0x5)
  t282 = concat(extract<63:8>(v12340), 0x1)
  t283 = (v12217 - v11851)
  t284 = (v12462 - v11851)
  t285 = (v12464 - v12458)
  t286 = (v11851 + v12484)
  t287 = -(v12484)
  t288 = (0xfffffffffffde951 + (v12740 + v12742))
  t289 = zext<?>(v12959)
  t290 = (v12960 + v12949)
  t291 = (v13205 - v12957)
  t292 = (v13217 + v13209)
  t293 = (v13219 * v13227)
  t294 = (v13233 * v12957)
  t295 = (v13235 - v13229)
  t296 = (v13229 + v12957)
  t297 = (v13229 + v13249)
  t298 = -(v13255)
  t299 = (v13271 - v12957)
  t300 = (v13273 + v9651)
  t301 = (v13289 * v12957)
  t302 = (v13249 + v13253)
  t303 = (v13291 + v13307)
  t304 = (v13376 - v13378)
  t305 = (v13388 + v13378)
  t306 = (v13439 & 0xffffffffffffff00)
  t307 = (v13448 | v13441)
  t308 = (v13437 - v13450)
  t309 = (v13465 * v13457)
  t310 = -(v13450)
  t311 = (v13477 - v13469)
  t312 = (v13450 + v13469)
  t313 = (v13457 - v13469)
  t314 = (v13497 + v13493)
  t315 = (v13505 - v13493)
  t316 = (v13610 - v13602)
  t317 = (v13632 + v13624)
  t318 = (v13804 * v13467)
  t319 = (v13823 + v13808)
  t320 = (v13808 - v13833)
  t321 = (v13845 + v13837)
  t322 = (v13867 + v13859)
  t323 = (v13889 + v13881)
  t324 = (v13806 * v13903)
  t325 = (v13909 + v13903)
  t326 = (v13905 + v13776)
  t327 = (v13929 + v13833)
  t328 = (v13977 + v13969)
  t329 = (v13979 + v12744)
  t330 = (v14161 * v14159)
  t331 = (v14167 >> 0x20)
  t332 = (v14176 >> 0x3c)
  t333 = (v14169 >> (zext<64>(extract<7:0>(v14178)) & 0x3f))
  t334 = (v14185 ^ v14163)
  t335 = (v14194 * v14159)
  t336 = (v14201 ^ v14155)
  t337 = (v14157 << 0x30)
  t338 = (v14226 * v14205)
  t339 = -(v14228)
  t340 = (v14244 * v14205)
  t341 = (v14250 ^ v14155)
  t342 = (v14252 ^ v14246)
  t343 = (v14266 * v14205)
  t344 = (v14272 - v14268)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = (extract<31:0>(v5497) & 0xb7e2f2)
  t430 = (v5479 - v5472)
  t431 = (extract<31:0>(v5527) | v5504)
  t432 = (v5472 - v5439)
  t433 = (extract<31:0>(v5488) + zext<?>(v5539))
  t434 = (v5545 - v5529)
  t435 = (v5554 + 0xffdbf179)
  t436 = extract<31:0>(v5437)
  t437 = (v5930 & 0x1fffffff)
  t438 = (v5943 & 0x9c62860)
  t439 = (v5946 + v5946)
  t440 = (0x9c62860 + extract<31:0>(v5437))
  t441 = (v5963 & 0x1fffffff)
  t442 = -(v5954)
  t443 = extract<31:0>((v5437 + v5981))
  t444 = (v5989 + 0x9c62860)
  t445 = (v5992 & 0x1fffffff)
  t446 = extract<31:0>(v6013)
  t447 = (v6020 & 0x1fffffff)
  t448 = extract<31:24>(v6023)
  t449 = extract<23:16>(v6023)
  t450 = extract<15:8>(v6023)
  t451 = extract<7:0>(v6023)
  t452 = (extract<31:0>(v6040) & 0x15d0e48e)
  t453 = (v6003 - v5972)
  t454 = extract<63:56>(v6074)
  t455 = extract<55:48>(v6074)
  t456 = extract<47:40>(v6074)
  t457 = extract<39:32>(v6074)
  t458 = extract<31:24>(v6074)
  t459 = extract<23:16>(v6074)
  t460 = extract<15:8>(v6074)
  t461 = extract<63:56>(v6087)
  t462 = extract<55:48>(v6087)
  t463 = extract<47:40>(v6087)
  t464 = extract<39:32>(v6087)
  t465 = extract<31:24>(v6087)
  t466 = extract<23:16>(v6087)
  t467 = extract<15:8>(v6087)
  t468 = extract<63:56>(v6100)
  t469 = extract<55:48>(v6100)
  t470 = extract<47:40>(v6100)
  t471 = extract<39:32>(v6100)
  t472 = extract<31:24>(v6100)
  t473 = extract<23:16>(v6100)
  t474 = extract<15:8>(v6100)
  t475 = (v5972 - v5933)
  t476 = ((extract<31:0>(v6013) + 0x1ae87247) + zext<?>(v6132))
  t477 = (v6138 - v6047)
  t478 = (v6149 - extract<31:0>(v6070))
  t479 = (v6158 & 0x1fffffff)
  t480 = (v6138 & 0x1fffffff)
  t481 = (v6047 | extract<31:0>(v6070))
  t482 = -(v6224)
  t483 = (v6232 & 0x1fffffff)
  t484 = (v6185 - v6193)
  t485 = (v6193 - v6023)
  t486 = extract<63:56>(v5843)
  t487 = extract<55:48>(v5843)
  t488 = extract<47:40>(v5843)
  t489 = extract<39:32>(v5843)
  t490 = extract<31:24>(v5843)
  t491 = extract<23:16>(v5843)
  t492 = extract<15:8>(v5843)
  t493 = extract<63:56>(v5889)
  t494 = extract<55:48>(v5889)
  t495 = extract<47:40>(v5889)
  t496 = extract<39:32>(v5889)
  t497 = extract<31:24>(v5889)
  t498 = extract<23:16>(v5889)
  t499 = extract<15:8>(v5889)
  t500 = extract<63:56>(v5920)
  t501 = extract<55:48>(v5920)
  t502 = extract<47:40>(v5920)
  t503 = extract<39:32>(v5920)
  t504 = extract<31:24>(v5920)
  t505 = extract<23:16>(v5920)
  t506 = extract<15:8>(v5920)
  t507 = (((extract<7:0>(v6203) + zext<?>(v6284)) - (((((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0) | ((((~(v6064) & ~(v6068)) == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6210) & 0x3))) + 0x1)
  t508 = zext<?>(v6370)
  t509 = extract<63:56>(v6402)
  t510 = extract<55:48>(v6402)
  t511 = extract<47:40>(v6402)
  t512 = extract<39:32>(v6402)
  t513 = extract<31:24>(v6402)
  t514 = extract<23:16>(v6402)
  t515 = extract<15:8>(v6402)
  t516 = extract<63:56>(v6968)
  t517 = extract<55:48>(v6968)
  t518 = extract<47:40>(v6968)
  t519 = extract<39:32>(v6968)
  t520 = extract<31:24>(v6968)
  t521 = extract<23:16>(v6968)
  t522 = extract<15:8>(v6968)
  t523 = extract<63:56>(v6632)
  t524 = extract<55:48>(v6632)
  t525 = extract<47:40>(v6632)
  t526 = extract<39:32>(v6632)
  t527 = extract<31:24>(v6632)
  t528 = extract<23:16>(v6632)
  t529 = extract<15:8>(v6632)
  t530 = extract<63:56>(v6640)
  t531 = extract<55:48>(v6640)
  t532 = extract<47:40>(v6640)
  t533 = extract<39:32>(v6640)
  t534 = extract<31:24>(v6640)
  t535 = extract<23:16>(v6640)
  t536 = extract<15:8>(v6640)
  t537 = extract<63:56>(v7338)
  t538 = extract<55:48>(v7338)
  t539 = extract<47:40>(v7338)
  t540 = extract<39:32>(v7338)
  t541 = extract<31:24>(v7338)
  t542 = extract<23:16>(v7338)
  t543 = extract<15:8>(v7338)
  t544 = extract<63:56>(v9498)
  t545 = extract<55:48>(v9498)
  t546 = extract<47:40>(v9498)
  t547 = extract<39:32>(v9498)
  t548 = extract<31:24>(v9498)
  t549 = extract<23:16>(v9498)
  t550 = extract<15:8>(v9498)
  t551 = extract<63:56>(v9511)
  t552 = extract<55:48>(v9511)
  t553 = extract<47:40>(v9511)
  t554 = extract<39:32>(v9511)
  t555 = extract<31:24>(v9511)
  t556 = extract<23:16>(v9511)
  t557 = extract<15:8>(v9511)
  t558 = extract<63:56>(v9537)
  t559 = extract<55:48>(v9537)
  t560 = extract<47:40>(v9537)
  t561 = extract<39:32>(v9537)
  t562 = extract<31:24>(v9537)
  t563 = extract<23:16>(v9537)
  t564 = extract<15:8>(v9537)
  t565 = extract<63:56>(v9550)
  t566 = extract<55:48>(v9550)
  t567 = extract<47:40>(v9550)
  t568 = extract<39:32>(v9550)
  t569 = extract<31:24>(v9550)
  t570 = extract<23:16>(v9550)
  t571 = extract<15:8>(v9550)
  t572 = extract<63:56>(v9563)
  t573 = extract<55:48>(v9563)
  t574 = extract<47:40>(v9563)
  t575 = extract<39:32>(v9563)
  t576 = extract<31:24>(v9563)
  t577 = extract<23:16>(v9563)
  t578 = extract<15:8>(v9563)
  t579 = extract<63:56>(v9576)
  t580 = extract<55:48>(v9576)
  t581 = extract<47:40>(v9576)
  t582 = extract<39:32>(v9576)
  t583 = extract<31:24>(v9576)
  t584 = extract<23:16>(v9576)
  t585 = extract<15:8>(v9576)
  t586 = extract<63:56>(v9589)
  t587 = extract<55:48>(v9589)
  t588 = extract<47:40>(v9589)
  t589 = extract<39:32>(v9589)
  t590 = extract<31:24>(v9589)
  t591 = extract<23:16>(v9589)
  t592 = extract<15:8>(v9589)
  t593 = (v9630 - v9637)
  t594 = (extract<31:0>(v9729) & extract<31:0>(v9441))
  t595 = (v9731 | 0x1)
  t596 = extract<63:56>(v9782)
  t597 = extract<55:48>(v9782)
  t598 = extract<47:40>(v9782)
  t599 = extract<39:32>(v9782)
  t600 = extract<31:24>(v9781)
  t601 = extract<23:16>(v9781)
  t602 = extract<15:8>(v9781)
  t603 = extract<63:56>(v11148)
  t604 = extract<55:48>(v11148)
  t605 = extract<47:40>(v11148)
  t606 = extract<39:32>(v11148)
  t607 = extract<31:24>(v11148)
  t608 = extract<23:16>(v11148)
  t609 = extract<15:8>(v11148)
  t610 = extract<63:56>(v11230)
  t611 = extract<55:48>(v11230)
  t612 = extract<47:40>(v11230)
  t613 = extract<39:32>(v11230)
  t614 = extract<31:24>(v11230)
  t615 = extract<23:16>(v11230)
  t616 = extract<15:8>(v11230)
  t617 = extract<31:0>(v9206)
  t618 = (v11251 & 0x457c7)
  t619 = (v11254 + v11254)
  t620 = extract<31:0>((v9206 + v11249))
  t621 = (v11271 & 0x7fffff)
  t622 = -(v11262)
  t623 = extract<31:0>((v9206 + v11285))
  t624 = (v11293 + 0x457c7)
  t625 = (v11296 & 0x7fffff)
  t626 = (extract<31:0>(v11324) & 0x3481c0)
  t627 = (v11276 - 0x457c7)
  t628 = (v11305 - v11276)
  t629 = (extract<31:0>(v11315) + extract<31:0>(v11354))
  t630 = extract<31:0>((v11389 + v11397))
  t631 = (v11399 & 0x7fffff)
  t632 = (v11399 - v11331)
  t633 = (v11412 - extract<31:0>(v11371))
  t634 = (0x7fffff & v11421)
  t635 = extract<63:56>(v9206)
  t636 = extract<55:48>(v9206)
  t637 = extract<47:40>(v9206)
  t638 = extract<39:32>(v9206)
  t639 = extract<31:24>(v9206)
  t640 = extract<23:16>(v9206)
  t641 = extract<15:8>(v9206)
  t642 = (extract<31:0>(v11472) & 0x22c24)
  t643 = (v11404 - 0x1a40e0)
  t644 = (v11388 & 0x7fffff)
  t645 = (extract<31:0>(v11518) & extract<31:0>(v11354))
  t646 = (v11520 | extract<31:0>(v11502))
  t647 = (v11331 | extract<31:0>(v11371))
  t648 = -(v11536)
  t649 = (v11544 & 0x7fffff)
  t650 = (extract<31:0>(v11567) & extract<31:0>(v11371))
  t651 = (v11430 - v11404)
  t652 = (extract<31:0>(v11592) | v11569)
  t653 = (v11594 | v11479)
  t654 = (v11528 + extract<31:0>(v11465))
  t655 = (v11610 - v11602)
  t656 = (v11619 + 0x11612)
  t657 = extract<31:0>(v11851)
  t658 = (v11853 & 0x82a8c)
  t659 = (v11856 + v11856)
  t660 = extract<31:0>((v11851 + v11849))
  t661 = (v11873 & 0x3ffffff)
  t662 = -(v11864)
  t663 = extract<31:0>((v11851 + v11887))
  t664 = (v11895 + 0x82a8c)
  t665 = (v11898 & 0x3ffffff)
  t666 = (extract<31:0>(v11926) & 0x8860ba)
  t667 = (v11878 - 0x82a8c)
  t668 = (v11907 - v11878)
  t669 = (extract<31:0>(v11917) + extract<31:0>(v11956))
  t670 = extract<31:0>((v11976 + v11984))
  t671 = (v11986 - v11933)
  t672 = (v11991 - extract<31:0>(v11973))
  t673 = (v11986 & 0x3ffffff)
  t674 = (v12000 & 0x3ffffff)
  t675 = (extract<31:0>(v12052) & 0x7c8)
  t676 = (v11975 & 0x3ffffff)
  t677 = (extract<31:0>(v12081) & extract<31:0>(v11956))
  t678 = (v12025 - 0x44305d)
  t679 = (extract<31:0>(v12106) | v12083)
  t680 = (v11933 | extract<31:0>(v11973))
  t681 = (extract<31:0>(v12131) & extract<31:0>(v11973))
  t682 = (v12033 - v12025)
  t683 = (extract<31:0>(v12156) | v12133)
  t684 = (v12158 | v12059)
  t685 = (v12108 + extract<31:0>(v12043))
  t686 = (v12174 - v12166)
  t687 = (v12183 + 0x3e4)
  t688 = extract<31:0>(v12260)
  t689 = extract<63:56>(v12340)
  t690 = extract<55:48>(v12340)
  t691 = extract<47:40>(v12340)
  t692 = extract<39:32>(v12340)
  t693 = extract<31:24>(v12340)
  t694 = extract<23:16>(v12340)
  t695 = extract<15:8>(v12340)
  t696 = extract<63:56>(v12744)
  t697 = extract<55:48>(v12744)
  t698 = extract<47:40>(v12744)
  t699 = extract<39:32>(v12744)
  t700 = extract<31:24>(v12744)
  t701 = extract<23:16>(v12744)
  t702 = extract<15:8>(v12744)
  t703 = extract<63:56>(v11841)
  t704 = extract<55:48>(v11841)
  t705 = extract<47:40>(v11841)
  t706 = extract<39:32>(v11841)
  t707 = extract<31:24>(v11841)
  t708 = extract<23:16>(v11841)
  t709 = extract<15:8>(v11841)
  t710 = extract<63:56>(v12781)
  t711 = extract<55:48>(v12781)
  t712 = extract<47:40>(v12781)
  t713 = extract<39:32>(v12781)
  t714 = extract<31:24>(v12781)
  t715 = extract<23:16>(v12781)
  t716 = extract<15:8>(v12781)
  t717 = extract<63:56>(v12599)
  t718 = extract<55:48>(v12599)
  t719 = extract<47:40>(v12599)
  t720 = extract<39:32>(v12599)
  t721 = extract<31:24>(v12599)
  t722 = extract<23:16>(v12599)
  t723 = extract<15:8>(v12599)
  t724 = extract<63:56>(v12512)
  t725 = extract<55:48>(v12512)
  t726 = extract<47:40>(v12512)
  t727 = extract<39:32>(v12512)
  t728 = extract<31:24>(v12512)
  t729 = extract<23:16>(v12512)
  t730 = extract<15:8>(v12512)
  t731 = (extract<31:0>(v12957) * 0xd3cde8f7)
  t732 = extract<63:56>(v13357)
  t733 = extract<55:48>(v13357)
  t734 = extract<47:40>(v13357)
  t735 = extract<39:32>(v13357)
  t736 = extract<31:24>(v13357)
  t737 = extract<23:16>(v13357)
  t738 = extract<15:8>(v13357)
  t739 = extract<63:56>(v13392)
  t740 = extract<55:48>(v13392)
  t741 = extract<47:40>(v13392)
  t742 = extract<39:32>(v13392)
  t743 = extract<31:24>(v13392)
  t744 = extract<23:16>(v13392)
  t745 = extract<15:8>(v13392)
  t746 = extract<63:56>(v13533)
  t747 = extract<55:48>(v13533)
  t748 = extract<47:40>(v13533)
  t749 = extract<39:32>(v13533)
  t750 = extract<31:24>(v13533)
  t751 = extract<23:16>(v13533)
  t752 = extract<15:8>(v13533)
  t753 = extract<63:56>(v14033)
  t754 = extract<55:48>(v14033)
  t755 = extract<47:40>(v14033)
  t756 = extract<39:32>(v14033)
  t757 = extract<31:24>(v14033)
  t758 = extract<23:16>(v14033)
  t759 = extract<15:8>(v14033)
  t760 = extract<63:56>(v14041)
  t761 = extract<55:48>(v14041)
  t762 = extract<47:40>(v14041)
  t763 = extract<39:32>(v14041)
  t764 = extract<31:24>(v14041)
  t765 = extract<23:16>(v14041)
  t766 = extract<15:8>(v14041)
  t767 = extract<63:56>(v14073)
  t768 = extract<55:48>(v14073)
  t769 = extract<47:40>(v14073)
  t770 = extract<39:32>(v14073)
  t771 = extract<31:24>(v14073)
  t772 = extract<23:16>(v14073)
  t773 = extract<15:8>(v14073)
  t774 = extract<63:56>(v14071)
  t775 = extract<55:48>(v14071)
  t776 = extract<47:40>(v14071)
  t777 = extract<39:32>(v14071)
  t778 = extract<31:24>(v14071)
  t779 = extract<23:16>(v14071)
  t780 = extract<15:8>(v14071)
  t781 = extract<7:0>(v14219)
  t782 = (0x2 * extract<7:0>(v14219))
  t783 = (0x3 * extract<7:0>(v14219))
  t784 = (0x4 * extract<7:0>(v14219))
  t785 = (0x5 * extract<7:0>(v14219))
  t786 = (0x6 * extract<7:0>(v14219))
  t787 = (0x7 * extract<7:0>(v14219))
  t788 = (0x8 * extract<7:0>(v14219))
  t789 = (0x9 * extract<7:0>(v14219))
  t790 = (0xa * extract<7:0>(v14219))
  t791 = (0xb * extract<7:0>(v14219))
  t792 = (0xc * extract<7:0>(v14219))
  t793 = (0xd * extract<7:0>(v14219))
  t794 = (0xe * extract<7:0>(v14219))
  t795 = (0xf * extract<7:0>(v14219))
  t796 = (0x10 * extract<7:0>(v14219))
  t797 = (0x11 * extract<7:0>(v14219))
  t798 = (0x12 * extract<7:0>(v14219))
  t799 = (0x13 * extract<7:0>(v14219))
  t800 = (0x14 * extract<7:0>(v14219))
  t801 = (0x15 * extract<7:0>(v14219))
  t802 = (0x16 * extract<7:0>(v14219))
  t803 = (0x17 * extract<7:0>(v14219))
  t804 = (0x18 * extract<7:0>(v14219))
  t805 = (0x19 * extract<7:0>(v14219))
  t806 = (0x1a * extract<7:0>(v14219))
  t807 = (0x1b * extract<7:0>(v14219))
  t808 = (0x1c * extract<7:0>(v14219))
  t809 = (0x1d * extract<7:0>(v14219))
  t810 = (0x1e * extract<7:0>(v14219))
  t811 = (0x1f * extract<7:0>(v14219))
  t812 = (0x20 * extract<7:0>(v14219))
  t813 = (0x21 * extract<7:0>(v14219))
  t814 = (0x22 * extract<7:0>(v14219))
  t815 = (0x23 * extract<7:0>(v14219))
  t816 = (0x24 * extract<7:0>(v14219))
  t817 = (0x25 * extract<7:0>(v14219))
  t818 = (0x26 * extract<7:0>(v14219))
  t819 = (0x27 * extract<7:0>(v14219))
  t820 = (0x28 * extract<7:0>(v14219))
  t821 = (0x29 * extract<7:0>(v14219))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d8d9a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14253933c: mov rbp, rsp
    rbp = v2770;

    // 0x142539346: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142539352: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14253935a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142539390: mov rdi, r15
    rdi = v2805;

    // 0x142539393: xor rdi, r8
    rdi = v2838;

    // 0x14253939a: mov rcx, rdi
    rcx = v2849;

    // 0x1425393a1: mov rdx, rdi
    rdx = v2849;

    // 0x1425393b8: mov r10, r15
    r10 = v2805;

    // 0x1425393bb: xor r10, r9
    r10 = v2885;

    // 0x1425393c2: mov rcx, r10
    rcx = v2896;

    // 0x1425393c9: mov rdi, r10
    rdi = v2896;

    // 0x142539404: mov r9, r15
    r9 = v2805;

    // 0x142539407: xor r9, rdx
    r9 = v2976;

    // 0x14253940e: mov rcx, r9
    rcx = v2987;

    // 0x142539415: mov r10, r9
    r10 = v2987;

    // 0x14253941c: shr r10, cl
    r10 = v3002;

    // 0x142539444: or rcx, r8
    rcx = v2956;

    // 0x142539454: mov r9, r15
    r9 = v2805;

    // 0x142539457: xor r9, r8
    r9 = v3079;

    // 0x14253945e: mov rcx, r9
    rcx = v3090;

    // 0x142539465: mov r10, r9
    r10 = v3090;

    // 0x1425394a6: imul rdx, rcx
    rdx = v3189;

    // 0x1425394f4: mov r14, r15
    r14 = v2805;

    // 0x1425394f7: xor r14, r9
    r14 = v3272;

    // 0x1425394fe: mov rcx, r14
    rcx = v3283;

    // 0x142539505: mov r11, r14
    r11 = v3283;

    // 0x14253952d: mov r14, r15
    r14 = v2805;

    // 0x142539530: xor r14, rsi
    r14 = v3333;

    // 0x142539537: mov rcx, r14
    rcx = v3344;

    // 0x14253953e: mov r9, r14
    r9 = v3344;

    // 0x142539569: mov r11, r15
    r11 = v2805;

    // 0x14253956c: xor r11, rsi
    r11 = v3400;

    // 0x142539573: mov rcx, r11
    rcx = v3411;

    // 0x14253957e: mov r12, r11
    r12 = v3411;

    // 0x142539585: shr r12, cl
    r12 = v3437;

    // 0x1425395a1: or rcx, r14
    rcx = v3393;

    // 0x1425395b2: mov r14, r15
    r14 = v2805;

    // 0x1425395b5: xor r14, r11
    r14 = v3494;

    // 0x1425395bc: mov rcx, r14
    rcx = v3505;

    // 0x1425395c3: mov r12, r14
    r12 = v3505;

    // 0x1425395ee: imul r8, rcx
    r8 = v3314;

    // 0x1425395f2: mov r14, rcx
    r14 = v3566;

    // 0x14253960b: mov r10, qword ptr [rbp - 0x20]
    r10 = v3242;

    // 0x142539635: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2792;

    // 0x14253963f: sub rax, rcx
    rax = v3669;

    // 0x142539645: add rbx, rcx
    rbx = v3685;

    // 0x142539648: imul rax, r8
    rax = v3677;

    // 0x142539684: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x142539688: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x1425396a6: imul rdx, r10
    rdx = v3763;

    // 0x1425396aa: mov rbx, r10
    rbx = v3613;

    // 0x1425396c1: mov rsi, r15
    rsi = v2805;

    // 0x1425396c4: xor rsi, rdx
    rsi = v3829;

    // 0x1425396cb: mov rcx, rsi
    rcx = v3840;

    // 0x1425396d2: mov r11, rsi
    r11 = v3840;

    // 0x1425396e6: mov r10, r15
    r10 = v2805;

    // 0x1425396e9: xor r10, r8
    r10 = v3869;

    // 0x1425396f0: mov rcx, r10
    rcx = v3880;

    // 0x1425396f7: mov rax, r10
    rax = v3880;

    // 0x142539719: mov r8, r15
    r8 = v2805;

    // 0x14253971c: xor r8, rsi
    r8 = v3931;

    // 0x142539723: mov rcx, r8
    rcx = v3942;

    // 0x14253972a: mov rdx, r8
    rdx = v3942;

    // 0x142539748: mov r8, r15
    r8 = v2805;

    // 0x14253974b: xor r8, rsi
    r8 = v3989;

    // 0x142539752: mov rcx, r8
    rcx = v4000;

    // 0x142539759: mov r10, r8
    r10 = v4000;

    // 0x1425397b1: mov r10, r15
    r10 = v2805;

    // 0x1425397b4: xor r10, r8
    r10 = v4109;

    // 0x1425397bb: mov rcx, r10
    rcx = v4120;

    // 0x1425397c2: mov r11, r10
    r11 = v4120;

    // 0x1425397f4: mov r8, r15
    r8 = v2805;

    // 0x1425397f7: xor r8, rax
    r8 = v4186;

    // 0x1425397fe: mov rcx, r8
    rcx = v4197;

    // 0x142539805: mov r11, r8
    r11 = v4197;

    // 0x14253982b: mov rax, r11
    rax = v4255;

    // 0x14253982e: sub rax, rdx
    rax = v4277;

    // 0x14253983e: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4289;

    // 0x142539843: add rsi, rdx
    rsi = v4297;

    // 0x142539850: mov rdx, r15
    rdx = v2805;

    // 0x142539853: xor rdx, rax
    rdx = v4309;

    // 0x14253985a: mov rcx, rdx
    rcx = v4320;

    // 0x142539861: mov r8, rdx
    r8 = v4320;

    // 0x142539892: imul r13, rax
    r13 = v4400;

    // 0x142539896: mov rax, r8
    rax = v4360;

    // 0x1425398a9: mov r10, r15
    r10 = v2805;

    // 0x1425398ac: xor r10, r9
    r10 = v4430;

    // 0x1425398b3: mov rcx, r10
    rcx = v4441;

    // 0x1425398ba: mov rdx, r10
    rdx = v4441;

    // 0x1425398e2: mov r9, r15
    r9 = v2805;

    // 0x1425398e5: xor r9, rax
    r9 = v4491;

    // 0x1425398ec: mov rcx, r9
    rcx = v4502;

    // 0x1425398f3: mov r10, r9
    r10 = v4502;

    // 0x14253990b: imul r8, r14
    r8 = v4472;

    // 0x14253992e: mov r10, r15
    r10 = v2805;

    // 0x142539931: xor r10, r9
    r10 = v4590;

    // 0x142539938: mov rcx, r10
    rcx = v4601;

    // 0x14253993f: mov r11, r10
    r11 = v4601;

    // 0x142539971: mov r10, r15
    r10 = v2805;

    // 0x142539974: xor r10, r9
    r10 = v4674;

    // 0x14253997b: mov rcx, r10
    rcx = v4685;

    // 0x142539982: mov r11, r10
    r11 = v4685;

    // 0x1425399af: mov rbx, rcx
    rbx = v4753;

    // 0x1425399c0: mov r9, r15
    r9 = v2805;

    // 0x1425399c3: xor r9, rax
    r9 = v4773;

    // 0x1425399ca: mov rcx, r9
    rcx = v4784;

    // 0x1425399d1: mov r10, r9
    r10 = v4784;

    // 0x1425399d8: shr r10, cl
    r10 = v4799;

    // 0x1425399ec: mov rax, r10
    rax = v4824;

    // 0x142539a11: add r9, r11
    r9 = v4884;

    // 0x142539a1e: mov r14, r15
    r14 = v2805;

    // 0x142539a21: xor r14, r10
    r14 = v4894;

    // 0x142539a28: mov rcx, r14
    rcx = v4905;

    // 0x142539a2f: mov rax, r14
    rax = v4905;

    // 0x142539a57: mov r14, r15
    r14 = v2805;

    // 0x142539a5a: xor r14, r10
    r14 = v4955;

    // 0x142539a61: mov rcx, r14
    rcx = v4966;

    // 0x142539a68: mov r9, r14
    r9 = v4966;

    // 0x142539a86: mov r14, r15
    r14 = v2805;

    // 0x142539a89: mov rdx, r15
    rdx = v2805;

    // 0x142539a8c: xor r14, r10
    r14 = v5013;

    // 0x142539a93: mov rcx, r14
    rcx = v5026;

    // 0x142539a9a: mov r12, r14
    r12 = v5026;

    // 0x142539ac8: mov r10, qword ptr [rbp - 8]
    r10 = v2807;

    // 0x142539acc: mov r15, qword ptr [rbp - 0x10]
    r15 = v3636;

    // 0x142539af0: mov r14, rdx
    r14 = v5017;

    // 0x142539af7: xor r14, r10
    r14 = v5128;

    // 0x142539afe: mov rcx, r14
    rcx = v5150;

    // 0x142539b05: mov r12, r14
    r12 = v5150;

    // 0x142539b44: xor rdx, r9
    rdx = v5227;

    // 0x142539b4b: mov rcx, rdx
    rcx = v5236;

    // 0x142539b52: mov r14, rdx
    r14 = v5236;

    // 0x142539b59: shr r14, cl
    r14 = v5251;

    // 0x142539b6d: mov rax, r14
    rax = v5276;

    // 0x142539b79: sub rax, r11
    rax = v5312;

    // 0x142539b7c: sub rax, rdi
    rax = v5320;

    // 0x142539b8c: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x142539b90: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142539ba1: add rsi, r11
    rsi = v5369;

    // 0x142539ba4: add rsi, rdi
    rsi = v5377;

    // 0x142539bbc: add rax, rcx
    rax = v5395;

    // 0x142539bc3: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x142539bd5: mov rax, r14
    rax = v5437;

    // 0x142539bd8: and rax, rdx
    rax = t1;

    // 0x142539bdb: add rax, rax
    rax = t2;

    // 0x142539bde: lea rcx, [r14 + rdx]
    rcx = t3;

    // 0x142539be2: mov rsi, rcx
    rsi = v5458;

    // 0x142539be5: sub rcx, rax
    rcx = t4;

    // 0x142539bf2: and rsi, rax
    rsi = t5;

    // 0x142539bf5: and rcx, rax
    rcx = t6;

    // 0x142539bf8: mov rax, r14
    rax = v5437;

    // 0x142539bfb: shr rax, 0x28
    rax = t7;

    // 0x142539bff: mov rdi, r14
    rdi = v5437;

    // 0x142539c02: shr rdi, 0x27
    rdi = t8;

    // 0x142539c06: and edi, 0xb7e2f2
    rdi = t9;

    // 0x142539c11: seta bl
    rbx = t10;

    // 0x142539c14: or ebx, edi
    rbx = t11;

    // 0x142539c19: adc eax, 0
    rax = t12;

    // 0x142539c1c: sub eax, ebx
    rax = t13;

    // 0x142539c1e: add eax, 0xffdbf179
    rax = t14;

    // 0x142539c23: shl rax, 0x28
    rax = t15;

    // 0x142539c27: or rax, rcx
    rax = t16;

    // 0x142539c34: mov r15, qword ptr [rbp - 8]
    r15 = v2807;

    // 0x142539c66: mov r13, qword ptr [rbp - 0x40]
    r13 = v3171;

    // 0x142539c6a: mov rsi, r13
    rsi = v5634;

    // 0x142539c6d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4226;

    // 0x142539c71: or rsi, rdi
    rsi = v5636;

    // 0x142539c74: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x142539c79: sub r11, rax
    r11 = t17;

    // 0x142539c7c: imul rsi, r11
    rsi = v5649;

    // 0x142539c83: sub rcx, rax
    rcx = t18;

    // 0x142539c86: add rax, rsi
    rax = t19;

    // 0x142539c89: sub rcx, rsi
    rcx = t20;

    // 0x142539c8c: sub r11, rsi
    r11 = t21;

    // 0x142539c8f: mov r8, qword ptr [rbp - 0x38]
    r8 = v4380;

    // 0x142539c93: imul rcx, r8
    rcx = v5684;

    // 0x142539c97: add rax, rcx
    rax = t22;

    // 0x142539c9a: sub r11, rcx
    r11 = t23;

    // 0x142539ca8: or rbx, qword ptr [rbp - 0x30]
    rbx = v3212;

    // 0x142539cac: mov rcx, r10
    rcx = v5220;

    // 0x142539caf: or rcx, qword ptr [rbp - 0x20]
    rcx = v5102;

    // 0x142539cb3: mov r10, qword ptr [rbp - 0x58]
    r10 = v4753;

    // 0x142539cb7: mov rsi, r10
    rsi = v5751;

    // 0x142539cba: mov r9, qword ptr [rbp - 0x60]
    r9 = v4542;

    // 0x142539cbe: or rsi, r9
    rsi = v5755;

    // 0x142539cc1: or rbx, r10
    rbx = v5751;

    // 0x142539cc4: or rbx, r9
    rbx = v5755;

    // 0x142539cca: mov r9, rbx
    r9 = v5778;

    // 0x142539cd1: mov rbx, r8
    rbx = v5700;

    // 0x142539cd4: or rbx, rdi
    rbx = v5798;

    // 0x142539ce4: imul r11, rcx
    r11 = v5714;

    // 0x142539ce8: add r11, rax
    r11 = t24;

    // 0x142539cf9: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x142539cfe: sub r10, rdx
    r10 = t25;

    // 0x142539d01: imul r10, r9
    r10 = v5877;

    // 0x142539d05: add r10, rdx
    r10 = t26;

    // 0x142539d0b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142539d10: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5017;

    // 0x142539d14: sub rax, rcx
    rax = v5904;

    // 0x142539d17: imul rbx, rax
    rbx = v5908;

    // 0x142539d1b: add rbx, rcx
    rbx = v5916;

    // 0x142539d23: mov edi, r14d
    rdi = t27;

    // 0x142539d26: and edi, edx
    rdi = t28;

    // 0x142539d2d: mov ecx, r14d
    rcx = t29;

    // 0x142539d30: and ecx, eax
    rcx = t30;

    // 0x142539d32: add ecx, ecx
    rcx = t31;

    // 0x142539d34: add eax, r14d
    rax = t32;

    // 0x142539d37: and eax, edx
    rax = t33;

    // 0x142539d39: neg ecx
    rcx = t34;

    // 0x142539d3b: lea r8d, [r14 + rcx]
    r8 = t35;

    // 0x142539d3f: add r8d, 0x9c62860
    r8 = t36;

    // 0x142539d4b: and r8d, ecx
    r8 = t37;

    // 0x142539d4e: mov rsi, r14
    rsi = v5437;

    // 0x142539d51: shr rsi, 0x1d
    rsi = t38;

    // 0x142539d55: mov edx, esi
    rdx = t39;

    // 0x142539d57: and edx, ecx
    rdx = t40;

    // 0x142539d5c: mov r9, r14
    r9 = v5437;

    // 0x142539d5f: shr r9, 0x1c
    r9 = t41;

    // 0x142539d63: and r9d, 0x15d0e48e
    r9 = t42;

    // 0x142539d6f: seta cl
    rcx = t43;

    // 0x142539d72: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142539d7a: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x142539d86: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x142539d92: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x142539da8: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3705;

    // 0x142539daf: mov r15, qword ptr [rbp - 0x98]
    r15 = v3810;

    // 0x142539dbc: adc esi, 0x1ae87247
    rsi = t44;

    // 0x142539dc2: mov edi, esi
    rdi = t44;

    // 0x142539dc4: sub edi, r9d
    rdi = t45;

    // 0x142539dc7: sub edi, ecx
    rdi = t46;

    // 0x142539dc9: mov eax, edi
    rax = t46;

    // 0x142539dcb: shl rdi, 0x1d
    rdi = t47;

    // 0x142539dcf: or r8, rdi
    r8 = t48;

    // 0x142539dd7: and eax, edi
    rax = t49;

    // 0x142539dd9: and esi, edi
    rsi = t50;

    // 0x142539ddb: mov r12, r14
    r12 = v5437;

    // 0x142539dde: shr r12, 0x3a
    r12 = t51;

    // 0x142539de2: shr r14, 0x39
    r14 = t52;

    // 0x142539de6: and r14b, 3
    r14 = t53;

    // 0x142539dea: or r9d, ecx
    r9 = t54;

    // 0x142539ded: neg r9d
    r9 = t55;

    // 0x142539df7: sete dil
    rdi = t56;

    // 0x142539dfb: and cl, dil
    rcx = t57;

    // 0x142539e00: seta al
    rax = t58;

    // 0x142539e03: or al, cl
    rax = t59;

    // 0x142539e05: add al, r14b
    rax = t60;

    // 0x142539e0b: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x142539e0f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5418;

    // 0x142539e1e: adc r12b, 0
    r12 = t61;

    // 0x142539e30: and rcx, r8
    rcx = t62;

    // 0x142539e33: sub r12b, al
    r12 = t63;

    // 0x142539e36: inc r12b
    r12 = t64;

    // 0x142539e39: movzx eax, r12b
    rax = t65;

    // 0x142539e3d: shl rax, 0x3a
    rax = t66;

    // 0x142539e41: or rcx, rax
    rcx = t67;

    // 0x142539e44: sub rdx, rcx
    rdx = t68;

    // 0x142539e47: mov r10, qword ptr [rbp - 0x70]
    r10 = v5778;

    // 0x142539e4b: imul rdx, r10
    rdx = v6388;

    // 0x142539e4f: add rdx, rcx
    rdx = t69;

    // 0x142539e63: mov r11, qword ptr [rbp - 0x50]
    r11 = v5017;

    // 0x142539e67: mov rsi, r11
    rsi = v6423;

    // 0x142539e6a: xor rsi, rax
    rsi = v6421;

    // 0x142539e71: mov rcx, rsi
    rcx = v6434;

    // 0x142539e78: mov rdx, rsi
    rdx = v6434;

    // 0x142539e82: mov rdi, r11
    rdi = v6423;

    // 0x142539e8f: xor rdi, r8
    rdi = v6465;

    // 0x142539e96: mov rcx, rdi
    rcx = v6474;

    // 0x142539e9d: mov r9, rdi
    r9 = v6474;

    // 0x142539ee1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2963;

    // 0x142539ee8: or rbx, qword ptr [rbp - 0xc8]
    rbx = v3154;

    // 0x142539eef: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3050;

    // 0x142539ef6: or rcx, qword ptr [rbp - 0x38]
    rcx = v4380;

    // 0x142539efa: or rbx, rcx
    rbx = v6564;

    // 0x142539f07: mov r12, qword ptr [rbp - 0x78]
    r12 = v6074;

    // 0x142539f0b: add rcx, r12
    rcx = t70;

    // 0x142539f0e: add rcx, rax
    rcx = t71;

    // 0x142539f11: imul rbx, rcx
    rbx = v6590;

    // 0x142539f15: mov rcx, r11
    rcx = v6423;

    // 0x142539f18: mov r14, qword ptr [rbp - 0x30]
    r14 = v6087;

    // 0x142539f1c: sub r14, r11
    r14 = v6604;

    // 0x142539f1f: mov r11, qword ptr [rbp - 8]
    r11 = v6100;

    // 0x142539f23: sub r11, rcx
    r11 = v6614;

    // 0x142539f26: imul r14, r10
    r14 = v6606;

    // 0x142539f2a: imul r11, r10
    r11 = v6616;

    // 0x142539f2e: add r14, rcx
    r14 = v6624;

    // 0x142539f31: add r11, rcx
    r11 = v6628;

    // 0x142539f34: mov rdx, rcx
    rdx = v6602;

    // 0x142539f37: mov r8, rcx
    r8 = v6602;

    // 0x142539f44: xor rdx, rsi
    rdx = v6652;

    // 0x142539f4b: mov rcx, rdx
    rcx = v6661;

    // 0x142539f52: mov rdi, rdx
    rdi = v6661;

    // 0x142539f66: xor r8, r9
    r8 = v6690;

    // 0x142539f6d: mov rcx, r8
    rcx = v6699;

    // 0x142539f74: mov r10, r8
    r10 = v6699;

    // 0x142539fa6: mov rsi, rcx
    rsi = v6759;

    // 0x142539fba: sub rax, rbx
    rax = t72;

    // 0x142539fbd: add rdi, rax
    rdi = t73;

    // 0x142539fc0: mov r13, qword ptr [rbp - 0x60]
    r13 = v4542;

    // 0x142539fc4: imul rdi, r13
    rdi = v6792;

    // 0x142539fc8: add rcx, rax
    rcx = t74;

    // 0x142539fcb: sub rcx, rdi
    rcx = t75;

    // 0x142539fd8: add rsi, rcx
    rsi = t76;

    // 0x142539fe5: add rax, rcx
    rax = t77;

    // 0x142539ff2: imul rcx, r12
    rcx = t78;

    // 0x142539ff6: imul r12, rdx
    r12 = t79;

    // 0x142539ffa: add rcx, rax
    rcx = t80;

    // 0x142539ffd: add r12, rax
    r12 = t81;

    // 0x14253a000: add rbx, r15
    rbx = t82;

    // 0x14253a003: sub rcx, rdi
    rcx = t83;

    // 0x14253a006: sub r12, rdi
    r12 = t84;

    // 0x14253a009: add rbx, rdi
    rbx = t85;

    // 0x14253a00c: mov r10, qword ptr [rbp - 0x58]
    r10 = v4753;

    // 0x14253a014: sub rcx, rsi
    rcx = v6876;

    // 0x14253a017: sub r12, rsi
    r12 = v6884;

    // 0x14253a01a: add rbx, rsi
    rbx = v6892;

    // 0x14253a01d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5102;

    // 0x14253a021: imul rcx, rdi
    rcx = v6906;

    // 0x14253a025: sub r12, rcx
    r12 = t86;

    // 0x14253a028: add rbx, rcx
    rbx = t87;

    // 0x14253a035: add rax, rbx
    rax = t88;

    // 0x14253a038: mov r8, qword ptr [rbp - 0x80]
    r8 = v5220;

    // 0x14253a040: add rax, r12
    rax = v6954;

    // 0x14253a043: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x14253a05c: mov r11, rcx
    r11 = v6976;

    // 0x14253a05f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4065;

    // 0x14253a066: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4255;

    // 0x14253a07d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3171;

    // 0x14253a081: imul rax, r9
    rax = v7027;

    // 0x14253a088: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4360;

    // 0x14253a09f: imul rcx, r13
    rcx = v7061;

    // 0x14253a0a6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4824;

    // 0x14253a0c1: lea rdx, [rcx + rax]
    rdx = v7073;

    // 0x14253a0d2: imul rsi, rdi
    rsi = v7109;

    // 0x14253a0d6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5276;

    // 0x14253a0e0: sub rdi, rax
    rdi = v7123;

    // 0x14253a10e: add rcx, rax
    rcx = v7179;

    // 0x14253a122: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4226;

    // 0x14253a142: add rdx, rcx
    rdx = v7220;

    // 0x14253a145: imul rdx, r9
    rdx = v7222;

    // 0x14253a159: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7244;

    // 0x14253a16e: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7266;

    // 0x14253a173: add rax, qword ptr [rbp - 0xe0]
    rax = v3773;

    // 0x14253a194: mov r12, r11
    r12 = v7011;

    // 0x14253a19e: pop rbp
    rbp = v2057;

    // 0x140e370c8: mov rbp, rsp
    rbp = v7343;

    // 0x140e370d2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e370da: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7187;

    // 0x140e37116: mov r8, rsi
    r8 = v7414;

    // 0x140e3713c: mov r13, rax
    r13 = v7443;

    // 0x140e37142: mov rsi, r13
    rsi = v7447;

    // 0x140e37155: imul rdi, rcx
    rdi = v7467;

    // 0x140e3718e: mov rsi, r13
    rsi = v7447;

    // 0x140e371a1: imul rdi, rcx
    rdi = v7557;

    // 0x140e371bc: mov rsi, r13
    rsi = v7447;

    // 0x140e371cf: imul rdi, rcx
    rdi = v7617;

    // 0x140e371ea: mov rsi, r13
    rsi = v7447;

    // 0x140e371fd: imul rdi, rcx
    rdi = v7677;

    // 0x140e37218: mov rsi, r13
    rsi = v7447;

    // 0x140e3722b: imul rdi, rcx
    rdi = v7737;

    // 0x140e37260: mov r9, rsi
    r9 = v7807;

    // 0x140e37263: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e37299: mov rsi, r11
    rsi = v7365;

    // 0x140e3729f: imul rdi, r9
    rdi = v7862;

    // 0x140e372cf: add r15, rdi
    r15 = v7880;

    // 0x140e372ff: imul rcx, r9
    rcx = v7972;

    // 0x140e37317: add rdx, rcx
    rdx = v7997;

    // 0x140e3731a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140e37336: mov rdi, rax
    rdi = v8044;

    // 0x140e37339: mov r9, rax
    r9 = v8044;

    // 0x140e3733c: xor rdi, rsi
    rdi = v8046;

    // 0x140e37343: mov rcx, rdi
    rcx = v8059;

    // 0x140e3734a: mov rax, rdi
    rax = v8059;

    // 0x140e37361: mov r8, r9
    r8 = v8050;

    // 0x140e37364: xor r8, rdi
    r8 = v8095;

    // 0x140e3736b: mov rcx, r8
    rcx = v8106;

    // 0x140e37372: mov r12, r8
    r12 = v8106;

    // 0x140e37394: mov rdi, r9
    rdi = v8050;

    // 0x140e37397: mov r10, r9
    r10 = v8050;

    // 0x140e373a1: xor rdi, rsi
    rdi = v8157;

    // 0x140e373a8: mov rcx, rdi
    rcx = v8181;

    // 0x140e373af: mov r8, rdi
    r8 = v8181;

    // 0x140e37412: mov r15, r14
    r15 = v7395;

    // 0x140e37442: or r9, rcx
    r9 = v8212;

    // 0x140e37453: mov r9, r10
    r9 = v8161;

    // 0x140e37456: xor r9, r8
    r9 = v8400;

    // 0x140e3745d: mov rcx, r9
    rcx = v8411;

    // 0x140e37464: mov r10, r9
    r10 = v8411;

    // 0x140e37493: imul rax, rcx
    rax = v8376;

    // 0x140e374b8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8515;

    // 0x140e374de: sub rsi, r13
    rsi = v8572;

    // 0x140e374f7: add r14, r13
    r14 = v8614;

    // 0x140e374fe: add r14, rdi
    r14 = v8622;

    // 0x140e3753b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8031;

    // 0x140e37542: mov rsi, r14
    rsi = v8702;

    // 0x140e37548: mov rcx, r14
    rcx = v8702;

    // 0x140e37559: mov rax, rdi
    rax = v8729;

    // 0x140e37567: mov r9, rdx
    r9 = v8742;

    // 0x140e37579: add r9, r10
    r9 = v8755;

    // 0x140e3757c: mov r10, r9
    r10 = v8770;

    // 0x140e3757f: add r9, rax
    r9 = v8735;

    // 0x140e3758c: mov r13, r9
    r13 = v8780;

    // 0x140e37592: mov rax, r9
    rax = v8780;

    // 0x140e37595: mov rbx, r9
    rbx = v8780;

    // 0x140e37598: add r9, r11
    r9 = v8788;

    // 0x140e3759b: add r13, r13
    r13 = v8792;

    // 0x140e3759e: mov r11, r9
    r11 = v8803;

    // 0x140e375a1: sub r9, r13
    r9 = v8803;

    // 0x140e375cb: imul r15, qword ptr [rbp - 0x10]
    r15 = v8692;

    // 0x140e375f0: mov rdi, rax
    rdi = v8907;

    // 0x140e3764b: mov rax, rdi
    rax = v9079;

    // 0x140e37675: mov rax, qword ptr [rbp - 0xd0]
    rax = v8050;

    // 0x140e3767c: xor rax, rdx
    rax = v9143;

    // 0x140e37683: mov rcx, rax
    rcx = v9154;

    // 0x140e3768a: mov rdi, rax
    rdi = v9154;

    // 0x140e37699: add r13, rsi
    r13 = v9135;

    // 0x140e3769f: mov r8, rdi
    r8 = v9195;

    // 0x140e376a2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7328;

    // 0x140e376a9: mov r11, qword ptr [r10 + 0x88]
    r11 = v2058;

    // 0x140e376ba: mov rdi, r11
    rdi = v9206;

    // 0x140e376bd: xor rdi, rsi
    rdi = t89;

    // 0x140e376c0: imul rdi, rsi
    rdi = t90;

    // 0x140e376c4: mov rcx, rdi
    rcx = v9219;

    // 0x140e376c7: shr rcx, 0x3c
    rcx = t91;

    // 0x140e376cb: mov rax, rdi
    rax = v9219;

    // 0x140e376ce: shr rax, 0x20
    rax = t92;

    // 0x140e376d2: shr rax, cl
    rax = t93;

    // 0x140e376dc: mov r9, r8
    r9 = v9252;

    // 0x140e376e6: xor rax, rdi
    rax = t94;

    // 0x140e376e9: imul rax, rsi
    rax = t95;

    // 0x140e376f7: mov rdi, r11
    rdi = v9206;

    // 0x140e376fa: xor rdi, rsi
    rdi = t96;

    // 0x140e376fd: imul rdi, rsi
    rdi = t97;

    // 0x140e37701: mov rcx, rdi
    rcx = v9294;

    // 0x140e37704: shr rcx, 0x3c
    rcx = t98;

    // 0x140e37708: mov rdx, rdi
    rdx = v9294;

    // 0x140e3770b: shr rdx, 0x20
    rdx = t99;

    // 0x140e3770f: shr rdx, cl
    rdx = t100;

    // 0x140e37712: xor rdx, rdi
    rdx = t101;

    // 0x140e37715: imul rdx, rsi
    rdx = t102;

    // 0x140e37719: xor rdx, rax
    rdx = t103;

    // 0x140e37726: mov rdi, r11
    rdi = v9206;

    // 0x140e37729: xor rdi, rsi
    rdi = t104;

    // 0x140e3772c: imul rdi, rsi
    rdi = t105;

    // 0x140e37730: mov rcx, rdi
    rcx = v9352;

    // 0x140e37733: shr rcx, 0x3c
    rcx = t106;

    // 0x140e37737: mov r8, rdi
    r8 = v9352;

    // 0x140e3773a: shr r8, 0x20
    r8 = t107;

    // 0x140e3773e: shr r8, cl
    r8 = t108;

    // 0x140e3774b: xor rcx, rdx
    rcx = t109;

    // 0x140e3774e: xor r8, rdi
    r8 = t110;

    // 0x140e37751: imul r8, rsi
    r8 = t111;

    // 0x140e37755: xor r8, rax
    r8 = t112;

    // 0x140e37762: xor rdi, r8
    rdi = t113;

    // 0x140e37774: or rdi, rcx
    rdi = t114;

    // 0x140e37777: sete sil
    rsi = t115;

    // 0x140e37785: mov r8, r11
    r8 = v9206;

    // 0x140e37788: xor r8, rdi
    r8 = t116;

    // 0x140e3778b: imul r8, rdi
    r8 = t117;

    // 0x140e3778f: mov rcx, r8
    rcx = v9454;

    // 0x140e37792: shr rcx, 0x3c
    rcx = t118;

    // 0x140e37796: mov r9, r8
    r9 = v9454;

    // 0x140e37799: shr r9, 0x20
    r9 = t119;

    // 0x140e3779d: shr r9, cl
    r9 = t120;

    // 0x140e377a0: mov rcx, r10
    rcx = v9204;

    // 0x140e377a3: mov r10, qword ptr [r10]
    r10 = v6292;

    // 0x140e377ad: mov r10, qword ptr [rcx + 8]
    r10 = v5843;

    // 0x140e377b5: mov r10, qword ptr [rcx + 0x30]
    r10 = v5889;

    // 0x140e377c8: mov r10, qword ptr [rcx + 0x50]
    r10 = v5920;

    // 0x140e377d3: mov r10, qword ptr [rcx + 0xe8]
    r10 = v6402;

    // 0x140e377e1: mov r10, qword ptr [rcx + 0x150]
    r10 = v6968;

    // 0x140e377ef: mov r10, qword ptr [rcx + 0x158]
    r10 = v6632;

    // 0x140e377fd: mov r10, qword ptr [rcx + 0x170]
    r10 = v6640;

    // 0x140e37815: mov r10, qword ptr [rbp - 0x60]
    r10 = v7487;

    // 0x140e37819: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7517;

    // 0x140e37821: xor r9, r8
    r9 = t121;

    // 0x140e37824: imul r9, rdi
    r9 = t122;

    // 0x140e37828: xor r9, rax
    r9 = t123;

    // 0x140e37842: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7577;

    // 0x140e37846: mov rax, qword ptr [rax + rcx]
    rax = v9606;

    // 0x140e3785b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7637;

    // 0x140e3785f: mov rax, qword ptr [rax + rcx]
    rax = v9606;

    // 0x140e37874: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7697;

    // 0x140e37878: mov r15, qword ptr [rax + rcx]
    r15 = v9606;

    // 0x140e37886: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7757;

    // 0x140e3788d: mov rax, qword ptr [rax + rcx]
    rax = v9606;

    // 0x140e37898: mov rax, qword ptr [rbp - 0x88]
    rax = v8248;

    // 0x140e3789f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8275;

    // 0x140e378ab: mov rax, qword ptr [rbp - 0x80]
    rax = v8292;

    // 0x140e378af: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8319;

    // 0x140e378bc: sete al
    rax = t124;

    // 0x140e378bf: and eax, esi
    rax = t125;

    // 0x140e378c1: mov r8, rax
    r8 = v9732;

    // 0x140e378ce: mov rdi, r10
    rdi = v9725;

    // 0x140e378d1: xor rdi, rax
    rdi = v9741;

    // 0x140e378d8: mov rcx, rdi
    rcx = v9752;

    // 0x140e378df: mov rsi, rdi
    rsi = v9752;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    r8 = t126;

    // 0x140e378ed: mov r9, r8
    r9 = v9782;

    // 0x140e37905: mov rdi, r10
    rdi = v9725;

    // 0x140e37908: xor rdi, rax
    rdi = v9813;

    // 0x140e3790f: mov rcx, rdi
    rcx = v9824;

    // 0x140e37916: mov r8, rdi
    r8 = v9824;

    // 0x140e37937: mov rbx, rax
    rbx = v9873;

    // 0x140e3794b: mov rdi, r10
    rdi = v9725;

    // 0x140e3794e: xor rdi, rax
    rdi = v9893;

    // 0x140e37955: mov rcx, rdi
    rcx = v9904;

    // 0x140e3795c: mov r8, rdi
    r8 = v9904;

    // 0x140e37981: imul rdx, r9
    rdx = t127;

    // 0x140e37985: mov rax, qword ptr [rbp - 0xa0]
    rax = v7367;

    // 0x140e37996: mov r14, rax
    r14 = v9975;

    // 0x140e37999: mov r12, qword ptr [rbp - 0x10]
    r12 = v7809;

    // 0x140e379ae: sub rax, rdx
    rax = t128;

    // 0x140e379b1: imul rax, rcx
    rax = v10016;

    // 0x140e379b5: mov rcx, rbx
    rcx = v9880;

    // 0x140e379c8: mov r8, r10
    r8 = v9725;

    // 0x140e379d2: xor r8, rdi
    r8 = v10039;

    // 0x140e379d9: mov rcx, r8
    rcx = v10061;

    // 0x140e379e0: mov r9, r8
    r9 = v10061;

    // 0x140e379f1: mov rcx, r12
    rcx = v9994;

    // 0x140e37a1b: mov r9, rdi
    r9 = v10143;

    // 0x140e37a2c: mov r8, r10
    r8 = v9725;

    // 0x140e37a2f: xor r8, rdi
    r8 = v10163;

    // 0x140e37a36: mov rcx, r8
    rcx = v10174;

    // 0x140e37a3d: mov r10, r8
    r10 = v10174;

    // 0x140e37a58: add rax, rdx
    rax = t129;

    // 0x140e37a5b: mov rcx, r10
    rcx = v10214;

    // 0x140e37a5e: sub rcx, rax
    rcx = t130;

    // 0x140e37a6b: add rdi, rcx
    rdi = t131;

    // 0x140e37a7c: mov r8, r15
    r8 = v9685;

    // 0x140e37a86: mov rcx, r8
    rcx = v10275;

    // 0x140e37a8d: mov rdx, r8
    rdx = v10275;

    // 0x140e37a97: add rdi, rax
    rdi = v10232;

    // 0x140e37aab: mov r8, r15
    r8 = v9685;

    // 0x140e37ab5: mov rcx, r8
    rcx = v10334;

    // 0x140e37abc: mov rsi, r8
    rsi = v10334;

    // 0x140e37add: mov rbx, rax
    rbx = v10383;

    // 0x140e37af1: mov rdx, r15
    rdx = v9685;

    // 0x140e37afb: mov rcx, rdx
    rcx = v10414;

    // 0x140e37b02: mov r8, rdx
    r8 = v10414;

    // 0x140e37b09: shr r8, cl
    r8 = v10429;

    // 0x140e37b2d: mov r12, r14
    r12 = v9992;

    // 0x140e37b30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7416;

    // 0x140e37b40: sub rdx, rdi
    rdx = t132;

    // 0x140e37b4e: mov rax, rbx
    rax = v10390;

    // 0x140e37b63: mov r9, r15
    r9 = v9685;

    // 0x140e37b66: mov rbx, r15
    rbx = v9685;

    // 0x140e37b77: mov rcx, r9
    rcx = v10563;

    // 0x140e37b7e: mov r10, r9
    r10 = v10563;

    // 0x140e37bb3: mov r15, rcx
    r15 = v10636;

    // 0x140e37bc4: mov r8, rbx
    r8 = v10543;

    // 0x140e37bce: mov rcx, r8
    rcx = v10667;

    // 0x140e37bd5: mov r9, r8
    r9 = v10667;

    // 0x140e37bdc: shr r9, cl
    r9 = v10682;

    // 0x140e37bed: mov rax, r9
    rax = v10707;

    // 0x140e37bf0: sub rax, rdi
    rax = t133;

    // 0x140e37bf3: sub rax, rdx
    rax = v10727;

    // 0x140e37c00: add r9, rax
    r9 = t134;

    // 0x140e37c0d: mov r8, r11
    r8 = v9206;

    // 0x140e37c10: xor r8, rax
    r8 = t135;

    // 0x140e37c13: imul r8, rax
    r8 = t136;

    // 0x140e37c17: mov rcx, r8
    rcx = v10764;

    // 0x140e37c1a: shr rcx, 0x3c
    rcx = t137;

    // 0x140e37c1e: mov rsi, r8
    rsi = v10764;

    // 0x140e37c21: shr rsi, 0x20
    rsi = t138;

    // 0x140e37c25: shr rsi, cl
    rsi = t139;

    // 0x140e37c32: mov rbx, r11
    rbx = v9206;

    // 0x140e37c35: xor rbx, r10
    rbx = t140;

    // 0x140e37c38: imul rbx, r10
    rbx = t141;

    // 0x140e37c3c: mov rcx, rbx
    rcx = v10804;

    // 0x140e37c3f: shr rcx, 0x3c
    rcx = t142;

    // 0x140e37c43: mov r14, rbx
    r14 = v10804;

    // 0x140e37c46: shr r14, 0x20
    r14 = t143;

    // 0x140e37c4a: shr r14, cl
    r14 = t144;

    // 0x140e37c4d: xor rsi, r8
    rsi = t145;

    // 0x140e37c50: imul rsi, rax
    rsi = t146;

    // 0x140e37c54: xor r14, rbx
    r14 = t147;

    // 0x140e37c57: imul r14, r10
    r14 = t148;

    // 0x140e37c5b: xor r14, rsi
    r14 = t149;

    // 0x140e37c68: xor rax, r14
    rax = t150;

    // 0x140e37c75: mov r10, r11
    r10 = v9206;

    // 0x140e37c78: xor r10, r8
    r10 = t151;

    // 0x140e37c7b: imul r10, r8
    r10 = t152;

    // 0x140e37c7f: mov rcx, r10
    rcx = v10882;

    // 0x140e37c82: shr rcx, 0x3c
    rcx = t153;

    // 0x140e37c86: mov rbx, r10
    rbx = v10882;

    // 0x140e37c89: shr rbx, 0x20
    rbx = t154;

    // 0x140e37c8d: shr rbx, cl
    rbx = t155;

    // 0x140e37c90: xor rbx, r10
    rbx = t156;

    // 0x140e37c93: imul rbx, r8
    rbx = t157;

    // 0x140e37c97: xor rbx, rsi
    rbx = t158;

    // 0x140e37ca4: xor r8, rbx
    r8 = t159;

    // 0x140e37cb1: mov rbx, r11
    rbx = v9206;

    // 0x140e37cb4: xor rbx, r10
    rbx = t160;

    // 0x140e37cb7: imul rbx, r10
    rbx = t161;

    // 0x140e37cbb: mov rcx, rbx
    rcx = v10949;

    // 0x140e37cbe: shr rcx, 0x3c
    rcx = t162;

    // 0x140e37cc2: mov r14, rbx
    r14 = v10949;

    // 0x140e37cc5: shr r14, 0x20
    r14 = t163;

    // 0x140e37cc9: shr r14, cl
    r14 = t164;

    // 0x140e37ccc: or r8, rax
    r8 = t165;

    // 0x140e37ccf: xor r14, rbx
    r14 = t166;

    // 0x140e37cd2: imul r14, r10
    r14 = t167;

    // 0x140e37cd6: xor r14, rsi
    r14 = t168;

    // 0x140e37ce3: xor rcx, r14
    rcx = t169;

    // 0x140e37cea: mov r15, r12
    r15 = v10483;

    // 0x140e37cf0: mov r14, qword ptr [rbp - 0x28]
    r14 = v7395;

    // 0x140e37cfb: add r12, rdi
    r12 = v10304;

    // 0x140e37d08: sub rax, r12
    rax = t170;

    // 0x140e37d17: or rcx, r8
    rcx = t171;

    // 0x140e37d1f: sete cl
    rcx = t172;

    // 0x140e37d25: mov rbx, rcx
    rbx = v11077;

    // 0x140e37d36: mov r10, r11
    r10 = v9206;

    // 0x140e37d39: xor r10, r8
    r10 = t173;

    // 0x140e37d3c: imul r10, r8
    r10 = t174;

    // 0x140e37d40: mov rcx, r10
    rcx = v11108;

    // 0x140e37d43: shr rcx, 0x3c
    rcx = t175;

    // 0x140e37d47: mov r14, r10
    r14 = v11108;

    // 0x140e37d4a: shr r14, 0x20
    r14 = t176;

    // 0x140e37d4e: shr r14, cl
    r14 = t177;

    // 0x140e37d51: xor r14, r10
    r14 = t178;

    // 0x140e37d54: imul r14, r8
    r14 = t179;

    // 0x140e37d58: xor r14, rsi
    r14 = t180;

    // 0x140e37d5f: mov rcx, r14
    rcx = v11148;

    // 0x140e37d62: sub rcx, rdi
    rcx = t181;

    // 0x140e37d65: sub rcx, rdx
    rcx = v11168;

    // 0x140e37d68: sub rcx, r9
    rcx = v11176;

    // 0x140e37d6b: sub rcx, rax
    rcx = v11184;

    // 0x140e37d78: add rdx, rcx
    rdx = t182;

    // 0x140e37d7b: add r12, qword ptr [rbp - 0xb0]
    r12 = t183;

    // 0x140e37d82: add r12, rax
    r12 = v11210;

    // 0x140e37d89: add r12, rdx
    r12 = v11218;

    // 0x140e37d98: mov ecx, r11d
    rcx = t184;

    // 0x140e37d9b: and ecx, esi
    rcx = t185;

    // 0x140e37d9d: add ecx, ecx
    rcx = t186;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    r8 = t187;

    // 0x140e37da8: and r8d, eax
    r8 = t188;

    // 0x140e37dab: neg ecx
    rcx = t189;

    // 0x140e37dad: lea edx, [r11 + rcx]
    rdx = t190;

    // 0x140e37db1: add edx, 0x457c7
    rdx = t191;

    // 0x140e37db7: and edx, eax
    rdx = t192;

    // 0x140e37db9: mov rdi, r11
    rdi = v9206;

    // 0x140e37dbc: shr rdi, 0x17
    rdi = t193;

    // 0x140e37dc0: mov rcx, r11
    rcx = v9206;

    // 0x140e37dc3: shr rcx, 0x16
    rcx = t194;

    // 0x140e37dc7: and ecx, 0x3481c0
    rcx = t195;

    // 0x140e37dd2: setb bl
    rbx = t196;

    // 0x140e37dda: seta sil
    rsi = t197;

    // 0x140e37de8: mov r9, qword ptr [rbp - 0x40]
    r9 = v8634;

    // 0x140e37df0: add edi, ebx
    rdi = t198;

    // 0x140e37df8: lea r9d, [rdi + r10]
    r9 = t199;

    // 0x140e37dfc: mov r8d, r9d
    r8 = t199;

    // 0x140e37dff: and r8d, eax
    r8 = t200;

    // 0x140e37e02: sub r9d, ecx
    r9 = t201;

    // 0x140e37e05: sub r9d, esi
    r9 = t202;

    // 0x140e37e08: and eax, r9d
    rax = t203;

    // 0x140e37e0b: shl r9, 0x17
    r9 = t204;

    // 0x140e37e0f: or rdx, r9
    rdx = t205;

    // 0x140e37e19: mov r9, r11
    r9 = v9206;

    // 0x140e37e1c: shr r9, 0x2e
    r9 = t206;

    // 0x140e37e20: shr r11, 0x2d
    r11 = t207;

    // 0x140e37e24: and r11d, 0x22c24
    r11 = t208;

    // 0x140e37e31: setb r13b
    r13 = t209;

    // 0x140e37e3e: sete r14b
    r14 = t210;

    // 0x140e37e42: and r14d, ebx
    r14 = t211;

    // 0x140e37e45: or r14d, r13d
    r14 = t212;

    // 0x140e37e48: or ecx, esi
    rcx = t213;

    // 0x140e37e4a: neg ecx
    rcx = t214;

    // 0x140e37e54: sete dil
    rdi = t215;

    // 0x140e37e58: and edi, esi
    rdi = t216;

    // 0x140e37e5f: seta cl
    rcx = t217;

    // 0x140e37e62: or ecx, edi
    rcx = t218;

    // 0x140e37e64: or ecx, r11d
    rcx = t219;

    // 0x140e37e67: add r14d, r9d
    r14 = t220;

    // 0x140e37e6a: sub r14d, ecx
    r14 = t221;

    // 0x140e37e77: and rdx, rax
    rdx = t222;

    // 0x140e37e7a: add r14d, 0x11612
    r14 = t223;

    // 0x140e37e81: shl r14, 0x2e
    r14 = t224;

    // 0x140e37e85: or rdx, r14
    rdx = t225;

    // 0x140e37e88: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9498;

    // 0x140e37e8c: sub rcx, rdx
    rcx = t226;

    // 0x140e37e8f: mov rax, rcx
    rax = v11662;

    // 0x140e37e92: mov rsi, rcx
    rsi = v11662;

    // 0x140e37e95: imul rax, qword ptr [rbp - 0x58]
    rax = t227;

    // 0x140e37e9a: add rdx, rax
    rdx = t228;

    // 0x140e37e9d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10143;

    // 0x140e37ea1: or rcx, qword ptr [rbp - 0x60]
    rcx = v9996;

    // 0x140e37ea5: mov rdi, rcx
    rdi = v11688;

    // 0x140e37eb5: mov r11, qword ptr [rbp - 0x18]
    r11 = v9708;

    // 0x140e37ebc: sub r11, rdx
    r11 = t229;

    // 0x140e37ebf: imul r11, rdi
    r11 = v11734;

    // 0x140e37ec3: add rax, r11
    rax = t230;

    // 0x140e37ec6: sub rsi, rax
    rsi = t231;

    // 0x140e37ec9: mov rax, qword ptr [rbp - 0x20]
    rax = v10636;

    // 0x140e37ecd: or rax, qword ptr [rbp - 0x10]
    rax = v10504;

    // 0x140e37ed9: mov rax, qword ptr [rbp - 0xc0]
    rax = v9576;

    // 0x140e37ee0: sub rax, rdx
    rax = t232;

    // 0x140e37ee3: sub rax, rsi
    rax = v11788;

    // 0x140e37ee6: sub rax, r11
    rax = t233;

    // 0x140e37ee9: add r11, rdx
    r11 = t234;

    // 0x140e37eec: add r11, rsi
    r11 = v11812;

    // 0x140e37eef: mov r15, qword ptr [rbp - 0x28]
    r15 = v11077;

    // 0x140e37ef3: or r15, qword ptr [rbp - 0x48]
    r15 = v11049;

    // 0x140e37efb: add r11, rax
    r11 = v11820;

    // 0x140e37f03: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9206;

    // 0x140e37f0a: mov eax, r9d
    rax = t235;

    // 0x140e37f0d: and eax, edx
    rax = t236;

    // 0x140e37f0f: add eax, eax
    rax = t237;

    // 0x140e37f11: lea esi, [r9 + rdx]
    rsi = t238;

    // 0x140e37f1b: and esi, r13d
    rsi = t239;

    // 0x140e37f1e: neg eax
    rax = t240;

    // 0x140e37f20: lea r8d, [r9 + rax]
    r8 = t241;

    // 0x140e37f24: add r8d, 0x82a8c
    r8 = t242;

    // 0x140e37f2b: and r8d, r13d
    r8 = t243;

    // 0x140e37f2e: mov rdi, r9
    rdi = v11851;

    // 0x140e37f31: shr rdi, 0x1a
    rdi = t244;

    // 0x140e37f35: mov rcx, r9
    rcx = v11851;

    // 0x140e37f38: shr rcx, 0x19
    rcx = t245;

    // 0x140e37f3c: and ecx, 0x8860ba
    rcx = t246;

    // 0x140e37f47: setb r12b
    r12 = t247;

    // 0x140e37f50: seta dl
    rdx = t248;

    // 0x140e37f53: add edi, r12d
    rdi = t249;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    r10 = t250;

    // 0x140e37f5f: mov r14d, r10d
    r14 = t250;

    // 0x140e37f62: sub r10d, ecx
    r10 = t251;

    // 0x140e37f65: sub r10d, edx
    r10 = t252;

    // 0x140e37f68: mov esi, r10d
    rsi = t252;

    // 0x140e37f6b: shl r10, 0x1a
    r10 = t253;

    // 0x140e37f6f: or r8, r10
    r8 = t254;

    // 0x140e37f72: and r14d, r13d
    r14 = t255;

    // 0x140e37f75: and esi, r13d
    rsi = t256;

    // 0x140e37f78: mov r13, r9
    r13 = v11851;

    // 0x140e37f7b: shr r13, 0x34
    r13 = t257;

    // 0x140e37f7f: mov r10, r9
    r10 = v11851;

    // 0x140e37f82: shr r10, 0x33
    r10 = t258;

    // 0x140e37f86: and r10d, 0x7c8
    r10 = t259;

    // 0x140e37f95: sete al
    rax = t260;

    // 0x140e37f98: and eax, r12d
    rax = t261;

    // 0x140e37fa0: setb dil
    rdi = t262;

    // 0x140e37fa4: or edi, eax
    rdi = t263;

    // 0x140e37fa8: or ecx, edx
    rcx = t264;

    // 0x140e37faa: sete al
    rax = t265;

    // 0x140e37fad: and eax, edx
    rax = t266;

    // 0x140e37fb4: seta cl
    rcx = t267;

    // 0x140e37fb7: or ecx, eax
    rcx = t268;

    // 0x140e37fb9: or ecx, r10d
    rcx = t269;

    // 0x140e37fbc: add edi, r13d
    rdi = t270;

    // 0x140e37fbf: sub edi, ecx
    rdi = t271;

    // 0x140e37fc1: add edi, 0x3e4
    rdi = t272;

    // 0x140e37fc7: shl rdi, 0x34
    rdi = t273;

    // 0x140e37fd5: and r8, rax
    r8 = t274;

    // 0x140e37fd8: or r8, rdi
    r8 = t275;

    // 0x140e37fdb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v10119;

    // 0x140e37fe9: mov r13, qword ptr [rbp - 0x10]
    r13 = v10504;

    // 0x140e37fed: or r13, r15
    r13 = v11830;

    // 0x140e37ff0: or r13, qword ptr [rbp - 0x20]
    r13 = v10636;

    // 0x140e37ff8: mov dil, byte ptr [rbp - 0x70]
    rdi = t276;

    // 0x140e37ffc: mov eax, edi
    rax = t277;

    // 0x140e38001: or al, bl
    rax = t278;

    // 0x140e3800f: setne al
    rax = t279;

    // 0x140e38012: mov r10, qword ptr [rbp - 0xf8]
    r10 = v10612;

    // 0x140e38020: or al, bl
    rax = t279;

    // 0x140e38027: or rdx, r13
    rdx = v12242;

    // 0x140e3802a: mov rax, qword ptr [rbp - 0xa8]
    rax = v9511;

    // 0x140e38031: sub rax, r8
    rax = t280;

    // 0x140e38038: add rax, r8
    rax = v12217;

    // 0x140e38042: mov r13, qword ptr [rbp - 0x30]
    r13 = v9524;

    // 0x140e38046: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9691;

    // 0x140e38056: or dil, bl
    rdi = t281;

    // 0x140e38060: setne al
    rax = t282;

    // 0x140e38063: or al, bl
    rax = t282;

    // 0x140e38065: and al, dil
    rax = t282;

    // 0x140e3806b: or rax, r15
    rax = v12403;

    // 0x140e3806e: mov rdi, r13
    rdi = v12363;

    // 0x140e38071: imul rdi, rax
    rdi = v12412;

    // 0x140e38075: mov r10, rax
    r10 = v12405;

    // 0x140e38086: sub r8, r9
    r8 = t283;

    // 0x140e38089: imul r8, qword ptr [rbp - 0x40]
    r8 = v12450;

    // 0x140e3808e: mov r13, qword ptr [rbp - 0x108]
    r13 = v9685;

    // 0x140e38095: sub r13, r9
    r13 = t284;

    // 0x140e38098: sub r13, r8
    r13 = t285;

    // 0x140e380a0: add r13, r8
    r13 = v12458;

    // 0x140e380a3: add r9, r13
    r9 = t286;

    // 0x140e380a6: neg r13
    r13 = t287;

    // 0x140e380ad: add r13, r9
    r13 = v12492;

    // 0x140e380b0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9708;

    // 0x140e380b4: mov r14, rdi
    r14 = v12520;

    // 0x140e380d6: mov r9, rdi
    r9 = v12520;

    // 0x140e380df: or rsi, r8
    rsi = v12560;

    // 0x140e380e2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9537;

    // 0x140e380e9: sub rdi, r9
    rdi = v12585;

    // 0x140e380ec: imul rdi, r10
    rdi = v12587;

    // 0x140e380f0: add rdi, r9
    rdi = v12595;

    // 0x140e38156: mov rax, qword ptr [rbp - 0xf0]
    rax = v11230;

    // 0x140e3815d: lea rax, [r8 + rax - 0x216af]
    rax = t288;

    // 0x140e38169: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7328;

    // 0x140e38179: mov rax, qword ptr [rbp - 0xa8]
    rax = v12340;

    // 0x140e38185: mov rax, qword ptr [rbp - 0x30]
    rax = v12431;

    // 0x140e381b4: or rsi, r9
    rsi = v12854;

    // 0x140e381b7: mov r8, qword ptr [rbp - 0x138]
    r8 = v9550;

    // 0x140e381be: sub r8, rsi
    r8 = v12868;

    // 0x140e381c5: add r8, rsi
    r8 = v12861;

    // 0x140e381e1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8031;

    // 0x140e381eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10143;

    // 0x140e381ef: or rcx, rbx
    rcx = v12920;

    // 0x140e38200: mov r10, r9
    r10 = v12912;

    // 0x140e38207: sub rdx, rcx
    rdx = v12929;

    // 0x140e3820a: mov r8, rdx
    r8 = v12939;

    // 0x140e38210: mov r14, qword ptr [rbp - 0x140]
    r14 = v9563;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    r9 = t289;

    // 0x140e3821e: add r9, r8
    r9 = t290;

    // 0x140e3822b: add rcx, rsi
    rcx = v12903;

    // 0x140e3822e: mov r13, qword ptr [rbp - 0x38]
    r13 = v11764;

    // 0x140e38236: sub r8, r9
    r8 = v12972;

    // 0x140e38239: sub rdx, r9
    rdx = v12980;

    // 0x140e3823c: add rcx, r9
    rcx = v12988;

    // 0x140e3823f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11049;

    // 0x140e38247: sub rdx, r8
    rdx = v13010;

    // 0x140e3824a: add rcx, r8
    rcx = v13018;

    // 0x140e3825a: mov r15, qword ptr [rbp - 0x28]
    r15 = v11077;

    // 0x140e3826c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8050;

    // 0x140e38273: mov r10, r11
    r10 = v13066;

    // 0x140e38276: xor r10, r9
    r10 = v13064;

    // 0x140e3827d: mov rcx, r10
    rcx = v13077;

    // 0x140e38284: mov rsi, r10
    rsi = v13077;

    // 0x140e3828b: shr rsi, cl
    rsi = v13092;

    // 0x140e3828e: add r8, rdx
    r8 = v13050;

    // 0x140e382aa: mov r9, r11
    r9 = v13066;

    // 0x140e382ad: xor r9, rdx
    r9 = v13136;

    // 0x140e382b4: mov rcx, r9
    rcx = v13147;

    // 0x140e382bb: mov r8, r9
    r8 = v13147;

    // 0x140e382c2: shr r8, cl
    r8 = v13162;

    // 0x140e382ea: sub rsi, r14
    rsi = t291;

    // 0x140e382f7: add rdx, rsi
    rdx = t292;

    // 0x140e382fa: mov r10, qword ptr [rbp - 0x58]
    r10 = v9782;

    // 0x140e382fe: imul rdx, r10
    rdx = t293;

    // 0x140e3830c: imul rcx, r14
    rcx = t294;

    // 0x140e38310: sub rcx, rdx
    rcx = t295;

    // 0x140e38313: mov rax, qword ptr [rbp - 0x40]
    rax = v11688;

    // 0x140e38317: imul rcx, rax
    rcx = v13239;

    // 0x140e3831b: lea rsi, [rdx + r14]
    rsi = t296;

    // 0x140e3831f: add rdx, rcx
    rdx = t297;

    // 0x140e38322: neg rdx
    rdx = t298;

    // 0x140e38325: mov r8, rdx
    r8 = v13263;

    // 0x140e38328: sub r8, r14
    r8 = t299;

    // 0x140e3832b: add r8, qword ptr [rbp - 0x148]
    r8 = t300;

    // 0x140e3833c: imul r9, r14
    r9 = t301;

    // 0x140e38340: add rcx, rsi
    rcx = t302;

    // 0x140e38347: sub rdx, r8
    rdx = v13263;

    // 0x140e3834a: add rcx, r8
    rcx = v13295;

    // 0x140e3834d: add r9, rdx
    r9 = t303;

    // 0x140e38354: mov r14, rdi
    r14 = v13026;

    // 0x140e38357: sub r9, rdx
    r9 = v13323;

    // 0x140e3835a: add rcx, rdx
    rcx = v13315;

    // 0x140e38361: add rcx, r9
    rcx = v13345;

    // 0x140e3836c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9576;

    // 0x140e38373: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9668;

    // 0x140e3837a: sub rcx, rdx
    rcx = t304;

    // 0x140e3837d: imul rcx, qword ptr [rbp - 0x98]
    rcx = v13380;

    // 0x140e38385: add rcx, rdx
    rcx = t305;

    // 0x140e3839a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7367;

    // 0x140e383aa: mov r8, qword ptr [rbp - 0x160]
    r8 = v9589;

    // 0x140e383b1: mov rsi, r8
    rsi = v13437;

    // 0x140e383b4: and rsi, 0xffffffffffffff00
    rsi = t306;

    // 0x140e383be: or rdx, rsi
    rdx = t307;

    // 0x140e383c1: sub r8, rdx
    r8 = t308;

    // 0x140e383c4: mov rsi, r10
    rsi = v13227;

    // 0x140e383c7: mov r11, r10
    r11 = v13227;

    // 0x140e383ca: imul rsi, r8
    rsi = t309;

    // 0x140e383ce: mov r10, qword ptr [rbp - 0x88]
    r10 = v9725;

    // 0x140e383d5: mov rdi, r10
    rdi = v13473;

    // 0x140e383d8: sub rdi, rdx
    rdi = t310;

    // 0x140e383db: sub rdi, rsi
    rdi = t311;

    // 0x140e383de: imul rdi, rax
    rdi = v13485;

    // 0x140e383e2: add rdx, rsi
    rdx = t312;

    // 0x140e383e5: sub r8, rsi
    r8 = t313;

    // 0x140e383e8: add rdx, rdi
    rdx = t314;

    // 0x140e383eb: sub r8, rdi
    r8 = t315;

    // 0x140e383f3: add r8, rdx
    r8 = v13513;

    // 0x140e383fe: mov r8, qword ptr [rbp - 0x168]
    r8 = v9252;

    // 0x140e38405: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9485;

    // 0x140e38421: mov rdi, r10
    rdi = v13473;

    // 0x140e38427: sub rdi, rsi
    rdi = v13574;

    // 0x140e3842a: mov r10, rdi
    r10 = v13582;

    // 0x140e3843a: add r8, rsi
    r8 = v13552;

    // 0x140e3843d: mov r10, qword ptr [rbp - 0x78]
    r10 = v11148;

    // 0x140e38441: sub r10, r8
    r10 = t316;

    // 0x140e38448: sub r10, rdi
    r10 = v13612;

    // 0x140e38455: add r8, r10
    r8 = t317;

    // 0x140e38458: add rsi, rdx
    rsi = v13556;

    // 0x140e3845b: add rsi, rdi
    rsi = v13642;

    // 0x140e3846f: add rdx, r8
    rdx = v13660;

    // 0x140e3847a: mov rsi, r9
    rsi = v13554;

    // 0x140e38480: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10214;

    // 0x140e384ab: add rcx, rdx
    rcx = v13731;

    // 0x140e384c9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7811;

    // 0x140e384e0: add rdx, rcx
    rdx = v13788;

    // 0x140e384ed: mov r9, r11
    r9 = v13467;

    // 0x140e384f0: imul rcx, r11
    rcx = t318;

    // 0x140e38506: add rdx, rcx
    rdx = t319;

    // 0x140e38509: imul rdx, qword ptr [rbp - 0x60]
    rdx = v13825;

    // 0x140e3850e: sub rcx, rdx
    rcx = t320;

    // 0x140e3851b: add rsi, rcx
    rsi = t321;

    // 0x140e38522: sub rcx, rsi
    rcx = v13837;

    // 0x140e3852f: add rdi, rcx
    rdi = t322;

    // 0x140e38536: sub rcx, rdi
    rcx = v13859;

    // 0x140e38543: add r8, rcx
    r8 = t323;

    // 0x140e38554: imul r9, rax
    r9 = t324;

    // 0x140e38558: sub rcx, r8
    rcx = v13881;

    // 0x140e3855b: add rcx, rax
    rcx = t325;

    // 0x140e38562: add r9, r10
    r9 = t326;

    // 0x140e38565: add r9, rdx
    r9 = t327;

    // 0x140e38568: add r9, rsi
    r9 = v13937;

    // 0x140e3856b: add r9, rdi
    r9 = v13945;

    // 0x140e3856e: add r9, r8
    r9 = v13953;

    // 0x140e38571: add r9, rcx
    r9 = v13961;

    // 0x140e3857e: add rcx, r9
    rcx = t328;

    // 0x140e38581: add rcx, qword ptr [rbp - 0x18]
    rcx = t329;

    // 0x140e3858c: pop rbp
    rbp = v7338;

    // 0x1403998ba: mov rsp, r12
    rsp = v12757;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11841;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12781;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12794;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12599;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12512;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12882;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13106;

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
    rbx = v13357;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13392;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13533;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14027;

    // 0x14014ff7b: mov rax, rcx
    rax = v14021;

    // 0x14014ff88: mov r10, rsi
    r10 = v14155;

    // 0x14014ff8b: imul r10, r8
    r10 = t330;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14163;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t331;

    // 0x14014ff96: mov rcx, r10
    rcx = v14163;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t332;

    // 0x14014ff9d: shr rbx, cl
    rbx = t333;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14077;

    // 0x14014ffa3: xor rbx, r10
    rbx = t334;

    // 0x14014ffa6: imul rbx, r8
    rbx = t335;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t336;

    // 0x14014ffad: shl rax, 0x30
    rax = t337;

    // 0x14014ffb1: or rax, r9
    rax = v14212;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t338;

    // 0x14014ffc9: neg rcx
    rcx = t339;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t340;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t341;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t342;

    // 0x14014fff8: imul rdx, rbx
    rdx = t343;

    // 0x140150003: sub r9, rdx
    r9 = t344;

    // 0x140150006: mov rdx, rax
    rdx = v14219;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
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
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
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
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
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
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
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
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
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

    // 0x1403ed7af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d8d9b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d8d9c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14253933b: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14253934e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1425393f3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v2963;

    // 0x14253943b: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3050;

    // 0x142539486: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14253948d: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3154;

    // 0x14253949e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3171;

    // 0x1425394b7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x87f1fc36913d881b;

    // 0x1425394be: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3212;

    // 0x1425394cf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x87f1fc36913d881c;

    // 0x1425394d6: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3242;

    // 0x14253957a: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1425395e1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142539620: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x5bdad83f68050c12;

    // 0x142539627: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3636;

    // 0x14253964f: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3705;

    // 0x142539670: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x14253968f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3773;

    // 0x1425396b0: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3810;

    // 0x14253978a: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4065;

    // 0x1425397e3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8bf352730feb15ef;

    // 0x142539812: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4226;

    // 0x142539820: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4255;

    // 0x142539875: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4360;

    // 0x142539881: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4380;

    // 0x142539907: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4542;

    // 0x14253991e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x70d3ac3c8fa8531c;

    // 0x142539961: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd9e7a4e750539326;

    // 0x1425399a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe62221170e686a1f;

    // 0x1425399b2: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4753;

    // 0x1425399e5: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4824;

    // 0x142539ad7: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5102;

    // 0x142539af3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5017;

    // 0x142539b26: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x268f97dbcaf53d6b;

    // 0x142539b66: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v5276;

    // 0x142539b94: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5348;

    // 0x142539bb8: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5220;

    // 0x142539bbf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5418;

    // 0x142539c06: and edi, 0xb7e2f2
    *(bytes<0>*)<sym> = t429;

    // 0x142539c0e: cmp rcx, rsi
    *(bytes<0>*)<sym> = t430;

    // 0x142539c14: or ebx, edi
    *(bytes<0>*)<sym> = t431;

    // 0x142539c16: cmp rsi, rdx
    *(bytes<0>*)<sym> = t432;

    // 0x142539c19: adc eax, 0
    *(bytes<0>*)<sym> = t433;

    // 0x142539c1c: sub eax, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x142539c1e: add eax, 0xffdbf179
    *(bytes<0>*)<sym> = t435;

    // 0x142539ccd: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v5778;

    // 0x142539ce0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5821;

    // 0x142539d23: mov edi, r14d
    *(bytes<0>*)<sym> = t436;

    // 0x142539d26: and edi, edx
    *(bytes<0>*)<sym> = t437;

    // 0x142539d2d: mov ecx, r14d
    *(bytes<0>*)<sym> = t436;

    // 0x142539d30: and ecx, eax
    *(bytes<0>*)<sym> = t438;

    // 0x142539d32: add ecx, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x142539d34: add eax, r14d
    *(bytes<0>*)<sym> = t440;

    // 0x142539d37: and eax, edx
    *(bytes<0>*)<sym> = t441;

    // 0x142539d39: neg ecx
    *(bytes<0>*)<sym> = t442;

    // 0x142539d3b: lea r8d, [r14 + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x142539d3f: add r8d, 0x9c62860
    *(bytes<0>*)<sym> = t444;

    // 0x142539d4b: and r8d, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x142539d55: mov edx, esi
    *(bytes<0>*)<sym> = t446;

    // 0x142539d57: and edx, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x142539d59: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = t448;
    *(uint8_t*)0x7fff001fedee = t449;
    *(uint8_t*)0x7fff001feded = t450;
    *(uint8_t*)0x7fff001fedec = t451;
    *(uint32_t*)0x7fff001fedec = v6023;

    // 0x142539d63: and r9d, 0x15d0e48e
    *(bytes<0>*)<sym> = t452;

    // 0x142539d6c: cmp r8d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x142539d82: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v6074;

    // 0x142539d8e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v6087;

    // 0x142539d9a: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t468;
    *(uint8_t*)0x7fff001fee2e = t469;
    *(uint8_t*)0x7fff001fee2d = t470;
    *(uint8_t*)0x7fff001fee2c = t471;
    *(uint8_t*)0x7fff001fee2b = t472;
    *(uint8_t*)0x7fff001fee2a = t473;
    *(uint8_t*)0x7fff001fee29 = t474;
    *(uint64_t*)0x7fff001fee28 = v6100;

    // 0x142539db6: mov qword ptr [r12 + r13], r15
    *(uint64_t*)0x7fff001fed40 = v6117;

    // 0x142539dba: cmp eax, edi
    *(bytes<0>*)<sym> = t475;

    // 0x142539dbc: adc esi, 0x1ae87247
    *(bytes<0>*)<sym> = t476;

    // 0x142539dc4: sub edi, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x142539dc7: sub edi, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x142539dd7: and eax, edi
    *(bytes<0>*)<sym> = t479;

    // 0x142539dd9: and esi, edi
    *(bytes<0>*)<sym> = t480;

    // 0x142539dea: or r9d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x142539ded: neg r9d
    *(bytes<0>*)<sym> = t482;

    // 0x142539df0: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t483;

    // 0x142539dfe: cmp eax, esi
    *(bytes<0>*)<sym> = t484;

    // 0x142539e08: cmp esi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t485;

    // 0x142539e13: mov qword ptr [r14], rcx
    *(uint64_t*)0x7fff001fee40 = v6292;

    // 0x142539e16: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v5843;

    // 0x142539e1a: mov qword ptr [r14 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v5889;

    // 0x142539e22: mov qword ptr [r14 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
    *(uint64_t*)0x7fff001fee90 = v5920;

    // 0x142539e39: movzx eax, r12b
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x142539e52: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t509;
    *(uint8_t*)0x7fff001fef2e = t510;
    *(uint8_t*)0x7fff001fef2d = t511;
    *(uint8_t*)0x7fff001fef2c = t512;
    *(uint8_t*)0x7fff001fef2b = t513;
    *(uint8_t*)0x7fff001fef2a = t514;
    *(uint8_t*)0x7fff001fef29 = t515;
    *(uint64_t*)0x7fff001fef28 = v6402;

    // 0x14253a047: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t516;
    *(uint8_t*)0x7fff001fef96 = t517;
    *(uint8_t*)0x7fff001fef95 = t518;
    *(uint8_t*)0x7fff001fef94 = t519;
    *(uint8_t*)0x7fff001fef93 = t520;
    *(uint8_t*)0x7fff001fef92 = t521;
    *(uint8_t*)0x7fff001fef91 = t522;
    *(uint64_t*)0x7fff001fef90 = v6968;

    // 0x14253a04e: mov qword ptr [rcx + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t523;
    *(uint8_t*)0x7fff001fef9e = t524;
    *(uint8_t*)0x7fff001fef9d = t525;
    *(uint8_t*)0x7fff001fef9c = t526;
    *(uint8_t*)0x7fff001fef9b = t527;
    *(uint8_t*)0x7fff001fef9a = t528;
    *(uint8_t*)0x7fff001fef99 = t529;
    *(uint64_t*)0x7fff001fef98 = v6632;

    // 0x14253a055: mov qword ptr [rcx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t530;
    *(uint8_t*)0x7fff001fefb6 = t531;
    *(uint8_t*)0x7fff001fefb5 = t532;
    *(uint8_t*)0x7fff001fefb4 = t533;
    *(uint8_t*)0x7fff001fefb3 = t534;
    *(uint8_t*)0x7fff001fefb2 = t535;
    *(uint8_t*)0x7fff001fefb1 = t536;
    *(uint64_t*)0x7fff001fefb0 = v6640;

    // 0x14253a111: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7187;

    // 0x140e370c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t537;
    *(uint8_t*)0x7fff001fee36 = t538;
    *(uint8_t*)0x7fff001fee35 = t539;
    *(uint8_t*)0x7fff001fee34 = t540;
    *(uint8_t*)0x7fff001fee33 = t541;
    *(uint8_t*)0x7fff001fee32 = t542;
    *(uint8_t*)0x7fff001fee31 = t543;
    *(uint64_t*)0x7fff001fee30 = v7338;

    // 0x140e370fc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd1f0842b4b3a9c5a;

    // 0x140e3710f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf340c6fe197e6bb4;

    // 0x140e37123: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf340c6fe197e6bb3;

    // 0x140e3715f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v7487;

    // 0x140e3717d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7517;

    // 0x140e371ab: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7577;

    // 0x140e371d9: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v7637;

    // 0x140e37207: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7697;

    // 0x140e37235: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v7757;

    // 0x140e37246: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3704e8dfc3b974fb;

    // 0x140e37249: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e37259: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3704e8dfc3b974fc;

    // 0x140e3726b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v7328;

    // 0x140e37272: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v7811;

    // 0x140e372a3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7809;

    // 0x140e372c7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7416;

    // 0x140e37322: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8031;

    // 0x140e3739a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8050;

    // 0x140e373e7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8248;

    // 0x140e373f5: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v8275;

    // 0x140e37403: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8292;

    // 0x140e3740e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8319;

    // 0x140e37415: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7395;

    // 0x140e37482: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e3748f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8472;

    // 0x140e37501: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v8634;

    // 0x140e3750f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x83;
    *(uint8_t*)0x7fff001fed96 = 0x40;
    *(uint8_t*)0x7fff001fed95 = 0x15;
    *(uint8_t*)0x7fff001fed94 = 0xef;
    *(uint8_t*)0x7fff001fed93 = 0x6f;
    *(uint8_t*)0x7fff001fed92 = 0x57;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v7367;

    // 0x140e37575: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8755;

    // 0x140e375f9: cmp qword ptr [rbp - 0x30], r10
    *(bytes<0>*)<sym> = v8755;

    // 0x140e37601: cmp rax, r10
    *(bytes<0>*)<sym> = v8907;

    // 0x140e37610: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e37626: cmp r11, rbx
    *(bytes<0>*)<sym> = v8923;

    // 0x140e3763a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xb4;
    *(uint8_t*)0x7fff001fecde = 0x73;
    *(uint8_t*)0x7fff001fecdd = 0xee;
    *(uint8_t*)0x7fff001fecdc = 0x7a;
    *(uint8_t*)0x7fff001fecdb = 0xc7;
    *(uint8_t*)0x7fff001fecda = 0xc8;
    *(uint8_t*)0x7fff001fecd9 = 0xba;
    *(uint64_t*)0x7fff001fecd8 = v9079;

    // 0x140e376df: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x51;
    *(uint8_t*)0x7fff001fecce = 0x27;
    *(uint8_t*)0x7fff001feccd = 0x8c;
    *(uint8_t*)0x7fff001feccc = 0x1b;
    *(uint8_t*)0x7fff001feccb = 0xe7;
    *(uint8_t*)0x7fff001fecca = 0x62;
    *(uint8_t*)0x7fff001fecc9 = 0xb2;
    *(uint64_t*)0x7fff001fecc8 = v9252;

    // 0x140e377a6: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x85;
    *(uint8_t*)0x7fff001fed86 = 0xe8;
    *(uint8_t*)0x7fff001fed85 = 0x7;
    *(uint8_t*)0x7fff001fed84 = 0x16;
    *(uint8_t*)0x7fff001fed83 = 0xf;
    *(uint8_t*)0x7fff001fed82 = 0xbf;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v9485;

    // 0x140e377b1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t544;
    *(uint8_t*)0x7fff001fedfe = t545;
    *(uint8_t*)0x7fff001fedfd = t546;
    *(uint8_t*)0x7fff001fedfc = t547;
    *(uint8_t*)0x7fff001fedfb = t548;
    *(uint8_t*)0x7fff001fedfa = t549;
    *(uint8_t*)0x7fff001fedf9 = t550;
    *(uint64_t*)0x7fff001fedf8 = v9498;

    // 0x140e377b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t551;
    *(uint8_t*)0x7fff001fed8e = t552;
    *(uint8_t*)0x7fff001fed8d = t553;
    *(uint8_t*)0x7fff001fed8c = t554;
    *(uint8_t*)0x7fff001fed8b = t555;
    *(uint8_t*)0x7fff001fed8a = t556;
    *(uint8_t*)0x7fff001fed89 = t557;
    *(uint64_t*)0x7fff001fed88 = v9511;

    // 0x140e377c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9524;

    // 0x140e377cc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t558;
    *(uint8_t*)0x7fff001fed06 = t559;
    *(uint8_t*)0x7fff001fed05 = t560;
    *(uint8_t*)0x7fff001fed04 = t561;
    *(uint8_t*)0x7fff001fed03 = t562;
    *(uint8_t*)0x7fff001fed02 = t563;
    *(uint8_t*)0x7fff001fed01 = t564;
    *(uint64_t*)0x7fff001fed00 = v9537;

    // 0x140e377da: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t565;
    *(uint8_t*)0x7fff001fecfe = t566;
    *(uint8_t*)0x7fff001fecfd = t567;
    *(uint8_t*)0x7fff001fecfc = t568;
    *(uint8_t*)0x7fff001fecfb = t569;
    *(uint8_t*)0x7fff001fecfa = t570;
    *(uint8_t*)0x7fff001fecf9 = t571;
    *(uint64_t*)0x7fff001fecf8 = v9550;

    // 0x140e377e8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t572;
    *(uint8_t*)0x7fff001fecf6 = t573;
    *(uint8_t*)0x7fff001fecf5 = t574;
    *(uint8_t*)0x7fff001fecf4 = t575;
    *(uint8_t*)0x7fff001fecf3 = t576;
    *(uint8_t*)0x7fff001fecf2 = t577;
    *(uint8_t*)0x7fff001fecf1 = t578;
    *(uint64_t*)0x7fff001fecf0 = v9563;

    // 0x140e377f6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t579;
    *(uint8_t*)0x7fff001fed76 = t580;
    *(uint8_t*)0x7fff001fed75 = t581;
    *(uint8_t*)0x7fff001fed74 = t582;
    *(uint8_t*)0x7fff001fed73 = t583;
    *(uint8_t*)0x7fff001fed72 = t584;
    *(uint8_t*)0x7fff001fed71 = t585;
    *(uint64_t*)0x7fff001fed70 = v9576;

    // 0x140e37804: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t586;
    *(uint8_t*)0x7fff001fecd6 = t587;
    *(uint8_t*)0x7fff001fecd5 = t588;
    *(uint8_t*)0x7fff001fecd4 = t589;
    *(uint8_t*)0x7fff001fecd3 = t590;
    *(uint8_t*)0x7fff001fecd2 = t591;
    *(uint8_t*)0x7fff001fecd1 = t592;
    *(uint64_t*)0x7fff001fecd0 = v9589;

    // 0x140e3781d: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fed57 = 0xf1;
    *(uint8_t*)0x7fff001fed56 = 0xbd;
    *(uint8_t*)0x7fff001fed55 = 0x6c;
    *(uint8_t*)0x7fff001fed54 = 0x48;
    *(uint8_t*)0x7fff001fed53 = 0xd8;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0xed;
    *(uint64_t*)0x7fff001fed50 = v9606;

    // 0x140e37835: cmp r9, rax
    *(bytes<0>*)<sym> = t593;

    // 0x140e3784a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf1;
    *(uint8_t*)0x7fff001fecee = 0xbd;
    *(uint8_t*)0x7fff001feced = 0x6c;
    *(uint8_t*)0x7fff001fecec = 0x48;
    *(uint8_t*)0x7fff001feceb = 0xd8;
    *(uint8_t*)0x7fff001fecea = 0xb2;
    *(uint8_t*)0x7fff001fece9 = 0xed;
    *(uint64_t*)0x7fff001fece8 = v9651;

    // 0x140e37863: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf1;
    *(uint8_t*)0x7fff001fece6 = 0xbd;
    *(uint8_t*)0x7fff001fece5 = 0x6c;
    *(uint8_t*)0x7fff001fece4 = 0x48;
    *(uint8_t*)0x7fff001fece3 = 0xd8;
    *(uint8_t*)0x7fff001fece2 = 0xb2;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v9668;

    // 0x140e37891: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xf1;
    *(uint8_t*)0x7fff001fed0e = 0xbd;
    *(uint8_t*)0x7fff001fed0d = 0x6c;
    *(uint8_t*)0x7fff001fed0c = 0x48;
    *(uint8_t*)0x7fff001fed0b = 0xd8;
    *(uint8_t*)0x7fff001fed0a = 0xb2;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v9691;

    // 0x140e378a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9708;

    // 0x140e378bf: and eax, esi
    *(bytes<0>*)<sym> = t594;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t595;

    // 0x140e378f0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t596;
    *(uint8_t*)0x7fff001fedde = t597;
    *(uint8_t*)0x7fff001feddd = t598;
    *(uint8_t*)0x7fff001feddc = t599;
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint64_t*)0x7fff001fedd8 = v9782;

    // 0x140e3793a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x12;
    *(uint8_t*)0x7fff001fed16 = 0x52;
    *(uint8_t*)0x7fff001fed15 = 0x6;
    *(uint8_t*)0x7fff001fed14 = 0x5b;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0xdc;
    *(uint8_t*)0x7fff001fed11 = 0xf5;
    *(uint64_t*)0x7fff001fed10 = v9873;

    // 0x140e3797d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9c;
    *(uint8_t*)0x7fff001fedce = 0x8c;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0x5e;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0xcc;
    *(uint8_t*)0x7fff001fedc9 = 0x39;
    *(uint64_t*)0x7fff001fedc8 = v9953;

    // 0x140e379a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9996;

    // 0x140e379cb: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9725;

    // 0x140e37a06: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xd6;
    *(uint8_t*)0x7fff001fed1d = 0xb6;
    *(uint8_t*)0x7fff001fed1c = 0x3;
    *(uint8_t*)0x7fff001fed1b = 0xe2;
    *(uint8_t*)0x7fff001fed1a = 0x7e;
    *(uint8_t*)0x7fff001fed19 = 0x1;
    *(uint64_t*)0x7fff001fed18 = v10119;

    // 0x140e37a1e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10143;

    // 0x140e37a51: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x95;
    *(uint8_t*)0x7fff001feda6 = 0xb7;
    *(uint8_t*)0x7fff001feda5 = 0xab;
    *(uint8_t*)0x7fff001feda4 = 0xde;
    *(uint8_t*)0x7fff001feda3 = 0xfd;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0xdd;
    *(uint64_t*)0x7fff001feda0 = v10214;

    // 0x140e37ae0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xfc;
    *(uint8_t*)0x7fff001fed26 = 0xa1;
    *(uint8_t*)0x7fff001fed25 = 0x89;
    *(uint8_t*)0x7fff001fed24 = 0x14;
    *(uint8_t*)0x7fff001fed23 = 0xee;
    *(uint8_t*)0x7fff001fed22 = 0xd9;
    *(uint8_t*)0x7fff001fed21 = 0xeb;
    *(uint64_t*)0x7fff001fed20 = v10383;

    // 0x140e37b23: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x81;
    *(uint8_t*)0x7fff001fed36 = 0xc4;
    *(uint8_t*)0x7fff001fed35 = 0x22;
    *(uint8_t*)0x7fff001fed34 = 0x94;
    *(uint8_t*)0x7fff001fed33 = 0x9;
    *(uint8_t*)0x7fff001fed32 = 0xbf;
    *(uint8_t*)0x7fff001fed31 = 0x4c;
    *(uint64_t*)0x7fff001fed30 = v10463;

    // 0x140e37b46: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10504;

    // 0x140e37b69: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xf1;
    *(uint8_t*)0x7fff001fed2e = 0xbd;
    *(uint8_t*)0x7fff001fed2d = 0x6c;
    *(uint8_t*)0x7fff001fed2c = 0x48;
    *(uint8_t*)0x7fff001fed2b = 0xd8;
    *(uint8_t*)0x7fff001fed2a = 0xb2;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v9685;

    // 0x140e37b9f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x5;
    *(uint8_t*)0x7fff001fed3e = 0xf6;
    *(uint8_t*)0x7fff001fed3d = 0xdd;
    *(uint8_t*)0x7fff001fed3c = 0xa7;
    *(uint8_t*)0x7fff001fed3b = 0xd4;
    *(uint8_t*)0x7fff001fed3a = 0xd0;
    *(uint8_t*)0x7fff001fed39 = 0xe2;
    *(uint64_t*)0x7fff001fed38 = v10612;

    // 0x140e37bb6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10636;

    // 0x140e37be9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0x80;
    *(uint8_t*)0x7fff001fedb5 = 0xf5;
    *(uint8_t*)0x7fff001fedb4 = 0x31;
    *(uint8_t*)0x7fff001fedb3 = 0x99;
    *(uint8_t*)0x7fff001fedb2 = 0x65;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v10707;

    // 0x140e37d0f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11049;

    // 0x140e37d28: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11077;

    // 0x140e37d5b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t603;
    *(uint8_t*)0x7fff001fedbe = t604;
    *(uint8_t*)0x7fff001fedbd = t605;
    *(uint8_t*)0x7fff001fedbc = t606;
    *(uint8_t*)0x7fff001fedbb = t607;
    *(uint8_t*)0x7fff001fedba = t608;
    *(uint8_t*)0x7fff001fedb9 = t609;
    *(uint64_t*)0x7fff001fedb8 = v11148;

    // 0x140e37d8c: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t610;
    *(uint8_t*)0x7fff001fed46 = t611;
    *(uint8_t*)0x7fff001fed45 = t612;
    *(uint8_t*)0x7fff001fed44 = t613;
    *(uint8_t*)0x7fff001fed43 = t614;
    *(uint8_t*)0x7fff001fed42 = t615;
    *(uint8_t*)0x7fff001fed41 = t616;
    *(uint64_t*)0x7fff001fed40 = v11230;

    // 0x140e37d98: mov ecx, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x140e37d9b: and ecx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x140e37d9d: add ecx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    *(bytes<0>*)<sym> = t620;

    // 0x140e37da8: and r8d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x140e37dab: neg ecx
    *(bytes<0>*)<sym> = t622;

    // 0x140e37dad: lea edx, [r11 + rcx]
    *(bytes<0>*)<sym> = t623;

    // 0x140e37db1: add edx, 0x457c7
    *(bytes<0>*)<sym> = t624;

    // 0x140e37db7: and edx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x140e37dc7: and ecx, 0x3481c0
    *(bytes<0>*)<sym> = t626;

    // 0x140e37dcf: cmp r8d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x140e37dd7: cmp edx, r8d
    *(bytes<0>*)<sym> = t628;

    // 0x140e37dec: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9187;

    // 0x140e37df0: add edi, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x140e37df8: lea r9d, [rdi + r10]
    *(bytes<0>*)<sym> = t630;

    // 0x140e37dff: and r8d, eax
    *(bytes<0>*)<sym> = t631;

    // 0x140e37e02: sub r9d, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x140e37e05: sub r9d, esi
    *(bytes<0>*)<sym> = t633;

    // 0x140e37e08: and eax, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x140e37e12: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t635;
    *(uint8_t*)0x7fff001fed4e = t636;
    *(uint8_t*)0x7fff001fed4d = t637;
    *(uint8_t*)0x7fff001fed4c = t638;
    *(uint8_t*)0x7fff001fed4b = t639;
    *(uint8_t*)0x7fff001fed4a = t640;
    *(uint8_t*)0x7fff001fed49 = t641;
    *(uint64_t*)0x7fff001fed48 = v9206;

    // 0x140e37e24: and r11d, 0x22c24
    *(bytes<0>*)<sym> = t642;

    // 0x140e37e2e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t643;

    // 0x140e37e38: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t644;

    // 0x140e37e42: and r14d, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x140e37e45: or r14d, r13d
    *(bytes<0>*)<sym> = t646;

    // 0x140e37e48: or ecx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x140e37e4a: neg ecx
    *(bytes<0>*)<sym> = t648;

    // 0x140e37e4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t649;

    // 0x140e37e58: and edi, esi
    *(bytes<0>*)<sym> = t650;

    // 0x140e37e5c: cmp eax, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x140e37e62: or ecx, edi
    *(bytes<0>*)<sym> = t652;

    // 0x140e37e64: or ecx, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x140e37e67: add r14d, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x140e37e6a: sub r14d, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x140e37e7a: add r14d, 0x11612
    *(bytes<0>*)<sym> = t656;

    // 0x140e37ea8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11688;

    // 0x140e37ed1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11764;

    // 0x140e37f0a: mov eax, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x140e37f0d: and eax, edx
    *(bytes<0>*)<sym> = t658;

    // 0x140e37f0f: add eax, eax
    *(bytes<0>*)<sym> = t659;

    // 0x140e37f11: lea esi, [r9 + rdx]
    *(bytes<0>*)<sym> = t660;

    // 0x140e37f1b: and esi, r13d
    *(bytes<0>*)<sym> = t661;

    // 0x140e37f1e: neg eax
    *(bytes<0>*)<sym> = t662;

    // 0x140e37f20: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t663;

    // 0x140e37f24: add r8d, 0x82a8c
    *(bytes<0>*)<sym> = t664;

    // 0x140e37f2b: and r8d, r13d
    *(bytes<0>*)<sym> = t665;

    // 0x140e37f3c: and ecx, 0x8860ba
    *(bytes<0>*)<sym> = t666;

    // 0x140e37f45: cmp esi, edx
    *(bytes<0>*)<sym> = t667;

    // 0x140e37f4d: cmp r8d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x140e37f53: add edi, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    *(bytes<0>*)<sym> = t670;

    // 0x140e37f62: sub r10d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x140e37f65: sub r10d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x140e37f72: and r14d, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x140e37f75: and esi, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x140e37f86: and r10d, 0x7c8
    *(bytes<0>*)<sym> = t675;

    // 0x140e37f8f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t676;

    // 0x140e37f98: and eax, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x140e37f9d: cmp r14d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x140e37fa4: or edi, eax
    *(bytes<0>*)<sym> = t679;

    // 0x140e37fa8: or ecx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x140e37fad: and eax, edx
    *(bytes<0>*)<sym> = t681;

    // 0x140e37fb1: cmp esi, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x140e37fb7: or ecx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x140e37fb9: or ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x140e37fbc: add edi, r13d
    *(bytes<0>*)<sym> = t685;

    // 0x140e37fbf: sub edi, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x140e37fc1: add edi, 0x3e4
    *(bytes<0>*)<sym> = t687;

    // 0x140e37ff4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12242;

    // 0x140e37ffc: mov eax, edi
    *(bytes<0>*)<sym> = t688;

    // 0x140e3803b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t689;
    *(uint8_t*)0x7fff001fed8e = t690;
    *(uint8_t*)0x7fff001fed8d = t691;
    *(uint8_t*)0x7fff001fed8c = t692;
    *(uint8_t*)0x7fff001fed8b = t693;
    *(uint8_t*)0x7fff001fed8a = t694;
    *(uint8_t*)0x7fff001fed89 = t695;
    *(uint64_t*)0x7fff001fed88 = v12340;

    // 0x140e38078: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12405;

    // 0x140e38082: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v12431;

    // 0x140e38115: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x140e3812d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140e3813a: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x140e38149: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x140e38165: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t696;
    *(uint8_t*)0x7fff001fee1e = t697;
    *(uint8_t*)0x7fff001fee1d = t698;
    *(uint8_t*)0x7fff001fee1c = t699;
    *(uint8_t*)0x7fff001fee1b = t700;
    *(uint8_t*)0x7fff001fee1a = t701;
    *(uint8_t*)0x7fff001fee19 = t702;
    *(uint64_t*)0x7fff001fee18 = v12744;

    // 0x140e38170: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v12744;

    // 0x140e38174: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t703;
    *(uint8_t*)0x7fff001fee4e = t704;
    *(uint8_t*)0x7fff001fee4d = t705;
    *(uint8_t*)0x7fff001fee4c = t706;
    *(uint8_t*)0x7fff001fee4b = t707;
    *(uint8_t*)0x7fff001fee4a = t708;
    *(uint8_t*)0x7fff001fee49 = t709;
    *(uint64_t*)0x7fff001fee48 = v11841;

    // 0x140e38180: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t710;
    *(uint8_t*)0x7fff001fee76 = t711;
    *(uint8_t*)0x7fff001fee75 = t712;
    *(uint8_t*)0x7fff001fee74 = t713;
    *(uint8_t*)0x7fff001fee73 = t714;
    *(uint8_t*)0x7fff001fee72 = t715;
    *(uint8_t*)0x7fff001fee71 = t716;
    *(uint64_t*)0x7fff001fee70 = v12781;

    // 0x140e38189: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12794;

    // 0x140e3818e: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t717;
    *(uint8_t*)0x7fff001fee96 = t718;
    *(uint8_t*)0x7fff001fee95 = t719;
    *(uint8_t*)0x7fff001fee94 = t720;
    *(uint8_t*)0x7fff001fee93 = t721;
    *(uint8_t*)0x7fff001fee92 = t722;
    *(uint8_t*)0x7fff001fee91 = t723;
    *(uint64_t*)0x7fff001fee90 = v12599;

    // 0x140e38193: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t724;
    *(uint8_t*)0x7fff001feece = t725;
    *(uint8_t*)0x7fff001feecd = t726;
    *(uint8_t*)0x7fff001feecc = t727;
    *(uint8_t*)0x7fff001feecb = t728;
    *(uint8_t*)0x7fff001feeca = t729;
    *(uint8_t*)0x7fff001feec9 = t730;
    *(uint64_t*)0x7fff001feec8 = v12512;

    // 0x140e381c8: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12882;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    *(bytes<0>*)<sym> = t731;

    // 0x140e38291: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x3e;
    *(uint8_t*)0x7fff001fef36 = 0x41;
    *(uint8_t*)0x7fff001fef35 = 0x10;
    *(uint8_t*)0x7fff001fef34 = 0xc1;
    *(uint8_t*)0x7fff001fef33 = 0x74;
    *(uint8_t*)0x7fff001fef32 = 0x8;
    *(uint8_t*)0x7fff001fef31 = 0x2a;
    *(uint64_t*)0x7fff001fef30 = v13106;

    // 0x140e38364: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t732;
    *(uint8_t*)0x7fff001fef96 = t733;
    *(uint8_t*)0x7fff001fef95 = t734;
    *(uint8_t*)0x7fff001fef94 = t735;
    *(uint8_t*)0x7fff001fef93 = t736;
    *(uint8_t*)0x7fff001fef92 = t737;
    *(uint8_t*)0x7fff001fef91 = t738;
    *(uint64_t*)0x7fff001fef90 = v13357;

    // 0x140e38388: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t739;
    *(uint8_t*)0x7fff001fef9e = t740;
    *(uint8_t*)0x7fff001fef9d = t741;
    *(uint8_t*)0x7fff001fef9c = t742;
    *(uint8_t*)0x7fff001fef9b = t743;
    *(uint8_t*)0x7fff001fef9a = t744;
    *(uint8_t*)0x7fff001fef99 = t745;
    *(uint64_t*)0x7fff001fef98 = v13392;

    // 0x140e383f6: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t746;
    *(uint8_t*)0x7fff001fefb6 = t747;
    *(uint8_t*)0x7fff001fefb5 = t748;
    *(uint8_t*)0x7fff001fefb4 = t749;
    *(uint8_t*)0x7fff001fefb3 = t750;
    *(uint8_t*)0x7fff001fefb2 = t751;
    *(uint8_t*)0x7fff001fefb1 = t752;
    *(uint64_t*)0x7fff001fefb0 = v13533;

    // 0x140e38472: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13672;

    // 0x140e384ae: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13743;

    // 0x140e384f4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13796;

    // 0x1403998bd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1403998c2;

    // 0x1403998ca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1403998ce;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t753;
    *(uint8_t*)0x7fff001feff6 = t754;
    *(uint8_t*)0x7fff001feff5 = t755;
    *(uint8_t*)0x7fff001feff4 = t756;
    *(uint8_t*)0x7fff001feff3 = t757;
    *(uint8_t*)0x7fff001feff2 = t758;
    *(uint8_t*)0x7fff001feff1 = t759;
    *(uint64_t*)0x7fff001feff0 = v14033;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t760;
    *(uint8_t*)0x7fff001fefee = t761;
    *(uint8_t*)0x7fff001fefed = t762;
    *(uint8_t*)0x7fff001fefec = t763;
    *(uint8_t*)0x7fff001fefeb = t764;
    *(uint8_t*)0x7fff001fefea = t765;
    *(uint8_t*)0x7fff001fefe9 = t766;
    *(uint64_t*)0x7fff001fefe8 = v14041;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t767;
    *(uint8_t*)0x7fff001fefe6 = t768;
    *(uint8_t*)0x7fff001fefe5 = t769;
    *(uint8_t*)0x7fff001fefe4 = t770;
    *(uint8_t*)0x7fff001fefe3 = t771;
    *(uint8_t*)0x7fff001fefe2 = t772;
    *(uint8_t*)0x7fff001fefe1 = t773;
    *(uint64_t*)0x7fff001fefe0 = v14073;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t774;
    *(uint8_t*)0x7fff001fefde = t775;
    *(uint8_t*)0x7fff001fefdd = t776;
    *(uint8_t*)0x7fff001fefdc = t777;
    *(uint8_t*)0x7fff001fefdb = t778;
    *(uint8_t*)0x7fff001fefda = t779;
    *(uint8_t*)0x7fff001fefd9 = t780;
    *(uint64_t*)0x7fff001fefd8 = v14071;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xad437f52cea4595a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xad437f52cea4595c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xad437f52cea4595e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xad437f52cea45960: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xad437f52cea45962: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xad437f52cea45964: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xad437f52cea45966: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xad437f52cea45968: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xad437f52cea4596a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xad437f52cea4596c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xad437f52cea4596e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xad437f52cea45970: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xad437f52cea45972: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xad437f52cea45974: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xad437f52cea45976: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xad437f52cea45978: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xad437f52cea4597a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xad437f52cea4597c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xad437f52cea4597e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xad437f52cea45980: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xad437f52cea45982: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xad437f52cea45984: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xad437f52cea45986: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xad437f52cea45988: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xad437f52cea4598a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xad437f52cea4598c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xad437f52cea4598e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xad437f52cea45990: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xad437f52cea45992: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xad437f52cea45994: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xad437f52cea45996: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xad437f52cea45998: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xad437f52cea4599a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xad437f52cea4599c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xad437f52cea4599e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xad437f52cea459a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xad437f52cea459a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xad437f52cea459a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xad437f52cea459a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xad437f52cea459a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xad437f52cea459aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;
```
