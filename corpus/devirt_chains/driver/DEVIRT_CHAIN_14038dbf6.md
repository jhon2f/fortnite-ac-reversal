# Devirtualized pseudocode — chain driver_14038dbf6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038dbf6` |
| seed | `0xfc4125ae9a77f198` |
| insns_emulated | `3519` |
| expected_insns | `974` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x311b55ff8f23ade` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 957 |
| raw mem_writes | 6026 |
| stmts after lifting | 2165 |
| constant-only writes before fold | 1147 |
| constant-only writes after fold  | 1147 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 569 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x8c5e8ef8ad1ab37a
   rcx = 0xf9195774f014fdc7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x311b55ff8f23ae0
```

## CSE common sub-expressions

```
    t1 = (v4594 ^ v4592)
    t2 = (v4598 * v4592)
    t3 = (v4609 >> 0x3c)
    t4 = (v4618 >> 0x20)
    t5 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
    t6 = (v4636 ^ v4634)
    t7 = (v4638 * v4634)
    t8 = (v4649 >> 0x3c)
    t9 = (v4658 >> 0x20)
   t10 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t11 = (v4627 ^ v4605)
   t12 = (v4674 * v4592)
   t13 = (v4667 ^ v4645)
   t14 = (v4685 * v4634)
   t15 = (v4698 ^ v4696)
   t16 = (v4700 * v4696)
   t17 = (v4711 >> 0x3c)
   t18 = (v4720 >> 0x20)
   t19 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t20 = (v4729 ^ v4707)
   t21 = (v4736 * v4696)
   t22 = (v4743 ^ v4681)
   t23 = (v4756 ^ v4754)
   t24 = (v4758 * v4754)
   t25 = (v4769 >> 0x3c)
   t26 = (v4778 >> 0x20)
   t27 = (v4780 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
   t28 = (v4794 ^ v4747)
   t29 = (v4787 ^ v4765)
   t30 = (v4803 * v4754)
   t31 = (v4810 ^ v4681)
   t32 = (v4821 ^ v4814)
   t33 = (v4692 ^ v4681)
   t34 = (v4848 + v4830)
   t35 = (v4823 | v4796)
   t36 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t37 = (v4876 ^ v4874)
   t38 = (v4878 * v4874)
   t39 = (v4889 >> 0x3c)
   t40 = (v4898 >> 0x20)
   t41 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t42 = (v4907 ^ v4885)
   t43 = (v4914 * v4874)
   t44 = (v4921 ^ v4681)
   t45 = concat(0x0, ((v4947 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5103)
   t47 = (v4850 * v5104)
   t48 = (v5133 - v5140)
   t49 = (v5152 + v5144)
   t50 = (v5162 + v5140)
   t51 = (v5225 ^ v5223)
   t52 = (v5227 * v5223)
   t53 = (v5238 >> 0x3c)
   t54 = (v5247 >> 0x20)
   t55 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
   t56 = (v5256 ^ v5234)
   t57 = (v5287 * v5223)
   t58 = (v5300 ^ v5298)
   t59 = (v5302 * v5298)
   t60 = (v5313 >> 0x3c)
   t61 = (v5322 >> 0x20)
   t62 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t63 = (v5331 ^ v5309)
   t64 = (v5338 * v5298)
   t65 = (v5294 ^ v5345)
   t66 = (v5358 ^ v5356)
   t67 = (v5360 * v5356)
   t68 = (v5371 >> 0x3c)
   t69 = (v5380 >> 0x20)
   t70 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
   t71 = (v5396 ^ v5349)
   t72 = (v5389 ^ v5367)
   t73 = (v5405 * v5356)
   t74 = (v5412 ^ v5345)
   t75 = (v5423 ^ v5416)
   t76 = (v5425 | v5398)
   t77 = (v5441 ^ v5439)
   t78 = (v5454 * v5439)
   t79 = (v5465 >> 0x3c)
   t80 = (v5474 >> 0x20)
   t81 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
   t82 = (v5483 ^ v5461)
   t83 = (v5490 * v5439)
   t84 = (v5497 ^ v5345)
   t85 = (v5508 ^ v5501)
   t86 = (v5539 - v5166)
   t87 = (v5575 - v5166)
   t88 = (v5585 + v5595)
   t89 = (v5510 | v5432)
   t90 = concat(0x0, ((v5614 == 1) ? 0x1 : 0x0))
   t91 = (v5642 ^ v5640)
   t92 = (v5644 * v5640)
   t93 = (v5655 >> 0x3c)
   t94 = (v5664 >> 0x20)
   t95 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
   t96 = (v5673 ^ v5651)
   t97 = (v5680 * v5640)
   t98 = (v5687 ^ v5345)
   t99 = (v5691 - v5166)
  t100 = (v5733 + v5725)
  t101 = (v4596 ^ v5776)
  t102 = (v5780 * v5776)
  t103 = (v5791 >> 0x3c)
  t104 = (v5800 >> 0x20)
  t105 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t106 = (v5816 - v5768)
  t107 = (v5809 ^ v5787)
  t108 = (v5826 * v5776)
  t109 = (v5839 ^ v5837)
  t110 = (v5841 * v5837)
  t111 = (v5852 >> 0x3c)
  t112 = (v5861 >> 0x20)
  t113 = (v5863 >> (zext<64>(extract<7:0>(v5854)) & 0x3f))
  t114 = (v5870 ^ v5848)
  t115 = (v5877 * v5837)
  t116 = (v5833 ^ v5884)
  t117 = (v5897 ^ v5895)
  t118 = (v5899 * v5895)
  t119 = (v5910 >> 0x3c)
  t120 = (v5919 >> 0x20)
  t121 = (v5921 >> (zext<64>(extract<7:0>(v5912)) & 0x3f))
  t122 = (v5935 ^ v5888)
  t123 = (v5928 ^ v5906)
  t124 = (v5944 * v5895)
  t125 = (v5951 ^ v5884)
  t126 = (v5962 ^ v5955)
  t127 = (v5964 | v5937)
  t128 = concat(extract<63:8>(v5906), ((v6006 == 1) ? 0x1 : 0x0))
  t129 = (v6057 ^ v6044)
  t130 = (v6059 * v6044)
  t131 = (v6070 >> 0x3c)
  t132 = (v6079 >> 0x20)
  t133 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
  t134 = concat(extract<63:8>(v5906), 0x0)
  t135 = (v6088 ^ v6066)
  t136 = (v6119 * v6044)
  t137 = (v6126 ^ v5884)
  t138 = concat(0x0, ((v6145 == 1) ? 0x1 : 0x0))
  t139 = (v5778 ^ v6162)
  t140 = (v6164 * v6162)
  t141 = (v6175 >> 0x3c)
  t142 = (v6184 >> 0x20)
  t143 = (v6186 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
  t144 = (v6193 ^ v6171)
  t145 = (v6200 * v6162)
  t146 = (v6207 ^ v5884)
  t147 = (v6211 - v5166)
  t148 = (v6258 + v6250)
  t149 = (v5166 + v4999)
  t150 = (v6300 + v6292)
  t151 = (v6341 & v6337)
  t152 = (v6343 + v6343)
  t153 = (v6339 + v6337)
  t154 = (v6358 - v6350)
  t155 = (v6360 & v6370)
  t156 = (v6362 & v6370)
  t157 = (v6386 >> 0x25)
  t158 = (v6395 >> 0x24)
  t159 = zext<?>(v6404)
  t160 = concat(0x0, (((~(v6421) & ~(v6425)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6429)
  t162 = zext<?>(v6445)
  t163 = zext<?>(v6454)
  t164 = zext<?>(v6463)
  t165 = (v6464 << 0x25)
  t166 = (v6379 - v6479)
  t167 = (v6481 + v6472)
  t168 = (v6479 + v6497)
  t169 = (v6520 - v6501)
  t170 = (v6522 + v6513)
  t171 = (v6559 - v6501)
  t172 = -(v6587)
  t173 = (v6625 + v6617)
  t174 = zext<?>(v6719)
  t175 = zext<?>(v6722)
  t176 = (v6723 + v6723)
  t177 = (v6738 + v6339)
  t178 = (v6740 - v6730)
  t179 = (v6748 & v6758)
  t180 = (v6767 >> 0x21)
  t181 = (v6717 >> 0x20)
  t182 = zext<?>(v6783)
  t183 = (v6793 >> 0x2)
  t184 = zext<?>(v6810)
  t185 = (v6750 & v6758)
  t186 = zext<?>(v6834)
  t187 = zext<?>(v6843)
  t188 = (v6844 << 0x21)
  t189 = (v6852 | v6819)
  t190 = (v6879 - v6859)
  t191 = (v6930 + v6859)
  t192 = (v6955 - v6868)
  t193 = (v6965 + v6957)
  t194 = (v6977 + v6985)
  t195 = (v7109 - v7102)
  t196 = (v7119 + v7102)
  t197 = (v7219 - v6859)
  t198 = (v7229 + v6859)
  t199 = (v7265 - v7267)
  t200 = (v7267 + v7279)
  t201 = (v7291 - v7283)
  t202 = (v7317 - v7301)
  t203 = -(v7309)
  t204 = (v7424 + v4830)
  t205 = (v7426 * v7434)
  t206 = (v7440 - v7436)
  t207 = (v7442 + v7450)
  t208 = (v7436 + v4999)
  t209 = (v7470 + v7462)
  t210 = (v7505 * v7434)
  t211 = (v7513 * v7507)
  t212 = (v7519 + v7515)
  t213 = (v7515 - v7529)
  t214 = (v7541 + v7533)
  t215 = (v7579 + v7569)
  t216 = (v7601 + v7593)
  t217 = (v7623 + v7615)
  t218 = (v7509 + v2792)
  t219 = (v7637 + v7529)
  t220 = (v7693 + v7685)
  t221 = (v7695 + v6316)
  t222 = (v7865 * v7863)
  t223 = (v7871 >> 0x20)
  t224 = (v7880 >> 0x3c)
  t225 = (v7873 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t226 = (v7889 ^ v7867)
  t227 = (v7896 * v7863)
  t228 = (v7903 ^ v7861)
  t229 = (v7914 * v7907)
  t230 = (v7920 ^ v7861)
  t231 = (v7922 ^ v7916)
  t232 = (v7936 * v7907)
  t233 = (v7942 ^ v7938)
  t234 = (v7951 * v7907)
  t235 = (v7957 - v7953)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v4830)
  t321 = extract<55:48>(v4830)
  t322 = extract<47:40>(v4830)
  t323 = extract<39:32>(v4830)
  t324 = extract<31:24>(v4830)
  t325 = extract<23:16>(v4830)
  t326 = extract<15:8>(v4830)
  t327 = (v4925 - v4932)
  t328 = extract<63:56>(v5012)
  t329 = extract<55:48>(v5012)
  t330 = extract<47:40>(v5012)
  t331 = extract<39:32>(v5012)
  t332 = extract<31:24>(v5012)
  t333 = extract<23:16>(v5012)
  t334 = extract<15:8>(v5012)
  t335 = extract<63:56>(v5025)
  t336 = extract<55:48>(v5025)
  t337 = extract<47:40>(v5025)
  t338 = extract<39:32>(v5025)
  t339 = extract<31:24>(v5025)
  t340 = extract<23:16>(v5025)
  t341 = extract<15:8>(v5025)
  t342 = extract<63:56>(v5038)
  t343 = extract<55:48>(v5038)
  t344 = extract<47:40>(v5038)
  t345 = extract<39:32>(v5038)
  t346 = extract<31:24>(v5038)
  t347 = extract<23:16>(v5038)
  t348 = extract<15:8>(v5038)
  t349 = extract<63:56>(v5053)
  t350 = extract<55:48>(v5053)
  t351 = extract<47:40>(v5053)
  t352 = extract<39:32>(v5053)
  t353 = extract<31:24>(v5053)
  t354 = extract<23:16>(v5053)
  t355 = extract<15:8>(v5053)
  t356 = extract<63:56>(v5066)
  t357 = extract<55:48>(v5066)
  t358 = extract<47:40>(v5066)
  t359 = extract<39:32>(v5066)
  t360 = extract<31:24>(v5066)
  t361 = extract<23:16>(v5066)
  t362 = extract<15:8>(v5066)
  t363 = extract<63:56>(v5079)
  t364 = extract<55:48>(v5079)
  t365 = extract<47:40>(v5079)
  t366 = extract<39:32>(v5079)
  t367 = extract<31:24>(v5079)
  t368 = extract<23:16>(v5079)
  t369 = extract<15:8>(v5079)
  t370 = (extract<31:0>(v4955) & extract<31:0>(v4872))
  t371 = extract<63:56>(v5104)
  t372 = extract<55:48>(v5104)
  t373 = extract<47:40>(v5104)
  t374 = extract<39:32>(v5104)
  t375 = extract<31:24>(v5103)
  t376 = extract<23:16>(v5103)
  t377 = extract<15:8>(v5103)
  t378 = extract<63:56>(v5051)
  t379 = extract<55:48>(v5051)
  t380 = extract<47:40>(v5051)
  t381 = extract<39:32>(v5051)
  t382 = extract<31:24>(v5051)
  t383 = extract<23:16>(v5051)
  t384 = extract<15:8>(v5051)
  t385 = extract<63:56>(v5778)
  t386 = extract<55:48>(v5778)
  t387 = extract<47:40>(v5778)
  t388 = extract<39:32>(v5778)
  t389 = extract<31:24>(v5778)
  t390 = extract<23:16>(v5778)
  t391 = extract<15:8>(v5778)
  t392 = (v6130 - v6137)
  t393 = extract<63:56>(v6316)
  t394 = extract<55:48>(v6316)
  t395 = extract<47:40>(v6316)
  t396 = extract<39:32>(v6316)
  t397 = extract<31:24>(v6316)
  t398 = extract<23:16>(v6316)
  t399 = extract<15:8>(v6316)
  t400 = (extract<31:0>(v6397) & 0x70f7874)
  t401 = (v6379 - v6372)
  t402 = (extract<31:0>(v6427) | v6404)
  t403 = (v6372 - v6337)
  t404 = (extract<31:0>(v6388) + zext<?>(v6439))
  t405 = (v6445 - v6429)
  t406 = (v6454 + 0x787bc3a)
  t407 = extract<63:56>(v6324)
  t408 = extract<55:48>(v6324)
  t409 = extract<47:40>(v6324)
  t410 = extract<39:32>(v6324)
  t411 = extract<31:24>(v6324)
  t412 = extract<23:16>(v6324)
  t413 = extract<15:8>(v6324)
  t414 = extract<63:56>(v6685)
  t415 = extract<55:48>(v6685)
  t416 = extract<47:40>(v6685)
  t417 = extract<39:32>(v6685)
  t418 = extract<31:24>(v6685)
  t419 = extract<23:16>(v6685)
  t420 = extract<15:8>(v6685)
  t421 = extract<31:0>(v6717)
  t422 = (v6719 & 0x5f416b6c)
  t423 = (extract<31:0>(v6776) & 0x755183fd)
  t424 = (extract<31:0>(v6795) - 0x57d05adb)
  t425 = (extract<31:0>(v6769) + zext<?>(v6804))
  t426 = (v6760 - v6819)
  t427 = (v6810 - (v6783 + zext<?>(v6828)))
  t428 = (v6834 + 0x7aa8c1fe)
  t429 = extract<63:56>(v6936)
  t430 = extract<55:48>(v6936)
  t431 = extract<47:40>(v6936)
  t432 = extract<39:32>(v6936)
  t433 = extract<31:24>(v6936)
  t434 = extract<23:16>(v6936)
  t435 = extract<15:8>(v6936)
  t436 = extract<63:56>(v6989)
  t437 = extract<55:48>(v6989)
  t438 = extract<47:40>(v6989)
  t439 = extract<39:32>(v6989)
  t440 = extract<31:24>(v6989)
  t441 = extract<23:16>(v6989)
  t442 = extract<15:8>(v6989)
  t443 = extract<63:56>(v7123)
  t444 = extract<55:48>(v7123)
  t445 = extract<47:40>(v7123)
  t446 = extract<39:32>(v7123)
  t447 = extract<31:24>(v7123)
  t448 = extract<23:16>(v7123)
  t449 = extract<15:8>(v7123)
  t450 = extract<63:56>(v7233)
  t451 = extract<55:48>(v7233)
  t452 = extract<47:40>(v7233)
  t453 = extract<39:32>(v7233)
  t454 = extract<31:24>(v7233)
  t455 = extract<23:16>(v7233)
  t456 = extract<15:8>(v7233)
  t457 = extract<63:56>(v7178)
  t458 = extract<55:48>(v7178)
  t459 = extract<47:40>(v7178)
  t460 = extract<39:32>(v7178)
  t461 = extract<31:24>(v7178)
  t462 = extract<23:16>(v7178)
  t463 = extract<15:8>(v7178)
  t464 = extract<63:56>(v7405)
  t465 = extract<55:48>(v7405)
  t466 = extract<47:40>(v7405)
  t467 = extract<39:32>(v7405)
  t468 = extract<31:24>(v7405)
  t469 = extract<23:16>(v7405)
  t470 = extract<15:8>(v7405)
  t471 = extract<63:56>(v7486)
  t472 = extract<55:48>(v7486)
  t473 = extract<47:40>(v7486)
  t474 = extract<39:32>(v7486)
  t475 = extract<31:24>(v7486)
  t476 = extract<23:16>(v7486)
  t477 = extract<15:8>(v7486)
  t478 = extract<63:56>(v7757)
  t479 = extract<55:48>(v7757)
  t480 = extract<47:40>(v7757)
  t481 = extract<39:32>(v7757)
  t482 = extract<31:24>(v7757)
  t483 = extract<23:16>(v7757)
  t484 = extract<15:8>(v7757)
  t485 = extract<63:56>(v7789)
  t486 = extract<55:48>(v7789)
  t487 = extract<47:40>(v7789)
  t488 = extract<39:32>(v7789)
  t489 = extract<31:24>(v7789)
  t490 = extract<23:16>(v7789)
  t491 = extract<15:8>(v7789)
  t492 = extract<63:56>(v7787)
  t493 = extract<55:48>(v7787)
  t494 = extract<47:40>(v7787)
  t495 = extract<39:32>(v7787)
  t496 = extract<31:24>(v7787)
  t497 = extract<23:16>(v7787)
  t498 = extract<15:8>(v7787)
  t499 = extract<7:0>(v7953)
  t500 = (0x2 * extract<7:0>(v7953))
  t501 = (0x3 * extract<7:0>(v7953))
  t502 = (0x4 * extract<7:0>(v7953))
  t503 = (0x5 * extract<7:0>(v7953))
  t504 = (0x6 * extract<7:0>(v7953))
  t505 = (0x7 * extract<7:0>(v7953))
  t506 = (0x8 * extract<7:0>(v7953))
  t507 = (0x9 * extract<7:0>(v7953))
  t508 = (0xa * extract<7:0>(v7953))
  t509 = (0xb * extract<7:0>(v7953))
  t510 = (0xc * extract<7:0>(v7953))
  t511 = (0xd * extract<7:0>(v7953))
  t512 = (0xe * extract<7:0>(v7953))
  t513 = (0xf * extract<7:0>(v7953))
  t514 = (0x10 * extract<7:0>(v7953))
  t515 = (0x11 * extract<7:0>(v7953))
  t516 = (0x12 * extract<7:0>(v7953))
  t517 = (0x13 * extract<7:0>(v7953))
  t518 = (0x14 * extract<7:0>(v7953))
  t519 = (0x15 * extract<7:0>(v7953))
  t520 = (0x16 * extract<7:0>(v7953))
  t521 = (0x17 * extract<7:0>(v7953))
  t522 = (0x18 * extract<7:0>(v7953))
  t523 = (0x19 * extract<7:0>(v7953))
  t524 = (0x1a * extract<7:0>(v7953))
  t525 = (0x1b * extract<7:0>(v7953))
  t526 = (0x1c * extract<7:0>(v7953))
  t527 = (0x1d * extract<7:0>(v7953))
  t528 = (0x1e * extract<7:0>(v7953))
  t529 = (0x1f * extract<7:0>(v7953))
  t530 = (0x20 * extract<7:0>(v7953))
  t531 = (0x21 * extract<7:0>(v7953))
  t532 = (0x22 * extract<7:0>(v7953))
  t533 = (0x23 * extract<7:0>(v7953))
  t534 = (0x24 * extract<7:0>(v7953))
  t535 = (0x25 * extract<7:0>(v7953))
  t536 = (0x26 * extract<7:0>(v7953))
  t537 = (0x27 * extract<7:0>(v7953))
  t538 = (0x28 * extract<7:0>(v7953))
  t539 = (0x29 * extract<7:0>(v7953))
  t540 = (0x2a * extract<7:0>(v7953))
  t541 = (0x2b * extract<7:0>(v7953))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401952c8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b2cb03: mov rbp, rsp
    rbp = v2770;

    // 0x140b2cb0d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140b2cb15: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140b2cb24: mov rdi, rax
    rdi = v2796;

    // 0x140b2cb27: mov r14, rax
    r14 = v2796;

    // 0x140b2cb34: mov rsi, rbx
    rsi = v2794;

    // 0x140b2cb37: xor rsi, rdx
    rsi = v2802;

    // 0x140b2cb3e: mov rcx, rsi
    rcx = v2813;

    // 0x140b2cb45: mov rax, rsi
    rax = v2813;

    // 0x140b2cb4f: sub rdi, rbx
    rdi = v2798;

    // 0x140b2cb52: mov r11, rdi
    r11 = v2842;

    // 0x140b2cb66: mov rsi, rbx
    rsi = v2794;

    // 0x140b2cb69: xor rsi, rdx
    rsi = v2863;

    // 0x140b2cb70: mov rcx, rsi
    rcx = v2874;

    // 0x140b2cb77: mov rdi, rsi
    rdi = v2874;

    // 0x140b2cb8b: mov r9, rdi
    r9 = v2910;

    // 0x140b2cba5: mov rsi, rbx
    rsi = v2794;

    // 0x140b2cba8: xor rsi, rax
    rsi = v2932;

    // 0x140b2cbaf: mov rcx, rsi
    rcx = v2943;

    // 0x140b2cbb6: mov rdi, rsi
    rdi = v2943;

    // 0x140b2cbdd: or rcx, rdx
    rcx = v2925;

    // 0x140b2cbed: mov rsi, rbx
    rsi = v2794;

    // 0x140b2cbf0: xor rsi, rdx
    rsi = v3026;

    // 0x140b2cbf7: mov rcx, rsi
    rcx = v3037;

    // 0x140b2cbfe: mov rdi, rsi
    rdi = v3037;

    // 0x140b2cc08: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140b2cc31: imul r11, rcx
    r11 = v2850;

    // 0x140b2cc39: mov r10, rcx
    r10 = v3100;

    // 0x140b2cc67: mov r15, rcx
    r15 = v3171;

    // 0x140b2cc96: mov rdi, rcx
    rdi = v3233;

    // 0x140b2ccad: mov rax, r14
    rax = v2800;

    // 0x140b2ccc4: imul rsi, r10
    rsi = v3277;

    // 0x140b2ccd3: mov r14, rcx
    r14 = v3294;

    // 0x140b2cce9: mov rsi, rdi
    rsi = v3235;

    // 0x140b2ccec: or rsi, r15
    rsi = v3349;

    // 0x140b2ccef: imul rdx, rsi
    rdx = v3314;

    // 0x140b2cd1a: sub r14, rbx
    r14 = v3296;

    // 0x140b2cd20: imul r14, rsi
    r14 = v3424;

    // 0x140b2cd28: imul rax, r10
    rax = v3400;

    // 0x140b2cd2f: imul rdx, rsi
    rdx = v3451;

    // 0x140b2cd5d: mov r15, rcx
    r15 = v3509;

    // 0x140b2cd74: mov rsi, rax
    rsi = v3530;

    // 0x140b2cd77: mov rdi, rax
    rdi = v3530;

    // 0x140b2cd7a: xor rsi, rdx
    rsi = v3532;

    // 0x140b2cd81: mov rcx, rsi
    rcx = v3545;

    // 0x140b2cd88: mov rax, rsi
    rax = v3545;

    // 0x140b2cd9f: mov r9, rdi
    r9 = v3536;

    // 0x140b2cda2: xor r9, r8
    r9 = v3581;

    // 0x140b2cda9: mov rcx, r9
    rcx = v3592;

    // 0x140b2cdb0: mov rsi, r9
    rsi = v3592;

    // 0x140b2cdd2: mov r8, rdi
    r8 = v3536;

    // 0x140b2cdd9: xor r8, rdx
    r8 = v3643;

    // 0x140b2cde0: mov rcx, r8
    rcx = v3665;

    // 0x140b2cde7: mov r9, r8
    r9 = v3665;

    // 0x140b2ce2d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140b2ce35: mov r8, rax
    r8 = v3776;

    // 0x140b2ce44: or r10, rcx
    r10 = v3696;

    // 0x140b2ce54: mov r10, rdi
    r10 = v3536;

    // 0x140b2ce57: xor r10, r9
    r10 = v3806;

    // 0x140b2ce5e: mov rcx, r10
    rcx = v3817;

    // 0x140b2ce65: mov r14, r10
    r14 = v3817;

    // 0x140b2ce6c: shr r14, cl
    r14 = v3832;

    // 0x140b2ce90: mov rsi, rcx
    rsi = v3878;

    // 0x140b2cec4: imul rax, rsi
    rax = v3949;

    // 0x140b2cec8: mov rsi, r11
    rsi = v3780;

    // 0x140b2ced1: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3941;

    // 0x140b2cef9: mov r11, qword ptr [rbp - 8]
    r11 = v3203;

    // 0x140b2cf01: add rsi, rax
    rsi = v3957;

    // 0x140b2cf0b: sub rcx, rax
    rcx = v4012;

    // 0x140b2cf52: mov r9, rbx
    r9 = v2794;

    // 0x140b2cf58: mov rcx, rbx
    rcx = v2794;

    // 0x140b2cf70: mov r9, rdx
    r9 = v4152;

    // 0x140b2cf7e: mov r13, r10
    r13 = v4165;

    // 0x140b2cf85: add r13, r14
    r13 = v4148;

    // 0x140b2cf88: mov rsi, r13
    rsi = v4178;

    // 0x140b2cf8b: add r13, r9
    r13 = v4158;

    // 0x140b2cf98: add r12, r12
    r12 = v4198;

    // 0x140b2cfa5: lea r9, [rax + r13]
    r9 = v4213;

    // 0x140b2cfb0: mov r15, r9
    r15 = v4217;

    // 0x140b2cfb3: sub r9, r12
    r9 = v4217;

    // 0x140b2cfba: mov r12, rbx
    r12 = v2794;

    // 0x140b2cfe8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3171;

    // 0x140b2cfec: mov rax, qword ptr [rbp - 0x10]
    rax = v4055;

    // 0x140b2d01c: mov rbx, rax
    rbx = v4345;

    // 0x140b2d069: add rdi, r8
    rdi = v4519;

    // 0x140b2d06c: mov rax, rbx
    rax = v4501;

    // 0x140b2d090: add rax, rcx
    rax = v4557;

    // 0x140b2d09a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x140b2d09e: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x140b2d0af: mov rdx, rcx
    rdx = v4590;

    // 0x140b2d0b2: mov r15, rcx
    r15 = v4590;

    // 0x140b2d0b5: xor rdx, rax
    rdx = t1;

    // 0x140b2d0b8: imul rdx, rax
    rdx = t2;

    // 0x140b2d0bc: mov rcx, rdx
    rcx = v4605;

    // 0x140b2d0bf: shr rcx, 0x3c
    rcx = t3;

    // 0x140b2d0c3: mov r8, rdx
    r8 = v4605;

    // 0x140b2d0c6: shr r8, 0x20
    r8 = t4;

    // 0x140b2d0ca: shr r8, cl
    r8 = t5;

    // 0x140b2d0d7: mov r9, r15
    r9 = v4596;

    // 0x140b2d0da: xor r9, rsi
    r9 = t6;

    // 0x140b2d0dd: imul r9, rsi
    r9 = t7;

    // 0x140b2d0e1: mov rcx, r9
    rcx = v4645;

    // 0x140b2d0e4: shr rcx, 0x3c
    rcx = t8;

    // 0x140b2d0e8: mov rdi, r9
    rdi = v4645;

    // 0x140b2d0eb: shr rdi, 0x20
    rdi = t9;

    // 0x140b2d0ef: shr rdi, cl
    rdi = t10;

    // 0x140b2d0f2: xor r8, rdx
    r8 = t11;

    // 0x140b2d0f5: imul r8, rax
    r8 = t12;

    // 0x140b2d0f9: xor rdi, r9
    rdi = t13;

    // 0x140b2d0fc: imul rdi, rsi
    rdi = t14;

    // 0x140b2d10a: mov rsi, r15
    rsi = v4596;

    // 0x140b2d10d: xor rsi, rdx
    rsi = t15;

    // 0x140b2d110: imul rsi, rdx
    rsi = t16;

    // 0x140b2d114: mov rcx, rsi
    rcx = v4707;

    // 0x140b2d117: shr rcx, 0x3c
    rcx = t17;

    // 0x140b2d11b: mov rax, rsi
    rax = v4707;

    // 0x140b2d11e: shr rax, 0x20
    rax = t18;

    // 0x140b2d122: shr rax, cl
    rax = t19;

    // 0x140b2d125: xor rax, rsi
    rax = t20;

    // 0x140b2d128: imul rax, rdx
    rax = t21;

    // 0x140b2d12c: xor rax, r8
    rax = t22;

    // 0x140b2d139: mov rsi, r15
    rsi = v4596;

    // 0x140b2d13c: xor rsi, rdx
    rsi = t23;

    // 0x140b2d13f: imul rsi, rdx
    rsi = t24;

    // 0x140b2d143: mov rcx, rsi
    rcx = v4765;

    // 0x140b2d146: shr rcx, 0x3c
    rcx = t25;

    // 0x140b2d14a: mov r9, rsi
    r9 = v4765;

    // 0x140b2d14d: shr r9, 0x20
    r9 = t26;

    // 0x140b2d151: shr r9, cl
    r9 = t27;

    // 0x140b2d15e: xor rcx, rax
    rcx = t28;

    // 0x140b2d161: xor r9, rsi
    r9 = t29;

    // 0x140b2d164: imul r9, rdx
    r9 = t30;

    // 0x140b2d168: xor r9, r8
    r9 = t31;

    // 0x140b2d175: xor rax, r9
    rax = t32;

    // 0x140b2d178: xor rdi, r8
    rdi = t33;

    // 0x140b2d18c: add r10, rdi
    r10 = t34;

    // 0x140b2d192: or rax, rcx
    rax = t35;

    // 0x140b2d195: sete r14b
    r14 = t36;

    // 0x140b2d1a3: mov rdx, r15
    rdx = v4596;

    // 0x140b2d1a6: xor rdx, rax
    rdx = t37;

    // 0x140b2d1a9: imul rdx, rax
    rdx = t38;

    // 0x140b2d1ad: mov rcx, rdx
    rcx = v4885;

    // 0x140b2d1b0: shr rcx, 0x3c
    rcx = t39;

    // 0x140b2d1b4: mov rsi, rdx
    rsi = v4885;

    // 0x140b2d1b7: shr rsi, 0x20
    rsi = t40;

    // 0x140b2d1bb: shr rsi, cl
    rsi = t41;

    // 0x140b2d1be: xor rsi, rdx
    rsi = t42;

    // 0x140b2d1c1: imul rsi, rax
    rsi = t43;

    // 0x140b2d1c5: xor rsi, r8
    rsi = t44;

    // 0x140b2d1d8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2794;

    // 0x140b2d1dc: mov rax, qword ptr [rbp - 0x30]
    rax = v3107;

    // 0x140b2d1e0: lea rax, [rax + rdi]
    rax = v4951;

    // 0x140b2d1e4: sete r8b
    r8 = t45;

    // 0x140b2d1f2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3536;

    // 0x140b2d1f6: xor r9, rdx
    r9 = v4957;

    // 0x140b2d1fd: mov rcx, r9
    rcx = v4968;

    // 0x140b2d204: mov rsi, r9
    rsi = v4968;

    // 0x140b2d207: mov r11, r9
    r11 = v4968;

    // 0x140b2d211: mov r9, qword ptr [rbx]
    r9 = v2710;

    // 0x140b2d218: mov r9, qword ptr [rbx + 8]
    r9 = v2048;

    // 0x140b2d223: mov r9, qword ptr [rbx + 0x30]
    r9 = v2050;

    // 0x140b2d22e: mov r9, qword ptr [rbx + 0x50]
    r9 = v2054;

    // 0x140b2d239: mov r12, qword ptr [rbx + 0x88]
    r12 = v2058;

    // 0x140b2d240: mov r9, qword ptr [rbx + 0xe8]
    r9 = v2051;

    // 0x140b2d24e: mov r9, qword ptr [rbx + 0x150]
    r9 = v2403;

    // 0x140b2d25c: mov r9, qword ptr [rbx + 0x170]
    r9 = v2049;

    // 0x140b2d267: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3432;

    // 0x140b2d271: and r8d, r14d
    r8 = t46;

    // 0x140b2d283: imul r10, r8
    r10 = t47;

    // 0x140b2d287: sub rsi, r10
    rsi = t48;

    // 0x140b2d294: add rbx, rsi
    rbx = t49;

    // 0x140b2d297: imul rbx, qword ptr [rbp - 0x60]
    rbx = v5154;

    // 0x140b2d29c: add rbx, r10
    rbx = t50;

    // 0x140b2d2a9: mov rdx, rdi
    rdx = v4949;

    // 0x140b2d2ac: xor rdx, rax
    rdx = v5174;

    // 0x140b2d2b3: mov rcx, rdx
    rcx = v5185;

    // 0x140b2d2ba: mov rsi, rdx
    rsi = v5185;

    // 0x140b2d2c7: mov r8, rsi
    r8 = v5214;

    // 0x140b2d2d4: mov rdi, r12
    rdi = v5051;

    // 0x140b2d2d7: xor rdi, rsi
    rdi = t51;

    // 0x140b2d2da: imul rdi, rsi
    rdi = t52;

    // 0x140b2d2de: mov rcx, rdi
    rcx = v5234;

    // 0x140b2d2e1: shr rcx, 0x3c
    rcx = t53;

    // 0x140b2d2e5: mov rdx, rdi
    rdx = v5234;

    // 0x140b2d2e8: shr rdx, 0x20
    rdx = t54;

    // 0x140b2d2ec: shr rdx, cl
    rdx = t55;

    // 0x140b2d2f7: mov r9, r8
    r9 = v5267;

    // 0x140b2d2fe: xor rdx, rdi
    rdx = t56;

    // 0x140b2d301: imul rdx, rsi
    rdx = t57;

    // 0x140b2d30f: mov rdi, r12
    rdi = v5051;

    // 0x140b2d312: xor rdi, rsi
    rdi = t58;

    // 0x140b2d315: imul rdi, rsi
    rdi = t59;

    // 0x140b2d319: mov rcx, rdi
    rcx = v5309;

    // 0x140b2d31c: shr rcx, 0x3c
    rcx = t60;

    // 0x140b2d320: mov rax, rdi
    rax = v5309;

    // 0x140b2d323: shr rax, 0x20
    rax = t61;

    // 0x140b2d327: shr rax, cl
    rax = t62;

    // 0x140b2d32a: xor rax, rdi
    rax = t63;

    // 0x140b2d32d: imul rax, rsi
    rax = t64;

    // 0x140b2d331: xor rdx, rax
    rdx = t65;

    // 0x140b2d33e: mov rdi, r12
    rdi = v5051;

    // 0x140b2d341: xor rdi, rsi
    rdi = t66;

    // 0x140b2d344: imul rdi, rsi
    rdi = t67;

    // 0x140b2d348: mov rcx, rdi
    rcx = v5367;

    // 0x140b2d34b: shr rcx, 0x3c
    rcx = t68;

    // 0x140b2d34f: mov r8, rdi
    r8 = v5367;

    // 0x140b2d352: shr r8, 0x20
    r8 = t69;

    // 0x140b2d356: shr r8, cl
    r8 = t70;

    // 0x140b2d363: xor rcx, rdx
    rcx = t71;

    // 0x140b2d366: xor r8, rdi
    r8 = t72;

    // 0x140b2d369: imul r8, rsi
    r8 = t73;

    // 0x140b2d36d: xor r8, rax
    r8 = t74;

    // 0x140b2d37a: xor rdx, r8
    rdx = t75;

    // 0x140b2d37d: or rdx, rcx
    rdx = t76;

    // 0x140b2d38a: mov rdi, r12
    rdi = v5051;

    // 0x140b2d394: xor rdi, rsi
    rdi = t77;

    // 0x140b2d397: imul rdi, rsi
    rdi = t78;

    // 0x140b2d39b: mov rcx, rdi
    rcx = v5461;

    // 0x140b2d39e: shr rcx, 0x3c
    rcx = t79;

    // 0x140b2d3a2: mov r8, rdi
    r8 = v5461;

    // 0x140b2d3a5: shr r8, 0x20
    r8 = t80;

    // 0x140b2d3a9: shr r8, cl
    r8 = t81;

    // 0x140b2d3ac: xor r8, rdi
    r8 = t82;

    // 0x140b2d3af: imul r8, rsi
    r8 = t83;

    // 0x140b2d3b3: xor r8, rax
    r8 = t84;

    // 0x140b2d3c0: xor rcx, r8
    rcx = t85;

    // 0x140b2d3c3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3066;

    // 0x140b2d3c7: mov rsi, qword ptr [rbp - 8]
    rsi = v3203;

    // 0x140b2d3db: sub r14, rbx
    r14 = t86;

    // 0x140b2d3e2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3122;

    // 0x140b2d3ec: mov r8, rsi
    r8 = v5519;

    // 0x140b2d3ef: mov r10, r9
    r10 = v5274;

    // 0x140b2d3f2: sub r10, rbx
    r10 = t87;

    // 0x140b2d3f5: sub r10, r14
    r10 = v5577;

    // 0x140b2d3f8: mov rsi, r14
    rsi = v5549;

    // 0x140b2d405: add r10, r9
    r10 = t88;

    // 0x140b2d40c: or rcx, rdx
    rcx = t89;

    // 0x140b2d414: sete cl
    rcx = t90;

    // 0x140b2d41a: mov r14, rcx
    r14 = v5620;

    // 0x140b2d42b: mov rdi, r12
    rdi = v5051;

    // 0x140b2d42e: xor rdi, rdx
    rdi = t91;

    // 0x140b2d431: imul rdi, rdx
    rdi = t92;

    // 0x140b2d435: mov rcx, rdi
    rcx = v5651;

    // 0x140b2d438: shr rcx, 0x3c
    rcx = t93;

    // 0x140b2d43c: mov r8, rdi
    r8 = v5651;

    // 0x140b2d43f: shr r8, 0x20
    r8 = t94;

    // 0x140b2d443: shr r8, cl
    r8 = t95;

    // 0x140b2d446: xor r8, rdi
    r8 = t96;

    // 0x140b2d449: imul r8, rdx
    r8 = t97;

    // 0x140b2d44d: xor r8, rax
    r8 = t98;

    // 0x140b2d450: sub r8, rbx
    r8 = t99;

    // 0x140b2d45a: sub r8, rsi
    r8 = v5698;

    // 0x140b2d45d: sub r8, r10
    r8 = v5717;

    // 0x140b2d46a: add r11, r8
    r11 = t100;

    // 0x140b2d47c: add rax, rbx
    rax = v5166;

    // 0x140b2d47f: add rax, r11
    rax = v5760;

    // 0x140b2d48c: mov rsi, r15
    rsi = v4596;

    // 0x140b2d48f: xor r15, r14
    r15 = t101;

    // 0x140b2d492: imul r15, r14
    r15 = t102;

    // 0x140b2d496: mov rcx, r15
    rcx = v5787;

    // 0x140b2d499: shr rcx, 0x3c
    rcx = t103;

    // 0x140b2d49d: mov r8, r15
    r8 = v5787;

    // 0x140b2d4a0: shr r8, 0x20
    r8 = t104;

    // 0x140b2d4a4: shr r8, cl
    r8 = t105;

    // 0x140b2d4b1: sub r9, rax
    r9 = t106;

    // 0x140b2d4b4: xor r8, r15
    r8 = t107;

    // 0x140b2d4b7: imul r8, r14
    r8 = t108;

    // 0x140b2d4c5: mov r15, rsi
    r15 = v5778;

    // 0x140b2d4c8: xor r15, r14
    r15 = t109;

    // 0x140b2d4cb: imul r15, r14
    r15 = t110;

    // 0x140b2d4cf: mov rcx, r15
    rcx = v5848;

    // 0x140b2d4d2: shr rcx, 0x3c
    rcx = t111;

    // 0x140b2d4d6: mov rdx, r15
    rdx = v5848;

    // 0x140b2d4d9: shr rdx, 0x20
    rdx = t112;

    // 0x140b2d4dd: shr rdx, cl
    rdx = t113;

    // 0x140b2d4e0: xor rdx, r15
    rdx = t114;

    // 0x140b2d4e3: imul rdx, r14
    rdx = t115;

    // 0x140b2d4e7: xor r8, rdx
    r8 = t116;

    // 0x140b2d4f4: mov r13, rsi
    r13 = v5778;

    // 0x140b2d4f7: xor r13, r14
    r13 = t117;

    // 0x140b2d4fa: imul r13, r14
    r13 = t118;

    // 0x140b2d4fe: mov rcx, r13
    rcx = v5906;

    // 0x140b2d501: shr rcx, 0x3c
    rcx = t119;

    // 0x140b2d505: mov r15, r13
    r15 = v5906;

    // 0x140b2d508: shr r15, 0x20
    r15 = t120;

    // 0x140b2d50c: shr r15, cl
    r15 = t121;

    // 0x140b2d519: xor rcx, r8
    rcx = t122;

    // 0x140b2d51c: xor r15, r13
    r15 = t123;

    // 0x140b2d51f: imul r15, r14
    r15 = t124;

    // 0x140b2d523: xor r15, rdx
    r15 = t125;

    // 0x140b2d530: xor r8, r15
    r8 = t126;

    // 0x140b2d533: mov rax, qword ptr [rbp - 0x58]
    rax = v3066;

    // 0x140b2d53a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3171;

    // 0x140b2d54d: or r8, rcx
    r8 = t127;

    // 0x140b2d55a: mov rax, qword ptr [rbp - 0x50]
    rax = v3362;

    // 0x140b2d573: mov rax, qword ptr [rbp - 0xf0]
    rax = v3479;

    // 0x140b2d582: sete r13b
    r13 = t128;

    // 0x140b2d597: mov rax, rsi
    rax = v5778;

    // 0x140b2d59a: xor rax, r14
    rax = t129;

    // 0x140b2d59d: imul rax, r14
    rax = t130;

    // 0x140b2d5a1: mov rcx, rax
    rcx = v6066;

    // 0x140b2d5a4: shr rcx, 0x3c
    rcx = t131;

    // 0x140b2d5a8: mov r12, rax
    r12 = v6066;

    // 0x140b2d5ab: shr r12, 0x20
    r12 = t132;

    // 0x140b2d5af: shr r12, cl
    r12 = t133;

    // 0x140b2d5b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4026;

    // 0x140b2d5b9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4317;

    // 0x140b2d5bd: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4569;

    // 0x140b2d5c8: and r13b, dil
    r13 = t134;

    // 0x140b2d5cb: xor r12, rax
    r12 = t135;

    // 0x140b2d5ce: imul r12, r14
    r12 = t136;

    // 0x140b2d5d2: xor r12, rdx
    r12 = t137;

    // 0x140b2d5e7: sete cl
    rcx = t138;

    // 0x140b2d5f0: mov rdi, rcx
    rdi = v6153;

    // 0x140b2d5fd: xor rsi, rax
    rsi = t139;

    // 0x140b2d600: imul rsi, rax
    rsi = t140;

    // 0x140b2d604: mov rcx, rsi
    rcx = v6171;

    // 0x140b2d607: shr rcx, 0x3c
    rcx = t141;

    // 0x140b2d60b: mov r13, rsi
    r13 = v6171;

    // 0x140b2d60e: shr r13, 0x20
    r13 = t142;

    // 0x140b2d612: shr r13, cl
    r13 = t143;

    // 0x140b2d615: xor r13, rsi
    r13 = t144;

    // 0x140b2d618: imul r13, rax
    r13 = t145;

    // 0x140b2d61c: xor r13, rdx
    r13 = t146;

    // 0x140b2d61f: sub r13, rbx
    r13 = t147;

    // 0x140b2d622: sub r13, qword ptr [rbp - 0x90]
    r13 = v6218;

    // 0x140b2d629: sub r13, r10
    r13 = v6226;

    // 0x140b2d62c: sub r13, r11
    r13 = v6234;

    // 0x140b2d62f: sub r13, r9
    r13 = v6242;

    // 0x140b2d63c: add rax, r13
    rax = t148;

    // 0x140b2d63f: add rbx, qword ptr [rbp - 0x30]
    rbx = t149;

    // 0x140b2d643: add rbx, qword ptr [rbp - 0x98]
    rbx = v6268;

    // 0x140b2d64a: add rbx, r11
    rbx = v6276;

    // 0x140b2d64d: add rbx, r9
    rbx = v6284;

    // 0x140b2d65a: add rcx, rbx
    rcx = t150;

    // 0x140b2d661: mov r10, rdi
    r10 = v6160;

    // 0x140b2d664: add rcx, rax
    rcx = v6302;

    // 0x140b2d667: mov r12, rcx
    r12 = v6316;

    // 0x140b2d678: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5051;

    // 0x140b2d67f: mov rdx, r8
    rdx = v6339;

    // 0x140b2d682: and rdx, rcx
    rdx = t151;

    // 0x140b2d685: add rdx, rdx
    rdx = t152;

    // 0x140b2d688: lea rax, [r8 + rcx]
    rax = t153;

    // 0x140b2d68c: mov rsi, rax
    rsi = v6358;

    // 0x140b2d68f: sub rax, rdx
    rax = t154;

    // 0x140b2d69c: and rsi, rdx
    rsi = t155;

    // 0x140b2d69f: and rax, rdx
    rax = t156;

    // 0x140b2d6a2: mov rdx, r8
    rdx = v6339;

    // 0x140b2d6a5: shr rdx, 0x25
    rdx = t157;

    // 0x140b2d6a9: mov rdi, r8
    rdi = v6339;

    // 0x140b2d6ac: shr rdi, 0x24
    rdi = t158;

    // 0x140b2d6b0: and edi, 0x70f7874
    rdi = t159;

    // 0x140b2d6bb: seta bl
    rbx = t160;

    // 0x140b2d6be: or ebx, edi
    rbx = t161;

    // 0x140b2d6c3: adc edx, 0
    rdx = t162;

    // 0x140b2d6c6: sub edx, ebx
    rdx = t163;

    // 0x140b2d6c8: add edx, 0x787bc3a
    rdx = t164;

    // 0x140b2d6ce: shl rdx, 0x25
    rdx = t165;

    // 0x140b2d6d2: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5012;

    // 0x140b2d6d9: sub rax, r11
    rax = t166;

    // 0x140b2d6dc: add rax, rdx
    rax = t167;

    // 0x140b2d6df: imul rax, qword ptr [rbp - 0x60]
    rax = v6489;

    // 0x140b2d6e4: add r11, rax
    r11 = t168;

    // 0x140b2d6f1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3066;

    // 0x140b2d6f8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x140b2d6fc: sub rsi, r11
    rsi = t169;

    // 0x140b2d6ff: add rsi, rcx
    rsi = t170;

    // 0x140b2d70a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6012;

    // 0x140b2d711: mov rdx, r13
    rdx = v6555;

    // 0x140b2d717: sub rdx, r11
    rdx = t171;

    // 0x140b2d71f: mov r14, qword ptr [rbp - 0x18]
    r14 = v5555;

    // 0x140b2d723: or r14, qword ptr [rbp - 8]
    r14 = v5620;

    // 0x140b2d727: add rax, rdx
    rax = v6497;

    // 0x140b2d72a: neg rax
    rax = t172;

    // 0x140b2d72d: mov rdi, rax
    rdi = v6595;

    // 0x140b2d734: sub rsi, rdx
    rsi = v6530;

    // 0x140b2d737: sub rsi, rdi
    rsi = v6609;

    // 0x140b2d744: add r9, rsi
    r9 = t173;

    // 0x140b2d747: add rdx, r11
    rdx = v6501;

    // 0x140b2d74a: sub rax, rdi
    rax = v6595;

    // 0x140b2d74d: add rdx, rdi
    rdx = v6635;

    // 0x140b2d750: mov r15, qword ptr [rbp - 0x20]
    r15 = v5984;

    // 0x140b2d758: sub rax, r9
    rax = v6643;

    // 0x140b2d75b: add rdx, r9
    rdx = v6651;

    // 0x140b2d762: add rdx, rax
    rdx = v6673;

    // 0x140b2d765: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x140b2d770: mov rsi, r8
    rsi = v6339;

    // 0x140b2d773: mov eax, esi
    rax = t174;

    // 0x140b2d775: and eax, 0x5f416b6c
    rax = t175;

    // 0x140b2d77a: add rax, rax
    rax = t176;

    // 0x140b2d787: add rcx, r8
    rcx = t177;

    // 0x140b2d78a: mov rdx, rcx
    rdx = v6740;

    // 0x140b2d78d: sub rcx, rax
    rcx = t178;

    // 0x140b2d79a: and rdx, r12
    rdx = t179;

    // 0x140b2d79d: mov rax, r8
    rax = v6339;

    // 0x140b2d7a0: shr rax, 0x21
    rax = t180;

    // 0x140b2d7a4: shr rsi, 0x20
    rsi = t181;

    // 0x140b2d7a8: and esi, 0x755183fd
    rsi = t182;

    // 0x140b2d7ae: mov rdi, rsi
    rdi = v6784;

    // 0x140b2d7b1: mov rsi, rdx
    rsi = v6760;

    // 0x140b2d7b4: shr rsi, 2
    rsi = t183;

    // 0x140b2d7be: adc eax, 0
    rax = t184;

    // 0x140b2d7c1: and rcx, r12
    rcx = t185;

    // 0x140b2d7c7: sbb eax, edi
    rax = t186;

    // 0x140b2d7c9: add eax, 0x7aa8c1fe
    rax = t187;

    // 0x140b2d7ce: shl rax, 0x21
    rax = t188;

    // 0x140b2d7d2: or rax, rcx
    rax = t189;

    // 0x140b2d7e6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5025;

    // 0x140b2d7ed: sub rdi, rax
    rdi = t190;

    // 0x140b2d7f8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3233;

    // 0x140b2d7ff: or rcx, r8
    rcx = v6898;

    // 0x140b2d802: or rcx, r15
    rcx = v6900;

    // 0x140b2d805: or rcx, r10
    rcx = v6907;

    // 0x140b2d808: mov r15, r10
    r15 = v6314;

    // 0x140b2d80b: or rcx, r14
    rcx = v6914;

    // 0x140b2d80e: imul rdi, rcx
    rdi = v6881;

    // 0x140b2d812: mov r10, rcx
    r10 = v6923;

    // 0x140b2d815: add rdi, rax
    rdi = t191;

    // 0x140b2d81c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5038;

    // 0x140b2d823: sub rcx, rsi
    rcx = t192;

    // 0x140b2d830: add rdi, rcx
    rdi = t193;

    // 0x140b2d840: imul rdi, r10
    rdi = v6967;

    // 0x140b2d844: add r9, rdi
    r9 = t194;

    // 0x140b2d84b: mov rsi, r13
    rsi = v6555;

    // 0x140b2d85f: mov rcx, r12
    rcx = v6758;

    // 0x140b2d882: or r12, r13
    r12 = v7064;

    // 0x140b2d885: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5053;

    // 0x140b2d88c: sub rcx, r12
    rcx = t195;

    // 0x140b2d88f: imul rcx, r10
    rcx = v7111;

    // 0x140b2d893: add rcx, r12
    rcx = t196;

    // 0x140b2d89d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3141;

    // 0x140b2d8a4: or rsi, r8
    rsi = v7142;

    // 0x140b2d8a7: or rsi, r15
    rsi = v7144;

    // 0x140b2d8aa: mov rdi, rsi
    rdi = v7151;

    // 0x140b2d8ad: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5778;

    // 0x140b2d8b4: mov rdx, rbx
    rdx = v7160;

    // 0x140b2d8b7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2794;

    // 0x140b2d8bb: sub rdx, rsi
    rdx = v7162;

    // 0x140b2d8be: imul rdx, r10
    rdx = v7166;

    // 0x140b2d8c2: add rdx, rsi
    rdx = v7174;

    // 0x140b2d8c5: mov r9, qword ptr [rbp - 0x100]
    r9 = v4501;

    // 0x140b2d8cf: imul rsi, rdi
    rsi = v7188;

    // 0x140b2d8dd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5066;

    // 0x140b2d8e4: sub rcx, rax
    rcx = t197;

    // 0x140b2d8e7: imul rcx, r10
    rcx = v7221;

    // 0x140b2d8eb: add rcx, rax
    rcx = t198;

    // 0x140b2d8fc: mov r12, r11
    r12 = v6693;

    // 0x140b2d8ff: mov rax, qword ptr [rbp - 0x108]
    rax = v3509;

    // 0x140b2d906: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5079;

    // 0x140b2d90a: sub rax, rcx
    rax = t199;

    // 0x140b2d90d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3878;

    // 0x140b2d911: imul rax, rsi
    rax = v7269;

    // 0x140b2d915: add rcx, rax
    rcx = t200;

    // 0x140b2d918: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6029;

    // 0x140b2d91c: sub rdi, rcx
    rdi = t201;

    // 0x140b2d91f: mov rdx, rcx
    rdx = v7283;

    // 0x140b2d922: mov r8, qword ptr [rbp - 0x28]
    r8 = v5521;

    // 0x140b2d92a: add rax, rdi
    rax = v7279;

    // 0x140b2d92d: mov rcx, rbx
    rcx = v7160;

    // 0x140b2d930: sub rcx, rdx
    rcx = t202;

    // 0x140b2d933: sub rcx, rdi
    rcx = v7319;

    // 0x140b2d936: add rdi, rdx
    rdi = v7301;

    // 0x140b2d939: neg rax
    rax = t203;

    // 0x140b2d940: sub rcx, r14
    rcx = v7327;

    // 0x140b2d943: sub rax, r14
    rax = v7343;

    // 0x140b2d946: add rdi, r14
    rdi = v7335;

    // 0x140b2d949: mov r11, qword ptr [rbp - 0x20]
    r11 = v5984;

    // 0x140b2d951: sub rax, rcx
    rax = v7363;

    // 0x140b2d954: add rdi, rcx
    rdi = v7371;

    // 0x140b2d95b: add rdi, rax
    rdi = v7393;

    // 0x140b2d970: add rax, qword ptr [rbp - 0xf8]
    rax = t204;

    // 0x140b2d977: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5104;

    // 0x140b2d97b: imul rax, rdx
    rax = t205;

    // 0x140b2d97f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5267;

    // 0x140b2d983: sub rcx, rax
    rcx = t206;

    // 0x140b2d990: add rcx, rdi
    rcx = t207;

    // 0x140b2d993: mov rdi, rcx
    rdi = v7452;

    // 0x140b2d996: add rax, qword ptr [rbp - 0x30]
    rax = t208;

    // 0x140b2d9a4: add rcx, rax
    rcx = t209;

    // 0x140b2d9a7: mov r9, qword ptr [rbp - 0x18]
    r9 = v5555;

    // 0x140b2d9af: add rcx, rdi
    rcx = v7472;

    // 0x140b2d9c4: mov rcx, rdx
    rcx = v7434;

    // 0x140b2d9c7: imul rax, rdx
    rax = t210;

    // 0x140b2d9d5: imul rdx, rcx
    rdx = t211;

    // 0x140b2d9e3: add rcx, rdx
    rcx = t212;

    // 0x140b2d9e6: imul rcx, rsi
    rcx = v7521;

    // 0x140b2d9ea: sub rdx, rcx
    rdx = t213;

    // 0x140b2d9f7: add rsi, rdx
    rsi = t214;

    // 0x140b2d9fe: sub rdx, rsi
    rdx = v7533;

    // 0x140b2da01: mov rdi, r9
    rdi = v7480;

    // 0x140b2da08: sub rdx, rdi
    rdx = v7555;

    // 0x140b2da0b: mov r10, rdi
    r10 = v7565;

    // 0x140b2da18: add rdi, rdx
    rdi = t215;

    // 0x140b2da20: sub rdx, rdi
    rdx = v7569;

    // 0x140b2da2d: add r8, rdx
    r8 = t216;

    // 0x140b2da34: sub rdx, r8
    rdx = v7593;

    // 0x140b2da41: add r9, rdx
    r9 = t217;

    // 0x140b2da48: add rax, qword ptr [rbp - 0x68]
    rax = t218;

    // 0x140b2da4c: add rax, rcx
    rax = t219;

    // 0x140b2da4f: add rax, rsi
    rax = v7645;

    // 0x140b2da52: add rax, r10
    rax = v7653;

    // 0x140b2da55: add rax, rdi
    rax = v7661;

    // 0x140b2da58: add rax, r8
    rax = v7669;

    // 0x140b2da5b: add rax, r9
    rax = v7677;

    // 0x140b2da68: add rcx, rax
    rcx = t220;

    // 0x140b2da6b: add rcx, qword ptr [rbp - 0x10]
    rcx = t221;

    // 0x140b2da76: pop rbp
    rbp = v2057;

    // 0x1403c4aee: mov rsp, r12
    rsp = v7263;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6685;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6936;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6989;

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
    r9 = v7123;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7200;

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
    rbx = v7233;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7178;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7405;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7793;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7737;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7737;

    // 0x1401b0898: imul rdx, rax
    rdx = t222;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7867;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t223;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7867;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t224;

    // 0x1401b08aa: shr rbx, cl
    rbx = t225;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t226;

    // 0x1401b08b0: imul rbx, rax
    rbx = t227;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t228;

    // 0x1401b08c1: imul rax, rbx
    rax = t229;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t230;

    // 0x1401b08d2: xor rcx, rax
    rcx = t231;

    // 0x1401b08df: imul rax, rbx
    rax = t232;

    // 0x1401b08ed: xor r8, rax
    r8 = t233;

    // 0x1401b08fa: imul rax, rbx
    rax = t234;

    // 0x1401b0905: sub r9, rax
    r9 = t235;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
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
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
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

    // 0x14038dc0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401952d9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401952ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b2cb02: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b2cbca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2921;

    // 0x140b2cc24: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2cc35: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3107;

    // 0x140b2cc48: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7727dcbfda65ae21;

    // 0x140b2cc4e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3141;

    // 0x140b2cc61: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7727dcbfda65ae22;

    // 0x140b2cc6a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3171;

    // 0x140b2cc7a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb2d1f29daef551a;

    // 0x140b2cc80: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3203;

    // 0x140b2cc90: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb2d1f29daef5519;

    // 0x140b2cc99: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3233;

    // 0x140b2ccc8: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3122;

    // 0x140b2cce2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140b2ccf6: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3362;

    // 0x140b2cd24: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3432;

    // 0x140b2cd3c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xb8;
    *(uint8_t*)0x7fff001fed46 = 0xae;
    *(uint8_t*)0x7fff001fed45 = 0xc6;
    *(uint8_t*)0x7fff001fed44 = 0xb6;
    *(uint8_t*)0x7fff001fed43 = 0xc2;
    *(uint8_t*)0x7fff001fed42 = 0x57;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v3479;

    // 0x140b2cd60: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3509;

    // 0x140b2cdd5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3536;

    // 0x140b2ce08: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3632;

    // 0x140b2ce26: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x89a1810c;

    // 0x140b2ce29: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140b2ce83: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2ce93: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3878;

    // 0x140b2cf04: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v4026;

    // 0x140b2cf1b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4055;

    // 0x140b2cf29: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x1c;
    *(uint8_t*)0x7fff001fedde = 0xfa;
    *(uint8_t*)0x7fff001feddd = 0x1c;
    *(uint8_t*)0x7fff001feddc = 0xf9;
    *(uint8_t*)0x7fff001feddb = 0xf2;
    *(uint8_t*)0x7fff001fedda = 0x2a;
    *(uint8_t*)0x7fff001fedd9 = 0xd1;
    *(uint64_t*)0x7fff001fedd8 = v3066;

    // 0x140b2cfb6: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x140b2cff4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4317;

    // 0x140b2d025: cmp r14, rsi
    *(bytes<0>*)<sym> = v4148;

    // 0x140b2d02b: cmp rax, rsi
    *(bytes<0>*)<sym> = v4345;

    // 0x140b2d044: cmp r15, r13
    *(bytes<0>*)<sym> = v4361;

    // 0x140b2d04c: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2d05e: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x46;
    *(uint8_t*)0x7fff001fed36 = 0x50;
    *(uint8_t*)0x7fff001fed35 = 0x54;
    *(uint8_t*)0x7fff001fed34 = 0x5b;
    *(uint8_t*)0x7fff001fed33 = 0x62;
    *(uint8_t*)0x7fff001fed32 = 0x92;
    *(uint8_t*)0x7fff001fed31 = 0x1b;
    *(uint64_t*)0x7fff001fed30 = v4501;

    // 0x140b2d093: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0x8;
    *(uint64_t*)0x7fff001fed70 = v4569;

    // 0x140b2d17b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t320;
    *(uint8_t*)0x7fff001fed3e = t321;
    *(uint8_t*)0x7fff001fed3d = t322;
    *(uint8_t*)0x7fff001fed3c = t323;
    *(uint8_t*)0x7fff001fed3b = t324;
    *(uint8_t*)0x7fff001fed3a = t325;
    *(uint8_t*)0x7fff001fed39 = t326;
    *(uint64_t*)0x7fff001fed38 = v4830;

    // 0x140b2d1d5: cmp rsi, rax
    *(bytes<0>*)<sym> = t327;

    // 0x140b2d214: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xf8;
    *(uint8_t*)0x7fff001fee06 = 0x1e;
    *(uint8_t*)0x7fff001fee05 = 0x2c;
    *(uint8_t*)0x7fff001fee04 = 0xdb;
    *(uint8_t*)0x7fff001fee03 = 0xbf;
    *(uint8_t*)0x7fff001fee02 = 0x91;
    *(uint8_t*)0x7fff001fee01 = 0xa8;
    *(uint64_t*)0x7fff001fee00 = v4999;

    // 0x140b2d21c: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t328;
    *(uint8_t*)0x7fff001fed7e = t329;
    *(uint8_t*)0x7fff001fed7d = t330;
    *(uint8_t*)0x7fff001fed7c = t331;
    *(uint8_t*)0x7fff001fed7b = t332;
    *(uint8_t*)0x7fff001fed7a = t333;
    *(uint8_t*)0x7fff001fed79 = t334;
    *(uint64_t*)0x7fff001fed78 = v5012;

    // 0x140b2d227: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t335;
    *(uint8_t*)0x7fff001fed6e = t336;
    *(uint8_t*)0x7fff001fed6d = t337;
    *(uint8_t*)0x7fff001fed6c = t338;
    *(uint8_t*)0x7fff001fed6b = t339;
    *(uint8_t*)0x7fff001fed6a = t340;
    *(uint8_t*)0x7fff001fed69 = t341;
    *(uint64_t*)0x7fff001fed68 = v5025;

    // 0x140b2d232: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t342;
    *(uint8_t*)0x7fff001fed66 = t343;
    *(uint8_t*)0x7fff001fed65 = t344;
    *(uint8_t*)0x7fff001fed64 = t345;
    *(uint8_t*)0x7fff001fed63 = t346;
    *(uint8_t*)0x7fff001fed62 = t347;
    *(uint8_t*)0x7fff001fed61 = t348;
    *(uint64_t*)0x7fff001fed60 = v5038;

    // 0x140b2d247: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t349;
    *(uint8_t*)0x7fff001fed56 = t350;
    *(uint8_t*)0x7fff001fed55 = t351;
    *(uint8_t*)0x7fff001fed54 = t352;
    *(uint8_t*)0x7fff001fed53 = t353;
    *(uint8_t*)0x7fff001fed52 = t354;
    *(uint8_t*)0x7fff001fed51 = t355;
    *(uint64_t*)0x7fff001fed50 = v5053;

    // 0x140b2d255: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v5066;

    // 0x140b2d263: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v5079;

    // 0x140b2d26e: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed13 = 0x89;
    *(uint8_t*)0x7fff001fed12 = 0xa1;
    *(uint8_t*)0x7fff001fed11 = 0x81;
    *(uint8_t*)0x7fff001fed10 = 0xc;
    *(uint32_t*)0x7fff001fed10 = 0x89a1810c;

    // 0x140b2d271: and r8d, r14d
    *(bytes<0>*)<sym> = t370;

    // 0x140b2d274: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t371;
    *(uint8_t*)0x7fff001fedee = t372;
    *(uint8_t*)0x7fff001feded = t373;
    *(uint8_t*)0x7fff001fedec = t374;
    *(uint8_t*)0x7fff001fedeb = t375;
    *(uint8_t*)0x7fff001fedea = t376;
    *(uint8_t*)0x7fff001fede9 = t377;
    *(uint64_t*)0x7fff001fede8 = v5104;

    // 0x140b2d2fa: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x19;
    *(uint8_t*)0x7fff001fedfe = 0xf4;
    *(uint8_t*)0x7fff001fedfd = 0x42;
    *(uint8_t*)0x7fff001fedfc = 0x99;
    *(uint8_t*)0x7fff001fedfb = 0xb5;
    *(uint8_t*)0x7fff001fedfa = 0x25;
    *(uint8_t*)0x7fff001fedf9 = 0x26;
    *(uint64_t*)0x7fff001fedf8 = v5267;

    // 0x140b2d38d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t378;
    *(uint8_t*)0x7fff001fed8e = t379;
    *(uint8_t*)0x7fff001fed8d = t380;
    *(uint8_t*)0x7fff001fed8c = t381;
    *(uint8_t*)0x7fff001fed8b = t382;
    *(uint8_t*)0x7fff001fed8a = t383;
    *(uint8_t*)0x7fff001fed89 = t384;
    *(uint64_t*)0x7fff001fed88 = v5051;

    // 0x140b2d3cd: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5521;

    // 0x140b2d3e8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5555;

    // 0x140b2d41d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5620;

    // 0x140b2d453: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5593;

    // 0x140b2d475: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5747;

    // 0x140b2d545: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5984;

    // 0x140b2d562: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x89;
    *(uint8_t*)0x7fff001fed92 = 0xa1;
    *(uint8_t*)0x7fff001fed91 = 0x81;
    *(uint64_t*)0x7fff001fed90 = v6012;

    // 0x140b2d57e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x89;
    *(uint8_t*)0x7fff001fede2 = 0xa1;
    *(uint8_t*)0x7fff001fede1 = 0x81;
    *(uint64_t*)0x7fff001fede0 = v6029;

    // 0x140b2d590: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v5778;

    // 0x140b2d5c4: mov qword ptr [r8 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6099;

    // 0x140b2d5df: cmp r12, rax
    *(bytes<0>*)<sym> = t392;

    // 0x140b2d66a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v6316;

    // 0x140b2d6b0: and edi, 0x70f7874
    *(bytes<0>*)<sym> = t400;

    // 0x140b2d6b8: cmp rax, rsi
    *(bytes<0>*)<sym> = t401;

    // 0x140b2d6be: or ebx, edi
    *(bytes<0>*)<sym> = t402;

    // 0x140b2d6c0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x140b2d6c3: adc edx, 0
    *(bytes<0>*)<sym> = t404;

    // 0x140b2d6c6: sub edx, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x140b2d6c8: add edx, 0x787bc3a
    *(bytes<0>*)<sym> = t406;

    // 0x140b2d769: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t407;
    *(uint8_t*)0x7fff001fee46 = t408;
    *(uint8_t*)0x7fff001fee45 = t409;
    *(uint8_t*)0x7fff001fee44 = t410;
    *(uint8_t*)0x7fff001fee43 = t411;
    *(uint8_t*)0x7fff001fee42 = t412;
    *(uint8_t*)0x7fff001fee41 = t413;
    *(uint64_t*)0x7fff001fee40 = v6324;

    // 0x140b2d76c: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
    *(uint64_t*)0x7fff001fee48 = v6685;

    // 0x140b2d773: mov eax, esi
    *(bytes<0>*)<sym> = t421;

    // 0x140b2d775: and eax, 0x5f416b6c
    *(bytes<0>*)<sym> = t422;

    // 0x140b2d7a8: and esi, 0x755183fd
    *(bytes<0>*)<sym> = t423;

    // 0x140b2d7b8: cmp esi, 0x57d05adb
    *(bytes<0>*)<sym> = t424;

    // 0x140b2d7be: adc eax, 0
    *(bytes<0>*)<sym> = t425;

    // 0x140b2d7c4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x140b2d7c7: sbb eax, edi
    *(bytes<0>*)<sym> = t427;

    // 0x140b2d7c9: add eax, 0x7aa8c1fe
    *(bytes<0>*)<sym> = t428;

    // 0x140b2d818: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v6936;

    // 0x140b2d847: mov qword ptr [r11 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t436;
    *(uint8_t*)0x7fff001fee96 = t437;
    *(uint8_t*)0x7fff001fee95 = t438;
    *(uint8_t*)0x7fff001fee94 = t439;
    *(uint8_t*)0x7fff001fee93 = t440;
    *(uint8_t*)0x7fff001fee92 = t441;
    *(uint8_t*)0x7fff001fee91 = t442;
    *(uint64_t*)0x7fff001fee90 = v6989;

    // 0x140b2d868: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfffffffe89a1810c;

    // 0x140b2d875: cmp r9, r13
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140b2d896: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v7123;

    // 0x140b2d8d6: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7200;

    // 0x140b2d8ee: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v7233;

    // 0x140b2d8f5: mov qword ptr [r11 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v7178;

    // 0x140b2d95e: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v7405;

    // 0x140b2d9b2: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t471;
    *(uint8_t*)0x7fff001fefde = t472;
    *(uint8_t*)0x7fff001fefdd = t473;
    *(uint8_t*)0x7fff001fefdc = t474;
    *(uint8_t*)0x7fff001fefdb = t475;
    *(uint8_t*)0x7fff001fefda = t476;
    *(uint8_t*)0x7fff001fefd9 = t477;
    *(uint64_t*)0x7fff001fefd8 = v7486;

    // 0x1403c4af1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4af6;

    // 0x1403c4afe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4b02;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t478;
    *(uint8_t*)0x7fff001feff6 = t479;
    *(uint8_t*)0x7fff001feff5 = t480;
    *(uint8_t*)0x7fff001feff4 = t481;
    *(uint8_t*)0x7fff001feff3 = t482;
    *(uint8_t*)0x7fff001feff2 = t483;
    *(uint8_t*)0x7fff001feff1 = t484;
    *(uint64_t*)0x7fff001feff0 = v7757;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t485;
    *(uint8_t*)0x7fff001fefee = t486;
    *(uint8_t*)0x7fff001fefed = t487;
    *(uint8_t*)0x7fff001fefec = t488;
    *(uint8_t*)0x7fff001fefeb = t489;
    *(uint8_t*)0x7fff001fefea = t490;
    *(uint8_t*)0x7fff001fefe9 = t491;
    *(uint64_t*)0x7fff001fefe8 = v7789;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t492;
    *(uint8_t*)0x7fff001fefe6 = t493;
    *(uint8_t*)0x7fff001fefe5 = t494;
    *(uint8_t*)0x7fff001fefe4 = t495;
    *(uint8_t*)0x7fff001fefe3 = t496;
    *(uint8_t*)0x7fff001fefe2 = t497;
    *(uint8_t*)0x7fff001fefe1 = t498;
    *(uint64_t*)0x7fff001fefe0 = v7787;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x311b55ff8f227b8: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t499;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t499;

    // 0x311b55ff8f227ba: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t500;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t500;

    // 0x311b55ff8f227bc: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t501;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t501;

    // 0x311b55ff8f227be: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t502;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t502;

    // 0x311b55ff8f227c0: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t503;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t503;

    // 0x311b55ff8f227c2: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t504;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t504;

    // 0x311b55ff8f227c4: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t505;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t505;

    // 0x311b55ff8f227c6: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t506;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t506;

    // 0x311b55ff8f227c8: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t507;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t507;

    // 0x311b55ff8f227ca: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t508;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t508;

    // 0x311b55ff8f227cc: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t509;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t509;

    // 0x311b55ff8f227ce: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t510;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t510;

    // 0x311b55ff8f227d0: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t511;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t511;

    // 0x311b55ff8f227d2: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t512;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t512;

    // 0x311b55ff8f227d4: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t513;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t513;

    // 0x311b55ff8f227d6: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t514;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t514;

    // 0x311b55ff8f227d8: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t515;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t515;

    // 0x311b55ff8f227da: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t516;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t516;

    // 0x311b55ff8f227dc: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t517;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t517;

    // 0x311b55ff8f227de: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t518;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t518;

    // 0x311b55ff8f227e0: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t519;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t519;

    // 0x311b55ff8f227e2: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t520;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t520;

    // 0x311b55ff8f227e4: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t521;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t521;

    // 0x311b55ff8f227e6: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t522;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t522;

    // 0x311b55ff8f227e8: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t523;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t523;

    // 0x311b55ff8f227ea: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t524;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t524;

    // 0x311b55ff8f227ec: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t525;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t525;

    // 0x311b55ff8f227ee: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t526;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t526;

    // 0x311b55ff8f227f0: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t527;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t527;

    // 0x311b55ff8f227f2: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t528;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t528;

    // 0x311b55ff8f227f4: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t529;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t529;

    // 0x311b55ff8f227f6: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t530;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t530;

    // 0x311b55ff8f227f8: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t531;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t531;

    // 0x311b55ff8f227fa: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t532;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t532;

    // 0x311b55ff8f227fc: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t533;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t533;

    // 0x311b55ff8f227fe: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t534;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t534;

    // 0x311b55ff8f22800: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t535;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t535;

    // 0x311b55ff8f22802: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t536;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t536;

    // 0x311b55ff8f22804: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t537;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t537;

    // 0x311b55ff8f22806: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t538;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t538;

    // 0x311b55ff8f22808: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t539;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t539;

    // 0x311b55ff8f2280a: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t540;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t540;

    // 0x311b55ff8f2280c: add byte ptr [rax], al
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t541;
    *(uint8_t*)0x8c5e8ef8ad1ab37a = t541;
```
