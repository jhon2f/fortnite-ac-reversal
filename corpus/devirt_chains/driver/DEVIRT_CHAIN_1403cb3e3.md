# Devirtualized pseudocode — chain driver_1403cb3e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb3e3` |
| seed | `0xbc5013b9ffe904ea` |
| insns_emulated | `3520` |
| expected_insns | `1014` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cdab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 960 |
| raw mem_writes | 5991 |
| stmts after lifting | 2147 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cdad
```

## CSE common sub-expressions

```
    t1 = (v4597 ^ v4593)
    t2 = (v4599 * v4593)
    t3 = (v4610 >> 0x3c)
    t4 = (v4619 >> 0x20)
    t5 = (v4621 >> (zext<64>(extract<7:0>(v4612)) & 0x3f))
    t6 = (v4628 ^ v4606)
    t7 = (v4644 ^ v4642)
    t8 = (v4646 * v4642)
    t9 = (v4657 >> 0x3c)
   t10 = (v4666 >> 0x20)
   t11 = (v4668 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
   t12 = (v4635 * v4593)
   t13 = (v4675 ^ v4653)
   t14 = (v4686 * v4642)
   t15 = (v4682 ^ v4693)
   t16 = (v4706 ^ v4704)
   t17 = (v4710 * v4704)
   t18 = (v4721 >> 0x3c)
   t19 = (v4730 >> 0x20)
   t20 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t21 = (v4746 + v4697)
   t22 = (v4739 ^ v4717)
   t23 = (v4756 * v4704)
   t24 = (v4763 ^ v4693)
   t25 = (v4774 ^ v4767)
   t26 = (v4785 ^ v4783)
   t27 = (v4787 * v4783)
   t28 = (v4798 >> 0x3c)
   t29 = (v4807 >> 0x20)
   t30 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t31 = (v4816 ^ v4794)
   t32 = (v4823 * v4783)
   t33 = (v4830 ^ v4693)
   t34 = (v4841 ^ v4834)
   t35 = (v4843 | v4776)
   t36 = concat(0x0, ((v4862 == 1) ? 0x1 : 0x0))
   t37 = (v4868 ^ v4866)
   t38 = (v4870 * v4866)
   t39 = (v4881 >> 0x3c)
   t40 = (v4890 >> 0x20)
   t41 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t42 = (v4899 ^ v4877)
   t43 = (v4906 * v4866)
   t44 = (v4913 ^ v4693)
   t45 = concat(0x0, ((v4939 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4943)
   t47 = (v4944 * v4748)
   t48 = (v5227 - v4951)
   t49 = (v5250 + v4951)
   t50 = (v5362 - v5354)
   t51 = (v5372 + v5364)
   t52 = (v5386 ^ v5382)
   t53 = (v5388 * v5382)
   t54 = (v5399 >> 0x3c)
   t55 = (v5408 >> 0x20)
   t56 = (v5410 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
   t57 = (v5417 ^ v5395)
   t58 = (v5436 * v5382)
   t59 = (v5447 ^ v4997)
   t60 = (v5449 * v4997)
   t61 = (v5460 >> 0x3c)
   t62 = (v5469 >> 0x20)
   t63 = (v5471 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
   t64 = (v5478 ^ v5456)
   t65 = (v5485 * v4997)
   t66 = (v5492 ^ v5443)
   t67 = (v5503 ^ v5496)
   t68 = (v5514 ^ v5512)
   t69 = (v5516 * v5512)
   t70 = (v5527 >> 0x3c)
   t71 = (v5536 >> 0x20)
   t72 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t73 = (v5545 ^ v5523)
   t74 = (v5552 * v5512)
   t75 = (v5559 ^ v5443)
   t76 = (v5572 ^ v5570)
   t77 = (v5574 * v5570)
   t78 = (v5585 >> 0x3c)
   t79 = (v5594 >> 0x20)
   t80 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t81 = (v5610 ^ v5563)
   t82 = (v5612 | v5505)
   t83 = (v5603 ^ v5581)
   t84 = (v5626 * v5570)
   t85 = (v5633 ^ v5443)
   t86 = (v5644 ^ v5637)
   t87 = (v5664 - v5428)
   t88 = (v5646 | v5619)
   t89 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5702)
   t91 = (v5725 ^ v5723)
   t92 = (v5727 * v5723)
   t93 = (v5738 >> 0x3c)
   t94 = (v5747 >> 0x20)
   t95 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t96 = (v5756 ^ v5734)
   t97 = (v5763 * v5723)
   t98 = (v5770 ^ v5443)
   t99 = (v5792 - v5428)
  t100 = (v5794 - v5687)
  t101 = (v5810 + v5802)
  t102 = (v5824 ^ v5820)
  t103 = (v5826 * v5820)
  t104 = (v5837 >> 0x3c)
  t105 = (v5846 >> 0x20)
  t106 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t107 = (v5864 ^ v5862)
  t108 = (v5868 * v5862)
  t109 = (v5879 >> 0x3c)
  t110 = (v5888 >> 0x20)
  t111 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t112 = (v5855 ^ v5833)
  t113 = (v5904 * v5820)
  t114 = (v5897 ^ v5875)
  t115 = (v5915 * v5862)
  t116 = (v5911 ^ v5922)
  t117 = (v5933 ^ v5926)
  t118 = (v5944 ^ v5942)
  t119 = (v5946 * v5942)
  t120 = (v5957 >> 0x3c)
  t121 = (v5966 >> 0x20)
  t122 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
  t123 = (v5975 ^ v5953)
  t124 = (v5982 * v5942)
  t125 = (v5989 ^ v5922)
  t126 = (v6000 ^ v5993)
  t127 = (v5812 * v5710)
  t128 = (v5687 + v6009)
  t129 = (v6024 + v5428)
  t130 = (v6034 - v6026)
  t131 = (v6002 | v5935)
  t132 = concat(extract<63:8>(v5935), ((v6066 == 1) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v5935), 0x0)
  t134 = (v6079 ^ v6077)
  t135 = (v6081 * v6077)
  t136 = (v6092 >> 0x3c)
  t137 = (v6101 >> 0x20)
  t138 = (v6103 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
  t139 = (v6110 ^ v6088)
  t140 = (v6117 * v6077)
  t141 = (v6124 ^ v5922)
  t142 = concat(0x0, ((v6150 == 1) ? 0x1 : 0x0))
  t143 = (v6179 ^ v6177)
  t144 = (v6181 * v6177)
  t145 = (v6192 >> 0x3c)
  t146 = (v6201 >> 0x20)
  t147 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
  t148 = (v6210 ^ v6188)
  t149 = (v6226 * v6177)
  t150 = (v6233 ^ v5922)
  t151 = (v6237 - v5428)
  t152 = (v6244 - v5687)
  t153 = (v6252 - v6009)
  t154 = (v6276 + v6268)
  t155 = (v6026 + v2805)
  t156 = (v6302 + v6294)
  t157 = (v6363 - v6474)
  t158 = -(v6444)
  t159 = (v6510 * v6512)
  t160 = (v6498 + v6514)
  t161 = (v6500 - v6514)
  t162 = (v6508 - v6514)
  t163 = (v6609 - v6607)
  t164 = (v6621 | v6512)
  t165 = zext<?>(v6648)
  t166 = zext<?>(v6658)
  t167 = (v6666 * v6611)
  t168 = (v6673 + v6607)
  t169 = (v6708 & v6710)
  t170 = (v6698 & v6710)
  t171 = (v6726 >> 0x27)
  t172 = zext<?>(v6746)
  t173 = zext<?>(v6762)
  t174 = zext<?>(v6786)
  t175 = (v6787 << 0x27)
  t176 = zext<?>(v6826)
  t177 = zext<?>(v6836)
  t178 = (v6849 - v6819)
  t179 = (v6656 * v6851)
  t180 = zext<?>(v6887)
  t181 = zext<?>(v6890)
  t182 = zext<?>(v6898)
  t183 = (v6913 >> 0x19)
  t184 = zext<?>(v6922)
  t185 = zext<?>(v6925)
  t186 = zext<?>(v6942)
  t187 = zext<?>(v6945)
  t188 = concat(0x0, (((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6997)
  t190 = zext<?>(v7013)
  t191 = zext<?>(v7022)
  t192 = (v7014 << 0x19)
  t193 = (v6687 >> 0x32)
  t194 = zext<?>(v7060)
  t195 = concat(0x0, (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7179)
  t197 = zext<?>(v7188)
  t198 = concat(0x0, ((v7209 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v7213)
  t200 = zext<?>(v7221)
  t201 = zext<?>(v7229)
  t202 = zext<?>(v7238)
  t203 = zext<?>(v7255)
  t204 = (v7264 & v7037)
  t205 = (v7256 << 0x32)
  t206 = (v7266 - v6819)
  t207 = (v7280 - v7288)
  t208 = (v7290 + v7273)
  t209 = (v7288 + v6819)
  t210 = (v7310 - v7308)
  t211 = (v7454 * v7470)
  t212 = (v7446 + v7472)
  t213 = (v7462 - v7472)
  t214 = (v7503 * v7505)
  t215 = (v7527 - v7523)
  t216 = (v7535 * v7470)
  t217 = (v7543 + v7523)
  t218 = (v7555 - v5336)
  t219 = (v7565 + v7557)
  t220 = (v7635 * v7470)
  t221 = (v7625 - v7643)
  t222 = (v7655 + v7647)
  t223 = (v7681 + v7679)
  t224 = (v7567 * v7470)
  t225 = (v7513 - v7547)
  t226 = -(v7547)
  t227 = (v7699 | v7813)
  t228 = (v7827 - v7829)
  t229 = (v7820 * v7831)
  t230 = (v7839 + v7829)
  t231 = (v7903 + v7691)
  t232 = (v7952 + v7643)
  t233 = (v7984 + v7976)
  t234 = (v7986 + v6316)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2818)
  t320 = extract<55:48>(v2818)
  t321 = extract<47:40>(v2818)
  t322 = extract<39:32>(v2818)
  t323 = extract<31:24>(v2818)
  t324 = extract<23:16>(v2818)
  t325 = extract<15:8>(v2818)
  t326 = extract<63:56>(v3135)
  t327 = extract<55:48>(v3135)
  t328 = extract<47:40>(v3135)
  t329 = extract<39:32>(v3135)
  t330 = extract<31:24>(v3135)
  t331 = extract<23:16>(v3135)
  t332 = extract<15:8>(v3135)
  t333 = extract<63:56>(v3161)
  t334 = extract<55:48>(v3161)
  t335 = extract<47:40>(v3161)
  t336 = extract<39:32>(v3161)
  t337 = extract<31:24>(v3161)
  t338 = extract<23:16>(v3161)
  t339 = extract<15:8>(v3161)
  t340 = extract<63:56>(v3174)
  t341 = extract<55:48>(v3174)
  t342 = extract<47:40>(v3174)
  t343 = extract<39:32>(v3174)
  t344 = extract<31:24>(v3174)
  t345 = extract<23:16>(v3174)
  t346 = extract<15:8>(v3174)
  t347 = extract<63:56>(v3191)
  t348 = extract<55:48>(v3191)
  t349 = extract<47:40>(v3191)
  t350 = extract<39:32>(v3191)
  t351 = extract<31:24>(v3191)
  t352 = extract<23:16>(v3191)
  t353 = extract<15:8>(v3191)
  t354 = extract<63:56>(v3204)
  t355 = extract<55:48>(v3204)
  t356 = extract<47:40>(v3204)
  t357 = extract<39:32>(v3204)
  t358 = extract<31:24>(v3204)
  t359 = extract<23:16>(v3204)
  t360 = extract<15:8>(v3204)
  t361 = extract<63:56>(v3217)
  t362 = extract<55:48>(v3217)
  t363 = extract<47:40>(v3217)
  t364 = extract<39:32>(v3217)
  t365 = extract<31:24>(v3217)
  t366 = extract<23:16>(v3217)
  t367 = extract<15:8>(v3217)
  t368 = extract<63:56>(v3230)
  t369 = extract<55:48>(v3230)
  t370 = extract<47:40>(v3230)
  t371 = extract<39:32>(v3230)
  t372 = extract<31:24>(v3230)
  t373 = extract<23:16>(v3230)
  t374 = extract<15:8>(v3230)
  t375 = extract<63:56>(v3243)
  t376 = extract<55:48>(v3243)
  t377 = extract<47:40>(v3243)
  t378 = extract<39:32>(v3243)
  t379 = extract<31:24>(v3243)
  t380 = extract<23:16>(v3243)
  t381 = extract<15:8>(v3243)
  t382 = (v4917 - v4924)
  t383 = (extract<31:0>(v4941) & extract<31:0>(v4864))
  t384 = (extract<31:0>(v5700) & 0x1)
  t385 = extract<63:56>(v5703)
  t386 = extract<55:48>(v5703)
  t387 = extract<47:40>(v5703)
  t388 = extract<39:32>(v5703)
  t389 = extract<31:24>(v5702)
  t390 = extract<23:16>(v5702)
  t391 = extract<15:8>(v5702)
  t392 = extract<63:56>(v5774)
  t393 = extract<55:48>(v5774)
  t394 = extract<47:40>(v5774)
  t395 = extract<39:32>(v5774)
  t396 = extract<31:24>(v5774)
  t397 = extract<23:16>(v5774)
  t398 = extract<15:8>(v5774)
  t399 = (v6128 - v6135)
  t400 = extract<63:56>(v6316)
  t401 = extract<55:48>(v6316)
  t402 = extract<47:40>(v6316)
  t403 = extract<39:32>(v6316)
  t404 = extract<31:24>(v6316)
  t405 = extract<23:16>(v6316)
  t406 = extract<15:8>(v6316)
  t407 = extract<63:56>(v6581)
  t408 = extract<55:48>(v6581)
  t409 = extract<47:40>(v6581)
  t410 = extract<39:32>(v6581)
  t411 = extract<31:24>(v6581)
  t412 = extract<23:16>(v6581)
  t413 = extract<15:8>(v6581)
  t414 = (0xa1 & extract<31:0>(v6639))
  t415 = (v6648 & 0x1)
  t416 = extract<31:0>(v6728)
  t417 = (v6719 - v6712)
  t418 = (extract<31:0>(v6728) + zext<?>(v6756))
  t419 = (v6762 - (v6746 + zext<?>(v6780)))
  t420 = extract<31:0>(v6687)
  t421 = extract<63:56>(v6851)
  t422 = extract<55:48>(v6851)
  t423 = extract<47:40>(v6851)
  t424 = extract<39:32>(v6851)
  t425 = extract<31:24>(v6851)
  t426 = extract<23:16>(v6851)
  t427 = extract<15:8>(v6851)
  t428 = extract<63:56>(v6870)
  t429 = extract<55:48>(v6870)
  t430 = extract<47:40>(v6870)
  t431 = extract<39:32>(v6870)
  t432 = extract<31:24>(v6870)
  t433 = extract<23:16>(v6870)
  t434 = extract<15:8>(v6870)
  t435 = (v6887 & 0x1ffffff)
  t436 = (v6836 & 0x1ffffff)
  t437 = extract<31:0>(v6915)
  t438 = (v6922 & 0x1ffffff)
  t439 = -(v6898)
  t440 = (v6942 & 0x1ffffff)
  t441 = -(extract<31:0>(v6985))
  t442 = (0x1ffffff & v7013)
  t443 = extract<31:0>(v7051)
  t444 = (v7022 - v6997)
  t445 = extract<63:56>(v7140)
  t446 = extract<55:48>(v7140)
  t447 = extract<47:40>(v7140)
  t448 = extract<39:32>(v7140)
  t449 = extract<31:24>(v7140)
  t450 = extract<23:16>(v7140)
  t451 = extract<15:8>(v7140)
  t452 = extract<63:56>(v7153)
  t453 = extract<55:48>(v7153)
  t454 = extract<47:40>(v7153)
  t455 = extract<39:32>(v7153)
  t456 = extract<31:24>(v7153)
  t457 = extract<23:16>(v7153)
  t458 = extract<15:8>(v7153)
  t459 = extract<63:56>(v6677)
  t460 = extract<55:48>(v6677)
  t461 = extract<47:40>(v6677)
  t462 = extract<39:32>(v6677)
  t463 = extract<31:24>(v6677)
  t464 = extract<23:16>(v6677)
  t465 = extract<15:8>(v6677)
  t466 = (v6945 + extract<31:0>(v6985))
  t467 = -(v7179)
  t468 = (v7188 & 0x1ffffff)
  t469 = (extract<31:0>(v7211) & extract<31:0>(v6985))
  t470 = (v7213 | extract<31:0>(v7177))
  t471 = (v7221 + v7060)
  t472 = (v7238 - v7229)
  t473 = extract<63:56>(v7346)
  t474 = extract<55:48>(v7346)
  t475 = extract<47:40>(v7346)
  t476 = extract<39:32>(v7346)
  t477 = extract<31:24>(v7346)
  t478 = extract<23:16>(v7346)
  t479 = extract<15:8>(v7346)
  t480 = extract<63:56>(v7476)
  t481 = extract<55:48>(v7476)
  t482 = extract<47:40>(v7476)
  t483 = extract<39:32>(v7476)
  t484 = extract<31:24>(v7476)
  t485 = extract<23:16>(v7476)
  t486 = extract<15:8>(v7476)
  t487 = extract<63:56>(v7706)
  t488 = extract<55:48>(v7706)
  t489 = extract<47:40>(v7706)
  t490 = extract<39:32>(v7706)
  t491 = extract<31:24>(v7706)
  t492 = extract<23:16>(v7706)
  t493 = extract<15:8>(v7706)
  t494 = extract<63:56>(v7774)
  t495 = extract<55:48>(v7774)
  t496 = extract<47:40>(v7774)
  t497 = extract<39:32>(v7774)
  t498 = extract<31:24>(v7774)
  t499 = extract<23:16>(v7774)
  t500 = extract<15:8>(v7774)
  t501 = extract<63:56>(v7843)
  t502 = extract<55:48>(v7843)
  t503 = extract<47:40>(v7843)
  t504 = extract<39:32>(v7843)
  t505 = extract<31:24>(v7843)
  t506 = extract<23:16>(v7843)
  t507 = extract<15:8>(v7843)
  t508 = extract<63:56>(v7872)
  t509 = extract<55:48>(v7872)
  t510 = extract<47:40>(v7872)
  t511 = extract<39:32>(v7872)
  t512 = extract<31:24>(v7872)
  t513 = extract<23:16>(v7872)
  t514 = extract<15:8>(v7872)
  t515 = extract<63:56>(v7911)
  t516 = extract<55:48>(v7911)
  t517 = extract<47:40>(v7911)
  t518 = extract<39:32>(v7911)
  t519 = extract<31:24>(v7911)
  t520 = extract<23:16>(v7911)
  t521 = extract<15:8>(v7911)
  t522 = extract<7:0>(v8062)
  t523 = (0x2 * extract<7:0>(v8062))
  t524 = (0x3 * extract<7:0>(v8062))
  t525 = (0x4 * extract<7:0>(v8062))
  t526 = (0x5 * extract<7:0>(v8062))
  t527 = (0x6 * extract<7:0>(v8062))
  t528 = (0x7 * extract<7:0>(v8062))
  t529 = (0x8 * extract<7:0>(v8062))
  t530 = (0x9 * extract<7:0>(v8062))
  t531 = (0xa * extract<7:0>(v8062))
  t532 = (0xb * extract<7:0>(v8062))
  t533 = (0xc * extract<7:0>(v8062))
  t534 = (0xd * extract<7:0>(v8062))
  t535 = (0xe * extract<7:0>(v8062))
  t536 = (0xf * extract<7:0>(v8062))
  t537 = (0x10 * extract<7:0>(v8062))
  t538 = (0x11 * extract<7:0>(v8062))
  t539 = (0x12 * extract<7:0>(v8062))
  t540 = (0x13 * extract<7:0>(v8062))
  t541 = (0x14 * extract<7:0>(v8062))
  t542 = (0x15 * extract<7:0>(v8062))
  t543 = (0x16 * extract<7:0>(v8062))
  t544 = (0x17 * extract<7:0>(v8062))
  t545 = (0x18 * extract<7:0>(v8062))
  t546 = (0x19 * extract<7:0>(v8062))
  t547 = (0x1a * extract<7:0>(v8062))
  t548 = (0x1b * extract<7:0>(v8062))
  t549 = (0x1c * extract<7:0>(v8062))
  t550 = (0x1d * extract<7:0>(v8062))
  t551 = (0x1e * extract<7:0>(v8062))
  t552 = (0x1f * extract<7:0>(v8062))
  t553 = (0x20 * extract<7:0>(v8062))
  t554 = (0x21 * extract<7:0>(v8062))
  t555 = (0x22 * extract<7:0>(v8062))
  t556 = (0x23 * extract<7:0>(v8062))
  t557 = (0x24 * extract<7:0>(v8062))
  t558 = (0x25 * extract<7:0>(v8062))
  t559 = (0x26 * extract<7:0>(v8062))
  t560 = (0x27 * extract<7:0>(v8062))
  t561 = (0x28 * extract<7:0>(v8062))
  t562 = (0x29 * extract<7:0>(v8062))
  t563 = (0x2a * extract<7:0>(v8062))
  t564 = (0x2b * extract<7:0>(v8062))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14111c168: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14116c676: mov rbp, rsp
    rbp = v2783;

    // 0x14116c680: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14116c68b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14116c694: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14116c69c: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14116c6ae: mov rax, r13
    rax = v2831;

    // 0x14116c6c2: mov rdi, rax
    rdi = v2848;

    // 0x14116c6c5: mov r8, rdx
    r8 = v2849;

    // 0x14116c6d5: mov rax, rcx
    rax = v2857;

    // 0x14116c6db: add rax, rdi
    rax = v2853;

    // 0x14116c6f1: add rsi, rsi
    rsi = v2898;

    // 0x14116c6fe: lea rcx, [rax + rdi]
    rcx = v2913;

    // 0x14116c70c: mov r8, rcx
    r8 = v2915;

    // 0x14116c712: sub rcx, rsi
    rcx = v2915;

    // 0x14116c715: mov rsi, rax
    rsi = v2873;

    // 0x14116c791: mov rcx, r15
    rcx = v3119;

    // 0x14116c797: imul rcx, rsi
    rcx = v3123;

    // 0x14116c79b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14116c7ad: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14116c7b6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14116c7c2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14116c7ca: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14116c7d2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14116c7de: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14116c7ed: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14116c7f9: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14116c808: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14116c817: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x14116c86d: mov r11, r15
    r11 = v3119;

    // 0x14116c889: mov rdx, rdi
    rdx = v3187;

    // 0x14116c8b4: imul rdi, rsi
    rdi = v3421;

    // 0x14116c8cf: add r8, r10
    r8 = v3451;

    // 0x14116c8df: mov rdi, r15
    rdi = v3119;

    // 0x14116c8e5: mov r10, rdi
    r10 = v3482;

    // 0x14116c8f8: imul r11, rsi
    r11 = v3502;

    // 0x14116c92d: add rcx, r14
    rcx = v3568;

    // 0x14116c951: imul r10, rsi
    r10 = v3618;

    // 0x14116c97f: add rcx, rdi
    rcx = v3673;

    // 0x14116c9a6: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3723;

    // 0x14116c9e1: imul r10, qword ptr [rbp - 0x20]
    r10 = v3762;

    // 0x14116ca00: mov rcx, rax
    rcx = v3836;

    // 0x14116ca08: mov rsi, r13
    rsi = v2831;

    // 0x14116ca0e: mov rdx, r13
    rdx = v2831;

    // 0x14116ca36: mov r10, rdi
    r10 = v3900;

    // 0x14116ca55: mov rdi, r14
    rdi = v3940;

    // 0x14116ca5f: mov rax, qword ptr [rbp - 0x48]
    rax = v3269;

    // 0x14116ca63: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3161;

    // 0x14116ca67: sub rdx, rax
    rdx = v3963;

    // 0x14116ca6e: add rdx, rax
    rdx = v3961;

    // 0x14116ca98: add rdi, r15
    rdi = v4020;

    // 0x14116ca9f: add r10, rdi
    r10 = v4031;

    // 0x14116caa2: mov r13, rdi
    r13 = v4031;

    // 0x14116caeb: mov r12, rdi
    r12 = v4065;

    // 0x14116cb7e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3977;

    // 0x14116cbb8: mov rax, qword ptr [rbp - 0x98]
    rax = v3189;

    // 0x14116cbe2: mov r14, qword ptr [rbp - 0x20]
    r14 = v3051;

    // 0x14116cbe6: imul rsi, r14
    rsi = v4501;

    // 0x14116cc0e: mov r13, r9
    r13 = v3313;

    // 0x14116cc11: add rax, rdx
    rax = v4560;

    // 0x14116cc25: mov r9, qword ptr [rbp - 0x40]
    r9 = v3135;

    // 0x14116cc29: mov rax, r9
    rax = v4595;

    // 0x14116cc2c: xor rax, rsi
    rax = t1;

    // 0x14116cc2f: imul rax, rsi
    rax = t2;

    // 0x14116cc33: mov rcx, rax
    rcx = v4606;

    // 0x14116cc36: shr rcx, 0x3c
    rcx = t3;

    // 0x14116cc3a: mov rdx, rax
    rdx = v4606;

    // 0x14116cc3d: shr rdx, 0x20
    rdx = t4;

    // 0x14116cc41: shr rdx, cl
    rdx = t5;

    // 0x14116cc44: xor rdx, rax
    rdx = t6;

    // 0x14116cc51: mov r8, r9
    r8 = v4595;

    // 0x14116cc54: xor r8, rdi
    r8 = t7;

    // 0x14116cc57: imul r8, rdi
    r8 = t8;

    // 0x14116cc5b: mov rcx, r8
    rcx = v4653;

    // 0x14116cc5e: shr rcx, 0x3c
    rcx = t9;

    // 0x14116cc62: mov rax, r8
    rax = v4653;

    // 0x14116cc65: shr rax, 0x20
    rax = t10;

    // 0x14116cc69: shr rax, cl
    rax = t11;

    // 0x14116cc6c: imul rdx, rsi
    rdx = t12;

    // 0x14116cc70: xor rax, r8
    rax = t13;

    // 0x14116cc73: imul rax, rdi
    rax = t14;

    // 0x14116cc77: xor rdx, rax
    rdx = t15;

    // 0x14116cc84: mov r8, r9
    r8 = v4595;

    // 0x14116cc87: mov r10, r9
    r10 = v4595;

    // 0x14116cc8a: xor r8, rdi
    r8 = t16;

    // 0x14116cc8d: imul r8, rdi
    r8 = t17;

    // 0x14116cc91: mov rcx, r8
    rcx = v4717;

    // 0x14116cc94: shr rcx, 0x3c
    rcx = t18;

    // 0x14116cc98: mov r9, r8
    r9 = v4717;

    // 0x14116cc9b: shr r9, 0x20
    r9 = t19;

    // 0x14116cc9f: shr r9, cl
    r9 = t20;

    // 0x14116ccac: add rsi, rdx
    rsi = t21;

    // 0x14116ccaf: xor r9, r8
    r9 = t22;

    // 0x14116ccb2: imul r9, rdi
    r9 = t23;

    // 0x14116ccb6: xor r9, rax
    r9 = t24;

    // 0x14116ccc3: xor rdx, r9
    rdx = t25;

    // 0x14116ccd0: mov r8, r10
    r8 = v4708;

    // 0x14116ccd3: xor r8, rdi
    r8 = t26;

    // 0x14116ccd6: imul r8, rdi
    r8 = t27;

    // 0x14116ccda: mov rcx, r8
    rcx = v4794;

    // 0x14116ccdd: shr rcx, 0x3c
    rcx = t28;

    // 0x14116cce1: mov r9, r8
    r9 = v4794;

    // 0x14116cce4: shr r9, 0x20
    r9 = t29;

    // 0x14116cce8: shr r9, cl
    r9 = t30;

    // 0x14116cceb: xor r9, r8
    r9 = t31;

    // 0x14116ccee: imul r9, rdi
    r9 = t32;

    // 0x14116ccf2: xor r9, rax
    r9 = t33;

    // 0x14116ccff: xor rcx, r9
    rcx = t34;

    // 0x14116cd04: or rcx, rdx
    rcx = t35;

    // 0x14116cd07: sete dil
    rdi = t36;

    // 0x14116cd15: mov r8, r10
    r8 = v4708;

    // 0x14116cd18: xor r8, rdx
    r8 = t37;

    // 0x14116cd1b: imul r8, rdx
    r8 = t38;

    // 0x14116cd1f: mov rcx, r8
    rcx = v4877;

    // 0x14116cd22: shr rcx, 0x3c
    rcx = t39;

    // 0x14116cd26: mov r9, r8
    r9 = v4877;

    // 0x14116cd29: shr r9, 0x20
    r9 = t40;

    // 0x14116cd2d: shr r9, cl
    r9 = t41;

    // 0x14116cd30: xor r9, r8
    r9 = t42;

    // 0x14116cd33: imul r9, rdx
    r9 = t43;

    // 0x14116cd37: xor r9, rax
    r9 = t44;

    // 0x14116cd49: sete dl
    rdx = t45;

    // 0x14116cd4c: and edx, edi
    rdx = t46;

    // 0x14116cd4e: imul rdx, rsi
    rdx = t47;

    // 0x14116cd5c: mov r12, qword ptr [rbp - 0x28]
    r12 = v3148;

    // 0x14116cd60: mov r11, r12
    r11 = v4957;

    // 0x14116cd6a: mov rcx, r11
    rcx = v4968;

    // 0x14116cd71: mov r10, r11
    r10 = v4968;

    // 0x14116cd85: mov r8, r12
    r8 = v4957;

    // 0x14116cd8f: mov rcx, r8
    rcx = v5008;

    // 0x14116cd96: mov rsi, r8
    rsi = v5008;

    // 0x14116cdc8: mov r9, r12
    r9 = v4957;

    // 0x14116cdd2: mov rcx, r9
    rcx = v5086;

    // 0x14116cdd9: mov r11, r9
    r11 = v5086;

    // 0x14116ce04: mov r9, r12
    r9 = v4957;

    // 0x14116ce0e: mov rcx, r9
    rcx = v5153;

    // 0x14116ce15: mov r11, r9
    r11 = v5153;

    // 0x14116ce39: mov r9, qword ptr [rbp - 0x18]
    r9 = v3081;

    // 0x14116ce4d: sub rdi, rdx
    rdi = t48;

    // 0x14116ce58: imul rdi, r8
    rdi = v5229;

    // 0x14116ce6a: mov r15, rcx
    r15 = v5265;

    // 0x14116ce7b: mov r10, r12
    r10 = v4957;

    // 0x14116ce85: mov rcx, r10
    rcx = v5296;

    // 0x14116ce8c: mov r9, r10
    r9 = v5296;

    // 0x14116cea4: add rdi, rdx
    rdi = t49;

    // 0x14116cea7: mov rcx, r9
    rcx = v5336;

    // 0x14116ceaa: sub rcx, rdi
    rcx = t50;

    // 0x14116ceb7: add r10, rcx
    r10 = t51;

    // 0x14116cec4: mov r11, qword ptr [rbp - 0x38]
    r11 = v3174;

    // 0x14116cec8: mov r8, r11
    r8 = v5384;

    // 0x14116cecb: xor r8, rsi
    r8 = t52;

    // 0x14116cece: imul r8, rsi
    r8 = t53;

    // 0x14116ced2: mov rcx, r8
    rcx = v5395;

    // 0x14116ced5: shr rcx, 0x3c
    rcx = t54;

    // 0x14116ced9: mov rdx, r8
    rdx = v5395;

    // 0x14116cedc: shr rdx, 0x20
    rdx = t55;

    // 0x14116cee0: shr rdx, cl
    rdx = t56;

    // 0x14116cee7: add r10, rdi
    r10 = v5354;

    // 0x14116ceea: xor rdx, r8
    rdx = t57;

    // 0x14116ceed: imul rdx, rsi
    rdx = t58;

    // 0x14116cef1: mov rsi, r11
    rsi = v5384;

    // 0x14116cef4: xor rsi, rax
    rsi = t59;

    // 0x14116cef7: imul rsi, rax
    rsi = t60;

    // 0x14116cefb: mov rcx, rsi
    rcx = v5456;

    // 0x14116cefe: shr rcx, 0x3c
    rcx = t61;

    // 0x14116cf02: mov rdi, rsi
    rdi = v5456;

    // 0x14116cf05: shr rdi, 0x20
    rdi = t62;

    // 0x14116cf09: shr rdi, cl
    rdi = t63;

    // 0x14116cf0c: xor rdi, rsi
    rdi = t64;

    // 0x14116cf0f: imul rdi, rax
    rdi = t65;

    // 0x14116cf13: xor rdi, rdx
    rdi = t66;

    // 0x14116cf20: xor rax, rdi
    rax = t67;

    // 0x14116cf2d: mov r8, r11
    r8 = v5384;

    // 0x14116cf30: xor r8, rdi
    r8 = t68;

    // 0x14116cf33: imul r8, rdi
    r8 = t69;

    // 0x14116cf37: mov rcx, r8
    rcx = v5523;

    // 0x14116cf3a: shr rcx, 0x3c
    rcx = t70;

    // 0x14116cf3e: mov rsi, r8
    rsi = v5523;

    // 0x14116cf41: shr rsi, 0x20
    rsi = t71;

    // 0x14116cf45: shr rsi, cl
    rsi = t72;

    // 0x14116cf48: xor rsi, r8
    rsi = t73;

    // 0x14116cf4b: imul rsi, rdi
    rsi = t74;

    // 0x14116cf4f: xor rsi, rdx
    rsi = t75;

    // 0x14116cf5c: mov r8, r11
    r8 = v5384;

    // 0x14116cf5f: xor r8, rdi
    r8 = t76;

    // 0x14116cf62: imul r8, rdi
    r8 = t77;

    // 0x14116cf66: mov rcx, r8
    rcx = v5581;

    // 0x14116cf69: shr rcx, 0x3c
    rcx = t78;

    // 0x14116cf6d: mov r9, r8
    r9 = v5581;

    // 0x14116cf70: shr r9, 0x20
    r9 = t79;

    // 0x14116cf74: shr r9, cl
    r9 = t80;

    // 0x14116cf81: xor rcx, rsi
    rcx = t81;

    // 0x14116cf84: or rcx, rax
    rcx = t82;

    // 0x14116cf87: xor r9, r8
    r9 = t83;

    // 0x14116cf8a: imul r9, rdi
    r9 = t84;

    // 0x14116cf8e: xor r9, rdx
    r9 = t85;

    // 0x14116cf9b: xor rax, r9
    rax = t86;

    // 0x14116cf9e: mov rdi, r14
    rdi = v4526;

    // 0x14116cfb0: sub r9, r10
    r9 = t87;

    // 0x14116cfbb: imul r9, rsi
    r9 = v5666;

    // 0x14116cfbf: or rax, rcx
    rax = t88;

    // 0x14116cfc7: sete al
    rax = t89;

    // 0x14116cfca: and eax, edi
    rax = t90;

    // 0x14116cfcc: mov r15, rax
    r15 = v5703;

    // 0x14116cfdd: mov rsi, r11
    rsi = v5384;

    // 0x14116cfe0: xor rsi, rax
    rsi = t91;

    // 0x14116cfe3: imul rsi, rax
    rsi = t92;

    // 0x14116cfe7: mov rcx, rsi
    rcx = v5734;

    // 0x14116cfea: shr rcx, 0x3c
    rcx = t93;

    // 0x14116cfee: mov rdi, rsi
    rdi = v5734;

    // 0x14116cff1: shr rdi, 0x20
    rdi = t94;

    // 0x14116cff5: shr rdi, cl
    rdi = t95;

    // 0x14116cff8: xor rdi, rsi
    rdi = t96;

    // 0x14116cffb: imul rdi, rax
    rdi = t97;

    // 0x14116cfff: xor rdi, rdx
    rdi = t98;

    // 0x14116d009: mov rax, rdi
    rax = v5774;

    // 0x14116d00c: sub rax, r10
    rax = t99;

    // 0x14116d00f: sub rax, r9
    rax = t100;

    // 0x14116d01c: add rdi, rax
    rdi = t101;

    // 0x14116d029: mov r8, qword ptr [rbp - 0x88]
    r8 = v3230;

    // 0x14116d030: mov rsi, r8
    rsi = v5822;

    // 0x14116d033: xor rsi, rdx
    rsi = t102;

    // 0x14116d036: imul rsi, rdx
    rsi = t103;

    // 0x14116d03a: mov rcx, rsi
    rcx = v5833;

    // 0x14116d03d: shr rcx, 0x3c
    rcx = t104;

    // 0x14116d041: mov rax, rsi
    rax = v5833;

    // 0x14116d044: shr rax, 0x20
    rax = t105;

    // 0x14116d048: shr rax, cl
    rax = t106;

    // 0x14116d055: mov r14, r8
    r14 = v5822;

    // 0x14116d058: mov r12, r8
    r12 = v5822;

    // 0x14116d05b: xor r14, r11
    r14 = t107;

    // 0x14116d05e: imul r14, r11
    r14 = t108;

    // 0x14116d062: mov rcx, r14
    rcx = v5875;

    // 0x14116d065: shr rcx, 0x3c
    rcx = t109;

    // 0x14116d069: mov r8, r14
    r8 = v5875;

    // 0x14116d06c: shr r8, 0x20
    r8 = t110;

    // 0x14116d070: shr r8, cl
    r8 = t111;

    // 0x14116d073: xor rax, rsi
    rax = t112;

    // 0x14116d076: imul rax, rdx
    rax = t113;

    // 0x14116d07a: xor r8, r14
    r8 = t114;

    // 0x14116d07d: imul r8, r11
    r8 = t115;

    // 0x14116d081: xor rax, r8
    rax = t116;

    // 0x14116d08e: xor rsi, rax
    rsi = t117;

    // 0x14116d09b: mov rdx, r12
    rdx = v5866;

    // 0x14116d09e: xor rdx, rax
    rdx = t118;

    // 0x14116d0a1: imul rdx, rax
    rdx = t119;

    // 0x14116d0a5: mov rcx, rdx
    rcx = v5953;

    // 0x14116d0a8: shr rcx, 0x3c
    rcx = t120;

    // 0x14116d0ac: mov r11, rdx
    r11 = v5953;

    // 0x14116d0af: shr r11, 0x20
    r11 = t121;

    // 0x14116d0b3: shr r11, cl
    r11 = t122;

    // 0x14116d0b6: xor r11, rdx
    r11 = t123;

    // 0x14116d0b9: imul r11, rax
    r11 = t124;

    // 0x14116d0bd: xor r11, r8
    r11 = t125;

    // 0x14116d0ca: xor rcx, r11
    rcx = t126;

    // 0x14116d0cd: imul rdi, r15
    rdi = t127;

    // 0x14116d0d1: mov r14, r13
    r14 = v4572;

    // 0x14116d0da: lea rax, [r9 + rdi]
    rax = t128;

    // 0x14116d0de: add rax, r10
    rax = t129;

    // 0x14116d0eb: sub rdx, rax
    rdx = t130;

    // 0x14116d0fa: or rcx, rsi
    rcx = t131;

    // 0x14116d0fd: sete sil
    rsi = t132;

    // 0x14116d101: and sil, r14b
    rsi = t133;

    // 0x14116d10e: mov r14, r12
    r14 = v5866;

    // 0x14116d111: xor r14, r11
    r14 = t134;

    // 0x14116d114: imul r14, r11
    r14 = t135;

    // 0x14116d118: mov rcx, r14
    rcx = v6088;

    // 0x14116d11b: shr rcx, 0x3c
    rcx = t136;

    // 0x14116d11f: mov r15, r14
    r15 = v6088;

    // 0x14116d122: shr r15, 0x20
    r15 = t137;

    // 0x14116d126: shr r15, cl
    r15 = t138;

    // 0x14116d129: xor r15, r14
    r15 = t139;

    // 0x14116d12c: imul r15, r11
    r15 = t140;

    // 0x14116d130: xor r15, r8
    r15 = t141;

    // 0x14116d14d: mov r11, qword ptr [rbp - 0x30]
    r11 = v3580;

    // 0x14116d151: mov r13, qword ptr [rcx + r11]
    r13 = v4403;

    // 0x14116d15f: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3685;

    // 0x14116d166: mov rcx, qword ptr [rcx + r11]
    rcx = v4403;

    // 0x14116d16e: sete r14b
    r14 = t142;

    // 0x14116d17c: mov r15, r12
    r15 = v5866;

    // 0x14116d17f: xor r15, r11
    r15 = t143;

    // 0x14116d182: imul r15, r11
    r15 = t144;

    // 0x14116d186: mov rcx, r15
    rcx = v6188;

    // 0x14116d189: shr rcx, 0x3c
    rcx = t145;

    // 0x14116d18d: mov r12, r15
    r12 = v6188;

    // 0x14116d190: shr r12, 0x20
    r12 = t146;

    // 0x14116d194: shr r12, cl
    r12 = t147;

    // 0x14116d19e: xor r12, r15
    r12 = t148;

    // 0x14116d1a1: imul r12, r11
    r12 = t149;

    // 0x14116d1a5: xor r12, r8
    r12 = t150;

    // 0x14116d1a8: sub r12, r10
    r12 = t151;

    // 0x14116d1ab: sub r12, r9
    r12 = t152;

    // 0x14116d1ae: sub r12, rdi
    r12 = t153;

    // 0x14116d1b1: sub r12, rdx
    r12 = v6260;

    // 0x14116d1be: add rcx, r12
    rcx = t154;

    // 0x14116d1c1: add rax, qword ptr [rbp - 0xa8]
    rax = t155;

    // 0x14116d1c8: add rax, rdx
    rax = v6286;

    // 0x14116d1d5: add rdx, rax
    rdx = t156;

    // 0x14116d1dc: add rdx, rcx
    rdx = v6304;

    // 0x14116d1eb: mov rdx, r13
    rdx = v6156;

    // 0x14116d1f1: mov r9, qword ptr [rbp - 0x60]
    r9 = v2818;

    // 0x14116d1f5: sub r9, rdx
    r9 = v6361;

    // 0x14116d207: or rcx, qword ptr [rbp - 0x10]
    rcx = v5265;

    // 0x14116d20b: mov rsi, r9
    rsi = v6363;

    // 0x14116d212: mov r11, rcx
    r11 = v6398;

    // 0x14116d219: add rdx, rsi
    rdx = v6407;

    // 0x14116d21c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3204;

    // 0x14116d223: sub rdi, rdx
    rdi = v6432;

    // 0x14116d226: mov r10, qword ptr [rbp - 0x28]
    r10 = v5674;

    // 0x14116d22a: imul rdi, r10
    rdi = v6434;

    // 0x14116d234: mov r8, r13
    r8 = v6156;

    // 0x14116d23c: add rsi, rdi
    rsi = v6444;

    // 0x14116d23f: sub r9, rsi
    r9 = t157;

    // 0x14116d242: sub r8, rdx
    r8 = v6467;

    // 0x14116d245: lea rcx, [rdx + rdi]
    rcx = v6444;

    // 0x14116d249: sub r8, rdi
    r8 = t158;

    // 0x14116d24c: mov rsi, r9
    rsi = v6482;

    // 0x14116d24f: mov rdx, r9
    rdx = v6482;

    // 0x14116d252: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5703;

    // 0x14116d256: imul rdx, rdi
    rdx = t159;

    // 0x14116d25a: add rcx, rdx
    rcx = t160;

    // 0x14116d25d: sub r8, rdx
    r8 = t161;

    // 0x14116d260: sub rsi, rdx
    rsi = t162;

    // 0x14116d263: mov rdx, rsi
    rdx = v6534;

    // 0x14116d26b: add rcx, r8
    rcx = v6518;

    // 0x14116d26e: sub rdx, r8
    rdx = v6542;

    // 0x14116d271: mov rsi, r14
    rsi = v6219;

    // 0x14116d27c: add rdx, rcx
    rdx = v6548;

    // 0x14116d286: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3217;

    // 0x14116d28a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3135;

    // 0x14116d28e: sub rdx, rcx
    rdx = t163;

    // 0x14116d291: mov r8, r11
    r8 = v6411;

    // 0x14116d294: or r8, r10
    r8 = v6442;

    // 0x14116d29b: or r8, rdi
    r8 = t164;

    // 0x14116d2a2: and r14d, r8d
    r14 = t165;

    // 0x14116d2a5: mov r9, r8
    r9 = v6639;

    // 0x14116d2a8: and r14d, 1
    r14 = t166;

    // 0x14116d2ac: or r14d, esi
    r14 = t166;

    // 0x14116d2af: imul r14, rdx
    r14 = t167;

    // 0x14116d2b3: add r14, rcx
    r14 = t168;

    // 0x14116d2b6: mov rax, r13
    rax = v6156;

    // 0x14116d2b9: mov r12, qword ptr [rbp - 0x88]
    r12 = v3230;

    // 0x14116d2c0: or rax, r12
    rax = v6687;

    // 0x14116d2c3: lea rcx, [r12 + r13]
    rcx = v6687;

    // 0x14116d2c7: mov rdx, rcx
    rdx = v6696;

    // 0x14116d2cd: mov rax, r12
    rax = v6687;

    // 0x14116d2da: and rax, r8
    rax = t169;

    // 0x14116d2dd: and rdx, r8
    rdx = t170;

    // 0x14116d2e0: mov rsi, r12
    rsi = v6687;

    // 0x14116d2e3: shr rsi, 0x27
    rsi = t171;

    // 0x14116d2e7: mov rdi, r13
    rdi = v6156;

    // 0x14116d2f0: or ebx, esi
    rbx = t172;

    // 0x14116d2f5: adc edi, esi
    rdi = t173;

    // 0x14116d2fd: sbb edi, ebx
    rdi = t174;

    // 0x14116d2ff: mov rax, qword ptr [rbp - 0xe0]
    rax = v3807;

    // 0x14116d306: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3996;

    // 0x14116d30d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4574;

    // 0x14116d318: shl rdi, 0x27
    rdi = t175;

    // 0x14116d31c: or rdi, rcx
    rdi = v6812;

    // 0x14116d31f: mov eax, r12d
    rax = t176;

    // 0x14116d322: or eax, r13d
    rax = t176;

    // 0x14116d325: lea r10d, [r12 + r13]
    r10 = t177;

    // 0x14116d329: mov ecx, r10d
    rcx = t177;

    // 0x14116d32f: mov rax, qword ptr [rbp - 0x68]
    rax = v3191;

    // 0x14116d333: sub rax, rdi
    rax = t178;

    // 0x14116d33a: imul r9, rax
    r9 = t179;

    // 0x14116d347: mov r8d, r12d
    r8 = t180;

    // 0x14116d34a: and r8d, ebx
    r8 = t181;

    // 0x14116d34d: and ecx, ebx
    rcx = t182;

    // 0x14116d352: mov r9, r12
    r9 = v6687;

    // 0x14116d355: shr r9, 0x19
    r9 = t183;

    // 0x14116d359: mov r15d, r9d
    r15 = t184;

    // 0x14116d35c: and r15d, ebx
    r15 = t185;

    // 0x14116d35f: mov rsi, r13
    rsi = v6156;

    // 0x14116d366: lea r11d, [rsi + r9]
    r11 = t186;

    // 0x14116d36a: or r9d, esi
    r9 = t187;

    // 0x14116d37b: seta r8b
    r8 = t188;

    // 0x14116d37f: add r11d, edx
    r11 = t186;

    // 0x14116d382: mov ecx, r11d
    rcx = t186;

    // 0x14116d385: and ecx, ebx
    rcx = t189;

    // 0x14116d38a: sub r11d, r8d
    r11 = t190;

    // 0x14116d38d: and ebx, r11d
    rbx = t191;

    // 0x14116d390: shl r11, 0x19
    r11 = t192;

    // 0x14116d394: or r10, r11
    r10 = v7030;

    // 0x14116d39b: shr r12, 0x32
    r12 = t193;

    // 0x14116d3a2: or r11d, r12d
    r11 = t194;

    // 0x14116d3c6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2673;

    // 0x14116d3cd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6316;

    // 0x14116d3d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6581;

    // 0x14116d3e0: seta al
    rax = t195;

    // 0x14116d3e3: add r9d, r8d
    r9 = t196;

    // 0x14116d3e6: neg r9d
    r9 = t197;

    // 0x14116d3f2: sete cl
    rcx = t198;

    // 0x14116d3f5: and ecx, r8d
    rcx = t199;

    // 0x14116d3f8: or ecx, eax
    rcx = t200;

    // 0x14116d3fa: add ecx, r11d
    rcx = t201;

    // 0x14116d3fd: add r13d, r12d
    r13 = t202;

    // 0x14116d400: add r13d, r15d
    r13 = t202;

    // 0x14116d403: sub r13d, ecx
    r13 = t203;

    // 0x14116d410: and rax, r10
    rax = t204;

    // 0x14116d413: shl r13, 0x32
    r13 = t205;

    // 0x14116d417: sub rax, rdi
    rax = t206;

    // 0x14116d41a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6870;

    // 0x14116d41e: sub rax, rdx
    rax = t207;

    // 0x14116d421: add rax, r13
    rax = t208;

    // 0x14116d424: lea rcx, [rdx + rdi]
    rcx = t209;

    // 0x14116d428: mov rdi, rdx
    rdi = v7288;

    // 0x14116d42b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6851;

    // 0x14116d42f: sub rdx, rdi
    rdx = t210;

    // 0x14116d432: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6044;

    // 0x14116d43a: add rcx, rax
    rcx = v7306;

    // 0x14116d43d: sub rdx, rax
    rdx = v7312;

    // 0x14116d445: add rdx, rcx
    rdx = v7326;

    // 0x14116d459: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2831;

    // 0x14116d463: add rax, qword ptr [rbp - 0xd0]
    rax = v4428;

    // 0x14116d478: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3269;

    // 0x14116d47c: sub r9, rsi
    r9 = v7367;

    // 0x14116d47f: mov rax, qword ptr [rbp - 0x50]
    rax = v6398;

    // 0x14116d487: add rsi, rax
    rsi = v7402;

    // 0x14116d48a: sub r9, rax
    r9 = v7392;

    // 0x14116d48d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4463;

    // 0x14116d494: sub rdx, rsi
    rdx = v7422;

    // 0x14116d497: mov r8, qword ptr [rbp - 0x28]
    r8 = v5674;

    // 0x14116d49b: imul rdx, r8
    rdx = v7424;

    // 0x14116d49f: sub rcx, rsi
    rcx = v7386;

    // 0x14116d4a2: add rsi, rdx
    rsi = v7434;

    // 0x14116d4ab: mov r14, qword ptr [rbp - 0x70]
    r14 = v5703;

    // 0x14116d4af: imul rcx, r14
    rcx = t211;

    // 0x14116d4b3: add rsi, rcx
    rsi = t212;

    // 0x14116d4ba: sub r9, rcx
    r9 = t213;

    // 0x14116d4c7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3243;

    // 0x14116d4ce: imul rdx, rsi
    rdx = t214;

    // 0x14116d4d2: mov r12, qword ptr [rbp - 0x18]
    r12 = v6162;

    // 0x14116d4d6: sub rsi, r12
    rsi = v7505;

    // 0x14116d4d9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6621;

    // 0x14116d4dd: imul rcx, rsi
    rcx = v7513;

    // 0x14116d4e1: sub rdx, r12
    rdx = v7507;

    // 0x14116d4e4: sub rdx, rcx
    rdx = t215;

    // 0x14116d4e7: imul rdx, r14
    rdx = t216;

    // 0x14116d4eb: add rdx, rcx
    rdx = t217;

    // 0x14116d4ee: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5774;

    // 0x14116d4f5: sub rdi, qword ptr [rbp - 0x78]
    rdi = t218;

    // 0x14116d503: add r13, rdi
    r13 = t219;

    // 0x14116d517: imul r11, qword ptr [rbp - 0x80]
    r11 = v7577;

    // 0x14116d52e: sub r11, r15
    r11 = v7585;

    // 0x14116d53e: imul rdi, r8
    rdi = v7613;

    // 0x14116d552: imul rcx, r14
    rcx = t220;

    // 0x14116d556: sub r11, rcx
    r11 = t221;

    // 0x14116d563: add r10, r11
    r10 = t222;

    // 0x14116d566: mov rax, rbx
    rax = v7320;

    // 0x14116d56d: sub r11, r10
    r11 = v7647;

    // 0x14116d570: mov rbx, r11
    rbx = v7671;

    // 0x14116d57d: add r11, rbx
    r11 = t223;

    // 0x14116d580: imul r13, r14
    r13 = t224;

    // 0x14116d584: mov rbx, r14
    rbx = v7470;

    // 0x14116d587: mov r14, qword ptr [rbp - 0x30]
    r14 = v6219;

    // 0x14116d58b: or rbx, r14
    rbx = v7695;

    // 0x14116d58e: add r12, rdx
    r12 = v7547;

    // 0x14116d595: sub rsi, rdx
    rsi = t225;

    // 0x14116d598: neg rdx
    rdx = t226;

    // 0x14116d59f: sub rsi, rdx
    rsi = v7725;

    // 0x14116d5aa: or r14, rax
    r14 = v7665;

    // 0x14116d5ad: mov r12, rax
    r12 = v7665;

    // 0x14116d5b4: add r9, qword ptr [rbp - 0x48]
    r9 = v7476;

    // 0x14116d5b8: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x14116d5c6: mov rax, qword ptr [rbp - 0x28]
    rax = v5674;

    // 0x14116d5ca: or rax, r12
    rax = v7795;

    // 0x14116d5cd: mov r9, qword ptr [rbp - 0x80]
    r9 = v5237;

    // 0x14116d5d4: or rax, qword ptr [rbp - 0x10]
    rax = v7806;

    // 0x14116d5d8: or rbx, rax
    rbx = t227;

    // 0x14116d5db: mov rax, qword ptr [rbp - 0xa0]
    rax = v3204;

    // 0x14116d5e2: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3256;

    // 0x14116d5e9: sub rax, r14
    rax = t228;

    // 0x14116d5ec: imul rbx, rax
    rbx = t229;

    // 0x14116d5f0: add rbx, r14
    rbx = t230;

    // 0x14116d5fa: mov rax, qword ptr [rbp - 0x18]
    rax = v7706;

    // 0x14116d5fe: add rax, rdx
    rax = v7862;

    // 0x14116d601: add rsi, rax
    rsi = v7864;

    // 0x14116d60b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5336;

    // 0x14116d623: add rax, r13
    rax = t231;

    // 0x14116d637: imul rax, r9
    rax = v7930;

    // 0x14116d642: add rax, r15
    rax = v7936;

    // 0x14116d648: add rax, rcx
    rax = t232;

    // 0x14116d64b: add rax, r10
    rax = v7960;

    // 0x14116d64e: add rax, r11
    rax = v7968;

    // 0x14116d65b: add rcx, rax
    rcx = t233;

    // 0x14116d65e: add rcx, qword ptr [rbp - 0x20]
    rcx = t234;

    // 0x14116d662: mov r12, r8
    r12 = v7782;

    // 0x14116d66c: pop rbp
    rbp = v2057;

    // 0x140438caf: mov rsp, r12
    rsp = v8002;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7153;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6677;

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
    r9 = v7346;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7774;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7843;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7872;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140438cbf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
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
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x1403cb3fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14111c179: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14111c187: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14111c19c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xaa;
    *(uint8_t*)0x7fff001fefe6 = 0x37;
    *(uint8_t*)0x7fff001fefe5 = 0xd7;
    *(uint8_t*)0x7fff001fefe4 = 0x5b;
    *(uint8_t*)0x7fff001fefe3 = 0x79;
    *(uint8_t*)0x7fff001fefe2 = 0xa;
    *(uint8_t*)0x7fff001fefe1 = 0x3e;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14116c675: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14116c684: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x40;
    *(uint8_t*)0x7fff001fed8e = 0xdd;
    *(uint8_t*)0x7fff001fed8d = 0x6a;
    *(uint8_t*)0x7fff001fed8c = 0x82;
    *(uint8_t*)0x7fff001fed8b = 0xd8;
    *(uint8_t*)0x7fff001fed8a = 0x2d;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x14116c690: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t319;
    *(uint8_t*)0x7fff001fedd6 = t320;
    *(uint8_t*)0x7fff001fedd5 = t321;
    *(uint8_t*)0x7fff001fedd4 = t322;
    *(uint8_t*)0x7fff001fedd3 = t323;
    *(uint8_t*)0x7fff001fedd2 = t324;
    *(uint8_t*)0x7fff001fedd1 = t325;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x14116c72a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116c733: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116c751: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5af13d337bd3d26;

    // 0x14116c757: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x14116c767: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3822daf1606c9fb0;

    // 0x14116c76e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3081;

    // 0x14116c77c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3822daf1606c9faf;

    // 0x14116c7a0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v3135;

    // 0x14116c7a9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3148;

    // 0x14116c7b2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
    *(uint64_t*)0x7fff001fee20 = v3161;

    // 0x14116c7be: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t340;
    *(uint8_t*)0x7fff001fedfe = t341;
    *(uint8_t*)0x7fff001fedfd = t342;
    *(uint8_t*)0x7fff001fedfc = t343;
    *(uint8_t*)0x7fff001fedfb = t344;
    *(uint8_t*)0x7fff001fedfa = t345;
    *(uint8_t*)0x7fff001fedf9 = t346;
    *(uint64_t*)0x7fff001fedf8 = v3174;

    // 0x14116c7da: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t347;
    *(uint8_t*)0x7fff001fedce = t348;
    *(uint8_t*)0x7fff001fedcd = t349;
    *(uint8_t*)0x7fff001fedcc = t350;
    *(uint8_t*)0x7fff001fedcb = t351;
    *(uint8_t*)0x7fff001fedca = t352;
    *(uint8_t*)0x7fff001fedc9 = t353;
    *(uint64_t*)0x7fff001fedc8 = v3191;

    // 0x14116c7e6: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t354;
    *(uint8_t*)0x7fff001fed96 = t355;
    *(uint8_t*)0x7fff001fed95 = t356;
    *(uint8_t*)0x7fff001fed94 = t357;
    *(uint8_t*)0x7fff001fed93 = t358;
    *(uint8_t*)0x7fff001fed92 = t359;
    *(uint8_t*)0x7fff001fed91 = t360;
    *(uint64_t*)0x7fff001fed90 = v3204;

    // 0x14116c7f5: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t361;
    *(uint8_t*)0x7fff001fedde = t362;
    *(uint8_t*)0x7fff001feddd = t363;
    *(uint8_t*)0x7fff001feddc = t364;
    *(uint8_t*)0x7fff001feddb = t365;
    *(uint8_t*)0x7fff001fedda = t366;
    *(uint8_t*)0x7fff001fedd9 = t367;
    *(uint64_t*)0x7fff001fedd8 = v3217;

    // 0x14116c801: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t368;
    *(uint8_t*)0x7fff001fedae = t369;
    *(uint8_t*)0x7fff001fedad = t370;
    *(uint8_t*)0x7fff001fedac = t371;
    *(uint8_t*)0x7fff001fedab = t372;
    *(uint8_t*)0x7fff001fedaa = t373;
    *(uint8_t*)0x7fff001feda9 = t374;
    *(uint64_t*)0x7fff001feda8 = v3230;

    // 0x14116c810: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t375;
    *(uint8_t*)0x7fff001fed46 = t376;
    *(uint8_t*)0x7fff001fed45 = t377;
    *(uint8_t*)0x7fff001fed44 = t378;
    *(uint8_t*)0x7fff001fed43 = t379;
    *(uint8_t*)0x7fff001fed42 = t380;
    *(uint8_t*)0x7fff001fed41 = t381;
    *(uint64_t*)0x7fff001fed40 = v3243;

    // 0x14116c81f: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xd1;
    *(uint8_t*)0x7fff001fed3e = 0xba;
    *(uint8_t*)0x7fff001fed3d = 0xa;
    *(uint8_t*)0x7fff001fed3c = 0x5c;
    *(uint8_t*)0x7fff001fed3b = 0xa8;
    *(uint8_t*)0x7fff001fed3a = 0x44;
    *(uint8_t*)0x7fff001fed39 = 0x1e;
    *(uint64_t*)0x7fff001fed38 = v3256;

    // 0x14116c82a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3269;

    // 0x14116c838: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd94cc1c0fdbf545;

    // 0x14116c83b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14116c84c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd94cc1c0fdbf546;

    // 0x14116c8a3: mov qword ptr [rdi + r15], r13
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x14116c91f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3189;

    // 0x14116c930: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3580;

    // 0x14116c982: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xce;
    *(uint8_t*)0x7fff001fed76 = 0x66;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0x68;
    *(uint8_t*)0x7fff001fed73 = 0x5e;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0xa6;
    *(uint64_t*)0x7fff001fed70 = v3685;

    // 0x14116c9e9: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3807;

    // 0x14116ca11: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x14116ca71: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3977;

    // 0x14116ca79: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3996;

    // 0x14116cae4: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14116caf5: cmp r15, r13
    *(bytes<0>*)<sym> = v4020;

    // 0x14116cafc: cmp rdi, r13
    *(bytes<0>*)<sym> = v4065;

    // 0x14116cb12: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x47c8ba93;

    // 0x14116cb1e: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116cb53: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116cb5e: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116cb6d: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x68e7dcf5;

    // 0x14116cb82: mov qword ptr [rax + r8], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4403;

    // 0x14116cb9b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x34;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xee;
    *(uint8_t*)0x7fff001fed64 = 0x7a;
    *(uint8_t*)0x7fff001fed63 = 0xc7;
    *(uint8_t*)0x7fff001fed62 = 0xc8;
    *(uint8_t*)0x7fff001fed61 = 0xba;
    *(uint64_t*)0x7fff001fed60 = v4428;

    // 0x14116cbb1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v4463;

    // 0x14116cc14: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xb4;
    *(uint8_t*)0x7fff001fed7e = 0x73;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0x7a;
    *(uint8_t*)0x7fff001fed7b = 0xc7;
    *(uint8_t*)0x7fff001fed7a = 0xc8;
    *(uint8_t*)0x7fff001fed79 = 0xba;
    *(uint64_t*)0x7fff001fed78 = v4574;

    // 0x14116cd46: cmp r9, rax
    *(bytes<0>*)<sym> = t382;

    // 0x14116cd4c: and edx, edi
    *(bytes<0>*)<sym> = t383;

    // 0x14116ce54: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5237;

    // 0x14116ce6d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5265;

    // 0x14116cea0: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x2c;
    *(uint8_t*)0x7fff001fedbe = 0x80;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0xe3;
    *(uint8_t*)0x7fff001fedbb = 0x59;
    *(uint8_t*)0x7fff001fedba = 0x82;
    *(uint8_t*)0x7fff001fedb9 = 0xfd;
    *(uint64_t*)0x7fff001fedb8 = v5336;

    // 0x14116cfb7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5674;

    // 0x14116cfca: and eax, edi
    *(bytes<0>*)<sym> = t384;

    // 0x14116cfcf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t385;
    *(uint8_t*)0x7fff001fedc6 = t386;
    *(uint8_t*)0x7fff001fedc5 = t387;
    *(uint8_t*)0x7fff001fedc4 = t388;
    *(uint8_t*)0x7fff001fedc3 = t389;
    *(uint8_t*)0x7fff001fedc2 = t390;
    *(uint8_t*)0x7fff001fedc1 = t391;
    *(uint64_t*)0x7fff001fedc0 = v5703;

    // 0x14116d002: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t392;
    *(uint8_t*)0x7fff001fed86 = t393;
    *(uint8_t*)0x7fff001fed85 = t394;
    *(uint8_t*)0x7fff001fed84 = t395;
    *(uint8_t*)0x7fff001fed83 = t396;
    *(uint8_t*)0x7fff001fed82 = t397;
    *(uint8_t*)0x7fff001fed81 = t398;
    *(uint64_t*)0x7fff001fed80 = v5774;

    // 0x14116d0f2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6044;

    // 0x14116d140: cmp r15, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x14116d16a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6162;

    // 0x14116d1df: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t400;
    *(uint8_t*)0x7fff001fee16 = t401;
    *(uint8_t*)0x7fff001fee15 = t402;
    *(uint8_t*)0x7fff001fee14 = t403;
    *(uint8_t*)0x7fff001fee13 = t404;
    *(uint8_t*)0x7fff001fee12 = t405;
    *(uint8_t*)0x7fff001fee11 = t406;
    *(uint64_t*)0x7fff001fee10 = v6316;

    // 0x14116d215: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6398;

    // 0x14116d274: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6219;

    // 0x14116d27f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t407;
    *(uint8_t*)0x7fff001fedd6 = t408;
    *(uint8_t*)0x7fff001fedd5 = t409;
    *(uint8_t*)0x7fff001fedd4 = t410;
    *(uint8_t*)0x7fff001fedd3 = t411;
    *(uint8_t*)0x7fff001fedd2 = t412;
    *(uint8_t*)0x7fff001fedd1 = t413;
    *(uint64_t*)0x7fff001fedd0 = v6581;

    // 0x14116d297: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6621;

    // 0x14116d2a2: and r14d, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x14116d2a8: and r14d, 1
    *(bytes<0>*)<sym> = t415;

    // 0x14116d2f0: or ebx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14116d2f2: cmp rdx, rax
    *(bytes<0>*)<sym> = t417;

    // 0x14116d2f5: adc edi, esi
    *(bytes<0>*)<sym> = t418;

    // 0x14116d2fa: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6719;

    // 0x14116d2fd: sbb edi, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x14116d314: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6799;

    // 0x14116d31f: mov eax, r12d
    *(bytes<0>*)<sym> = t420;

    // 0x14116d325: lea r10d, [r12 + r13]
    *(bytes<0>*)<sym> = t420;

    // 0x14116d336: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t421;
    *(uint8_t*)0x7fff001fedce = t422;
    *(uint8_t*)0x7fff001fedcd = t423;
    *(uint8_t*)0x7fff001fedcc = t424;
    *(uint8_t*)0x7fff001fedcb = t425;
    *(uint8_t*)0x7fff001fedca = t426;
    *(uint8_t*)0x7fff001fedc9 = t427;
    *(uint64_t*)0x7fff001fedc8 = v6851;

    // 0x14116d33e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v6870;

    // 0x14116d347: mov r8d, r12d
    *(bytes<0>*)<sym> = t420;

    // 0x14116d34a: and r8d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x14116d34d: and ecx, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x14116d359: mov r15d, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x14116d35c: and r15d, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x14116d366: lea r11d, [rsi + r9]
    *(bytes<0>*)<sym> = t437;

    // 0x14116d36a: or r9d, esi
    *(bytes<0>*)<sym> = t437;

    // 0x14116d36f: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116d378: cmp r10d, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x14116d385: and ecx, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x14116d38a: sub r11d, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x14116d38d: and ebx, r11d
    *(bytes<0>*)<sym> = t442;

    // 0x14116d3a2: or r11d, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x14116d3a7: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116d3b2: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14116d3c4: cmp ebx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14116d3d1: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v7140;

    // 0x14116d3d8: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v7153;

    // 0x14116d3dc: mov qword ptr [rsi + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t459;
    *(uint8_t*)0x7fff001fee76 = t460;
    *(uint8_t*)0x7fff001fee75 = t461;
    *(uint8_t*)0x7fff001fee74 = t462;
    *(uint8_t*)0x7fff001fee73 = t463;
    *(uint8_t*)0x7fff001fee72 = t464;
    *(uint8_t*)0x7fff001fee71 = t465;
    *(uint64_t*)0x7fff001fee70 = v6677;

    // 0x14116d3e3: add r9d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x14116d3e6: neg r9d
    *(bytes<0>*)<sym> = t467;

    // 0x14116d3eb: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t468;

    // 0x14116d3f5: and ecx, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x14116d3f8: or ecx, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14116d3fa: add ecx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x14116d3fd: add r13d, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x14116d403: sub r13d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x14116d448: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v7346;

    // 0x14116d4b6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t480;
    *(uint8_t*)0x7fff001fedee = t481;
    *(uint8_t*)0x7fff001feded = t482;
    *(uint8_t*)0x7fff001fedec = t483;
    *(uint8_t*)0x7fff001fedeb = t484;
    *(uint8_t*)0x7fff001fedea = t485;
    *(uint8_t*)0x7fff001fede9 = t486;
    *(uint64_t*)0x7fff001fede8 = v7476;

    // 0x14116d591: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t487;
    *(uint8_t*)0x7fff001fee1e = t488;
    *(uint8_t*)0x7fff001fee1d = t489;
    *(uint8_t*)0x7fff001fee1c = t490;
    *(uint8_t*)0x7fff001fee1b = t491;
    *(uint8_t*)0x7fff001fee1a = t492;
    *(uint8_t*)0x7fff001fee19 = t493;
    *(uint64_t*)0x7fff001fee18 = v7706;

    // 0x14116d5bf: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t494;
    *(uint8_t*)0x7fff001fef36 = t495;
    *(uint8_t*)0x7fff001fef35 = t496;
    *(uint8_t*)0x7fff001fef34 = t497;
    *(uint8_t*)0x7fff001fef33 = t498;
    *(uint8_t*)0x7fff001fef32 = t499;
    *(uint8_t*)0x7fff001fef31 = t500;
    *(uint64_t*)0x7fff001fef30 = v7774;

    // 0x14116d5f3: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t501;
    *(uint8_t*)0x7fff001fef46 = t502;
    *(uint8_t*)0x7fff001fef45 = t503;
    *(uint8_t*)0x7fff001fef44 = t504;
    *(uint8_t*)0x7fff001fef43 = t505;
    *(uint8_t*)0x7fff001fef42 = t506;
    *(uint8_t*)0x7fff001fef41 = t507;
    *(uint64_t*)0x7fff001fef40 = v7843;

    // 0x14116d604: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v7872;

    // 0x14116d626: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v7911;

    // 0x140438cb2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x140438cb7;

    // 0x140438cbf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x140438cc3;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
```
