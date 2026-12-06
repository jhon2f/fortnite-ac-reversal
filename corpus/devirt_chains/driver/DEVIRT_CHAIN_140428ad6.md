# Devirtualized pseudocode — chain driver_140428ad6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140428ad6` |
| seed | `0xe262eddcd66fc9f7` |
| insns_emulated | `4000` |
| expected_insns | `2110` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25410` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1995 |
| raw mem_writes | 5530 |
| stmts after lifting | 7525 |
| constant-only writes before fold | 5882 |
| constant-only writes after fold  | 5882 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 5156 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25412
```

## CSE common sub-expressions

```
    t1 = (v3588 ^ v3586)
    t2 = (v3590 * v3586)
    t3 = (v3601 >> 0x3c)
    t4 = (v3610 >> 0x20)
    t5 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
    t6 = (v3619 ^ v3597)
    t7 = (v3626 * v3586)
    t8 = (v3639 ^ v3637)
    t9 = (v3641 * v3637)
   t10 = (v3652 >> 0x3c)
   t11 = (v3661 >> 0x20)
   t12 = (v3663 >> (zext<64>(extract<7:0>(v3654)) & 0x3f))
   t13 = (v3670 ^ v3648)
   t14 = (v3677 * v3637)
   t15 = (v3684 ^ v3633)
   t16 = (v3695 ^ v3688)
   t17 = (v3706 ^ v3704)
   t18 = (v3708 * v3704)
   t19 = (v3719 >> 0x3c)
   t20 = (v3728 >> 0x20)
   t21 = (v3730 >> (zext<64>(extract<7:0>(v3721)) & 0x3f))
   t22 = (v3737 ^ v3715)
   t23 = (v3744 * v3704)
   t24 = (v3751 ^ v3633)
   t25 = (v3764 ^ v3762)
   t26 = (v3766 * v3762)
   t27 = (v3777 >> 0x3c)
   t28 = (v3786 >> 0x20)
   t29 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t30 = (v3802 ^ v3755)
   t31 = (v3804 | v3697)
   t32 = (v3795 ^ v3773)
   t33 = (v3818 * v3762)
   t34 = (v3825 ^ v3633)
   t35 = (v3836 ^ v3829)
   t36 = (v3838 | v3811)
   t37 = concat(0x0, ((v3868 == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v3863), 0x1)
   t39 = concat(extract<63:8>(v3811), 0x1)
   t40 = concat(extract<63:8>(v3829), 0x1)
   t41 = zext<?>(v3906)
   t42 = zext<?>(v4240)
   t43 = concat(extract<63:8>(v4241), 0x1)
   t44 = (v4124 - v4210)
   t45 = -(v4839)
   t46 = (v3584 ^ v5083)
   t47 = (v5085 * v5083)
   t48 = (v5096 >> 0x3c)
   t49 = (v5105 >> 0x20)
   t50 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t51 = (v5114 ^ v5092)
   t52 = (v5121 * v5083)
   t53 = (v5128 ^ v3633)
   t54 = (v5167 + v5159)
   t55 = (v5344 - v5323)
   t56 = (v5368 + v5360)
   t57 = (v5410 * v4098)
   t58 = zext<?>(v5418)
   t59 = zext<?>(v5421)
   t60 = zext<?>(v5429)
   t61 = zext<?>(v5438)
   t62 = zext<?>(v5443)
   t63 = zext<?>(v5451)
   t64 = zext<?>(v5460)
   t65 = zext<?>(v5463)
   t66 = zext<?>(v5472)
   t67 = (v5480 >> 0x17)
   t68 = (v5489 >> 0x16)
   t69 = zext<?>(v5498)
   t70 = concat(0x0, ((v5515 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((~(v5532) & ~(v5536)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v5540)
   t73 = zext<?>(v5551)
   t74 = zext<?>(v5556)
   t75 = zext<?>(v5564)
   t76 = zext<?>(v5573)
   t77 = zext<?>(v5582)
   t78 = (v5574 << 0x17)
   t79 = (v5473 | v5590)
   t80 = (v5604 >> 0x2e)
   t81 = (v5412 >> 0x2d)
   t82 = zext<?>(v5620)
   t83 = concat(0x0, ((v5637 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v5661)
   t86 = zext<?>(v5669)
   t87 = concat(0x0, (((~(v5686) & ~(v5690)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5718)
   t89 = zext<?>(v5726)
   t90 = concat(0x0, ((v5747 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5751)
   t92 = zext<?>(v5759)
   t93 = zext<?>(v5767)
   t94 = zext<?>(v5776)
   t95 = zext<?>(v5785)
   t96 = zext<?>(v5794)
   t97 = (v5795 << 0x2e)
   t98 = (v5597 & v5810)
   t99 = (v5812 | v5803)
  t100 = (v5826 - v5819)
  t101 = (v5838 + v5819)
  t102 = (v5819 - v5850)
  t103 = (v5866 - v5850)
  t104 = (v5928 - v5921)
  t105 = (v5938 + v5930)
  t106 = (v5950 + v5958)
  t107 = (v4165 + v4862)
  t108 = (v6162 * v6182)
  t109 = zext<?>(v6305)
  t110 = zext<?>(v6308)
  t111 = (v6436 - v6434)
  t112 = (v6452 - v6434)
  t113 = (v6483 + v6475)
  t114 = (v7649 & v7651)
  t115 = (v7687 >> 0x27)
  t116 = (v7679 & v7651)
  t117 = zext<?>(v7720)
  t118 = zext<?>(v7737)
  t119 = (v7746 << 0x27)
  t120 = (v7754 | v7705)
  t121 = (v7770 ^ v7768)
  t122 = (v7772 * v7768)
  t123 = (v7783 >> 0x3c)
  t124 = (v7792 >> 0x20)
  t125 = (v7794 >> (zext<64>(extract<7:0>(v7785)) & 0x3f))
  t126 = (v7801 ^ v7779)
  t127 = (v7808 * v7768)
  t128 = (v7821 ^ v7819)
  t129 = (v7823 * v7819)
  t130 = (v7834 >> 0x3c)
  t131 = (v7843 >> 0x20)
  t132 = (v7845 >> (zext<64>(extract<7:0>(v7836)) & 0x3f))
  t133 = (v7852 ^ v7830)
  t134 = (v7859 * v7819)
  t135 = (v7815 ^ v7866)
  t136 = (v7879 ^ v7870)
  t137 = (v7890 ^ v7888)
  t138 = (v7903 * v7888)
  t139 = (v7914 >> 0x3c)
  t140 = (v7923 >> 0x20)
  t141 = (v7925 >> (zext<64>(extract<7:0>(v7916)) & 0x3f))
  t142 = (v7932 ^ v7910)
  t143 = (v7939 * v7888)
  t144 = (v7946 ^ v7877)
  t145 = (v7968 ^ v7950)
  t146 = (v7970 | v7881)
  t147 = concat(0x0, ((v7989 == 1) ? 0x1 : 0x0))
  t148 = (v7995 ^ v7993)
  t149 = (v7997 * v7993)
  t150 = (v8008 >> 0x3c)
  t151 = (v8017 >> 0x20)
  t152 = (v8019 >> (zext<64>(extract<7:0>(v8010)) & 0x3f))
  t153 = (v8026 ^ v8004)
  t154 = (v8033 * v7993)
  t155 = (v8040 ^ v7877)
  t156 = concat(0x0, ((v8059 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v8065)
  t158 = (v7630 * v8066)
  t159 = (v8073 + v7620)
  t160 = concat(extract<63:8>(v7877), 0x1)
  t161 = (v8702 * v8077)
  t162 = (v8728 + v8716)
  t163 = (v8877 * v8077)
  t164 = (v8914 + v8891)
  t165 = (v9092 * v8077)
  t166 = (v9104 + v9100)
  t167 = (v10232 ^ v10228)
  t168 = (v10234 * v10228)
  t169 = (v10245 >> 0x3c)
  t170 = (v10254 >> 0x20)
  t171 = (v10256 >> (zext<64>(extract<7:0>(v10247)) & 0x3f))
  t172 = (v10263 ^ v10241)
  t173 = (v10279 ^ v10277)
  t174 = (v10283 * v10277)
  t175 = (v10294 >> 0x3c)
  t176 = (v10303 >> 0x20)
  t177 = (v10305 >> (zext<64>(extract<7:0>(v10296)) & 0x3f))
  t178 = (v10270 * v10228)
  t179 = (v10312 ^ v10290)
  t180 = (v10323 * v10277)
  t181 = (v10319 ^ v10330)
  t182 = (v10343 ^ v10341)
  t183 = (v10345 * v10341)
  t184 = (v10356 >> 0x3c)
  t185 = (v10365 >> 0x20)
  t186 = (v10367 >> (zext<64>(extract<7:0>(v10358)) & 0x3f))
  t187 = (v10381 ^ v10334)
  t188 = (v10374 ^ v10352)
  t189 = (v10390 * v10341)
  t190 = (v10397 ^ v10330)
  t191 = (v10408 ^ v10401)
  t192 = (v10410 | v10383)
  t193 = (v10426 ^ v10424)
  t194 = (v10430 * v10424)
  t195 = (v10441 >> 0x3c)
  t196 = (v10450 >> 0x20)
  t197 = (v10452 >> (zext<64>(extract<7:0>(v10443)) & 0x3f))
  t198 = (v10459 ^ v10437)
  t199 = (v10466 * v10424)
  t200 = (v10473 ^ v10330)
  t201 = (v10484 ^ v10477)
  t202 = (v10486 | v10417)
  t203 = concat(0x0, ((v10533 == 1) ? 0x1 : 0x0))
  t204 = (v10564 ^ v10562)
  t205 = (v10566 * v10562)
  t206 = (v10577 >> 0x3c)
  t207 = (v10586 >> 0x20)
  t208 = (v10588 >> (zext<64>(extract<7:0>(v10579)) & 0x3f))
  t209 = (v10595 ^ v10573)
  t210 = (v10619 * v10562)
  t211 = (v10626 ^ v10330)
  t212 = (v10674 + v10666)
  t213 = (v10704 ^ v10702)
  t214 = (v10706 * v10702)
  t215 = (v10717 >> 0x3c)
  t216 = (v10726 >> 0x20)
  t217 = (v10728 >> (zext<64>(extract<7:0>(v10719)) & 0x3f))
  t218 = (v10735 ^ v10713)
  t219 = (v10762 * v10702)
  t220 = (v10769 ^ v7877)
  t221 = (v10824 + v10816)
  t222 = (v11449 - v11447)
  t223 = (v11439 ^ v7516)
  t224 = (v11465 - v11447)
  t225 = (v12149 & v12151)
  t226 = (v12135 & v12151)
  t227 = (v12124 >> 0x27)
  t228 = zext<?>(v12183)
  t229 = zext<?>(v12199)
  t230 = zext<?>(v12223)
  t231 = (v12224 << 0x27)
  t232 = (v12378 ^ v12374)
  t233 = (v12380 * v12374)
  t234 = (v12391 >> 0x3c)
  t235 = (v12400 >> 0x20)
  t236 = (v12402 >> (zext<64>(extract<7:0>(v12393)) & 0x3f))
  t237 = (v12409 ^ v12387)
  t238 = (v12376 ^ v12423)
  t239 = (v12425 * v12423)
  t240 = (v12436 >> 0x3c)
  t241 = (v12445 >> 0x20)
  t242 = (v12447 >> (zext<64>(extract<7:0>(v12438)) & 0x3f))
  t243 = (v12416 * v12374)
  t244 = (v12454 ^ v12432)
  t245 = (v12465 * v12423)
  t246 = (v12472 ^ v12461)
  t247 = (v12483 ^ v12476)
  t248 = (v12492 + v12485)
  t249 = (v12502 ^ v12476)
  t250 = (v12518 + v12504)
  t251 = zext<?>(v12528)
  t252 = (v12537 & v12539)
  t253 = (v12548 >> 0x1a)
  t254 = (v12550 & v12539)
  t255 = zext<?>(v12691)
  t256 = (v12520 >> 0x34)
  t257 = zext<?>(v12706)
  t258 = (v12681 & v12764)
  t259 = (v12782 >> 0x27)
  t260 = (v12494 >> 0x26)
  t261 = zext<?>(v12885)
  t262 = (v12683 & v12764)
  t263 = (v12942 + v12917)
  t264 = (v12932 << 0x27)
  t265 = (v12950 + v12958)
  t266 = (v13053 * v13055)
  t267 = (v13085 * v13083)
  t268 = (v13089 + v13057)
  t269 = (v13101 * v13055)
  t270 = (v13111 + v13103)
  t271 = (v13087 * v13051)
  t272 = (v13130 + v13118)
  t273 = (v13140 * v13083)
  t274 = (v13132 + v13126)
  t275 = (v13142 + v13126)
  t276 = (v13211 - v13209)
  t277 = (v13246 * v13248)
  t278 = (v13271 * v13269)
  t279 = (v13275 + v13250)
  t280 = (v13273 * v13244)
  t281 = (v13318 * v13248)
  t282 = (v13320 + v13310)
  t283 = (v13248 * v13269)
  t284 = (v13324 + v13296)
  t285 = (v13441 + v13296)
  t286 = (v13607 + v13605)
  t287 = (v14060 * v14058)
  t288 = (v14066 >> 0x20)
  t289 = (v14075 >> 0x3c)
  t290 = (v14068 >> (zext<64>(extract<7:0>(v14077)) & 0x3f))
  t291 = (v14084 ^ v14062)
  t292 = (v14093 * v14058)
  t293 = (v14100 ^ v14054)
  t294 = (v14125 * v14104)
  t295 = -(v14127)
  t296 = (v14143 * v14104)
  t297 = (v14149 ^ v14054)
  t298 = (v14151 ^ v14145)
  t299 = (v14165 * v14104)
  t300 = (v14171 - v14167)
  t301 = extract<63:56>(v2048)
  t302 = extract<55:48>(v2048)
  t303 = extract<47:40>(v2048)
  t304 = extract<39:32>(v2048)
  t305 = extract<31:24>(v2048)
  t306 = extract<23:16>(v2048)
  t307 = extract<15:8>(v2048)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2054)
  t316 = extract<55:48>(v2054)
  t317 = extract<47:40>(v2054)
  t318 = extract<39:32>(v2054)
  t319 = extract<31:24>(v2054)
  t320 = extract<23:16>(v2054)
  t321 = extract<15:8>(v2054)
  t322 = extract<63:56>(v2058)
  t323 = extract<55:48>(v2058)
  t324 = extract<47:40>(v2058)
  t325 = extract<39:32>(v2058)
  t326 = extract<31:24>(v2058)
  t327 = extract<23:16>(v2058)
  t328 = extract<15:8>(v2058)
  t329 = extract<63:56>(v2056)
  t330 = extract<55:48>(v2056)
  t331 = extract<47:40>(v2056)
  t332 = extract<39:32>(v2056)
  t333 = extract<31:24>(v2056)
  t334 = extract<23:16>(v2056)
  t335 = extract<15:8>(v2056)
  t336 = extract<63:56>(v2051)
  t337 = extract<55:48>(v2051)
  t338 = extract<47:40>(v2051)
  t339 = extract<39:32>(v2051)
  t340 = extract<31:24>(v2051)
  t341 = extract<23:16>(v2051)
  t342 = extract<15:8>(v2051)
  t343 = extract<63:56>(v2053)
  t344 = extract<55:48>(v2053)
  t345 = extract<47:40>(v2053)
  t346 = extract<39:32>(v2053)
  t347 = extract<31:24>(v2053)
  t348 = extract<23:16>(v2053)
  t349 = extract<15:8>(v2053)
  t350 = extract<63:56>(v2055)
  t351 = extract<55:48>(v2055)
  t352 = extract<47:40>(v2055)
  t353 = extract<39:32>(v2055)
  t354 = extract<31:24>(v2055)
  t355 = extract<23:16>(v2055)
  t356 = extract<15:8>(v2055)
  t357 = extract<63:56>(v2057)
  t358 = extract<55:48>(v2057)
  t359 = extract<47:40>(v2057)
  t360 = extract<39:32>(v2057)
  t361 = extract<31:24>(v2057)
  t362 = extract<23:16>(v2057)
  t363 = extract<15:8>(v2057)
  t364 = extract<63:56>(v2403)
  t365 = extract<55:48>(v2403)
  t366 = extract<47:40>(v2403)
  t367 = extract<39:32>(v2403)
  t368 = extract<31:24>(v2403)
  t369 = extract<23:16>(v2403)
  t370 = extract<15:8>(v2403)
  t371 = extract<63:56>(v2059)
  t372 = extract<55:48>(v2059)
  t373 = extract<47:40>(v2059)
  t374 = extract<39:32>(v2059)
  t375 = extract<31:24>(v2059)
  t376 = extract<23:16>(v2059)
  t377 = extract<15:8>(v2059)
  t378 = extract<63:56>(v2049)
  t379 = extract<55:48>(v2049)
  t380 = extract<47:40>(v2049)
  t381 = extract<39:32>(v2049)
  t382 = extract<31:24>(v2049)
  t383 = extract<23:16>(v2049)
  t384 = extract<15:8>(v2049)
  t385 = ((v3868 == 1) ? 0x1 : 0x0)
  t386 = extract<31:0>(v3870)
  t387 = extract<63:56>(v4044)
  t388 = extract<55:48>(v4044)
  t389 = extract<47:40>(v4044)
  t390 = extract<39:32>(v4044)
  t391 = extract<31:24>(v4044)
  t392 = extract<23:16>(v4044)
  t393 = extract<15:8>(v4044)
  t394 = extract<63:56>(v4057)
  t395 = extract<55:48>(v4057)
  t396 = extract<47:40>(v4057)
  t397 = extract<39:32>(v4057)
  t398 = extract<31:24>(v4057)
  t399 = extract<23:16>(v4057)
  t400 = extract<15:8>(v4057)
  t401 = extract<63:56>(v4070)
  t402 = extract<55:48>(v4070)
  t403 = extract<47:40>(v4070)
  t404 = extract<39:32>(v4070)
  t405 = extract<31:24>(v4070)
  t406 = extract<23:16>(v4070)
  t407 = extract<15:8>(v4070)
  t408 = extract<63:56>(v4085)
  t409 = extract<55:48>(v4085)
  t410 = extract<47:40>(v4085)
  t411 = extract<39:32>(v4085)
  t412 = extract<31:24>(v4085)
  t413 = extract<23:16>(v4085)
  t414 = extract<15:8>(v4085)
  t415 = extract<63:56>(v4098)
  t416 = extract<55:48>(v4098)
  t417 = extract<47:40>(v4098)
  t418 = extract<39:32>(v4098)
  t419 = extract<31:24>(v4098)
  t420 = extract<23:16>(v4098)
  t421 = extract<15:8>(v4098)
  t422 = extract<63:56>(v4111)
  t423 = extract<55:48>(v4111)
  t424 = extract<47:40>(v4111)
  t425 = extract<39:32>(v4111)
  t426 = extract<31:24>(v4111)
  t427 = extract<23:16>(v4111)
  t428 = extract<15:8>(v4111)
  t429 = extract<63:56>(v4152)
  t430 = extract<55:48>(v4152)
  t431 = extract<47:40>(v4152)
  t432 = extract<39:32>(v4152)
  t433 = extract<31:24>(v4152)
  t434 = extract<23:16>(v4152)
  t435 = extract<15:8>(v4152)
  t436 = extract<63:56>(v4165)
  t437 = extract<55:48>(v4165)
  t438 = extract<47:40>(v4165)
  t439 = extract<39:32>(v4165)
  t440 = extract<31:24>(v4165)
  t441 = extract<23:16>(v4165)
  t442 = extract<15:8>(v4165)
  t443 = extract<31:0>(v3890)
  t444 = extract<63:56>(v4862)
  t445 = extract<55:48>(v4862)
  t446 = extract<47:40>(v4862)
  t447 = extract<39:32>(v4862)
  t448 = extract<31:24>(v4862)
  t449 = extract<23:16>(v4862)
  t450 = extract<15:8>(v4862)
  t451 = extract<63:56>((v4165 + v4862))
  t452 = extract<55:48>((v4165 + v4862))
  t453 = extract<47:40>((v4165 + v4862))
  t454 = extract<39:32>((v4165 + v4862))
  t455 = extract<31:24>((v4165 + v4862))
  t456 = extract<23:16>((v4165 + v4862))
  t457 = extract<15:8>((v4165 + v4862))
  t458 = extract<31:0>(v5412)
  t459 = (v5418 & 0x26720)
  t460 = (v5421 + v5421)
  t461 = extract<31:0>((v5412 + v5416))
  t462 = (v5438 & 0x7fffff)
  t463 = -(v5429)
  t464 = extract<31:0>((v5412 + v5452))
  t465 = (v5460 + 0x26720)
  t466 = (v5463 & 0x7fffff)
  t467 = (extract<31:0>(v5491) & 0x24ed6a)
  t468 = (v5443 - 0x26720)
  t469 = (v5472 - v5443)
  t470 = (extract<31:0>(v5482) + extract<31:0>(v5521))
  t471 = extract<31:0>((v5541 + v5549))
  t472 = (v5551 & 0x7fffff)
  t473 = (v5551 - v5498)
  t474 = (v5564 - extract<31:0>(v5538))
  t475 = (0x7fffff & v5573)
  t476 = (extract<31:0>(v5613) & 0xd6ff)
  t477 = (v5556 - 0x5276b5)
  t478 = (v5540 & 0x7fffff)
  t479 = (extract<31:0>(v5659) & extract<31:0>(v5521))
  t480 = (v5661 | extract<31:0>(v5643))
  t481 = (v5582 - v5556)
  t482 = extract<63:56>(v5382)
  t483 = extract<55:48>(v5382)
  t484 = extract<47:40>(v5382)
  t485 = extract<39:32>(v5382)
  t486 = extract<31:24>(v5382)
  t487 = extract<23:16>(v5382)
  t488 = extract<15:8>(v5382)
  t489 = (v5498 | extract<31:0>(v5538))
  t490 = -(v5718)
  t491 = (v5726 & 0x7fffff)
  t492 = (extract<31:0>(v5749) & extract<31:0>(v5538))
  t493 = (v5751 | extract<31:0>(v5716))
  t494 = (v5759 + v5620)
  t495 = (v5669 + extract<31:0>(v5606))
  t496 = (v5776 - v5767)
  t497 = (v5785 + 0x6b7f)
  t498 = extract<63:56>(v5898)
  t499 = extract<55:48>(v5898)
  t500 = extract<47:40>(v5898)
  t501 = extract<39:32>(v5898)
  t502 = extract<31:24>(v5898)
  t503 = extract<23:16>(v5898)
  t504 = extract<15:8>(v5898)
  t505 = extract<63:56>(v5962)
  t506 = extract<55:48>(v5962)
  t507 = extract<47:40>(v5962)
  t508 = extract<39:32>(v5962)
  t509 = extract<31:24>(v5962)
  t510 = extract<23:16>(v5962)
  t511 = extract<15:8>(v5962)
  t512 = extract<63:56>(v6126)
  t513 = extract<55:48>(v6126)
  t514 = extract<47:40>(v6126)
  t515 = extract<39:32>(v6126)
  t516 = extract<31:24>(v6126)
  t517 = extract<23:16>(v6126)
  t518 = extract<15:8>(v6126)
  t519 = extract<63:56>(v6226)
  t520 = extract<55:48>(v6226)
  t521 = extract<47:40>(v6226)
  t522 = extract<39:32>(v6226)
  t523 = extract<31:24>(v6226)
  t524 = extract<23:16>(v6226)
  t525 = extract<15:8>(v6226)
  t526 = extract<63:56>(v5842)
  t527 = extract<55:48>(v5842)
  t528 = extract<47:40>(v5842)
  t529 = extract<39:32>(v5842)
  t530 = extract<31:24>(v5842)
  t531 = extract<23:16>(v5842)
  t532 = extract<15:8>(v5842)
  t533 = (v6305 | 0xdcc6d7a5)
  t534 = extract<63:56>(v6497)
  t535 = extract<55:48>(v6497)
  t536 = extract<47:40>(v6497)
  t537 = extract<39:32>(v6497)
  t538 = extract<31:24>(v6497)
  t539 = extract<23:16>(v6497)
  t540 = extract<15:8>(v6497)
  t541 = extract<63:56>(v6743)
  t542 = extract<55:48>(v6743)
  t543 = extract<47:40>(v6743)
  t544 = extract<39:32>(v6743)
  t545 = extract<31:24>(v6743)
  t546 = extract<23:16>(v6743)
  t547 = extract<15:8>(v6743)
  t548 = extract<63:56>(v7412)
  t549 = extract<55:48>(v7412)
  t550 = extract<47:40>(v7412)
  t551 = extract<39:32>(v7412)
  t552 = extract<31:24>(v7412)
  t553 = extract<23:16>(v7412)
  t554 = extract<15:8>(v7412)
  t555 = extract<63:56>(v7425)
  t556 = extract<55:48>(v7425)
  t557 = extract<47:40>(v7425)
  t558 = extract<39:32>(v7425)
  t559 = extract<31:24>(v7425)
  t560 = extract<23:16>(v7425)
  t561 = extract<15:8>(v7425)
  t562 = extract<63:56>(v7451)
  t563 = extract<55:48>(v7451)
  t564 = extract<47:40>(v7451)
  t565 = extract<39:32>(v7451)
  t566 = extract<31:24>(v7451)
  t567 = extract<23:16>(v7451)
  t568 = extract<15:8>(v7451)
  t569 = extract<63:56>(v7464)
  t570 = extract<55:48>(v7464)
  t571 = extract<47:40>(v7464)
  t572 = extract<39:32>(v7464)
  t573 = extract<31:24>(v7464)
  t574 = extract<23:16>(v7464)
  t575 = extract<15:8>(v7464)
  t576 = extract<63:56>(v7490)
  t577 = extract<55:48>(v7490)
  t578 = extract<47:40>(v7490)
  t579 = extract<39:32>(v7490)
  t580 = extract<31:24>(v7490)
  t581 = extract<23:16>(v7490)
  t582 = extract<15:8>(v7490)
  t583 = extract<63:56>(v7503)
  t584 = extract<55:48>(v7503)
  t585 = extract<47:40>(v7503)
  t586 = extract<39:32>(v7503)
  t587 = extract<31:24>(v7503)
  t588 = extract<23:16>(v7503)
  t589 = extract<15:8>(v7503)
  t590 = extract<63:56>(v7516)
  t591 = extract<55:48>(v7516)
  t592 = extract<47:40>(v7516)
  t593 = extract<39:32>(v7516)
  t594 = extract<31:24>(v7516)
  t595 = extract<23:16>(v7516)
  t596 = extract<15:8>(v7516)
  t597 = extract<63:56>(v7529)
  t598 = extract<55:48>(v7529)
  t599 = extract<47:40>(v7529)
  t600 = extract<39:32>(v7529)
  t601 = extract<31:24>(v7529)
  t602 = extract<23:16>(v7529)
  t603 = extract<15:8>(v7529)
  t604 = extract<63:56>(v7542)
  t605 = extract<55:48>(v7542)
  t606 = extract<47:40>(v7542)
  t607 = extract<39:32>(v7542)
  t608 = extract<31:24>(v7542)
  t609 = extract<23:16>(v7542)
  t610 = extract<15:8>(v7542)
  t611 = extract<63:56>(v7557)
  t612 = extract<55:48>(v7557)
  t613 = extract<47:40>(v7557)
  t614 = extract<39:32>(v7557)
  t615 = extract<31:24>(v7557)
  t616 = extract<23:16>(v7557)
  t617 = extract<15:8>(v7557)
  t618 = extract<63:56>(v7555)
  t619 = extract<55:48>(v7555)
  t620 = extract<47:40>(v7555)
  t621 = extract<39:32>(v7555)
  t622 = extract<31:24>(v7555)
  t623 = extract<23:16>(v7555)
  t624 = extract<15:8>(v7555)
  t625 = (v7705 - v7653)
  t626 = (extract<31:0>(v7689) + zext<?>(v7714))
  t627 = ((v7720 + 0xffffffff) + 0x1)
  t628 = extract<63:56>(v7761)
  t629 = extract<55:48>(v7761)
  t630 = extract<47:40>(v7761)
  t631 = extract<39:32>(v7761)
  t632 = extract<31:24>(v7761)
  t633 = extract<23:16>(v7761)
  t634 = extract<15:8>(v7761)
  t635 = extract<63:56>(v7877)
  t636 = extract<55:48>(v7877)
  t637 = extract<47:40>(v7877)
  t638 = extract<39:32>(v7877)
  t639 = extract<31:24>(v7877)
  t640 = extract<23:16>(v7877)
  t641 = extract<15:8>(v7877)
  t642 = (v8044 - v8051)
  t643 = (extract<31:0>(v8063) & extract<31:0>(v7991))
  t644 = extract<63:56>(v8077)
  t645 = extract<55:48>(v8077)
  t646 = extract<47:40>(v8077)
  t647 = extract<39:32>(v8077)
  t648 = extract<31:24>(v8065)
  t649 = extract<23:16>(v8065)
  t650 = extract<15:8>(v8065)
  t651 = extract<63:56>(v10630)
  t652 = extract<55:48>(v10630)
  t653 = extract<47:40>(v10630)
  t654 = extract<39:32>(v10630)
  t655 = extract<31:24>(v10630)
  t656 = extract<23:16>(v10630)
  t657 = extract<15:8>(v10630)
  t658 = extract<63:56>(v11583)
  t659 = extract<55:48>(v11583)
  t660 = extract<47:40>(v11583)
  t661 = extract<39:32>(v11583)
  t662 = extract<31:24>(v11583)
  t663 = extract<23:16>(v11583)
  t664 = extract<15:8>(v11583)
  t665 = extract<63:56>(v11950)
  t666 = extract<55:48>(v11950)
  t667 = extract<47:40>(v11950)
  t668 = extract<39:32>(v11950)
  t669 = extract<31:24>(v11950)
  t670 = extract<23:16>(v11950)
  t671 = extract<15:8>(v11950)
  t672 = extract<63:56>(v11732)
  t673 = extract<55:48>(v11732)
  t674 = extract<47:40>(v11732)
  t675 = extract<39:32>(v11732)
  t676 = extract<31:24>(v11732)
  t677 = extract<23:16>(v11732)
  t678 = extract<15:8>(v11732)
  t679 = extract<31:0>(v12167)
  t680 = (v12160 - v12153)
  t681 = (extract<31:0>(v12167) + zext<?>(v12193))
  t682 = (v12199 - (v12183 + zext<?>(v12217)))
  t683 = (0xffffffff + zext<?>(v12522))
  t684 = (v12528 << 0xc)
  t685 = (extract<31:0>(v12699) | v12691)
  t686 = (extract<31:0>(v12784) + zext<?>(v12879))
  t687 = extract<63:56>(v13036)
  t688 = extract<55:48>(v13036)
  t689 = extract<47:40>(v13036)
  t690 = extract<39:32>(v13036)
  t691 = extract<31:24>(v13036)
  t692 = extract<23:16>(v13036)
  t693 = extract<15:8>(v13036)
  t694 = extract<63:56>(v13190)
  t695 = extract<55:48>(v13190)
  t696 = extract<47:40>(v13190)
  t697 = extract<39:32>(v13190)
  t698 = extract<31:24>(v13190)
  t699 = extract<23:16>(v13190)
  t700 = extract<15:8>(v13190)
  t701 = extract<63:56>(v13225)
  t702 = extract<55:48>(v13225)
  t703 = extract<47:40>(v13225)
  t704 = extract<39:32>(v13225)
  t705 = extract<31:24>(v13225)
  t706 = extract<23:16>(v13225)
  t707 = extract<15:8>(v13225)
  t708 = extract<63:56>(v13485)
  t709 = extract<55:48>(v13485)
  t710 = extract<47:40>(v13485)
  t711 = extract<39:32>(v13485)
  t712 = extract<31:24>(v13485)
  t713 = extract<23:16>(v13485)
  t714 = extract<15:8>(v13485)
  t715 = extract<63:56>(v13932)
  t716 = extract<55:48>(v13932)
  t717 = extract<47:40>(v13932)
  t718 = extract<39:32>(v13932)
  t719 = extract<31:24>(v13932)
  t720 = extract<23:16>(v13932)
  t721 = extract<15:8>(v13932)
  t722 = extract<63:56>(v13940)
  t723 = extract<55:48>(v13940)
  t724 = extract<47:40>(v13940)
  t725 = extract<39:32>(v13940)
  t726 = extract<31:24>(v13940)
  t727 = extract<23:16>(v13940)
  t728 = extract<15:8>(v13940)
  t729 = extract<63:56>(v13972)
  t730 = extract<55:48>(v13972)
  t731 = extract<47:40>(v13972)
  t732 = extract<39:32>(v13972)
  t733 = extract<31:24>(v13972)
  t734 = extract<23:16>(v13972)
  t735 = extract<15:8>(v13972)
  t736 = extract<63:56>(v13970)
  t737 = extract<55:48>(v13970)
  t738 = extract<47:40>(v13970)
  t739 = extract<39:32>(v13970)
  t740 = extract<31:24>(v13970)
  t741 = extract<23:16>(v13970)
  t742 = extract<15:8>(v13970)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411b554f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14159dfd5: mov rbp, rsp
    rbp = v2770;

    // 0x14159dfe4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14159dff0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14159e04c: add rdx, rax
    rdx = v2862;

    // 0x14159e073: mov rdx, r10
    rdx = v2792;

    // 0x14159e07d: mov rcx, rdx
    rcx = v2954;

    // 0x14159e084: mov rsi, rdx
    rsi = v2954;

    // 0x14159e095: mov r8, rsi
    r8 = v2990;

    // 0x14159e0a2: mov rdx, r10
    rdx = v2792;

    // 0x14159e0ac: mov rcx, rdx
    rcx = v3007;

    // 0x14159e0b3: mov rsi, rdx
    rsi = v3007;

    // 0x14159e0c7: mov rdi, r8
    rdi = v2994;

    // 0x14159e0e1: mov rsi, r10
    rsi = v2792;

    // 0x14159e0eb: mov rcx, rsi
    rcx = v3076;

    // 0x14159e0f2: mov r8, rsi
    r8 = v3076;

    // 0x14159e129: mov rsi, r10
    rsi = v2792;

    // 0x14159e133: mov rcx, rsi
    rcx = v3170;

    // 0x14159e13a: mov r8, rsi
    r8 = v3170;

    // 0x14159e160: mov r8, rdx
    r8 = v3234;

    // 0x14159e16d: mov rsi, r10
    rsi = v2792;

    // 0x14159e177: mov rcx, rsi
    rcx = v3249;

    // 0x14159e17e: mov rdi, rsi
    rdi = v3249;

    // 0x14159e1a0: mov rdx, r10
    rdx = v2792;

    // 0x14159e1aa: mov rcx, rdx
    rcx = v3318;

    // 0x14159e1b1: mov rsi, rdx
    rsi = v3318;

    // 0x14159e1eb: mov rdx, r10
    rdx = v2792;

    // 0x14159e1fc: mov rcx, rdx
    rcx = v3420;

    // 0x14159e203: mov rsi, rdx
    rsi = v3420;

    // 0x14159e23a: mov rdx, r10
    rdx = v2792;

    // 0x14159e244: mov rcx, rdx
    rcx = v3513;

    // 0x14159e24b: mov rsi, rdx
    rsi = v3513;

    // 0x14159e274: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14159e286: mov r11, r15
    r11 = v3584;

    // 0x14159e289: xor r11, rax
    r11 = t1;

    // 0x14159e28c: imul r11, rax
    r11 = t2;

    // 0x14159e290: mov rcx, r11
    rcx = v3597;

    // 0x14159e293: shr rcx, 0x3c
    rcx = t3;

    // 0x14159e297: mov rbx, r11
    rbx = v3597;

    // 0x14159e29a: shr rbx, 0x20
    rbx = t4;

    // 0x14159e29e: shr rbx, cl
    rbx = t5;

    // 0x14159e2a1: xor rbx, r11
    rbx = t6;

    // 0x14159e2a4: imul rbx, rax
    rbx = t7;

    // 0x14159e2b2: mov r11, r15
    r11 = v3584;

    // 0x14159e2b5: xor r11, rax
    r11 = t8;

    // 0x14159e2b8: imul r11, rax
    r11 = t9;

    // 0x14159e2bc: mov rcx, r11
    rcx = v3648;

    // 0x14159e2bf: shr rcx, 0x3c
    rcx = t10;

    // 0x14159e2c3: mov r14, r11
    r14 = v3648;

    // 0x14159e2c6: shr r14, 0x20
    r14 = t11;

    // 0x14159e2ca: shr r14, cl
    r14 = t12;

    // 0x14159e2cd: xor r14, r11
    r14 = t13;

    // 0x14159e2d0: imul r14, rax
    r14 = t14;

    // 0x14159e2d4: xor r14, rbx
    r14 = t15;

    // 0x14159e2e1: xor rax, r14
    rax = t16;

    // 0x14159e2ee: mov r13, r15
    r13 = v3584;

    // 0x14159e2f1: xor r13, r14
    r13 = t17;

    // 0x14159e2f4: imul r13, r14
    r13 = t18;

    // 0x14159e2f8: mov rcx, r13
    rcx = v3715;

    // 0x14159e2fb: shr rcx, 0x3c
    rcx = t19;

    // 0x14159e2ff: mov r11, r13
    r11 = v3715;

    // 0x14159e302: shr r11, 0x20
    r11 = t20;

    // 0x14159e306: shr r11, cl
    r11 = t21;

    // 0x14159e309: xor r11, r13
    r11 = t22;

    // 0x14159e30c: imul r11, r14
    r11 = t23;

    // 0x14159e310: xor r11, rbx
    r11 = t24;

    // 0x14159e31d: mov rsi, r15
    rsi = v3584;

    // 0x14159e320: xor rsi, r14
    rsi = t25;

    // 0x14159e323: imul rsi, r14
    rsi = t26;

    // 0x14159e327: mov rcx, rsi
    rcx = v3773;

    // 0x14159e32a: shr rcx, 0x3c
    rcx = t27;

    // 0x14159e32e: mov r13, rsi
    r13 = v3773;

    // 0x14159e331: shr r13, 0x20
    r13 = t28;

    // 0x14159e335: shr r13, cl
    r13 = t29;

    // 0x14159e342: xor rcx, r11
    rcx = t30;

    // 0x14159e345: or rcx, rax
    rcx = t31;

    // 0x14159e348: xor r13, rsi
    r13 = t32;

    // 0x14159e34b: imul r13, r14
    r13 = t33;

    // 0x14159e34f: xor r13, rbx
    r13 = t34;

    // 0x14159e35c: xor rax, r13
    rax = t35;

    // 0x14159e35f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2930;

    // 0x14159e36b: or rax, rcx
    rax = t36;

    // 0x14159e36e: sete r11b
    r11 = t37;

    // 0x14159e376: mov al, byte ptr [rbp - 2]
    rax = t38;

    // 0x14159e379: or al, byte ptr [rbp - 3]
    rax = t38;

    // 0x14159e37c: mov cl, byte ptr [rbp - 4]
    rcx = t39;

    // 0x14159e37f: mov r13b, byte ptr [rbp - 1]
    r13 = t40;

    // 0x14159e383: or cl, r13b
    rcx = t39;

    // 0x14159e386: or cl, al
    rcx = t39;

    // 0x14159e388: mov eax, r11d
    rax = t41;

    // 0x14159e39f: or rax, rsi
    rax = v3927;

    // 0x14159e3af: and cl, dl
    rcx = t39;

    // 0x14159e3b4: or rcx, rax
    rcx = v3978;

    // 0x14159e3c8: imul rax, rcx
    rax = v3998;

    // 0x14159e3f2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14159e3fd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14159e409: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14159e415: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14159e421: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x14159e429: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14159e435: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14159e444: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14159e453: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14159e479: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14159e488: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14159e49e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2894;

    // 0x14159e4ba: mov rsi, rdx
    rsi = v4210;

    // 0x14159e4d0: mov esi, r13d
    rsi = t42;

    // 0x14159e4d3: or sil, dil
    rsi = t43;

    // 0x14159e4da: imul rsi, r11
    rsi = v4232;

    // 0x14159e4e1: mov r13, r14
    r13 = v4083;

    // 0x14159e506: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14159e50a: mov r8, rax
    r8 = v4298;

    // 0x14159e5be: mov r11, r13
    r11 = v4264;

    // 0x14159e5db: mov r14, qword ptr [rbp - 0x10]
    r14 = v2849;

    // 0x14159e5e3: sub rcx, rdx
    rcx = t44;

    // 0x14159e5e6: sub rcx, rsi
    rcx = v4537;

    // 0x14159e5e9: add rsi, rdx
    rsi = v4210;

    // 0x14159e605: mov r10, r9
    r10 = v2807;

    // 0x14159e647: add rdx, rsi
    rdx = v4210;

    // 0x14159e64a: sub rcx, rsi
    rcx = v4641;

    // 0x14159e66a: mov rsi, r11
    rsi = v4565;

    // 0x14159e68e: add rsi, r11
    rsi = v4718;

    // 0x14159e6a3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x14159e6aa: mov rsi, r8
    rsi = v4755;

    // 0x14159e6b4: mov rcx, rsi
    rcx = v4766;

    // 0x14159e6bb: mov r9, rsi
    r9 = v4766;

    // 0x14159e6d0: mov rdx, r9
    rdx = v4806;

    // 0x14159e6d7: mov r13, qword ptr [rbp - 0x30]
    r13 = v3480;

    // 0x14159e6df: mov rax, qword ptr [rbp - 0x68]
    rax = v3278;

    // 0x14159e6e3: mov rdi, rax
    rdi = v4835;

    // 0x14159e6e6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4085;

    // 0x14159e700: sub rsi, rcx
    rsi = t45;

    // 0x14159e72c: sub rax, r9
    rax = v4921;

    // 0x14159e733: mov r11, rsi
    r11 = v4914;

    // 0x14159e74a: mov rdx, rsi
    rdx = v4964;

    // 0x14159e757: mov rdi, r8
    rdi = v4755;

    // 0x14159e761: mov rcx, rdi
    rcx = v4984;

    // 0x14159e768: mov r13, r12
    r13 = v2673;

    // 0x14159e76b: mov r12, rdi
    r12 = v4984;

    // 0x14159e772: shr r12, cl
    r12 = v5001;

    // 0x14159e780: add rax, r9
    rax = v4908;

    // 0x14159e783: mov rcx, r12
    rcx = v5026;

    // 0x14159e786: sub rcx, rax
    rcx = v5041;

    // 0x14159e7a4: sub r8, rax
    r8 = v5065;

    // 0x14159e7a7: sub r8, rdi
    r8 = v5067;

    // 0x14159e7b4: xor r15, rsi
    r15 = t46;

    // 0x14159e7b7: imul r15, rsi
    r15 = t47;

    // 0x14159e7bb: mov rcx, r15
    rcx = v5092;

    // 0x14159e7be: shr rcx, 0x3c
    rcx = t48;

    // 0x14159e7c2: mov r9, r15
    r9 = v5092;

    // 0x14159e7c5: shr r9, 0x20
    r9 = t49;

    // 0x14159e7c9: shr r9, cl
    r9 = t50;

    // 0x14159e7cc: xor r9, r15
    r9 = t51;

    // 0x14159e7cf: imul r9, rsi
    r9 = t52;

    // 0x14159e7d3: xor r9, rbx
    r9 = t53;

    // 0x14159e7de: sub r9, rax
    r9 = v5132;

    // 0x14159e7e1: sub r9, rdi
    r9 = v5143;

    // 0x14159e7e4: sub r9, r8
    r9 = v5151;

    // 0x14159e7f1: add rcx, r9
    rcx = t54;

    // 0x14159e7f4: add rax, qword ptr [rbp - 0x90]
    rax = v4031;

    // 0x14159e7fb: add rax, rdi
    rax = v5177;

    // 0x14159e7fe: add rax, r8
    rax = v5185;

    // 0x14159e816: add rsi, rcx
    rsi = v5203;

    // 0x14159e82d: mov rax, qword ptr [rbp - 0x18]
    rax = v4276;

    // 0x14159e834: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4044;

    // 0x14159e83b: sub r9, rax
    r9 = v5271;

    // 0x14159e84b: mov rdi, rdx
    rdi = v4971;

    // 0x14159e852: mov rcx, rdx
    rcx = v4971;

    // 0x14159e855: or rcx, r8
    rcx = v5283;

    // 0x14159e858: imul rcx, r9
    rcx = v5273;

    // 0x14159e86d: sub rdx, rax
    rdx = v5336;

    // 0x14159e870: add rax, rcx
    rax = v5323;

    // 0x14159e873: sub rdx, rcx
    rdx = t55;

    // 0x14159e880: add r10, rdx
    r10 = t56;

    // 0x14159e888: add r10, rax
    r10 = v5352;

    // 0x14159e88b: or rdi, r11
    rdi = v4935;

    // 0x14159e8a0: imul r9, qword ptr [rbp - 0x88]
    r9 = t57;

    // 0x14159e8ad: mov ecx, r9d
    rcx = t58;

    // 0x14159e8b0: and ecx, eax
    rcx = t59;

    // 0x14159e8b2: add ecx, ecx
    rcx = t60;

    // 0x14159e8b4: lea edx, [r9 + rax]
    rdx = t61;

    // 0x14159e8be: and edx, r8d
    rdx = t62;

    // 0x14159e8c1: neg ecx
    rcx = t63;

    // 0x14159e8c3: lea r15d, [r9 + rcx]
    r15 = t64;

    // 0x14159e8c7: add r15d, 0x26720
    r15 = t65;

    // 0x14159e8ce: and r15d, r8d
    r15 = t66;

    // 0x14159e8d1: mov rdi, r9
    rdi = v5412;

    // 0x14159e8d4: shr rdi, 0x17
    rdi = t67;

    // 0x14159e8d8: mov rsi, r9
    rsi = v5412;

    // 0x14159e8db: shr rsi, 0x16
    rsi = t68;

    // 0x14159e8df: and esi, 0x24ed6a
    rsi = t69;

    // 0x14159e8e9: setb bl
    rbx = t70;

    // 0x14159e8f2: seta r14b
    r14 = t71;

    // 0x14159e8f6: add edi, ebx
    rdi = t72;

    // 0x14159e8fd: lea r11d, [rdi + rax]
    r11 = t73;

    // 0x14159e901: mov edx, r11d
    rdx = t73;

    // 0x14159e904: and edx, r8d
    rdx = t74;

    // 0x14159e907: sub r11d, esi
    r11 = t75;

    // 0x14159e90a: sub r11d, r14d
    r11 = t76;

    // 0x14159e90d: and r8d, r11d
    r8 = t77;

    // 0x14159e910: shl r11, 0x17
    r11 = t78;

    // 0x14159e914: or r15, r11
    r15 = t79;

    // 0x14159e917: mov r11, r9
    r11 = v5412;

    // 0x14159e91a: shr r11, 0x2e
    r11 = t80;

    // 0x14159e91e: shr r9, 0x2d
    r9 = t81;

    // 0x14159e922: and r9d, 0xd6ff
    r9 = t82;

    // 0x14159e92d: setb cl
    rcx = t83;

    // 0x14159e938: sete al
    rax = t84;

    // 0x14159e93b: and eax, ebx
    rax = t85;

    // 0x14159e93d: or eax, ecx
    rax = t86;

    // 0x14159e944: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5215;

    // 0x14159e950: seta cl
    rcx = t87;

    // 0x14159e953: or esi, r14d
    rsi = t88;

    // 0x14159e956: neg esi
    rsi = t89;

    // 0x14159e960: sete dl
    rdx = t90;

    // 0x14159e963: and edx, r14d
    rdx = t91;

    // 0x14159e966: or edx, ecx
    rdx = t92;

    // 0x14159e968: add edx, r9d
    rdx = t93;

    // 0x14159e96b: add eax, r11d
    rax = t94;

    // 0x14159e96e: sub eax, edx
    rax = t95;

    // 0x14159e970: add eax, 0x6b7f
    rax = t96;

    // 0x14159e975: shl rax, 0x2e
    rax = t97;

    // 0x14159e983: and r15, rsi
    r15 = t98;

    // 0x14159e986: or r15, rax
    r15 = t99;

    // 0x14159e989: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4111;

    // 0x14159e990: sub r8, r15
    r8 = t100;

    // 0x14159e993: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3980;

    // 0x14159e99a: imul r8, r9
    r8 = v5828;

    // 0x14159e99e: add r8, r15
    r8 = t101;

    // 0x14159e9a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v4057;

    // 0x14159e9a8: sub r15, rax
    r15 = t102;

    // 0x14159e9ab: mov r14, qword ptr [rbp - 0x20]
    r14 = v5390;

    // 0x14159e9b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4339;

    // 0x14159e9ba: sub rcx, rax
    rcx = t103;

    // 0x14159e9bd: add rax, r15
    rax = v5850;

    // 0x14159e9c0: sub rcx, r15
    rcx = v5868;

    // 0x14159e9c3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3940;

    // 0x14159e9cb: add rcx, rax
    rcx = v5876;

    // 0x14159e9dc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4580;

    // 0x14159e9e6: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4070;

    // 0x14159e9ed: sub rdx, rax
    rdx = t104;

    // 0x14159e9fa: add rcx, rdx
    rcx = t105;

    // 0x14159ea0a: imul rcx, r9
    rcx = v5940;

    // 0x14159ea0e: add rdx, rcx
    rdx = t106;

    // 0x14159ea24: imul rax, r9
    rax = v5983;

    // 0x14159ea45: add rax, qword ptr [rbp - 0x60]
    rax = v4085;

    // 0x14159ea49: mov r9, qword ptr [rbp - 0x18]
    r9 = v4276;

    // 0x14159ea4d: mov rcx, r9
    rcx = v6024;

    // 0x14159ea60: mov rdx, r9
    rdx = v6024;

    // 0x14159ea6a: add rdx, rcx
    rdx = v6077;

    // 0x14159ea6d: add rdx, qword ptr [rbp - 0x40]
    rdx = v4862;

    // 0x14159ea75: add rax, rdx
    rax = v6016;

    // 0x14159ea78: mov rcx, qword ptr [rbp - 0x80]
    rcx = t107;

    // 0x14159ea7c: sub rcx, rdx
    rcx = v6112;

    // 0x14159ea83: add rcx, rax
    rcx = v6104;

    // 0x14159ea8d: mov rax, qword ptr [rbp - 0x108]
    rax = v4014;

    // 0x14159ea9b: mov r10, qword ptr [rbp - 0x68]
    r10 = v3278;

    // 0x14159ea9f: mov rax, r10
    rax = v6158;

    // 0x14159eaa2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4098;

    // 0x14159eabb: add rcx, rsi
    rcx = v6162;

    // 0x14159eac8: imul rsi, rdx
    rsi = t108;

    // 0x14159eada: add rsi, rdx
    rsi = v6184;

    // 0x14159eae1: add rcx, rsi
    rcx = v6174;

    // 0x14159eae4: sub rdx, rsi
    rdx = v6190;

    // 0x14159eaeb: add rdx, rcx
    rdx = v6206;

    // 0x14159eb09: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4139;

    // 0x14159eb1d: mov r9, qword ptr [rbp - 0x118]
    r9 = v4126;

    // 0x14159eb37: mov esi, dword ptr [rbp - 0x54]
    rsi = t109;

    // 0x14159eb3a: or esi, r11d
    rsi = t110;

    // 0x14159eb57: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5283;

    // 0x14159eb60: imul r9, rbx
    r9 = v6297;

    // 0x14159eb64: imul rdx, rbx
    rdx = v6289;

    // 0x14159eb96: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4152;

    // 0x14159eb9d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4565;

    // 0x14159eba4: sub rdx, rcx
    rdx = t111;

    // 0x14159ebb8: sub rax, rcx
    rax = t112;

    // 0x14159ebbb: add rcx, rdx
    rcx = v6434;

    // 0x14159ebbe: sub rax, rdx
    rax = v6459;

    // 0x14159ebcb: add rdx, rax
    rdx = t113;

    // 0x14159ebd2: add rdx, rcx
    rdx = v6467;

    // 0x14159ebee: sub r12, rax
    r12 = v5026;

    // 0x14159ebfe: add rax, qword ptr [rbp - 0x90]
    rax = v4031;

    // 0x14159ec12: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4971;

    // 0x14159ec1a: add rdx, rcx
    rdx = v6558;

    // 0x14159ec4a: add rdx, rcx
    rdx = v6603;

    // 0x14159ec55: sub rcx, rdx
    rcx = v6599;

    // 0x14159ec5c: sub rcx, rsi
    rcx = v6617;

    // 0x14159ec5f: mov r8, rsi
    r8 = v6625;

    // 0x14159ec6c: add rsi, rcx
    rsi = v6639;

    // 0x14159ec77: sub rcx, rsi
    rcx = v6629;

    // 0x14159ec84: add rdi, rcx
    rdi = v6661;

    // 0x14159ec8f: add rax, qword ptr [rbp - 0x100]
    rax = v4264;

    // 0x14159ec96: add rax, rdx
    rax = v6675;

    // 0x14159ec99: add rax, r8
    rax = v6683;

    // 0x14159ec9c: add rax, rsi
    rax = v6691;

    // 0x14159ec9f: add rax, rdi
    rax = v6699;

    // 0x14159ecb3: mov r12, r13
    r12 = v4997;

    // 0x14159ecbd: pop rbp
    rbp = v2057;

    // 0x1410efdeb: mov rbp, rsp
    rbp = v6748;

    // 0x1410efdf5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v5991;

    // 0x1410efe04: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6145;

    // 0x1410efe0c: mov r9, qword ptr [r12 + 0x198]
    r9 = v6572;

    // 0x1410efe79: mov rsi, rdi
    rsi = v6783;

    // 0x1410efe80: mov r9, rdi
    r9 = v6783;

    // 0x1410efe94: mov rcx, rsi
    rcx = v6935;

    // 0x1410efe9e: mov rbx, rdi
    rbx = v6942;

    // 0x1410efeac: mov rsi, r11
    rsi = v6968;

    // 0x1410efeba: mov r13, r9
    r13 = v6921;

    // 0x1410efec4: add rsi, r10
    rsi = v6981;

    // 0x1410efec7: mov r9, rsi
    r9 = v6998;

    // 0x1410efeca: add rsi, rbx
    rsi = v6961;

    // 0x1410efed7: mov r14, rsi
    r14 = v7008;

    // 0x1410efedd: mov rax, rsi
    rax = v7008;

    // 0x1410efee0: add rsi, rbx
    rsi = v7016;

    // 0x1410efee3: add r14, r14
    r14 = v7020;

    // 0x1410efee6: mov r15, rsi
    r15 = v7029;

    // 0x1410efee9: sub rsi, r14
    rsi = v7029;

    // 0x1410eff09: mov rbx, r15
    rbx = v7073;

    // 0x1410eff24: mov r13, r12
    r13 = v6733;

    // 0x1410eff2e: add r12, r15
    r12 = v7113;

    // 0x1410eff35: add rdi, r12
    rdi = v7123;

    // 0x1410eff3c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6783;

    // 0x1410eff52: add r15, r11
    r15 = v7146;

    // 0x1410eff55: add r15, rdi
    r15 = v7138;

    // 0x1410eff5c: mov rdi, rax
    rdi = v7064;

    // 0x1410eff9e: sub rdx, r8
    rdx = v6858;

    // 0x1410effb1: add r8, qword ptr [rbp - 0x18]
    r8 = v6837;

    // 0x1410effb5: mov r9, qword ptr [rbp - 8]
    r9 = v6891;

    // 0x1410effbd: add r8, rdx
    r8 = v7366;

    // 0x1410effc7: mov rcx, qword ptr [r13]
    rcx = v5692;

    // 0x1410effd2: mov rax, qword ptr [r13 + 8]
    rax = v5382;

    // 0x1410effda: mov rax, qword ptr [r13 + 0x30]
    rax = v5898;

    // 0x1410effea: mov rcx, qword ptr [r13 + 0x50]
    rcx = v5962;

    // 0x1410efff5: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1410f0003: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1410f0011: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v6126;

    // 0x1410f001f: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x1410f002d: mov rcx, qword ptr [r13 + 0x100]
    rcx = v6226;

    // 0x1410f003b: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1410f0049: mov rax, qword ptr [r13 + 0x150]
    rax = v5842;

    // 0x1410f0054: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x1410f005b: mov rcx, qword ptr [r13 + 0x170]
    rcx = v6497;

    // 0x1410f0081: mov r15, qword ptr [rbp - 0x60]
    r15 = v6785;

    // 0x1410f00aa: mov rdx, rsi
    rdx = v7614;

    // 0x1410f00b7: mov rax, rcx
    rax = v7595;

    // 0x1410f00c4: mov rcx, r10
    rcx = v7555;

    // 0x1410f00d1: and rcx, r11
    rcx = t114;

    // 0x1410f00d4: mov rsi, r14
    rsi = v7572;

    // 0x1410f00dd: mov rdi, r10
    rdi = v7555;

    // 0x1410f00e0: sub rdi, r14
    rdi = v7677;

    // 0x1410f00e3: mov r8, r10
    r8 = v7555;

    // 0x1410f00e6: shr r8, 0x27
    r8 = t115;

    // 0x1410f00ea: mov r10, r14
    r10 = v7572;

    // 0x1410f00f1: and rdi, r11
    rdi = t116;

    // 0x1410f00f7: adc r8d, 0
    r8 = t117;

    // 0x1410f00ff: adc r8d, -1
    r8 = t118;

    // 0x1410f0103: sub r8d, r10d
    r8 = t118;

    // 0x1410f0106: shl r8, 0x27
    r8 = t119;

    // 0x1410f010a: or r8, rdi
    r8 = t120;

    // 0x1410f0117: mov r10, r8
    r10 = v7761;

    // 0x1410f011a: xor r10, rdi
    r10 = t121;

    // 0x1410f011d: imul r10, rdi
    r10 = t122;

    // 0x1410f0121: mov rcx, r10
    rcx = v7779;

    // 0x1410f0124: shr rcx, 0x3c
    rcx = t123;

    // 0x1410f0128: mov rsi, r10
    rsi = v7779;

    // 0x1410f012b: shr rsi, 0x20
    rsi = t124;

    // 0x1410f012f: shr rsi, cl
    rsi = t125;

    // 0x1410f0132: xor rsi, r10
    rsi = t126;

    // 0x1410f0135: imul rsi, rdi
    rsi = t127;

    // 0x1410f0143: mov r10, r8
    r10 = v7761;

    // 0x1410f0146: xor r10, rdi
    r10 = t128;

    // 0x1410f0149: imul r10, rdi
    r10 = t129;

    // 0x1410f014d: mov rcx, r10
    rcx = v7830;

    // 0x1410f0150: shr rcx, 0x3c
    rcx = t130;

    // 0x1410f0154: mov r11, r10
    r11 = v7830;

    // 0x1410f0157: shr r11, 0x20
    r11 = t131;

    // 0x1410f015b: shr r11, cl
    r11 = t132;

    // 0x1410f015e: xor r11, r10
    r11 = t133;

    // 0x1410f0161: imul r11, rdi
    r11 = t134;

    // 0x1410f0165: xor rsi, r11
    rsi = t135;

    // 0x1410f0168: mov rbx, r11
    rbx = v7866;

    // 0x1410f0175: xor rdi, rsi
    rdi = t136;

    // 0x1410f0182: mov r10, r8
    r10 = v7761;

    // 0x1410f018c: xor r10, rsi
    r10 = t137;

    // 0x1410f018f: imul r10, rsi
    r10 = t138;

    // 0x1410f0193: mov rcx, r10
    rcx = v7910;

    // 0x1410f0196: shr rcx, 0x3c
    rcx = t139;

    // 0x1410f019a: mov r11, r10
    r11 = v7910;

    // 0x1410f019d: shr r11, 0x20
    r11 = t140;

    // 0x1410f01a1: shr r11, cl
    r11 = t141;

    // 0x1410f01a4: xor r11, r10
    r11 = t142;

    // 0x1410f01a7: imul r11, rsi
    r11 = t143;

    // 0x1410f01ab: xor r11, rbx
    r11 = t144;

    // 0x1410f01bc: xor rcx, r11
    rcx = t145;

    // 0x1410f01c1: or rcx, rdi
    rcx = t146;

    // 0x1410f01c4: sete sil
    rsi = t147;

    // 0x1410f01d2: mov r10, r8
    r10 = v7761;

    // 0x1410f01d5: xor r10, rdi
    r10 = t148;

    // 0x1410f01d8: imul r10, rdi
    r10 = t149;

    // 0x1410f01dc: mov rcx, r10
    rcx = v8004;

    // 0x1410f01df: shr rcx, 0x3c
    rcx = t150;

    // 0x1410f01e3: mov r11, r10
    r11 = v8004;

    // 0x1410f01e6: shr r11, 0x20
    r11 = t151;

    // 0x1410f01ea: shr r11, cl
    r11 = t152;

    // 0x1410f01ed: xor r11, r10
    r11 = t153;

    // 0x1410f01f0: imul r11, rdi
    r11 = t154;

    // 0x1410f01f4: xor r11, rbx
    r11 = t155;

    // 0x1410f0209: sete cl
    rcx = t156;

    // 0x1410f020c: and ecx, esi
    rcx = t157;

    // 0x1410f020e: imul rax, rcx
    rax = t158;

    // 0x1410f0212: mov r13, rcx
    r13 = v8066;

    // 0x1410f0215: add rax, rdx
    rax = t159;

    // 0x1410f023c: mov r10, r14
    r10 = v7572;

    // 0x1410f023f: xor r10, rdi
    r10 = v8106;

    // 0x1410f0246: mov rcx, r10
    rcx = v8117;

    // 0x1410f024d: mov rdx, r10
    rdx = v8117;

    // 0x1410f0270: mov rdi, r14
    rdi = v7572;

    // 0x1410f0273: xor rdi, rsi
    rdi = v8172;

    // 0x1410f027a: mov rcx, rdi
    rcx = v8183;

    // 0x1410f0281: mov rax, rdi
    rax = v8183;

    // 0x1410f0288: shr rax, cl
    rax = v8198;

    // 0x1410f029f: mov rdi, r14
    rdi = v7572;

    // 0x1410f02a2: xor rdi, rsi
    rdi = v8230;

    // 0x1410f02a9: mov rcx, rdi
    rcx = v8241;

    // 0x1410f02b0: mov r10, rdi
    r10 = v8241;

    // 0x1410f02eb: mov rdi, r14
    rdi = v7572;

    // 0x1410f02ee: xor rdi, rdx
    rdi = v8313;

    // 0x1410f02f5: mov rcx, rdi
    rcx = v8324;

    // 0x1410f02fc: mov r10, rdi
    r10 = v8324;

    // 0x1410f0327: mov r12, r15
    r12 = v7576;

    // 0x1410f0334: mov rax, r9
    rax = v8391;

    // 0x1410f0337: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7477;

    // 0x1410f0341: mov rcx, rax
    rcx = v8397;

    // 0x1410f0357: setne bl
    rbx = t160;

    // 0x1410f035a: mov rsi, r14
    rsi = v7572;

    // 0x1410f035d: mov r10, r14
    r10 = v7572;

    // 0x1410f0364: mov r11, r14
    r11 = v7572;

    // 0x1410f036f: mov rdi, rsi
    rdi = v8434;

    // 0x1410f03a4: mov r10, rdi
    r10 = v8462;

    // 0x1410f03d1: mov rsi, rdi
    rsi = v8623;

    // 0x1410f03d4: mov r14, rdi
    r14 = v8623;

    // 0x1410f03db: mov rdi, r15
    rdi = v8395;

    // 0x1410f03e8: mov r10, r11
    r10 = v8637;

    // 0x1410f03eb: mov r15, r11
    r15 = v8637;

    // 0x1410f03ee: sub r10, rsi
    r10 = v8645;

    // 0x1410f0404: mov rdx, rdi
    rdx = v8633;

    // 0x1410f041a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6824;

    // 0x1410f0422: imul rbx, r13
    rbx = t161;

    // 0x1410f0426: sub rcx, r10
    rcx = v8417;

    // 0x1410f0429: sub rcx, rsi
    rcx = v8720;

    // 0x1410f042c: add rcx, rbx
    rcx = t162;

    // 0x1410f0432: mov r9, rdi
    r9 = v8633;

    // 0x1410f0435: add r8, rsi
    r8 = v8744;

    // 0x1410f0438: add r8, r10
    r8 = v8754;

    // 0x1410f043b: mov r10, qword ptr [rbp - 8]
    r10 = v6891;

    // 0x1410f0443: add r8, rcx
    r8 = v8762;

    // 0x1410f0454: mov rbx, r12
    rbx = v8382;

    // 0x1410f046a: mov r12, r14
    r12 = v8627;

    // 0x1410f046d: mov rcx, r14
    rcx = v8627;

    // 0x1410f0474: sub r15, rcx
    r15 = v8647;

    // 0x1410f048a: mov r14, rbx
    r14 = v8797;

    // 0x1410f04a1: mov rbx, r11
    rbx = v8710;

    // 0x1410f04a4: imul rdx, r13
    rdx = t163;

    // 0x1410f04ac: sub rax, r15
    rax = v8816;

    // 0x1410f04af: sub rax, rcx
    rax = v8906;

    // 0x1410f04b2: add rax, rdx
    rax = t164;

    // 0x1410f04b5: mov rdx, rdi
    rdx = v8799;

    // 0x1410f04bb: mov rdi, r9
    rdi = v8752;

    // 0x1410f04be: add rdx, rcx
    rdx = v8932;

    // 0x1410f04c1: add rdx, r15
    rdx = v8942;

    // 0x1410f04c8: add rdx, rax
    rdx = v8950;

    // 0x1410f04dc: mov rax, qword ptr [rbp - 0x98]
    rax = v6770;

    // 0x1410f04e3: mov rcx, rax
    rcx = v8990;

    // 0x1410f04f3: mov r11, rax
    r11 = v8990;

    // 0x1410f0506: mov rdx, r12
    rdx = v8824;

    // 0x1410f051d: sub rsi, rdx
    rsi = v9047;

    // 0x1410f054a: imul rsi, r13
    rsi = t165;

    // 0x1410f054e: sub rax, rdx
    rax = v9024;

    // 0x1410f0551: add rax, rsi
    rax = t166;

    // 0x1410f0557: add r15, rdx
    r15 = v9120;

    // 0x1410f055e: sub rax, r8
    rax = v9112;

    // 0x1410f0561: add r15, r8
    r15 = v9128;

    // 0x1410f0568: add r15, rax
    r15 = v9148;

    // 0x1410f059d: mov r15, rbx
    r15 = v8889;

    // 0x1410f05ad: mov r13, r14
    r13 = v8865;

    // 0x1410f05b3: sub rsi, rdx
    rsi = v9232;

    // 0x1410f05c6: add rcx, rdx
    rcx = v9258;

    // 0x1410f05d6: mov r9, rdx
    r9 = v9276;

    // 0x1410f05e3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7438;

    // 0x1410f05e7: mov r8, rdi
    r8 = v9288;

    // 0x1410f05f1: mov rcx, r8
    rcx = v9299;

    // 0x1410f05f8: mov rdx, r8
    rdx = v9299;

    // 0x1410f05ff: shr rdx, cl
    rdx = v9314;

    // 0x1410f0606: add r9, rax
    r9 = v9284;

    // 0x1410f0621: mov r8, rdi
    r8 = v9288;

    // 0x1410f0624: mov rbx, rdi
    rbx = v9288;

    // 0x1410f062e: mov rcx, r8
    rcx = v9375;

    // 0x1410f0635: mov rax, r8
    rax = v9375;

    // 0x1410f0653: mov r8, rdi
    r8 = v9288;

    // 0x1410f065d: mov rcx, r8
    rcx = v9433;

    // 0x1410f0664: mov r9, r8
    r9 = v9433;

    // 0x1410f069c: mov rdi, r12
    rdi = v8824;

    // 0x1410f06a6: mov r8, r12
    r8 = v8824;

    // 0x1410f06c6: mov r9, rbx
    r9 = v9366;

    // 0x1410f06d0: mov rcx, r9
    rcx = v9557;

    // 0x1410f06d7: mov r10, r9
    r10 = v9557;

    // 0x1410f06fe: mov r8, rsi
    r8 = v9621;

    // 0x1410f070b: mov r9, rbx
    r9 = v9366;

    // 0x1410f0715: mov rcx, r9
    rcx = v9636;

    // 0x1410f071c: mov r10, r9
    r10 = v9636;

    // 0x1410f0729: mov r11, r8
    r11 = v9665;

    // 0x1410f0744: mov rsi, rbx
    rsi = v9366;

    // 0x1410f074e: mov rcx, rsi
    rcx = v9707;

    // 0x1410f0755: mov r9, rsi
    r9 = v9707;

    // 0x1410f0762: mov r14, r10
    r14 = v9736;

    // 0x1410f077d: mov rsi, rbx
    rsi = v9366;

    // 0x1410f0787: mov rcx, rsi
    rcx = v9778;

    // 0x1410f078e: mov rax, rsi
    rax = v9778;

    // 0x1410f07b9: mov r10, rbx
    r10 = v9366;

    // 0x1410f07c3: mov rcx, r10
    rcx = v9845;

    // 0x1410f07ca: mov r9, r10
    r9 = v9845;

    // 0x1410f07e8: mov r10, rbx
    r10 = v9366;

    // 0x1410f07eb: mov r12, rbx
    r12 = v9366;

    // 0x1410f07f5: mov rcx, r10
    rcx = v9905;

    // 0x1410f07fc: mov rbx, r10
    rbx = v9905;

    // 0x1410f0852: add rdi, r10
    rdi = v9989;

    // 0x1410f0863: mov r11, r13
    r11 = v9230;

    // 0x1410f0866: mov r8, r15
    r8 = v9219;

    // 0x1410f0873: sub r10, rdi
    r10 = v9983;

    // 0x1410f0880: add rbx, r10
    rbx = v10052;

    // 0x1410f0890: mov rdi, rsi
    rdi = v10080;

    // 0x1410f089d: mov rsi, r12
    rsi = v9896;

    // 0x1410f08a7: mov rcx, rsi
    rcx = v10095;

    // 0x1410f08ae: mov r9, rsi
    r9 = v10095;

    // 0x1410f08d0: lea rax, [r10 + r9]
    rax = v10153;

    // 0x1410f08d4: sub rax, rbx
    rax = v10171;

    // 0x1410f08f3: mov rax, r10
    rax = v10044;

    // 0x1410f08f6: sub rax, rcx
    rax = v10208;

    // 0x1410f0903: add r13, rax
    r13 = v10218;

    // 0x1410f0910: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7464;

    // 0x1410f0917: mov rax, rdx
    rax = v10230;

    // 0x1410f091a: xor rax, r9
    rax = t167;

    // 0x1410f091d: imul rax, r9
    rax = t168;

    // 0x1410f0921: mov rcx, rax
    rcx = v10241;

    // 0x1410f0924: shr rcx, 0x3c
    rcx = t169;

    // 0x1410f0928: mov r14, rax
    r14 = v10241;

    // 0x1410f092b: shr r14, 0x20
    r14 = t170;

    // 0x1410f092f: shr r14, cl
    r14 = t171;

    // 0x1410f0932: xor r14, rax
    r14 = t172;

    // 0x1410f093f: mov rax, rdx
    rax = v10230;

    // 0x1410f0942: mov rdi, rdx
    rdi = v10230;

    // 0x1410f0945: xor rax, rsi
    rax = t173;

    // 0x1410f0948: imul rax, rsi
    rax = t174;

    // 0x1410f094c: mov rcx, rax
    rcx = v10290;

    // 0x1410f094f: shr rcx, 0x3c
    rcx = t175;

    // 0x1410f0953: mov rdx, rax
    rdx = v10290;

    // 0x1410f0956: shr rdx, 0x20
    rdx = t176;

    // 0x1410f095a: shr rdx, cl
    rdx = t177;

    // 0x1410f095d: imul r14, r9
    r14 = t178;

    // 0x1410f0961: xor rdx, rax
    rdx = t179;

    // 0x1410f0964: imul rdx, rsi
    rdx = t180;

    // 0x1410f0968: xor r14, rdx
    r14 = t181;

    // 0x1410f0975: mov rsi, rdi
    rsi = v10281;

    // 0x1410f0978: xor rsi, rax
    rsi = t182;

    // 0x1410f097b: imul rsi, rax
    rsi = t183;

    // 0x1410f097f: mov rcx, rsi
    rcx = v10352;

    // 0x1410f0982: shr rcx, 0x3c
    rcx = t184;

    // 0x1410f0986: mov r9, rsi
    r9 = v10352;

    // 0x1410f0989: shr r9, 0x20
    r9 = t185;

    // 0x1410f098d: shr r9, cl
    r9 = t186;

    // 0x1410f099a: xor rcx, r14
    rcx = t187;

    // 0x1410f099d: xor r9, rsi
    r9 = t188;

    // 0x1410f09a0: imul r9, rax
    r9 = t189;

    // 0x1410f09a4: xor r9, rdx
    r9 = t190;

    // 0x1410f09b1: xor r14, r9
    r14 = t191;

    // 0x1410f09b4: or r14, rcx
    r14 = t192;

    // 0x1410f09c1: mov rsi, rdi
    rsi = v10281;

    // 0x1410f09c4: mov r15, rdi
    r15 = v10281;

    // 0x1410f09c7: xor rsi, rax
    rsi = t193;

    // 0x1410f09ca: imul rsi, rax
    rsi = t194;

    // 0x1410f09ce: mov rcx, rsi
    rcx = v10437;

    // 0x1410f09d1: shr rcx, 0x3c
    rcx = t195;

    // 0x1410f09d5: mov r9, rsi
    r9 = v10437;

    // 0x1410f09d8: shr r9, 0x20
    r9 = t196;

    // 0x1410f09dc: shr r9, cl
    r9 = t197;

    // 0x1410f09df: xor r9, rsi
    r9 = t198;

    // 0x1410f09e2: imul r9, rax
    r9 = t199;

    // 0x1410f09e6: xor r9, rdx
    r9 = t200;

    // 0x1410f09f3: xor rax, r9
    rax = t201;

    // 0x1410f09f6: mov rdi, qword ptr [rbp - 8]
    rdi = v6891;

    // 0x1410f0a0f: or rax, r14
    rax = t202;

    // 0x1410f0a1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8776;

    // 0x1410f0a2e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8962;

    // 0x1410f0a3d: sete cl
    rcx = t203;

    // 0x1410f0a40: mov r9, rcx
    r9 = v10558;

    // 0x1410f0a4d: mov rsi, r15
    rsi = v10428;

    // 0x1410f0a50: xor rsi, rax
    rsi = t204;

    // 0x1410f0a53: imul rsi, rax
    rsi = t205;

    // 0x1410f0a57: mov rcx, rsi
    rcx = v10573;

    // 0x1410f0a5a: shr rcx, 0x3c
    rcx = t206;

    // 0x1410f0a5e: mov r14, rsi
    r14 = v10573;

    // 0x1410f0a61: shr r14, 0x20
    r14 = t207;

    // 0x1410f0a65: shr r14, cl
    r14 = t208;

    // 0x1410f0a72: mov r15, qword ptr [rbp - 0x68]
    r15 = v9160;

    // 0x1410f0a76: mov r11, qword ptr [rbp - 0x108]
    r11 = v9332;

    // 0x1410f0a81: xor r14, rsi
    r14 = t209;

    // 0x1410f0a84: imul r14, rax
    r14 = t210;

    // 0x1410f0a88: xor r14, rdx
    r14 = t211;

    // 0x1410f0a8f: lea rcx, [r10 + r14]
    rcx = v10630;

    // 0x1410f0a93: sub rcx, rbx
    rcx = v10648;

    // 0x1410f0a96: sub rcx, r8
    rcx = v10650;

    // 0x1410f0a99: sub rcx, r13
    rcx = v10658;

    // 0x1410f0aa6: add rax, rcx
    rax = t212;

    // 0x1410f0aba: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7761;

    // 0x1410f0ac1: xor rsi, rdx
    rsi = t213;

    // 0x1410f0ac4: imul rsi, rdx
    rsi = t214;

    // 0x1410f0ac8: mov rcx, rsi
    rcx = v10713;

    // 0x1410f0acb: shr rcx, 0x3c
    rcx = t215;

    // 0x1410f0acf: mov r14, rsi
    r14 = v10713;

    // 0x1410f0ad2: shr r14, 0x20
    r14 = t216;

    // 0x1410f0ad6: shr r14, cl
    r14 = t217;

    // 0x1410f0ad9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8077;

    // 0x1410f0ae3: xor r14, rsi
    r14 = t218;

    // 0x1410f0ae6: imul r14, rdx
    r14 = t219;

    // 0x1410f0aea: xor r14, qword ptr [rbp - 0x58]
    r14 = t220;

    // 0x1410f0aee: add r14, r10
    r14 = v10773;

    // 0x1410f0af1: sub r14, rbx
    r14 = v10780;

    // 0x1410f0af4: sub r14, r8
    r14 = v10788;

    // 0x1410f0afb: sub r14, r13
    r14 = v10796;

    // 0x1410f0afe: sub r14, rax
    r14 = v10808;

    // 0x1410f0b0b: add rdx, r14
    rdx = t221;

    // 0x1410f0b0e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9515;

    // 0x1410f0b15: add rsi, qword ptr [rbp - 0xe0]
    rsi = v7399;

    // 0x1410f0b1c: add rsi, qword ptr [rbp - 0x100]
    rsi = v10836;

    // 0x1410f0b23: add rsi, qword ptr [rbp - 0xf8]
    rsi = v10844;

    // 0x1410f0b2a: add rsi, r13
    rsi = v10852;

    // 0x1410f0b2d: add rsi, rax
    rsi = v10860;

    // 0x1410f0b41: mov r14, qword ptr [rbp - 0x60]
    r14 = v6785;

    // 0x1410f0b4e: mov r10, r12
    r10 = v10539;

    // 0x1410f0b54: add rax, rdx
    rax = v10878;

    // 0x1410f0b5b: mov r11, qword ptr [rbp - 0x30]
    r11 = v6783;

    // 0x1410f0b5f: mov rcx, r11
    rcx = v10937;

    // 0x1410f0b70: mov rax, rcx
    rax = v10941;

    // 0x1410f0b76: mov rsi, rax
    rsi = v10952;

    // 0x1410f0b81: mov r9, qword ptr [rbp - 0x20]
    r9 = v7412;

    // 0x1410f0b85: sub r9, r10
    r9 = v10971;

    // 0x1410f0b88: mov r15, qword ptr [rbp - 0x90]
    r15 = v8824;

    // 0x1410f0b8f: mov rcx, r15
    rcx = v10981;

    // 0x1410f0b92: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9665;

    // 0x1410f0b99: or rcx, r13
    rcx = v10985;

    // 0x1410f0bae: mov rax, r11
    rax = v10937;

    // 0x1410f0bc1: add rax, rsi
    rax = v10957;

    // 0x1410f0bd0: lea rdi, [rax + rsi]
    rdi = v11043;

    // 0x1410f0be1: add rsi, rsi
    rsi = v11049;

    // 0x1410f0be4: mov r11, rdi
    r11 = v11045;

    // 0x1410f0be7: sub rdi, rsi
    rdi = v11045;

    // 0x1410f0bea: mov rsi, rax
    rsi = v11027;

    // 0x1410f0c34: add r10, rcx
    r10 = v11005;

    // 0x1410f0c37: mov r8, rdi
    r8 = v11136;

    // 0x1410f0c3a: sub r8, r10
    r8 = v11218;

    // 0x1410f0c40: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10026;

    // 0x1410f0c4b: add rcx, r8
    rcx = v11238;

    // 0x1410f0c4e: sub r9, rcx
    r9 = v10973;

    // 0x1410f0c51: mov rax, qword ptr [rbp - 0x80]
    rax = v7238;

    // 0x1410f0c59: add rax, qword ptr [rbp - 0x40]
    rax = v7064;

    // 0x1410f0c5d: mov rcx, rax
    rcx = v11267;

    // 0x1410f0c6e: sub rax, r10
    rax = v11279;

    // 0x1410f0c71: mov rsi, r14
    rsi = v10890;

    // 0x1410f0c7c: mov rdx, r12
    rdx = v10539;

    // 0x1410f0c82: sub rax, r8
    rax = v11283;

    // 0x1410f0c85: sub rdx, r10
    rdx = v11312;

    // 0x1410f0c88: sub rdx, r8
    rdx = v11327;

    // 0x1410f0c8b: add r8, r10
    r8 = v11210;

    // 0x1410f0c8e: mov rcx, r9
    rcx = v11250;

    // 0x1410f0c91: mov r10, qword ptr [rbp - 0x28]
    r10 = v10124;

    // 0x1410f0c99: sub rax, rcx
    rax = v11319;

    // 0x1410f0c9c: sub rdx, rcx
    rdx = v11335;

    // 0x1410f0c9f: add r8, rcx
    r8 = v11355;

    // 0x1410f0ca2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10504;

    // 0x1410f0cad: sub rdx, rax
    rdx = v11367;

    // 0x1410f0cb0: add r8, rax
    r8 = v11385;

    // 0x1410f0cb3: mov r14, qword ptr [rbp - 0x18]
    r14 = v10744;

    // 0x1410f0cb7: or r14, qword ptr [rbp - 0x50]
    r14 = v10684;

    // 0x1410f0cbf: mov r11, r14
    r11 = v11407;

    // 0x1410f0cc2: add r8, rdx
    r8 = v11414;

    // 0x1410f0cdf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7542;

    // 0x1410f0ce3: mov r14, qword ptr [rbp - 0x38]
    r14 = v7425;

    // 0x1410f0ce7: sub r14, rdx
    r14 = t222;

    // 0x1410f0cea: mov rax, qword ptr [rbp - 8]
    rax = v10987;

    // 0x1410f0cf2: xor rcx, qword ptr [rbp - 0xd8]
    rcx = t223;

    // 0x1410f0cf9: sub rcx, rdx
    rcx = t224;

    // 0x1410f0cfc: sub rcx, rax
    rcx = v11472;

    // 0x1410f0cff: mov rsi, rbx
    rsi = v11236;

    // 0x1410f0d06: add rcx, rax
    rcx = v11461;

    // 0x1410f0d09: add rdx, rcx
    rdx = v11447;

    // 0x1410f0d0c: mov rax, r10
    rax = v11353;

    // 0x1410f0d0f: or r10, r9
    r10 = v11383;

    // 0x1410f0d16: mov rbx, r14
    rbx = v11451;

    // 0x1410f0d19: sub rbx, rcx
    rbx = v11530;

    // 0x1410f0d20: add rdx, rbx
    rdx = v11502;

    // 0x1410f0d23: add rbx, rcx
    rbx = v11494;

    // 0x1410f0d31: add rbx, rdx
    rbx = v11544;

    // 0x1410f0d38: mov r14, qword ptr [rbp - 0x10]
    r14 = v7438;

    // 0x1410f0d3c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8434;

    // 0x1410f0d40: sub r14, rcx
    r14 = v11602;

    // 0x1410f0d43: or rsi, r13
    rsi = v10985;

    // 0x1410f0d4a: or rsi, r9
    rsi = v11383;

    // 0x1410f0d4d: or rsi, rax
    rsi = v11510;

    // 0x1410f0d54: or r11, rsi
    r11 = v11639;

    // 0x1410f0d5b: add r14, rcx
    r14 = v11604;

    // 0x1410f0d6a: or r11, rax
    r11 = v11685;

    // 0x1410f0d7b: imul rax, r11
    rax = v11716;

    // 0x1410f0d8c: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v7464;

    // 0x1410f0d94: mov rdx, r12
    rdx = v10539;

    // 0x1410f0dbd: or r9, r11
    r9 = v11774;

    // 0x1410f0e0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v7117;

    // 0x1410f0e16: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10918;

    // 0x1410f0e21: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11583;

    // 0x1410f0e50: or r8, rax
    r8 = v12012;

    // 0x1410f0e53: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11159;

    // 0x1410f0e5e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v7490;

    // 0x1410f0e65: sub rdi, r8
    rdi = v12042;

    // 0x1410f0e68: mov rax, qword ptr [rbp - 8]
    rax = v10987;

    // 0x1410f0e70: mov r10, qword ptr [rbp - 0x60]
    r10 = v6785;

    // 0x1410f0e80: add r8, rax
    r8 = v12054;

    // 0x1410f0e83: sub rdx, r8
    rdx = v12077;

    // 0x1410f0e8e: add rax, rdx
    rax = v12100;

    // 0x1410f0e91: mov r11, rdx
    r11 = v12100;

    // 0x1410f0e94: sub rdi, rax
    rdi = v12044;

    // 0x1410f0e97: mov rcx, r12
    rcx = v10539;

    // 0x1410f0e9a: mov r9, qword ptr [rbp - 0x138]
    r9 = v7451;

    // 0x1410f0ea1: or rcx, r9
    rcx = v12124;

    // 0x1410f0ea4: lea rax, [r12 + r9]
    rax = v12124;

    // 0x1410f0ea8: mov rdx, rax
    rdx = v12133;

    // 0x1410f0eb3: mov rcx, r9
    rcx = v12124;

    // 0x1410f0ec0: and rcx, rbx
    rcx = t225;

    // 0x1410f0ec3: and rdx, rbx
    rdx = t226;

    // 0x1410f0ec6: shr r9, 0x27
    r9 = t227;

    // 0x1410f0ed1: or esi, r9d
    rsi = t228;

    // 0x1410f0ed7: adc r12d, r9d
    r12 = t229;

    // 0x1410f0ee0: sbb r12d, esi
    r12 = t230;

    // 0x1410f0ee3: shl r12, 0x27
    r12 = t231;

    // 0x1410f0ee7: sub rax, r8
    rax = v12208;

    // 0x1410f0eea: add rax, r12
    rax = v12232;

    // 0x1410f0eed: sub rax, r11
    rax = v12247;

    // 0x1410f0ef0: add r11, r8
    r11 = v12084;

    // 0x1410f0ef3: sub rax, rdi
    rax = v12255;

    // 0x1410f0ef6: add r11, rdi
    r11 = v12145;

    // 0x1410f0efe: add r11, rax
    r11 = v12287;

    // 0x1410f0f23: mov rax, qword ptr [rbp - 0x30]
    rax = v6783;

    // 0x1410f0f27: add rax, r14
    rax = v12332;

    // 0x1410f0f2a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11639;

    // 0x1410f0f2e: or rcx, qword ptr [rbp - 0x90]
    rcx = v8824;

    // 0x1410f0f47: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7761;

    // 0x1410f0f4e: mov rsi, r8
    rsi = v12376;

    // 0x1410f0f51: xor rsi, rax
    rsi = t232;

    // 0x1410f0f54: imul rsi, rax
    rsi = t233;

    // 0x1410f0f58: mov rcx, rsi
    rcx = v12387;

    // 0x1410f0f5b: shr rcx, 0x3c
    rcx = t234;

    // 0x1410f0f5f: mov rdx, rsi
    rdx = v12387;

    // 0x1410f0f62: shr rdx, 0x20
    rdx = t235;

    // 0x1410f0f66: shr rdx, cl
    rdx = t236;

    // 0x1410f0f69: xor rdx, rsi
    rdx = t237;

    // 0x1410f0f76: xor r8, rsi
    r8 = t238;

    // 0x1410f0f79: imul r8, rsi
    r8 = t239;

    // 0x1410f0f7d: mov rcx, r8
    rcx = v12432;

    // 0x1410f0f80: shr rcx, 0x3c
    rcx = t240;

    // 0x1410f0f84: mov rdi, r8
    rdi = v12432;

    // 0x1410f0f87: shr rdi, 0x20
    rdi = t241;

    // 0x1410f0f8b: shr rdi, cl
    rdi = t242;

    // 0x1410f0f8e: imul rdx, rax
    rdx = t243;

    // 0x1410f0f92: xor rdi, r8
    rdi = t244;

    // 0x1410f0f95: imul rdi, rsi
    rdi = t245;

    // 0x1410f0f99: xor rdi, rdx
    rdi = t246;

    // 0x1410f0fa6: xor rax, rdi
    rax = t247;

    // 0x1410f0fb3: add rbx, rax
    rbx = t248;

    // 0x1410f0fc0: xor rax, rdi
    rax = t249;

    // 0x1410f0fd0: add r15, rax
    r15 = t250;

    // 0x1410f0fd3: adc r9d, -1
    r9 = t251;

    // 0x1410f0fd7: mov r10, r15
    r10 = v12520;

    // 0x1410f0fdf: and r10, rdx
    r10 = t252;

    // 0x1410f0fe2: mov rax, r15
    rax = v12520;

    // 0x1410f0fe5: shr rax, 0x1a
    rax = t253;

    // 0x1410f0fe9: and rax, rdx
    rax = t254;

    // 0x1410f0fec: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7155;

    // 0x1410f0ffe: mov r13, r10
    r13 = v12541;

    // 0x1410f1001: mov r8, qword ptr [rbp - 0x148]
    r8 = v6921;

    // 0x1410f100c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6935;

    // 0x1410f101e: mov rsi, rax
    rsi = v12599;

    // 0x1410f1025: add rsi, r10
    rsi = v12585;

    // 0x1410f1028: mov r12, r13
    r12 = v12591;

    // 0x1410f102f: add r12, rsi
    r12 = v12612;

    // 0x1410f1046: lea rdx, [r12 + rbx]
    rdx = v12494;

    // 0x1410f104d: add r12, r12
    r12 = v12666;

    // 0x1410f1050: mov r11, rdx
    r11 = v12664;

    // 0x1410f1053: sub rdx, r12
    rdx = v12664;

    // 0x1410f1056: shl r9d, 0xc
    r9 = t255;

    // 0x1410f105a: shr r15, 0x34
    r15 = t256;

    // 0x1410f105e: or r15d, r9d
    r15 = t257;

    // 0x1410f1086: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12629;

    // 0x1410f108d: and r11, r13
    r11 = t258;

    // 0x1410f1090: mov r15, rbx
    r15 = v12494;

    // 0x1410f1093: shr r15, 0x27
    r15 = t259;

    // 0x1410f1097: mov r9, rcx
    r9 = v12646;

    // 0x1410f10bc: shr rbx, 0x26
    rbx = t260;

    // 0x1410f10c8: adc r9d, r15d
    r9 = t261;

    // 0x1410f10cb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7117;

    // 0x1410f10d2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12291;

    // 0x1410f10dd: add r9d, eax
    r9 = t261;

    // 0x1410f10e0: and rdx, r13
    rdx = t262;

    // 0x1410f10e6: sbb r9d, ecx
    r9 = t261;

    // 0x1410f10e9: mov rax, qword ptr [rbp - 0x10]
    rax = v12359;

    // 0x1410f10ed: sub r14, rax
    r14 = v12332;

    // 0x1410f10f0: add r14, rdx
    r14 = t263;

    // 0x1410f10f3: shl r9, 0x27
    r9 = t264;

    // 0x1410f10f7: add r14, r9
    r14 = t265;

    // 0x1410f10fa: add rax, qword ptr [rbp - 0x38]
    rax = v12312;

    // 0x1410f10fe: mov rcx, rax
    rcx = v12973;

    // 0x1410f110e: mov r11, qword ptr [rbp - 0x40]
    r11 = v11418;

    // 0x1410f1116: add rax, r14
    rax = v12985;

    // 0x1410f1119: mov r13, rsi
    r13 = v12894;

    // 0x1410f112d: imul rax, qword ptr [rbp - 0x68]
    rax = v13020;

    // 0x1410f113f: imul rcx, qword ptr [rbp - 0x150]
    rcx = v7503;

    // 0x1410f115c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7516;

    // 0x1410f1163: imul rdx, r8
    rdx = t266;

    // 0x1410f1167: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11614;

    // 0x1410f116b: or rdi, qword ptr [rbp - 0x28]
    rdi = v10124;

    // 0x1410f116f: mov r10, qword ptr [rbp - 0x78]
    r10 = v11685;

    // 0x1410f1173: or rdi, r10
    rdi = v13070;

    // 0x1410f1176: imul rdi, r8
    rdi = v13055;

    // 0x1410f1184: mov rax, rdi
    rax = v13079;

    // 0x1410f1187: mov r9, rdi
    r9 = v13079;

    // 0x1410f118a: imul rax, rsi
    rax = t267;

    // 0x1410f118e: add rax, rdx
    rax = t268;

    // 0x1410f1195: imul rdx, r8
    rdx = t269;

    // 0x1410f11a3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6785;

    // 0x1410f11aa: add rdi, rdx
    rdi = t270;

    // 0x1410f11ad: imul r9, rcx
    r9 = t271;

    // 0x1410f11bb: add rcx, rdi
    rcx = t272;

    // 0x1410f11be: mov rdx, r8
    rdx = v13055;

    // 0x1410f11c1: imul rdx, rsi
    rdx = t273;

    // 0x1410f11c5: add rcx, r9
    rcx = t274;

    // 0x1410f11c8: add rdx, r9
    rdx = t275;

    // 0x1410f11cb: mov r15, qword ptr [rbp - 0xa8]
    r15 = v10504;

    // 0x1410f11d6: add rax, rcx
    rax = v13093;

    // 0x1410f11d9: sub rdx, rcx
    rdx = v13154;

    // 0x1410f11dc: mov r14, r11
    r14 = v12993;

    // 0x1410f11e3: add rdx, rax
    rdx = v13168;

    // 0x1410f11ed: mov rax, qword ptr [rbp - 0x168]
    rax = v7529;

    // 0x1410f11f4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7595;

    // 0x1410f11fb: sub rcx, rax
    rcx = t276;

    // 0x1410f1202: add rcx, rax
    rcx = v13209;

    // 0x1410f121a: mov r8, qword ptr [rbp - 0x158]
    r8 = v7555;

    // 0x1410f1221: imul rsi, r8
    rsi = t277;

    // 0x1410f1225: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9665;

    // 0x1410f122c: mov rdi, r10
    rdi = v13070;

    // 0x1410f122f: or rdi, r9
    rdi = v13256;

    // 0x1410f1232: imul rdi, r8
    rdi = v13248;

    // 0x1410f1240: mov rax, rdi
    rax = v13265;

    // 0x1410f1243: mov r12, rdi
    r12 = v13265;

    // 0x1410f1246: imul rax, rcx
    rax = t278;

    // 0x1410f124a: add rax, rsi
    rax = t279;

    // 0x1410f125a: imul r12, rdx
    r12 = t280;

    // 0x1410f1276: imul rdx, r8
    rdx = t281;

    // 0x1410f127a: add rdx, rsi
    rdx = t282;

    // 0x1410f127d: mov rdi, qword ptr [rbp - 0x170]
    rdi = v7557;

    // 0x1410f1284: mov r11, qword ptr [rbp - 0x118]
    r11 = v10545;

    // 0x1410f128b: sub rdi, r11
    rdi = v13332;

    // 0x1410f128e: mov r10, qword ptr [rbp - 8]
    r10 = v10987;

    // 0x1410f1296: sub rsi, r11
    rsi = v13310;

    // 0x1410f1299: sub rsi, r10
    rsi = v13350;

    // 0x1410f129c: mov rbx, r10
    rbx = v13346;

    // 0x1410f129f: mov r10, qword ptr [rbp - 0x88]
    r10 = v10026;

    // 0x1410f12aa: add rsi, rbx
    rsi = v13366;

    // 0x1410f12ad: add r11, rsi
    r11 = v13374;

    // 0x1410f12b0: sub rdi, rsi
    rdi = v13336;

    // 0x1410f12b3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11512;

    // 0x1410f12bb: add r11, rdi
    r11 = v13400;

    // 0x1410f12be: add rdi, rsi
    rdi = v13374;

    // 0x1410f12c8: mov rsi, r14
    rsi = v13184;

    // 0x1410f12cb: or rsi, rbx
    rsi = v13398;

    // 0x1410f12ce: imul r8, rcx
    r8 = t283;

    // 0x1410f12d2: add rdx, r12
    rdx = t284;

    // 0x1410f12d5: add r8, r12
    r8 = t285;

    // 0x1410f12dc: add rax, rdx
    rax = v13279;

    // 0x1410f12df: sub r8, rdx
    r8 = v13453;

    // 0x1410f12e6: add r8, rax
    r8 = v13465;

    // 0x1410f12f0: add rdi, r11
    rdi = v13404;

    // 0x1410f130b: mov rsi, r9
    rsi = v13254;

    // 0x1410f1312: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10153;

    // 0x1410f1319: sub rdx, rax
    rdx = v13539;

    // 0x1410f1329: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10124;

    // 0x1410f1331: add rcx, rax
    rcx = v13535;

    // 0x1410f133e: sub rax, rcx
    rax = v13573;

    // 0x1410f1345: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10630;

    // 0x1410f1349: sub rdx, rcx
    rdx = v13587;

    // 0x1410f134c: sub rdx, rax
    rdx = v13589;

    // 0x1410f134f: mov rdi, rdx
    rdi = v13597;

    // 0x1410f135c: add rdx, rdi
    rdx = t286;

    // 0x1410f135f: add rcx, qword ptr [rbp - 0xe0]
    rcx = v7399;

    // 0x1410f1366: add rcx, rax
    rcx = v13617;

    // 0x1410f1376: mov r9, qword ptr [rbp - 0x50]
    r9 = v10684;

    // 0x1410f137e: add rax, rdx
    rax = v13635;

    // 0x1410f139a: mov rax, qword ptr [rbp - 0x90]
    rax = v8824;

    // 0x1410f13af: add rcx, r8
    rcx = v13686;

    // 0x1410f13b6: sub r8, rcx
    r8 = v13682;

    // 0x1410f13c3: add rdx, r8
    rdx = v13708;

    // 0x1410f13d8: sub r8, rdx
    r8 = v13700;

    // 0x1410f13db: add rsi, r8
    rsi = v13722;

    // 0x1410f13e2: sub r8, rsi
    r8 = v13728;

    // 0x1410f13e5: mov r10, rsi
    r10 = v13744;

    // 0x1410f13f2: add rsi, r8
    rsi = v13758;

    // 0x1410f13f9: sub r8, rsi
    r8 = v13748;

    // 0x1410f1406: add rdi, r8
    rdi = v13780;

    // 0x1410f140d: sub r8, rdi
    r8 = v13772;

    // 0x1410f1410: mov r9, r8
    r9 = v13794;

    // 0x1410f141d: add r8, r9
    r8 = v13804;

    // 0x1410f1425: add rax, qword ptr [rbp - 0xd0]
    rax = v7477;

    // 0x1410f142c: add rax, rcx
    rax = v13818;

    // 0x1410f142f: add rax, rdx
    rax = v13826;

    // 0x1410f1432: add rax, r10
    rax = v13834;

    // 0x1410f1435: add rax, rsi
    rax = v13842;

    // 0x1410f1438: add rax, rdi
    rax = v13850;

    // 0x1410f143b: add rax, r8
    rax = v13858;

    // 0x1410f144f: mov r12, r13
    r12 = v13007;

    // 0x1410f1459: pop rbp
    rbp = v6743;

    // 0x14044c8c9: mov rsp, r12
    rsp = v13892;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11420;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11950;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11668;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5962;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11732;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12896;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12999;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13036;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13190;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13225;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5842;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13485;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13504;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13926;

    // 0x14014ff7b: mov rax, rcx
    rax = v13920;

    // 0x14014ff88: mov r10, rsi
    r10 = v14054;

    // 0x14014ff8b: imul r10, r8
    r10 = t287;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14062;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t288;

    // 0x14014ff96: mov rcx, r10
    rcx = v14062;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t289;

    // 0x14014ff9d: shr rbx, cl
    rbx = t290;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13976;

    // 0x14014ffa3: xor rbx, r10
    rbx = t291;

    // 0x14014ffa6: imul rbx, r8
    rbx = t292;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t293;

    // 0x14014ffb1: or rax, r9
    rax = v13950;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t294;

    // 0x14014ffc9: neg rcx
    rcx = t295;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t296;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t297;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t298;

    // 0x14014fff8: imul rdx, rbx
    rdx = t299;

    // 0x140150003: sub r9, rdx
    r9 = t300;

    // 0x140150006: mov rdx, rax
    rdx = v14118;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee77 = t308;
    *(uint8_t*)0x7fff001fee76 = t309;
    *(uint8_t*)0x7fff001fee75 = t310;
    *(uint8_t*)0x7fff001fee74 = t311;
    *(uint8_t*)0x7fff001fee73 = t312;
    *(uint8_t*)0x7fff001fee72 = t313;
    *(uint8_t*)0x7fff001fee71 = t314;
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
    *(uint8_t*)0x7fff001fee97 = t315;
    *(uint8_t*)0x7fff001fee96 = t316;
    *(uint8_t*)0x7fff001fee95 = t317;
    *(uint8_t*)0x7fff001fee94 = t318;
    *(uint8_t*)0x7fff001fee93 = t319;
    *(uint8_t*)0x7fff001fee92 = t320;
    *(uint8_t*)0x7fff001fee91 = t321;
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
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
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
    *(uint8_t*)0x7fff001fee27 = t329;
    *(uint8_t*)0x7fff001fee26 = t330;
    *(uint8_t*)0x7fff001fee25 = t331;
    *(uint8_t*)0x7fff001fee24 = t332;
    *(uint8_t*)0x7fff001fee23 = t333;
    *(uint8_t*)0x7fff001fee22 = t334;
    *(uint8_t*)0x7fff001fee21 = t335;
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
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t350;
    *(uint8_t*)0x7fff001fef46 = t351;
    *(uint8_t*)0x7fff001fef45 = t352;
    *(uint8_t*)0x7fff001fef44 = t353;
    *(uint8_t*)0x7fff001fef43 = t354;
    *(uint8_t*)0x7fff001fef42 = t355;
    *(uint8_t*)0x7fff001fef41 = t356;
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
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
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
    *(uint8_t*)0x7fff001fef97 = t364;
    *(uint8_t*)0x7fff001fef96 = t365;
    *(uint8_t*)0x7fff001fef95 = t366;
    *(uint8_t*)0x7fff001fef94 = t367;
    *(uint8_t*)0x7fff001fef93 = t368;
    *(uint8_t*)0x7fff001fef92 = t369;
    *(uint8_t*)0x7fff001fef91 = t370;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t371;
    *(uint8_t*)0x7fff001fef9e = t372;
    *(uint8_t*)0x7fff001fef9d = t373;
    *(uint8_t*)0x7fff001fef9c = t374;
    *(uint8_t*)0x7fff001fef9b = t375;
    *(uint8_t*)0x7fff001fef9a = t376;
    *(uint8_t*)0x7fff001fef99 = t377;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t378;
    *(uint8_t*)0x7fff001fefb6 = t379;
    *(uint8_t*)0x7fff001fefb5 = t380;
    *(uint8_t*)0x7fff001fefb4 = t381;
    *(uint8_t*)0x7fff001fefb3 = t382;
    *(uint8_t*)0x7fff001fefb2 = t383;
    *(uint8_t*)0x7fff001fefb1 = t384;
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

    // 0x140428aed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411b5560: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411b5571: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14159dfd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t357;
    *(uint8_t*)0x7fff001fee36 = t358;
    *(uint8_t*)0x7fff001fee35 = t359;
    *(uint8_t*)0x7fff001fee34 = t360;
    *(uint8_t*)0x7fff001fee33 = t361;
    *(uint8_t*)0x7fff001fee32 = t362;
    *(uint8_t*)0x7fff001fee31 = t363;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14159dfec: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14159e00f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xddbb5b862dbb1fb7;

    // 0x14159e023: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xddbb5b862dbb1fb8;

    // 0x14159e02a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x14159e04f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x14159e05f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xce67be9e4a8a3b60;

    // 0x14159e065: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x14159e106: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x14159e15a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x329dcd38fb451e5d;

    // 0x14159e18b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3278;

    // 0x14159e1d9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3376;

    // 0x14159e1ee: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14159e217: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3303;

    // 0x14159e228: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3480;

    // 0x14159e26c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3562;

    // 0x14159e372: mov dword ptr [rbp - 0x54], r11d
    *(uint8_t*)0x7fff001feddc = t385;
    *(uint32_t*)0x7fff001feddc = t386;

    // 0x14159e388: mov eax, r11d
    *(bytes<0>*)<sym> = t386;

    // 0x14159e38d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3909;

    // 0x14159e398: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3927;

    // 0x14159e3a2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3940;

    // 0x14159e3b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3980;

    // 0x14159e3e2: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4014;

    // 0x14159e3f6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4031;

    // 0x14159e402: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t387;
    *(uint8_t*)0x7fff001fed86 = t388;
    *(uint8_t*)0x7fff001fed85 = t389;
    *(uint8_t*)0x7fff001fed84 = t390;
    *(uint8_t*)0x7fff001fed83 = t391;
    *(uint8_t*)0x7fff001fed82 = t392;
    *(uint8_t*)0x7fff001fed81 = t393;
    *(uint64_t*)0x7fff001fed80 = v4044;

    // 0x14159e40e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v4057;

    // 0x14159e41a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t401;
    *(uint8_t*)0x7fff001fed3e = t402;
    *(uint8_t*)0x7fff001fed3d = t403;
    *(uint8_t*)0x7fff001fed3c = t404;
    *(uint8_t*)0x7fff001fed3b = t405;
    *(uint8_t*)0x7fff001fed3a = t406;
    *(uint8_t*)0x7fff001fed39 = t407;
    *(uint64_t*)0x7fff001fed38 = v4070;

    // 0x14159e431: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t408;
    *(uint8_t*)0x7fff001fedd6 = t409;
    *(uint8_t*)0x7fff001fedd5 = t410;
    *(uint8_t*)0x7fff001fedd4 = t411;
    *(uint8_t*)0x7fff001fedd3 = t412;
    *(uint8_t*)0x7fff001fedd2 = t413;
    *(uint8_t*)0x7fff001fedd1 = t414;
    *(uint64_t*)0x7fff001fedd0 = v4085;

    // 0x14159e43d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t415;
    *(uint8_t*)0x7fff001fedae = t416;
    *(uint8_t*)0x7fff001fedad = t417;
    *(uint8_t*)0x7fff001fedac = t418;
    *(uint8_t*)0x7fff001fedab = t419;
    *(uint8_t*)0x7fff001fedaa = t420;
    *(uint8_t*)0x7fff001feda9 = t421;
    *(uint64_t*)0x7fff001feda8 = v4098;

    // 0x14159e44c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t422;
    *(uint8_t*)0x7fff001fed56 = t423;
    *(uint8_t*)0x7fff001fed55 = t424;
    *(uint8_t*)0x7fff001fed54 = t425;
    *(uint8_t*)0x7fff001fed53 = t426;
    *(uint8_t*)0x7fff001fed52 = t427;
    *(uint8_t*)0x7fff001fed51 = t428;
    *(uint64_t*)0x7fff001fed50 = v4111;

    // 0x14159e463: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4126;

    // 0x14159e472: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4139;

    // 0x14159e481: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t429;
    *(uint8_t*)0x7fff001fed16 = t430;
    *(uint8_t*)0x7fff001fed15 = t431;
    *(uint8_t*)0x7fff001fed14 = t432;
    *(uint8_t*)0x7fff001fed13 = t433;
    *(uint8_t*)0x7fff001fed12 = t434;
    *(uint8_t*)0x7fff001fed11 = t435;
    *(uint64_t*)0x7fff001fed10 = v4152;

    // 0x14159e490: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t436;
    *(uint8_t*)0x7fff001fedb6 = t437;
    *(uint8_t*)0x7fff001fedb5 = t438;
    *(uint8_t*)0x7fff001fedb4 = t439;
    *(uint8_t*)0x7fff001fedb3 = t440;
    *(uint8_t*)0x7fff001fedb2 = t441;
    *(uint8_t*)0x7fff001fedb1 = t442;
    *(uint64_t*)0x7fff001fedb0 = v4165;

    // 0x14159e4a2: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x14159e4d0: mov esi, r13d
    *(bytes<0>*)<sym> = t443;

    // 0x14159e4f5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4276;

    // 0x14159e53a: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v4339;

    // 0x14159e545: mov qword ptr [r11 + rdx], r14
    *(uint64_t*)0x7fff001fed00 = v4339;

    // 0x14159e5ad: mov dword ptr [r11 + rdx], esi
    *(uint32_t*)0x7fff001fed00 = 0xdcd81a6c;

    // 0x14159e5c1: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v4264;

    // 0x14159e5f4: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v4565;

    // 0x14159e626: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4601;

    // 0x14159e695: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed00 = v4730;

    // 0x14159e6d3: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4806;

    // 0x14159e6ee: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4841;

    // 0x14159e703: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t444;
    *(uint8_t*)0x7fff001fedf6 = t445;
    *(uint8_t*)0x7fff001fedf5 = t446;
    *(uint8_t*)0x7fff001fedf4 = t447;
    *(uint8_t*)0x7fff001fedf3 = t448;
    *(uint8_t*)0x7fff001fedf2 = t449;
    *(uint8_t*)0x7fff001fedf1 = t450;
    *(uint64_t*)0x7fff001fedf0 = v4862;

    // 0x14159e707: add qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t451;
    *(uint8_t*)0x7fff001fedb6 = t452;
    *(uint8_t*)0x7fff001fedb5 = t453;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint8_t*)0x7fff001fedb3 = t455;
    *(uint8_t*)0x7fff001fedb2 = t456;
    *(uint8_t*)0x7fff001fedb1 = t457;
    *(uint64_t*)0x7fff001fedb0 = t107;

    // 0x14159e736: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4914;

    // 0x14159e819: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5215;

    // 0x14159e81d: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v4580;

    // 0x14159e847: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5283;

    // 0x14159e84e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4971;

    // 0x14159e88e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5390;

    // 0x14159e8ad: mov ecx, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x14159e8b0: and ecx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x14159e8b2: add ecx, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x14159e8b4: lea edx, [r9 + rax]
    *(bytes<0>*)<sym> = t461;

    // 0x14159e8be: and edx, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x14159e8c1: neg ecx
    *(bytes<0>*)<sym> = t463;

    // 0x14159e8c3: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t464;

    // 0x14159e8c7: add r15d, 0x26720
    *(bytes<0>*)<sym> = t465;

    // 0x14159e8ce: and r15d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x14159e8df: and esi, 0x24ed6a
    *(bytes<0>*)<sym> = t467;

    // 0x14159e8e7: cmp edx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x14159e8ef: cmp r15d, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14159e8f6: add edi, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x14159e8fd: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t471;

    // 0x14159e904: and edx, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x14159e907: sub r11d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x14159e90a: sub r11d, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x14159e90d: and r8d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x14159e922: and r9d, 0xd6ff
    *(bytes<0>*)<sym> = t476;

    // 0x14159e92b: cmp edx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x14159e932: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t478;

    // 0x14159e93b: and eax, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x14159e93d: or eax, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x14159e941: cmp r8d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14159e948: mov qword ptr [r13], rdx
    *(uint64_t*)0x7fff001fee40 = v5692;

    // 0x14159e94c: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v5382;

    // 0x14159e953: or esi, r14d
    *(bytes<0>*)<sym> = t489;

    // 0x14159e956: neg esi
    *(bytes<0>*)<sym> = t490;

    // 0x14159e95a: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t491;

    // 0x14159e963: and edx, r14d
    *(bytes<0>*)<sym> = t492;

    // 0x14159e966: or edx, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x14159e968: add edx, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x14159e96b: add eax, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x14159e96e: sub eax, edx
    *(bytes<0>*)<sym> = t496;

    // 0x14159e970: add eax, 0x6b7f
    *(bytes<0>*)<sym> = t497;

    // 0x14159e9ce: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v5898;

    // 0x14159ea11: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v5962;

    // 0x14159ea2f: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5991;

    // 0x14159ea86: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v6126;

    // 0x14159ea94: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6145;

    // 0x14159eaee: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t519;
    *(uint8_t*)0x7fff001fef46 = t520;
    *(uint8_t*)0x7fff001fef45 = t521;
    *(uint8_t*)0x7fff001fef44 = t522;
    *(uint8_t*)0x7fff001fef43 = t523;
    *(uint8_t*)0x7fff001fef42 = t524;
    *(uint8_t*)0x7fff001fef41 = t525;
    *(uint64_t*)0x7fff001fef40 = v6226;

    // 0x14159eaf5: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t526;
    *(uint8_t*)0x7fff001fef96 = t527;
    *(uint8_t*)0x7fff001fef95 = t528;
    *(uint8_t*)0x7fff001fef94 = t529;
    *(uint8_t*)0x7fff001fef93 = t530;
    *(uint8_t*)0x7fff001fef92 = t531;
    *(uint8_t*)0x7fff001fef91 = t532;
    *(uint64_t*)0x7fff001fef90 = v5842;

    // 0x14159eb37: mov esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t386;

    // 0x14159eb3a: or esi, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x14159eb88: mov qword ptr [r13 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v6404;

    // 0x14159eb8f: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6394;

    // 0x14159ebd5: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v6497;

    // 0x14159ec1d: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6572;

    // 0x1410efdea: push rbp
    *(uint8_t*)0x7fff001fee37 = t541;
    *(uint8_t*)0x7fff001fee36 = t542;
    *(uint8_t*)0x7fff001fee35 = t543;
    *(uint8_t*)0x7fff001fee34 = t544;
    *(uint8_t*)0x7fff001fee33 = t545;
    *(uint8_t*)0x7fff001fee32 = t546;
    *(uint8_t*)0x7fff001fee31 = t547;
    *(uint64_t*)0x7fff001fee30 = v6743;

    // 0x1410efdfd: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v6770;

    // 0x1410efe2d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97d8efd617e51b7e;

    // 0x1410efe30: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x17;
    *(uint8_t*)0x7fff001fedd6 = 0xe2;
    *(uint8_t*)0x7fff001fedd5 = 0x38;
    *(uint8_t*)0x7fff001fedd4 = 0xcf;
    *(uint8_t*)0x7fff001fedd3 = 0x5f;
    *(uint8_t*)0x7fff001fedd2 = 0x72;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v6785;

    // 0x1410efe37: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6824;

    // 0x1410efe3e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6837;

    // 0x1410efe6a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x6e9770026e995df6;

    // 0x1410efe70: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6891;

    // 0x1410efe7c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6783;

    // 0x1410efe97: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6935;

    // 0x1410efebd: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6921;

    // 0x1410eff16: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eff44: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v7155;

    // 0x1410eff58: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7064;

    // 0x1410eff65: cmp r10, r9
    *(bytes<0>*)<sym> = v6981;

    // 0x1410eff6b: cmp rax, r9
    *(bytes<0>*)<sym> = v7064;

    // 0x1410eff78: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7238;

    // 0x1410eff92: cmp rbx, 0x7a982c1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410effc0: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v7117;

    // 0x1410effcb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x1b;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0xa7;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x29;
    *(uint8_t*)0x7fff001fed52 = 0x74;
    *(uint8_t*)0x7fff001fed51 = 0xb7;
    *(uint64_t*)0x7fff001fed50 = v7399;

    // 0x1410effd6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v7412;

    // 0x1410effde: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t555;
    *(uint8_t*)0x7fff001fedfe = t556;
    *(uint8_t*)0x7fff001fedfd = t557;
    *(uint8_t*)0x7fff001fedfc = t558;
    *(uint8_t*)0x7fff001fedfb = t559;
    *(uint8_t*)0x7fff001fedfa = t560;
    *(uint8_t*)0x7fff001fedf9 = t561;
    *(uint64_t*)0x7fff001fedf8 = v7425;

    // 0x1410effe6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7438;

    // 0x1410effee: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t562;
    *(uint8_t*)0x7fff001fecfe = t563;
    *(uint8_t*)0x7fff001fecfd = t564;
    *(uint8_t*)0x7fff001fecfc = t565;
    *(uint8_t*)0x7fff001fecfb = t566;
    *(uint8_t*)0x7fff001fecfa = t567;
    *(uint8_t*)0x7fff001fecf9 = t568;
    *(uint64_t*)0x7fff001fecf8 = v7451;

    // 0x1410efffc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t569;
    *(uint8_t*)0x7fff001fed7e = t570;
    *(uint8_t*)0x7fff001fed7d = t571;
    *(uint8_t*)0x7fff001fed7c = t572;
    *(uint8_t*)0x7fff001fed7b = t573;
    *(uint8_t*)0x7fff001fed7a = t574;
    *(uint8_t*)0x7fff001fed79 = t575;
    *(uint64_t*)0x7fff001fed78 = v7464;

    // 0x1410f000a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v7477;

    // 0x1410f0018: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t576;
    *(uint8_t*)0x7fff001fed06 = t577;
    *(uint8_t*)0x7fff001fed05 = t578;
    *(uint8_t*)0x7fff001fed04 = t579;
    *(uint8_t*)0x7fff001fed03 = t580;
    *(uint8_t*)0x7fff001fed02 = t581;
    *(uint8_t*)0x7fff001fed01 = t582;
    *(uint64_t*)0x7fff001fed00 = v7490;

    // 0x1410f0026: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t583;
    *(uint8_t*)0x7fff001fece6 = t584;
    *(uint8_t*)0x7fff001fece5 = t585;
    *(uint8_t*)0x7fff001fece4 = t586;
    *(uint8_t*)0x7fff001fece3 = t587;
    *(uint8_t*)0x7fff001fece2 = t588;
    *(uint8_t*)0x7fff001fece1 = t589;
    *(uint64_t*)0x7fff001fece0 = v7503;

    // 0x1410f0034: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t590;
    *(uint8_t*)0x7fff001fed5e = t591;
    *(uint8_t*)0x7fff001fed5d = t592;
    *(uint8_t*)0x7fff001fed5c = t593;
    *(uint8_t*)0x7fff001fed5b = t594;
    *(uint8_t*)0x7fff001fed5a = t595;
    *(uint8_t*)0x7fff001fed59 = t596;
    *(uint64_t*)0x7fff001fed58 = v7516;

    // 0x1410f0042: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t597;
    *(uint8_t*)0x7fff001fecce = t598;
    *(uint8_t*)0x7fff001feccd = t599;
    *(uint8_t*)0x7fff001feccc = t600;
    *(uint8_t*)0x7fff001feccb = t601;
    *(uint8_t*)0x7fff001fecca = t602;
    *(uint8_t*)0x7fff001fecc9 = t603;
    *(uint64_t*)0x7fff001fecc8 = v7529;

    // 0x1410f0050: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t604;
    *(uint8_t*)0x7fff001fedee = t605;
    *(uint8_t*)0x7fff001feded = t606;
    *(uint8_t*)0x7fff001fedec = t607;
    *(uint8_t*)0x7fff001fedeb = t608;
    *(uint8_t*)0x7fff001fedea = t609;
    *(uint8_t*)0x7fff001fede9 = t610;
    *(uint64_t*)0x7fff001fede8 = v7542;

    // 0x1410f0062: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t611;
    *(uint8_t*)0x7fff001fecc6 = t612;
    *(uint8_t*)0x7fff001fecc5 = t613;
    *(uint8_t*)0x7fff001fecc4 = t614;
    *(uint8_t*)0x7fff001fecc3 = t615;
    *(uint8_t*)0x7fff001fecc2 = t616;
    *(uint8_t*)0x7fff001fecc1 = t617;
    *(uint64_t*)0x7fff001fecc0 = v7557;

    // 0x1410f009c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xab;
    *(uint8_t*)0x7fff001fecd6 = 0xcf;
    *(uint8_t*)0x7fff001fecd5 = 0x88;
    *(uint8_t*)0x7fff001fecd4 = 0xb2;
    *(uint8_t*)0x7fff001fecd3 = 0x6e;
    *(uint8_t*)0x7fff001fecd2 = 0xcb;
    *(uint8_t*)0x7fff001fecd1 = 0x35;
    *(uint64_t*)0x7fff001fecd0 = v7595;

    // 0x1410f00bd: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t618;
    *(uint8_t*)0x7fff001fecde = t619;
    *(uint8_t*)0x7fff001fecdd = t620;
    *(uint8_t*)0x7fff001fecdc = t621;
    *(uint8_t*)0x7fff001fecdb = t622;
    *(uint8_t*)0x7fff001fecda = t623;
    *(uint8_t*)0x7fff001fecd9 = t624;
    *(uint64_t*)0x7fff001fecd8 = v7555;

    // 0x1410f00f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x1410f00f7: adc r8d, 0
    *(bytes<0>*)<sym> = t626;

    // 0x1410f00fb: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410f00ff: adc r8d, -1
    *(bytes<0>*)<sym> = t627;

    // 0x1410f0185: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t628;
    *(uint8_t*)0x7fff001fed6e = t629;
    *(uint8_t*)0x7fff001fed6d = t630;
    *(uint8_t*)0x7fff001fed6c = t631;
    *(uint8_t*)0x7fff001fed6b = t632;
    *(uint8_t*)0x7fff001fed6a = t633;
    *(uint8_t*)0x7fff001fed69 = t634;
    *(uint64_t*)0x7fff001fed68 = v7761;

    // 0x1410f01ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t635;
    *(uint8_t*)0x7fff001fedde = t636;
    *(uint8_t*)0x7fff001feddd = t637;
    *(uint8_t*)0x7fff001feddc = t638;
    *(uint8_t*)0x7fff001feddb = t639;
    *(uint8_t*)0x7fff001fedda = t640;
    *(uint8_t*)0x7fff001fedd9 = t641;
    *(uint64_t*)0x7fff001fedd8 = v7877;

    // 0x1410f0201: cmp r11, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x1410f020c: and ecx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x1410f025b: mov qword ptr [rax + r12], rsi
    *(uint8_t*)0x7fff001fed47 = 0xa3;
    *(uint8_t*)0x7fff001fed46 = 0xd0;
    *(uint8_t*)0x7fff001fed45 = 0xd7;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0x72;
    *(uint8_t*)0x7fff001fed42 = 0x47;
    *(uint8_t*)0x7fff001fed41 = 0x3a;
    *(uint64_t*)0x7fff001fed40 = v8098;

    // 0x1410f0372: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8434;

    // 0x1410f0380: cmp r14d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f038b: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0446: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v8776;

    // 0x1410f04a8: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v8077;

    // 0x1410f04cb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v8962;

    // 0x1410f056b: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v9160;

    // 0x1410f0609: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v9332;

    // 0x1410f069f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8824;

    // 0x1410f06ad: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9515;

    // 0x1410f06f7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x15b9de189a522c3b;

    // 0x1410f072c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9665;

    // 0x1410f0765: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x98;
    *(uint8_t*)0x7fff001fed0d = 0x5a;
    *(uint8_t*)0x7fff001fed0c = 0x43;
    *(uint8_t*)0x7fff001fed0b = 0xa;
    *(uint8_t*)0x7fff001fed0a = 0xc0;
    *(uint8_t*)0x7fff001fed09 = 0xcd;
    *(uint64_t*)0x7fff001fed08 = v9736;

    // 0x1410f0859: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10005;

    // 0x1410f086c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10026;

    // 0x1410f08bb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10124;

    // 0x1410f08c9: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x5a;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0xb;
    *(uint8_t*)0x7fff001fed14 = 0xa;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x73;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v10153;

    // 0x1410f08ec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10195;

    // 0x1410f0a02: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10504;

    // 0x1410f0a36: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10545;

    // 0x1410f0a7d: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10606;

    // 0x1410f0a8b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t651;
    *(uint8_t*)0x7fff001fedc6 = t652;
    *(uint8_t*)0x7fff001fedc5 = t653;
    *(uint8_t*)0x7fff001fedc4 = t654;
    *(uint8_t*)0x7fff001fedc3 = t655;
    *(uint8_t*)0x7fff001fedc2 = t656;
    *(uint8_t*)0x7fff001fedc1 = t657;
    *(uint64_t*)0x7fff001fedc0 = v10630;

    // 0x1410f0aac: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10684;

    // 0x1410f0adf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10744;

    // 0x1410f0b57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x6d;
    *(uint8_t*)0x7fff001fedde = 0x14;
    *(uint8_t*)0x7fff001feddd = 0x17;
    *(uint8_t*)0x7fff001feddc = 0x12;
    *(uint8_t*)0x7fff001feddb = 0x74;
    *(uint8_t*)0x7fff001fedda = 0x69;
    *(uint8_t*)0x7fff001fedd9 = 0x23;
    *(uint64_t*)0x7fff001fedd8 = v10918;

    // 0x1410f0b9c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10987;

    // 0x1410f0c0c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c15: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11159;

    // 0x1410f0d12: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11512;

    // 0x1410f0d29: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11418;

    // 0x1410f0d34: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t658;
    *(uint8_t*)0x7fff001fedfe = t659;
    *(uint8_t*)0x7fff001fedfd = t660;
    *(uint8_t*)0x7fff001fedfc = t661;
    *(uint8_t*)0x7fff001fedfb = t662;
    *(uint8_t*)0x7fff001fedfa = t663;
    *(uint8_t*)0x7fff001fedf9 = t664;
    *(uint64_t*)0x7fff001fedf8 = v11583;

    // 0x1410f0d46: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11614;

    // 0x1410f0d50: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v11639;

    // 0x1410f0d66: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11685;

    // 0x1410f0d6d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11698;

    // 0x1410f0de3: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1410f0df5: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1410f0e02: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x1410f0e0c: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1410f0e1a: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x6d;
    *(uint8_t*)0x7fff001fee46 = 0x14;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0x12;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x23;
    *(uint64_t*)0x7fff001fee40 = v11926;

    // 0x1410f0e1d: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11420;

    // 0x1410f0e25: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v11950;

    // 0x1410f0e29: mov qword ptr [rax + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11668;

    // 0x1410f0e31: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t672;
    *(uint8_t*)0x7fff001feece = t673;
    *(uint8_t*)0x7fff001feecd = t674;
    *(uint8_t*)0x7fff001feecc = t675;
    *(uint8_t*)0x7fff001feecb = t676;
    *(uint8_t*)0x7fff001feeca = t677;
    *(uint8_t*)0x7fff001feec9 = t678;
    *(uint64_t*)0x7fff001feec8 = v11732;

    // 0x1410f0ed1: or esi, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x1410f0ed4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x1410f0ed7: adc r12d, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x1410f0edd: cmp rdx, rax
    *(bytes<0>*)<sym> = v12160;

    // 0x1410f0ee0: sbb r12d, esi
    *(bytes<0>*)<sym> = t682;

    // 0x1410f0f01: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12291;

    // 0x1410f0f12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xf;
    *(uint8_t*)0x7fff001fedfe = 0xa;
    *(uint8_t*)0x7fff001fedfd = 0x65;
    *(uint8_t*)0x7fff001fedfc = 0x2a;
    *(uint8_t*)0x7fff001fedfb = 0xa7;
    *(uint8_t*)0x7fff001fedfa = 0x67;
    *(uint8_t*)0x7fff001fedf9 = 0xc5;
    *(uint64_t*)0x7fff001fedf8 = v12312;

    // 0x1410f0f39: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12359;

    // 0x1410f0fd3: adc r9d, -1
    *(bytes<0>*)<sym> = t683;

    // 0x1410f0ff7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12566;

    // 0x1410f1042: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12629;

    // 0x1410f1056: shl r9d, 0xc
    *(bytes<0>*)<sym> = t684;

    // 0x1410f105e: or r15d, r9d
    *(bytes<0>*)<sym> = t685;

    // 0x1410f10a1: cmp r10, rsi
    *(bytes<0>*)<sym> = v12585;

    // 0x1410f10a8: cmp rcx, rsi
    *(bytes<0>*)<sym> = v12646;

    // 0x1410f10c5: cmp r11, rdi
    *(bytes<0>*)<sym> = v12775;

    // 0x1410f10c8: adc r9d, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x1410f10d6: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12896;

    // 0x1410f10e3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f111c: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v12999;

    // 0x1410f1147: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t687;
    *(uint8_t*)0x7fff001fef3e = t688;
    *(uint8_t*)0x7fff001fef3d = t689;
    *(uint8_t*)0x7fff001fef3c = t690;
    *(uint8_t*)0x7fff001fef3b = t691;
    *(uint8_t*)0x7fff001fef3a = t692;
    *(uint8_t*)0x7fff001fef39 = t693;
    *(uint64_t*)0x7fff001fef38 = v13036;

    // 0x1410f11e6: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t694;
    *(uint8_t*)0x7fff001fef46 = t695;
    *(uint8_t*)0x7fff001fef45 = t696;
    *(uint8_t*)0x7fff001fef44 = t697;
    *(uint8_t*)0x7fff001fef43 = t698;
    *(uint8_t*)0x7fff001fef42 = t699;
    *(uint8_t*)0x7fff001fef41 = t700;
    *(uint64_t*)0x7fff001fef40 = v13190;

    // 0x1410f1205: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t701;
    *(uint8_t*)0x7fff001fef66 = t702;
    *(uint8_t*)0x7fff001fef65 = t703;
    *(uint8_t*)0x7fff001fef64 = t704;
    *(uint8_t*)0x7fff001fef63 = t705;
    *(uint8_t*)0x7fff001fef62 = t706;
    *(uint8_t*)0x7fff001fef61 = t707;
    *(uint64_t*)0x7fff001fef60 = v13225;

    // 0x1410f12e9: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t708;
    *(uint8_t*)0x7fff001fef9e = t709;
    *(uint8_t*)0x7fff001fef9d = t710;
    *(uint8_t*)0x7fff001fef9c = t711;
    *(uint8_t*)0x7fff001fef9b = t712;
    *(uint8_t*)0x7fff001fef9a = t713;
    *(uint8_t*)0x7fff001fef99 = t714;
    *(uint64_t*)0x7fff001fef98 = v13485;

    // 0x1410f12f3: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13504;

    // 0x1410f1381: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13649;

    // 0x14044c8cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14044c8d1;

    // 0x14044c8d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14044c8dd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v13932;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t722;
    *(uint8_t*)0x7fff001fefee = t723;
    *(uint8_t*)0x7fff001fefed = t724;
    *(uint8_t*)0x7fff001fefec = t725;
    *(uint8_t*)0x7fff001fefeb = t726;
    *(uint8_t*)0x7fff001fefea = t727;
    *(uint8_t*)0x7fff001fefe9 = t728;
    *(uint64_t*)0x7fff001fefe8 = v13940;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t729;
    *(uint8_t*)0x7fff001fefe6 = t730;
    *(uint8_t*)0x7fff001fefe5 = t731;
    *(uint8_t*)0x7fff001fefe4 = t732;
    *(uint8_t*)0x7fff001fefe3 = t733;
    *(uint8_t*)0x7fff001fefe2 = t734;
    *(uint8_t*)0x7fff001fefe1 = t735;
    *(uint64_t*)0x7fff001fefe0 = v13972;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t736;
    *(uint8_t*)0x7fff001fefde = t737;
    *(uint8_t*)0x7fff001fefdd = t738;
    *(uint8_t*)0x7fff001fefdc = t739;
    *(uint8_t*)0x7fff001fefdb = t740;
    *(uint8_t*)0x7fff001fefda = t741;
    *(uint8_t*)0x7fff001fefd9 = t742;
    *(uint64_t*)0x7fff001fefd8 = v13970;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25410: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
