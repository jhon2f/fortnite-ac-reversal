# Devirtualized pseudocode — chain driver_14042c97b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c97b` |
| seed | `0xdc48c8acf6d8e1d7` |
| insns_emulated | `3848` |
| expected_insns | `1184` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1454` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6600 |
| stmts after lifting | 2573 |
| constant-only writes before fold | 1344 |
| constant-only writes after fold  | 1344 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 772 |
| CSE duplicate RHS avoided | 100 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1456
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v2955)
    t3 = concat(extract<63:8>(v2956), 0x1)
    t4 = (v4019 & v4017)
    t5 = (v4107 >> 0x26)
    t6 = (v4074 & v4017)
    t7 = (v3020 >> 0x27)
    t8 = zext<?>(v4152)
    t9 = (v4076 & v4017)
   t10 = (v4176 << 0x27)
   t11 = (v4184 | v4161)
   t12 = zext<?>(v4404)
   t13 = (v4444 >> 0x16)
   t14 = zext<?>(v4471)
   t15 = zext<?>(v4474)
   t16 = zext<?>(v4482)
   t17 = zext<?>(v4490)
   t18 = (v4498 >> 0x17)
   t19 = zext<?>(v4514)
   t20 = zext<?>(v4517)
   t21 = zext<?>(v4597)
   t22 = zext<?>(v4628)
   t23 = (v4620 << 0x17)
   t24 = (v4491 | v4636)
   t25 = (v4387 >> 0x2e)
   t26 = concat(0x0, (((~(v4688) & ~(v4692)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4727)
   t28 = (v4912 >> 0x2d)
   t29 = zext<?>(v5008)
   t30 = zext<?>(v5025)
   t31 = (v5042 & v4643)
   t32 = (v5034 << 0x2e)
   t33 = (v5044 - v5058)
   t34 = (v5060 + v5051)
   t35 = (v5104 - v5058)
   t36 = (v5097 + v5106)
   t37 = (v5114 - v5089)
   t38 = (v5130 + v5122)
   t39 = (v5142 + v5106)
   t40 = (v5149 - v5089)
   t41 = (v5089 + v5058)
   t42 = (v5195 + v5187)
   t43 = (v5610 ^ v5606)
   t44 = (v5612 * v5606)
   t45 = (v5623 >> 0x3c)
   t46 = (v5632 >> 0x20)
   t47 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t48 = (v5641 ^ v5619)
   t49 = (v5657 ^ v5655)
   t50 = (v5659 * v5655)
   t51 = (v5670 >> 0x3c)
   t52 = (v5679 >> 0x20)
   t53 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t54 = (v5648 * v5606)
   t55 = (v5688 ^ v5666)
   t56 = (v5699 * v5655)
   t57 = (v5695 ^ v5706)
   t58 = (v5719 ^ v5717)
   t59 = (v5721 * v5717)
   t60 = (v5732 >> 0x3c)
   t61 = (v5741 >> 0x20)
   t62 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
   t63 = (v5757 ^ v5710)
   t64 = (v5750 ^ v5728)
   t65 = (v5766 * v5717)
   t66 = (v5773 ^ v5706)
   t67 = (v5784 ^ v5777)
   t68 = (v5786 | v5759)
   t69 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
   t70 = (v5844 ^ v5842)
   t71 = (v5848 * v5842)
   t72 = (v5859 >> 0x3c)
   t73 = (v5868 >> 0x20)
   t74 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
   t75 = concat(0x0, (((v5838 == 1) ? 0x1 : 0x0) & 0x1))
   t76 = (v5877 ^ v5855)
   t77 = (v5891 * v5842)
   t78 = (v5898 ^ v5706)
   t79 = concat(0x0, ((v5924 == 1) ? 0x1 : 0x0))
   t80 = (v5932 ^ v5930)
   t81 = (v5934 * v5930)
   t82 = (v5945 >> 0x3c)
   t83 = (v5954 >> 0x20)
   t84 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t85 = zext<?>(v5971)
   t86 = zext<?>(v5974)
   t87 = (v5963 ^ v5941)
   t88 = (v5993 * v5930)
   t89 = (v6000 ^ v5706)
   t90 = (v6004 - v6011)
   t91 = (v6027 + v6019)
   t92 = (v6029 * v5975)
   t93 = (v6037 + v6011)
   t94 = (v6249 - v6041)
   t95 = (v6468 - v6041)
   t96 = (v6490 ^ v6486)
   t97 = (v6492 * v6486)
   t98 = (v6503 >> 0x3c)
   t99 = (v6512 >> 0x20)
  t100 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
  t101 = (v6528 + v6478)
  t102 = (v6521 ^ v6499)
  t103 = (v6538 * v6486)
  t104 = (v6551 ^ v6549)
  t105 = (v6553 * v6549)
  t106 = (v6564 >> 0x3c)
  t107 = (v6573 >> 0x20)
  t108 = (v6575 >> (zext<64>(extract<7:0>(v6566)) & 0x3f))
  t109 = (v6582 ^ v6560)
  t110 = (v6589 * v6549)
  t111 = (v6545 ^ v6596)
  t112 = (v6607 ^ v6600)
  t113 = (v6618 ^ v6616)
  t114 = (v6620 * v6616)
  t115 = (v6631 >> 0x3c)
  t116 = (v6640 >> 0x20)
  t117 = (v6642 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
  t118 = (v6649 ^ v6627)
  t119 = (v6656 * v6616)
  t120 = (v6663 ^ v6596)
  t121 = (v6676 ^ v6674)
  t122 = (v6678 * v6674)
  t123 = (v6689 >> 0x3c)
  t124 = (v6698 >> 0x20)
  t125 = (v6700 >> (zext<64>(extract<7:0>(v6691)) & 0x3f))
  t126 = (v6714 ^ v6667)
  t127 = (v6716 | v6609)
  t128 = (v6707 ^ v6685)
  t129 = (v6730 * v6674)
  t130 = (v6737 ^ v6596)
  t131 = (v6748 ^ v6741)
  t132 = (v6806 - v6798)
  t133 = (v6750 | v6723)
  t134 = concat(0x0, ((v6838 == 1) ? 0x1 : 0x0))
  t135 = (v6488 ^ v6868)
  t136 = (v6870 * v6868)
  t137 = (v6881 >> 0x3c)
  t138 = (v6890 >> 0x20)
  t139 = (v6892 >> (zext<64>(extract<7:0>(v6883)) & 0x3f))
  t140 = (v6899 ^ v6877)
  t141 = (v6906 * v6868)
  t142 = (v6913 ^ v6596)
  t143 = (v6917 - v6041)
  t144 = (v6956 + v6948)
  t145 = (v6798 + v2792)
  t146 = (v6982 + v6974)
  t147 = (v7053 - v7051)
  t148 = (v7063 + v7051)
  t149 = (v7077 - v7067)
  t150 = (v7087 * v7079)
  t151 = (v7037 ^ v7051)
  t152 = (v7067 + v7089)
  t153 = (v7100 - v7139)
  t154 = (v7132 - v7139)
  t155 = (v7067 + v7179)
  t156 = (v7079 - v7179)
  t157 = zext<?>(v7256)
  t158 = zext<?>(v7259)
  t159 = zext<?>(v7267)
  t160 = zext<?>(v7276)
  t161 = zext<?>(v7281)
  t162 = zext<?>(v7289)
  t163 = zext<?>(v7298)
  t164 = zext<?>(v7301)
  t165 = zext<?>(v7310)
  t166 = (v7075 >> 0x18)
  t167 = (v7325 >> 0x17)
  t168 = zext<?>(v7334)
  t169 = concat(0x0, ((v7351 == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, (((~(v7368) & ~(v7372)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7376)
  t172 = zext<?>(v7387)
  t173 = zext<?>(v7392)
  t174 = zext<?>(v7401)
  t175 = (v7402 << 0x18)
  t176 = (v7311 | v7412)
  t177 = zext<?>(v7426)
  t178 = zext<?>(v7434)
  t179 = (v7442 >> 0x30)
  t180 = (v7254 >> 0x2f)
  t181 = zext<?>(v7458)
  t182 = concat(0x0, ((v7475 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, ((v7495 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v7499)
  t185 = zext<?>(v7507)
  t186 = zext<?>(v7515)
  t187 = zext<?>(v7524)
  t188 = concat(0x0, ((v7545 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v7549)
  t190 = concat(0x0, (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7608)
  t192 = zext<?>(v7616)
  t193 = zext<?>(v7624)
  t194 = zext<?>(v7633)
  t195 = zext<?>(v7642)
  t196 = (v7643 << 0x30)
  t197 = (v7419 & v7658)
  t198 = (v7660 | v7651)
  t199 = (v7754 - v7667)
  t200 = (v7764 + v7667)
  t201 = (v8007 - v8000)
  t202 = (v8017 + v8000)
  t203 = (v8055 - v8057)
  t204 = (v8057 + v8042)
  t205 = -(v8067)
  t206 = (v8048 * v8079)
  t207 = (v8059 - v8087)
  t208 = (v8091 - v8075)
  t209 = (v8079 - v8087)
  t210 = (v8087 + v8067)
  t211 = (v8168 - v8161)
  t212 = (v8178 + v8170)
  t213 = (v8190 + v8198)
  t214 = (v8210 - v8212)
  t215 = concat(extract<63:8>(v8305), 0x1)
  t216 = (v8365 + v8212)
  t217 = (v8397 - v8390)
  t218 = (v8407 + v8399)
  t219 = (v8419 + v8427)
  t220 = (v8450 - v8452)
  t221 = (v8462 + v8452)
  t222 = (v8485 - v7667)
  t223 = (v8495 + v7667)
  t224 = (v8536 - v8534)
  t225 = (v8557 * v8538)
  t226 = (v8534 + v8564)
  t227 = (v8520 - v8568)
  t228 = (v8584 + v8576)
  t229 = (v8614 - v8606)
  t230 = (v8624 - v8598)
  t231 = (v8786 * v8555)
  t232 = (v8776 - v8794)
  t233 = (v8806 + v8798)
  t234 = (v8828 + v8820)
  t235 = (v8850 + v8842)
  t236 = (v8872 + v8864)
  t237 = (v8894 + v8794)
  t238 = (v8942 + v8934)
  t239 = (v8944 + v7007)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v2805)
  t325 = extract<55:48>(v2805)
  t326 = extract<47:40>(v2805)
  t327 = extract<39:32>(v2805)
  t328 = extract<31:24>(v2805)
  t329 = extract<23:16>(v2805)
  t330 = extract<15:8>(v2805)
  t331 = extract<63:56>(v2818)
  t332 = extract<55:48>(v2818)
  t333 = extract<47:40>(v2818)
  t334 = extract<39:32>(v2818)
  t335 = extract<31:24>(v2818)
  t336 = extract<23:16>(v2818)
  t337 = extract<15:8>(v2818)
  t338 = extract<31:0>(v2917)
  t339 = extract<63:56>(v3022)
  t340 = extract<55:48>(v3022)
  t341 = extract<47:40>(v3022)
  t342 = extract<39:32>(v3022)
  t343 = extract<31:24>(v3022)
  t344 = extract<23:16>(v3022)
  t345 = extract<15:8>(v3022)
  t346 = extract<63:56>(v3048)
  t347 = extract<55:48>(v3048)
  t348 = extract<47:40>(v3048)
  t349 = extract<39:32>(v3048)
  t350 = extract<31:24>(v3048)
  t351 = extract<23:16>(v3048)
  t352 = extract<15:8>(v3048)
  t353 = extract<63:56>(v3074)
  t354 = extract<55:48>(v3074)
  t355 = extract<47:40>(v3074)
  t356 = extract<39:32>(v3074)
  t357 = extract<31:24>(v3074)
  t358 = extract<23:16>(v3074)
  t359 = extract<15:8>(v3074)
  t360 = extract<63:56>(v3087)
  t361 = extract<55:48>(v3087)
  t362 = extract<47:40>(v3087)
  t363 = extract<39:32>(v3087)
  t364 = extract<31:24>(v3087)
  t365 = extract<23:16>(v3087)
  t366 = extract<15:8>(v3087)
  t367 = extract<63:56>(v3100)
  t368 = extract<55:48>(v3100)
  t369 = extract<47:40>(v3100)
  t370 = extract<39:32>(v3100)
  t371 = extract<31:24>(v3100)
  t372 = extract<23:16>(v3100)
  t373 = extract<15:8>(v3100)
  t374 = extract<63:56>(v3113)
  t375 = extract<55:48>(v3113)
  t376 = extract<47:40>(v3113)
  t377 = extract<39:32>(v3113)
  t378 = extract<31:24>(v3113)
  t379 = extract<23:16>(v3113)
  t380 = extract<15:8>(v3113)
  t381 = extract<63:56>(v3126)
  t382 = extract<55:48>(v3126)
  t383 = extract<47:40>(v3126)
  t384 = extract<39:32>(v3126)
  t385 = extract<31:24>(v3126)
  t386 = extract<23:16>(v3126)
  t387 = extract<15:8>(v3126)
  t388 = extract<63:56>(v3139)
  t389 = extract<55:48>(v3139)
  t390 = extract<47:40>(v3139)
  t391 = extract<39:32>(v3139)
  t392 = extract<31:24>(v3139)
  t393 = extract<23:16>(v3139)
  t394 = extract<15:8>(v3139)
  t395 = extract<63:56>(v3020)
  t396 = extract<55:48>(v3020)
  t397 = extract<47:40>(v3020)
  t398 = extract<39:32>(v3020)
  t399 = extract<31:24>(v3020)
  t400 = extract<23:16>(v3020)
  t401 = extract<15:8>(v3020)
  t402 = extract<63:56>(v3372)
  t403 = extract<55:48>(v3372)
  t404 = extract<47:40>(v3372)
  t405 = extract<39:32>(v3372)
  t406 = extract<31:24>(v3372)
  t407 = extract<23:16>(v3372)
  t408 = extract<15:8>(v3372)
  t409 = (v4130 - v4021)
  t410 = (extract<31:0>(v4137) + zext<?>(v4146))
  t411 = extract<63:56>(v4191)
  t412 = extract<55:48>(v4191)
  t413 = extract<47:40>(v4191)
  t414 = extract<39:32>(v4191)
  t415 = extract<31:24>(v4191)
  t416 = extract<23:16>(v4191)
  t417 = extract<15:8>(v4191)
  t418 = extract<31:0>(v4387)
  t419 = (v4471 & 0x7fffff)
  t420 = (v4404 & 0x7fffff)
  t421 = extract<31:0>(v4500)
  t422 = (extract<31:0>(v4500) & 0x7fffff)
  t423 = extract<63:56>(v4568)
  t424 = extract<55:48>(v4568)
  t425 = extract<47:40>(v4568)
  t426 = extract<39:32>(v4568)
  t427 = extract<31:24>(v4568)
  t428 = extract<23:16>(v4568)
  t429 = extract<15:8>(v4568)
  t430 = (v4514 & 0x7fffff)
  t431 = extract<31:24>(v4597)
  t432 = extract<23:16>(v4597)
  t433 = extract<15:8>(v4597)
  t434 = (0x7fffff & v4514)
  t435 = extract<63:56>(v4643)
  t436 = extract<55:48>(v4643)
  t437 = extract<47:40>(v4643)
  t438 = extract<39:32>(v4643)
  t439 = extract<31:24>(v4643)
  t440 = extract<23:16>(v4643)
  t441 = extract<15:8>(v4643)
  t442 = extract<63:56>(v4661)
  t443 = extract<55:48>(v4661)
  t444 = extract<47:40>(v4661)
  t445 = extract<39:32>(v4661)
  t446 = extract<31:24>(v4661)
  t447 = extract<23:16>(v4661)
  t448 = extract<15:8>(v4661)
  t449 = (v4517 - v4597)
  t450 = extract<31:0>(v4694)
  t451 = extract<31:0>(v4661)
  t452 = (v5008 + v4727)
  t453 = extract<63:56>(v5068)
  t454 = extract<55:48>(v5068)
  t455 = extract<47:40>(v5068)
  t456 = extract<39:32>(v5068)
  t457 = extract<31:24>(v5068)
  t458 = extract<23:16>(v5068)
  t459 = extract<15:8>(v5068)
  t460 = extract<63:56>(v5209)
  t461 = extract<55:48>(v5209)
  t462 = extract<47:40>(v5209)
  t463 = extract<39:32>(v5209)
  t464 = extract<31:24>(v5209)
  t465 = extract<23:16>(v5209)
  t466 = extract<15:8>(v5209)
  t467 = (v5902 - v5909)
  t468 = (((v5838 == 1) ? 0x1 : 0x0) & 0x1)
  t469 = zext<?>(v5970)
  t470 = (extract<31:0>(v5928) & v5971)
  t471 = extract<63:56>(v5975)
  t472 = extract<55:48>(v5975)
  t473 = extract<47:40>(v5975)
  t474 = extract<39:32>(v5975)
  t475 = extract<31:24>(v5974)
  t476 = extract<23:16>(v5974)
  t477 = extract<15:8>(v5974)
  t478 = extract<63:56>(v7007)
  t479 = extract<55:48>(v7007)
  t480 = extract<47:40>(v7007)
  t481 = extract<39:32>(v7007)
  t482 = extract<31:24>(v7007)
  t483 = extract<23:16>(v7007)
  t484 = extract<15:8>(v7007)
  t485 = extract<63:56>(v7093)
  t486 = extract<55:48>(v7093)
  t487 = extract<47:40>(v7093)
  t488 = extract<39:32>(v7093)
  t489 = extract<31:24>(v7093)
  t490 = extract<23:16>(v7093)
  t491 = extract<15:8>(v7093)
  t492 = extract<63:56>(v7235)
  t493 = extract<55:48>(v7235)
  t494 = extract<47:40>(v7235)
  t495 = extract<39:32>(v7235)
  t496 = extract<31:24>(v7235)
  t497 = extract<23:16>(v7235)
  t498 = extract<15:8>(v7235)
  t499 = extract<31:0>(v7254)
  t500 = (v7256 & 0x5daf0a)
  t501 = (v7259 + v7259)
  t502 = extract<31:0>((0xffffffffffddaf0a + v7075))
  t503 = (v7276 & 0xffffff)
  t504 = -(v7267)
  t505 = extract<31:0>((v7075 + v7290))
  t506 = (v7298 + 0xffddaf0a)
  t507 = (v7301 & 0xffffff)
  t508 = (extract<31:0>(v7327) & 0xffd7295f)
  t509 = (v7281 - 0xddaf0a)
  t510 = (v7310 - v7281)
  t511 = (extract<31:0>(v7318) + extract<31:0>(v7357))
  t512 = extract<31:0>((v7377 + v7385))
  t513 = (v7387 - v7334)
  t514 = (v7392 - extract<31:0>(v7374))
  t515 = (v7387 & 0xffffff)
  t516 = (v7401 & 0xffffff)
  t517 = (extract<31:0>(v7451) & 0x1c6b0)
  t518 = (v7426 - 0x6b94af)
  t519 = (v7376 & 0xffffff)
  t520 = (extract<31:0>(v7497) & extract<31:0>(v7357))
  t521 = (v7499 | extract<31:0>(v7481))
  t522 = (v7334 + extract<31:0>(v7374))
  t523 = -(v7515)
  t524 = (v7524 & 0xffffff)
  t525 = (extract<31:0>(v7547) & extract<31:0>(v7374))
  t526 = (v7434 - v7426)
  t527 = extract<63:56>(v7595)
  t528 = extract<55:48>(v7595)
  t529 = extract<47:40>(v7595)
  t530 = extract<39:32>(v7595)
  t531 = extract<31:24>(v7595)
  t532 = extract<23:16>(v7595)
  t533 = extract<15:8>(v7595)
  t534 = (extract<31:0>(v7589) | v7549)
  t535 = (v7608 | v7458)
  t536 = (v7507 + extract<31:0>(v7444))
  t537 = (v7624 - v7616)
  t538 = (v7633 + 0x6358)
  t539 = extract<63:56>(v7768)
  t540 = extract<55:48>(v7768)
  t541 = extract<47:40>(v7768)
  t542 = extract<39:32>(v7768)
  t543 = extract<31:24>(v7768)
  t544 = extract<23:16>(v7768)
  t545 = extract<15:8>(v7768)
  t546 = extract<63:56>(v8021)
  t547 = extract<55:48>(v8021)
  t548 = extract<47:40>(v8021)
  t549 = extract<39:32>(v8021)
  t550 = extract<31:24>(v8021)
  t551 = extract<23:16>(v8021)
  t552 = extract<15:8>(v8021)
  t553 = extract<63:56>(v8255)
  t554 = extract<55:48>(v8255)
  t555 = extract<47:40>(v8255)
  t556 = extract<39:32>(v8255)
  t557 = extract<31:24>(v8255)
  t558 = extract<23:16>(v8255)
  t559 = extract<15:8>(v8255)
  t560 = extract<63:56>(v8268)
  t561 = extract<55:48>(v8268)
  t562 = extract<47:40>(v8268)
  t563 = extract<39:32>(v8268)
  t564 = extract<31:24>(v8268)
  t565 = extract<23:16>(v8268)
  t566 = extract<15:8>(v8268)
  t567 = extract<63:56>(v8281)
  t568 = extract<55:48>(v8281)
  t569 = extract<47:40>(v8281)
  t570 = extract<39:32>(v8281)
  t571 = extract<31:24>(v8281)
  t572 = extract<23:16>(v8281)
  t573 = extract<15:8>(v8281)
  t574 = extract<63:56>(v8305)
  t575 = extract<55:48>(v8305)
  t576 = extract<47:40>(v8305)
  t577 = extract<39:32>(v8305)
  t578 = extract<31:24>(v8305)
  t579 = extract<23:16>(v8305)
  t580 = extract<15:8>(v8305)
  t581 = extract<63:56>(v8151)
  t582 = extract<55:48>(v8151)
  t583 = extract<47:40>(v8151)
  t584 = extract<39:32>(v8151)
  t585 = extract<31:24>(v8151)
  t586 = extract<23:16>(v8151)
  t587 = extract<15:8>(v8151)
  t588 = extract<63:56>(v8202)
  t589 = extract<55:48>(v8202)
  t590 = extract<47:40>(v8202)
  t591 = extract<39:32>(v8202)
  t592 = extract<31:24>(v8202)
  t593 = extract<23:16>(v8202)
  t594 = extract<15:8>(v8202)
  t595 = extract<63:56>(v8369)
  t596 = extract<55:48>(v8369)
  t597 = extract<47:40>(v8369)
  t598 = extract<39:32>(v8369)
  t599 = extract<31:24>(v8369)
  t600 = extract<23:16>(v8369)
  t601 = extract<15:8>(v8369)
  t602 = extract<63:56>(v8431)
  t603 = extract<55:48>(v8431)
  t604 = extract<47:40>(v8431)
  t605 = extract<39:32>(v8431)
  t606 = extract<31:24>(v8431)
  t607 = extract<23:16>(v8431)
  t608 = extract<15:8>(v8431)
  t609 = extract<63:56>(v8466)
  t610 = extract<55:48>(v8466)
  t611 = extract<47:40>(v8466)
  t612 = extract<39:32>(v8466)
  t613 = extract<31:24>(v8466)
  t614 = extract<23:16>(v8466)
  t615 = extract<15:8>(v8466)
  t616 = extract<63:56>(v8499)
  t617 = extract<55:48>(v8499)
  t618 = extract<47:40>(v8499)
  t619 = extract<39:32>(v8499)
  t620 = extract<31:24>(v8499)
  t621 = extract<23:16>(v8499)
  t622 = extract<15:8>(v8499)
  t623 = extract<63:56>(v8662)
  t624 = extract<55:48>(v8662)
  t625 = extract<47:40>(v8662)
  t626 = extract<39:32>(v8662)
  t627 = extract<31:24>(v8662)
  t628 = extract<23:16>(v8662)
  t629 = extract<15:8>(v8662)
  t630 = extract<7:0>(v9020)
  t631 = (0x2 * extract<7:0>(v9020))
  t632 = (0x3 * extract<7:0>(v9020))
  t633 = (0x4 * extract<7:0>(v9020))
  t634 = (0x5 * extract<7:0>(v9020))
  t635 = (0x6 * extract<7:0>(v9020))
  t636 = (0x7 * extract<7:0>(v9020))
  t637 = (0x8 * extract<7:0>(v9020))
  t638 = (0x9 * extract<7:0>(v9020))
  t639 = (0xa * extract<7:0>(v9020))
  t640 = (0xb * extract<7:0>(v9020))
  t641 = (0xc * extract<7:0>(v9020))
  t642 = (0xd * extract<7:0>(v9020))
  t643 = (0xe * extract<7:0>(v9020))
  t644 = (0xf * extract<7:0>(v9020))
  t645 = (0x10 * extract<7:0>(v9020))
  t646 = (0x11 * extract<7:0>(v9020))
  t647 = (0x12 * extract<7:0>(v9020))
  t648 = (0x13 * extract<7:0>(v9020))
  t649 = (0x14 * extract<7:0>(v9020))
  t650 = (0x15 * extract<7:0>(v9020))
  t651 = (0x16 * extract<7:0>(v9020))
  t652 = (0x17 * extract<7:0>(v9020))
  t653 = (0x18 * extract<7:0>(v9020))
  t654 = (0x19 * extract<7:0>(v9020))
  t655 = (0x1a * extract<7:0>(v9020))
  t656 = (0x1b * extract<7:0>(v9020))
  t657 = (0x1c * extract<7:0>(v9020))
  t658 = (0x1d * extract<7:0>(v9020))
  t659 = (0x1e * extract<7:0>(v9020))
  t660 = (0x1f * extract<7:0>(v9020))
  t661 = (0x20 * extract<7:0>(v9020))
  t662 = (0x21 * extract<7:0>(v9020))
  t663 = (0x22 * extract<7:0>(v9020))
  t664 = (0x23 * extract<7:0>(v9020))
  t665 = (0x24 * extract<7:0>(v9020))
  t666 = (0x25 * extract<7:0>(v9020))
  t667 = (0x26 * extract<7:0>(v9020))
  t668 = (0x27 * extract<7:0>(v9020))
  t669 = (0x28 * extract<7:0>(v9020))
  t670 = (0x29 * extract<7:0>(v9020))
  t671 = (0x2a * extract<7:0>(v9020))
  t672 = (0x2b * extract<7:0>(v9020))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e88208: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141766da6: mov rbp, rsp
    rbp = v2770;

    // 0x141766db0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141766dbb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141766dc7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141766dd0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141766e1f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141766e34: setb bl
    rbx = t1;

    // 0x141766e41: mov rdx, rsi
    rdx = v2931;

    // 0x141766e44: mov r15, rsi
    r15 = v2931;

    // 0x141766e57: mov edx, ebx
    rdx = t2;

    // 0x141766e59: or dl, al
    rdx = t3;

    // 0x141766e5e: imul rsi, rdx
    rsi = v2947;

    // 0x141766e84: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141766e89: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141766e95: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141766ea4: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141766eb3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141766ebf: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141766ece: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141766edd: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141766eec: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141766efb: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141766f0a: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141766f33: mov r12, r10
    r12 = v2905;

    // 0x141766f36: mov rcx, r10
    rcx = v2905;

    // 0x141766fe4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3022;

    // 0x141767053: mov r10, rcx
    r10 = v3488;

    // 0x141767073: mov rsi, rdx
    rsi = v3517;

    // 0x1417670a8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3035;

    // 0x1417670c2: mov r9, rdi
    r9 = v3597;

    // 0x141767126: mov rdi, rax
    rdi = v2873;

    // 0x141767164: mov rsi, rax
    rsi = v3797;

    // 0x141767188: imul rax, rsi
    rax = v3831;

    // 0x1417671c8: sub rcx, rdx
    rcx = v3902;

    // 0x1417671db: add rax, rdx
    rax = v3928;

    // 0x1417671e2: add rax, rsi
    rax = v3936;

    // 0x1417671ec: mov r11, qword ptr [rbp - 0x58]
    r11 = v3061;

    // 0x1417671f0: mov rcx, r11
    rcx = v3967;

    // 0x141767201: mov rax, rcx
    rax = v3971;

    // 0x141767207: mov rsi, rax
    rsi = v3982;

    // 0x141767236: mov r9, r13
    r9 = v3020;

    // 0x141767239: and r9, rcx
    r9 = t4;

    // 0x14176723c: add rax, rsi
    rax = v3987;

    // 0x141767241: mov r8, rax
    r8 = v4028;

    // 0x141767247: add r8, r8
    r8 = v4046;

    // 0x14176724a: lea rsi, [rax + r13]
    rsi = v3020;

    // 0x141767255: mov rdi, rsi
    rdi = v4061;

    // 0x141767258: sub rsi, r8
    rsi = v4061;

    // 0x14176725b: mov r8, rax
    r8 = v4028;

    // 0x141767268: mov r8, r13
    r8 = v3020;

    // 0x14176726b: shr r8, 0x26
    r8 = t5;

    // 0x141767276: and rdi, rcx
    rdi = t6;

    // 0x141767279: shr r13, 0x27
    r13 = t7;

    // 0x141767280: adc edx, r13d
    rdx = t8;

    // 0x141767283: and rsi, rcx
    rsi = t9;

    // 0x141767289: sbb edx, eax
    rdx = t8;

    // 0x14176728b: shl rdx, 0x27
    rdx = t10;

    // 0x14176728f: or rdx, rsi
    rdx = t11;

    // 0x14176729e: mov r12, r11
    r12 = v3967;

    // 0x1417672a1: mov rsi, r11
    rsi = v3967;

    // 0x1417672a7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2982;

    // 0x1417672ab: mov rcx, rdx
    rcx = v4222;

    // 0x1417672c6: mov rdi, rdx
    rdi = v4265;

    // 0x1417672d0: mov rbx, rsi
    rbx = v4215;

    // 0x1417672d7: mov rax, rsi
    rax = v4215;

    // 0x1417672e5: mov rdx, rax
    rdx = v4311;

    // 0x1417672ef: mov rax, r12
    rax = v4240;

    // 0x141767305: mov rcx, rbx
    rcx = v4352;

    // 0x141767308: mov r12, rbx
    r12 = v4352;

    // 0x14176730f: add rcx, rdx
    rcx = v4315;

    // 0x141767312: mov rdi, rcx
    rdi = v4367;

    // 0x141767315: add rcx, rax
    rcx = v4345;

    // 0x14176731a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3074;

    // 0x141767326: lea r8d, [rcx + r11]
    r8 = t12;

    // 0x14176732a: mov r15d, r8d
    r15 = t12;

    // 0x14176732d: sub r8d, eax
    r8 = t12;

    // 0x141767347: mov rdx, r11
    rdx = v4387;

    // 0x14176734a: shr rdx, 0x16
    rdx = t13;

    // 0x14176734e: mov rdi, rcx
    rdi = v4377;

    // 0x14176735d: mov r14d, r11d
    r14 = t14;

    // 0x141767360: and r14d, r13d
    r14 = t15;

    // 0x141767363: and r15d, r13d
    r15 = t16;

    // 0x141767366: and r8d, r13d
    r8 = t17;

    // 0x141767369: mov rsi, r11
    rsi = v4387;

    // 0x14176736c: shr rsi, 0x17
    rsi = t18;

    // 0x141767374: lea eax, [rdi + rsi]
    rax = t19;

    // 0x141767377: and esi, r13d
    rsi = t20;

    // 0x141767393: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3113;

    // 0x14176739e: mov r14, qword ptr [rbp - 0x18]
    r14 = v3661;

    // 0x1417673a6: mov r15, r9
    r15 = v4570;

    // 0x1417673a9: add eax, edx
    rax = t19;

    // 0x1417673ab: mov r14d, eax
    r14 = t19;

    // 0x1417673ae: and r14d, r13d
    r14 = t21;

    // 0x1417673b5: sub eax, ecx
    rax = t19;

    // 0x1417673b7: sub eax, ebx
    rax = t19;

    // 0x1417673b9: and r13d, eax
    r13 = t22;

    // 0x1417673bc: shl rax, 0x17
    rax = t23;

    // 0x1417673c0: or r8, rax
    r8 = t24;

    // 0x1417673c7: shr r11, 0x2e
    r11 = t25;

    // 0x1417673d7: seta al
    rax = t26;

    // 0x1417673e9: or ebx, eax
    rbx = t27;

    // 0x1417673eb: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4240;

    // 0x1417673fa: mov rax, qword ptr [rbp - 0x58]
    rax = v3061;

    // 0x141767409: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2982;

    // 0x141767415: mov r9, r10
    r9 = v4437;

    // 0x141767424: mov r11, qword ptr [rbp - 0x120]
    r11 = v4330;

    // 0x141767431: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4419;

    // 0x141767442: mov r12, r15
    r12 = v4585;

    // 0x141767445: mov r15, qword ptr [rbp - 0x10]
    r15 = v3549;

    // 0x141767449: mov r14, qword ptr [rbp - 0x50]
    r14 = v3684;

    // 0x141767456: mov r8, qword ptr [rbp - 0x28]
    r8 = v4776;

    // 0x141767472: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3074;

    // 0x141767479: shr rdx, 0x2d
    rdx = t28;

    // 0x1417674a6: add r9d, dword ptr [rbp - 0x88]
    r9 = t29;

    // 0x1417674ad: add r9d, eax
    r9 = t29;

    // 0x1417674b0: add r9d, ebx
    r9 = t30;

    // 0x1417674b3: sub r9d, edi
    r9 = t30;

    // 0x1417674c0: and rax, qword ptr [rbp - 0x18]
    rax = t31;

    // 0x1417674c4: shl r9, 0x2e
    r9 = t32;

    // 0x1417674c8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4191;

    // 0x1417674cf: sub rax, rdi
    rax = t33;

    // 0x1417674d2: add rax, r9
    rax = t34;

    // 0x1417674d9: mov r14, qword ptr [rbp - 0x38]
    r14 = v3797;

    // 0x1417674dd: imul rax, r14
    rax = v5068;

    // 0x1417674eb: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2831;

    // 0x1417674f5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3035;

    // 0x1417674fc: sub rdx, rdi
    rdx = t35;

    // 0x1417674ff: add rcx, rdx
    rcx = t36;

    // 0x141767502: sub rcx, rax
    rcx = t37;

    // 0x14176750f: add rsi, rcx
    rsi = t38;

    // 0x14176751f: add rcx, rdx
    rcx = t39;

    // 0x141767522: sub rcx, rax
    rcx = t40;

    // 0x141767525: add rax, rdi
    rax = t41;

    // 0x141767528: mov r11, qword ptr [rbp - 0x20]
    r11 = v2892;

    // 0x141767530: add rax, rsi
    rax = v5165;

    // 0x141767533: sub rcx, rsi
    rcx = v5157;

    // 0x141767540: add rdx, rcx
    rdx = t42;

    // 0x141767548: add rdx, rax
    rdx = v5179;

    // 0x14176755c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2982;

    // 0x141767560: mov rdx, r8
    rdx = v5230;

    // 0x14176756a: mov rcx, rdx
    rcx = v5241;

    // 0x141767571: mov rsi, rdx
    rsi = v5241;

    // 0x14176757e: mov r9, rsi
    r9 = v5270;

    // 0x14176758b: mov rdi, r8
    rdi = v5230;

    // 0x141767595: mov rcx, rdi
    rcx = v5290;

    // 0x14176759c: mov rdx, rdi
    rdx = v5290;

    // 0x1417675bb: mov rsi, r8
    rsi = v5230;

    // 0x1417675be: mov r10, r8
    r10 = v5230;

    // 0x1417675c8: mov rcx, rsi
    rcx = v5347;

    // 0x1417675cf: mov r8, rsi
    r8 = v5347;

    // 0x1417675fa: mov rsi, r10
    rsi = v5338;

    // 0x141767604: mov rcx, rsi
    rcx = v5414;

    // 0x14176760b: mov r8, rsi
    r8 = v5414;

    // 0x141767656: mov r8, r10
    r8 = v5338;

    // 0x141767660: mov rcx, r8
    rcx = v5525;

    // 0x141767667: mov r9, r8
    r9 = v5525;

    // 0x141767692: mov rbx, rcx
    rbx = v5586;

    // 0x1417676a6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3126;

    // 0x1417676ad: mov rdx, r10
    rdx = v5608;

    // 0x1417676b0: xor rdx, rdi
    rdx = t43;

    // 0x1417676b3: imul rdx, rdi
    rdx = t44;

    // 0x1417676b7: mov rcx, rdx
    rcx = v5619;

    // 0x1417676ba: shr rcx, 0x3c
    rcx = t45;

    // 0x1417676be: mov rsi, rdx
    rsi = v5619;

    // 0x1417676c1: shr rsi, 0x20
    rsi = t46;

    // 0x1417676c5: shr rsi, cl
    rsi = t47;

    // 0x1417676c8: xor rsi, rdx
    rsi = t48;

    // 0x1417676d5: mov r9, r10
    r9 = v5608;

    // 0x1417676d8: xor r9, r8
    r9 = t49;

    // 0x1417676db: imul r9, r8
    r9 = t50;

    // 0x1417676df: mov rcx, r9
    rcx = v5666;

    // 0x1417676e2: shr rcx, 0x3c
    rcx = t51;

    // 0x1417676e6: mov rdx, r9
    rdx = v5666;

    // 0x1417676e9: shr rdx, 0x20
    rdx = t52;

    // 0x1417676ed: shr rdx, cl
    rdx = t53;

    // 0x1417676f0: imul rsi, rdi
    rsi = t54;

    // 0x1417676f4: xor rdx, r9
    rdx = t55;

    // 0x1417676f7: imul rdx, r8
    rdx = t56;

    // 0x1417676fb: xor rsi, rdx
    rsi = t57;

    // 0x141767708: mov r8, r10
    r8 = v5608;

    // 0x14176770b: xor r8, rdi
    r8 = t58;

    // 0x14176770e: imul r8, rdi
    r8 = t59;

    // 0x141767712: mov rcx, r8
    rcx = v5728;

    // 0x141767715: shr rcx, 0x3c
    rcx = t60;

    // 0x141767719: mov r9, r8
    r9 = v5728;

    // 0x14176771c: shr r9, 0x20
    r9 = t61;

    // 0x141767720: shr r9, cl
    r9 = t62;

    // 0x14176772d: xor rcx, rsi
    rcx = t63;

    // 0x141767730: xor r9, r8
    r9 = t64;

    // 0x141767733: imul r9, rdi
    r9 = t65;

    // 0x141767737: xor r9, rdx
    r9 = t66;

    // 0x141767744: xor rdi, r9
    rdi = t67;

    // 0x14176775b: sub rsi, rax
    rsi = v5806;

    // 0x141767766: imul rsi, r8
    rsi = v5808;

    // 0x14176776a: or rdi, rcx
    rdi = t68;

    // 0x14176776d: sete bl
    rbx = t69;

    // 0x14176777a: mov r8, r10
    r8 = v5608;

    // 0x14176777d: mov r13, r10
    r13 = v5608;

    // 0x141767780: xor r8, rdi
    r8 = t70;

    // 0x141767783: imul r8, rdi
    r8 = t71;

    // 0x141767787: mov rcx, r8
    rcx = v5855;

    // 0x14176778a: shr rcx, 0x3c
    rcx = t72;

    // 0x14176778e: mov r9, r8
    r9 = v5855;

    // 0x141767791: shr r9, 0x20
    r9 = t73;

    // 0x141767795: shr r9, cl
    r9 = t74;

    // 0x141767798: and bl, r14b
    rbx = t75;

    // 0x14176779b: xor r9, r8
    r9 = t76;

    // 0x14176779e: imul r9, rdi
    r9 = t77;

    // 0x1417677a2: xor r9, rdx
    r9 = t78;

    // 0x1417677b4: sete dil
    rdi = t79;

    // 0x1417677b8: mov r10, rdi
    r10 = v5926;

    // 0x1417677c5: mov r8, r13
    r8 = v5846;

    // 0x1417677c8: xor r8, rdi
    r8 = t80;

    // 0x1417677cb: imul r8, rdi
    r8 = t81;

    // 0x1417677cf: mov rcx, r8
    rcx = v5941;

    // 0x1417677d2: shr rcx, 0x3c
    rcx = t82;

    // 0x1417677d6: mov r9, r8
    r9 = v5941;

    // 0x1417677d9: shr r9, 0x20
    r9 = t83;

    // 0x1417677dd: shr r9, cl
    r9 = t84;

    // 0x1417677e0: movzx ecx, bl
    rcx = t85;

    // 0x1417677e3: and r10d, ecx
    r10 = t86;

    // 0x1417677ea: xor r9, r8
    r9 = t87;

    // 0x1417677ed: imul r9, rdi
    r9 = t88;

    // 0x1417677f1: xor r9, rdx
    r9 = t89;

    // 0x1417677f4: add rsi, rax
    rsi = v5829;

    // 0x1417677f7: sub r9, rsi
    r9 = t90;

    // 0x141767804: add r15, r9
    r15 = t91;

    // 0x141767807: imul r15, r10
    r15 = t92;

    // 0x14176780b: add r15, rsi
    r15 = t93;

    // 0x141767818: mov r10, qword ptr [rbp - 0x58]
    r10 = v3061;

    // 0x14176781c: mov rsi, r10
    rsi = v6051;

    // 0x14176781f: xor rsi, rdi
    rsi = v6049;

    // 0x141767826: mov rcx, rsi
    rcx = v6062;

    // 0x14176782d: mov rdx, rsi
    rdx = v6062;

    // 0x141767834: shr rdx, cl
    rdx = v6077;

    // 0x141767844: mov r9, r10
    r9 = v6051;

    // 0x141767847: mov r14, r10
    r14 = v6051;

    // 0x14176784a: xor r9, r8
    r9 = v6098;

    // 0x141767851: mov rcx, r9
    rcx = v6111;

    // 0x141767858: mov rsi, r9
    rsi = v6111;

    // 0x14176787a: mov r8, r10
    r8 = v6051;

    // 0x14176787d: xor r8, rdi
    r8 = v6162;

    // 0x141767884: mov rcx, r8
    rcx = v6173;

    // 0x14176788b: mov r9, r8
    r9 = v6173;

    // 0x1417678bc: mov rdi, r11
    rdi = v5173;

    // 0x1417678cc: sub rdx, r15
    rdx = t94;

    // 0x1417678f5: mov r8, r14
    r8 = v6102;

    // 0x1417678f8: xor r8, rdi
    r8 = v6303;

    // 0x1417678ff: mov rcx, r8
    rcx = v6314;

    // 0x141767906: mov r9, r8
    r9 = v6314;

    // 0x14176793f: mov r8, r14
    r8 = v6102;

    // 0x141767942: xor r8, rdi
    r8 = v6390;

    // 0x141767949: mov rcx, r8
    rcx = v6401;

    // 0x141767950: mov r10, r8
    r10 = v6401;

    // 0x141767971: mov rdi, r10
    rdi = v6450;

    // 0x141767974: sub rdi, r15
    rdi = t95;

    // 0x141767977: sub rdi, rdx
    rdi = v6470;

    // 0x141767984: mov rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x141767988: mov r10, rax
    r10 = v6488;

    // 0x14176798b: xor r10, r8
    r10 = t96;

    // 0x14176798e: imul r10, r8
    r10 = t97;

    // 0x141767992: mov rcx, r10
    rcx = v6499;

    // 0x141767995: shr rcx, 0x3c
    rcx = t98;

    // 0x141767999: mov r9, r10
    r9 = v6499;

    // 0x14176799c: shr r9, 0x20
    r9 = t99;

    // 0x1417679a0: shr r9, cl
    r9 = t100;

    // 0x1417679ad: add rsi, rdi
    rsi = t101;

    // 0x1417679b0: xor r9, r10
    r9 = t102;

    // 0x1417679b3: imul r9, r8
    r9 = t103;

    // 0x1417679c1: mov r10, rax
    r10 = v6488;

    // 0x1417679c4: xor r10, r8
    r10 = t104;

    // 0x1417679c7: imul r10, r8
    r10 = t105;

    // 0x1417679cb: mov rcx, r10
    rcx = v6560;

    // 0x1417679ce: shr rcx, 0x3c
    rcx = t106;

    // 0x1417679d2: mov rdi, r10
    rdi = v6560;

    // 0x1417679d5: shr rdi, 0x20
    rdi = t107;

    // 0x1417679d9: shr rdi, cl
    rdi = t108;

    // 0x1417679dc: xor rdi, r10
    rdi = t109;

    // 0x1417679df: imul rdi, r8
    rdi = t110;

    // 0x1417679e3: xor r9, rdi
    r9 = t111;

    // 0x1417679f0: xor r8, r9
    r8 = t112;

    // 0x1417679fd: mov r11, rax
    r11 = v6488;

    // 0x141767a00: xor r11, r10
    r11 = t113;

    // 0x141767a03: imul r11, r10
    r11 = t114;

    // 0x141767a07: mov rcx, r11
    rcx = v6627;

    // 0x141767a0a: shr rcx, 0x3c
    rcx = t115;

    // 0x141767a0e: mov r9, r11
    r9 = v6627;

    // 0x141767a11: shr r9, 0x20
    r9 = t116;

    // 0x141767a15: shr r9, cl
    r9 = t117;

    // 0x141767a18: xor r9, r11
    r9 = t118;

    // 0x141767a1b: imul r9, r10
    r9 = t119;

    // 0x141767a1f: xor r9, rdi
    r9 = t120;

    // 0x141767a2c: mov r11, rax
    r11 = v6488;

    // 0x141767a2f: xor r11, r10
    r11 = t121;

    // 0x141767a32: imul r11, r10
    r11 = t122;

    // 0x141767a36: mov rcx, r11
    rcx = v6685;

    // 0x141767a39: shr rcx, 0x3c
    rcx = t123;

    // 0x141767a3d: mov rbx, r11
    rbx = v6685;

    // 0x141767a40: shr rbx, 0x20
    rbx = t124;

    // 0x141767a44: shr rbx, cl
    rbx = t125;

    // 0x141767a51: xor rcx, r9
    rcx = t126;

    // 0x141767a54: or rcx, r8
    rcx = t127;

    // 0x141767a57: xor rbx, r11
    rbx = t128;

    // 0x141767a5a: imul rbx, r10
    rbx = t129;

    // 0x141767a5e: xor rbx, rdi
    rbx = t130;

    // 0x141767a6b: xor r8, rbx
    r8 = t131;

    // 0x141767a82: mov r10, qword ptr [rbp - 0x30]
    r10 = v2873;

    // 0x141767a8d: add r9, r15
    r9 = v6041;

    // 0x141767a9a: sub r11, r9
    r11 = t132;

    // 0x141767aa8: or r8, rcx
    r8 = t133;

    // 0x141767aab: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3517;

    // 0x141767ab6: mov r8, qword ptr [rbp - 0x40]
    r8 = v3699;

    // 0x141767ac4: sete r14b
    r14 = t134;

    // 0x141767ad5: xor rax, r8
    rax = t135;

    // 0x141767ad8: imul rax, r8
    rax = t136;

    // 0x141767adc: mov rcx, rax
    rcx = v6877;

    // 0x141767adf: shr rcx, 0x3c
    rcx = t137;

    // 0x141767ae3: mov rbx, rax
    rbx = v6877;

    // 0x141767ae6: shr rbx, 0x20
    rbx = t138;

    // 0x141767aea: shr rbx, cl
    rbx = t139;

    // 0x141767aed: xor rbx, rax
    rbx = t140;

    // 0x141767af0: imul rbx, r8
    rbx = t141;

    // 0x141767af4: xor rbx, rdi
    rbx = t142;

    // 0x141767af7: sub rbx, r15
    rbx = t143;

    // 0x141767afa: sub rbx, rdx
    rbx = v6924;

    // 0x141767afd: sub rbx, rsi
    rbx = v6932;

    // 0x141767b00: sub rbx, r11
    rbx = v6940;

    // 0x141767b0d: add rax, rbx
    rax = t144;

    // 0x141767b10: add r9, qword ptr [rbp - 0x118]
    r9 = t145;

    // 0x141767b17: add r9, r11
    r9 = v6966;

    // 0x141767b24: add rcx, r9
    rcx = t146;

    // 0x141767b2f: add rcx, rax
    rcx = v6984;

    // 0x141767b50: mov rax, qword ptr [rbp - 0x48]
    rax = v3714;

    // 0x141767b58: mov r9, qword ptr [rax + rcx]
    r9 = v6840;

    // 0x141767b5c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3113;

    // 0x141767b63: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3020;

    // 0x141767b6a: sub r8, rcx
    r8 = t147;

    // 0x141767b6d: imul r8, qword ptr [rbp - 0x10]
    r8 = v7055;

    // 0x141767b72: add r8, rcx
    r8 = t148;

    // 0x141767b75: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x141767b7c: mov r10, rdi
    r10 = v7075;

    // 0x141767b7f: sub r10, r8
    r10 = t149;

    // 0x141767b82: mov rax, qword ptr [rbp - 0x38]
    rax = v5975;

    // 0x141767b86: imul rax, r10
    rax = t150;

    // 0x141767b8a: xor rdx, rcx
    rdx = t151;

    // 0x141767b8d: mov rsi, rdx
    rsi = v7093;

    // 0x141767ba0: mov rdx, r9
    rdx = v7049;

    // 0x141767ba6: lea rcx, [r8 + rax]
    rcx = t152;

    // 0x141767baa: sub rsi, rcx
    rsi = t153;

    // 0x141767bad: sub rdx, rcx
    rdx = t154;

    // 0x141767bb0: or r13, qword ptr [rbp - 0x50]
    r13 = v6259;

    // 0x141767bbc: add rax, rsi
    rax = v7089;

    // 0x141767bbf: sub rdx, rsi
    rdx = v7149;

    // 0x141767bc2: add r8, rax
    r8 = t155;

    // 0x141767bc5: sub r10, rax
    r10 = t156;

    // 0x141767bcd: add r8, rdx
    r8 = v7195;

    // 0x141767bd0: sub r10, rdx
    r10 = v7203;

    // 0x141767bd7: add r10, r8
    r10 = v7215;

    // 0x141767bde: mov rsi, rdi
    rsi = v7075;

    // 0x141767be1: mov eax, esi
    rax = t157;

    // 0x141767be3: and eax, 0x5daf0a
    rax = t158;

    // 0x141767be8: add eax, eax
    rax = t159;

    // 0x141767bea: lea edx, [rdi - 0x2250f6]
    rdx = t160;

    // 0x141767bf6: and edx, r14d
    rdx = t161;

    // 0x141767bf9: neg eax
    rax = t162;

    // 0x141767bfb: lea r11d, [rdi + rax]
    r11 = t163;

    // 0x141767bff: add r11d, 0xffddaf0a
    r11 = t164;

    // 0x141767c06: and r11d, r14d
    r11 = t165;

    // 0x141767c09: shr rdi, 0x18
    rdi = t166;

    // 0x141767c0d: mov rcx, rsi
    rcx = v7254;

    // 0x141767c10: shr rcx, 0x17
    rcx = t167;

    // 0x141767c14: and ecx, 0xffd7295f
    rcx = t168;

    // 0x141767c23: setb r15b
    r15 = t169;

    // 0x141767c2c: seta bl
    rbx = t170;

    // 0x141767c2f: add edi, r15d
    rdi = t171;

    // 0x141767c37: lea edx, [rdi + rax]
    rdx = t172;

    // 0x141767c3a: mov r12d, edx
    r12 = t172;

    // 0x141767c3d: sub edx, ecx
    rdx = t173;

    // 0x141767c3f: sub edx, ebx
    rdx = t174;

    // 0x141767c41: mov r8d, edx
    r8 = t174;

    // 0x141767c44: shl rdx, 0x18
    rdx = t175;

    // 0x141767c48: or r11, rdx
    r11 = t176;

    // 0x141767c4b: and r12d, r14d
    r12 = t177;

    // 0x141767c4e: and r8d, r14d
    r8 = t178;

    // 0x141767c51: mov r13, rsi
    r13 = v7254;

    // 0x141767c54: shr r13, 0x30
    r13 = t179;

    // 0x141767c58: shr rsi, 0x2f
    rsi = t180;

    // 0x141767c5c: and esi, 0x1c6b0
    rsi = t181;

    // 0x141767c67: setb dl
    rdx = t182;

    // 0x141767c72: sete al
    rax = t183;

    // 0x141767c75: and eax, r15d
    rax = t184;

    // 0x141767c78: or eax, edx
    rax = t185;

    // 0x141767c7a: add ecx, ebx
    rcx = t186;

    // 0x141767c7c: neg ecx
    rcx = t187;

    // 0x141767c86: sete dl
    rdx = t188;

    // 0x141767c89: and edx, ebx
    rdx = t189;

    // 0x141767c90: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3729;

    // 0x141767c9b: mov rdi, qword ptr [rdi + r8]
    rdi = v6840;

    // 0x141767ca6: seta cl
    rcx = t190;

    // 0x141767cb3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3948;

    // 0x141767cba: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5209;

    // 0x141767cc5: or ecx, edx
    rcx = t191;

    // 0x141767cc7: or ecx, esi
    rcx = t192;

    // 0x141767cc9: add eax, r13d
    rax = t193;

    // 0x141767ccc: sub eax, ecx
    rax = t194;

    // 0x141767cce: add eax, 0x6358
    rax = t195;

    // 0x141767cd3: shl rax, 0x30
    rax = t196;

    // 0x141767ce1: and r11, r15
    r11 = t197;

    // 0x141767ce4: or r11, rax
    r11 = t198;

    // 0x141767cf1: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2831;

    // 0x141767cfb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2982;

    // 0x141767d28: mov rax, qword ptr [rbp - 0x40]
    rax = v6861;

    // 0x141767d2c: or rdi, rax
    rdi = v7726;

    // 0x141767d2f: imul rdx, rdi
    rdx = v7697;

    // 0x141767d36: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x141767d3a: sub rdx, r11
    rdx = t199;

    // 0x141767d3d: imul rdx, rdi
    rdx = v7756;

    // 0x141767d41: add rdx, r11
    rdx = t200;

    // 0x141767d4e: mov rsi, r9
    rsi = v7049;

    // 0x141767dc4: or r9, r8
    r9 = v7986;

    // 0x141767dc7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3048;

    // 0x141767dce: sub rdx, r9
    rdx = t201;

    // 0x141767dd1: imul rdx, rdi
    rdx = v8009;

    // 0x141767dd5: add rdx, r9
    rdx = t202;

    // 0x141767ddf: mov r8, qword ptr [rbp - 0x28]
    r8 = v5068;

    // 0x141767de3: imul r8, qword ptr [rbp - 0x10]
    r8 = v8040;

    // 0x141767de8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7157;

    // 0x141767dec: or rdx, qword ptr [rbp - 0x38]
    rdx = v5975;

    // 0x141767df0: mov r9, qword ptr [rbp - 0x108]
    r9 = v3517;

    // 0x141767df7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4191;

    // 0x141767dfe: sub r9, rsi
    r9 = t203;

    // 0x141767e01: add rsi, r8
    rsi = t204;

    // 0x141767e04: mov rbx, r8
    rbx = v8042;

    // 0x141767e07: mov r8, qword ptr [rbp - 0x58]
    r8 = v3061;

    // 0x141767e0b: sub r8, rsi
    r8 = t205;

    // 0x141767e0e: imul rdx, r8
    rdx = t206;

    // 0x141767e12: sub r9, rdx
    r9 = t207;

    // 0x141767e15: sub r9, rbx
    r9 = t208;

    // 0x141767e18: sub r8, rdx
    r8 = t209;

    // 0x141767e1b: add rdx, rsi
    rdx = t210;

    // 0x141767e1e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6816;

    // 0x141767e26: sub r8, r9
    r8 = v8107;

    // 0x141767e29: add rdx, r9
    rdx = v8115;

    // 0x141767e2c: mov r14, rax
    r14 = v7733;

    // 0x141767e33: add rdx, r8
    rdx = v8137;

    // 0x141767e43: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3074;

    // 0x141767e4a: sub r9, rsi
    r9 = t211;

    // 0x141767e57: add r8, r9
    r8 = t212;

    // 0x141767e67: imul r8, rdi
    r8 = v8180;

    // 0x141767e6b: add r9, r8
    r9 = t213;

    // 0x141767e6e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3087;

    // 0x141767e75: mov rax, qword ptr [rbp - 0xb0]
    rax = v7093;

    // 0x141767e7c: sub rsi, rax
    rsi = t214;

    // 0x141767e7f: mov r8, r14
    r8 = v8145;

    // 0x141767e82: or r8, rbx
    r8 = v8123;

    // 0x141767e93: mov r15, qword ptr [rbp - 0x88]
    r15 = v6370;

    // 0x141767ea1: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x141767ea8: mov r14, qword ptr [rbp - 0x30]
    r14 = v7007;

    // 0x141767eaf: mov r14, qword ptr [rbp - 0x78]
    r14 = v7235;

    // 0x141767eb7: mov r14, qword ptr [rbp - 0x68]
    r14 = v7768;

    // 0x141767ec3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8021;

    // 0x141767edf: setne cl
    rcx = t215;

    // 0x141767ee2: or cl, r12b
    rcx = t215;

    // 0x141767ee5: and cl, bl
    rcx = t215;

    // 0x141767eea: or rcx, r8
    rcx = v8356;

    // 0x141767eed: imul rcx, rsi
    rcx = v8214;

    // 0x141767ef1: add rcx, rax
    rcx = t216;

    // 0x141767f08: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3100;

    // 0x141767f0f: sub rsi, rcx
    rsi = t217;

    // 0x141767f1c: add rdx, rsi
    rdx = t218;

    // 0x141767f2c: imul rdx, rdi
    rdx = v8409;

    // 0x141767f30: add rsi, rdx
    rsi = t219;

    // 0x141767f3a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3113;

    // 0x141767f41: mov rax, qword ptr [rbp - 0x100]
    rax = v2805;

    // 0x141767f48: sub rcx, rax
    rcx = t220;

    // 0x141767f4b: imul rcx, rdi
    rcx = v8454;

    // 0x141767f4f: add rcx, rax
    rcx = t221;

    // 0x141767f59: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3126;

    // 0x141767f60: sub rcx, r11
    rcx = t222;

    // 0x141767f63: imul rcx, rdi
    rcx = v8487;

    // 0x141767f67: add rcx, r11
    rcx = t223;

    // 0x141767f82: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3087;

    // 0x141767f89: mov r8, qword ptr [rbp - 0x140]
    r8 = v3139;

    // 0x141767f90: sub r8, rsi
    r8 = t224;

    // 0x141767f9a: mov r9, qword ptr [rbp - 0x38]
    r9 = v5975;

    // 0x141767f9e: or rcx, r9
    rcx = v8555;

    // 0x141767fa1: imul rcx, r8
    rcx = t225;

    // 0x141767fa5: add rsi, rcx
    rsi = t226;

    // 0x141767fa8: sub rax, rsi
    rax = t227;

    // 0x141767fb5: add rdx, rax
    rdx = t228;

    // 0x141767fbd: add rsi, rdx
    rsi = v8568;

    // 0x141767fc0: add rdx, rcx
    rdx = v8564;

    // 0x141767fc3: mov rax, r8
    rax = v8538;

    // 0x141767fc6: sub rax, rdx
    rax = t229;

    // 0x141767fc9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7576;

    // 0x141767fd0: sub rcx, rsi
    rcx = t230;

    // 0x141767fd3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6816;

    // 0x141767fdb: sub rax, rcx
    rax = v8616;

    // 0x141767fde: add rcx, rsi
    rcx = v8598;

    // 0x141767fe1: mov r11, qword ptr [rbp - 0x40]
    r11 = v6861;

    // 0x141767fe9: add rcx, rax
    rcx = v8648;

    // 0x141767ff3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5470;

    // 0x141767ffa: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6450;

    // 0x141768018: mov rdx, rcx
    rdx = v8703;

    // 0x141768028: mov r10, qword ptr [rbp - 0x80]
    r10 = v6432;

    // 0x141768030: add rcx, rax
    rcx = v8715;

    // 0x141768044: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5586;

    // 0x141768067: add rcx, rdx
    rcx = v8762;

    // 0x14176806a: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8764;

    // 0x14176807f: imul rsi, r9
    rsi = t231;

    // 0x141768083: sub rdx, rsi
    rdx = t232;

    // 0x141768090: add rdi, rdx
    rdi = t233;

    // 0x141768098: sub rdx, rdi
    rdx = v8798;

    // 0x1417680a5: add r8, rdx
    r8 = t234;

    // 0x1417680ac: sub rdx, r8
    rdx = v8820;

    // 0x1417680b9: add r9, rdx
    r9 = t235;

    // 0x1417680c0: sub rdx, r9
    rdx = v8842;

    // 0x1417680cd: add r10, rdx
    r10 = t236;

    // 0x1417680d4: add rax, qword ptr [rbp - 0xe0]
    rax = v3035;

    // 0x1417680de: add rax, rsi
    rax = t237;

    // 0x1417680e1: add rax, rdi
    rax = v8902;

    // 0x1417680e4: add rax, r8
    rax = v8910;

    // 0x1417680e7: add rax, r9
    rax = v8918;

    // 0x1417680ea: add rax, r10
    rax = v8926;

    // 0x1417680f7: add rcx, rax
    rcx = t238;

    // 0x1417680fa: add rcx, qword ptr [rbp - 0x30]
    rcx = t239;

    // 0x1417680fe: mov r12, r15
    r12 = v8253;

    // 0x141768108: pop rbp
    rbp = v2057;

    // 0x1403d8349: mov rsp, r12
    rsp = v8960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8268;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8281;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7746;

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
    r9 = v8305;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8151;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8202;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8369;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8431;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8466;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8499;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8662;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d8359: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x14042c992: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e88219: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e8822a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141766da5: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141766db4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc8;
    *(uint8_t*)0x7fff001fed1e = 0x6c;
    *(uint8_t*)0x7fff001fed1d = 0x1;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x45;
    *(uint8_t*)0x7fff001fed1a = 0xc2;
    *(uint8_t*)0x7fff001fed19 = 0x6f;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141766dc0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t324;
    *(uint8_t*)0x7fff001fed36 = t325;
    *(uint8_t*)0x7fff001fed35 = t326;
    *(uint8_t*)0x7fff001fed34 = t327;
    *(uint8_t*)0x7fff001fed33 = t328;
    *(uint8_t*)0x7fff001fed32 = t329;
    *(uint8_t*)0x7fff001fed31 = t330;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x141766dcc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141766def: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb467b09e39d24069;

    // 0x141766df2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141766e02: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb467b09e39d2406a;

    // 0x141766e14: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfd45987d31759682;

    // 0x141766e1b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x141766e31: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfd45987d31759681;

    // 0x141766e37: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141766e57: mov edx, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x141766e62: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141766e6e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2982;

    // 0x141766e91: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v3022;

    // 0x141766e9d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3035;

    // 0x141766eac: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t346;
    *(uint8_t*)0x7fff001fed5e = t347;
    *(uint8_t*)0x7fff001fed5d = t348;
    *(uint8_t*)0x7fff001fed5c = t349;
    *(uint8_t*)0x7fff001fed5b = t350;
    *(uint8_t*)0x7fff001fed5a = t351;
    *(uint8_t*)0x7fff001fed59 = t352;
    *(uint64_t*)0x7fff001fed58 = v3048;

    // 0x141766ebb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3061;

    // 0x141766ec7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t353;
    *(uint8_t*)0x7fff001fed6e = t354;
    *(uint8_t*)0x7fff001fed6d = t355;
    *(uint8_t*)0x7fff001fed6c = t356;
    *(uint8_t*)0x7fff001fed6b = t357;
    *(uint8_t*)0x7fff001fed6a = t358;
    *(uint8_t*)0x7fff001fed69 = t359;
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x141766ed6: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t360;
    *(uint8_t*)0x7fff001fed26 = t361;
    *(uint8_t*)0x7fff001fed25 = t362;
    *(uint8_t*)0x7fff001fed24 = t363;
    *(uint8_t*)0x7fff001fed23 = t364;
    *(uint8_t*)0x7fff001fed22 = t365;
    *(uint8_t*)0x7fff001fed21 = t366;
    *(uint64_t*)0x7fff001fed20 = v3087;

    // 0x141766ee5: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t367;
    *(uint8_t*)0x7fff001fecfe = t368;
    *(uint8_t*)0x7fff001fecfd = t369;
    *(uint8_t*)0x7fff001fecfc = t370;
    *(uint8_t*)0x7fff001fecfb = t371;
    *(uint8_t*)0x7fff001fecfa = t372;
    *(uint8_t*)0x7fff001fecf9 = t373;
    *(uint64_t*)0x7fff001fecf8 = v3100;

    // 0x141766ef4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t374;
    *(uint8_t*)0x7fff001fed66 = t375;
    *(uint8_t*)0x7fff001fed65 = t376;
    *(uint8_t*)0x7fff001fed64 = t377;
    *(uint8_t*)0x7fff001fed63 = t378;
    *(uint8_t*)0x7fff001fed62 = t379;
    *(uint8_t*)0x7fff001fed61 = t380;
    *(uint64_t*)0x7fff001fed60 = v3113;

    // 0x141766f03: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t381;
    *(uint8_t*)0x7fff001fed46 = t382;
    *(uint8_t*)0x7fff001fed45 = t383;
    *(uint8_t*)0x7fff001fed44 = t384;
    *(uint8_t*)0x7fff001fed43 = t385;
    *(uint8_t*)0x7fff001fed42 = t386;
    *(uint8_t*)0x7fff001fed41 = t387;
    *(uint64_t*)0x7fff001fed40 = v3126;

    // 0x141766f12: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t388;
    *(uint8_t*)0x7fff001fecf6 = t389;
    *(uint8_t*)0x7fff001fecf5 = t390;
    *(uint8_t*)0x7fff001fecf4 = t391;
    *(uint8_t*)0x7fff001fecf3 = t392;
    *(uint8_t*)0x7fff001fecf2 = t393;
    *(uint8_t*)0x7fff001fecf1 = t394;
    *(uint64_t*)0x7fff001fecf0 = v3139;

    // 0x141766f23: mov dword ptr [rdi + rsi], ecx
    *(uint32_t*)0x7fff001fedc0 = 0xd533ab1a;

    // 0x141766f50: mov qword ptr [rdi + r15], r9
    *(uint8_t*)0x7fff001fedc7 = t360;
    *(uint8_t*)0x7fff001fedc6 = t361;
    *(uint8_t*)0x7fff001fedc5 = t362;
    *(uint8_t*)0x7fff001fedc4 = t363;
    *(uint8_t*)0x7fff001fedc3 = t364;
    *(uint8_t*)0x7fff001fedc2 = t365;
    *(uint8_t*)0x7fff001fedc1 = t366;
    *(uint64_t*)0x7fff001fedc0 = v3087;

    // 0x141766f75: mov qword ptr [rdi + r15], r13
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v3020;

    // 0x141766f9a: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fedc7 = t353;
    *(uint8_t*)0x7fff001fedc6 = t354;
    *(uint8_t*)0x7fff001fedc5 = t355;
    *(uint8_t*)0x7fff001fedc4 = t356;
    *(uint8_t*)0x7fff001fedc3 = t357;
    *(uint8_t*)0x7fff001fedc2 = t358;
    *(uint8_t*)0x7fff001fedc1 = t359;
    *(uint64_t*)0x7fff001fedc0 = v3074;

    // 0x141766fbf: mov qword ptr [rdi + r15], r11
    *(uint64_t*)0x7fff001fedc0 = v2982;

    // 0x141766fe8: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fedc7 = t402;
    *(uint8_t*)0x7fff001fedc6 = t403;
    *(uint8_t*)0x7fff001fedc5 = t404;
    *(uint8_t*)0x7fff001fedc4 = t405;
    *(uint8_t*)0x7fff001fedc3 = t406;
    *(uint8_t*)0x7fff001fedc2 = t407;
    *(uint8_t*)0x7fff001fedc1 = t408;
    *(uint64_t*)0x7fff001fedc0 = v3372;

    // 0x14176700d: mov qword ptr [rsi + r15], rbx
    *(uint8_t*)0x7fff001fedc7 = t381;
    *(uint8_t*)0x7fff001fedc6 = t382;
    *(uint8_t*)0x7fff001fedc5 = t383;
    *(uint8_t*)0x7fff001fedc4 = t384;
    *(uint8_t*)0x7fff001fedc3 = t385;
    *(uint8_t*)0x7fff001fedc2 = t386;
    *(uint8_t*)0x7fff001fedc1 = t387;
    *(uint64_t*)0x7fff001fedc0 = v3126;

    // 0x141767032: mov qword ptr [rsi + r15], r14
    *(uint8_t*)0x7fff001fedc7 = t367;
    *(uint8_t*)0x7fff001fedc6 = t368;
    *(uint8_t*)0x7fff001fedc5 = t369;
    *(uint8_t*)0x7fff001fedc4 = t370;
    *(uint8_t*)0x7fff001fedc3 = t371;
    *(uint8_t*)0x7fff001fedc2 = t372;
    *(uint8_t*)0x7fff001fedc1 = t373;
    *(uint64_t*)0x7fff001fedc0 = v3100;

    // 0x141767076: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x5a;
    *(uint8_t*)0x7fff001fed2e = 0xe3;
    *(uint8_t*)0x7fff001fed2d = 0xab;
    *(uint8_t*)0x7fff001fed2c = 0xa0;
    *(uint8_t*)0x7fff001fed2b = 0xc9;
    *(uint8_t*)0x7fff001fed2a = 0xe3;
    *(uint8_t*)0x7fff001fed29 = 0xbd;
    *(uint64_t*)0x7fff001fed28 = v3517;

    // 0x141767097: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3549;

    // 0x141767103: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3661;

    // 0x14176710e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3684;

    // 0x141767116: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3699;

    // 0x14176711e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3714;

    // 0x141767129: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2873;

    // 0x14176712d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3729;

    // 0x14176714b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x21ed7245fb069f2f;

    // 0x14176714e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14176715e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x21ed7245fb069f30;

    // 0x141767167: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3797;

    // 0x141767199: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x9c;
    *(uint8_t*)0x7fff001fed4e = 0x49;
    *(uint8_t*)0x7fff001fed4d = 0x66;
    *(uint8_t*)0x7fff001fed4c = 0x5b;
    *(uint8_t*)0x7fff001fed4b = 0xe3;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0x6a;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x1417671e5: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd5;
    *(uint8_t*)0x7fff001fed0e = 0x55;
    *(uint8_t*)0x7fff001fed0d = 0x5e;
    *(uint8_t*)0x7fff001fed0c = 0x6f;
    *(uint8_t*)0x7fff001fed0b = 0x6;
    *(uint8_t*)0x7fff001fed0a = 0x66;
    *(uint8_t*)0x7fff001fed09 = 0x94;
    *(uint64_t*)0x7fff001fed08 = v3948;

    // 0x14176724e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t395;
    *(uint8_t*)0x7fff001fed86 = t396;
    *(uint8_t*)0x7fff001fed85 = t397;
    *(uint8_t*)0x7fff001fed84 = t398;
    *(uint8_t*)0x7fff001fed83 = t399;
    *(uint8_t*)0x7fff001fed82 = t400;
    *(uint8_t*)0x7fff001fed81 = t401;
    *(uint64_t*)0x7fff001fed80 = v3020;

    // 0x14176727d: cmp rdi, r9
    *(bytes<0>*)<sym> = t409;

    // 0x141767280: adc edx, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x141767286: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767292: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t411;
    *(uint8_t*)0x7fff001fed3e = t412;
    *(uint8_t*)0x7fff001fed3d = t413;
    *(uint8_t*)0x7fff001fed3c = t414;
    *(uint8_t*)0x7fff001fed3b = t415;
    *(uint8_t*)0x7fff001fed3a = t416;
    *(uint8_t*)0x7fff001fed39 = t417;
    *(uint64_t*)0x7fff001fed38 = v4191;

    // 0x1417672b8: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4240;

    // 0x1417672c9: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4265;

    // 0x1417672d3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4215;

    // 0x1417672da: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4226;

    // 0x1417672e8: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4311;

    // 0x1417672f6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4330;

    // 0x141767326: lea r8d, [rcx + r11]
    *(bytes<0>*)<sym> = t418;

    // 0x14176733d: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4419;

    // 0x14176735d: mov r14d, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x141767360: and r14d, r13d
    *(bytes<0>*)<sym> = t419;

    // 0x141767363: and r15d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x141767366: and r8d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x141767374: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t421;

    // 0x141767377: and esi, r13d
    *(bytes<0>*)<sym> = t422;

    // 0x14176737c: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767385: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176738f: mov dword ptr [rbp - 0x80], r14d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1417673a2: mov qword ptr [r14 + r9], r15
    *(uint8_t*)0x7fff001fedc7 = t423;
    *(uint8_t*)0x7fff001fedc6 = t424;
    *(uint8_t*)0x7fff001fedc5 = t425;
    *(uint8_t*)0x7fff001fedc4 = t426;
    *(uint8_t*)0x7fff001fedc3 = t427;
    *(uint8_t*)0x7fff001fedc2 = t428;
    *(uint8_t*)0x7fff001fedc1 = t429;
    *(uint64_t*)0x7fff001fedc0 = v4568;

    // 0x1417673ae: and r14d, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x1417673b1: mov dword ptr [rbp - 0x78], r14d
    *(uint8_t*)0x7fff001fedbb = t431;
    *(uint8_t*)0x7fff001fedba = t432;
    *(uint8_t*)0x7fff001fedb9 = t433;
    *(uint32_t*)0x7fff001fedb8 = v4597;

    // 0x1417673b9: and r13d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x1417673c3: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v4643;

    // 0x1417673cb: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t442;
    *(uint8_t*)0x7fff001fedae = t443;
    *(uint8_t*)0x7fff001fedad = t444;
    *(uint8_t*)0x7fff001fedac = t445;
    *(uint8_t*)0x7fff001fedab = t446;
    *(uint8_t*)0x7fff001fedaa = t447;
    *(uint8_t*)0x7fff001feda9 = t448;
    *(uint64_t*)0x7fff001feda8 = v4661;

    // 0x1417673d4: cmp esi, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x1417673de: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417673e9: or ebx, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141767420: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4776;

    // 0x141767438: cmp qword ptr [rbp - 0xb8], rsi
    *(bytes<0>*)<sym> = v4311;

    // 0x14176744d: mov qword ptr [r14 + r12], r15
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x141767460: cmp r10, rsi
    *(bytes<0>*)<sym> = v4437;

    // 0x141767485: cmp r13d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767495: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417674a6: add r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t451;

    // 0x1417674b0: add r9d, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x1417674d5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t453;
    *(uint8_t*)0x7fff001fee0e = t454;
    *(uint8_t*)0x7fff001fee0d = t455;
    *(uint8_t*)0x7fff001fee0c = t456;
    *(uint8_t*)0x7fff001fee0b = t457;
    *(uint8_t*)0x7fff001fee0a = t458;
    *(uint8_t*)0x7fff001fee09 = t459;
    *(uint64_t*)0x7fff001fee08 = v5068;

    // 0x14176754b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t460;
    *(uint8_t*)0x7fff001fed96 = t461;
    *(uint8_t*)0x7fff001fed95 = t462;
    *(uint8_t*)0x7fff001fed94 = t463;
    *(uint8_t*)0x7fff001fed93 = t464;
    *(uint8_t*)0x7fff001fed92 = t465;
    *(uint8_t*)0x7fff001fed91 = t466;
    *(uint64_t*)0x7fff001fed90 = v5209;

    // 0x14176762f: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xf9;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x5e;
    *(uint8_t*)0x7fff001fed7c = 0x2c;
    *(uint8_t*)0x7fff001fed7b = 0x9e;
    *(uint8_t*)0x7fff001fed7a = 0xf4;
    *(uint8_t*)0x7fff001fed79 = 0xe3;
    *(uint64_t*)0x7fff001fed78 = v5470;

    // 0x141767685: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb6e85815d215a907;

    // 0x141767695: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5586;

    // 0x141767762: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5816;

    // 0x1417677b1: cmp r9, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1417677e0: movzx ecx, bl
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1417677e3: and r10d, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x1417677e6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t471;
    *(uint8_t*)0x7fff001fedfe = t472;
    *(uint8_t*)0x7fff001fedfd = t473;
    *(uint8_t*)0x7fff001fedfc = t474;
    *(uint8_t*)0x7fff001fedfb = t475;
    *(uint8_t*)0x7fff001fedfa = t476;
    *(uint8_t*)0x7fff001fedf9 = t477;
    *(uint64_t*)0x7fff001fedf8 = v5975;

    // 0x1417678d3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6259;

    // 0x1417678de: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xfb;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xbf;
    *(uint8_t*)0x7fff001feda4 = 0xef;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0xfb;
    *(uint8_t*)0x7fff001feda1 = 0xcb;
    *(uint64_t*)0x7fff001feda0 = v6276;

    // 0x14176792a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x40;
    *(uint8_t*)0x7fff001fedae = 0xbc;
    *(uint8_t*)0x7fff001fedad = 0xbb;
    *(uint8_t*)0x7fff001fedac = 0xec;
    *(uint8_t*)0x7fff001fedab = 0xa4;
    *(uint8_t*)0x7fff001fedaa = 0xa3;
    *(uint8_t*)0x7fff001feda9 = 0xf6;
    *(uint64_t*)0x7fff001feda8 = v6370;

    // 0x14176796a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x51;
    *(uint8_t*)0x7fff001fed9e = 0x2;
    *(uint8_t*)0x7fff001fed9d = 0xad;
    *(uint8_t*)0x7fff001fed9c = 0xea;
    *(uint8_t*)0x7fff001fed9b = 0x41;
    *(uint8_t*)0x7fff001fed9a = 0x17;
    *(uint8_t*)0x7fff001fed99 = 0xd4;
    *(uint64_t*)0x7fff001fed98 = v6450;

    // 0x141767a72: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6432;

    // 0x141767aa0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6816;

    // 0x141767aba: mov qword ptr [r8 + r14], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x5a;
    *(uint8_t*)0x7fff001fedc6 = 0xe3;
    *(uint8_t*)0x7fff001fedc5 = 0xab;
    *(uint8_t*)0x7fff001fedc4 = 0xa0;
    *(uint8_t*)0x7fff001fedc3 = 0xc9;
    *(uint8_t*)0x7fff001fedc2 = 0xe3;
    *(uint8_t*)0x7fff001fedc1 = 0xbd;
    *(uint64_t*)0x7fff001fedc0 = v6840;

    // 0x141767b27: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6861;

    // 0x141767b32: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v7007;

    // 0x141767b90: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t485;
    *(uint8_t*)0x7fff001fed86 = t486;
    *(uint8_t*)0x7fff001fed85 = t487;
    *(uint8_t*)0x7fff001fed84 = t488;
    *(uint8_t*)0x7fff001fed83 = t489;
    *(uint8_t*)0x7fff001fed82 = t490;
    *(uint8_t*)0x7fff001fed81 = t491;
    *(uint64_t*)0x7fff001fed80 = v7093;

    // 0x141767bb4: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7157;

    // 0x141767bda: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t492;
    *(uint8_t*)0x7fff001fedbe = t493;
    *(uint8_t*)0x7fff001fedbd = t494;
    *(uint8_t*)0x7fff001fedbc = t495;
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint64_t*)0x7fff001fedb8 = v7235;

    // 0x141767be1: mov eax, esi
    *(bytes<0>*)<sym> = t499;

    // 0x141767be3: and eax, 0x5daf0a
    *(bytes<0>*)<sym> = t500;

    // 0x141767be8: add eax, eax
    *(bytes<0>*)<sym> = t501;

    // 0x141767bea: lea edx, [rdi - 0x2250f6]
    *(bytes<0>*)<sym> = t502;

    // 0x141767bf6: and edx, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x141767bf9: neg eax
    *(bytes<0>*)<sym> = t504;

    // 0x141767bfb: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t505;

    // 0x141767bff: add r11d, 0xffddaf0a
    *(bytes<0>*)<sym> = t506;

    // 0x141767c06: and r11d, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x141767c14: and ecx, 0xffd7295f
    *(bytes<0>*)<sym> = t508;

    // 0x141767c1d: cmp edx, 0xddaf0a
    *(bytes<0>*)<sym> = t509;

    // 0x141767c29: cmp r11d, edx
    *(bytes<0>*)<sym> = t510;

    // 0x141767c2f: add edi, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x141767c37: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t512;

    // 0x141767c3d: sub edx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x141767c3f: sub edx, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x141767c4b: and r12d, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x141767c4e: and r8d, r14d
    *(bytes<0>*)<sym> = t516;

    // 0x141767c5c: and esi, 0x1c6b0
    *(bytes<0>*)<sym> = t517;

    // 0x141767c64: cmp r12d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x141767c6c: test edi, 0xffffff
    *(bytes<0>*)<sym> = t519;

    // 0x141767c75: and eax, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x141767c78: or eax, edx
    *(bytes<0>*)<sym> = t521;

    // 0x141767c7a: add ecx, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x141767c7c: neg ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141767c80: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t524;

    // 0x141767c89: and edx, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x141767c8d: cmp r8d, r12d
    *(bytes<0>*)<sym> = t526;

    // 0x141767c9f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x5a;
    *(uint8_t*)0x7fff001fed76 = 0xe3;
    *(uint8_t*)0x7fff001fed75 = 0xab;
    *(uint8_t*)0x7fff001fed74 = 0xa0;
    *(uint8_t*)0x7fff001fed73 = 0xc9;
    *(uint8_t*)0x7fff001fed72 = 0xe3;
    *(uint8_t*)0x7fff001fed71 = 0xbd;
    *(uint64_t*)0x7fff001fed70 = v7576;

    // 0x141767cc1: mov qword ptr [r8 + rbx], r15
    *(uint8_t*)0x7fff001ff00f = t527;
    *(uint8_t*)0x7fff001ff00e = t528;
    *(uint8_t*)0x7fff001ff00d = t529;
    *(uint8_t*)0x7fff001ff00c = t530;
    *(uint8_t*)0x7fff001ff00b = t531;
    *(uint8_t*)0x7fff001ff00a = t532;
    *(uint8_t*)0x7fff001ff009 = t533;
    *(uint64_t*)0x7fff001ff008 = v7595;

    // 0x141767cc5: or ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x141767cc7: or ecx, esi
    *(bytes<0>*)<sym> = t535;

    // 0x141767cc9: add eax, r13d
    *(bytes<0>*)<sym> = t536;

    // 0x141767ccc: sub eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141767cce: add eax, 0x6358
    *(bytes<0>*)<sym> = t538;

    // 0x141767d44: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t539;
    *(uint8_t*)0x7fff001fedce = t540;
    *(uint8_t*)0x7fff001fedcd = t541;
    *(uint8_t*)0x7fff001fedcc = t542;
    *(uint8_t*)0x7fff001fedcb = t543;
    *(uint8_t*)0x7fff001fedca = t544;
    *(uint8_t*)0x7fff001fedc9 = t545;
    *(uint64_t*)0x7fff001fedc8 = v7768;

    // 0x141767d5e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xffe3bd68;

    // 0x141767d66: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141767d8d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0xaba0ca;

    // 0x141767da5: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xffaba0ca;

    // 0x141767daf: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767dd8: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t546;
    *(uint8_t*)0x7fff001fed5e = t547;
    *(uint8_t*)0x7fff001fed5d = t548;
    *(uint8_t*)0x7fff001fed5c = t549;
    *(uint8_t*)0x7fff001fed5b = t550;
    *(uint8_t*)0x7fff001fed5a = t551;
    *(uint8_t*)0x7fff001fed59 = t552;
    *(uint64_t*)0x7fff001fed58 = v8021;

    // 0x141767eac: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = t553;
    *(uint8_t*)0x7fff001fee46 = t554;
    *(uint8_t*)0x7fff001fee45 = t555;
    *(uint8_t*)0x7fff001fee44 = t556;
    *(uint8_t*)0x7fff001fee43 = t557;
    *(uint8_t*)0x7fff001fee42 = t558;
    *(uint8_t*)0x7fff001fee41 = t559;
    *(uint64_t*)0x7fff001fee40 = v8255;

    // 0x141767eb3: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t560;
    *(uint8_t*)0x7fff001fee4e = t561;
    *(uint8_t*)0x7fff001fee4d = t562;
    *(uint8_t*)0x7fff001fee4c = t563;
    *(uint8_t*)0x7fff001fee4b = t564;
    *(uint8_t*)0x7fff001fee4a = t565;
    *(uint8_t*)0x7fff001fee49 = t566;
    *(uint64_t*)0x7fff001fee48 = v8268;

    // 0x141767ebb: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t567;
    *(uint8_t*)0x7fff001fee76 = t568;
    *(uint8_t*)0x7fff001fee75 = t569;
    *(uint8_t*)0x7fff001fee74 = t570;
    *(uint8_t*)0x7fff001fee73 = t571;
    *(uint8_t*)0x7fff001fee72 = t572;
    *(uint8_t*)0x7fff001fee71 = t573;
    *(uint64_t*)0x7fff001fee70 = v8281;

    // 0x141767ebf: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7746;

    // 0x141767eca: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t574;
    *(uint8_t*)0x7fff001fef2e = t575;
    *(uint8_t*)0x7fff001fef2d = t576;
    *(uint8_t*)0x7fff001fef2c = t577;
    *(uint8_t*)0x7fff001fef2b = t578;
    *(uint8_t*)0x7fff001fef2a = t579;
    *(uint8_t*)0x7fff001fef29 = t580;
    *(uint64_t*)0x7fff001fef28 = v8305;

    // 0x141767ed1: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t581;
    *(uint8_t*)0x7fff001fef36 = t582;
    *(uint8_t*)0x7fff001fef35 = t583;
    *(uint8_t*)0x7fff001fef34 = t584;
    *(uint8_t*)0x7fff001fef33 = t585;
    *(uint8_t*)0x7fff001fef32 = t586;
    *(uint8_t*)0x7fff001fef31 = t587;
    *(uint64_t*)0x7fff001fef30 = v8151;

    // 0x141767ed8: mov qword ptr [r15 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t588;
    *(uint8_t*)0x7fff001fef3e = t589;
    *(uint8_t*)0x7fff001fef3d = t590;
    *(uint8_t*)0x7fff001fef3c = t591;
    *(uint8_t*)0x7fff001fef3b = t592;
    *(uint8_t*)0x7fff001fef3a = t593;
    *(uint8_t*)0x7fff001fef39 = t594;
    *(uint64_t*)0x7fff001fef38 = v8202;

    // 0x141767ef4: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t595;
    *(uint8_t*)0x7fff001fef46 = t596;
    *(uint8_t*)0x7fff001fef45 = t597;
    *(uint8_t*)0x7fff001fef44 = t598;
    *(uint8_t*)0x7fff001fef43 = t599;
    *(uint8_t*)0x7fff001fef42 = t600;
    *(uint8_t*)0x7fff001fef41 = t601;
    *(uint64_t*)0x7fff001fef40 = v8369;

    // 0x141767f33: mov qword ptr [r15 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t602;
    *(uint8_t*)0x7fff001fef66 = t603;
    *(uint8_t*)0x7fff001fef65 = t604;
    *(uint8_t*)0x7fff001fef64 = t605;
    *(uint8_t*)0x7fff001fef63 = t606;
    *(uint8_t*)0x7fff001fef62 = t607;
    *(uint8_t*)0x7fff001fef61 = t608;
    *(uint64_t*)0x7fff001fef60 = v8431;

    // 0x141767f52: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t609;
    *(uint8_t*)0x7fff001fef96 = t610;
    *(uint8_t*)0x7fff001fef95 = t611;
    *(uint8_t*)0x7fff001fef94 = t612;
    *(uint8_t*)0x7fff001fef93 = t613;
    *(uint8_t*)0x7fff001fef92 = t614;
    *(uint8_t*)0x7fff001fef91 = t615;
    *(uint64_t*)0x7fff001fef90 = v8466;

    // 0x141767f6a: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t616;
    *(uint8_t*)0x7fff001fef9e = t617;
    *(uint8_t*)0x7fff001fef9d = t618;
    *(uint8_t*)0x7fff001fef9c = t619;
    *(uint8_t*)0x7fff001fef9b = t620;
    *(uint8_t*)0x7fff001fef9a = t621;
    *(uint8_t*)0x7fff001fef99 = t622;
    *(uint64_t*)0x7fff001fef98 = v8499;

    // 0x141767fec: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v8662;

    // 0x141768033: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x7d;
    *(uint8_t*)0x7fff001fefde = 0x44;
    *(uint8_t*)0x7fff001fefdd = 0xdb;
    *(uint8_t*)0x7fff001fefdc = 0xed;
    *(uint8_t*)0x7fff001fefdb = 0xc1;
    *(uint8_t*)0x7fff001fefda = 0xbe;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v8729;

    // 0x1403d834c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1403d8351;

    // 0x1403d8359: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1403d835d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;
```
