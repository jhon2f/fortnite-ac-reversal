# Devirtualized pseudocode — chain driver_1403bba63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bba63` |
| seed | `0x5cfec861b846f158` |
| insns_emulated | `4000` |
| expected_insns | `1793` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2568a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1719 |
| raw mem_writes | 5799 |
| stmts after lifting | 3382 |
| constant-only writes before fold | 1774 |
| constant-only writes after fold  | 1774 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 1210 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2568c
```

## CSE common sub-expressions

```
    t1 = (v4234 ^ v4232)
    t2 = (v4236 * v4232)
    t3 = (v4247 >> 0x3c)
    t4 = (v4256 >> 0x20)
    t5 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
    t6 = (v4265 ^ v4243)
    t7 = (v4287 * v4232)
    t8 = (v4300 ^ v4298)
    t9 = (v4302 * v4298)
   t10 = (v4313 >> 0x3c)
   t11 = (v4322 >> 0x20)
   t12 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t13 = (v4331 ^ v4309)
   t14 = (v4338 * v4298)
   t15 = (v4294 ^ v4345)
   t16 = (v4358 ^ v4356)
   t17 = (v4360 * v4356)
   t18 = (v4371 >> 0x3c)
   t19 = (v4380 >> 0x20)
   t20 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t21 = (v4396 ^ v4349)
   t22 = (v4389 ^ v4367)
   t23 = (v4405 * v4356)
   t24 = (v4412 ^ v4345)
   t25 = (v4423 ^ v4416)
   t26 = (v4425 | v4398)
   t27 = (v4441 ^ v4439)
   t28 = (v4443 * v4439)
   t29 = (v4454 >> 0x3c)
   t30 = (v4463 >> 0x20)
   t31 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t32 = (v4472 ^ v4450)
   t33 = (v4479 * v4439)
   t34 = (v4486 ^ v4345)
   t35 = (v4497 ^ v4490)
   t36 = (v4499 | v4432)
   t37 = concat(0x0, ((v4545 == 1) ? 0x1 : 0x0))
   t38 = (v4103 ^ v4571)
   t39 = (v4573 * v4571)
   t40 = (v4584 >> 0x3c)
   t41 = (v4593 >> 0x20)
   t42 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t43 = (v4602 ^ v4580)
   t44 = (v4609 * v4571)
   t45 = (v4616 ^ v4345)
   t46 = (v4643 + v4635)
   t47 = (v5117 ^ v5113)
   t48 = (v5119 * v5113)
   t49 = (v5130 >> 0x3c)
   t50 = (v5139 >> 0x20)
   t51 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
   t52 = (v5148 ^ v5126)
   t53 = (v5165 * v5113)
   t54 = (v5178 ^ v5176)
   t55 = (v5180 * v5176)
   t56 = (v5191 >> 0x3c)
   t57 = (v5200 >> 0x20)
   t58 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t59 = (v5209 ^ v5187)
   t60 = (v5216 * v5176)
   t61 = (v5223 ^ v5172)
   t62 = (v5234 ^ v5227)
   t63 = (v5245 ^ v5243)
   t64 = (v5247 * v5243)
   t65 = (v5258 >> 0x3c)
   t66 = (v5267 >> 0x20)
   t67 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
   t68 = (v5276 ^ v5254)
   t69 = (v5283 * v5243)
   t70 = (v5290 ^ v5172)
   t71 = (v5301 ^ v5294)
   t72 = (v5303 | v5236)
   t73 = concat(0xf6928b, ((v5385 == 1) ? 0x1 : 0x0))
   t74 = (v5398 ^ v5396)
   t75 = (v5400 * v5396)
   t76 = (v5411 >> 0x3c)
   t77 = (v5420 >> 0x20)
   t78 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
   t79 = (v5429 ^ v5407)
   t80 = (v5436 * v5396)
   t81 = (v5443 ^ v5172)
   t82 = concat(0x0, ((v5462 == 1) ? 0x1 : 0x0))
   t83 = (v5115 ^ v5479)
   t84 = (v5481 * v5479)
   t85 = (v5492 >> 0x3c)
   t86 = (v5501 >> 0x20)
   t87 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
   t88 = (v5510 ^ v5488)
   t89 = (v5517 * v5479)
   t90 = (v5524 ^ v5172)
   t91 = (v5580 + v5572)
   t92 = -(v5671)
   t93 = (v5767 - v5774)
   t94 = (v5784 + v5776)
   t95 = (v5798 - v5774)
   t96 = zext<?>(v5871)
   t97 = zext<?>(v5879)
   t98 = zext<?>(v5918)
   t99 = (v5933 >> 0x19)
  t100 = zext<?>(v5962)
  t101 = zext<?>(v5965)
  t102 = concat(0x0, (((~(v5982) & ~(v5986)) == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, (((~(v5999) & ~(v6003)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6007)
  t105 = zext<?>(v6018)
  t106 = zext<?>(v6026)
  t107 = zext<?>(v6035)
  t108 = zext<?>(v6044)
  t109 = (v6036 << 0x19)
  t110 = (v6066 >> 0x32)
  t111 = zext<?>(v6086)
  t112 = concat(0x0, (((~(v6103) & ~(v6107)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6111)
  t114 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6136)
  t116 = zext<?>(v6144)
  t117 = concat(0x0, (((~(v6161) & ~(v6165)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6169)
  t119 = zext<?>(v6178)
  t120 = concat(0x0, ((v6199 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6203)
  t122 = zext<?>(v6211)
  t123 = zext<?>(v6219)
  t124 = zext<?>(v6228)
  t125 = zext<?>(v6237)
  t126 = zext<?>(v6246)
  t127 = (v6255 & v6059)
  t128 = (v6247 << 0x32)
  t129 = (v6257 - v4105)
  t130 = (v6271 + v6264)
  t131 = zext<?>(v6295)
  t132 = zext<?>(v6298)
  t133 = zext<?>(v6306)
  t134 = (v6323 >> 0x18)
  t135 = zext<?>(v6332)
  t136 = zext<?>(v6335)
  t137 = zext<?>(v6354)
  t138 = zext<?>(v6357)
  t139 = concat(0x0, (((~(v6391) & ~(v6395)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6411)
  t141 = zext<?>(v6427)
  t142 = zext<?>(v6436)
  t143 = (v6428 << 0x18)
  t144 = (v6293 >> 0x30)
  t145 = zext<?>(v6474)
  t146 = concat(0x0, (((~(v6546) & ~(v6550)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6554)
  t148 = zext<?>(v6563)
  t149 = concat(0x0, ((v6584 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6588)
  t151 = zext<?>(v6596)
  t152 = zext<?>(v6604)
  t153 = zext<?>(v6615)
  t154 = zext<?>(v6632)
  t155 = (v6643 & v6451)
  t156 = (v6641 << 0x30)
  t157 = (v6645 - v6659)
  t158 = (v6661 + v6652)
  t159 = concat(extract<63:8>(v6721), 0x0)
  t160 = concat(extract<63:8>(v6721), 0x1)
  t161 = (v7092 + v7084)
  t162 = (v8844 ^ v8842)
  t163 = (v8846 * v8842)
  t164 = (v8857 >> 0x3c)
  t165 = (v8866 >> 0x20)
  t166 = (v8868 >> (zext<64>(extract<7:0>(v8859)) & 0x3f))
  t167 = (v8875 ^ v8853)
  t168 = (v8897 * v8842)
  t169 = (v8910 ^ v8908)
  t170 = (v8912 * v8908)
  t171 = (v8923 >> 0x3c)
  t172 = (v8932 >> 0x20)
  t173 = (v8934 >> (zext<64>(extract<7:0>(v8925)) & 0x3f))
  t174 = (v8941 ^ v8919)
  t175 = (v8948 * v8908)
  t176 = (v8904 ^ v8955)
  t177 = (v8968 ^ v8966)
  t178 = (v8970 * v8966)
  t179 = (v8981 >> 0x3c)
  t180 = (v8990 >> 0x20)
  t181 = (v8992 >> (zext<64>(extract<7:0>(v8983)) & 0x3f))
  t182 = (v9006 ^ v8959)
  t183 = (v8999 ^ v8977)
  t184 = (v9015 * v8966)
  t185 = (v9022 ^ v8955)
  t186 = (v9033 ^ v9026)
  t187 = (v9035 | v9008)
  t188 = (v9051 ^ v9049)
  t189 = (v9053 * v9049)
  t190 = (v9064 >> 0x3c)
  t191 = (v9073 >> 0x20)
  t192 = (v9075 >> (zext<64>(extract<7:0>(v9066)) & 0x3f))
  t193 = (v9082 ^ v9060)
  t194 = (v9089 * v9049)
  t195 = (v9096 ^ v8955)
  t196 = (v9107 ^ v9100)
  t197 = (v9109 | v9042)
  t198 = concat(0x0, ((v9155 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v9161)
  t200 = (v8713 ^ v9182)
  t201 = (v9184 * v9182)
  t202 = (v9195 >> 0x3c)
  t203 = (v9204 >> 0x20)
  t204 = (v9206 >> (zext<64>(extract<7:0>(v9197)) & 0x3f))
  t205 = (v9213 ^ v9191)
  t206 = (v9220 * v9182)
  t207 = (v9227 ^ v8955)
  t208 = (v9231 - v9238)
  t209 = (v9254 + v9246)
  t210 = (v9256 * v9169)
  t211 = (v9264 + v9238)
  t212 = (v9582 - v9310)
  t213 = (v9701 - v9310)
  t214 = (v9708 - v9605)
  t215 = (v9728 ^ v9724)
  t216 = (v9730 * v9724)
  t217 = (v9741 >> 0x3c)
  t218 = (v9750 >> 0x20)
  t219 = (v9752 >> (zext<64>(extract<7:0>(v9743)) & 0x3f))
  t220 = (v9766 + v9716)
  t221 = (v9759 ^ v9737)
  t222 = (v9776 * v9724)
  t223 = (v9789 ^ v9787)
  t224 = (v9791 * v9787)
  t225 = (v9802 >> 0x3c)
  t226 = (v9811 >> 0x20)
  t227 = (v9813 >> (zext<64>(extract<7:0>(v9804)) & 0x3f))
  t228 = (v9820 ^ v9798)
  t229 = (v9827 * v9787)
  t230 = (v9834 ^ v9783)
  t231 = (v9845 ^ v9838)
  t232 = (v9856 ^ v9854)
  t233 = (v9858 * v9854)
  t234 = (v9869 >> 0x3c)
  t235 = (v9878 >> 0x20)
  t236 = (v9880 >> (zext<64>(extract<7:0>(v9871)) & 0x3f))
  t237 = (v9887 ^ v9865)
  t238 = (v9894 * v9854)
  t239 = (v9901 ^ v9783)
  t240 = (v9912 ^ v9905)
  t241 = (v9605 + v9921)
  t242 = (v9925 + v9310)
  t243 = (v9948 - v9927)
  t244 = (v9927 + v8674)
  t245 = (v9958 + v9979)
  t246 = (v9914 | v9847)
  t247 = concat(0x395919, ((v9996 == 1) ? 0x1 : 0x0))
  t248 = concat(0x395919, (((v9996 == 1) ? 0x1 : 0x0) & 0x1))
  t249 = (v10009 ^ v10007)
  t250 = (v10011 * v10007)
  t251 = (v10022 >> 0x3c)
  t252 = (v10031 >> 0x20)
  t253 = (v10033 >> (zext<64>(extract<7:0>(v10024)) & 0x3f))
  t254 = (v10040 ^ v10018)
  t255 = (v10047 * v10007)
  t256 = (v10054 ^ v9783)
  t257 = concat(0x0, ((v10073 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v10080)
  t259 = zext<?>(v10083)
  t260 = (v9726 ^ v10093)
  t261 = (v10095 * v10093)
  t262 = (v10106 >> 0x3c)
  t263 = (v10115 >> 0x20)
  t264 = (v10117 >> (zext<64>(extract<7:0>(v10108)) & 0x3f))
  t265 = (v10124 ^ v10102)
  t266 = (v10131 * v10093)
  t267 = (v10138 ^ v9783)
  t268 = (v10160 - v9310)
  t269 = (v10162 - v9605)
  t270 = (v10170 - v9921)
  t271 = (v10178 - v9979)
  t272 = (v10194 + v10186)
  t273 = (v10196 * v10091)
  t274 = (v10204 + v9983)
  t275 = -(v10285)
  t276 = (v10310 - v10306)
  t277 = (v10328 + v10306)
  t278 = (v10285 + v10332)
  t279 = -(v10332)
  t280 = (v10348 * v10091)
  t281 = (v10367 + v10340)
  t282 = (v10381 - v10388)
  t283 = (v10398 + v10390)
  t284 = (v10412 - v10388)
  t285 = (v10414 - v10408)
  t286 = (v10430 + v10408)
  t287 = (v10388 + v10434)
  t288 = -(v10434)
  t289 = (v10450 * v10091)
  t290 = (v10458 + v10442)
  t291 = zext<?>(v10485)
  t292 = zext<?>(v10493)
  t293 = zext<?>(v10532)
  t294 = (v10547 >> 0x19)
  t295 = zext<?>(v10576)
  t296 = zext<?>(v10579)
  t297 = concat(0x0, (((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0))
  t298 = concat(0x0, (((~(v10613) & ~(v10617)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v10621)
  t300 = zext<?>(v10632)
  t301 = zext<?>(v10640)
  t302 = zext<?>(v10649)
  t303 = zext<?>(v10658)
  t304 = (v10650 << 0x19)
  t305 = (v10680 >> 0x32)
  t306 = zext<?>(v10700)
  t307 = concat(0x0, (((~(v10717) & ~(v10721)) == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v10725)
  t309 = concat(0x0, ((v10746 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v10750)
  t311 = zext<?>(v10758)
  t312 = concat(0x0, (((~(v10775) & ~(v10779)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v10783)
  t314 = zext<?>(v10792)
  t315 = concat(0x0, ((v10813 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v10817)
  t317 = zext<?>(v10825)
  t318 = zext<?>(v10833)
  t319 = zext<?>(v10842)
  t320 = zext<?>(v10851)
  t321 = zext<?>(v10860)
  t322 = (v10869 & v10673)
  t323 = (v10861 << 0x32)
  t324 = (v10871 - v8715)
  t325 = (v10885 + v10878)
  t326 = zext<?>(v10909)
  t327 = zext<?>(v10912)
  t328 = zext<?>(v10920)
  t329 = (v10937 >> 0x18)
  t330 = zext<?>(v10946)
  t331 = zext<?>(v10949)
  t332 = zext<?>(v10968)
  t333 = zext<?>(v10971)
  t334 = concat(0x0, (((~(v11005) & ~(v11009)) == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v11025)
  t336 = zext<?>(v11041)
  t337 = zext<?>(v11050)
  t338 = (v11042 << 0x18)
  t339 = (v10907 >> 0x30)
  t340 = zext<?>(v11088)
  t341 = concat(0x0, (((~(v11160) & ~(v11164)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v11168)
  t343 = zext<?>(v11177)
  t344 = concat(0x0, ((v11198 == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v11202)
  t346 = zext<?>(v11210)
  t347 = zext<?>(v11218)
  t348 = zext<?>(v11229)
  t349 = zext<?>(v11246)
  t350 = (v11257 & v11065)
  t351 = (v11255 << 0x30)
  t352 = (v11259 - v11273)
  t353 = (v11275 + v11266)
  t354 = (v11283 - v10901)
  t355 = (v11301 + v10901)
  t356 = (v11273 + v11305)
  t357 = -(v11305)
  t358 = (v11321 * v11329)
  t359 = (v11331 + v11313)
  t360 = (v11419 | v11421)
  t361 = (v11423 | v9688)
  t362 = (v11483 | v11299)
  t363 = concat(extract<63:8>(v11335), 0x0)
  t364 = (v11640 * v11528)
  t365 = (v11672 + v10142)
  t366 = (v11686 - v11694)
  t367 = (v11706 + v11698)
  t368 = (v11708 * v11329)
  t369 = (v11740 + v11748)
  t370 = (v11807 * v11417)
  t371 = (v11797 - v11815)
  t372 = (v11827 + v11819)
  t373 = (v11819 - v11837)
  t374 = (v11849 + v11841)
  t375 = (v11841 - v11859)
  t376 = (v11871 + v11863)
  t377 = (v11863 - v11881)
  t378 = (v11893 + v11885)
  t379 = (v11895 * v11329)
  t380 = (v11915 + v11815)
  t381 = (v11923 + v11837)
  t382 = (v11931 + v11859)
  t383 = (v11939 + v11881)
  t384 = (v11947 + v11903)
  t385 = (v11963 + v11955)
  t386 = (v11965 + v10208)
  t387 = (v12147 * v12145)
  t388 = (v12153 >> 0x20)
  t389 = (v12162 >> 0x3c)
  t390 = (v12155 >> (zext<64>(extract<7:0>(v12164)) & 0x3f))
  t391 = (v12171 ^ v12149)
  t392 = (v12180 * v12145)
  t393 = (v12187 ^ v12141)
  t394 = (v12143 << 0x30)
  t395 = (v12198 | v12037)
  t396 = (v12212 * v12191)
  t397 = -(v12214)
  t398 = (v12230 * v12191)
  t399 = (v12236 ^ v12141)
  t400 = (v12238 ^ v12232)
  t401 = (v12252 * v12191)
  t402 = (v12258 - v12254)
  t403 = extract<63:56>(v2048)
  t404 = extract<55:48>(v2048)
  t405 = extract<47:40>(v2048)
  t406 = extract<39:32>(v2048)
  t407 = extract<31:24>(v2048)
  t408 = extract<23:16>(v2048)
  t409 = extract<15:8>(v2048)
  t410 = extract<63:56>(v2050)
  t411 = extract<55:48>(v2050)
  t412 = extract<47:40>(v2050)
  t413 = extract<39:32>(v2050)
  t414 = extract<31:24>(v2050)
  t415 = extract<23:16>(v2050)
  t416 = extract<15:8>(v2050)
  t417 = extract<63:56>(v2054)
  t418 = extract<55:48>(v2054)
  t419 = extract<47:40>(v2054)
  t420 = extract<39:32>(v2054)
  t421 = extract<31:24>(v2054)
  t422 = extract<23:16>(v2054)
  t423 = extract<15:8>(v2054)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2056)
  t432 = extract<55:48>(v2056)
  t433 = extract<47:40>(v2056)
  t434 = extract<39:32>(v2056)
  t435 = extract<31:24>(v2056)
  t436 = extract<23:16>(v2056)
  t437 = extract<15:8>(v2056)
  t438 = extract<63:56>(v2051)
  t439 = extract<55:48>(v2051)
  t440 = extract<47:40>(v2051)
  t441 = extract<39:32>(v2051)
  t442 = extract<31:24>(v2051)
  t443 = extract<23:16>(v2051)
  t444 = extract<15:8>(v2051)
  t445 = extract<63:56>(v2053)
  t446 = extract<55:48>(v2053)
  t447 = extract<47:40>(v2053)
  t448 = extract<39:32>(v2053)
  t449 = extract<31:24>(v2053)
  t450 = extract<23:16>(v2053)
  t451 = extract<15:8>(v2053)
  t452 = extract<63:56>(v2055)
  t453 = extract<55:48>(v2055)
  t454 = extract<47:40>(v2055)
  t455 = extract<39:32>(v2055)
  t456 = extract<31:24>(v2055)
  t457 = extract<23:16>(v2055)
  t458 = extract<15:8>(v2055)
  t459 = extract<63:56>(v2057)
  t460 = extract<55:48>(v2057)
  t461 = extract<47:40>(v2057)
  t462 = extract<39:32>(v2057)
  t463 = extract<31:24>(v2057)
  t464 = extract<23:16>(v2057)
  t465 = extract<15:8>(v2057)
  t466 = extract<63:56>(v2403)
  t467 = extract<55:48>(v2403)
  t468 = extract<47:40>(v2403)
  t469 = extract<39:32>(v2403)
  t470 = extract<31:24>(v2403)
  t471 = extract<23:16>(v2403)
  t472 = extract<15:8>(v2403)
  t473 = extract<63:56>(v2059)
  t474 = extract<55:48>(v2059)
  t475 = extract<47:40>(v2059)
  t476 = extract<39:32>(v2059)
  t477 = extract<31:24>(v2059)
  t478 = extract<23:16>(v2059)
  t479 = extract<15:8>(v2059)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v4077)
  t488 = extract<55:48>(v4077)
  t489 = extract<47:40>(v4077)
  t490 = extract<39:32>(v4077)
  t491 = extract<31:24>(v4077)
  t492 = extract<23:16>(v4077)
  t493 = extract<15:8>(v4077)
  t494 = extract<63:56>(v4090)
  t495 = extract<55:48>(v4090)
  t496 = extract<47:40>(v4090)
  t497 = extract<39:32>(v4090)
  t498 = extract<31:24>(v4090)
  t499 = extract<23:16>(v4090)
  t500 = extract<15:8>(v4090)
  t501 = extract<63:56>(v4105)
  t502 = extract<55:48>(v4105)
  t503 = extract<47:40>(v4105)
  t504 = extract<39:32>(v4105)
  t505 = extract<31:24>(v4105)
  t506 = extract<23:16>(v4105)
  t507 = extract<15:8>(v4105)
  t508 = extract<63:56>(v4118)
  t509 = extract<55:48>(v4118)
  t510 = extract<47:40>(v4118)
  t511 = extract<39:32>(v4118)
  t512 = extract<31:24>(v4118)
  t513 = extract<23:16>(v4118)
  t514 = extract<15:8>(v4118)
  t515 = extract<63:56>(v4131)
  t516 = extract<55:48>(v4131)
  t517 = extract<47:40>(v4131)
  t518 = extract<39:32>(v4131)
  t519 = extract<31:24>(v4131)
  t520 = extract<23:16>(v4131)
  t521 = extract<15:8>(v4131)
  t522 = extract<63:56>(v4144)
  t523 = extract<55:48>(v4144)
  t524 = extract<47:40>(v4144)
  t525 = extract<39:32>(v4144)
  t526 = extract<31:24>(v4144)
  t527 = extract<23:16>(v4144)
  t528 = extract<15:8>(v4144)
  t529 = (v5447 - v5454)
  t530 = extract<63:56>(v5528)
  t531 = extract<55:48>(v5528)
  t532 = extract<47:40>(v5528)
  t533 = extract<39:32>(v5528)
  t534 = extract<31:24>(v5528)
  t535 = extract<23:16>(v5528)
  t536 = extract<15:8>(v5528)
  t537 = extract<63:56>(v5848)
  t538 = extract<55:48>(v5848)
  t539 = extract<47:40>(v5848)
  t540 = extract<39:32>(v5848)
  t541 = extract<31:24>(v5848)
  t542 = extract<23:16>(v5848)
  t543 = extract<15:8>(v5848)
  t544 = extract<31:0>(v5869)
  t545 = (v5879 & 0x1ffffff)
  t546 = extract<31:0>(v5937)
  t547 = -(v5918)
  t548 = (v5962 + extract<31:0>(v5988))
  t549 = (v6007 & 0x1ffffff)
  t550 = (v6007 - v5965)
  t551 = (v6026 - extract<31:0>(v6005))
  t552 = (0x1ffffff & v6035)
  t553 = extract<31:0>(v6068)
  t554 = -(v6018)
  t555 = (extract<31:0>(v5937) + extract<31:0>(v5988))
  t556 = (v6111 & 0x1ffffff)
  t557 = (extract<31:0>(v6134) & extract<31:0>(v5988))
  t558 = (v6136 | extract<31:0>(v6109))
  t559 = (v6044 - v6018)
  t560 = (v5965 + extract<31:0>(v6005))
  t561 = -(v6169)
  t562 = (v6178 & 0x1ffffff)
  t563 = (extract<31:0>(v6201) & extract<31:0>(v6005))
  t564 = (v6203 | extract<31:0>(v6167))
  t565 = (v6211 + v6086)
  t566 = (v6228 + v6144)
  t567 = (v6237 - v6219)
  t568 = extract<31:0>(v6293)
  t569 = (v6295 & 0xffffff)
  t570 = (v5879 & 0xffffff)
  t571 = extract<31:0>(v6325)
  t572 = (v6332 & 0xffffff)
  t573 = -(v6306)
  t574 = (v6354 & 0xffffff)
  t575 = -(extract<31:0>(v6399))
  t576 = (0xffffff & v6427)
  t577 = extract<31:0>(v6465)
  t578 = (v6436 - v6411)
  t579 = (v6357 + extract<31:0>(v6399))
  t580 = -(v6554)
  t581 = (v6563 & 0xffffff)
  t582 = (extract<31:0>(v6586) & extract<31:0>(v6399))
  t583 = (v6588 | extract<31:0>(v6552))
  t584 = (v6596 + v6474)
  t585 = (v6615 - v6604)
  t586 = extract<63:56>(v5757)
  t587 = extract<55:48>(v5757)
  t588 = extract<47:40>(v5757)
  t589 = extract<39:32>(v5757)
  t590 = extract<31:24>(v5757)
  t591 = extract<23:16>(v5757)
  t592 = extract<15:8>(v5757)
  t593 = extract<63:56>(v6966)
  t594 = extract<55:48>(v6966)
  t595 = extract<47:40>(v6966)
  t596 = extract<39:32>(v6966)
  t597 = extract<31:24>(v6966)
  t598 = extract<23:16>(v6966)
  t599 = extract<15:8>(v6966)
  t600 = extract<63:56>(v6721)
  t601 = extract<55:48>(v6721)
  t602 = extract<47:40>(v6721)
  t603 = extract<39:32>(v6721)
  t604 = extract<31:24>(v6721)
  t605 = extract<23:16>(v6721)
  t606 = extract<15:8>(v6721)
  t607 = extract<63:56>(v7037)
  t608 = extract<55:48>(v7037)
  t609 = extract<47:40>(v7037)
  t610 = extract<39:32>(v7037)
  t611 = extract<31:24>(v7037)
  t612 = extract<23:16>(v7037)
  t613 = extract<15:8>(v7037)
  t614 = extract<63:56>(v7375)
  t615 = extract<55:48>(v7375)
  t616 = extract<47:40>(v7375)
  t617 = extract<39:32>(v7375)
  t618 = extract<31:24>(v7375)
  t619 = extract<23:16>(v7375)
  t620 = extract<15:8>(v7375)
  t621 = extract<63:56>(v8687)
  t622 = extract<55:48>(v8687)
  t623 = extract<47:40>(v8687)
  t624 = extract<39:32>(v8687)
  t625 = extract<31:24>(v8687)
  t626 = extract<23:16>(v8687)
  t627 = extract<15:8>(v8687)
  t628 = extract<63:56>(v8700)
  t629 = extract<55:48>(v8700)
  t630 = extract<47:40>(v8700)
  t631 = extract<39:32>(v8700)
  t632 = extract<31:24>(v8700)
  t633 = extract<23:16>(v8700)
  t634 = extract<15:8>(v8700)
  t635 = extract<63:56>(v8715)
  t636 = extract<55:48>(v8715)
  t637 = extract<47:40>(v8715)
  t638 = extract<39:32>(v8715)
  t639 = extract<31:24>(v8715)
  t640 = extract<23:16>(v8715)
  t641 = extract<15:8>(v8715)
  t642 = extract<63:56>(v8728)
  t643 = extract<55:48>(v8728)
  t644 = extract<47:40>(v8728)
  t645 = extract<39:32>(v8728)
  t646 = extract<31:24>(v8728)
  t647 = extract<23:16>(v8728)
  t648 = extract<15:8>(v8728)
  t649 = extract<63:56>(v8741)
  t650 = extract<55:48>(v8741)
  t651 = extract<47:40>(v8741)
  t652 = extract<39:32>(v8741)
  t653 = extract<31:24>(v8741)
  t654 = extract<23:16>(v8741)
  t655 = extract<15:8>(v8741)
  t656 = extract<63:56>(v8754)
  t657 = extract<55:48>(v8754)
  t658 = extract<47:40>(v8754)
  t659 = extract<39:32>(v8754)
  t660 = extract<31:24>(v8754)
  t661 = extract<23:16>(v8754)
  t662 = extract<15:8>(v8754)
  t663 = (extract<31:0>(v9159) & 0x1)
  t664 = extract<63:56>(v9162)
  t665 = extract<55:48>(v9162)
  t666 = extract<47:40>(v9162)
  t667 = extract<39:32>(v9162)
  t668 = extract<31:24>(v9161)
  t669 = extract<23:16>(v9161)
  t670 = extract<15:8>(v9161)
  t671 = (v10058 - v10065)
  t672 = (((v9996 == 1) ? 0x1 : 0x0) & 0x1)
  t673 = zext<?>(v10079)
  t674 = (extract<31:0>(v10077) & v10080)
  t675 = extract<63:56>(v10142)
  t676 = extract<55:48>(v10142)
  t677 = extract<47:40>(v10142)
  t678 = extract<39:32>(v10142)
  t679 = extract<31:24>(v10142)
  t680 = extract<23:16>(v10142)
  t681 = extract<15:8>(v10142)
  t682 = extract<63:56>(v10208)
  t683 = extract<55:48>(v10208)
  t684 = extract<47:40>(v10208)
  t685 = extract<39:32>(v10208)
  t686 = extract<31:24>(v10208)
  t687 = extract<23:16>(v10208)
  t688 = extract<15:8>(v10208)
  t689 = extract<63:56>(v10091)
  t690 = extract<55:48>(v10091)
  t691 = extract<47:40>(v10091)
  t692 = extract<39:32>(v10091)
  t693 = extract<31:24>(v10083)
  t694 = extract<23:16>(v10083)
  t695 = extract<15:8>(v10083)
  t696 = extract<63:56>(v10462)
  t697 = extract<55:48>(v10462)
  t698 = extract<47:40>(v10462)
  t699 = extract<39:32>(v10462)
  t700 = extract<31:24>(v10462)
  t701 = extract<23:16>(v10462)
  t702 = extract<15:8>(v10462)
  t703 = extract<31:0>(v10483)
  t704 = (v10493 & 0x1ffffff)
  t705 = extract<31:0>(v10551)
  t706 = -(v10532)
  t707 = (v10576 + extract<31:0>(v10602))
  t708 = (v10621 & 0x1ffffff)
  t709 = (v10621 - v10579)
  t710 = (v10640 - extract<31:0>(v10619))
  t711 = (0x1ffffff & v10649)
  t712 = extract<31:0>(v10682)
  t713 = -(v10632)
  t714 = (extract<31:0>(v10551) + extract<31:0>(v10602))
  t715 = (v10725 & 0x1ffffff)
  t716 = (extract<31:0>(v10748) & extract<31:0>(v10602))
  t717 = (v10750 | extract<31:0>(v10723))
  t718 = (v10658 - v10632)
  t719 = (v10579 + extract<31:0>(v10619))
  t720 = -(v10783)
  t721 = (v10792 & 0x1ffffff)
  t722 = (extract<31:0>(v10815) & extract<31:0>(v10619))
  t723 = (v10817 | extract<31:0>(v10781))
  t724 = (v10825 + v10700)
  t725 = (v10842 + v10758)
  t726 = (v10851 - v10833)
  t727 = extract<31:0>(v10907)
  t728 = (v10909 & 0xffffff)
  t729 = (v10493 & 0xffffff)
  t730 = extract<31:0>(v10939)
  t731 = (v10946 & 0xffffff)
  t732 = -(v10920)
  t733 = (v10968 & 0xffffff)
  t734 = -(extract<31:0>(v11013))
  t735 = (0xffffff & v11041)
  t736 = extract<31:0>(v11079)
  t737 = (v11050 - v11025)
  t738 = (v10971 + extract<31:0>(v11013))
  t739 = -(v11168)
  t740 = (v11177 & 0xffffff)
  t741 = (extract<31:0>(v11200) & extract<31:0>(v11013))
  t742 = (v11202 | extract<31:0>(v11166))
  t743 = (v11210 + v11088)
  t744 = (v11229 - v11218)
  t745 = extract<63:56>(v11556)
  t746 = extract<55:48>(v11556)
  t747 = extract<47:40>(v11556)
  t748 = extract<39:32>(v11556)
  t749 = extract<31:24>(v11556)
  t750 = extract<23:16>(v11556)
  t751 = extract<15:8>(v11556)
  t752 = extract<63:56>(v10371)
  t753 = extract<55:48>(v10371)
  t754 = extract<47:40>(v10371)
  t755 = extract<39:32>(v10371)
  t756 = extract<31:24>(v10371)
  t757 = extract<23:16>(v10371)
  t758 = extract<15:8>(v10371)
  t759 = extract<63:56>(v11580)
  t760 = extract<55:48>(v11580)
  t761 = extract<47:40>(v11580)
  t762 = extract<39:32>(v11580)
  t763 = extract<31:24>(v11580)
  t764 = extract<23:16>(v11580)
  t765 = extract<15:8>(v11580)
  t766 = extract<63:56>(v11335)
  t767 = extract<55:48>(v11335)
  t768 = extract<47:40>(v11335)
  t769 = extract<39:32>(v11335)
  t770 = extract<31:24>(v11335)
  t771 = extract<23:16>(v11335)
  t772 = extract<15:8>(v11335)
  t773 = extract<63:56>(v11651)
  t774 = extract<55:48>(v11651)
  t775 = extract<47:40>(v11651)
  t776 = extract<39:32>(v11651)
  t777 = extract<31:24>(v11651)
  t778 = extract<23:16>(v11651)
  t779 = extract<15:8>(v11651)
  t780 = extract<63:56>(v11752)
  t781 = extract<55:48>(v11752)
  t782 = extract<47:40>(v11752)
  t783 = extract<39:32>(v11752)
  t784 = extract<31:24>(v11752)
  t785 = extract<23:16>(v11752)
  t786 = extract<15:8>(v11752)
  t787 = extract<63:56>(v12019)
  t788 = extract<55:48>(v12019)
  t789 = extract<47:40>(v12019)
  t790 = extract<39:32>(v12019)
  t791 = extract<31:24>(v12019)
  t792 = extract<23:16>(v12019)
  t793 = extract<15:8>(v12019)
  t794 = extract<63:56>(v12027)
  t795 = extract<55:48>(v12027)
  t796 = extract<47:40>(v12027)
  t797 = extract<39:32>(v12027)
  t798 = extract<31:24>(v12027)
  t799 = extract<23:16>(v12027)
  t800 = extract<15:8>(v12027)
  t801 = extract<63:56>(v12059)
  t802 = extract<55:48>(v12059)
  t803 = extract<47:40>(v12059)
  t804 = extract<39:32>(v12059)
  t805 = extract<31:24>(v12059)
  t806 = extract<23:16>(v12059)
  t807 = extract<15:8>(v12059)
  t808 = extract<63:56>(v12057)
  t809 = extract<55:48>(v12057)
  t810 = extract<47:40>(v12057)
  t811 = extract<39:32>(v12057)
  t812 = extract<31:24>(v12057)
  t813 = extract<23:16>(v12057)
  t814 = extract<15:8>(v12057)
  t815 = extract<7:0>(v12205)
  t816 = (0x2 * extract<7:0>(v12205))
  t817 = (0x3 * extract<7:0>(v12205))
  t818 = (0x4 * extract<7:0>(v12205))
  t819 = (0x5 * extract<7:0>(v12205))
  t820 = (0x6 * extract<7:0>(v12205))
  t821 = (0x7 * extract<7:0>(v12205))
  t822 = (0x8 * extract<7:0>(v12205))
  t823 = (0x9 * extract<7:0>(v12205))
  t824 = (0xa * extract<7:0>(v12205))
  t825 = (0xb * extract<7:0>(v12205))
  t826 = (0xc * extract<7:0>(v12205))
  t827 = (0xd * extract<7:0>(v12205))
  t828 = (0xe * extract<7:0>(v12205))
  t829 = (0xf * extract<7:0>(v12205))
  t830 = (0x10 * extract<7:0>(v12205))
  t831 = (0x11 * extract<7:0>(v12205))
  t832 = (0x12 * extract<7:0>(v12205))
  t833 = (0x13 * extract<7:0>(v12205))
  t834 = (0x14 * extract<7:0>(v12205))
  t835 = (0x15 * extract<7:0>(v12205))
  t836 = (0x16 * extract<7:0>(v12205))
  t837 = (0x17 * extract<7:0>(v12205))
  t838 = (0x18 * extract<7:0>(v12205))
  t839 = (0x19 * extract<7:0>(v12205))
  t840 = (0x1a * extract<7:0>(v12205))
  t841 = (0x1b * extract<7:0>(v12205))
  t842 = (0x1c * extract<7:0>(v12205))
  t843 = (0x1d * extract<7:0>(v12205))
  t844 = (0x1e * extract<7:0>(v12205))
  t845 = (0x1f * extract<7:0>(v12205))
  t846 = (0x20 * extract<7:0>(v12205))
  t847 = (0x21 * extract<7:0>(v12205))
  t848 = (0x22 * extract<7:0>(v12205))
  t849 = (0x23 * extract<7:0>(v12205))
  t850 = (0x24 * extract<7:0>(v12205))
  t851 = (0x25 * extract<7:0>(v12205))
  t852 = (0x26 * extract<7:0>(v12205))
  t853 = (0x27 * extract<7:0>(v12205))
  t854 = (0x28 * extract<7:0>(v12205))
  t855 = (0x29 * extract<7:0>(v12205))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14263d8a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14120502d: mov rbp, rsp
    rbp = v2770;

    // 0x141205037: mov r13, r12
    r13 = v2673;

    // 0x14120503a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141205042: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141205071: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141205084: mov rsi, rcx
    rsi = v2794;

    // 0x141205087: mov rbx, rcx
    rbx = v2794;

    // 0x1412050aa: mov r9, rcx
    r9 = v2886;

    // 0x1412050ad: mov r10, rcx
    r10 = v2886;

    // 0x1412050b0: xor r9, r8
    r9 = v2888;

    // 0x1412050b7: mov rcx, r9
    rcx = v2901;

    // 0x1412050be: mov rdx, r9
    rdx = v2901;

    // 0x1412050e6: mov r8, r10
    r8 = v2892;

    // 0x1412050e9: xor r8, rdi
    r8 = v2951;

    // 0x1412050f0: mov rcx, r8
    rcx = v2962;

    // 0x1412050f7: mov rax, r8
    rax = v2962;

    // 0x141205115: mov r8, r10
    r8 = v2892;

    // 0x14120511c: xor r8, rdi
    r8 = v3009;

    // 0x141205123: mov rcx, r8
    rcx = v3031;

    // 0x14120512a: mov r9, r8
    r9 = v3031;

    // 0x14120516d: mov r11, rdx
    r11 = v3107;

    // 0x141205172: or rdi, rcx
    rdi = v3062;

    // 0x141205189: mov r9, r10
    r9 = v2892;

    // 0x14120518c: xor r9, r8
    r9 = v3157;

    // 0x141205193: mov rcx, r9
    rcx = v3168;

    // 0x14120519a: mov r10, r9
    r10 = v3168;

    // 0x1412051cc: imul r15, rax
    r15 = v2932;

    // 0x1412051d0: mov rdi, rax
    rdi = v3239;

    // 0x1412051d6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2829;

    // 0x141205212: mov rcx, rbx
    rcx = v2859;

    // 0x141205222: sub rdx, r15
    rdx = v3340;

    // 0x14120526a: imul r10, rdi
    r10 = v3396;

    // 0x141205275: sub rax, r10
    rax = v3413;

    // 0x141205289: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x141205290: mov rcx, rax
    rcx = v3477;

    // 0x1412052ba: imul r11, rdi
    r11 = v3510;

    // 0x1412052e3: sub rax, r11
    rax = v3560;

    // 0x141205331: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3297;

    // 0x141205339: add r14, r9
    r14 = v3647;

    // 0x141205346: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2842;

    // 0x14120534a: mov rax, rbx
    rax = v3671;

    // 0x14120534d: xor rax, r9
    rax = v3669;

    // 0x141205354: mov rcx, rax
    rcx = v3682;

    // 0x14120535b: mov r12, rax
    r12 = v3682;

    // 0x141205372: mov rax, rbx
    rax = v3671;

    // 0x141205375: xor rax, r13
    rax = v3718;

    // 0x14120537c: mov rcx, rax
    rcx = v3729;

    // 0x141205383: mov rdx, rax
    rdx = v3729;

    // 0x1412053a5: mov rax, rbx
    rax = v3671;

    // 0x1412053a8: xor rax, rsi
    rax = v3780;

    // 0x1412053af: mov rcx, rax
    rcx = v3791;

    // 0x1412053b6: mov r13, rax
    r13 = v3791;

    // 0x1412053f2: mov rsi, rbx
    rsi = v3671;

    // 0x1412053f5: xor rsi, rax
    rsi = v3868;

    // 0x1412053fc: mov rcx, rsi
    rcx = v3879;

    // 0x141205403: mov r13, rsi
    r13 = v3879;

    // 0x141205424: mov rcx, rdi
    rcx = v3655;

    // 0x141205427: mov r8, qword ptr [rbp - 0x28]
    r8 = v3358;

    // 0x141205436: add r10, r9
    r10 = v3943;

    // 0x141205439: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3458;

    // 0x141205441: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3582;

    // 0x141205461: xor rbx, rax
    rbx = v3992;

    // 0x141205468: mov rcx, rbx
    rcx = v4001;

    // 0x14120546f: mov r12, rbx
    r12 = v4001;

    // 0x141205490: lea rcx, [r15 + r9]
    rcx = v3943;

    // 0x141205494: mov rbx, r9
    rbx = v3943;

    // 0x141205497: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x14120549e: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1412054a5: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1412054b0: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x1412054b8: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x1412054bc: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x1412054c7: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x1412054d2: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x1412054dd: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x14120550d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3822;

    // 0x141205521: mov r12, qword ptr [rbp - 0x60]
    r12 = v2796;

    // 0x141205535: mov rdi, rax
    rdi = v4103;

    // 0x141205538: xor rdi, rsi
    rdi = t1;

    // 0x14120553b: imul rdi, rsi
    rdi = t2;

    // 0x14120553f: mov rcx, rdi
    rcx = v4243;

    // 0x141205542: shr rcx, 0x3c
    rcx = t3;

    // 0x141205546: mov r8, rdi
    r8 = v4243;

    // 0x141205549: shr r8, 0x20
    r8 = t4;

    // 0x14120554d: shr r8, cl
    r8 = t5;

    // 0x141205550: lea rcx, [r11 + rbx]
    rcx = v4060;

    // 0x141205554: mov r10, qword ptr [rbp - 0x10]
    r10 = v3961;

    // 0x14120555c: xor r8, rdi
    r8 = t6;

    // 0x14120555f: imul r8, rsi
    r8 = t7;

    // 0x14120556d: mov r10, rax
    r10 = v4103;

    // 0x141205570: xor r10, rdi
    r10 = t8;

    // 0x141205573: imul r10, rdi
    r10 = t9;

    // 0x141205577: mov rcx, r10
    rcx = v4309;

    // 0x14120557a: shr rcx, 0x3c
    rcx = t10;

    // 0x14120557e: mov rsi, r10
    rsi = v4309;

    // 0x141205581: shr rsi, 0x20
    rsi = t11;

    // 0x141205585: shr rsi, cl
    rsi = t12;

    // 0x141205588: xor rsi, r10
    rsi = t13;

    // 0x14120558b: imul rsi, rdi
    rsi = t14;

    // 0x14120558f: xor r8, rsi
    r8 = t15;

    // 0x14120559c: mov r10, rax
    r10 = v4103;

    // 0x14120559f: xor r10, rdi
    r10 = t16;

    // 0x1412055a2: imul r10, rdi
    r10 = t17;

    // 0x1412055a6: mov rcx, r10
    rcx = v4367;

    // 0x1412055a9: shr rcx, 0x3c
    rcx = t18;

    // 0x1412055ad: mov r11, r10
    r11 = v4367;

    // 0x1412055b0: shr r11, 0x20
    r11 = t19;

    // 0x1412055b4: shr r11, cl
    r11 = t20;

    // 0x1412055c1: xor rcx, r8
    rcx = t21;

    // 0x1412055c4: xor r11, r10
    r11 = t22;

    // 0x1412055c7: imul r11, rdi
    r11 = t23;

    // 0x1412055cb: xor r11, rsi
    r11 = t24;

    // 0x1412055d8: xor r8, r11
    r8 = t25;

    // 0x1412055db: or r8, rcx
    r8 = t26;

    // 0x1412055e8: mov r10, rax
    r10 = v4103;

    // 0x1412055eb: xor r10, rdi
    r10 = t27;

    // 0x1412055ee: imul r10, rdi
    r10 = t28;

    // 0x1412055f2: mov rcx, r10
    rcx = v4450;

    // 0x1412055f5: shr rcx, 0x3c
    rcx = t29;

    // 0x1412055f9: mov r11, r10
    r11 = v4450;

    // 0x1412055fc: shr r11, 0x20
    r11 = t30;

    // 0x141205600: shr r11, cl
    r11 = t31;

    // 0x141205603: xor r11, r10
    r11 = t32;

    // 0x141205606: imul r11, rdi
    r11 = t33;

    // 0x14120560a: xor r11, rsi
    r11 = t34;

    // 0x141205617: xor rcx, r11
    rcx = t35;

    // 0x14120562e: sub rdi, r9
    rdi = v4526;

    // 0x141205635: or rcx, r8
    rcx = t36;

    // 0x14120563d: sete cl
    rcx = t37;

    // 0x141205642: mov r10, rcx
    r10 = v4551;

    // 0x141205656: xor rax, rdx
    rax = t38;

    // 0x141205659: imul rax, rdx
    rax = t39;

    // 0x14120565d: mov rcx, rax
    rcx = v4580;

    // 0x141205660: shr rcx, 0x3c
    rcx = t40;

    // 0x141205664: mov r8, rax
    r8 = v4580;

    // 0x141205667: shr r8, 0x20
    r8 = t41;

    // 0x14120566b: shr r8, cl
    r8 = t42;

    // 0x14120566e: xor r8, rax
    r8 = t43;

    // 0x141205671: imul r8, rdx
    r8 = t44;

    // 0x141205675: xor r8, rsi
    r8 = t45;

    // 0x141205678: add rdi, r9
    rdi = v4207;

    // 0x14120567b: sub r8, rdi
    r8 = v4620;

    // 0x141205688: add rax, r8
    rax = t46;

    // 0x141205699: mov r9, qword ptr [rbp - 0x58]
    r9 = v2842;

    // 0x14120569d: mov r8, r9
    r8 = v4659;

    // 0x1412056a0: xor r8, rsi
    r8 = v4657;

    // 0x1412056a7: mov rcx, r8
    rcx = v4670;

    // 0x1412056ae: mov rdx, r8
    rdx = v4670;

    // 0x1412056b8: add rax, rdi
    rax = v4627;

    // 0x1412056cc: mov rdi, r9
    rdi = v4659;

    // 0x1412056cf: xor rdi, rsi
    rdi = v4718;

    // 0x1412056d6: mov rcx, rdi
    rcx = v4729;

    // 0x1412056dd: mov r8, rdi
    r8 = v4729;

    // 0x1412056fe: mov r10, rcx
    r10 = v4778;

    // 0x141205712: mov r8, r9
    r8 = v4659;

    // 0x141205715: xor r8, rdi
    r8 = v4798;

    // 0x14120571c: mov rcx, r8
    rcx = v4809;

    // 0x141205723: mov rsi, r8
    rsi = v4809;

    // 0x141205741: mov r8, r9
    r8 = v4659;

    // 0x141205744: xor r8, rdi
    r8 = v4856;

    // 0x14120574b: mov rcx, r8
    rcx = v4867;

    // 0x141205752: mov r9, r8
    r9 = v4867;

    // 0x141205769: mov rsi, rcx
    rsi = v4898;

    // 0x14120578a: mov rdi, rcx
    rdi = v4938;

    // 0x141205794: mov r11, qword ptr [rbp - 0x18]
    r11 = v2829;

    // 0x14120579e: mov r15, r12
    r15 = v4220;

    // 0x1412057ab: sub rdx, rax
    rdx = v4971;

    // 0x1412057bc: mov rcx, rsi
    rcx = v4905;

    // 0x1412057d6: mov r9, qword ptr [rbp - 0x40]
    r9 = v2892;

    // 0x1412057da: xor r9, rdi
    r9 = v5023;

    // 0x1412057e1: mov rcx, r9
    rcx = v5034;

    // 0x1412057e8: mov rsi, r9
    rsi = v5034;

    // 0x1412057fc: mov r13, r8
    r13 = v5070;

    // 0x14120580a: sub rsi, rax
    rsi = v5090;

    // 0x14120580d: sub rsi, rdx
    rsi = v5097;

    // 0x14120581a: mov r12, qword ptr [rbp - 0x68]
    r12 = v4144;

    // 0x14120581e: mov r8, r12
    r8 = v5115;

    // 0x141205821: xor r8, rdi
    r8 = t47;

    // 0x141205824: imul r8, rdi
    r8 = t48;

    // 0x141205828: mov rcx, r8
    rcx = v5126;

    // 0x14120582b: shr rcx, 0x3c
    rcx = t49;

    // 0x14120582f: mov r10, r8
    r10 = v5126;

    // 0x141205832: shr r10, 0x20
    r10 = t50;

    // 0x141205836: shr r10, cl
    r10 = t51;

    // 0x141205846: xor r10, r8
    r10 = t52;

    // 0x141205849: imul r10, rdi
    r10 = t53;

    // 0x141205857: mov rdi, r12
    rdi = v5115;

    // 0x14120585a: xor rdi, rsi
    rdi = t54;

    // 0x14120585d: imul rdi, rsi
    rdi = t55;

    // 0x141205861: mov rcx, rdi
    rcx = v5187;

    // 0x141205864: shr rcx, 0x3c
    rcx = t56;

    // 0x141205868: mov r8, rdi
    r8 = v5187;

    // 0x14120586b: shr r8, 0x20
    r8 = t57;

    // 0x14120586f: shr r8, cl
    r8 = t58;

    // 0x141205872: xor r8, rdi
    r8 = t59;

    // 0x141205875: imul r8, rsi
    r8 = t60;

    // 0x141205879: xor r8, r10
    r8 = t61;

    // 0x141205886: xor rsi, r8
    rsi = t62;

    // 0x141205893: mov r8, r12
    r8 = v5115;

    // 0x141205896: xor r8, rdi
    r8 = t63;

    // 0x141205899: imul r8, rdi
    r8 = t64;

    // 0x14120589d: mov rcx, r8
    rcx = v5254;

    // 0x1412058a0: shr rcx, 0x3c
    rcx = t65;

    // 0x1412058a4: mov r11, r8
    r11 = v5254;

    // 0x1412058a7: shr r11, 0x20
    r11 = t66;

    // 0x1412058ab: shr r11, cl
    r11 = t67;

    // 0x1412058ae: xor r11, r8
    r11 = t68;

    // 0x1412058b1: imul r11, rdi
    r11 = t69;

    // 0x1412058b5: xor r11, r10
    r11 = t70;

    // 0x1412058c2: xor rcx, r11
    rcx = t71;

    // 0x1412058cd: add r14, rax
    r14 = v4699;

    // 0x1412058d3: mov r11, r15
    r11 = v4969;

    // 0x1412058d6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3297;

    // 0x1412058e7: sub r15, r14
    r15 = v5337;

    // 0x1412058ea: add r14, qword ptr [rbp - 0x30]
    r14 = v4064;

    // 0x1412058f9: add r14, r15
    r14 = v5347;

    // 0x1412058fc: or rcx, rsi
    rcx = t72;

    // 0x1412058ff: sete bl
    rbx = t73;

    // 0x14120590f: mov rdi, r12
    rdi = v5115;

    // 0x141205912: xor rdi, rsi
    rdi = t74;

    // 0x141205915: imul rdi, rsi
    rdi = t75;

    // 0x141205919: mov rcx, rdi
    rcx = v5407;

    // 0x14120591c: shr rcx, 0x3c
    rcx = t76;

    // 0x141205920: mov r8, rdi
    r8 = v5407;

    // 0x141205923: shr r8, 0x20
    r8 = t77;

    // 0x141205927: shr r8, cl
    r8 = t78;

    // 0x14120592a: xor r8, rdi
    r8 = t79;

    // 0x14120592d: imul r8, rsi
    r8 = t80;

    // 0x141205931: xor r8, r10
    r8 = t81;

    // 0x141205946: sete sil
    rsi = t82;

    // 0x14120594f: mov r8, rsi
    r8 = v5470;

    // 0x14120595c: xor r12, rsi
    r12 = t83;

    // 0x14120595f: imul r12, rsi
    r12 = t84;

    // 0x141205963: mov rcx, r12
    rcx = v5488;

    // 0x141205966: shr rcx, 0x3c
    rcx = t85;

    // 0x14120596a: mov rbx, r12
    rbx = v5488;

    // 0x14120596d: shr rbx, 0x20
    rbx = t86;

    // 0x141205971: shr rbx, cl
    rbx = t87;

    // 0x141205974: xor rbx, r12
    rbx = t88;

    // 0x141205977: imul rbx, rsi
    rbx = t89;

    // 0x14120597b: xor rbx, r10
    rbx = t90;

    // 0x141205982: mov rcx, rbx
    rcx = v5528;

    // 0x141205985: sub rcx, rax
    rcx = v5546;

    // 0x141205988: sub rcx, rdx
    rcx = v5548;

    // 0x14120598b: sub rcx, r9
    rcx = v5556;

    // 0x14120598e: sub rcx, r15
    rcx = v5564;

    // 0x14120599b: add rax, rcx
    rax = t91;

    // 0x1412059a2: add rax, r14
    rax = v5372;

    // 0x1412059b2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4157;

    // 0x1412059b6: mov rax, rsi
    rax = v5630;

    // 0x1412059bf: mov rdi, r11
    rdi = v5326;

    // 0x1412059c8: mov r15, rsi
    r15 = v5630;

    // 0x1412059cb: mov rdx, rsi
    rdx = v5630;

    // 0x1412059d1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4077;

    // 0x1412059d8: sub rax, rcx
    rax = t92;

    // 0x1412059e3: sub r15, rcx
    r15 = t92;

    // 0x1412059e6: sub r15, rax
    r15 = v5696;

    // 0x1412059e9: mov r11, qword ptr [rbp - 0x18]
    r11 = v5355;

    // 0x1412059f1: add r15, rax
    r15 = v5692;

    // 0x1412059f4: add rcx, r15
    rcx = v5671;

    // 0x141205a02: add r15, rcx
    r15 = v5726;

    // 0x141205a12: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4090;

    // 0x141205a16: sub rax, rsi
    rax = t93;

    // 0x141205a23: add rcx, rax
    rcx = t94;

    // 0x141205a2a: mov rax, qword ptr [rbp - 0x28]
    rax = v4118;

    // 0x141205a2e: sub rax, rsi
    rax = t95;

    // 0x141205a31: sub rax, rcx
    rax = v5800;

    // 0x141205a38: add rax, rcx
    rax = v5794;

    // 0x141205a3b: add rsi, rax
    rsi = v5774;

    // 0x141205a45: add rax, rsi
    rax = v5828;

    // 0x141205a4e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4131;

    // 0x141205a52: or eax, ecx
    rax = t96;

    // 0x141205a54: lea r13d, [rdx + rcx]
    r13 = t97;

    // 0x141205a58: mov r8, rcx
    r8 = v5869;

    // 0x141205a5b: mov r12d, r13d
    r12 = t97;

    // 0x141205a6b: mov rcx, rdx
    rcx = v5662;

    // 0x141205a71: mov esi, r13d
    rsi = t97;

    // 0x141205a74: and esi, r9d
    rsi = t98;

    // 0x141205a7a: mov rax, r8
    rax = v5882;

    // 0x141205a7d: mov rbx, r8
    rbx = v5882;

    // 0x141205a80: shr rax, 0x19
    rax = t99;

    // 0x141205a84: mov r14, rcx
    r14 = v5907;

    // 0x141205a91: lea r8d, [r14 + rax]
    r8 = t100;

    // 0x141205a95: or r14d, eax
    r14 = t101;

    // 0x141205a9c: seta dil
    rdi = t102;

    // 0x141205aa6: seta r11b
    r11 = t103;

    // 0x141205aaa: add r8d, edi
    r8 = t104;

    // 0x141205aad: mov edx, r8d
    rdx = t104;

    // 0x141205ab0: and edx, r9d
    rdx = t105;

    // 0x141205ab3: sub r8d, r14d
    r8 = t106;

    // 0x141205ab6: sub r8d, r11d
    r8 = t107;

    // 0x141205ab9: and r9d, r8d
    r9 = t108;

    // 0x141205abc: shl r8, 0x19
    r8 = t109;

    // 0x141205ac0: or r12, r8
    r12 = v6052;

    // 0x141205ac3: mov rsi, rbx
    rsi = v5935;

    // 0x141205ac6: shr rsi, 0x32
    rsi = t110;

    // 0x141205aca: mov rbx, rcx
    rbx = v5907;

    // 0x141205ad4: or r8d, esi
    r8 = t111;

    // 0x141205adc: seta cl
    rcx = t112;

    // 0x141205adf: add eax, edi
    rax = t113;

    // 0x141205ae9: sete r10b
    r10 = t114;

    // 0x141205aed: and r10d, edi
    r10 = t115;

    // 0x141205af0: or r10d, ecx
    r10 = t116;

    // 0x141205af8: seta al
    rax = t117;

    // 0x141205afb: add r14d, r11d
    r14 = t118;

    // 0x141205afe: neg r14d
    r14 = t119;

    // 0x141205b0a: sete cl
    rcx = t120;

    // 0x141205b0d: and ecx, r11d
    rcx = t121;

    // 0x141205b10: or ecx, eax
    rcx = t122;

    // 0x141205b12: add ecx, r8d
    rcx = t123;

    // 0x141205b15: add ebx, esi
    rbx = t124;

    // 0x141205b17: add ebx, r10d
    rbx = t125;

    // 0x141205b1a: sub ebx, ecx
    rbx = t126;

    // 0x141205b26: and r9, r12
    r9 = t127;

    // 0x141205b29: shl rbx, 0x32
    rbx = t128;

    // 0x141205b2d: sub r9, qword ptr [rbp - 0x80]
    r9 = t129;

    // 0x141205b31: add r9, rbx
    r9 = t130;

    // 0x141205b3f: mov r11, qword ptr [rbp - 0x78]
    r11 = v4131;

    // 0x141205b43: mov eax, r11d
    rax = t131;

    // 0x141205b46: and eax, r14d
    rax = t132;

    // 0x141205b49: and r13d, r14d
    r13 = t133;

    // 0x141205b4c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5886;

    // 0x141205b53: mov r10, r11
    r10 = v6293;

    // 0x141205b56: shr r10, 0x18
    r10 = t134;

    // 0x141205b5a: mov esi, r10d
    rsi = t135;

    // 0x141205b5d: and esi, r14d
    rsi = t136;

    // 0x141205b60: mov r12, qword ptr [rbp - 0x70]
    r12 = v4157;

    // 0x141205b64: mov rcx, r12
    rcx = v6343;

    // 0x141205b6b: lea r8d, [rcx + r10]
    r8 = t137;

    // 0x141205b6f: or r10d, ecx
    r10 = t138;

    // 0x141205b7f: mov r13, rdi
    r13 = v6316;

    // 0x141205b82: seta al
    rax = t139;

    // 0x141205b85: add r8d, edx
    r8 = t137;

    // 0x141205b88: mov edi, r8d
    rdi = t137;

    // 0x141205b8b: and edi, r14d
    rdi = t140;

    // 0x141205b91: sub r8d, eax
    r8 = t141;

    // 0x141205b94: and r14d, r8d
    r14 = t142;

    // 0x141205b97: shl r8, 0x18
    r8 = t143;

    // 0x141205b9b: or r13, r8
    r13 = v6444;

    // 0x141205ba2: shr r11, 0x30
    r11 = t144;

    // 0x141205ba9: or ebx, r11d
    rbx = t145;

    // 0x141205bcd: seta cl
    rcx = t146;

    // 0x141205bd0: add r10d, eax
    r10 = t147;

    // 0x141205bd3: neg r10d
    r10 = t148;

    // 0x141205bdf: sete dl
    rdx = t149;

    // 0x141205be2: and edx, eax
    rdx = t150;

    // 0x141205be4: or edx, ecx
    rdx = t151;

    // 0x141205be6: add edx, ebx
    rdx = t152;

    // 0x141205be8: mov rax, r12
    rax = v6458;

    // 0x141205beb: add eax, r11d
    rax = t153;

    // 0x141205bee: add eax, esi
    rax = t153;

    // 0x141205bf0: sub eax, edx
    rax = t154;

    // 0x141205bf2: mov rcx, rax
    rcx = v6633;

    // 0x141205bff: and rdx, r13
    rdx = t155;

    // 0x141205c02: shl rcx, 0x30
    rcx = t156;

    // 0x141205c06: mov rax, qword ptr [rbp - 0x80]
    rax = v4105;

    // 0x141205c0a: sub rdx, rax
    rdx = t157;

    // 0x141205c0d: add rdx, rcx
    rdx = t158;

    // 0x141205c10: sub rdx, r9
    rdx = v6669;

    // 0x141205c13: mov r12, qword ptr [rbp - 0x18]
    r12 = v5355;

    // 0x141205c1b: add rdx, r9
    rdx = v6287;

    // 0x141205c1e: add rax, rdx
    rax = v6659;

    // 0x141205c24: mov r13, qword ptr [rbp - 0x40]
    r13 = v5477;

    // 0x141205c2c: add rdx, rax
    rdx = v6699;

    // 0x141205c3d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2842;

    // 0x141205c45: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4187;

    // 0x141205c4c: mov rsi, r10
    rsi = v6739;

    // 0x141205c5d: mov rax, rsi
    rax = v6743;

    // 0x141205c64: add rax, r8
    rax = v6735;

    // 0x141205c79: add rdi, rsi
    rdi = v6763;

    // 0x141205c7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4508;

    // 0x141205c84: add rax, rdi
    rax = v6783;

    // 0x141205c87: sub rsi, rdi
    rsi = v6763;

    // 0x141205c8a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4551;

    // 0x141205c91: mov rdi, r11
    rdi = v6803;

    // 0x141205c94: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4981;

    // 0x141205c9b: or rdi, r14
    rdi = v6807;

    // 0x141205c9e: or rdi, qword ptr [rbp - 0x10]
    rdi = v5077;

    // 0x141205ca6: add rcx, rsi
    rcx = v6795;

    // 0x141205cbb: add rdi, rsi
    rdi = v6795;

    // 0x141205cbe: add rax, rcx
    rax = v6835;

    // 0x141205cc1: sub rdi, rcx
    rdi = v6845;

    // 0x141205cc4: mov rcx, r13
    rcx = v6715;

    // 0x141205cc7: or rcx, r12
    rcx = v6685;

    // 0x141205cce: add rdi, rax
    rdi = v6853;

    // 0x141205cd1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4938;

    // 0x141205cdf: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x141205ce8: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4170;

    // 0x141205cef: mov r9, qword ptr [rbp - 0x68]
    r9 = v4144;

    // 0x141205cf3: sub r9, r8
    r9 = v6912;

    // 0x141205d00: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3217;

    // 0x141205d07: or rsi, qword ptr [rbp - 0xf0]
    rsi = v3137;

    // 0x141205d0e: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x141205d15: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5594;

    // 0x141205d22: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5848;

    // 0x141205d3b: setne dl
    rdx = t159;

    // 0x141205d3e: and dl, cl
    rdx = t159;

    // 0x141205d40: or dl, byte ptr [rbp - 2]
    rdx = t160;

    // 0x141205d43: and dl, al
    rdx = t160;

    // 0x141205d4b: imul rax, r9
    rax = v6914;

    // 0x141205d4f: add rax, r8
    rax = v7033;

    // 0x141205d72: add rcx, rax
    rcx = v7062;

    // 0x141205d75: add rax, qword ptr [rbp - 0x48]
    rax = v5528;

    // 0x141205d7d: sub rax, rcx
    rax = v7072;

    // 0x141205d8a: add rdx, rax
    rdx = t161;

    // 0x141205d9b: add rax, qword ptr [rbp - 0x30]
    rax = v4064;

    // 0x141205d9f: add rax, rcx
    rax = v7108;

    // 0x141205db3: add rcx, rdx
    rcx = v7126;

    // 0x141205de4: add rax, rdx
    rax = v7169;

    // 0x141205deb: sub rdx, rax
    rdx = v7165;

    // 0x141205df8: add rsi, rdx
    rsi = v7191;

    // 0x141205dff: sub rdx, rsi
    rdx = v7183;

    // 0x141205e0c: add rdi, rdx
    rdi = v7213;

    // 0x141205e13: sub rdx, rdi
    rdx = v7205;

    // 0x141205e20: add r8, rdx
    r8 = v7235;

    // 0x141205e28: sub rdx, r8
    rdx = v7227;

    // 0x141205e35: add r9, rdx
    r9 = v7257;

    // 0x141205e3d: sub rdx, r9
    rdx = v7249;

    // 0x141205e4a: add r10, rdx
    r10 = v7279;

    // 0x141205e51: add rcx, qword ptr [rbp - 0xe0]
    rcx = v2859;

    // 0x141205e58: add rcx, rax
    rcx = v7293;

    // 0x141205e5b: add rcx, rsi
    rcx = v7301;

    // 0x141205e5e: add rcx, rdi
    rcx = v7309;

    // 0x141205e61: add rcx, r8
    rcx = v7317;

    // 0x141205e64: add rcx, r9
    rcx = v7325;

    // 0x141205e67: add rcx, r10
    rcx = v7333;

    // 0x141205e82: pop rbp
    rbp = v2057;

    // 0x14120502d: mov rbp, rsp
    rbp = v7380;

    // 0x141205037: mov r13, r12
    r13 = v6940;

    // 0x14120503a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141205042: mov r14, qword ptr [r12 + 0x198]
    r14 = v7138;

    // 0x141205071: mov rax, qword ptr [r12 + 0xf0]
    rax = v6882;

    // 0x141205084: mov rsi, rcx
    rsi = v7404;

    // 0x141205087: mov rbx, rcx
    rbx = v7404;

    // 0x1412050aa: mov r9, rcx
    r9 = v7496;

    // 0x1412050ad: mov r10, rcx
    r10 = v7496;

    // 0x1412050b0: xor r9, r8
    r9 = v7498;

    // 0x1412050b7: mov rcx, r9
    rcx = v7511;

    // 0x1412050be: mov rdx, r9
    rdx = v7511;

    // 0x1412050e6: mov r8, r10
    r8 = v7502;

    // 0x1412050e9: xor r8, rdi
    r8 = v7561;

    // 0x1412050f0: mov rcx, r8
    rcx = v7572;

    // 0x1412050f7: mov rax, r8
    rax = v7572;

    // 0x141205115: mov r8, r10
    r8 = v7502;

    // 0x14120511c: xor r8, rdi
    r8 = v7619;

    // 0x141205123: mov rcx, r8
    rcx = v7641;

    // 0x14120512a: mov r9, r8
    r9 = v7641;

    // 0x14120516d: mov r11, rdx
    r11 = v7717;

    // 0x141205172: or rdi, rcx
    rdi = v7672;

    // 0x141205189: mov r9, r10
    r9 = v7502;

    // 0x14120518c: xor r9, r8
    r9 = v7767;

    // 0x141205193: mov rcx, r9
    rcx = v7778;

    // 0x14120519a: mov r10, r9
    r10 = v7778;

    // 0x1412051cc: imul r15, rax
    r15 = v7542;

    // 0x1412051d0: mov rdi, rax
    rdi = v7849;

    // 0x1412051d6: mov r9, qword ptr [rbp - 0x18]
    r9 = v7439;

    // 0x1412051da: imul r15, r9
    r15 = v7862;

    // 0x141205212: mov rcx, rbx
    rcx = v7469;

    // 0x14120526a: imul r10, rdi
    r10 = v8006;

    // 0x141205271: imul r10, r9
    r10 = v8046;

    // 0x141205289: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x141205290: mov rcx, rax
    rcx = v8087;

    // 0x1412052ba: imul r11, rdi
    r11 = v8120;

    // 0x1412052df: imul r11, r9
    r11 = v8132;

    // 0x141205331: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7907;

    // 0x141205335: imul r9, rdi
    r9 = v8239;

    // 0x141205346: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7452;

    // 0x14120534a: mov rax, rbx
    rax = v8281;

    // 0x14120534d: xor rax, r9
    rax = v8279;

    // 0x141205354: mov rcx, rax
    rcx = v8292;

    // 0x14120535b: mov r12, rax
    r12 = v8292;

    // 0x141205372: mov rax, rbx
    rax = v8281;

    // 0x141205375: xor rax, r13
    rax = v8328;

    // 0x14120537c: mov rcx, rax
    rcx = v8339;

    // 0x141205383: mov rdx, rax
    rdx = v8339;

    // 0x1412053a5: mov rax, rbx
    rax = v8281;

    // 0x1412053a8: xor rax, rsi
    rax = v8390;

    // 0x1412053af: mov rcx, rax
    rcx = v8401;

    // 0x1412053b6: mov r13, rax
    r13 = v8401;

    // 0x1412053f2: mov rsi, rbx
    rsi = v8281;

    // 0x1412053f5: xor rsi, rax
    rsi = v8478;

    // 0x1412053fc: mov rcx, rsi
    rcx = v8489;

    // 0x141205403: mov r13, rsi
    r13 = v8489;

    // 0x141205424: mov rcx, rdi
    rcx = v8265;

    // 0x141205427: mov r8, qword ptr [rbp - 0x28]
    r8 = v7968;

    // 0x14120542b: imul r8, rdi
    r8 = v8547;

    // 0x141205439: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8068;

    // 0x14120543d: imul rdi, rcx
    rdi = v8563;

    // 0x141205441: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8192;

    // 0x141205445: imul rsi, rcx
    rsi = v8569;

    // 0x141205461: xor rbx, rax
    rbx = v8602;

    // 0x141205468: mov rcx, rbx
    rcx = v8611;

    // 0x14120546f: mov r12, rbx
    r12 = v8611;

    // 0x141205494: mov rbx, r9
    rbx = v8553;

    // 0x141205497: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7402;

    // 0x14120549e: mov rax, qword ptr [rdx]
    rax = v6942;

    // 0x1412054a5: mov rax, qword ptr [rdx + 8]
    rax = v5757;

    // 0x1412054b0: mov rax, qword ptr [rdx + 0x30]
    rax = v6966;

    // 0x1412054b8: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x1412054bc: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v6721;

    // 0x1412054c7: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x1412054d2: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x1412054dd: mov rdx, qword ptr [rdx + 0x170]
    rdx = v7037;

    // 0x14120550d: mov r9, qword ptr [rbp - 0x50]
    r9 = v8432;

    // 0x141205521: mov r12, qword ptr [rbp - 0x60]
    r12 = v7406;

    // 0x141205535: mov rdi, rax
    rdi = v8713;

    // 0x141205538: xor rdi, rsi
    rdi = t162;

    // 0x14120553b: imul rdi, rsi
    rdi = t163;

    // 0x14120553f: mov rcx, rdi
    rcx = v8853;

    // 0x141205542: shr rcx, 0x3c
    rcx = t164;

    // 0x141205546: mov r8, rdi
    r8 = v8853;

    // 0x141205549: shr r8, 0x20
    r8 = t165;

    // 0x14120554d: shr r8, cl
    r8 = t166;

    // 0x141205554: mov r10, qword ptr [rbp - 0x10]
    r10 = v8571;

    // 0x14120555c: xor r8, rdi
    r8 = t167;

    // 0x14120555f: imul r8, rsi
    r8 = t168;

    // 0x14120556d: mov r10, rax
    r10 = v8713;

    // 0x141205570: xor r10, rdi
    r10 = t169;

    // 0x141205573: imul r10, rdi
    r10 = t170;

    // 0x141205577: mov rcx, r10
    rcx = v8919;

    // 0x14120557a: shr rcx, 0x3c
    rcx = t171;

    // 0x14120557e: mov rsi, r10
    rsi = v8919;

    // 0x141205581: shr rsi, 0x20
    rsi = t172;

    // 0x141205585: shr rsi, cl
    rsi = t173;

    // 0x141205588: xor rsi, r10
    rsi = t174;

    // 0x14120558b: imul rsi, rdi
    rsi = t175;

    // 0x14120558f: xor r8, rsi
    r8 = t176;

    // 0x14120559c: mov r10, rax
    r10 = v8713;

    // 0x14120559f: xor r10, rdi
    r10 = t177;

    // 0x1412055a2: imul r10, rdi
    r10 = t178;

    // 0x1412055a6: mov rcx, r10
    rcx = v8977;

    // 0x1412055a9: shr rcx, 0x3c
    rcx = t179;

    // 0x1412055ad: mov r11, r10
    r11 = v8977;

    // 0x1412055b0: shr r11, 0x20
    r11 = t180;

    // 0x1412055b4: shr r11, cl
    r11 = t181;

    // 0x1412055c1: xor rcx, r8
    rcx = t182;

    // 0x1412055c4: xor r11, r10
    r11 = t183;

    // 0x1412055c7: imul r11, rdi
    r11 = t184;

    // 0x1412055cb: xor r11, rsi
    r11 = t185;

    // 0x1412055d8: xor r8, r11
    r8 = t186;

    // 0x1412055db: or r8, rcx
    r8 = t187;

    // 0x1412055e8: mov r10, rax
    r10 = v8713;

    // 0x1412055eb: xor r10, rdi
    r10 = t188;

    // 0x1412055ee: imul r10, rdi
    r10 = t189;

    // 0x1412055f2: mov rcx, r10
    rcx = v9060;

    // 0x1412055f5: shr rcx, 0x3c
    rcx = t190;

    // 0x1412055f9: mov r11, r10
    r11 = v9060;

    // 0x1412055fc: shr r11, 0x20
    r11 = t191;

    // 0x141205600: shr r11, cl
    r11 = t192;

    // 0x141205603: xor r11, r10
    r11 = t193;

    // 0x141205606: imul r11, rdi
    r11 = t194;

    // 0x14120560a: xor r11, rsi
    r11 = t195;

    // 0x141205617: xor rcx, r11
    rcx = t196;

    // 0x14120562e: sub rdi, r9
    rdi = v9136;

    // 0x141205631: imul rdi, r10
    rdi = v9138;

    // 0x141205635: or rcx, r8
    rcx = t197;

    // 0x14120563d: sete cl
    rcx = t198;

    // 0x141205640: and ecx, edx
    rcx = t199;

    // 0x141205642: mov r10, rcx
    r10 = v9162;

    // 0x141205656: xor rax, rdx
    rax = t200;

    // 0x141205659: imul rax, rdx
    rax = t201;

    // 0x14120565d: mov rcx, rax
    rcx = v9191;

    // 0x141205660: shr rcx, 0x3c
    rcx = t202;

    // 0x141205664: mov r8, rax
    r8 = v9191;

    // 0x141205667: shr r8, 0x20
    r8 = t203;

    // 0x14120566b: shr r8, cl
    r8 = t204;

    // 0x14120566e: xor r8, rax
    r8 = t205;

    // 0x141205671: imul r8, rdx
    r8 = t206;

    // 0x141205675: xor r8, rsi
    r8 = t207;

    // 0x141205678: add rdi, r9
    rdi = v9146;

    // 0x14120567b: sub r8, rdi
    r8 = t208;

    // 0x141205688: add rax, r8
    rax = t209;

    // 0x14120568b: imul rax, r10
    rax = t210;

    // 0x141205699: mov r9, qword ptr [rbp - 0x58]
    r9 = v7452;

    // 0x14120569d: mov r8, r9
    r8 = v9270;

    // 0x1412056a0: xor r8, rsi
    r8 = v9268;

    // 0x1412056a7: mov rcx, r8
    rcx = v9281;

    // 0x1412056ae: mov rdx, r8
    rdx = v9281;

    // 0x1412056b8: add rax, rdi
    rax = t211;

    // 0x1412056cc: mov rdi, r9
    rdi = v9270;

    // 0x1412056cf: xor rdi, rsi
    rdi = v9329;

    // 0x1412056d6: mov rcx, rdi
    rcx = v9340;

    // 0x1412056dd: mov r8, rdi
    r8 = v9340;

    // 0x1412056fe: mov r10, rcx
    r10 = v9389;

    // 0x141205712: mov r8, r9
    r8 = v9270;

    // 0x141205715: xor r8, rdi
    r8 = v9409;

    // 0x14120571c: mov rcx, r8
    rcx = v9420;

    // 0x141205723: mov rsi, r8
    rsi = v9420;

    // 0x141205741: mov r8, r9
    r8 = v9270;

    // 0x141205744: xor r8, rdi
    r8 = v9467;

    // 0x14120574b: mov rcx, r8
    rcx = v9478;

    // 0x141205752: mov r9, r8
    r9 = v9478;

    // 0x141205769: mov rsi, rcx
    rsi = v9509;

    // 0x14120578a: mov rdi, rcx
    rdi = v9549;

    // 0x141205794: mov r11, qword ptr [rbp - 0x18]
    r11 = v7439;

    // 0x14120579e: mov r15, r12
    r15 = v8830;

    // 0x1412057ab: sub rdx, rax
    rdx = t212;

    // 0x1412057b8: imul rdx, rcx
    rdx = v9584;

    // 0x1412057bc: mov rcx, rsi
    rcx = v9516;

    // 0x1412057d6: mov r9, qword ptr [rbp - 0x40]
    r9 = v7502;

    // 0x1412057da: xor r9, rdi
    r9 = v9634;

    // 0x1412057e1: mov rcx, r9
    rcx = v9645;

    // 0x1412057e8: mov rsi, r9
    rsi = v9645;

    // 0x1412057fc: mov r13, r8
    r13 = v9681;

    // 0x14120580a: sub rsi, rax
    rsi = t213;

    // 0x14120580d: sub rsi, rdx
    rsi = t214;

    // 0x14120581a: mov r12, qword ptr [rbp - 0x68]
    r12 = v8754;

    // 0x14120581e: mov r8, r12
    r8 = v9726;

    // 0x141205821: xor r8, rdi
    r8 = t215;

    // 0x141205824: imul r8, rdi
    r8 = t216;

    // 0x141205828: mov rcx, r8
    rcx = v9737;

    // 0x14120582b: shr rcx, 0x3c
    rcx = t217;

    // 0x14120582f: mov r10, r8
    r10 = v9737;

    // 0x141205832: shr r10, 0x20
    r10 = t218;

    // 0x141205836: shr r10, cl
    r10 = t219;

    // 0x141205843: add r9, rsi
    r9 = t220;

    // 0x141205846: xor r10, r8
    r10 = t221;

    // 0x141205849: imul r10, rdi
    r10 = t222;

    // 0x141205857: mov rdi, r12
    rdi = v9726;

    // 0x14120585a: xor rdi, rsi
    rdi = t223;

    // 0x14120585d: imul rdi, rsi
    rdi = t224;

    // 0x141205861: mov rcx, rdi
    rcx = v9798;

    // 0x141205864: shr rcx, 0x3c
    rcx = t225;

    // 0x141205868: mov r8, rdi
    r8 = v9798;

    // 0x14120586b: shr r8, 0x20
    r8 = t226;

    // 0x14120586f: shr r8, cl
    r8 = t227;

    // 0x141205872: xor r8, rdi
    r8 = t228;

    // 0x141205875: imul r8, rsi
    r8 = t229;

    // 0x141205879: xor r8, r10
    r8 = t230;

    // 0x141205886: xor rsi, r8
    rsi = t231;

    // 0x141205893: mov r8, r12
    r8 = v9726;

    // 0x141205896: xor r8, rdi
    r8 = t232;

    // 0x141205899: imul r8, rdi
    r8 = t233;

    // 0x14120589d: mov rcx, r8
    rcx = v9865;

    // 0x1412058a0: shr rcx, 0x3c
    rcx = t234;

    // 0x1412058a4: mov r11, r8
    r11 = v9865;

    // 0x1412058a7: shr r11, 0x20
    r11 = t235;

    // 0x1412058ab: shr r11, cl
    r11 = t236;

    // 0x1412058ae: xor r11, r8
    r11 = t237;

    // 0x1412058b1: imul r11, rdi
    r11 = t238;

    // 0x1412058b5: xor r11, r10
    r11 = t239;

    // 0x1412058c2: xor rcx, r11
    rcx = t240;

    // 0x1412058c5: imul r9, r13
    r9 = v9768;

    // 0x1412058c9: lea r14, [rdx + r9]
    r14 = t241;

    // 0x1412058cd: add r14, rax
    r14 = t242;

    // 0x1412058d3: mov r11, r15
    r11 = v9580;

    // 0x1412058d6: mov r8, qword ptr [rbp - 0x20]
    r8 = v7907;

    // 0x1412058e7: sub r15, r14
    r15 = t243;

    // 0x1412058ea: add r14, qword ptr [rbp - 0x30]
    r14 = t244;

    // 0x1412058f5: imul r15, rdi
    r15 = v9950;

    // 0x1412058f9: add r14, r15
    r14 = t245;

    // 0x1412058fc: or rcx, rsi
    rcx = t246;

    // 0x1412058ff: sete bl
    rbx = t247;

    // 0x141205902: and bl, r8b
    rbx = t248;

    // 0x14120590f: mov rdi, r12
    rdi = v9726;

    // 0x141205912: xor rdi, rsi
    rdi = t249;

    // 0x141205915: imul rdi, rsi
    rdi = t250;

    // 0x141205919: mov rcx, rdi
    rcx = v10018;

    // 0x14120591c: shr rcx, 0x3c
    rcx = t251;

    // 0x141205920: mov r8, rdi
    r8 = v10018;

    // 0x141205923: shr r8, 0x20
    r8 = t252;

    // 0x141205927: shr r8, cl
    r8 = t253;

    // 0x14120592a: xor r8, rdi
    r8 = t254;

    // 0x14120592d: imul r8, rsi
    r8 = t255;

    // 0x141205931: xor r8, r10
    r8 = t256;

    // 0x141205946: sete sil
    rsi = t257;

    // 0x14120594a: movzx ecx, bl
    rcx = t258;

    // 0x14120594d: and esi, ecx
    rsi = t259;

    // 0x14120594f: mov r8, rsi
    r8 = v10084;

    // 0x14120595c: xor r12, rsi
    r12 = t260;

    // 0x14120595f: imul r12, rsi
    r12 = t261;

    // 0x141205963: mov rcx, r12
    rcx = v10102;

    // 0x141205966: shr rcx, 0x3c
    rcx = t262;

    // 0x14120596a: mov rbx, r12
    rbx = v10102;

    // 0x14120596d: shr rbx, 0x20
    rbx = t263;

    // 0x141205971: shr rbx, cl
    rbx = t264;

    // 0x141205974: xor rbx, r12
    rbx = t265;

    // 0x141205977: imul rbx, rsi
    rbx = t266;

    // 0x14120597b: xor rbx, r10
    rbx = t267;

    // 0x141205982: mov rcx, rbx
    rcx = v10142;

    // 0x141205985: sub rcx, rax
    rcx = t268;

    // 0x141205988: sub rcx, rdx
    rcx = t269;

    // 0x14120598b: sub rcx, r9
    rcx = t270;

    // 0x14120598e: sub rcx, r15
    rcx = t271;

    // 0x14120599b: add rax, rcx
    rax = t272;

    // 0x14120599e: imul rax, r8
    rax = t273;

    // 0x1412059a2: add rax, r14
    rax = t274;

    // 0x1412059b2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8767;

    // 0x1412059b6: mov rax, rsi
    rax = v10244;

    // 0x1412059bf: mov rdi, r11
    rdi = v9937;

    // 0x1412059c8: mov r15, rsi
    r15 = v10244;

    // 0x1412059cb: mov rdx, rsi
    rdx = v10244;

    // 0x1412059d1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8687;

    // 0x1412059d8: sub rax, rcx
    rax = t275;

    // 0x1412059df: imul rax, r13
    rax = v10287;

    // 0x1412059e3: sub r15, rcx
    r15 = t275;

    // 0x1412059e6: sub r15, rax
    r15 = t276;

    // 0x1412059e9: mov r11, qword ptr [rbp - 0x18]
    r11 = v9966;

    // 0x1412059ed: imul r15, r11
    r15 = v10318;

    // 0x1412059f1: add r15, rax
    r15 = t277;

    // 0x1412059f4: add rcx, r15
    rcx = t278;

    // 0x1412059f7: neg r15
    r15 = t279;

    // 0x1412059fe: imul r15, r8
    r15 = t280;

    // 0x141205a02: add r15, rcx
    r15 = t281;

    // 0x141205a12: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8700;

    // 0x141205a16: sub rax, rsi
    rax = t282;

    // 0x141205a23: add rcx, rax
    rcx = t283;

    // 0x141205a26: imul rcx, r13
    rcx = v10400;

    // 0x141205a2a: mov rax, qword ptr [rbp - 0x28]
    rax = v8728;

    // 0x141205a2e: sub rax, rsi
    rax = t284;

    // 0x141205a31: sub rax, rcx
    rax = t285;

    // 0x141205a34: imul rax, r11
    rax = v10422;

    // 0x141205a38: add rax, rcx
    rax = t286;

    // 0x141205a3b: add rsi, rax
    rsi = t287;

    // 0x141205a3e: neg rax
    rax = t288;

    // 0x141205a41: imul rax, r8
    rax = t289;

    // 0x141205a45: add rax, rsi
    rax = t290;

    // 0x141205a4e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8741;

    // 0x141205a52: or eax, ecx
    rax = t291;

    // 0x141205a54: lea r13d, [rdx + rcx]
    r13 = t292;

    // 0x141205a58: mov r8, rcx
    r8 = v10483;

    // 0x141205a5b: mov r12d, r13d
    r12 = t292;

    // 0x141205a6b: mov rcx, rdx
    rcx = v10276;

    // 0x141205a71: mov esi, r13d
    rsi = t292;

    // 0x141205a74: and esi, r9d
    rsi = t293;

    // 0x141205a7a: mov rax, r8
    rax = v10496;

    // 0x141205a7d: mov rbx, r8
    rbx = v10496;

    // 0x141205a80: shr rax, 0x19
    rax = t294;

    // 0x141205a84: mov r14, rcx
    r14 = v10521;

    // 0x141205a91: lea r8d, [r14 + rax]
    r8 = t295;

    // 0x141205a95: or r14d, eax
    r14 = t296;

    // 0x141205a9c: seta dil
    rdi = t297;

    // 0x141205aa6: seta r11b
    r11 = t298;

    // 0x141205aaa: add r8d, edi
    r8 = t299;

    // 0x141205aad: mov edx, r8d
    rdx = t299;

    // 0x141205ab0: and edx, r9d
    rdx = t300;

    // 0x141205ab3: sub r8d, r14d
    r8 = t301;

    // 0x141205ab6: sub r8d, r11d
    r8 = t302;

    // 0x141205ab9: and r9d, r8d
    r9 = t303;

    // 0x141205abc: shl r8, 0x19
    r8 = t304;

    // 0x141205ac0: or r12, r8
    r12 = v10666;

    // 0x141205ac3: mov rsi, rbx
    rsi = v10549;

    // 0x141205ac6: shr rsi, 0x32
    rsi = t305;

    // 0x141205aca: mov rbx, rcx
    rbx = v10521;

    // 0x141205ad4: or r8d, esi
    r8 = t306;

    // 0x141205adc: seta cl
    rcx = t307;

    // 0x141205adf: add eax, edi
    rax = t308;

    // 0x141205ae9: sete r10b
    r10 = t309;

    // 0x141205aed: and r10d, edi
    r10 = t310;

    // 0x141205af0: or r10d, ecx
    r10 = t311;

    // 0x141205af8: seta al
    rax = t312;

    // 0x141205afb: add r14d, r11d
    r14 = t313;

    // 0x141205afe: neg r14d
    r14 = t314;

    // 0x141205b0a: sete cl
    rcx = t315;

    // 0x141205b0d: and ecx, r11d
    rcx = t316;

    // 0x141205b10: or ecx, eax
    rcx = t317;

    // 0x141205b12: add ecx, r8d
    rcx = t318;

    // 0x141205b15: add ebx, esi
    rbx = t319;

    // 0x141205b17: add ebx, r10d
    rbx = t320;

    // 0x141205b1a: sub ebx, ecx
    rbx = t321;

    // 0x141205b26: and r9, r12
    r9 = t322;

    // 0x141205b29: shl rbx, 0x32
    rbx = t323;

    // 0x141205b2d: sub r9, qword ptr [rbp - 0x80]
    r9 = t324;

    // 0x141205b31: add r9, rbx
    r9 = t325;

    // 0x141205b34: imul r9, qword ptr [rbp - 0x10]
    r9 = v10893;

    // 0x141205b3f: mov r11, qword ptr [rbp - 0x78]
    r11 = v8741;

    // 0x141205b43: mov eax, r11d
    rax = t326;

    // 0x141205b46: and eax, r14d
    rax = t327;

    // 0x141205b49: and r13d, r14d
    r13 = t328;

    // 0x141205b4c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10500;

    // 0x141205b53: mov r10, r11
    r10 = v10907;

    // 0x141205b56: shr r10, 0x18
    r10 = t329;

    // 0x141205b5a: mov esi, r10d
    rsi = t330;

    // 0x141205b5d: and esi, r14d
    rsi = t331;

    // 0x141205b60: mov r12, qword ptr [rbp - 0x70]
    r12 = v8767;

    // 0x141205b64: mov rcx, r12
    rcx = v10957;

    // 0x141205b6b: lea r8d, [rcx + r10]
    r8 = t332;

    // 0x141205b6f: or r10d, ecx
    r10 = t333;

    // 0x141205b7f: mov r13, rdi
    r13 = v10930;

    // 0x141205b82: seta al
    rax = t334;

    // 0x141205b85: add r8d, edx
    r8 = t332;

    // 0x141205b88: mov edi, r8d
    rdi = t332;

    // 0x141205b8b: and edi, r14d
    rdi = t335;

    // 0x141205b91: sub r8d, eax
    r8 = t336;

    // 0x141205b94: and r14d, r8d
    r14 = t337;

    // 0x141205b97: shl r8, 0x18
    r8 = t338;

    // 0x141205b9b: or r13, r8
    r13 = v11058;

    // 0x141205ba2: shr r11, 0x30
    r11 = t339;

    // 0x141205ba9: or ebx, r11d
    rbx = t340;

    // 0x141205bcd: seta cl
    rcx = t341;

    // 0x141205bd0: add r10d, eax
    r10 = t342;

    // 0x141205bd3: neg r10d
    r10 = t343;

    // 0x141205bdf: sete dl
    rdx = t344;

    // 0x141205be2: and edx, eax
    rdx = t345;

    // 0x141205be4: or edx, ecx
    rdx = t346;

    // 0x141205be6: add edx, ebx
    rdx = t347;

    // 0x141205be8: mov rax, r12
    rax = v11072;

    // 0x141205beb: add eax, r11d
    rax = t348;

    // 0x141205bee: add eax, esi
    rax = t348;

    // 0x141205bf0: sub eax, edx
    rax = t349;

    // 0x141205bf2: mov rcx, rax
    rcx = v11247;

    // 0x141205bff: and rdx, r13
    rdx = t350;

    // 0x141205c02: shl rcx, 0x30
    rcx = t351;

    // 0x141205c06: mov rax, qword ptr [rbp - 0x80]
    rax = v8715;

    // 0x141205c0a: sub rdx, rax
    rdx = t352;

    // 0x141205c0d: add rdx, rcx
    rdx = t353;

    // 0x141205c10: sub rdx, r9
    rdx = t354;

    // 0x141205c13: mov r12, qword ptr [rbp - 0x18]
    r12 = v9966;

    // 0x141205c17: imul rdx, r12
    rdx = v11291;

    // 0x141205c1b: add rdx, r9
    rdx = t355;

    // 0x141205c1e: add rax, rdx
    rax = t356;

    // 0x141205c21: neg rdx
    rdx = t357;

    // 0x141205c24: mov r13, qword ptr [rbp - 0x40]
    r13 = v10091;

    // 0x141205c28: imul rdx, r13
    rdx = t358;

    // 0x141205c2c: add rdx, rax
    rdx = t359;

    // 0x141205c3d: mov r9, qword ptr [rbp - 0x58]
    r9 = v7452;

    // 0x141205c45: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8797;

    // 0x141205c4c: mov rsi, r10
    rsi = v11353;

    // 0x141205c5d: mov rax, rsi
    rax = v11357;

    // 0x141205c64: add rax, r8
    rax = v11349;

    // 0x141205c79: add rdi, rsi
    rdi = v11377;

    // 0x141205c7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9118;

    // 0x141205c84: add rax, rdi
    rax = v11397;

    // 0x141205c87: sub rsi, rdi
    rsi = v11377;

    // 0x141205c8a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v9162;

    // 0x141205c91: mov rdi, r11
    rdi = v11417;

    // 0x141205c94: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9592;

    // 0x141205c9b: or rdi, r14
    rdi = t360;

    // 0x141205c9e: or rdi, qword ptr [rbp - 0x10]
    rdi = t361;

    // 0x141205ca6: add rcx, rsi
    rcx = v11409;

    // 0x141205cbb: add rdi, rsi
    rdi = v11409;

    // 0x141205cbe: add rax, rcx
    rax = v11449;

    // 0x141205cc1: sub rdi, rcx
    rdi = v11459;

    // 0x141205cc4: mov rcx, r13
    rcx = v11329;

    // 0x141205cc7: or rcx, r12
    rcx = t362;

    // 0x141205cce: add rdi, rax
    rdi = v11467;

    // 0x141205cd1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9549;

    // 0x141205cdf: mov rax, qword ptr [rbp - 0x60]
    rax = v7406;

    // 0x141205ce8: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8780;

    // 0x141205cef: mov r9, qword ptr [rbp - 0x68]
    r9 = v8754;

    // 0x141205cf3: sub r9, r8
    r9 = v11526;

    // 0x141205d00: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7827;

    // 0x141205d07: or rsi, qword ptr [rbp - 0xf0]
    rsi = v7747;

    // 0x141205d0e: mov r12, qword ptr [rbp - 0x88]
    r12 = v7402;

    // 0x141205d15: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10208;

    // 0x141205d22: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10462;

    // 0x141205d3b: setne dl
    rdx = t363;

    // 0x141205d3e: and dl, cl
    rdx = t363;

    // 0x141205d40: or dl, byte ptr [rbp - 2]
    rdx = t363;

    // 0x141205d43: and dl, al
    rdx = t363;

    // 0x141205d48: or eax, r13d
    rax = t259;

    // 0x141205d4b: imul rax, r9
    rax = t364;

    // 0x141205d4f: add rax, r8
    rax = v11647;

    // 0x141205d64: imul rax, rbx
    rax = v11670;

    // 0x141205d75: add rax, qword ptr [rbp - 0x48]
    rax = t365;

    // 0x141205d79: imul rcx, r14
    rcx = v11678;

    // 0x141205d7d: sub rax, rcx
    rax = t366;

    // 0x141205d8a: add rdx, rax
    rdx = t367;

    // 0x141205d97: imul rax, rbx
    rax = v11716;

    // 0x141205daf: imul rdx, r13
    rdx = t368;

    // 0x141205db3: add rcx, rdx
    rcx = t369;

    // 0x141205de4: add rax, rdx
    rax = v11783;

    // 0x141205de7: imul rax, rbx
    rax = v11785;

    // 0x141205dfb: imul rsi, r11
    rsi = t370;

    // 0x141205dff: sub rdx, rsi
    rdx = t371;

    // 0x141205e0c: add rdi, rdx
    rdi = t372;

    // 0x141205e0f: imul rdi, r14
    rdi = v11829;

    // 0x141205e13: sub rdx, rdi
    rdx = t373;

    // 0x141205e20: add r8, rdx
    r8 = t374;

    // 0x141205e23: imul r8, qword ptr [rbp - 0x10]
    r8 = v11851;

    // 0x141205e28: sub rdx, r8
    rdx = t375;

    // 0x141205e35: add r9, rdx
    r9 = t376;

    // 0x141205e38: imul r9, qword ptr [rbp - 0x18]
    r9 = v11873;

    // 0x141205e3d: sub rdx, r9
    rdx = t377;

    // 0x141205e4a: add r10, rdx
    r10 = t378;

    // 0x141205e4d: imul r10, r13
    r10 = t379;

    // 0x141205e51: add rcx, qword ptr [rbp - 0xe0]
    rcx = v7469;

    // 0x141205e5b: add rcx, rsi
    rcx = t380;

    // 0x141205e5e: add rcx, rdi
    rcx = t381;

    // 0x141205e61: add rcx, r8
    rcx = t382;

    // 0x141205e64: add rcx, r9
    rcx = t383;

    // 0x141205e67: add rcx, r10
    rcx = t384;

    // 0x141205e74: add rax, rcx
    rax = t385;

    // 0x141205e77: add rax, qword ptr [rbp - 0x20]
    rax = t386;

    // 0x141205e82: pop rbp
    rbp = v7375;

    // 0x1404782ed: mov rsp, r12
    rsp = v11554;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10371;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11580;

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
    r9 = v11335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11496;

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
    rdx = v11651;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12013;

    // 0x14014ff7b: mov rax, rcx
    rax = v12007;

    // 0x14014ff88: mov r10, rsi
    r10 = v12141;

    // 0x14014ff8b: imul r10, r8
    r10 = t387;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12149;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t388;

    // 0x14014ff96: mov rcx, r10
    rcx = v12149;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t389;

    // 0x14014ff9d: shr rbx, cl
    rbx = t390;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12063;

    // 0x14014ffa3: xor rbx, r10
    rbx = t391;

    // 0x14014ffa6: imul rbx, r8
    rbx = t392;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t393;

    // 0x14014ffad: shl rax, 0x30
    rax = t394;

    // 0x14014ffb1: or rax, r9
    rax = t395;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t396;

    // 0x14014ffc9: neg rcx
    rcx = t397;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t398;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t399;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t400;

    // 0x14014fff8: imul rdx, rbx
    rdx = t401;

    // 0x140150003: sub r9, rdx
    r9 = t402;

    // 0x140150006: mov rdx, rax
    rdx = v12205;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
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
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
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
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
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
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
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
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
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
    *(uint8_t*)0x7fff001fef2f = t438;
    *(uint8_t*)0x7fff001fef2e = t439;
    *(uint8_t*)0x7fff001fef2d = t440;
    *(uint8_t*)0x7fff001fef2c = t441;
    *(uint8_t*)0x7fff001fef2b = t442;
    *(uint8_t*)0x7fff001fef2a = t443;
    *(uint8_t*)0x7fff001fef29 = t444;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t445;
    *(uint8_t*)0x7fff001fef3e = t446;
    *(uint8_t*)0x7fff001fef3d = t447;
    *(uint8_t*)0x7fff001fef3c = t448;
    *(uint8_t*)0x7fff001fef3b = t449;
    *(uint8_t*)0x7fff001fef3a = t450;
    *(uint8_t*)0x7fff001fef39 = t451;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t452;
    *(uint8_t*)0x7fff001fef46 = t453;
    *(uint8_t*)0x7fff001fef45 = t454;
    *(uint8_t*)0x7fff001fef44 = t455;
    *(uint8_t*)0x7fff001fef43 = t456;
    *(uint8_t*)0x7fff001fef42 = t457;
    *(uint8_t*)0x7fff001fef41 = t458;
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
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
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
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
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
    *(uint8_t*)0x7fff001fefb7 = t480;
    *(uint8_t*)0x7fff001fefb6 = t481;
    *(uint8_t*)0x7fff001fefb5 = t482;
    *(uint8_t*)0x7fff001fefb4 = t483;
    *(uint8_t*)0x7fff001fefb3 = t484;
    *(uint8_t*)0x7fff001fefb2 = t485;
    *(uint8_t*)0x7fff001fefb1 = t486;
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

    // 0x1403bba7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14263d8b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14263d8c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14120502c: push rbp
    *(uint8_t*)0x7fff001fee37 = t459;
    *(uint8_t*)0x7fff001fee36 = t460;
    *(uint8_t*)0x7fff001fee35 = t461;
    *(uint8_t*)0x7fff001fee34 = t462;
    *(uint8_t*)0x7fff001fee33 = t463;
    *(uint8_t*)0x7fff001fee32 = t464;
    *(uint8_t*)0x7fff001fee31 = t465;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141205054: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6c71ffdb220c8d85;

    // 0x141205067: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6c71ffdb220c8d86;

    // 0x14120506d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x141205079: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2842;

    // 0x141205118: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2892;

    // 0x14120514b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2998;

    // 0x141205163: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141205175: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3137;

    // 0x1412051bb: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3217;

    // 0x1412051e8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4ba869e862ca25cf;

    // 0x1412051fb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4ba869e862ca25d0;

    // 0x141205201: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3297;

    // 0x141205215: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v2859;

    // 0x141205232: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3358;

    // 0x141205263: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3250;

    // 0x141205285: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3458;

    // 0x1412052cb: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x1412052f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3582;

    // 0x1412053cd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3822;

    // 0x141205449: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3961;

    // 0x14120548d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8afa4a4f3ead7b8b;

    // 0x1412054a1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4064;

    // 0x1412054a9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t487;
    *(uint8_t*)0x7fff001fed96 = t488;
    *(uint8_t*)0x7fff001fed95 = t489;
    *(uint8_t*)0x7fff001fed94 = t490;
    *(uint8_t*)0x7fff001fed93 = t491;
    *(uint8_t*)0x7fff001fed92 = t492;
    *(uint8_t*)0x7fff001fed91 = t493;
    *(uint64_t*)0x7fff001fed90 = v4077;

    // 0x1412054b4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v4090;

    // 0x1412054c3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t501;
    *(uint8_t*)0x7fff001fedb6 = t502;
    *(uint8_t*)0x7fff001fedb5 = t503;
    *(uint8_t*)0x7fff001fedb4 = t504;
    *(uint8_t*)0x7fff001fedb3 = t505;
    *(uint8_t*)0x7fff001fedb2 = t506;
    *(uint8_t*)0x7fff001fedb1 = t507;
    *(uint64_t*)0x7fff001fedb0 = v4105;

    // 0x1412054ce: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t508;
    *(uint8_t*)0x7fff001fee0e = t509;
    *(uint8_t*)0x7fff001fee0d = t510;
    *(uint8_t*)0x7fff001fee0c = t511;
    *(uint8_t*)0x7fff001fee0b = t512;
    *(uint8_t*)0x7fff001fee0a = t513;
    *(uint8_t*)0x7fff001fee09 = t514;
    *(uint64_t*)0x7fff001fee08 = v4118;

    // 0x1412054d9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t515;
    *(uint8_t*)0x7fff001fedbe = t516;
    *(uint8_t*)0x7fff001fedbd = t517;
    *(uint8_t*)0x7fff001fedbc = t518;
    *(uint8_t*)0x7fff001fedbb = t519;
    *(uint8_t*)0x7fff001fedba = t520;
    *(uint8_t*)0x7fff001fedb9 = t521;
    *(uint64_t*)0x7fff001fedb8 = v4131;

    // 0x1412054e4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t522;
    *(uint8_t*)0x7fff001fedce = t523;
    *(uint8_t*)0x7fff001fedcd = t524;
    *(uint8_t*)0x7fff001fedcc = t525;
    *(uint8_t*)0x7fff001fedcb = t526;
    *(uint8_t*)0x7fff001fedca = t527;
    *(uint8_t*)0x7fff001fedc9 = t528;
    *(uint64_t*)0x7fff001fedc8 = v4144;

    // 0x1412054ec: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4157;

    // 0x1412054f4: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4170;

    // 0x141205506: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4187;

    // 0x141205525: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc7b7bbfb0a1083b4;

    // 0x141205558: mov qword ptr [r10 + rcx], r14
    *(uint8_t*)0x7fff001feda7 = 0x9f;
    *(uint8_t*)0x7fff001feda6 = 0x74;
    *(uint8_t*)0x7fff001feda5 = 0x30;
    *(uint8_t*)0x7fff001feda4 = 0x71;
    *(uint8_t*)0x7fff001feda3 = 0xb7;
    *(uint8_t*)0x7fff001feda2 = 0x9a;
    *(uint8_t*)0x7fff001feda1 = 0x89;
    *(uint64_t*)0x7fff001feda0 = v3661;

    // 0x141205620: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4508;

    // 0x141205645: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4551;

    // 0x141205701: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4778;

    // 0x14120576c: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4898;

    // 0x14120578d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4938;

    // 0x1412057b1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4981;

    // 0x1412058f1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5355;

    // 0x14120593e: cmp r8, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x14120597e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t530;
    *(uint8_t*)0x7fff001fedee = t531;
    *(uint8_t*)0x7fff001feded = t532;
    *(uint8_t*)0x7fff001fedec = t533;
    *(uint8_t*)0x7fff001fedeb = t534;
    *(uint8_t*)0x7fff001fedea = t535;
    *(uint8_t*)0x7fff001fede9 = t536;
    *(uint64_t*)0x7fff001fede8 = v5528;

    // 0x1412059a5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5594;

    // 0x1412059db: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5077;

    // 0x1412059fa: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5477;

    // 0x141205a48: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t537;
    *(uint8_t*)0x7fff001fee0e = t538;
    *(uint8_t*)0x7fff001fee0d = t539;
    *(uint8_t*)0x7fff001fee0c = t540;
    *(uint8_t*)0x7fff001fee0b = t541;
    *(uint8_t*)0x7fff001fee0a = t542;
    *(uint8_t*)0x7fff001fee09 = t543;
    *(uint64_t*)0x7fff001fee08 = v5848;

    // 0x141205a52: or eax, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x141205a54: lea r13d, [rdx + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x141205a61: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5886;

    // 0x141205a74: and esi, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x141205a91: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t546;

    // 0x141205a95: or r14d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141205a9a: cmp edx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x141205aa3: cmp r12d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x141205aaa: add r8d, edi
    *(bytes<0>*)<sym> = t548;

    // 0x141205ab0: and edx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x141205ab3: sub r8d, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x141205ab6: sub r8d, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x141205ab9: and r9d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x141205ad4: or r8d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x141205ad9: cmp r10d, edx
    *(bytes<0>*)<sym> = t554;

    // 0x141205adf: add eax, edi
    *(bytes<0>*)<sym> = t555;

    // 0x141205ae4: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t556;

    // 0x141205aed: and r10d, edi
    *(bytes<0>*)<sym> = t557;

    // 0x141205af0: or r10d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x141205af5: cmp r9d, edx
    *(bytes<0>*)<sym> = t559;

    // 0x141205afb: add r14d, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x141205afe: neg r14d
    *(bytes<0>*)<sym> = t561;

    // 0x141205b03: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t562;

    // 0x141205b0d: and ecx, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x141205b10: or ecx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x141205b12: add ecx, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x141205b15: add ebx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x141205b17: add ebx, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x141205b1a: sub ebx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x141205b43: mov eax, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x141205b46: and eax, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x141205b49: and r13d, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x141205b5a: mov esi, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x141205b5d: and esi, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x141205b6b: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t571;

    // 0x141205b6f: or r10d, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x141205b74: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205b7c: cmp edi, r13d
    *(bytes<0>*)<sym> = t573;

    // 0x141205b8b: and edi, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x141205b91: sub r8d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x141205b94: and r14d, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x141205ba9: or ebx, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x141205baf: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205bb9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205bca: cmp r14d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x141205bd0: add r10d, eax
    *(bytes<0>*)<sym> = t579;

    // 0x141205bd3: neg r10d
    *(bytes<0>*)<sym> = t580;

    // 0x141205bd8: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t581;

    // 0x141205be2: and edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x141205be4: or edx, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x141205be6: add edx, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141205beb: add eax, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x141205bf0: sub eax, edx
    *(bytes<0>*)<sym> = t585;

    // 0x141205d19: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v6942;

    // 0x141205d1d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v5757;

    // 0x141205d26: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v6966;

    // 0x141205d2b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t600;
    *(uint8_t*)0x7fff001fef2e = t601;
    *(uint8_t*)0x7fff001fef2d = t602;
    *(uint8_t*)0x7fff001fef2c = t603;
    *(uint8_t*)0x7fff001fef2b = t604;
    *(uint8_t*)0x7fff001fef2a = t605;
    *(uint8_t*)0x7fff001fef29 = t606;
    *(uint64_t*)0x7fff001fef28 = v6721;

    // 0x141205d33: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6882;

    // 0x141205d52: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t607;
    *(uint8_t*)0x7fff001fefb6 = t608;
    *(uint8_t*)0x7fff001fefb5 = t609;
    *(uint8_t*)0x7fff001fefb4 = t610;
    *(uint8_t*)0x7fff001fefb3 = t611;
    *(uint8_t*)0x7fff001fefb2 = t612;
    *(uint8_t*)0x7fff001fefb1 = t613;
    *(uint64_t*)0x7fff001fefb0 = v7037;

    // 0x141205db6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7138;

    // 0x14120502c: push rbp
    *(uint8_t*)0x7fff001fee37 = t614;
    *(uint8_t*)0x7fff001fee36 = t615;
    *(uint8_t*)0x7fff001fee35 = t616;
    *(uint8_t*)0x7fff001fee34 = t617;
    *(uint8_t*)0x7fff001fee33 = t618;
    *(uint8_t*)0x7fff001fee32 = t619;
    *(uint8_t*)0x7fff001fee31 = t620;
    *(uint64_t*)0x7fff001fee30 = v7375;

    // 0x141205054: cmp r14, rax
    *(bytes<0>*)<sym> = 0x55a0a10e64d31b87;

    // 0x141205057: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141205067: cmp r14, rax
    *(bytes<0>*)<sym> = 0x55a0a10e64d31b88;

    // 0x14120506d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7439;

    // 0x141205079: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7452;

    // 0x141205118: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7502;

    // 0x14120514b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7608;

    // 0x141205163: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v7402;

    // 0x141205175: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7747;

    // 0x1412051bb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7827;

    // 0x1412051e8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x34d70b1ba590b3d1;

    // 0x1412051eb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412051fb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x34d70b1ba590b3d2;

    // 0x141205201: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7907;

    // 0x141205215: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v7469;

    // 0x141205232: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7968;

    // 0x141205263: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7860;

    // 0x141205285: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8068;

    // 0x1412052cb: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xfd;
    *(uint8_t*)0x7fff001fedd6 = 0xbe;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0xf7;
    *(uint8_t*)0x7fff001fedd3 = 0x39;
    *(uint8_t*)0x7fff001fedd2 = 0x59;
    *(uint8_t*)0x7fff001fedd1 = 0x19;
    *(uint64_t*)0x7fff001fedd0 = v7406;

    // 0x1412052f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8192;

    // 0x1412053cd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8432;

    // 0x141205449: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8571;

    // 0x14120548d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8afa4a4f3ead7b8b;

    // 0x1412054a1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc6;
    *(uint8_t*)0x7fff001fee06 = 0x6e;
    *(uint8_t*)0x7fff001fee05 = 0x8f;
    *(uint8_t*)0x7fff001fee04 = 0x4;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0x17;
    *(uint8_t*)0x7fff001fee01 = 0xb1;
    *(uint64_t*)0x7fff001fee00 = v8674;

    // 0x1412054a9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t621;
    *(uint8_t*)0x7fff001fed96 = t622;
    *(uint8_t*)0x7fff001fed95 = t623;
    *(uint8_t*)0x7fff001fed94 = t624;
    *(uint8_t*)0x7fff001fed93 = t625;
    *(uint8_t*)0x7fff001fed92 = t626;
    *(uint8_t*)0x7fff001fed91 = t627;
    *(uint64_t*)0x7fff001fed90 = v8687;

    // 0x1412054b4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t628;
    *(uint8_t*)0x7fff001fedfe = t629;
    *(uint8_t*)0x7fff001fedfd = t630;
    *(uint8_t*)0x7fff001fedfc = t631;
    *(uint8_t*)0x7fff001fedfb = t632;
    *(uint8_t*)0x7fff001fedfa = t633;
    *(uint8_t*)0x7fff001fedf9 = t634;
    *(uint64_t*)0x7fff001fedf8 = v8700;

    // 0x1412054c3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t635;
    *(uint8_t*)0x7fff001fedb6 = t636;
    *(uint8_t*)0x7fff001fedb5 = t637;
    *(uint8_t*)0x7fff001fedb4 = t638;
    *(uint8_t*)0x7fff001fedb3 = t639;
    *(uint8_t*)0x7fff001fedb2 = t640;
    *(uint8_t*)0x7fff001fedb1 = t641;
    *(uint64_t*)0x7fff001fedb0 = v8715;

    // 0x1412054ce: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t642;
    *(uint8_t*)0x7fff001fee0e = t643;
    *(uint8_t*)0x7fff001fee0d = t644;
    *(uint8_t*)0x7fff001fee0c = t645;
    *(uint8_t*)0x7fff001fee0b = t646;
    *(uint8_t*)0x7fff001fee0a = t647;
    *(uint8_t*)0x7fff001fee09 = t648;
    *(uint64_t*)0x7fff001fee08 = v8728;

    // 0x1412054d9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t649;
    *(uint8_t*)0x7fff001fedbe = t650;
    *(uint8_t*)0x7fff001fedbd = t651;
    *(uint8_t*)0x7fff001fedbc = t652;
    *(uint8_t*)0x7fff001fedbb = t653;
    *(uint8_t*)0x7fff001fedba = t654;
    *(uint8_t*)0x7fff001fedb9 = t655;
    *(uint64_t*)0x7fff001fedb8 = v8741;

    // 0x1412054e4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t656;
    *(uint8_t*)0x7fff001fedce = t657;
    *(uint8_t*)0x7fff001fedcd = t658;
    *(uint8_t*)0x7fff001fedcc = t659;
    *(uint8_t*)0x7fff001fedcb = t660;
    *(uint8_t*)0x7fff001fedca = t661;
    *(uint8_t*)0x7fff001fedc9 = t662;
    *(uint64_t*)0x7fff001fedc8 = v8754;

    // 0x1412054ec: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8767;

    // 0x1412054f4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8780;

    // 0x141205506: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8797;

    // 0x141205525: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb0e65d2e4cd711b6;

    // 0x141205558: mov qword ptr [r10 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8271;

    // 0x141205620: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9118;

    // 0x141205640: and ecx, edx
    *(bytes<0>*)<sym> = t663;

    // 0x141205645: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t664;
    *(uint8_t*)0x7fff001fed6e = t665;
    *(uint8_t*)0x7fff001fed6d = t666;
    *(uint8_t*)0x7fff001fed6c = t667;
    *(uint8_t*)0x7fff001fed6b = t668;
    *(uint8_t*)0x7fff001fed6a = t669;
    *(uint8_t*)0x7fff001fed69 = t670;
    *(uint64_t*)0x7fff001fed68 = v9162;

    // 0x141205701: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x38;
    *(uint8_t*)0x7fff001fed7e = 0x14;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0xb5;
    *(uint8_t*)0x7fff001fed7b = 0x98;
    *(uint8_t*)0x7fff001fed7a = 0x3d;
    *(uint8_t*)0x7fff001fed79 = 0xc4;
    *(uint64_t*)0x7fff001fed78 = v9389;

    // 0x14120576c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0xf1;
    *(uint8_t*)0x7fff001fed75 = 0x76;
    *(uint8_t*)0x7fff001fed74 = 0x11;
    *(uint8_t*)0x7fff001fed73 = 0x12;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v9509;

    // 0x14120578d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x3c;
    *(uint8_t*)0x7fff001fed86 = 0xe1;
    *(uint8_t*)0x7fff001fed85 = 0xfe;
    *(uint8_t*)0x7fff001fed84 = 0xaa;
    *(uint8_t*)0x7fff001fed83 = 0xd1;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0x99;
    *(uint64_t*)0x7fff001fed80 = v9549;

    // 0x1412057b1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9592;

    // 0x1412058f1: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9966;

    // 0x14120593e: cmp r8, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x14120594a: movzx ecx, bl
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x14120594d: and esi, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x14120597e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t675;
    *(uint8_t*)0x7fff001fedee = t676;
    *(uint8_t*)0x7fff001feded = t677;
    *(uint8_t*)0x7fff001fedec = t678;
    *(uint8_t*)0x7fff001fedeb = t679;
    *(uint8_t*)0x7fff001fedea = t680;
    *(uint8_t*)0x7fff001fede9 = t681;
    *(uint64_t*)0x7fff001fede8 = v10142;

    // 0x1412059a5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t682;
    *(uint8_t*)0x7fff001fee16 = t683;
    *(uint8_t*)0x7fff001fee15 = t684;
    *(uint8_t*)0x7fff001fee14 = t685;
    *(uint8_t*)0x7fff001fee13 = t686;
    *(uint8_t*)0x7fff001fee12 = t687;
    *(uint8_t*)0x7fff001fee11 = t688;
    *(uint64_t*)0x7fff001fee10 = v10208;

    // 0x1412059db: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9688;

    // 0x1412059fa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v10091;

    // 0x141205a48: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t696;
    *(uint8_t*)0x7fff001fee0e = t697;
    *(uint8_t*)0x7fff001fee0d = t698;
    *(uint8_t*)0x7fff001fee0c = t699;
    *(uint8_t*)0x7fff001fee0b = t700;
    *(uint8_t*)0x7fff001fee0a = t701;
    *(uint8_t*)0x7fff001fee09 = t702;
    *(uint64_t*)0x7fff001fee08 = v10462;

    // 0x141205a52: or eax, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x141205a54: lea r13d, [rdx + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x141205a61: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10500;

    // 0x141205a74: and esi, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x141205a91: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t705;

    // 0x141205a95: or r14d, eax
    *(bytes<0>*)<sym> = t705;

    // 0x141205a9a: cmp edx, esi
    *(bytes<0>*)<sym> = t706;

    // 0x141205aa3: cmp r12d, esi
    *(bytes<0>*)<sym> = t706;

    // 0x141205aaa: add r8d, edi
    *(bytes<0>*)<sym> = t707;

    // 0x141205ab0: and edx, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x141205ab3: sub r8d, r14d
    *(bytes<0>*)<sym> = t709;

    // 0x141205ab6: sub r8d, r11d
    *(bytes<0>*)<sym> = t710;

    // 0x141205ab9: and r9d, r8d
    *(bytes<0>*)<sym> = t711;

    // 0x141205ad4: or r8d, esi
    *(bytes<0>*)<sym> = t712;

    // 0x141205ad9: cmp r10d, edx
    *(bytes<0>*)<sym> = t713;

    // 0x141205adf: add eax, edi
    *(bytes<0>*)<sym> = t714;

    // 0x141205ae4: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t715;

    // 0x141205aed: and r10d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x141205af0: or r10d, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x141205af5: cmp r9d, edx
    *(bytes<0>*)<sym> = t718;

    // 0x141205afb: add r14d, r11d
    *(bytes<0>*)<sym> = t719;

    // 0x141205afe: neg r14d
    *(bytes<0>*)<sym> = t720;

    // 0x141205b03: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t721;

    // 0x141205b0d: and ecx, r11d
    *(bytes<0>*)<sym> = t722;

    // 0x141205b10: or ecx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x141205b12: add ecx, r8d
    *(bytes<0>*)<sym> = t724;

    // 0x141205b15: add ebx, esi
    *(bytes<0>*)<sym> = t712;

    // 0x141205b17: add ebx, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x141205b1a: sub ebx, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x141205b43: mov eax, r11d
    *(bytes<0>*)<sym> = t727;

    // 0x141205b46: and eax, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x141205b49: and r13d, r14d
    *(bytes<0>*)<sym> = t729;

    // 0x141205b5a: mov esi, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x141205b5d: and esi, r14d
    *(bytes<0>*)<sym> = t731;

    // 0x141205b6b: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t730;

    // 0x141205b6f: or r10d, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x141205b74: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205b7c: cmp edi, r13d
    *(bytes<0>*)<sym> = t732;

    // 0x141205b8b: and edi, r14d
    *(bytes<0>*)<sym> = t733;

    // 0x141205b91: sub r8d, eax
    *(bytes<0>*)<sym> = t734;

    // 0x141205b94: and r14d, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x141205ba9: or ebx, r11d
    *(bytes<0>*)<sym> = t736;

    // 0x141205baf: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205bb9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205bca: cmp r14d, edi
    *(bytes<0>*)<sym> = t737;

    // 0x141205bd0: add r10d, eax
    *(bytes<0>*)<sym> = t738;

    // 0x141205bd3: neg r10d
    *(bytes<0>*)<sym> = t739;

    // 0x141205bd8: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t740;

    // 0x141205be2: and edx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x141205be4: or edx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x141205be6: add edx, ebx
    *(bytes<0>*)<sym> = t743;

    // 0x141205beb: add eax, r11d
    *(bytes<0>*)<sym> = t736;

    // 0x141205bf0: sub eax, edx
    *(bytes<0>*)<sym> = t744;

    // 0x141205d19: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t745;
    *(uint8_t*)0x7fff001fee46 = t746;
    *(uint8_t*)0x7fff001fee45 = t747;
    *(uint8_t*)0x7fff001fee44 = t748;
    *(uint8_t*)0x7fff001fee43 = t749;
    *(uint8_t*)0x7fff001fee42 = t750;
    *(uint8_t*)0x7fff001fee41 = t751;
    *(uint64_t*)0x7fff001fee40 = v11556;

    // 0x141205d1d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t752;
    *(uint8_t*)0x7fff001fee4e = t753;
    *(uint8_t*)0x7fff001fee4d = t754;
    *(uint8_t*)0x7fff001fee4c = t755;
    *(uint8_t*)0x7fff001fee4b = t756;
    *(uint8_t*)0x7fff001fee4a = t757;
    *(uint8_t*)0x7fff001fee49 = t758;
    *(uint64_t*)0x7fff001fee48 = v10371;

    // 0x141205d26: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t759;
    *(uint8_t*)0x7fff001fee76 = t760;
    *(uint8_t*)0x7fff001fee75 = t761;
    *(uint8_t*)0x7fff001fee74 = t762;
    *(uint8_t*)0x7fff001fee73 = t763;
    *(uint8_t*)0x7fff001fee72 = t764;
    *(uint8_t*)0x7fff001fee71 = t765;
    *(uint64_t*)0x7fff001fee70 = v11580;

    // 0x141205d2b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t766;
    *(uint8_t*)0x7fff001fef2e = t767;
    *(uint8_t*)0x7fff001fef2d = t768;
    *(uint8_t*)0x7fff001fef2c = t769;
    *(uint8_t*)0x7fff001fef2b = t770;
    *(uint8_t*)0x7fff001fef2a = t771;
    *(uint8_t*)0x7fff001fef29 = t772;
    *(uint64_t*)0x7fff001fef28 = v11335;

    // 0x141205d33: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11496;

    // 0x141205d52: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t773;
    *(uint8_t*)0x7fff001fefb6 = t774;
    *(uint8_t*)0x7fff001fefb5 = t775;
    *(uint8_t*)0x7fff001fefb4 = t776;
    *(uint8_t*)0x7fff001fefb3 = t777;
    *(uint8_t*)0x7fff001fefb2 = t778;
    *(uint8_t*)0x7fff001fefb1 = t779;
    *(uint64_t*)0x7fff001fefb0 = v11651;

    // 0x141205db6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t780;
    *(uint8_t*)0x7fff001fefde = t781;
    *(uint8_t*)0x7fff001fefdd = t782;
    *(uint8_t*)0x7fff001fefdc = t783;
    *(uint8_t*)0x7fff001fefdb = t784;
    *(uint8_t*)0x7fff001fefda = t785;
    *(uint8_t*)0x7fff001fefd9 = t786;
    *(uint64_t*)0x7fff001fefd8 = v11752;

    // 0x1404782f0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1404782f5;

    // 0x1404782fd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x140478301;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t787;
    *(uint8_t*)0x7fff001feff6 = t788;
    *(uint8_t*)0x7fff001feff5 = t789;
    *(uint8_t*)0x7fff001feff4 = t790;
    *(uint8_t*)0x7fff001feff3 = t791;
    *(uint8_t*)0x7fff001feff2 = t792;
    *(uint8_t*)0x7fff001feff1 = t793;
    *(uint64_t*)0x7fff001feff0 = v12019;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t794;
    *(uint8_t*)0x7fff001fefee = t795;
    *(uint8_t*)0x7fff001fefed = t796;
    *(uint8_t*)0x7fff001fefec = t797;
    *(uint8_t*)0x7fff001fefeb = t798;
    *(uint8_t*)0x7fff001fefea = t799;
    *(uint8_t*)0x7fff001fefe9 = t800;
    *(uint64_t*)0x7fff001fefe8 = v12027;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t801;
    *(uint8_t*)0x7fff001fefe6 = t802;
    *(uint8_t*)0x7fff001fefe5 = t803;
    *(uint8_t*)0x7fff001fefe4 = t804;
    *(uint8_t*)0x7fff001fefe3 = t805;
    *(uint8_t*)0x7fff001fefe2 = t806;
    *(uint8_t*)0x7fff001fefe1 = t807;
    *(uint64_t*)0x7fff001fefe0 = v12059;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t808;
    *(uint8_t*)0x7fff001fefde = t809;
    *(uint8_t*)0x7fff001fefdd = t810;
    *(uint8_t*)0x7fff001fefdc = t811;
    *(uint8_t*)0x7fff001fefdb = t812;
    *(uint8_t*)0x7fff001fefda = t813;
    *(uint8_t*)0x7fff001fefd9 = t814;
    *(uint64_t*)0x7fff001fefd8 = v12057;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;
```
