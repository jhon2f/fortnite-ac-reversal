# Devirtualized pseudocode — chain bdll_18040149e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040149e` |
| seed | `0x1776ef3b6b475b00` |
| insns_emulated | `4000` |
| expected_insns | `1099` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18022f071` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2546 |
| raw mem_writes | 3406 |
| stmts after lifting | 5952 |
| constant-only writes before fold | 4248 |
| constant-only writes after fold  | 4248 |
| byte-stores coalesced | 358 |
| stmts killed by DCE | 3195 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x1802d7532
   rcx = 0x1802cc600
   rdx = 0x7fff001fed58
   r12 = 0x600000000400
   r13 = 0x1802d7532
   rsp = 0x7fff001fec60
   rip = 0x18022f075
```

## CSE common sub-expressions

```
    t1 = (v3833 + v3851)
    t2 = (v3853 - v3824)
    t3 = (v3869 + v3861)
    t4 = (v3887 + v3881)
    t5 = (v3928 + v3851)
    t6 = (v2927 - v3984)
    t7 = (v4000 + v3992)
    t8 = (v4023 - v3984)
    t9 = (v4016 + v4025)
   t10 = (v4033 - v4010)
   t11 = (v4049 + v4041)
   t12 = (v4061 + v4025)
   t13 = (v4068 - v4010)
   t14 = (v4080 - v4076)
   t15 = (v4096 + v4088)
   t16 = (v4010 + v3984)
   t17 = (v4106 + v4076)
   t18 = (v4114 + v4122)
   t19 = (v4202 ^ v3389)
   t20 = (v4232 & v4172)
   t21 = (v4234 - v4136)
   t22 = (v4252 - v4210)
   t23 = (v4268 + v4260)
   t24 = (v4288 + v4296)
   t25 = (v4743 ^ v4739)
   t26 = (v4745 * v4739)
   t27 = (v4756 >> 0x3c)
   t28 = (v4765 >> 0x20)
   t29 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t30 = (v4774 ^ v4752)
   t31 = (v4790 ^ v4788)
   t32 = (v4792 * v4788)
   t33 = (v4803 >> 0x3c)
   t34 = (v4812 >> 0x20)
   t35 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t36 = (v4781 * v4739)
   t37 = (v4821 ^ v4799)
   t38 = (v4832 * v4788)
   t39 = (v4828 ^ v4839)
   t40 = (v4852 ^ v4850)
   t41 = (v4854 * v4850)
   t42 = (v4865 >> 0x3c)
   t43 = (v4874 >> 0x20)
   t44 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t45 = (v4890 + v4843)
   t46 = (v4883 ^ v4861)
   t47 = (v4900 * v4850)
   t48 = (v4907 ^ v4839)
   t49 = (v4918 ^ v4911)
   t50 = (v4929 ^ v4927)
   t51 = (v4931 * v4927)
   t52 = (v4942 >> 0x3c)
   t53 = (v4951 >> 0x20)
   t54 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
   t55 = (v4960 ^ v4938)
   t56 = (v4967 * v4927)
   t57 = (v4974 ^ v4839)
   t58 = (v4985 ^ v4978)
   t59 = (v4987 | v4920)
   t60 = concat(0x0, ((v5006 == 1) ? 0x1 : 0x0))
   t61 = (v5012 ^ v5010)
   t62 = (v5014 * v5010)
   t63 = (v5025 >> 0x3c)
   t64 = (v5034 >> 0x20)
   t65 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
   t66 = (v5043 ^ v5021)
   t67 = (v5050 * v5010)
   t68 = (v5057 ^ v4839)
   t69 = concat(0x0, ((v5076 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5082)
   t71 = (v5083 * v4892)
   t72 = (v5318 - v5094)
   t73 = (v5331 + 0x4c6a0)
   t74 = (v5347 + v5094)
   t75 = (v5517 - v5524)
   t76 = (v5540 + v5532)
   t77 = (v5554 ^ v5550)
   t78 = (v5556 * v5550)
   t79 = (v5567 >> 0x3c)
   t80 = (v5576 >> 0x20)
   t81 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
   t82 = (v5585 ^ v5563)
   t83 = (v5604 * v5550)
   t84 = (v5617 ^ v5615)
   t85 = (v5619 * v5615)
   t86 = (v5630 >> 0x3c)
   t87 = (v5639 >> 0x20)
   t88 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t89 = (v5648 ^ v5626)
   t90 = (v5655 * v5615)
   t91 = (v5662 ^ v5611)
   t92 = (v5675 ^ v5673)
   t93 = (v5679 * v5673)
   t94 = (v5690 >> 0x3c)
   t95 = (v5699 >> 0x20)
   t96 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
   t97 = (v5715 ^ v5666)
   t98 = (v5708 ^ v5686)
   t99 = (v5737 * v5673)
  t100 = (v5744 ^ v5611)
  t101 = (v5757 ^ v5755)
  t102 = (v5761 * v5755)
  t103 = (v5772 >> 0x3c)
  t104 = (v5781 >> 0x20)
  t105 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t106 = (v5797 ^ v5748)
  t107 = (v5790 ^ v5768)
  t108 = (v5819 * v5755)
  t109 = (v5826 ^ v5611)
  t110 = (v5837 ^ v5830)
  t111 = (v5883 - v5596)
  t112 = (v5910 | v5724)
  t113 = (v5912 | v5846)
  t114 = concat(0x0, ((v5924 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5930)
  t116 = (v5940 ^ v5938)
  t117 = (v5942 * v5938)
  t118 = (v5953 >> 0x3c)
  t119 = (v5962 >> 0x20)
  t120 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
  t121 = (v5971 ^ v5949)
  t122 = (v5978 * v5938)
  t123 = (v5985 ^ v5611)
  t124 = (v6007 - v5596)
  t125 = (v6009 - v5906)
  t126 = (v6025 + v6017)
  t127 = (v6027 * v5931)
  t128 = (v5906 + v6231)
  t129 = (v6246 + v5596)
  t130 = (v6256 - v6248)
  t131 = (v6520 - v5596)
  t132 = (v6527 - v5906)
  t133 = (v6535 - v6231)
  t134 = (v6543 - v6279)
  t135 = (v6559 + v6551)
  t136 = (v6248 + v2803)
  t137 = (v6569 + v6279)
  t138 = (v6585 + v6577)
  t139 = (v6633 - v6386)
  t140 = (v5931 | v5893)
  t141 = (v6672 | v6654)
  t142 = (v6635 * v6674)
  t143 = (v6631 >> 0x5)
  t144 = (v6741 + v6733)
  t145 = (v6733 + v6715)
  t146 = (v6715 - v6386)
  t147 = (v6759 - v6692)
  t148 = (v6782 + v6692)
  t149 = (v6786 + v6386)
  t150 = (v6865 * v6847)
  t151 = (v6751 - v6867)
  t152 = (v6867 + v6724)
  t153 = (v6887 + v6879)
  t154 = (v6889 + v6897)
  t155 = (v6948 + v6950)
  t156 = (v6952 + v6941)
  t157 = (v6968 * v6970)
  t158 = (v6978 * v6976)
  t159 = (v6950 + v6931)
  t160 = (v6984 + v6980)
  t161 = (v6972 + v7000)
  t162 = (v7012 * v6970)
  t163 = (v7019 - v7000)
  t164 = (v6980 + v6960)
  t165 = (v7031 - v7000)
  t166 = (v7023 * v7047)
  t167 = (v7004 + v7054)
  t168 = (v7039 - v7054)
  t169 = (v7074 + v7058)
  t170 = (v7115 + v7107)
  t171 = (v7117 * v6847)
  t172 = (v7146 >> 0x3b)
  t173 = (v7148 + v7107)
  t174 = (v7155 - v7125)
  t175 = (v7125 + v7165)
  t176 = (v7185 + v7181)
  t177 = (v7212 - v7214)
  t178 = (v7216 * v7224)
  t179 = (v6960 - v7214)
  t180 = (v7214 + v7226)
  t181 = (v7230 - v7226)
  t182 = (v7254 + v7238)
  t183 = (v7266 - v7268)
  t184 = (v7270 * v7224)
  t185 = (v7268 + v7278)
  t186 = (v7284 - v7278)
  t187 = (v7308 + v7292)
  t188 = zext<?>(v7331)
  t189 = (v7334 | 0x1f)
  t190 = -(v7336)
  t191 = (v7343 + v7332)
  t192 = (v7351 + 0x1f)
  t193 = (v7332 + 0x1f)
  t194 = concat(0x0, ((v7384 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7400)
  t196 = (v7409 & v7359)
  t197 = (v7401 << 0x26)
  t198 = (v7411 - v7425)
  t199 = (v7427 + v7418)
  t200 = (v7443 + v7425)
  t201 = (v7457 - v7459)
  t202 = (v6931 + v7461)
  t203 = (v7483 - v7459)
  t204 = (v7485 - v7479)
  t205 = (v7493 * v7047)
  t206 = (v7461 + v3833)
  t207 = (v7459 + v7479)
  t208 = (v7505 - v7479)
  t209 = (v7513 + v7501)
  t210 = (v7521 - v7501)
  t211 = (v7545 + v7537)
  t212 = (v7555 + v7529)
  t213 = (v7607 | v6775)
  t214 = (v7618 * v7597)
  t215 = (v7625 + v7589)
  t216 = (v7637 - v7639)
  t217 = (v7655 - v7639)
  t218 = (v7639 + v7651)
  t219 = (v7657 - v7651)
  t220 = (v7641 - v7651)
  t221 = (v7673 * v7605)
  t222 = (v7665 + v7689)
  t223 = (v7681 - v7689)
  t224 = (v7709 + v7693)
  t225 = (v7820 - v7822)
  t226 = (v7824 - v7813)
  t227 = (v7842 + v7840)
  t228 = (v7852 | v5717)
  t229 = (v7854 | v5799)
  t230 = concat(extract<63:8>(v8007), ((v7877 == 0) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v8007), (((v7877 == 0) ? 0x1 : 0x0) & 0x20))
  t232 = zext<?>(v8048)
  t233 = (v8049 | v7609)
  t234 = (v8051 * v7844)
  t235 = (v8072 + v8058)
  t236 = (v8101 * v6643)
  t237 = (v8109 + v7883)
  t238 = (v8175 + v8141)
  t239 = (v8177 - v8134)
  t240 = (v8191 - v8187)
  t241 = (v8209 + v8207)
  t242 = (v8211 * v8237)
  t243 = (v8229 + v8239)
  t244 = (v8149 + v5094)
  t245 = (v8341 * v8237)
  t246 = (v8331 - v8349)
  t247 = (v8361 + v8353)
  t248 = (v8353 - v8371)
  t249 = (v8385 + v8383)
  t250 = (v8415 + v8349)
  t251 = (v8423 + v8371)
  t252 = (v8447 + v8439)
  t253 = (v8449 + v6612)
  t254 = (v8675 << 0x5)
  t255 = (v8509 << 0x3b)
  t256 = (v8688 | v4300)
  t257 = (v8681 | v8521)
  t258 = (v8711 * v8709)
  t259 = (v8717 >> 0x20)
  t260 = (v8726 >> 0x3c)
  t261 = (v8719 >> (zext<64>(extract<7:0>(v8728)) & 0x3f))
  t262 = (v8735 ^ v8713)
  t263 = (v8742 * v8709)
  t264 = (v8749 ^ v8695)
  t265 = (v8702 + 0x1c0)
  t266 = (v8768 * v8753)
  t267 = (v8774 ^ v8770)
  t268 = concat(extract<63:8>(v8834), 0x0)
  t269 = concat(extract<63:8>(v17236), 0x0)
  t270 = (v8679 + 0x1)
  t271 = zext<?>(v20845)
  t272 = zext<?>(v20850)
  t273 = zext<?>(v20869)
  t274 = concat(extract<63:8>(v20870), (extract<7:0>(v20869) ^ 0xa5))
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2247)
  t332 = extract<55:48>(v2247)
  t333 = extract<47:40>(v2247)
  t334 = extract<39:32>(v2247)
  t335 = extract<31:24>(v2247)
  t336 = extract<23:16>(v2247)
  t337 = extract<15:8>(v2247)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2816)
  t360 = extract<55:48>(v2816)
  t361 = extract<47:40>(v2816)
  t362 = extract<39:32>(v2816)
  t363 = extract<31:24>(v2816)
  t364 = extract<23:16>(v2816)
  t365 = extract<15:8>(v2816)
  t366 = extract<63:56>(v2983)
  t367 = extract<55:48>(v2983)
  t368 = extract<47:40>(v2983)
  t369 = extract<39:32>(v2983)
  t370 = extract<31:24>(v2983)
  t371 = extract<23:16>(v2983)
  t372 = extract<15:8>(v2983)
  t373 = extract<63:56>(v3009)
  t374 = extract<55:48>(v3009)
  t375 = extract<47:40>(v3009)
  t376 = extract<39:32>(v3009)
  t377 = extract<31:24>(v3009)
  t378 = extract<23:16>(v3009)
  t379 = extract<15:8>(v3009)
  t380 = extract<63:56>(v3022)
  t381 = extract<55:48>(v3022)
  t382 = extract<47:40>(v3022)
  t383 = extract<39:32>(v3022)
  t384 = extract<31:24>(v3022)
  t385 = extract<23:16>(v3022)
  t386 = extract<15:8>(v3022)
  t387 = extract<63:56>(v3035)
  t388 = extract<55:48>(v3035)
  t389 = extract<47:40>(v3035)
  t390 = extract<39:32>(v3035)
  t391 = extract<31:24>(v3035)
  t392 = extract<23:16>(v3035)
  t393 = extract<15:8>(v3035)
  t394 = extract<63:56>(v3048)
  t395 = extract<55:48>(v3048)
  t396 = extract<47:40>(v3048)
  t397 = extract<39:32>(v3048)
  t398 = extract<31:24>(v3048)
  t399 = extract<23:16>(v3048)
  t400 = extract<15:8>(v3048)
  t401 = extract<63:56>(v3061)
  t402 = extract<55:48>(v3061)
  t403 = extract<47:40>(v3061)
  t404 = extract<39:32>(v3061)
  t405 = extract<31:24>(v3061)
  t406 = extract<23:16>(v3061)
  t407 = extract<15:8>(v3061)
  t408 = extract<63:56>(v3074)
  t409 = extract<55:48>(v3074)
  t410 = extract<47:40>(v3074)
  t411 = extract<39:32>(v3074)
  t412 = extract<31:24>(v3074)
  t413 = extract<23:16>(v3074)
  t414 = extract<15:8>(v3074)
  t415 = extract<63:56>(v3115)
  t416 = extract<55:48>(v3115)
  t417 = extract<47:40>(v3115)
  t418 = extract<39:32>(v3115)
  t419 = extract<31:24>(v3115)
  t420 = extract<23:16>(v3115)
  t421 = extract<15:8>(v3115)
  t422 = extract<63:56>(v3100)
  t423 = extract<55:48>(v3100)
  t424 = extract<47:40>(v3100)
  t425 = extract<39:32>(v3100)
  t426 = extract<31:24>(v3100)
  t427 = extract<23:16>(v3100)
  t428 = extract<15:8>(v3100)
  t429 = extract<63:56>(v3453)
  t430 = extract<55:48>(v3453)
  t431 = extract<47:40>(v3453)
  t432 = extract<39:32>(v3453)
  t433 = extract<31:24>(v3453)
  t434 = extract<23:16>(v3453)
  t435 = extract<15:8>(v3453)
  t436 = extract<63:56>(v3895)
  t437 = extract<55:48>(v3895)
  t438 = extract<47:40>(v3895)
  t439 = extract<39:32>(v3895)
  t440 = extract<31:24>(v3895)
  t441 = extract<23:16>(v3895)
  t442 = extract<15:8>(v3895)
  t443 = extract<63:56>(v4214)
  t444 = extract<55:48>(v4214)
  t445 = extract<47:40>(v4214)
  t446 = extract<39:32>(v4214)
  t447 = extract<31:24>(v4214)
  t448 = extract<23:16>(v4214)
  t449 = extract<15:8>(v4214)
  t450 = extract<63:56>(v4234)
  t451 = extract<55:48>(v4234)
  t452 = extract<47:40>(v4234)
  t453 = extract<39:32>(v4234)
  t454 = extract<31:24>(v4234)
  t455 = extract<23:16>(v4234)
  t456 = extract<15:8>(v4234)
  t457 = extract<63:56>(v4300)
  t458 = extract<55:48>(v4300)
  t459 = extract<47:40>(v4300)
  t460 = extract<39:32>(v4300)
  t461 = extract<31:24>(v4300)
  t462 = extract<23:16>(v4300)
  t463 = extract<15:8>(v4300)
  t464 = (v5061 - v5068)
  t465 = (extract<31:0>(v5080) & extract<31:0>(v5008))
  t466 = extract<63:56>(v5094)
  t467 = extract<55:48>(v5094)
  t468 = extract<47:40>(v5094)
  t469 = extract<39:32>(v5094)
  t470 = extract<31:24>(v5094)
  t471 = extract<23:16>(v5094)
  t472 = extract<15:8>(v5094)
  t473 = extract<63:56>(v5717)
  t474 = extract<55:48>(v5717)
  t475 = extract<47:40>(v5717)
  t476 = extract<39:32>(v5717)
  t477 = extract<31:24>(v5717)
  t478 = extract<23:16>(v5717)
  t479 = extract<15:8>(v5717)
  t480 = extract<63:56>(v5799)
  t481 = extract<55:48>(v5799)
  t482 = extract<47:40>(v5799)
  t483 = extract<39:32>(v5799)
  t484 = extract<31:24>(v5799)
  t485 = extract<23:16>(v5799)
  t486 = extract<15:8>(v5799)
  t487 = extract<63:56>(v5839)
  t488 = extract<55:48>(v5839)
  t489 = extract<47:40>(v5839)
  t490 = extract<39:32>(v5839)
  t491 = extract<31:24>(v5839)
  t492 = extract<23:16>(v5839)
  t493 = extract<15:8>(v5839)
  t494 = (extract<31:0>(v5928) & 0x1)
  t495 = extract<63:56>(v5989)
  t496 = extract<55:48>(v5989)
  t497 = extract<47:40>(v5989)
  t498 = extract<39:32>(v5989)
  t499 = extract<31:24>(v5989)
  t500 = extract<23:16>(v5989)
  t501 = extract<15:8>(v5989)
  t502 = extract<63:56>(v5931)
  t503 = extract<55:48>(v5931)
  t504 = extract<47:40>(v5931)
  t505 = extract<39:32>(v5931)
  t506 = extract<31:24>(v5930)
  t507 = extract<23:16>(v5930)
  t508 = extract<15:8>(v5930)
  t509 = extract<63:56>(v6612)
  t510 = extract<55:48>(v6612)
  t511 = extract<47:40>(v6612)
  t512 = extract<39:32>(v6612)
  t513 = extract<31:24>(v6612)
  t514 = extract<23:16>(v6612)
  t515 = extract<15:8>(v6612)
  t516 = extract<63:56>(v6674)
  t517 = extract<55:48>(v6674)
  t518 = extract<47:40>(v6674)
  t519 = extract<39:32>(v6674)
  t520 = extract<31:24>(v6674)
  t521 = extract<23:16>(v6674)
  t522 = extract<15:8>(v6674)
  t523 = extract<63:56>(v6794)
  t524 = extract<55:48>(v6794)
  t525 = extract<47:40>(v6794)
  t526 = extract<39:32>(v6794)
  t527 = extract<31:24>(v6794)
  t528 = extract<23:16>(v6794)
  t529 = extract<15:8>(v6794)
  t530 = extract<63:56>(v6643)
  t531 = extract<55:48>(v6643)
  t532 = extract<47:40>(v6643)
  t533 = extract<39:32>(v6643)
  t534 = extract<31:24>(v6643)
  t535 = extract<23:16>(v6643)
  t536 = extract<15:8>(v6643)
  t537 = extract<63:56>(v6901)
  t538 = extract<55:48>(v6901)
  t539 = extract<47:40>(v6901)
  t540 = extract<39:32>(v6901)
  t541 = extract<31:24>(v6901)
  t542 = extract<23:16>(v6901)
  t543 = extract<15:8>(v6901)
  t544 = extract<63:56>(v7193)
  t545 = extract<55:48>(v7193)
  t546 = extract<47:40>(v7193)
  t547 = extract<39:32>(v7193)
  t548 = extract<31:24>(v7193)
  t549 = extract<23:16>(v7193)
  t550 = extract<15:8>(v7193)
  t551 = extract<63:56>(v7312)
  t552 = extract<55:48>(v7312)
  t553 = extract<47:40>(v7312)
  t554 = extract<39:32>(v7312)
  t555 = extract<31:24>(v7312)
  t556 = extract<23:16>(v7312)
  t557 = extract<15:8>(v7312)
  t558 = extract<31:0>(v2816)
  t559 = (v7367 - 0x1f)
  t560 = (v7367 - v7359)
  t561 = (extract<31:0>(v7390) - zext<?>(v7394))
  t562 = extract<63:56>(v7724)
  t563 = extract<55:48>(v7724)
  t564 = extract<47:40>(v7724)
  t565 = extract<39:32>(v7724)
  t566 = extract<31:24>(v7724)
  t567 = extract<23:16>(v7724)
  t568 = extract<15:8>(v7724)
  t569 = extract<63:56>(v7887)
  t570 = extract<55:48>(v7887)
  t571 = extract<47:40>(v7887)
  t572 = extract<39:32>(v7887)
  t573 = extract<31:24>(v7887)
  t574 = extract<23:16>(v7887)
  t575 = extract<15:8>(v7887)
  t576 = extract<63:56>(v7900)
  t577 = extract<55:48>(v7900)
  t578 = extract<47:40>(v7900)
  t579 = extract<39:32>(v7900)
  t580 = extract<31:24>(v7900)
  t581 = extract<23:16>(v7900)
  t582 = extract<15:8>(v7900)
  t583 = extract<63:56>(v7913)
  t584 = extract<55:48>(v7913)
  t585 = extract<47:40>(v7913)
  t586 = extract<39:32>(v7913)
  t587 = extract<31:24>(v7913)
  t588 = extract<23:16>(v7913)
  t589 = extract<15:8>(v7913)
  t590 = extract<63:56>(v7078)
  t591 = extract<55:48>(v7078)
  t592 = extract<47:40>(v7078)
  t593 = extract<39:32>(v7078)
  t594 = extract<31:24>(v7078)
  t595 = extract<23:16>(v7078)
  t596 = extract<15:8>(v7078)
  t597 = extract<63:56>(v7937)
  t598 = extract<55:48>(v7937)
  t599 = extract<47:40>(v7937)
  t600 = extract<39:32>(v7937)
  t601 = extract<31:24>(v7937)
  t602 = extract<23:16>(v7937)
  t603 = extract<15:8>(v7937)
  t604 = extract<63:56>(v7258)
  t605 = extract<55:48>(v7258)
  t606 = extract<47:40>(v7258)
  t607 = extract<39:32>(v7258)
  t608 = extract<31:24>(v7258)
  t609 = extract<23:16>(v7258)
  t610 = extract<15:8>(v7258)
  t611 = extract<63:56>(v7961)
  t612 = extract<55:48>(v7961)
  t613 = extract<47:40>(v7961)
  t614 = extract<39:32>(v7961)
  t615 = extract<31:24>(v7961)
  t616 = extract<23:16>(v7961)
  t617 = extract<15:8>(v7961)
  t618 = extract<63:56>(v7447)
  t619 = extract<55:48>(v7447)
  t620 = extract<47:40>(v7447)
  t621 = extract<39:32>(v7447)
  t622 = extract<31:24>(v7447)
  t623 = extract<23:16>(v7447)
  t624 = extract<15:8>(v7447)
  t625 = extract<63:56>(v7559)
  t626 = extract<55:48>(v7559)
  t627 = extract<47:40>(v7559)
  t628 = extract<39:32>(v7559)
  t629 = extract<31:24>(v7559)
  t630 = extract<23:16>(v7559)
  t631 = extract<15:8>(v7559)
  t632 = extract<63:56>(v7629)
  t633 = extract<55:48>(v7629)
  t634 = extract<47:40>(v7629)
  t635 = extract<39:32>(v7629)
  t636 = extract<31:24>(v7629)
  t637 = extract<23:16>(v7629)
  t638 = extract<15:8>(v7629)
  t639 = extract<63:56>(v8007)
  t640 = extract<55:48>(v8007)
  t641 = extract<47:40>(v8007)
  t642 = extract<39:32>(v8007)
  t643 = extract<31:24>(v8007)
  t644 = extract<23:16>(v8007)
  t645 = extract<15:8>(v8007)
  t646 = extract<63:56>(v7803)
  t647 = extract<55:48>(v7803)
  t648 = extract<47:40>(v7803)
  t649 = extract<39:32>(v7803)
  t650 = extract<31:24>(v7803)
  t651 = extract<23:16>(v7803)
  t652 = extract<15:8>(v7803)
  t653 = (((v7877 == 0) ? 0x1 : 0x0) & 0x20)
  t654 = zext<?>(v8047)
  t655 = extract<63:56>(v8080)
  t656 = extract<55:48>(v8080)
  t657 = extract<47:40>(v8080)
  t658 = extract<39:32>(v8080)
  t659 = extract<31:24>(v8080)
  t660 = extract<23:16>(v8080)
  t661 = extract<15:8>(v8080)
  t662 = extract<63:56>(v8113)
  t663 = extract<55:48>(v8113)
  t664 = extract<47:40>(v8113)
  t665 = extract<39:32>(v8113)
  t666 = extract<31:24>(v8113)
  t667 = extract<23:16>(v8113)
  t668 = extract<15:8>(v8113)
  t669 = extract<63:56>(v8243)
  t670 = extract<55:48>(v8243)
  t671 = extract<47:40>(v8243)
  t672 = extract<39:32>(v8243)
  t673 = extract<31:24>(v8243)
  t674 = extract<23:16>(v8243)
  t675 = extract<15:8>(v8243)
  t676 = extract<63:56>(v8262)
  t677 = extract<55:48>(v8262)
  t678 = extract<47:40>(v8262)
  t679 = extract<39:32>(v8262)
  t680 = extract<31:24>(v8262)
  t681 = extract<23:16>(v8262)
  t682 = extract<15:8>(v8262)
  t683 = extract<63:56>(v8515)
  t684 = extract<55:48>(v8515)
  t685 = extract<47:40>(v8515)
  t686 = extract<39:32>(v8515)
  t687 = extract<31:24>(v8515)
  t688 = extract<23:16>(v8515)
  t689 = extract<15:8>(v8515)
  t690 = extract<63:56>(v8519)
  t691 = extract<55:48>(v8519)
  t692 = extract<47:40>(v8519)
  t693 = extract<39:32>(v8519)
  t694 = extract<31:24>(v8519)
  t695 = extract<23:16>(v8519)
  t696 = extract<15:8>(v8519)
  t697 = extract<63:56>(v8539)
  t698 = extract<55:48>(v8539)
  t699 = extract<47:40>(v8539)
  t700 = extract<39:32>(v8539)
  t701 = extract<31:24>(v8539)
  t702 = extract<23:16>(v8539)
  t703 = extract<15:8>(v8539)
  t704 = extract<63:56>(v8529)
  t705 = extract<55:48>(v8529)
  t706 = extract<47:40>(v8529)
  t707 = extract<39:32>(v8529)
  t708 = extract<31:24>(v8529)
  t709 = extract<23:16>(v8529)
  t710 = extract<15:8>(v8529)
  t711 = extract<63:56>(v8535)
  t712 = extract<55:48>(v8535)
  t713 = extract<47:40>(v8535)
  t714 = extract<39:32>(v8535)
  t715 = extract<31:24>(v8535)
  t716 = extract<23:16>(v8535)
  t717 = extract<15:8>(v8535)
  t718 = extract<63:56>(v8493)
  t719 = extract<55:48>(v8493)
  t720 = extract<47:40>(v8493)
  t721 = extract<39:32>(v8493)
  t722 = extract<31:24>(v8493)
  t723 = extract<23:16>(v8493)
  t724 = extract<15:8>(v8493)
  t725 = extract<63:56>(v8549)
  t726 = extract<55:48>(v8549)
  t727 = extract<47:40>(v8549)
  t728 = extract<39:32>(v8549)
  t729 = extract<31:24>(v8549)
  t730 = extract<23:16>(v8549)
  t731 = extract<15:8>(v8549)
  t732 = extract<63:56>(v8527)
  t733 = extract<55:48>(v8527)
  t734 = extract<47:40>(v8527)
  t735 = extract<39:32>(v8527)
  t736 = extract<31:24>(v8527)
  t737 = extract<23:16>(v8527)
  t738 = extract<15:8>(v8527)
  t739 = extract<63:56>(v8834)
  t740 = extract<55:48>(v8834)
  t741 = extract<47:40>(v8834)
  t742 = extract<39:32>(v8834)
  t743 = extract<31:24>(v8834)
  t744 = extract<23:16>(v8834)
  t745 = extract<15:8>(v8834)
  t746 = extract<63:56>(v8679)
  t747 = extract<55:48>(v8679)
  t748 = extract<47:40>(v8679)
  t749 = extract<39:32>(v8679)
  t750 = extract<31:24>(v8679)
  t751 = extract<23:16>(v8679)
  t752 = extract<15:8>(v8679)
  t753 = extract<63:56>(v8776)
  t754 = extract<55:48>(v8776)
  t755 = extract<47:40>(v8776)
  t756 = extract<39:32>(v8776)
  t757 = extract<31:24>(v8776)
  t758 = extract<23:16>(v8776)
  t759 = extract<15:8>(v8776)
  t760 = extract<63:56>(v17303)
  t761 = extract<55:48>(v17303)
  t762 = extract<47:40>(v17303)
  t763 = extract<39:32>(v17303)
  t764 = extract<31:24>(v17303)
  t765 = extract<23:16>(v17303)
  t766 = extract<15:8>(v17303)
  t767 = extract<63:56>(v8677)
  t768 = extract<55:48>(v8677)
  t769 = extract<47:40>(v8677)
  t770 = extract<39:32>(v8677)
  t771 = extract<31:24>(v8677)
  t772 = extract<23:16>(v8677)
  t773 = extract<15:8>(v8677)
  t774 = extract<63:56>(v8760)
  t775 = extract<55:48>(v8760)
  t776 = extract<47:40>(v8760)
  t777 = extract<39:32>(v8760)
  t778 = extract<31:24>(v8760)
  t779 = extract<23:16>(v8760)
  t780 = extract<15:8>(v8760)
  t781 = extract<63:56>(v17305)
  t782 = extract<55:48>(v17305)
  t783 = extract<47:40>(v17305)
  t784 = extract<39:32>(v17305)
  t785 = extract<31:24>(v17305)
  t786 = extract<23:16>(v17305)
  t787 = extract<15:8>(v17305)
  t788 = extract<63:56>(v8753)
  t789 = extract<55:48>(v8753)
  t790 = extract<47:40>(v8753)
  t791 = extract<39:32>(v8753)
  t792 = extract<31:24>(v8753)
  t793 = extract<23:16>(v8753)
  t794 = extract<15:8>(v8753)
  t795 = extract<63:56>((v8679 + 0x1))
  t796 = extract<55:48>((v8679 + 0x1))
  t797 = extract<47:40>((v8679 + 0x1))
  t798 = extract<39:32>((v8679 + 0x1))
  t799 = extract<31:24>((v8679 + 0x1))
  t800 = extract<23:16>((v8679 + 0x1))
  t801 = extract<15:8>((v8679 + 0x1))
  t802 = extract<63:56>((v8776 - 0x1))
  t803 = extract<55:48>((v8776 - 0x1))
  t804 = extract<47:40>((v8776 - 0x1))
  t805 = extract<39:32>((v8776 - 0x1))
  t806 = extract<31:24>((v8776 - 0x1))
  t807 = extract<23:16>((v8776 - 0x1))
  t808 = extract<15:8>((v8776 - 0x1))
  t809 = (v8776 - 0x1)
  t810 = extract<63:56>(((v8679 + 0x1) + 0x1))
  t811 = extract<55:48>(((v8679 + 0x1) + 0x1))
  t812 = extract<47:40>(((v8679 + 0x1) + 0x1))
  t813 = extract<39:32>(((v8679 + 0x1) + 0x1))
  t814 = extract<31:24>(((v8679 + 0x1) + 0x1))
  t815 = extract<23:16>(((v8679 + 0x1) + 0x1))
  t816 = extract<15:8>(((v8679 + 0x1) + 0x1))
  t817 = ((v8679 + 0x1) + 0x1)
  t818 = extract<63:56>(((v8776 - 0x1) - 0x1))
  t819 = extract<55:48>(((v8776 - 0x1) - 0x1))
  t820 = extract<47:40>(((v8776 - 0x1) - 0x1))
  t821 = extract<39:32>(((v8776 - 0x1) - 0x1))
  t822 = extract<31:24>(((v8776 - 0x1) - 0x1))
  t823 = extract<23:16>(((v8776 - 0x1) - 0x1))
  t824 = extract<15:8>(((v8776 - 0x1) - 0x1))
  t825 = ((v8776 - 0x1) - 0x1)
  t826 = (extract<31:0>(v20789) * 0xe1efbf2b)
  t827 = (v20845 ^ 0xc8fd4c58)
  t828 = (0x100000 - v20850)
  t829 = (extract<31:0>(v20789) * 0x4e)
  t830 = (0x2 - (extract<7:0>(v20869) ^ 0xa5))
  t831 = extract<63:56>(v20870)
  t832 = extract<55:48>(v20870)
  t833 = extract<47:40>(v20870)
  t834 = extract<39:32>(v20870)
  t835 = extract<31:24>(v20869)
  t836 = extract<23:16>(v20869)
  t837 = extract<15:8>(v20869)
  t838 = extract<63:56>(v21014)
  t839 = extract<55:48>(v21014)
  t840 = extract<47:40>(v21014)
  t841 = extract<39:32>(v21014)
  t842 = extract<31:24>(v21014)
  t843 = extract<23:16>(v21014)
  t844 = extract<15:8>(v21014)
  t845 = extract<63:56>(v20851)
  t846 = extract<55:48>(v20851)
  t847 = extract<47:40>(v20851)
  t848 = extract<39:32>(v20851)
  t849 = extract<31:24>(v20850)
  t850 = extract<23:16>(v20850)
  t851 = extract<15:8>(v20850)
  t852 = extract<63:56>(v20804)
  t853 = extract<55:48>(v20804)
  t854 = extract<47:40>(v20804)
  t855 = extract<39:32>(v20804)
  t856 = extract<31:24>(v20804)
  t857 = extract<23:16>(v20804)
  t858 = extract<15:8>(v20804)
  t859 = extract<63:56>(v20801)
  t860 = extract<55:48>(v20801)
  t861 = extract<47:40>(v20801)
  t862 = extract<39:32>(v20801)
  t863 = extract<31:24>(v20801)
  t864 = extract<23:16>(v20801)
  t865 = extract<15:8>(v20801)
  t866 = extract<63:56>(v20798)
  t867 = extract<55:48>(v20798)
  t868 = extract<47:40>(v20798)
  t869 = extract<39:32>(v20798)
  t870 = extract<31:24>(v20798)
  t871 = extract<23:16>(v20798)
  t872 = extract<15:8>(v20798)
  t873 = extract<63:56>(v20795)
  t874 = extract<55:48>(v20795)
  t875 = extract<47:40>(v20795)
  t876 = extract<39:32>(v20795)
  t877 = extract<31:24>(v20795)
  t878 = extract<23:16>(v20795)
  t879 = extract<15:8>(v20795)
  t880 = extract<63:56>(v20792)
  t881 = extract<55:48>(v20792)
  t882 = extract<47:40>(v20792)
  t883 = extract<39:32>(v20792)
  t884 = extract<31:24>(v20792)
  t885 = extract<23:16>(v20792)
  t886 = extract<15:8>(v20792)
  t887 = extract<63:56>(v20789)
  t888 = extract<55:48>(v20789)
  t889 = extract<47:40>(v20789)
  t890 = extract<39:32>(v20789)
  t891 = extract<31:24>(v20789)
  t892 = extract<23:16>(v20789)
  t893 = extract<15:8>(v20789)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e630fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f1d50d: mov rbp, rsp
    rbp = v2770;

    // 0x180f1d51e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f1d529: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f1d535: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180f1d55c: mov rdx, rcx
    rdx = v2857;

    // 0x180f1d563: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180f1d59d: mov rcx, rdx
    rcx = v2927;

    // 0x180f1d5a3: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d5b9: imul r8, rax
    r8 = v2951;

    // 0x180f1d5c3: mov r8, r12
    r8 = v2673;

    // 0x180f1d5c6: mov r11, qword ptr [r12 + 0x38]
    r11 = v2050;

    // 0x180f1d5cf: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180f1d5db: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180f1d5e7: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180f1d5f3: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180f1d602: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x180f1d611: mov rdi, qword ptr [r8 + 0xc8]
    rdi = v2051;

    // 0x180f1d61f: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2247;

    // 0x180f1d63b: mov r9, qword ptr [r8 + 0x120]
    r9 = v2058;

    // 0x180f1d642: mov rdi, qword ptr [r8 + 0x170]
    rdi = v2411;

    // 0x180f1d650: mov r8, qword ptr [r8 + 0x178]
    r8 = v2057;

    // 0x180f1d676: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d689: imul r8, rax
    r8 = v3162;

    // 0x180f1d6ae: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d6c1: imul r8, rax
    r8 = v3224;

    // 0x180f1d6e6: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d6f9: imul r8, rax
    r8 = v3286;

    // 0x180f1d71e: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d731: imul r8, rax
    r8 = v3348;

    // 0x180f1d749: mov r12, r9
    r12 = v3100;

    // 0x180f1d760: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d773: imul r8, rax
    r8 = v3423;

    // 0x180f1d787: mov r8, qword ptr [rbp - 0x90]
    r8 = v2816;

    // 0x180f1d79f: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d7b2: imul r8, rax
    r8 = v3487;

    // 0x180f1d7d7: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d801: imul r8, rax
    r8 = v3549;

    // 0x180f1d816: mov rdi, rcx
    rdi = v2931;

    // 0x180f1d853: imul r8, rax
    r8 = v3622;

    // 0x180f1d86f: mov r8, rdx
    r8 = v2927;

    // 0x180f1d882: imul r9, rax
    r9 = v3711;

    // 0x180f1d8a4: mov rdi, rbx
    rdi = v2872;

    // 0x180f1d8ca: mov r14, qword ptr [rbp - 0x10]
    r14 = v2891;

    // 0x180f1d8ce: imul rax, r14
    rax = v3773;

    // 0x180f1d903: mov r11, qword ptr [rbp - 0x78]
    r11 = v3115;

    // 0x180f1d907: add r8, r11
    r8 = t1;

    // 0x180f1d90a: sub r8, rsi
    r8 = t2;

    // 0x180f1d917: add r9, r8
    r9 = t3;

    // 0x180f1d91a: mov r13, qword ptr [rbp - 0x18]
    r13 = v2857;

    // 0x180f1d91e: imul r9, r13
    r9 = v3871;

    // 0x180f1d92f: add r8, r9
    r8 = t4;

    // 0x180f1d935: imul rdi, r13
    rdi = v3814;

    // 0x180f1d973: add r8, r11
    r8 = t5;

    // 0x180f1d976: sub rdx, r8
    rdx = t6;

    // 0x180f1d983: add rdi, rdx
    rdi = t7;

    // 0x180f1d986: imul rdi, rax
    rdi = v4002;

    // 0x180f1d997: mov r9, rbx
    r9 = v2872;

    // 0x180f1d99a: sub r9, r8
    r9 = t8;

    // 0x180f1d99d: add rdx, r9
    rdx = t9;

    // 0x180f1d9a0: sub rdx, rdi
    rdx = t10;

    // 0x180f1d9ad: add r11, rdx
    r11 = t11;

    // 0x180f1d9bd: add rdx, r9
    rdx = t12;

    // 0x180f1d9c0: imul r11, r14
    r11 = v4051;

    // 0x180f1d9c4: sub rdx, rdi
    rdx = t13;

    // 0x180f1d9c7: sub rdx, r11
    rdx = t14;

    // 0x180f1d9d4: add r9, rdx
    r9 = t15;

    // 0x180f1d9d7: add rdi, r8
    rdi = t16;

    // 0x180f1d9da: add rdi, r11
    rdi = t17;

    // 0x180f1d9dd: imul r9, r13
    r9 = v4098;

    // 0x180f1d9e1: add rdi, r9
    rdi = t18;

    // 0x180f1da39: imul r8, r14
    r8 = v4153;

    // 0x180f1da3d: xor r11, r12
    r11 = t19;

    // 0x180f1da47: mov rsi, r11
    rsi = v4214;

    // 0x180f1da4a: and rsi, r9
    rsi = t20;

    // 0x180f1da54: sub rsi, rdx
    rsi = t21;

    // 0x180f1da57: sub rsi, r8
    rsi = t22;

    // 0x180f1da64: add r9, rsi
    r9 = t23;

    // 0x180f1da77: imul r9, r13
    r9 = v4270;

    // 0x180f1da7b: add rdx, r9
    rdx = t24;

    // 0x180f1da99: mov rdx, rcx
    rdx = v2931;

    // 0x180f1daac: imul rsi, rax
    rsi = v4342;

    // 0x180f1dac7: mov rdx, rcx
    rdx = v2931;

    // 0x180f1dada: imul rsi, rax
    rsi = v4402;

    // 0x180f1daf1: mov rdx, rcx
    rdx = v2931;

    // 0x180f1db04: imul rsi, rax
    rsi = v4451;

    // 0x180f1db1f: mov rdx, rcx
    rdx = v2931;

    // 0x180f1db32: imul rsi, rax
    rsi = v4511;

    // 0x180f1db4d: mov rdx, rcx
    rdx = v2931;

    // 0x180f1db60: imul rsi, rax
    rsi = v4571;

    // 0x180f1db7b: mov rdx, rcx
    rdx = v2931;

    // 0x180f1db8e: imul rsi, rax
    rsi = v4631;

    // 0x180f1dbc0: imul rdx, rax
    rdx = v4700;

    // 0x180f1dbdb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3048;

    // 0x180f1dbe2: mov rsi, rdi
    rsi = v4741;

    // 0x180f1dbe5: xor rsi, rdx
    rsi = t25;

    // 0x180f1dbe8: imul rsi, rdx
    rsi = t26;

    // 0x180f1dbec: mov rcx, rsi
    rcx = v4752;

    // 0x180f1dbef: shr rcx, 0x3c
    rcx = t27;

    // 0x180f1dbf3: mov rbx, rsi
    rbx = v4752;

    // 0x180f1dbf6: shr rbx, 0x20
    rbx = t28;

    // 0x180f1dbfa: shr rbx, cl
    rbx = t29;

    // 0x180f1dbfd: xor rbx, rsi
    rbx = t30;

    // 0x180f1dc0a: mov r14, rdi
    r14 = v4741;

    // 0x180f1dc0d: xor r14, r9
    r14 = t31;

    // 0x180f1dc10: imul r14, r9
    r14 = t32;

    // 0x180f1dc14: mov rcx, r14
    rcx = v4799;

    // 0x180f1dc17: shr rcx, 0x3c
    rcx = t33;

    // 0x180f1dc1b: mov rsi, r14
    rsi = v4799;

    // 0x180f1dc1e: shr rsi, 0x20
    rsi = t34;

    // 0x180f1dc22: shr rsi, cl
    rsi = t35;

    // 0x180f1dc25: imul rbx, rdx
    rbx = t36;

    // 0x180f1dc29: xor rsi, r14
    rsi = t37;

    // 0x180f1dc2c: imul rsi, r9
    rsi = t38;

    // 0x180f1dc30: xor rbx, rsi
    rbx = t39;

    // 0x180f1dc3d: mov r14, rdi
    r14 = v4741;

    // 0x180f1dc40: xor r14, rdx
    r14 = t40;

    // 0x180f1dc43: imul r14, rdx
    r14 = t41;

    // 0x180f1dc47: mov rcx, r14
    rcx = v4861;

    // 0x180f1dc4a: shr rcx, 0x3c
    rcx = t42;

    // 0x180f1dc4e: mov r15, r14
    r15 = v4861;

    // 0x180f1dc51: shr r15, 0x20
    r15 = t43;

    // 0x180f1dc55: shr r15, cl
    r15 = t44;

    // 0x180f1dc62: add r9, rbx
    r9 = t45;

    // 0x180f1dc65: xor r15, r14
    r15 = t46;

    // 0x180f1dc68: imul r15, rdx
    r15 = t47;

    // 0x180f1dc6c: xor r15, rsi
    r15 = t48;

    // 0x180f1dc79: xor rbx, r15
    rbx = t49;

    // 0x180f1dc86: mov r14, rdi
    r14 = v4741;

    // 0x180f1dc89: xor r14, rdx
    r14 = t50;

    // 0x180f1dc8c: imul r14, rdx
    r14 = t51;

    // 0x180f1dc90: mov rcx, r14
    rcx = v4938;

    // 0x180f1dc93: shr rcx, 0x3c
    rcx = t52;

    // 0x180f1dc97: mov r15, r14
    r15 = v4938;

    // 0x180f1dc9a: shr r15, 0x20
    r15 = t53;

    // 0x180f1dc9e: shr r15, cl
    r15 = t54;

    // 0x180f1dca1: xor r15, r14
    r15 = t55;

    // 0x180f1dca4: imul r15, rdx
    r15 = t56;

    // 0x180f1dca8: xor r15, rsi
    r15 = t57;

    // 0x180f1dcb5: xor rcx, r15
    rcx = t58;

    // 0x180f1dcba: or rcx, rbx
    rcx = t59;

    // 0x180f1dcbd: sete dl
    rdx = t60;

    // 0x180f1dcca: mov r14, rdi
    r14 = v4741;

    // 0x180f1dccd: xor r14, rbx
    r14 = t61;

    // 0x180f1dcd0: imul r14, rbx
    r14 = t62;

    // 0x180f1dcd4: mov rcx, r14
    rcx = v5021;

    // 0x180f1dcd7: shr rcx, 0x3c
    rcx = t63;

    // 0x180f1dcdb: mov r15, r14
    r15 = v5021;

    // 0x180f1dcde: shr r15, 0x20
    r15 = t64;

    // 0x180f1dce2: shr r15, cl
    r15 = t65;

    // 0x180f1dce5: xor r15, r14
    r15 = t66;

    // 0x180f1dce8: imul r15, rbx
    r15 = t67;

    // 0x180f1dcec: xor r15, rsi
    r15 = t68;

    // 0x180f1dd01: sete cl
    rcx = t69;

    // 0x180f1dd04: and ecx, edx
    rcx = t70;

    // 0x180f1dd06: imul rcx, r9
    rcx = t71;

    // 0x180f1dd0a: mov rdi, rcx
    rdi = v5090;

    // 0x180f1dd17: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3102;

    // 0x180f1dd1e: mov rbx, r11
    rbx = v5098;

    // 0x180f1dd21: xor rbx, rdx
    rbx = v5096;

    // 0x180f1dd28: mov rcx, rbx
    rcx = v5109;

    // 0x180f1dd2f: mov r9, rbx
    r9 = v5109;

    // 0x180f1dd43: mov r15, r11
    r15 = v5098;

    // 0x180f1dd46: xor r15, r14
    r15 = v5138;

    // 0x180f1dd4d: mov rcx, r15
    rcx = v5149;

    // 0x180f1dd54: mov rsi, r15
    rsi = v5149;

    // 0x180f1dd5b: shr rsi, cl
    rsi = v5164;

    // 0x180f1dd86: mov rbx, r11
    rbx = v5098;

    // 0x180f1dd89: xor rbx, r9
    rbx = v5216;

    // 0x180f1dd90: mov rcx, rbx
    rcx = v5227;

    // 0x180f1dd97: mov r14, rbx
    r14 = v5227;

    // 0x180f1ddc4: mov r12, r10
    r12 = v2829;

    // 0x180f1dddf: sub r9, rdi
    r9 = t72;

    // 0x180f1dde2: add r9, 0x4c6a0
    r9 = t73;

    // 0x180f1dde9: imul r9, r8
    r9 = v5339;

    // 0x180f1ddfd: mov r14, r11
    r14 = v5098;

    // 0x180f1de00: xor r14, rbx
    r14 = v5360;

    // 0x180f1de07: mov rcx, r14
    rcx = v5371;

    // 0x180f1de0e: mov r15, r14
    r15 = v5371;

    // 0x180f1de36: mov r8, rdx
    r8 = v5442;

    // 0x180f1de46: mov rbx, r11
    rbx = v5098;

    // 0x180f1de49: xor rbx, rdx
    rbx = v5448;

    // 0x180f1de50: mov rcx, rbx
    rcx = v5459;

    // 0x180f1de57: mov r14, rbx
    r14 = v5459;

    // 0x180f1de72: add r9, rdi
    r9 = t74;

    // 0x180f1de75: sub r14, r9
    r14 = t75;

    // 0x180f1de82: add r10, r14
    r10 = t76;

    // 0x180f1de8f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3022;

    // 0x180f1de93: mov rbx, rdx
    rbx = v5552;

    // 0x180f1de96: xor rbx, rax
    rbx = t77;

    // 0x180f1de99: imul rbx, rax
    rbx = t78;

    // 0x180f1de9d: mov rcx, rbx
    rcx = v5563;

    // 0x180f1dea0: shr rcx, 0x3c
    rcx = t79;

    // 0x180f1dea4: mov rsi, rbx
    rsi = v5563;

    // 0x180f1dea7: shr rsi, 0x20
    rsi = t80;

    // 0x180f1deab: shr rsi, cl
    rsi = t81;

    // 0x180f1deb2: add r10, r9
    r10 = v5524;

    // 0x180f1deb5: xor rsi, rbx
    rsi = t82;

    // 0x180f1deb8: imul rsi, rax
    rsi = t83;

    // 0x180f1dec6: mov rbx, rdx
    rbx = v5552;

    // 0x180f1dec9: xor rbx, rax
    rbx = t84;

    // 0x180f1decc: imul rbx, rax
    rbx = t85;

    // 0x180f1ded0: mov rcx, rbx
    rcx = v5626;

    // 0x180f1ded3: shr rcx, 0x3c
    rcx = t86;

    // 0x180f1ded7: mov r9, rbx
    r9 = v5626;

    // 0x180f1deda: shr r9, 0x20
    r9 = t87;

    // 0x180f1dede: shr r9, cl
    r9 = t88;

    // 0x180f1dee1: xor r9, rbx
    r9 = t89;

    // 0x180f1dee4: imul r9, rax
    r9 = t90;

    // 0x180f1dee8: xor r9, rsi
    r9 = t91;

    // 0x180f1def5: mov r14, rdx
    r14 = v5552;

    // 0x180f1def8: mov rdi, rdx
    rdi = v5552;

    // 0x180f1defb: xor r14, rbx
    r14 = t92;

    // 0x180f1defe: imul r14, rbx
    r14 = t93;

    // 0x180f1df02: mov rcx, r14
    rcx = v5686;

    // 0x180f1df05: shr rcx, 0x3c
    rcx = t94;

    // 0x180f1df09: mov rax, r14
    rax = v5686;

    // 0x180f1df0c: shr rax, 0x20
    rax = t95;

    // 0x180f1df10: shr rax, cl
    rax = t96;

    // 0x180f1df1d: xor rcx, r9
    rcx = t97;

    // 0x180f1df20: mov rdx, rcx
    rdx = v5717;

    // 0x180f1df2a: xor rax, r14
    rax = t98;

    // 0x180f1df2d: imul rax, rbx
    rax = t99;

    // 0x180f1df31: xor rax, rsi
    rax = t100;

    // 0x180f1df3e: mov rbx, rdi
    rbx = v5677;

    // 0x180f1df41: mov r15, rdi
    r15 = v5677;

    // 0x180f1df44: xor rbx, r9
    rbx = t101;

    // 0x180f1df47: imul rbx, r9
    rbx = t102;

    // 0x180f1df4b: mov rcx, rbx
    rcx = v5768;

    // 0x180f1df4e: shr rcx, 0x3c
    rcx = t103;

    // 0x180f1df52: mov r14, rbx
    r14 = v5768;

    // 0x180f1df55: shr r14, 0x20
    r14 = t104;

    // 0x180f1df59: shr r14, cl
    r14 = t105;

    // 0x180f1df66: xor rcx, rax
    rcx = t106;

    // 0x180f1df69: mov rdi, rcx
    rdi = v5799;

    // 0x180f1df73: xor r14, rbx
    r14 = t107;

    // 0x180f1df76: imul r14, r9
    r14 = t108;

    // 0x180f1df7a: xor r14, rsi
    r14 = t109;

    // 0x180f1df87: xor rax, r14
    rax = t110;

    // 0x180f1df8a: mov r9, rax
    r9 = v5839;

    // 0x180f1df94: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2891;

    // 0x180f1df9d: mov rbx, r12
    rbx = v5298;

    // 0x180f1dfae: sub r8, r10
    r8 = t111;

    // 0x180f1dfbb: imul r8, rax
    r8 = v5885;

    // 0x180f1dfbf: mov rax, rdi
    rax = v5806;

    // 0x180f1dfc2: or rax, rdx
    rax = t112;

    // 0x180f1dfc5: or rax, r9
    rax = t113;

    // 0x180f1dfce: sete r14b
    r14 = t114;

    // 0x180f1dfd2: and r14d, ecx
    r14 = t115;

    // 0x180f1dfdf: mov r9, r15
    r9 = v5759;

    // 0x180f1dfe2: xor r9, rax
    r9 = t116;

    // 0x180f1dfe5: imul r9, rax
    r9 = t117;

    // 0x180f1dfe9: mov rcx, r9
    rcx = v5949;

    // 0x180f1dfec: shr rcx, 0x3c
    rcx = t118;

    // 0x180f1dff0: mov rdx, r9
    rdx = v5949;

    // 0x180f1dff3: shr rdx, 0x20
    rdx = t119;

    // 0x180f1dff7: shr rdx, cl
    rdx = t120;

    // 0x180f1dffa: xor rdx, r9
    rdx = t121;

    // 0x180f1dffd: imul rdx, rax
    rdx = t122;

    // 0x180f1e001: xor rdx, rsi
    rdx = t123;

    // 0x180f1e00b: mov rax, rdx
    rax = v5989;

    // 0x180f1e00e: sub rax, r10
    rax = t124;

    // 0x180f1e011: sub rax, r8
    rax = t125;

    // 0x180f1e01e: add rdi, rax
    rdi = t126;

    // 0x180f1e02b: mov r9, r11
    r9 = v5098;

    // 0x180f1e02e: xor r9, rdx
    r9 = v6035;

    // 0x180f1e035: mov rcx, r9
    rcx = v6046;

    // 0x180f1e03c: mov r15, r9
    r15 = v6046;

    // 0x180f1e053: mov rax, r11
    rax = v5098;

    // 0x180f1e056: xor rax, r12
    rax = v6082;

    // 0x180f1e05d: mov rcx, rax
    rcx = v6093;

    // 0x180f1e064: mov r9, rax
    r9 = v6093;

    // 0x180f1e086: mov rdx, r11
    rdx = v5098;

    // 0x180f1e089: xor rdx, rax
    rdx = v6144;

    // 0x180f1e090: mov rcx, rdx
    rcx = v6155;

    // 0x180f1e097: mov r12, rdx
    r12 = v6155;

    // 0x180f1e0cc: imul rdi, r14
    rdi = t127;

    // 0x180f1e0d2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2857;

    // 0x180f1e0d9: lea r9, [r8 + rdi]
    r9 = t128;

    // 0x180f1e0dd: add r9, r10
    r9 = t129;

    // 0x180f1e0ea: sub r12, r9
    r12 = t130;

    // 0x180f1e0f4: imul r12, rdx
    r12 = v6258;

    // 0x180f1e10b: mov rdx, r11
    rdx = v5098;

    // 0x180f1e10e: xor rdx, rsi
    rdx = v6299;

    // 0x180f1e115: mov rcx, rdx
    rcx = v6310;

    // 0x180f1e11c: mov rax, rdx
    rax = v6310;

    // 0x180f1e147: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4362;

    // 0x180f1e14b: mov rax, qword ptr [rax + rcx]
    rax = v3640;

    // 0x180f1e160: mov r13, qword ptr [rax + r13]
    r13 = v3640;

    // 0x180f1e16e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4471;

    // 0x180f1e172: mov rax, qword ptr [rax + rcx]
    rax = v3640;

    // 0x180f1e187: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4531;

    // 0x180f1e18b: mov rax, qword ptr [rax + rcx]
    rax = v3640;

    // 0x180f1e19d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4591;

    // 0x180f1e1a1: mov rax, qword ptr [rax + rcx]
    rax = v3640;

    // 0x180f1e1b6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4662;

    // 0x180f1e1ba: mov rax, qword ptr [rax + rcx]
    rax = v3640;

    // 0x180f1e1cf: mov rbx, rcx
    rbx = v6462;

    // 0x180f1e1dc: xor r11, rax
    r11 = v6471;

    // 0x180f1e1e3: mov rcx, r11
    rcx = v6480;

    // 0x180f1e1ea: mov rsi, r11
    rsi = v6480;

    // 0x180f1e1fe: sub rsi, r10
    rsi = t131;

    // 0x180f1e201: sub rsi, r8
    rsi = t132;

    // 0x180f1e204: sub rsi, rdi
    rsi = t133;

    // 0x180f1e207: sub rsi, r12
    rsi = t134;

    // 0x180f1e214: add rax, rsi
    rax = t135;

    // 0x180f1e217: add r9, qword ptr [rbp - 0xc0]
    r9 = t136;

    // 0x180f1e21e: add r9, r12
    r9 = t137;

    // 0x180f1e22b: add rcx, r9
    rcx = t138;

    // 0x180f1e232: mov r15, rbx
    r15 = v6469;

    // 0x180f1e239: add rcx, rax
    rcx = v6587;

    // 0x180f1e240: mov r9, qword ptr [rbp - 0x90]
    r9 = v2816;

    // 0x180f1e247: mov rax, r9
    rax = v6631;

    // 0x180f1e24a: sub rax, r13
    rax = t139;

    // 0x180f1e24d: or r14, qword ptr [rbp - 0x98]
    r14 = t140;

    // 0x180f1e254: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5300;

    // 0x180f1e258: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5488;

    // 0x180f1e25c: or rdi, rbx
    rdi = v6650;

    // 0x180f1e266: mov rdx, r14
    rdx = v6643;

    // 0x180f1e269: or rdx, rdi
    rdx = t141;

    // 0x180f1e273: imul rax, rdx
    rax = t142;

    // 0x180f1e277: mov r12, qword ptr [rbp - 0x68]
    r12 = v5298;

    // 0x180f1e284: shr r9, cl
    r9 = t143;

    // 0x180f1e2a1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2983;

    // 0x180f1e2a5: add rdi, rcx
    rdi = t144;

    // 0x180f1e2a8: add rcx, r9
    rcx = t145;

    // 0x180f1e2ab: sub r9, r13
    r9 = t146;

    // 0x180f1e2ae: sub r9, rax
    r9 = t147;

    // 0x180f1e2b1: or r15, qword ptr [rbp - 0x10]
    r15 = v6266;

    // 0x180f1e2b5: imul r9, r15
    r9 = v6767;

    // 0x180f1e2b9: add r9, rax
    r9 = t148;

    // 0x180f1e2bc: add r9, r13
    r9 = t149;

    // 0x180f1e2ce: or rax, qword ptr [rbp - 0x58]
    rax = v3952;

    // 0x180f1e2d2: or rax, rbx
    rax = v6652;

    // 0x180f1e2d5: or rax, r14
    rax = v6643;

    // 0x180f1e2dc: mov rsi, rdi
    rsi = v6743;

    // 0x180f1e2df: imul rsi, rax
    rsi = t150;

    // 0x180f1e2e3: sub rcx, rsi
    rcx = t151;

    // 0x180f1e2e6: add rsi, rdx
    rsi = t152;

    // 0x180f1e2f3: add rdx, rsi
    rdx = t153;

    // 0x180f1e2f6: imul rcx, r15
    rcx = v6871;

    // 0x180f1e2fa: add rdx, rcx
    rdx = t154;

    // 0x180f1e332: mov r8, qword ptr [rbp - 0x78]
    r8 = v3115;

    // 0x180f1e336: add r11, r8
    r11 = t155;

    // 0x180f1e339: add r11, rcx
    r11 = t156;

    // 0x180f1e346: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3009;

    // 0x180f1e34d: imul rcx, rsi
    rcx = t157;

    // 0x180f1e35b: mov rdi, rsi
    rdi = v6970;

    // 0x180f1e35e: imul rdi, rdx
    rdi = t158;

    // 0x180f1e362: add r8, r9
    r8 = t159;

    // 0x180f1e365: add r8, rdi
    r8 = t160;

    // 0x180f1e368: imul r8, qword ptr [rbp - 0x28]
    r8 = v6992;

    // 0x180f1e36d: add rcx, r8
    rcx = t161;

    // 0x180f1e373: imul rdx, rsi
    rdx = t162;

    // 0x180f1e377: sub rdx, r8
    rdx = t163;

    // 0x180f1e37a: add rdi, r11
    rdi = t164;

    // 0x180f1e37d: sub rdi, r8
    rdi = t165;

    // 0x180f1e380: or rbx, r14
    rbx = v6643;

    // 0x180f1e383: imul rdx, rbx
    rdx = t166;

    // 0x180f1e387: add rcx, rdx
    rcx = t167;

    // 0x180f1e38a: sub rdi, rdx
    rdi = t168;

    // 0x180f1e38d: imul rdi, r15
    rdi = v7066;

    // 0x180f1e391: add rdi, rcx
    rdi = t169;

    // 0x180f1e3a1: mov r13, qword ptr [rbp - 0x158]
    r13 = v3087;

    // 0x180f1e3b8: mov r8, qword ptr [rbp - 0x30]
    r8 = v3022;

    // 0x180f1e3bc: add r8, r10
    r8 = t170;

    // 0x180f1e3bf: imul r8, rax
    r8 = t171;

    // 0x180f1e3cc: mov r14, qword ptr [rbp - 0x130]
    r14 = v4214;

    // 0x180f1e3d3: shr r14, cl
    r14 = t172;

    // 0x180f1e3d6: add r14, r10
    r14 = t173;

    // 0x180f1e3e6: sub r14, r8
    r14 = t174;

    // 0x180f1e3e9: imul r14, r15
    r14 = v7173;

    // 0x180f1e3ed: add r8, rax
    r8 = t175;

    // 0x180f1e3f0: add r8, r14
    r8 = t176;

    // 0x180f1e3f7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3035;

    // 0x180f1e3fe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6443;

    // 0x180f1e402: sub rdx, rcx
    rdx = t177;

    // 0x180f1e405: mov r12, qword ptr [rbp - 0xd0]
    r12 = v6674;

    // 0x180f1e40c: imul rdx, r12
    rdx = t178;

    // 0x180f1e410: sub r11, rcx
    r11 = t179;

    // 0x180f1e413: add rcx, rdx
    rcx = t180;

    // 0x180f1e416: sub r11, rdx
    r11 = t181;

    // 0x180f1e419: imul r11, r15
    r11 = v7246;

    // 0x180f1e41d: add r11, rcx
    r11 = t182;

    // 0x180f1e420: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3048;

    // 0x180f1e427: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6426;

    // 0x180f1e42e: sub rdx, rcx
    rdx = t183;

    // 0x180f1e431: imul rdx, r12
    rdx = t184;

    // 0x180f1e435: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4172;

    // 0x180f1e43c: add rcx, rdx
    rcx = t185;

    // 0x180f1e43f: sub rsi, rdx
    rsi = t186;

    // 0x180f1e442: imul rsi, r15
    rsi = v7300;

    // 0x180f1e446: add rsi, rcx
    rsi = t187;

    // 0x180f1e44d: mov ecx, dword ptr [rbp - 0x90]
    rcx = t188;

    // 0x180f1e453: mov rdx, rcx
    rdx = v7332;

    // 0x180f1e456: or rdx, 0x1f
    rdx = t189;

    // 0x180f1e45a: neg rdx
    rdx = t190;

    // 0x180f1e45d: add rdx, rcx
    rdx = t191;

    // 0x180f1e460: add rdx, 0x1f
    rdx = t192;

    // 0x180f1e464: add rcx, 0x1f
    rcx = t193;

    // 0x180f1e46f: setb r10b
    r10 = t194;

    // 0x180f1e476: sbb r10d, 0
    r10 = t195;

    // 0x180f1e484: and rsi, rdx
    rsi = t196;

    // 0x180f1e487: shl r10, 0x26
    r10 = t197;

    // 0x180f1e48b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3061;

    // 0x180f1e492: sub rsi, rdx
    rsi = t198;

    // 0x180f1e495: add rsi, r10
    rsi = t199;

    // 0x180f1e498: imul rsi, r15
    rsi = v7435;

    // 0x180f1e49c: add rsi, rdx
    rsi = t200;

    // 0x180f1e49f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3115;

    // 0x180f1e4a3: mov rdx, rcx
    rdx = v7455;

    // 0x180f1e4a6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6371;

    // 0x180f1e4ad: sub rdx, r8
    rdx = t201;

    // 0x180f1e4b0: add r9, rdx
    r9 = t202;

    // 0x180f1e4b3: mov r14, qword ptr [rbp - 0x28]
    r14 = v5300;

    // 0x180f1e4b7: imul r9, r14
    r9 = v7469;

    // 0x180f1e4bb: mov r10, qword ptr [rbp - 0x160]
    r10 = v3074;

    // 0x180f1e4c2: sub r10, r8
    r10 = t203;

    // 0x180f1e4c5: sub r10, r9
    r10 = t204;

    // 0x180f1e4c8: imul r10, rbx
    r10 = t205;

    // 0x180f1e4cc: add rdx, qword ptr [rbp - 0x150]
    rdx = t206;

    // 0x180f1e4d3: add r8, r9
    r8 = t207;

    // 0x180f1e4d6: sub rdx, r9
    rdx = t208;

    // 0x180f1e4d9: add r8, r10
    r8 = t209;

    // 0x180f1e4dc: sub rdx, r10
    rdx = t210;

    // 0x180f1e4e9: add r9, rdx
    r9 = t211;

    // 0x180f1e4ec: imul r9, r15
    r9 = v7547;

    // 0x180f1e4f0: add r9, r8
    r9 = t212;

    // 0x180f1e4f3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6409;

    // 0x180f1e4fa: imul rax, r14
    rax = v7569;

    // 0x180f1e507: mov r10, qword ptr [rbp - 0x20]
    r10 = v6643;

    // 0x180f1e50b: mov rax, r10
    rax = v7605;

    // 0x180f1e50e: mov r14, r15
    r14 = v6775;

    // 0x180f1e511: or rax, r15
    rax = t213;

    // 0x180f1e514: or rax, qword ptr [rbp - 0x70]
    rax = v7611;

    // 0x180f1e518: imul rax, r13
    rax = t214;

    // 0x180f1e51c: add rax, rdx
    rax = t215;

    // 0x180f1e51f: mov r15, qword ptr [rbp - 0x88]
    r15 = v3100;

    // 0x180f1e526: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6392;

    // 0x180f1e52d: sub r15, rdx
    r15 = t216;

    // 0x180f1e530: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6654;

    // 0x180f1e537: imul rbx, r15
    rbx = v7641;

    // 0x180f1e53b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3009;

    // 0x180f1e542: sub r8, rdx
    r8 = t217;

    // 0x180f1e545: add rdx, rbx
    rdx = t218;

    // 0x180f1e548: sub r8, rbx
    r8 = t219;

    // 0x180f1e54b: sub r15, rbx
    r15 = t220;

    // 0x180f1e54e: imul r8, r10
    r8 = t221;

    // 0x180f1e552: add rdx, r8
    rdx = t222;

    // 0x180f1e555: sub r15, r8
    r15 = t223;

    // 0x180f1e558: imul r15, r14
    r15 = v7701;

    // 0x180f1e563: add r15, rdx
    r15 = t224;

    // 0x180f1e57b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3102;

    // 0x180f1e586: mov r15, r12
    r15 = v7224;

    // 0x180f1e59f: add r12, r8
    r12 = v7749;

    // 0x180f1e5a6: add r10, qword ptr [rbp - 0x148]
    r10 = v4234;

    // 0x180f1e5b1: add r15, r10
    r15 = v7779;

    // 0x180f1e5b4: imul r15, r14
    r15 = v7791;

    // 0x180f1e5b8: add r15, r12
    r15 = v7799;

    // 0x180f1e5c9: mov rdx, rcx
    rdx = v7455;

    // 0x180f1e5cc: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2872;

    // 0x180f1e5d3: sub rdx, rbx
    rdx = t225;

    // 0x180f1e5d6: sub rdx, r8
    rdx = t226;

    // 0x180f1e5d9: mov r10, rdx
    r10 = v7832;

    // 0x180f1e5e6: add rdx, r10
    rdx = t227;

    // 0x180f1e5e9: mov r10, qword ptr [rbp - 0x108]
    r10 = v5839;

    // 0x180f1e5f0: or r10, qword ptr [rbp - 0x110]
    r10 = t228;

    // 0x180f1e5fb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6813;

    // 0x180f1e602: or r10, qword ptr [rbp - 0x118]
    r10 = t229;

    // 0x180f1e613: mov r14, qword ptr [rbp - 0x140]
    r14 = v4720;

    // 0x180f1e61a: mov r10, qword ptr [r10 + r14]
    r10 = v3640;

    // 0x180f1e61e: mov r14, qword ptr [rbp - 0x100]
    r14 = v2673;

    // 0x180f1e625: mov r13, qword ptr [rbp - 0x18]
    r13 = v6612;

    // 0x180f1e62c: mov r13, qword ptr [rbp - 0x60]
    r13 = v6794;

    // 0x180f1e634: mov r13, qword ptr [rbp - 0x58]
    r13 = v6901;

    // 0x180f1e640: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7193;

    // 0x180f1e652: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7312;

    // 0x180f1e672: mov rax, qword ptr [rbp - 0x88]
    rax = v7724;

    // 0x180f1e687: setne al
    rax = t230;

    // 0x180f1e68a: or al, r12b
    rax = t230;

    // 0x180f1e68d: and al, cl
    rax = t231;

    // 0x180f1e68f: movzx eax, al
    rax = t232;

    // 0x180f1e692: or rax, qword ptr [rbp - 0xc8]
    rax = t233;

    // 0x180f1e699: imul rax, rdx
    rax = t234;

    // 0x180f1e6ad: add rcx, rax
    rcx = t235;

    // 0x180f1e6b7: mov rax, qword ptr [rbp - 0x178]
    rax = v3567;

    // 0x180f1e6c1: imul rax, qword ptr [rbp - 0x20]
    rax = t236;

    // 0x180f1e6c6: add rax, r10
    rax = t237;

    // 0x180f1e6de: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2803;

    // 0x180f1e6e5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2996;

    // 0x180f1e70d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5989;

    // 0x180f1e714: add rcx, rdi
    rcx = t238;

    // 0x180f1e717: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5893;

    // 0x180f1e71e: imul rsi, rdi
    rsi = v8167;

    // 0x180f1e722: sub rcx, rax
    rcx = t239;

    // 0x180f1e725: sub rcx, rsi
    rcx = t240;

    // 0x180f1e728: mov r8, rcx
    r8 = v8199;

    // 0x180f1e735: add rcx, r8
    rcx = t241;

    // 0x180f1e748: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5931;

    // 0x180f1e74f: imul rcx, r10
    rcx = t242;

    // 0x180f1e753: add rax, rcx
    rax = t243;

    // 0x180f1e75d: add rdx, qword ptr [rbp - 0x128]
    rdx = t244;

    // 0x180f1e775: mov r8, qword ptr [rbp - 0x28]
    r8 = v5300;

    // 0x180f1e779: imul rax, r8
    rax = v8281;

    // 0x180f1e787: imul r8, rcx
    r8 = v8289;

    // 0x180f1e79d: sub r8, rcx
    r8 = v8291;

    // 0x180f1e7ad: imul rdx, rdi
    rdx = v8319;

    // 0x180f1e7c1: imul rsi, r10
    rsi = t245;

    // 0x180f1e7c5: sub r8, rsi
    r8 = t246;

    // 0x180f1e7d2: add rdi, r8
    rdi = t247;

    // 0x180f1e7d5: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8363;

    // 0x180f1e7da: sub r8, rdi
    r8 = t248;

    // 0x180f1e7dd: mov r10, r8
    r10 = v8375;

    // 0x180f1e7ea: add r8, r10
    r8 = t249;

    // 0x180f1e7f5: add rax, rcx
    rax = v8399;

    // 0x180f1e7fb: add rax, rsi
    rax = t250;

    // 0x180f1e7fe: add rax, rdi
    rax = t251;

    // 0x180f1e801: add rax, r8
    rax = v8431;

    // 0x180f1e80e: add rcx, rax
    rcx = t252;

    // 0x180f1e811: add rcx, qword ptr [rbp - 0x18]
    rcx = t253;

    // 0x180f1e815: mov r12, r14
    r12 = v7885;

    // 0x180f1e81f: pop rbp
    rbp = v2057;

    // 0x1803e0e95: mov rsp, r12
    rsp = v8465;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7900;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7913;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7078;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7937;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7258;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7961;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7447;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7559;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7629;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8007;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7803;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8080;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801b1d37: mov rdi, r8
    rdi = v8499;

    // 0x1801b1d3a: mov rsi, rcx
    rsi = v8507;

    // 0x1801b1d3d: mov r8, qword ptr [rsp + 0x368]
    r8 = v3895;

    // 0x1801b1d45: shl rdi, 5
    rdi = t254;

    // 0x1801b1d49: shl rdx, 0x3b
    rdx = t255;

    // 0x1801b1d4d: or rdx, qword ptr [rsp + 0x360]
    rdx = t256;

    // 0x1801b1d55: or rdi, r9
    rdi = t257;

    // 0x1801b1d62: mov r9, rdx
    r9 = v8695;

    // 0x1801b1d65: imul r9, rax
    r9 = t258;

    // 0x1801b1d69: mov r15, r9
    r15 = v8713;

    // 0x1801b1d6c: shr r15, 0x20
    r15 = t259;

    // 0x1801b1d70: mov rcx, r9
    rcx = v8713;

    // 0x1801b1d73: shr rcx, 0x3c
    rcx = t260;

    // 0x1801b1d77: shr r15, cl
    r15 = t261;

    // 0x1801b1d7a: xor r15, r9
    r15 = t262;

    // 0x1801b1d7d: imul r15, rax
    r15 = t263;

    // 0x1801b1d81: xor r15, rdx
    r15 = t264;

    // 0x1801b1d84: add rdi, 0x1c0
    rdi = t265;

    // 0x1801b1d95: imul rax, r15
    rax = t266;

    // 0x1801b1da3: xor r9, rax
    r9 = t267;

    // 0x1801b1dbb: mov rcx, rdi
    rcx = v8760;

    // 0x18022e0a6: mov r11, rdx
    r11 = v8796;

    // 0x18022e0a9: mov r10, rcx
    r10 = v8798;

    // 0x18022e0b5: mov rbx, qword ptr [rsp + 0xa0]
    rbx = v8783;

    // 0x18022e106: cmovne rdx, r11
    rdx = v8832;

    // 0x18022e10f: mov rcx, rdx
    rcx = v9865;

    // 0x18022e132: mov rcx, rbx
    rcx = v8844;

    // 0x18022e144: mov rdx, rbx
    rdx = v8844;

    // 0x1802302f5: mov r9, rdx
    r9 = v17103;

    // 0x1802302f8: xor r10b, r10b
    r10 = t268;

    // 0x1802302fb: mov r8, rcx
    r8 = v17123;

    // 0x180230328: mov rax, qword ptr [r8 + 0x10]
    rax = v8679;

    // 0x1802303a4: mov rax, qword ptr [r8]
    rax = v8834;

    // 0x1802303b0: mov al, cl
    rax = t269;

    // 0x1802303b2: and al, 0xf0
    rax = t269;

    // 0x1802304dd: mov rax, qword ptr [r8]
    rax = v8834;

    // 0x180230507: mov rbp, qword ptr [rsp + 8]
    rbp = v8549;

    // 0x18023050c: mov r14, qword ptr [rsp + 0x10]
    r14 = v8519;

    // 0x18022e165: mov rdx, rbx
    rdx = v8844;

    // 0x180230fcc: mov rbp, rsp
    rbp = v17416;

    // 0x180230fe0: mov rbx, rdx
    rbx = v17317;

    // 0x180230fe3: mov rsi, rcx
    rsi = v17319;

    // 0x1802310a2: mov rdx, rbx
    rdx = v17449;

    // 0x1802310a5: mov rcx, rsi
    rcx = v17451;

    // 0x180230764: mov rbp, rsp
    rbp = v17613;

    // 0x18023076b: mov rdi, rcx
    rdi = v17542;

    // 0x180230774: mov r14, r8
    r14 = v17538;

    // 0x180230777: mov rbx, rdx
    rbx = v17540;

    // 0x1802307ab: mov rcx, rdi
    rcx = v17635;

    // 0x1802307ae: mov r8, rsi
    r8 = v17658;

    // 0x18022e208: mov r9, rcx
    r9 = v17660;

    // 0x18022e21a: mov rax, qword ptr [rcx + 0x10]
    rax = v8679;

    // 0x180230a3c: mov rbx, qword ptr [rsp + 0x40]
    rbx = v17449;

    // 0x180230a41: mov rsi, qword ptr [rsp + 0x50]
    rsi = v17451;

    // 0x180230a46: mov rdi, qword ptr [rsp + 0x58]
    rdi = v17465;

    // 0x180230a4f: pop r15
    r15 = v17447;

    // 0x180230a51: pop r14
    r14 = v17463;

    // 0x180230a53: pop rbp
    rbp = v17428;

    // 0x180231509: mov rcx, r13
    rcx = v17445;

    // 0x180239954: add rcx, rax
    rcx = v17945;

    // 0x180239b8c: add rax, rcx
    rax = v17957;

    // 0x180231511: mov r13, rax
    r13 = v17960;

    // 0x1802313be: mov rdx, rbx
    rdx = v17825;

    // 0x1802313c1: mov rcx, rsi
    rcx = v17827;

    // 0x180230a63: mov r10, r8
    r10 = v18031;

    // 0x18022e208: mov r9, rcx
    r9 = v18035;

    // 0x18022e21a: mov rax, qword ptr [rcx + 0x10]
    rax = t270;

    // 0x180231509: mov rcx, r13
    rcx = v17970;

    // 0x1802399c8: lea rcx, [rax + rcx*2]
    rcx = v18324;

    // 0x180231511: mov r13, rax
    r13 = v18333;

    // 0x18023153f: mov r9, qword ptr [rbp + 0x50]
    r9 = v18482;

    // 0x180231543: mov r8, qword ptr [rsi + 8]
    r8 = v9865;

    // 0x1802315a9: mov r8, qword ptr [rsi + 8]
    r8 = v9865;

    // 0x1802315ca: mov rax, qword ptr [rbp + 0x50]
    rax = v18482;

    // 0x1802315e0: lea rcx, [rax + rcx*8]
    rcx = v18705;

    // 0x1802315ec: mov rcx, r13
    rcx = v18343;

    // 0x1802315fe: mov r8, qword ptr [rbp + 0x58]
    r8 = v18764;

    // 0x180231602: mov rdx, rbx
    rdx = v17825;

    // 0x180231605: mov rcx, rsi
    rcx = v17827;

    // 0x18023052a: mov rdi, r8
    rdi = v18785;

    // 0x18023052d: mov rbp, qword ptr [rcx + 8]
    rbp = v9865;

    // 0x180230531: mov rbx, rdx
    rbx = v18787;

    // 0x180230534: mov rsi, rcx
    rsi = v18789;

    // 0x18023073b: mov rbx, qword ptr [rsp + 0x58]
    rbx = v17825;

    // 0x180230740: mov rbp, qword ptr [rsp + 0x60]
    rbp = v17845;

    // 0x180230749: pop r12
    r12 = v17438;

    // 0x18023074b: pop rdi
    rdi = v18367;

    // 0x18023074c: pop rsi
    rsi = v17827;

    // 0x180231615: mov r8, qword ptr [rbp + 0x50]
    r8 = v18482;

    // 0x180231619: mov rdx, rbx
    rdx = v19039;

    // 0x18023161c: mov rcx, rsi
    rcx = v19057;

    // 0x180230d13: mov rsi, rdx
    rsi = v19072;

    // 0x180230d22: mov r11, rcx
    r11 = v19074;

    // 0x180230ded: mov rbx, qword ptr [r11 + 8]
    rbx = v9865;

    // 0x180230ec9: mov rdx, rsi
    rdx = v19202;

    // 0x180230ecc: mov rcx, rbx
    rcx = v19274;

    // 0x180230adc: mov r10, rcx
    r10 = v19343;

    // 0x180230ae2: mov r11, rdx
    r11 = v19341;

    // 0x180230c38: lea rax, [rcx + r11]
    rax = v19808;

    // 0x180230cd8: mov rbx, qword ptr [rsp + 0x38]
    rbx = v19274;

    // 0x180230cdd: mov rbp, qword ptr [rsp + 0x40]
    rbp = v19236;

    // 0x180230ce2: mov rsi, qword ptr [rsp + 0x48]
    rsi = v19202;

    // 0x180230ce7: pop r15
    r15 = v19290;

    // 0x180230ce9: pop r14
    r14 = v19193;

    // 0x180230ceb: pop r13
    r13 = v19278;

    // 0x180230ced: pop r12
    r12 = v19297;

    // 0x180230cef: pop rdi
    rdi = v19238;

    // 0x180230fa7: mov rbx, qword ptr [rsp + 0x70]
    rbx = v19039;

    // 0x180230fb0: pop r15
    r15 = v17839;

    // 0x180230fb2: pop r14
    r14 = v18365;

    // 0x180230fb4: pop r13
    r13 = v18343;

    // 0x180230fb6: pop r12
    r12 = v19051;

    // 0x180230fb8: pop rdi
    rdi = v19054;

    // 0x180230fb9: pop rsi
    rsi = v19057;

    // 0x180230fba: pop rbp
    rbp = v19041;

    // 0x1802316a7: mov rcx, qword ptr [rbp + 0x50]
    rcx = v18482;

    // 0x1802316c9: mov rax, qword ptr [rsi + 8]
    rax = v9865;

    // 0x1802316d0: mov r8, qword ptr [rbp + 0x50]
    r8 = v18482;

    // 0x180231707: mov rax, qword ptr [rsi]
    rax = v8834;

    // 0x180231712: mov rdx, rbx
    rdx = v20043;

    // 0x180231715: mov rcx, rsi
    rcx = v20068;

    // 0x18022f827: mov r11, r8
    r11 = v20157;

    // 0x18022f82a: mov r10, rcx
    r10 = v20246;

    // 0x18022f866: mov rcx, r9
    rcx = v20295;

    // 0x18022f869: mov r8, rbx
    r8 = v20311;

    // 0x18022f88a: mov r8, rbx
    r8 = v20311;

    // 0x18022f965: mov rsi, r8
    rsi = v20337;

    // 0x18022f968: mov rcx, r9
    rcx = v20295;

    // 0x18022f96f: mov rbx, rcx
    rbx = v20359;

    // 0x18022f9b0: mov rbx, rcx
    rbx = v20359;

    // 0x18022f9d1: mov rcx, rbx
    rcx = v20407;

    // 0x18022f9d4: mov r9, r8
    r9 = v20409;

    // 0x18022f9e4: mov rcx, rbx
    rcx = v20407;

    // 0x18022f9e7: mov r9, r8
    r9 = v20409;

    // 0x18022fa05: mov r8, rcx
    r8 = v20431;

    // 0x18022fa08: mov rbx, r9
    rbx = v20433;

    // 0x18022fa47: mov r9, r8
    r9 = v20443;

    // 0x18022fbb6: mov r8, qword ptr [rdx + 0x20]
    r8 = v20482;

    // 0x18022fbba: mov rax, r8
    rax = v20588;

    // 0x18022fc58: mov rbx, qword ptr [rsp + 8]
    rbx = v20043;

    // 0x18022fc5d: mov rsi, qword ptr [rsp + 0x10]
    rsi = v20068;

    // 0x18022fc62: mov rdi, qword ptr [rsp + 0x18]
    rdi = v20065;

    // 0x180231741: mov rcx, qword ptr [rbp + 0x50]
    rcx = v18482;

    // 0x180231758: mov rcx, qword ptr [rbp - 8]
    rcx = v20701;

    // 0x18023176d: mov rbx, qword ptr [rsp + 0x70]
    rbx = v8844;

    // 0x180231776: pop r15
    r15 = v8753;

    // 0x180231778: pop r14
    r14 = v17305;

    // 0x18023177a: pop r13
    r13 = v8539;

    // 0x18023177c: pop r12
    r12 = v8529;

    // 0x18023177e: pop rdi
    rdi = v8760;

    // 0x18023177f: pop rsi
    rsi = v8677;

    // 0x180231780: pop rbp
    rbp = v17303;

    // 0x18022e18f: pop rbx
    rbx = v8527;

    // 0x1801b1dc3: imul ebp, r15d, 0xe1efbf2b
    rbp = t271;

    // 0x1801b1dca: xor ebp, 0xc8fd4c58
    rbp = t272;

    // 0x1801b1ddf: imul ebx, r15d, 0x4e
    rbx = t273;

    // 0x1801b1de3: xor bl, 0xa5
    rbx = t274;

    // 0x1801b1df2: lea rdx, [rsp + 0x98]
    rdx = 0x7fff001fed58;

    // 0x1801b1e0a: mov rcx, rdi
    rcx = v20801;

    // 0x18022e194: mov r10, r8
    r10 = v20896;

    // 0x18022e197: mov r11, rcx
    r11 = v20900;

    // 0x18022e1f0: mov rcx, r11
    rcx = v20916;

    // 0x18022e1f3: mov r8, r10
    r8 = v20914;

    // 0x18022f041: mov rbx, rcx
    rbx = v21014;

    // 0x18022f044: mov rbp, r9
    rbp = v20898;

    // 0x18022f047: mov rcx, qword ptr [rdx]
    rcx = v20093;

    // 0x18022f04a: mov r14, r8
    r14 = v21016;

    // 0x18022f04d: mov r15, rdx
    r15 = v20894;

    // 0x180239c2d: lea rcx, [rip + 0x929cc]
    rcx = 0x1802cc600;

    // 0x180239c3d: add rax, rcx
    rax = 0x1802d7532;

    // 0x180239c40: ret
    rsp = 0x7fff001fec60;

    // 0x18022f055: movzx r10d, byte ptr [rsp + 0x80]
    r10 = 0x2;

    // 0x18022f05e: mov r13, rax
    r13 = v21178;

    // 0x18022f061: mov r9, rbp
    r9 = v21135;

    // 0x18022f075: inc r9
    r9 = 0x7fff001feef3;

    // 0x18022f078: sub r11, 1
    r11 = 0x6d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t282;
    *(uint8_t*)0x7fff001fee7e = t283;
    *(uint8_t*)0x7fff001fee7d = t284;
    *(uint8_t*)0x7fff001fee7c = t285;
    *(uint8_t*)0x7fff001fee7b = t286;
    *(uint8_t*)0x7fff001fee7a = t287;
    *(uint8_t*)0x7fff001fee79 = t288;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t296;
    *(uint8_t*)0x7fff001feebe = t297;
    *(uint8_t*)0x7fff001feebd = t298;
    *(uint8_t*)0x7fff001feebc = t299;
    *(uint8_t*)0x7fff001feebb = t300;
    *(uint8_t*)0x7fff001feeba = t301;
    *(uint8_t*)0x7fff001feeb9 = t302;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t303;
    *(uint8_t*)0x7fff001feec6 = t304;
    *(uint8_t*)0x7fff001feec5 = t305;
    *(uint8_t*)0x7fff001feec4 = t306;
    *(uint8_t*)0x7fff001feec3 = t307;
    *(uint8_t*)0x7fff001feec2 = t308;
    *(uint8_t*)0x7fff001feec1 = t309;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t310;
    *(uint8_t*)0x7fff001feee6 = t311;
    *(uint8_t*)0x7fff001feee5 = t312;
    *(uint8_t*)0x7fff001feee4 = t313;
    *(uint8_t*)0x7fff001feee3 = t314;
    *(uint8_t*)0x7fff001feee2 = t315;
    *(uint8_t*)0x7fff001feee1 = t316;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t317;
    *(uint8_t*)0x7fff001feefe = t318;
    *(uint8_t*)0x7fff001feefd = t319;
    *(uint8_t*)0x7fff001feefc = t320;
    *(uint8_t*)0x7fff001feefb = t321;
    *(uint8_t*)0x7fff001feefa = t322;
    *(uint8_t*)0x7fff001feef9 = t323;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t324;
    *(uint8_t*)0x7fff001fef0e = t325;
    *(uint8_t*)0x7fff001fef0d = t326;
    *(uint8_t*)0x7fff001fef0c = t327;
    *(uint8_t*)0x7fff001fef0b = t328;
    *(uint8_t*)0x7fff001fef0a = t329;
    *(uint8_t*)0x7fff001fef09 = t330;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t331;
    *(uint8_t*)0x7fff001fef36 = t332;
    *(uint8_t*)0x7fff001fef35 = t333;
    *(uint8_t*)0x7fff001fef34 = t334;
    *(uint8_t*)0x7fff001fef33 = t335;
    *(uint8_t*)0x7fff001fef32 = t336;
    *(uint8_t*)0x7fff001fef31 = t337;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t345;
    *(uint8_t*)0x7fff001fef7e = t346;
    *(uint8_t*)0x7fff001fef7d = t347;
    *(uint8_t*)0x7fff001fef7c = t348;
    *(uint8_t*)0x7fff001fef7b = t349;
    *(uint8_t*)0x7fff001fef7a = t350;
    *(uint8_t*)0x7fff001fef79 = t351;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t352;
    *(uint8_t*)0x7fff001fefbe = t353;
    *(uint8_t*)0x7fff001fefbd = t354;
    *(uint8_t*)0x7fff001fefbc = t355;
    *(uint8_t*)0x7fff001fefbb = t356;
    *(uint8_t*)0x7fff001fefba = t357;
    *(uint8_t*)0x7fff001fefb9 = t358;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804014b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e6310d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e6311e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f1d50c: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f1d517: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180f1d522: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2803;

    // 0x180f1d52e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t359;
    *(uint8_t*)0x7fff001feda6 = t360;
    *(uint8_t*)0x7fff001feda5 = t361;
    *(uint8_t*)0x7fff001feda4 = t362;
    *(uint8_t*)0x7fff001feda3 = t363;
    *(uint8_t*)0x7fff001feda2 = t364;
    *(uint8_t*)0x7fff001feda1 = t365;
    *(uint64_t*)0x7fff001feda0 = v2816;

    // 0x180f1d556: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e902178845efce4;

    // 0x180f1d55f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x180f1d577: cmp r10, rax
    *(bytes<0>*)<sym> = 0x575a85e160f9145a;

    // 0x180f1d57d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2891;

    // 0x180f1d58b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x575a85e160f91459;

    // 0x180f1d5cb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t366;
    *(uint8_t*)0x7fff001fedd6 = t367;
    *(uint8_t*)0x7fff001fedd5 = t368;
    *(uint8_t*)0x7fff001fedd4 = t369;
    *(uint8_t*)0x7fff001fedd3 = t370;
    *(uint8_t*)0x7fff001fedd2 = t371;
    *(uint8_t*)0x7fff001fedd1 = t372;
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x180f1d5d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v2996;

    // 0x180f1d5e0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t373;
    *(uint8_t*)0x7fff001fed86 = t374;
    *(uint8_t*)0x7fff001fed85 = t375;
    *(uint8_t*)0x7fff001fed84 = t376;
    *(uint8_t*)0x7fff001fed83 = t377;
    *(uint8_t*)0x7fff001fed82 = t378;
    *(uint8_t*)0x7fff001fed81 = t379;
    *(uint64_t*)0x7fff001fed80 = v3009;

    // 0x180f1d5ef: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t380;
    *(uint8_t*)0x7fff001fee06 = t381;
    *(uint8_t*)0x7fff001fee05 = t382;
    *(uint8_t*)0x7fff001fee04 = t383;
    *(uint8_t*)0x7fff001fee03 = t384;
    *(uint8_t*)0x7fff001fee02 = t385;
    *(uint8_t*)0x7fff001fee01 = t386;
    *(uint64_t*)0x7fff001fee00 = v3022;

    // 0x180f1d5fb: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t387;
    *(uint8_t*)0x7fff001fecce = t388;
    *(uint8_t*)0x7fff001feccd = t389;
    *(uint8_t*)0x7fff001feccc = t390;
    *(uint8_t*)0x7fff001feccb = t391;
    *(uint8_t*)0x7fff001fecca = t392;
    *(uint8_t*)0x7fff001fecc9 = t393;
    *(uint64_t*)0x7fff001fecc8 = v3035;

    // 0x180f1d60a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t394;
    *(uint8_t*)0x7fff001fed8e = t395;
    *(uint8_t*)0x7fff001fed8d = t396;
    *(uint8_t*)0x7fff001fed8c = t397;
    *(uint8_t*)0x7fff001fed8b = t398;
    *(uint8_t*)0x7fff001fed8a = t399;
    *(uint8_t*)0x7fff001fed89 = t400;
    *(uint64_t*)0x7fff001fed88 = v3048;

    // 0x180f1d618: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t401;
    *(uint8_t*)0x7fff001fecc6 = t402;
    *(uint8_t*)0x7fff001fecc5 = t403;
    *(uint8_t*)0x7fff001fecc4 = t404;
    *(uint8_t*)0x7fff001fecc3 = t405;
    *(uint8_t*)0x7fff001fecc2 = t406;
    *(uint8_t*)0x7fff001fecc1 = t407;
    *(uint64_t*)0x7fff001fecc0 = v3061;

    // 0x180f1d626: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t408;
    *(uint8_t*)0x7fff001fecd6 = t409;
    *(uint8_t*)0x7fff001fecd5 = t410;
    *(uint8_t*)0x7fff001fecd4 = t411;
    *(uint8_t*)0x7fff001fecd3 = t412;
    *(uint8_t*)0x7fff001fecd2 = t413;
    *(uint8_t*)0x7fff001fecd1 = t414;
    *(uint64_t*)0x7fff001fecd0 = v3074;

    // 0x180f1d634: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x180f1d649: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3102;

    // 0x180f1d657: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t415;
    *(uint8_t*)0x7fff001fedbe = t416;
    *(uint8_t*)0x7fff001fedbd = t417;
    *(uint8_t*)0x7fff001fedbc = t418;
    *(uint8_t*)0x7fff001fedbb = t419;
    *(uint8_t*)0x7fff001fedba = t420;
    *(uint8_t*)0x7fff001fedb9 = t421;
    *(uint64_t*)0x7fff001fedb8 = v3115;

    // 0x180f1d665: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecb7 = t415;
    *(uint8_t*)0x7fff001fecb6 = t416;
    *(uint8_t*)0x7fff001fecb5 = t417;
    *(uint8_t*)0x7fff001fecb4 = t418;
    *(uint8_t*)0x7fff001fecb3 = t419;
    *(uint8_t*)0x7fff001fecb2 = t420;
    *(uint8_t*)0x7fff001fecb1 = t421;
    *(uint64_t*)0x7fff001fecb0 = v3115;

    // 0x180f1d69d: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecb7 = t387;
    *(uint8_t*)0x7fff001fecb6 = t388;
    *(uint8_t*)0x7fff001fecb5 = t389;
    *(uint8_t*)0x7fff001fecb4 = t390;
    *(uint8_t*)0x7fff001fecb3 = t391;
    *(uint8_t*)0x7fff001fecb2 = t392;
    *(uint8_t*)0x7fff001fecb1 = t393;
    *(uint64_t*)0x7fff001fecb0 = v3035;

    // 0x180f1d6d5: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001fecb7 = t394;
    *(uint8_t*)0x7fff001fecb6 = t395;
    *(uint8_t*)0x7fff001fecb5 = t396;
    *(uint8_t*)0x7fff001fecb4 = t397;
    *(uint8_t*)0x7fff001fecb3 = t398;
    *(uint8_t*)0x7fff001fecb2 = t399;
    *(uint8_t*)0x7fff001fecb1 = t400;
    *(uint64_t*)0x7fff001fecb0 = v3048;

    // 0x180f1d70d: mov qword ptr [rdi + rsi], r14
    *(uint64_t*)0x7fff001fecb0 = v3087;

    // 0x180f1d745: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fecb7 = t422;
    *(uint8_t*)0x7fff001fecb6 = t423;
    *(uint8_t*)0x7fff001fecb5 = t424;
    *(uint8_t*)0x7fff001fecb4 = t425;
    *(uint8_t*)0x7fff001fecb3 = t426;
    *(uint8_t*)0x7fff001fecb2 = t427;
    *(uint8_t*)0x7fff001fecb1 = t428;
    *(uint64_t*)0x7fff001fecb0 = v3100;

    // 0x180f1d74c: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t422;
    *(uint8_t*)0x7fff001fedae = t423;
    *(uint8_t*)0x7fff001fedad = t424;
    *(uint8_t*)0x7fff001fedac = t425;
    *(uint8_t*)0x7fff001fedab = t426;
    *(uint8_t*)0x7fff001fedaa = t427;
    *(uint8_t*)0x7fff001feda9 = t428;
    *(uint64_t*)0x7fff001feda8 = v3100;

    // 0x180f1d78e: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecb7 = t429;
    *(uint8_t*)0x7fff001fecb6 = t430;
    *(uint8_t*)0x7fff001fecb5 = t431;
    *(uint8_t*)0x7fff001fecb4 = t432;
    *(uint8_t*)0x7fff001fecb3 = t433;
    *(uint8_t*)0x7fff001fecb2 = t434;
    *(uint8_t*)0x7fff001fecb1 = t435;
    *(uint64_t*)0x7fff001fecb0 = v3453;

    // 0x180f1d7c6: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecb7 = t408;
    *(uint8_t*)0x7fff001fecb6 = t409;
    *(uint8_t*)0x7fff001fecb5 = t410;
    *(uint8_t*)0x7fff001fecb4 = t411;
    *(uint8_t*)0x7fff001fecb3 = t412;
    *(uint8_t*)0x7fff001fecb2 = t413;
    *(uint8_t*)0x7fff001fecb1 = t414;
    *(uint64_t*)0x7fff001fecb0 = v3074;

    // 0x180f1d7fa: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v3567;

    // 0x180f1d805: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001fecb7 = t366;
    *(uint8_t*)0x7fff001fecb6 = t367;
    *(uint8_t*)0x7fff001fecb5 = t368;
    *(uint8_t*)0x7fff001fecb4 = t369;
    *(uint8_t*)0x7fff001fecb3 = t370;
    *(uint8_t*)0x7fff001fecb2 = t371;
    *(uint8_t*)0x7fff001fecb1 = t372;
    *(uint64_t*)0x7fff001fecb0 = v2983;

    // 0x180f1d857: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fecb0 = v3659;

    // 0x180f1d893: mov qword ptr [rax + r9], rdi
    *(uint64_t*)0x7fff001fecb0 = v3640;

    // 0x180f1d8fc: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v3833;

    // 0x180f1d939: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001ff02f = t436;
    *(uint8_t*)0x7fff001ff02e = t437;
    *(uint8_t*)0x7fff001ff02d = t438;
    *(uint8_t*)0x7fff001ff02c = t439;
    *(uint8_t*)0x7fff001ff02b = t440;
    *(uint8_t*)0x7fff001ff02a = t441;
    *(uint8_t*)0x7fff001ff029 = t442;
    *(uint64_t*)0x7fff001ff028 = v3895;

    // 0x180f1d956: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa7b257e78f6cd781;

    // 0x180f1d95d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3952;

    // 0x180f1d96d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xa7b257e78f6cd782;

    // 0x180f1da1b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4172;

    // 0x180f1da40: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t443;
    *(uint8_t*)0x7fff001fed06 = t444;
    *(uint8_t*)0x7fff001fed05 = t445;
    *(uint8_t*)0x7fff001fed04 = t446;
    *(uint8_t*)0x7fff001fed03 = t447;
    *(uint8_t*)0x7fff001fed02 = t448;
    *(uint8_t*)0x7fff001fed01 = t449;
    *(uint64_t*)0x7fff001fed00 = v4214;

    // 0x180f1da4d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t450;
    *(uint8_t*)0x7fff001fecee = t451;
    *(uint8_t*)0x7fff001feced = t452;
    *(uint8_t*)0x7fff001fecec = t453;
    *(uint8_t*)0x7fff001feceb = t454;
    *(uint8_t*)0x7fff001fecea = t455;
    *(uint8_t*)0x7fff001fece9 = t456;
    *(uint64_t*)0x7fff001fece8 = v4234;

    // 0x180f1da88: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff027 = t457;
    *(uint8_t*)0x7fff001ff026 = t458;
    *(uint8_t*)0x7fff001ff025 = t459;
    *(uint8_t*)0x7fff001ff024 = t460;
    *(uint8_t*)0x7fff001ff023 = t461;
    *(uint8_t*)0x7fff001ff022 = t462;
    *(uint8_t*)0x7fff001ff021 = t463;
    *(uint64_t*)0x7fff001ff020 = v4300;

    // 0x180f1dab6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4362;

    // 0x180f1db0e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4471;

    // 0x180f1db3c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4531;

    // 0x180f1db6a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4591;

    // 0x180f1db95: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v2872;

    // 0x180f1db9f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4662;

    // 0x180f1dbca: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x12;
    *(uint8_t*)0x7fff001fecf6 = 0x59;
    *(uint8_t*)0x7fff001fecf5 = 0x62;
    *(uint8_t*)0x7fff001fecf4 = 0x5;
    *(uint8_t*)0x7fff001fecf3 = 0x6;
    *(uint8_t*)0x7fff001fecf2 = 0x5b;
    *(uint8_t*)0x7fff001fecf1 = 0xb7;
    *(uint64_t*)0x7fff001fecf0 = v4720;

    // 0x180f1dcf9: cmp r15, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x180f1dd04: and ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x180f1ddca: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5300;

    // 0x180f1ddd8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t466;
    *(uint8_t*)0x7fff001fed0e = t467;
    *(uint8_t*)0x7fff001fed0d = t468;
    *(uint8_t*)0x7fff001fed0c = t469;
    *(uint8_t*)0x7fff001fed0b = t470;
    *(uint8_t*)0x7fff001fed0a = t471;
    *(uint8_t*)0x7fff001fed09 = t472;
    *(uint64_t*)0x7fff001fed08 = v5094;

    // 0x180f1de30: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46c70439334562eb;

    // 0x180f1de64: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5488;

    // 0x180f1df23: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t473;
    *(uint8_t*)0x7fff001fed26 = t474;
    *(uint8_t*)0x7fff001fed25 = t475;
    *(uint8_t*)0x7fff001fed24 = t476;
    *(uint8_t*)0x7fff001fed23 = t477;
    *(uint8_t*)0x7fff001fed22 = t478;
    *(uint8_t*)0x7fff001fed21 = t479;
    *(uint64_t*)0x7fff001fed20 = v5717;

    // 0x180f1df6c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t480;
    *(uint8_t*)0x7fff001fed1e = t481;
    *(uint8_t*)0x7fff001fed1d = t482;
    *(uint8_t*)0x7fff001fed1c = t483;
    *(uint8_t*)0x7fff001fed1b = t484;
    *(uint8_t*)0x7fff001fed1a = t485;
    *(uint8_t*)0x7fff001fed19 = t486;
    *(uint64_t*)0x7fff001fed18 = v5799;

    // 0x180f1df8d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t487;
    *(uint8_t*)0x7fff001fed2e = t488;
    *(uint8_t*)0x7fff001fed2d = t489;
    *(uint8_t*)0x7fff001fed2c = t490;
    *(uint8_t*)0x7fff001fed2b = t491;
    *(uint8_t*)0x7fff001fed2a = t492;
    *(uint8_t*)0x7fff001fed29 = t493;
    *(uint64_t*)0x7fff001fed28 = v5839;

    // 0x180f1dfa0: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5298;

    // 0x180f1dfb4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5893;

    // 0x180f1dfd2: and r14d, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x180f1e004: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t495;
    *(uint8_t*)0x7fff001fed16 = t496;
    *(uint8_t*)0x7fff001fed15 = t497;
    *(uint8_t*)0x7fff001fed14 = t498;
    *(uint8_t*)0x7fff001fed13 = t499;
    *(uint8_t*)0x7fff001fed12 = t500;
    *(uint8_t*)0x7fff001fed11 = t501;
    *(uint64_t*)0x7fff001fed10 = v5989;

    // 0x180f1e0c5: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t502;
    *(uint8_t*)0x7fff001fed3e = t503;
    *(uint8_t*)0x7fff001fed3d = t504;
    *(uint8_t*)0x7fff001fed3c = t505;
    *(uint8_t*)0x7fff001fed3b = t506;
    *(uint8_t*)0x7fff001fed3a = t507;
    *(uint8_t*)0x7fff001fed39 = t508;
    *(uint64_t*)0x7fff001fed38 = v5931;

    // 0x180f1e0f0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6266;

    // 0x180f1e13a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4a030866299b7b2a;

    // 0x180f1e14f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x44;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x41;
    *(uint8_t*)0x7fff001fed4b = 0x52;
    *(uint8_t*)0x7fff001fed4a = 0xf8;
    *(uint8_t*)0x7fff001fed49 = 0x22;
    *(uint64_t*)0x7fff001fed48 = v6371;

    // 0x180f1e176: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x44;
    *(uint8_t*)0x7fff001fed46 = 0xe1;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x41;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0xf8;
    *(uint8_t*)0x7fff001fed41 = 0x22;
    *(uint64_t*)0x7fff001fed40 = v6392;

    // 0x180f1e18f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6409;

    // 0x180f1e1a5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x44;
    *(uint8_t*)0x7fff001fed56 = 0xe1;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x41;
    *(uint8_t*)0x7fff001fed53 = 0x52;
    *(uint8_t*)0x7fff001fed52 = 0xf8;
    *(uint8_t*)0x7fff001fed51 = 0x22;
    *(uint64_t*)0x7fff001fed50 = v6426;

    // 0x180f1e1be: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6443;

    // 0x180f1e235: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6469;

    // 0x180f1e23c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t509;
    *(uint8_t*)0x7fff001fee1e = t510;
    *(uint8_t*)0x7fff001fee1d = t511;
    *(uint8_t*)0x7fff001fee1c = t512;
    *(uint8_t*)0x7fff001fee1b = t513;
    *(uint8_t*)0x7fff001fee1a = t514;
    *(uint8_t*)0x7fff001fee19 = t515;
    *(uint64_t*)0x7fff001fee18 = v6612;

    // 0x180f1e25f: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v6654;

    // 0x180f1e26c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t516;
    *(uint8_t*)0x7fff001fed66 = t517;
    *(uint8_t*)0x7fff001fed65 = t518;
    *(uint8_t*)0x7fff001fed64 = t519;
    *(uint8_t*)0x7fff001fed63 = t520;
    *(uint8_t*)0x7fff001fed62 = t521;
    *(uint8_t*)0x7fff001fed61 = t522;
    *(uint64_t*)0x7fff001fed60 = v6674;

    // 0x180f1e2bf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t523;
    *(uint8_t*)0x7fff001fedd6 = t524;
    *(uint8_t*)0x7fff001fedd5 = t525;
    *(uint8_t*)0x7fff001fedd4 = t526;
    *(uint8_t*)0x7fff001fedd3 = t527;
    *(uint8_t*)0x7fff001fedd2 = t528;
    *(uint8_t*)0x7fff001fedd1 = t529;
    *(uint64_t*)0x7fff001fedd0 = v6794;

    // 0x180f1e2c7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6813;

    // 0x180f1e2d8: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t530;
    *(uint8_t*)0x7fff001fee16 = t531;
    *(uint8_t*)0x7fff001fee15 = t532;
    *(uint8_t*)0x7fff001fee14 = t533;
    *(uint8_t*)0x7fff001fee13 = t534;
    *(uint8_t*)0x7fff001fee12 = t535;
    *(uint8_t*)0x7fff001fee11 = t536;
    *(uint64_t*)0x7fff001fee10 = v6643;

    // 0x180f1e2fd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t537;
    *(uint8_t*)0x7fff001fedde = t538;
    *(uint8_t*)0x7fff001feddd = t539;
    *(uint8_t*)0x7fff001feddc = t540;
    *(uint8_t*)0x7fff001feddb = t541;
    *(uint8_t*)0x7fff001fedda = t542;
    *(uint8_t*)0x7fff001fedd9 = t543;
    *(uint64_t*)0x7fff001fedd8 = v6901;

    // 0x180f1e3f3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t544;
    *(uint8_t*)0x7fff001fee06 = t545;
    *(uint8_t*)0x7fff001fee05 = t546;
    *(uint8_t*)0x7fff001fee04 = t547;
    *(uint8_t*)0x7fff001fee03 = t548;
    *(uint8_t*)0x7fff001fee02 = t549;
    *(uint8_t*)0x7fff001fee01 = t550;
    *(uint64_t*)0x7fff001fee00 = v7193;

    // 0x180f1e449: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t551;
    *(uint8_t*)0x7fff001fedb6 = t552;
    *(uint8_t*)0x7fff001fedb5 = t553;
    *(uint8_t*)0x7fff001fedb4 = t554;
    *(uint8_t*)0x7fff001fedb3 = t555;
    *(uint8_t*)0x7fff001fedb2 = t556;
    *(uint8_t*)0x7fff001fedb1 = t557;
    *(uint64_t*)0x7fff001fedb0 = v7312;

    // 0x180f1e44d: mov ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t558;

    // 0x180f1e46b: cmp rcx, 0x1f
    *(bytes<0>*)<sym> = t559;

    // 0x180f1e473: cmp rcx, rdx
    *(bytes<0>*)<sym> = t560;

    // 0x180f1e476: sbb r10d, 0
    *(bytes<0>*)<sym> = t561;

    // 0x180f1e55c: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v7609;

    // 0x180f1e566: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t562;
    *(uint8_t*)0x7fff001fedae = t563;
    *(uint8_t*)0x7fff001fedad = t564;
    *(uint8_t*)0x7fff001fedac = t565;
    *(uint8_t*)0x7fff001fedab = t566;
    *(uint8_t*)0x7fff001fedaa = t567;
    *(uint8_t*)0x7fff001feda9 = t568;
    *(uint64_t*)0x7fff001feda8 = v7724;

    // 0x180f1e629: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t569;
    *(uint8_t*)0x7fff001fee46 = t570;
    *(uint8_t*)0x7fff001fee45 = t571;
    *(uint8_t*)0x7fff001fee44 = t572;
    *(uint8_t*)0x7fff001fee43 = t573;
    *(uint8_t*)0x7fff001fee42 = t574;
    *(uint8_t*)0x7fff001fee41 = t575;
    *(uint64_t*)0x7fff001fee40 = v7887;

    // 0x180f1e630: mov qword ptr [r14 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v7900;

    // 0x180f1e638: mov qword ptr [r14 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t583;
    *(uint8_t*)0x7fff001fee7e = t584;
    *(uint8_t*)0x7fff001fee7d = t585;
    *(uint8_t*)0x7fff001fee7c = t586;
    *(uint8_t*)0x7fff001fee7b = t587;
    *(uint8_t*)0x7fff001fee7a = t588;
    *(uint8_t*)0x7fff001fee79 = t589;
    *(uint64_t*)0x7fff001fee78 = v7913;

    // 0x180f1e63c: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t590;
    *(uint8_t*)0x7fff001feebe = t591;
    *(uint8_t*)0x7fff001feebd = t592;
    *(uint8_t*)0x7fff001feebc = t593;
    *(uint8_t*)0x7fff001feebb = t594;
    *(uint8_t*)0x7fff001feeba = t595;
    *(uint8_t*)0x7fff001feeb9 = t596;
    *(uint64_t*)0x7fff001feeb8 = v7078;

    // 0x180f1e644: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t597;
    *(uint8_t*)0x7fff001feec6 = t598;
    *(uint8_t*)0x7fff001feec5 = t599;
    *(uint8_t*)0x7fff001feec4 = t600;
    *(uint8_t*)0x7fff001feec3 = t601;
    *(uint8_t*)0x7fff001feec2 = t602;
    *(uint8_t*)0x7fff001feec1 = t603;
    *(uint64_t*)0x7fff001feec0 = v7937;

    // 0x180f1e64b: mov qword ptr [r14 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t604;
    *(uint8_t*)0x7fff001feee6 = t605;
    *(uint8_t*)0x7fff001feee5 = t606;
    *(uint8_t*)0x7fff001feee4 = t607;
    *(uint8_t*)0x7fff001feee3 = t608;
    *(uint8_t*)0x7fff001feee2 = t609;
    *(uint8_t*)0x7fff001feee1 = t610;
    *(uint64_t*)0x7fff001feee0 = v7258;

    // 0x180f1e656: mov qword ptr [r14 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t611;
    *(uint8_t*)0x7fff001feefe = t612;
    *(uint8_t*)0x7fff001feefd = t613;
    *(uint8_t*)0x7fff001feefc = t614;
    *(uint8_t*)0x7fff001feefb = t615;
    *(uint8_t*)0x7fff001feefa = t616;
    *(uint8_t*)0x7fff001feef9 = t617;
    *(uint64_t*)0x7fff001feef8 = v7961;

    // 0x180f1e65d: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t618;
    *(uint8_t*)0x7fff001fef0e = t619;
    *(uint8_t*)0x7fff001fef0d = t620;
    *(uint8_t*)0x7fff001fef0c = t621;
    *(uint8_t*)0x7fff001fef0b = t622;
    *(uint8_t*)0x7fff001fef0a = t623;
    *(uint8_t*)0x7fff001fef09 = t624;
    *(uint64_t*)0x7fff001fef08 = v7447;

    // 0x180f1e664: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t625;
    *(uint8_t*)0x7fff001fef36 = t626;
    *(uint8_t*)0x7fff001fef35 = t627;
    *(uint8_t*)0x7fff001fef34 = t628;
    *(uint8_t*)0x7fff001fef33 = t629;
    *(uint8_t*)0x7fff001fef32 = t630;
    *(uint8_t*)0x7fff001fef31 = t631;
    *(uint64_t*)0x7fff001fef30 = v7559;

    // 0x180f1e66b: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t632;
    *(uint8_t*)0x7fff001fef3e = t633;
    *(uint8_t*)0x7fff001fef3d = t634;
    *(uint8_t*)0x7fff001fef3c = t635;
    *(uint8_t*)0x7fff001fef3b = t636;
    *(uint8_t*)0x7fff001fef3a = t637;
    *(uint8_t*)0x7fff001fef39 = t638;
    *(uint64_t*)0x7fff001fef38 = v7629;

    // 0x180f1e679: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
    *(uint64_t*)0x7fff001fef60 = v8007;

    // 0x180f1e680: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t646;
    *(uint8_t*)0x7fff001fefb6 = t647;
    *(uint8_t*)0x7fff001fefb5 = t648;
    *(uint8_t*)0x7fff001fefb4 = t649;
    *(uint8_t*)0x7fff001fefb3 = t650;
    *(uint8_t*)0x7fff001fefb2 = t651;
    *(uint8_t*)0x7fff001fefb1 = t652;
    *(uint64_t*)0x7fff001fefb0 = v7803;

    // 0x180f1e68f: movzx eax, al
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x180f1e6b0: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t655;
    *(uint8_t*)0x7fff001fefbe = t656;
    *(uint8_t*)0x7fff001fefbd = t657;
    *(uint8_t*)0x7fff001fefbc = t658;
    *(uint8_t*)0x7fff001fefbb = t659;
    *(uint8_t*)0x7fff001fefba = t660;
    *(uint8_t*)0x7fff001fefb9 = t661;
    *(uint64_t*)0x7fff001fefb8 = v8080;

    // 0x180f1e6c9: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v8113;

    // 0x180f1e756: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v8243;

    // 0x180f1e764: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t676;
    *(uint8_t*)0x7fff001fefee = t677;
    *(uint8_t*)0x7fff001fefed = t678;
    *(uint8_t*)0x7fff001fefec = t679;
    *(uint8_t*)0x7fff001fefeb = t680;
    *(uint8_t*)0x7fff001fefea = t681;
    *(uint8_t*)0x7fff001fefe9 = t682;
    *(uint64_t*)0x7fff001fefe8 = v8262;

    // 0x1803e0e98: call 0x180390039
    *(uint64_t*)0x7fff001fee38 = 0x1803e0e9d;

    // 0x1803e0ea5: call 0x1801b1d24
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0eaa;

    // 0x1801b1d24: push r15
    *(uint8_t*)0x7fff001feff7 = t683;
    *(uint8_t*)0x7fff001feff6 = t684;
    *(uint8_t*)0x7fff001feff5 = t685;
    *(uint8_t*)0x7fff001feff4 = t686;
    *(uint8_t*)0x7fff001feff3 = t687;
    *(uint8_t*)0x7fff001feff2 = t688;
    *(uint8_t*)0x7fff001feff1 = t689;
    *(uint64_t*)0x7fff001feff0 = v8515;

    // 0x1801b1d26: push r14
    *(uint8_t*)0x7fff001fefef = t690;
    *(uint8_t*)0x7fff001fefee = t691;
    *(uint8_t*)0x7fff001fefed = t692;
    *(uint8_t*)0x7fff001fefec = t693;
    *(uint8_t*)0x7fff001fefeb = t694;
    *(uint8_t*)0x7fff001fefea = t695;
    *(uint8_t*)0x7fff001fefe9 = t696;
    *(uint64_t*)0x7fff001fefe8 = v8519;

    // 0x1801b1d28: push r13
    *(uint8_t*)0x7fff001fefe7 = t697;
    *(uint8_t*)0x7fff001fefe6 = t698;
    *(uint8_t*)0x7fff001fefe5 = t699;
    *(uint8_t*)0x7fff001fefe4 = t700;
    *(uint8_t*)0x7fff001fefe3 = t701;
    *(uint8_t*)0x7fff001fefe2 = t702;
    *(uint8_t*)0x7fff001fefe1 = t703;
    *(uint64_t*)0x7fff001fefe0 = v8539;

    // 0x1801b1d2a: push r12
    *(uint8_t*)0x7fff001fefdf = t704;
    *(uint8_t*)0x7fff001fefde = t705;
    *(uint8_t*)0x7fff001fefdd = t706;
    *(uint8_t*)0x7fff001fefdc = t707;
    *(uint8_t*)0x7fff001fefdb = t708;
    *(uint8_t*)0x7fff001fefda = t709;
    *(uint8_t*)0x7fff001fefd9 = t710;
    *(uint64_t*)0x7fff001fefd8 = v8529;

    // 0x1801b1d2c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t711;
    *(uint8_t*)0x7fff001fefd6 = t712;
    *(uint8_t*)0x7fff001fefd5 = t713;
    *(uint8_t*)0x7fff001fefd4 = t714;
    *(uint8_t*)0x7fff001fefd3 = t715;
    *(uint8_t*)0x7fff001fefd2 = t716;
    *(uint8_t*)0x7fff001fefd1 = t717;
    *(uint64_t*)0x7fff001fefd0 = v8535;

    // 0x1801b1d2d: push rdi
    *(uint8_t*)0x7fff001fefcf = t718;
    *(uint8_t*)0x7fff001fefce = t719;
    *(uint8_t*)0x7fff001fefcd = t720;
    *(uint8_t*)0x7fff001fefcc = t721;
    *(uint8_t*)0x7fff001fefcb = t722;
    *(uint8_t*)0x7fff001fefca = t723;
    *(uint8_t*)0x7fff001fefc9 = t724;
    *(uint64_t*)0x7fff001fefc8 = v8493;

    // 0x1801b1d2e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t725;
    *(uint8_t*)0x7fff001fefc6 = t726;
    *(uint8_t*)0x7fff001fefc5 = t727;
    *(uint8_t*)0x7fff001fefc4 = t728;
    *(uint8_t*)0x7fff001fefc3 = t729;
    *(uint8_t*)0x7fff001fefc2 = t730;
    *(uint8_t*)0x7fff001fefc1 = t731;
    *(uint64_t*)0x7fff001fefc0 = v8549;

    // 0x1801b1d2f: push rbx
    *(uint8_t*)0x7fff001fefbf = t732;
    *(uint8_t*)0x7fff001fefbe = t733;
    *(uint8_t*)0x7fff001fefbd = t734;
    *(uint8_t*)0x7fff001fefbc = t735;
    *(uint8_t*)0x7fff001fefbb = t736;
    *(uint8_t*)0x7fff001fefba = t737;
    *(uint8_t*)0x7fff001fefb9 = t738;
    *(uint64_t*)0x7fff001fefb8 = v8527;

    // 0x1801b1dae: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v8783;

    // 0x18022e0a0: push rbx
    *(uint8_t*)0x7fff001fecb7 = t732;
    *(uint8_t*)0x7fff001fecb6 = t733;
    *(uint8_t*)0x7fff001fecb5 = t734;
    *(uint8_t*)0x7fff001fecb4 = t735;
    *(uint8_t*)0x7fff001fecb3 = t736;
    *(uint8_t*)0x7fff001fecb2 = t737;
    *(uint8_t*)0x7fff001fecb1 = t738;
    *(uint64_t*)0x7fff001fecb0 = v8527;

    // 0x18022e0ac: test rcx, rcx
    *(bytes<0>*)<sym> = v8798;

    // 0x18022e0bd: test rbx, rbx
    *(bytes<0>*)<sym> = v8844;

    // 0x18022e0c6: test r8, r8
    *(bytes<0>*)<sym> = v8679;

    // 0x18022e0cf: test r9, r9
    *(bytes<0>*)<sym> = v8776;

    // 0x18022e0f4: test r11, r11
    *(bytes<0>*)<sym> = v8832;

    // 0x18022e0f7: mov qword ptr [rsp + 0x40], r10
    *(uint8_t*)0x7fff001fec87 = t739;
    *(uint8_t*)0x7fff001fec86 = t740;
    *(uint8_t*)0x7fff001fec85 = t741;
    *(uint8_t*)0x7fff001fec84 = t742;
    *(uint8_t*)0x7fff001fec83 = t743;
    *(uint8_t*)0x7fff001fec82 = t744;
    *(uint8_t*)0x7fff001fec81 = t745;
    *(uint64_t*)0x7fff001fec80 = v8834;

    // 0x18022e101: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fec97 = t746;
    *(uint8_t*)0x7fff001fec96 = t747;
    *(uint8_t*)0x7fff001fec95 = t748;
    *(uint8_t*)0x7fff001fec94 = t749;
    *(uint8_t*)0x7fff001fec93 = t750;
    *(uint8_t*)0x7fff001fec92 = t751;
    *(uint8_t*)0x7fff001fec91 = t752;
    *(uint64_t*)0x7fff001fec90 = v8679;

    // 0x18022e10a: mov qword ptr [rsp + 0x58], r9
    *(uint8_t*)0x7fff001fec9f = t753;
    *(uint8_t*)0x7fff001fec9e = t754;
    *(uint8_t*)0x7fff001fec9d = t755;
    *(uint8_t*)0x7fff001fec9c = t756;
    *(uint8_t*)0x7fff001fec9b = t757;
    *(uint8_t*)0x7fff001fec9a = t758;
    *(uint8_t*)0x7fff001fec99 = t759;
    *(uint64_t*)0x7fff001fec98 = v8776;

    // 0x18022e11c: mov byte ptr [rcx], 0
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;

    // 0x18022e128: mov qword ptr [rsp + 0x48], rdx
    *(uint64_t*)0x7fff001fec88 = v9865;

    // 0x18022e135: mov byte ptr [rcx], 0
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;

    // 0x18022e147: mov dword ptr [rbx], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18022e159: mov byte ptr [rbx + 0x15], al
    *(uint8_t*)0x7fff001fed8d = 0x10;

    // 0x1802302e8: mov qword ptr [rsp + 8], rbp
    *(uint8_t*)0x7fff001fec47 = t725;
    *(uint8_t*)0x7fff001fec46 = t726;
    *(uint8_t*)0x7fff001fec45 = t727;
    *(uint8_t*)0x7fff001fec44 = t728;
    *(uint8_t*)0x7fff001fec43 = t729;
    *(uint8_t*)0x7fff001fec42 = t730;
    *(uint8_t*)0x7fff001fec41 = t731;
    *(uint64_t*)0x7fff001fec40 = v8549;

    // 0x1802302ed: mov qword ptr [rsp + 0x10], r14
    *(uint8_t*)0x7fff001fec4f = t690;
    *(uint8_t*)0x7fff001fec4e = t691;
    *(uint8_t*)0x7fff001fec4d = t692;
    *(uint8_t*)0x7fff001fec4c = t693;
    *(uint8_t*)0x7fff001fec4b = t694;
    *(uint8_t*)0x7fff001fec4a = t695;
    *(uint8_t*)0x7fff001fec49 = t696;
    *(uint64_t*)0x7fff001fec48 = v8519;

    // 0x180230312: cmp byte ptr [r9 + 8], 0xf
    *(bytes<0>*)<sym> = 0xf1;

    // 0x18023031d: cmp qword ptr [r8 + 0x18], 0
    *(bytes<0>*)<sym> = v8776;

    // 0x18023032f: cmp cl, 0x65
    *(bytes<0>*)<sym> = 0x9b;

    // 0x180230339: test al, 0xe7
    *(bytes<0>*)<sym> = 0xc2;

    // 0x18023033d: cmp cl, 0x64
    *(bytes<0>*)<sym> = 0x9c;

    // 0x1802303a7: cmp dword ptr [rax], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802303b4: cmp al, 0x40
    *(bytes<0>*)<sym> = 0xc0;

    // 0x18023043d: test qword ptr [r9 + 0x20], rbp
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230451: test qword ptr [r9 + 0x20], r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230465: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802304e0: cmp dword ptr [rax], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022e161: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x18022e16d: call 0x180230fbc
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x80;
    *(uint8_t*)0x7fff001fec3a = 0x22;
    *(uint8_t*)0x7fff001fec39 = 0xe1;
    *(uint64_t*)0x7fff001fec38 = 0x18022e172;

    // 0x180230fbc: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xed;
    *(uint64_t*)0x7fff001fec40 = v8844;

    // 0x180230fc1: push rbp
    *(uint8_t*)0x7fff001fec37 = t760;
    *(uint8_t*)0x7fff001fec36 = t761;
    *(uint8_t*)0x7fff001fec35 = t762;
    *(uint8_t*)0x7fff001fec34 = t763;
    *(uint8_t*)0x7fff001fec33 = t764;
    *(uint8_t*)0x7fff001fec32 = t765;
    *(uint8_t*)0x7fff001fec31 = t766;
    *(uint64_t*)0x7fff001fec30 = v17303;

    // 0x180230fc2: push rsi
    *(uint8_t*)0x7fff001fec2f = t767;
    *(uint8_t*)0x7fff001fec2e = t768;
    *(uint8_t*)0x7fff001fec2d = t769;
    *(uint8_t*)0x7fff001fec2c = t770;
    *(uint8_t*)0x7fff001fec2b = t771;
    *(uint8_t*)0x7fff001fec2a = t772;
    *(uint8_t*)0x7fff001fec29 = t773;
    *(uint64_t*)0x7fff001fec28 = v8677;

    // 0x180230fc3: push rdi
    *(uint8_t*)0x7fff001fec27 = t774;
    *(uint8_t*)0x7fff001fec26 = t775;
    *(uint8_t*)0x7fff001fec25 = t776;
    *(uint8_t*)0x7fff001fec24 = t777;
    *(uint8_t*)0x7fff001fec23 = t778;
    *(uint8_t*)0x7fff001fec22 = t779;
    *(uint8_t*)0x7fff001fec21 = t780;
    *(uint64_t*)0x7fff001fec20 = v8760;

    // 0x180230fc4: push r12
    *(uint8_t*)0x7fff001fec1f = t704;
    *(uint8_t*)0x7fff001fec1e = t705;
    *(uint8_t*)0x7fff001fec1d = t706;
    *(uint8_t*)0x7fff001fec1c = t707;
    *(uint8_t*)0x7fff001fec1b = t708;
    *(uint8_t*)0x7fff001fec1a = t709;
    *(uint8_t*)0x7fff001fec19 = t710;
    *(uint64_t*)0x7fff001fec18 = v8529;

    // 0x180230fc6: push r13
    *(uint8_t*)0x7fff001fec17 = t697;
    *(uint8_t*)0x7fff001fec16 = t698;
    *(uint8_t*)0x7fff001fec15 = t699;
    *(uint8_t*)0x7fff001fec14 = t700;
    *(uint8_t*)0x7fff001fec13 = t701;
    *(uint8_t*)0x7fff001fec12 = t702;
    *(uint8_t*)0x7fff001fec11 = t703;
    *(uint64_t*)0x7fff001fec10 = v8539;

    // 0x180230fc8: push r14
    *(uint8_t*)0x7fff001fec0f = t781;
    *(uint8_t*)0x7fff001fec0e = t782;
    *(uint8_t*)0x7fff001fec0d = t783;
    *(uint8_t*)0x7fff001fec0c = t784;
    *(uint8_t*)0x7fff001fec0b = t785;
    *(uint8_t*)0x7fff001fec0a = t786;
    *(uint8_t*)0x7fff001fec09 = t787;
    *(uint64_t*)0x7fff001fec08 = v17305;

    // 0x180230fca: push r15
    *(uint8_t*)0x7fff001fec07 = t788;
    *(uint8_t*)0x7fff001fec06 = t789;
    *(uint8_t*)0x7fff001fec05 = t790;
    *(uint8_t*)0x7fff001fec04 = t791;
    *(uint8_t*)0x7fff001fec03 = t792;
    *(uint8_t*)0x7fff001fec02 = t793;
    *(uint8_t*)0x7fff001fec01 = t794;
    *(uint64_t*)0x7fff001fec00 = v8753;

    // 0x18023100c: cmp r14d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x18023101c: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x18023102e: test r14d, r14d
    *(bytes<0>*)<sym> = 0x4;

    // 0x180230750: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001febd0 = v17449;

    // 0x180230755: mov qword ptr [rsp + 0x18], rsi
    *(uint64_t*)0x7fff001febe0 = v17451;

    // 0x18023075a: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17465;

    // 0x18023075f: push rbp
    *(uint64_t*)0x7fff001febc0 = v17428;

    // 0x180230760: push r14
    *(uint64_t*)0x7fff001febb8 = v17463;

    // 0x180230762: push r15
    *(uint64_t*)0x7fff001febb0 = v17447;

    // 0x18023077a: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802307b1: call 0x18022e204
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint8_t*)0x7fff001feb8b = 0x80;
    *(uint8_t*)0x7fff001feb8a = 0x23;
    *(uint8_t*)0x7fff001feb89 = 0x7;
    *(uint64_t*)0x7fff001feb88 = 0x1802307b6;

    // 0x18022e204: cmp byte ptr [rdx + 8], 0xf
    *(bytes<0>*)<sym> = 0xf1;

    // 0x18022e213: cmp qword ptr [rcx + 0x18], 0
    *(bytes<0>*)<sym> = v8776;

    // 0x18022e225: mov byte ptr [r8], cl
    *(uint8_t*)0x7fff001fed8c = 0x0;

    // 0x18022e228: inc qword ptr [r9 + 0x10]
    *(uint8_t*)0x7fff001fec97 = t795;
    *(uint8_t*)0x7fff001fec96 = t796;
    *(uint8_t*)0x7fff001fec95 = t797;
    *(uint8_t*)0x7fff001fec94 = t798;
    *(uint8_t*)0x7fff001fec93 = t799;
    *(uint8_t*)0x7fff001fec92 = t800;
    *(uint8_t*)0x7fff001fec91 = t801;
    *(uint64_t*)0x7fff001fec90 = t270;

    // 0x18022e22f: dec qword ptr [r9 + 0x18]
    *(uint8_t*)0x7fff001fec9f = t802;
    *(uint8_t*)0x7fff001fec9e = t803;
    *(uint8_t*)0x7fff001fec9d = t804;
    *(uint8_t*)0x7fff001fec9c = t805;
    *(uint8_t*)0x7fff001fec9b = t806;
    *(uint8_t*)0x7fff001fec9a = t807;
    *(uint8_t*)0x7fff001fec99 = t808;
    *(uint64_t*)0x7fff001fec98 = t809;

    // 0x1802307b6: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802307c1: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230832: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffff3b;

    // 0x1802313fe: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802398b0: cmp r8d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x1802398c0: cmp r8d, 8
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x180231514: test r14b, r14b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18023100c: cmp r14d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x18023101c: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230a5c: cmp byte ptr [rdx + 0x102], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230a70: mov byte ptr [rdx + 0x102], al
    *(uint8_t*)0x7fff001fee7a = 0x1;

    // 0x18022e204: cmp byte ptr [rdx + 8], 0xf
    *(bytes<0>*)<sym> = 0xf2;

    // 0x18022e213: cmp qword ptr [rcx + 0x18], 0
    *(bytes<0>*)<sym> = t809;

    // 0x18022e228: inc qword ptr [r9 + 0x10]
    *(uint8_t*)0x7fff001fec97 = t810;
    *(uint8_t*)0x7fff001fec96 = t811;
    *(uint8_t*)0x7fff001fec95 = t812;
    *(uint8_t*)0x7fff001fec94 = t813;
    *(uint8_t*)0x7fff001fec93 = t814;
    *(uint8_t*)0x7fff001fec92 = t815;
    *(uint8_t*)0x7fff001fec91 = t816;
    *(uint64_t*)0x7fff001fec90 = t817;

    // 0x18022e22f: dec qword ptr [r9 + 0x18]
    *(uint8_t*)0x7fff001fec9f = t818;
    *(uint8_t*)0x7fff001fec9e = t819;
    *(uint8_t*)0x7fff001fec9d = t820;
    *(uint8_t*)0x7fff001fec9c = t821;
    *(uint8_t*)0x7fff001fec9b = t822;
    *(uint8_t*)0x7fff001fec9a = t823;
    *(uint8_t*)0x7fff001fec99 = t824;
    *(uint64_t*)0x7fff001fec98 = t825;

    // 0x180230a7b: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x180230a8d: mov byte ptr [rdx + 0xff], al
    *(uint8_t*)0x7fff001fee77 = 0x0;

    // 0x180230aa3: mov byte ptr [rdx + 0x101], cl
    *(uint8_t*)0x7fff001fee79 = 0x0;

    // 0x1802313c9: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802313d1: cmp word ptr [rbp - 0x10], r11w
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x1802313fe: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802398b0: cmp r8d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x1802398c0: cmp r8d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180231514: test r14b, r14b
    *(bytes<0>*)<sym> = 0x8;

    // 0x180231007: mov word ptr [rbp - 0x10], r12w
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint16_t*)0x7fff001febf0 = 0x0;

    // 0x18023100c: cmp r14d, 0xf
    *(bytes<0>*)<sym> = 0x72;

    // 0x18023140b: cmp r14d, 0x17
    *(bytes<0>*)<sym> = 0x6a;

    // 0x1802314bd: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x64;

    // 0x180239bab: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180239c1b: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x80;
    *(uint8_t*)0x7fff001fec52 = 0x2a;
    *(uint8_t*)0x7fff001fec51 = 0xc3;
    *(uint64_t*)0x7fff001fec50 = v18482;

    // 0x18023154e: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180231553: cmp eax, 3
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x180231558: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18023159b: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18023159f: mov byte ptr [rbx + 0x16], 8
    *(uint8_t*)0x7fff001fed8e = 0x8;

    // 0x1802315b4: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1802315b9: cmp eax, 3
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1802315be: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802315ef: mov byte ptr [rbx + 0x17], al
    *(uint8_t*)0x7fff001fed8f = 0x40;

    // 0x1802315f5: mov byte ptr [r8 + 9], al
    *(uint8_t*)0x7fff001fed61 = 0x2;

    // 0x180239ba4: mov qword ptr [rdx], rcx
    *(uint64_t*)0x7fff001fec58 = v18764;

    // 0x180230514: mov qword ptr [rsp + 0x10], rbx
    *(uint64_t*)0x7fff001febd8 = v17825;

    // 0x180230519: mov qword ptr [rsp + 0x18], rbp
    *(uint64_t*)0x7fff001febe0 = v17845;

    // 0x18023051e: push rsi
    *(uint64_t*)0x7fff001febc0 = v17827;

    // 0x18023051f: push rdi
    *(uint64_t*)0x7fff001febb8 = v18367;

    // 0x180230520: push r12
    *(uint64_t*)0x7fff001febb0 = v17438;

    // 0x180230526: test byte ptr [r8], 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230543: cmp byte ptr [rdx + 0x102], 0
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230595: test byte ptr [rdi], 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802305a8: cmp byte ptr [rdx + 0x17], 0x10
    *(bytes<0>*)<sym> = 0x30;

    // 0x1802305b2: cmp al, 3
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1802305b6: cmp byte ptr [rdx + 0x101], 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1802305c7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802305dc: cmp byte ptr [rbx + 0x101], 5
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1802305f3: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230659: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230697: cmp byte ptr [rbx + 0xff], 3
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1802306a0: test byte ptr [rdi], 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802306ab: mov byte ptr [rbp + 0x14], al
    *(uint8_t*)0x7fff001fed6c = 0x0;

    // 0x1802306ae: test byte ptr [rdi], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802306cc: test byte ptr [rdi], 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230707: test byte ptr [rdi], r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18023160d: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x180230cf4: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001febd0 = v19039;

    // 0x180230cf9: push rbp
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xec;
    *(uint64_t*)0x7fff001febc0 = v19041;

    // 0x180230cfa: push rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x7f;
    *(uint8_t*)0x7fff001febbc = 0xff;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x1f;
    *(uint8_t*)0x7fff001febb9 = 0xec;
    *(uint64_t*)0x7fff001febb8 = v19057;

    // 0x180230cfb: push rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v19054;

    // 0x180230cfc: push r12
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v19051;

    // 0x180230cfe: push r13
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint8_t*)0x7fff001feba3 = 0x80;
    *(uint8_t*)0x7fff001feba2 = 0x29;
    *(uint8_t*)0x7fff001feba1 = 0xe5;
    *(uint64_t*)0x7fff001feba0 = v18343;

    // 0x180230d00: push r14
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v18365;

    // 0x180230d02: push r15
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v17839;

    // 0x180230d44: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230e55: cmp byte ptr [r8 + 6], r14b
    *(bytes<0>*)<sym> = 0x2b;

    // 0x180230e60: test byte ptr [r8 + 7], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230e7b: cmp byte ptr [r11 + 0x20], r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230df8: test r12b, r12b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230e08: test r9b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230e11: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230e9e: test r10b, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230ec2: mov byte ptr [rsp + 0x20], dl
    *(uint8_t*)0x7fff001feb80 = 0x0;

    // 0x180230ecf: call 0x180230ac0
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x80;
    *(uint8_t*)0x7fff001feb5a = 0x23;
    *(uint8_t*)0x7fff001feb59 = 0xe;
    *(uint64_t*)0x7fff001feb58 = 0x180230ed4;

    // 0x180230ac0: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xed;
    *(uint64_t*)0x7fff001feb68 = v19274;

    // 0x180230ac5: mov qword ptr [rsp + 0x18], rbp
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x7f;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x1f;
    *(uint8_t*)0x7fff001feb71 = 0xec;
    *(uint64_t*)0x7fff001feb70 = v19236;

    // 0x180230aca: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xed;
    *(uint64_t*)0x7fff001feb78 = v19202;

    // 0x180230acf: push rdi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v19238;

    // 0x180230ad0: push r12
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v19297;

    // 0x180230ad2: push r13
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint8_t*)0x7fff001feb43 = 0x80;
    *(uint8_t*)0x7fff001feb42 = 0x29;
    *(uint8_t*)0x7fff001feb41 = 0xe5;
    *(uint64_t*)0x7fff001feb40 = v19278;

    // 0x180230ad4: push r14
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v19193;

    // 0x180230ad6: push r15
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v19290;

    // 0x180230aeb: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230af0: cmp byte ptr [rdx + 0x101], 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x180230b24: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230b2d: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230b4b: mov byte ptr [rsp + 0x30], al
    *(uint8_t*)0x7fff001feb60 = 0x0;

    // 0x180230b4f: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230b5c: cmp eax, 4
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x180230b61: cmp eax, 5
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x180230b68: test bpl, bpl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230b76: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230bd1: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230bf5: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230bfa: cmp byte ptr [r10 + 0x12], r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230c04: test bpl, bpl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230c09: cmp byte ptr [r10 + 0x11], bpl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230c2a: cmp r15b, byte ptr [rax + rbp + 0x2932c8]
    *(bytes<0>*)<sym> = 0xf0;

    // 0x180230c3c: cmp dil, byte ptr [rax + rbp + 0x2932c8]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230c4a: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230c61: cmp r12b, 8
    *(bytes<0>*)<sym> = 0xf9;

    // 0x180230c6f: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230c81: test cl, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180230c93: test r12b, r12b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230ca0: mov byte ptr [r10 + 0x15], cl
    *(uint8_t*)0x7fff001fed6d = 0x0;

    // 0x180230ca4: test r9b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230ca9: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230cb5: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230cb8: mov byte ptr [r10 + 0x16], dl
    *(uint8_t*)0x7fff001fed6e = 0xff;

    // 0x180230cc4: mov byte ptr [r10 + 0x17], r8b
    *(uint8_t*)0x7fff001fed6f = 0xff;

    // 0x180230ccd: mov byte ptr [r10 + 0x19], bl
    *(uint8_t*)0x7fff001fed71 = 0x0;

    // 0x180230ed7: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x180230edf: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230eee: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230ef9: test bpl, bpl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230f36: cmp byte ptr [rsp + 0x80], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230f52: cmp byte ptr [rsp + 0x88], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230f7d: cmp edi, 1
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x180231624: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x18023162c: cmp dword ptr [rbx + 0xc], 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1802316b3: mov dword ptr [rbx + 4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint32_t*)0x7fff001fed7c = 0x9;

    // 0x1802316c6: mov byte ptr [rbx + 0x19], al
    *(uint8_t*)0x7fff001fed91 = 0x2;

    // 0x1802316cd: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x80;
    *(uint8_t*)0x7fff001fed5a = 0x2a;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v20093;

    // 0x1802316db: mov dword ptr [rbx + 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0xf;
    *(uint32_t*)0x7fff001fedd4 = 0xf;

    // 0x1802316e3: mov dword ptr [rbx + 0x60], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x6f;

    // 0x1802316ee: mov dword ptr [rbx + 0x64], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x15;
    *(uint32_t*)0x7fff001feddc = 0x15;

    // 0x1802316f9: mov dword ptr [rbx + 0x68], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180231704: mov dword ptr [rbx + 0x6c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18023170d: test cl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f808: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x7f;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xed;
    *(uint64_t*)0x7fff001febd0 = v20043;

    // 0x18022f80d: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xec;
    *(uint64_t*)0x7fff001febd8 = v20068;

    // 0x18022f812: mov qword ptr [rsp + 0x18], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v20065;

    // 0x18022f82d: test al, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f84a: test al, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f86f: test al, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f890: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f950: test byte ptr [r8], 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f96b: test byte ptr [r8], 0x40
    *(bytes<0>*)<sym> = 0x40;

    // 0x18022f981: mov qword ptr [r9], rax
    *(uint64_t*)0x7fff001fed98 = v20376;

    // 0x18022f984: cmp byte ptr [r10 + 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f9a3: cmp byte ptr [r8], 0
    *(bytes<0>*)<sym> = 0x50;

    // 0x18022f9b7: test byte ptr [r8], dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f9d7: test byte ptr [r8], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022f9ea: test byte ptr [r8], 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022fa0b: test byte ptr [r9], 8
    *(bytes<0>*)<sym> = 0x8;

    // 0x18022fa1e: test byte ptr [r9], 0x10
    *(bytes<0>*)<sym> = 0x10;

    // 0x18022fa33: mov qword ptr [r8], rax
    *(uint64_t*)0x7fff001fed98 = v20482;

    // 0x18022fa3b: test byte ptr [rbx], 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022fa57: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffffff0d;

    // 0x18022faf0: cmp dword ptr [rdx + rcx*8 + 0x74], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022fb01: test qword ptr [rdx + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022fb0b: cmp byte ptr [r11 + 0xe], 0
    *(bytes<0>*)<sym> = 0x18;

    // 0x18022fb60: test byte ptr [r11 + 0xe], 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022fba0: test byte ptr [r11 + 0xd], 0x10
    *(bytes<0>*)<sym> = 0x10;

    // 0x18022fbab: cmp byte ptr [r11 + 0xe], 0
    *(bytes<0>*)<sym> = 0x18;

    // 0x18022fbc2: mov qword ptr [rdx + 0x20], rax
    *(uint64_t*)0x7fff001fed98 = v20593;

    // 0x18022fbcb: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022fc4a: test rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18023172f: cmp eax, 1
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x180231749: call 0x180239c60
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x80;
    *(uint8_t*)0x7fff001febca = 0x23;
    *(uint8_t*)0x7fff001febc9 = 0x17;
    *(uint64_t*)0x7fff001febc8 = 0x18023174e;

    // 0x180239c76: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x80;
    *(uint8_t*)0x7fff001febfa = 0x2e;
    *(uint8_t*)0x7fff001febf9 = 0x60;
    *(uint64_t*)0x7fff001febf8 = v20701;

    // 0x180239c79: test byte ptr [rcx + 6], 0x7f
    *(bytes<0>*)<sym> = 0x2b;

    // 0x18023174e: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x180231752: bts qword ptr [rbx + 0x20], 9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x4;
    *(uint8_t*)0x7fff001fed9a = 0x61;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = 0x4610201;

    // 0x18023175c: mov qword ptr [rbx + 0x28], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x80;
    *(uint8_t*)0x7fff001feda2 = 0x2e;
    *(uint8_t*)0x7fff001feda1 = 0x60;
    *(uint64_t*)0x7fff001feda0 = v20745;

    // 0x180231764: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0x2e;
    *(uint8_t*)0x7fff001feda9 = 0x60;
    *(uint64_t*)0x7fff001feda8 = v20758;

    // 0x18022e172: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x18022e179: mov dword ptr [rbx + 0xec], eax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint32_t*)0x7fff001fee64 = 0x0;

    // 0x1801b1dc3: imul ebp, r15d, 0xe1efbf2b
    *(bytes<0>*)<sym> = t826;

    // 0x1801b1dca: xor ebp, 0xc8fd4c58
    *(bytes<0>*)<sym> = t827;

    // 0x1801b1dd0: cmp eax, ebp
    *(bytes<0>*)<sym> = t828;

    // 0x1801b1ddf: imul ebx, r15d, 0x4e
    *(bytes<0>*)<sym> = t829;

    // 0x1801b1de6: cmp al, bl
    *(bytes<0>*)<sym> = t830;

    // 0x1801b1e0d: call 0x18022e194
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x80;
    *(uint8_t*)0x7fff001fecba = 0x1b;
    *(uint8_t*)0x7fff001fecb9 = 0x1e;
    *(uint64_t*)0x7fff001fecb8 = 0x1801b1e12;

    // 0x18022e19a: test rcx, rcx
    *(bytes<0>*)<sym> = v20900;

    // 0x18022e19f: test rdx, rdx
    *(bytes<0>*)<sym> = v20894;

    // 0x18022e1a4: cmp qword ptr [rdx], 0
    *(bytes<0>*)<sym> = v20093;

    // 0x18022e1aa: test r8, r8
    *(bytes<0>*)<sym> = v20896;

    // 0x18022e1b4: test cl, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x18022e1b8: test r9, r9
    *(bytes<0>*)<sym> = v20898;

    // 0x18022e1bd: cmp cl, 0xa
    *(bytes<0>*)<sym> = 0xf8;

    // 0x18022e1c6: test al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022e1d9: cmp cl, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x18022e1df: test r8b, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18022f028: mov qword ptr [rsp + 0x18], rbx
    *(uint8_t*)0x7fff001fecd7 = t831;
    *(uint8_t*)0x7fff001fecd6 = t832;
    *(uint8_t*)0x7fff001fecd5 = t833;
    *(uint8_t*)0x7fff001fecd4 = t834;
    *(uint8_t*)0x7fff001fecd3 = t835;
    *(uint8_t*)0x7fff001fecd2 = t836;
    *(uint8_t*)0x7fff001fecd1 = t837;
    *(uint64_t*)0x7fff001fecd0 = v20874;

    // 0x18022f02d: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fecc7 = t838;
    *(uint8_t*)0x7fff001fecc6 = t839;
    *(uint8_t*)0x7fff001fecc5 = t840;
    *(uint8_t*)0x7fff001fecc4 = t841;
    *(uint8_t*)0x7fff001fecc3 = t842;
    *(uint8_t*)0x7fff001fecc2 = t843;
    *(uint8_t*)0x7fff001fecc1 = t844;
    *(uint64_t*)0x7fff001fecc0 = v21014;

    // 0x18022f032: push rbp
    *(uint8_t*)0x7fff001fecb7 = t845;
    *(uint8_t*)0x7fff001fecb6 = t846;
    *(uint8_t*)0x7fff001fecb5 = t847;
    *(uint8_t*)0x7fff001fecb4 = t848;
    *(uint8_t*)0x7fff001fecb3 = t849;
    *(uint8_t*)0x7fff001fecb2 = t850;
    *(uint8_t*)0x7fff001fecb1 = t851;
    *(uint64_t*)0x7fff001fecb0 = v20851;

    // 0x18022f033: push rsi
    *(uint8_t*)0x7fff001fecaf = t852;
    *(uint8_t*)0x7fff001fecae = t853;
    *(uint8_t*)0x7fff001fecad = t854;
    *(uint8_t*)0x7fff001fecac = t855;
    *(uint8_t*)0x7fff001fecab = t856;
    *(uint8_t*)0x7fff001fecaa = t857;
    *(uint8_t*)0x7fff001feca9 = t858;
    *(uint64_t*)0x7fff001feca8 = v20804;

    // 0x18022f034: push rdi
    *(uint8_t*)0x7fff001feca7 = t859;
    *(uint8_t*)0x7fff001feca6 = t860;
    *(uint8_t*)0x7fff001feca5 = t861;
    *(uint8_t*)0x7fff001feca4 = t862;
    *(uint8_t*)0x7fff001feca3 = t863;
    *(uint8_t*)0x7fff001feca2 = t864;
    *(uint8_t*)0x7fff001feca1 = t865;
    *(uint64_t*)0x7fff001feca0 = v20801;

    // 0x18022f035: push r12
    *(uint8_t*)0x7fff001fec9f = t866;
    *(uint8_t*)0x7fff001fec9e = t867;
    *(uint8_t*)0x7fff001fec9d = t868;
    *(uint8_t*)0x7fff001fec9c = t869;
    *(uint8_t*)0x7fff001fec9b = t870;
    *(uint8_t*)0x7fff001fec9a = t871;
    *(uint8_t*)0x7fff001fec99 = t872;
    *(uint64_t*)0x7fff001fec98 = v20798;

    // 0x18022f037: push r13
    *(uint8_t*)0x7fff001fec97 = t873;
    *(uint8_t*)0x7fff001fec96 = t874;
    *(uint8_t*)0x7fff001fec95 = t875;
    *(uint8_t*)0x7fff001fec94 = t876;
    *(uint8_t*)0x7fff001fec93 = t877;
    *(uint8_t*)0x7fff001fec92 = t878;
    *(uint8_t*)0x7fff001fec91 = t879;
    *(uint64_t*)0x7fff001fec90 = v20795;

    // 0x18022f039: push r14
    *(uint8_t*)0x7fff001fec8f = t880;
    *(uint8_t*)0x7fff001fec8e = t881;
    *(uint8_t*)0x7fff001fec8d = t882;
    *(uint8_t*)0x7fff001fec8c = t883;
    *(uint8_t*)0x7fff001fec8b = t884;
    *(uint8_t*)0x7fff001fec8a = t885;
    *(uint8_t*)0x7fff001fec89 = t886;
    *(uint64_t*)0x7fff001fec88 = v20792;

    // 0x18022f03b: push r15
    *(uint8_t*)0x7fff001fec87 = t887;
    *(uint8_t*)0x7fff001fec86 = t888;
    *(uint8_t*)0x7fff001fec85 = t889;
    *(uint8_t*)0x7fff001fec84 = t890;
    *(uint8_t*)0x7fff001fec83 = t891;
    *(uint8_t*)0x7fff001fec82 = t892;
    *(uint8_t*)0x7fff001fec81 = t893;
    *(uint64_t*)0x7fff001fec80 = v20789;

    // 0x18022f050: call 0x180239c20
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x80;
    *(uint8_t*)0x7fff001fec5a = 0x22;
    *(uint8_t*)0x7fff001fec59 = 0xf0;
    *(uint64_t*)0x7fff001fec58 = 0x18022f055;

    // 0x180239c20: test byte ptr [rcx + 2], 0xf
    *(bytes<0>*)<sym> = 0x3;

    // 0x18022f06c: test r11, r11
    *(bytes<0>*)<sym> = v21196;

    // 0x18022f071: mov byte ptr [r9], 0
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
```
