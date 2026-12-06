# Devirtualized pseudocode — chain driver_14042bb31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042bb31` |
| seed | `0x8dc000b9b9b4f7fe` |
| insns_emulated | `3861` |
| expected_insns | `1145` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf29b21948cf8be2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6592 |
| stmts after lifting | 2580 |
| constant-only writes before fold | 1307 |
| constant-only writes after fold  | 1307 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 697 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x2ac0ecab0fc00dca
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf29b21948cf8be2f
```

## CSE common sub-expressions

```
    t1 = (v3616 >> 0x26)
    t2 = (v3603 + v3625)
    t3 = (v3627 & v3635)
    t4 = zext<?>(v3652)
    t5 = (v3653 << 0x26)
    t6 = (v3637 - v2919)
    t7 = (v3668 + v3661)
    t8 = (v4790 ^ v4786)
    t9 = (v4792 * v4786)
   t10 = (v4803 >> 0x3c)
   t11 = (v4812 >> 0x20)
   t12 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t13 = (v4830 ^ v4828)
   t14 = (v4832 * v4828)
   t15 = (v4843 >> 0x3c)
   t16 = (v4852 >> 0x20)
   t17 = (v4854 >> (zext<64>(extract<7:0>(v4845)) & 0x3f))
   t18 = (v4821 ^ v4799)
   t19 = (v4868 * v4786)
   t20 = (v4861 ^ v4839)
   t21 = (v4879 * v4828)
   t22 = (v4875 ^ v4886)
   t23 = (v4897 ^ v4890)
   t24 = (v4908 ^ v4906)
   t25 = (v4910 * v4906)
   t26 = (v4921 >> 0x3c)
   t27 = (v4930 >> 0x20)
   t28 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t29 = (v4939 ^ v4917)
   t30 = (v4946 * v4906)
   t31 = (v4953 ^ v4886)
   t32 = (v4964 ^ v4957)
   t33 = (v4966 | v4899)
   t34 = concat(0x0, ((v5018 == 1) ? 0x1 : 0x0))
   t35 = (v5024 ^ v5022)
   t36 = (v5026 * v5022)
   t37 = (v5037 >> 0x3c)
   t38 = (v5046 >> 0x20)
   t39 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t40 = (v5055 ^ v5033)
   t41 = (v5062 * v5022)
   t42 = (v5069 ^ v4886)
   t43 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t44 = (v5125 ^ v5123)
   t45 = (v5127 * v5123)
   t46 = (v5138 >> 0x3c)
   t47 = (v5147 >> 0x20)
   t48 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
   t49 = (v5156 ^ v5134)
   t50 = (v5163 * v5123)
   t51 = (v5170 ^ v4886)
   t52 = (v5197 + v5189)
   t53 = (v5221 ^ v5219)
   t54 = (v5223 * v5219)
   t55 = (v5234 >> 0x3c)
   t56 = (v5243 >> 0x20)
   t57 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t58 = (v5261 ^ v5259)
   t59 = (v5263 * v5259)
   t60 = (v5274 >> 0x3c)
   t61 = (v5283 >> 0x20)
   t62 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
   t63 = (v5252 ^ v5230)
   t64 = (v5299 * v5219)
   t65 = (v5292 ^ v5270)
   t66 = (v5310 * v5259)
   t67 = (v5317 ^ v5306)
   t68 = (v5328 ^ v5321)
   t69 = (v5339 ^ v5337)
   t70 = (v5341 * v5337)
   t71 = (v5352 >> 0x3c)
   t72 = (v5361 >> 0x20)
   t73 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
   t74 = (v5370 ^ v5348)
   t75 = (v5377 * v5337)
   t76 = (v5384 ^ v5306)
   t77 = (v5395 ^ v5388)
   t78 = (v5397 | v5330)
   t79 = concat(extract<63:8>(v5321), ((v5457 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v5321), 0x0)
   t81 = (v5472 ^ v5468)
   t82 = (v5474 * v5468)
   t83 = (v5485 >> 0x3c)
   t84 = (v5494 >> 0x20)
   t85 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
   t86 = (v5503 ^ v5481)
   t87 = (v5510 * v5468)
   t88 = (v5517 ^ v5306)
   t89 = concat(0x0, ((v5543 == 1) ? 0x1 : 0x0))
   t90 = (v5557 ^ v5555)
   t91 = (v5559 * v5555)
   t92 = (v5570 >> 0x3c)
   t93 = (v5579 >> 0x20)
   t94 = (v5581 >> (zext<64>(extract<7:0>(v5572)) & 0x3f))
   t95 = (v5588 ^ v5566)
   t96 = (v5617 * v5555)
   t97 = (v5624 ^ v5306)
   t98 = (v5635 + v5628)
   t99 = (v5687 ^ v5683)
  t100 = (v5689 * v5683)
  t101 = (v5700 >> 0x3c)
  t102 = (v5709 >> 0x20)
  t103 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
  t104 = (v5718 ^ v5696)
  t105 = (v5735 * v5683)
  t106 = (v5748 ^ v5746)
  t107 = (v5750 * v5746)
  t108 = (v5761 >> 0x3c)
  t109 = (v5770 >> 0x20)
  t110 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t111 = (v5779 ^ v5757)
  t112 = (v5786 * v5746)
  t113 = (v5742 ^ v5793)
  t114 = (v5806 ^ v5804)
  t115 = (v5808 * v5804)
  t116 = (v5819 >> 0x3c)
  t117 = (v5828 >> 0x20)
  t118 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
  t119 = (v5844 ^ v5797)
  t120 = (v5837 ^ v5815)
  t121 = (v5853 * v5804)
  t122 = (v5860 ^ v5793)
  t123 = (v5871 ^ v5864)
  t124 = (v5873 | v5846)
  t125 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
  t126 = (v5919 ^ v5917)
  t127 = (v5923 * v5917)
  t128 = (v5934 >> 0x3c)
  t129 = (v5943 >> 0x20)
  t130 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
  t131 = (v5952 ^ v5930)
  t132 = (v5966 * v5917)
  t133 = (v5973 ^ v5793)
  t134 = concat(0x0, ((v5992 == 1) ? 0x1 : 0x0))
  t135 = (v6028 ^ v6026)
  t136 = (v6041 * v6026)
  t137 = (v6052 >> 0x3c)
  t138 = (v6061 >> 0x20)
  t139 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t140 = (v6070 ^ v6048)
  t141 = (v6077 * v6026)
  t142 = (v6084 ^ v5793)
  t143 = (v6130 + v6122)
  t144 = (v6245 * v6247)
  t145 = (v5921 >> 0x22)
  t146 = (v6507 * v6247)
  t147 = (v6604 & v6600)
  t148 = (v6606 + v6606)
  t149 = (v6247 + v6600)
  t150 = (v6621 - v6613)
  t151 = (v6623 & v6633)
  t152 = (v6642 >> 0x26)
  t153 = (v6651 >> 0x25)
  t154 = zext<?>(v6660)
  t155 = (v6625 & v6633)
  t156 = concat(0x0, (((~(v6684) & ~(v6688)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6692)
  t158 = zext<?>(v6708)
  t159 = zext<?>(v6717)
  t160 = zext<?>(v6726)
  t161 = (v6727 << 0x26)
  t162 = (v6735 | v6668)
  t163 = (v6924 - v6898)
  t164 = (v7005 * v7007)
  t165 = (v7049 * v7047)
  t166 = (v7053 + v7009)
  t167 = (v7065 - v6742)
  t168 = (v7075 + v6742)
  t169 = (v7098 * v7007)
  t170 = (v7106 >> 0x26)
  t171 = zext<?>(v7117)
  t172 = zext<?>(v7120)
  t173 = (0xffffffffffffffff + v7104)
  t174 = (v7128 & v7130)
  t175 = concat(0x0, ((v7152 == 0) ? 0x1 : 0x0))
  t176 = zext<?>(v7156)
  t177 = (v7130 & v7104)
  t178 = zext<?>(v7180)
  t179 = zext<?>(v7189)
  t180 = (v7051 * v7198)
  t181 = (v7165 + v7100)
  t182 = (v7190 << 0x26)
  t183 = (v7204 + v7200)
  t184 = (v7219 + v7212)
  t185 = (v7235 * v7237)
  t186 = (v7239 + v7200)
  t187 = (v7455 - v7448)
  t188 = (v7465 + v7457)
  t189 = (v7481 + v7475)
  t190 = (v7519 - v7517)
  t191 = (v7521 - v7510)
  t192 = (v7539 + v7537)
  t193 = (v7559 + v7569)
  t194 = (v6742 - v7581)
  t195 = (v7655 - v7657)
  t196 = (v7667 + v7657)
  t197 = zext<?>(v7685)
  t198 = zext<?>(v7688)
  t199 = zext<?>(v7696)
  t200 = zext<?>(v7705)
  t201 = zext<?>(v7710)
  t202 = zext<?>(v7718)
  t203 = zext<?>(v7727)
  t204 = zext<?>(v7730)
  t205 = zext<?>(v7739)
  t206 = (v7747 >> 0x18)
  t207 = (v7756 >> 0x17)
  t208 = zext<?>(v7765)
  t209 = concat(0x0, ((v7782 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7824)
  t212 = zext<?>(v7835)
  t213 = zext<?>(v7840)
  t214 = zext<?>(v7848)
  t215 = zext<?>(v7857)
  t216 = zext<?>(v7866)
  t217 = (v7858 << 0x18)
  t218 = (v7740 | v7874)
  t219 = (v7888 >> 0x30)
  t220 = (v7683 >> 0x2f)
  t221 = zext<?>(v7904)
  t222 = concat(0x0, ((v7949 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, ((v7969 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7973)
  t225 = zext<?>(v7981)
  t226 = zext<?>(v7989)
  t227 = zext<?>(v7997)
  t228 = concat(0x0, ((v8018 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v8022)
  t230 = concat(0x0, (((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v8188)
  t232 = zext<?>(v8196)
  t233 = zext<?>(v8204)
  t234 = zext<?>(v8209)
  t235 = zext<?>(v8218)
  t236 = zext<?>(v8227)
  t237 = (v8236 & v7881)
  t238 = (v8228 << 0x30)
  t239 = (v8238 | v8245)
  t240 = (v8270 - v8252)
  t241 = (v8292 - v8284)
  t242 = -(v8284)
  t243 = (v8457 - v8449)
  t244 = (v8467 + v8459)
  t245 = (v8810 * v8904)
  t246 = (v8910 >> 0x20)
  t247 = (v8919 >> 0x3c)
  t248 = (v8928 >> (zext<64>(extract<7:0>(v8921)) & 0x3f))
  t249 = (v8930 ^ v8906)
  t250 = (v8946 * v8904)
  t251 = (v8953 ^ v8900)
  t252 = (v8912 >> (zext<64>(extract<7:0>(v8921)) & 0x3f))
  t253 = (v8964 ^ v8906)
  t254 = (v8971 * v8904)
  t255 = (v8978 ^ v8900)
  t256 = (v8989 * v8957)
  t257 = -(v8991)
  t258 = (v9007 * v8957)
  t259 = -(v9009)
  t260 = (v9025 * v8982)
  t261 = (v9031 ^ v8900)
  t262 = (v9033 ^ v9027)
  t263 = (v9063 * v8957)
  t264 = (v9069 - v9065)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v2805)
  t350 = extract<55:48>(v2805)
  t351 = extract<47:40>(v2805)
  t352 = extract<39:32>(v2805)
  t353 = extract<31:24>(v2805)
  t354 = extract<23:16>(v2805)
  t355 = extract<15:8>(v2805)
  t356 = extract<63:56>(v2818)
  t357 = extract<55:48>(v2818)
  t358 = extract<47:40>(v2818)
  t359 = extract<39:32>(v2818)
  t360 = extract<31:24>(v2818)
  t361 = extract<23:16>(v2818)
  t362 = extract<15:8>(v2818)
  t363 = extract<63:56>(v2953)
  t364 = extract<55:48>(v2953)
  t365 = extract<47:40>(v2953)
  t366 = extract<39:32>(v2953)
  t367 = extract<31:24>(v2953)
  t368 = extract<23:16>(v2953)
  t369 = extract<15:8>(v2953)
  t370 = extract<63:56>(v2979)
  t371 = extract<55:48>(v2979)
  t372 = extract<47:40>(v2979)
  t373 = extract<39:32>(v2979)
  t374 = extract<31:24>(v2979)
  t375 = extract<23:16>(v2979)
  t376 = extract<15:8>(v2979)
  t377 = extract<63:56>(v3005)
  t378 = extract<55:48>(v3005)
  t379 = extract<47:40>(v3005)
  t380 = extract<39:32>(v3005)
  t381 = extract<31:24>(v3005)
  t382 = extract<23:16>(v3005)
  t383 = extract<15:8>(v3005)
  t384 = extract<63:56>(v3018)
  t385 = extract<55:48>(v3018)
  t386 = extract<47:40>(v3018)
  t387 = extract<39:32>(v3018)
  t388 = extract<31:24>(v3018)
  t389 = extract<23:16>(v3018)
  t390 = extract<15:8>(v3018)
  t391 = extract<63:56>(v3031)
  t392 = extract<55:48>(v3031)
  t393 = extract<47:40>(v3031)
  t394 = extract<39:32>(v3031)
  t395 = extract<31:24>(v3031)
  t396 = extract<23:16>(v3031)
  t397 = extract<15:8>(v3031)
  t398 = extract<63:56>(v3044)
  t399 = extract<55:48>(v3044)
  t400 = extract<47:40>(v3044)
  t401 = extract<39:32>(v3044)
  t402 = extract<31:24>(v3044)
  t403 = extract<23:16>(v3044)
  t404 = extract<15:8>(v3044)
  t405 = extract<63:56>(v3057)
  t406 = extract<55:48>(v3057)
  t407 = extract<47:40>(v3057)
  t408 = extract<39:32>(v3057)
  t409 = extract<31:24>(v3057)
  t410 = extract<23:16>(v3057)
  t411 = extract<15:8>(v3057)
  t412 = extract<63:56>(v3070)
  t413 = extract<55:48>(v3070)
  t414 = extract<47:40>(v3070)
  t415 = extract<39:32>(v3070)
  t416 = extract<31:24>(v3070)
  t417 = extract<23:16>(v3070)
  t418 = extract<15:8>(v3070)
  t419 = extract<63:56>(v2947)
  t420 = extract<55:48>(v2947)
  t421 = extract<47:40>(v2947)
  t422 = extract<39:32>(v2947)
  t423 = extract<31:24>(v2947)
  t424 = extract<23:16>(v2947)
  t425 = extract<15:8>(v2947)
  t426 = extract<63:56>(v3335)
  t427 = extract<55:48>(v3335)
  t428 = extract<47:40>(v3335)
  t429 = extract<39:32>(v3335)
  t430 = extract<31:24>(v3335)
  t431 = extract<23:16>(v3335)
  t432 = extract<15:8>(v3335)
  t433 = extract<63:56>(v3421)
  t434 = extract<55:48>(v3421)
  t435 = extract<47:40>(v3421)
  t436 = extract<39:32>(v3421)
  t437 = extract<31:24>(v3421)
  t438 = extract<23:16>(v3421)
  t439 = extract<15:8>(v3421)
  t440 = extract<63:56>(v3603)
  t441 = extract<55:48>(v3603)
  t442 = extract<47:40>(v3603)
  t443 = extract<39:32>(v3603)
  t444 = extract<31:24>(v3603)
  t445 = extract<23:16>(v3603)
  t446 = extract<15:8>(v3603)
  t447 = (v3637 - v3625)
  t448 = (extract<31:0>(v3618) + zext<?>(v3646))
  t449 = extract<63:56>(v3867)
  t450 = extract<55:48>(v3867)
  t451 = extract<47:40>(v3867)
  t452 = extract<39:32>(v3867)
  t453 = extract<31:24>(v3867)
  t454 = extract<23:16>(v3867)
  t455 = extract<15:8>(v3867)
  t456 = (v5080 - v5087)
  t457 = (v5521 - v5528)
  t458 = (v5977 - v5984)
  t459 = extract<63:56>(v5685)
  t460 = extract<55:48>(v5685)
  t461 = extract<47:40>(v5685)
  t462 = extract<39:32>(v5685)
  t463 = extract<31:24>(v5685)
  t464 = extract<23:16>(v5685)
  t465 = extract<15:8>(v5685)
  t466 = extract<63:56>(v6088)
  t467 = extract<55:48>(v6088)
  t468 = extract<47:40>(v6088)
  t469 = extract<39:32>(v6088)
  t470 = extract<31:24>(v6088)
  t471 = extract<23:16>(v6088)
  t472 = extract<15:8>(v6088)
  t473 = (extract<31:0>(v6653) & 0x3c6cbd8)
  t474 = (v6668 - v6635)
  t475 = (extract<31:0>(v6690) | v6660)
  t476 = (v6635 - v6600)
  t477 = (extract<31:0>(v6644) + zext<?>(v6702))
  t478 = (v6708 - v6692)
  t479 = (v6717 + 0x1e365ec)
  t480 = extract<63:56>(v6966)
  t481 = extract<55:48>(v6966)
  t482 = extract<47:40>(v6966)
  t483 = extract<39:32>(v6966)
  t484 = extract<31:24>(v6966)
  t485 = extract<23:16>(v6966)
  t486 = extract<15:8>(v6966)
  t487 = extract<63:56>(v7079)
  t488 = extract<55:48>(v7079)
  t489 = extract<47:40>(v7079)
  t490 = extract<39:32>(v7079)
  t491 = extract<31:24>(v7079)
  t492 = extract<23:16>(v7079)
  t493 = extract<15:8>(v7079)
  t494 = extract<31:0>(v7108)
  t495 = (v7117 | 0x3ff)
  t496 = (v7132 - v7130)
  t497 = (extract<31:0>(v7154) + extract<31:0>(v7108))
  t498 = (v7132 - v7165)
  t499 = (v7156 - (v7120 + zext<?>(v7174)))
  t500 = (v7180 + 0x3ff)
  t501 = extract<63:56>(v7279)
  t502 = extract<55:48>(v7279)
  t503 = extract<47:40>(v7279)
  t504 = extract<39:32>(v7279)
  t505 = extract<31:24>(v7279)
  t506 = extract<23:16>(v7279)
  t507 = extract<15:8>(v7279)
  t508 = extract<63:56>(v7489)
  t509 = extract<55:48>(v7489)
  t510 = extract<47:40>(v7489)
  t511 = extract<39:32>(v7489)
  t512 = extract<31:24>(v7489)
  t513 = extract<23:16>(v7489)
  t514 = extract<15:8>(v7489)
  t515 = extract<31:0>(v7683)
  t516 = (v7685 & 0x74fdc2)
  t517 = (v7688 + v7688)
  t518 = extract<31:0>((v7683 + v7681))
  t519 = (v7705 & 0xffffff)
  t520 = -(v7696)
  t521 = extract<31:0>((v7683 + v7719))
  t522 = (v7727 + 0x74fdc2)
  t523 = (v7730 & 0xffffff)
  t524 = (extract<31:0>(v7758) & 0xffa78a44)
  t525 = (v7710 - 0x74fdc2)
  t526 = (v7739 - v7710)
  t527 = (extract<31:0>(v7749) + extract<31:0>(v7788))
  t528 = extract<31:0>((v7825 + v7833))
  t529 = (v7835 & 0xffffff)
  t530 = (v7835 - v7765)
  t531 = (v7848 - extract<31:0>(v7805))
  t532 = (0xffffff & v7857)
  t533 = (extract<31:0>(v7897) & 0x1c542)
  t534 = (v7840 - 0x53c522)
  t535 = (v7824 & 0xffffff)
  t536 = (extract<31:0>(v7971) & extract<31:0>(v7788))
  t537 = (v7973 | extract<31:0>(v7955))
  t538 = (v7765 | extract<31:0>(v7805))
  t539 = -(v7989)
  t540 = (v7997 & 0xffffff)
  t541 = (extract<31:0>(v8020) & extract<31:0>(v7805))
  t542 = (v7866 - v7840)
  t543 = extract<63:56>(v8073)
  t544 = extract<55:48>(v8073)
  t545 = extract<47:40>(v8073)
  t546 = extract<39:32>(v8073)
  t547 = extract<31:24>(v8073)
  t548 = extract<23:16>(v8073)
  t549 = extract<15:8>(v8073)
  t550 = extract<63:56>(v8099)
  t551 = extract<55:48>(v8099)
  t552 = extract<47:40>(v8099)
  t553 = extract<39:32>(v8099)
  t554 = extract<31:24>(v8099)
  t555 = extract<23:16>(v8099)
  t556 = extract<15:8>(v8099)
  t557 = extract<63:56>(v8112)
  t558 = extract<55:48>(v8112)
  t559 = extract<47:40>(v8112)
  t560 = extract<39:32>(v8112)
  t561 = extract<31:24>(v8112)
  t562 = extract<23:16>(v8112)
  t563 = extract<15:8>(v8112)
  t564 = extract<63:56>(v8138)
  t565 = extract<55:48>(v8138)
  t566 = extract<47:40>(v8138)
  t567 = extract<39:32>(v8138)
  t568 = extract<31:24>(v8138)
  t569 = extract<23:16>(v8138)
  t570 = extract<15:8>(v8138)
  t571 = extract<63:56>(v7573)
  t572 = extract<55:48>(v7573)
  t573 = extract<47:40>(v7573)
  t574 = extract<39:32>(v7573)
  t575 = extract<31:24>(v7573)
  t576 = extract<23:16>(v7573)
  t577 = extract<15:8>(v7573)
  t578 = extract<63:56>(v7647)
  t579 = extract<55:48>(v7647)
  t580 = extract<47:40>(v7647)
  t581 = extract<39:32>(v7647)
  t582 = extract<31:24>(v7647)
  t583 = extract<23:16>(v7647)
  t584 = extract<15:8>(v7647)
  t585 = extract<63:56>(v7679)
  t586 = extract<55:48>(v7679)
  t587 = extract<47:40>(v7679)
  t588 = extract<39:32>(v7679)
  t589 = extract<31:24>(v7679)
  t590 = extract<23:16>(v7679)
  t591 = extract<15:8>(v7679)
  t592 = (extract<31:0>(v8186) | v8022)
  t593 = (v8188 | v7904)
  t594 = (v8196 * 0xdc35ffff)
  t595 = (v7981 + extract<31:0>(v7890))
  t596 = (v8204 + v8209)
  t597 = (v8218 + 0xffffe2a1)
  t598 = extract<63:56>(v8412)
  t599 = extract<55:48>(v8412)
  t600 = extract<47:40>(v8412)
  t601 = extract<39:32>(v8412)
  t602 = extract<31:24>(v8412)
  t603 = extract<23:16>(v8412)
  t604 = extract<15:8>(v8412)
  t605 = extract<63:56>(v8790)
  t606 = extract<55:48>(v8790)
  t607 = extract<47:40>(v8790)
  t608 = extract<39:32>(v8790)
  t609 = extract<31:24>(v8790)
  t610 = extract<23:16>(v8790)
  t611 = extract<15:8>(v8790)
  t612 = extract<63:56>(v8766)
  t613 = extract<55:48>(v8766)
  t614 = extract<47:40>(v8766)
  t615 = extract<39:32>(v8766)
  t616 = extract<31:24>(v8766)
  t617 = extract<23:16>(v8766)
  t618 = extract<15:8>(v8766)
  t619 = extract<63:56>(v8774)
  t620 = extract<55:48>(v8774)
  t621 = extract<47:40>(v8774)
  t622 = extract<39:32>(v8774)
  t623 = extract<31:24>(v8774)
  t624 = extract<23:16>(v8774)
  t625 = extract<15:8>(v8774)
  t626 = extract<63:56>(v8806)
  t627 = extract<55:48>(v8806)
  t628 = extract<47:40>(v8806)
  t629 = extract<39:32>(v8806)
  t630 = extract<31:24>(v8806)
  t631 = extract<23:16>(v8806)
  t632 = extract<15:8>(v8806)
  t633 = extract<63:56>(v8804)
  t634 = extract<55:48>(v8804)
  t635 = extract<47:40>(v8804)
  t636 = extract<39:32>(v8804)
  t637 = extract<31:24>(v8804)
  t638 = extract<23:16>(v8804)
  t639 = extract<15:8>(v8804)
  t640 = extract<7:0>(v9065)
  t641 = (0x2 * extract<7:0>(v9065))
  t642 = (0x3 * extract<7:0>(v9065))
  t643 = (0x4 * extract<7:0>(v9065))
  t644 = (0x5 * extract<7:0>(v9065))
  t645 = (0x6 * extract<7:0>(v9065))
  t646 = (0x7 * extract<7:0>(v9065))
  t647 = (0x8 * extract<7:0>(v9065))
  t648 = (0x9 * extract<7:0>(v9065))
  t649 = (0xa * extract<7:0>(v9065))
  t650 = (0xb * extract<7:0>(v9065))
  t651 = (0xc * extract<7:0>(v9065))
  t652 = (0xd * extract<7:0>(v9065))
  t653 = (0xe * extract<7:0>(v9065))
  t654 = (0xf * extract<7:0>(v9065))
  t655 = (0x10 * extract<7:0>(v9065))
  t656 = (0x11 * extract<7:0>(v9065))
  t657 = (0x12 * extract<7:0>(v9065))
  t658 = (0x13 * extract<7:0>(v9065))
  t659 = (0x14 * extract<7:0>(v9065))
  t660 = (0x15 * extract<7:0>(v9065))
  t661 = (0x16 * extract<7:0>(v9065))
  t662 = (0x17 * extract<7:0>(v9065))
  t663 = (0x18 * extract<7:0>(v9065))
  t664 = (0x19 * extract<7:0>(v9065))
  t665 = (0x1a * extract<7:0>(v9065))
  t666 = (0x1b * extract<7:0>(v9065))
  t667 = (0x1c * extract<7:0>(v9065))
  t668 = (0x1d * extract<7:0>(v9065))
  t669 = (0x1e * extract<7:0>(v9065))
  t670 = (0x1f * extract<7:0>(v9065))
  t671 = (0x20 * extract<7:0>(v9065))
  t672 = (0x21 * extract<7:0>(v9065))
  t673 = (0x22 * extract<7:0>(v9065))
  t674 = (0x23 * extract<7:0>(v9065))
  t675 = (0x24 * extract<7:0>(v9065))
  t676 = (0x25 * extract<7:0>(v9065))
  t677 = (0x26 * extract<7:0>(v9065))
  t678 = (0x27 * extract<7:0>(v9065))
  t679 = (0x28 * extract<7:0>(v9065))
  t680 = (0x29 * extract<7:0>(v9065))
  t681 = (0x2a * extract<7:0>(v9065))
  t682 = (0x2b * extract<7:0>(v9065))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411ec920: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142914490: mov rbp, rsp
    rbp = v2770;

    // 0x14291449a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1429144a5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1429144ae: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1429144c0: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1429144cf: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1429144ff: mov r15, rcx
    r15 = v2906;

    // 0x142914529: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142914532: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142914541: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142914550: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14291455c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142914568: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x142914577: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142914586: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142914592: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1429145a1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1429145b0: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x14291469d: mov rax, qword ptr [rbp - 8]
    rax = v3031;

    // 0x1429146eb: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x14291471a: mov r14, qword ptr [rbp - 0x98]
    r14 = v2844;

    // 0x142914738: mov r8, rax
    r8 = v3485;

    // 0x142914746: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2966;

    // 0x14291474d: mov r9, r13
    r9 = v3518;

    // 0x142914799: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3070;

    // 0x1429147a4: mov rax, r8
    rax = v3603;

    // 0x1429147a7: shr rax, 0x26
    rax = t1;

    // 0x1429147b0: add r8, rdi
    r8 = t2;

    // 0x1429147bd: and r8, rsi
    r8 = t3;

    // 0x1429147c3: adc eax, 0
    rax = t4;

    // 0x1429147c6: shl rax, 0x26
    rax = t5;

    // 0x1429147ca: sub r8, rcx
    r8 = t6;

    // 0x1429147cd: add r8, rax
    r8 = t7;

    // 0x14291482f: mov rdi, rsi
    rdi = v3735;

    // 0x142914832: sub rdx, rax
    rdx = v3773;

    // 0x142914842: add rax, rcx
    rax = v2919;

    // 0x142914872: mov rax, qword ptr [r8 + rcx]
    rax = v3603;

    // 0x142914880: mov r9, rcx
    r9 = v3880;

    // 0x142914897: add rax, rdx
    rax = v3841;

    // 0x1429148c4: mov rsi, r13
    rsi = v3518;

    // 0x1429148c7: mov r10, r13
    r10 = v3518;

    // 0x1429148d7: sub r10, r9
    r10 = v3976;

    // 0x1429148ea: add rax, r9
    rax = v4006;

    // 0x1429148f1: add rax, rdx
    rax = v4014;

    // 0x142914919: add rax, rdx
    rax = v4047;

    // 0x14291494d: sub rcx, rdx
    rcx = v4124;

    // 0x142914960: add rax, rdx
    rax = v4150;

    // 0x14291496b: add rax, r9
    rax = v4158;

    // 0x1429149a7: mov r13, rdi
    r13 = v3785;

    // 0x1429149ba: sub r10, r9
    r10 = v4262;

    // 0x1429149cd: add rcx, r9
    rcx = v4288;

    // 0x1429149dd: mov rsi, rax
    rsi = v4306;

    // 0x1429149ea: mov rax, qword ptr [rbp - 0x30]
    rax = v2992;

    // 0x1429149ee: mov r10, rax
    r10 = v4318;

    // 0x1429149f1: xor r10, r9
    r10 = v4316;

    // 0x1429149f8: mov rcx, r10
    rcx = v4329;

    // 0x1429149ff: mov rbx, r10
    rbx = v4329;

    // 0x142914a0d: add rsi, rdx
    rsi = v4314;

    // 0x142914a28: mov r9, rax
    r9 = v4318;

    // 0x142914a2b: mov rsi, rax
    rsi = v4318;

    // 0x142914a2e: xor r9, rdx
    r9 = v4392;

    // 0x142914a35: mov rcx, r9
    rcx = v4405;

    // 0x142914a3c: mov rax, r9
    rax = v4405;

    // 0x142914a50: mov r14, rsi
    r14 = v4396;

    // 0x142914a53: xor r14, r10
    r14 = v4434;

    // 0x142914a5a: mov rcx, r14
    rcx = v4445;

    // 0x142914a68: mov r12, r14
    r12 = v4445;

    // 0x142914abd: mov r14, rsi
    r14 = v4396;

    // 0x142914ac0: xor r14, rdx
    r14 = v4571;

    // 0x142914ac7: mov rcx, r14
    rcx = v4582;

    // 0x142914ace: mov r12, r14
    r12 = v4582;

    // 0x142914b0d: mov r12, rsi
    r12 = v4396;

    // 0x142914b10: xor r12, r10
    r12 = v4674;

    // 0x142914b17: mov rcx, r12
    rcx = v4685;

    // 0x142914b1e: mov r14, r12
    r14 = v4685;

    // 0x142914b55: mov r8, rax
    r8 = v4766;

    // 0x142914b66: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3057;

    // 0x142914b6d: mov r14, rdi
    r14 = v4788;

    // 0x142914b70: xor r14, rbx
    r14 = t8;

    // 0x142914b73: imul r14, rbx
    r14 = t9;

    // 0x142914b77: mov rcx, r14
    rcx = v4799;

    // 0x142914b7a: shr rcx, 0x3c
    rcx = t10;

    // 0x142914b7e: mov r10, r14
    r10 = v4799;

    // 0x142914b81: shr r10, 0x20
    r10 = t11;

    // 0x142914b85: shr r10, cl
    r10 = t12;

    // 0x142914b92: mov rdx, rdi
    rdx = v4788;

    // 0x142914b95: xor rdx, rsi
    rdx = t13;

    // 0x142914b98: imul rdx, rsi
    rdx = t14;

    // 0x142914b9c: mov rcx, rdx
    rcx = v4839;

    // 0x142914b9f: shr rcx, 0x3c
    rcx = t15;

    // 0x142914ba3: mov rax, rdx
    rax = v4839;

    // 0x142914ba6: shr rax, 0x20
    rax = t16;

    // 0x142914baa: shr rax, cl
    rax = t17;

    // 0x142914bad: xor r10, r14
    r10 = t18;

    // 0x142914bb0: imul r10, rbx
    r10 = t19;

    // 0x142914bb4: xor rax, rdx
    rax = t20;

    // 0x142914bb7: imul rax, rsi
    rax = t21;

    // 0x142914bbb: xor r10, rax
    r10 = t22;

    // 0x142914bc8: xor rbx, r10
    rbx = t23;

    // 0x142914bd5: mov rsi, rdi
    rsi = v4788;

    // 0x142914bd8: xor rsi, rdx
    rsi = t24;

    // 0x142914bdb: imul rsi, rdx
    rsi = t25;

    // 0x142914bdf: mov rcx, rsi
    rcx = v4917;

    // 0x142914be2: shr rcx, 0x3c
    rcx = t26;

    // 0x142914be6: mov r10, rsi
    r10 = v4917;

    // 0x142914be9: shr r10, 0x20
    r10 = t27;

    // 0x142914bed: shr r10, cl
    r10 = t28;

    // 0x142914bf0: xor r10, rsi
    r10 = t29;

    // 0x142914bf3: imul r10, rdx
    r10 = t30;

    // 0x142914bf7: xor r10, rax
    r10 = t31;

    // 0x142914c04: xor rcx, r10
    rcx = t32;

    // 0x142914c0b: mov r12, qword ptr [rbp - 0x10]
    r12 = v2857;

    // 0x142914c23: sub r14, r9
    r14 = v4999;

    // 0x142914c2a: or rcx, rbx
    rcx = t33;

    // 0x142914c2d: sete dl
    rdx = t34;

    // 0x142914c3a: mov r10, rdi
    r10 = v4788;

    // 0x142914c3d: xor r10, rsi
    r10 = t35;

    // 0x142914c40: imul r10, rsi
    r10 = t36;

    // 0x142914c44: mov rcx, r10
    rcx = v5033;

    // 0x142914c47: shr rcx, 0x3c
    rcx = t37;

    // 0x142914c4b: mov rbx, r10
    rbx = v5033;

    // 0x142914c4e: shr rbx, 0x20
    rbx = t38;

    // 0x142914c52: shr rbx, cl
    rbx = t39;

    // 0x142914c55: xor rbx, r10
    rbx = t40;

    // 0x142914c58: imul rbx, rsi
    rbx = t41;

    // 0x142914c5f: xor rbx, rax
    rbx = t42;

    // 0x142914c74: sete dl
    rdx = t43;

    // 0x142914c7d: mov r8, rdx
    r8 = v5103;

    // 0x142914c8e: mov rsi, rdi
    rsi = v4788;

    // 0x142914c91: xor rsi, rdx
    rsi = t44;

    // 0x142914c94: imul rsi, rdx
    rsi = t45;

    // 0x142914c98: mov rcx, rsi
    rcx = v5134;

    // 0x142914c9b: shr rcx, 0x3c
    rcx = t46;

    // 0x142914c9f: mov r10, rsi
    r10 = v5134;

    // 0x142914ca2: shr r10, 0x20
    r10 = t47;

    // 0x142914ca6: shr r10, cl
    r10 = t48;

    // 0x142914ca9: xor r10, rsi
    r10 = t49;

    // 0x142914cac: imul r10, rdx
    r10 = t50;

    // 0x142914cb0: xor r10, rax
    r10 = t51;

    // 0x142914cb3: add r14, r9
    r14 = v4973;

    // 0x142914cb6: sub r10, r14
    r10 = v5174;

    // 0x142914cc3: add r15, r10
    r15 = t52;

    // 0x142914cca: add r15, r14
    r15 = v5181;

    // 0x142914cd7: mov r10, rdi
    r10 = v4788;

    // 0x142914cda: xor r10, r9
    r10 = t53;

    // 0x142914cdd: imul r10, r9
    r10 = t54;

    // 0x142914ce1: mov rcx, r10
    rcx = v5230;

    // 0x142914ce4: shr rcx, 0x3c
    rcx = t55;

    // 0x142914ce8: mov r11, r10
    r11 = v5230;

    // 0x142914ceb: shr r11, 0x20
    r11 = t56;

    // 0x142914cef: shr r11, cl
    r11 = t57;

    // 0x142914cfc: mov rsi, rdi
    rsi = v4788;

    // 0x142914cff: xor rsi, rax
    rsi = t58;

    // 0x142914d02: imul rsi, rax
    rsi = t59;

    // 0x142914d06: mov rcx, rsi
    rcx = v5270;

    // 0x142914d09: shr rcx, 0x3c
    rcx = t60;

    // 0x142914d0d: mov rbx, rsi
    rbx = v5270;

    // 0x142914d10: shr rbx, 0x20
    rbx = t61;

    // 0x142914d14: shr rbx, cl
    rbx = t62;

    // 0x142914d17: xor r11, r10
    r11 = t63;

    // 0x142914d1a: imul r11, r9
    r11 = t64;

    // 0x142914d1e: xor rbx, rsi
    rbx = t65;

    // 0x142914d21: imul rbx, rax
    rbx = t66;

    // 0x142914d25: xor rbx, r11
    rbx = t67;

    // 0x142914d32: xor r10, rbx
    r10 = t68;

    // 0x142914d3f: mov rsi, rdi
    rsi = v4788;

    // 0x142914d42: xor rsi, rax
    rsi = t69;

    // 0x142914d45: imul rsi, rax
    rsi = t70;

    // 0x142914d49: mov rcx, rsi
    rcx = v5348;

    // 0x142914d4c: shr rcx, 0x3c
    rcx = t71;

    // 0x142914d50: mov r9, rsi
    r9 = v5348;

    // 0x142914d53: shr r9, 0x20
    r9 = t72;

    // 0x142914d57: shr r9, cl
    r9 = t73;

    // 0x142914d5a: xor r9, rsi
    r9 = t74;

    // 0x142914d5d: imul r9, rax
    r9 = t75;

    // 0x142914d61: xor r9, r11
    r9 = t76;

    // 0x142914d6e: xor rax, r9
    rax = t77;

    // 0x142914d74: mov rdx, r13
    rdx = v4251;

    // 0x142914d79: mov r14, r15
    r14 = v5211;

    // 0x142914d89: sub r9, r15
    r9 = v5425;

    // 0x142914d9a: or rax, r10
    rax = t78;

    // 0x142914d9d: sete bl
    rbx = t79;

    // 0x142914da0: and bl, dl
    rbx = t80;

    // 0x142914dac: mov r10, rdi
    r10 = v4788;

    // 0x142914daf: mov rsi, rdi
    rsi = v4788;

    // 0x142914db2: xor rsi, rax
    rsi = t81;

    // 0x142914db5: imul rsi, rax
    rsi = t82;

    // 0x142914db9: mov rcx, rsi
    rcx = v5481;

    // 0x142914dbc: shr rcx, 0x3c
    rcx = t83;

    // 0x142914dc0: mov rdi, rsi
    rdi = v5481;

    // 0x142914dc3: shr rdi, 0x20
    rdi = t84;

    // 0x142914dc7: shr rdi, cl
    rdi = t85;

    // 0x142914dca: xor rdi, rsi
    rdi = t86;

    // 0x142914dcd: imul rdi, rax
    rdi = t87;

    // 0x142914dd1: xor rdi, r11
    rdi = t88;

    // 0x142914de3: mov rax, qword ptr [rbp - 0x28]
    rax = v3805;

    // 0x142914de7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3824;

    // 0x142914deb: mov r8, qword ptr [rcx + rax]
    r8 = v3603;

    // 0x142914def: sete sil
    rsi = t89;

    // 0x142914df3: mov r13, rsi
    r13 = v5551;

    // 0x142914e00: mov rsi, r10
    rsi = v5470;

    // 0x142914e03: xor rsi, rax
    rsi = t90;

    // 0x142914e06: imul rsi, rax
    rsi = t91;

    // 0x142914e0a: mov rcx, rsi
    rcx = v5566;

    // 0x142914e0d: shr rcx, 0x3c
    rcx = t92;

    // 0x142914e11: mov rdi, rsi
    rdi = v5566;

    // 0x142914e14: shr rdi, 0x20
    rdi = t93;

    // 0x142914e18: shr rdi, cl
    rdi = t94;

    // 0x142914e1e: mov r10, r13
    r10 = v5553;

    // 0x142914e28: xor rdi, rsi
    rdi = t95;

    // 0x142914e2b: imul rdi, rax
    rdi = t96;

    // 0x142914e2f: xor rdi, r11
    rdi = t97;

    // 0x142914e3c: add rdx, rdi
    rdx = t98;

    // 0x142914e3f: mov r13, r14
    r13 = v5417;

    // 0x142914e42: sub r13, r9
    r13 = v5645;

    // 0x142914e45: add rdx, r13
    rdx = v5637;

    // 0x142914e4c: add r9, rdx
    r9 = v5663;

    // 0x142914e4f: sub r14, r9
    r14 = v5417;

    // 0x142914e5c: mov rax, r8
    rax = v5549;

    // 0x142914e5f: mov r10, r8
    r10 = v5549;

    // 0x142914e62: xor r10, rsi
    r10 = t99;

    // 0x142914e65: imul r10, rsi
    r10 = t100;

    // 0x142914e69: mov rcx, r10
    rcx = v5696;

    // 0x142914e6c: shr rcx, 0x3c
    rcx = t101;

    // 0x142914e70: mov r11, r10
    r11 = v5696;

    // 0x142914e73: shr r11, 0x20
    r11 = t102;

    // 0x142914e77: shr r11, cl
    r11 = t103;

    // 0x142914e84: add rdi, r14
    rdi = v5725;

    // 0x142914e87: xor r11, r10
    r11 = t104;

    // 0x142914e8a: imul r11, rsi
    r11 = t105;

    // 0x142914e98: mov r10, r8
    r10 = v5549;

    // 0x142914e9b: xor r10, rsi
    r10 = t106;

    // 0x142914e9e: imul r10, rsi
    r10 = t107;

    // 0x142914ea2: mov rcx, r10
    rcx = v5757;

    // 0x142914ea5: shr rcx, 0x3c
    rcx = t108;

    // 0x142914ea9: mov r14, r10
    r14 = v5757;

    // 0x142914eac: shr r14, 0x20
    r14 = t109;

    // 0x142914eb0: shr r14, cl
    r14 = t110;

    // 0x142914eb3: xor r14, r10
    r14 = t111;

    // 0x142914eb6: imul r14, rsi
    r14 = t112;

    // 0x142914eba: xor r11, r14
    r11 = t113;

    // 0x142914ec7: mov r10, r8
    r10 = v5549;

    // 0x142914eca: xor r10, rsi
    r10 = t114;

    // 0x142914ecd: imul r10, rsi
    r10 = t115;

    // 0x142914ed1: mov rcx, r10
    rcx = v5815;

    // 0x142914ed4: shr rcx, 0x3c
    rcx = t116;

    // 0x142914ed8: mov rbx, r10
    rbx = v5815;

    // 0x142914edb: shr rbx, 0x20
    rbx = t117;

    // 0x142914edf: shr rbx, cl
    rbx = t118;

    // 0x142914eec: xor rcx, r11
    rcx = t119;

    // 0x142914eef: xor rbx, r10
    rbx = t120;

    // 0x142914ef2: imul rbx, rsi
    rbx = t121;

    // 0x142914ef6: xor rbx, r14
    rbx = t122;

    // 0x142914f03: xor rsi, rbx
    rsi = t123;

    // 0x142914f06: mov r8, qword ptr [rbp - 0x40]
    r8 = v2908;

    // 0x142914f1c: or rsi, rcx
    rsi = t124;

    // 0x142914f1f: sete bl
    rbx = t125;

    // 0x142914f2c: mov r10, rax
    r10 = v5685;

    // 0x142914f2f: mov r12, rax
    r12 = v5685;

    // 0x142914f32: xor r10, rsi
    r10 = t126;

    // 0x142914f35: imul r10, rsi
    r10 = t127;

    // 0x142914f39: mov rcx, r10
    rcx = v5930;

    // 0x142914f3c: shr rcx, 0x3c
    rcx = t128;

    // 0x142914f40: mov r11, r10
    r11 = v5930;

    // 0x142914f43: shr r11, 0x20
    r11 = t129;

    // 0x142914f47: shr r11, cl
    r11 = t130;

    // 0x142914f4d: xor r11, r10
    r11 = t131;

    // 0x142914f50: imul r11, rsi
    r11 = t132;

    // 0x142914f54: xor r11, r14
    r11 = t133;

    // 0x142914f6e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4026;

    // 0x142914f7b: sete sil
    rsi = t134;

    // 0x142914f84: mov rbx, rsi
    rbx = v6006;

    // 0x142914f95: mov r8, rax
    r8 = v5685;

    // 0x142914f9c: xor r8, rsi
    r8 = t135;

    // 0x142914f9f: imul r8, rsi
    r8 = t136;

    // 0x142914fa3: mov rcx, r8
    rcx = v6048;

    // 0x142914fa6: shr rcx, 0x3c
    rcx = t137;

    // 0x142914faa: mov r10, r8
    r10 = v6048;

    // 0x142914fad: shr r10, 0x20
    r10 = t138;

    // 0x142914fb1: shr r10, cl
    r10 = t139;

    // 0x142914fb4: xor r10, r8
    r10 = t140;

    // 0x142914fb7: imul r10, rsi
    r10 = t141;

    // 0x142914fbb: xor r10, r14
    r10 = t142;

    // 0x142914fc2: sub r13, rdx
    r13 = v5647;

    // 0x142914fc5: add r13, r10
    r13 = v6088;

    // 0x142914fc8: sub r13, rdi
    r13 = v6114;

    // 0x142914fd5: add rax, r13
    rax = t143;

    // 0x142914fd8: add r15, qword ptr [rbp - 0xb8]
    r15 = v2792;

    // 0x142914fdf: add r15, r9
    r15 = v6140;

    // 0x142914fe2: add r15, rdi
    r15 = v6148;

    // 0x142914ff6: add rcx, rax
    rcx = v6166;

    // 0x142915014: add rax, rax
    rax = v6210;

    // 0x142915021: add rbx, r11
    rbx = v6225;

    // 0x142915024: mov rcx, rbx
    rcx = v6227;

    // 0x142915027: sub rbx, rax
    rbx = v6227;

    // 0x142915034: mov r10, qword ptr [rbp - 0x48]
    r10 = v2805;

    // 0x142915038: imul rax, r10
    rax = t144;

    // 0x14291503c: sub rax, r11
    rax = v6249;

    // 0x142915044: add rax, r11
    rax = v5998;

    // 0x142915047: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5103;

    // 0x14291504b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4981;

    // 0x14291504f: or rdi, rdx
    rdi = v6275;

    // 0x142915059: mov rsi, r10
    rsi = v6247;

    // 0x14291505c: sub rsi, rax
    rsi = v6295;

    // 0x14291505f: mov rdx, rsi
    rdx = v6297;

    // 0x142915066: add rax, rdx
    rax = v6307;

    // 0x142915073: mov r8, r11
    r8 = v5998;

    // 0x14291507c: mov r9, r11
    r9 = v5998;

    // 0x1429150a9: sub rbx, rax
    rbx = v6376;

    // 0x1429150af: mov r15, qword ptr [rbp - 0x88]
    r15 = v5435;

    // 0x1429150ba: add rdx, rbx
    rdx = v6432;

    // 0x1429150bd: mov r9, qword ptr [rbp - 0x10]
    r9 = v2857;

    // 0x1429150c9: shr r12, cl
    r12 = t145;

    // 0x1429150cc: sub rsi, rdx
    rsi = v6297;

    // 0x1429150cf: mov r13, qword ptr [rbp - 0x28]
    r13 = v5599;

    // 0x1429150d7: sub r12, rax
    r12 = v6462;

    // 0x1429150da: sub r12, rsi
    r12 = v6483;

    // 0x1429150dd: sub r12, rbx
    r12 = v6491;

    // 0x1429150ea: imul rcx, r10
    rcx = t146;

    // 0x1429150ee: sub rcx, rax
    rcx = v6509;

    // 0x1429150f1: sub rcx, rsi
    rcx = v6513;

    // 0x1429150f4: sub rcx, rbx
    rcx = v6521;

    // 0x1429150f7: add rbx, rax
    rbx = v6311;

    // 0x1429150fa: add rbx, rsi
    rbx = v6479;

    // 0x1429150fd: mov r14, qword ptr [rbp - 0x20]
    r14 = v5891;

    // 0x142915105: sub rcx, r12
    rcx = v6529;

    // 0x142915108: add rbx, r12
    rbx = v6555;

    // 0x14291510b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6006;

    // 0x142915113: add rbx, rcx
    rbx = v6577;

    // 0x142915127: mov r8, r10
    r8 = v6247;

    // 0x14291512a: mov rax, r10
    rax = v6247;

    // 0x14291512d: and rax, rdx
    rax = t147;

    // 0x142915130: add rax, rax
    rax = t148;

    // 0x142915133: lea rcx, [r10 + rdx]
    rcx = t149;

    // 0x142915137: mov rsi, rcx
    rsi = v6621;

    // 0x14291513a: sub rcx, rax
    rcx = t150;

    // 0x142915147: and rsi, rax
    rsi = t151;

    // 0x14291514a: mov r12, r10
    r12 = v6247;

    // 0x14291514d: shr r12, 0x26
    r12 = t152;

    // 0x142915151: mov rdi, r10
    rdi = v6247;

    // 0x142915154: shr rdi, 0x25
    rdi = t153;

    // 0x142915158: and edi, 0x3c6cbd8
    rdi = t154;

    // 0x14291515e: and rcx, rax
    rcx = t155;

    // 0x142915166: seta bl
    rbx = t156;

    // 0x142915169: or ebx, edi
    rbx = t157;

    // 0x14291516e: adc r12d, 0
    r12 = t158;

    // 0x142915172: sub r12d, ebx
    r12 = t159;

    // 0x142915175: add r12d, 0x1e365ec
    r12 = t160;

    // 0x14291517c: shl r12, 0x26
    r12 = t161;

    // 0x142915180: or r12, rcx
    r12 = t162;

    // 0x14291518d: mov rax, r9
    rax = v6444;

    // 0x142915193: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2831;

    // 0x1429151b1: or rsi, r11
    rsi = v6575;

    // 0x1429151b4: mov r9, qword ptr [rbp - 0x70]
    r9 = v2876;

    // 0x1429151b8: or r9, rsi
    r9 = v6800;

    // 0x1429151bf: mov rdi, qword ptr [rbp - 8]
    rdi = v3705;

    // 0x1429151c3: or rdi, r14
    rdi = v6820;

    // 0x1429151c6: or rdi, r13
    rdi = v6822;

    // 0x1429151c9: or rdi, rsi
    rdi = v6829;

    // 0x1429151dd: imul rdx, rdi
    rdx = v6772;

    // 0x1429151e8: mov rax, r13
    rax = v6477;

    // 0x1429151eb: or r13, r15
    r13 = v6430;

    // 0x1429151ee: mov rcx, r13
    rcx = v6889;

    // 0x1429151f1: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2953;

    // 0x142915218: add rdx, r10
    rdx = v6898;

    // 0x14291521b: mov rcx, r8
    rcx = v6602;

    // 0x14291521e: sub rcx, r10
    rcx = t163;

    // 0x142915221: add rcx, rsi
    rcx = v6926;

    // 0x142915228: add rdx, rcx
    rdx = v6916;

    // 0x14291522b: sub rsi, rcx
    rsi = v6912;

    // 0x142915232: add rsi, rdx
    rsi = v6946;

    // 0x142915239: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4558;

    // 0x142915247: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4749;

    // 0x14291525f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2979;

    // 0x142915263: imul r8, rsi
    r8 = t164;

    // 0x142915267: mov r10, r15
    r10 = v6430;

    // 0x14291526a: or r10, qword ptr [rbp - 0x60]
    r10 = v4981;

    // 0x14291526e: or r10, qword ptr [rbp - 0x58]
    r10 = v5103;

    // 0x142915272: or r11, rax
    r11 = v6996;

    // 0x142915275: or r11, r10
    r11 = v7029;

    // 0x142915278: imul r11, rsi
    r11 = v7007;

    // 0x142915286: mov rdx, r11
    rdx = v7043;

    // 0x142915289: mov rdi, r11
    rdi = v7043;

    // 0x14291528c: imul rdx, rcx
    rdx = t165;

    // 0x142915290: add rdx, r8
    rdx = t166;

    // 0x142915293: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x142915297: sub rax, r12
    rax = t167;

    // 0x14291529a: imul rax, r9
    rax = v7067;

    // 0x14291529e: add rax, r12
    rax = t168;

    // 0x1429152a9: imul r8, rsi
    r8 = t169;

    // 0x1429152ad: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5685;

    // 0x1429152b1: mov r9, rcx
    r9 = v7104;

    // 0x1429152b4: shr r9, 0x26
    r9 = t170;

    // 0x1429152bd: mov r11d, r9d
    r11 = t171;

    // 0x1429152c0: or r11d, ebx
    r11 = t172;

    // 0x1429152c3: lea r14, [rcx - 1]
    r14 = t173;

    // 0x1429152d1: and r14, rax
    r14 = t174;

    // 0x1429152da: setne r15b
    r15 = t175;

    // 0x1429152de: add r15d, r9d
    r15 = t176;

    // 0x1429152e1: and rax, rcx
    rax = t177;

    // 0x1429152e7: sbb r15d, r11d
    r15 = t178;

    // 0x1429152ea: add r15d, ebx
    r15 = t179;

    // 0x1429152f7: imul rdi, rcx
    rdi = t180;

    // 0x1429152fb: add rax, r8
    rax = t181;

    // 0x1429152fe: shl r15, 0x26
    r15 = t182;

    // 0x142915302: add rax, rdi
    rax = t183;

    // 0x142915305: add rax, r15
    rax = t184;

    // 0x142915308: mov rcx, rsi
    rcx = v7007;

    // 0x142915315: imul rcx, rsi
    rcx = t185;

    // 0x142915319: add rcx, rdi
    rcx = t186;

    // 0x14291531c: mov r11, qword ptr [rbp - 0x20]
    r11 = v5891;

    // 0x142915324: add rdx, rax
    rdx = v7057;

    // 0x142915327: sub rcx, rax
    rcx = v7243;

    // 0x14291532a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6006;

    // 0x142915332: add rcx, rdx
    rcx = v7257;

    // 0x142915339: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4766;

    // 0x14291533d: or rdx, qword ptr [rbp - 0x28]
    rdx = v5599;

    // 0x142915341: or rdx, r10
    rdx = v7022;

    // 0x14291534e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2857;

    // 0x142915362: mov rax, qword ptr [rbp - 0x30]
    rax = v2992;

    // 0x142915366: lea rdi, [rsi + rax]
    rdi = v7327;

    // 0x14291536e: add rcx, rdx
    rcx = v7318;

    // 0x142915371: mov r8, qword ptr [rbp - 0x120]
    r8 = v3464;

    // 0x142915396: add r8, rsi
    r8 = v7327;

    // 0x14291539d: sub r8, rdi
    r8 = v7377;

    // 0x1429153a0: sub r8, rdx
    r8 = v7389;

    // 0x1429153a3: add rdi, rcx
    rdi = v7343;

    // 0x1429153b7: add rax, r8
    rax = v7415;

    // 0x1429153cb: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3005;

    // 0x1429153d2: sub rsi, rcx
    rsi = t187;

    // 0x1429153df: add rdx, rsi
    rdx = t188;

    // 0x1429153e2: imul rdx, qword ptr [rbp - 8]
    rdx = v7467;

    // 0x1429153f4: add rsi, rdx
    rsi = t189;

    // 0x142915408: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2844;

    // 0x14291540f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3018;

    // 0x142915416: sub rdx, rsi
    rdx = t190;

    // 0x142915419: sub rdx, rcx
    rdx = t191;

    // 0x14291541c: mov rdi, rdx
    rdi = v7529;

    // 0x142915429: add rdx, rdi
    rdx = t192;

    // 0x14291543c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6802;

    // 0x142915440: imul rdx, rsi
    rdx = v7541;

    // 0x142915444: add r15, rdx
    r15 = t193;

    // 0x142915447: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3044;

    // 0x142915460: add rcx, rdx
    rcx = v7581;

    // 0x142915463: sub r12, rdx
    r12 = t194;

    // 0x142915474: add r12, rdi
    r12 = v7601;

    // 0x14291547b: add rcx, r12
    rcx = v7593;

    // 0x14291547e: sub rdi, r12
    rdi = v7611;

    // 0x142915485: add rdi, rcx
    rdi = v7627;

    // 0x142915488: mov rax, qword ptr [rbp - 0x90]
    rax = v3057;

    // 0x14291548f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3867;

    // 0x142915496: sub rax, rcx
    rax = t195;

    // 0x142915499: imul rax, rsi
    rax = v7659;

    // 0x14291549d: add rax, rcx
    rax = t196;

    // 0x1429154a0: mov r12, rax
    r12 = v7671;

    // 0x1429154a8: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2953;

    // 0x1429154af: mov ecx, r10d
    rcx = t197;

    // 0x1429154b2: and ecx, eax
    rcx = t198;

    // 0x1429154b4: add ecx, ecx
    rcx = t199;

    // 0x1429154b6: lea ebx, [r10 + rax]
    rbx = t200;

    // 0x1429154c0: and ebx, r13d
    rbx = t201;

    // 0x1429154c3: neg ecx
    rcx = t202;

    // 0x1429154c5: lea r14d, [r10 + rcx]
    r14 = t203;

    // 0x1429154c9: add r14d, 0x74fdc2
    r14 = t204;

    // 0x1429154d0: and r14d, r13d
    r14 = t205;

    // 0x1429154d3: mov rsi, r10
    rsi = v7683;

    // 0x1429154d6: shr rsi, 0x18
    rsi = t206;

    // 0x1429154da: mov rcx, r10
    rcx = v7683;

    // 0x1429154dd: shr rcx, 0x17
    rcx = t207;

    // 0x1429154e1: and ecx, 0xffa78a44
    rcx = t208;

    // 0x1429154ec: setb r9b
    r9 = t209;

    // 0x1429154f6: seta r8b
    r8 = t210;

    // 0x142915504: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4181;

    // 0x14291550b: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4362;

    // 0x142915516: add esi, r9d
    rsi = t211;

    // 0x14291551e: lea r11d, [rsi + rax]
    r11 = t212;

    // 0x142915522: mov ebx, r11d
    rbx = t212;

    // 0x142915525: and ebx, r13d
    rbx = t213;

    // 0x142915528: sub r11d, ecx
    r11 = t214;

    // 0x14291552b: sub r11d, r8d
    r11 = t215;

    // 0x14291552e: and r13d, r11d
    r13 = t216;

    // 0x142915531: shl r11, 0x18
    r11 = t217;

    // 0x142915535: or r14, r11
    r14 = t218;

    // 0x142915538: mov r11, r10
    r11 = v7683;

    // 0x14291553b: shr r11, 0x30
    r11 = t219;

    // 0x14291553f: shr r10, 0x2f
    r10 = t220;

    // 0x142915543: and r10d, 0x1c542
    r10 = t221;

    // 0x14291554a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2857;

    // 0x142915562: setb dl
    rdx = t222;

    // 0x14291556d: sete al
    rax = t223;

    // 0x142915570: and eax, r9d
    rax = t224;

    // 0x142915573: or eax, edx
    rax = t225;

    // 0x142915575: or ecx, r8d
    rcx = t226;

    // 0x142915578: neg ecx
    rcx = t227;

    // 0x142915582: sete dl
    rdx = t228;

    // 0x142915585: and edx, r8d
    rdx = t229;

    // 0x14291558d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x142915594: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6178;

    // 0x14291559e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6581;

    // 0x1429155a9: mov r8, qword ptr [rbp - 0x38]
    r8 = v7079;

    // 0x1429155b1: mov r8, qword ptr [rbp - 0x50]
    r8 = v6868;

    // 0x1429155b9: mov r8, qword ptr [rbp - 0x48]
    r8 = v6966;

    // 0x1429155c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v7279;

    // 0x1429155cf: mov r8, qword ptr [rbp - 0x30]
    r8 = v7427;

    // 0x1429155da: mov r8, qword ptr [rbp - 8]
    r8 = v7489;

    // 0x1429155fa: mov r12, rsi
    r12 = v8045;

    // 0x1429155fd: seta cl
    rcx = t230;

    // 0x142915600: or ecx, edx
    rcx = t231;

    // 0x142915602: or ecx, r10d
    rcx = t232;

    // 0x142915605: imul ecx, dword ptr [rbp - 0x10]
    rcx = t233;

    // 0x142915609: add eax, r11d
    rax = t234;

    // 0x14291560c: add ecx, eax
    rcx = t235;

    // 0x14291560e: add ecx, 0xffffe2a1
    rcx = t236;

    // 0x14291561e: and rax, r14
    rax = t237;

    // 0x142915621: shl rcx, 0x30
    rcx = t238;

    // 0x142915625: or rax, rcx
    rax = t239;

    // 0x142915628: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4766;

    // 0x14291562c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6277;

    // 0x142915633: or rdi, rsi
    rdi = v8259;

    // 0x142915636: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3070;

    // 0x14291563d: sub rdx, rax
    rdx = t240;

    // 0x142915644: add rax, rdi
    rax = v8252;

    // 0x142915647: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5685;

    // 0x14291564b: sub rcx, rax
    rcx = t241;

    // 0x14291564e: mov r8, qword ptr [rbp - 0x88]
    r8 = v5435;

    // 0x142915659: add rdi, rcx
    rdi = v8304;

    // 0x14291565c: sub rdx, rdi
    rdx = v8272;

    // 0x14291565f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5998;

    // 0x142915666: sub rdi, rax
    rdi = t242;

    // 0x142915669: add rax, rcx
    rax = v8284;

    // 0x14291566c: sub rdi, rcx
    rdi = v8326;

    // 0x14291566f: mov rcx, rdx
    rcx = v8316;

    // 0x142915672: mov r9, qword ptr [rbp - 0x28]
    r9 = v5599;

    // 0x14291567a: add rax, rcx
    rax = v8334;

    // 0x14291567d: sub rdi, rcx
    rdi = v8342;

    // 0x142915680: sub rdx, rcx
    rdx = v8316;

    // 0x142915683: mov r10, qword ptr [rbp - 0x20]
    r10 = v5891;

    // 0x14291568b: add rax, rdi
    rax = v8358;

    // 0x14291568e: mov rcx, rdx
    rcx = v8374;

    // 0x142915691: sub rcx, rdi
    rcx = v8396;

    // 0x142915694: mov r11, qword ptr [rbp - 0x18]
    r11 = v6006;

    // 0x14291569c: add rcx, rax
    rcx = v8388;

    // 0x1429156b1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4507;

    // 0x1429156bb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4981;

    // 0x1429156c3: add rax, rcx
    rax = v8433;

    // 0x1429156c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6088;

    // 0x1429156ca: sub rdx, rax
    rdx = t243;

    // 0x1429156d7: add rcx, rdx
    rcx = t244;

    // 0x1429156f2: add rdx, rcx
    rdx = v8487;

    // 0x142915723: add rcx, rdx
    rcx = v8530;

    // 0x14291572a: sub rdx, rcx
    rdx = v8526;

    // 0x142915737: add rsi, rdx
    rsi = v8552;

    // 0x14291573f: sub rdx, rsi
    rdx = v8544;

    // 0x14291574c: add rdi, rdx
    rdi = v8574;

    // 0x142915753: sub rdx, rdi
    rdx = v8566;

    // 0x142915760: add r8, rdx
    r8 = v8596;

    // 0x142915767: sub rdx, r8
    rdx = v8588;

    // 0x142915774: add r9, rdx
    r9 = v8618;

    // 0x14291577b: sub rdx, r9
    rdx = v8610;

    // 0x142915788: add r10, rdx
    r10 = v8640;

    // 0x14291578f: add rax, qword ptr [rbp - 0xa8]
    rax = v2966;

    // 0x142915796: add rax, rcx
    rax = v8654;

    // 0x142915799: add rax, rsi
    rax = v8662;

    // 0x14291579c: add rax, rdi
    rax = v8670;

    // 0x14291579f: add rax, r8
    rax = v8678;

    // 0x1429157a2: add rax, r9
    rax = v8686;

    // 0x1429157a5: add rax, r10
    rax = v8694;

    // 0x1429157bf: pop rbp
    rbp = v2057;

    // 0x140423540: mov rsp, r12
    rsp = v8184;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8060;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8073;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8086;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8099;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8112;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8125;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8138;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7573;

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
    rbx = v7647;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7679;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8412;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146aa3: mov rsi, rdx
    rsi = v8810;

    // 0x140146aa6: mov rdi, rcx
    rdi = v8754;

    // 0x140146ab3: imul rdx, rax
    rdx = t245;

    // 0x140146ab7: mov r15, rdx
    r15 = v8906;

    // 0x140146aba: shr r15, 0x20
    r15 = t246;

    // 0x140146abe: mov rcx, rdx
    rcx = v8906;

    // 0x140146ac1: shr rcx, 0x3c
    rcx = t247;

    // 0x140146ac5: mov r14, r15
    r14 = v8912;

    // 0x140146ac8: shr r14, cl
    r14 = t248;

    // 0x140146ad5: xor r14, rdx
    r14 = t249;

    // 0x140146ad8: imul r14, rax
    r14 = t250;

    // 0x140146adc: xor r14, rsi
    r14 = t251;

    // 0x140146adf: shr r15, cl
    r15 = t252;

    // 0x140146ae2: xor r15, rdx
    r15 = t253;

    // 0x140146ae5: imul r15, rax
    r15 = t254;

    // 0x140146ae9: xor r15, rsi
    r15 = t255;

    // 0x140146af6: imul rax, r14
    rax = t256;

    // 0x140146b01: neg rax
    rax = t257;

    // 0x140146b12: imul rax, r14
    rax = t258;

    // 0x140146b1d: neg rax
    rax = t259;

    // 0x140146b20: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140146b2e: imul rax, r15
    rax = t260;

    // 0x140146b3c: xor r8, rsi
    r8 = t261;

    // 0x140146b3f: xor r8, rax
    r8 = t262;

    // 0x140146b4c: and r9, rcx
    r9 = 0x0;

    // 0x140146b4f: shr rcx, 0x30
    rcx = 0x0;

    // 0x140146b5d: imul rax, r14
    rax = t263;

    // 0x140146b68: sub r10, rax
    r10 = t264;

    // 0x140146b6b: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042bb48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411ec931: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411ec942: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14291448f: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14291449e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe1;
    *(uint8_t*)0x7fff001fed7e = 0x2;
    *(uint8_t*)0x7fff001fed7d = 0x51;
    *(uint8_t*)0x7fff001fed7c = 0x80;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0x97;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1429144aa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t349;
    *(uint8_t*)0x7fff001fedee = t350;
    *(uint8_t*)0x7fff001feded = t351;
    *(uint8_t*)0x7fff001fedec = t352;
    *(uint8_t*)0x7fff001fedeb = t353;
    *(uint8_t*)0x7fff001fedea = t354;
    *(uint8_t*)0x7fff001fede9 = t355;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1429144b3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1429144bc: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1429144c8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x1429144e3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaef6f85baf96bc4f;

    // 0x1429144e9: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2876;

    // 0x1429144f9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaef6f85baf96bc50;

    // 0x14291453a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v2953;

    // 0x142914549: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2966;

    // 0x142914558: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t370;
    *(uint8_t*)0x7fff001fedbe = t371;
    *(uint8_t*)0x7fff001fedbd = t372;
    *(uint8_t*)0x7fff001fedbc = t373;
    *(uint8_t*)0x7fff001fedbb = t374;
    *(uint8_t*)0x7fff001fedba = t375;
    *(uint8_t*)0x7fff001fedb9 = t376;
    *(uint64_t*)0x7fff001fedb8 = v2979;

    // 0x142914564: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2992;

    // 0x142914570: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t377;
    *(uint8_t*)0x7fff001fed06 = t378;
    *(uint8_t*)0x7fff001fed05 = t379;
    *(uint8_t*)0x7fff001fed04 = t380;
    *(uint8_t*)0x7fff001fed03 = t381;
    *(uint8_t*)0x7fff001fed02 = t382;
    *(uint8_t*)0x7fff001fed01 = t383;
    *(uint64_t*)0x7fff001fed00 = v3005;

    // 0x14291457f: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t384;
    *(uint8_t*)0x7fff001fecfe = t385;
    *(uint8_t*)0x7fff001fecfd = t386;
    *(uint8_t*)0x7fff001fecfc = t387;
    *(uint8_t*)0x7fff001fecfb = t388;
    *(uint8_t*)0x7fff001fecfa = t389;
    *(uint8_t*)0x7fff001fecf9 = t390;
    *(uint64_t*)0x7fff001fecf8 = v3018;

    // 0x14291458e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t391;
    *(uint8_t*)0x7fff001fee2e = t392;
    *(uint8_t*)0x7fff001fee2d = t393;
    *(uint8_t*)0x7fff001fee2c = t394;
    *(uint8_t*)0x7fff001fee2b = t395;
    *(uint8_t*)0x7fff001fee2a = t396;
    *(uint8_t*)0x7fff001fee29 = t397;
    *(uint64_t*)0x7fff001fee28 = v3031;

    // 0x14291459a: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t398;
    *(uint8_t*)0x7fff001fed0e = t399;
    *(uint8_t*)0x7fff001fed0d = t400;
    *(uint8_t*)0x7fff001fed0c = t401;
    *(uint8_t*)0x7fff001fed0b = t402;
    *(uint8_t*)0x7fff001fed0a = t403;
    *(uint8_t*)0x7fff001fed09 = t404;
    *(uint64_t*)0x7fff001fed08 = v3044;

    // 0x1429145a9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t405;
    *(uint8_t*)0x7fff001feda6 = t406;
    *(uint8_t*)0x7fff001feda5 = t407;
    *(uint8_t*)0x7fff001feda4 = t408;
    *(uint8_t*)0x7fff001feda3 = t409;
    *(uint8_t*)0x7fff001feda2 = t410;
    *(uint8_t*)0x7fff001feda1 = t411;
    *(uint64_t*)0x7fff001feda0 = v3057;

    // 0x1429145b8: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v3070;

    // 0x1429145bf: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t388;
    *(uint8_t*)0x7fff001fecf2 = t389;
    *(uint8_t*)0x7fff001fecf1 = t390;
    *(uint64_t*)0x7fff001fecf0 = v3018;

    // 0x1429145e4: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7fff001fecf7 = t419;
    *(uint8_t*)0x7fff001fecf6 = t420;
    *(uint8_t*)0x7fff001fecf5 = t421;
    *(uint8_t*)0x7fff001fecf4 = t422;
    *(uint8_t*)0x7fff001fecf3 = t423;
    *(uint8_t*)0x7fff001fecf2 = t424;
    *(uint8_t*)0x7fff001fecf1 = t425;
    *(uint64_t*)0x7fff001fecf0 = v2947;

    // 0x142914609: mov qword ptr [r8 + rcx], r13
    *(uint8_t*)0x7fff001fecf7 = t377;
    *(uint8_t*)0x7fff001fecf6 = t378;
    *(uint8_t*)0x7fff001fecf5 = t379;
    *(uint8_t*)0x7fff001fecf4 = t380;
    *(uint8_t*)0x7fff001fecf3 = t381;
    *(uint8_t*)0x7fff001fecf2 = t382;
    *(uint8_t*)0x7fff001fecf1 = t383;
    *(uint64_t*)0x7fff001fecf0 = v3005;

    // 0x14291462e: mov qword ptr [r8 + rcx], r10
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x142914653: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fecf7 = t363;
    *(uint8_t*)0x7fff001fecf6 = t364;
    *(uint8_t*)0x7fff001fecf5 = t365;
    *(uint8_t*)0x7fff001fecf4 = t366;
    *(uint8_t*)0x7fff001fecf3 = t367;
    *(uint8_t*)0x7fff001fecf2 = t368;
    *(uint8_t*)0x7fff001fecf1 = t369;
    *(uint64_t*)0x7fff001fecf0 = v2953;

    // 0x142914678: mov qword ptr [r8 + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t405;
    *(uint8_t*)0x7fff001fecf6 = t406;
    *(uint8_t*)0x7fff001fecf5 = t407;
    *(uint8_t*)0x7fff001fecf4 = t408;
    *(uint8_t*)0x7fff001fecf3 = t409;
    *(uint8_t*)0x7fff001fecf2 = t410;
    *(uint8_t*)0x7fff001fecf1 = t411;
    *(uint64_t*)0x7fff001fecf0 = v3057;

    // 0x1429146a1: mov qword ptr [r8 + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t426;
    *(uint8_t*)0x7fff001fecf6 = t427;
    *(uint8_t*)0x7fff001fecf5 = t428;
    *(uint8_t*)0x7fff001fecf4 = t429;
    *(uint8_t*)0x7fff001fecf3 = t430;
    *(uint8_t*)0x7fff001fecf2 = t431;
    *(uint8_t*)0x7fff001fecf1 = t432;
    *(uint64_t*)0x7fff001fecf0 = v3335;

    // 0x1429146c6: mov qword ptr [rdi + rcx], r11
    *(uint8_t*)0x7fff001fecf7 = t398;
    *(uint8_t*)0x7fff001fecf6 = t399;
    *(uint8_t*)0x7fff001fecf5 = t400;
    *(uint8_t*)0x7fff001fecf4 = t401;
    *(uint8_t*)0x7fff001fecf3 = t402;
    *(uint8_t*)0x7fff001fecf2 = t403;
    *(uint8_t*)0x7fff001fecf1 = t404;
    *(uint64_t*)0x7fff001fecf0 = v3044;

    // 0x1429146ef: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t433;
    *(uint8_t*)0x7fff001fecf6 = t434;
    *(uint8_t*)0x7fff001fecf5 = t435;
    *(uint8_t*)0x7fff001fecf4 = t436;
    *(uint8_t*)0x7fff001fecf3 = t437;
    *(uint8_t*)0x7fff001fecf2 = t438;
    *(uint8_t*)0x7fff001fecf1 = t439;
    *(uint64_t*)0x7fff001fecf0 = v3421;

    // 0x142914724: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xf0;
    *(uint8_t*)0x7fff001fed16 = 0x1a;
    *(uint8_t*)0x7fff001fed15 = 0xd7;
    *(uint8_t*)0x7fff001fed14 = 0x4d;
    *(uint8_t*)0x7fff001fed13 = 0xcc;
    *(uint8_t*)0x7fff001fed12 = 0xcc;
    *(uint8_t*)0x7fff001fed11 = 0x24;
    *(uint64_t*)0x7fff001fed10 = v3464;

    // 0x142914742: mov qword ptr [r8 + rcx], rdi
    *(uint64_t*)0x7fff001fecf0 = v3445;

    // 0x142914774: mov qword ptr [r8 + rcx], rax
    *(uint64_t*)0x7fff001fecf0 = v3485;

    // 0x1429147a0: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fecf7 = t440;
    *(uint8_t*)0x7fff001fecf6 = t441;
    *(uint8_t*)0x7fff001fecf5 = t442;
    *(uint8_t*)0x7fff001fecf4 = t443;
    *(uint8_t*)0x7fff001fecf3 = t444;
    *(uint8_t*)0x7fff001fecf2 = t445;
    *(uint8_t*)0x7fff001fecf1 = t446;
    *(uint64_t*)0x7fff001fecf0 = v3603;

    // 0x1429147c0: cmp r8, rdi
    *(bytes<0>*)<sym> = t447;

    // 0x1429147c3: adc eax, 0
    *(bytes<0>*)<sym> = t448;

    // 0x1429147e0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc8adf5a6bcadfb51;

    // 0x1429147e7: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3705;

    // 0x1429147f7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc8adf5a6bcadfb52;

    // 0x142914845: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3805;

    // 0x14291484d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3824;

    // 0x14291486b: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xedeb7b2c63cbdd22;

    // 0x142914876: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t449;
    *(uint8_t*)0x7fff001fed1e = t450;
    *(uint8_t*)0x7fff001fed1d = t451;
    *(uint8_t*)0x7fff001fed1c = t452;
    *(uint8_t*)0x7fff001fed1b = t453;
    *(uint8_t*)0x7fff001fed1a = t454;
    *(uint8_t*)0x7fff001fed19 = t455;
    *(uint64_t*)0x7fff001fed18 = v3867;

    // 0x1429148f4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4026;

    // 0x142914967: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2908;

    // 0x14291496e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xad;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x16;
    *(uint8_t*)0x7fff001fed2c = 0x6c;
    *(uint8_t*)0x7fff001fed2b = 0xae;
    *(uint8_t*)0x7fff001fed2a = 0xa1;
    *(uint8_t*)0x7fff001fed29 = 0xd;
    *(uint64_t*)0x7fff001fed28 = v4181;

    // 0x14291498f: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x142914a10: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0x6a;
    *(uint64_t*)0x7fff001fed38 = v4362;

    // 0x142914a61: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x142914a83: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xd3;
    *(uint8_t*)0x7fff001fed26 = 0x4f;
    *(uint8_t*)0x7fff001fed25 = 0x2b;
    *(uint8_t*)0x7fff001fed24 = 0x56;
    *(uint8_t*)0x7fff001fed23 = 0x82;
    *(uint8_t*)0x7fff001fed22 = 0x4c;
    *(uint8_t*)0x7fff001fed21 = 0xfc;
    *(uint64_t*)0x7fff001fed20 = v4507;

    // 0x142914aac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4558;

    // 0x142914af4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4645;

    // 0x142914b3e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb6a1432b6ece424;

    // 0x142914b44: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4749;

    // 0x142914b58: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4766;

    // 0x142914c15: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4981;

    // 0x142914c6c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x142914c80: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5103;

    // 0x142914d8f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5435;

    // 0x142914de0: cmp rdi, rax
    *(bytes<0>*)<sym> = t457;

    // 0x142914e24: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5599;

    // 0x142914f14: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5891;

    // 0x142914f61: cmp r11, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x142914f87: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6006;

    // 0x142914f98: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v5685;

    // 0x142914fbe: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t466;
    *(uint8_t*)0x7fff001fedf6 = t467;
    *(uint8_t*)0x7fff001fedf5 = t468;
    *(uint8_t*)0x7fff001fedf4 = t469;
    *(uint8_t*)0x7fff001fedf3 = t470;
    *(uint8_t*)0x7fff001fedf2 = t471;
    *(uint8_t*)0x7fff001fedf1 = t472;
    *(uint64_t*)0x7fff001fedf0 = v6088;

    // 0x142914ff9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xc;
    *(uint8_t*)0x7fff001fed66 = 0x2a;
    *(uint8_t*)0x7fff001fed65 = 0x89;
    *(uint8_t*)0x7fff001fed64 = 0xe0;
    *(uint8_t*)0x7fff001fed63 = 0xc8;
    *(uint8_t*)0x7fff001fed62 = 0x28;
    *(uint8_t*)0x7fff001fed61 = 0x94;
    *(uint64_t*)0x7fff001fed60 = v6178;

    // 0x14291500a: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5998;

    // 0x142915052: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6277;

    // 0x14291508e: cmp rcx, r8
    *(bytes<0>*)<sym> = v6330;

    // 0x142915098: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142915116: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6581;

    // 0x142915158: and edi, 0x3c6cbd8
    *(bytes<0>*)<sym> = t473;

    // 0x142915163: cmp rcx, rsi
    *(bytes<0>*)<sym> = t474;

    // 0x142915169: or ebx, edi
    *(bytes<0>*)<sym> = t475;

    // 0x14291516b: cmp rsi, rdx
    *(bytes<0>*)<sym> = t476;

    // 0x14291516e: adc r12d, 0
    *(bytes<0>*)<sym> = t477;

    // 0x142915172: sub r12d, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x142915175: add r12d, 0x1e365ec
    *(bytes<0>*)<sym> = t479;

    // 0x1429151bb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6802;

    // 0x1429151cc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6836;

    // 0x1429151e4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v6868;

    // 0x142915235: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t480;
    *(uint8_t*)0x7fff001fedee = t481;
    *(uint8_t*)0x7fff001feded = t482;
    *(uint8_t*)0x7fff001fedec = t483;
    *(uint8_t*)0x7fff001fedeb = t484;
    *(uint8_t*)0x7fff001fedea = t485;
    *(uint8_t*)0x7fff001fede9 = t486;
    *(uint64_t*)0x7fff001fede8 = v6966;

    // 0x1429152a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t491;
    *(uint8_t*)0x7fff001fedfa = t492;
    *(uint8_t*)0x7fff001fedf9 = t493;
    *(uint64_t*)0x7fff001fedf8 = v7079;

    // 0x1429152bd: mov r11d, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1429152c0: or r11d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1429152d7: cmp r14, rax
    *(bytes<0>*)<sym> = t496;

    // 0x1429152de: add r15d, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x1429152e4: cmp r14, rax
    *(bytes<0>*)<sym> = t498;

    // 0x1429152e7: sbb r15d, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x1429152ea: add r15d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x142915335: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t501;
    *(uint8_t*)0x7fff001fedbe = t502;
    *(uint8_t*)0x7fff001fedbd = t503;
    *(uint8_t*)0x7fff001fedbc = t504;
    *(uint8_t*)0x7fff001fedbb = t505;
    *(uint8_t*)0x7fff001fedba = t506;
    *(uint8_t*)0x7fff001fedb9 = t507;
    *(uint64_t*)0x7fff001fedb8 = v7279;

    // 0x1429153ba: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe2;
    *(uint8_t*)0x7fff001fee06 = 0xa1;
    *(uint8_t*)0x7fff001fee05 = 0x53;
    *(uint8_t*)0x7fff001fee04 = 0xc5;
    *(uint8_t*)0x7fff001fee03 = 0x22;
    *(uint8_t*)0x7fff001fee02 = 0x74;
    *(uint8_t*)0x7fff001fee01 = 0xfd;
    *(uint64_t*)0x7fff001fee00 = v7427;

    // 0x1429153f7: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t508;
    *(uint8_t*)0x7fff001fee2e = t509;
    *(uint8_t*)0x7fff001fee2d = t510;
    *(uint8_t*)0x7fff001fee2c = t511;
    *(uint8_t*)0x7fff001fee2b = t512;
    *(uint8_t*)0x7fff001fee2a = t513;
    *(uint8_t*)0x7fff001fee29 = t514;
    *(uint64_t*)0x7fff001fee28 = v7489;

    // 0x1429154af: mov ecx, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x1429154b2: and ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1429154b4: add ecx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1429154b6: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t518;

    // 0x1429154c0: and ebx, r13d
    *(bytes<0>*)<sym> = t519;

    // 0x1429154c3: neg ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1429154c5: lea r14d, [r10 + rcx]
    *(bytes<0>*)<sym> = t521;

    // 0x1429154c9: add r14d, 0x74fdc2
    *(bytes<0>*)<sym> = t522;

    // 0x1429154d0: and r14d, r13d
    *(bytes<0>*)<sym> = t523;

    // 0x1429154e1: and ecx, 0xffa78a44
    *(bytes<0>*)<sym> = t524;

    // 0x1429154ea: cmp ebx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1429154f3: cmp r14d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x142915512: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v7811;

    // 0x142915516: add esi, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x14291551e: lea r11d, [rsi + rax]
    *(bytes<0>*)<sym> = t528;

    // 0x142915525: and ebx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x142915528: sub r11d, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x14291552b: sub r11d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x14291552e: and r13d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x142915543: and r10d, 0x1c542
    *(bytes<0>*)<sym> = t533;

    // 0x14291555a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0xdc;
    *(uint8_t*)0x7fff001fee22 = 0x35;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v7921;

    // 0x142915560: cmp ebx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x142915567: test esi, 0xffffff
    *(bytes<0>*)<sym> = t535;

    // 0x142915570: and eax, r9d
    *(bytes<0>*)<sym> = t536;

    // 0x142915573: or eax, edx
    *(bytes<0>*)<sym> = t537;

    // 0x142915575: or ecx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x142915578: neg ecx
    *(bytes<0>*)<sym> = t539;

    // 0x14291557c: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t540;

    // 0x142915585: and edx, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x14291558a: cmp r13d, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x14291559b: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = 0xc;
    *(uint8_t*)0x7fff001fee46 = 0x2a;
    *(uint8_t*)0x7fff001fee45 = 0x89;
    *(uint8_t*)0x7fff001fee44 = 0xe0;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x28;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v8047;

    // 0x1429155a5: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8060;

    // 0x1429155ad: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t543;
    *(uint8_t*)0x7fff001fee76 = t544;
    *(uint8_t*)0x7fff001fee75 = t545;
    *(uint8_t*)0x7fff001fee74 = t546;
    *(uint8_t*)0x7fff001fee73 = t547;
    *(uint8_t*)0x7fff001fee72 = t548;
    *(uint8_t*)0x7fff001fee71 = t549;
    *(uint64_t*)0x7fff001fee70 = v8073;

    // 0x1429155b5: mov qword ptr [rsi + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8086;

    // 0x1429155bd: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t550;
    *(uint8_t*)0x7fff001feece = t551;
    *(uint8_t*)0x7fff001feecd = t552;
    *(uint8_t*)0x7fff001feecc = t553;
    *(uint8_t*)0x7fff001feecb = t554;
    *(uint8_t*)0x7fff001feeca = t555;
    *(uint8_t*)0x7fff001feec9 = t556;
    *(uint64_t*)0x7fff001feec8 = v8099;

    // 0x1429155c8: mov qword ptr [rsi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t557;
    *(uint8_t*)0x7fff001fef2e = t558;
    *(uint8_t*)0x7fff001fef2d = t559;
    *(uint8_t*)0x7fff001fef2c = t560;
    *(uint8_t*)0x7fff001fef2b = t561;
    *(uint8_t*)0x7fff001fef2a = t562;
    *(uint8_t*)0x7fff001fef29 = t563;
    *(uint64_t*)0x7fff001fef28 = v8112;

    // 0x1429155d3: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xe2;
    *(uint8_t*)0x7fff001fef36 = 0xa1;
    *(uint8_t*)0x7fff001fef35 = 0x53;
    *(uint8_t*)0x7fff001fef34 = 0xc5;
    *(uint8_t*)0x7fff001fef33 = 0x22;
    *(uint8_t*)0x7fff001fef32 = 0x74;
    *(uint8_t*)0x7fff001fef31 = 0xfd;
    *(uint64_t*)0x7fff001fef30 = v8125;

    // 0x1429155de: mov qword ptr [rsi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t564;
    *(uint8_t*)0x7fff001fef3e = t565;
    *(uint8_t*)0x7fff001fef3d = t566;
    *(uint8_t*)0x7fff001fef3c = t567;
    *(uint8_t*)0x7fff001fef3b = t568;
    *(uint8_t*)0x7fff001fef3a = t569;
    *(uint8_t*)0x7fff001fef39 = t570;
    *(uint64_t*)0x7fff001fef38 = v8138;

    // 0x1429155e5: mov qword ptr [rsi + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t571;
    *(uint8_t*)0x7fff001fef46 = t572;
    *(uint8_t*)0x7fff001fef45 = t573;
    *(uint8_t*)0x7fff001fef44 = t574;
    *(uint8_t*)0x7fff001fef43 = t575;
    *(uint8_t*)0x7fff001fef42 = t576;
    *(uint8_t*)0x7fff001fef41 = t577;
    *(uint64_t*)0x7fff001fef40 = v7573;

    // 0x1429155ec: mov qword ptr [rsi + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t578;
    *(uint8_t*)0x7fff001fef96 = t579;
    *(uint8_t*)0x7fff001fef95 = t580;
    *(uint8_t*)0x7fff001fef94 = t581;
    *(uint8_t*)0x7fff001fef93 = t582;
    *(uint8_t*)0x7fff001fef92 = t583;
    *(uint8_t*)0x7fff001fef91 = t584;
    *(uint64_t*)0x7fff001fef90 = v7647;

    // 0x1429155f3: mov qword ptr [rsi + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t585;
    *(uint8_t*)0x7fff001fef9e = t586;
    *(uint8_t*)0x7fff001fef9d = t587;
    *(uint8_t*)0x7fff001fef9c = t588;
    *(uint8_t*)0x7fff001fef9b = t589;
    *(uint8_t*)0x7fff001fef9a = t590;
    *(uint8_t*)0x7fff001fef99 = t591;
    *(uint64_t*)0x7fff001fef98 = v7679;

    // 0x142915600: or ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x142915602: or ecx, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x142915605: imul ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t594;

    // 0x142915609: add eax, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x14291560c: add ecx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14291560e: add ecx, 0xffffe2a1
    *(bytes<0>*)<sym> = t597;

    // 0x14291569f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t598;
    *(uint8_t*)0x7fff001fefb6 = t599;
    *(uint8_t*)0x7fff001fefb5 = t600;
    *(uint8_t*)0x7fff001fefb4 = t601;
    *(uint8_t*)0x7fff001fefb3 = t602;
    *(uint8_t*)0x7fff001fefb2 = t603;
    *(uint8_t*)0x7fff001fefb1 = t604;
    *(uint64_t*)0x7fff001fefb0 = v8412;

    // 0x1429156f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8499;

    // 0x140423543: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x140423548;

    // 0x140423550: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x140423554;

    // 0x140146a98: push r15
    *(uint8_t*)0x7fff001feff7 = t605;
    *(uint8_t*)0x7fff001feff6 = t606;
    *(uint8_t*)0x7fff001feff5 = t607;
    *(uint8_t*)0x7fff001feff4 = t608;
    *(uint8_t*)0x7fff001feff3 = t609;
    *(uint8_t*)0x7fff001feff2 = t610;
    *(uint8_t*)0x7fff001feff1 = t611;
    *(uint64_t*)0x7fff001feff0 = v8790;

    // 0x140146a9a: push r14
    *(uint8_t*)0x7fff001fefef = t612;
    *(uint8_t*)0x7fff001fefee = t613;
    *(uint8_t*)0x7fff001fefed = t614;
    *(uint8_t*)0x7fff001fefec = t615;
    *(uint8_t*)0x7fff001fefeb = t616;
    *(uint8_t*)0x7fff001fefea = t617;
    *(uint8_t*)0x7fff001fefe9 = t618;
    *(uint64_t*)0x7fff001fefe8 = v8766;

    // 0x140146a9c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t619;
    *(uint8_t*)0x7fff001fefe6 = t620;
    *(uint8_t*)0x7fff001fefe5 = t621;
    *(uint8_t*)0x7fff001fefe4 = t622;
    *(uint8_t*)0x7fff001fefe3 = t623;
    *(uint8_t*)0x7fff001fefe2 = t624;
    *(uint8_t*)0x7fff001fefe1 = t625;
    *(uint64_t*)0x7fff001fefe0 = v8774;

    // 0x140146a9d: push rdi
    *(uint8_t*)0x7fff001fefdf = t626;
    *(uint8_t*)0x7fff001fefde = t627;
    *(uint8_t*)0x7fff001fefdd = t628;
    *(uint8_t*)0x7fff001fefdc = t629;
    *(uint8_t*)0x7fff001fefdb = t630;
    *(uint8_t*)0x7fff001fefda = t631;
    *(uint8_t*)0x7fff001fefd9 = t632;
    *(uint64_t*)0x7fff001fefd8 = v8806;

    // 0x140146a9e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t633;
    *(uint8_t*)0x7fff001fefd6 = t634;
    *(uint8_t*)0x7fff001fefd5 = t635;
    *(uint8_t*)0x7fff001fefd4 = t636;
    *(uint8_t*)0x7fff001fefd3 = t637;
    *(uint8_t*)0x7fff001fefd2 = t638;
    *(uint8_t*)0x7fff001fefd1 = t639;
    *(uint64_t*)0x7fff001fefd0 = v8804;

    // 0x140146acb: cmp rdi, -3
    *(bytes<0>*)<sym> = 0x3;

    // 0x140146b6b: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0x6b;
    *(uint64_t*)0x7fff001fef98 = 0x140146b6e;

    // 0xf29b21948cf8a9d1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t640;
    *(uint8_t*)0x2ac0ecab0fc00dca = t640;

    // 0xf29b21948cf8a9d3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t641;
    *(uint8_t*)0x2ac0ecab0fc00dca = t641;

    // 0xf29b21948cf8a9d5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t642;
    *(uint8_t*)0x2ac0ecab0fc00dca = t642;

    // 0xf29b21948cf8a9d7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t643;
    *(uint8_t*)0x2ac0ecab0fc00dca = t643;

    // 0xf29b21948cf8a9d9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t644;
    *(uint8_t*)0x2ac0ecab0fc00dca = t644;

    // 0xf29b21948cf8a9db: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t645;
    *(uint8_t*)0x2ac0ecab0fc00dca = t645;

    // 0xf29b21948cf8a9dd: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t646;
    *(uint8_t*)0x2ac0ecab0fc00dca = t646;

    // 0xf29b21948cf8a9df: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t647;
    *(uint8_t*)0x2ac0ecab0fc00dca = t647;

    // 0xf29b21948cf8a9e1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t648;
    *(uint8_t*)0x2ac0ecab0fc00dca = t648;

    // 0xf29b21948cf8a9e3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t649;
    *(uint8_t*)0x2ac0ecab0fc00dca = t649;

    // 0xf29b21948cf8a9e5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t650;
    *(uint8_t*)0x2ac0ecab0fc00dca = t650;

    // 0xf29b21948cf8a9e7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t651;
    *(uint8_t*)0x2ac0ecab0fc00dca = t651;

    // 0xf29b21948cf8a9e9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t652;
    *(uint8_t*)0x2ac0ecab0fc00dca = t652;

    // 0xf29b21948cf8a9eb: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t653;
    *(uint8_t*)0x2ac0ecab0fc00dca = t653;

    // 0xf29b21948cf8a9ed: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t654;
    *(uint8_t*)0x2ac0ecab0fc00dca = t654;

    // 0xf29b21948cf8a9ef: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t655;
    *(uint8_t*)0x2ac0ecab0fc00dca = t655;

    // 0xf29b21948cf8a9f1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t656;
    *(uint8_t*)0x2ac0ecab0fc00dca = t656;

    // 0xf29b21948cf8a9f3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t657;
    *(uint8_t*)0x2ac0ecab0fc00dca = t657;

    // 0xf29b21948cf8a9f5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t658;
    *(uint8_t*)0x2ac0ecab0fc00dca = t658;

    // 0xf29b21948cf8a9f7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t659;
    *(uint8_t*)0x2ac0ecab0fc00dca = t659;

    // 0xf29b21948cf8a9f9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t660;
    *(uint8_t*)0x2ac0ecab0fc00dca = t660;

    // 0xf29b21948cf8a9fb: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t661;
    *(uint8_t*)0x2ac0ecab0fc00dca = t661;

    // 0xf29b21948cf8a9fd: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t662;
    *(uint8_t*)0x2ac0ecab0fc00dca = t662;

    // 0xf29b21948cf8a9ff: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t663;
    *(uint8_t*)0x2ac0ecab0fc00dca = t663;

    // 0xf29b21948cf8aa01: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t664;
    *(uint8_t*)0x2ac0ecab0fc00dca = t664;

    // 0xf29b21948cf8aa03: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t665;
    *(uint8_t*)0x2ac0ecab0fc00dca = t665;

    // 0xf29b21948cf8aa05: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t666;
    *(uint8_t*)0x2ac0ecab0fc00dca = t666;

    // 0xf29b21948cf8aa07: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t667;
    *(uint8_t*)0x2ac0ecab0fc00dca = t667;

    // 0xf29b21948cf8aa09: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t668;
    *(uint8_t*)0x2ac0ecab0fc00dca = t668;

    // 0xf29b21948cf8aa0b: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t669;
    *(uint8_t*)0x2ac0ecab0fc00dca = t669;

    // 0xf29b21948cf8aa0d: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t670;
    *(uint8_t*)0x2ac0ecab0fc00dca = t670;

    // 0xf29b21948cf8aa0f: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t671;
    *(uint8_t*)0x2ac0ecab0fc00dca = t671;

    // 0xf29b21948cf8aa11: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t672;
    *(uint8_t*)0x2ac0ecab0fc00dca = t672;

    // 0xf29b21948cf8aa13: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t673;
    *(uint8_t*)0x2ac0ecab0fc00dca = t673;

    // 0xf29b21948cf8aa15: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t674;
    *(uint8_t*)0x2ac0ecab0fc00dca = t674;

    // 0xf29b21948cf8aa17: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t675;
    *(uint8_t*)0x2ac0ecab0fc00dca = t675;

    // 0xf29b21948cf8aa19: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t676;
    *(uint8_t*)0x2ac0ecab0fc00dca = t676;

    // 0xf29b21948cf8aa1b: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t677;
    *(uint8_t*)0x2ac0ecab0fc00dca = t677;

    // 0xf29b21948cf8aa1d: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t678;
    *(uint8_t*)0x2ac0ecab0fc00dca = t678;

    // 0xf29b21948cf8aa1f: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t679;
    *(uint8_t*)0x2ac0ecab0fc00dca = t679;

    // 0xf29b21948cf8aa21: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t680;
    *(uint8_t*)0x2ac0ecab0fc00dca = t680;

    // 0xf29b21948cf8aa23: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t681;
    *(uint8_t*)0x2ac0ecab0fc00dca = t681;

    // 0xf29b21948cf8aa25: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t682;
    *(uint8_t*)0x2ac0ecab0fc00dca = t682;
```
