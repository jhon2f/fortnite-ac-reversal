# Devirtualized pseudocode — chain bdll_1803cb239

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb239` |
| seed | `0x4a0e2c6d1f9f962e` |
| insns_emulated | `4000` |
| expected_insns | `723` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e30461cb5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1718 |
| raw mem_writes | 6527 |
| stmts after lifting | 4233 |
| constant-only writes before fold | 2360 |
| constant-only writes after fold  | 2360 |
| byte-stores coalesced | 239 |
| stmts killed by DCE | 1739 |
| CSE duplicate RHS avoided | 141 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e30461cb7
```

## CSE common sub-expressions

```
    t1 = (v3359 + v2055)
    t2 = (v4585 ^ v4581)
    t3 = (v4587 * v4581)
    t4 = (v4598 >> 0x3c)
    t5 = (v4607 >> 0x20)
    t6 = (v4609 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
    t7 = (v4616 ^ v4594)
    t8 = (v4632 ^ v4630)
    t9 = (v4634 * v4630)
   t10 = (v4645 >> 0x3c)
   t11 = (v4654 >> 0x20)
   t12 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t13 = (v4623 * v4581)
   t14 = (v4663 ^ v4641)
   t15 = (v4674 * v4630)
   t16 = (v4681 ^ v4670)
   t17 = (v4694 ^ v4692)
   t18 = (v4696 * v4692)
   t19 = (v4707 >> 0x3c)
   t20 = (v4716 >> 0x20)
   t21 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t22 = (v4732 ^ v4685)
   t23 = (v4725 ^ v4703)
   t24 = (v4741 * v4692)
   t25 = (v4748 ^ v4670)
   t26 = (v4759 ^ v4752)
   t27 = (v4761 | v4734)
   t28 = concat(extract<63:8>(v4820), ((v4825 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4820), 0x0)
   t30 = (v4838 ^ v4836)
   t31 = (v4840 * v4836)
   t32 = (v4851 >> 0x3c)
   t33 = (v4860 >> 0x20)
   t34 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t35 = (v4869 ^ v4847)
   t36 = (v4876 * v4836)
   t37 = (v4883 ^ v4670)
   t38 = concat(0x0, ((v4902 == 1) ? 0x1 : 0x0))
   t39 = (v4583 ^ v4919)
   t40 = (v4921 * v4919)
   t41 = (v4932 >> 0x3c)
   t42 = (v4941 >> 0x20)
   t43 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t44 = (v4950 ^ v4928)
   t45 = (v4957 * v4919)
   t46 = (v4964 ^ v4670)
   t47 = (v5007 + v4999)
   t48 = concat(extract<63:8>(v4820), 0x1)
   t49 = (v5315 - v5319)
   t50 = (v5317 - v5379)
   t51 = (v5343 - v5393)
   t52 = (v5575 - v5393)
   t53 = (v5577 + v5568)
   t54 = (v5617 + v5609)
   t55 = (v5688 + v3363)
   t56 = (v5715 + v5748)
   t57 = (v5848 - v5841)
   t58 = (v5858 + v5850)
   t59 = (v5870 + v5878)
   t60 = (v6450 * v6448)
   t61 = (v6456 >> 0x20)
   t62 = (v6465 >> 0x3c)
   t63 = (v6458 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
   t64 = (v6474 ^ v6452)
   t65 = (v6481 * v6448)
   t66 = (v6488 ^ v6348)
   t67 = (v6499 * v6492)
   t68 = (v6505 ^ v6501)
   t69 = (v6514 * v6492)
   t70 = (v6520 ^ v6516)
   t71 = (v6529 * v6492)
   t72 = (v6535 ^ v6531)
   t73 = (v6544 * v6492)
   t74 = (v6550 ^ v6546)
   t75 = extract<63:0>(bvudiv(0x0, zext<?>(v6537)))
   t76 = extract<63:0>(bvurem(0x0, zext<?>(v6537)))
   t77 = (v6608 >> (zext<64>(extract<7:0>(v6507)) & 0x3f))
   t78 = zext<?>(v6692)
   t79 = (v7705 ^ v7703)
   t80 = (v7707 * v7703)
   t81 = (v7718 >> 0x3c)
   t82 = (v7727 >> 0x20)
   t83 = (v7729 >> (zext<64>(extract<7:0>(v7720)) & 0x3f))
   t84 = (v7745 ^ v7743)
   t85 = (v7747 * v7743)
   t86 = (v7758 >> 0x3c)
   t87 = (v7767 >> 0x20)
   t88 = (v7769 >> (zext<64>(extract<7:0>(v7760)) & 0x3f))
   t89 = (v7736 ^ v7714)
   t90 = (v7783 * v7703)
   t91 = (v7776 ^ v7754)
   t92 = (v7794 * v7743)
   t93 = (v7801 ^ v7790)
   t94 = (v7812 ^ v7805)
   t95 = (v7823 ^ v7821)
   t96 = (v7825 * v7821)
   t97 = (v7836 >> 0x3c)
   t98 = (v7845 >> 0x20)
   t99 = (v7847 >> (zext<64>(extract<7:0>(v7838)) & 0x3f))
  t100 = (v7854 ^ v7832)
  t101 = (v7861 * v7821)
  t102 = (v7868 ^ v7790)
  t103 = (v7879 ^ v7872)
  t104 = (v7881 | v7814)
  t105 = concat(0x0, ((v7900 == 1) ? 0x1 : 0x0))
  t106 = (v7906 ^ v7904)
  t107 = (v7919 * v7904)
  t108 = (v7930 >> 0x3c)
  t109 = (v7939 >> 0x20)
  t110 = (v7941 >> (zext<64>(extract<7:0>(v7932)) & 0x3f))
  t111 = (v7948 ^ v7926)
  t112 = (v7955 * v7904)
  t113 = (v7962 ^ v7790)
  t114 = concat(0x0, ((v7981 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v7987)
  t116 = (v8366 ^ v8364)
  t117 = (v8368 * v8364)
  t118 = (v8379 >> 0x3c)
  t119 = (v8388 >> 0x20)
  t120 = (v8390 >> (zext<64>(extract<7:0>(v8381)) & 0x3f))
  t121 = (v8397 ^ v8375)
  t122 = (v8404 * v8364)
  t123 = (v8411 ^ v7790)
  t124 = (v8437 ^ v8435)
  t125 = (v8439 * v8435)
  t126 = (v8450 >> 0x3c)
  t127 = (v8459 >> 0x20)
  t128 = (v8461 >> (zext<64>(extract<7:0>(v8452)) & 0x3f))
  t129 = (v8468 ^ v8446)
  t130 = (v8484 ^ v8482)
  t131 = (v8486 * v8482)
  t132 = (v8497 >> 0x3c)
  t133 = (v8506 >> 0x20)
  t134 = (v8508 >> (zext<64>(extract<7:0>(v8499)) & 0x3f))
  t135 = (v8475 * v8435)
  t136 = (v8515 ^ v8493)
  t137 = (v8526 * v8482)
  t138 = (v8533 ^ v8522)
  t139 = (v8546 ^ v8544)
  t140 = (v8548 * v8544)
  t141 = (v8559 >> 0x3c)
  t142 = (v8568 >> 0x20)
  t143 = (v8570 >> (zext<64>(extract<7:0>(v8561)) & 0x3f))
  t144 = (v8584 ^ v8537)
  t145 = (v8577 ^ v8555)
  t146 = (v8593 * v8544)
  t147 = (v8600 ^ v8522)
  t148 = (v8611 ^ v8604)
  t149 = (v8641 + v8622)
  t150 = (v8662 * v8664)
  t151 = (v8666 + v6829)
  t152 = (v8757 + v8415)
  t153 = (v8759 * v8664)
  t154 = (v8817 - v8767)
  t155 = (v8613 | v8586)
  t156 = concat(extract<63:8>(v8831), ((v8836 == 1) ? 0x1 : 0x0))
  t157 = (v8842 ^ v8840)
  t158 = (v8855 * v8840)
  t159 = (v8866 >> 0x3c)
  t160 = (v8875 >> 0x20)
  t161 = (v8877 >> (zext<64>(extract<7:0>(v8868)) & 0x3f))
  t162 = (v8884 ^ v8862)
  t163 = (v8891 * v8840)
  t164 = (v8898 ^ v8522)
  t165 = concat(0x0, ((v8931 == 1) ? 0x1 : 0x0))
  t166 = (v8941 ^ v8939)
  t167 = (v8943 * v8939)
  t168 = (v8954 >> 0x3c)
  t169 = (v8963 >> 0x20)
  t170 = (v8965 >> (zext<64>(extract<7:0>(v8956)) & 0x3f))
  t171 = (v8972 ^ v8950)
  t172 = (v8999 * v8939)
  t173 = (v9006 ^ v8522)
  t174 = (v9010 - v9017)
  t175 = (v9077 + v9025)
  t176 = (v9360 - v9332)
  t177 = (v9407 - v9405)
  t178 = (v9429 - v9421)
  t179 = (v9443 ^ v9439)
  t180 = (v9445 * v9439)
  t181 = (v9456 >> 0x3c)
  t182 = (v9465 >> 0x20)
  t183 = (v9467 >> (zext<64>(extract<7:0>(v9458)) & 0x3f))
  t184 = (v9474 ^ v9452)
  t185 = (v9490 ^ v9488)
  t186 = (v9494 * v9488)
  t187 = (v9505 >> 0x3c)
  t188 = (v9514 >> 0x20)
  t189 = (v9516 >> (zext<64>(extract<7:0>(v9507)) & 0x3f))
  t190 = (v9481 * v9439)
  t191 = (v9523 ^ v9501)
  t192 = (v9534 * v9488)
  t193 = (v9530 ^ v9541)
  t194 = concat(0x0, ((v9613 == 1) ? 0x1 : 0x0))
  t195 = (v9636 ^ v9632)
  t196 = (v9638 * v9632)
  t197 = (v9649 >> 0x3c)
  t198 = (v9660 >> 0x20)
  t199 = (v9662 >> (zext<64>(extract<7:0>(v9651)) & 0x3f))
  t200 = zext<?>(v9754)
  t201 = (v9669 ^ v9645)
  t202 = (v9873 * v9632)
  t203 = (v9880 ^ v9541)
  t204 = concat(extract<63:8>(v9884), ((v9899 == 1) ? 0x1 : 0x0))
  t205 = (v9909 ^ v9907)
  t206 = (v9911 * v9907)
  t207 = (v9922 >> 0x3c)
  t208 = (v9931 >> 0x20)
  t209 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t210 = (v9940 ^ v9918)
  t211 = (v9979 * v9907)
  t212 = zext<?>(v9992)
  t213 = concat(extract<63:8>(v9993), (((v9613 == 1) ? 0x1 : 0x0) & ((v9899 == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:8>(v9993), 0x0)
  t215 = (v9986 ^ v9541)
  t216 = concat(0x0, ((v10031 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v10035)
  t218 = (v9634 ^ v10045)
  t219 = (v10047 * v10045)
  t220 = (v10058 >> 0x3c)
  t221 = (v10067 >> 0x20)
  t222 = (v10069 >> (zext<64>(extract<7:0>(v10060)) & 0x3f))
  t223 = (v10076 ^ v10054)
  t224 = (v10100 * v10045)
  t225 = (v10107 ^ v9541)
  t226 = (v10111 - v9332)
  t227 = (v10150 + v10142)
  t228 = (v9332 + v9689)
  t229 = (v10192 + v10184)
  t230 = (v10247 - v10240)
  t231 = (v10257 + v10249)
  t232 = (v10287 + v10342)
  t233 = (v10389 - v10387)
  t234 = (v10391 - v10380)
  t235 = (v10409 + v10407)
  t236 = (v10429 + v10437)
  t237 = (v10460 - v10462)
  t238 = (v10472 * v10464)
  t239 = (v10462 + v10474)
  t240 = (v10486 - v10478)
  t241 = (v10464 - v10500)
  t242 = (v10544 - v10478)
  t243 = (v10546 + v10518)
  t244 = (v10612 + v10604)
  t245 = (v10683 - v10687)
  t246 = (v10685 - v10542)
  t247 = (v10728 + v10736)
  t248 = (v10715 + v10753)
  t249 = (v10736 - v10757)
  t250 = (v10711 + v10765)
  t251 = (v10738 - v10785)
  t252 = (v11123 + v11107)
  t253 = (v10785 + v10542)
  t254 = (v11185 + v11177)
  t255 = (v11220 + v8433)
  t256 = (v11232 - v11230)
  t257 = (v11222 - v11230)
  t258 = (v11252 + v11260)
  t259 = (v11256 + v11260)
  t260 = (v11309 * v11311)
  t261 = (v11331 >> 0x1a)
  t262 = zext<?>(v11340)
  t263 = zext<?>(v11348)
  t264 = zext<?>(v11351)
  t265 = zext<?>(v11359)
  t266 = zext<?>(v11367)
  t267 = zext<?>(v11375)
  t268 = zext<?>(v11378)
  t269 = zext<?>(v11386)
  t270 = zext<?>(v11394)
  t271 = zext<?>(v11397)
  t272 = zext<?>(v11405)
  t273 = zext<?>(v11413)
  t274 = zext<?>(v11434)
  t275 = zext<?>(v11450)
  t276 = zext<?>(v11461)
  t277 = zext<?>(v11469)
  t278 = (v11490 << 0x1b)
  t279 = zext<?>(v11523)
  t280 = zext<?>(v11533)
  t281 = zext<?>(v11541)
  t282 = zext<?>(v11558)
  t283 = concat(extract<63:16>(v11559), (extract<15:0>(v11558) + zext<?>(v11593)))
  t284 = zext<?>(v11607)
  t285 = (v11608 << 0x36)
  t286 = zext<?>(v11630)
  t287 = (v11516 & v11639)
  t288 = (v11641 | v11616)
  t289 = (v11655 & v11648)
  t290 = (v11648 >> 0x26)
  t291 = (v11673 * v11671)
  t292 = extract<127:64>((zext<?>(v11673) * 0x638d4c000000000))
  t293 = zext<?>(v11684)
  t294 = zext<?>(v11689)
  t295 = (v11700 * v11698)
  t296 = extract<127:64>((zext<?>(v11700) * 0xa824216d5818e353))
  t297 = zext<?>(v11707)
  t298 = (v11702 + v11680)
  t299 = zext<?>(v11724)
  t300 = zext<?>(v11733)
  t301 = zext<?>(v11736)
  t302 = zext<?>(v11746)
  t303 = zext<?>(v11749)
  t304 = zext<?>(v11757)
  t305 = zext<?>(v11766)
  t306 = zext<?>(v11775)
  t307 = zext<?>(v11783)
  t308 = zext<?>(v11792)
  t309 = zext<?>(v11795)
  t310 = zext<?>(v11804)
  t311 = (v11812 >> 0x1b)
  t312 = zext<?>(v11821)
  t313 = zext<?>(v11824)
  t314 = (v11832 >> 0x1a)
  t315 = zext<?>(v11841)
  t316 = concat(0x0, (((~(v11858) & ~(v11862)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v11874)
  t318 = zext<?>(v11902)
  t319 = zext<?>(v11911)
  t320 = (v11912 << 0x1b)
  t321 = (v11922 | v11805)
  t322 = zext<?>(v11936)
  t323 = (v11944 >> 0x36)
  t324 = zext<?>(v11953)
  t325 = zext<?>(v11961)
  t326 = zext<?>(v11969)
  t327 = (v11716 >> 0x35)
  t328 = zext<?>(v11984)
  t329 = concat(0x0, (((~(v12001) & ~(v12005)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v12009)
  t331 = zext<?>(v12017)
  t332 = concat(0x0, ((v12038 == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v12042)
  t334 = zext<?>(v12050)
  t335 = zext<?>(v12058)
  t336 = concat(extract<63:16>(v11954), (extract<15:0>(v11953) + zext<?>(v12069)))
  t337 = zext<?>(v12187)
  t338 = (v11929 & v11639)
  t339 = zext<?>(v12203)
  t340 = (v12204 << 0x36)
  t341 = (v12196 | v12212)
  t342 = (v12239 * v11329)
  t343 = (v12241 - v12219)
  t344 = (v12265 - v12267)
  t345 = (v12291 - v12257)
  t346 = (v12297 - v12257)
  t347 = (v11887 - v12257)
  t348 = (v12331 - v12257)
  t349 = zext<?>(v12496)
  t350 = concat(extract<63:8>(v12497), (((v10031 == 1) ? 0x1 : 0x0) & ((v9899 == 1) ? 0x1 : 0x0)))
  t351 = concat(extract<63:8>(v12497), 0x0)
  t352 = (v12579 + v12577)
  t353 = (v12583 - v12581)
  t354 = (v12607 - v12605)
  t355 = (v12625 + v12617)
  t356 = (v12679 * v7988)
  t357 = (v12685 + v12681)
  t358 = (v12707 + v12699)
  t359 = (v12729 + v12721)
  t360 = (v12751 + v12743)
  t361 = (v12773 + v12765)
  t362 = (v12795 + v12787)
  t363 = (v12857 + v12849)
  t364 = (v12859 + v12077)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2056)
  t380 = extract<55:48>(v2056)
  t381 = extract<47:40>(v2056)
  t382 = extract<39:32>(v2056)
  t383 = extract<31:24>(v2056)
  t384 = extract<23:16>(v2056)
  t385 = extract<15:8>(v2056)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2055)
  t401 = extract<55:48>(v2055)
  t402 = extract<47:40>(v2055)
  t403 = extract<39:32>(v2055)
  t404 = extract<31:24>(v2055)
  t405 = extract<23:16>(v2055)
  t406 = extract<15:8>(v2055)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2247)
  t422 = extract<55:48>(v2247)
  t423 = extract<47:40>(v2247)
  t424 = extract<39:32>(v2247)
  t425 = extract<31:24>(v2247)
  t426 = extract<23:16>(v2247)
  t427 = extract<15:8>(v2247)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v3363)
  t450 = extract<55:48>(v3363)
  t451 = extract<47:40>(v3363)
  t452 = extract<39:32>(v3363)
  t453 = extract<31:24>(v3363)
  t454 = extract<23:16>(v3363)
  t455 = extract<15:8>(v3363)
  t456 = extract<63:56>(v3852)
  t457 = extract<55:48>(v3852)
  t458 = extract<47:40>(v3852)
  t459 = extract<39:32>(v3852)
  t460 = extract<31:24>(v3852)
  t461 = extract<23:16>(v3852)
  t462 = extract<15:8>(v3852)
  t463 = extract<63:56>(v3865)
  t464 = extract<55:48>(v3865)
  t465 = extract<47:40>(v3865)
  t466 = extract<39:32>(v3865)
  t467 = extract<31:24>(v3865)
  t468 = extract<23:16>(v3865)
  t469 = extract<15:8>(v3865)
  t470 = extract<63:56>(v3878)
  t471 = extract<55:48>(v3878)
  t472 = extract<47:40>(v3878)
  t473 = extract<39:32>(v3878)
  t474 = extract<31:24>(v3878)
  t475 = extract<23:16>(v3878)
  t476 = extract<15:8>(v3878)
  t477 = extract<63:56>(v3904)
  t478 = extract<55:48>(v3904)
  t479 = extract<47:40>(v3904)
  t480 = extract<39:32>(v3904)
  t481 = extract<31:24>(v3904)
  t482 = extract<23:16>(v3904)
  t483 = extract<15:8>(v3904)
  t484 = extract<63:56>(v3917)
  t485 = extract<55:48>(v3917)
  t486 = extract<47:40>(v3917)
  t487 = extract<39:32>(v3917)
  t488 = extract<31:24>(v3917)
  t489 = extract<23:16>(v3917)
  t490 = extract<15:8>(v3917)
  t491 = (v4887 - v4894)
  t492 = extract<63:56>(v5229)
  t493 = extract<55:48>(v5229)
  t494 = extract<47:40>(v5229)
  t495 = extract<39:32>(v5229)
  t496 = extract<31:24>(v5229)
  t497 = extract<23:16>(v5229)
  t498 = extract<15:8>(v5229)
  t499 = extract<63:56>(v5669)
  t500 = extract<55:48>(v5669)
  t501 = extract<47:40>(v5669)
  t502 = extract<39:32>(v5669)
  t503 = extract<31:24>(v5669)
  t504 = extract<23:16>(v5669)
  t505 = extract<15:8>(v5669)
  t506 = extract<63:56>(v5754)
  t507 = extract<55:48>(v5754)
  t508 = extract<47:40>(v5754)
  t509 = extract<39:32>(v5754)
  t510 = extract<31:24>(v5754)
  t511 = extract<23:16>(v5754)
  t512 = extract<15:8>(v5754)
  t513 = extract<63:56>(v5882)
  t514 = extract<55:48>(v5882)
  t515 = extract<47:40>(v5882)
  t516 = extract<39:32>(v5882)
  t517 = extract<31:24>(v5882)
  t518 = extract<23:16>(v5882)
  t519 = extract<15:8>(v5882)
  t520 = extract<63:56>(v6374)
  t521 = extract<55:48>(v6374)
  t522 = extract<47:40>(v6374)
  t523 = extract<39:32>(v6374)
  t524 = extract<31:24>(v6374)
  t525 = extract<23:16>(v6374)
  t526 = extract<15:8>(v6374)
  t527 = extract<63:56>(v6332)
  t528 = extract<55:48>(v6332)
  t529 = extract<47:40>(v6332)
  t530 = extract<39:32>(v6332)
  t531 = extract<31:24>(v6332)
  t532 = extract<23:16>(v6332)
  t533 = extract<15:8>(v6332)
  t534 = extract<63:56>(v6366)
  t535 = extract<55:48>(v6366)
  t536 = extract<47:40>(v6366)
  t537 = extract<39:32>(v6366)
  t538 = extract<31:24>(v6366)
  t539 = extract<23:16>(v6366)
  t540 = extract<15:8>(v6366)
  t541 = (v6522 & v6507)
  t542 = (v6522 - v6552)
  t543 = extract<63:56>(v6646)
  t544 = extract<55:48>(v6646)
  t545 = extract<47:40>(v6646)
  t546 = extract<39:32>(v6646)
  t547 = extract<31:24>(v6646)
  t548 = extract<23:16>(v6646)
  t549 = extract<15:8>(v6646)
  t550 = extract<63:56>(bvurem(0x0, zext<?>(v6537)))
  t551 = extract<55:48>(bvurem(0x0, zext<?>(v6537)))
  t552 = extract<47:40>(bvurem(0x0, zext<?>(v6537)))
  t553 = extract<39:32>(bvurem(0x0, zext<?>(v6537)))
  t554 = extract<31:24>(bvurem(0x0, zext<?>(v6537)))
  t555 = extract<23:16>(bvurem(0x0, zext<?>(v6537)))
  t556 = extract<15:8>(bvurem(0x0, zext<?>(v6537)))
  t557 = extract<63:56>(zext<?>(v6692))
  t558 = extract<55:48>(zext<?>(v6692))
  t559 = extract<47:40>(zext<?>(v6692))
  t560 = extract<39:32>(zext<?>(v6692))
  t561 = extract<31:24>(zext<?>(v6692))
  t562 = extract<23:16>(zext<?>(v6692))
  t563 = extract<15:8>(v6692)
  t564 = extract<63:56>(v6704)
  t565 = extract<55:48>(v6704)
  t566 = extract<47:40>(v6704)
  t567 = extract<39:32>(v6704)
  t568 = extract<31:24>(v6704)
  t569 = extract<23:16>(v6704)
  t570 = extract<63:56>(v6643)
  t571 = extract<55:48>(v6643)
  t572 = extract<47:40>(v6643)
  t573 = extract<39:32>(v6643)
  t574 = extract<31:24>(v6643)
  t575 = extract<23:16>(v6643)
  t576 = extract<15:8>(v6643)
  t577 = extract<63:56>(v6507)
  t578 = extract<55:48>(v6507)
  t579 = extract<47:40>(v6507)
  t580 = extract<39:32>(v6507)
  t581 = extract<31:24>(v6507)
  t582 = extract<23:16>(v6507)
  t583 = extract<15:8>(v6507)
  t584 = extract<63:56>(v6537)
  t585 = extract<55:48>(v6537)
  t586 = extract<47:40>(v6537)
  t587 = extract<39:32>(v6537)
  t588 = extract<31:24>(v6537)
  t589 = extract<23:16>(v6537)
  t590 = extract<15:8>(v6537)
  t591 = extract<63:56>(v6354)
  t592 = extract<55:48>(v6354)
  t593 = extract<47:40>(v6354)
  t594 = extract<39:32>(v6354)
  t595 = extract<31:24>(v6354)
  t596 = extract<23:16>(v6354)
  t597 = extract<15:8>(v6354)
  t598 = extract<63:56>(v6358)
  t599 = extract<55:48>(v6358)
  t600 = extract<47:40>(v6358)
  t601 = extract<39:32>(v6358)
  t602 = extract<31:24>(v6358)
  t603 = extract<23:16>(v6358)
  t604 = extract<15:8>(v6358)
  t605 = extract<63:56>(v6842)
  t606 = extract<55:48>(v6842)
  t607 = extract<47:40>(v6842)
  t608 = extract<39:32>(v6842)
  t609 = extract<31:24>(v6842)
  t610 = extract<23:16>(v6842)
  t611 = extract<15:8>(v6842)
  t612 = extract<63:56>(v6649)
  t613 = extract<55:48>(v6649)
  t614 = extract<47:40>(v6649)
  t615 = extract<39:32>(v6649)
  t616 = extract<31:24>(v6649)
  t617 = extract<23:16>(v6649)
  t618 = extract<15:8>(v6649)
  t619 = extract<63:56>(v6378)
  t620 = extract<55:48>(v6378)
  t621 = extract<47:40>(v6378)
  t622 = extract<39:32>(v6378)
  t623 = extract<31:24>(v6378)
  t624 = extract<23:16>(v6378)
  t625 = extract<15:8>(v6378)
  t626 = extract<63:56>(v6388)
  t627 = extract<55:48>(v6388)
  t628 = extract<47:40>(v6388)
  t629 = extract<39:32>(v6388)
  t630 = extract<31:24>(v6388)
  t631 = extract<23:16>(v6388)
  t632 = extract<15:8>(v6388)
  t633 = extract<63:56>(v6638)
  t634 = extract<55:48>(v6638)
  t635 = extract<47:40>(v6638)
  t636 = extract<39:32>(v6638)
  t637 = extract<31:24>(v6638)
  t638 = extract<23:16>(v6638)
  t639 = extract<15:8>(v6638)
  t640 = (v7966 - v7973)
  t641 = (extract<31:0>(v7985) & extract<31:0>(v7902))
  t642 = extract<63:56>(v7988)
  t643 = extract<55:48>(v7988)
  t644 = extract<47:40>(v7988)
  t645 = extract<39:32>(v7988)
  t646 = extract<31:24>(v7987)
  t647 = extract<23:16>(v7987)
  t648 = extract<15:8>(v7987)
  t649 = extract<63:56>(v8415)
  t650 = extract<55:48>(v8415)
  t651 = extract<47:40>(v8415)
  t652 = extract<39:32>(v8415)
  t653 = extract<31:24>(v8415)
  t654 = extract<23:16>(v8415)
  t655 = extract<15:8>(v8415)
  t656 = extract<63:56>(v8643)
  t657 = extract<55:48>(v8643)
  t658 = extract<47:40>(v8643)
  t659 = extract<39:32>(v8643)
  t660 = extract<31:24>(v8643)
  t661 = extract<23:16>(v8643)
  t662 = extract<15:8>(v8643)
  t663 = extract<63:56>(v8670)
  t664 = extract<55:48>(v8670)
  t665 = extract<47:40>(v8670)
  t666 = extract<39:32>(v8670)
  t667 = extract<31:24>(v8670)
  t668 = extract<23:16>(v8670)
  t669 = extract<15:8>(v8670)
  t670 = extract<63:56>(v8433)
  t671 = extract<55:48>(v8433)
  t672 = extract<47:40>(v8433)
  t673 = extract<39:32>(v8433)
  t674 = extract<31:24>(v8433)
  t675 = extract<23:16>(v8433)
  t676 = extract<15:8>(v8433)
  t677 = (v8909 - v8916)
  t678 = (v9591 - v9598)
  t679 = extract<63:56>(v9702)
  t680 = extract<55:48>(v9702)
  t681 = extract<47:40>(v9702)
  t682 = extract<39:32>(v9702)
  t683 = extract<31:24>(v9702)
  t684 = extract<23:16>(v9702)
  t685 = extract<15:8>(v9702)
  t686 = extract<63:56>(v9728)
  t687 = extract<55:48>(v9728)
  t688 = extract<47:40>(v9728)
  t689 = extract<39:32>(v9728)
  t690 = extract<31:24>(v9728)
  t691 = extract<23:16>(v9728)
  t692 = extract<15:8>(v9728)
  t693 = extract<31:0>(v6354)
  t694 = extract<63:56>(v9755)
  t695 = extract<55:48>(v9755)
  t696 = extract<47:40>(v9755)
  t697 = extract<39:32>(v9755)
  t698 = extract<63:56>(v9781)
  t699 = extract<55:48>(v9781)
  t700 = extract<47:40>(v9781)
  t701 = extract<39:32>(v9781)
  t702 = extract<31:24>(v9781)
  t703 = extract<23:16>(v9781)
  t704 = extract<15:8>(v9781)
  t705 = (v9884 - v9891)
  t706 = extract<31:0>(v9990)
  t707 = (v10009 - v10016)
  t708 = extract<31:0>(v10033)
  t709 = extract<63:56>(v10217)
  t710 = extract<55:48>(v10217)
  t711 = extract<47:40>(v10217)
  t712 = extract<39:32>(v10217)
  t713 = extract<31:24>(v10217)
  t714 = extract<23:16>(v10217)
  t715 = extract<15:8>(v10217)
  t716 = extract<63:56>(v10359)
  t717 = extract<55:48>(v10359)
  t718 = extract<47:40>(v10359)
  t719 = extract<39:32>(v10359)
  t720 = extract<31:24>(v10359)
  t721 = extract<23:16>(v10359)
  t722 = extract<15:8>(v10359)
  t723 = extract<63:56>(v10441)
  t724 = extract<55:48>(v10441)
  t725 = extract<47:40>(v10441)
  t726 = extract<39:32>(v10441)
  t727 = extract<31:24>(v10441)
  t728 = extract<23:16>(v10441)
  t729 = extract<15:8>(v10441)
  t730 = extract<63:56>(v10664)
  t731 = extract<55:48>(v10664)
  t732 = extract<47:40>(v10664)
  t733 = extract<39:32>(v10664)
  t734 = extract<31:24>(v10664)
  t735 = extract<23:16>(v10664)
  t736 = extract<15:8>(v10664)
  t737 = extract<63:56>(v11201)
  t738 = extract<55:48>(v11201)
  t739 = extract<47:40>(v11201)
  t740 = extract<39:32>(v11201)
  t741 = extract<31:24>(v11201)
  t742 = extract<23:16>(v11201)
  t743 = extract<15:8>(v11201)
  t744 = extract<63:56>(v11262)
  t745 = extract<55:48>(v11262)
  t746 = extract<47:40>(v11262)
  t747 = extract<39:32>(v11262)
  t748 = extract<31:24>(v11262)
  t749 = extract<23:16>(v11262)
  t750 = extract<15:8>(v11262)
  t751 = extract<63:56>(v11281)
  t752 = extract<55:48>(v11281)
  t753 = extract<47:40>(v11281)
  t754 = extract<39:32>(v11281)
  t755 = extract<31:24>(v11281)
  t756 = extract<23:16>(v11281)
  t757 = extract<15:8>(v11281)
  t758 = (extract<31:0>(v11333) << 0x6)
  t759 = extract<31:0>(bvurem(0x0, zext<?>(v6537)))
  t760 = (v11348 >> 0x14)
  t761 = (v11351 & 0x3f)
  t762 = (v11359 | v11340)
  t763 = (v11375 & 0x1fff)
  t764 = (v11378 << 0x6)
  t765 = (v11394 << 0x6)
  t766 = (v11397 & 0x3f80000)
  t767 = (v11405 | v11386)
  t768 = (v11413 >> 0x1)
  t769 = (v11413 - v11386)
  t770 = (v11367 + zext<?>(v11444))
  t771 = (v11450 << 0x19)
  t772 = (v11461 | v11434)
  t773 = (v11469 & 0x7ffffe0)
  t774 = (v11469 & 0x7ffffff)
  t775 = (v11450 >> 0x2)
  t776 = (v11533 - v11523)
  t777 = extract<31:0>(v11599)
  t778 = -(extract<31:0>(v11516))
  t779 = (extract<31:0>(v11664) * 0xb56)
  t780 = (extract<95:64>((zext<?>(v11673) * 0x638d4c000000000)) + v11684)
  t781 = (v11630 + extract<95:64>((zext<?>(v11700) * 0xa824216d5818e353)))
  t782 = ((v11707 + v11689) + zext<?>(v11718))
  t783 = extract<31:0>(v11716)
  t784 = (v11733 & 0x7ffffff)
  t785 = (v11746 & 0x460cb9)
  t786 = (v11749 + v11749)
  t787 = (0x460cb9 + extract<31:0>(v11716))
  t788 = (v11766 & 0x7ffffff)
  t789 = -(v11757)
  t790 = extract<31:0>((v11716 + v11784))
  t791 = (v11792 + 0x460cb9)
  t792 = (v11795 & 0x7ffffff)
  t793 = extract<31:0>(v11814)
  t794 = (v11821 & 0x7ffffff)
  t795 = (extract<31:0>(v11834) & 0x527138c)
  t796 = (v11804 - v11775)
  t797 = (v11775 - v11736)
  t798 = ((extract<31:0>(v11814) + 0x69389c6) + zext<?>(v11868))
  t799 = (v11874 - v11841)
  t800 = (v11902 - extract<31:0>(v11864))
  t801 = (v11724 << 0xa)
  t802 = (extract<31:0>(v11946) | v11936)
  t803 = (v11911 & 0x7ffffff)
  t804 = (v11874 & 0x7ffffff)
  t805 = (extract<31:0>(v11977) & 0xd3)
  t806 = (v11961 - v11969)
  t807 = (v11841 | extract<31:0>(v11864))
  t808 = -(v12009)
  t809 = (v12017 & 0x7ffffff)
  t810 = (extract<31:0>(v12040) & extract<31:0>(v11864))
  t811 = (v12042 | extract<31:0>(v12007))
  t812 = (v12050 + v11984)
  t813 = (v11969 - v11824)
  t814 = extract<63:56>(v12077)
  t815 = extract<55:48>(v12077)
  t816 = extract<47:40>(v12077)
  t817 = extract<39:32>(v12077)
  t818 = extract<31:24>(v12077)
  t819 = extract<23:16>(v12077)
  t820 = extract<15:8>(v12077)
  t821 = extract<63:56>(v12090)
  t822 = extract<55:48>(v12090)
  t823 = extract<47:40>(v12090)
  t824 = extract<39:32>(v12090)
  t825 = extract<31:24>(v12090)
  t826 = extract<23:16>(v12090)
  t827 = extract<15:8>(v12090)
  t828 = extract<63:56>(v12103)
  t829 = extract<55:48>(v12103)
  t830 = extract<47:40>(v12103)
  t831 = extract<39:32>(v12103)
  t832 = extract<31:24>(v12103)
  t833 = extract<23:16>(v12103)
  t834 = extract<15:8>(v12103)
  t835 = extract<63:56>(v12116)
  t836 = extract<55:48>(v12116)
  t837 = extract<47:40>(v12116)
  t838 = extract<39:32>(v12116)
  t839 = extract<31:24>(v12116)
  t840 = extract<23:16>(v12116)
  t841 = extract<15:8>(v12116)
  t842 = extract<63:56>(v12129)
  t843 = extract<55:48>(v12129)
  t844 = extract<47:40>(v12129)
  t845 = extract<39:32>(v12129)
  t846 = extract<31:24>(v12129)
  t847 = extract<23:16>(v12129)
  t848 = extract<15:8>(v12129)
  t849 = extract<63:56>(v12142)
  t850 = extract<55:48>(v12142)
  t851 = extract<47:40>(v12142)
  t852 = extract<39:32>(v12142)
  t853 = extract<31:24>(v12142)
  t854 = extract<23:16>(v12142)
  t855 = extract<15:8>(v12142)
  t856 = extract<63:56>(v12155)
  t857 = extract<55:48>(v12155)
  t858 = extract<47:40>(v12155)
  t859 = extract<39:32>(v12155)
  t860 = extract<31:24>(v12155)
  t861 = extract<23:16>(v12155)
  t862 = extract<15:8>(v12155)
  t863 = extract<63:56>(v11321)
  t864 = extract<55:48>(v11321)
  t865 = extract<47:40>(v11321)
  t866 = extract<39:32>(v11321)
  t867 = extract<31:24>(v11321)
  t868 = extract<23:16>(v11321)
  t869 = extract<15:8>(v11321)
  t870 = (extract<31:0>(v12179) - v12058)
  t871 = (v12187 + 0x69)
  t872 = extract<63:56>(v12435)
  t873 = extract<55:48>(v12435)
  t874 = extract<47:40>(v12435)
  t875 = extract<39:32>(v12435)
  t876 = extract<31:24>(v12435)
  t877 = extract<23:16>(v12435)
  t878 = extract<15:8>(v12435)
  t879 = extract<63:56>(v12639)
  t880 = extract<55:48>(v12639)
  t881 = extract<47:40>(v12639)
  t882 = extract<39:32>(v12639)
  t883 = extract<31:24>(v12639)
  t884 = extract<23:16>(v12639)
  t885 = extract<15:8>(v12639)
  t886 = extract<7:0>(v12957)
  t887 = (0x2 * extract<7:0>(v12957))
  t888 = (0x3 * extract<7:0>(v12957))
  t889 = (0x4 * extract<7:0>(v12957))
  t890 = (0x5 * extract<7:0>(v12957))
  t891 = (0x6 * extract<7:0>(v12957))
  t892 = (0x7 * extract<7:0>(v12957))
  t893 = (0x8 * extract<7:0>(v12957))
  t894 = (0x9 * extract<7:0>(v12957))
  t895 = (0xa * extract<7:0>(v12957))
  t896 = (0xb * extract<7:0>(v12957))
  t897 = (0xc * extract<7:0>(v12957))
  t898 = (0xd * extract<7:0>(v12957))
  t899 = (0xe * extract<7:0>(v12957))
  t900 = (0xf * extract<7:0>(v12957))
  t901 = (0x10 * extract<7:0>(v12957))
  t902 = (0x11 * extract<7:0>(v12957))
  t903 = (0x12 * extract<7:0>(v12957))
  t904 = (0x13 * extract<7:0>(v12957))
  t905 = (0x14 * extract<7:0>(v12957))
  t906 = (0x15 * extract<7:0>(v12957))
  t907 = (0x16 * extract<7:0>(v12957))
  t908 = (0x17 * extract<7:0>(v12957))
  t909 = (0x18 * extract<7:0>(v12957))
  t910 = (0x19 * extract<7:0>(v12957))
  t911 = (0x1a * extract<7:0>(v12957))
  t912 = (0x1b * extract<7:0>(v12957))
  t913 = (0x1c * extract<7:0>(v12957))
  t914 = (0x1d * extract<7:0>(v12957))
  t915 = (0x1e * extract<7:0>(v12957))
  t916 = (0x1f * extract<7:0>(v12957))
  t917 = (0x20 * extract<7:0>(v12957))
  t918 = (0x21 * extract<7:0>(v12957))
  t919 = (0x22 * extract<7:0>(v12957))
  t920 = (0x23 * extract<7:0>(v12957))
  t921 = (0x24 * extract<7:0>(v12957))
  t922 = (0x25 * extract<7:0>(v12957))
  t923 = (0x26 * extract<7:0>(v12957))
  t924 = (0x27 * extract<7:0>(v12957))
  t925 = (0x28 * extract<7:0>(v12957))
  t926 = (0x29 * extract<7:0>(v12957))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180213ecc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18078faf8: mov rbp, rsp
    rbp = v2809;

    // 0x18078fb02: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18078fb0a: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x18078fb6d: mov rdx, rcx
    rdx = v2924;

    // 0x18078fba9: sub rdi, rdx
    rdi = v2980;

    // 0x18078fbcd: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18078fbdd: sub rcx, rdx
    rcx = v2924;

    // 0x18078fbe0: sub rcx, r8
    rcx = v3042;

    // 0x18078fbea: add rax, rdx
    rax = v3062;

    // 0x18078fbed: add rax, r8
    rax = v3070;

    // 0x18078fbf0: add rax, rcx
    rax = v3078;

    // 0x18078fbfd: mov rdx, r11
    rdx = v3027;

    // 0x18078fc00: xor rdx, r8
    rdx = v3094;

    // 0x18078fc07: mov rcx, rdx
    rcx = v3105;

    // 0x18078fc0e: mov rdi, rdx
    rdi = v3105;

    // 0x18078fc25: mov r10, r11
    r10 = v3027;

    // 0x18078fc28: xor r10, r9
    r10 = v3141;

    // 0x18078fc2f: mov rcx, r10
    rcx = v3152;

    // 0x18078fc36: mov rdx, r10
    rdx = v3152;

    // 0x18078fc58: mov r10, r11
    r10 = v3027;

    // 0x18078fc5b: mov r15, r11
    r15 = v3027;

    // 0x18078fc5e: xor r10, r9
    r10 = v3203;

    // 0x18078fc65: mov rcx, r10
    rcx = v3216;

    // 0x18078fc6c: mov r11, r10
    r11 = v3216;

    // 0x18078fca4: mov r10, r15
    r10 = v3207;

    // 0x18078fcae: xor r10, rdi
    r10 = v3282;

    // 0x18078fcb5: mov rcx, r10
    rcx = v3304;

    // 0x18078fcbc: mov r11, r10
    r11 = v3304;

    // 0x18078fccd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18078fce4: add rdi, qword ptr [r12 + 0xa0]
    rdi = t1;

    // 0x18078fd16: mov r9, r15
    r9 = v3207;

    // 0x18078fd19: xor r9, r8
    r9 = v3414;

    // 0x18078fd20: mov rcx, r9
    rcx = v3425;

    // 0x18078fd27: mov r10, r9
    r10 = v3425;

    // 0x18078fd52: mov r8, rcx
    r8 = v3486;

    // 0x18078fd6b: mov r9, rcx
    r9 = v3506;

    // 0x18078fd6e: mov r15, rcx
    r15 = v3506;

    // 0x18078fd71: xor r9, rdi
    r9 = v3508;

    // 0x18078fd78: mov rcx, r9
    rcx = v3521;

    // 0x18078fd7f: mov rdx, r9
    rdx = v3521;

    // 0x18078fd96: mov r11, r15
    r11 = v3512;

    // 0x18078fd99: xor r11, r10
    r11 = v3557;

    // 0x18078fda0: mov rcx, r11
    rcx = v3568;

    // 0x18078fda7: mov r9, r11
    r9 = v3568;

    // 0x18078fdae: shr r9, cl
    r9 = v3583;

    // 0x18078fdc9: mov r10, r15
    r10 = v3512;

    // 0x18078fdcc: xor r10, rdi
    r10 = v3619;

    // 0x18078fdd3: mov rcx, r10
    rcx = v3630;

    // 0x18078fdda: mov r11, r10
    r11 = v3630;

    // 0x18078fe1c: sub r10, rbx
    r10 = v3708;

    // 0x18078fe3c: mov r11, r15
    r11 = v3512;

    // 0x18078fe3f: mov r8, r15
    r8 = v3512;

    // 0x18078fe49: xor r11, r9
    r11 = v3744;

    // 0x18078fe50: mov rcx, r11
    rcx = v3768;

    // 0x18078fe57: mov r15, r11
    r15 = v3768;

    // 0x18078fe7d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18078fe85: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18078fe8e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18078fe9a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18078feb8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18078fec7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18078fed3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18078fee2: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x18078ff0f: mov r9, rsi
    r9 = v3973;

    // 0x18078ff1c: mov rsi, r8
    rsi = v3748;

    // 0x18078ff1f: xor rsi, rax
    rsi = v3977;

    // 0x18078ff26: mov rcx, rsi
    rcx = v3988;

    // 0x18078ff2d: mov r8, rsi
    r8 = v3988;

    // 0x18078ff56: add r10, rbx
    r10 = v3695;

    // 0x18078ff59: mov rax, r8
    rax = v4048;

    // 0x18078ff5c: sub rax, r10
    rax = v4074;

    // 0x18078ff70: add r11, r10
    r11 = v4066;

    // 0x18078ff7d: mov r8, r15
    r8 = v3971;

    // 0x18078ff80: xor r8, rdi
    r8 = v4106;

    // 0x18078ff87: mov rcx, r8
    rcx = v4117;

    // 0x18078ff8e: mov rdx, r8
    rdx = v4117;

    // 0x18078ffa2: mov r10, r15
    r10 = v3971;

    // 0x18078ffa5: xor r10, r9
    r10 = v4146;

    // 0x18078ffac: mov rcx, r10
    rcx = v4157;

    // 0x18078ffb3: mov rax, r10
    rax = v4157;

    // 0x18078ffdb: mov r8, rcx
    r8 = v4217;

    // 0x18078ffec: mov rdi, r15
    rdi = v3971;

    // 0x18078ffef: xor rdi, rdx
    rdi = v4237;

    // 0x18078fff6: mov rcx, rdi
    rcx = v4248;

    // 0x18078fffd: mov r9, rdi
    r9 = v4248;

    // 0x18079003f: sub r14, r11
    r14 = v4348;

    // 0x180790050: mov rcx, r8
    rcx = v4224;

    // 0x180790066: mov r9, r15
    r9 = v3971;

    // 0x180790069: mov r8, r15
    r8 = v3971;

    // 0x180790070: xor r9, rdi
    r9 = v4393;

    // 0x180790077: mov rcx, r9
    rcx = v4417;

    // 0x18079007e: mov rbx, r9
    rbx = v4417;

    // 0x1807900b6: mov rdx, r8
    rdx = v4397;

    // 0x1807900c3: xor rdx, rsi
    rdx = v4499;

    // 0x1807900ca: mov rcx, rdx
    rcx = v4508;

    // 0x1807900d1: mov r9, rdx
    r9 = v4508;

    // 0x1807900e5: sub r9, r11
    r9 = v4548;

    // 0x1807900e8: sub r9, r14
    r9 = v4555;

    // 0x180790102: mov r8, qword ptr [rbp - 0x10]
    r8 = v3917;

    // 0x180790106: mov r9, r8
    r9 = v4583;

    // 0x180790109: xor r9, rdi
    r9 = t2;

    // 0x18079010c: imul r9, rdi
    r9 = t3;

    // 0x180790110: mov rcx, r9
    rcx = v4594;

    // 0x180790113: shr rcx, 0x3c
    rcx = t4;

    // 0x180790117: mov rbx, r9
    rbx = v4594;

    // 0x18079011a: shr rbx, 0x20
    rbx = t5;

    // 0x18079011e: shr rbx, cl
    rbx = t6;

    // 0x180790121: xor rbx, r9
    rbx = t7;

    // 0x18079012e: mov rax, r8
    rax = v4583;

    // 0x180790131: xor rax, rdx
    rax = t8;

    // 0x180790134: imul rax, rdx
    rax = t9;

    // 0x180790138: mov rcx, rax
    rcx = v4641;

    // 0x18079013b: shr rcx, 0x3c
    rcx = t10;

    // 0x18079013f: mov r9, rax
    r9 = v4641;

    // 0x180790142: shr r9, 0x20
    r9 = t11;

    // 0x180790146: shr r9, cl
    r9 = t12;

    // 0x180790149: imul rbx, rdi
    rbx = t13;

    // 0x18079014d: xor r9, rax
    r9 = t14;

    // 0x180790150: imul r9, rdx
    r9 = t15;

    // 0x180790154: xor r9, rbx
    r9 = t16;

    // 0x180790161: mov rdx, r8
    rdx = v4583;

    // 0x180790164: xor rdx, rax
    rdx = t17;

    // 0x180790167: imul rdx, rax
    rdx = t18;

    // 0x18079016b: mov rcx, rdx
    rcx = v4703;

    // 0x18079016e: shr rcx, 0x3c
    rcx = t19;

    // 0x180790172: mov rdi, rdx
    rdi = v4703;

    // 0x180790175: shr rdi, 0x20
    rdi = t20;

    // 0x180790179: shr rdi, cl
    rdi = t21;

    // 0x180790186: xor rcx, r9
    rcx = t22;

    // 0x180790189: xor rdi, rdx
    rdi = t23;

    // 0x18079018c: imul rdi, rax
    rdi = t24;

    // 0x180790190: xor rdi, rbx
    rdi = t25;

    // 0x18079019d: xor rdx, rdi
    rdx = t26;

    // 0x1807901a4: mov rax, qword ptr [rbp - 0x38]
    rax = v3029;

    // 0x1807901b2: add r9, r11
    r9 = v4098;

    // 0x1807901bf: sub rsi, r9
    rsi = v4793;

    // 0x1807901ce: or rdx, rcx
    rdx = t27;

    // 0x1807901d1: sete dl
    rdx = t28;

    // 0x1807901d4: and dl, al
    rdx = t29;

    // 0x1807901e0: mov rax, r8
    rax = v4583;

    // 0x1807901e3: xor rax, rdi
    rax = t30;

    // 0x1807901e6: imul rax, rdi
    rax = t31;

    // 0x1807901ea: mov rcx, rax
    rcx = v4847;

    // 0x1807901ed: shr rcx, 0x3c
    rcx = t32;

    // 0x1807901f1: mov r13, rax
    r13 = v4847;

    // 0x1807901f4: shr r13, 0x20
    r13 = t33;

    // 0x1807901f8: shr r13, cl
    r13 = t34;

    // 0x1807901fb: xor r13, rax
    r13 = t35;

    // 0x1807901fe: imul r13, rdi
    r13 = t36;

    // 0x180790202: xor r13, rbx
    r13 = t37;

    // 0x180790217: sete cl
    rcx = t38;

    // 0x18079021f: mov r13, rcx
    r13 = v4910;

    // 0x18079022c: xor r8, rax
    r8 = t39;

    // 0x18079022f: imul r8, rax
    r8 = t40;

    // 0x180790233: mov rcx, r8
    rcx = v4928;

    // 0x180790236: shr rcx, 0x3c
    rcx = t41;

    // 0x18079023a: mov rdi, r8
    rdi = v4928;

    // 0x18079023d: shr rdi, 0x20
    rdi = t42;

    // 0x180790241: shr rdi, cl
    rdi = t43;

    // 0x180790244: xor rdi, r8
    rdi = t44;

    // 0x180790247: imul rdi, rax
    rdi = t45;

    // 0x18079024b: xor rdi, rbx
    rdi = t46;

    // 0x18079024e: sub rdi, r11
    rdi = v4968;

    // 0x180790251: sub rdi, r14
    rdi = v4975;

    // 0x180790254: sub rdi, r10
    rdi = v4983;

    // 0x180790257: sub rdi, rsi
    rdi = v4991;

    // 0x180790264: add rax, rdi
    rax = t47;

    // 0x180790267: add r9, qword ptr [rbp - 0x60]
    r9 = v3839;

    // 0x18079026b: add r9, rsi
    r9 = v5017;

    // 0x180790283: add rcx, rax
    rcx = v5035;

    // 0x180790286: mov rsi, rcx
    rsi = v5058;

    // 0x180790291: mov r11, qword ptr [rbp - 0x20]
    r11 = v3852;

    // 0x180790295: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3971;

    // 0x180790299: sub r11, rbx
    r11 = v5086;

    // 0x18079029c: mov r10, r12
    r10 = v2673;

    // 0x18079029f: mov r9, qword ptr [rbp - 0x50]
    r9 = v4803;

    // 0x1807902a3: or r13, r9
    r13 = v5100;

    // 0x1807902b7: mov dl, byte ptr [rbp - 0x40]
    rdx = t48;

    // 0x1807902c7: mov r8, qword ptr [rbp - 0x30]
    r8 = v3486;

    // 0x1807902ce: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3718;

    // 0x1807902d4: mov r12, qword ptr [rbp - 0x88]
    r12 = v4019;

    // 0x1807902e3: or rcx, r13
    rcx = v5196;

    // 0x1807902e6: imul rcx, r11
    rcx = v5090;

    // 0x1807902ea: mov r11, r10
    r11 = v5098;

    // 0x1807902f0: add rcx, rbx
    rcx = v5212;

    // 0x1807902f7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3865;

    // 0x1807902fe: sub rcx, rbx
    rcx = v5248;

    // 0x180790301: or rax, r13
    rax = v5102;

    // 0x180790308: add rax, rbx
    rax = v5088;

    // 0x18079030f: mov rax, qword ptr [rbp - 0x48]
    rax = v3956;

    // 0x18079031d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3878;

    // 0x180790324: mov rdx, rcx
    rdx = v5315;

    // 0x180790327: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3943;

    // 0x18079032e: sub rcx, rsi
    rcx = t49;

    // 0x180790335: add rcx, rsi
    rcx = v5319;

    // 0x180790346: mov rsi, rdi
    rsi = v5178;

    // 0x180790349: mov rax, rdi
    rax = v5178;

    // 0x18079034c: or rsi, r9
    rsi = v5100;

    // 0x18079034f: or rsi, r8
    rsi = v5174;

    // 0x180790352: mov rcx, r8
    rcx = v5174;

    // 0x180790371: mov r9, qword ptr [rbp - 0x10]
    r9 = v3917;

    // 0x180790375: sub rdx, r9
    rdx = t50;

    // 0x18079037c: add r9, rcx
    r9 = v5379;

    // 0x18079037f: sub r10, r9
    r10 = t51;

    // 0x180790386: add rcx, r10
    rcx = v5409;

    // 0x180790389: sub rdx, rcx
    rdx = v5381;

    // 0x180790396: add rcx, rdi
    rcx = v5429;

    // 0x1807903a1: sub rdi, rcx
    rdi = v5375;

    // 0x1807903ae: add rax, rdi
    rax = v5462;

    // 0x1807903b9: sub rdi, rax
    rdi = v5454;

    // 0x1807903c6: add rcx, rdi
    rcx = v5495;

    // 0x1807903c9: mov rax, qword ptr [rbp - 0xb0]
    rax = v4358;

    // 0x1807903d8: sub rdi, rcx
    rdi = v5487;

    // 0x1807903e5: add rcx, rdi
    rcx = v5530;

    // 0x1807903e8: mov r15, qword ptr [rbp - 0x90]
    r15 = v4479;

    // 0x1807903f7: or r15, rax
    r15 = v5505;

    // 0x180790404: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2833;

    // 0x18079040b: mov rax, qword ptr [rbp - 0xf0]
    rax = v2831;

    // 0x180790412: sub rax, r9
    rax = t52;

    // 0x180790415: add rax, r14
    rax = t53;

    // 0x180790418: lea r14, [r9 + r10]
    r14 = v5393;

    // 0x18079041c: sub rax, r10
    rax = v5585;

    // 0x18079041f: mov r10, rdx
    r10 = v5421;

    // 0x180790426: sub rax, r10
    rax = v5595;

    // 0x180790433: add r13, rax
    r13 = t54;

    // 0x180790436: add r14, r10
    r14 = v5593;

    // 0x180790439: sub rdx, r10
    rdx = v5421;

    // 0x180790440: add r14, r13
    r14 = v5627;

    // 0x180790443: sub rdx, r13
    rdx = v5635;

    // 0x180790446: mov r9, qword ptr [rbp - 0x18]
    r9 = v5102;

    // 0x18079044e: add rdx, r14
    rdx = v5647;

    // 0x180790462: add rax, qword ptr [rbp - 0xe0]
    rax = t55;

    // 0x180790469: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2861;

    // 0x180790470: or r13, qword ptr [rbp - 0x20]
    r13 = v5698;

    // 0x180790490: or r13, r15
    r13 = v5700;

    // 0x180790493: mov rdx, r9
    rdx = v5663;

    // 0x180790496: or rdx, r12
    rdx = v5187;

    // 0x180790499: or rdx, r13
    rdx = v5723;

    // 0x18079049c: mov rbx, r13
    rbx = v5723;

    // 0x18079049f: imul rax, rdx
    rax = v5690;

    // 0x1807904a3: mov r13, rdx
    r13 = v5739;

    // 0x1807904a6: add r14, rax
    r14 = t56;

    // 0x1807904b0: mov r14, r11
    r14 = v5216;

    // 0x1807904b3: mov r11, qword ptr [rbp - 0x80]
    r11 = v4917;

    // 0x1807904b7: or rsi, r11
    rsi = v5775;

    // 0x1807904ba: or rsi, r12
    rsi = v5187;

    // 0x1807904bd: mov r9, r12
    r9 = v5187;

    // 0x1807904c0: or rsi, r15
    rsi = v5557;

    // 0x1807904c3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3207;

    // 0x1807904cc: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3891;

    // 0x1807904d3: sub r10, rax
    r10 = v5804;

    // 0x1807904da: add rsi, rax
    rsi = v5802;

    // 0x1807904dd: mov r12, r14
    r12 = v5773;

    // 0x1807904f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3904;

    // 0x1807904fb: sub r10, rax
    r10 = t57;

    // 0x180790508: add rsi, r10
    rsi = t58;

    // 0x180790518: imul rsi, r13
    rsi = v5860;

    // 0x18079051c: add r10, rsi
    r10 = t59;

    // 0x180790526: mov rax, rdx
    rax = v5800;

    // 0x180790529: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3930;

    // 0x180790542: mov r10, r15
    r10 = v5903;

    // 0x18079054d: add rsi, r10
    rsi = v5921;

    // 0x18079055e: lea r14, [rsi + rdx]
    r14 = v5929;

    // 0x180790562: add r10, rsi
    r10 = v5929;

    // 0x180790565: add rax, r15
    rax = v5903;

    // 0x180790576: mov rax, rbx
    rax = v5746;

    // 0x180790579: mov rcx, r9
    rcx = v5791;

    // 0x18079057c: or rax, r9
    rax = v5967;

    // 0x18079057f: imul rax, r14
    rax = v5943;

    // 0x18079058c: mov r9, qword ptr [rbp - 0x50]
    r9 = v4803;

    // 0x180790594: sub r14, r10
    r14 = v5990;

    // 0x180790597: add rsi, r10
    rsi = v6008;

    // 0x18079059e: add rsi, r14
    rsi = v6028;

    // 0x1807905b3: imul rax, r13
    rax = v6051;

    // 0x1807905d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3839;

    // 0x1807905f6: sub rsi, rax
    rsi = v6106;

    // 0x1807905f9: add rax, rdx
    rax = v6082;

    // 0x18079060d: add r10, rsi
    r10 = v6126;

    // 0x180790634: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5542;

    // 0x180790638: sub rdi, rcx
    rdi = v5522;

    // 0x180790645: add rax, rdi
    rax = v6196;

    // 0x18079064c: sub rdi, rax
    rdi = v6188;

    // 0x180790659: add rsi, rdi
    rsi = v6218;

    // 0x180790660: add r8, qword ptr [rbp - 0x68]
    r8 = v3344;

    // 0x180790664: add r8, qword ptr [rbp - 0x10]
    r8 = v6232;

    // 0x180790668: add r8, qword ptr [rbp - 0x40]
    r8 = v6240;

    // 0x18079066c: add r8, qword ptr [rbp - 0x30]
    r8 = v6248;

    // 0x180790670: add r8, rcx
    r8 = v6256;

    // 0x180790673: add r8, rax
    r8 = v6264;

    // 0x180790676: add r8, rsi
    r8 = v6272;

    // 0x180790691: pop rbp
    rbp = v2057;

    // 0x18039ba28: mov rsp, r12
    rsp = v5826;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5229;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5269;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5669;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5754;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5818;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5882;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6032;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6067;

    // 0x18000fc45: mov r8, rcx
    r8 = v6346;

    // 0x18000fc52: mov r10, rdx
    r10 = v6348;

    // 0x18000fc55: imul r10, r9
    r10 = t60;

    // 0x18000fc59: mov rax, r10
    rax = v6452;

    // 0x18000fc5c: shr rax, 0x20
    rax = t61;

    // 0x18000fc60: mov rcx, r10
    rcx = v6452;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t62;

    // 0x18000fc67: shr rax, cl
    rax = t63;

    // 0x18000fc6a: xor rax, r10
    rax = t64;

    // 0x18000fc6d: imul rax, r9
    rax = t65;

    // 0x18000fc71: xor rax, rdx
    rax = t66;

    // 0x18000fc7e: imul rdx, rax
    rdx = t67;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t68;

    // 0x18000fc99: imul rdx, rax
    rdx = t69;

    // 0x18000fca7: xor r10, rdx
    r10 = t70;

    // 0x18000fcb4: imul rdx, rax
    rdx = t71;

    // 0x18000fcc2: xor r11, rdx
    r11 = t72;

    // 0x18000fccf: imul rdx, rax
    rdx = t73;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t74;

    // 0x18000fce0: mov r9, rcx
    r9 = v6507;

    // 0x18000fce8: mov rax, r9
    rax = v6559;

    // 0x18000fcee: div r11
    rax = t75;
    rdx = t76;

    // 0x18000fcf3: mov r9, rdx
    r9 = v6577;

    // 0x18000fcfa: mov rax, r8
    rax = v6446;

    // 0x18000fd04: add rdx, rdi
    rdx = v6596;

    // 0x18000fd07: mov rbx, r10
    rbx = v6522;

    // 0x18000fd0a: shr rbx, cl
    rbx = t77;

    // 0x18000fd0d: add rdx, rdi
    rdx = v6596;

    // 0x18000fd10: div r11
    rax = t75;
    rdx = t76;

    // 0x18000fd13: mov r8, rdx
    r8 = v6626;

    // 0x18000fd19: mov r10, rbx
    r10 = v6610;

    // 0x18000fd1e: mov rax, r9
    rax = v6586;

    // 0x18000fd21: pop rbx
    rbx = v6366;

    // 0x18000fd22: pop rdi
    rdi = v6332;

    // 0x18000fd23: pop rsi
    rsi = v6374;

    // 0x18039013d: pop rax
    rax = t78;

    // 0x180390143: pop rax
    rax = v6641;

    // 0x18039025e: pop rbx
    rbx = v6643;

    // 0x18039025f: pop rax
    rax = v6718;

    // 0x1803901b4: pop rax
    rax = v6845;

    // 0x18147dc3d: mov rax, qword ptr [r12]
    rax = v7272;

    // 0x1807139ad: mov rbp, rsp
    rbp = v7404;

    // 0x1807139b7: mov r13, r12
    r13 = v7268;

    // 0x1807139ba: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v7365;

    // 0x1807139e8: mov r14, qword ptr [r12 + 0xc0]
    r14 = v6993;

    // 0x180713a2f: mov r8, rcx
    r8 = v7545;

    // 0x180713aa8: mov r12, qword ptr [r12 + 0x170]
    r12 = v7006;

    // 0x180713aba: mov rdi, r12
    rdi = v7701;

    // 0x180713abd: xor rdi, rsi
    rdi = t79;

    // 0x180713ac0: imul rdi, rsi
    rdi = t80;

    // 0x180713ac4: mov rcx, rdi
    rcx = v7714;

    // 0x180713ac7: shr rcx, 0x3c
    rcx = t81;

    // 0x180713acb: mov rax, rdi
    rax = v7714;

    // 0x180713ace: shr rax, 0x20
    rax = t82;

    // 0x180713ad2: shr rax, cl
    rax = t83;

    // 0x180713adf: mov r9, r12
    r9 = v7701;

    // 0x180713ae2: xor r9, r8
    r9 = t84;

    // 0x180713ae5: imul r9, r8
    r9 = t85;

    // 0x180713ae9: mov rcx, r9
    rcx = v7754;

    // 0x180713aec: shr rcx, 0x3c
    rcx = t86;

    // 0x180713af0: mov r10, r9
    r10 = v7754;

    // 0x180713af3: shr r10, 0x20
    r10 = t87;

    // 0x180713af7: shr r10, cl
    r10 = t88;

    // 0x180713afa: xor rax, rdi
    rax = t89;

    // 0x180713afd: imul rax, rsi
    rax = t90;

    // 0x180713b01: xor r10, r9
    r10 = t91;

    // 0x180713b04: imul r10, r8
    r10 = t92;

    // 0x180713b08: xor r10, rax
    r10 = t93;

    // 0x180713b15: xor rdi, r10
    rdi = t94;

    // 0x180713b22: mov r8, r12
    r8 = v7701;

    // 0x180713b25: xor r8, rsi
    r8 = t95;

    // 0x180713b28: imul r8, rsi
    r8 = t96;

    // 0x180713b2c: mov rcx, r8
    rcx = v7832;

    // 0x180713b2f: shr rcx, 0x3c
    rcx = t97;

    // 0x180713b33: mov r9, r8
    r9 = v7832;

    // 0x180713b36: shr r9, 0x20
    r9 = t98;

    // 0x180713b3a: shr r9, cl
    r9 = t99;

    // 0x180713b3d: xor r9, r8
    r9 = t100;

    // 0x180713b40: imul r9, rsi
    r9 = t101;

    // 0x180713b44: xor r9, rax
    r9 = t102;

    // 0x180713b51: xor rcx, r9
    rcx = t103;

    // 0x180713b56: or rcx, rdi
    rcx = t104;

    // 0x180713b59: sete sil
    rsi = t105;

    // 0x180713b67: mov r8, r12
    r8 = v7701;

    // 0x180713b71: xor r8, rdi
    r8 = t106;

    // 0x180713b74: imul r8, rdi
    r8 = t107;

    // 0x180713b78: mov rcx, r8
    rcx = v7926;

    // 0x180713b7b: shr rcx, 0x3c
    rcx = t108;

    // 0x180713b7f: mov r9, r8
    r9 = v7926;

    // 0x180713b82: shr r9, 0x20
    r9 = t109;

    // 0x180713b86: shr r9, cl
    r9 = t110;

    // 0x180713b89: xor r9, r8
    r9 = t111;

    // 0x180713b8c: imul r9, rdi
    r9 = t112;

    // 0x180713b90: xor r9, rax
    r9 = t113;

    // 0x180713ba5: sete cl
    rcx = t114;

    // 0x180713ba8: and ecx, esi
    rcx = t115;

    // 0x180713bb1: mov rcx, r14
    rcx = v7470;

    // 0x180713c66: mov rsi, rbx
    rsi = v7609;

    // 0x180713c87: imul rsi, rdi
    rsi = v8227;

    // 0x180713cae: mov r11, r14
    r11 = v7470;

    // 0x180713cc0: add rdx, r8
    rdx = v8306;

    // 0x180713cee: mov rdi, r12
    rdi = v7701;

    // 0x180713cf1: xor rdi, rsi
    rdi = t116;

    // 0x180713cf4: imul rdi, rsi
    rdi = t117;

    // 0x180713cf8: mov rcx, rdi
    rcx = v8375;

    // 0x180713cfb: shr rcx, 0x3c
    rcx = t118;

    // 0x180713cff: mov r12, rdi
    r12 = v8375;

    // 0x180713d02: shr r12, 0x20
    r12 = t119;

    // 0x180713d06: shr r12, cl
    r12 = t120;

    // 0x180713d09: xor r12, rdi
    r12 = t121;

    // 0x180713d0c: imul r12, rsi
    r12 = t122;

    // 0x180713d10: xor r12, rax
    r12 = t123;

    // 0x180713d1a: mov rbx, qword ptr [r13 + 0x120]
    rbx = v6649;

    // 0x180713d2b: mov rdi, rbx
    rdi = v8433;

    // 0x180713d2e: xor rdi, rsi
    rdi = t124;

    // 0x180713d31: imul rdi, rsi
    rdi = t125;

    // 0x180713d35: mov rcx, rdi
    rcx = v8446;

    // 0x180713d38: shr rcx, 0x3c
    rcx = t126;

    // 0x180713d3c: mov rax, rdi
    rax = v8446;

    // 0x180713d3f: shr rax, 0x20
    rax = t127;

    // 0x180713d43: shr rax, cl
    rax = t128;

    // 0x180713d46: xor rax, rdi
    rax = t129;

    // 0x180713d53: mov r9, rbx
    r9 = v8433;

    // 0x180713d56: xor r9, r8
    r9 = t130;

    // 0x180713d59: imul r9, r8
    r9 = t131;

    // 0x180713d5d: mov rcx, r9
    rcx = v8493;

    // 0x180713d60: shr rcx, 0x3c
    rcx = t132;

    // 0x180713d64: mov rdi, r9
    rdi = v8493;

    // 0x180713d67: shr rdi, 0x20
    rdi = t133;

    // 0x180713d6b: shr rdi, cl
    rdi = t134;

    // 0x180713d6e: imul rax, rsi
    rax = t135;

    // 0x180713d72: xor rdi, r9
    rdi = t136;

    // 0x180713d75: imul rdi, r8
    rdi = t137;

    // 0x180713d79: xor rdi, rax
    rdi = t138;

    // 0x180713d86: mov r8, rbx
    r8 = v8433;

    // 0x180713d89: xor r8, rsi
    r8 = t139;

    // 0x180713d8c: imul r8, rsi
    r8 = t140;

    // 0x180713d90: mov rcx, r8
    rcx = v8555;

    // 0x180713d93: shr rcx, 0x3c
    rcx = t141;

    // 0x180713d97: mov r9, r8
    r9 = v8555;

    // 0x180713d9a: shr r9, 0x20
    r9 = t142;

    // 0x180713d9e: shr r9, cl
    r9 = t143;

    // 0x180713dab: xor rcx, rdi
    rcx = t144;

    // 0x180713dae: xor r9, r8
    r9 = t145;

    // 0x180713db1: imul r9, rsi
    r9 = t146;

    // 0x180713db5: xor r9, rax
    r9 = t147;

    // 0x180713dc2: xor rsi, r9
    rsi = t148;

    // 0x180713dd6: mov rdi, qword ptr [r13 + 0xc8]
    rdi = v6586;

    // 0x180713ddd: add rdi, rdx
    rdi = t149;

    // 0x180713dee: mov r10, qword ptr [rbp - 0x88]
    r10 = v7988;

    // 0x180713df5: imul rdi, r10
    rdi = t150;

    // 0x180713df9: add rdi, qword ptr [r13 + 0x50]
    rdi = t151;

    // 0x180713e04: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7545;

    // 0x180713e08: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8035;

    // 0x180713e14: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8103;

    // 0x180713e20: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8141;

    // 0x180713e41: add rdi, r12
    rdi = t152;

    // 0x180713e44: imul rdi, r10
    rdi = t153;

    // 0x180713e71: sub r8, rdi
    r8 = t154;

    // 0x180713e78: or rsi, rcx
    rsi = t155;

    // 0x180713e7b: sete sil
    rsi = t156;

    // 0x180713e89: mov r10, rbx
    r10 = v8433;

    // 0x180713e93: xor r10, r9
    r10 = t157;

    // 0x180713e96: imul r10, r9
    r10 = t158;

    // 0x180713e9a: mov rcx, r10
    rcx = v8862;

    // 0x180713e9d: shr rcx, 0x3c
    rcx = t159;

    // 0x180713ea1: mov r11, r10
    r11 = v8862;

    // 0x180713ea4: shr r11, 0x20
    r11 = t160;

    // 0x180713ea8: shr r11, cl
    r11 = t161;

    // 0x180713eab: xor r11, r10
    r11 = t162;

    // 0x180713eae: imul r11, r9
    r11 = t163;

    // 0x180713eb5: xor r11, rax
    r11 = t164;

    // 0x180713ec7: sete sil
    rsi = t165;

    // 0x180713ecb: mov r11, rsi
    r11 = v8933;

    // 0x180713edb: mov r10, rbx
    r10 = v8433;

    // 0x180713ede: xor r10, rsi
    r10 = t166;

    // 0x180713ee1: imul r10, rsi
    r10 = t167;

    // 0x180713ee5: mov rcx, r10
    rcx = v8950;

    // 0x180713ee8: shr rcx, 0x3c
    rcx = t168;

    // 0x180713eec: mov r9, r10
    r9 = v8950;

    // 0x180713eef: shr r9, 0x20
    r9 = t169;

    // 0x180713ef3: shr r9, cl
    r9 = t170;

    // 0x180713ef9: mov rbx, r11
    rbx = v8979;

    // 0x180713f03: xor r9, r10
    r9 = t171;

    // 0x180713f06: imul r9, rsi
    r9 = t172;

    // 0x180713f0a: xor r9, rax
    r9 = t173;

    // 0x180713f0d: add r8, rdi
    r8 = v8767;

    // 0x180713f10: sub r9, r8
    r9 = t174;

    // 0x180713f13: mov rcx, qword ptr [r13 + 0x198]
    rcx = v7324;

    // 0x180713f24: mov rdi, rcx
    rdi = v9033;

    // 0x180713f27: mov r10, rcx
    r10 = v9033;

    // 0x180713f31: mov rcx, rdi
    rcx = v9048;

    // 0x180713f38: mov rdx, rdi
    rdx = v9048;

    // 0x180713f4c: add rsi, r9
    rsi = t175;

    // 0x180713f60: mov rdi, r10
    rdi = v9039;

    // 0x180713f63: mov r11, r10
    r11 = v9039;

    // 0x180713f6d: mov rcx, rdi
    rcx = v9111;

    // 0x180713f74: mov r9, rdi
    r9 = v9111;

    // 0x180713fad: mov rcx, r10
    rcx = v9187;

    // 0x180713fb4: mov rdi, r10
    rdi = v9187;

    // 0x180713fd2: mov r10, r11
    r10 = v9102;

    // 0x180713fdc: mov rcx, r10
    rcx = v9245;

    // 0x180713fe3: mov r11, r10
    r11 = v9245;

    // 0x180714023: add rsi, r8
    rsi = v9017;

    // 0x18071403c: sub r14, rsi
    r14 = t176;

    // 0x18071404a: mov r12, r13
    r12 = v7426;

    // 0x18071405c: lea rcx, [rsi + r14]
    rcx = v9332;

    // 0x18071406a: sub r10, rcx
    r10 = t177;

    // 0x180714071: add rcx, r10
    rcx = v9405;

    // 0x18071407e: sub r15, rcx
    r15 = t178;

    // 0x18071408b: mov r13, qword ptr [rbp - 0x90]
    r13 = v7701;

    // 0x180714092: mov r11, r13
    r11 = v9441;

    // 0x180714095: xor r11, rdi
    r11 = t179;

    // 0x180714098: imul r11, rdi
    r11 = t180;

    // 0x18071409c: mov rcx, r11
    rcx = v9452;

    // 0x18071409f: shr rcx, 0x3c
    rcx = t181;

    // 0x1807140a3: mov r9, r11
    r9 = v9452;

    // 0x1807140a6: shr r9, 0x20
    r9 = t182;

    // 0x1807140aa: shr r9, cl
    r9 = t183;

    // 0x1807140ad: xor r9, r11
    r9 = t184;

    // 0x1807140ba: mov rbx, r13
    rbx = v9441;

    // 0x1807140bd: mov rdx, r13
    rdx = v9441;

    // 0x1807140c0: xor rbx, r11
    rbx = t185;

    // 0x1807140c3: imul rbx, r11
    rbx = t186;

    // 0x1807140c7: mov rcx, rbx
    rcx = v9501;

    // 0x1807140ca: shr rcx, 0x3c
    rcx = t187;

    // 0x1807140ce: mov r13, rbx
    r13 = v9501;

    // 0x1807140d1: shr r13, 0x20
    r13 = t188;

    // 0x1807140d5: shr r13, cl
    r13 = t189;

    // 0x1807140d8: imul r9, rdi
    r9 = t190;

    // 0x1807140dc: xor r13, rbx
    r13 = t191;

    // 0x1807140df: imul r13, r11
    r13 = t192;

    // 0x1807140ed: mov rax, qword ptr [rbp - 0x10]
    rax = v7428;

    // 0x1807140f1: mov r8, qword ptr [rbp - 0x40]
    r8 = v7545;

    // 0x180714103: xor r9, r13
    r9 = t193;

    // 0x180714125: sete cl
    rcx = t194;

    // 0x180714139: mov rdi, rdx
    rdi = v9492;

    // 0x18071413c: mov r9, rdx
    r9 = v9492;

    // 0x18071413f: xor r9, rax
    r9 = t195;

    // 0x180714142: imul r9, rax
    r9 = t196;

    // 0x180714146: mov rcx, r9
    rcx = v9645;

    // 0x180714149: shr rcx, 0x3c
    rcx = t197;

    // 0x18071414d: mov rdx, r12
    rdx = v9376;

    // 0x180714150: mov r12, r9
    r12 = v9645;

    // 0x180714153: shr r12, 0x20
    r12 = t198;

    // 0x180714157: shr r12, cl
    r12 = t199;

    // 0x180714164: mov rcx, qword ptr [rdx]
    rcx = v7305;

    // 0x18071416e: mov rcx, qword ptr [rdx + 8]
    rcx = v6646;

    // 0x180714179: mov rcx, qword ptr [rdx + 0x38]
    rcx = v6628;

    // 0x180714184: mov rcx, qword ptr [rdx + 0x78]
    rcx = v6507;

    // 0x18071418c: mov rcx, qword ptr [rdx + 0x80]
    rcx = v6626;

    // 0x18071419a: mov ecx, dword ptr [rdx + 0xa0]
    rcx = t200;

    // 0x1807141a7: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v6368;

    // 0x1807141b5: mov rcx, qword ptr [rdx + 0x138]
    rcx = v6378;

    // 0x1807141df: mov rcx, qword ptr [rdx + 0x1a0]
    rcx = v7337;

    // 0x1807141f4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7619;

    // 0x1807141fc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8693;

    // 0x180714200: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8065;

    // 0x180714208: mov rbx, rcx
    rbx = v9833;

    // 0x18071420b: xor r12, r9
    r12 = t201;

    // 0x18071420e: imul r12, rax
    r12 = t202;

    // 0x180714212: xor r12, r13
    r12 = t203;

    // 0x180714222: sete r12b
    r12 = t204;

    // 0x180714234: mov rax, rdi
    rax = v9634;

    // 0x180714237: xor rax, rdx
    rax = t205;

    // 0x18071423a: imul rax, rdx
    rax = t206;

    // 0x18071423e: mov rcx, rax
    rcx = v9918;

    // 0x180714241: shr rcx, 0x3c
    rcx = t207;

    // 0x180714245: mov r9, rax
    r9 = v9918;

    // 0x180714248: shr r9, 0x20
    r9 = t208;

    // 0x18071424c: shr r9, cl
    r9 = t209;

    // 0x18071424f: mov rcx, rbx
    rcx = v9871;

    // 0x180714252: mov r11, qword ptr [rbp - 0x20]
    r11 = v8710;

    // 0x180714256: mov r11, qword ptr [r11 + rbx]
    r11 = v9858;

    // 0x180714261: mov r11, qword ptr [rbp - 0x30]
    r11 = v8727;

    // 0x180714265: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8179;

    // 0x18071426d: xor r9, rax
    r9 = t210;

    // 0x180714270: imul r9, rdx
    r9 = t211;

    // 0x180714274: mov rax, qword ptr [rbp - 0xb8]
    rax = v9619;

    // 0x18071427b: mov edx, eax
    rdx = t212;

    // 0x18071427d: and dl, r12b
    rdx = t213;

    // 0x180714280: and dl, r8b
    rdx = t214;

    // 0x180714283: xor r9, r13
    r9 = t215;

    // 0x180714295: sete al
    rax = t216;

    // 0x180714298: mov ebx, eax
    rbx = t217;

    // 0x1807142a7: xor rdi, r8
    rdi = t218;

    // 0x1807142aa: imul rdi, r8
    rdi = t219;

    // 0x1807142ae: mov rcx, rdi
    rcx = v10054;

    // 0x1807142b1: shr rcx, 0x3c
    rcx = t220;

    // 0x1807142b5: mov r9, rdi
    r9 = v10054;

    // 0x1807142b8: shr r9, 0x20
    r9 = t221;

    // 0x1807142bc: shr r9, cl
    r9 = t222;

    // 0x1807142c9: mov r11, qword ptr [rbp - 0x48]
    r11 = v8318;

    // 0x1807142cd: mov r11, qword ptr [rcx + r11]
    r11 = v9966;

    // 0x1807142d5: xor r9, rdi
    r9 = t223;

    // 0x1807142d8: imul r9, r8
    r9 = t224;

    // 0x1807142dc: xor r9, r13
    r9 = t225;

    // 0x1807142df: sub r9, rsi
    r9 = t226;

    // 0x1807142e2: sub r9, r14
    r9 = v10118;

    // 0x1807142e5: sub r9, r10
    r9 = v10126;

    // 0x1807142e8: sub r9, r15
    r9 = v10134;

    // 0x1807142f5: add rax, r9
    rax = t227;

    // 0x1807142f8: add rsi, qword ptr [rbp - 0xc0]
    rsi = t228;

    // 0x1807142ff: add rsi, r14
    rsi = v10160;

    // 0x180714302: add rsi, r10
    rsi = v10168;

    // 0x180714305: add rsi, r15
    rsi = v10176;

    // 0x180714312: add rcx, rsi
    rcx = t229;

    // 0x18071431e: mov rdi, rdx
    rdi = v10204;

    // 0x180714321: add rcx, rax
    rcx = v10194;

    // 0x180714332: mov r8, qword ptr [rbp - 0x10]
    r8 = v7428;

    // 0x180714339: mov rax, qword ptr [rbp - 0xe0]
    rax = v9702;

    // 0x180714340: sub rax, rcx
    rax = t230;

    // 0x18071434d: add rdx, rax
    rdx = t231;

    // 0x18071435b: or r9, qword ptr [rbp - 0x60]
    r9 = v7515;

    // 0x180714379: or rax, rdi
    rax = v10304;

    // 0x18071437c: mov rbx, rdi
    rbx = v10215;

    // 0x180714383: imul rdx, rax
    rdx = v10259;

    // 0x180714387: mov rdi, rax
    rdi = v10322;

    // 0x18071438e: add rsi, rdx
    rsi = t232;

    // 0x1807143a2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7470;

    // 0x1807143a9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9715;

    // 0x1807143b0: sub rcx, rdx
    rcx = t233;

    // 0x1807143b3: sub rcx, rax
    rcx = t234;

    // 0x1807143b6: mov rsi, rcx
    rsi = v10399;

    // 0x1807143c3: add rcx, rsi
    rcx = t235;

    // 0x1807143d6: imul rcx, rdi
    rcx = v10411;

    // 0x1807143da: add rsi, rcx
    rsi = t236;

    // 0x1807143e1: mov r15, qword ptr [rbp - 0x18]
    r15 = v9728;

    // 0x1807143e5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9755;

    // 0x1807143ec: sub r15, rcx
    r15 = t237;

    // 0x1807143ef: mov rax, qword ptr [rbp - 0x88]
    rax = v7988;

    // 0x1807143f6: imul rax, r15
    rax = t238;

    // 0x1807143fa: add rcx, rax
    rcx = t239;

    // 0x1807143fd: mov rsi, r11
    rsi = v10087;

    // 0x180714400: sub rsi, rcx
    rsi = t240;

    // 0x18071440b: add rax, rsi
    rax = v10474;

    // 0x18071440e: sub r15, rax
    r15 = t241;

    // 0x18071442e: mov r8, rax
    r8 = v10534;

    // 0x180714431: mov rax, rdx
    rax = v10387;

    // 0x180714434: sub rax, rcx
    rax = t242;

    // 0x180714437: add rax, rdi
    rax = t243;

    // 0x18071443a: add rcx, rsi
    rcx = v10478;

    // 0x18071443d: sub rax, rsi
    rax = v10554;

    // 0x180714440: mov r11, qword ptr [rbp - 0x98]
    r11 = v8979;

    // 0x180714447: mov rsi, r11
    rsi = v10578;

    // 0x18071444a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9392;

    // 0x180714451: or rsi, r14
    rsi = v10582;

    // 0x180714454: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9342;

    // 0x18071445b: or rsi, r10
    rsi = v10591;

    // 0x180714462: sub rax, rsi
    rax = v10570;

    // 0x18071446f: add rdi, rax
    rdi = t244;

    // 0x180714472: add rcx, rsi
    rcx = v10562;

    // 0x180714475: mov rax, r15
    rax = v10508;

    // 0x180714478: sub rax, rsi
    rax = v10630;

    // 0x180714480: add rcx, rdi
    rcx = v10622;

    // 0x180714483: sub rax, rdi
    rax = v10632;

    // 0x18071448a: add rax, rcx
    rax = v10644;

    // 0x180714491: mov rax, qword ptr [rbp - 0xf8]
    rax = v9741;

    // 0x180714498: mov rdi, rax
    rdi = v10683;

    // 0x18071449b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9820;

    // 0x1807144a2: sub rax, rcx
    rax = t245;

    // 0x1807144ad: add rax, rcx
    rax = v10687;

    // 0x1807144be: mov rax, r8
    rax = v10542;

    // 0x1807144c5: sub rdi, r8
    rdi = t246;

    // 0x1807144d2: add rdi, r8
    rdi = t247;

    // 0x1807144d5: or r9, r11
    r9 = v10278;

    // 0x1807144d8: imul r9, rdi
    r9 = v10738;

    // 0x1807144dc: add rax, r9
    rax = t248;

    // 0x1807144df: sub r8, rax
    r8 = t249;

    // 0x1807144e2: add rdx, r8
    rdx = t250;

    // 0x1807144e9: add r9, rdx
    r9 = v10753;

    // 0x1807144ec: sub rdi, r9
    rdi = t251;

    // 0x1807144ef: mov r12, rdi
    r12 = v10793;

    // 0x1807144fb: mov r10, qword ptr [rbp - 0x100]
    r10 = v9951;

    // 0x18071452d: mov r14, r10
    r14 = v10809;

    // 0x18071453a: mov rbx, r10
    rbx = v10809;

    // 0x180714570: mov rsi, r10
    rsi = v10809;

    // 0x1807145ba: sub r8, rdx
    r8 = v10765;

    // 0x1807145bd: sub r8, r12
    r8 = v11115;

    // 0x1807145c0: add r8, rcx
    r8 = t252;

    // 0x1807145c3: add r9, qword ptr [rbp - 0x10]
    r9 = t253;

    // 0x1807145c7: sub rdi, r12
    rdi = v10793;

    // 0x1807145ca: add r9, r12
    r9 = v11139;

    // 0x1807145cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9574;

    // 0x1807145d5: sub rdi, r8
    rdi = v11147;

    // 0x1807145d8: add r9, r8
    r9 = v11155;

    // 0x1807145e5: add rax, r9
    rax = t254;

    // 0x1807145e8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10215;

    // 0x1807145f0: add rax, rdi
    rax = v11187;

    // 0x1807145f7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8622;

    // 0x1807145fb: add rdi, qword ptr [rbp - 0x128]
    rdi = t255;

    // 0x180714602: mov rax, qword ptr [rbp - 0x158]
    rax = v7562;

    // 0x180714609: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8643;

    // 0x18071460d: sub rcx, rax
    rcx = t256;

    // 0x180714610: sub rdi, rax
    rdi = t257;

    // 0x180714613: mov rax, qword ptr [rbp - 0x48]
    rax = v10322;

    // 0x180714617: imul rcx, rax
    rcx = v11234;

    // 0x18071461b: imul rdi, rax
    rdi = v11242;

    // 0x18071461f: mov rax, qword ptr [rbp - 0x160]
    rax = v7590;

    // 0x180714626: add rcx, rax
    rcx = t258;

    // 0x18071462d: add rdi, rax
    rdi = t259;

    // 0x180714634: mov rax, rsi
    rax = v11195;

    // 0x180714637: or rax, rdx
    rax = v11163;

    // 0x180714644: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9781;

    // 0x18071464b: imul rbx, rcx
    rbx = t260;

    // 0x180714653: add rbx, rcx
    rbx = v11311;

    // 0x180714656: mov r12, qword ptr [rbp - 0x90]
    r12 = v7701;

    // 0x18071465d: mov rcx, r12
    rcx = v11329;

    // 0x180714660: shr rcx, 0x1a
    rcx = t261;

    // 0x180714664: shl ecx, 6
    rcx = t262;

    // 0x180714667: mov eax, r12d
    rax = t263;

    // 0x18071466a: shr eax, 0x14
    rax = t264;

    // 0x18071466d: and eax, 0x3f
    rax = t265;

    // 0x180714670: or eax, ecx
    rax = t266;

    // 0x180714672: mov ecx, r12d
    rcx = t267;

    // 0x180714675: and ecx, 0x1fff
    rcx = t268;

    // 0x18071467b: shl ecx, 6
    rcx = t269;

    // 0x18071467e: mov edx, r12d
    rdx = t270;

    // 0x180714681: shl edx, 6
    rdx = t271;

    // 0x180714684: and edx, 0x3f80000
    rdx = t272;

    // 0x18071468a: or edx, ecx
    rdx = t273;

    // 0x18071468c: mov r9, qword ptr [rbp - 0x120]
    r9 = v9768;

    // 0x180714693: mov rsi, r9
    rsi = v11421;

    // 0x18071469a: mov edi, edx
    rdi = t273;

    // 0x18071469c: shr edi, 1
    rdi = t274;

    // 0x1807146a0: adc eax, 0
    rax = t275;

    // 0x1807146a3: mov ecx, eax
    rcx = t275;

    // 0x1807146a5: shl ecx, 0x19
    rcx = t276;

    // 0x1807146a8: or ecx, edi
    rcx = t277;

    // 0x1807146aa: mov edx, ecx
    rdx = t277;

    // 0x1807146ac: lea edi, [rcx + rsi]
    rdi = t277;

    // 0x1807146b1: mov esi, edi
    rsi = t277;

    // 0x1807146b3: sub edi, ecx
    rdi = t277;

    // 0x1807146b5: mov r8d, edi
    r8 = t277;

    // 0x1807146b8: shl rdi, 0x1b
    rdi = t278;

    // 0x1807146c5: or rcx, rdi
    rcx = v11500;

    // 0x1807146c8: and edx, 0x7ffffe0
    rdx = t279;

    // 0x1807146d4: and esi, r10d
    rsi = t280;

    // 0x1807146d7: and r8d, r10d
    r8 = t281;

    // 0x1807146da: mov rdi, r9
    rdi = v11421;

    // 0x1807146e1: shr eax, 2
    rax = t282;

    // 0x1807146e4: mov r11d, eax
    r11 = t282;

    // 0x1807146f4: adc ax, di
    rax = t283;

    // 0x1807146f7: sub eax, r11d
    rax = t284;

    // 0x1807146fa: shl rax, 0x36
    rax = t285;

    // 0x180714702: sub r9d, ecx
    r9 = t286;

    // 0x18071470f: and rcx, r13
    rcx = t287;

    // 0x180714712: or rcx, rax
    rcx = t288;

    // 0x18071471f: and rsi, rcx
    rsi = t289;

    // 0x180714722: shr rcx, 0x26
    rcx = t290;

    // 0x180714730: mov rax, rcx
    rax = v11664;

    // 0x180714733: mul rdx
    rax = t291;
    rdx = t292;

    // 0x180714736: mov rdi, rax
    rdi = v11675;

    // 0x180714739: mov r8, rdx
    r8 = v11676;

    // 0x18071473c: imul eax, ecx, 0xb56
    rax = t293;

    // 0x180714742: add r8d, eax
    r8 = t294;

    // 0x18071474f: mov rax, rsi
    rax = v11657;

    // 0x180714752: mul rcx
    rax = t295;
    rdx = t296;

    // 0x180714755: add r9d, edx
    r9 = t297;

    // 0x180714758: add rax, rdi
    rax = t298;

    // 0x18071475b: adc r9d, r8d
    r9 = t299;

    // 0x18071475e: mov ecx, eax
    rcx = t300;

    // 0x180714760: and ecx, r10d
    rcx = t301;

    // 0x180714769: mov edx, eax
    rdx = t302;

    // 0x18071476b: and edx, r15d
    rdx = t303;

    // 0x18071476e: add edx, edx
    rdx = t304;

    // 0x180714770: add r15d, eax
    r15 = t305;

    // 0x180714773: and r15d, r10d
    r15 = t306;

    // 0x180714776: neg edx
    rdx = t307;

    // 0x180714778: lea edi, [rax + rdx]
    rdi = t308;

    // 0x18071477b: add edi, 0x460cb9
    rdi = t309;

    // 0x180714781: and edi, r10d
    rdi = t310;

    // 0x180714784: mov rdx, rax
    rdx = v11716;

    // 0x180714787: shr rdx, 0x1b
    rdx = t311;

    // 0x18071478b: mov esi, edx
    rsi = t312;

    // 0x18071478d: and esi, r10d
    rsi = t313;

    // 0x180714790: mov r8, rax
    r8 = v11716;

    // 0x180714793: shr r8, 0x1a
    r8 = t314;

    // 0x180714797: and r8d, 0x527138c
    r8 = t315;

    // 0x1807147a4: seta r14b
    r14 = t316;

    // 0x1807147ab: adc edx, 0x69389c6
    rdx = t317;

    // 0x1807147b1: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8742;

    // 0x1807147bf: mov r11, qword ptr [rbp - 0x50]
    r11 = v10087;

    // 0x1807147c7: mov ecx, edx
    rcx = t317;

    // 0x1807147c9: sub ecx, r8d
    rcx = t318;

    // 0x1807147cc: sub ecx, r14d
    rcx = t319;

    // 0x1807147cf: mov r15d, ecx
    r15 = t319;

    // 0x1807147d2: shl rcx, 0x1b
    rcx = t320;

    // 0x1807147d6: or rcx, rdi
    rcx = t321;

    // 0x1807147d9: shl r9d, 0xa
    r9 = t322;

    // 0x1807147dd: mov rdi, rax
    rdi = v11716;

    // 0x1807147e0: shr rdi, 0x36
    rdi = t323;

    // 0x1807147e4: or edi, r9d
    rdi = t324;

    // 0x1807147e7: and r15d, r10d
    r15 = t325;

    // 0x1807147ea: and edx, r10d
    rdx = t326;

    // 0x1807147ed: shr rax, 0x35
    rax = t327;

    // 0x1807147f1: and eax, 0xd3
    rax = t328;

    // 0x1807147fc: seta r10b
    r10 = t329;

    // 0x180714800: or r8d, r14d
    r8 = t330;

    // 0x180714803: neg r8d
    r8 = t331;

    // 0x180714810: sete r15b
    r15 = t332;

    // 0x180714814: and r15d, r14d
    r15 = t333;

    // 0x180714817: or r15d, r10d
    r15 = t334;

    // 0x18071481a: add r15d, eax
    r15 = t335;

    // 0x18071481f: mov r10, qword ptr [rbp - 0x130]
    r10 = v9658;

    // 0x180714826: mov r14, qword ptr [rbp - 0x68]
    r14 = v10217;

    // 0x18071482d: mov rax, qword ptr [rbp - 0x60]
    rax = v10359;

    // 0x180714835: mov rax, qword ptr [rbp - 0x58]
    rax = v10441;

    // 0x18071483d: mov rax, qword ptr [rbp - 0x18]
    rax = v10664;

    // 0x180714845: mov rax, qword ptr [rbp - 0x10]
    rax = v11201;

    // 0x180714850: mov rax, qword ptr [rbp - 0x80]
    rax = v11262;

    // 0x18071485b: mov rax, qword ptr [rbp - 0x78]
    rax = v11281;

    // 0x18071486d: adc di, 0
    rdi = t336;

    // 0x180714871: sub edi, r15d
    rdi = t337;

    // 0x180714874: and rcx, r13
    rcx = t338;

    // 0x180714877: add edi, 0x69
    rdi = t339;

    // 0x18071487a: shl rdi, 0x36
    rdi = t340;

    // 0x18071487e: or rcx, rdi
    rcx = t341;

    // 0x180714881: mov r9, qword ptr [rbp - 0x98]
    r9 = v8979;

    // 0x180714888: mov rdx, r9
    rdx = v12226;

    // 0x18071488b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8799;

    // 0x180714892: or rdx, rdi
    rdx = v12230;

    // 0x18071489f: imul rax, r12
    rax = t342;

    // 0x1807148a3: sub rax, rcx
    rax = t343;

    // 0x1807148aa: add rax, rcx
    rax = v12219;

    // 0x1807148ad: mov rsi, r12
    rsi = v11329;

    // 0x1807148b0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9039;

    // 0x1807148b7: sub rsi, rcx
    rsi = t344;

    // 0x1807148c2: add rsi, rcx
    rsi = v12267;

    // 0x1807148e1: sub rcx, rax
    rcx = t345;

    // 0x1807148e4: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9342;

    // 0x1807148ef: sub rdx, rax
    rdx = t346;

    // 0x1807148f2: sub r11, rax
    r11 = t347;

    // 0x1807148f5: mov rsi, r12
    rsi = v11329;

    // 0x1807148f8: sub rsi, rax
    rsi = t348;

    // 0x1807148fb: add rax, rcx
    rax = v12257;

    // 0x1807148fe: sub rdx, rcx
    rdx = v12315;

    // 0x180714901: sub r11, rcx
    r11 = v12323;

    // 0x180714904: mov r8, r11
    r8 = v12357;

    // 0x180714907: sub rsi, rcx
    rsi = v12333;

    // 0x18071490a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9392;

    // 0x180714915: add rax, rdx
    rax = v12341;

    // 0x180714918: mov rcx, r8
    rcx = v12365;

    // 0x18071491b: sub rcx, rdx
    rcx = v12389;

    // 0x18071491e: sub rsi, rdx
    rsi = v12367;

    // 0x180714921: mov r12, qword ptr [rbp - 0x28]
    r12 = v9574;

    // 0x180714929: add rax, rcx
    rax = v12381;

    // 0x18071492c: sub rsi, rcx
    rsi = v12399;

    // 0x18071492f: mov r15, qword ptr [rbp - 0x20]
    r15 = v10215;

    // 0x180714937: add rsi, rax
    rsi = v12413;

    // 0x18071493a: mov r8, qword ptr [rbp - 0x138]
    r8 = v9807;

    // 0x180714952: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9794;

    // 0x18071496c: mov r8, rdx
    r8 = v12475;

    // 0x180714976: mov eax, dword ptr [rbp - 0x30]
    rax = t349;

    // 0x180714979: and al, byte ptr [rbp - 0x38]
    rax = t350;

    // 0x18071497c: and al, byte ptr [rbp - 0x40]
    rax = t351;

    // 0x180714982: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9619;

    // 0x18071498b: or rdx, qword ptr [rbp - 0x70]
    rdx = v10304;

    // 0x180714993: imul rdx, rcx
    rdx = v12467;

    // 0x1807149b3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v8415;

    // 0x1807149ba: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9689;

    // 0x1807149c1: lea rax, [r8 + rdx]
    rax = t352;

    // 0x1807149cf: sub rcx, rax
    rcx = t353;

    // 0x1807149d6: add rdx, rcx
    rdx = v12577;

    // 0x1807149d9: mov rsi, rdx
    rsi = v12597;

    // 0x1807149e6: sub rdx, rsi
    rdx = t354;

    // 0x1807149e9: add rcx, rax
    rcx = v12581;

    // 0x1807149f6: add rax, rcx
    rax = t355;

    // 0x1807149fd: add rax, rdx
    rax = v12627;

    // 0x180714a25: imul rcx, qword ptr [rbp - 0x88]
    rcx = t356;

    // 0x180714a37: add rax, rcx
    rax = t357;

    // 0x180714a3e: sub rcx, rax
    rcx = v12681;

    // 0x180714a4b: add rdx, rcx
    rdx = t358;

    // 0x180714a52: sub rcx, rdx
    rcx = v12699;

    // 0x180714a5f: add rsi, rcx
    rsi = t359;

    // 0x180714a66: sub rcx, rsi
    rcx = v12721;

    // 0x180714a73: add rdi, rcx
    rdi = t360;

    // 0x180714a7a: sub rcx, rdi
    rcx = v12743;

    // 0x180714a87: add r8, rcx
    r8 = t361;

    // 0x180714a8e: sub rcx, r8
    rcx = v12765;

    // 0x180714a9b: add r9, rcx
    r9 = t362;

    // 0x180714aa2: add rax, qword ptr [rbp - 0x170]
    rax = v8670;

    // 0x180714aa9: add rax, rdx
    rax = v12809;

    // 0x180714aac: add rax, rsi
    rax = v12817;

    // 0x180714aaf: add rax, rdi
    rax = v12825;

    // 0x180714ab2: add rax, r8
    rax = v12833;

    // 0x180714ab5: add rax, r9
    rax = v12841;

    // 0x180714ac2: add rcx, rax
    rcx = t363;

    // 0x180714ac5: add rcx, r14
    rcx = t364;

    // 0x180714ac8: mov r12, r10
    r12 = v12075;

    // 0x180714ad2: pop rbp
    rbp = v6388;

    // 0x1803b3535: mov rsp, r12
    rsp = v12875;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12090;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12103;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12116;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12129;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6537;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6354;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6358;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12142;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6842;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6368;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12155;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11321;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12435;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6388;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6638;

    // 0x1803b3545: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t372;
    *(uint8_t*)0x7fff001fee7e = t373;
    *(uint8_t*)0x7fff001fee7d = t374;
    *(uint8_t*)0x7fff001fee7c = t375;
    *(uint8_t*)0x7fff001fee7b = t376;
    *(uint8_t*)0x7fff001fee7a = t377;
    *(uint8_t*)0x7fff001fee79 = t378;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t400;
    *(uint8_t*)0x7fff001feee6 = t401;
    *(uint8_t*)0x7fff001feee5 = t402;
    *(uint8_t*)0x7fff001feee4 = t403;
    *(uint8_t*)0x7fff001feee3 = t404;
    *(uint8_t*)0x7fff001feee2 = t405;
    *(uint8_t*)0x7fff001feee1 = t406;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t407;
    *(uint8_t*)0x7fff001feefe = t408;
    *(uint8_t*)0x7fff001feefd = t409;
    *(uint8_t*)0x7fff001feefc = t410;
    *(uint8_t*)0x7fff001feefb = t411;
    *(uint8_t*)0x7fff001feefa = t412;
    *(uint8_t*)0x7fff001feef9 = t413;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t414;
    *(uint8_t*)0x7fff001fef0e = t415;
    *(uint8_t*)0x7fff001fef0d = t416;
    *(uint8_t*)0x7fff001fef0c = t417;
    *(uint8_t*)0x7fff001fef0b = t418;
    *(uint8_t*)0x7fff001fef0a = t419;
    *(uint8_t*)0x7fff001fef09 = t420;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t435;
    *(uint8_t*)0x7fff001fef7e = t436;
    *(uint8_t*)0x7fff001fef7d = t437;
    *(uint8_t*)0x7fff001fef7c = t438;
    *(uint8_t*)0x7fff001fef7b = t439;
    *(uint8_t*)0x7fff001fef7a = t440;
    *(uint8_t*)0x7fff001fef79 = t441;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t442;
    *(uint8_t*)0x7fff001fefbe = t443;
    *(uint8_t*)0x7fff001fefbd = t444;
    *(uint8_t*)0x7fff001fefbc = t445;
    *(uint8_t*)0x7fff001fefbb = t446;
    *(uint8_t*)0x7fff001fefba = t447;
    *(uint8_t*)0x7fff001fefb9 = t448;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803cb250: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180213edd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180213eeb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180213efd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180213f0f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180213f24: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18078faf7: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18078fb2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf0e8df895deb5607;

    // 0x18078fb32: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v2861;

    // 0x18078fb45: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf0e8df895deb5608;

    // 0x18078fb56: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x18078fb7e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa5bf8097f0965525;

    // 0x18078fb92: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa5bf8097f0965526;

    // 0x18078fbca: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x5001d61bf43fa90c;

    // 0x18078fbd9: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3029;

    // 0x18078fca7: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v3207;

    // 0x18078fcd2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3344;

    // 0x18078fcec: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t449;
    *(uint8_t*)0x7fff001fed56 = t450;
    *(uint8_t*)0x7fff001fed55 = t451;
    *(uint8_t*)0x7fff001fed54 = t452;
    *(uint8_t*)0x7fff001fed53 = t453;
    *(uint8_t*)0x7fff001fed52 = t454;
    *(uint8_t*)0x7fff001fed51 = t455;
    *(uint64_t*)0x7fff001fed50 = v3363;

    // 0x18078fd45: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x23e662a448772799;

    // 0x18078fd55: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3486;

    // 0x18078fe23: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3718;

    // 0x18078fe42: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3512;

    // 0x18078fe7a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x84b6bd90dff2deb0;

    // 0x18078fe81: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3839;

    // 0x18078fe8a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t456;
    *(uint8_t*)0x7fff001fee16 = t457;
    *(uint8_t*)0x7fff001fee15 = t458;
    *(uint8_t*)0x7fff001fee14 = t459;
    *(uint8_t*)0x7fff001fee13 = t460;
    *(uint8_t*)0x7fff001fee12 = t461;
    *(uint8_t*)0x7fff001fee11 = t462;
    *(uint64_t*)0x7fff001fee10 = v3852;

    // 0x18078fe93: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t463;
    *(uint8_t*)0x7fff001fed9e = t464;
    *(uint8_t*)0x7fff001fed9d = t465;
    *(uint8_t*)0x7fff001fed9c = t466;
    *(uint8_t*)0x7fff001fed9b = t467;
    *(uint8_t*)0x7fff001fed9a = t468;
    *(uint8_t*)0x7fff001fed99 = t469;
    *(uint64_t*)0x7fff001fed98 = v3865;

    // 0x18078fea2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint64_t*)0x7fff001fed88 = v3878;

    // 0x18078feb1: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3891;

    // 0x18078fec0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t477;
    *(uint8_t*)0x7fff001fed76 = t478;
    *(uint8_t*)0x7fff001fed75 = t479;
    *(uint8_t*)0x7fff001fed74 = t480;
    *(uint8_t*)0x7fff001fed73 = t481;
    *(uint8_t*)0x7fff001fed72 = t482;
    *(uint8_t*)0x7fff001fed71 = t483;
    *(uint64_t*)0x7fff001fed70 = v3904;

    // 0x18078fecf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v3917;

    // 0x18078fedb: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3930;

    // 0x18078feea: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3943;

    // 0x18078fef9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3956;

    // 0x18078ff3e: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4019;

    // 0x18078ff4f: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4048;

    // 0x18078ffde: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4217;

    // 0x18079001e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4297;

    // 0x180790022: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x180790045: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4358;

    // 0x18079006c: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3971;

    // 0x1807900af: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v4479;

    // 0x1807901c6: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4803;

    // 0x18079020f: cmp r13, rax
    *(bytes<0>*)<sym> = t491;

    // 0x18079027b: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4917;

    // 0x180790289: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5058;

    // 0x1807902a6: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5102;

    // 0x1807902b3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5124;

    // 0x1807902ed: mov qword ptr [r10], rsi
    *(uint64_t*)0x7fff001fee40 = v5066;

    // 0x1807902f3: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v5229;

    // 0x18079030b: mov qword ptr [r10 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v5269;

    // 0x180790319: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5297;

    // 0x18079039d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5439;

    // 0x1807903b5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5472;

    // 0x1807903d4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5507;

    // 0x1807903f3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5542;

    // 0x180790451: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t499;
    *(uint8_t*)0x7fff001feec6 = t500;
    *(uint8_t*)0x7fff001feec5 = t501;
    *(uint8_t*)0x7fff001feec4 = t502;
    *(uint8_t*)0x7fff001feec3 = t503;
    *(uint8_t*)0x7fff001feec2 = t504;
    *(uint8_t*)0x7fff001feec1 = t505;
    *(uint64_t*)0x7fff001feec0 = v5669;

    // 0x1807904a9: mov qword ptr [r11 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t506;
    *(uint8_t*)0x7fff001feee6 = t507;
    *(uint8_t*)0x7fff001feee5 = t508;
    *(uint8_t*)0x7fff001feee4 = t509;
    *(uint8_t*)0x7fff001feee3 = t510;
    *(uint8_t*)0x7fff001feee2 = t511;
    *(uint8_t*)0x7fff001feee1 = t512;
    *(uint64_t*)0x7fff001feee0 = v5754;

    // 0x1807904e0: mov qword ptr [r14 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v5818;

    // 0x18079051f: mov qword ptr [r14 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v5882;

    // 0x1807905a1: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v6032;

    // 0x1807905cc: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v6067;

    // 0x180790610: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v6138;

    // 0x18079062c: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6167;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t520;
    *(uint8_t*)0x7fff001feff6 = t521;
    *(uint8_t*)0x7fff001feff5 = t522;
    *(uint8_t*)0x7fff001feff4 = t523;
    *(uint8_t*)0x7fff001feff3 = t524;
    *(uint8_t*)0x7fff001feff2 = t525;
    *(uint8_t*)0x7fff001feff1 = t526;
    *(uint64_t*)0x7fff001feff0 = v6374;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t527;
    *(uint8_t*)0x7fff001fefee = t528;
    *(uint8_t*)0x7fff001fefed = t529;
    *(uint8_t*)0x7fff001fefec = t530;
    *(uint8_t*)0x7fff001fefeb = t531;
    *(uint8_t*)0x7fff001fefea = t532;
    *(uint8_t*)0x7fff001fefe9 = t533;
    *(uint64_t*)0x7fff001fefe8 = v6332;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t534;
    *(uint8_t*)0x7fff001fefe6 = t535;
    *(uint8_t*)0x7fff001fefe5 = t536;
    *(uint8_t*)0x7fff001fefe4 = t537;
    *(uint8_t*)0x7fff001fefe3 = t538;
    *(uint8_t*)0x7fff001fefe2 = t539;
    *(uint8_t*)0x7fff001fefe1 = t540;
    *(uint64_t*)0x7fff001fefe0 = v6366;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t542;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v6646;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v6641;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t557;
    *(uint8_t*)0x7fff001fee2e = t558;
    *(uint8_t*)0x7fff001fee2d = t559;
    *(uint8_t*)0x7fff001fee2c = t560;
    *(uint8_t*)0x7fff001fee2b = t561;
    *(uint8_t*)0x7fff001fee2a = t562;
    *(uint8_t*)0x7fff001fee29 = t563;
    *(uint64_t*)0x7fff001fee28 = t78;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t564;
    *(uint8_t*)0x7fff001fee56 = t565;
    *(uint8_t*)0x7fff001fee55 = t566;
    *(uint8_t*)0x7fff001fee54 = t567;
    *(uint8_t*)0x7fff001fee53 = t568;
    *(uint8_t*)0x7fff001fee52 = t569;
    *(uint8_t*)0x7fff001fee51 = t563;
    *(uint64_t*)0x7fff001fee50 = v6704;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t550;
    *(uint8_t*)0x7fff001fee7e = t551;
    *(uint8_t*)0x7fff001fee7d = t552;
    *(uint8_t*)0x7fff001fee7c = t553;
    *(uint8_t*)0x7fff001fee7b = t554;
    *(uint8_t*)0x7fff001fee7a = t555;
    *(uint8_t*)0x7fff001fee79 = t556;
    *(uint64_t*)0x7fff001fee78 = v6628;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t550;
    *(uint8_t*)0x7fff001fee2e = t551;
    *(uint8_t*)0x7fff001fee2d = t552;
    *(uint8_t*)0x7fff001fee2c = t553;
    *(uint8_t*)0x7fff001fee2b = t554;
    *(uint8_t*)0x7fff001fee2a = t555;
    *(uint8_t*)0x7fff001fee29 = t556;
    *(uint64_t*)0x7fff001fee28 = v6718;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v6643;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6829;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t577;
    *(uint8_t*)0x7fff001feebe = t578;
    *(uint8_t*)0x7fff001feebd = t579;
    *(uint8_t*)0x7fff001feebc = t580;
    *(uint8_t*)0x7fff001feebb = t581;
    *(uint8_t*)0x7fff001feeba = t582;
    *(uint8_t*)0x7fff001feeb9 = t583;
    *(uint64_t*)0x7fff001feeb8 = v6507;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t550;
    *(uint8_t*)0x7fff001feec6 = t551;
    *(uint8_t*)0x7fff001feec5 = t552;
    *(uint8_t*)0x7fff001feec4 = t553;
    *(uint8_t*)0x7fff001feec3 = t554;
    *(uint8_t*)0x7fff001feec2 = t555;
    *(uint8_t*)0x7fff001feec1 = t556;
    *(uint64_t*)0x7fff001feec0 = v6626;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t584;
    *(uint8_t*)0x7fff001feece = t585;
    *(uint8_t*)0x7fff001feecd = t586;
    *(uint8_t*)0x7fff001feecc = t587;
    *(uint8_t*)0x7fff001feecb = t588;
    *(uint8_t*)0x7fff001feeca = t589;
    *(uint8_t*)0x7fff001feec9 = t590;
    *(uint64_t*)0x7fff001feec8 = v6537;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t591;
    *(uint8_t*)0x7fff001feee6 = t592;
    *(uint8_t*)0x7fff001feee5 = t593;
    *(uint8_t*)0x7fff001feee4 = t594;
    *(uint8_t*)0x7fff001feee3 = t595;
    *(uint8_t*)0x7fff001feee2 = t596;
    *(uint8_t*)0x7fff001feee1 = t597;
    *(uint64_t*)0x7fff001feee0 = v6354;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t598;
    *(uint8_t*)0x7fff001feefe = t599;
    *(uint8_t*)0x7fff001feefd = t600;
    *(uint8_t*)0x7fff001feefc = t601;
    *(uint8_t*)0x7fff001feefb = t602;
    *(uint8_t*)0x7fff001feefa = t603;
    *(uint8_t*)0x7fff001feef9 = t604;
    *(uint64_t*)0x7fff001feef8 = v6358;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v6845;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6993;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t550;
    *(uint8_t*)0x7fff001fef0e = t551;
    *(uint8_t*)0x7fff001fef0d = t552;
    *(uint8_t*)0x7fff001fef0c = t553;
    *(uint8_t*)0x7fff001fef0b = t554;
    *(uint8_t*)0x7fff001fef0a = t555;
    *(uint8_t*)0x7fff001fef09 = t556;
    *(uint64_t*)0x7fff001fef08 = v6586;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t605;
    *(uint8_t*)0x7fff001fef36 = t606;
    *(uint8_t*)0x7fff001fef35 = t607;
    *(uint8_t*)0x7fff001fef34 = t608;
    *(uint8_t*)0x7fff001fef33 = t609;
    *(uint8_t*)0x7fff001fef32 = t610;
    *(uint8_t*)0x7fff001fef31 = t611;
    *(uint64_t*)0x7fff001fef30 = v6842;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6368;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v6649;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t619;
    *(uint8_t*)0x7fff001fef7e = t620;
    *(uint8_t*)0x7fff001fef7d = t621;
    *(uint8_t*)0x7fff001fef7c = t622;
    *(uint8_t*)0x7fff001fef7b = t623;
    *(uint8_t*)0x7fff001fef7a = t624;
    *(uint8_t*)0x7fff001fef79 = t625;
    *(uint64_t*)0x7fff001fef78 = v6378;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint64_t*)0x7fff001fefb0 = v7006;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t626;
    *(uint8_t*)0x7fff001fefbe = t627;
    *(uint8_t*)0x7fff001fefbd = t628;
    *(uint8_t*)0x7fff001fefbc = t629;
    *(uint8_t*)0x7fff001fefbb = t630;
    *(uint8_t*)0x7fff001fefba = t631;
    *(uint8_t*)0x7fff001fefb9 = t632;
    *(uint64_t*)0x7fff001fefb8 = v6388;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t633;
    *(uint8_t*)0x7fff001fefd6 = t634;
    *(uint8_t*)0x7fff001fefd5 = t635;
    *(uint8_t*)0x7fff001fefd4 = t636;
    *(uint8_t*)0x7fff001fefd3 = t637;
    *(uint8_t*)0x7fff001fefd2 = t638;
    *(uint8_t*)0x7fff001fefd1 = t639;
    *(uint64_t*)0x7fff001fefd0 = v6638;

    // 0x18039ba54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7272;

    // 0x18147dc4e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7305;

    // 0x18147dc5c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7324;

    // 0x18147dc6e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7337;

    // 0x18147dc80: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x30;
    *(uint8_t*)0x7fff001fefee = 0xe0;
    *(uint8_t*)0x7fff001fefed = 0x2f;
    *(uint8_t*)0x7fff001fefec = 0x1c;
    *(uint8_t*)0x7fff001fefeb = 0xf5;
    *(uint8_t*)0x7fff001fefea = 0xcf;
    *(uint8_t*)0x7fff001fefe9 = 0x94;
    *(uint64_t*)0x7fff001fefe8 = v7350;

    // 0x18147dc95: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x57;
    *(uint8_t*)0x7fff001feff6 = 0x1e;
    *(uint8_t*)0x7fff001feff5 = 0x26;
    *(uint8_t*)0x7fff001feff4 = 0x7d;
    *(uint8_t*)0x7fff001feff3 = 0x7;
    *(uint8_t*)0x7fff001feff2 = 0x9c;
    *(uint8_t*)0x7fff001feff1 = 0x73;
    *(uint64_t*)0x7fff001feff0 = v7365;

    // 0x1807139ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t626;
    *(uint8_t*)0x7fff001fee36 = t627;
    *(uint8_t*)0x7fff001fee35 = t628;
    *(uint8_t*)0x7fff001fee34 = t629;
    *(uint8_t*)0x7fff001fee33 = t630;
    *(uint8_t*)0x7fff001fee32 = t631;
    *(uint8_t*)0x7fff001fee31 = t632;
    *(uint64_t*)0x7fff001fee30 = v6388;

    // 0x1807139cc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88298824b98904cf;

    // 0x1807139df: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf37453af666eb8de;

    // 0x1807139e5: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1807139fc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbb88ba2f98e138da;

    // 0x180713a02: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180713a12: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf37453af666eb8dd;

    // 0x180713a19: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7515;

    // 0x180713a29: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88298824b98904d0;

    // 0x180713a32: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7545;

    // 0x180713a43: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x26;
    *(uint8_t*)0x7fff001fecde = 0xa3;
    *(uint8_t*)0x7fff001fecdd = 0x84;
    *(uint8_t*)0x7fff001fecdc = 0x26;
    *(uint8_t*)0x7fff001fecdb = 0x69;
    *(uint8_t*)0x7fff001fecda = 0x2e;
    *(uint8_t*)0x7fff001fecd9 = 0xe4;
    *(uint64_t*)0x7fff001fecd8 = v7562;

    // 0x180713a5a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xa0;
    *(uint8_t*)0x7fff001fecd6 = 0x6e;
    *(uint8_t*)0x7fff001fecd5 = 0x81;
    *(uint8_t*)0x7fff001fecd4 = 0x90;
    *(uint8_t*)0x7fff001fecd3 = 0xd7;
    *(uint8_t*)0x7fff001fecd2 = 0xa5;
    *(uint8_t*)0x7fff001fecd1 = 0xa8;
    *(uint64_t*)0x7fff001fecd0 = v7590;

    // 0x180713a6f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7619;

    // 0x180713a80: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x2f;
    *(uint8_t*)0x7fff001fecbe = 0xa9;
    *(uint8_t*)0x7fff001fecbd = 0x9f;
    *(uint8_t*)0x7fff001fecbc = 0xce;
    *(uint8_t*)0x7fff001fecbb = 0x82;
    *(uint8_t*)0x7fff001fecba = 0x3e;
    *(uint8_t*)0x7fff001fecb9 = 0x3b;
    *(uint64_t*)0x7fff001fecb8 = v7636;

    // 0x180713a96: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xa0;
    *(uint8_t*)0x7fff001fed5e = 0x6a;
    *(uint8_t*)0x7fff001fed5d = 0x6;
    *(uint8_t*)0x7fff001fed5c = 0x52;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0x84;
    *(uint8_t*)0x7fff001fed59 = 0x49;
    *(uint64_t*)0x7fff001fed58 = v7663;

    // 0x180713aa1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v7682;

    // 0x180713b6a: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t550;
    *(uint8_t*)0x7fff001feda6 = t551;
    *(uint8_t*)0x7fff001feda5 = t552;
    *(uint8_t*)0x7fff001feda4 = t553;
    *(uint8_t*)0x7fff001feda3 = t554;
    *(uint8_t*)0x7fff001feda2 = t555;
    *(uint8_t*)0x7fff001feda1 = t556;
    *(uint64_t*)0x7fff001feda0 = v7701;

    // 0x180713b9d: cmp r9, rcx
    *(bytes<0>*)<sym> = t640;

    // 0x180713ba8: and ecx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x180713baa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t642;
    *(uint8_t*)0x7fff001fedae = t643;
    *(uint8_t*)0x7fff001fedad = t644;
    *(uint8_t*)0x7fff001fedac = t645;
    *(uint8_t*)0x7fff001fedab = t646;
    *(uint8_t*)0x7fff001fedaa = t647;
    *(uint8_t*)0x7fff001feda9 = t648;
    *(uint64_t*)0x7fff001feda8 = v7988;

    // 0x180713bd4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8035;

    // 0x180713bf2: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8065;

    // 0x180713c13: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8103;

    // 0x180713c34: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8141;

    // 0x180713c55: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8179;

    // 0x180713cb1: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v7470;

    // 0x180713cc3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8318;

    // 0x180713d13: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = t649;
    *(uint8_t*)0x7fff001fecce = t650;
    *(uint8_t*)0x7fff001feccd = t651;
    *(uint8_t*)0x7fff001feccc = t652;
    *(uint8_t*)0x7fff001feccb = t653;
    *(uint8_t*)0x7fff001fecca = t654;
    *(uint8_t*)0x7fff001fecc9 = t655;
    *(uint64_t*)0x7fff001fecc8 = v8415;

    // 0x180713dd2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8622;

    // 0x180713de0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t656;
    *(uint8_t*)0x7fff001fedb6 = t657;
    *(uint8_t*)0x7fff001fedb5 = t658;
    *(uint8_t*)0x7fff001fedb4 = t659;
    *(uint8_t*)0x7fff001fedb3 = t660;
    *(uint8_t*)0x7fff001fedb2 = t661;
    *(uint8_t*)0x7fff001fedb1 = t662;
    *(uint64_t*)0x7fff001fedb0 = v8643;

    // 0x180713dfd: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t663;
    *(uint8_t*)0x7fff001fecc6 = t664;
    *(uint8_t*)0x7fff001fecc5 = t665;
    *(uint8_t*)0x7fff001fecc4 = t666;
    *(uint8_t*)0x7fff001fecc3 = t667;
    *(uint8_t*)0x7fff001fecc2 = t668;
    *(uint8_t*)0x7fff001fecc1 = t669;
    *(uint64_t*)0x7fff001fecc0 = v8670;

    // 0x180713e10: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8693;

    // 0x180713e1c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8710;

    // 0x180713e28: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8727;

    // 0x180713e30: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8742;

    // 0x180713e48: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v7428;

    // 0x180713e53: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x2e;

    // 0x180713e60: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8799;

    // 0x180713e8c: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t670;
    *(uint8_t*)0x7fff001fed0e = t671;
    *(uint8_t*)0x7fff001fed0d = t672;
    *(uint8_t*)0x7fff001fed0c = t673;
    *(uint8_t*)0x7fff001fed0b = t674;
    *(uint8_t*)0x7fff001fed0a = t675;
    *(uint8_t*)0x7fff001fed09 = t676;
    *(uint64_t*)0x7fff001fed08 = v8433;

    // 0x180713ec4: cmp r11, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x180713efc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8979;

    // 0x180713f9f: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x7c;
    *(uint8_t*)0x7fff001fecee = 0xf7;
    *(uint8_t*)0x7fff001feced = 0xa8;
    *(uint8_t*)0x7fff001fecec = 0x26;
    *(uint8_t*)0x7fff001feceb = 0xee;
    *(uint8_t*)0x7fff001fecea = 0x18;
    *(uint8_t*)0x7fff001fece9 = 0xbd;
    *(uint64_t*)0x7fff001fece8 = v9039;

    // 0x18071402b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9342;

    // 0x180714055: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9392;

    // 0x1807140e6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9545;

    // 0x1807140fb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9574;

    // 0x180714112: cmp r9, rax
    *(bytes<0>*)<sym> = t678;

    // 0x180714128: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9619;

    // 0x18071415d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v9658;

    // 0x180714167: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xd5;
    *(uint8_t*)0x7fff001fed76 = 0xcf;
    *(uint8_t*)0x7fff001fed75 = 0x44;
    *(uint8_t*)0x7fff001fed74 = 0x6f;
    *(uint8_t*)0x7fff001fed73 = 0x90;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v9689;

    // 0x180714172: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t679;
    *(uint8_t*)0x7fff001fed56 = t680;
    *(uint8_t*)0x7fff001fed55 = t681;
    *(uint8_t*)0x7fff001fed54 = t682;
    *(uint8_t*)0x7fff001fed53 = t683;
    *(uint8_t*)0x7fff001fed52 = t684;
    *(uint8_t*)0x7fff001fed51 = t685;
    *(uint64_t*)0x7fff001fed50 = v9702;

    // 0x18071417d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v9715;

    // 0x180714188: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t686;
    *(uint8_t*)0x7fff001fee1e = t687;
    *(uint8_t*)0x7fff001fee1d = t688;
    *(uint8_t*)0x7fff001fee1c = t689;
    *(uint8_t*)0x7fff001fee1b = t690;
    *(uint8_t*)0x7fff001fee1a = t691;
    *(uint8_t*)0x7fff001fee19 = t692;
    *(uint64_t*)0x7fff001fee18 = v9728;

    // 0x180714193: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t550;
    *(uint8_t*)0x7fff001fed3e = t551;
    *(uint8_t*)0x7fff001fed3d = t552;
    *(uint8_t*)0x7fff001fed3c = t553;
    *(uint8_t*)0x7fff001fed3b = t554;
    *(uint8_t*)0x7fff001fed3a = t555;
    *(uint8_t*)0x7fff001fed39 = t556;
    *(uint64_t*)0x7fff001fed38 = v9741;

    // 0x18071419a: mov ecx, dword ptr [rdx + 0xa0]
    *(bytes<0>*)<sym> = t693;

    // 0x1807141a0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t694;
    *(uint8_t*)0x7fff001fed46 = t695;
    *(uint8_t*)0x7fff001fed45 = t696;
    *(uint8_t*)0x7fff001fed44 = t697;
    *(uint8_t*)0x7fff001fed43 = t595;
    *(uint8_t*)0x7fff001fed42 = t596;
    *(uint8_t*)0x7fff001fed41 = t597;
    *(uint64_t*)0x7fff001fed40 = v9755;

    // 0x1807141ae: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9768;

    // 0x1807141bc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t698;
    *(uint8_t*)0x7fff001fed26 = t699;
    *(uint8_t*)0x7fff001fed25 = t700;
    *(uint8_t*)0x7fff001fed24 = t701;
    *(uint8_t*)0x7fff001fed23 = t702;
    *(uint8_t*)0x7fff001fed22 = t703;
    *(uint8_t*)0x7fff001fed21 = t704;
    *(uint64_t*)0x7fff001fed20 = v9781;

    // 0x1807141ca: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9794;

    // 0x1807141d8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9807;

    // 0x1807141e6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xe8;
    *(uint8_t*)0x7fff001fed2e = 0xcb;
    *(uint8_t*)0x7fff001fed2d = 0x20;
    *(uint8_t*)0x7fff001fed2c = 0xe9;
    *(uint8_t*)0x7fff001fed2b = 0xeb;
    *(uint8_t*)0x7fff001fed2a = 0x6c;
    *(uint8_t*)0x7fff001fed29 = 0x18;
    *(uint64_t*)0x7fff001fed28 = v9820;

    // 0x1807141f8: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint8_t*)0x7fff001feca8 = 0xff;
    *(uint128_t*)0x7fff001feca0 = 0xffffffffffffffffa06a065207844980;

    // 0x180714204: mov qword ptr [rdx + rcx], rbx
    *(uint64_t*)0x7fff001feca0 = v9858;

    // 0x18071421f: cmp r12, rax
    *(bytes<0>*)<sym> = t705;

    // 0x18071425a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xa0;
    *(uint8_t*)0x7fff001fed36 = 0x95;
    *(uint8_t*)0x7fff001fed35 = 0xfd;
    *(uint8_t*)0x7fff001fed34 = 0xb1;
    *(uint8_t*)0x7fff001fed33 = 0xb7;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v9951;

    // 0x180714269: mov qword ptr [r11 + rcx], rbx
    *(uint64_t*)0x7fff001feca0 = v9966;

    // 0x18071427b: mov edx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x180714292: cmp r9, rcx
    *(bytes<0>*)<sym> = t707;

    // 0x180714298: mov ebx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x18071429a: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t708;

    // 0x1807142d1: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x5f;
    *(uint8_t*)0x7fff001fede6 = 0x8a;
    *(uint8_t*)0x7fff001fede5 = 0x7d;
    *(uint8_t*)0x7fff001fede4 = 0x90;
    *(uint8_t*)0x7fff001fede3 = 0xc7;
    *(uint8_t*)0x7fff001fede2 = 0xa5;
    *(uint8_t*)0x7fff001fede1 = 0x28;
    *(uint64_t*)0x7fff001fede0 = v10087;

    // 0x180714324: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t709;
    *(uint8_t*)0x7fff001fedce = t710;
    *(uint8_t*)0x7fff001fedcd = t711;
    *(uint8_t*)0x7fff001fedcc = t712;
    *(uint8_t*)0x7fff001fedcb = t713;
    *(uint8_t*)0x7fff001fedca = t714;
    *(uint8_t*)0x7fff001fedc9 = t715;
    *(uint64_t*)0x7fff001fedc8 = v10217;

    // 0x180714375: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10304;

    // 0x18071437f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10215;

    // 0x18071438a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10322;

    // 0x180714391: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t716;
    *(uint8_t*)0x7fff001fedd6 = t717;
    *(uint8_t*)0x7fff001fedd5 = t718;
    *(uint8_t*)0x7fff001fedd4 = t719;
    *(uint8_t*)0x7fff001fedd3 = t720;
    *(uint8_t*)0x7fff001fedd2 = t721;
    *(uint8_t*)0x7fff001fedd1 = t722;
    *(uint64_t*)0x7fff001fedd0 = v10359;

    // 0x1807143dd: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t723;
    *(uint8_t*)0x7fff001fedde = t724;
    *(uint8_t*)0x7fff001feddd = t725;
    *(uint8_t*)0x7fff001feddc = t726;
    *(uint8_t*)0x7fff001feddb = t727;
    *(uint8_t*)0x7fff001fedda = t728;
    *(uint8_t*)0x7fff001fedd9 = t729;
    *(uint64_t*)0x7fff001fedd8 = v10441;

    // 0x18071448d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t730;
    *(uint8_t*)0x7fff001fee1e = t731;
    *(uint8_t*)0x7fff001fee1d = t732;
    *(uint8_t*)0x7fff001fee1c = t733;
    *(uint8_t*)0x7fff001fee1b = t734;
    *(uint8_t*)0x7fff001fee1a = t735;
    *(uint8_t*)0x7fff001fee19 = t736;
    *(uint64_t*)0x7fff001fee18 = v10664;

    // 0x1807144c1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10542;

    // 0x18071454a: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xfcfcb400;

    // 0x180714551: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xf9efe67b;

    // 0x180714588: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xffbcbce7;

    // 0x180714594: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x1371a3ed;

    // 0x1807145f3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t737;
    *(uint8_t*)0x7fff001fee26 = t738;
    *(uint8_t*)0x7fff001fee25 = t739;
    *(uint8_t*)0x7fff001fee24 = t740;
    *(uint8_t*)0x7fff001fee23 = t741;
    *(uint8_t*)0x7fff001fee22 = t742;
    *(uint8_t*)0x7fff001fee21 = t743;
    *(uint64_t*)0x7fff001fee20 = v11201;

    // 0x180714629: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t744;
    *(uint8_t*)0x7fff001fedb6 = t745;
    *(uint8_t*)0x7fff001fedb5 = t746;
    *(uint8_t*)0x7fff001fedb4 = t747;
    *(uint8_t*)0x7fff001fedb3 = t748;
    *(uint8_t*)0x7fff001fedb2 = t749;
    *(uint8_t*)0x7fff001fedb1 = t750;
    *(uint64_t*)0x7fff001fedb0 = v11262;

    // 0x180714630: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t751;
    *(uint8_t*)0x7fff001fedbe = t752;
    *(uint8_t*)0x7fff001fedbd = t753;
    *(uint8_t*)0x7fff001fedbc = t754;
    *(uint8_t*)0x7fff001fedbb = t755;
    *(uint8_t*)0x7fff001fedba = t756;
    *(uint8_t*)0x7fff001fedb9 = t757;
    *(uint64_t*)0x7fff001fedb8 = v11281;

    // 0x180714664: shl ecx, 6
    *(bytes<0>*)<sym> = t758;

    // 0x180714667: mov eax, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x18071466a: shr eax, 0x14
    *(bytes<0>*)<sym> = t760;

    // 0x18071466d: and eax, 0x3f
    *(bytes<0>*)<sym> = t761;

    // 0x180714670: or eax, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x180714672: mov ecx, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x180714675: and ecx, 0x1fff
    *(bytes<0>*)<sym> = t763;

    // 0x18071467b: shl ecx, 6
    *(bytes<0>*)<sym> = t764;

    // 0x18071467e: mov edx, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x180714681: shl edx, 6
    *(bytes<0>*)<sym> = t765;

    // 0x180714684: and edx, 0x3f80000
    *(bytes<0>*)<sym> = t766;

    // 0x18071468a: or edx, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x18071469c: shr edi, 1
    *(bytes<0>*)<sym> = t768;

    // 0x18071469e: cmp edx, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x1807146a0: adc eax, 0
    *(bytes<0>*)<sym> = t770;

    // 0x1807146a5: shl ecx, 0x19
    *(bytes<0>*)<sym> = t771;

    // 0x1807146a8: or ecx, edi
    *(bytes<0>*)<sym> = t772;

    // 0x1807146c8: and edx, 0x7ffffe0
    *(bytes<0>*)<sym> = t773;

    // 0x1807146d4: and esi, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x1807146d7: and r8d, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x1807146e1: shr eax, 2
    *(bytes<0>*)<sym> = t775;

    // 0x1807146ea: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807146f2: cmp esi, edx
    *(bytes<0>*)<sym> = t776;

    // 0x1807146f7: sub eax, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x180714702: sub r9d, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x18071473c: imul eax, ecx, 0xb56
    *(bytes<0>*)<sym> = t779;

    // 0x180714742: add r8d, eax
    *(bytes<0>*)<sym> = t780;

    // 0x180714755: add r9d, edx
    *(bytes<0>*)<sym> = t781;

    // 0x18071475b: adc r9d, r8d
    *(bytes<0>*)<sym> = t782;

    // 0x18071475e: mov ecx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x180714760: and ecx, r10d
    *(bytes<0>*)<sym> = t784;

    // 0x180714769: mov edx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x18071476b: and edx, r15d
    *(bytes<0>*)<sym> = t785;

    // 0x18071476e: add edx, edx
    *(bytes<0>*)<sym> = t786;

    // 0x180714770: add r15d, eax
    *(bytes<0>*)<sym> = t787;

    // 0x180714773: and r15d, r10d
    *(bytes<0>*)<sym> = t788;

    // 0x180714776: neg edx
    *(bytes<0>*)<sym> = t789;

    // 0x180714778: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t790;

    // 0x18071477b: add edi, 0x460cb9
    *(bytes<0>*)<sym> = t791;

    // 0x180714781: and edi, r10d
    *(bytes<0>*)<sym> = t792;

    // 0x18071478b: mov esi, edx
    *(bytes<0>*)<sym> = t793;

    // 0x18071478d: and esi, r10d
    *(bytes<0>*)<sym> = t794;

    // 0x180714797: and r8d, 0x527138c
    *(bytes<0>*)<sym> = t795;

    // 0x1807147a1: cmp edi, r15d
    *(bytes<0>*)<sym> = t796;

    // 0x1807147a8: cmp r15d, ecx
    *(bytes<0>*)<sym> = t797;

    // 0x1807147ab: adc edx, 0x69389c6
    *(bytes<0>*)<sym> = t798;

    // 0x1807147c3: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001feca7 = 0x5f;
    *(uint8_t*)0x7fff001feca6 = 0x8a;
    *(uint8_t*)0x7fff001feca5 = 0x7d;
    *(uint8_t*)0x7fff001feca4 = 0x90;
    *(uint8_t*)0x7fff001feca3 = 0xc7;
    *(uint8_t*)0x7fff001feca2 = 0xa5;
    *(uint8_t*)0x7fff001feca1 = 0x28;
    *(uint64_t*)0x7fff001feca0 = v11887;

    // 0x1807147c9: sub ecx, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x1807147cc: sub ecx, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x1807147d9: shl r9d, 0xa
    *(bytes<0>*)<sym> = t801;

    // 0x1807147e4: or edi, r9d
    *(bytes<0>*)<sym> = t802;

    // 0x1807147e7: and r15d, r10d
    *(bytes<0>*)<sym> = t803;

    // 0x1807147ea: and edx, r10d
    *(bytes<0>*)<sym> = t804;

    // 0x1807147f1: and eax, 0xd3
    *(bytes<0>*)<sym> = t805;

    // 0x1807147f9: cmp r15d, edx
    *(bytes<0>*)<sym> = t806;

    // 0x180714800: or r8d, r14d
    *(bytes<0>*)<sym> = t807;

    // 0x180714803: neg r8d
    *(bytes<0>*)<sym> = t808;

    // 0x180714809: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t809;

    // 0x180714814: and r15d, r14d
    *(bytes<0>*)<sym> = t810;

    // 0x180714817: or r15d, r10d
    *(bytes<0>*)<sym> = t811;

    // 0x18071481a: add r15d, eax
    *(bytes<0>*)<sym> = t812;

    // 0x18071481d: cmp edx, esi
    *(bytes<0>*)<sym> = t813;

    // 0x18071482a: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = t814;
    *(uint8_t*)0x7fff001fee46 = t815;
    *(uint8_t*)0x7fff001fee45 = t816;
    *(uint8_t*)0x7fff001fee44 = t817;
    *(uint8_t*)0x7fff001fee43 = t818;
    *(uint8_t*)0x7fff001fee42 = t819;
    *(uint8_t*)0x7fff001fee41 = t820;
    *(uint64_t*)0x7fff001fee40 = v12077;

    // 0x180714831: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t821;
    *(uint8_t*)0x7fff001fee4e = t822;
    *(uint8_t*)0x7fff001fee4d = t823;
    *(uint8_t*)0x7fff001fee4c = t824;
    *(uint8_t*)0x7fff001fee4b = t825;
    *(uint8_t*)0x7fff001fee4a = t826;
    *(uint8_t*)0x7fff001fee49 = t827;
    *(uint64_t*)0x7fff001fee48 = v12090;

    // 0x180714839: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t828;
    *(uint8_t*)0x7fff001fee7e = t829;
    *(uint8_t*)0x7fff001fee7d = t830;
    *(uint8_t*)0x7fff001fee7c = t831;
    *(uint8_t*)0x7fff001fee7b = t832;
    *(uint8_t*)0x7fff001fee7a = t833;
    *(uint8_t*)0x7fff001fee79 = t834;
    *(uint64_t*)0x7fff001fee78 = v12103;

    // 0x180714841: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t835;
    *(uint8_t*)0x7fff001feebe = t836;
    *(uint8_t*)0x7fff001feebd = t837;
    *(uint8_t*)0x7fff001feebc = t838;
    *(uint8_t*)0x7fff001feebb = t839;
    *(uint8_t*)0x7fff001feeba = t840;
    *(uint8_t*)0x7fff001feeb9 = t841;
    *(uint64_t*)0x7fff001feeb8 = v12116;

    // 0x180714849: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t842;
    *(uint8_t*)0x7fff001feec6 = t843;
    *(uint8_t*)0x7fff001feec5 = t844;
    *(uint8_t*)0x7fff001feec4 = t845;
    *(uint8_t*)0x7fff001feec3 = t846;
    *(uint8_t*)0x7fff001feec2 = t847;
    *(uint8_t*)0x7fff001feec1 = t848;
    *(uint64_t*)0x7fff001feec0 = v12129;

    // 0x180714854: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t849;
    *(uint8_t*)0x7fff001fef0e = t850;
    *(uint8_t*)0x7fff001fef0d = t851;
    *(uint8_t*)0x7fff001fef0c = t852;
    *(uint8_t*)0x7fff001fef0b = t853;
    *(uint8_t*)0x7fff001fef0a = t854;
    *(uint8_t*)0x7fff001fef09 = t855;
    *(uint64_t*)0x7fff001fef08 = v12142;

    // 0x18071485f: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t856;
    *(uint8_t*)0x7fff001fef66 = t857;
    *(uint8_t*)0x7fff001fef65 = t858;
    *(uint8_t*)0x7fff001fef64 = t859;
    *(uint8_t*)0x7fff001fef63 = t860;
    *(uint8_t*)0x7fff001fef62 = t861;
    *(uint8_t*)0x7fff001fef61 = t862;
    *(uint64_t*)0x7fff001fef60 = v12155;

    // 0x180714866: mov qword ptr [r10 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t863;
    *(uint8_t*)0x7fff001fef7e = t864;
    *(uint8_t*)0x7fff001fef7d = t865;
    *(uint8_t*)0x7fff001fef7c = t866;
    *(uint8_t*)0x7fff001fef7b = t867;
    *(uint8_t*)0x7fff001fef7a = t868;
    *(uint8_t*)0x7fff001fef79 = t869;
    *(uint64_t*)0x7fff001fef78 = v11321;

    // 0x180714871: sub edi, r15d
    *(bytes<0>*)<sym> = t870;

    // 0x180714877: add edi, 0x69
    *(bytes<0>*)<sym> = t871;

    // 0x18071496f: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t872;
    *(uint8_t*)0x7fff001fefb6 = t873;
    *(uint8_t*)0x7fff001fefb5 = t874;
    *(uint8_t*)0x7fff001fefb4 = t875;
    *(uint8_t*)0x7fff001fefb3 = t876;
    *(uint8_t*)0x7fff001fefb2 = t877;
    *(uint8_t*)0x7fff001fefb1 = t878;
    *(uint64_t*)0x7fff001fefb0 = v12435;

    // 0x180714976: mov eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t708;

    // 0x1807149a5: mov qword ptr [r10 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12547;

    // 0x1807149ac: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12539;

    // 0x180714a00: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t879;
    *(uint8_t*)0x7fff001fefde = t880;
    *(uint8_t*)0x7fff001fefdd = t881;
    *(uint8_t*)0x7fff001fefdc = t882;
    *(uint8_t*)0x7fff001fefdb = t883;
    *(uint8_t*)0x7fff001fefda = t884;
    *(uint8_t*)0x7fff001fefd9 = t885;
    *(uint64_t*)0x7fff001fefd8 = v12639;

    // 0x180714a14: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x29;
    *(uint8_t*)0x7fff001fefe6 = 0x10;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint8_t*)0x7fff001fefe4 = 0x46;
    *(uint8_t*)0x7fff001fefe3 = 0xc2;
    *(uint8_t*)0x7fff001fefe2 = 0x5d;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v12660;

    // 0x1803b3538: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803b353d;

    // 0x1803b3545: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803b3547;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t886;
    *(uint8_t*)0x1a749c4e30460cb9 = t886;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t887;
    *(uint8_t*)0x1a749c4e30460cb9 = t887;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t888;
    *(uint8_t*)0x1a749c4e30460cb9 = t888;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t889;
    *(uint8_t*)0x1a749c4e30460cb9 = t889;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t890;
    *(uint8_t*)0x1a749c4e30460cb9 = t890;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t891;
    *(uint8_t*)0x1a749c4e30460cb9 = t891;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t892;
    *(uint8_t*)0x1a749c4e30460cb9 = t892;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t893;
    *(uint8_t*)0x1a749c4e30460cb9 = t893;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t894;
    *(uint8_t*)0x1a749c4e30460cb9 = t894;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t895;
    *(uint8_t*)0x1a749c4e30460cb9 = t895;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t896;
    *(uint8_t*)0x1a749c4e30460cb9 = t896;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t897;
    *(uint8_t*)0x1a749c4e30460cb9 = t897;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t898;
    *(uint8_t*)0x1a749c4e30460cb9 = t898;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t899;
    *(uint8_t*)0x1a749c4e30460cb9 = t899;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t900;
    *(uint8_t*)0x1a749c4e30460cb9 = t900;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t901;
    *(uint8_t*)0x1a749c4e30460cb9 = t901;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t902;
    *(uint8_t*)0x1a749c4e30460cb9 = t902;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t903;
    *(uint8_t*)0x1a749c4e30460cb9 = t903;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t904;
    *(uint8_t*)0x1a749c4e30460cb9 = t904;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t905;
    *(uint8_t*)0x1a749c4e30460cb9 = t905;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t906;
    *(uint8_t*)0x1a749c4e30460cb9 = t906;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t907;
    *(uint8_t*)0x1a749c4e30460cb9 = t907;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t908;
    *(uint8_t*)0x1a749c4e30460cb9 = t908;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t909;
    *(uint8_t*)0x1a749c4e30460cb9 = t909;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t910;
    *(uint8_t*)0x1a749c4e30460cb9 = t910;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t911;
    *(uint8_t*)0x1a749c4e30460cb9 = t911;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t912;
    *(uint8_t*)0x1a749c4e30460cb9 = t912;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t913;
    *(uint8_t*)0x1a749c4e30460cb9 = t913;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t914;
    *(uint8_t*)0x1a749c4e30460cb9 = t914;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t915;
    *(uint8_t*)0x1a749c4e30460cb9 = t915;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t916;
    *(uint8_t*)0x1a749c4e30460cb9 = t916;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t917;
    *(uint8_t*)0x1a749c4e30460cb9 = t917;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t918;
    *(uint8_t*)0x1a749c4e30460cb9 = t918;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t919;
    *(uint8_t*)0x1a749c4e30460cb9 = t919;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t920;
    *(uint8_t*)0x1a749c4e30460cb9 = t920;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t921;
    *(uint8_t*)0x1a749c4e30460cb9 = t921;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t922;
    *(uint8_t*)0x1a749c4e30460cb9 = t922;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t923;
    *(uint8_t*)0x1a749c4e30460cb9 = t923;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t924;
    *(uint8_t*)0x1a749c4e30460cb9 = t924;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t925;
    *(uint8_t*)0x1a749c4e30460cb9 = t925;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t926;
    *(uint8_t*)0x1a749c4e30460cb9 = t926;
```
