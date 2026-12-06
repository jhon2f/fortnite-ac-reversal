# Devirtualized pseudocode — chain driver_1403f010c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f010c` |
| seed | `0xe5111918f54094a4` |
| insns_emulated | `4000` |
| expected_insns | `1031` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0a0556920171eba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1838 |
| raw mem_writes | 5663 |
| stmts after lifting | 3645 |
| constant-only writes before fold | 2015 |
| constant-only writes after fold  | 2015 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1417 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x50ca87fe36ac79d9
   rdx = 0x0
   r12 = 0x8cdb2407f6bb0710
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc0a0556920171ebc
```

## CSE common sub-expressions

```
    t1 = (v3375 + v2054)
    t2 = (v5025 ^ v5021)
    t3 = (v5027 * v5021)
    t4 = (v5038 >> 0x3c)
    t5 = (v5047 >> 0x20)
    t6 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
    t7 = (v5065 ^ v5063)
    t8 = (v5069 * v5063)
    t9 = (v5080 >> 0x3c)
   t10 = (v5089 >> 0x20)
   t11 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t12 = (v5056 ^ v5034)
   t13 = (v5105 * v5021)
   t14 = (v5098 ^ v5076)
   t15 = (v5116 * v5063)
   t16 = (v5129 ^ v5127)
   t17 = (v5131 * v5127)
   t18 = (v5142 >> 0x3c)
   t19 = (v5151 >> 0x20)
   t20 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t21 = (v5160 ^ v5138)
   t22 = (v5167 * v5127)
   t23 = (v5174 ^ v5112)
   t24 = (v5187 ^ v5185)
   t25 = (v5189 * v5185)
   t26 = (v5200 >> 0x3c)
   t27 = (v5209 >> 0x20)
   t28 = (v5211 >> (zext<64>(extract<7:0>(v5202)) & 0x3f))
   t29 = (v5225 ^ v5178)
   t30 = (v5218 ^ v5196)
   t31 = (v5234 * v5185)
   t32 = (v5241 ^ v5112)
   t33 = (v5252 ^ v5245)
   t34 = (v5123 ^ v5112)
   t35 = (v5279 + v5261)
   t36 = (v5254 | v5227)
   t37 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
   t38 = (v5307 ^ v5305)
   t39 = (v5309 * v5305)
   t40 = (v5320 >> 0x3c)
   t41 = (v5329 >> 0x20)
   t42 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t43 = (v5338 ^ v5316)
   t44 = (v5345 * v5305)
   t45 = (v5352 ^ v5112)
   t46 = concat(0x0, ((v5378 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5424)
   t48 = (v5281 * v5425)
   t49 = (v5476 - v5472)
   t50 = (v5486 + v5478)
   t51 = (v5496 + v5472)
   t52 = (v5737 - v5500)
   t53 = (v5931 - v5500)
   t54 = (v6009 + v5959)
   t55 = (v6027 - v5500)
   t56 = (v6102 - v5500)
   t57 = (v6136 + v6128)
   t58 = (v6536 - v5500)
   t59 = (v6583 + v6575)
   t60 = (v5500 + v3413)
   t61 = (v6625 + v6617)
   t62 = (v6662 & v6658)
   t63 = (v6664 + v6664)
   t64 = (v6658 + v6660)
   t65 = (v6679 - v6671)
   t66 = (v6687 & v6697)
   t67 = (v6689 & v6697)
   t68 = (v6713 >> 0x24)
   t69 = (v6722 >> 0x23)
   t70 = zext<?>(v6731)
   t71 = (v6739 >> 0x3)
   t72 = concat(0x0, (((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v6782)
   t74 = zext<?>(v6798)
   t75 = zext<?>(v6801)
   t76 = zext<?>(v6810)
   t77 = zext<?>(v6819)
   t78 = (v6820 << 0x24)
   t79 = (v6828 | v6706)
   t80 = (v6844 & v6660)
   t81 = (v6846 + v6846)
   t82 = (v6842 + v6660)
   t83 = (v6861 - v6853)
   t84 = (v6873 >> 0x24)
   t85 = zext<?>(v6882)
   t86 = (v6890 | v3152)
   t87 = (v6910 - v6835)
   t88 = (v6892 * v6912)
   t89 = (v6835 + v6920)
   t90 = (v6954 - v6946)
   t91 = (v6968 & v6970)
   t92 = (v6863 & v6970)
   t93 = (v6842 >> 0x25)
   t94 = (v6993 >> 0x25)
   t95 = zext<?>(v7010)
   t96 = (v6865 & v6970)
   t97 = zext<?>(v7034)
   t98 = (v7035 << 0x25)
   t99 = (v7043 | v7019)
  t100 = (v6912 - v7057)
  t101 = (v6660 - v7050)
  t102 = (v7128 + v7050)
  t103 = (v7050 - v6946)
  t104 = (v7204 + v3390)
  t105 = (v7386 | v7393)
  t106 = (v7402 * v7413)
  t107 = (v7488 - v7490)
  t108 = (v7630 - v7623)
  t109 = (v7632 * v6892)
  t110 = (v7640 + v7623)
  t111 = (v7654 - v7644)
  t112 = (v7669 + v7661)
  t113 = -(v7644)
  t114 = (v7736 - v7734)
  t115 = (v7746 + v7738)
  t116 = (v7760 - v7734)
  t117 = (v7762 - v7756)
  t118 = (v7780 + v7778)
  t119 = (v7734 + v3413)
  t120 = (v7790 + v7756)
  t121 = (v7812 + v7804)
  t122 = (v7841 * v7393)
  t123 = (v7847 * v7393)
  t124 = (v7853 + v7849)
  t125 = (v7849 - v7863)
  t126 = (v7867 + v7875)
  t127 = (v7891 + v7883)
  t128 = (v7913 + v7905)
  t129 = (v7927 + v7875)
  t130 = (v7843 + v3467)
  t131 = (v7947 + v7863)
  t132 = (v7995 + v7987)
  t133 = (v7997 + v6639)
  t134 = (v8065 ^ v8063)
  t135 = concat(0x0, (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x7b0d89571368e7, ((v8127 == 1) ? 0x1 : 0x0))
  t138 = concat(0x7b0d89571368e7, (((v8127 == 1) ? 0x1 : 0x0) | (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0)))
  t139 = zext<?>(v8160)
  t140 = (v8177 - v8067)
  t141 = (v8187 + v8179)
  t142 = (v8189 * v8161)
  t143 = (v8067 + v8061)
  t144 = (v8201 + v8197)
  t145 = (v8388 ^ v8063)
  t146 = (v8409 - v8390)
  t147 = (v8419 + v8411)
  t148 = (v8421 * v8161)
  t149 = (v8390 + v8308)
  t150 = (v8433 + v8429)
  t151 = concat(0x0, (((~(v8460) & ~(v8464)) == 1) ? 0x1 : 0x0))
  t152 = (v8470 ^ v8063)
  t153 = (v8481 + v8472)
  t154 = (v8497 + v8489)
  t155 = (v8509 ^ v8063)
  t156 = (v8401 - v8511)
  t157 = (v8526 + v8518)
  t158 = (v8528 * v8161)
  t159 = (v8540 ^ v8063)
  t160 = (v8549 ^ v8063)
  t161 = (v8551 - v8542)
  t162 = (v8169 - v8542)
  t163 = (v8542 + v8061)
  t164 = (v8593 ^ v8063)
  t165 = (v8613 + v8595)
  t166 = (v8621 - v8511)
  t167 = (v8629 - v8536)
  t168 = (v8645 + v8637)
  t169 = (v8511 + v8308)
  t170 = (v8655 + v8536)
  t171 = (v8647 * v8468)
  t172 = (v8663 + v8682)
  t173 = (v8694 + v8569)
  t174 = (v8696 * v8110)
  t175 = (v8577 - v8704)
  t176 = (v8716 + v8708)
  t177 = (v8585 + v8704)
  t178 = (v8718 * v8146)
  t179 = (v8726 + v8734)
  t180 = (v8507 * v8468)
  t181 = (v9302 ^ v8063)
  t182 = (v9304 + v8308)
  t183 = (v9311 - v9284)
  t184 = (v9327 + v9319)
  t185 = (v9329 * v9337)
  t186 = (v9339 + v9284)
  t187 = zext<?>(v10041)
  t188 = zext<?>(v10044)
  t189 = (v10065 * v10045)
  t190 = (v10173 - v10180)
  t191 = (v10196 + v10188)
  t192 = zext<?>(v10405)
  t193 = concat(extract<63:8>(v10406), (extract<7:0>(v10039) & (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0)))
  t194 = (v10419 - v10250)
  t195 = zext<?>(v10430)
  t196 = (v10421 * v10431)
  t197 = (v10627 - v10250)
  t198 = (v10629 - v10444)
  t199 = (v10645 + v10637)
  t200 = zext<?>(v10844)
  t201 = concat(extract<63:8>(v10845), (extract<7:0>(v10408) & (((~(v8460) & ~(v8464)) == 1) ? 0x1 : 0x0)))
  t202 = (v10856 + v10250)
  t203 = (v10866 - v10858)
  t204 = zext<?>(v10877)
  t205 = (v10868 * v10878)
  t206 = (v11059 - v10250)
  t207 = (v11061 - v10444)
  t208 = (v11077 - v10880)
  t209 = (v11093 + v11085)
  t210 = (v10858 + v8243)
  t211 = (v11103 + v10880)
  t212 = (v11119 + v11111)
  t213 = zext<?>(v11185)
  t214 = concat(extract<63:8>(v11186), (extract<7:0>(v11183) ^ 0xc))
  t215 = concat(extract<63:8>(v11186), ((extract<7:0>(v11183) ^ 0xc) + 0xd9))
  t216 = (v11284 | v11286)
  t217 = (v11276 * v11304)
  t218 = (v11327 & v11323)
  t219 = (v11329 + v11329)
  t220 = (v11323 + v11325)
  t221 = (v11344 - v11336)
  t222 = (v11364 & v11362)
  t223 = (v11352 & v11362)
  t224 = (v11380 >> 0x26)
  t225 = (v11325 >> 0x25)
  t226 = zext<?>(v11396)
  t227 = (v11354 & v11362)
  t228 = concat(0x0, (((~(v11422) & ~(v11426)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v11430)
  t230 = zext<?>(v11446)
  t231 = zext<?>(v11455)
  t232 = zext<?>(v11464)
  t233 = (v11465 << 0x26)
  t234 = (v11473 | v11406)
  t235 = zext<?>(v11496)
  t236 = concat(extract<63:8>(v11497), ~(extract<7:0>(v11183)))
  t237 = (v11501 - v11480)
  t238 = concat(extract<63:8>(v11431), ((v8127 == 1) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v11497), (~(extract<7:0>(v11183)) | ((v8127 == 1) ? 0x1 : 0x0)))
  t240 = concat(0xffdbffc7ff7feb, (0x1 | ((v8127 == 1) ? 0x1 : 0x0)))
  t241 = concat(0xffdbffc7ff7feb, ((0x1 | ((v8127 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v11183)) | ((v8127 == 1) ? 0x1 : 0x0))))
  t242 = zext<?>(v11544)
  t243 = (v11547 | v11545)
  t244 = (v11503 * v11549)
  t245 = (v11556 + v11480)
  t246 = (v11579 - v11480)
  t247 = (v11581 * v11549)
  t248 = (v11589 + v11480)
  t249 = (v11545 | v11612)
  t250 = (v11847 * v11549)
  t251 = (v11304 | v11246)
  t252 = (v11889 * v11878)
  t253 = (v11897 + v11887)
  t254 = (v11920 ^ v11183)
  t255 = (v11929 - v11922)
  t256 = (v11939 + v11931)
  t257 = (v11949 + v11922)
  t258 = (v11941 * v11549)
  t259 = (v11951 + v12001)
  t260 = (v12350 & 0xffffffffffffff00)
  t261 = (v12366 * v12359)
  t262 = (v12368 - v12348)
  t263 = (v12372 * v12380)
  t264 = (v12359 - v12348)
  t265 = (v12348 + v12382)
  t266 = (v12386 - v12382)
  t267 = (v12439 * v11549)
  t268 = (v12474 * v10431)
  t269 = (v12482 + v12472)
  t270 = (v12494 - v12486)
  t271 = (v12504 + v12496)
  t272 = (v12518 - v12486)
  t273 = (v12528 * v12380)
  t274 = (v11052 - v12486)
  t275 = (v12548 - v12536)
  t276 = (v12564 + v12556)
  t277 = (v12486 + v8243)
  t278 = (v12582 + v12536)
  t279 = (v12602 + v12594)
  t280 = (v12647 * v10045)
  t281 = -(v12655)
  t282 = (v12667 + v12659)
  t283 = (v12681 + v12689)
  t284 = (v12691 * v11612)
  t285 = (v12681 - v12693)
  t286 = (v12705 + v12697)
  t287 = (v12707 * v12380)
  t288 = (v12697 - v12715)
  t289 = (v12719 + v12689)
  t290 = (v12739 + v12655)
  t291 = (v12755 + v12693)
  t292 = (v12763 + v12715)
  t293 = (v12787 + v12779)
  t294 = (v12789 + v12246)
  t295 = (v12971 * v12969)
  t296 = (v12977 >> 0x20)
  t297 = (v12986 >> 0x3c)
  t298 = (v12979 >> (zext<64>(extract<7:0>(v12988)) & 0x3f))
  t299 = (v12995 ^ v12973)
  t300 = (v13004 * v12969)
  t301 = (v13011 ^ v12965)
  t302 = (v12967 << 0x30)
  t303 = (v13022 | v12861)
  t304 = (v13036 * v13015)
  t305 = -(v13038)
  t306 = (v13054 * v13015)
  t307 = (v13060 ^ v12965)
  t308 = (v13062 ^ v13056)
  t309 = (v13076 * v13015)
  t310 = (v13082 - v13078)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v3390)
  t396 = extract<55:48>(v3390)
  t397 = extract<47:40>(v3390)
  t398 = extract<39:32>(v3390)
  t399 = extract<31:24>(v3390)
  t400 = extract<23:16>(v3390)
  t401 = extract<15:8>(v3390)
  t402 = extract<63:56>(v3426)
  t403 = extract<55:48>(v3426)
  t404 = extract<47:40>(v3426)
  t405 = extract<39:32>(v3426)
  t406 = extract<31:24>(v3426)
  t407 = extract<23:16>(v3426)
  t408 = extract<15:8>(v3426)
  t409 = extract<63:56>(v3452)
  t410 = extract<55:48>(v3452)
  t411 = extract<47:40>(v3452)
  t412 = extract<39:32>(v3452)
  t413 = extract<31:24>(v3452)
  t414 = extract<23:16>(v3452)
  t415 = extract<15:8>(v3452)
  t416 = extract<63:56>(v3480)
  t417 = extract<55:48>(v3480)
  t418 = extract<47:40>(v3480)
  t419 = extract<39:32>(v3480)
  t420 = extract<31:24>(v3480)
  t421 = extract<23:16>(v3480)
  t422 = extract<15:8>(v3480)
  t423 = extract<63:56>(v3493)
  t424 = extract<55:48>(v3493)
  t425 = extract<47:40>(v3493)
  t426 = extract<39:32>(v3493)
  t427 = extract<31:24>(v3493)
  t428 = extract<23:16>(v3493)
  t429 = extract<15:8>(v3493)
  t430 = extract<63:56>(v3506)
  t431 = extract<55:48>(v3506)
  t432 = extract<47:40>(v3506)
  t433 = extract<39:32>(v3506)
  t434 = extract<31:24>(v3506)
  t435 = extract<23:16>(v3506)
  t436 = extract<15:8>(v3506)
  t437 = extract<63:56>(v5261)
  t438 = extract<55:48>(v5261)
  t439 = extract<47:40>(v5261)
  t440 = extract<39:32>(v5261)
  t441 = extract<31:24>(v5261)
  t442 = extract<23:16>(v5261)
  t443 = extract<15:8>(v5261)
  t444 = (v5356 - v5363)
  t445 = (extract<31:0>(v5380) & extract<31:0>(v5303))
  t446 = extract<63:56>(v5425)
  t447 = extract<55:48>(v5425)
  t448 = extract<47:40>(v5425)
  t449 = extract<39:32>(v5425)
  t450 = extract<31:24>(v5424)
  t451 = extract<23:16>(v5424)
  t452 = extract<15:8>(v5424)
  t453 = extract<63:56>(v6639)
  t454 = extract<55:48>(v6639)
  t455 = extract<47:40>(v6639)
  t456 = extract<39:32>(v6639)
  t457 = extract<31:24>(v6639)
  t458 = extract<23:16>(v6639)
  t459 = extract<15:8>(v6639)
  t460 = (extract<31:0>(v6724) & 0x12fa416)
  t461 = (v6706 - v6699)
  t462 = (extract<31:0>(v6763) | v6731)
  t463 = (v6741 - 0x28d66973)
  t464 = extract<31:0>(v6715)
  t465 = (v6798 + zext<?>(v6792))
  t466 = (v6801 - v6782)
  t467 = (v6810 + 0x897d20b)
  t468 = (extract<31:0>(v6875) & extract<31:0>(v6715))
  t469 = extract<63:56>(v6892)
  t470 = extract<55:48>(v6892)
  t471 = extract<47:40>(v6892)
  t472 = extract<39:32>(v6892)
  t473 = extract<31:24>(v6892)
  t474 = extract<23:16>(v6892)
  t475 = extract<15:8>(v6892)
  t476 = (v6979 - v6972)
  t477 = ((extract<31:0>(v6995) + extract<31:0>(v6986)) + zext<?>(v7004))
  t478 = (v6979 - v7019)
  t479 = (v7010 - (v6882 + zext<?>(v7028)))
  t480 = extract<63:56>(v7318)
  t481 = extract<55:48>(v7318)
  t482 = extract<47:40>(v7318)
  t483 = extract<39:32>(v7318)
  t484 = extract<31:24>(v7318)
  t485 = extract<23:16>(v7318)
  t486 = extract<15:8>(v7318)
  t487 = extract<63:56>(v7190)
  t488 = extract<55:48>(v7190)
  t489 = extract<47:40>(v7190)
  t490 = extract<39:32>(v7190)
  t491 = extract<31:24>(v7190)
  t492 = extract<23:16>(v7190)
  t493 = extract<15:8>(v7190)
  t494 = extract<63:56>(v7132)
  t495 = extract<55:48>(v7132)
  t496 = extract<47:40>(v7132)
  t497 = extract<39:32>(v7132)
  t498 = extract<31:24>(v7132)
  t499 = extract<23:16>(v7132)
  t500 = extract<15:8>(v7132)
  t501 = extract<63:56>(v7434)
  t502 = extract<55:48>(v7434)
  t503 = extract<47:40>(v7434)
  t504 = extract<39:32>(v7434)
  t505 = extract<31:24>(v7434)
  t506 = extract<23:16>(v7434)
  t507 = extract<15:8>(v7434)
  t508 = extract<63:56>(v7715)
  t509 = extract<55:48>(v7715)
  t510 = extract<47:40>(v7715)
  t511 = extract<39:32>(v7715)
  t512 = extract<31:24>(v7715)
  t513 = extract<23:16>(v7715)
  t514 = extract<15:8>(v7715)
  t515 = extract<63:56>(v7822)
  t516 = extract<55:48>(v7822)
  t517 = extract<47:40>(v7822)
  t518 = extract<39:32>(v7822)
  t519 = extract<31:24>(v7822)
  t520 = extract<23:16>(v7822)
  t521 = extract<15:8>(v7822)
  t522 = extract<63:56>(v8021)
  t523 = extract<55:48>(v8021)
  t524 = extract<47:40>(v8021)
  t525 = extract<39:32>(v8021)
  t526 = extract<31:24>(v8021)
  t527 = extract<23:16>(v8021)
  t528 = extract<15:8>(v8021)
  t529 = (v8063 - v8074)
  t530 = (v8063 - v8093)
  t531 = (v8063 - v8123)
  t532 = (((v8127 == 1) ? 0x1 : 0x0) | (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0))
  t533 = zext<?>(v8159)
  t534 = extract<63:56>(v8243)
  t535 = extract<55:48>(v8243)
  t536 = extract<47:40>(v8243)
  t537 = extract<39:32>(v8243)
  t538 = extract<31:24>(v8243)
  t539 = extract<23:16>(v8243)
  t540 = extract<15:8>(v8243)
  t541 = extract<63:56>(v8256)
  t542 = extract<55:48>(v8256)
  t543 = extract<47:40>(v8256)
  t544 = extract<39:32>(v8256)
  t545 = extract<31:24>(v8256)
  t546 = extract<23:16>(v8256)
  t547 = extract<15:8>(v8256)
  t548 = extract<63:56>(v8269)
  t549 = extract<55:48>(v8269)
  t550 = extract<47:40>(v8269)
  t551 = extract<39:32>(v8269)
  t552 = extract<31:24>(v8269)
  t553 = extract<23:16>(v8269)
  t554 = extract<15:8>(v8269)
  t555 = extract<63:56>(v8295)
  t556 = extract<55:48>(v8295)
  t557 = extract<47:40>(v8295)
  t558 = extract<39:32>(v8295)
  t559 = extract<31:24>(v8295)
  t560 = extract<23:16>(v8295)
  t561 = extract<15:8>(v8295)
  t562 = extract<63:56>(v8310)
  t563 = extract<55:48>(v8310)
  t564 = extract<47:40>(v8310)
  t565 = extract<39:32>(v8310)
  t566 = extract<31:24>(v8310)
  t567 = extract<23:16>(v8310)
  t568 = extract<15:8>(v8310)
  t569 = extract<63:56>(v8325)
  t570 = extract<55:48>(v8325)
  t571 = extract<47:40>(v8325)
  t572 = extract<39:32>(v8325)
  t573 = extract<31:24>(v8325)
  t574 = extract<23:16>(v8325)
  t575 = extract<15:8>(v8325)
  t576 = extract<63:56>(v8338)
  t577 = extract<55:48>(v8338)
  t578 = extract<47:40>(v8338)
  t579 = extract<39:32>(v8338)
  t580 = extract<31:24>(v8338)
  t581 = extract<23:16>(v8338)
  t582 = extract<15:8>(v8338)
  t583 = extract<63:56>(v8351)
  t584 = extract<55:48>(v8351)
  t585 = extract<47:40>(v8351)
  t586 = extract<39:32>(v8351)
  t587 = extract<31:24>(v8351)
  t588 = extract<23:16>(v8351)
  t589 = extract<15:8>(v8351)
  t590 = (v8063 - v8449)
  t591 = extract<63:56>(v8063)
  t592 = extract<55:48>(v8063)
  t593 = extract<47:40>(v8063)
  t594 = extract<39:32>(v8063)
  t595 = extract<31:24>(v8063)
  t596 = extract<23:16>(v8063)
  t597 = extract<15:8>(v8063)
  t598 = extract<63:56>(v8830)
  t599 = extract<55:48>(v8830)
  t600 = extract<47:40>(v8830)
  t601 = extract<39:32>(v8830)
  t602 = extract<31:24>(v8830)
  t603 = extract<23:16>(v8830)
  t604 = extract<15:8>(v8830)
  t605 = extract<63:56>(v9343)
  t606 = extract<55:48>(v9343)
  t607 = extract<47:40>(v9343)
  t608 = extract<39:32>(v9343)
  t609 = extract<31:24>(v9343)
  t610 = extract<23:16>(v9343)
  t611 = extract<15:8>(v9343)
  t612 = extract<31:0>(v10039)
  t613 = (v10041 & extract<31:0>(v9337))
  t614 = extract<63:56>(v10045)
  t615 = extract<55:48>(v10045)
  t616 = extract<47:40>(v10045)
  t617 = extract<39:32>(v10045)
  t618 = extract<31:24>(v10044)
  t619 = extract<23:16>(v10044)
  t620 = extract<15:8>(v10044)
  t621 = (extract<7:0>(v10039) & (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0))
  t622 = zext<?>(v10429)
  t623 = extract<63:56>(v10431)
  t624 = extract<55:48>(v10431)
  t625 = extract<47:40>(v10431)
  t626 = extract<39:32>(v10431)
  t627 = extract<31:24>(v10430)
  t628 = extract<23:16>(v10430)
  t629 = extract<15:8>(v10430)
  t630 = extract<31:0>(v10408)
  t631 = (extract<7:0>(v10408) & (((~(v8460) & ~(v8464)) == 1) ? 0x1 : 0x0))
  t632 = zext<?>(v10876)
  t633 = extract<63:56>(v10878)
  t634 = extract<55:48>(v10878)
  t635 = extract<47:40>(v10878)
  t636 = extract<39:32>(v10878)
  t637 = extract<31:24>(v10877)
  t638 = extract<23:16>(v10877)
  t639 = extract<15:8>(v10877)
  t640 = extract<63:56>(v11146)
  t641 = extract<55:48>(v11146)
  t642 = extract<47:40>(v11146)
  t643 = extract<39:32>(v11146)
  t644 = extract<31:24>(v11146)
  t645 = extract<23:16>(v11146)
  t646 = extract<15:8>(v11146)
  t647 = extract<31:0>(v11183)
  t648 = extract<63:56>(v11246)
  t649 = extract<55:48>(v11246)
  t650 = extract<47:40>(v11246)
  t651 = extract<39:32>(v11246)
  t652 = (extract<31:0>(v11389) & 0x66d920)
  t653 = (v11406 - v11373)
  t654 = (extract<31:0>(v11428) | v11396)
  t655 = (v11373 - v11366)
  t656 = (extract<31:0>(v11382) + zext<?>(v11440))
  t657 = (v11446 - v11430)
  t658 = (v11455 + 0x2336c90)
  t659 = ((0x1 | ((v8127 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v11183)) | ((v8127 == 1) ? 0x1 : 0x0)))
  t660 = zext<?>(v11543)
  t661 = extract<63:56>(v11560)
  t662 = extract<55:48>(v11560)
  t663 = extract<47:40>(v11560)
  t664 = extract<39:32>(v11560)
  t665 = extract<31:24>(v11560)
  t666 = extract<23:16>(v11560)
  t667 = extract<15:8>(v11560)
  t668 = extract<63:56>(v11593)
  t669 = extract<55:48>(v11593)
  t670 = extract<47:40>(v11593)
  t671 = extract<39:32>(v11593)
  t672 = extract<31:24>(v11593)
  t673 = extract<23:16>(v11593)
  t674 = extract<15:8>(v11593)
  t675 = extract<63:56>(v11612)
  t676 = extract<55:48>(v11612)
  t677 = extract<47:40>(v11612)
  t678 = extract<39:32>(v11612)
  t679 = extract<63:56>(v11859)
  t680 = extract<55:48>(v11859)
  t681 = extract<47:40>(v11859)
  t682 = extract<39:32>(v11859)
  t683 = extract<31:24>(v11859)
  t684 = extract<23:16>(v11859)
  t685 = extract<15:8>(v11859)
  t686 = extract<63:56>(v11901)
  t687 = extract<55:48>(v11901)
  t688 = extract<47:40>(v11901)
  t689 = extract<39:32>(v11901)
  t690 = extract<31:24>(v11901)
  t691 = extract<23:16>(v11901)
  t692 = extract<15:8>(v11901)
  t693 = extract<63:56>(v12246)
  t694 = extract<55:48>(v12246)
  t695 = extract<47:40>(v12246)
  t696 = extract<39:32>(v12246)
  t697 = extract<31:24>(v12246)
  t698 = extract<23:16>(v12246)
  t699 = extract<15:8>(v12246)
  t700 = extract<63:56>(v11315)
  t701 = extract<55:48>(v11315)
  t702 = extract<47:40>(v11315)
  t703 = extract<39:32>(v11315)
  t704 = extract<31:24>(v11315)
  t705 = extract<23:16>(v11315)
  t706 = extract<15:8>(v11315)
  t707 = extract<63:56>(v12270)
  t708 = extract<55:48>(v12270)
  t709 = extract<47:40>(v12270)
  t710 = extract<39:32>(v12270)
  t711 = extract<31:24>(v12270)
  t712 = extract<23:16>(v12270)
  t713 = extract<15:8>(v12270)
  t714 = extract<63:56>(v12283)
  t715 = extract<55:48>(v12283)
  t716 = extract<47:40>(v12283)
  t717 = extract<39:32>(v12283)
  t718 = extract<31:24>(v12283)
  t719 = extract<23:16>(v12283)
  t720 = extract<15:8>(v12283)
  t721 = extract<63:56>(v12309)
  t722 = extract<55:48>(v12309)
  t723 = extract<47:40>(v12309)
  t724 = extract<39:32>(v12309)
  t725 = extract<31:24>(v12309)
  t726 = extract<23:16>(v12309)
  t727 = extract<15:8>(v12309)
  t728 = extract<63:56>(v12322)
  t729 = extract<55:48>(v12322)
  t730 = extract<47:40>(v12322)
  t731 = extract<39:32>(v12322)
  t732 = extract<31:24>(v12322)
  t733 = extract<23:16>(v12322)
  t734 = extract<15:8>(v12322)
  t735 = extract<63:56>(v12005)
  t736 = extract<55:48>(v12005)
  t737 = extract<47:40>(v12005)
  t738 = extract<39:32>(v12005)
  t739 = extract<31:24>(v12005)
  t740 = extract<23:16>(v12005)
  t741 = extract<15:8>(v12005)
  t742 = extract<63:56>(v12416)
  t743 = extract<55:48>(v12416)
  t744 = extract<47:40>(v12416)
  t745 = extract<39:32>(v12416)
  t746 = extract<31:24>(v12416)
  t747 = extract<23:16>(v12416)
  t748 = extract<15:8>(v12416)
  t749 = extract<63:56>(v12451)
  t750 = extract<55:48>(v12451)
  t751 = extract<47:40>(v12451)
  t752 = extract<39:32>(v12451)
  t753 = extract<31:24>(v12451)
  t754 = extract<23:16>(v12451)
  t755 = extract<15:8>(v12451)
  t756 = extract<63:56>(v12612)
  t757 = extract<55:48>(v12612)
  t758 = extract<47:40>(v12612)
  t759 = extract<39:32>(v12612)
  t760 = extract<31:24>(v12612)
  t761 = extract<23:16>(v12612)
  t762 = extract<15:8>(v12612)
  t763 = extract<63:56>(v12851)
  t764 = extract<55:48>(v12851)
  t765 = extract<47:40>(v12851)
  t766 = extract<39:32>(v12851)
  t767 = extract<31:24>(v12851)
  t768 = extract<23:16>(v12851)
  t769 = extract<15:8>(v12851)
  t770 = extract<63:56>(v12881)
  t771 = extract<55:48>(v12881)
  t772 = extract<47:40>(v12881)
  t773 = extract<39:32>(v12881)
  t774 = extract<31:24>(v12881)
  t775 = extract<23:16>(v12881)
  t776 = extract<15:8>(v12881)
  t777 = extract<7:0>(v13029)
  t778 = (0x2 * extract<7:0>(v13029))
  t779 = (0x3 * extract<7:0>(v13029))
  t780 = (0x4 * extract<7:0>(v13029))
  t781 = (0x5 * extract<7:0>(v13029))
  t782 = (0x6 * extract<7:0>(v13029))
  t783 = (0x7 * extract<7:0>(v13029))
  t784 = (0x8 * extract<7:0>(v13029))
  t785 = (0x9 * extract<7:0>(v13029))
  t786 = (0xa * extract<7:0>(v13029))
  t787 = (0xb * extract<7:0>(v13029))
  t788 = (0xc * extract<7:0>(v13029))
  t789 = (0xd * extract<7:0>(v13029))
  t790 = (0xe * extract<7:0>(v13029))
  t791 = (0xf * extract<7:0>(v13029))
  t792 = (0x10 * extract<7:0>(v13029))
  t793 = (0x11 * extract<7:0>(v13029))
  t794 = (0x12 * extract<7:0>(v13029))
  t795 = (0x13 * extract<7:0>(v13029))
  t796 = (0x14 * extract<7:0>(v13029))
  t797 = (0x15 * extract<7:0>(v13029))
  t798 = (0x16 * extract<7:0>(v13029))
  t799 = (0x17 * extract<7:0>(v13029))
  t800 = (0x18 * extract<7:0>(v13029))
  t801 = (0x19 * extract<7:0>(v13029))
  t802 = (0x1a * extract<7:0>(v13029))
  t803 = (0x1b * extract<7:0>(v13029))
  t804 = (0x1c * extract<7:0>(v13029))
  t805 = (0x1d * extract<7:0>(v13029))
  t806 = (0x1e * extract<7:0>(v13029))
  t807 = (0x1f * extract<7:0>(v13029))
  t808 = (0x20 * extract<7:0>(v13029))
  t809 = (0x21 * extract<7:0>(v13029))
  t810 = (0x22 * extract<7:0>(v13029))
  t811 = (0x23 * extract<7:0>(v13029))
  t812 = (0x24 * extract<7:0>(v13029))
  t813 = (0x25 * extract<7:0>(v13029))
  t814 = (0x26 * extract<7:0>(v13029))
  t815 = (0x27 * extract<7:0>(v13029))
  t816 = (0x28 * extract<7:0>(v13029))
  t817 = (0x29 * extract<7:0>(v13029))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428c9ac2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d73eab: mov rbp, rsp
    rbp = v2770;

    // 0x141d73eb5: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141d73ec4: mov rdx, rax
    rdx = v2794;

    // 0x141d73ec7: sub rdx, r13
    rdx = v2796;

    // 0x141d73ed4: mov r8, r13
    r8 = v2792;

    // 0x141d73ed7: xor r8, rdi
    r8 = v2806;

    // 0x141d73ede: mov rcx, r8
    rcx = v2817;

    // 0x141d73ee5: mov rsi, r8
    rsi = v2817;

    // 0x141d73efc: mov r9, r13
    r9 = v2792;

    // 0x141d73eff: xor r9, r8
    r9 = v2853;

    // 0x141d73f06: mov rcx, r9
    rcx = v2864;

    // 0x141d73f0d: mov r10, r9
    r10 = v2864;

    // 0x141d73f48: mov r8, r13
    r8 = v2792;

    // 0x141d73f4b: xor r8, rsi
    r8 = v2944;

    // 0x141d73f52: mov rcx, r8
    rcx = v2955;

    // 0x141d73f59: mov r9, r8
    r9 = v2955;

    // 0x141d73f8d: or rcx, rdi
    rcx = v2924;

    // 0x141d73f9e: mov r8, r13
    r8 = v2792;

    // 0x141d73fa1: xor r8, rdi
    r8 = v3058;

    // 0x141d73fa8: mov rcx, r8
    rcx = v3069;

    // 0x141d73faf: mov r9, r8
    r9 = v3069;

    // 0x141d73fb9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141d73fef: imul rdx, rcx
    rdx = v2798;

    // 0x141d73ff3: mov r14, rcx
    r14 = v3152;

    // 0x141d7401e: mov r15, rsi
    r15 = v3207;

    // 0x141d7402f: mov r8, r13
    r8 = v2792;

    // 0x141d74032: xor r8, rsi
    r8 = v3222;

    // 0x141d74039: mov rcx, r8
    rcx = v3233;

    // 0x141d74040: mov rdi, r8
    rdi = v3233;

    // 0x141d74054: mov r10, r13
    r10 = v2792;

    // 0x141d74057: xor r10, r9
    r10 = v3262;

    // 0x141d7405e: mov rcx, r10
    rcx = v3273;

    // 0x141d74065: mov r11, r10
    r11 = v3273;

    // 0x141d7409b: mov rsi, rcx
    rsi = v3351;

    // 0x141d7409e: sub rsi, r13
    rsi = v3353;

    // 0x141d740a4: lea rdi, [rdx + r13]
    rdi = v3159;

    // 0x141d740bd: add rdx, qword ptr [r12 + 0x50]
    rdx = t1;

    // 0x141d740cd: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141d740d8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141d740ed: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141d740fc: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141d74104: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141d74113: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141d74122: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141d7412e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141d74183: mov r8, r9
    r8 = v3465;

    // 0x141d7418a: mov rdi, r9
    rdi = v3465;

    // 0x141d741b8: mov rcx, rax
    rcx = v3657;

    // 0x141d741cb: imul rsi, r14
    rsi = v3677;

    // 0x141d7421f: mov r11, r12
    r11 = v3646;

    // 0x141d74222: xor r11, rdi
    r11 = v3767;

    // 0x141d74229: mov rcx, r11
    rcx = v3778;

    // 0x141d74230: mov rax, r11
    rax = v3778;

    // 0x141d74244: mov r15, r12
    r15 = v3646;

    // 0x141d74247: xor r15, r14
    r15 = v3807;

    // 0x141d7424e: mov rcx, r15
    rcx = v3818;

    // 0x141d74255: mov rdx, r15
    rdx = v3818;

    // 0x141d7428e: mov r11, r12
    r11 = v3646;

    // 0x141d74291: xor r11, rax
    r11 = v3885;

    // 0x141d74298: mov rcx, r11
    rcx = v3907;

    // 0x141d7429f: mov r14, r11
    r14 = v3907;

    // 0x141d742cb: or rcx, rdi
    rcx = v3878;

    // 0x141d742db: xor r12, rdi
    r12 = v3994;

    // 0x141d742e2: mov rcx, r12
    rcx = v4003;

    // 0x141d742e9: mov r14, r12
    r14 = v4003;

    // 0x141d7431c: sub r10, r8
    r10 = v4082;

    // 0x141d7432c: imul rbx, rcx
    rbx = v3759;

    // 0x141d7433a: add r9, r8
    r9 = v4128;

    // 0x141d74342: add r9, rax
    r9 = v4136;

    // 0x141d74349: mov rsi, r13
    rsi = v2792;

    // 0x141d7435a: mov rax, rsi
    rax = v4169;

    // 0x141d74360: mov r8, rax
    r8 = v4180;

    // 0x141d74379: mov rax, r13
    rax = v2792;

    // 0x141d74395: mov rsi, rax
    rsi = v4240;

    // 0x141d743ac: add rsi, r8
    rsi = v4185;

    // 0x141d743b1: mov r11, rdx
    r11 = v4283;

    // 0x141d743dc: mov rdx, rsi
    rdx = v4275;

    // 0x141d743e3: mov r9, rsi
    r9 = v4275;

    // 0x141d74431: mov rcx, rsi
    rcx = v4275;

    // 0x141d74441: mov r11, rsi
    r11 = v4275;

    // 0x141d744c2: mov rdi, rsi
    rdi = v4275;

    // 0x141d744c9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4283;

    // 0x141d7451f: btr r8, 0x3f
    r8 = v4718;

    // 0x141d74524: or r8, rax
    r8 = v4887;

    // 0x141d7452b: mov rax, qword ptr [rbp - 0x98]
    rax = v3467;

    // 0x141d74532: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4257;

    // 0x141d74553: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3098;

    // 0x141d7455d: mov r11, qword ptr [rbp - 0x28]
    r11 = v3207;

    // 0x141d74565: sub rcx, rdx
    rcx = v4948;

    // 0x141d74575: add rdx, rax
    rdx = v4911;

    // 0x141d7458a: add rax, rsi
    rax = v4990;

    // 0x141d7459e: mov r9, qword ptr [rbp - 0x70]
    r9 = v3493;

    // 0x141d745a2: mov rsi, r9
    rsi = v5023;

    // 0x141d745a5: xor rsi, rdx
    rsi = t2;

    // 0x141d745a8: imul rsi, rdx
    rsi = t3;

    // 0x141d745ac: mov rcx, rsi
    rcx = v5034;

    // 0x141d745af: shr rcx, 0x3c
    rcx = t4;

    // 0x141d745b3: mov rax, rsi
    rax = v5034;

    // 0x141d745b6: shr rax, 0x20
    rax = t5;

    // 0x141d745ba: shr rax, cl
    rax = t6;

    // 0x141d745c7: mov r8, r9
    r8 = v5023;

    // 0x141d745ca: mov r10, r9
    r10 = v5023;

    // 0x141d745cd: xor r8, rdi
    r8 = t7;

    // 0x141d745d0: imul r8, rdi
    r8 = t8;

    // 0x141d745d4: mov rcx, r8
    rcx = v5076;

    // 0x141d745d7: shr rcx, 0x3c
    rcx = t9;

    // 0x141d745db: mov r9, r8
    r9 = v5076;

    // 0x141d745de: shr r9, 0x20
    r9 = t10;

    // 0x141d745e2: shr r9, cl
    r9 = t11;

    // 0x141d745e5: xor rax, rsi
    rax = t12;

    // 0x141d745e8: imul rax, rdx
    rax = t13;

    // 0x141d745ec: xor r9, r8
    r9 = t14;

    // 0x141d745ef: imul r9, rdi
    r9 = t15;

    // 0x141d745fd: mov rdi, r10
    rdi = v5067;

    // 0x141d74600: xor rdi, rsi
    rdi = t16;

    // 0x141d74603: imul rdi, rsi
    rdi = t17;

    // 0x141d74607: mov rcx, rdi
    rcx = v5138;

    // 0x141d7460a: shr rcx, 0x3c
    rcx = t18;

    // 0x141d7460e: mov rdx, rdi
    rdx = v5138;

    // 0x141d74611: shr rdx, 0x20
    rdx = t19;

    // 0x141d74615: shr rdx, cl
    rdx = t20;

    // 0x141d74618: xor rdx, rdi
    rdx = t21;

    // 0x141d7461b: imul rdx, rsi
    rdx = t22;

    // 0x141d7461f: xor rdx, rax
    rdx = t23;

    // 0x141d7462c: mov rdi, r10
    rdi = v5067;

    // 0x141d7462f: xor rdi, rsi
    rdi = t24;

    // 0x141d74632: imul rdi, rsi
    rdi = t25;

    // 0x141d74636: mov rcx, rdi
    rcx = v5196;

    // 0x141d74639: shr rcx, 0x3c
    rcx = t26;

    // 0x141d7463d: mov r8, rdi
    r8 = v5196;

    // 0x141d74640: shr r8, 0x20
    r8 = t27;

    // 0x141d74644: shr r8, cl
    r8 = t28;

    // 0x141d74651: xor rcx, rdx
    rcx = t29;

    // 0x141d74654: xor r8, rdi
    r8 = t30;

    // 0x141d74657: imul r8, rsi
    r8 = t31;

    // 0x141d7465b: xor r8, rax
    r8 = t32;

    // 0x141d74668: xor rdi, r8
    rdi = t33;

    // 0x141d7466b: xor r9, rax
    r9 = t34;

    // 0x141d7467c: add rdx, r9
    rdx = t35;

    // 0x141d74681: or rdi, rcx
    rdi = t36;

    // 0x141d74684: sete sil
    rsi = t37;

    // 0x141d74692: mov r8, r10
    r8 = v5067;

    // 0x141d74695: xor r8, rdi
    r8 = t38;

    // 0x141d74698: imul r8, rdi
    r8 = t39;

    // 0x141d7469c: mov rcx, r8
    rcx = v5316;

    // 0x141d7469f: shr rcx, 0x3c
    rcx = t40;

    // 0x141d746a3: mov r9, r8
    r9 = v5316;

    // 0x141d746a6: shr r9, 0x20
    r9 = t41;

    // 0x141d746aa: shr r9, cl
    r9 = t42;

    // 0x141d746ad: xor r9, r8
    r9 = t43;

    // 0x141d746b0: imul r9, rdi
    r9 = t44;

    // 0x141d746b4: xor r9, rax
    r9 = t45;

    // 0x141d746c7: sete r8b
    r8 = t46;

    // 0x141d746d5: mov r10, qword ptr [rbp - 0x80]
    r10 = v2792;

    // 0x141d746d9: mov rdi, r10
    rdi = v5384;

    // 0x141d746dc: xor rdi, rax
    rdi = v5382;

    // 0x141d746e3: mov rcx, rdi
    rcx = v5395;

    // 0x141d746ea: mov r9, rdi
    r9 = v5395;

    // 0x141d746f4: and r8d, esi
    r8 = t47;

    // 0x141d7470a: imul rdx, r8
    rdx = t48;

    // 0x141d7470e: mov rax, r9
    rax = v5454;

    // 0x141d74711: sub rax, rdx
    rax = t49;

    // 0x141d7471e: add rdi, rax
    rdi = t50;

    // 0x141d74721: imul rdi, qword ptr [rbp - 0x78]
    rdi = v5488;

    // 0x141d74726: add rdi, rdx
    rdi = t51;

    // 0x141d74733: mov r8, r10
    r8 = v5384;

    // 0x141d74736: xor r8, rsi
    r8 = v5508;

    // 0x141d7473d: mov rcx, r8
    rcx = v5519;

    // 0x141d74744: mov rax, r8
    rax = v5519;

    // 0x141d74758: mov r15, r10
    r15 = v5384;

    // 0x141d7475b: xor r10, r9
    r10 = v5548;

    // 0x141d74762: mov rcx, r10
    rcx = v5559;

    // 0x141d74769: mov rdx, r10
    rdx = v5559;

    // 0x141d74791: mov r12, rcx
    r12 = v5619;

    // 0x141d747a5: mov rsi, r15
    rsi = v5550;

    // 0x141d747a8: xor rsi, rax
    rsi = v5639;

    // 0x141d747af: mov rcx, rsi
    rcx = v5650;

    // 0x141d747b6: mov r8, rsi
    r8 = v5650;

    // 0x141d747f4: sub rsi, rdi
    rsi = t52;

    // 0x141d747fb: mov r10, rsi
    r10 = v5747;

    // 0x141d747fe: mov rax, r12
    rax = v5626;

    // 0x141d74811: mov r8, r15
    r8 = v5550;

    // 0x141d74814: xor r8, rsi
    r8 = v5764;

    // 0x141d7481b: mov rcx, r8
    rcx = v5775;

    // 0x141d74822: mov r9, r8
    r9 = v5775;

    // 0x141d74829: shr r9, cl
    r9 = v5790;

    // 0x141d74852: mov r9, rax
    r9 = v5856;

    // 0x141d7485f: mov r8, r15
    r8 = v5550;

    // 0x141d74862: xor r8, rsi
    r8 = v5860;

    // 0x141d74869: mov rcx, r8
    rcx = v5871;

    // 0x141d74870: mov rax, r8
    rax = v5871;

    // 0x141d7488f: sub rax, rdi
    rax = t53;

    // 0x141d74892: mov r14, r10
    r14 = v5751;

    // 0x141d7489c: sub rax, r10
    rax = v5938;

    // 0x141d748a9: mov r8, qword ptr [rbp - 0x88]
    r8 = v3646;

    // 0x141d748b0: mov rsi, r8
    rsi = v5969;

    // 0x141d748b3: xor rsi, rdx
    rsi = v5967;

    // 0x141d748ba: mov rcx, rsi
    rcx = v5980;

    // 0x141d748c1: mov r11, rsi
    r11 = v5980;

    // 0x141d748d5: add r13, rax
    r13 = t54;

    // 0x141d748ea: sub r10, r12
    r10 = v6025;

    // 0x141d748ed: sub r10, rdi
    r10 = t55;

    // 0x141d748f0: mov rcx, r11
    rcx = v6002;

    // 0x141d74902: mov r11, qword ptr [rbp - 0x18]
    r11 = v3579;

    // 0x141d74919: mov rax, rcx
    rax = v6056;

    // 0x141d7491c: sub rax, rdi
    rax = t56;

    // 0x141d7491f: sub rax, r14
    rax = v6104;

    // 0x141d74922: sub rax, r13
    rax = v6112;

    // 0x141d74925: sub rax, r10
    rax = v6120;

    // 0x141d74932: add r14, rax
    r14 = t57;

    // 0x141d7493f: mov rsi, r8
    rsi = v5969;

    // 0x141d74942: mov r9, r8
    r9 = v5969;

    // 0x141d74945: xor rsi, r15
    rsi = v6146;

    // 0x141d7494c: mov rcx, rsi
    rcx = v6159;

    // 0x141d74953: mov rbx, rsi
    rbx = v6159;

    // 0x141d74967: mov rax, r9
    rax = v6150;

    // 0x141d7496a: xor rax, r8
    rax = v6188;

    // 0x141d74971: mov rcx, rax
    rcx = v6199;

    // 0x141d74978: mov rdx, rax
    rdx = v6199;

    // 0x141d74990: mov rax, qword ptr [rbp - 0x40]
    rax = v4064;

    // 0x141d749c2: mov r8, r9
    r8 = v6150;

    // 0x141d749c5: xor r8, rax
    r8 = v6307;

    // 0x141d749cc: mov rcx, r8
    rcx = v6318;

    // 0x141d749d3: mov r11, r8
    r11 = v6318;

    // 0x141d74a03: mov rbx, r9
    rbx = v6150;

    // 0x141d74a06: mov r15, r9
    r15 = v6150;

    // 0x141d74a09: xor rbx, r8
    rbx = v6384;

    // 0x141d74a10: mov rcx, rbx
    rcx = v6397;

    // 0x141d74a17: mov r11, rbx
    r11 = v6397;

    // 0x141d74a44: mov r9, rcx
    r9 = v6465;

    // 0x141d74a55: mov rsi, r15
    rsi = v6388;

    // 0x141d74a58: xor rsi, rax
    rsi = v6485;

    // 0x141d74a5f: mov rcx, rsi
    rcx = v6496;

    // 0x141d74a66: mov r8, rsi
    r8 = v6496;

    // 0x141d74a7a: sub r8, rdi
    r8 = t58;

    // 0x141d74a7d: sub r8, qword ptr [rbp - 0xa0]
    r8 = v6543;

    // 0x141d74a84: sub r8, r13
    r8 = v6551;

    // 0x141d74a87: sub r8, r10
    r8 = v6559;

    // 0x141d74a8a: sub r8, r14
    r8 = v6567;

    // 0x141d74a97: add rax, r8
    rax = t59;

    // 0x141d74a9a: add rdi, qword ptr [rbp - 0x90]
    rdi = t60;

    // 0x141d74aa1: add rdi, r12
    rdi = v6593;

    // 0x141d74aa4: add rdi, r10
    rdi = v6601;

    // 0x141d74aa7: add rdi, r14
    rdi = v6609;

    // 0x141d74ab4: add rcx, rdi
    rcx = t61;

    // 0x141d74abb: add rcx, rax
    rcx = v6627;

    // 0x141d74acc: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3452;

    // 0x141d74ad3: mov rax, rbx
    rax = v6660;

    // 0x141d74ad6: and rax, rdx
    rax = t62;

    // 0x141d74ad9: add rax, rax
    rax = t63;

    // 0x141d74adc: add rdx, rbx
    rdx = t64;

    // 0x141d74adf: mov rsi, rdx
    rsi = v6679;

    // 0x141d74ae2: sub rdx, rax
    rdx = t65;

    // 0x141d74aef: and rsi, rax
    rsi = t66;

    // 0x141d74af2: and rdx, rax
    rdx = t67;

    // 0x141d74af5: mov rax, rbx
    rax = v6660;

    // 0x141d74af8: shr rax, 0x24
    rax = t68;

    // 0x141d74afc: mov rdi, rbx
    rdi = v6660;

    // 0x141d74aff: shr rdi, 0x23
    rdi = t69;

    // 0x141d74b03: and edi, 0x12fa416
    rdi = t70;

    // 0x141d74b09: mov r8, rsi
    r8 = v6699;

    // 0x141d74b0c: shr r8, 3
    r8 = t71;

    // 0x141d74b16: seta r9b
    r9 = t72;

    // 0x141d74b24: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4148;

    // 0x141d74b28: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5002;

    // 0x141d74b33: or r9d, edi
    r9 = t73;

    // 0x141d74b3d: mov edi, eax
    rdi = t74;

    // 0x141d74b3f: adc edi, 0
    rdi = t75;

    // 0x141d74b42: sub edi, r9d
    rdi = t76;

    // 0x141d74b45: add edi, 0x897d20b
    rdi = t77;

    // 0x141d74b4b: shl rdi, 0x24
    rdi = t78;

    // 0x141d74b4f: or rdi, rdx
    rdi = t79;

    // 0x141d74b52: mov r15, qword ptr [rbp - 0x70]
    r15 = v3493;

    // 0x141d74b56: mov rdx, r15
    rdx = v6842;

    // 0x141d74b59: and rdx, rbx
    rdx = t80;

    // 0x141d74b5c: add rdx, rdx
    rdx = t81;

    // 0x141d74b5f: lea rsi, [r15 + rbx]
    rsi = t82;

    // 0x141d74b63: mov r13, rsi
    r13 = v6861;

    // 0x141d74b66: sub rsi, rdx
    rsi = t83;

    // 0x141d74b69: mov r11, r15
    r11 = v6842;

    // 0x141d74b6c: shr r11, 0x24
    r11 = t84;

    // 0x141d74b70: and r11d, eax
    r11 = t85;

    // 0x141d74b73: mov r8, qword ptr [rbp - 0x10]
    r8 = v5425;

    // 0x141d74b77: or r8, qword ptr [rbp - 0x78]
    r8 = t86;

    // 0x141d74b7f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3426;

    // 0x141d74b83: sub rdx, rdi
    rdx = t87;

    // 0x141d74b86: imul r8, rdx
    r8 = t88;

    // 0x141d74b8a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5902;

    // 0x141d74b8e: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5719;

    // 0x141d74b95: or rcx, r14
    rcx = v6926;

    // 0x141d74b9c: add rdi, r8
    rdi = t89;

    // 0x141d74b9f: mov r12, rbx
    r12 = v6660;

    // 0x141d74ba2: sub r12, rdi
    r12 = t90;

    // 0x141d74ba9: mov rax, r15
    rax = v6842;

    // 0x141d74bb6: and rax, rcx
    rax = t91;

    // 0x141d74bb9: and r13, rcx
    r13 = t92;

    // 0x141d74bbc: shr r15, 0x25
    r15 = t93;

    // 0x141d74bc0: mov r9, rbx
    r9 = v6660;

    // 0x141d74bc3: shr r9, 0x25
    r9 = t94;

    // 0x141d74bca: adc r9d, r15d
    r9 = t95;

    // 0x141d74bcd: and rsi, rcx
    rsi = t96;

    // 0x141d74bd3: sbb r9d, r11d
    r9 = t97;

    // 0x141d74bd6: shl r9, 0x25
    r9 = t98;

    // 0x141d74bda: or r9, rsi
    r9 = t99;

    // 0x141d74bdd: add r8, r12
    r8 = v6920;

    // 0x141d74be0: sub rdx, r8
    rdx = t100;

    // 0x141d74be3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3098;

    // 0x141d74bf7: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3549;

    // 0x141d74bfe: or r10, rsi
    r10 = v7095;

    // 0x141d74c01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6465;

    // 0x141d74c05: or rsi, qword ptr [rbp - 0x40]
    rsi = v6252;

    // 0x141d74c09: sub rbx, r9
    rbx = t101;

    // 0x141d74c0c: or r10, rsi
    r10 = v7097;

    // 0x141d74c0f: imul r10, rbx
    r10 = v7113;

    // 0x141d74c13: add r10, r9
    r10 = t102;

    // 0x141d74c16: sub r9, rdi
    r9 = t103;

    // 0x141d74c19: sub r9, r12
    r9 = v7140;

    // 0x141d74c1c: add r12, rdi
    r12 = v6946;

    // 0x141d74c1f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6085;

    // 0x141d74c2a: sub rdx, r9
    rdx = v7065;

    // 0x141d74c2d: add r12, r9
    r12 = v7156;

    // 0x141d74c34: add r12, rdx
    r12 = v7178;

    // 0x141d74c53: add r8, qword ptr [rbp - 0xf0]
    r8 = t104;

    // 0x141d74c5a: mov r9, qword ptr [rbp - 0x130]
    r9 = v2931;

    // 0x141d74c61: or r9, qword ptr [rbp - 0x128]
    r9 = v3029;

    // 0x141d74c68: mov r11, qword ptr [rbp - 0x118]
    r11 = v3135;

    // 0x141d74c6f: or r11, r9
    r11 = v7216;

    // 0x141d74c7f: or r14, rbx
    r14 = v7164;

    // 0x141d74c82: or r14, rsi
    r14 = v7106;

    // 0x141d74c85: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5902;

    // 0x141d74c89: or r11, rcx
    r11 = v7256;

    // 0x141d74c8c: or r11, r14
    r11 = v7249;

    // 0x141d74c93: add r9, r8
    r9 = v7272;

    // 0x141d74c96: mov rax, qword ptr [rbp - 0xb8]
    rax = v5838;

    // 0x141d74ca4: or rsi, rbx
    rsi = v7164;

    // 0x141d74cb5: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x141d74cbc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6639;

    // 0x141d74cd2: mov r12, rax
    r12 = v7316;

    // 0x141d74cdf: mov r10, qword ptr [rbp - 0x78]
    r10 = v3152;

    // 0x141d74ce3: mov r9, rcx
    r9 = v7256;

    // 0x141d74ce6: or r9, r10
    r9 = v7382;

    // 0x141d74ce9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5425;

    // 0x141d74ced: or r9, rcx
    r9 = t105;

    // 0x141d74cf0: or r9, r14
    r9 = v7395;

    // 0x141d74cf3: mov r8, qword ptr [rbp - 0x100]
    r8 = v3480;

    // 0x141d74cfa: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x141d74cfe: sub r8, rax
    r8 = v7409;

    // 0x141d74d01: imul r9, r8
    r9 = t106;

    // 0x141d74d09: or rdi, rsi
    rdi = v7425;

    // 0x141d74d0c: add r9, rax
    r9 = v7421;

    // 0x141d74d0f: mov r8, rax
    r8 = v7411;

    // 0x141d74d12: mov rax, qword ptr [rbp - 0x60]
    rax = v4889;

    // 0x141d74d19: imul r8, rdi
    r8 = v7446;

    // 0x141d74d30: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3493;

    // 0x141d74d34: mov r8, qword ptr [rbp - 0x110]
    r8 = v3439;

    // 0x141d74d3b: sub rdi, r8
    rdi = t107;

    // 0x141d74d42: add rdi, r8
    rdi = v7490;

    // 0x141d74d45: mov r11, rdi
    r11 = v7504;

    // 0x141d74d48: mov r14, qword ptr [rbp - 0x108]
    r14 = v3519;

    // 0x141d74d7b: or r14, rdi
    r14 = v7525;

    // 0x141d74d9b: or r8, r9
    r8 = v7558;

    // 0x141d74d9e: mov r9, qword ptr [rbp - 0x120]
    r9 = v3506;

    // 0x141d74da5: sub r9, r8
    r9 = t108;

    // 0x141d74da8: imul r9, qword ptr [rbp - 0x20]
    r9 = t109;

    // 0x141d74dad: add r9, r8
    r9 = t110;

    // 0x141d74dbe: sub rdx, r9
    rdx = t111;

    // 0x141d74dcb: add rdi, rdx
    rdi = t112;

    // 0x141d74dce: mov r14, qword ptr [rbp - 0x68]
    r14 = v6928;

    // 0x141d74dd6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3646;

    // 0x141d74ddd: sub rdx, r9
    rdx = t113;

    // 0x141d74de0: add r9, rdi
    r9 = v7644;

    // 0x141d74de3: sub rdx, rdi
    rdx = v7687;

    // 0x141d74dea: add rdx, r9
    rdx = v7695;

    // 0x141d74df5: mov rax, qword ptr [rbp - 0x58]
    rax = v5261;

    // 0x141d74df9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5454;

    // 0x141d74dfd: sub rsi, rax
    rsi = t114;

    // 0x141d74e0a: add rdx, rsi
    rdx = t115;

    // 0x141d74e0d: imul rdx, r10
    rdx = v7748;

    // 0x141d74e11: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6056;

    // 0x141d74e15: sub rsi, rax
    rsi = t116;

    // 0x141d74e18: sub rsi, rdx
    rsi = t117;

    // 0x141d74e1b: mov rdi, rsi
    rdi = v7770;

    // 0x141d74e28: add rsi, rdi
    rsi = t118;

    // 0x141d74e2b: add rax, qword ptr [rbp - 0x90]
    rax = t119;

    // 0x141d74e32: mov r11, qword ptr [rbp - 0x40]
    r11 = v6252;

    // 0x141d74e3a: add rax, rdx
    rax = t120;

    // 0x141d74e47: add rdx, rax
    rdx = t121;

    // 0x141d74e4a: add rdx, rsi
    rdx = v7814;

    // 0x141d74e5f: imul rdx, rcx
    rdx = t122;

    // 0x141d74e6d: imul rsi, rcx
    rsi = t123;

    // 0x141d74e7b: add rdi, rsi
    rdi = t124;

    // 0x141d74e7e: imul rdi, r10
    rdi = v7855;

    // 0x141d74e82: sub rsi, rdi
    rsi = t125;

    // 0x141d74e8f: lea r9, [rsi + r8]
    r9 = t126;

    // 0x141d74e97: sub rsi, r9
    rsi = v7867;

    // 0x141d74ea4: add rax, rsi
    rax = t127;

    // 0x141d74eab: sub rsi, rax
    rsi = v7883;

    // 0x141d74eb8: add r10, rsi
    r10 = t128;

    // 0x141d74ebf: sub rsi, r10
    rsi = v7905;

    // 0x141d74ec2: add rsi, r8
    rsi = t129;

    // 0x141d74eca: add rdx, qword ptr [rbp - 0x98]
    rdx = t130;

    // 0x141d74ed1: add rdx, rdi
    rdx = t131;

    // 0x141d74ed4: add rdx, r9
    rdx = v7955;

    // 0x141d74ed7: add rdx, rax
    rdx = v7963;

    // 0x141d74eda: add rdx, r10
    rdx = v7971;

    // 0x141d74edd: add rdx, rsi
    rdx = v7979;

    // 0x141d74eea: add rax, rdx
    rax = t132;

    // 0x141d74eed: add rax, qword ptr [rbp - 0x18]
    rax = t133;

    // 0x141d74ef8: pop rbp
    rbp = v2057;

    // 0x1420b16b4: mov rbp, rsp
    rbp = v8026;

    // 0x1420b16be: mov r9, qword ptr [r12 + 0x50]
    r9 = v7276;

    // 0x1420b16c7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1420b16cf: mov r10, qword ptr [r12 + 0x198]
    r10 = v7822;

    // 0x1420b16e1: xor rsi, r10
    rsi = t134;

    // 0x1420b16f3: seta dil
    rdi = t135;

    // 0x1420b1707: seta r8b
    r8 = t136;

    // 0x1420b171c: setb cl
    rcx = t137;

    // 0x1420b1722: or cl, dil
    rcx = t138;

    // 0x1420b1725: mov r13, rdi
    r13 = v8091;

    // 0x1420b172c: movzx edx, cl
    rdx = t139;

    // 0x1420b1736: mov rcx, rdi
    rcx = v8163;

    // 0x1420b1739: mov rbx, rdi
    rbx = v8163;

    // 0x1420b173f: mov rdi, rcx
    rdi = v8169;

    // 0x1420b1742: sub rdi, rsi
    rdi = t140;

    // 0x1420b174f: add r8, rdi
    r8 = t141;

    // 0x1420b1752: imul r8, rdx
    r8 = t142;

    // 0x1420b1756: add rsi, rax
    rsi = t143;

    // 0x1420b1759: add rsi, r8
    rsi = t144;

    // 0x1420b176d: mov r8, rdi
    r8 = v8226;

    // 0x1420b1774: mov rdi, qword ptr [r12]
    rdi = v7318;

    // 0x1420b177f: mov rdi, qword ptr [r12 + 8]
    rdi = v7190;

    // 0x1420b1788: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1420b179a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v7132;

    // 0x1420b17a9: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1420b17b1: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1420b17bd: mov r11, qword ptr [r12 + 0xf0]
    r11 = v7458;

    // 0x1420b17c5: mov rdi, qword ptr [r12 + 0x100]
    rdi = v7434;

    // 0x1420b17d4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1420b17e3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7715;

    // 0x1420b1811: xor r12, r10
    r12 = t145;

    // 0x1420b1814: mov rdi, rbx
    rdi = v8167;

    // 0x1420b1817: mov r14, rbx
    r14 = v8167;

    // 0x1420b181d: mov rsi, rdi
    rsi = v8401;

    // 0x1420b1820: sub rsi, r12
    rsi = t146;

    // 0x1420b182d: add r8, rsi
    r8 = t147;

    // 0x1420b1830: imul r8, rdx
    r8 = t148;

    // 0x1420b1834: add r12, r9
    r12 = t149;

    // 0x1420b1837: add r12, r8
    r12 = t150;

    // 0x1420b184a: seta r8b
    r8 = t151;

    // 0x1420b184e: mov rbx, r8
    rbx = v8466;

    // 0x1420b185b: xor rsi, r10
    rsi = t152;

    // 0x1420b185e: mov r8, rax
    r8 = v8061;

    // 0x1420b1864: add r8, rsi
    r8 = t153;

    // 0x1420b1871: add rsi, r8
    rsi = t154;

    // 0x1420b1874: mov r8, rsi
    r8 = v8499;

    // 0x1420b1881: xor r14, r10
    r14 = t155;

    // 0x1420b1884: sub rdi, r14
    rdi = t156;

    // 0x1420b1891: add rsi, rdi
    rsi = t157;

    // 0x1420b1894: imul rsi, rdx
    rsi = t158;

    // 0x1420b18a2: xor r15, r10
    r15 = t159;

    // 0x1420b18af: xor rdx, r10
    rdx = t160;

    // 0x1420b18b6: sub rdx, r15
    rdx = t161;

    // 0x1420b18b9: sub rcx, r15
    rcx = t162;

    // 0x1420b18bc: add r15, rax
    r15 = t163;

    // 0x1420b18c9: xor rdi, r10
    rdi = t164;

    // 0x1420b18d6: add rax, rdi
    rax = t165;

    // 0x1420b18d9: sub rax, r14
    rax = t166;

    // 0x1420b18dc: sub rax, rsi
    rax = t167;

    // 0x1420b18e9: add rdi, rax
    rdi = t168;

    // 0x1420b18ec: add r14, r9
    r14 = t169;

    // 0x1420b18ef: add r14, rsi
    r14 = t170;

    // 0x1420b18f6: imul rdi, rbx
    rdi = t171;

    // 0x1420b18fa: add r14, rdi
    r14 = t172;

    // 0x1420b1907: add rax, rdx
    rax = t173;

    // 0x1420b190a: imul rax, qword ptr [rbp - 8]
    rax = t174;

    // 0x1420b190f: sub rcx, rax
    rcx = t175;

    // 0x1420b191c: add rdx, rcx
    rdx = t176;

    // 0x1420b191f: add r15, rax
    r15 = t177;

    // 0x1420b1922: imul rdx, r13
    rdx = t178;

    // 0x1420b1926: add r15, rdx
    r15 = t179;

    // 0x1420b1929: mov rsi, r11
    rsi = v8323;

    // 0x1420b193a: mov rax, rsi
    rax = v8748;

    // 0x1420b1940: mov rcx, rax
    rcx = v8759;

    // 0x1420b1974: imul r8, rbx
    r8 = t180;

    // 0x1420b197c: mov rdi, rax
    rdi = v8809;

    // 0x1420b197f: add rdi, rcx
    rdi = v8764;

    // 0x1420b19ae: mov r11, rdi
    r11 = v8847;

    // 0x1420b19b1: mov rcx, rdi
    rcx = v8847;

    // 0x1420b1a01: mov r10, rcx
    r10 = v8920;

    // 0x1420b1a0b: mov rsi, rcx
    rsi = v8920;

    // 0x1420b1a61: mov r9, qword ptr [rbp - 0x20]
    r9 = v8830;

    // 0x1420b1aba: xor rax, qword ptr [rbp - 0x40]
    rax = t181;

    // 0x1420b1abe: add rax, qword ptr [rbp - 0x98]
    rax = t182;

    // 0x1420b1ac5: sub rax, rsi
    rax = t183;

    // 0x1420b1ad2: add rcx, rax
    rcx = t184;

    // 0x1420b1ad5: mov r14, qword ptr [rbp - 8]
    r14 = v8110;

    // 0x1420b1ad9: imul rcx, r14
    rcx = t185;

    // 0x1420b1add: add rcx, rsi
    rcx = t186;

    // 0x1420b1af8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8323;

    // 0x1420b1afc: mov rsi, rdx
    rsi = v9366;

    // 0x1420b1aff: xor rsi, rax
    rsi = v9364;

    // 0x1420b1b06: mov rcx, rsi
    rcx = v9377;

    // 0x1420b1b0d: mov r9, rsi
    r9 = v9377;

    // 0x1420b1b21: mov r8, rdx
    r8 = v9366;

    // 0x1420b1b24: mov rbx, rdx
    rbx = v9366;

    // 0x1420b1b27: xor r8, rdi
    r8 = v9406;

    // 0x1420b1b2e: mov rcx, r8
    rcx = v9419;

    // 0x1420b1b35: mov rdx, r8
    rdx = v9419;

    // 0x1420b1b57: mov rdi, rbx
    rdi = v9410;

    // 0x1420b1b5a: xor rdi, rsi
    rdi = v9470;

    // 0x1420b1b61: mov rcx, rdi
    rcx = v9481;

    // 0x1420b1b68: mov rax, rdi
    rax = v9481;

    // 0x1420b1b86: mov rdi, rbx
    rdi = v9410;

    // 0x1420b1b89: xor rdi, rsi
    rdi = v9528;

    // 0x1420b1b90: mov rcx, rdi
    rcx = v9539;

    // 0x1420b1b97: mov r8, rdi
    r8 = v9539;

    // 0x1420b1bef: mov r8, rbx
    r8 = v9410;

    // 0x1420b1bf2: xor r8, rdi
    r8 = v9648;

    // 0x1420b1bf9: mov rcx, r8
    rcx = v9659;

    // 0x1420b1c00: mov r9, r8
    r9 = v9659;

    // 0x1420b1c2b: mov r11, rcx
    r11 = v9720;

    // 0x1420b1c3c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8226;

    // 0x1420b1c40: mov r8, rdx
    r8 = v9742;

    // 0x1420b1c43: xor r8, rdi
    r8 = v9740;

    // 0x1420b1c4a: mov rcx, r8
    rcx = v9753;

    // 0x1420b1c51: mov rsi, r8
    rsi = v9753;

    // 0x1420b1c65: mov r10, rdx
    r10 = v9742;

    // 0x1420b1c68: mov r15, rdx
    r15 = v9742;

    // 0x1420b1c6b: xor r10, r9
    r10 = v9782;

    // 0x1420b1c72: mov rcx, r10
    rcx = v9795;

    // 0x1420b1c79: mov rdx, r10
    rdx = v9795;

    // 0x1420b1ca1: mov r12, rcx
    r12 = v9855;

    // 0x1420b1cb5: mov rdi, r15
    rdi = v9786;

    // 0x1420b1cb8: xor rdi, rsi
    rdi = v9875;

    // 0x1420b1cbf: mov rcx, rdi
    rcx = v9886;

    // 0x1420b1cc6: mov r8, rdi
    r8 = v9886;

    // 0x1420b1ce7: mov r13, rcx
    r13 = v9935;

    // 0x1420b1cfb: mov rdi, r15
    rdi = v9786;

    // 0x1420b1cfe: xor rdi, rsi
    rdi = v9955;

    // 0x1420b1d05: mov rcx, rdi
    rcx = v9966;

    // 0x1420b1d0c: mov r8, rdi
    r8 = v9966;

    // 0x1420b1d13: shr r8, cl
    r8 = v9981;

    // 0x1420b1d2d: mov r8, rcx
    r8 = v10015;

    // 0x1420b1d3b: mov r9, qword ptr [rbp - 0x40]
    r9 = v8063;

    // 0x1420b1d3f: mov ecx, r9d
    rcx = t187;

    // 0x1420b1d42: and ecx, r14d
    rcx = t188;

    // 0x1420b1d56: sub rsi, rax
    rsi = v10063;

    // 0x1420b1d59: imul rsi, rcx
    rsi = t189;

    // 0x1420b1d5d: mov rcx, r13
    rcx = v9942;

    // 0x1420b1d6c: mov r11, rdi
    r11 = v10100;

    // 0x1420b1d79: mov r8, r15
    r8 = v9786;

    // 0x1420b1d7c: xor r8, rdi
    r8 = v10104;

    // 0x1420b1d83: mov rcx, r8
    rcx = v10115;

    // 0x1420b1d8a: mov r10, r8
    r10 = v10115;

    // 0x1420b1da5: add rsi, rax
    rsi = v10073;

    // 0x1420b1da8: sub r10, rsi
    r10 = t190;

    // 0x1420b1db5: add r14, r10
    r14 = t191;

    // 0x1420b1dc2: mov rdi, rbx
    rdi = v9410;

    // 0x1420b1dc5: xor rdi, rdx
    rdi = v10206;

    // 0x1420b1dcc: mov rcx, rdi
    rcx = v10217;

    // 0x1420b1dd3: mov rax, rdi
    rax = v10217;

    // 0x1420b1de1: add r14, rsi
    r14 = v10180;

    // 0x1420b1df5: mov rdi, rbx
    rdi = v9410;

    // 0x1420b1df8: mov r11, rbx
    r11 = v9410;

    // 0x1420b1dfb: xor rdi, rsi
    rdi = v10269;

    // 0x1420b1e02: mov rcx, rdi
    rcx = v10282;

    // 0x1420b1e09: mov rdx, rdi
    rdx = v10282;

    // 0x1420b1e27: mov rdi, rbx
    rdi = v9410;

    // 0x1420b1e2a: xor rdi, rsi
    rdi = v10329;

    // 0x1420b1e31: mov rcx, rdi
    rcx = v10340;

    // 0x1420b1e38: mov r8, rdi
    r8 = v10340;

    // 0x1420b1e66: mov ebx, r9d
    rbx = t192;

    // 0x1420b1e69: mov r15, r9
    r15 = v10039;

    // 0x1420b1e6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8091;

    // 0x1420b1e70: and bl, sil
    rbx = t193;

    // 0x1420b1e7d: sub r8, r14
    r8 = t194;

    // 0x1420b1e80: movzx edi, bl
    rdi = t195;

    // 0x1420b1e87: imul r8, rdi
    r8 = t196;

    // 0x1420b1e9e: mov rdi, r11
    rdi = v10273;

    // 0x1420b1ea1: xor rdi, rsi
    rdi = v10464;

    // 0x1420b1ea8: mov rcx, rdi
    rcx = v10475;

    // 0x1420b1eaf: mov r10, rdi
    r10 = v10475;

    // 0x1420b1ede: mov r9, rsi
    r9 = v10538;

    // 0x1420b1eef: mov rsi, r11
    rsi = v10273;

    // 0x1420b1ef2: xor rsi, rdx
    rsi = v10558;

    // 0x1420b1ef9: mov rcx, rsi
    rcx = v10569;

    // 0x1420b1f00: mov rdi, rsi
    rdi = v10569;

    // 0x1420b1f1b: mov rax, rdi
    rax = v10609;

    // 0x1420b1f1e: sub rax, r14
    rax = t197;

    // 0x1420b1f21: sub rax, r8
    rax = t198;

    // 0x1420b1f2e: add rsi, rax
    rsi = t199;

    // 0x1420b1f3b: mov rdi, r11
    rdi = v10273;

    // 0x1420b1f3e: xor rdi, rdx
    rdi = v10655;

    // 0x1420b1f45: mov rcx, rdi
    rcx = v10666;

    // 0x1420b1f4c: mov rax, rdi
    rax = v10666;

    // 0x1420b1f60: mov rbx, r11
    rbx = v10273;

    // 0x1420b1f63: xor rbx, r10
    rbx = v10695;

    // 0x1420b1f6a: mov rcx, rbx
    rcx = v10706;

    // 0x1420b1f71: mov r12, rbx
    r12 = v10706;

    // 0x1420b1fa3: mov r10, r11
    r10 = v10273;

    // 0x1420b1fa6: xor r10, rdx
    r10 = v10773;

    // 0x1420b1fad: mov rcx, r10
    rcx = v10784;

    // 0x1420b1fb4: mov rbx, r10
    rbx = v10784;

    // 0x1420b1fd9: mov ebx, r15d
    rbx = t200;

    // 0x1420b1fdc: mov r9, qword ptr [rbp - 0x18]
    r9 = v8468;

    // 0x1420b1fe0: and bl, r9b
    rbx = t201;

    // 0x1420b1fe3: lea rdx, [r8 + rsi]
    rdx = v10444;

    // 0x1420b1fe7: add rdx, r14
    rdx = t202;

    // 0x1420b1ff4: sub r13, rdx
    r13 = t203;

    // 0x1420b1ff7: movzx r15d, bl
    r15 = t204;

    // 0x1420b1ffb: imul r13, r15
    r13 = t205;

    // 0x1420b2017: mov r9, r11
    r9 = v10273;

    // 0x1420b201a: mov rbx, r11
    rbx = v10273;

    // 0x1420b201d: xor rbx, rdi
    rbx = v10911;

    // 0x1420b2024: mov rcx, rbx
    rcx = v10924;

    // 0x1420b202b: mov r12, rbx
    r12 = v10924;

    // 0x1420b2052: mov r11, rdi
    r11 = v10988;

    // 0x1420b205f: mov rdi, r9
    rdi = v10913;

    // 0x1420b2062: xor rdi, r12
    rdi = v10992;

    // 0x1420b2069: mov rcx, rdi
    rcx = v11003;

    // 0x1420b2070: mov r9, rdi
    r9 = v11003;

    // 0x1420b208b: mov rax, r9
    rax = v11052;

    // 0x1420b208e: sub rax, r14
    rax = t206;

    // 0x1420b2091: sub rax, r8
    rax = t207;

    // 0x1420b2094: sub rax, rsi
    rax = v11069;

    // 0x1420b2097: sub rax, r13
    rax = t208;

    // 0x1420b20a4: add rcx, rax
    rcx = t209;

    // 0x1420b20a7: add rdx, qword ptr [rbp - 0xa0]
    rdx = t210;

    // 0x1420b20ae: add rdx, r13
    rdx = t211;

    // 0x1420b20bb: add rax, rdx
    rax = t212;

    // 0x1420b20c2: mov rdi, r11
    rdi = v11034;

    // 0x1420b20c9: add rax, rcx
    rax = v11121;

    // 0x1420b20d3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8256;

    // 0x1420b20d7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8920;

    // 0x1420b20de: sub rbx, rsi
    rbx = v11165;

    // 0x1420b20e1: mov rax, qword ptr [rbp - 0x80]
    rax = v9720;

    // 0x1420b20e9: mov r14, qword ptr [rbp - 0x40]
    r14 = v8063;

    // 0x1420b20ed: mov ecx, r14d
    rcx = t213;

    // 0x1420b20f0: xor cl, 0xc
    rcx = t214;

    // 0x1420b20f3: add cl, 0xd9
    rcx = t215;

    // 0x1420b20f6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9183;

    // 0x1420b2100: sub rdx, rsi
    rdx = v11205;

    // 0x1420b2103: add rsi, rax
    rsi = v11179;

    // 0x1420b2106: sub rdx, rax
    rdx = v11212;

    // 0x1420b2109: sub rbx, rax
    rbx = v11169;

    // 0x1420b210c: mov rax, qword ptr [rbp - 8]
    rax = v10144;

    // 0x1420b2110: or rax, qword ptr [rbp - 0x88]
    rax = v10045;

    // 0x1420b211f: add rsi, rdx
    rsi = v11264;

    // 0x1420b2122: sub rbx, rdx
    rbx = v11236;

    // 0x1420b2125: mov r10, r15
    r10 = v10878;

    // 0x1420b2128: mov r11, qword ptr [rbp - 0x70]
    r11 = v10431;

    // 0x1420b212c: or r10, r11
    r10 = t216;

    // 0x1420b212f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10538;

    // 0x1420b2133: or r10, rcx
    r10 = v11288;

    // 0x1420b2136: or r10, rdi
    r10 = v11297;

    // 0x1420b2139: imul rbx, r10
    rbx = t217;

    // 0x1420b213d: add rbx, rsi
    rbx = v11311;

    // 0x1420b214a: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8295;

    // 0x1420b2151: mov rax, r12
    rax = v11325;

    // 0x1420b2154: and rax, rdx
    rax = t218;

    // 0x1420b2157: add rax, rax
    rax = t219;

    // 0x1420b215a: add rdx, r12
    rdx = t220;

    // 0x1420b215d: mov rdi, rdx
    rdi = v11344;

    // 0x1420b2160: sub rdx, rax
    rdx = t221;

    // 0x1420b216d: mov r8, r12
    r8 = v11325;

    // 0x1420b2170: and r8, rsi
    r8 = t222;

    // 0x1420b2173: and rdi, rsi
    rdi = t223;

    // 0x1420b2176: mov rax, r12
    rax = v11325;

    // 0x1420b2179: shr rax, 0x26
    rax = t224;

    // 0x1420b217d: shr r12, 0x25
    r12 = t225;

    // 0x1420b2181: and r12d, 0x66d920
    r12 = t226;

    // 0x1420b2188: mov r13, r12
    r13 = v11397;

    // 0x1420b218b: and rdx, rsi
    rdx = t227;

    // 0x1420b2194: seta r12b
    r12 = t228;

    // 0x1420b2198: or r12d, r13d
    r12 = t229;

    // 0x1420b219e: adc eax, 0
    rax = t230;

    // 0x1420b21a1: sub eax, r12d
    rax = t231;

    // 0x1420b21a4: add eax, 0x2336c90
    rax = t232;

    // 0x1420b21a9: shl rax, 0x26
    rax = t233;

    // 0x1420b21ad: or rax, rdx
    rax = t234;

    // 0x1420b21b0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10015;

    // 0x1420b21be: mov edx, r14d
    rdx = t235;

    // 0x1420b21c1: not dl
    rdx = t236;

    // 0x1420b21c3: mov r8, qword ptr [rbp - 0x48]
    r8 = v8269;

    // 0x1420b21c7: sub r8, rax
    r8 = t237;

    // 0x1420b21ca: mov r12b, byte ptr [rbp - 0x38]
    r12 = t238;

    // 0x1420b21ce: or dl, r12b
    rdx = t239;

    // 0x1420b21dc: or dil, r12b
    rdi = t240;

    // 0x1420b21df: and dil, dl
    rdi = t241;

    // 0x1420b21e2: movzx edx, dil
    rdx = t242;

    // 0x1420b21e6: mov rdi, r10
    rdi = v11304;

    // 0x1420b21e9: or rdi, rdx
    rdi = t243;

    // 0x1420b21ec: imul r8, rdi
    r8 = t244;

    // 0x1420b21f0: add r8, rax
    r8 = t245;

    // 0x1420b21f7: mov r8, qword ptr [rbp - 0x50]
    r8 = v8282;

    // 0x1420b21fb: sub r8, rax
    r8 = t246;

    // 0x1420b21fe: imul r8, rdi
    r8 = t247;

    // 0x1420b2202: add r8, rax
    r8 = t248;

    // 0x1420b2209: or rcx, r11
    rcx = v11286;

    // 0x1420b2210: or rdx, rcx
    rdx = t249;

    // 0x1420b2213: mov r13, qword ptr [rbp - 0x58]
    r13 = v8048;

    // 0x1420b2225: mov r8, rdx
    r8 = v11639;

    // 0x1420b222c: add r8, qword ptr [rbp - 0x78]
    r8 = v8226;

    // 0x1420b224a: add r12, qword ptr [rbp - 0x20]
    r12 = v9217;

    // 0x1420b224e: add r12, rdx
    r12 = v11661;

    // 0x1420b2251: add r13, rdx
    r13 = v11661;

    // 0x1420b2259: add r8, r12
    r8 = v11699;

    // 0x1420b225c: mov rax, r13
    rax = v11691;

    // 0x1420b225f: sub rax, r12
    rax = v11711;

    // 0x1420b2267: add rax, r8
    rax = v11703;

    // 0x1420b226e: mov rax, qword ptr [rbp - 0x90]
    rax = v9183;

    // 0x1420b2275: mov rdx, rax
    rdx = v11744;

    // 0x1420b228c: and r12, rsi
    r12 = v11362;

    // 0x1420b22ac: or r13, rax
    r13 = v11800;

    // 0x1420b22af: mov rax, qword ptr [rbp - 0x60]
    rax = v8310;

    // 0x1420b22b3: sub rax, r13
    rax = v11845;

    // 0x1420b22b6: imul rax, rdi
    rax = t250;

    // 0x1420b22ba: add rax, r13
    rax = v11855;

    // 0x1420b22c1: or r10, qword ptr [rbp - 0x30]
    r10 = t251;

    // 0x1420b22c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8323;

    // 0x1420b22c9: mov rax, qword ptr [rbp - 0xd8]
    rax = v9284;

    // 0x1420b22d3: imul rcx, r10
    rcx = t252;

    // 0x1420b22d7: add rcx, rax
    rcx = t253;

    // 0x1420b22e8: xor rcx, r14
    rcx = t254;

    // 0x1420b22eb: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8325;

    // 0x1420b22f2: sub rsi, rcx
    rsi = t255;

    // 0x1420b22ff: add rdx, rsi
    rdx = t256;

    // 0x1420b230c: add rsi, rcx
    rsi = t257;

    // 0x1420b2319: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9200;

    // 0x1420b2320: mov r15, r14
    r15 = v11961;

    // 0x1420b2323: xor r15, r10
    r15 = v11959;

    // 0x1420b232a: mov rcx, r15
    rcx = v11972;

    // 0x1420b2331: mov r8, r15
    r8 = v11972;

    // 0x1420b233b: imul rdx, rdi
    rdx = t258;

    // 0x1420b233f: add rsi, rdx
    rsi = t259;

    // 0x1420b2353: mov r15, r14
    r15 = v11961;

    // 0x1420b2356: xor r15, r10
    r15 = v12024;

    // 0x1420b235d: mov rcx, r15
    rcx = v12035;

    // 0x1420b2364: mov rdx, r15
    rdx = v12035;

    // 0x1420b2382: mov r12, r14
    r12 = v11961;

    // 0x1420b2385: xor r12, r15
    r12 = v12082;

    // 0x1420b238c: mov rcx, r12
    rcx = v12093;

    // 0x1420b2393: mov r10, r12
    r10 = v12093;

    // 0x1420b23be: xor r14, r8
    r14 = v12149;

    // 0x1420b23c5: mov rcx, r14
    rcx = v12158;

    // 0x1420b23cc: mov r15, r14
    r15 = v12158;

    // 0x1420b23e3: or r12, r13
    r12 = v12124;

    // 0x1420b23ff: or rdx, r12
    rdx = v12196;

    // 0x1420b2402: mov r12, qword ptr [rbp - 0x100]
    r12 = v7364;

    // 0x1420b2409: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11146;

    // 0x1420b2419: mov rax, qword ptr [rbp - 0x48]
    rax = v11560;

    // 0x1420b2422: mov rax, qword ptr [rbp - 0x50]
    rax = v11593;

    // 0x1420b242b: mov rax, qword ptr [rbp - 0x58]
    rax = v11725;

    // 0x1420b2434: mov rax, qword ptr [rbp - 0x60]
    rax = v11859;

    // 0x1420b2440: mov rax, qword ptr [rbp - 0x28]
    rax = v11901;

    // 0x1420b2457: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8338;

    // 0x1420b245e: mov rdx, rsi
    rdx = v12348;

    // 0x1420b2461: and rdx, 0xffffffffffffff00
    rdx = t260;

    // 0x1420b2468: or rcx, rdx
    rcx = v12352;

    // 0x1420b2475: imul rdx, rcx
    rdx = t261;

    // 0x1420b2479: sub rdx, rsi
    rdx = t262;

    // 0x1420b247c: mov r10, qword ptr [rbp - 0x10]
    r10 = v10878;

    // 0x1420b2480: imul rdx, r10
    rdx = t263;

    // 0x1420b2484: sub rcx, rsi
    rcx = t264;

    // 0x1420b2487: add rsi, rdx
    rsi = t265;

    // 0x1420b248a: sub rcx, rdx
    rcx = t266;

    // 0x1420b248d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11034;

    // 0x1420b2495: add rcx, rsi
    rcx = v12394;

    // 0x1420b24a0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8351;

    // 0x1420b24a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9217;

    // 0x1420b24ab: sub rcx, rdx
    rcx = v12435;

    // 0x1420b24ae: imul rcx, rdi
    rcx = t267;

    // 0x1420b24b2: add rcx, rdx
    rcx = v12447;

    // 0x1420b24c7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9604;

    // 0x1420b24d1: imul rcx, qword ptr [rbp - 0x70]
    rcx = t268;

    // 0x1420b24d6: add rcx, rdx
    rcx = t269;

    // 0x1420b24d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v10609;

    // 0x1420b24e0: sub rax, rcx
    rax = t270;

    // 0x1420b24ed: add rdx, rax
    rdx = t271;

    // 0x1420b24ff: sub rdi, rcx
    rdi = t272;

    // 0x1420b2502: sub rdi, rdx
    rdi = v12520;

    // 0x1420b2505: imul rdi, r10
    rdi = t273;

    // 0x1420b2509: sub r9, rcx
    r9 = t274;

    // 0x1420b250c: sub r9, rdx
    r9 = v12540;

    // 0x1420b250f: sub r9, rdi
    r9 = t275;

    // 0x1420b251c: add rsi, r9
    rsi = t276;

    // 0x1420b251f: add rcx, qword ptr [rbp - 0xa0]
    rcx = t277;

    // 0x1420b2526: add rcx, rdx
    rcx = v12574;

    // 0x1420b252d: add rcx, rdi
    rcx = t278;

    // 0x1420b253a: add rdx, rcx
    rdx = t279;

    // 0x1420b253d: add rdx, rsi
    rdx = v12604;

    // 0x1420b2552: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9720;

    // 0x1420b2572: add rsi, rdx
    rsi = v12645;

    // 0x1420b2575: imul rsi, qword ptr [rbp - 0x88]
    rsi = t280;

    // 0x1420b257d: sub rdx, rsi
    rdx = t281;

    // 0x1420b258a: add rdi, rdx
    rdi = t282;

    // 0x1420b2592: sub rdx, rdi
    rdx = v12659;

    // 0x1420b259f: lea r9, [rdx + r8]
    r9 = t283;

    // 0x1420b25a3: imul r9, qword ptr [rbp - 0x38]
    r9 = t284;

    // 0x1420b25a8: sub rdx, r9
    rdx = t285;

    // 0x1420b25b5: add rax, rdx
    rax = t286;

    // 0x1420b25b8: imul rax, r10
    rax = t287;

    // 0x1420b25bc: sub rdx, rax
    rdx = t288;

    // 0x1420b25bf: add rdx, r8
    rdx = t289;

    // 0x1420b25c6: add rcx, qword ptr [rbp - 0x98]
    rcx = v8308;

    // 0x1420b25cd: add rcx, rsi
    rcx = t290;

    // 0x1420b25d0: add rcx, rdi
    rcx = v12747;

    // 0x1420b25d3: add rcx, r9
    rcx = t291;

    // 0x1420b25d6: add rcx, rax
    rcx = t292;

    // 0x1420b25d9: add rcx, rdx
    rcx = v12771;

    // 0x1420b25e6: add rax, rcx
    rax = t293;

    // 0x1420b25e9: add rax, r11
    rax = t294;

    // 0x1420b25f3: pop rbp
    rbp = v8021;

    // 0x140429295: mov rsp, r12
    rsp = v12244;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12270;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12283;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12296;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7132;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12309;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12322;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12005;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12416;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7512;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12451;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12837;

    // 0x14014ff7b: mov rax, rcx
    rax = v12831;

    // 0x14014ff88: mov r10, rsi
    r10 = v12965;

    // 0x14014ff8b: imul r10, r8
    r10 = t295;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12973;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t296;

    // 0x14014ff96: mov rcx, r10
    rcx = v12973;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t297;

    // 0x14014ff9d: shr rbx, cl
    rbx = t298;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12887;

    // 0x14014ffa3: xor rbx, r10
    rbx = t299;

    // 0x14014ffa6: imul rbx, r8
    rbx = t300;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t301;

    // 0x14014ffad: shl rax, 0x30
    rax = t302;

    // 0x14014ffb1: or rax, r9
    rax = t303;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t304;

    // 0x14014ffc9: neg rcx
    rcx = t305;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t306;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t307;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t308;

    // 0x14014fff8: imul rdx, rbx
    rdx = t309;

    // 0x140150003: sub r9, rdx
    r9 = t310;

    // 0x140150006: mov rdx, rax
    rdx = v13029;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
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
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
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
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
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
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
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
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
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
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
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

    // 0x1403f0123: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428c9ad3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428c9ae4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d73eaa: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d73f37: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2931;

    // 0x141d73f6d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x141d73f84: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3029;

    // 0x141d73fd7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d73fde: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3135;

    // 0x141d73ff6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3152;

    // 0x141d74004: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfdb2da406edbea23;

    // 0x141d74017: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfdb2da406edbea24;

    // 0x141d74021: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3207;

    // 0x141d7408d: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3333;

    // 0x141d740b6: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141d740c2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t395;
    *(uint8_t*)0x7fff001fed46 = t396;
    *(uint8_t*)0x7fff001fed45 = t397;
    *(uint8_t*)0x7fff001fed44 = t398;
    *(uint8_t*)0x7fff001fed43 = t399;
    *(uint8_t*)0x7fff001fed42 = t400;
    *(uint8_t*)0x7fff001fed41 = t401;
    *(uint64_t*)0x7fff001fed40 = v3390;

    // 0x141d740d1: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3413;

    // 0x141d740dd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t402;
    *(uint8_t*)0x7fff001fedce = t403;
    *(uint8_t*)0x7fff001fedcd = t404;
    *(uint8_t*)0x7fff001fedcc = t405;
    *(uint8_t*)0x7fff001fedcb = t406;
    *(uint8_t*)0x7fff001fedca = t407;
    *(uint8_t*)0x7fff001fedc9 = t408;
    *(uint64_t*)0x7fff001fedc8 = v3426;

    // 0x141d740e6: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3439;

    // 0x141d740f5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t409;
    *(uint8_t*)0x7fff001fed56 = t410;
    *(uint8_t*)0x7fff001fed55 = t411;
    *(uint8_t*)0x7fff001fed54 = t412;
    *(uint8_t*)0x7fff001fed53 = t413;
    *(uint8_t*)0x7fff001fed52 = t414;
    *(uint8_t*)0x7fff001fed51 = t415;
    *(uint64_t*)0x7fff001fed50 = v3452;

    // 0x141d7410c: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3467;

    // 0x141d7411b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v3480;

    // 0x141d7412a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t423;
    *(uint8_t*)0x7fff001fedc6 = t424;
    *(uint8_t*)0x7fff001fedc5 = t425;
    *(uint8_t*)0x7fff001fedc4 = t426;
    *(uint8_t*)0x7fff001fedc3 = t427;
    *(uint8_t*)0x7fff001fedc2 = t428;
    *(uint8_t*)0x7fff001fedc1 = t429;
    *(uint64_t*)0x7fff001fedc0 = v3493;

    // 0x141d74136: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t430;
    *(uint8_t*)0x7fff001fed16 = t431;
    *(uint8_t*)0x7fff001fed15 = t432;
    *(uint8_t*)0x7fff001fed14 = t433;
    *(uint8_t*)0x7fff001fed13 = t434;
    *(uint8_t*)0x7fff001fed12 = t435;
    *(uint8_t*)0x7fff001fed11 = t436;
    *(uint64_t*)0x7fff001fed10 = v3506;

    // 0x141d74140: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3519;

    // 0x141d74153: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xe15685f6ca77cb33;

    // 0x141d74159: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3549;

    // 0x141d7416c: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xe15685f6ca77cb34;

    // 0x141d74172: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3579;

    // 0x141d74186: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3465;

    // 0x141d741dc: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3098;

    // 0x141d741e4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3709;

    // 0x141d74287: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3646;

    // 0x141d742b3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3865;

    // 0x141d74307: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74314: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4064;

    // 0x141d74345: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4148;

    // 0x141d74375: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141d743a8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4257;

    // 0x141d743b4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4283;

    // 0x141d743f4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d743fc: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74403: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141d7440c: mov dword ptr [rbp - 0x50], r8d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141d74452: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74465: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74472: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74483: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d744d9: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d744e6: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74503: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7450e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74527: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4889;

    // 0x141d7458d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5002;

    // 0x141d7466e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t437;
    *(uint8_t*)0x7fff001fedde = t438;
    *(uint8_t*)0x7fff001feddd = t439;
    *(uint8_t*)0x7fff001feddc = t440;
    *(uint8_t*)0x7fff001feddb = t441;
    *(uint8_t*)0x7fff001fedda = t442;
    *(uint8_t*)0x7fff001fedd9 = t443;
    *(uint64_t*)0x7fff001fedd8 = v5261;

    // 0x141d746c4: cmp r9, rax
    *(bytes<0>*)<sym> = t444;

    // 0x141d746f4: and r8d, esi
    *(bytes<0>*)<sym> = t445;

    // 0x141d746f7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v5425;

    // 0x141d74706: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v5454;

    // 0x141d74794: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5619;

    // 0x141d747d7: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5699;

    // 0x141d747e3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5719;

    // 0x141d74848: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5838;

    // 0x141d74881: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5902;

    // 0x141d74895: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v5751;

    // 0x141d748fe: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6056;

    // 0x141d7490e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6085;

    // 0x141d74997: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6252;

    // 0x141d749ae: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb1ea8a61464fb02f;

    // 0x141d749f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf67ed4418fa48406;

    // 0x141d74a35: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5f64d0904ed94a4f;

    // 0x141d74a47: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6465;

    // 0x141d74abe: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t453;
    *(uint8_t*)0x7fff001fee1e = t454;
    *(uint8_t*)0x7fff001fee1d = t455;
    *(uint8_t*)0x7fff001fee1c = t456;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v6639;

    // 0x141d74b03: and edi, 0x12fa416
    *(bytes<0>*)<sym> = t460;

    // 0x141d74b13: cmp rdx, rsi
    *(bytes<0>*)<sym> = t461;

    // 0x141d74b2f: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x1b;
    *(uint8_t*)0x7fff001fecf9 = 0x8;
    *(uint64_t*)0x7fff001fecf8 = v6769;

    // 0x141d74b33: or r9d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x141d74b36: cmp r8, 0x28d66973
    *(bytes<0>*)<sym> = t463;

    // 0x141d74b3d: mov edi, eax
    *(bytes<0>*)<sym> = t464;

    // 0x141d74b3f: adc edi, 0
    *(bytes<0>*)<sym> = t465;

    // 0x141d74b42: sub edi, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x141d74b45: add edi, 0x897d20b
    *(bytes<0>*)<sym> = t467;

    // 0x141d74b70: and r11d, eax
    *(bytes<0>*)<sym> = t468;

    // 0x141d74b7b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t469;
    *(uint8_t*)0x7fff001fee16 = t470;
    *(uint8_t*)0x7fff001fee15 = t471;
    *(uint8_t*)0x7fff001fee14 = t472;
    *(uint8_t*)0x7fff001fee13 = t473;
    *(uint8_t*)0x7fff001fee12 = t474;
    *(uint8_t*)0x7fff001fee11 = t475;
    *(uint64_t*)0x7fff001fee10 = v6892;

    // 0x141d74b98: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6928;

    // 0x141d74bc7: cmp r13, rax
    *(bytes<0>*)<sym> = t476;

    // 0x141d74bca: adc r9d, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x141d74bd0: cmp r13, rsi
    *(bytes<0>*)<sym> = t478;

    // 0x141d74bd3: sbb r9d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x141d74cc0: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v7318;

    // 0x141d74cc3: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v7190;

    // 0x141d74cc7: mov qword ptr [rax + 0x50], r9
    *(uint64_t*)0x7fff001fee90 = v7276;

    // 0x141d74ccb: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v7132;

    // 0x141d74d20: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v7458;

    // 0x141d74d28: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t501;
    *(uint8_t*)0x7fff001fef46 = t502;
    *(uint8_t*)0x7fff001fef45 = t503;
    *(uint8_t*)0x7fff001fef44 = t504;
    *(uint8_t*)0x7fff001fef43 = t505;
    *(uint8_t*)0x7fff001fef42 = t506;
    *(uint8_t*)0x7fff001fef41 = t507;
    *(uint64_t*)0x7fff001fef40 = v7434;

    // 0x141d74d81: cmp rdi, r14
    *(bytes<0>*)<sym> = v7525;

    // 0x141d74d88: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7512;

    // 0x141d74d90: cmp r9, r14
    *(bytes<0>*)<sym> = v7558;

    // 0x141d74ded: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v7715;

    // 0x141d74e4d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v7822;

    // 0x1420b16b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v8021;

    // 0x1420b16c3: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v8048;

    // 0x1420b16f0: cmp r10, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x1420b1704: cmp r10, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x1420b170b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v8110;

    // 0x1420b1719: cmp r10, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x1420b1728: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8091;

    // 0x1420b172c: movzx edx, cl
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x1420b1770: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8226;

    // 0x1420b1778: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t534;
    *(uint8_t*)0x7fff001fed96 = t535;
    *(uint8_t*)0x7fff001fed95 = t536;
    *(uint8_t*)0x7fff001fed94 = t537;
    *(uint8_t*)0x7fff001fed93 = t538;
    *(uint8_t*)0x7fff001fed92 = t539;
    *(uint8_t*)0x7fff001fed91 = t540;
    *(uint64_t*)0x7fff001fed90 = v8243;

    // 0x1420b1784: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v8256;

    // 0x1420b178d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t548;
    *(uint8_t*)0x7fff001fedee = t549;
    *(uint8_t*)0x7fff001feded = t550;
    *(uint8_t*)0x7fff001fedec = t551;
    *(uint8_t*)0x7fff001fedeb = t552;
    *(uint8_t*)0x7fff001fedea = t553;
    *(uint8_t*)0x7fff001fede9 = t554;
    *(uint64_t*)0x7fff001fede8 = v8269;

    // 0x1420b1796: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8282;

    // 0x1420b17a2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t555;
    *(uint8_t*)0x7fff001fed46 = t556;
    *(uint8_t*)0x7fff001fed45 = t557;
    *(uint8_t*)0x7fff001fed44 = t558;
    *(uint8_t*)0x7fff001fed43 = t559;
    *(uint8_t*)0x7fff001fed42 = t560;
    *(uint8_t*)0x7fff001fed41 = t561;
    *(uint64_t*)0x7fff001fed40 = v8295;

    // 0x1420b17b9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v8310;

    // 0x1420b17cd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t569;
    *(uint8_t*)0x7fff001fed3e = t570;
    *(uint8_t*)0x7fff001fed3d = t571;
    *(uint8_t*)0x7fff001fed3c = t572;
    *(uint8_t*)0x7fff001fed3b = t573;
    *(uint8_t*)0x7fff001fed3a = t574;
    *(uint8_t*)0x7fff001fed39 = t575;
    *(uint64_t*)0x7fff001fed38 = v8325;

    // 0x1420b17dc: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t576;
    *(uint8_t*)0x7fff001fed2e = t577;
    *(uint8_t*)0x7fff001fed2d = t578;
    *(uint8_t*)0x7fff001fed2c = t579;
    *(uint8_t*)0x7fff001fed2b = t580;
    *(uint8_t*)0x7fff001fed2a = t581;
    *(uint8_t*)0x7fff001fed29 = t582;
    *(uint64_t*)0x7fff001fed28 = v8338;

    // 0x1420b17eb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t583;
    *(uint8_t*)0x7fff001fed26 = t584;
    *(uint8_t*)0x7fff001fed25 = t585;
    *(uint8_t*)0x7fff001fed24 = t586;
    *(uint8_t*)0x7fff001fed23 = t587;
    *(uint8_t*)0x7fff001fed22 = t588;
    *(uint8_t*)0x7fff001fed21 = t589;
    *(uint64_t*)0x7fff001fed20 = v8351;

    // 0x1420b17fc: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v8230;

    // 0x1420b1800: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v7364;

    // 0x1420b1847: cmp r10, rsi
    *(bytes<0>*)<sym> = t590;

    // 0x1420b18b2: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t591;
    *(uint8_t*)0x7fff001fedf6 = t592;
    *(uint8_t*)0x7fff001fedf5 = t593;
    *(uint8_t*)0x7fff001fedf4 = t594;
    *(uint8_t*)0x7fff001fedf3 = t595;
    *(uint8_t*)0x7fff001fedf2 = t596;
    *(uint8_t*)0x7fff001fedf1 = t597;
    *(uint64_t*)0x7fff001fedf0 = v8063;

    // 0x1420b18cc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v8308;

    // 0x1420b18f2: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v8468;

    // 0x1420b195b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v8323;

    // 0x1420b1978: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t598;
    *(uint8_t*)0x7fff001fee16 = t599;
    *(uint8_t*)0x7fff001fee15 = t600;
    *(uint8_t*)0x7fff001fee14 = t601;
    *(uint8_t*)0x7fff001fee13 = t602;
    *(uint8_t*)0x7fff001fee12 = t603;
    *(uint8_t*)0x7fff001fee11 = t604;
    *(uint64_t*)0x7fff001fee10 = v8830;

    // 0x1420b19c5: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b19cf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b19fa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8920;

    // 0x1420b1a1f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a26: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a42: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a53: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9183;

    // 0x1420b1a69: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9200;

    // 0x1420b1a82: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9217;

    // 0x1420b1aa9: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0x60;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0xb3;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0x12;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v9284;

    // 0x1420b1aea: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001ff00f = t605;
    *(uint8_t*)0x7fff001ff00e = t606;
    *(uint8_t*)0x7fff001ff00d = t607;
    *(uint8_t*)0x7fff001ff00c = t608;
    *(uint8_t*)0x7fff001ff00b = t609;
    *(uint8_t*)0x7fff001ff00a = t610;
    *(uint8_t*)0x7fff001ff009 = t611;
    *(uint64_t*)0x7fff001ff008 = v9343;

    // 0x1420b1bc8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x9e;
    *(uint8_t*)0x7fff001fed4e = 0x89;
    *(uint8_t*)0x7fff001fed4d = 0x1a;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x5d;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v9604;

    // 0x1420b1c1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x76334e05058f1d72;

    // 0x1420b1c2e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9720;

    // 0x1420b1ca4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe6;
    *(uint8_t*)0x7fff001fed76 = 0x5b;
    *(uint8_t*)0x7fff001fed75 = 0xfe;
    *(uint8_t*)0x7fff001fed74 = 0x80;
    *(uint8_t*)0x7fff001fed73 = 0x88;
    *(uint8_t*)0x7fff001fed72 = 0x3;
    *(uint8_t*)0x7fff001fed71 = 0x42;
    *(uint64_t*)0x7fff001fed70 = v9855;

    // 0x1420b1cea: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc8;
    *(uint8_t*)0x7fff001fed7e = 0xc9;
    *(uint8_t*)0x7fff001fed7d = 0x20;
    *(uint8_t*)0x7fff001fed7c = 0x43;
    *(uint8_t*)0x7fff001fed7b = 0x77;
    *(uint8_t*)0x7fff001fed7a = 0x43;
    *(uint8_t*)0x7fff001fed79 = 0x29;
    *(uint64_t*)0x7fff001fed78 = v9935;

    // 0x1420b1d30: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x79;
    *(uint8_t*)0x7fff001fed86 = 0xcb;
    *(uint8_t*)0x7fff001fed85 = 0x99;
    *(uint8_t*)0x7fff001fed84 = 0x47;
    *(uint8_t*)0x7fff001fed83 = 0xf4;
    *(uint8_t*)0x7fff001fed82 = 0x3f;
    *(uint8_t*)0x7fff001fed81 = 0xa2;
    *(uint64_t*)0x7fff001fed80 = v10015;

    // 0x1420b1d3f: mov ecx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x1420b1d42: and ecx, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x1420b1d45: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t614;
    *(uint8_t*)0x7fff001fedae = t615;
    *(uint8_t*)0x7fff001fedad = t616;
    *(uint8_t*)0x7fff001fedac = t617;
    *(uint8_t*)0x7fff001fedab = t618;
    *(uint8_t*)0x7fff001fedaa = t619;
    *(uint8_t*)0x7fff001feda9 = t620;
    *(uint64_t*)0x7fff001feda8 = v10045;

    // 0x1420b1d97: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10144;

    // 0x1420b1e66: mov ebx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x1420b1e80: movzx edi, bl
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x1420b1e83: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t623;
    *(uint8_t*)0x7fff001fedc6 = t624;
    *(uint8_t*)0x7fff001fedc5 = t625;
    *(uint8_t*)0x7fff001fedc4 = t626;
    *(uint8_t*)0x7fff001fedc3 = t627;
    *(uint8_t*)0x7fff001fedc2 = t628;
    *(uint8_t*)0x7fff001fedc1 = t629;
    *(uint64_t*)0x7fff001fedc0 = v10431;

    // 0x1420b1ecd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa09ef00862ced5e8;

    // 0x1420b1ee1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10538;

    // 0x1420b1f14: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x1a;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0xbe;
    *(uint8_t*)0x7fff001fed6c = 0xcd;
    *(uint8_t*)0x7fff001fed6b = 0xa8;
    *(uint8_t*)0x7fff001fed6a = 0x31;
    *(uint8_t*)0x7fff001fed69 = 0x6e;
    *(uint64_t*)0x7fff001fed68 = v10609;

    // 0x1420b1fd9: mov ebx, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x1420b1ff7: movzx r15d, bl
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x1420b1fff: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t633;
    *(uint8_t*)0x7fff001fee26 = t634;
    *(uint8_t*)0x7fff001fee25 = t635;
    *(uint8_t*)0x7fff001fee24 = t636;
    *(uint8_t*)0x7fff001fee23 = t637;
    *(uint8_t*)0x7fff001fee22 = t638;
    *(uint8_t*)0x7fff001fee21 = t639;
    *(uint64_t*)0x7fff001fee20 = v10878;

    // 0x1420b204b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2d2f1af15f1ed092;

    // 0x1420b20c5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11034;

    // 0x1420b20cc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t640;
    *(uint8_t*)0x7fff001fed8e = t641;
    *(uint8_t*)0x7fff001fed8d = t642;
    *(uint8_t*)0x7fff001fed8c = t643;
    *(uint8_t*)0x7fff001fed8b = t644;
    *(uint8_t*)0x7fff001fed8a = t645;
    *(uint8_t*)0x7fff001fed89 = t646;
    *(uint64_t*)0x7fff001fed88 = v11146;

    // 0x1420b20ed: mov ecx, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x1420b2117: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t648;
    *(uint8_t*)0x7fff001fee06 = t649;
    *(uint8_t*)0x7fff001fee05 = t650;
    *(uint8_t*)0x7fff001fee04 = t651;
    *(uint8_t*)0x7fff001fee03 = t618;
    *(uint8_t*)0x7fff001fee02 = t619;
    *(uint8_t*)0x7fff001fee01 = t620;
    *(uint64_t*)0x7fff001fee00 = v11246;

    // 0x1420b2181: and r12d, 0x66d920
    *(bytes<0>*)<sym> = t652;

    // 0x1420b2191: cmp rdx, rdi
    *(bytes<0>*)<sym> = t653;

    // 0x1420b2198: or r12d, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x1420b219b: cmp rdi, r8
    *(bytes<0>*)<sym> = t655;

    // 0x1420b219e: adc eax, 0
    *(bytes<0>*)<sym> = t656;

    // 0x1420b21a1: sub eax, r12d
    *(bytes<0>*)<sym> = t657;

    // 0x1420b21a4: add eax, 0x2336c90
    *(bytes<0>*)<sym> = t658;

    // 0x1420b21be: mov edx, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x1420b21e2: movzx edx, dil
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x1420b21f3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t661;
    *(uint8_t*)0x7fff001fedee = t662;
    *(uint8_t*)0x7fff001feded = t663;
    *(uint8_t*)0x7fff001fedec = t664;
    *(uint8_t*)0x7fff001fedeb = t665;
    *(uint8_t*)0x7fff001fedea = t666;
    *(uint8_t*)0x7fff001fede9 = t667;
    *(uint64_t*)0x7fff001fede8 = v11560;

    // 0x1420b2205: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t668;
    *(uint8_t*)0x7fff001fede6 = t669;
    *(uint8_t*)0x7fff001fede5 = t670;
    *(uint8_t*)0x7fff001fede4 = t671;
    *(uint8_t*)0x7fff001fede3 = t672;
    *(uint8_t*)0x7fff001fede2 = t673;
    *(uint8_t*)0x7fff001fede1 = t674;
    *(uint64_t*)0x7fff001fede0 = v11593;

    // 0x1420b220c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t675;
    *(uint8_t*)0x7fff001fedfe = t676;
    *(uint8_t*)0x7fff001fedfd = t677;
    *(uint8_t*)0x7fff001fedfc = t678;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = v11612;

    // 0x1420b226a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11725;

    // 0x1420b2292: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b229f: cmp r12, rax
    *(bytes<0>*)<sym> = v11768;

    // 0x1420b22bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t679;
    *(uint8_t*)0x7fff001fedd6 = t680;
    *(uint8_t*)0x7fff001fedd5 = t681;
    *(uint8_t*)0x7fff001fedd4 = t682;
    *(uint8_t*)0x7fff001fedd3 = t683;
    *(uint8_t*)0x7fff001fedd2 = t684;
    *(uint8_t*)0x7fff001fedd1 = t685;
    *(uint64_t*)0x7fff001fedd0 = v11859;

    // 0x1420b22da: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t686;
    *(uint8_t*)0x7fff001fee0e = t687;
    *(uint8_t*)0x7fff001fee0d = t688;
    *(uint8_t*)0x7fff001fee0c = t689;
    *(uint8_t*)0x7fff001fee0b = t690;
    *(uint8_t*)0x7fff001fee0a = t691;
    *(uint8_t*)0x7fff001fee09 = t692;
    *(uint64_t*)0x7fff001fee08 = v11901;

    // 0x1420b2410: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t693;
    *(uint8_t*)0x7fff001fee46 = t694;
    *(uint8_t*)0x7fff001fee45 = t695;
    *(uint8_t*)0x7fff001fee44 = t696;
    *(uint8_t*)0x7fff001fee43 = t697;
    *(uint8_t*)0x7fff001fee42 = t698;
    *(uint8_t*)0x7fff001fee41 = t699;
    *(uint64_t*)0x7fff001fee40 = v12246;

    // 0x1420b2414: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t700;
    *(uint8_t*)0x7fff001fee4e = t701;
    *(uint8_t*)0x7fff001fee4d = t702;
    *(uint8_t*)0x7fff001fee4c = t703;
    *(uint8_t*)0x7fff001fee4b = t704;
    *(uint8_t*)0x7fff001fee4a = t705;
    *(uint8_t*)0x7fff001fee49 = t706;
    *(uint64_t*)0x7fff001fee48 = v11315;

    // 0x1420b241d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t707;
    *(uint8_t*)0x7fff001fee76 = t708;
    *(uint8_t*)0x7fff001fee75 = t709;
    *(uint8_t*)0x7fff001fee74 = t710;
    *(uint8_t*)0x7fff001fee73 = t711;
    *(uint8_t*)0x7fff001fee72 = t712;
    *(uint8_t*)0x7fff001fee71 = t713;
    *(uint64_t*)0x7fff001fee70 = v12270;

    // 0x1420b2426: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t714;
    *(uint8_t*)0x7fff001fee8e = t715;
    *(uint8_t*)0x7fff001fee8d = t716;
    *(uint8_t*)0x7fff001fee8c = t717;
    *(uint8_t*)0x7fff001fee8b = t718;
    *(uint8_t*)0x7fff001fee8a = t719;
    *(uint8_t*)0x7fff001fee89 = t720;
    *(uint64_t*)0x7fff001fee88 = v12283;

    // 0x1420b242f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12296;

    // 0x1420b2438: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v12309;

    // 0x1420b2444: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t728;
    *(uint8_t*)0x7fff001fef36 = t729;
    *(uint8_t*)0x7fff001fef35 = t730;
    *(uint8_t*)0x7fff001fef34 = t731;
    *(uint8_t*)0x7fff001fef33 = t732;
    *(uint8_t*)0x7fff001fef32 = t733;
    *(uint8_t*)0x7fff001fef31 = t734;
    *(uint64_t*)0x7fff001fef30 = v12322;

    // 0x1420b244c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t735;
    *(uint8_t*)0x7fff001fef46 = t736;
    *(uint8_t*)0x7fff001fef45 = t737;
    *(uint8_t*)0x7fff001fef44 = t738;
    *(uint8_t*)0x7fff001fef43 = t739;
    *(uint8_t*)0x7fff001fef42 = t740;
    *(uint8_t*)0x7fff001fef41 = t741;
    *(uint64_t*)0x7fff001fef40 = v12005;

    // 0x1420b2498: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v12416;

    // 0x1420b24b5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t749;
    *(uint8_t*)0x7fff001fefb6 = t750;
    *(uint8_t*)0x7fff001fefb5 = t751;
    *(uint8_t*)0x7fff001fefb4 = t752;
    *(uint8_t*)0x7fff001fefb3 = t753;
    *(uint8_t*)0x7fff001fefb2 = t754;
    *(uint8_t*)0x7fff001fefb1 = t755;
    *(uint64_t*)0x7fff001fefb0 = v12451;

    // 0x1420b2540: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v12612;

    // 0x140429298: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x14042929d;

    // 0x1404292a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1404292a9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v12843;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v12851;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12883;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v12881;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xc0a0556920170f5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xc0a0556920170f5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xc0a0556920170f5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xc0a0556920170f60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xc0a0556920170f62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xc0a0556920170f64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xc0a0556920170f66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xc0a0556920170f68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xc0a0556920170f6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xc0a0556920170f6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xc0a0556920170f6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xc0a0556920170f70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xc0a0556920170f72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xc0a0556920170f74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xc0a0556920170f76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xc0a0556920170f78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xc0a0556920170f7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xc0a0556920170f7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xc0a0556920170f7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xc0a0556920170f80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xc0a0556920170f82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xc0a0556920170f84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xc0a0556920170f86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xc0a0556920170f88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xc0a0556920170f8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xc0a0556920170f8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xc0a0556920170f8e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xc0a0556920170f90: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xc0a0556920170f92: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xc0a0556920170f94: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xc0a0556920170f96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xc0a0556920170f98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xc0a0556920170f9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xc0a0556920170f9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xc0a0556920170f9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xc0a0556920170fa0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xc0a0556920170fa2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xc0a0556920170fa4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xc0a0556920170fa6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xc0a0556920170fa8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xc0a0556920170faa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;
```
