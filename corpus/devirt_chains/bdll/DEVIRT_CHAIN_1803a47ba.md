# Devirtualized pseudocode — chain bdll_1803a47ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a47ba` |
| seed | `0x6890b58ac96a8c6d` |
| insns_emulated | `5013` |
| expected_insns | `1367` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5fdc9dea330bc803` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2434 |
| raw mem_writes | 6653 |
| stmts after lifting | 4511 |
| constant-only writes before fold | 2636 |
| constant-only writes after fold  | 2636 |
| byte-stores coalesced | 203 |
| stmts killed by DCE | 1990 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x2d53916f071f6efe
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5fdc9dea330bc805
```

## CSE common sub-expressions

```
    t1 = (v2971 ^ v2058)
    t2 = (v3004 - v3255)
    t3 = (v3257 + v3248)
    t4 = (v3273 + v3265)
    t5 = (v4072 * v2805)
    t6 = (v4078 & v4061)
    t7 = (v4074 >> 0x26)
    t8 = zext<?>(v4109)
    t9 = (v4110 << 0x26)
   t10 = (v4118 | v4080)
   t11 = (v4132 - v4125)
   t12 = (v4595 * v2927)
   t13 = (v4606 & v4608)
   t14 = (v4617 - v4552)
   t15 = (v4619 & v4608)
   t16 = (v4634 >> 0x26)
   t17 = zext<?>(v4651)
   t18 = zext<?>(v4668)
   t19 = zext<?>(v4679)
   t20 = zext<?>(v4687)
   t21 = (v4602 >> 0x3f)
   t22 = zext<?>(v4702)
   t23 = concat(extract<63:8>(v4703), (extract<7:0>(v4695) ^ extract<7:0>(v4687)))
   t24 = concat(extract<63:8>(v4703), ((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)))
   t25 = concat(extract<63:8>(v4703), (((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687)))
   t26 = (v4669 << 0x26)
   t27 = (v4726 | v4627)
   t28 = (v4742 ^ v4740)
   t29 = (v4744 * v4740)
   t30 = (v4755 >> 0x3c)
   t31 = (v4764 >> 0x20)
   t32 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t33 = (v4773 ^ v4751)
   t34 = (v4789 ^ v4787)
   t35 = (v4791 * v4787)
   t36 = (v4802 >> 0x3c)
   t37 = (v4811 >> 0x20)
   t38 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t39 = (v4780 * v4740)
   t40 = (v4820 ^ v4798)
   t41 = (v4831 * v4787)
   t42 = (v4838 ^ v4827)
   t43 = (v4851 ^ v4849)
   t44 = (v4853 * v4849)
   t45 = (v4864 >> 0x3c)
   t46 = (v4873 >> 0x20)
   t47 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t48 = (v4889 ^ v4842)
   t49 = (v4882 ^ v4860)
   t50 = (v4898 * v4849)
   t51 = (v4905 ^ v4827)
   t52 = (v4916 ^ v4909)
   t53 = (v4918 | v4891)
   t54 = (v4733 ^ v4932)
   t55 = (v4934 * v4932)
   t56 = (v4945 >> 0x3c)
   t57 = (v4954 >> 0x20)
   t58 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t59 = (v4963 ^ v4941)
   t60 = (v4970 * v4932)
   t61 = (v4977 ^ v4827)
   t62 = (v4988 ^ v4981)
   t63 = (v4990 | v4925)
   t64 = concat(extract<63:8>(v4703), ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687))))
   t65 = concat(extract<63:8>(v4997), ((v5002 == 0) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4997), (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687)))))
   t67 = zext<?>(v5015)
   t68 = concat(extract<63:8>(v5016), (extract<7:0>(v4695) ^ (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687))))))
   t69 = concat(extract<63:8>(v5016), ((extract<7:0>(v4695) ^ (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687))))) & extract<7:0>(v4695)))
   t70 = concat(extract<63:8>(v5016), (((extract<7:0>(v4695) ^ (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687))))) & extract<7:0>(v4695)) ^ (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687))))))
   t71 = zext<?>(v5040)
   t72 = (v5056 * v5041)
   t73 = (v6934 - v6942)
   t74 = (v6942 + v4029)
   t75 = (v7076 * v7072)
   t76 = (v7431 * v7429)
   t77 = (v7437 + v7433)
   t78 = (v7439 + v7411)
   t79 = (v7467 + v7459)
   t80 = (v7543 - v7539)
   t81 = (v7553 + v7545)
   t82 = (v7459 + v7940)
   t83 = (v7958 - v7539)
   t84 = (v7966 - v7772)
   t85 = (v7982 + v7974)
   t86 = (v7992 + v2792)
   t87 = (v8002 + v7539)
   t88 = (v8010 + v7772)
   t89 = (v8018 + v8030)
   t90 = (v8067 * v8061)
   t91 = (v8073 * v8069)
   t92 = (v8075 + v8063)
   t93 = (v8087 * v8069)
   t94 = (v8095 + v8089)
   t95 = (v8101 + v8089)
   t96 = (v8117 + v8384)
   t97 = (v8328 + v2805)
   t98 = (v8640 - v8384)
   t99 = (v8648 - v8384)
  t100 = (v8388 + v8674)
  t101 = (v8664 - v8674)
  t102 = (v8703 + v8678)
  t103 = (v8772 - v8774)
  t104 = (v8800 + v8774)
  t105 = concat(extract<63:8>(v8850), (v5039 ^ 0x1))
  t106 = zext<?>(v8860)
  t107 = (v8863 * v8870)
  t108 = (v8876 * v8872)
  t109 = (v8977 * v8872)
  t110 = (v9027 - v8870)
  t111 = (v9039 + v9029)
  t112 = (v9019 + v9031)
  t113 = (v9031 + v8970)
  t114 = (v9049 - v9067)
  t115 = (v8979 - v9067)
  t116 = (v9041 + v9067)
  t117 = (v9079 - v9097)
  t118 = (v9095 + v9097)
  t119 = (v9109 + v9117)
  t120 = (v9158 * v9160)
  t121 = (v9176 * v8848)
  t122 = (v9184 * v8848)
  t123 = (v9192 * v8848)
  t124 = (v9217 * v8848)
  t125 = (v9178 * v9168)
  t126 = (v9162 - v9246)
  t127 = (v9168 - v9290)
  t128 = -(v9246)
  t129 = (v9345 - v9333)
  t130 = (v9298 - v9333)
  t131 = (v9367 - v9363)
  t132 = (v9481 + v9333)
  t133 = (v9489 + v9383)
  t134 = (v9497 + v9385)
  t135 = (v9651 + v9186)
  t136 = (v9653 + v7411)
  t137 = (v9683 + v9675)
  t138 = (v9675 + v7940)
  t139 = (v9693 - v9701)
  t140 = (v9713 + v9705)
  t141 = (v9180 + v2792)
  t142 = (v9731 + v9701)
  t143 = (v9747 + v9739)
  t144 = (v9780 + v9782)
  t145 = (v9804 + v9796)
  t146 = (v9796 - v9814)
  t147 = (v9826 + v9818)
  t148 = (v9818 - v9836)
  t149 = (v9850 + v9848)
  t150 = (v9864 + v2818)
  t151 = (v9874 + v9814)
  t152 = (v9882 + v9836)
  t153 = (v9898 + v8040)
  t154 = (v9914 + v9906)
  t155 = (v9993 ^ v9991)
  t156 = concat(0x0, (((~(v10027) & ~(v10031)) == 1) ? 0x1 : 0x0))
  t157 = (v10069 - v9995)
  t158 = (v10092 + v10084)
  t159 = (v10094 * v10035)
  t160 = (v9995 + v9989)
  t161 = (v10119 + v10115)
  t162 = (v10554 ^ v9991)
  t163 = (v10588 - v10556)
  t164 = (v10590 + v10580)
  t165 = (v10590 + v10071)
  t166 = (v10556 + v10578)
  t167 = (v10784 * v10808)
  t168 = (v10800 + v10810)
  t169 = (v11009 ^ v10563)
  t170 = (v11018 - v11011)
  t171 = (v10580 + v11020)
  t172 = (v11020 + v10061)
  t173 = (v11011 + v9989)
  t174 = (v11155 - v11171)
  t175 = (v11163 + v11171)
  t176 = (v11175 * v10808)
  t177 = (v11183 + v11191)
  t178 = (v11207 & v11209)
  t179 = (0x108 + v9974)
  t180 = (v11218 & v11209)
  t181 = (v9974 >> 0x23)
  t182 = zext<?>(v11242)
  t183 = (v11243 << 0x23)
  t184 = (v11220 - v11300)
  t185 = (v11302 + v11251)
  t186 = (v11310 * v10808)
  t187 = zext<?>(v12599)
  t188 = concat(extract<63:8>(v12600), ((((~(v10027) & ~(v10031)) == 1) ? 0x1 : 0x0) & v10573))
  t189 = zext<?>(v12610)
  t190 = (v12444 * v12611)
  t191 = concat(extract<63:8>(v12611), 0x0)
  t192 = (v12831 - v12624)
  t193 = (v12847 + v12839)
  t194 = (v12261 + v9961)
  t195 = (v12873 + v12624)
  t196 = (v12889 + v12881)
  t197 = (v12935 * v12937)
  t198 = (v12971 * v12937)
  t199 = (v13016 * v12937)
  t200 = (v12937 * v12957)
  t201 = -(v13036)
  t202 = (v13022 + v13040)
  t203 = (v12989 + v13060)
  t204 = (v13026 - v13060)
  t205 = (v13106 * v13134)
  t206 = (v13156 + v13098)
  t207 = (v13307 & v13309)
  t208 = (v13311 + v13311)
  t209 = (v13299 + v13309)
  t210 = (v13326 - v13318)
  t211 = (v13338 >> 0x22)
  t212 = zext<?>(v13358)
  t213 = (v13394 * v13368)
  t214 = (v13328 & v13420)
  t215 = (v13436 >> 0x23)
  t216 = zext<?>(v13460)
  t217 = (v13330 & v13420)
  t218 = zext<?>(v13486)
  t219 = (v13487 << 0x23)
  t220 = (v13503 + v13469)
  t221 = -(v13368)
  t222 = (v13368 * v13380)
  t223 = (v13510 + v13520)
  t224 = -(v13542)
  t225 = (v13528 + v13546)
  t226 = (v13412 + v13566)
  t227 = (v13532 - v13566)
  t228 = (v13584 ^ v13586)
  t229 = (v13595 + v13588)
  t230 = (v13597 ^ v13309)
  t231 = (v13605 + v13520)
  t232 = (v13612 - v13542)
  t233 = (v13686 * v13694)
  t234 = (v13696 + v13678)
  t235 = (v13760 * v13762)
  t236 = (v13762 - v13768)
  t237 = (v13764 - v13786)
  t238 = (v13899 + v13770)
  t239 = (v13917 ^ v13586)
  t240 = (v13857 + v13919)
  t241 = (v13928 - v13768)
  t242 = (v13936 - v13895)
  t243 = (v14018 + v14010)
  t244 = (v14020 * v13694)
  t245 = (v14056 + v14028)
  t246 = (v14337 | v14251)
  t247 = (v14351 * v14344)
  t248 = (v14357 + v14353)
  t249 = (v14359 * v10174)
  t250 = (v14382 * v14384)
  t251 = (v14416 * v14384)
  t252 = (v14384 * v14402)
  t253 = -(v14434)
  t254 = (v14422 + v14438)
  t255 = (v14408 + v14458)
  t256 = (v14426 - v14458)
  t257 = (v14504 * v14251)
  t258 = (v14512 + v14496)
  t259 = (v14524 ^ v13926)
  t260 = (v14533 * v14535)
  t261 = (v14537 - v14526)
  t262 = (v14541 + v14549)
  t263 = (v14567 * v14535)
  t264 = (v14573 - v14526)
  t265 = (v14581 + v14549)
  t266 = (v14605 - v14526)
  t267 = (v14613 + v14549)
  t268 = (v14645 - v14651)
  t269 = (v14637 + v14651)
  t270 = (v14551 - v14655)
  t271 = -(v14655)
  t272 = (v14745 + v14737)
  t273 = (v14729 * v13134)
  t274 = (v14747 + v14755)
  t275 = (v14794 + v14802)
  t276 = (v14844 * v14802)
  t277 = (v14851 + v14794)
  t278 = (v14935 * v13134)
  t279 = (v14943 + v14951)
  t280 = zext<?>(v15226)
  t281 = zext<?>(v15229)
  t282 = zext<?>(v15239)
  t283 = zext<?>(v15248)
  t284 = concat(extract<63:8>(v15353), 0x1)
  t285 = concat(extract<63:8>(v15457), ~(extract<7:0>(v15457)))
  t286 = concat(extract<63:8>(v15457), (~(extract<7:0>(v15457)) | ((v10006 == 1) ? 0x1 : 0x0)))
  t287 = zext<?>(v15469)
  t288 = zext<?>(v15472)
  t289 = (v15491 * v15482)
  t290 = zext<?>(v15595)
  t291 = zext<?>(v15604)
  t292 = (v15613 - v15605)
  t293 = (v15615 * v15482)
  t294 = (v15623 + v15605)
  t295 = (v15710 | v12611)
  t296 = (v15746 | v12041)
  t297 = (v15753 | v11835)
  t298 = (v15760 | v11924)
  t299 = (v15790 * v15783)
  t300 = (v15796 + v15792)
  t301 = (v16115 + v16107)
  t302 = (v16222 * v12611)
  t303 = (v16212 - v16230)
  t304 = (v16242 + v16234)
  t305 = (v16296 + v16230)
  t306 = (v16320 + v16312)
  t307 = (v16322 + v12916)
  t308 = (v16516 * v16514)
  t309 = (v16522 >> 0x20)
  t310 = (v16531 >> 0x3c)
  t311 = (v16524 >> (zext<64>(extract<7:0>(v16533)) & 0x3f))
  t312 = (v16540 ^ v16518)
  t313 = (v16549 * v16514)
  t314 = (v16556 ^ v16512)
  t315 = (v16567 * v16560)
  t316 = -(v16569)
  t317 = (v16585 * v16560)
  t318 = -(v16587)
  t319 = (v16603 * v16560)
  t320 = -(v16605)
  t321 = (v16621 * v16560)
  t322 = (v16627 ^ v16512)
  t323 = (v16629 ^ v16623)
  t324 = (v16643 * v16560)
  t325 = (v16649 - v16645)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2247)
  t383 = extract<55:48>(v2247)
  t384 = extract<47:40>(v2247)
  t385 = extract<39:32>(v2247)
  t386 = extract<31:24>(v2247)
  t387 = extract<23:16>(v2247)
  t388 = extract<15:8>(v2247)
  t389 = extract<63:56>(v2058)
  t390 = extract<55:48>(v2058)
  t391 = extract<47:40>(v2058)
  t392 = extract<39:32>(v2058)
  t393 = extract<31:24>(v2058)
  t394 = extract<23:16>(v2058)
  t395 = extract<15:8>(v2058)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2805)
  t411 = extract<55:48>(v2805)
  t412 = extract<47:40>(v2805)
  t413 = extract<39:32>(v2805)
  t414 = extract<31:24>(v2805)
  t415 = extract<23:16>(v2805)
  t416 = extract<15:8>(v2805)
  t417 = extract<63:56>(v2875)
  t418 = extract<55:48>(v2875)
  t419 = extract<47:40>(v2875)
  t420 = extract<39:32>(v2875)
  t421 = extract<31:24>(v2875)
  t422 = extract<23:16>(v2875)
  t423 = extract<15:8>(v2875)
  t424 = extract<63:56>(v2927)
  t425 = extract<55:48>(v2927)
  t426 = extract<47:40>(v2927)
  t427 = extract<39:32>(v2927)
  t428 = extract<31:24>(v2927)
  t429 = extract<23:16>(v2927)
  t430 = extract<15:8>(v2927)
  t431 = extract<63:56>(v2973)
  t432 = extract<55:48>(v2973)
  t433 = extract<47:40>(v2973)
  t434 = extract<39:32>(v2973)
  t435 = extract<31:24>(v2973)
  t436 = extract<23:16>(v2973)
  t437 = extract<15:8>(v2973)
  t438 = extract<63:56>(v3006)
  t439 = extract<55:48>(v3006)
  t440 = extract<47:40>(v3006)
  t441 = extract<39:32>(v3006)
  t442 = extract<31:24>(v3006)
  t443 = extract<23:16>(v3006)
  t444 = extract<15:8>(v3006)
  t445 = extract<63:56>(v3021)
  t446 = extract<55:48>(v3021)
  t447 = extract<47:40>(v3021)
  t448 = extract<39:32>(v3021)
  t449 = extract<31:24>(v3021)
  t450 = extract<23:16>(v3021)
  t451 = extract<15:8>(v3021)
  t452 = (extract<31:0>(v4094) + zext<?>(v4103))
  t453 = (v4627 - v4610)
  t454 = (extract<31:0>(v4636) + zext<?>(v4645))
  t455 = (v4651 + 0xffffffff)
  t456 = (v4668 >> 0x19)
  t457 = (v4679 & 0x1)
  t458 = extract<31:0>(v4695)
  t459 = (((extract<7:0>(v4695) ^ (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687))))) & extract<7:0>(v4695)) ^ (((v5002 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4695) ^ extract<7:0>(v4687)) & extract<7:0>(v4695)) ^ extract<7:0>(v4687)))))
  t460 = zext<?>(v5039)
  t461 = extract<63:56>(v5041)
  t462 = extract<55:48>(v5041)
  t463 = extract<47:40>(v5041)
  t464 = extract<39:32>(v5041)
  t465 = extract<31:24>(v5040)
  t466 = extract<23:16>(v5040)
  t467 = extract<15:8>(v5040)
  t468 = extract<63:56>(v5058)
  t469 = extract<55:48>(v5058)
  t470 = extract<47:40>(v5058)
  t471 = extract<39:32>(v5058)
  t472 = extract<31:24>(v5058)
  t473 = extract<23:16>(v5058)
  t474 = extract<15:8>(v5058)
  t475 = extract<63:56>(v7078)
  t476 = extract<55:48>(v7078)
  t477 = extract<47:40>(v7078)
  t478 = extract<39:32>(v7078)
  t479 = extract<31:24>(v7078)
  t480 = extract<23:16>(v7078)
  t481 = extract<15:8>(v7078)
  t482 = extract<63:56>(v8040)
  t483 = extract<55:48>(v8040)
  t484 = extract<47:40>(v8040)
  t485 = extract<39:32>(v8040)
  t486 = extract<31:24>(v8040)
  t487 = extract<23:16>(v8040)
  t488 = extract<15:8>(v8040)
  t489 = extract<63:56>(v8717)
  t490 = extract<55:48>(v8717)
  t491 = extract<47:40>(v8717)
  t492 = extract<39:32>(v8717)
  t493 = extract<31:24>(v8717)
  t494 = extract<23:16>(v8717)
  t495 = extract<15:8>(v8717)
  t496 = extract<63:56>(v8707)
  t497 = extract<55:48>(v8707)
  t498 = extract<47:40>(v8707)
  t499 = extract<39:32>(v8707)
  t500 = extract<31:24>(v8707)
  t501 = extract<23:16>(v8707)
  t502 = extract<15:8>(v8707)
  t503 = extract<63:56>(v8804)
  t504 = extract<55:48>(v8804)
  t505 = extract<47:40>(v8804)
  t506 = extract<39:32>(v8804)
  t507 = extract<31:24>(v8804)
  t508 = extract<23:16>(v8804)
  t509 = extract<15:8>(v8804)
  t510 = (v5039 ^ 0x1)
  t511 = zext<?>(v8859)
  t512 = extract<63:56>(v9121)
  t513 = extract<55:48>(v9121)
  t514 = extract<47:40>(v9121)
  t515 = extract<39:32>(v9121)
  t516 = extract<31:24>(v9121)
  t517 = extract<23:16>(v9121)
  t518 = extract<15:8>(v9121)
  t519 = extract<63:56>(v9200)
  t520 = extract<55:48>(v9200)
  t521 = extract<47:40>(v9200)
  t522 = extract<39:32>(v9200)
  t523 = extract<31:24>(v9200)
  t524 = extract<23:16>(v9200)
  t525 = extract<15:8>(v9200)
  t526 = extract<63:56>(v9225)
  t527 = extract<55:48>(v9225)
  t528 = extract<47:40>(v9225)
  t529 = extract<39:32>(v9225)
  t530 = extract<31:24>(v9225)
  t531 = extract<23:16>(v9225)
  t532 = extract<15:8>(v9225)
  t533 = extract<63:56>(v9466)
  t534 = extract<55:48>(v9466)
  t535 = extract<47:40>(v9466)
  t536 = extract<39:32>(v9466)
  t537 = extract<31:24>(v9466)
  t538 = extract<23:16>(v9466)
  t539 = extract<15:8>(v9466)
  t540 = extract<63:56>(v9505)
  t541 = extract<55:48>(v9505)
  t542 = extract<47:40>(v9505)
  t543 = extract<39:32>(v9505)
  t544 = extract<31:24>(v9505)
  t545 = extract<23:16>(v9505)
  t546 = extract<15:8>(v9505)
  t547 = extract<63:56>(v9761)
  t548 = extract<55:48>(v9761)
  t549 = extract<47:40>(v9761)
  t550 = extract<39:32>(v9761)
  t551 = extract<31:24>(v9761)
  t552 = extract<23:16>(v9761)
  t553 = extract<15:8>(v9761)
  t554 = extract<63:56>(v9934)
  t555 = extract<55:48>(v9934)
  t556 = extract<47:40>(v9934)
  t557 = extract<39:32>(v9934)
  t558 = extract<31:24>(v9934)
  t559 = extract<23:16>(v9934)
  t560 = extract<15:8>(v9934)
  t561 = extract<63:56>(v9961)
  t562 = extract<55:48>(v9961)
  t563 = extract<47:40>(v9961)
  t564 = extract<39:32>(v9961)
  t565 = extract<31:24>(v9961)
  t566 = extract<23:16>(v9961)
  t567 = extract<15:8>(v9961)
  t568 = extract<63:56>(v9976)
  t569 = extract<55:48>(v9976)
  t570 = extract<47:40>(v9976)
  t571 = extract<39:32>(v9976)
  t572 = extract<31:24>(v9976)
  t573 = extract<23:16>(v9976)
  t574 = extract<15:8>(v9976)
  t575 = (v9991 - v10002)
  t576 = ((v10006 == 1) ? 0x1 : 0x0)
  t577 = (v9991 - v10016)
  t578 = extract<63:56>(v10135)
  t579 = extract<55:48>(v10135)
  t580 = extract<47:40>(v10135)
  t581 = extract<39:32>(v10135)
  t582 = extract<31:24>(v10135)
  t583 = extract<23:16>(v10135)
  t584 = extract<15:8>(v10135)
  t585 = extract<63:56>(v10148)
  t586 = extract<55:48>(v10148)
  t587 = extract<47:40>(v10148)
  t588 = extract<39:32>(v10148)
  t589 = extract<31:24>(v10148)
  t590 = extract<23:16>(v10148)
  t591 = extract<15:8>(v10148)
  t592 = extract<63:56>(v10174)
  t593 = extract<55:48>(v10174)
  t594 = extract<47:40>(v10174)
  t595 = extract<39:32>(v10174)
  t596 = extract<31:24>(v10174)
  t597 = extract<23:16>(v10174)
  t598 = extract<15:8>(v10174)
  t599 = extract<63:56>(v10187)
  t600 = extract<55:48>(v10187)
  t601 = extract<47:40>(v10187)
  t602 = extract<39:32>(v10187)
  t603 = extract<31:24>(v10187)
  t604 = extract<23:16>(v10187)
  t605 = extract<15:8>(v10187)
  t606 = extract<63:56>(v10200)
  t607 = extract<55:48>(v10200)
  t608 = extract<47:40>(v10200)
  t609 = extract<39:32>(v10200)
  t610 = extract<31:24>(v10200)
  t611 = extract<23:16>(v10200)
  t612 = extract<15:8>(v10200)
  t613 = extract<63:56>(v10213)
  t614 = extract<55:48>(v10213)
  t615 = extract<47:40>(v10213)
  t616 = extract<39:32>(v10213)
  t617 = extract<31:24>(v10213)
  t618 = extract<23:16>(v10213)
  t619 = extract<15:8>(v10213)
  t620 = extract<63:56>(v10239)
  t621 = extract<55:48>(v10239)
  t622 = extract<47:40>(v10239)
  t623 = extract<39:32>(v10239)
  t624 = extract<31:24>(v10239)
  t625 = extract<23:16>(v10239)
  t626 = extract<15:8>(v10239)
  t627 = extract<63:56>(v10265)
  t628 = extract<55:48>(v10265)
  t629 = extract<47:40>(v10265)
  t630 = extract<39:32>(v10265)
  t631 = extract<31:24>(v10265)
  t632 = extract<23:16>(v10265)
  t633 = extract<15:8>(v10265)
  t634 = extract<63:56>(v9991)
  t635 = extract<55:48>(v9991)
  t636 = extract<47:40>(v9991)
  t637 = extract<39:32>(v9991)
  t638 = extract<31:24>(v9991)
  t639 = extract<23:16>(v9991)
  t640 = extract<15:8>(v9991)
  t641 = (v11220 - v11211)
  t642 = (extract<31:0>(v11227) + zext<?>(v11236))
  t643 = extract<31:0>(v12597)
  t644 = ((((~(v10027) & ~(v10031)) == 1) ? 0x1 : 0x0) & v10573)
  t645 = zext<?>(v12609)
  t646 = extract<63:56>(v12611)
  t647 = extract<55:48>(v12611)
  t648 = extract<47:40>(v12611)
  t649 = extract<39:32>(v12611)
  t650 = extract<31:24>(v12610)
  t651 = extract<23:16>(v12610)
  t652 = extract<15:8>(v12610)
  t653 = extract<63:56>(v12916)
  t654 = extract<55:48>(v12916)
  t655 = extract<47:40>(v12916)
  t656 = extract<39:32>(v12916)
  t657 = extract<31:24>(v12916)
  t658 = extract<23:16>(v12916)
  t659 = extract<15:8>(v12916)
  t660 = extract<63:56>(v13114)
  t661 = extract<55:48>(v13114)
  t662 = extract<47:40>(v13114)
  t663 = extract<39:32>(v13114)
  t664 = extract<63:56>(v13134)
  t665 = extract<55:48>(v13134)
  t666 = extract<47:40>(v13134)
  t667 = extract<39:32>(v13134)
  t668 = extract<63:56>(v13200)
  t669 = extract<55:48>(v13200)
  t670 = extract<47:40>(v13200)
  t671 = extract<39:32>(v13200)
  t672 = extract<31:24>(v13200)
  t673 = extract<23:16>(v13200)
  t674 = extract<15:8>(v13200)
  t675 = (extract<31:0>(v13340) & 0x65c8734)
  t676 = (v13429 - v13422)
  t677 = ((0x32e439a + extract<31:0>(v13438)) + zext<?>(v13454))
  t678 = (v13429 - v13469)
  t679 = (v13460 - (v13358 + zext<?>(v13480)))
  t680 = extract<63:56>(v13700)
  t681 = extract<55:48>(v13700)
  t682 = extract<47:40>(v13700)
  t683 = extract<39:32>(v13700)
  t684 = extract<31:24>(v13700)
  t685 = extract<23:16>(v13700)
  t686 = extract<15:8>(v13700)
  t687 = extract<63:56>(v14064)
  t688 = extract<55:48>(v14064)
  t689 = extract<47:40>(v14064)
  t690 = extract<39:32>(v14064)
  t691 = extract<31:24>(v14064)
  t692 = extract<23:16>(v14064)
  t693 = extract<15:8>(v14064)
  t694 = extract<63:56>(v14367)
  t695 = extract<55:48>(v14367)
  t696 = extract<47:40>(v14367)
  t697 = extract<39:32>(v14367)
  t698 = extract<31:24>(v14367)
  t699 = extract<23:16>(v14367)
  t700 = extract<15:8>(v14367)
  t701 = extract<63:56>(v14759)
  t702 = extract<55:48>(v14759)
  t703 = extract<47:40>(v14759)
  t704 = extract<39:32>(v14759)
  t705 = extract<31:24>(v14759)
  t706 = extract<23:16>(v14759)
  t707 = extract<15:8>(v14759)
  t708 = extract<31:0>(v15224)
  t709 = (v15226 ^ 0x89af8b70)
  t710 = -(v15229)
  t711 = (v15239 + 0x7bfc38cd)
  t712 = extract<63:56>(v15264)
  t713 = extract<55:48>(v15264)
  t714 = extract<47:40>(v15264)
  t715 = extract<39:32>(v15264)
  t716 = extract<31:24>(v15264)
  t717 = extract<23:16>(v15264)
  t718 = extract<15:8>(v15264)
  t719 = extract<63:56>(v15279)
  t720 = extract<55:48>(v15279)
  t721 = extract<47:40>(v15279)
  t722 = extract<39:32>(v15279)
  t723 = extract<31:24>(v15279)
  t724 = extract<23:16>(v15279)
  t725 = extract<15:8>(v15279)
  t726 = extract<63:56>(v15292)
  t727 = extract<55:48>(v15292)
  t728 = extract<47:40>(v15292)
  t729 = extract<39:32>(v15292)
  t730 = extract<31:24>(v15292)
  t731 = extract<23:16>(v15292)
  t732 = extract<15:8>(v15292)
  t733 = extract<63:56>(v15305)
  t734 = extract<55:48>(v15305)
  t735 = extract<47:40>(v15305)
  t736 = extract<39:32>(v15305)
  t737 = extract<31:24>(v15305)
  t738 = extract<23:16>(v15305)
  t739 = extract<15:8>(v15305)
  t740 = extract<63:56>(v15329)
  t741 = extract<55:48>(v15329)
  t742 = extract<47:40>(v15329)
  t743 = extract<39:32>(v15329)
  t744 = extract<31:24>(v15329)
  t745 = extract<23:16>(v15329)
  t746 = extract<15:8>(v15329)
  t747 = extract<63:56>(v14516)
  t748 = extract<55:48>(v14516)
  t749 = extract<47:40>(v14516)
  t750 = extract<39:32>(v14516)
  t751 = extract<31:24>(v14516)
  t752 = extract<23:16>(v14516)
  t753 = extract<15:8>(v14516)
  t754 = extract<63:56>(v15353)
  t755 = extract<55:48>(v15353)
  t756 = extract<47:40>(v15353)
  t757 = extract<39:32>(v15353)
  t758 = extract<31:24>(v15353)
  t759 = extract<23:16>(v15353)
  t760 = extract<15:8>(v15353)
  t761 = extract<63:56>(v14955)
  t762 = extract<55:48>(v14955)
  t763 = extract<47:40>(v14955)
  t764 = extract<39:32>(v14955)
  t765 = extract<31:24>(v14955)
  t766 = extract<23:16>(v14955)
  t767 = extract<15:8>(v14955)
  t768 = (~(extract<7:0>(v15457)) | ((v10006 == 1) ? 0x1 : 0x0))
  t769 = zext<?>(v15468)
  t770 = (v15469 & 0x1)
  t771 = extract<63:56>(v15503)
  t772 = extract<55:48>(v15503)
  t773 = extract<47:40>(v15503)
  t774 = extract<39:32>(v15503)
  t775 = extract<31:24>(v15503)
  t776 = extract<23:16>(v15503)
  t777 = extract<15:8>(v15503)
  t778 = (v15248 + v15229)
  t779 = (v15595 + 0x8403c733)
  t780 = extract<63:56>(v15627)
  t781 = extract<55:48>(v15627)
  t782 = extract<47:40>(v15627)
  t783 = extract<39:32>(v15627)
  t784 = extract<31:24>(v15627)
  t785 = extract<23:16>(v15627)
  t786 = extract<15:8>(v15627)
  t787 = extract<63:56>(v15823)
  t788 = extract<55:48>(v15823)
  t789 = extract<47:40>(v15823)
  t790 = extract<39:32>(v15823)
  t791 = extract<31:24>(v15823)
  t792 = extract<23:16>(v15823)
  t793 = extract<15:8>(v15823)
  t794 = extract<63:56>(v16131)
  t795 = extract<55:48>(v16131)
  t796 = extract<47:40>(v16131)
  t797 = extract<39:32>(v16131)
  t798 = extract<31:24>(v16131)
  t799 = extract<23:16>(v16131)
  t800 = extract<15:8>(v16131)
  t801 = extract<63:56>(v16388)
  t802 = extract<55:48>(v16388)
  t803 = extract<47:40>(v16388)
  t804 = extract<39:32>(v16388)
  t805 = extract<31:24>(v16388)
  t806 = extract<23:16>(v16388)
  t807 = extract<15:8>(v16388)
  t808 = extract<63:56>(v16392)
  t809 = extract<55:48>(v16392)
  t810 = extract<47:40>(v16392)
  t811 = extract<39:32>(v16392)
  t812 = extract<31:24>(v16392)
  t813 = extract<23:16>(v16392)
  t814 = extract<15:8>(v16392)
  t815 = extract<63:56>(v16408)
  t816 = extract<55:48>(v16408)
  t817 = extract<47:40>(v16408)
  t818 = extract<39:32>(v16408)
  t819 = extract<31:24>(v16408)
  t820 = extract<23:16>(v16408)
  t821 = extract<15:8>(v16408)
  t822 = extract<63:56>(v16366)
  t823 = extract<55:48>(v16366)
  t824 = extract<47:40>(v16366)
  t825 = extract<39:32>(v16366)
  t826 = extract<31:24>(v16366)
  t827 = extract<23:16>(v16366)
  t828 = extract<15:8>(v16366)
  t829 = extract<63:56>(v16400)
  t830 = extract<55:48>(v16400)
  t831 = extract<47:40>(v16400)
  t832 = extract<39:32>(v16400)
  t833 = extract<31:24>(v16400)
  t834 = extract<23:16>(v16400)
  t835 = extract<15:8>(v16400)
  t836 = extract<7:0>(v16645)
  t837 = (0x2 * extract<7:0>(v16645))
  t838 = (0x3 * extract<7:0>(v16645))
  t839 = (0x4 * extract<7:0>(v16645))
  t840 = (0x5 * extract<7:0>(v16645))
  t841 = (0x6 * extract<7:0>(v16645))
  t842 = (0x7 * extract<7:0>(v16645))
  t843 = (0x8 * extract<7:0>(v16645))
  t844 = (0x9 * extract<7:0>(v16645))
  t845 = (0xa * extract<7:0>(v16645))
  t846 = (0xb * extract<7:0>(v16645))
  t847 = (0xc * extract<7:0>(v16645))
  t848 = (0xd * extract<7:0>(v16645))
  t849 = (0xe * extract<7:0>(v16645))
  t850 = (0xf * extract<7:0>(v16645))
  t851 = (0x10 * extract<7:0>(v16645))
  t852 = (0x11 * extract<7:0>(v16645))
  t853 = (0x12 * extract<7:0>(v16645))
  t854 = (0x13 * extract<7:0>(v16645))
  t855 = (0x14 * extract<7:0>(v16645))
  t856 = (0x15 * extract<7:0>(v16645))
  t857 = (0x16 * extract<7:0>(v16645))
  t858 = (0x17 * extract<7:0>(v16645))
  t859 = (0x18 * extract<7:0>(v16645))
  t860 = (0x19 * extract<7:0>(v16645))
  t861 = (0x1a * extract<7:0>(v16645))
  t862 = (0x1b * extract<7:0>(v16645))
  t863 = (0x1c * extract<7:0>(v16645))
  t864 = (0x1d * extract<7:0>(v16645))
  t865 = (0x1e * extract<7:0>(v16645))
  t866 = (0x1f * extract<7:0>(v16645))
  t867 = (0x20 * extract<7:0>(v16645))
  t868 = (0x21 * extract<7:0>(v16645))
  t869 = (0x22 * extract<7:0>(v16645))
  t870 = (0x23 * extract<7:0>(v16645))
  t871 = (0x24 * extract<7:0>(v16645))
  t872 = (0x25 * extract<7:0>(v16645))
  t873 = (0x26 * extract<7:0>(v16645))
  t874 = (0x27 * extract<7:0>(v16645))
  t875 = (0x28 * extract<7:0>(v16645))
  t876 = (0x29 * extract<7:0>(v16645))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180141fb2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dfe61b: mov rbp, rsp
    rbp = v2770;

    // 0x180dfe625: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180dfe630: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180dfe63c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180dfe648: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180dfe681: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180dfe6ab: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180dfe6ba: imul rdx, rdi
    rdx = v2919;

    // 0x180dfe6c8: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180dfe6d0: xor rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x180dfe6ee: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180dfe6f6: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180dfe705: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180dfe70d: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180dfe71c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180dfe768: add r8, r11
    r8 = v3075;

    // 0x180dfe7e4: sub rdx, rax
    rdx = t2;

    // 0x180dfe7e7: add rdx, rcx
    rdx = t3;

    // 0x180dfe7f4: add rcx, rdx
    rcx = t4;

    // 0x180dfe7f7: imul rcx, rdi
    rcx = v3275;

    // 0x180dfe80c: mov r8, r13
    r8 = v2831;

    // 0x180dfe832: mov r13, rsi
    r13 = v3287;

    // 0x180dfe835: xor r13, r14
    r13 = v3331;

    // 0x180dfe83c: mov rcx, r13
    rcx = v3342;

    // 0x180dfe843: mov rdx, r13
    rdx = v3342;

    // 0x180dfe872: mov r13, rsi
    r13 = v3287;

    // 0x180dfe875: xor r13, r14
    r13 = v3403;

    // 0x180dfe87c: mov rcx, r13
    rcx = v3414;

    // 0x180dfe883: mov rdi, r13
    rdi = v3414;

    // 0x180dfe8a1: mov rax, rsi
    rax = v3287;

    // 0x180dfe8a4: xor rax, r14
    rax = v3461;

    // 0x180dfe8ab: mov rcx, rax
    rcx = v3472;

    // 0x180dfe8b2: mov r13, rax
    r13 = v3472;

    // 0x180dfe8ed: mov r14, rsi
    r14 = v3287;

    // 0x180dfe8f0: xor r14, rax
    r14 = v3544;

    // 0x180dfe8f7: mov rcx, r14
    rcx = v3555;

    // 0x180dfe8fe: mov r13, r14
    r13 = v3555;

    // 0x180dfe941: mov r8, rsi
    r8 = v3287;

    // 0x180dfe94c: mov rax, rsi
    rax = v3287;

    // 0x180dfe95a: mov rdx, rax
    rdx = v3668;

    // 0x180dfea0e: imul r12, rax
    r12 = v3384;

    // 0x180dfea15: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2873;

    // 0x180dfea19: imul rcx, rsi
    rcx = v4013;

    // 0x180dfea43: mov rax, rdx
    rax = v4048;

    // 0x180dfea53: imul r8, qword ptr [rbp - 0x100]
    r8 = t5;

    // 0x180dfea5b: lea rcx, [rdx + r8]
    rcx = v4074;

    // 0x180dfea5f: and rcx, rdi
    rcx = t6;

    // 0x180dfea66: shr r8, 0x26
    r8 = t7;

    // 0x180dfea6d: adc r8d, edx
    r8 = t8;

    // 0x180dfea70: shl r8, 0x26
    r8 = t9;

    // 0x180dfea74: or r8, rcx
    r8 = t10;

    // 0x180dfea7e: sub r13, r8
    r13 = t11;

    // 0x180dfea81: imul r13, rsi
    r13 = v4134;

    // 0x180dfea85: mov rdi, rsi
    rdi = v4021;

    // 0x180dfeb14: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2890;

    // 0x180dfeb28: imul rax, rdi
    rax = v4402;

    // 0x180dfeb9f: mov r11, rax
    r11 = v4572;

    // 0x180dfebb3: imul rax, qword ptr [rbp - 0x108]
    rax = t12;

    // 0x180dfebbb: mov rsi, rax
    rsi = v4602;

    // 0x180dfebc8: and rsi, rdx
    rsi = t13;

    // 0x180dfebcb: mov rcx, rax
    rcx = v4602;

    // 0x180dfebce: sub rcx, r8
    rcx = t14;

    // 0x180dfebd1: and rcx, rdx
    rcx = t15;

    // 0x180dfebd4: mov rdx, rax
    rdx = v4602;

    // 0x180dfebd7: shr rdx, 0x26
    rdx = t16;

    // 0x180dfebde: adc edx, 0
    rdx = t17;

    // 0x180dfebe5: adc edx, -1
    rdx = t18;

    // 0x180dfebe8: mov esi, edx
    rsi = t18;

    // 0x180dfebea: shr esi, 0x19
    rsi = t19;

    // 0x180dfebed: and esi, 1
    rsi = t20;

    // 0x180dfebf0: shr rax, 0x3f
    rax = t21;

    // 0x180dfebf4: mov ebx, eax
    rbx = t22;

    // 0x180dfebf6: xor bl, sil
    rbx = t23;

    // 0x180dfebf9: and bl, al
    rbx = t24;

    // 0x180dfebfb: xor bl, sil
    rbx = t25;

    // 0x180dfebfe: shl rdx, 0x26
    rdx = t26;

    // 0x180dfec02: or rdx, rcx
    rdx = t27;

    // 0x180dfec0f: mov r8, rdx
    r8 = v4733;

    // 0x180dfec12: xor r8, rdi
    r8 = t28;

    // 0x180dfec15: imul r8, rdi
    r8 = t29;

    // 0x180dfec19: mov rcx, r8
    rcx = v4751;

    // 0x180dfec1c: shr rcx, 0x3c
    rcx = t30;

    // 0x180dfec20: mov rsi, r8
    rsi = v4751;

    // 0x180dfec23: shr rsi, 0x20
    rsi = t31;

    // 0x180dfec27: shr rsi, cl
    rsi = t32;

    // 0x180dfec2a: xor rsi, r8
    rsi = t33;

    // 0x180dfec37: mov r10, rdx
    r10 = v4733;

    // 0x180dfec3a: xor r10, r9
    r10 = t34;

    // 0x180dfec3d: imul r10, r9
    r10 = t35;

    // 0x180dfec41: mov rcx, r10
    rcx = v4798;

    // 0x180dfec44: shr rcx, 0x3c
    rcx = t36;

    // 0x180dfec48: mov r8, r10
    r8 = v4798;

    // 0x180dfec4b: shr r8, 0x20
    r8 = t37;

    // 0x180dfec4f: shr r8, cl
    r8 = t38;

    // 0x180dfec52: imul rsi, rdi
    rsi = t39;

    // 0x180dfec56: xor r8, r10
    r8 = t40;

    // 0x180dfec59: imul r8, r9
    r8 = t41;

    // 0x180dfec5d: xor r8, rsi
    r8 = t42;

    // 0x180dfec6a: mov r9, rdx
    r9 = v4733;

    // 0x180dfec6d: xor r9, rdi
    r9 = t43;

    // 0x180dfec70: imul r9, rdi
    r9 = t44;

    // 0x180dfec74: mov rcx, r9
    rcx = v4860;

    // 0x180dfec77: shr rcx, 0x3c
    rcx = t45;

    // 0x180dfec7b: mov r10, r9
    r10 = v4860;

    // 0x180dfec7e: shr r10, 0x20
    r10 = t46;

    // 0x180dfec82: shr r10, cl
    r10 = t47;

    // 0x180dfec8f: xor rcx, r8
    rcx = t48;

    // 0x180dfec92: xor r10, r9
    r10 = t49;

    // 0x180dfec95: imul r10, rdi
    r10 = t50;

    // 0x180dfec99: xor r10, rsi
    r10 = t51;

    // 0x180dfeca6: xor rdi, r10
    rdi = t52;

    // 0x180dfeca9: or rdi, rcx
    rdi = t53;

    // 0x180dfecb6: xor rdx, r8
    rdx = t54;

    // 0x180dfecb9: imul rdx, r8
    rdx = t55;

    // 0x180dfecbd: mov rcx, rdx
    rcx = v4941;

    // 0x180dfecc0: shr rcx, 0x3c
    rcx = t56;

    // 0x180dfecc4: mov r9, rdx
    r9 = v4941;

    // 0x180dfecc7: shr r9, 0x20
    r9 = t57;

    // 0x180dfeccb: shr r9, cl
    r9 = t58;

    // 0x180dfecce: xor r9, rdx
    r9 = t59;

    // 0x180dfecd1: imul r9, r8
    r9 = t60;

    // 0x180dfecd5: xor r9, rsi
    r9 = t61;

    // 0x180dfece2: xor rcx, r9
    rcx = t62;

    // 0x180dfece5: or rcx, rdi
    rcx = t63;

    // 0x180dfece8: not bl
    rbx = t64;

    // 0x180dfecea: setne cl
    rcx = t65;

    // 0x180dfeced: and cl, bl
    rcx = t66;

    // 0x180dfecef: mov edx, eax
    rdx = t67;

    // 0x180dfecf1: xor dl, cl
    rdx = t68;

    // 0x180dfecf3: and dl, al
    rdx = t69;

    // 0x180dfecf5: xor dl, cl
    rdx = t70;

    // 0x180dfecf7: movzx eax, dl
    rax = t71;

    // 0x180dfed0c: imul rcx, rax
    rcx = t72;

    // 0x180dfed17: mov r13, qword ptr [rbp - 0x68]
    r13 = v4048;

    // 0x180dfed37: mov rcx, r13
    rcx = v5073;

    // 0x180dfed40: mov rsi, rcx
    rsi = v5106;

    // 0x180dfed68: mov rdx, r13
    rdx = v5073;

    // 0x180dfed91: mov rdi, r9
    rdi = v5252;

    // 0x180dfed9b: mov rax, qword ptr [rbp - 0x30]
    rax = v3710;

    // 0x180dfeda2: mov rdx, rax
    rdx = v5274;

    // 0x180dfeda5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3287;

    // 0x180dfedb8: mov r14, rdx
    r14 = v5281;

    // 0x180dfede4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3668;

    // 0x180dfee15: mov rdx, rax
    rdx = v5447;

    // 0x180dfee91: mov rdx, rcx
    rdx = v5681;

    // 0x180dfee9b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5496;

    // 0x180dfeeaa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5531;

    // 0x180dfeee6: mov rax, qword ptr [rbp - 0x48]
    rax = v3648;

    // 0x180dfef04: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5447;

    // 0x180dfef46: mov r8, qword ptr [rbp - 0x10]
    r8 = v5428;

    // 0x180dfef4a: mov r12, qword ptr [rbp - 0x28]
    r12 = v5531;

    // 0x180dfef76: mov r8, qword ptr [rbp - 0x128]
    r8 = v5578;

    // 0x180dfefdb: mov rax, qword ptr [rbp - 0xe0]
    rax = v4552;

    // 0x180dfefec: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4422;

    // 0x180dff011: mov r8, qword ptr [rbp - 0x30]
    r8 = v3710;

    // 0x180dff019: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5329;

    // 0x180dff020: mov rax, qword ptr [rbp - 0x60]
    rax = v5281;

    // 0x180dff027: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5447;

    // 0x180dff031: mov r11, rax
    r11 = v6312;

    // 0x180dff046: mov rax, qword ptr [rbp - 0x88]
    rax = v5390;

    // 0x180dff08d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3668;

    // 0x180dff097: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3648;

    // 0x180dff0d0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5782;

    // 0x180dff0db: or r15, rcx
    r15 = v6583;

    // 0x180dff0ef: or r15, r13
    r15 = v6597;

    // 0x180dff0fc: mov rdi, r15
    rdi = v6613;

    // 0x180dff0ff: xor rdi, rsi
    rdi = v6620;

    // 0x180dff106: mov rcx, rdi
    rcx = v6631;

    // 0x180dff10d: mov rdx, rdi
    rdx = v6631;

    // 0x180dff124: mov r9, r15
    r9 = v6613;

    // 0x180dff127: xor r9, r8
    r9 = v6667;

    // 0x180dff12e: mov rcx, r9
    rcx = v6678;

    // 0x180dff135: mov rdi, r9
    rdi = v6678;

    // 0x180dff157: mov r8, r15
    r8 = v6613;

    // 0x180dff15a: xor r8, rsi
    r8 = v6729;

    // 0x180dff161: mov rcx, r8
    rcx = v6740;

    // 0x180dff168: mov r9, r8
    r9 = v6740;

    // 0x180dff1a3: xor r15, rdi
    r15 = v6812;

    // 0x180dff1aa: mov rcx, r15
    rcx = v6821;

    // 0x180dff1b1: mov r8, r15
    r8 = v6821;

    // 0x180dff1eb: imul rax, qword ptr [rbp - 0x138]
    rax = v5365;

    // 0x180dff1f3: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5252;

    // 0x180dff201: mov rax, qword ptr [rbp - 0x90]
    rax = v5058;

    // 0x180dff208: sub rcx, rax
    rcx = t73;

    // 0x180dff20b: add rax, qword ptr [rbp - 0xa0]
    rax = t74;

    // 0x180dff212: mov r15, qword ptr [rbp - 0x78]
    r15 = v2873;

    // 0x180dff216: imul rcx, r15
    rcx = v6944;

    // 0x180dff228: mov rdi, rax
    rdi = v6966;

    // 0x180dff22b: xor rdi, rsi
    rdi = v6968;

    // 0x180dff232: mov rcx, rdi
    rcx = v6979;

    // 0x180dff239: mov rdx, rdi
    rdx = v6979;

    // 0x180dff24d: mov r9, rax
    r9 = v6966;

    // 0x180dff250: mov r10, rax
    r10 = v6966;

    // 0x180dff253: xor r9, r8
    r9 = v7008;

    // 0x180dff25a: mov rcx, r9
    rcx = v7021;

    // 0x180dff261: mov rax, r9
    rax = v7021;

    // 0x180dff283: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5041;

    // 0x180dff28a: mov rsi, r9
    rsi = v7074;

    // 0x180dff28d: imul rsi, rcx
    rsi = t75;

    // 0x180dff2b8: mov rdi, r10
    rdi = v7012;

    // 0x180dff2bb: xor rdi, rdx
    rdi = v7129;

    // 0x180dff2c2: mov rcx, rdi
    rcx = v7140;

    // 0x180dff2c9: mov r8, rdi
    r8 = v7140;

    // 0x180dff305: mov rdi, r10
    rdi = v7012;

    // 0x180dff30c: xor rdi, rsi
    rdi = v7232;

    // 0x180dff313: mov rcx, rdi
    rcx = v7254;

    // 0x180dff31a: mov r8, rdi
    r8 = v7254;

    // 0x180dff34b: mov r8, rsi
    r8 = v7338;

    // 0x180dff358: mov rdi, r10
    rdi = v7012;

    // 0x180dff35b: xor rdi, rsi
    rdi = v7342;

    // 0x180dff362: mov rcx, rdi
    rcx = v7353;

    // 0x180dff369: mov r10, rdi
    r10 = v7353;

    // 0x180dff395: mov rdx, r9
    rdx = v7074;

    // 0x180dff398: imul rdx, rax
    rdx = t76;

    // 0x180dff3a6: add rsi, rdx
    rsi = t77;

    // 0x180dff3a9: add rsi, r10
    rsi = t78;

    // 0x180dff3b0: sub rdx, rsi
    rdx = v7433;

    // 0x180dff3bd: add rdi, rdx
    rdi = t79;

    // 0x180dff3c0: mov rax, qword ptr [rbp - 0xb8]
    rax = v2831;

    // 0x180dff3dd: or rax, rcx
    rax = v7508;

    // 0x180dff3e7: imul rdi, rax
    rdi = v7469;

    // 0x180dff3eb: mov rax, rdx
    rax = v7459;

    // 0x180dff3ee: sub rax, rdi
    rax = t80;

    // 0x180dff3fb: add r11, rax
    r11 = t81;

    // 0x180dff408: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3034;

    // 0x180dff40f: mov r8, rbx
    r8 = v7565;

    // 0x180dff412: xor r8, r14
    r8 = v7563;

    // 0x180dff419: mov rcx, r8
    rcx = v7576;

    // 0x180dff420: mov rax, r8
    rax = v7576;

    // 0x180dff427: shr rax, cl
    rax = v7591;

    // 0x180dff437: mov r9, rbx
    r9 = v7565;

    // 0x180dff43a: xor r9, r8
    r9 = v7612;

    // 0x180dff441: mov rcx, r9
    rcx = v7623;

    // 0x180dff448: mov r13, r9
    r13 = v7623;

    // 0x180dff46a: mov r9, rbx
    r9 = v7565;

    // 0x180dff46d: xor r9, r8
    r9 = v7674;

    // 0x180dff474: mov rcx, r9
    rcx = v7685;

    // 0x180dff47b: mov r10, r9
    r10 = v7685;

    // 0x180dff4a9: mov r9, qword ptr [rbp - 0x58]
    r9 = v3996;

    // 0x180dff4b8: imul r11, r9
    r11 = v7555;

    // 0x180dff4cd: mov r9, rbx
    r9 = v7565;

    // 0x180dff4d0: xor r9, r8
    r9 = v7785;

    // 0x180dff4d7: mov rcx, r9
    rcx = v7796;

    // 0x180dff4de: mov r10, r9
    r10 = v7796;

    // 0x180dff509: mov r15, r8
    r15 = v7867;

    // 0x180dff516: xor rbx, r8
    rbx = v7871;

    // 0x180dff51d: mov rcx, rbx
    rcx = v7880;

    // 0x180dff524: mov r10, rbx
    r10 = v7880;

    // 0x180dff547: add rdx, r10
    rdx = t82;

    // 0x180dff54a: sub rdx, rdi
    rdx = t83;

    // 0x180dff54d: sub rdx, r11
    rdx = t84;

    // 0x180dff55a: add rax, rdx
    rax = t85;

    // 0x180dff55d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7078;

    // 0x180dff561: add rdx, qword ptr [rbp - 0x110]
    rdx = t86;

    // 0x180dff568: add rdx, rsi
    rdx = v7994;

    // 0x180dff56b: add rdx, rdi
    rdx = t87;

    // 0x180dff56e: add rdx, r11
    rdx = t88;

    // 0x180dff57f: add rdx, rcx
    rdx = t89;

    // 0x180dff582: add rdx, rax
    rdx = v8032;

    // 0x180dff593: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4552;

    // 0x180dff59e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5041;

    // 0x180dff5a5: imul rcx, rdx
    rcx = t90;

    // 0x180dff5b3: imul r15, rcx
    r15 = t91;

    // 0x180dff5b7: add r15, rax
    r15 = t92;

    // 0x180dff5c4: imul r11, rcx
    r11 = t93;

    // 0x180dff5e4: add rbx, r11
    rbx = t94;

    // 0x180dff5ec: add r15, rbx
    r15 = v8079;

    // 0x180dff5ef: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7012;

    // 0x180dff637: mov r10, rax
    r10 = v8221;

    // 0x180dff63e: or rsi, r10
    rsi = v8231;

    // 0x180dff669: add r8, r11
    r8 = t95;

    // 0x180dff67f: add rsi, r8
    rsi = v8328;

    // 0x180dff682: add rsi, rax
    rsi = v8360;

    // 0x180dff685: sub rsi, rbx
    rsi = v8368;

    // 0x180dff688: imul rsi, qword ptr [rbp - 0x48]
    rsi = v8376;

    // 0x180dff68d: add r15, rsi
    r15 = t96;

    // 0x180dff690: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4048;

    // 0x180dff6cf: mov rdx, rcx
    rdx = v8485;

    // 0x180dff6d6: or r11, rdx
    r11 = v8495;

    // 0x180dff6d9: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5106;

    // 0x180dff6e6: mov r9, rdx
    r9 = v8511;

    // 0x180dff70f: add r11, r8
    r11 = v8328;

    // 0x180dff712: add r11, rcx
    r11 = v8616;

    // 0x180dff715: add r8, qword ptr [rbp - 0x100]
    r8 = t97;

    // 0x180dff71c: sub r11, rbx
    r11 = v8624;

    // 0x180dff71f: sub r8, rbx
    r8 = v8632;

    // 0x180dff722: sub r11, rsi
    r11 = t98;

    // 0x180dff725: sub r8, rsi
    r8 = t99;

    // 0x180dff728: mov r14, qword ptr [rbp - 0x40]
    r14 = v7508;

    // 0x180dff72c: imul r11, r14
    r11 = v8656;

    // 0x180dff730: add r15, r11
    r15 = t100;

    // 0x180dff733: sub r8, r11
    r8 = t101;

    // 0x180dff736: mov r11, qword ptr [rbp - 0x58]
    r11 = v7759;

    // 0x180dff73a: or r11, qword ptr [rbp - 0x50]
    r11 = v8694;

    // 0x180dff73e: imul r8, r11
    r8 = v8686;

    // 0x180dff742: add r8, r15
    r8 = t102;

    // 0x180dff745: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2673;

    // 0x180dff74c: mov rax, qword ptr [rbp - 0x18]
    rax = v8040;

    // 0x180dff757: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2831;

    // 0x180dff771: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2875;

    // 0x180dff778: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2973;

    // 0x180dff77f: sub rcx, rdx
    rcx = t103;

    // 0x180dff789: or rax, r11
    rax = v8696;

    // 0x180dff78c: imul rax, rcx
    rax = v8776;

    // 0x180dff790: add rax, rdx
    rax = t104;

    // 0x180dff797: mov r12, rbx
    r12 = v8715;

    // 0x180dff79a: mov rax, qword ptr [rbp - 0x60]
    rax = v6312;

    // 0x180dff79e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5447;

    // 0x180dff7b5: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5041;

    // 0x180dff7bc: mov eax, r15d
    rax = t71;

    // 0x180dff7bf: xor al, 1
    rax = t105;

    // 0x180dff7c1: movzx ecx, al
    rcx = t106;

    // 0x180dff7c4: or rcx, qword ptr [rbp - 0x10]
    rcx = v8861;

    // 0x180dff7c8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2927;

    // 0x180dff7cf: imul rcx, rsi
    rcx = t107;

    // 0x180dff7dd: imul rdi, rcx
    rdi = t108;

    // 0x180dff7ea: mov r8, qword ptr [rbp - 0x88]
    r8 = v6410;

    // 0x180dff7f4: mov rdx, r8
    rdx = v8901;

    // 0x180dff7fb: or r13, rdx
    r13 = v8841;

    // 0x180dff816: or r13, rdx
    r13 = v8956;

    // 0x180dff823: imul rax, rcx
    rax = t109;

    // 0x180dff827: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6440;

    // 0x180dff82f: mov r8, qword ptr [rbp - 0x98]
    r8 = v6392;

    // 0x180dff836: or r8, rcx
    r8 = v8992;

    // 0x180dff84e: add r8, rcx
    r8 = v9003;

    // 0x180dff851: mov rcx, rax
    rcx = v8979;

    // 0x180dff854: mov rdx, rsi
    rdx = v8870;

    // 0x180dff857: sub rcx, rsi
    rcx = t110;

    // 0x180dff85a: mov rsi, rdi
    rsi = v8878;

    // 0x180dff85d: add rsi, rdx
    rsi = t111;

    // 0x180dff860: add r8, rcx
    r8 = t112;

    // 0x180dff863: add rcx, r13
    rcx = t113;

    // 0x180dff866: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7481;

    // 0x180dff86a: imul rcx, rbx
    rcx = v9057;

    // 0x180dff86e: sub r8, rcx
    r8 = t114;

    // 0x180dff871: sub rax, rcx
    rax = t115;

    // 0x180dff874: add rsi, rcx
    rsi = t116;

    // 0x180dff877: mov rcx, rsi
    rcx = v9087;

    // 0x180dff87a: imul r8, r14
    r8 = v9071;

    // 0x180dff87e: sub rax, r8
    rax = t117;

    // 0x180dff881: add rcx, r8
    rcx = t118;

    // 0x180dff884: imul rax, r11
    rax = v9101;

    // 0x180dff888: add rcx, rax
    rcx = t119;

    // 0x180dff893: mov rax, qword ptr [rbp - 0x80]
    rax = v7325;

    // 0x180dff8a5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3021;

    // 0x180dff8ac: imul rsi, rdx
    rsi = t120;

    // 0x180dff8b0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7012;

    // 0x180dff8b4: sub rdx, rdi
    rdx = v9160;

    // 0x180dff8c1: mov r8, r15
    r8 = v8848;

    // 0x180dff8c4: imul r12, r15
    r12 = t121;

    // 0x180dff8d2: imul r10, r15
    r10 = t122;

    // 0x180dff8e6: imul rax, r15
    rax = t123;

    // 0x180dff8fe: imul rax, r15
    rax = t124;

    // 0x180dff906: imul r8, rdx
    r8 = t125;

    // 0x180dff90a: mov r15, rdi
    r15 = v9166;

    // 0x180dff90d: add rdi, r8
    rdi = v9240;

    // 0x180dff910: sub rsi, rdi
    rsi = t126;

    // 0x180dff926: add r8, rsi
    r8 = v9240;

    // 0x180dff929: sub rdx, r8
    rdx = t127;

    // 0x180dff92c: sub r15, rdi
    r15 = t128;

    // 0x180dff92f: sub r15, rsi
    r15 = v9306;

    // 0x180dff932: mov r8, qword ptr [rbp - 0x68]
    r8 = v4048;

    // 0x180dff939: mov r14, rbx
    r14 = v9065;

    // 0x180dff93c: imul r15, rbx
    r15 = v9314;

    // 0x180dff940: sub r8, rdi
    r8 = t128;

    // 0x180dff943: sub r8, rsi
    r8 = v9337;

    // 0x180dff946: sub r8, r15
    r8 = t129;

    // 0x180dff949: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7508;

    // 0x180dff94d: imul r8, rbx
    r8 = v9353;

    // 0x180dff951: sub rdx, r15
    rdx = t130;

    // 0x180dff954: sub rdx, r8
    rdx = t131;

    // 0x180dff957: mov r9, r8
    r9 = v9363;

    // 0x180dff95a: imul rdx, r11
    rdx = v9375;

    // 0x180dff95e: or r11, r14
    r11 = v8696;

    // 0x180dff976: imul rcx, r11
    rcx = v9417;

    // 0x180dff98f: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x180dff9a7: imul rcx, r11
    rcx = v9450;

    // 0x180dff9b8: imul r8, qword ptr [rbp - 0x170]
    r8 = v3006;

    // 0x180dff9c7: add rsi, rdi
    rsi = v9246;

    // 0x180dff9ca: add rsi, r15
    rsi = t132;

    // 0x180dff9cd: add rsi, r9
    rsi = t133;

    // 0x180dff9d0: add rsi, rdx
    rsi = t134;

    // 0x180dff9da: mov r15, rax
    r15 = v9437;

    // 0x180dff9dd: mov rax, qword ptr [rbp - 0xe8]
    rax = v3034;

    // 0x180dff9e4: sub r13, rax
    r13 = v8970;

    // 0x180dff9e7: imul r13, r14
    r13 = v9528;

    // 0x180dff9eb: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3287;

    // 0x180dff9f2: sub rcx, rax
    rcx = v9540;

    // 0x180dff9f8: mov r8, qword ptr [rbp - 0x58]
    r8 = v7759;

    // 0x180dff9fc: or rbx, r8
    rbx = v9361;

    // 0x180dff9ff: imul rbx, rcx
    rbx = v9550;

    // 0x180dffa06: add rax, rbx
    rax = v9571;

    // 0x180dffa0c: mov r9, qword ptr [rbp - 0x50]
    r9 = v7911;

    // 0x180dffa14: add rbx, rax
    rbx = v9579;

    // 0x180dffa28: imul rax, r11
    rax = v9620;

    // 0x180dffa52: add rax, r10
    rax = t135;

    // 0x180dffa55: add rax, qword ptr [rbp - 0x90]
    rax = t136;

    // 0x180dffa5c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7382;

    // 0x180dffa64: sub r10, rax
    r10 = v9186;

    // 0x180dffa71: add rcx, r10
    rcx = t137;

    // 0x180dffa74: add r10, qword ptr [rbp - 0x78]
    r10 = t138;

    // 0x180dffa78: imul rcx, r8
    rcx = v9685;

    // 0x180dffa7c: sub r10, rcx
    r10 = t139;

    // 0x180dffa89: add rdx, r10
    rdx = t140;

    // 0x180dffa8c: add r12, qword ptr [rbp - 0x110]
    r12 = t141;

    // 0x180dffa93: add r12, rax
    r12 = v9723;

    // 0x180dffa96: add r12, rcx
    r12 = t142;

    // 0x180dffaa3: add rax, r12
    rax = t143;

    // 0x180dffaaa: add rax, rdx
    rax = v9749;

    // 0x180dffabe: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9225;

    // 0x180dffac2: add rax, rsi
    rax = t144;

    // 0x180dffac9: sub rsi, rax
    rsi = v9782;

    // 0x180dffad6: add rcx, rsi
    rcx = t145;

    // 0x180dffad9: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v9806;

    // 0x180dffae1: sub rsi, rcx
    rsi = t146;

    // 0x180dffaee: add rdx, rsi
    rdx = t147;

    // 0x180dffaf1: imul rdx, r8
    rdx = v9828;

    // 0x180dffaf5: sub rsi, rdx
    rsi = t148;

    // 0x180dffaf8: mov rdi, rsi
    rdi = v9840;

    // 0x180dffb05: add rsi, rdi
    rsi = t149;

    // 0x180dffb0c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9200;

    // 0x180dffb10: add rdi, qword ptr [rbp - 0xc0]
    rdi = t150;

    // 0x180dffb17: add rdi, rax
    rdi = v9866;

    // 0x180dffb1a: add rdi, rcx
    rdi = t151;

    // 0x180dffb1d: add rdi, rdx
    rdi = t152;

    // 0x180dffb20: add rdi, rsi
    rdi = v9890;

    // 0x180dffb23: add rdi, qword ptr [rbp - 0x18]
    rdi = t153;

    // 0x180dffb31: add rax, rdi
    rax = t154;

    // 0x180dffb34: mov r12, r15
    r12 = v9524;

    // 0x180dffb3e: pop rbp
    rbp = v2057;

    // 0x1811226bc: mov rbp, rsp
    rbp = v9939;

    // 0x1811226c6: mov rax, qword ptr [r12]
    rax = v8717;

    // 0x1811226d1: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x1811226d6: mov rax, qword ptr [r12 + 0x38]
    rax = v8707;

    // 0x1811226df: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1811226e7: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9761;

    // 0x1811226f9: xor rcx, rdx
    rcx = t155;

    // 0x18112271c: seta sil
    rsi = t156;

    // 0x181122720: mov rdi, rsi
    rdi = v10033;

    // 0x181122735: mov rax, r15
    rax = v10061;

    // 0x181122738: mov r14, r15
    r14 = v10061;

    // 0x18112273f: sub rax, rcx
    rax = t157;

    // 0x18112274c: add rsi, rax
    rsi = t158;

    // 0x18112274f: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18112275b: imul rsi, rdi
    rsi = t159;

    // 0x18112275f: add rcx, r8
    rcx = t160;

    // 0x181122762: add rcx, rsi
    rcx = t161;

    // 0x181122765: mov rax, qword ptr [r12 + 0x78]
    rax = v8804;

    // 0x18112276e: mov rax, qword ptr [r12 + 0x80]
    rax = v9121;

    // 0x18112277a: mov rax, qword ptr [r12 + 0x88]
    rax = v9433;

    // 0x181122789: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181122795: mov rax, qword ptr [r12 + 0xb8]
    rax = v9466;

    // 0x1811227a4: mov rax, qword ptr [r12 + 0xc8]
    rax = v9505;

    // 0x1811227b0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1811227ce: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1811227dd: mov rax, qword ptr [r12 + 0x170]
    rax = v9601;

    // 0x1811227e9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1811227f8: mov rax, qword ptr [r12 + 0x190]
    rax = v9636;

    // 0x181122811: mov rdi, qword ptr [rax + rcx]
    rdi = v2831;

    // 0x18112281f: mov r8, rdi
    r8 = v10293;

    // 0x181122829: mov rcx, r8
    rcx = v10306;

    // 0x181122830: mov rsi, r8
    rsi = v10306;

    // 0x18112284b: mov r9, rdi
    r9 = v10293;

    // 0x181122855: mov rcx, r9
    rcx = v10357;

    // 0x18112285c: mov rax, r9
    rax = v10357;

    // 0x18112287a: mov r9, rdi
    r9 = v10293;

    // 0x181122884: mov rcx, r9
    rcx = v10415;

    // 0x18112288b: mov r10, r9
    r10 = v10415;

    // 0x1811228c6: mov r9, rdi
    r9 = v10293;

    // 0x1811228d0: mov rcx, r9
    rcx = v10498;

    // 0x1811228d7: mov r10, r9
    r10 = v10498;

    // 0x181122902: xor r13, rdx
    r13 = t162;

    // 0x181122905: mov r15, rdx
    r15 = v9991;

    // 0x181122913: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9989;

    // 0x181122924: sub rcx, r13
    rcx = t163;

    // 0x18112292e: mov r9, rdi
    r9 = v10293;

    // 0x181122935: mov rax, rdi
    rax = v10293;

    // 0x18112298d: lea rax, [rcx + r11]
    rax = t164;

    // 0x181122995: add rcx, r14
    rcx = t165;

    // 0x181122998: sub rcx, rax
    rcx = v10776;

    // 0x18112299b: add r13, rsi
    r13 = t166;

    // 0x18112299e: add r13, rax
    r13 = v10792;

    // 0x1811229a1: mov r14, qword ptr [rbp - 0x18]
    r14 = v10033;

    // 0x1811229a5: imul rcx, r14
    rcx = t167;

    // 0x1811229a9: add r13, rcx
    r13 = t168;

    // 0x1811229b6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10252;

    // 0x1811229ba: mov r8, rsi
    r8 = v10824;

    // 0x1811229bd: xor r8, rdx
    r8 = v10822;

    // 0x1811229c4: mov rcx, r8
    rcx = v10835;

    // 0x1811229cb: mov rdi, r8
    rdi = v10835;

    // 0x1811229df: mov rax, rsi
    rax = v10824;

    // 0x1811229e2: xor rax, r9
    rax = v10864;

    // 0x1811229e9: mov rcx, rax
    rcx = v10875;

    // 0x1811229f0: mov r10, rax
    r10 = v10875;

    // 0x181122a22: mov r8, rsi
    r8 = v10824;

    // 0x181122a25: xor r8, rdx
    r8 = v10942;

    // 0x181122a2c: mov rcx, r8
    rcx = v10953;

    // 0x181122a33: mov r9, r8
    r9 = v10953;

    // 0x181122a5e: xor r8, r15
    r8 = t169;

    // 0x181122a6b: sub r9, r8
    r9 = t170;

    // 0x181122a6e: add r11, r9
    r11 = t171;

    // 0x181122a74: or rcx, rax
    rcx = v10935;

    // 0x181122a85: xor rsi, r15
    rsi = v11052;

    // 0x181122a8c: mov rcx, rsi
    rcx = v11061;

    // 0x181122a93: mov rdx, rsi
    rdx = v11061;

    // 0x181122abe: mov rax, qword ptr [rax + r13]
    rax = v2831;

    // 0x181122ad8: add r9, qword ptr [rbp - 0x20]
    r9 = t172;

    // 0x181122adc: add r8, qword ptr [rbp - 0x10]
    r8 = t173;

    // 0x181122ae0: imul r11, rax
    r11 = v11028;

    // 0x181122ae4: sub r9, r11
    r9 = t174;

    // 0x181122ae7: add r8, r11
    r8 = t175;

    // 0x181122aea: imul r9, r14
    r9 = t176;

    // 0x181122aee: add r8, r9
    r8 = t177;

    // 0x181122afb: mov rsi, qword ptr [rax + r8]
    rsi = v2831;

    // 0x181122aff: mov rcx, rbx
    rcx = v9974;

    // 0x181122b0c: and rcx, rdx
    rcx = t178;

    // 0x181122b0f: lea rax, [rbx + 0x108]
    rax = t179;

    // 0x181122b16: and rax, rdx
    rax = t180;

    // 0x181122b19: shr rbx, 0x23
    rbx = t181;

    // 0x181122b20: adc ebx, 0
    rbx = t182;

    // 0x181122b23: shl rbx, 0x23
    rbx = t183;

    // 0x181122b31: mov r8, rsi
    r8 = v11205;

    // 0x181122b34: mov r10, rsi
    r10 = v11205;

    // 0x181122b3e: mov rcx, r8
    rcx = v11271;

    // 0x181122b45: mov rsi, r8
    rsi = v11271;

    // 0x181122b56: sub rax, rcx
    rax = t184;

    // 0x181122b59: add rax, rbx
    rax = t185;

    // 0x181122b6d: mov r9, r10
    r9 = v11262;

    // 0x181122b77: mov rcx, r9
    rcx = v11340;

    // 0x181122b7e: mov rbx, r9
    rbx = v11340;

    // 0x181122b92: mov r15, r10
    r15 = v11262;

    // 0x181122b9c: mov rcx, r10
    rcx = v11380;

    // 0x181122ba3: mov r11, r10
    r11 = v11380;

    // 0x181122bcb: mov r11, rcx
    r11 = v11440;

    // 0x181122bdf: mov r8, r15
    r8 = v11371;

    // 0x181122bf0: mov rcx, r8
    rcx = v11482;

    // 0x181122bf7: mov r9, r8
    r9 = v11482;

    // 0x181122c1f: imul rax, r14
    rax = t186;

    // 0x181122c4e: mov r9, r15
    r9 = v11371;

    // 0x181122c58: mov rcx, r9
    rcx = v11608;

    // 0x181122c5f: mov r11, r9
    r11 = v11608;

    // 0x181122c98: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10252;

    // 0x181122c9c: mov r9, rbx
    r9 = v11686;

    // 0x181122c9f: xor r9, rdx
    r9 = v11684;

    // 0x181122ca6: mov rcx, r9
    rcx = v11697;

    // 0x181122cad: mov rsi, r9
    rsi = v11697;

    // 0x181122ccb: mov r8, rbx
    r8 = v11686;

    // 0x181122cce: xor r8, rdx
    r8 = v11744;

    // 0x181122cd5: mov rcx, r8
    rcx = v11755;

    // 0x181122cdc: mov r9, r8
    r9 = v11755;

    // 0x181122ced: mov r8, r14
    r8 = v11726;

    // 0x181122d1e: mov r11, rbx
    r11 = v11686;

    // 0x181122d21: mov r15, rbx
    r15 = v11686;

    // 0x181122d24: xor r11, rsi
    r11 = v11848;

    // 0x181122d2b: mov rcx, r11
    rcx = v11861;

    // 0x181122d32: mov rbx, r11
    rbx = v11861;

    // 0x181122d73: mov r11, r15
    r11 = v11852;

    // 0x181122d76: mov r13, r15
    r13 = v11852;

    // 0x181122d79: xor r11, rdx
    r11 = v11953;

    // 0x181122d80: mov rcx, r11
    rcx = v11966;

    // 0x181122d87: mov rbx, r11
    rbx = v11966;

    // 0x181122dc7: mov rbx, r11
    rbx = v12054;

    // 0x181122dd4: mov rdx, r13
    rdx = v11957;

    // 0x181122dd7: xor rdx, rax
    rdx = v12058;

    // 0x181122dde: mov rcx, rdx
    rcx = v12069;

    // 0x181122de5: mov r11, rdx
    r11 = v12069;

    // 0x181122e06: mov rax, r11
    rax = v12127;

    // 0x181122e09: sub rax, r8
    rax = v12145;

    // 0x181122e23: mov rdx, r13
    rdx = v11957;

    // 0x181122e26: xor rdx, rax
    rdx = v12165;

    // 0x181122e2d: mov rcx, rdx
    rcx = v12176;

    // 0x181122e34: mov r9, rdx
    r9 = v12176;

    // 0x181122e4c: add rsi, r8
    rsi = v11808;

    // 0x181122e4f: sub r9, rsi
    r9 = v12216;

    // 0x181122e5f: mov rax, rdi
    rax = v12245;

    // 0x181122e62: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11137;

    // 0x181122e66: imul rax, rdx
    rax = v12253;

    // 0x181122e6a: add rsi, rax
    rsi = v12257;

    // 0x181122e6d: mov r8, rsi
    r8 = v12261;

    // 0x181122e73: mov r9, qword ptr [rbp - 0x28]
    r9 = v10757;

    // 0x181122e7b: add rax, r8
    rax = v12257;

    // 0x181122e84: mov rax, r9
    rax = v12279;

    // 0x181122e90: sub r10, r8
    r10 = v12323;

    // 0x181122e9d: sub rdi, r10
    rdi = v12293;

    // 0x181122eac: add rax, rsi
    rax = v12261;

    // 0x181122eaf: add rax, rdi
    rax = v12386;

    // 0x181122ebc: mov r14, r15
    r14 = v12039;

    // 0x181122ebf: xor r15, rbx
    r15 = v12402;

    // 0x181122ec6: mov rcx, r15
    rcx = v12413;

    // 0x181122ecd: mov r11, r15
    r11 = v12413;

    // 0x181122ef5: mov r15, r14
    r15 = v12404;

    // 0x181122ef8: xor r15, rbx
    r15 = v12463;

    // 0x181122eff: mov rcx, r15
    rcx = v12474;

    // 0x181122f06: mov rax, r15
    rax = v12474;

    // 0x181122f24: mov r15, r14
    r15 = v12404;

    // 0x181122f27: xor r15, rbx
    r15 = v12521;

    // 0x181122f2e: mov rcx, r15
    rcx = v12532;

    // 0x181122f35: mov r13, r15
    r13 = v12532;

    // 0x181122f63: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10033;

    // 0x181122f67: mov ebx, edx
    rbx = t187;

    // 0x181122f69: and bl, byte ptr [rbp - 0x80]
    rbx = t188;

    // 0x181122f6c: movzx ebx, bl
    rbx = t189;

    // 0x181122f76: imul r9, rbx
    r9 = t190;

    // 0x181122f7d: sete bl
    rbx = t191;

    // 0x181122f8a: mov r15, r14
    r15 = v12404;

    // 0x181122f94: xor r15, r11
    r15 = v12637;

    // 0x181122f9b: mov rcx, r15
    rcx = v12659;

    // 0x181122fa2: mov r13, r15
    r13 = v12659;

    // 0x181122fac: and bl, dl
    rbx = t191;

    // 0x181122fd5: mov r13, r11
    r13 = v12729;

    // 0x181122fe2: xor r14, r11
    r14 = v12738;

    // 0x181122fe9: mov rcx, r14
    rcx = v12747;

    // 0x181122ff0: mov r15, r14
    r15 = v12747;

    // 0x18112300b: mov rax, r15
    rax = v12787;

    // 0x181123011: sub rax, r8
    rax = v12807;

    // 0x181123014: sub rax, r10
    rax = v12815;

    // 0x181123017: sub rax, rdi
    rax = v12823;

    // 0x18112301a: sub rax, r9
    rax = t192;

    // 0x181123027: add rcx, rax
    rcx = t193;

    // 0x18112302a: add rsi, qword ptr [rbp - 0xb0]
    rsi = t194;

    // 0x181123031: add rsi, qword ptr [rbp - 0x38]
    rsi = v12857;

    // 0x181123035: add rsi, rdi
    rsi = v12865;

    // 0x181123038: add rsi, r9
    rsi = t195;

    // 0x181123045: add rax, rsi
    rax = t196;

    // 0x18112304c: mov r14, r13
    r14 = v12736;

    // 0x181123056: add rax, rcx
    rax = v12891;

    // 0x181123067: mov r8, qword ptr [rbp - 0x58]
    r8 = v9976;

    // 0x18112306b: imul rsi, r8
    rsi = t197;

    // 0x18112306f: mov r13, qword ptr [rbp - 0x40]
    r13 = v11726;

    // 0x181123073: mov rdx, r13
    rdx = v12943;

    // 0x181123096: add rdx, rsi
    rdx = v12939;

    // 0x1811230a3: imul rsi, r8
    rsi = t198;

    // 0x1811230a7: add rsi, rcx
    rsi = v12973;

    // 0x1811230af: add rdx, rsi
    rdx = v12963;

    // 0x1811230b2: sub rcx, rsi
    rcx = v12953;

    // 0x1811230c6: imul rsi, r8
    rsi = t199;

    // 0x1811230ca: imul r8, rax
    r8 = t200;

    // 0x1811230ce: add rsi, rcx
    rsi = v13018;

    // 0x1811230d1: mov rax, rsi
    rax = v13026;

    // 0x1811230d4: imul rax, qword ptr [rbp - 0x30]
    rax = v13034;

    // 0x1811230d9: sub rcx, rax
    rcx = t201;

    // 0x1811230dc: add r8, rcx
    r8 = t202;

    // 0x1811230e4: add rax, rcx
    rax = v13036;

    // 0x1811230e7: sub r8, rcx
    r8 = v13048;

    // 0x1811230ea: add rdx, rax
    rdx = t203;

    // 0x1811230ed: sub rsi, rax
    rsi = t204;

    // 0x1811230f0: mov rax, r8
    rax = v13068;

    // 0x1811230f8: add rdx, rax
    rdx = v13076;

    // 0x1811230fb: sub rsi, rax
    rsi = v13084;

    // 0x1811230fe: or r14, qword ptr [rbp - 0x88]
    r14 = v12611;

    // 0x18112310c: mov rax, r14
    rax = v13114;

    // 0x18112310f: or rax, qword ptr [rbp - 0x20]
    rax = v13132;

    // 0x181123117: imul rsi, rax
    rsi = t205;

    // 0x18112311b: mov r9, rsi
    r9 = v13152;

    // 0x181123128: mov r8, qword ptr [rbp - 0x50]
    r8 = v10252;

    // 0x18112312c: mov rdi, r8
    rdi = v13160;

    // 0x18112312f: xor rdi, rsi
    rdi = v13158;

    // 0x181123136: mov rcx, rdi
    rcx = v13171;

    // 0x18112313d: mov rax, rdi
    rax = v13171;

    // 0x181123144: shr rax, cl
    rax = v13186;

    // 0x181123147: add r9, rdx
    r9 = t206;

    // 0x18112315f: mov rdi, r8
    rdi = v13160;

    // 0x181123162: xor rdi, rsi
    rdi = v13230;

    // 0x181123169: mov rcx, rdi
    rcx = v13241;

    // 0x181123170: mov r11, rdi
    r11 = v13241;

    // 0x18112319e: mov rax, rdi
    rax = v13299;

    // 0x1811231a1: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10239;

    // 0x1811231a8: and rax, rbx
    rax = t207;

    // 0x1811231ab: add rax, rax
    rax = t208;

    // 0x1811231ae: lea rsi, [rdi + rbx]
    rsi = t209;

    // 0x1811231b2: mov r10, rsi
    r10 = v13326;

    // 0x1811231b5: sub rsi, rax
    rsi = t210;

    // 0x1811231b8: mov r9, rbx
    r9 = v13309;

    // 0x1811231bb: shr r9, 0x22
    r9 = t211;

    // 0x1811231bf: mov r15, rdi
    r15 = v13299;

    // 0x1811231c2: mov rcx, rdi
    rcx = v13299;

    // 0x1811231c9: and r9d, edi
    r9 = t212;

    // 0x1811231cc: mov rdi, r13
    rdi = v12943;

    // 0x1811231cf: mov r12, qword ptr [rbp - 0x60]
    r12 = v10135;

    // 0x1811231f3: add rdi, r12
    rdi = v13368;

    // 0x181123200: imul rax, r12
    rax = t213;

    // 0x181123204: add rax, r8
    rax = v13396;

    // 0x18112320c: add rdi, rax
    rdi = v13386;

    // 0x18112321c: and r10, r13
    r10 = t214;

    // 0x18112321f: mov rdx, rbx
    rdx = v13309;

    // 0x181123222: shr rdx, 0x23
    rdx = t215;

    // 0x18112322d: adc ecx, edx
    rcx = t216;

    // 0x18112322f: and rsi, r13
    rsi = t217;

    // 0x181123232: mov r15, r13
    r15 = v13420;

    // 0x181123238: sbb ecx, r9d
    rcx = t218;

    // 0x18112323b: sub r8, rax
    r8 = v13376;

    // 0x18112323e: shl rcx, 0x23
    rcx = t219;

    // 0x181123242: add rcx, rsi
    rcx = t220;

    // 0x181123245: mov r9, r8
    r9 = v13495;

    // 0x181123248: sub r9, r12
    r9 = t221;

    // 0x18112324b: imul r12, r14
    r12 = t222;

    // 0x18112324f: add rcx, r9
    rcx = t223;

    // 0x181123252: mov rax, rcx
    rax = v13532;

    // 0x181123255: imul rax, qword ptr [rbp - 0x30]
    rax = v13540;

    // 0x18112325a: sub r8, rax
    r8 = t224;

    // 0x18112325d: add r12, r8
    r12 = t225;

    // 0x181123265: lea rdx, [rax + r8]
    rdx = v13542;

    // 0x181123269: add rdi, rdx
    rdi = t226;

    // 0x18112326c: sub rcx, rdx
    rcx = t227;

    // 0x181123279: mov r14, qword ptr [rbp - 0x80]
    r14 = v9991;

    // 0x18112327d: xor rdx, r14
    rdx = t228;

    // 0x18112328a: add rsi, rdx
    rsi = t229;

    // 0x18112328d: xor rsi, rbx
    rsi = t230;

    // 0x181123290: add rsi, r9
    rsi = t231;

    // 0x181123293: sub rsi, rax
    rsi = t232;

    // 0x181123296: mov rax, r12
    rax = v13554;

    // 0x181123299: sub rax, r8
    rax = v13628;

    // 0x18112329c: sub rsi, r8
    rsi = v13620;

    // 0x1811232a4: add rdi, rax
    rdi = v13568;

    // 0x1811232a7: sub rcx, rax
    rcx = v13576;

    // 0x1811232aa: sub rsi, rax
    rsi = v13638;

    // 0x1811232b2: add rdi, rcx
    rdi = v13650;

    // 0x1811232b5: sub rsi, rcx
    rsi = v13666;

    // 0x1811232b8: mov r13, qword ptr [rbp - 0xc0]
    r13 = v13114;

    // 0x1811232bf: imul rsi, r13
    rsi = t233;

    // 0x1811232c3: add rsi, rdi
    rsi = t234;

    // 0x1811232e4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10102;

    // 0x1811232eb: mov r10, rdx
    r10 = v13738;

    // 0x1811232f5: mov rbx, rdx
    rbx = v13738;

    // 0x181123305: mov r8, qword ptr [rbp - 0x68]
    r8 = v10148;

    // 0x181123309: imul rdi, r8
    rdi = t235;

    // 0x18112330d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v11371;

    // 0x181123314: sub r8, r12
    r8 = t236;

    // 0x181123317: mov r15, qword ptr [rbp - 0x40]
    r15 = v11726;

    // 0x18112331b: mov r9, r15
    r9 = v13778;

    // 0x181123322: lea rdx, [r12 + r9]
    rdx = v13768;

    // 0x181123326: sub rdi, rdx
    rdi = t237;

    // 0x18112332e: mov r11, rbx
    r11 = v13751;

    // 0x181123343: add rcx, rax
    rcx = v13753;

    // 0x181123346: add r9, rdi
    r9 = v13796;

    // 0x181123349: mov rax, rbx
    rax = v13751;

    // 0x18112334c: sub rax, r9
    rax = v13855;

    // 0x181123352: mov r10, r9
    r10 = v13865;

    // 0x18112335b: mov r10, rcx
    r10 = v13883;

    // 0x18112335e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11137;

    // 0x181123362: imul r10, rsi
    r10 = v13891;

    // 0x181123369: mov r11, r9
    r11 = v13899;

    // 0x18112336c: add r9, r8
    r9 = t238;

    // 0x181123379: xor r8, r14
    r8 = t239;

    // 0x18112337c: mov rbx, r14
    rbx = v13586;

    // 0x18112337f: add rax, r8
    rax = t240;

    // 0x181123382: sub rax, r12
    rax = t241;

    // 0x181123385: mov r14, qword ptr [rbp - 0x28]
    r14 = v10757;

    // 0x18112338d: sub r9, r11
    r9 = v13909;

    // 0x181123390: sub rax, r10
    rax = t242;

    // 0x181123393: lea r8, [r10 + r11]
    r8 = v13895;

    // 0x181123397: sub rax, r11
    rax = v13958;

    // 0x18112339a: mov r12, qword ptr [rbp - 0x48]
    r12 = v12305;

    // 0x1811233a5: sub rcx, r9
    rcx = v13982;

    // 0x1811233ad: sub rax, r9
    rax = v13968;

    // 0x1811233b0: sub rax, rcx
    rax = v14002;

    // 0x1811233bd: add r10, rax
    r10 = t243;

    // 0x1811233c0: imul r10, r13
    r10 = t244;

    // 0x1811233c4: add rdi, rdx
    rdi = v13786;

    // 0x1811233ca: add rdi, r9
    rdi = v14040;

    // 0x1811233cd: add rdi, rcx
    rdi = v14048;

    // 0x1811233d0: add rdi, r10
    rdi = t245;

    // 0x1811233e1: mov r9, qword ptr [rbp - 0x108]
    r9 = v10161;

    // 0x1811233ec: mov rcx, r15
    rcx = v13778;

    // 0x18112340f: add rcx, r8
    rcx = v14087;

    // 0x181123420: add r8, rdx
    r8 = v14099;

    // 0x181123423: mov r10, qword ptr [rbp - 0x10]
    r10 = v12098;

    // 0x18112342b: add rcx, r8
    rcx = v14133;

    // 0x18112342e: sub rdx, r8
    rdx = v14099;

    // 0x181123443: add r13, rdx
    r13 = v14145;

    // 0x181123446: mov rax, r13
    rax = v14163;

    // 0x18112344d: sub rdx, rax
    rdx = v14145;

    // 0x181123450: add r9, rdx
    r9 = v14177;

    // 0x181123457: add rax, rdx
    rax = v14193;

    // 0x18112345a: sub r9, rdx
    r9 = v14185;

    // 0x18112345d: add rcx, rax
    rcx = v14197;

    // 0x181123460: sub r13, rax
    r13 = v14163;

    // 0x181123463: mov rax, r9
    rax = v14205;

    // 0x18112346a: add rcx, rax
    rcx = v14231;

    // 0x18112346d: sub r13, rax
    r13 = v14221;

    // 0x181123470: mov r11, qword ptr [rbp - 0x18]
    r11 = v13134;

    // 0x181123478: add r13, rcx
    r13 = v14235;

    // 0x18112347b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11664;

    // 0x181123495: mov rcx, rsi
    rcx = v13893;

    // 0x181123498: mov rdi, rsi
    rdi = v13893;

    // 0x18112349b: or rcx, r10
    rcx = v14290;

    // 0x1811234a0: mov r9, r14
    r9 = v13944;

    // 0x1811234b9: or r8, r11
    r8 = t246;

    // 0x1811234c6: imul rax, r8
    rax = t247;

    // 0x1811234d4: add rdx, rax
    rdx = t248;

    // 0x1811234d7: imul rdx, qword ptr [rbp - 0x70]
    rdx = t249;

    // 0x1811234ea: mov r10, qword ptr [rbp - 0x110]
    r10 = v10187;

    // 0x1811234f1: imul rax, r10
    rax = t250;

    // 0x1811234f5: mov rdx, r15
    rdx = v13778;

    // 0x181123518: add rdx, rax
    rdx = v14386;

    // 0x181123525: imul r14, r10
    r14 = t251;

    // 0x181123529: imul r10, rsi
    r10 = t252;

    // 0x18112352d: add r14, r8
    r14 = v14418;

    // 0x181123530: imul rcx, r14
    rcx = v14426;

    // 0x181123534: sub r8, rcx
    r8 = t253;

    // 0x181123537: add r10, r8
    r10 = t254;

    // 0x18112353e: add rcx, r8
    rcx = v14434;

    // 0x181123541: sub r10, r8
    r10 = v14446;

    // 0x181123544: add rdx, rcx
    rdx = t255;

    // 0x181123547: sub r14, rcx
    r14 = t256;

    // 0x18112354a: mov rax, r10
    rax = v14466;

    // 0x181123551: add rdx, rax
    rdx = v14474;

    // 0x181123554: sub r14, rax
    r14 = v14482;

    // 0x181123557: imul r14, r11
    r14 = t257;

    // 0x18112355b: add r14, rdx
    r14 = t258;

    // 0x181123568: xor rdx, rbx
    rdx = t259;

    // 0x181123575: mov r10, qword ptr [rbp - 0x78]
    r10 = v10200;

    // 0x181123579: imul rcx, r10
    rcx = t260;

    // 0x18112357d: sub rcx, rdx
    rcx = t261;

    // 0x18112358a: add rcx, rax
    rcx = t262;

    // 0x18112358d: mov r8, r15
    r8 = v13778;

    // 0x181123590: mov r11, r15
    r11 = v13778;

    // 0x1811235a1: imul r15, r10
    r15 = t263;

    // 0x1811235a5: sub r15, r8
    r15 = v14569;

    // 0x1811235a8: sub r15, rdx
    r15 = t264;

    // 0x1811235ab: add r15, rax
    r15 = t265;

    // 0x1811235ae: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12098;

    // 0x1811235ba: sub r10, r9
    r10 = v14535;

    // 0x1811235bd: sub r10, rdx
    r10 = t266;

    // 0x1811235c0: add r10, rax
    r10 = t267;

    // 0x1811235c3: add r8, rdx
    r8 = v14526;

    // 0x1811235c6: add r8, r15
    r8 = v14629;

    // 0x1811235c9: mov rdx, r10
    rdx = v14621;

    // 0x1811235cc: mov rax, r10
    rax = v14621;

    // 0x1811235cf: mov rsi, rdi
    rsi = v14292;

    // 0x1811235d2: imul rax, rdi
    rax = v14647;

    // 0x1811235d6: add r9, rax
    r9 = v14651;

    // 0x1811235d9: sub rdx, rax
    rdx = t268;

    // 0x1811235dc: add r8, rax
    r8 = t269;

    // 0x1811235df: sub rcx, r9
    rcx = t270;

    // 0x1811235e2: neg r9
    r9 = t271;

    // 0x1811235e5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10757;

    // 0x1811235ed: sub rcx, r9
    rcx = v14679;

    // 0x1811235f0: sub rdx, r9
    rdx = v14663;

    // 0x1811235f3: add r8, r9
    r8 = v14671;

    // 0x1811235fa: sub rdx, rcx
    rdx = v14709;

    // 0x1811235fd: add r8, rcx
    r8 = v14717;

    // 0x18112360a: add rax, r8
    rax = t272;

    // 0x18112360d: imul rdx, qword ptr [rbp - 0x18]
    rdx = t273;

    // 0x181123612: add rax, rdx
    rax = t274;

    // 0x181123619: mov r9, r11
    r9 = v14561;

    // 0x18112361c: mov r10, qword ptr [rbp - 0x100]
    r10 = v11120;

    // 0x181123635: mov r11, r8
    r11 = v14788;

    // 0x18112363b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10213;

    // 0x181123642: lea rcx, [r11 + rdx]
    rcx = t275;

    // 0x18112364a: sub r8, rbx
    r8 = v14788;

    // 0x181123651: sub rcx, rbx
    rcx = v14804;

    // 0x181123654: sub rcx, r8
    rcx = v14822;

    // 0x181123668: imul r15, rdx
    r15 = t276;

    // 0x18112366c: add r15, r11
    r15 = t277;

    // 0x18112366f: add r9, r10
    r9 = v14780;

    // 0x181123672: sub r15, rbx
    r15 = v14855;

    // 0x181123675: add r9, rbx
    r9 = v14863;

    // 0x18112367c: sub r15, rdi
    r15 = v14871;

    // 0x18112367f: sub r15, r8
    r15 = v14891;

    // 0x181123682: add r9, r8
    r9 = v14879;

    // 0x181123685: sub rcx, rdi
    rcx = v14830;

    // 0x181123688: add r9, rdi
    r9 = v14907;

    // 0x18112368f: sub rcx, r15
    rcx = v14915;

    // 0x181123692: add r9, r15
    r9 = v14923;

    // 0x181123695: imul rcx, qword ptr [rbp - 0x18]
    rcx = t278;

    // 0x18112369a: add r9, rcx
    r9 = t279;

    // 0x1811236a7: mov r10, qword ptr [rbp - 0xd0]
    r10 = v12404;

    // 0x1811236ae: mov r8, r10
    r8 = v14965;

    // 0x1811236b1: xor r8, rdx
    r8 = v14963;

    // 0x1811236b8: mov rcx, r8
    rcx = v14976;

    // 0x1811236bf: mov r15, r8
    r15 = v14976;

    // 0x1811236d6: mov r8, r10
    r8 = v14965;

    // 0x1811236d9: xor r8, r11
    r8 = v15012;

    // 0x1811236e0: mov rcx, r8
    rcx = v15023;

    // 0x1811236e7: mov rax, r8
    rax = v15023;

    // 0x181123709: mov r11, r10
    r11 = v14965;

    // 0x18112370c: xor r11, rdx
    r11 = v15074;

    // 0x181123713: mov rcx, r11
    rcx = v15085;

    // 0x18112371a: mov r8, r11
    r8 = v15085;

    // 0x181123755: mov r8, r10
    r8 = v14965;

    // 0x181123758: xor r8, rdx
    r8 = v15157;

    // 0x18112375f: mov rcx, r8
    rcx = v15168;

    // 0x181123766: mov r15, r8
    r15 = v15168;

    // 0x181123787: mov r15, qword ptr [rbp - 0x80]
    r15 = v9991;

    // 0x18112378b: mov ecx, r15d
    rcx = t280;

    // 0x18112378e: xor ecx, 0x89af8b70
    rcx = t281;

    // 0x181123797: sub r8d, ecx
    r8 = t282;

    // 0x18112379a: add r8d, 0x7bfc38cd
    r8 = t283;

    // 0x1811237a4: mov rax, qword ptr [rbp - 0x38]
    rax = v12916;

    // 0x1811237a8: mov r11, qword ptr [rbp - 0x98]
    r11 = v9924;

    // 0x1811237b2: mov rax, qword ptr [rbp - 0x58]
    rax = v13200;

    // 0x1811237ba: mov rax, qword ptr [rbp - 0x60]
    rax = v13700;

    // 0x1811237c2: mov rax, qword ptr [rbp - 0x68]
    rax = v14064;

    // 0x1811237d4: mov rax, qword ptr [rbp - 0x70]
    rax = v14367;

    // 0x1811237e6: mov rax, qword ptr [rbp - 0x78]
    rax = v14759;

    // 0x1811237f8: setne al
    rax = t284;

    // 0x1811237fb: mov r9, r10
    r9 = v14965;

    // 0x181123829: mov rsi, r15
    rsi = v15224;

    // 0x18112382c: not sil
    rsi = t285;

    // 0x18112382f: or sil, byte ptr [rbp - 1]
    rsi = t286;

    // 0x181123833: movzx esi, sil
    rsi = t287;

    // 0x181123837: and esi, 1
    rsi = t288;

    // 0x18112383a: mov r14, qword ptr [rbp - 0xa0]
    r14 = v12736;

    // 0x181123841: or rsi, r14
    rsi = v15473;

    // 0x181123844: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10265;

    // 0x18112384b: sub rdi, r10
    rdi = v15489;

    // 0x18112384e: imul rdi, rsi
    rdi = t289;

    // 0x181123852: add rdi, r10
    rdi = v15499;

    // 0x18112387f: imul eax, r8d
    rax = t283;

    // 0x181123883: add eax, ecx
    rax = t290;

    // 0x181123885: add eax, 0x8403c733
    rax = t291;

    // 0x18112388a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10226;

    // 0x181123891: sub rcx, rax
    rcx = t292;

    // 0x181123894: imul rcx, rsi
    rcx = t293;

    // 0x181123898: add rcx, rax
    rcx = t294;

    // 0x1811238ac: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11726;

    // 0x1811238b4: mov r15, qword ptr [rbp - 0x150]
    r15 = v10278;

    // 0x1811238db: add r9, r8
    r9 = v15668;

    // 0x1811238de: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12098;

    // 0x1811238f4: sub r8, r9
    r8 = v15668;

    // 0x1811238f7: add rdi, r8
    rdi = v15692;

    // 0x1811238fa: mov r10, rdi
    r10 = v15700;

    // 0x1811238fd: mov r11, qword ptr [rbp - 0x30]
    r11 = v11137;

    // 0x18112390f: add rsi, rax
    rsi = v15716;

    // 0x181123916: sub rax, rsi
    rax = v15650;

    // 0x181123923: lea r12, [rax + rdx]
    r12 = v15738;

    // 0x181123927: imul r12, r11
    r12 = v15740;

    // 0x18112392b: or r11, qword ptr [rbp - 0x88]
    r11 = t295;

    // 0x181123932: or r11, qword ptr [rbp - 0x118]
    r11 = t296;

    // 0x181123939: or r11, qword ptr [rbp - 0x130]
    r11 = t297;

    // 0x181123940: or r11, qword ptr [rbp - 0x128]
    r11 = t298;

    // 0x181123947: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10757;

    // 0x18112394b: or r11, rcx
    r11 = v15767;

    // 0x18112394e: or r11, r14
    r11 = v15776;

    // 0x18112395b: imul r14, r11
    r14 = t299;

    // 0x181123969: add r11, r14
    r11 = t300;

    // 0x181123971: mov r13, qword ptr [rbp - 0x98]
    r13 = v9924;

    // 0x18112397f: mov r11, qword ptr [rbp - 0x90]
    r11 = v15503;

    // 0x1811239a9: add rbx, r11
    rbx = v15838;

    // 0x1811239ac: add rbx, r9
    rbx = v15682;

    // 0x1811239af: mov r9, r15
    r9 = v15654;

    // 0x1811239b6: sub r8, r10
    r8 = v15692;

    // 0x1811239b9: add r9, r8
    r9 = v15870;

    // 0x1811239bc: mov r14, rcx
    r14 = v15774;

    // 0x1811239c3: add r10, r8
    r10 = v15888;

    // 0x1811239c6: sub r9, r8
    r9 = v15878;

    // 0x1811239c9: add rbx, r10
    rbx = v15892;

    // 0x1811239cc: sub rdi, r10
    rdi = v15700;

    // 0x1811239cf: mov r11, qword ptr [rbp - 0x48]
    r11 = v12305;

    // 0x1811239d7: add rbx, r9
    rbx = v15926;

    // 0x1811239da: sub rdi, r9
    rdi = v15916;

    // 0x1811239e2: add rdi, rbx
    rdi = v15930;

    // 0x1811239fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11726;

    // 0x181123a01: mov r8, rcx
    r8 = v15979;

    // 0x181123a08: mov r10, qword ptr [rbp - 0x120]
    r10 = v12127;

    // 0x181123a0f: sub r10, r8
    r10 = v15987;

    // 0x181123a24: add r9, r8
    r9 = v15983;

    // 0x181123a27: mov r8, r9
    r8 = v16011;

    // 0x181123a31: sub rdi, r9
    rdi = v15971;

    // 0x181123a34: sub rdi, r8
    rdi = v16033;

    // 0x181123a3b: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12787;

    // 0x181123a42: sub r10, r9
    r10 = v16053;

    // 0x181123a45: sub r10, r8
    r10 = v16055;

    // 0x181123a48: sub r10, rdi
    r10 = v16063;

    // 0x181123a4b: mov rbx, r10
    rbx = v16071;

    // 0x181123a5b: add r9, qword ptr [rbp - 0xb0]
    r9 = v9961;

    // 0x181123a62: add r9, r8
    r9 = v16091;

    // 0x181123a65: add r9, rdi
    r9 = v16099;

    // 0x181123a72: add rdi, r9
    rdi = t301;

    // 0x181123a75: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v12736;

    // 0x181123a80: add rdi, r10
    rdi = v16117;

    // 0x181123a8d: mov r8, rax
    r8 = v16150;

    // 0x181123a94: mov rdi, rcx
    rdi = v15979;

    // 0x181123aa5: sub rax, r8
    rax = v16150;

    // 0x181123aaf: sub rax, r9
    rax = v16172;

    // 0x181123aba: sub rax, rdx
    rax = v16192;

    // 0x181123aca: imul r10, qword ptr [rbp - 0x88]
    r10 = t302;

    // 0x181123ad2: sub rax, r10
    rax = t303;

    // 0x181123adf: add r11, rax
    r11 = t304;

    // 0x181123ae6: add rdi, qword ptr [rbp - 0xa8]
    rdi = v10102;

    // 0x181123aed: add rdi, rsi
    rdi = v16256;

    // 0x181123af3: add rdi, r8
    rdi = v16272;

    // 0x181123af6: add rdi, r9
    rdi = v16280;

    // 0x181123af9: add rdi, rdx
    rdi = v16288;

    // 0x181123afc: add rdi, r10
    rdi = t305;

    // 0x181123aff: add rdi, r11
    rdi = v16304;

    // 0x181123b0c: add rax, rdi
    rax = t306;

    // 0x181123b0f: add rax, qword ptr [rbp - 0x38]
    rax = t307;

    // 0x181123b13: mov r12, r13
    r12 = v15810;

    // 0x181123b1d: pop rbp
    rbp = v9934;

    // 0x1803e44aa: mov rsp, r12
    rsp = v16338;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15279;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15292;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15305;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14257;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15329;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14516;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15353;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14955;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15627;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v15806;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15823;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15950;

    // 0x1801987f6: mov rdi, rcx
    rdi = v16380;

    // 0x180198803: mov r8, rcx
    r8 = v16380;

    // 0x180198806: imul r8, rax
    r8 = t308;

    // 0x18019880a: mov r14, r8
    r14 = v16518;

    // 0x18019880d: shr r14, 0x20
    r14 = t309;

    // 0x180198811: mov rcx, r8
    rcx = v16518;

    // 0x180198814: shr rcx, 0x3c
    rcx = t310;

    // 0x180198818: shr r14, cl
    r14 = t311;

    // 0x18019881b: mov rsi, rdx
    rsi = v16382;

    // 0x18019881e: xor r14, r8
    r14 = t312;

    // 0x180198821: imul r14, rax
    r14 = t313;

    // 0x180198825: xor r14, rdi
    r14 = t314;

    // 0x180198832: imul rax, r14
    rax = t315;

    // 0x18019883d: neg rax
    rax = t316;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t317;

    // 0x180198859: neg rax
    rax = t318;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t319;

    // 0x180198875: neg rax
    rax = t320;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t321;

    // 0x180198894: xor r8, rdi
    r8 = t322;

    // 0x180198897: xor r8, rax
    r8 = t323;

    // 0x1801988a4: imul rax, r14
    rax = t324;

    // 0x1801988af: sub r9, rax
    r9 = t325;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t347;
    *(uint8_t*)0x7fff001feebe = t348;
    *(uint8_t*)0x7fff001feebd = t349;
    *(uint8_t*)0x7fff001feebc = t350;
    *(uint8_t*)0x7fff001feebb = t351;
    *(uint8_t*)0x7fff001feeba = t352;
    *(uint8_t*)0x7fff001feeb9 = t353;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t368;
    *(uint8_t*)0x7fff001feefe = t369;
    *(uint8_t*)0x7fff001feefd = t370;
    *(uint8_t*)0x7fff001feefc = t371;
    *(uint8_t*)0x7fff001feefb = t372;
    *(uint8_t*)0x7fff001feefa = t373;
    *(uint8_t*)0x7fff001feef9 = t374;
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
    *(uint8_t*)0x7fff001fef0f = t375;
    *(uint8_t*)0x7fff001fef0e = t376;
    *(uint8_t*)0x7fff001fef0d = t377;
    *(uint8_t*)0x7fff001fef0c = t378;
    *(uint8_t*)0x7fff001fef0b = t379;
    *(uint8_t*)0x7fff001fef0a = t380;
    *(uint8_t*)0x7fff001fef09 = t381;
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
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef7f = t396;
    *(uint8_t*)0x7fff001fef7e = t397;
    *(uint8_t*)0x7fff001fef7d = t398;
    *(uint8_t*)0x7fff001fef7c = t399;
    *(uint8_t*)0x7fff001fef7b = t400;
    *(uint8_t*)0x7fff001fef7a = t401;
    *(uint8_t*)0x7fff001fef79 = t402;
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
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a47d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180141fc3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180141fd4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dfe61a: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dfe629: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x180dfe635: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t410;
    *(uint8_t*)0x7fff001fed36 = t411;
    *(uint8_t*)0x7fff001fed35 = t412;
    *(uint8_t*)0x7fff001fed34 = t413;
    *(uint8_t*)0x7fff001fed33 = t414;
    *(uint8_t*)0x7fff001fed32 = t415;
    *(uint8_t*)0x7fff001fed31 = t416;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x180dfe641: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x180dfe667: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d191104255b0dd7;

    // 0x180dfe67a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d191104255b0dd8;

    // 0x180dfe686: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t417;
    *(uint8_t*)0x7fff001fecde = t418;
    *(uint8_t*)0x7fff001fecdd = t419;
    *(uint8_t*)0x7fff001fecdc = t420;
    *(uint8_t*)0x7fff001fecdb = t421;
    *(uint8_t*)0x7fff001fecda = t422;
    *(uint8_t*)0x7fff001fecd9 = t423;
    *(uint64_t*)0x7fff001fecd8 = v2875;

    // 0x180dfe697: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x180dfe6b3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t424;
    *(uint8_t*)0x7fff001fed2e = t425;
    *(uint8_t*)0x7fff001fed2d = t426;
    *(uint8_t*)0x7fff001fed2c = t427;
    *(uint8_t*)0x7fff001fed2b = t428;
    *(uint8_t*)0x7fff001fed2a = t429;
    *(uint8_t*)0x7fff001fed29 = t430;
    *(uint64_t*)0x7fff001fed28 = v2927;

    // 0x180dfe6be: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2873;

    // 0x180dfe6d8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t431;
    *(uint8_t*)0x7fff001fece6 = t432;
    *(uint8_t*)0x7fff001fece5 = t433;
    *(uint8_t*)0x7fff001fece4 = t434;
    *(uint8_t*)0x7fff001fece3 = t435;
    *(uint8_t*)0x7fff001fece2 = t436;
    *(uint8_t*)0x7fff001fece1 = t437;
    *(uint64_t*)0x7fff001fece0 = v2973;

    // 0x180dfe6e7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2991;

    // 0x180dfe6fe: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t438;
    *(uint8_t*)0x7fff001fecc6 = t439;
    *(uint8_t*)0x7fff001fecc5 = t440;
    *(uint8_t*)0x7fff001fecc4 = t441;
    *(uint8_t*)0x7fff001fecc3 = t442;
    *(uint8_t*)0x7fff001fecc2 = t443;
    *(uint8_t*)0x7fff001fecc1 = t444;
    *(uint64_t*)0x7fff001fecc0 = v3006;

    // 0x180dfe715: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t445;
    *(uint8_t*)0x7fff001fecd6 = t446;
    *(uint8_t*)0x7fff001fecd5 = t447;
    *(uint8_t*)0x7fff001fecd4 = t448;
    *(uint8_t*)0x7fff001fecd3 = t449;
    *(uint8_t*)0x7fff001fecd2 = t450;
    *(uint8_t*)0x7fff001fecd1 = t451;
    *(uint64_t*)0x7fff001fecd0 = v3021;

    // 0x180dfe724: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3034;

    // 0x180dfe733: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3047;

    // 0x180dfe78b: cmp si, ax
    *(bytes<0>*)<sym> = 0x53d;

    // 0x180dfe7aa: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x7df;

    // 0x180dfe80f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x9e;
    *(uint8_t*)0x7fff001fed7e = 0x97;
    *(uint8_t*)0x7fff001fed7d = 0x1d;
    *(uint8_t*)0x7fff001fed7c = 0xe9;
    *(uint8_t*)0x7fff001fed7b = 0x73;
    *(uint8_t*)0x7fff001fed7a = 0x9a;
    *(uint8_t*)0x7fff001fed79 = 0x6a;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x180dfe84d: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180dfe948: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3648;

    // 0x180dfe95d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3668;

    // 0x180dfe96f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3710;

    // 0x180dfe979: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfe993: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3287;

    // 0x180dfe99f: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfe9ad: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfe9bd: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfea0a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3996;

    // 0x180dfea2a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4029;

    // 0x180dfea35: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4048;

    // 0x180dfea6a: cmp rcx, rax
    *(bytes<0>*)<sym> = v4080;

    // 0x180dfea6d: adc r8d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x180dfea9a: cmp al, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x180dfeaa4: cmp r15b, 5
    *(bytes<0>*)<sym> = 0x2;

    // 0x180dfeaab: cmp r15b, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x180dfeacb: test r10b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180dfead4: cmp al, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x180dfeadd: cmp r14b, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x180dfeae7: cmp dl, al
    *(bytes<0>*)<sym> = 0xfc;

    // 0x180dfeb36: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4422;

    // 0x180dfeb70: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x7df;

    // 0x180dfeb8b: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v4552;

    // 0x180dfeba2: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4572;

    // 0x180dfebdb: cmp rcx, rsi
    *(bytes<0>*)<sym> = t453;

    // 0x180dfebde: adc edx, 0
    *(bytes<0>*)<sym> = t454;

    // 0x180dfebe1: cmp r8d, 1
    *(bytes<0>*)<sym> = 0x23fefdfa;

    // 0x180dfebe5: adc edx, -1
    *(bytes<0>*)<sym> = t455;

    // 0x180dfebea: shr esi, 0x19
    *(bytes<0>*)<sym> = t456;

    // 0x180dfebed: and esi, 1
    *(bytes<0>*)<sym> = t457;

    // 0x180dfebf4: mov ebx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x180dfecef: mov edx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x180dfecf7: movzx eax, dl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x180dfecfa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t461;
    *(uint8_t*)0x7fff001fed8e = t462;
    *(uint8_t*)0x7fff001fed8d = t463;
    *(uint8_t*)0x7fff001fed8c = t464;
    *(uint8_t*)0x7fff001fed8b = t465;
    *(uint8_t*)0x7fff001fed8a = t466;
    *(uint8_t*)0x7fff001fed89 = t467;
    *(uint64_t*)0x7fff001fed88 = v5041;

    // 0x180dfed10: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v5058;

    // 0x180dfed27: mov dword ptr [rbp - 0xd4], eax
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180dfed43: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v5106;

    // 0x180dfed4e: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfc000008;

    // 0x180dfed6f: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x180dfed94: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v5252;

    // 0x180dfedbb: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5281;

    // 0x180dfedc9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5329;

    // 0x180dfedd8: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v5365;

    // 0x180dfedf4: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5390;

    // 0x180dfee04: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5428;

    // 0x180dfee18: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5447;

    // 0x180dfee28: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5496;

    // 0x180dfee2e: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180dfee36: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5531;

    // 0x180dfee56: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v5578;

    // 0x180dfee74: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfee79: mov dword ptr [rbp - 0xcc], ebx
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180dfee8b: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfeebc: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v5683;

    // 0x180dfeec6: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5782;

    // 0x180dfeed4: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180dfeee1: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xffe;

    // 0x180dfef01: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180dfef18: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180dfef34: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfef3b: mov dword ptr [rbp - 0xc4], r8d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180dfef66: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfefa6: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfefca: cmp r12d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfefd5: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dfeff3: mov dword ptr [rcx + rsi], eax
    *(uint32_t*)0x7fff001fed18 = 0x23fefdfb;

    // 0x180dfeffc: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff002: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff034: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6312;

    // 0x180dff043: cmp dword ptr [rbp - 0x1c], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff06a: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6392;

    // 0x180dff075: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6410;

    // 0x180dff083: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x180dff089: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6440;

    // 0x180dff0a6: cmp dword ptr [rbp - 0x20], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff0ad: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff0b2: mov dword ptr [rbp - 0x1c], r12d
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180dff0b6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff0bd: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180dff291: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t475;
    *(uint8_t*)0x7fff001fee1e = t476;
    *(uint8_t*)0x7fff001fee1d = t477;
    *(uint8_t*)0x7fff001fee1c = t478;
    *(uint8_t*)0x7fff001fee1b = t479;
    *(uint8_t*)0x7fff001fee1a = t480;
    *(uint8_t*)0x7fff001fee19 = t481;
    *(uint64_t*)0x7fff001fee18 = v7078;

    // 0x180dff2aa: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7116;

    // 0x180dff2ef: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7203;

    // 0x180dff308: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7012;

    // 0x180dff33c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x30b84435c660a400;

    // 0x180dff343: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7325;

    // 0x180dff376: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7382;

    // 0x180dff384: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7411;

    // 0x180dff3cc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7481;

    // 0x180dff3d9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7508;

    // 0x180dff3e0: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7521;

    // 0x180dff4b4: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7759;

    // 0x180dff502: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb63a46d011fdef31;

    // 0x180dff535: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v7911;

    // 0x180dff543: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v7940;

    // 0x180dff585: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t482;
    *(uint8_t*)0x7fff001fee1e = t483;
    *(uint8_t*)0x7fff001fee1d = t484;
    *(uint8_t*)0x7fff001fee1c = t485;
    *(uint8_t*)0x7fff001fee1b = t486;
    *(uint8_t*)0x7fff001fee1a = t487;
    *(uint8_t*)0x7fff001fee19 = t488;
    *(uint64_t*)0x7fff001fee18 = v8040;

    // 0x180dff623: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dff62c: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dff64d: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff662: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff6b7: cmp dword ptr [rbp - 0xd4], r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dff6c4: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dff6eb: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff6ff: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff750: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v8717;

    // 0x180dff753: mov qword ptr [rbx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t496;
    *(uint8_t*)0x7fff001fee7e = t497;
    *(uint8_t*)0x7fff001fee7d = t498;
    *(uint8_t*)0x7fff001fee7c = t499;
    *(uint8_t*)0x7fff001fee7b = t500;
    *(uint8_t*)0x7fff001fee7a = t501;
    *(uint8_t*)0x7fff001fee79 = t502;
    *(uint64_t*)0x7fff001fee78 = v8707;

    // 0x180dff793: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t503;
    *(uint8_t*)0x7fff001feebe = t504;
    *(uint8_t*)0x7fff001feebd = t505;
    *(uint8_t*)0x7fff001feebc = t506;
    *(uint8_t*)0x7fff001feebb = t507;
    *(uint8_t*)0x7fff001feeba = t508;
    *(uint8_t*)0x7fff001feeb9 = t509;
    *(uint64_t*)0x7fff001feeb8 = v8804;

    // 0x180dff7c1: movzx ecx, al
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x180dff7e3: cmp r13d, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff800: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dff88b: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t512;
    *(uint8_t*)0x7fff001feec6 = t513;
    *(uint8_t*)0x7fff001feec5 = t514;
    *(uint8_t*)0x7fff001feec4 = t515;
    *(uint8_t*)0x7fff001feec3 = t516;
    *(uint8_t*)0x7fff001feec2 = t517;
    *(uint8_t*)0x7fff001feec1 = t518;
    *(uint64_t*)0x7fff001feec0 = v9121;

    // 0x180dff8ea: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t519;
    *(uint8_t*)0x7fff001fee06 = t520;
    *(uint8_t*)0x7fff001fee05 = t521;
    *(uint8_t*)0x7fff001fee04 = t522;
    *(uint8_t*)0x7fff001fee03 = t523;
    *(uint8_t*)0x7fff001fee02 = t524;
    *(uint8_t*)0x7fff001fee01 = t525;
    *(uint64_t*)0x7fff001fee00 = v9200;

    // 0x180dff902: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t526;
    *(uint8_t*)0x7fff001fedd6 = t527;
    *(uint8_t*)0x7fff001fedd5 = t528;
    *(uint8_t*)0x7fff001fedd4 = t529;
    *(uint8_t*)0x7fff001fedd3 = t530;
    *(uint8_t*)0x7fff001fedd2 = t531;
    *(uint8_t*)0x7fff001fedd1 = t532;
    *(uint64_t*)0x7fff001fedd0 = v9225;

    // 0x180dff996: mov qword ptr [rax + 0x88], r8
    *(uint64_t*)0x7fff001feec8 = v9433;

    // 0x180dff9c0: mov qword ptr [rax + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t533;
    *(uint8_t*)0x7fff001feefe = t534;
    *(uint8_t*)0x7fff001feefd = t535;
    *(uint8_t*)0x7fff001feefc = t536;
    *(uint8_t*)0x7fff001feefb = t537;
    *(uint8_t*)0x7fff001feefa = t538;
    *(uint8_t*)0x7fff001feef9 = t539;
    *(uint64_t*)0x7fff001feef8 = v9466;

    // 0x180dff9d3: mov qword ptr [rax + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t540;
    *(uint8_t*)0x7fff001fef0e = t541;
    *(uint8_t*)0x7fff001fef0d = t542;
    *(uint8_t*)0x7fff001fef0c = t543;
    *(uint8_t*)0x7fff001fef0b = t544;
    *(uint8_t*)0x7fff001fef0a = t545;
    *(uint8_t*)0x7fff001fef09 = t546;
    *(uint64_t*)0x7fff001fef08 = v9505;

    // 0x180dffa17: mov qword ptr [r15 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v9601;

    // 0x180dffa41: mov qword ptr [r15 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9636;

    // 0x180dffaad: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t547;
    *(uint8_t*)0x7fff001fefde = t548;
    *(uint8_t*)0x7fff001fefdd = t549;
    *(uint8_t*)0x7fff001fefdc = t550;
    *(uint8_t*)0x7fff001fefdb = t551;
    *(uint8_t*)0x7fff001fefda = t552;
    *(uint8_t*)0x7fff001fefd9 = t553;
    *(uint64_t*)0x7fff001fefd8 = v9761;

    // 0x1811226bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v9934;

    // 0x1811226ca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t561;
    *(uint8_t*)0x7fff001fed86 = t562;
    *(uint8_t*)0x7fff001fed85 = t563;
    *(uint8_t*)0x7fff001fed84 = t564;
    *(uint8_t*)0x7fff001fed83 = t565;
    *(uint8_t*)0x7fff001fed82 = t566;
    *(uint8_t*)0x7fff001fed81 = t567;
    *(uint64_t*)0x7fff001fed80 = v9961;

    // 0x1811226db: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t568;
    *(uint8_t*)0x7fff001fedde = t569;
    *(uint8_t*)0x7fff001feddd = t570;
    *(uint8_t*)0x7fff001feddc = t571;
    *(uint8_t*)0x7fff001feddb = t572;
    *(uint8_t*)0x7fff001fedda = t573;
    *(uint8_t*)0x7fff001fedd9 = t574;
    *(uint64_t*)0x7fff001fedd8 = v9976;

    // 0x181122706: cmp rdx, rax
    *(bytes<0>*)<sym> = t575;

    // 0x181122709: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2f = t576;

    // 0x181122719: cmp rdx, rax
    *(bytes<0>*)<sym> = t577;

    // 0x181122723: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10033;

    // 0x18112272e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9989;

    // 0x18112273b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v10061;

    // 0x181122754: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v10102;

    // 0x18112276a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t578;
    *(uint8_t*)0x7fff001fedd6 = t579;
    *(uint8_t*)0x7fff001fedd5 = t580;
    *(uint8_t*)0x7fff001fedd4 = t581;
    *(uint8_t*)0x7fff001fedd3 = t582;
    *(uint8_t*)0x7fff001fedd2 = t583;
    *(uint8_t*)0x7fff001fedd1 = t584;
    *(uint64_t*)0x7fff001fedd0 = v10135;

    // 0x181122776: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v10148;

    // 0x181122782: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10161;

    // 0x181122791: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t592;
    *(uint8_t*)0x7fff001fedc6 = t593;
    *(uint8_t*)0x7fff001fedc5 = t594;
    *(uint8_t*)0x7fff001fedc4 = t595;
    *(uint8_t*)0x7fff001fedc3 = t596;
    *(uint8_t*)0x7fff001fedc2 = t597;
    *(uint8_t*)0x7fff001fedc1 = t598;
    *(uint64_t*)0x7fff001fedc0 = v10174;

    // 0x18112279d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t599;
    *(uint8_t*)0x7fff001fed26 = t600;
    *(uint8_t*)0x7fff001fed25 = t601;
    *(uint8_t*)0x7fff001fed24 = t602;
    *(uint8_t*)0x7fff001fed23 = t603;
    *(uint8_t*)0x7fff001fed22 = t604;
    *(uint8_t*)0x7fff001fed21 = t605;
    *(uint64_t*)0x7fff001fed20 = v10187;

    // 0x1811227ac: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t606;
    *(uint8_t*)0x7fff001fedbe = t607;
    *(uint8_t*)0x7fff001fedbd = t608;
    *(uint8_t*)0x7fff001fedbc = t609;
    *(uint8_t*)0x7fff001fedbb = t610;
    *(uint8_t*)0x7fff001fedba = t611;
    *(uint8_t*)0x7fff001fedb9 = t612;
    *(uint64_t*)0x7fff001fedb8 = v10200;

    // 0x1811227b8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t613;
    *(uint8_t*)0x7fff001fecfe = t614;
    *(uint8_t*)0x7fff001fecfd = t615;
    *(uint8_t*)0x7fff001fecfc = t616;
    *(uint8_t*)0x7fff001fecfb = t617;
    *(uint8_t*)0x7fff001fecfa = t618;
    *(uint8_t*)0x7fff001fecf9 = t619;
    *(uint64_t*)0x7fff001fecf8 = v10213;

    // 0x1811227c7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v10226;

    // 0x1811227d6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t620;
    *(uint8_t*)0x7fff001fed46 = t621;
    *(uint8_t*)0x7fff001fed45 = t622;
    *(uint8_t*)0x7fff001fed44 = t623;
    *(uint8_t*)0x7fff001fed43 = t624;
    *(uint8_t*)0x7fff001fed42 = t625;
    *(uint8_t*)0x7fff001fed41 = t626;
    *(uint64_t*)0x7fff001fed40 = v10239;

    // 0x1811227e5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10252;

    // 0x1811227f1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t627;
    *(uint8_t*)0x7fff001feda6 = t628;
    *(uint8_t*)0x7fff001feda5 = t629;
    *(uint8_t*)0x7fff001feda4 = t630;
    *(uint8_t*)0x7fff001feda3 = t631;
    *(uint8_t*)0x7fff001feda2 = t632;
    *(uint8_t*)0x7fff001feda1 = t633;
    *(uint64_t*)0x7fff001feda0 = v10265;

    // 0x181122800: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10278;

    // 0x181122908: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v9991;

    // 0x181122954: cmp rax, 1
    *(bytes<0>*)<sym> = 0x68c6595dc;

    // 0x18112295c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10;

    // 0x181122989: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10757;

    // 0x181122ab1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181122ac2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x9e;
    *(uint8_t*)0x7fff001fed36 = 0x97;
    *(uint8_t*)0x7fff001fed35 = 0x1d;
    *(uint8_t*)0x7fff001fed34 = 0xe9;
    *(uint8_t*)0x7fff001fed33 = 0x73;
    *(uint8_t*)0x7fff001fed32 = 0x9a;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v11120;

    // 0x181122ad4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11137;

    // 0x181122b1d: cmp rax, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x181122b20: adc ebx, 0
    *(bytes<0>*)<sym> = t642;

    // 0x181122bce: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0xa2;
    *(uint8_t*)0x7fff001fed55 = 0x9f;
    *(uint8_t*)0x7fff001fed54 = 0xd0;
    *(uint8_t*)0x7fff001fed53 = 0x9;
    *(uint8_t*)0x7fff001fed52 = 0x2;
    *(uint8_t*)0x7fff001fed51 = 0x94;
    *(uint64_t*)0x7fff001fed50 = v11440;

    // 0x181122be2: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x9e;
    *(uint8_t*)0x7fff001fed6e = 0x97;
    *(uint8_t*)0x7fff001fed6d = 0x1d;
    *(uint8_t*)0x7fff001fed6c = 0xe9;
    *(uint8_t*)0x7fff001fed6b = 0x73;
    *(uint8_t*)0x7fff001fed6a = 0x9a;
    *(uint8_t*)0x7fff001fed69 = 0x6a;
    *(uint64_t*)0x7fff001fed68 = v11371;

    // 0x181122c18: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xf0;
    *(uint8_t*)0x7fff001fed4e = 0x1d;
    *(uint8_t*)0x7fff001fed4d = 0x81;
    *(uint8_t*)0x7fff001fed4c = 0x2d;
    *(uint8_t*)0x7fff001fed4b = 0x3d;
    *(uint8_t*)0x7fff001fed4a = 0x46;
    *(uint8_t*)0x7fff001fed49 = 0x98;
    *(uint64_t*)0x7fff001fed48 = v11531;

    // 0x181122c26: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x7e;
    *(uint8_t*)0x7fff001fecf6 = 0x2d;
    *(uint8_t*)0x7fff001fecf5 = 0xa1;
    *(uint8_t*)0x7fff001fecf4 = 0x40;
    *(uint8_t*)0x7fff001fecf3 = 0x58;
    *(uint8_t*)0x7fff001fecf2 = 0x4b;
    *(uint8_t*)0x7fff001fecf1 = 0x8c;
    *(uint64_t*)0x7fff001fecf0 = v11553;

    // 0x181122c83: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x89;
    *(uint8_t*)0x7fff001fed5e = 0x5e;
    *(uint8_t*)0x7fff001fed5d = 0xfb;
    *(uint8_t*)0x7fff001fed5c = 0xa;
    *(uint8_t*)0x7fff001fed5b = 0xf9;
    *(uint8_t*)0x7fff001fed5a = 0x5a;
    *(uint8_t*)0x7fff001fed59 = 0x24;
    *(uint64_t*)0x7fff001fed58 = v11664;

    // 0x181122cf0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11726;

    // 0x181122d0d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11835;

    // 0x181122d59: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11924;

    // 0x181122daa: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd71476e04aa55531;

    // 0x181122dbc: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12041;

    // 0x181122df1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12098;

    // 0x181122dff: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x9d;
    *(uint8_t*)0x7fff001fed16 = 0xe9;
    *(uint8_t*)0x7fff001fed15 = 0x35;
    *(uint8_t*)0x7fff001fed14 = 0x74;
    *(uint8_t*)0x7fff001fed13 = 0xd8;
    *(uint8_t*)0x7fff001fed12 = 0x39;
    *(uint8_t*)0x7fff001fed11 = 0x33;
    *(uint64_t*)0x7fff001fed10 = v12127;

    // 0x181122e89: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12305;

    // 0x181122e99: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12343;

    // 0x181122ea8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12373;

    // 0x181122f67: mov ebx, edx
    *(bytes<0>*)<sym> = t643;

    // 0x181122f6c: movzx ebx, bl
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x181122f6f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t646;
    *(uint8_t*)0x7fff001fedae = t647;
    *(uint8_t*)0x7fff001fedad = t648;
    *(uint8_t*)0x7fff001fedac = t649;
    *(uint8_t*)0x7fff001fedab = t650;
    *(uint8_t*)0x7fff001fedaa = t651;
    *(uint8_t*)0x7fff001feda9 = t652;
    *(uint64_t*)0x7fff001feda8 = v12611;

    // 0x181122f8d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12404;

    // 0x181122fc2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2fa38beac040487c;

    // 0x181123004: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xd8;
    *(uint8_t*)0x7fff001fed3e = 0xc1;
    *(uint8_t*)0x7fff001fed3d = 0x6b;
    *(uint8_t*)0x7fff001fed3c = 0x5b;
    *(uint8_t*)0x7fff001fed3b = 0xe4;
    *(uint8_t*)0x7fff001fed3a = 0xb5;
    *(uint8_t*)0x7fff001fed39 = 0xf9;
    *(uint64_t*)0x7fff001fed38 = v12787;

    // 0x18112304f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12736;

    // 0x181123059: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t653;
    *(uint8_t*)0x7fff001fedfe = t654;
    *(uint8_t*)0x7fff001fedfd = t655;
    *(uint8_t*)0x7fff001fedfc = t656;
    *(uint8_t*)0x7fff001fedfb = t657;
    *(uint8_t*)0x7fff001fedfa = t658;
    *(uint8_t*)0x7fff001fedf9 = t659;
    *(uint64_t*)0x7fff001fedf8 = v12916;

    // 0x1811230b5: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v9924;

    // 0x181123105: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t660;
    *(uint8_t*)0x7fff001fed76 = t661;
    *(uint8_t*)0x7fff001fed75 = t662;
    *(uint8_t*)0x7fff001fed74 = t663;
    *(uint8_t*)0x7fff001fed73 = t650;
    *(uint8_t*)0x7fff001fed72 = t651;
    *(uint8_t*)0x7fff001fed71 = t652;
    *(uint64_t*)0x7fff001fed70 = v13114;

    // 0x181123113: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t664;
    *(uint8_t*)0x7fff001fee1e = t665;
    *(uint8_t*)0x7fff001fee1d = t666;
    *(uint8_t*)0x7fff001fee1c = t667;
    *(uint8_t*)0x7fff001fee1b = t650;
    *(uint8_t*)0x7fff001fee1a = t651;
    *(uint8_t*)0x7fff001fee19 = t652;
    *(uint64_t*)0x7fff001fee18 = v13134;

    // 0x18112314a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t668;
    *(uint8_t*)0x7fff001fedde = t669;
    *(uint8_t*)0x7fff001feddd = t670;
    *(uint8_t*)0x7fff001feddc = t671;
    *(uint8_t*)0x7fff001feddb = t672;
    *(uint8_t*)0x7fff001fedda = t673;
    *(uint8_t*)0x7fff001fedd9 = t674;
    *(uint64_t*)0x7fff001fedd8 = v13200;

    // 0x1811231c9: and r9d, edi
    *(bytes<0>*)<sym> = t675;

    // 0x18112322a: cmp r10, r15
    *(bytes<0>*)<sym> = t676;

    // 0x18112322d: adc ecx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x181123235: cmp r10, rsi
    *(bytes<0>*)<sym> = t678;

    // 0x181123238: sbb ecx, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x1811232c6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t680;
    *(uint8_t*)0x7fff001fedd6 = t681;
    *(uint8_t*)0x7fff001fedd5 = t682;
    *(uint8_t*)0x7fff001fedd4 = t683;
    *(uint8_t*)0x7fff001fedd3 = t684;
    *(uint8_t*)0x7fff001fedd2 = t685;
    *(uint8_t*)0x7fff001fedd1 = t686;
    *(uint64_t*)0x7fff001fedd0 = v13700;

    // 0x181123339: cmp rax, r10
    *(bytes<0>*)<sym> = 0x3226c7;

    // 0x1811233d3: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t687;
    *(uint8_t*)0x7fff001fedce = t688;
    *(uint8_t*)0x7fff001fedcd = t689;
    *(uint8_t*)0x7fff001fedcc = t690;
    *(uint8_t*)0x7fff001fedcb = t691;
    *(uint8_t*)0x7fff001fedca = t692;
    *(uint8_t*)0x7fff001fedc9 = t693;
    *(uint64_t*)0x7fff001fedc8 = v14064;

    // 0x1811234dc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t694;
    *(uint8_t*)0x7fff001fedc6 = t695;
    *(uint8_t*)0x7fff001fedc5 = t696;
    *(uint8_t*)0x7fff001fedc4 = t697;
    *(uint8_t*)0x7fff001fedc3 = t698;
    *(uint8_t*)0x7fff001fedc2 = t699;
    *(uint8_t*)0x7fff001fedc1 = t700;
    *(uint64_t*)0x7fff001fedc0 = v14367;

    // 0x181123615: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t701;
    *(uint8_t*)0x7fff001fedbe = t702;
    *(uint8_t*)0x7fff001fedbd = t703;
    *(uint8_t*)0x7fff001fedbc = t704;
    *(uint8_t*)0x7fff001fedbb = t705;
    *(uint8_t*)0x7fff001fedba = t706;
    *(uint8_t*)0x7fff001fedb9 = t707;
    *(uint64_t*)0x7fff001fedb8 = v14759;

    // 0x18112378b: mov ecx, r15d
    *(bytes<0>*)<sym> = t708;

    // 0x18112378e: xor ecx, 0x89af8b70
    *(bytes<0>*)<sym> = t709;

    // 0x181123797: sub r8d, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x18112379a: add r8d, 0x7bfc38cd
    *(bytes<0>*)<sym> = t711;

    // 0x1811237af: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t712;
    *(uint8_t*)0x7fff001fee46 = t713;
    *(uint8_t*)0x7fff001fee45 = t714;
    *(uint8_t*)0x7fff001fee44 = t715;
    *(uint8_t*)0x7fff001fee43 = t716;
    *(uint8_t*)0x7fff001fee42 = t717;
    *(uint8_t*)0x7fff001fee41 = t718;
    *(uint64_t*)0x7fff001fee40 = v15264;

    // 0x1811237b6: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t719;
    *(uint8_t*)0x7fff001fee7e = t720;
    *(uint8_t*)0x7fff001fee7d = t721;
    *(uint8_t*)0x7fff001fee7c = t722;
    *(uint8_t*)0x7fff001fee7b = t723;
    *(uint8_t*)0x7fff001fee7a = t724;
    *(uint8_t*)0x7fff001fee79 = t725;
    *(uint64_t*)0x7fff001fee78 = v15279;

    // 0x1811237be: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t726;
    *(uint8_t*)0x7fff001feebe = t727;
    *(uint8_t*)0x7fff001feebd = t728;
    *(uint8_t*)0x7fff001feebc = t729;
    *(uint8_t*)0x7fff001feebb = t730;
    *(uint8_t*)0x7fff001feeba = t731;
    *(uint8_t*)0x7fff001feeb9 = t732;
    *(uint64_t*)0x7fff001feeb8 = v15292;

    // 0x1811237c6: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t733;
    *(uint8_t*)0x7fff001feec6 = t734;
    *(uint8_t*)0x7fff001feec5 = t735;
    *(uint8_t*)0x7fff001feec4 = t736;
    *(uint8_t*)0x7fff001feec3 = t737;
    *(uint8_t*)0x7fff001feec2 = t738;
    *(uint8_t*)0x7fff001feec1 = t739;
    *(uint64_t*)0x7fff001feec0 = v15305;

    // 0x1811237cd: mov qword ptr [r11 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14257;

    // 0x1811237d8: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t740;
    *(uint8_t*)0x7fff001feee6 = t741;
    *(uint8_t*)0x7fff001feee5 = t742;
    *(uint8_t*)0x7fff001feee4 = t743;
    *(uint8_t*)0x7fff001feee3 = t744;
    *(uint8_t*)0x7fff001feee2 = t745;
    *(uint8_t*)0x7fff001feee1 = t746;
    *(uint64_t*)0x7fff001feee0 = v15329;

    // 0x1811237df: mov qword ptr [r11 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t747;
    *(uint8_t*)0x7fff001feefe = t748;
    *(uint8_t*)0x7fff001feefd = t749;
    *(uint8_t*)0x7fff001feefc = t750;
    *(uint8_t*)0x7fff001feefb = t751;
    *(uint8_t*)0x7fff001feefa = t752;
    *(uint8_t*)0x7fff001feef9 = t753;
    *(uint64_t*)0x7fff001feef8 = v14516;

    // 0x1811237ea: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t754;
    *(uint8_t*)0x7fff001fef0e = t755;
    *(uint8_t*)0x7fff001fef0d = t756;
    *(uint8_t*)0x7fff001fef0c = t757;
    *(uint8_t*)0x7fff001fef0b = t758;
    *(uint8_t*)0x7fff001fef0a = t759;
    *(uint8_t*)0x7fff001fef09 = t760;
    *(uint64_t*)0x7fff001fef08 = v15353;

    // 0x1811237f1: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t761;
    *(uint8_t*)0x7fff001fef36 = t762;
    *(uint8_t*)0x7fff001fef35 = t763;
    *(uint8_t*)0x7fff001fef34 = t764;
    *(uint8_t*)0x7fff001fef33 = t765;
    *(uint8_t*)0x7fff001fef32 = t766;
    *(uint8_t*)0x7fff001fef31 = t767;
    *(uint64_t*)0x7fff001fef30 = v14955;

    // 0x18112380a: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181123817: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181123833: movzx esi, sil
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x181123837: and esi, 1
    *(bytes<0>*)<sym> = t770;

    // 0x181123855: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t771;
    *(uint8_t*)0x7fff001feda6 = t772;
    *(uint8_t*)0x7fff001feda5 = t773;
    *(uint8_t*)0x7fff001feda4 = t774;
    *(uint8_t*)0x7fff001feda3 = t775;
    *(uint8_t*)0x7fff001feda2 = t776;
    *(uint8_t*)0x7fff001feda1 = t777;
    *(uint64_t*)0x7fff001feda0 = v15503;

    // 0x181123883: add eax, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x181123885: add eax, 0x8403c733
    *(bytes<0>*)<sym> = t779;

    // 0x18112389b: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t780;
    *(uint8_t*)0x7fff001fef3e = t781;
    *(uint8_t*)0x7fff001fef3d = t782;
    *(uint8_t*)0x7fff001fef3c = t783;
    *(uint8_t*)0x7fff001fef3b = t784;
    *(uint8_t*)0x7fff001fef3a = t785;
    *(uint8_t*)0x7fff001fef39 = t786;
    *(uint64_t*)0x7fff001fef38 = v15627;

    // 0x181123978: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15806;

    // 0x181123986: mov qword ptr [r13 + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = t787;
    *(uint8_t*)0x7fff001fefbe = t788;
    *(uint8_t*)0x7fff001fefbd = t789;
    *(uint8_t*)0x7fff001fefbc = t790;
    *(uint8_t*)0x7fff001fefbb = t791;
    *(uint8_t*)0x7fff001fefba = t792;
    *(uint8_t*)0x7fff001fefb9 = t793;
    *(uint64_t*)0x7fff001fefb8 = v15823;

    // 0x1811239e5: mov qword ptr [r13 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v15950;

    // 0x181123a83: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t794;
    *(uint8_t*)0x7fff001fefde = t795;
    *(uint8_t*)0x7fff001fefdd = t796;
    *(uint8_t*)0x7fff001fefdc = t797;
    *(uint8_t*)0x7fff001fefdb = t798;
    *(uint8_t*)0x7fff001fefda = t799;
    *(uint8_t*)0x7fff001fefd9 = t800;
    *(uint64_t*)0x7fff001fefd8 = v16131;

    // 0x1803e44ad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1803e44b2;

    // 0x1803e44ba: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1803e44bf;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t801;
    *(uint8_t*)0x7fff001feff6 = t802;
    *(uint8_t*)0x7fff001feff5 = t803;
    *(uint8_t*)0x7fff001feff4 = t804;
    *(uint8_t*)0x7fff001feff3 = t805;
    *(uint8_t*)0x7fff001feff2 = t806;
    *(uint8_t*)0x7fff001feff1 = t807;
    *(uint64_t*)0x7fff001feff0 = v16388;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t808;
    *(uint8_t*)0x7fff001fefee = t809;
    *(uint8_t*)0x7fff001fefed = t810;
    *(uint8_t*)0x7fff001fefec = t811;
    *(uint8_t*)0x7fff001fefeb = t812;
    *(uint8_t*)0x7fff001fefea = t813;
    *(uint8_t*)0x7fff001fefe9 = t814;
    *(uint64_t*)0x7fff001fefe8 = v16392;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t815;
    *(uint8_t*)0x7fff001fefe6 = t816;
    *(uint8_t*)0x7fff001fefe5 = t817;
    *(uint8_t*)0x7fff001fefe4 = t818;
    *(uint8_t*)0x7fff001fefe3 = t819;
    *(uint8_t*)0x7fff001fefe2 = t820;
    *(uint8_t*)0x7fff001fefe1 = t821;
    *(uint64_t*)0x7fff001fefe0 = v16408;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t822;
    *(uint8_t*)0x7fff001fefde = t823;
    *(uint8_t*)0x7fff001fefdd = t824;
    *(uint8_t*)0x7fff001fefdc = t825;
    *(uint8_t*)0x7fff001fefdb = t826;
    *(uint8_t*)0x7fff001fefda = t827;
    *(uint8_t*)0x7fff001fefd9 = t828;
    *(uint64_t*)0x7fff001fefd8 = v16366;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t829;
    *(uint8_t*)0x7fff001fefd6 = t830;
    *(uint8_t*)0x7fff001fefd5 = t831;
    *(uint8_t*)0x7fff001fefd4 = t832;
    *(uint8_t*)0x7fff001fefd3 = t833;
    *(uint8_t*)0x7fff001fefd2 = t834;
    *(uint8_t*)0x7fff001fefd1 = t835;
    *(uint64_t*)0x7fff001fefd0 = v16400;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x5fdc9dea330bb5d3: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t836;
    *(uint8_t*)0x2d53916f071f6efe = t836;

    // 0x5fdc9dea330bb5d5: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t837;
    *(uint8_t*)0x2d53916f071f6efe = t837;

    // 0x5fdc9dea330bb5d7: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t838;
    *(uint8_t*)0x2d53916f071f6efe = t838;

    // 0x5fdc9dea330bb5d9: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t839;
    *(uint8_t*)0x2d53916f071f6efe = t839;

    // 0x5fdc9dea330bb5db: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t840;
    *(uint8_t*)0x2d53916f071f6efe = t840;

    // 0x5fdc9dea330bb5dd: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t841;
    *(uint8_t*)0x2d53916f071f6efe = t841;

    // 0x5fdc9dea330bb5df: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t842;
    *(uint8_t*)0x2d53916f071f6efe = t842;

    // 0x5fdc9dea330bb5e1: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t843;
    *(uint8_t*)0x2d53916f071f6efe = t843;

    // 0x5fdc9dea330bb5e3: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t844;
    *(uint8_t*)0x2d53916f071f6efe = t844;

    // 0x5fdc9dea330bb5e5: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t845;
    *(uint8_t*)0x2d53916f071f6efe = t845;

    // 0x5fdc9dea330bb5e7: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t846;
    *(uint8_t*)0x2d53916f071f6efe = t846;

    // 0x5fdc9dea330bb5e9: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t847;
    *(uint8_t*)0x2d53916f071f6efe = t847;

    // 0x5fdc9dea330bb5eb: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t848;
    *(uint8_t*)0x2d53916f071f6efe = t848;

    // 0x5fdc9dea330bb5ed: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t849;
    *(uint8_t*)0x2d53916f071f6efe = t849;

    // 0x5fdc9dea330bb5ef: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t850;
    *(uint8_t*)0x2d53916f071f6efe = t850;

    // 0x5fdc9dea330bb5f1: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t851;
    *(uint8_t*)0x2d53916f071f6efe = t851;

    // 0x5fdc9dea330bb5f3: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t852;
    *(uint8_t*)0x2d53916f071f6efe = t852;

    // 0x5fdc9dea330bb5f5: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t853;
    *(uint8_t*)0x2d53916f071f6efe = t853;

    // 0x5fdc9dea330bb5f7: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t854;
    *(uint8_t*)0x2d53916f071f6efe = t854;

    // 0x5fdc9dea330bb5f9: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t855;
    *(uint8_t*)0x2d53916f071f6efe = t855;

    // 0x5fdc9dea330bb5fb: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t856;
    *(uint8_t*)0x2d53916f071f6efe = t856;

    // 0x5fdc9dea330bb5fd: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t857;
    *(uint8_t*)0x2d53916f071f6efe = t857;

    // 0x5fdc9dea330bb5ff: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t858;
    *(uint8_t*)0x2d53916f071f6efe = t858;

    // 0x5fdc9dea330bb601: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t859;
    *(uint8_t*)0x2d53916f071f6efe = t859;

    // 0x5fdc9dea330bb603: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t860;
    *(uint8_t*)0x2d53916f071f6efe = t860;

    // 0x5fdc9dea330bb605: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t861;
    *(uint8_t*)0x2d53916f071f6efe = t861;

    // 0x5fdc9dea330bb607: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t862;
    *(uint8_t*)0x2d53916f071f6efe = t862;

    // 0x5fdc9dea330bb609: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t863;
    *(uint8_t*)0x2d53916f071f6efe = t863;

    // 0x5fdc9dea330bb60b: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t864;
    *(uint8_t*)0x2d53916f071f6efe = t864;

    // 0x5fdc9dea330bb60d: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t865;
    *(uint8_t*)0x2d53916f071f6efe = t865;

    // 0x5fdc9dea330bb60f: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t866;
    *(uint8_t*)0x2d53916f071f6efe = t866;

    // 0x5fdc9dea330bb611: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t867;
    *(uint8_t*)0x2d53916f071f6efe = t867;

    // 0x5fdc9dea330bb613: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t868;
    *(uint8_t*)0x2d53916f071f6efe = t868;

    // 0x5fdc9dea330bb615: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t869;
    *(uint8_t*)0x2d53916f071f6efe = t869;

    // 0x5fdc9dea330bb617: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t870;
    *(uint8_t*)0x2d53916f071f6efe = t870;

    // 0x5fdc9dea330bb619: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t871;
    *(uint8_t*)0x2d53916f071f6efe = t871;

    // 0x5fdc9dea330bb61b: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t872;
    *(uint8_t*)0x2d53916f071f6efe = t872;

    // 0x5fdc9dea330bb61d: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t873;
    *(uint8_t*)0x2d53916f071f6efe = t873;

    // 0x5fdc9dea330bb61f: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t874;
    *(uint8_t*)0x2d53916f071f6efe = t874;

    // 0x5fdc9dea330bb621: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t875;
    *(uint8_t*)0x2d53916f071f6efe = t875;

    // 0x5fdc9dea330bb623: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t876;
    *(uint8_t*)0x2d53916f071f6efe = t876;
```
