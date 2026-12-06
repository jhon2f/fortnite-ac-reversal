# Devirtualized pseudocode — chain driver_140397ce2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140397ce2` |
| seed | `0x1daf741810f77dc8` |
| insns_emulated | `3382` |
| expected_insns | `974` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922dd2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 5784 |
| stmts after lifting | 2101 |
| constant-only writes before fold | 1069 |
| constant-only writes after fold  | 1069 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 525 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x1400c71bf
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922dd4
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
   t88 = (v5577 - v5549)
   t89 = (v5585 + v5595)
   t90 = (v5510 | v5432)
   t91 = concat(0x0, ((v5614 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5620)
   t93 = (v5643 ^ v5641)
   t94 = (v5645 * v5641)
   t95 = (v5656 >> 0x3c)
   t96 = (v5665 >> 0x20)
   t97 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
   t98 = (v5674 ^ v5652)
   t99 = (v5681 * v5641)
  t100 = (v5688 ^ v5345)
  t101 = (v5692 - v5166)
  t102 = (v5699 - v5593)
  t103 = (v5718 - v5605)
  t104 = (v5734 + v5726)
  t105 = (v5736 * v5628)
  t106 = (v5593 + v5605)
  t107 = (v5748 + v5166)
  t108 = (v5761 + v5744)
  t109 = (v4596 ^ v5777)
  t110 = (v5781 * v5777)
  t111 = (v5792 >> 0x3c)
  t112 = (v5801 >> 0x20)
  t113 = (v5803 >> (zext<64>(extract<7:0>(v5794)) & 0x3f))
  t114 = (v5817 - v5769)
  t115 = (v5810 ^ v5788)
  t116 = (v5827 * v5777)
  t117 = (v5840 ^ v5838)
  t118 = (v5842 * v5838)
  t119 = (v5853 >> 0x3c)
  t120 = (v5862 >> 0x20)
  t121 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
  t122 = (v5871 ^ v5849)
  t123 = (v5878 * v5838)
  t124 = (v5834 ^ v5885)
  t125 = (v5898 ^ v5896)
  t126 = (v5900 * v5896)
  t127 = (v5911 >> 0x3c)
  t128 = (v5920 >> 0x20)
  t129 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
  t130 = (v5936 ^ v5889)
  t131 = (v5929 ^ v5907)
  t132 = (v5945 * v5896)
  t133 = (v5952 ^ v5885)
  t134 = (v5963 ^ v5956)
  t135 = (v5965 | v5938)
  t136 = concat(extract<63:8>(v5907), ((v6007 == 1) ? 0x1 : 0x0))
  t137 = (v6058 ^ v6045)
  t138 = (v6060 * v6045)
  t139 = (v6071 >> 0x3c)
  t140 = (v6080 >> 0x20)
  t141 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
  t142 = concat(extract<63:8>(v5907), (((v6007 == 1) ? 0x1 : 0x0) & 0x1))
  t143 = (v6089 ^ v6067)
  t144 = (v6120 * v6045)
  t145 = (v6127 ^ v5885)
  t146 = concat(0x0, ((v6146 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6153)
  t148 = zext<?>(v6156)
  t149 = (v5779 ^ v6166)
  t150 = (v6168 * v6166)
  t151 = (v6179 >> 0x3c)
  t152 = (v6188 >> 0x20)
  t153 = (v6190 >> (zext<64>(extract<7:0>(v6181)) & 0x3f))
  t154 = (v6197 ^ v6175)
  t155 = (v6204 * v6166)
  t156 = (v6211 ^ v5885)
  t157 = (v6215 - v5166)
  t158 = (v6222 - v5593)
  t159 = (v6230 - v5605)
  t160 = (v6238 - v5744)
  t161 = (v6246 - v5998)
  t162 = (v6262 + v6254)
  t163 = (v5166 + v4999)
  t164 = (v6272 + v5748)
  t165 = (v6280 + v5744)
  t166 = (v6288 + v5998)
  t167 = (v6304 + v6296)
  t168 = (v6264 * v6164)
  t169 = (v6306 + v6314)
  t170 = (v6345 & v6341)
  t171 = (v6347 + v6347)
  t172 = (v6343 + v6341)
  t173 = (v6362 - v6354)
  t174 = (v6364 & v6374)
  t175 = (v6366 & v6374)
  t176 = (v6390 >> 0x25)
  t177 = (v6399 >> 0x24)
  t178 = zext<?>(v6408)
  t179 = concat(0x0, (((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v6433)
  t181 = zext<?>(v6449)
  t182 = zext<?>(v6458)
  t183 = zext<?>(v6467)
  t184 = (v6468 << 0x25)
  t185 = (v6383 - v6483)
  t186 = (v6485 + v6476)
  t187 = (v6483 + v6501)
  t188 = (v6524 - v6505)
  t189 = (v6526 + v6517)
  t190 = -(v6505)
  t191 = (v6582 | v5621)
  t192 = (v6501 + v6578)
  t193 = -(v6591)
  t194 = (v6607 * v6584)
  t195 = (v6534 - v6578)
  t196 = (v6613 - v6609)
  t197 = (v6629 + v6621)
  t198 = (v6578 + v6505)
  t199 = (v6599 - v6609)
  t200 = (v6639 + v6609)
  t201 = (v6647 - v6665)
  t202 = (v6655 + v6665)
  t203 = (v6669 * v6318)
  t204 = (v6677 + v6685)
  t205 = zext<?>(v6723)
  t206 = zext<?>(v6726)
  t207 = (v6727 + v6727)
  t208 = (v6742 + v6343)
  t209 = (v6744 - v6734)
  t210 = (v6752 & v6762)
  t211 = (v6771 >> 0x21)
  t212 = (v6721 >> 0x20)
  t213 = zext<?>(v6787)
  t214 = (v6797 >> 0x2)
  t215 = zext<?>(v6814)
  t216 = (v6754 & v6762)
  t217 = zext<?>(v6838)
  t218 = zext<?>(v6847)
  t219 = (v6848 << 0x21)
  t220 = (v6856 | v6823)
  t221 = (v6883 - v6863)
  t222 = (v6911 | v6318)
  t223 = (v6918 | v6584)
  t224 = (v6885 * v6927)
  t225 = (v6934 + v6863)
  t226 = (v6959 - v6872)
  t227 = (v6969 + v6961)
  t228 = (v6971 * v6938)
  t229 = (v6981 + v6989)
  t230 = (v7113 - v7106)
  t231 = (v7115 * v6938)
  t232 = (v7123 + v7106)
  t233 = (v7170 * v6938)
  t234 = (v7192 * v7162)
  t235 = (v7200 + v7190)
  t236 = (v7223 - v6863)
  t237 = (v7225 * v6938)
  t238 = (v7233 + v6863)
  t239 = (v7269 - v7271)
  t240 = (v7271 + v7283)
  t241 = (v7295 - v7287)
  t242 = (v7283 + v7309)
  t243 = (v7321 - v7305)
  t244 = (v7323 - v7309)
  t245 = (v7309 + v7305)
  t246 = -(v7313)
  t247 = (v6584 * v7347)
  t248 = (v7331 - v7355)
  t249 = (v7347 - v7355)
  t250 = (v7339 + v7355)
  t251 = (v7367 - v7385)
  t252 = (v7375 + v7385)
  t253 = (v7389 * v6925)
  t254 = (v7397 + v7405)
  t255 = (v7428 + v4830)
  t256 = (v7430 * v7438)
  t257 = (v7444 - v7440)
  t258 = (v7446 + v7454)
  t259 = (v7440 + v4999)
  t260 = (v7474 + v7466)
  t261 = (v7476 + v7486)
  t262 = (v7509 * v7438)
  t263 = (v7517 * v7511)
  t264 = (v7523 + v7519)
  t265 = (v7519 - v7533)
  t266 = (v7545 + v7537)
  t267 = (v7537 - v7555)
  t268 = (v7559 - v7569)
  t269 = (v7583 + v7573)
  t270 = (v7585 * v5621)
  t271 = (v7573 - v7593)
  t272 = (v7605 + v7597)
  t273 = (v7597 - v7615)
  t274 = (v7627 + v7619)
  t275 = (v7629 * v6925)
  t276 = (v7513 + v2792)
  t277 = (v7641 + v7533)
  t278 = (v7649 + v7555)
  t279 = (v7657 + v7581)
  t280 = (v7665 + v7593)
  t281 = (v7673 + v7615)
  t282 = (v7681 + v7637)
  t283 = (v7697 + v7689)
  t284 = (v7699 + v6320)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v4830)
  t370 = extract<55:48>(v4830)
  t371 = extract<47:40>(v4830)
  t372 = extract<39:32>(v4830)
  t373 = extract<31:24>(v4830)
  t374 = extract<23:16>(v4830)
  t375 = extract<15:8>(v4830)
  t376 = (v4925 - v4932)
  t377 = extract<63:56>(v5012)
  t378 = extract<55:48>(v5012)
  t379 = extract<47:40>(v5012)
  t380 = extract<39:32>(v5012)
  t381 = extract<31:24>(v5012)
  t382 = extract<23:16>(v5012)
  t383 = extract<15:8>(v5012)
  t384 = extract<63:56>(v5025)
  t385 = extract<55:48>(v5025)
  t386 = extract<47:40>(v5025)
  t387 = extract<39:32>(v5025)
  t388 = extract<31:24>(v5025)
  t389 = extract<23:16>(v5025)
  t390 = extract<15:8>(v5025)
  t391 = extract<63:56>(v5038)
  t392 = extract<55:48>(v5038)
  t393 = extract<47:40>(v5038)
  t394 = extract<39:32>(v5038)
  t395 = extract<31:24>(v5038)
  t396 = extract<23:16>(v5038)
  t397 = extract<15:8>(v5038)
  t398 = extract<63:56>(v5053)
  t399 = extract<55:48>(v5053)
  t400 = extract<47:40>(v5053)
  t401 = extract<39:32>(v5053)
  t402 = extract<31:24>(v5053)
  t403 = extract<23:16>(v5053)
  t404 = extract<15:8>(v5053)
  t405 = extract<63:56>(v5066)
  t406 = extract<55:48>(v5066)
  t407 = extract<47:40>(v5066)
  t408 = extract<39:32>(v5066)
  t409 = extract<31:24>(v5066)
  t410 = extract<23:16>(v5066)
  t411 = extract<15:8>(v5066)
  t412 = extract<63:56>(v5079)
  t413 = extract<55:48>(v5079)
  t414 = extract<47:40>(v5079)
  t415 = extract<39:32>(v5079)
  t416 = extract<31:24>(v5079)
  t417 = extract<23:16>(v5079)
  t418 = extract<15:8>(v5079)
  t419 = (extract<31:0>(v4955) & extract<31:0>(v4872))
  t420 = extract<63:56>(v5104)
  t421 = extract<55:48>(v5104)
  t422 = extract<47:40>(v5104)
  t423 = extract<39:32>(v5104)
  t424 = extract<31:24>(v5103)
  t425 = extract<23:16>(v5103)
  t426 = extract<15:8>(v5103)
  t427 = extract<63:56>(v5051)
  t428 = extract<55:48>(v5051)
  t429 = extract<47:40>(v5051)
  t430 = extract<39:32>(v5051)
  t431 = extract<31:24>(v5051)
  t432 = extract<23:16>(v5051)
  t433 = extract<15:8>(v5051)
  t434 = (extract<31:0>(v5618) & 0x1)
  t435 = extract<63:56>(v5621)
  t436 = extract<55:48>(v5621)
  t437 = extract<47:40>(v5621)
  t438 = extract<39:32>(v5621)
  t439 = extract<31:24>(v5620)
  t440 = extract<23:16>(v5620)
  t441 = extract<15:8>(v5620)
  t442 = extract<63:56>(v5593)
  t443 = extract<55:48>(v5593)
  t444 = extract<47:40>(v5593)
  t445 = extract<39:32>(v5593)
  t446 = extract<31:24>(v5593)
  t447 = extract<23:16>(v5593)
  t448 = extract<15:8>(v5593)
  t449 = extract<63:56>(v5748)
  t450 = extract<55:48>(v5748)
  t451 = extract<47:40>(v5748)
  t452 = extract<39:32>(v5748)
  t453 = extract<31:24>(v5748)
  t454 = extract<23:16>(v5748)
  t455 = extract<15:8>(v5748)
  t456 = extract<63:56>(v5779)
  t457 = extract<55:48>(v5779)
  t458 = extract<47:40>(v5779)
  t459 = extract<39:32>(v5779)
  t460 = extract<31:24>(v5779)
  t461 = extract<23:16>(v5779)
  t462 = extract<15:8>(v5779)
  t463 = (v6131 - v6138)
  t464 = (((v6007 == 1) ? 0x1 : 0x0) & 0x1)
  t465 = zext<?>(v6152)
  t466 = (extract<31:0>(v6150) & v6153)
  t467 = extract<63:56>(v6320)
  t468 = extract<55:48>(v6320)
  t469 = extract<47:40>(v6320)
  t470 = extract<39:32>(v6320)
  t471 = extract<31:24>(v6320)
  t472 = extract<23:16>(v6320)
  t473 = extract<15:8>(v6320)
  t474 = (extract<31:0>(v6401) & 0x70f7874)
  t475 = (v6383 - v6376)
  t476 = (extract<31:0>(v6431) | v6408)
  t477 = (v6376 - v6341)
  t478 = (extract<31:0>(v6392) + zext<?>(v6443))
  t479 = (v6449 - v6433)
  t480 = (v6458 + 0x787bc3a)
  t481 = extract<63:56>(v6328)
  t482 = extract<55:48>(v6328)
  t483 = extract<47:40>(v6328)
  t484 = extract<39:32>(v6328)
  t485 = extract<31:24>(v6328)
  t486 = extract<23:16>(v6328)
  t487 = extract<15:8>(v6328)
  t488 = extract<63:56>(v6689)
  t489 = extract<55:48>(v6689)
  t490 = extract<47:40>(v6689)
  t491 = extract<39:32>(v6689)
  t492 = extract<31:24>(v6689)
  t493 = extract<23:16>(v6689)
  t494 = extract<15:8>(v6689)
  t495 = extract<31:0>(v6721)
  t496 = (v6723 & 0x5f416b6c)
  t497 = (extract<31:0>(v6780) & 0x755183fd)
  t498 = (extract<31:0>(v6799) - 0x57d05adb)
  t499 = (extract<31:0>(v6773) + zext<?>(v6808))
  t500 = (v6764 - v6823)
  t501 = (v6814 - (v6787 + zext<?>(v6832)))
  t502 = (v6838 + 0x7aa8c1fe)
  t503 = extract<63:56>(v6940)
  t504 = extract<55:48>(v6940)
  t505 = extract<47:40>(v6940)
  t506 = extract<39:32>(v6940)
  t507 = extract<31:24>(v6940)
  t508 = extract<23:16>(v6940)
  t509 = extract<15:8>(v6940)
  t510 = extract<63:56>(v6993)
  t511 = extract<55:48>(v6993)
  t512 = extract<47:40>(v6993)
  t513 = extract<39:32>(v6993)
  t514 = extract<31:24>(v6993)
  t515 = extract<23:16>(v6993)
  t516 = extract<15:8>(v6993)
  t517 = extract<63:56>(v7127)
  t518 = extract<55:48>(v7127)
  t519 = extract<47:40>(v7127)
  t520 = extract<39:32>(v7127)
  t521 = extract<31:24>(v7127)
  t522 = extract<23:16>(v7127)
  t523 = extract<15:8>(v7127)
  t524 = extract<63:56>(v7204)
  t525 = extract<55:48>(v7204)
  t526 = extract<47:40>(v7204)
  t527 = extract<39:32>(v7204)
  t528 = extract<31:24>(v7204)
  t529 = extract<23:16>(v7204)
  t530 = extract<15:8>(v7204)
  t531 = extract<63:56>(v7237)
  t532 = extract<55:48>(v7237)
  t533 = extract<47:40>(v7237)
  t534 = extract<39:32>(v7237)
  t535 = extract<31:24>(v7237)
  t536 = extract<23:16>(v7237)
  t537 = extract<15:8>(v7237)
  t538 = extract<63:56>(v7182)
  t539 = extract<55:48>(v7182)
  t540 = extract<47:40>(v7182)
  t541 = extract<39:32>(v7182)
  t542 = extract<31:24>(v7182)
  t543 = extract<23:16>(v7182)
  t544 = extract<15:8>(v7182)
  t545 = extract<63:56>(v7409)
  t546 = extract<55:48>(v7409)
  t547 = extract<47:40>(v7409)
  t548 = extract<39:32>(v7409)
  t549 = extract<31:24>(v7409)
  t550 = extract<23:16>(v7409)
  t551 = extract<15:8>(v7409)
  t552 = extract<63:56>(v7490)
  t553 = extract<55:48>(v7490)
  t554 = extract<47:40>(v7490)
  t555 = extract<39:32>(v7490)
  t556 = extract<31:24>(v7490)
  t557 = extract<23:16>(v7490)
  t558 = extract<15:8>(v7490)
  t559 = extract<7:0>(v7773)
  t560 = (0x2 * extract<7:0>(v7773))
  t561 = (0x3 * extract<7:0>(v7773))
  t562 = (0x4 * extract<7:0>(v7773))
  t563 = (0x5 * extract<7:0>(v7773))
  t564 = (0x6 * extract<7:0>(v7773))
  t565 = (0x7 * extract<7:0>(v7773))
  t566 = (0x8 * extract<7:0>(v7773))
  t567 = (0x9 * extract<7:0>(v7773))
  t568 = (0xa * extract<7:0>(v7773))
  t569 = (0xb * extract<7:0>(v7773))
  t570 = (0xc * extract<7:0>(v7773))
  t571 = (0xd * extract<7:0>(v7773))
  t572 = (0xe * extract<7:0>(v7773))
  t573 = (0xf * extract<7:0>(v7773))
  t574 = (0x10 * extract<7:0>(v7773))
  t575 = (0x11 * extract<7:0>(v7773))
  t576 = (0x12 * extract<7:0>(v7773))
  t577 = (0x13 * extract<7:0>(v7773))
  t578 = (0x14 * extract<7:0>(v7773))
  t579 = (0x15 * extract<7:0>(v7773))
  t580 = (0x16 * extract<7:0>(v7773))
  t581 = (0x17 * extract<7:0>(v7773))
  t582 = (0x18 * extract<7:0>(v7773))
  t583 = (0x19 * extract<7:0>(v7773))
  t584 = (0x1a * extract<7:0>(v7773))
  t585 = (0x1b * extract<7:0>(v7773))
  t586 = (0x1c * extract<7:0>(v7773))
  t587 = (0x1d * extract<7:0>(v7773))
  t588 = (0x1e * extract<7:0>(v7773))
  t589 = (0x1f * extract<7:0>(v7773))
  t590 = (0x20 * extract<7:0>(v7773))
  t591 = (0x21 * extract<7:0>(v7773))
  t592 = (0x22 * extract<7:0>(v7773))
  t593 = (0x23 * extract<7:0>(v7773))
  t594 = (0x24 * extract<7:0>(v7773))
  t595 = (0x25 * extract<7:0>(v7773))
  t596 = (0x26 * extract<7:0>(v7773))
  t597 = (0x27 * extract<7:0>(v7773))
  t598 = (0x28 * extract<7:0>(v7773))
  t599 = (0x29 * extract<7:0>(v7773))
  t600 = (0x2a * extract<7:0>(v7773))
  t601 = (0x2b * extract<7:0>(v7773))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411c61ae: mov rax, qword ptr [r12]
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
    rsi = v3173;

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

    // 0x140b2cefd: imul rax, r11
    rax = v3995;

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

    // 0x140b2cff0: imul rax, rdx
    rax = v4315;

    // 0x140b2cff8: imul r8, r11
    r8 = v4113;

    // 0x140b2d01c: mov rbx, rax
    rbx = v4345;

    // 0x140b2d06c: mov rax, rbx
    rax = v4501;

    // 0x140b2d08c: imul rcx, rdx
    rcx = v4547;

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

    // 0x140b2d3de: imul r14, rdi
    r14 = v5541;

    // 0x140b2d3e2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3122;

    // 0x140b2d3ec: mov r8, rsi
    r8 = v5519;

    // 0x140b2d3ef: mov r10, r9
    r10 = v5274;

    // 0x140b2d3f2: sub r10, rbx
    r10 = t87;

    // 0x140b2d3f5: sub r10, r14
    r10 = t88;

    // 0x140b2d3f8: mov rsi, r14
    rsi = v5549;

    // 0x140b2d405: add r10, r9
    r10 = t89;

    // 0x140b2d408: imul r10, rdi
    r10 = v5597;

    // 0x140b2d40c: or rcx, rdx
    rcx = t90;

    // 0x140b2d414: sete cl
    rcx = t91;

    // 0x140b2d417: and ecx, r8d
    rcx = t92;

    // 0x140b2d41a: mov r14, rcx
    r14 = v5621;

    // 0x140b2d42b: mov rdi, r12
    rdi = v5051;

    // 0x140b2d42e: xor rdi, rdx
    rdi = t93;

    // 0x140b2d431: imul rdi, rdx
    rdi = t94;

    // 0x140b2d435: mov rcx, rdi
    rcx = v5652;

    // 0x140b2d438: shr rcx, 0x3c
    rcx = t95;

    // 0x140b2d43c: mov r8, rdi
    r8 = v5652;

    // 0x140b2d43f: shr r8, 0x20
    r8 = t96;

    // 0x140b2d443: shr r8, cl
    r8 = t97;

    // 0x140b2d446: xor r8, rdi
    r8 = t98;

    // 0x140b2d449: imul r8, rdx
    r8 = t99;

    // 0x140b2d44d: xor r8, rax
    r8 = t100;

    // 0x140b2d450: sub r8, rbx
    r8 = t101;

    // 0x140b2d45a: sub r8, rsi
    r8 = t102;

    // 0x140b2d45d: sub r8, r10
    r8 = t103;

    // 0x140b2d46a: add r11, r8
    r11 = t104;

    // 0x140b2d46d: imul r11, r14
    r11 = t105;

    // 0x140b2d471: lea rax, [rsi + r10]
    rax = t106;

    // 0x140b2d47c: add rax, rbx
    rax = t107;

    // 0x140b2d47f: add rax, r11
    rax = t108;

    // 0x140b2d48c: mov rsi, r15
    rsi = v4596;

    // 0x140b2d48f: xor r15, r14
    r15 = t109;

    // 0x140b2d492: imul r15, r14
    r15 = t110;

    // 0x140b2d496: mov rcx, r15
    rcx = v5788;

    // 0x140b2d499: shr rcx, 0x3c
    rcx = t111;

    // 0x140b2d49d: mov r8, r15
    r8 = v5788;

    // 0x140b2d4a0: shr r8, 0x20
    r8 = t112;

    // 0x140b2d4a4: shr r8, cl
    r8 = t113;

    // 0x140b2d4b1: sub r9, rax
    r9 = t114;

    // 0x140b2d4b4: xor r8, r15
    r8 = t115;

    // 0x140b2d4b7: imul r8, r14
    r8 = t116;

    // 0x140b2d4c5: mov r15, rsi
    r15 = v5779;

    // 0x140b2d4c8: xor r15, r14
    r15 = t117;

    // 0x140b2d4cb: imul r15, r14
    r15 = t118;

    // 0x140b2d4cf: mov rcx, r15
    rcx = v5849;

    // 0x140b2d4d2: shr rcx, 0x3c
    rcx = t119;

    // 0x140b2d4d6: mov rdx, r15
    rdx = v5849;

    // 0x140b2d4d9: shr rdx, 0x20
    rdx = t120;

    // 0x140b2d4dd: shr rdx, cl
    rdx = t121;

    // 0x140b2d4e0: xor rdx, r15
    rdx = t122;

    // 0x140b2d4e3: imul rdx, r14
    rdx = t123;

    // 0x140b2d4e7: xor r8, rdx
    r8 = t124;

    // 0x140b2d4f4: mov r13, rsi
    r13 = v5779;

    // 0x140b2d4f7: xor r13, r14
    r13 = t125;

    // 0x140b2d4fa: imul r13, r14
    r13 = t126;

    // 0x140b2d4fe: mov rcx, r13
    rcx = v5907;

    // 0x140b2d501: shr rcx, 0x3c
    rcx = t127;

    // 0x140b2d505: mov r15, r13
    r15 = v5907;

    // 0x140b2d508: shr r15, 0x20
    r15 = t128;

    // 0x140b2d50c: shr r15, cl
    r15 = t129;

    // 0x140b2d519: xor rcx, r8
    rcx = t130;

    // 0x140b2d51c: xor r15, r13
    r15 = t131;

    // 0x140b2d51f: imul r15, r14
    r15 = t132;

    // 0x140b2d523: xor r15, rdx
    r15 = t133;

    // 0x140b2d530: xor r8, r15
    r8 = t134;

    // 0x140b2d533: mov rax, qword ptr [rbp - 0x58]
    rax = v3066;

    // 0x140b2d53a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3171;

    // 0x140b2d549: imul r9, rax
    r9 = v5819;

    // 0x140b2d54d: or r8, rcx
    r8 = t135;

    // 0x140b2d55a: mov rax, qword ptr [rbp - 0x50]
    rax = v3362;

    // 0x140b2d573: mov rax, qword ptr [rbp - 0xf0]
    rax = v3479;

    // 0x140b2d582: sete r13b
    r13 = t136;

    // 0x140b2d597: mov rax, rsi
    rax = v5779;

    // 0x140b2d59a: xor rax, r14
    rax = t137;

    // 0x140b2d59d: imul rax, r14
    rax = t138;

    // 0x140b2d5a1: mov rcx, rax
    rcx = v6067;

    // 0x140b2d5a4: shr rcx, 0x3c
    rcx = t139;

    // 0x140b2d5a8: mov r12, rax
    r12 = v6067;

    // 0x140b2d5ab: shr r12, 0x20
    r12 = t140;

    // 0x140b2d5af: shr r12, cl
    r12 = t141;

    // 0x140b2d5b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4026;

    // 0x140b2d5b9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4317;

    // 0x140b2d5bd: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4569;

    // 0x140b2d5c8: and r13b, dil
    r13 = t142;

    // 0x140b2d5cb: xor r12, rax
    r12 = t143;

    // 0x140b2d5ce: imul r12, r14
    r12 = t144;

    // 0x140b2d5d2: xor r12, rdx
    r12 = t145;

    // 0x140b2d5e7: sete cl
    rcx = t146;

    // 0x140b2d5ea: movzx eax, r13b
    rax = t147;

    // 0x140b2d5ee: and ecx, eax
    rcx = t148;

    // 0x140b2d5f0: mov rdi, rcx
    rdi = v6157;

    // 0x140b2d5fd: xor rsi, rax
    rsi = t149;

    // 0x140b2d600: imul rsi, rax
    rsi = t150;

    // 0x140b2d604: mov rcx, rsi
    rcx = v6175;

    // 0x140b2d607: shr rcx, 0x3c
    rcx = t151;

    // 0x140b2d60b: mov r13, rsi
    r13 = v6175;

    // 0x140b2d60e: shr r13, 0x20
    r13 = t152;

    // 0x140b2d612: shr r13, cl
    r13 = t153;

    // 0x140b2d615: xor r13, rsi
    r13 = t154;

    // 0x140b2d618: imul r13, rax
    r13 = t155;

    // 0x140b2d61c: xor r13, rdx
    r13 = t156;

    // 0x140b2d61f: sub r13, rbx
    r13 = t157;

    // 0x140b2d622: sub r13, qword ptr [rbp - 0x90]
    r13 = t158;

    // 0x140b2d629: sub r13, r10
    r13 = t159;

    // 0x140b2d62c: sub r13, r11
    r13 = t160;

    // 0x140b2d62f: sub r13, r9
    r13 = t161;

    // 0x140b2d63c: add rax, r13
    rax = t162;

    // 0x140b2d63f: add rbx, qword ptr [rbp - 0x30]
    rbx = t163;

    // 0x140b2d643: add rbx, qword ptr [rbp - 0x98]
    rbx = t164;

    // 0x140b2d64a: add rbx, r11
    rbx = t165;

    // 0x140b2d64d: add rbx, r9
    rbx = t166;

    // 0x140b2d65a: add rcx, rbx
    rcx = t167;

    // 0x140b2d65d: imul rax, rdi
    rax = t168;

    // 0x140b2d661: mov r10, rdi
    r10 = v6164;

    // 0x140b2d664: add rcx, rax
    rcx = t169;

    // 0x140b2d667: mov r12, rcx
    r12 = v6320;

    // 0x140b2d678: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5051;

    // 0x140b2d67f: mov rdx, r8
    rdx = v6343;

    // 0x140b2d682: and rdx, rcx
    rdx = t170;

    // 0x140b2d685: add rdx, rdx
    rdx = t171;

    // 0x140b2d688: lea rax, [r8 + rcx]
    rax = t172;

    // 0x140b2d68c: mov rsi, rax
    rsi = v6362;

    // 0x140b2d68f: sub rax, rdx
    rax = t173;

    // 0x140b2d69c: and rsi, rdx
    rsi = t174;

    // 0x140b2d69f: and rax, rdx
    rax = t175;

    // 0x140b2d6a2: mov rdx, r8
    rdx = v6343;

    // 0x140b2d6a5: shr rdx, 0x25
    rdx = t176;

    // 0x140b2d6a9: mov rdi, r8
    rdi = v6343;

    // 0x140b2d6ac: shr rdi, 0x24
    rdi = t177;

    // 0x140b2d6b0: and edi, 0x70f7874
    rdi = t178;

    // 0x140b2d6bb: seta bl
    rbx = t179;

    // 0x140b2d6be: or ebx, edi
    rbx = t180;

    // 0x140b2d6c3: adc edx, 0
    rdx = t181;

    // 0x140b2d6c6: sub edx, ebx
    rdx = t182;

    // 0x140b2d6c8: add edx, 0x787bc3a
    rdx = t183;

    // 0x140b2d6ce: shl rdx, 0x25
    rdx = t184;

    // 0x140b2d6d2: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5012;

    // 0x140b2d6d9: sub rax, r11
    rax = t185;

    // 0x140b2d6dc: add rax, rdx
    rax = t186;

    // 0x140b2d6df: imul rax, qword ptr [rbp - 0x60]
    rax = v6493;

    // 0x140b2d6e4: add r11, rax
    r11 = t187;

    // 0x140b2d6f1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3066;

    // 0x140b2d6f8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x140b2d6fc: sub rsi, r11
    rsi = t188;

    // 0x140b2d6ff: add rsi, rcx
    rsi = t189;

    // 0x140b2d70a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6013;

    // 0x140b2d711: mov rdx, r13
    rdx = v6559;

    // 0x140b2d717: sub rdx, r11
    rdx = t190;

    // 0x140b2d71a: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6570;

    // 0x140b2d71f: mov r14, qword ptr [rbp - 0x18]
    r14 = v5555;

    // 0x140b2d723: or r14, qword ptr [rbp - 8]
    r14 = t191;

    // 0x140b2d727: add rax, rdx
    rax = t192;

    // 0x140b2d72a: neg rax
    rax = t193;

    // 0x140b2d72d: mov rdi, rax
    rdi = v6599;

    // 0x140b2d730: imul rdi, r14
    rdi = t194;

    // 0x140b2d734: sub rsi, rdx
    rsi = t195;

    // 0x140b2d737: sub rsi, rdi
    rsi = t196;

    // 0x140b2d744: add r9, rsi
    r9 = t197;

    // 0x140b2d747: add rdx, r11
    rdx = t198;

    // 0x140b2d74a: sub rax, rdi
    rax = t199;

    // 0x140b2d74d: add rdx, rdi
    rdx = t200;

    // 0x140b2d750: mov r15, qword ptr [rbp - 0x20]
    r15 = v5985;

    // 0x140b2d754: imul r9, r15
    r9 = v6631;

    // 0x140b2d758: sub rax, r9
    rax = t201;

    // 0x140b2d75b: add rdx, r9
    rdx = t202;

    // 0x140b2d75e: imul rax, r10
    rax = t203;

    // 0x140b2d762: add rdx, rax
    rdx = t204;

    // 0x140b2d765: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x140b2d770: mov rsi, r8
    rsi = v6343;

    // 0x140b2d773: mov eax, esi
    rax = t205;

    // 0x140b2d775: and eax, 0x5f416b6c
    rax = t206;

    // 0x140b2d77a: add rax, rax
    rax = t207;

    // 0x140b2d787: add rcx, r8
    rcx = t208;

    // 0x140b2d78a: mov rdx, rcx
    rdx = v6744;

    // 0x140b2d78d: sub rcx, rax
    rcx = t209;

    // 0x140b2d79a: and rdx, r12
    rdx = t210;

    // 0x140b2d79d: mov rax, r8
    rax = v6343;

    // 0x140b2d7a0: shr rax, 0x21
    rax = t211;

    // 0x140b2d7a4: shr rsi, 0x20
    rsi = t212;

    // 0x140b2d7a8: and esi, 0x755183fd
    rsi = t213;

    // 0x140b2d7ae: mov rdi, rsi
    rdi = v6788;

    // 0x140b2d7b1: mov rsi, rdx
    rsi = v6764;

    // 0x140b2d7b4: shr rsi, 2
    rsi = t214;

    // 0x140b2d7be: adc eax, 0
    rax = t215;

    // 0x140b2d7c1: and rcx, r12
    rcx = t216;

    // 0x140b2d7c7: sbb eax, edi
    rax = t217;

    // 0x140b2d7c9: add eax, 0x7aa8c1fe
    rax = t218;

    // 0x140b2d7ce: shl rax, 0x21
    rax = t219;

    // 0x140b2d7d2: or rax, rcx
    rax = t220;

    // 0x140b2d7e6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5025;

    // 0x140b2d7ed: sub rdi, rax
    rdi = t221;

    // 0x140b2d7f8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3233;

    // 0x140b2d7ff: or rcx, r8
    rcx = v6895;

    // 0x140b2d802: or rcx, r15
    rcx = v6663;

    // 0x140b2d805: or rcx, r10
    rcx = t222;

    // 0x140b2d808: mov r15, r10
    r15 = v6318;

    // 0x140b2d80b: or rcx, r14
    rcx = t223;

    // 0x140b2d80e: imul rdi, rcx
    rdi = t224;

    // 0x140b2d812: mov r10, rcx
    r10 = v6927;

    // 0x140b2d815: add rdi, rax
    rdi = t225;

    // 0x140b2d81c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5038;

    // 0x140b2d823: sub rcx, rsi
    rcx = t226;

    // 0x140b2d830: add rdi, rcx
    rdi = t227;

    // 0x140b2d840: imul rdi, r10
    rdi = t228;

    // 0x140b2d844: add r9, rdi
    r9 = t229;

    // 0x140b2d84b: mov rsi, r13
    rsi = v6559;

    // 0x140b2d85f: mov rcx, r12
    rcx = v6762;

    // 0x140b2d882: or r12, r13
    r12 = v7068;

    // 0x140b2d885: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5053;

    // 0x140b2d88c: sub rcx, r12
    rcx = t230;

    // 0x140b2d88f: imul rcx, r10
    rcx = t231;

    // 0x140b2d893: add rcx, r12
    rcx = t232;

    // 0x140b2d89d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3141;

    // 0x140b2d8a4: or rsi, r8
    rsi = v6895;

    // 0x140b2d8a7: or rsi, r15
    rsi = v6925;

    // 0x140b2d8aa: mov rdi, rsi
    rdi = v7155;

    // 0x140b2d8ad: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5779;

    // 0x140b2d8b4: mov rdx, rbx
    rdx = v7164;

    // 0x140b2d8b7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2794;

    // 0x140b2d8bb: sub rdx, rsi
    rdx = v7166;

    // 0x140b2d8be: imul rdx, r10
    rdx = t233;

    // 0x140b2d8c2: add rdx, rsi
    rdx = v7178;

    // 0x140b2d8c5: mov r9, qword ptr [rbp - 0x100]
    r9 = v4501;

    // 0x140b2d8cf: imul rsi, rdi
    rsi = t234;

    // 0x140b2d8d3: add rsi, r9
    rsi = t235;

    // 0x140b2d8dd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5066;

    // 0x140b2d8e4: sub rcx, rax
    rcx = t236;

    // 0x140b2d8e7: imul rcx, r10
    rcx = t237;

    // 0x140b2d8eb: add rcx, rax
    rcx = t238;

    // 0x140b2d8fc: mov r12, r11
    r12 = v6697;

    // 0x140b2d8ff: mov rax, qword ptr [rbp - 0x108]
    rax = v3509;

    // 0x140b2d906: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5079;

    // 0x140b2d90a: sub rax, rcx
    rax = t239;

    // 0x140b2d90d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3878;

    // 0x140b2d911: imul rax, rsi
    rax = v7273;

    // 0x140b2d915: add rcx, rax
    rcx = t240;

    // 0x140b2d918: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6030;

    // 0x140b2d91c: sub rdi, rcx
    rdi = t241;

    // 0x140b2d91f: mov rdx, rcx
    rdx = v7287;

    // 0x140b2d922: mov r8, qword ptr [rbp - 0x28]
    r8 = v5521;

    // 0x140b2d926: imul rdi, r8
    rdi = v7297;

    // 0x140b2d92a: add rax, rdi
    rax = t242;

    // 0x140b2d92d: mov rcx, rbx
    rcx = v7164;

    // 0x140b2d930: sub rcx, rdx
    rcx = t243;

    // 0x140b2d933: sub rcx, rdi
    rcx = t244;

    // 0x140b2d936: add rdi, rdx
    rdi = t245;

    // 0x140b2d939: neg rax
    rax = t246;

    // 0x140b2d93c: imul r14, rax
    r14 = t247;

    // 0x140b2d940: sub rcx, r14
    rcx = t248;

    // 0x140b2d943: sub rax, r14
    rax = t249;

    // 0x140b2d946: add rdi, r14
    rdi = t250;

    // 0x140b2d949: mov r11, qword ptr [rbp - 0x20]
    r11 = v5985;

    // 0x140b2d94d: imul rcx, r11
    rcx = v7359;

    // 0x140b2d951: sub rax, rcx
    rax = t251;

    // 0x140b2d954: add rdi, rcx
    rdi = t252;

    // 0x140b2d957: imul rax, r15
    rax = t253;

    // 0x140b2d95b: add rdi, rax
    rdi = t254;

    // 0x140b2d970: add rax, qword ptr [rbp - 0xf8]
    rax = t255;

    // 0x140b2d977: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5104;

    // 0x140b2d97b: imul rax, rdx
    rax = t256;

    // 0x140b2d97f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5267;

    // 0x140b2d983: sub rcx, rax
    rcx = t257;

    // 0x140b2d990: add rcx, rdi
    rcx = t258;

    // 0x140b2d993: mov rdi, rcx
    rdi = v7456;

    // 0x140b2d996: add rax, qword ptr [rbp - 0x30]
    rax = t259;

    // 0x140b2d9a4: add rcx, rax
    rcx = t260;

    // 0x140b2d9a7: mov r9, qword ptr [rbp - 0x18]
    r9 = v5555;

    // 0x140b2d9ab: imul rdi, r9
    rdi = v7464;

    // 0x140b2d9af: add rcx, rdi
    rcx = t261;

    // 0x140b2d9c4: mov rcx, rdx
    rcx = v7438;

    // 0x140b2d9c7: imul rax, rdx
    rax = t262;

    // 0x140b2d9d5: imul rdx, rcx
    rdx = t263;

    // 0x140b2d9e3: add rcx, rdx
    rcx = t264;

    // 0x140b2d9e6: imul rcx, rsi
    rcx = v7525;

    // 0x140b2d9ea: sub rdx, rcx
    rdx = t265;

    // 0x140b2d9f7: add rsi, rdx
    rsi = t266;

    // 0x140b2d9fa: imul rsi, r8
    rsi = v7547;

    // 0x140b2d9fe: sub rdx, rsi
    rdx = t267;

    // 0x140b2da01: mov rdi, r9
    rdi = v7484;

    // 0x140b2da04: imul rdi, rdx
    rdi = v7559;

    // 0x140b2da08: sub rdx, rdi
    rdx = t268;

    // 0x140b2da0b: mov r10, rdi
    r10 = v7569;

    // 0x140b2da18: add rdi, rdx
    rdi = t269;

    // 0x140b2da1b: imul rdi, qword ptr [rbp - 8]
    rdi = t270;

    // 0x140b2da20: sub rdx, rdi
    rdx = t271;

    // 0x140b2da2d: add r8, rdx
    r8 = t272;

    // 0x140b2da30: imul r8, r11
    r8 = v7607;

    // 0x140b2da34: sub rdx, r8
    rdx = t273;

    // 0x140b2da41: add r9, rdx
    r9 = t274;

    // 0x140b2da44: imul r9, r15
    r9 = t275;

    // 0x140b2da48: add rax, qword ptr [rbp - 0x68]
    rax = t276;

    // 0x140b2da4c: add rax, rcx
    rax = t277;

    // 0x140b2da4f: add rax, rsi
    rax = t278;

    // 0x140b2da52: add rax, r10
    rax = t279;

    // 0x140b2da55: add rax, rdi
    rax = t280;

    // 0x140b2da58: add rax, r8
    rax = t281;

    // 0x140b2da5b: add rax, r9
    rax = t282;

    // 0x140b2da68: add rcx, rax
    rcx = t283;

    // 0x140b2da6b: add rcx, qword ptr [rbp - 0x10]
    rcx = t284;

    // 0x140b2da76: pop rbp
    rbp = v2057;

    // 0x1403af68e: mov rsp, r12
    rsp = v7267;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6689;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6940;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6993;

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
    r9 = v7127;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7204;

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
    rbx = v7237;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7182;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7409;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403af69e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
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
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x140397cf9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411c61bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411c61d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b2cb02: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b2cbca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2921;

    // 0x140b2cc24: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2cc35: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3107;

    // 0x140b2cc48: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1e3f390ca68698af;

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
    *(bytes<0>*)<sym> = 0x1e3f390ca68698b0;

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
    *(bytes<0>*)<sym> = 0x92447b76a7103fa8;

    // 0x140b2cc80: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3203;

    // 0x140b2cc90: cmp r13, rax
    *(bytes<0>*)<sym> = 0x92447b76a7103fa7;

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
    *(uint8_t*)0x7fff001fed2f = 0x28;
    *(uint8_t*)0x7fff001fed2e = 0x55;
    *(uint8_t*)0x7fff001fed2d = 0x23;
    *(uint8_t*)0x7fff001fed2c = 0x98;
    *(uint8_t*)0x7fff001fed2b = 0xc4;
    *(uint8_t*)0x7fff001fed2a = 0x61;
    *(uint8_t*)0x7fff001fed29 = 0x25;
    *(uint64_t*)0x7fff001fed28 = v3509;

    // 0x140b2cdd5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3536;

    // 0x140b2ce08: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3632;

    // 0x140b2ce26: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x55425b7e;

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
    *(uint8_t*)0x7fff001fed59 = 0xed;
    *(uint64_t*)0x7fff001fed58 = v4026;

    // 0x140b2cf1b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4055;

    // 0x140b2cf29: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xc4;
    *(uint8_t*)0x7fff001fedde = 0x11;
    *(uint8_t*)0x7fff001feddd = 0x79;
    *(uint8_t*)0x7fff001feddc = 0x46;
    *(uint8_t*)0x7fff001feddb = 0xbe;
    *(uint8_t*)0x7fff001fedda = 0x4b;
    *(uint8_t*)0x7fff001fedd9 = 0xbb;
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
    *(uint8_t*)0x7fff001fed77 = 0x46;
    *(uint8_t*)0x7fff001fed76 = 0x50;
    *(uint8_t*)0x7fff001fed75 = 0x54;
    *(uint8_t*)0x7fff001fed74 = 0x5b;
    *(uint8_t*)0x7fff001fed73 = 0x62;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v4569;

    // 0x140b2d17b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t369;
    *(uint8_t*)0x7fff001fed3e = t370;
    *(uint8_t*)0x7fff001fed3d = t371;
    *(uint8_t*)0x7fff001fed3c = t372;
    *(uint8_t*)0x7fff001fed3b = t373;
    *(uint8_t*)0x7fff001fed3a = t374;
    *(uint8_t*)0x7fff001fed39 = t375;
    *(uint64_t*)0x7fff001fed38 = v4830;

    // 0x140b2d1d5: cmp rsi, rax
    *(bytes<0>*)<sym> = t376;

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
    *(uint8_t*)0x7fff001fed7f = t377;
    *(uint8_t*)0x7fff001fed7e = t378;
    *(uint8_t*)0x7fff001fed7d = t379;
    *(uint8_t*)0x7fff001fed7c = t380;
    *(uint8_t*)0x7fff001fed7b = t381;
    *(uint8_t*)0x7fff001fed7a = t382;
    *(uint8_t*)0x7fff001fed79 = t383;
    *(uint64_t*)0x7fff001fed78 = v5012;

    // 0x140b2d227: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t384;
    *(uint8_t*)0x7fff001fed6e = t385;
    *(uint8_t*)0x7fff001fed6d = t386;
    *(uint8_t*)0x7fff001fed6c = t387;
    *(uint8_t*)0x7fff001fed6b = t388;
    *(uint8_t*)0x7fff001fed6a = t389;
    *(uint8_t*)0x7fff001fed69 = t390;
    *(uint64_t*)0x7fff001fed68 = v5025;

    // 0x140b2d232: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t391;
    *(uint8_t*)0x7fff001fed66 = t392;
    *(uint8_t*)0x7fff001fed65 = t393;
    *(uint8_t*)0x7fff001fed64 = t394;
    *(uint8_t*)0x7fff001fed63 = t395;
    *(uint8_t*)0x7fff001fed62 = t396;
    *(uint8_t*)0x7fff001fed61 = t397;
    *(uint64_t*)0x7fff001fed60 = v5038;

    // 0x140b2d247: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t398;
    *(uint8_t*)0x7fff001fed56 = t399;
    *(uint8_t*)0x7fff001fed55 = t400;
    *(uint8_t*)0x7fff001fed54 = t401;
    *(uint8_t*)0x7fff001fed53 = t402;
    *(uint8_t*)0x7fff001fed52 = t403;
    *(uint8_t*)0x7fff001fed51 = t404;
    *(uint64_t*)0x7fff001fed50 = v5053;

    // 0x140b2d255: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t405;
    *(uint8_t*)0x7fff001fed4e = t406;
    *(uint8_t*)0x7fff001fed4d = t407;
    *(uint8_t*)0x7fff001fed4c = t408;
    *(uint8_t*)0x7fff001fed4b = t409;
    *(uint8_t*)0x7fff001fed4a = t410;
    *(uint8_t*)0x7fff001fed49 = t411;
    *(uint64_t*)0x7fff001fed48 = v5066;

    // 0x140b2d263: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v5079;

    // 0x140b2d26e: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x42;
    *(uint8_t*)0x7fff001fed11 = 0x5b;
    *(uint8_t*)0x7fff001fed10 = 0x7e;
    *(uint32_t*)0x7fff001fed10 = 0x55425b7e;

    // 0x140b2d271: and r8d, r14d
    *(bytes<0>*)<sym> = t419;

    // 0x140b2d274: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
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
    *(uint8_t*)0x7fff001fed8f = t427;
    *(uint8_t*)0x7fff001fed8e = t428;
    *(uint8_t*)0x7fff001fed8d = t429;
    *(uint8_t*)0x7fff001fed8c = t430;
    *(uint8_t*)0x7fff001fed8b = t431;
    *(uint8_t*)0x7fff001fed8a = t432;
    *(uint8_t*)0x7fff001fed89 = t433;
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

    // 0x140b2d417: and ecx, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x140b2d41d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t435;
    *(uint8_t*)0x7fff001fee2e = t436;
    *(uint8_t*)0x7fff001fee2d = t437;
    *(uint8_t*)0x7fff001fee2c = t438;
    *(uint8_t*)0x7fff001fee2b = t439;
    *(uint8_t*)0x7fff001fee2a = t440;
    *(uint8_t*)0x7fff001fee29 = t441;
    *(uint64_t*)0x7fff001fee28 = v5621;

    // 0x140b2d453: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v5593;

    // 0x140b2d475: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v5748;

    // 0x140b2d545: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5985;

    // 0x140b2d562: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x55;
    *(uint8_t*)0x7fff001fed92 = 0x42;
    *(uint8_t*)0x7fff001fed91 = 0x5b;
    *(uint64_t*)0x7fff001fed90 = v6013;

    // 0x140b2d57e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x55;
    *(uint8_t*)0x7fff001fede2 = 0x42;
    *(uint8_t*)0x7fff001fede1 = 0x5b;
    *(uint64_t*)0x7fff001fede0 = v6030;

    // 0x140b2d590: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t456;
    *(uint8_t*)0x7fff001fed86 = t457;
    *(uint8_t*)0x7fff001fed85 = t458;
    *(uint8_t*)0x7fff001fed84 = t459;
    *(uint8_t*)0x7fff001fed83 = t460;
    *(uint8_t*)0x7fff001fed82 = t461;
    *(uint8_t*)0x7fff001fed81 = t462;
    *(uint64_t*)0x7fff001fed80 = v5779;

    // 0x140b2d5c4: mov qword ptr [r8 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v6100;

    // 0x140b2d5df: cmp r12, rax
    *(bytes<0>*)<sym> = t463;

    // 0x140b2d5ea: movzx eax, r13b
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x140b2d5ee: and ecx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x140b2d66a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v6320;

    // 0x140b2d6b0: and edi, 0x70f7874
    *(bytes<0>*)<sym> = t474;

    // 0x140b2d6b8: cmp rax, rsi
    *(bytes<0>*)<sym> = t475;

    // 0x140b2d6be: or ebx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x140b2d6c0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x140b2d6c3: adc edx, 0
    *(bytes<0>*)<sym> = t478;

    // 0x140b2d6c6: sub edx, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x140b2d6c8: add edx, 0x787bc3a
    *(bytes<0>*)<sym> = t480;

    // 0x140b2d769: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v6328;

    // 0x140b2d76c: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v6689;

    // 0x140b2d773: mov eax, esi
    *(bytes<0>*)<sym> = t495;

    // 0x140b2d775: and eax, 0x5f416b6c
    *(bytes<0>*)<sym> = t496;

    // 0x140b2d7a8: and esi, 0x755183fd
    *(bytes<0>*)<sym> = t497;

    // 0x140b2d7b8: cmp esi, 0x57d05adb
    *(bytes<0>*)<sym> = t498;

    // 0x140b2d7be: adc eax, 0
    *(bytes<0>*)<sym> = t499;

    // 0x140b2d7c4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t500;

    // 0x140b2d7c7: sbb eax, edi
    *(bytes<0>*)<sym> = t501;

    // 0x140b2d7c9: add eax, 0x7aa8c1fe
    *(bytes<0>*)<sym> = t502;

    // 0x140b2d818: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
    *(uint64_t*)0x7fff001fee70 = v6940;

    // 0x140b2d847: mov qword ptr [r11 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t510;
    *(uint8_t*)0x7fff001fee96 = t511;
    *(uint8_t*)0x7fff001fee95 = t512;
    *(uint8_t*)0x7fff001fee94 = t513;
    *(uint8_t*)0x7fff001fee93 = t514;
    *(uint8_t*)0x7fff001fee92 = t515;
    *(uint8_t*)0x7fff001fee91 = t516;
    *(uint64_t*)0x7fff001fee90 = v6993;

    // 0x140b2d868: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfffffffe55425b7e;

    // 0x140b2d875: cmp r9, r13
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140b2d896: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v7127;

    // 0x140b2d8d6: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t524;
    *(uint8_t*)0x7fff001fef36 = t525;
    *(uint8_t*)0x7fff001fef35 = t526;
    *(uint8_t*)0x7fff001fef34 = t527;
    *(uint8_t*)0x7fff001fef33 = t528;
    *(uint8_t*)0x7fff001fef32 = t529;
    *(uint8_t*)0x7fff001fef31 = t530;
    *(uint64_t*)0x7fff001fef30 = v7204;

    // 0x140b2d8ee: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t531;
    *(uint8_t*)0x7fff001fef96 = t532;
    *(uint8_t*)0x7fff001fef95 = t533;
    *(uint8_t*)0x7fff001fef94 = t534;
    *(uint8_t*)0x7fff001fef93 = t535;
    *(uint8_t*)0x7fff001fef92 = t536;
    *(uint8_t*)0x7fff001fef91 = t537;
    *(uint64_t*)0x7fff001fef90 = v7237;

    // 0x140b2d8f5: mov qword ptr [r11 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v7182;

    // 0x140b2d95e: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v7409;

    // 0x140b2d9b2: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t552;
    *(uint8_t*)0x7fff001fefde = t553;
    *(uint8_t*)0x7fff001fefdd = t554;
    *(uint8_t*)0x7fff001fefdc = t555;
    *(uint8_t*)0x7fff001fefdb = t556;
    *(uint8_t*)0x7fff001fefda = t557;
    *(uint8_t*)0x7fff001fefd9 = t558;
    *(uint64_t*)0x7fff001fefd8 = v7490;

    // 0x1403af691: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x1403af696;

    // 0x1403af69e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x1403af6a2;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t559;
    *(uint8_t*)0x4650545b62921b7e = t559;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t560;
    *(uint8_t*)0x4650545b62921b7e = t560;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t561;
    *(uint8_t*)0x4650545b62921b7e = t561;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t562;
    *(uint8_t*)0x4650545b62921b7e = t562;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t563;
    *(uint8_t*)0x4650545b62921b7e = t563;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t564;
    *(uint8_t*)0x4650545b62921b7e = t564;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t565;
    *(uint8_t*)0x4650545b62921b7e = t565;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t566;
    *(uint8_t*)0x4650545b62921b7e = t566;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t567;
    *(uint8_t*)0x4650545b62921b7e = t567;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t568;
    *(uint8_t*)0x4650545b62921b7e = t568;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t569;
    *(uint8_t*)0x4650545b62921b7e = t569;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t570;
    *(uint8_t*)0x4650545b62921b7e = t570;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t571;
    *(uint8_t*)0x4650545b62921b7e = t571;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t572;
    *(uint8_t*)0x4650545b62921b7e = t572;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t573;
    *(uint8_t*)0x4650545b62921b7e = t573;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t574;
    *(uint8_t*)0x4650545b62921b7e = t574;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t575;
    *(uint8_t*)0x4650545b62921b7e = t575;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t576;
    *(uint8_t*)0x4650545b62921b7e = t576;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t577;
    *(uint8_t*)0x4650545b62921b7e = t577;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t578;
    *(uint8_t*)0x4650545b62921b7e = t578;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t579;
    *(uint8_t*)0x4650545b62921b7e = t579;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t580;
    *(uint8_t*)0x4650545b62921b7e = t580;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t581;
    *(uint8_t*)0x4650545b62921b7e = t581;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t582;
    *(uint8_t*)0x4650545b62921b7e = t582;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t583;
    *(uint8_t*)0x4650545b62921b7e = t583;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t584;
    *(uint8_t*)0x4650545b62921b7e = t584;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t585;
    *(uint8_t*)0x4650545b62921b7e = t585;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t586;
    *(uint8_t*)0x4650545b62921b7e = t586;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t587;
    *(uint8_t*)0x4650545b62921b7e = t587;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t588;
    *(uint8_t*)0x4650545b62921b7e = t588;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t589;
    *(uint8_t*)0x4650545b62921b7e = t589;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t590;
    *(uint8_t*)0x4650545b62921b7e = t590;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t591;
    *(uint8_t*)0x4650545b62921b7e = t591;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t592;
    *(uint8_t*)0x4650545b62921b7e = t592;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t593;
    *(uint8_t*)0x4650545b62921b7e = t593;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t594;
    *(uint8_t*)0x4650545b62921b7e = t594;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t595;
    *(uint8_t*)0x4650545b62921b7e = t595;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t596;
    *(uint8_t*)0x4650545b62921b7e = t596;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t597;
    *(uint8_t*)0x4650545b62921b7e = t597;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t598;
    *(uint8_t*)0x4650545b62921b7e = t598;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t599;
    *(uint8_t*)0x4650545b62921b7e = t599;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t600;
    *(uint8_t*)0x4650545b62921b7e = t600;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t601;
    *(uint8_t*)0x4650545b62921b7e = t601;
```
