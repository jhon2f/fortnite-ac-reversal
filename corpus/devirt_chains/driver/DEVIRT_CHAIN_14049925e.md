# Devirtualized pseudocode — chain driver_14049925e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049925e` |
| seed | `0xb921e9b34c58ebd3` |
| insns_emulated | `4000` |
| expected_insns | `9990` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14276931b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3633 |
| raw mem_writes | 2283 |
| stmts after lifting | 5916 |
| constant-only writes before fold | 4365 |
| constant-only writes after fold  | 4365 |
| byte-stores coalesced | 216 |
| stmts killed by DCE | 2938 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xffffffffffffffff
   r12 = 0x9c4edcb2d2b2aaa5
   r13 = 0xffffffffffff
   rsp = 0x7fff001fea10
   rip = 0x14276931d
```

## CSE common sub-expressions

```
    t1 = (v2870 - v2864)
    t2 = (v2874 - v3157)
    t3 = (v3172 + v3164)
    t4 = (v3157 + v2864)
    t5 = (v3186 + v3182)
    t6 = (v3045 - v3767)
    t7 = (v12752 - v12733)
    t8 = (v13688 ^ v13684)
    t9 = (v13690 * v13684)
   t10 = (v13701 >> 0x3c)
   t11 = (v13710 >> 0x20)
   t12 = (v13712 >> (zext<64>(extract<7:0>(v13703)) & 0x3f))
   t13 = (v13719 ^ v13697)
   t14 = (v13734 * v13684)
   t15 = (v13745 ^ v13749)
   t16 = (v13751 * v13749)
   t17 = (v13762 >> 0x3c)
   t18 = (v13771 >> 0x20)
   t19 = (v13773 >> (zext<64>(extract<7:0>(v13764)) & 0x3f))
   t20 = (v13780 ^ v13758)
   t21 = (v13787 * v13749)
   t22 = (v13794 ^ v13741)
   t23 = (v13805 ^ v13798)
   t24 = (v13814 ^ v13816)
   t25 = (v13818 * v13816)
   t26 = (v13829 >> 0x3c)
   t27 = (v13838 >> 0x20)
   t28 = (v13840 >> (zext<64>(extract<7:0>(v13831)) & 0x3f))
   t29 = (v13847 ^ v13825)
   t30 = (v13854 * v13816)
   t31 = (v13861 ^ v13741)
   t32 = (v13872 ^ v13874)
   t33 = (v13876 * v13874)
   t34 = (v13887 >> 0x3c)
   t35 = (v13896 >> 0x20)
   t36 = (v13898 >> (zext<64>(extract<7:0>(v13889)) & 0x3f))
   t37 = (v13912 ^ v13865)
   t38 = (v13914 | v13807)
   t39 = (v13905 ^ v13883)
   t40 = (v13928 * v13874)
   t41 = (v13935 ^ v13741)
   t42 = (v13946 ^ v13939)
   t43 = (v13948 | v13921)
   t44 = concat(0x0, ((v14003 == 1) ? 0x1 : 0x0))
   t45 = (v14007 ^ v14009)
   t46 = (v14011 * v14009)
   t47 = (v14022 >> 0x3c)
   t48 = (v14031 >> 0x20)
   t49 = (v14033 >> (zext<64>(extract<7:0>(v14024)) & 0x3f))
   t50 = (v14040 ^ v14018)
   t51 = (v14047 * v14009)
   t52 = (v14054 ^ v13741)
   t53 = (v14058 - v14065)
   t54 = (v14115 + v14067)
   t55 = zext<?>(v14373)
   t56 = (v14117 * v14374)
   t57 = (v14396 - v14392)
   t58 = (v14412 + v14404)
   t59 = (v14414 + v14461)
   t60 = (v13987 + v14392)
   t61 = (v14535 + v14523)
   t62 = (v14549 ^ v14545)
   t63 = (v14551 * v14545)
   t64 = (v14562 >> 0x3c)
   t65 = (v14571 >> 0x20)
   t66 = (v14573 >> (zext<64>(extract<7:0>(v14564)) & 0x3f))
   t67 = (v14587 - v14537)
   t68 = (v14580 ^ v14558)
   t69 = (v14597 * v14545)
   t70 = (v14610 ^ v14608)
   t71 = (v14612 * v14608)
   t72 = (v14623 >> 0x3c)
   t73 = (v14632 >> 0x20)
   t74 = (v14634 >> (zext<64>(extract<7:0>(v14625)) & 0x3f))
   t75 = (v14641 ^ v14619)
   t76 = (v14648 * v14608)
   t77 = (v14683 ^ v14604)
   t78 = concat(0x0, ((v14709 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v14713)
   t80 = (v14725 ^ v14723)
   t81 = (v14727 * v14723)
   t82 = (v14738 >> 0x3c)
   t83 = (v14747 >> 0x20)
   t84 = (v14749 >> (zext<64>(extract<7:0>(v14740)) & 0x3f))
   t85 = (v14756 ^ v14734)
   t86 = (v14763 * v14723)
   t87 = zext<?>(v14776)
   t88 = (v14770 ^ v14604)
   t89 = concat(0x0, ((v14806 == 1) ? 0x1 : 0x0))
   t90 = (v14821 ^ v14817)
   t91 = (v14823 * v14817)
   t92 = (v14834 >> 0x3c)
   t93 = (v14843 >> 0x20)
   t94 = (v14845 >> (zext<64>(extract<7:0>(v14836)) & 0x3f))
   t95 = (v14852 ^ v14830)
   t96 = (v14859 * v14817)
   t97 = (v14866 ^ v14604)
   t98 = concat(0x0, ((v14892 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v14896)
  t100 = (v14908 ^ v14906)
  t101 = (v14910 * v14906)
  t102 = (v14921 >> 0x3c)
  t103 = (v14930 >> 0x20)
  t104 = (v14932 >> (zext<64>(extract<7:0>(v14923)) & 0x3f))
  t105 = zext<?>(v14946)
  t106 = zext<?>(v14949)
  t107 = zext<?>(v14957)
  t108 = (v14939 ^ v14917)
  t109 = (v14967 * v14906)
  t110 = (v14974 ^ v14604)
  t111 = (v14996 - v14065)
  t112 = (v14998 - v14392)
  t113 = (v15006 - v14523)
  t114 = (v15014 - v14679)
  t115 = (v15030 + v15022)
  t116 = (v15040 + v14527)
  t117 = (v15048 + v14523)
  t118 = (v15056 + v14679)
  t119 = (v15072 + v15064)
  t120 = zext<?>(v15084)
  t121 = (v15032 * v14965)
  t122 = (v15093 ^ v15091)
  t123 = (v15095 * v15091)
  t124 = (v15106 >> 0x3c)
  t125 = (v15115 >> 0x20)
  t126 = (v15117 >> (zext<64>(extract<7:0>(v15108)) & 0x3f))
  t127 = (v15082 + v15087)
  t128 = (v15124 ^ v15102)
  t129 = (v15150 * v15091)
  t130 = (v15163 ^ v15161)
  t131 = (v15165 * v15161)
  t132 = (v15176 >> 0x3c)
  t133 = (v15185 >> 0x20)
  t134 = (v15187 >> (zext<64>(extract<7:0>(v15178)) & 0x3f))
  t135 = (v15194 ^ v15172)
  t136 = (v15201 * v15161)
  t137 = (v15157 ^ v15208)
  t138 = (v15219 ^ v15212)
  t139 = (v15230 ^ v15228)
  t140 = (v15232 * v15228)
  t141 = (v15243 >> 0x3c)
  t142 = (v15252 >> 0x20)
  t143 = (v15254 >> (zext<64>(extract<7:0>(v15245)) & 0x3f))
  t144 = (v15261 ^ v15239)
  t145 = (v15268 * v15228)
  t146 = (v15275 ^ v15208)
  t147 = (v15286 ^ v15279)
  t148 = (v15085 ^ v15295)
  t149 = (v15297 * v15295)
  t150 = (v15308 >> 0x3c)
  t151 = (v15317 >> 0x20)
  t152 = (v15319 >> (zext<64>(extract<7:0>(v15310)) & 0x3f))
  t153 = (v15288 | v15221)
  t154 = (v15326 ^ v15304)
  t155 = (v15340 * v15295)
  t156 = (v15347 ^ v15208)
  t157 = (v15358 ^ v15351)
  t158 = (v15360 | v15333)
  t159 = concat(0x0, ((v15372 == 0) ? 0x1 : 0x0))
  t160 = (v15391 & 0xffffffffffffff00)
  t161 = (v15393 | v15376)
  t162 = (v15407 * v15400)
  t163 = (v15413 * v15400)
  t164 = (v15415 + v15389)
  t165 = concat(extract<63:8>(v15389), 0x0)
  t166 = (v15440 | v14965)
  t167 = (v15419 * v15542)
  t168 = (v15549 + v15409)
  t169 = (v15596 * v15598)
  t170 = (v15598 - v15604)
  t171 = (v15625 * v15606)
  t172 = (v15600 - v15604)
  t173 = (v15643 + v15604)
  t174 = (v15647 - v15643)
  t175 = (v15606 - v15643)
  t176 = (v15655 + v15673)
  t177 = (v15665 - v15673)
  t178 = (v14965 | v15427)
  t179 = (v15685 * v15693)
  t180 = (v15711 + v15677)
  t181 = (v15734 * v15553)
  t182 = (v15740 + v15736)
  t183 = (v15742 * v2991)
  t184 = (v15623 | v13959)
  t185 = (v15957 * v16187)
  t186 = (v15884 + v16205)
  t187 = (v18796 + v15376)
  t188 = (v18811 * v18803)
  t189 = (v18817 - v16205)
  t190 = (v18813 - v16220)
  t191 = (v16220 + v18837)
  t192 = (v18819 - v18837)
  t193 = (v18849 * v18857)
  t194 = (v18859 + v18841)
  t195 = (v18882 | v13549)
  t196 = (v18884 | v16187)
  t197 = (v18900 | v18891)
  t198 = (v18907 | v18835)
  t199 = (v18921 * v18914)
  t200 = (v18927 + v18923)
  t201 = (v18929 * v2864)
  t202 = (v18952 * v15542)
  t203 = (v19040 + v18954)
  t204 = (v19050 * v3019)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2838)
  t290 = extract<55:48>(v2838)
  t291 = extract<47:40>(v2838)
  t292 = extract<39:32>(v2838)
  t293 = extract<31:24>(v2838)
  t294 = extract<23:16>(v2838)
  t295 = extract<15:8>(v2838)
  t296 = extract<63:56>(v2851)
  t297 = extract<55:48>(v2851)
  t298 = extract<47:40>(v2851)
  t299 = extract<39:32>(v2851)
  t300 = extract<31:24>(v2851)
  t301 = extract<23:16>(v2851)
  t302 = extract<15:8>(v2851)
  t303 = extract<63:56>(v2864)
  t304 = extract<55:48>(v2864)
  t305 = extract<47:40>(v2864)
  t306 = extract<39:32>(v2864)
  t307 = extract<31:24>(v2864)
  t308 = extract<23:16>(v2864)
  t309 = extract<15:8>(v2864)
  t310 = extract<63:56>(v2978)
  t311 = extract<55:48>(v2978)
  t312 = extract<47:40>(v2978)
  t313 = extract<39:32>(v2978)
  t314 = extract<31:24>(v2978)
  t315 = extract<23:16>(v2978)
  t316 = extract<15:8>(v2978)
  t317 = extract<63:56>(v3019)
  t318 = extract<55:48>(v3019)
  t319 = extract<47:40>(v3019)
  t320 = extract<39:32>(v3019)
  t321 = extract<31:24>(v3019)
  t322 = extract<23:16>(v3019)
  t323 = extract<15:8>(v3019)
  t324 = extract<63:56>(v3032)
  t325 = extract<55:48>(v3032)
  t326 = extract<47:40>(v3032)
  t327 = extract<39:32>(v3032)
  t328 = extract<31:24>(v3032)
  t329 = extract<23:16>(v3032)
  t330 = extract<15:8>(v3032)
  t331 = extract<63:56>(v3073)
  t332 = extract<55:48>(v3073)
  t333 = extract<47:40>(v3073)
  t334 = extract<39:32>(v3073)
  t335 = extract<31:24>(v3073)
  t336 = extract<23:16>(v3073)
  t337 = extract<15:8>(v3073)
  t338 = extract<63:56>(v3769)
  t339 = extract<55:48>(v3769)
  t340 = extract<47:40>(v3769)
  t341 = extract<39:32>(v3769)
  t342 = extract<31:24>(v3769)
  t343 = extract<23:16>(v3769)
  t344 = extract<15:8>(v3769)
  t345 = extract<63:56>(v12733)
  t346 = extract<55:48>(v12733)
  t347 = extract<47:40>(v12733)
  t348 = extract<39:32>(v12733)
  t349 = extract<31:24>(v12733)
  t350 = extract<23:16>(v12733)
  t351 = extract<15:8>(v12733)
  t352 = extract<63:56>(v12768)
  t353 = extract<55:48>(v12768)
  t354 = extract<47:40>(v12768)
  t355 = extract<39:32>(v12768)
  t356 = extract<31:24>(v12768)
  t357 = extract<23:16>(v12768)
  t358 = extract<15:8>(v12768)
  t359 = (extract<31:0>(v14005) & 0x1)
  t360 = extract<63:56>(v14374)
  t361 = extract<55:48>(v14374)
  t362 = extract<47:40>(v14374)
  t363 = extract<39:32>(v14374)
  t364 = extract<31:24>(v14373)
  t365 = extract<23:16>(v14373)
  t366 = extract<15:8>(v14373)
  t367 = (v14687 - v14694)
  t368 = extract<31:0>(v14711)
  t369 = ((v14709 == 1) ? 0x1 : 0x0)
  t370 = (v14713 & 0x1)
  t371 = (v14784 - v14791)
  t372 = extract<31:0>(v14808)
  t373 = (v14870 - v14877)
  t374 = extract<31:0>(v14894)
  t375 = (v14946 & v14896)
  t376 = (v14949 & v14776)
  t377 = extract<63:56>(v14978)
  t378 = extract<55:48>(v14978)
  t379 = extract<47:40>(v14978)
  t380 = extract<39:32>(v14978)
  t381 = extract<31:24>(v14978)
  t382 = extract<23:16>(v14978)
  t383 = extract<15:8>(v14978)
  t384 = extract<31:0>(v2978)
  t385 = extract<63:56>(v15131)
  t386 = extract<55:48>(v15131)
  t387 = extract<47:40>(v15131)
  t388 = extract<39:32>(v15131)
  t389 = extract<31:24>(v15131)
  t390 = extract<23:16>(v15131)
  t391 = extract<15:8>(v15131)
  t392 = extract<63:56>(v15542)
  t393 = extract<55:48>(v15542)
  t394 = extract<47:40>(v15542)
  t395 = extract<39:32>(v15542)
  t396 = extract<31:24>(v15542)
  t397 = extract<23:16>(v15542)
  t398 = extract<15:8>(v15542)
  t399 = extract<63:56>(v15566)
  t400 = extract<55:48>(v15566)
  t401 = extract<47:40>(v15566)
  t402 = extract<39:32>(v15566)
  t403 = extract<31:24>(v15566)
  t404 = extract<23:16>(v15566)
  t405 = extract<15:8>(v15566)
  t406 = extract<63:56>(v15625)
  t407 = extract<55:48>(v15625)
  t408 = extract<47:40>(v15625)
  t409 = extract<39:32>(v15625)
  t410 = extract<63:56>(v15693)
  t411 = extract<55:48>(v15693)
  t412 = extract<47:40>(v15693)
  t413 = extract<39:32>(v15693)
  t414 = extract<31:24>(v15693)
  t415 = extract<23:16>(v15693)
  t416 = extract<15:8>(v15693)
  t417 = extract<63:56>(v15715)
  t418 = extract<55:48>(v15715)
  t419 = extract<47:40>(v15715)
  t420 = extract<39:32>(v15715)
  t421 = extract<31:24>(v15715)
  t422 = extract<23:16>(v15715)
  t423 = extract<15:8>(v15715)
  t424 = extract<63:56>(v15750)
  t425 = extract<55:48>(v15750)
  t426 = extract<47:40>(v15750)
  t427 = extract<39:32>(v15750)
  t428 = extract<31:24>(v15750)
  t429 = extract<23:16>(v15750)
  t430 = extract<15:8>(v15750)
  t431 = extract<63:56>(v16187)
  t432 = extract<55:48>(v16187)
  t433 = extract<47:40>(v16187)
  t434 = extract<39:32>(v16187)
  t435 = extract<31:24>(v16187)
  t436 = extract<23:16>(v16187)
  t437 = extract<15:8>(v16187)
  t438 = extract<63:56>(v16205)
  t439 = extract<55:48>(v16205)
  t440 = extract<47:40>(v16205)
  t441 = extract<39:32>(v16205)
  t442 = extract<31:24>(v16205)
  t443 = extract<23:16>(v16205)
  t444 = extract<15:8>(v16205)
  t445 = extract<63:56>(v18863)
  t446 = extract<55:48>(v18863)
  t447 = extract<47:40>(v18863)
  t448 = extract<39:32>(v18863)
  t449 = extract<31:24>(v18863)
  t450 = extract<23:16>(v18863)
  t451 = extract<15:8>(v18863)
  t452 = extract<63:56>(v18937)
  t453 = extract<55:48>(v18937)
  t454 = extract<47:40>(v18937)
  t455 = extract<39:32>(v18937)
  t456 = extract<31:24>(v18937)
  t457 = extract<23:16>(v18937)
  t458 = extract<15:8>(v18937)
  t459 = extract<63:56>(v19269)
  t460 = extract<55:48>(v19269)
  t461 = extract<47:40>(v19269)
  t462 = extract<39:32>(v19269)
  t463 = extract<31:24>(v19269)
  t464 = extract<23:16>(v19269)
  t465 = extract<15:8>(v19269)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b25395: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427655f0: mov rbp, rsp
    rbp = v2803;

    // 0x1427655f3: sub rsp, 0x420
    rsp = 0x7fff001fea10;

    // 0x1427655fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142765605: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142765611: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14276561d: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142765625: mov rdx, qword ptr [r12 + 0x1ac]
    rdx = v2764;

    // 0x142765634: mov rax, rsi
    rax = v2868;

    // 0x142765637: mov r10, rsi
    r10 = v2868;

    // 0x14276563a: sub rax, r8
    rax = t1;

    // 0x14276568f: mov rcx, rsi
    rcx = v2968;

    // 0x142765692: mov r11, rsi
    r11 = v2968;

    // 0x142765695: imul rcx, rax
    rcx = v2874;

    // 0x142765699: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1427656a8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1427656b7: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1427656bf: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1427656cb: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1427656da: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1427656e9: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14276570f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142765748: mov rsi, qword ptr [r12 + 0x19c]
    rsi = v2736;

    // 0x142765757: mov rsi, qword ptr [r12 + 0x1a4]
    rsi = v2749;

    // 0x142765766: movdqu xmm0, xmmword ptr [rcx + r8]
    zmm0 = 0x0;

    // 0x142765776: mov rsi, rdx
    rsi = v2866;

    // 0x14276577c: sub rax, rcx
    rax = t2;

    // 0x142765789: add rdx, rax
    rdx = t3;

    // 0x14276578c: imul rdx, r11
    rdx = v3174;

    // 0x142765790: add rcx, r8
    rcx = t4;

    // 0x142765793: add rcx, rdx
    rcx = t5;

    // 0x1427657b3: mov r9, rsi
    r9 = v3155;

    // 0x1427657bd: mov rcx, r10
    rcx = v2872;

    // 0x1427657c3: mov rdx, rcx
    rdx = v3237;

    // 0x1427657d6: imul rsi, r11
    rsi = v3257;

    // 0x1427657da: mov r13, r11
    r13 = v2972;

    // 0x1427657e7: mov r8, rdi
    r8 = v3004;

    // 0x14276582a: mov rcx, r9
    rcx = v3344;

    // 0x142765831: mov rsi, rcx
    rsi = v3348;

    // 0x142765840: mov rcx, r11
    rcx = v3368;

    // 0x142765853: mov rsi, r9
    rsi = v3344;

    // 0x14276586d: mov rsi, r9
    rsi = v3344;

    // 0x14276588e: mov rsi, r9
    rsi = v3344;

    // 0x1427658a0: or rcx, rsi
    rcx = v3512;

    // 0x1427658a3: mov rsi, r11
    rsi = v3368;

    // 0x1427658c6: or rcx, rsi
    rcx = v3557;

    // 0x1427658e3: or rcx, rsi
    rcx = v3582;

    // 0x1427658e6: mov rsi, r9
    rsi = v3344;

    // 0x1427658ed: mov r15, rsi
    r15 = v3607;

    // 0x1427658f0: mov r10, rsi
    r10 = v3607;

    // 0x1427658fe: or r15, rcx
    r15 = v3598;

    // 0x142765901: imul rdx, r13
    rdx = v3334;

    // 0x14276590f: mov rdi, r15
    rdi = v3636;

    // 0x142765912: mov r13, r15
    r13 = v3636;

    // 0x142765915: xor rdi, rsi
    rdi = v3647;

    // 0x14276591c: mov rcx, rdi
    rcx = v3660;

    // 0x142765923: mov r15, rdi
    r15 = v3660;

    // 0x142765944: mov rsi, r13
    rsi = v3651;

    // 0x142765947: xor rsi, rdx
    rsi = v3716;

    // 0x14276594e: mov rcx, rsi
    rcx = v3727;

    // 0x142765955: mov rdi, rsi
    rdi = v3727;

    // 0x14276596a: sub rbx, rcx
    rbx = t6;

    // 0x142765974: mov rcx, r9
    rcx = v3344;

    // 0x142765982: mov rcx, r9
    rcx = v3344;

    // 0x142765989: mov r8, rcx
    r8 = v3810;

    // 0x142765993: mov rcx, r9
    rcx = v3344;

    // 0x1427659ad: mov rdx, r10
    rdx = v3616;

    // 0x1427659f3: mov rsi, r13
    rsi = v3651;

    // 0x1427659f6: xor rsi, rdx
    rsi = v3938;

    // 0x1427659fd: mov rcx, rsi
    rcx = v3960;

    // 0x142765a04: mov rdi, rsi
    rdi = v3960;

    // 0x142765a0b: shr rdi, cl
    rdi = v3975;

    // 0x142765a18: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x142765a4c: mov rdi, rdx
    rdi = v4059;

    // 0x142765a60: mov rax, r13
    rax = v3651;

    // 0x142765a63: xor rax, rsi
    rax = v4074;

    // 0x142765a6a: mov rcx, rax
    rcx = v4085;

    // 0x142765a71: mov rdx, rax
    rdx = v4085;

    // 0x142765add: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x142765ae2: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x142765afa: mov rax, rdx
    rax = v4280;

    // 0x142765afd: mov rdi, rdx
    rdi = v4280;

    // 0x142765b0b: or r11, rax
    r11 = v4297;

    // 0x142765b24: mov r13, r8
    r13 = v4266;

    // 0x142765b6c: or r11, r8
    r11 = v4446;

    // 0x142765bcb: or r11, rax
    r11 = v4609;

    // 0x142765bdf: mov rax, rcx
    rax = v4658;

    // 0x142765be2: mov rsi, rcx
    rsi = v4658;

    // 0x142765bfd: or r11, rax
    r11 = v4675;

    // 0x142765c4a: or r11, rsi
    r11 = v4802;

    // 0x142765ca5: or r11, rax
    r11 = v4968;

    // 0x142765cad: mov rax, rcx
    rax = v4991;

    // 0x142765cb0: mov r14, rcx
    r14 = v4991;

    // 0x142765cc3: mov r10, rdi
    r10 = v5015;

    // 0x142765cd4: mov rax, r9
    rax = v5036;

    // 0x142765ce8: or r11, rax
    r11 = v5040;

    // 0x142765ceb: mov rcx, r15
    rcx = v4270;

    // 0x142765cf2: mov rsi, r15
    rsi = v4270;

    // 0x142765d01: mov rbx, r13
    rbx = v4352;

    // 0x142765d25: mov rdx, rdi
    rdx = v5015;

    // 0x142765d79: or r11, r8
    r11 = v5268;

    // 0x142765d82: mov rax, qword ptr [rbp - 0x38]
    rax = v4270;

    // 0x142765d8e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4991;

    // 0x142765d99: mov r8, qword ptr [rbp - 0x30]
    r8 = v4352;

    // 0x142765def: or r11, rax
    r11 = v5446;

    // 0x142765df8: mov rax, rdx
    rax = v5477;

    // 0x142765dfb: mov r9, rdx
    r9 = v5477;

    // 0x142765e16: or r11, rax
    r11 = v5494;

    // 0x142765e36: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5143;

    // 0x142765e61: or r11, rax
    r11 = v5605;

    // 0x142765e6d: mov rax, rdi
    rax = v5572;

    // 0x142765eb0: or r11, rax
    r11 = v5755;

    // 0x142765ebd: mov rdx, r11
    rdx = v5771;

    // 0x142765ec0: xor rdx, rax
    rdx = v5778;

    // 0x142765ec7: mov rcx, rdx
    rcx = v5789;

    // 0x142765ece: mov rsi, rdx
    rsi = v5789;

    // 0x142765edf: mov rdi, rsi
    rdi = v5825;

    // 0x142765eec: mov rdx, r11
    rdx = v5771;

    // 0x142765eef: xor rdx, rax
    rdx = v5831;

    // 0x142765ef6: mov rcx, rdx
    rcx = v5842;

    // 0x142765efd: mov rsi, rdx
    rsi = v5842;

    // 0x142765f11: mov r8, rdi
    r8 = v5829;

    // 0x142765f44: mov rdx, r11
    rdx = v5771;

    // 0x142765f4e: xor rdx, rax
    rdx = v5939;

    // 0x142765f55: mov rcx, rdx
    rcx = v5961;

    // 0x142765f5c: mov rsi, rdx
    rsi = v5961;

    // 0x142765f6d: mov r9, qword ptr [rbp - 0x20]
    r9 = v4313;

    // 0x142765fae: xor r11, rax
    r11 = v6076;

    // 0x142765fb5: mov rcx, r11
    rcx = v6085;

    // 0x142765fbc: mov rsi, r11
    rsi = v6085;

    // 0x142766006: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4352;

    // 0x142766015: mov r9, qword ptr [rbp - 0x28]
    r9 = v5015;

    // 0x14276601f: mov rax, qword ptr [rbp - 0x38]
    rax = v4270;

    // 0x14276602b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4991;

    // 0x142766043: mov r8, rdx
    r8 = v6205;

    // 0x14276604f: mov r15, r9
    r15 = v6223;

    // 0x142766057: mov r14, rax
    r14 = v6234;

    // 0x142766065: mov r9, rcx
    r9 = v6252;

    // 0x1427660b3: mov r12, r9
    r12 = v6335;

    // 0x1427660ea: mov r9, r8
    r9 = v6288;

    // 0x1427660f9: mov r8, r15
    r8 = v6306;

    // 0x142766106: mov rbx, r14
    rbx = v6317;

    // 0x142766133: mov r13, r9
    r13 = v6597;

    // 0x142766145: mov rdi, r14
    rdi = v6317;

    // 0x142766150: mov r11, r12
    r11 = v6477;

    // 0x1427661a0: mov r9, r8
    r9 = v6615;

    // 0x1427661b2: mov rdi, r11
    rdi = v6754;

    // 0x1427661f9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3368;

    // 0x1427662d5: mov r12, r11
    r12 = v6754;

    // 0x14276637b: mov rcx, rdx
    rcx = v7721;

    // 0x14276637e: mov rdi, rdx
    rdi = v7721;

    // 0x14276638c: or rsi, rcx
    rsi = v7738;

    // 0x1427663ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6736;

    // 0x1427663b6: mov r9, rdi
    r9 = v7810;

    // 0x1427663d8: or rsi, rdi
    rsi = v7849;

    // 0x142766434: or rsi, rax
    rsi = v7994;

    // 0x14276643c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3368;

    // 0x142766446: mov rax, rdi
    rax = v8031;

    // 0x14276645a: or rsi, rax
    rsi = v8035;

    // 0x142766470: mov r11, r8
    r11 = v8021;

    // 0x1427664b2: or rsi, r8
    rsi = v8173;

    // 0x14276650e: or rsi, rax
    rsi = v8339;

    // 0x142766521: mov rcx, rdx
    rcx = v8376;

    // 0x142766524: mov rdi, rdx
    rdi = v8376;

    // 0x14276653f: or rsi, rcx
    rsi = v8393;

    // 0x142766596: or rsi, rdi
    rsi = v8519;

    // 0x1427665e7: or rsi, rax
    rsi = v8652;

    // 0x1427665ea: mov r13, qword ptr [rbp - 0x38]
    r13 = v4270;

    // 0x1427665ee: mov rax, r13
    rax = v8675;

    // 0x1427665f5: mov r15, qword ptr [rbp - 0x30]
    r15 = v4352;

    // 0x1427665f9: mov r9, r15
    r9 = v8686;

    // 0x142766608: mov rax, rdx
    rax = v8707;

    // 0x14276660b: mov rdi, rdx
    rdi = v8707;

    // 0x142766626: or rsi, rax
    rsi = v8724;

    // 0x14276662f: mov rax, r13
    rax = v8675;

    // 0x14276663b: mov r8, r15
    r8 = v8686;

    // 0x14276667c: or rsi, rdi
    rsi = v8860;

    // 0x142766684: mov rdi, r13
    rdi = v8675;

    // 0x14276668b: mov r10, r15
    r10 = v8686;

    // 0x1427666d7: or rsi, rax
    rsi = v9011;

    // 0x1427666e4: mov rdx, rsi
    rdx = v9027;

    // 0x1427666e7: xor rdx, rax
    rdx = v9034;

    // 0x1427666ee: mov rcx, rdx
    rcx = v9045;

    // 0x1427666f5: mov rdi, rdx
    rdi = v9045;

    // 0x142766706: mov r8, rdi
    r8 = v9081;

    // 0x142766713: mov rdx, rsi
    rdx = v9027;

    // 0x142766716: xor rdx, rax
    rdx = v9087;

    // 0x14276671d: mov rcx, rdx
    rcx = v9098;

    // 0x142766724: mov rdi, rdx
    rdi = v9098;

    // 0x142766738: mov r10, r8
    r10 = v9085;

    // 0x142766768: mov rax, rsi
    rax = v9027;

    // 0x142766772: xor rax, r8
    rax = v9195;

    // 0x142766779: mov rcx, rax
    rcx = v9217;

    // 0x142766780: mov rdx, rax
    rdx = v9217;

    // 0x14276678d: mov r9, qword ptr [rbp - 0x20]
    r9 = v6187;

    // 0x1427667d0: xor rsi, rax
    rsi = v9332;

    // 0x1427667d7: mov rcx, rsi
    rcx = v9341;

    // 0x1427667de: mov rdi, rsi
    rdi = v9341;

    // 0x142766825: mov rax, r13
    rax = v8675;

    // 0x142766833: mov r14, r12
    r14 = v7436;

    // 0x142766836: mov rax, r12
    rax = v7436;

    // 0x142766843: mov rdx, r15
    rdx = v8686;

    // 0x142766846: mov rcx, r15
    rcx = v8686;

    // 0x142766854: mov r12, qword ptr [rbp - 0x28]
    r12 = v5015;

    // 0x142766858: mov r9, r12
    r9 = v9523;

    // 0x142766865: mov rcx, r13
    rcx = v8675;

    // 0x142766868: mov r15, r13
    r15 = v8675;

    // 0x142766873: mov rcx, r14
    rcx = v9481;

    // 0x142766876: mov r13, r14
    r13 = v9481;

    // 0x142766884: mov rsi, rdx
    rsi = v9501;

    // 0x142766887: mov r11, rdx
    r11 = v9501;

    // 0x142766895: mov rdx, r12
    rdx = v9523;

    // 0x142766898: mov r14, r12
    r14 = v9523;

    // 0x1427668c8: mov rax, r15
    rax = v9552;

    // 0x1427668d6: mov rax, r13
    rax = v9574;

    // 0x1427668dd: mov rsi, r11
    rsi = v9594;

    // 0x1427668e8: mov r11, r12
    r11 = v9523;

    // 0x142766927: mov rax, r15
    rax = v9552;

    // 0x142766935: mov rax, r13
    rax = v9574;

    // 0x142766943: mov rdx, rsi
    rdx = v9737;

    // 0x142766951: mov rdi, r14
    rdi = v9616;

    // 0x142766976: mov r10, r15
    r10 = v9552;

    // 0x142766979: mov r9, r15
    r9 = v9552;

    // 0x142766980: mov r15, r13
    r15 = v9574;

    // 0x14276698d: mov rax, rsi
    rax = v9737;

    // 0x14276699b: mov rdx, r14
    rdx = v9616;

    // 0x1427669e4: mov rax, r9
    rax = v9985;

    // 0x1427669f2: mov rdi, r13
    rdi = v9574;

    // 0x1427669f9: mov rax, rsi
    rax = v9737;

    // 0x142766a07: mov r9, r14
    r9 = v9616;

    // 0x142766b12: mov rax, r14
    rax = v9616;

    // 0x142766b19: mov r9, r13
    r9 = v9574;

    // 0x142766b40: mov rax, rsi
    rax = v9737;

    // 0x142766b4d: mov r12, qword ptr [rbp - 0x38]
    r12 = v4270;

    // 0x142766b51: mov r15, r12
    r15 = v10750;

    // 0x142766bfa: mov r15, qword ptr [rbp - 0x60]
    r15 = v3368;

    // 0x142766c09: mov rcx, rdi
    rcx = v11029;

    // 0x142766c10: or r11, rcx
    r11 = v11033;

    // 0x142766c5f: or r11, r8
    r11 = v11165;

    // 0x142766cba: or r11, rax
    r11 = v11331;

    // 0x142766cbd: mov rax, qword ptr [rbp - 0x218]
    rax = v9505;

    // 0x142766cc6: mov r8, qword ptr [rbp - 0x110]
    r8 = v9463;

    // 0x142766cd3: mov rax, rdx
    rax = v11359;

    // 0x142766cd6: mov rdi, rdx
    rdi = v11359;

    // 0x142766cf1: or r11, rax
    r11 = v11376;

    // 0x142766cfa: mov r9, qword ptr [rbp - 0x108]
    r9 = v9596;

    // 0x142766d27: mov r8, qword ptr [rbp - 0x70]
    r8 = v9554;

    // 0x142766d45: or r11, rdi
    r11 = v11507;

    // 0x142766d85: mov rax, qword ptr [rbp - 0x78]
    rax = v9739;

    // 0x142766d9c: or r11, rax
    r11 = v11642;

    // 0x142766d9f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9871;

    // 0x142766da6: mov rax, qword ptr [rbp - 0x208]
    rax = v9909;

    // 0x142766db3: mov rax, rcx
    rax = v11668;

    // 0x142766db6: mov rdx, rcx
    rdx = v11668;

    // 0x142766dd1: or r11, rax
    r11 = v11685;

    // 0x142766dd4: mov rcx, rdi
    rcx = v11656;

    // 0x142766de5: mov rax, rcx
    rax = v11718;

    // 0x142766e00: mov r8, qword ptr [rbp - 0x230]
    r8 = v10014;

    // 0x142766e1d: or r11, rdi
    r11 = v11809;

    // 0x142766e30: mov rdi, r8
    rdi = v11776;

    // 0x142766e77: or r11, rax
    r11 = v11959;

    // 0x142766e8b: mov rax, rdi
    rax = v11999;

    // 0x142766e9f: or r11, rax
    r11 = v12003;

    // 0x142766ead: mov rcx, r15
    rcx = v11010;

    // 0x142766ef0: or r11, r8
    r11 = v12144;

    // 0x142766f46: or r11, rax
    r11 = v12306;

    // 0x142766f53: mov rdi, r11
    rdi = v12313;

    // 0x142766f56: xor rdi, rax
    rdi = v12320;

    // 0x142766f5d: mov rcx, rdi
    rcx = v12331;

    // 0x142766f64: mov rdx, rdi
    rdx = v12331;

    // 0x142766f6b: shr rdx, cl
    rdx = v12346;

    // 0x142766f7f: mov r8, r11
    r8 = v12313;

    // 0x142766f82: xor r8, rdi
    r8 = v12371;

    // 0x142766f89: mov rcx, r8
    rcx = v12382;

    // 0x142766f90: mov rax, r8
    rax = v12382;

    // 0x142766fa4: mov r9, rax
    r9 = v12418;

    // 0x142766fd6: mov rdi, r11
    rdi = v12313;

    // 0x142766fd9: xor rdi, rdx
    rdi = v12479;

    // 0x142766fe0: mov rcx, rdi
    rcx = v12490;

    // 0x142766fe7: mov r10, rdi
    r10 = v12490;

    // 0x142766ffb: mov rsi, r9
    rsi = v12429;

    // 0x142767020: mov r9, rax
    r9 = v12587;

    // 0x142767034: mov rdi, r11
    rdi = v12313;

    // 0x142767037: xor rdi, rdx
    rdi = v12602;

    // 0x14276703e: mov rcx, rdi
    rcx = v12613;

    // 0x142767045: mov rbx, rdi
    rbx = v12613;

    // 0x14276705f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9443;

    // 0x14276708e: imul rdx, qword ptr [rbp - 0x120]
    rdx = v3769;

    // 0x1427670a8: sub rax, rdx
    rax = t7;

    // 0x1427670ab: imul rax, qword ptr [rbp - 0x140]
    rax = v12760;

    // 0x1427670c4: mov rax, qword ptr [rbp - 0x240]
    rax = v3125;

    // 0x1427670cb: mov r14, rax
    r14 = v12785;

    // 0x1427670d5: mov rcx, r14
    rcx = v12796;

    // 0x1427670dc: mov rbx, r14
    rbx = v12796;

    // 0x1427670f0: mov r15, rax
    r15 = v12785;

    // 0x1427670f3: mov r8, rax
    r8 = v12785;

    // 0x1427670fd: mov rcx, r15
    rcx = v12838;

    // 0x142767104: mov rax, r15
    rax = v12838;

    // 0x142767126: mov rdi, r8
    rdi = v12829;

    // 0x142767130: mov rcx, rdi
    rcx = v12900;

    // 0x142767137: mov r15, rdi
    r15 = v12900;

    // 0x142767155: mov r12, r8
    r12 = v12829;

    // 0x14276715f: mov rcx, r12
    rcx = v12958;

    // 0x142767166: mov r14, r12
    r14 = v12958;

    // 0x142767191: mov r15, r8
    r15 = v12829;

    // 0x14276719b: mov rcx, r15
    rcx = v13025;

    // 0x1427671a2: mov r12, r15
    r12 = v13025;

    // 0x1427671cd: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3155;

    // 0x142767209: mov r8, rax
    r8 = v13167;

    // 0x14276721a: mov rax, qword ptr [rbp - 0x248]
    rax = v3138;

    // 0x142767221: mov rdi, rax
    rdi = v13189;

    // 0x14276722b: mov rcx, rdi
    rcx = v13200;

    // 0x142767232: mov rbx, rdi
    rbx = v13200;

    // 0x142767249: mov r15, rax
    r15 = v13189;

    // 0x142767253: mov rcx, r15
    rcx = v13247;

    // 0x14276725a: mov r12, r15
    r12 = v13247;

    // 0x1427672a8: mov rdi, rax
    rdi = v13189;

    // 0x1427672b2: mov rcx, rdi
    rcx = v13361;

    // 0x1427672b9: mov r15, rdi
    r15 = v13361;

    // 0x1427672fc: mov rdi, rax
    rdi = v13189;

    // 0x1427672ff: mov r8, rax
    r8 = v13189;

    // 0x142767309: mov rcx, rdi
    rcx = v13469;

    // 0x142767310: mov r15, rdi
    r15 = v13469;

    // 0x142767359: mov rdi, r8
    rdi = v13460;

    // 0x142767363: mov rcx, rdi
    rcx = v13584;

    // 0x14276736a: mov r8, rdi
    r8 = v13584;

    // 0x142767385: mov rcx, r8
    rcx = v13624;

    // 0x142767388: sub rcx, r14
    rcx = v13642;

    // 0x1427673b0: mov rax, qword ptr [rbp - 0xa0]
    rax = v2978;

    // 0x1427673b7: mov rdi, rax
    rdi = v13686;

    // 0x1427673ba: xor rdi, rdx
    rdi = t8;

    // 0x1427673bd: imul rdi, rdx
    rdi = t9;

    // 0x1427673c1: mov rcx, rdi
    rcx = v13697;

    // 0x1427673c4: shr rcx, 0x3c
    rcx = t10;

    // 0x1427673c8: mov r15, rdi
    r15 = v13697;

    // 0x1427673cb: shr r15, 0x20
    r15 = t11;

    // 0x1427673cf: shr r15, cl
    r15 = t12;

    // 0x1427673d2: add rbx, r14
    rbx = v13291;

    // 0x1427673d5: xor r15, rdi
    r15 = t13;

    // 0x1427673d8: imul r15, rdx
    r15 = t14;

    // 0x1427673dc: mov rdx, rax
    rdx = v13686;

    // 0x1427673df: mov rsi, rax
    rsi = v13686;

    // 0x1427673ec: xor rdx, rax
    rdx = t15;

    // 0x1427673ef: imul rdx, rax
    rdx = t16;

    // 0x1427673f3: mov rcx, rdx
    rcx = v13758;

    // 0x1427673f6: shr rcx, 0x3c
    rcx = t17;

    // 0x1427673fa: mov rdi, rdx
    rdi = v13758;

    // 0x1427673fd: shr rdi, 0x20
    rdi = t18;

    // 0x142767401: shr rdi, cl
    rdi = t19;

    // 0x142767404: xor rdi, rdx
    rdi = t20;

    // 0x142767407: imul rdi, rax
    rdi = t21;

    // 0x14276740b: xor rdi, r15
    rdi = t22;

    // 0x142767418: xor rdx, rdi
    rdx = t23;

    // 0x14276741b: mov rdi, rsi
    rdi = v13747;

    // 0x142767428: xor rdi, r12
    rdi = t24;

    // 0x14276742b: imul rdi, r12
    rdi = t25;

    // 0x14276742f: mov rcx, rdi
    rcx = v13825;

    // 0x142767432: shr rcx, 0x3c
    rcx = t26;

    // 0x142767436: mov r14, rdi
    r14 = v13825;

    // 0x142767439: shr r14, 0x20
    r14 = t27;

    // 0x14276743d: shr r14, cl
    r14 = t28;

    // 0x142767440: xor r14, rdi
    r14 = t29;

    // 0x142767443: imul r14, r12
    r14 = t30;

    // 0x142767447: xor r14, r15
    r14 = t31;

    // 0x14276744a: mov rdi, rsi
    rdi = v13747;

    // 0x142767457: xor rdi, r12
    rdi = t32;

    // 0x14276745a: imul rdi, r12
    rdi = t33;

    // 0x14276745e: mov rcx, rdi
    rcx = v13883;

    // 0x142767461: shr rcx, 0x3c
    rcx = t34;

    // 0x142767465: mov r13, rdi
    r13 = v13883;

    // 0x142767468: shr r13, 0x20
    r13 = t35;

    // 0x14276746c: shr r13, cl
    r13 = t36;

    // 0x142767479: xor rcx, r14
    rcx = t37;

    // 0x14276747c: or rcx, rdx
    rcx = t38;

    // 0x14276747f: xor r13, rdi
    r13 = t39;

    // 0x142767482: imul r13, r12
    r13 = t40;

    // 0x142767486: xor r13, r15
    r13 = t41;

    // 0x142767493: xor rdx, r13
    rdx = t42;

    // 0x142767496: mov r8, qword ptr [rbp - 0x98]
    r8 = v3155;

    // 0x1427674b7: sub r14, rbx
    r14 = v13977;

    // 0x1427674ba: imul r14, rax
    r14 = v13979;

    // 0x1427674c1: or rdx, rcx
    rdx = t43;

    // 0x1427674c4: sete r9b
    r9 = t44;

    // 0x1427674c8: mov rdi, rsi
    rdi = v13747;

    // 0x1427674d5: xor rdi, r12
    rdi = t45;

    // 0x1427674d8: imul rdi, r12
    rdi = t46;

    // 0x1427674dc: mov rcx, rdi
    rcx = v14018;

    // 0x1427674df: shr rcx, 0x3c
    rcx = t47;

    // 0x1427674e3: mov rdx, rdi
    rdx = v14018;

    // 0x1427674e6: shr rdx, 0x20
    rdx = t48;

    // 0x1427674ea: shr rdx, cl
    rdx = t49;

    // 0x1427674ed: xor rdx, rdi
    rdx = t50;

    // 0x1427674f0: imul rdx, r12
    rdx = t51;

    // 0x1427674f4: xor rdx, r15
    rdx = t52;

    // 0x1427674f7: lea r15, [rbx + r14]
    r15 = v13987;

    // 0x1427674fb: sub rdx, r15
    rdx = t53;

    // 0x142767508: mov r10, qword ptr [rbp - 0x100]
    r10 = v3651;

    // 0x14276750f: xor r10, rdi
    r10 = v14075;

    // 0x142767516: mov rcx, r10
    rcx = v14086;

    // 0x14276751d: mov rax, r10
    rax = v14086;

    // 0x142767531: add r12, rdx
    r12 = t54;

    // 0x142767542: mov r10, rax
    r10 = v14136;

    // 0x142767556: mov rax, qword ptr [rbp - 0x210]
    rax = v5771;

    // 0x14276755d: xor rax, r13
    rax = v14156;

    // 0x142767564: mov rcx, rax
    rcx = v14167;

    // 0x14276756b: mov rdx, rax
    rdx = v14167;

    // 0x142767572: shr rdx, cl
    rdx = v14182;

    // 0x142767582: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v9027;

    // 0x142767589: xor rsi, rax
    rsi = v14203;

    // 0x142767590: mov rcx, rsi
    rcx = v14214;

    // 0x142767597: mov rdi, rsi
    rdi = v14214;

    // 0x1427675b2: xor r11, rax
    r11 = v14254;

    // 0x1427675b9: mov rcx, r11
    rcx = v14263;

    // 0x1427675c0: mov rsi, r11
    rsi = v14263;

    // 0x142767605: mov rdi, rsi
    rdi = v14361;

    // 0x14276760e: and r9d, esi
    r9 = t55;

    // 0x142767618: imul r12, r9
    r12 = t56;

    // 0x14276761f: sub r10, r12
    r10 = t57;

    // 0x14276762c: add rax, r10
    rax = t58;

    // 0x142767636: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4059;

    // 0x142767662: add rax, rdi
    rax = t59;

    // 0x142767672: imul rax, rdx
    rax = v14490;

    // 0x142767676: add r14, r12
    r14 = t60;

    // 0x142767679: lea rdi, [r14 + rbx]
    rdi = v14527;

    // 0x14276767d: add rdi, rax
    rdi = t61;

    // 0x14276768a: mov r13, qword ptr [rbp - 0x80]
    r13 = v3073;

    // 0x14276768e: mov r11, r13
    r11 = v14547;

    // 0x142767691: xor r11, r9
    r11 = t62;

    // 0x142767694: imul r11, r9
    r11 = t63;

    // 0x142767698: mov rcx, r11
    rcx = v14558;

    // 0x14276769b: shr rcx, 0x3c
    rcx = t64;

    // 0x14276769f: mov rsi, r11
    rsi = v14558;

    // 0x1427676a2: shr rsi, 0x20
    rsi = t65;

    // 0x1427676a6: shr rsi, cl
    rsi = t66;

    // 0x1427676b3: sub rdx, rdi
    rdx = t67;

    // 0x1427676b6: xor rsi, r11
    rsi = t68;

    // 0x1427676b9: imul rsi, r9
    rsi = t69;

    // 0x1427676c7: mov rdi, r13
    rdi = v14547;

    // 0x1427676ca: xor rdi, r11
    rdi = t70;

    // 0x1427676cd: imul rdi, r11
    rdi = t71;

    // 0x1427676d1: mov rcx, rdi
    rcx = v14619;

    // 0x1427676d4: shr rcx, 0x3c
    rcx = t72;

    // 0x1427676d8: mov r9, rdi
    r9 = v14619;

    // 0x1427676db: shr r9, 0x20
    r9 = t73;

    // 0x1427676df: shr r9, cl
    r9 = t74;

    // 0x1427676e2: xor r9, rdi
    r9 = t75;

    // 0x1427676f9: imul rdx, rcx
    rdx = v14589;

    // 0x1427676fd: imul r9, r11
    r9 = t76;

    // 0x142767701: xor r9, rsi
    r9 = t77;

    // 0x142767713: sete dil
    rdi = t78;

    // 0x142767717: mov r8d, edi
    r8 = t79;

    // 0x142767727: mov r9, r13
    r9 = v14547;

    // 0x14276772a: xor r9, rdi
    r9 = t80;

    // 0x14276772d: imul r9, rdi
    r9 = t81;

    // 0x142767731: mov rcx, r9
    rcx = v14734;

    // 0x142767734: shr rcx, 0x3c
    rcx = t82;

    // 0x142767738: mov r11, r9
    r11 = v14734;

    // 0x14276773b: shr r11, 0x20
    r11 = t83;

    // 0x14276773f: shr r11, cl
    r11 = t84;

    // 0x142767742: xor r11, r9
    r11 = t85;

    // 0x142767745: imul r11, rdi
    r11 = t86;

    // 0x142767749: mov edi, r8d
    rdi = t79;

    // 0x14276774c: and edi, r10d
    rdi = t87;

    // 0x14276774f: xor r11, rsi
    r11 = t88;

    // 0x142767762: sete r8b
    r8 = t89;

    // 0x142767777: mov r10, r13
    r10 = v14547;

    // 0x14276777a: mov r11, r13
    r11 = v14547;

    // 0x14276777d: xor r11, r9
    r11 = t90;

    // 0x142767780: imul r11, r9
    r11 = t91;

    // 0x142767784: mov rcx, r11
    rcx = v14830;

    // 0x142767787: shr rcx, 0x3c
    rcx = t92;

    // 0x14276778b: mov r13, r11
    r13 = v14830;

    // 0x14276778e: shr r13, 0x20
    r13 = t93;

    // 0x142767792: shr r13, cl
    r13 = t94;

    // 0x142767795: xor r13, r11
    r13 = t95;

    // 0x142767798: imul r13, r9
    r13 = t96;

    // 0x14276779c: xor r13, rsi
    r13 = t97;

    // 0x1427677af: sete r9b
    r9 = t98;

    // 0x1427677b3: mov r13d, r9d
    r13 = t99;

    // 0x1427677c7: mov r11, r10
    r11 = v14819;

    // 0x1427677ca: xor r11, r9
    r11 = t100;

    // 0x1427677cd: imul r11, r9
    r11 = t101;

    // 0x1427677d1: mov rcx, r11
    rcx = v14917;

    // 0x1427677d4: shr rcx, 0x3c
    rcx = t102;

    // 0x1427677d8: mov r10, r11
    r10 = v14917;

    // 0x1427677db: shr r10, 0x20
    r10 = t103;

    // 0x1427677df: shr r10, cl
    r10 = t104;

    // 0x1427677e2: mov ecx, r8d
    rcx = t105;

    // 0x1427677e5: and ecx, r13d
    rcx = t106;

    // 0x1427677e8: and ecx, edi
    rcx = t107;

    // 0x1427677ea: mov r8, rcx
    r8 = v14958;

    // 0x1427677ed: xor r10, r11
    r10 = t108;

    // 0x1427677f0: imul r10, r9
    r10 = t109;

    // 0x1427677f4: xor r10, rsi
    r10 = t110;

    // 0x1427677fe: mov rcx, r10
    rcx = v14978;

    // 0x142767801: sub rcx, r15
    rcx = t111;

    // 0x142767804: sub rcx, r12
    rcx = t112;

    // 0x142767807: sub rcx, rax
    rcx = t113;

    // 0x14276780a: sub rcx, rdx
    rcx = t114;

    // 0x142767817: add rsi, rcx
    rsi = t115;

    // 0x14276781a: add rbx, qword ptr [rbp - 0x268]
    rbx = v2825;

    // 0x142767821: add rbx, r14
    rbx = t116;

    // 0x142767824: add rbx, rax
    rbx = t117;

    // 0x142767827: add rbx, rdx
    rbx = t118;

    // 0x142767834: add rax, rbx
    rax = t119;

    // 0x142767837: mov r10, rax
    r10 = v15074;

    // 0x14276783a: mov eax, dword ptr [rbp - 0xa0]
    rax = t120;

    // 0x142767840: imul rsi, r8
    rsi = t121;

    // 0x14276784e: mov r9, rax
    r9 = v15085;

    // 0x142767851: xor r9, rdx
    r9 = t122;

    // 0x142767854: imul r9, rdx
    r9 = t123;

    // 0x142767858: mov rcx, r9
    rcx = v15102;

    // 0x14276785b: shr rcx, 0x3c
    rcx = t124;

    // 0x14276785f: mov rdi, r9
    rdi = v15102;

    // 0x142767862: shr rdi, 0x20
    rdi = t125;

    // 0x142767866: shr rdi, cl
    rdi = t126;

    // 0x142767869: add r10, rsi
    r10 = t127;

    // 0x142767873: xor rdi, r9
    rdi = t128;

    // 0x142767876: imul rdi, rdx
    rdi = t129;

    // 0x142767884: mov r9, rax
    r9 = v15085;

    // 0x142767887: xor r9, rsi
    r9 = t130;

    // 0x14276788a: imul r9, rsi
    r9 = t131;

    // 0x14276788e: mov rcx, r9
    rcx = v15172;

    // 0x142767891: shr rcx, 0x3c
    rcx = t132;

    // 0x142767895: mov rdx, r9
    rdx = v15172;

    // 0x142767898: shr rdx, 0x20
    rdx = t133;

    // 0x14276789c: shr rdx, cl
    rdx = t134;

    // 0x14276789f: xor rdx, r9
    rdx = t135;

    // 0x1427678a2: imul rdx, rsi
    rdx = t136;

    // 0x1427678a6: xor rdi, rdx
    rdi = t137;

    // 0x1427678b3: xor rsi, rdi
    rsi = t138;

    // 0x1427678c0: mov r9, rax
    r9 = v15085;

    // 0x1427678c3: xor r9, rdi
    r9 = t139;

    // 0x1427678c6: imul r9, rdi
    r9 = t140;

    // 0x1427678ca: mov rcx, r9
    rcx = v15239;

    // 0x1427678cd: shr rcx, 0x3c
    rcx = t141;

    // 0x1427678d1: mov r11, r9
    r11 = v15239;

    // 0x1427678d4: shr r11, 0x20
    r11 = t142;

    // 0x1427678d8: shr r11, cl
    r11 = t143;

    // 0x1427678db: xor r11, r9
    r11 = t144;

    // 0x1427678de: imul r11, rdi
    r11 = t145;

    // 0x1427678e2: xor r11, rdx
    r11 = t146;

    // 0x1427678ef: xor rdi, r11
    rdi = t147;

    // 0x1427678fc: xor rax, r9
    rax = t148;

    // 0x1427678ff: imul rax, r9
    rax = t149;

    // 0x142767903: mov rcx, rax
    rcx = v15304;

    // 0x142767906: shr rcx, 0x3c
    rcx = t150;

    // 0x14276790a: mov r11, rax
    r11 = v15304;

    // 0x14276790d: shr r11, 0x20
    r11 = t151;

    // 0x142767911: shr r11, cl
    r11 = t152;

    // 0x142767914: or rdi, rsi
    rdi = t153;

    // 0x142767917: xor r11, rax
    r11 = t154;

    // 0x14276791a: imul r11, r9
    r11 = t155;

    // 0x14276791e: xor r11, rdx
    r11 = t156;

    // 0x14276792b: xor rax, r11
    rax = t157;

    // 0x14276792e: or rax, rdi
    rax = t158;

    // 0x142767936: setne al
    rax = t159;

    // 0x142767940: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v2838;

    // 0x142767947: mov rcx, rdx
    rcx = v15389;

    // 0x14276794a: and rcx, 0xffffffffffffff00
    rcx = t160;

    // 0x142767951: or rcx, rax
    rcx = t161;

    // 0x14276795e: imul rax, rcx
    rax = t162;

    // 0x14276796c: imul rsi, rcx
    rsi = t163;

    // 0x142767970: add rsi, rdx
    rsi = t164;

    // 0x142767973: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v14666;

    // 0x14276797c: mov dl, byte ptr [rbp - 0x1d8]
    rdx = t165;

    // 0x142767987: or rcx, r8
    rcx = t166;

    // 0x14276798a: mov r9, qword ptr [rbp - 0x390]
    r9 = v4046;

    // 0x142767991: or r9, rcx
    r9 = v15442;

    // 0x142767994: mov rcx, qword ptr [rbp - 0x388]
    rcx = v4174;

    // 0x14276799b: or rcx, qword ptr [rbp - 0x398]
    rcx = v3914;

    // 0x1427679a2: or rcx, r9
    rcx = v15451;

    // 0x1427679a5: mov r9, qword ptr [rbp - 0x360]
    r9 = v5915;

    // 0x1427679ac: or r9, rcx
    r9 = v15467;

    // 0x1427679af: mov rcx, qword ptr [rbp - 0x350]
    rcx = v6052;

    // 0x1427679b6: or rcx, qword ptr [rbp - 0x348]
    rcx = v6149;

    // 0x1427679bd: or rcx, r9
    rcx = v15476;

    // 0x1427679c0: mov r9, qword ptr [rbp - 0x318]
    r9 = v9171;

    // 0x1427679c7: or r9, rcx
    r9 = v15492;

    // 0x1427679ca: mov rcx, qword ptr [rbp - 0x310]
    rcx = v9308;

    // 0x1427679d1: or rcx, qword ptr [rbp - 0x308]
    rcx = v9405;

    // 0x1427679d8: or rcx, r9
    rcx = v15501;

    // 0x1427679db: mov r9, qword ptr [rbp - 0x30]
    r9 = v12455;

    // 0x1427679df: or r9, qword ptr [rbp - 0x2f8]
    r9 = v12702;

    // 0x1427679e6: or r9, rcx
    r9 = v15517;

    // 0x1427679e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12574;

    // 0x1427679ed: or rcx, r9
    rcx = v15533;

    // 0x1427679f0: imul rsi, rcx
    rsi = t167;

    // 0x1427679f4: mov r10, rcx
    r10 = v15542;

    // 0x1427679fb: add rsi, rax
    rsi = t168;

    // 0x142767a05: mov rax, qword ptr [rbp - 0x98]
    rax = v3155;

    // 0x142767a1a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2851;

    // 0x142767a21: imul rcx, r9
    rcx = t169;

    // 0x142767a25: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3032;

    // 0x142767a2c: sub r9, rdx
    r9 = t170;

    // 0x142767a35: mov r15, qword ptr [rbp - 0xf0]
    r15 = v14374;

    // 0x142767a3c: or rax, r15
    rax = v15623;

    // 0x142767a46: imul rax, r9
    rax = t171;

    // 0x142767a4a: sub rcx, rdx
    rcx = t172;

    // 0x142767a4d: lea rsi, [rax + rdx]
    rsi = t173;

    // 0x142767a51: sub rcx, rax
    rcx = t174;

    // 0x142767a54: sub r9, rax
    r9 = t175;

    // 0x142767a57: imul rcx, qword ptr [rbp - 0x90]
    rcx = v15657;

    // 0x142767a5f: add rsi, rcx
    rsi = t176;

    // 0x142767a62: sub r9, rcx
    r9 = t177;

    // 0x142767a65: or r8, rdi
    r8 = t178;

    // 0x142767a6c: imul r9, r8
    r9 = t179;

    // 0x142767a70: add r9, rsi
    r9 = t180;

    // 0x142767a84: imul rax, r10
    rax = t181;

    // 0x142767a92: add rcx, rax
    rcx = t182;

    // 0x142767a95: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t183;

    // 0x142767aa4: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4280;

    // 0x142767aae: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3344;

    // 0x142767ac0: mov rax, qword ptr [rbp - 0x190]
    rax = v4433;

    // 0x142767ad3: mov rax, qword ptr [rbp - 0x188]
    rax = v4596;

    // 0x142767ae8: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v3112;

    // 0x142767aef: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3006;

    // 0x142767af6: mov rax, qword ptr [rbp - 0x38]
    rax = v13167;

    // 0x142767afe: mov rbx, rcx
    rbx = v15846;

    // 0x142767b01: add r11, rax
    r11 = v15842;

    // 0x142767b04: mov rdi, qword ptr [rbp - 0x240]
    rdi = v3125;

    // 0x142767b16: add r11, rdi
    r11 = v15862;

    // 0x142767b2a: mov r10, rsi
    r10 = v15894;

    // 0x142767b2d: xor r10, r9
    r10 = v15901;

    // 0x142767b34: mov rcx, r10
    rcx = v15912;

    // 0x142767b3b: mov r8, r10
    r8 = v15912;

    // 0x142767b45: add rdi, rax
    rdi = v15856;

    // 0x142767b48: sub rbx, rdi
    rbx = v15860;

    // 0x142767b4b: mov r12, rbx
    r12 = v15949;

    // 0x142767b63: mov r9, rsi
    r9 = v15894;

    // 0x142767b66: xor r9, rax
    r9 = v15981;

    // 0x142767b6d: mov rcx, r9
    rcx = v15992;

    // 0x142767b74: mov rdi, r9
    rdi = v15992;

    // 0x142767b92: mov r9, rsi
    r9 = v15894;

    // 0x142767b95: xor r9, rax
    r9 = v16039;

    // 0x142767b9c: mov rcx, r9
    rcx = v16050;

    // 0x142767ba3: mov r10, r9
    r10 = v16050;

    // 0x142767bce: xor rsi, r8
    rsi = v16106;

    // 0x142767bd5: mov rcx, rsi
    rcx = v16115;

    // 0x142767bdc: mov r9, rsi
    r9 = v16115;

    // 0x142767bf3: or rcx, rbx
    rcx = v16081;

    // 0x142767c0d: or r15, qword ptr [rbp - 0x140]
    r15 = t184;

    // 0x142767c1b: imul r12, r15
    r12 = t185;

    // 0x142767c26: add r11, r12
    r11 = t186;

    // 0x142767c29: or rsi, rcx
    rsi = v16153;

    // 0x142767c30: mov rax, qword ptr [rbp - 0x328]
    rax = v8376;

    // 0x142767c3a: mov r10, qword ptr [rbp - 0x158]
    r10 = v3406;

    // 0x142767c4d: mov rax, qword ptr [rbp - 0x130]
    rax = v8504;

    // 0x142767c64: mov rax, qword ptr [rbp - 0x128]
    rax = v8639;

    // 0x142767c8d: mov r8, r10
    r8 = v16320;

    // 0x142767c90: xor r8, r14
    r8 = v16327;

    // 0x142767c97: mov rcx, r8
    rcx = v16338;

    // 0x142767c9e: mov rbx, r8
    rbx = v16338;

    // 0x142767cb5: mov r15, r10
    r15 = v16320;

    // 0x142767cb8: xor r15, r9
    r15 = v16374;

    // 0x142767cbf: mov rcx, r15
    rcx = v16385;

    // 0x142767cc6: mov r8, r15
    r8 = v16385;

    // 0x142767ce8: mov r14, r10
    r14 = v16320;

    // 0x142767ceb: xor r14, r9
    r14 = v16436;

    // 0x142767cf2: mov rcx, r14
    rcx = v16447;

    // 0x142767cf9: mov r15, r14
    r15 = v16447;

    // 0x142767d27: or r9, rcx
    r9 = v16478;

    // 0x142767d34: xor r10, rbx
    r10 = v16519;

    // 0x142767d3b: mov rcx, r10
    rcx = v16528;

    // 0x142767d42: mov r14, r10
    r14 = v16528;

    // 0x142767d63: or rcx, r9
    rcx = v16512;

    // 0x142767d69: mov rcx, qword ptr [rbp - 0x3b8]
    rcx = v4658;

    // 0x142767d73: mov r10, qword ptr [rbp - 0x160]
    r10 = v3494;

    // 0x142767d86: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4789;

    // 0x142767d96: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4955;

    // 0x142767dbd: mov r9, r10
    r9 = v16668;

    // 0x142767dc0: xor r9, r8
    r9 = v16677;

    // 0x142767dc7: mov rcx, r9
    rcx = v16688;

    // 0x142767dce: mov r14, r9
    r14 = v16688;

    // 0x142767de5: mov r12, r10
    r12 = v16668;

    // 0x142767de8: xor r12, r9
    r12 = v16724;

    // 0x142767def: mov rcx, r12
    rcx = v16735;

    // 0x142767df6: mov r15, r12
    r15 = v16735;

    // 0x142767e18: mov r9, r10
    r9 = v16668;

    // 0x142767e1b: xor r9, r8
    r9 = v16786;

    // 0x142767e22: mov rcx, r9
    rcx = v16797;

    // 0x142767e29: mov r12, r9
    r12 = v16797;

    // 0x142767e57: or r8, rcx
    r8 = v16828;

    // 0x142767e64: xor r10, r9
    r10 = v16869;

    // 0x142767e6b: mov rcx, r10
    rcx = v16878;

    // 0x142767e72: mov r15, r10
    r15 = v16878;

    // 0x142767e79: shr r15, cl
    r15 = v16893;

    // 0x142767e98: or rcx, r8
    rcx = v16862;

    // 0x142767e9f: mov rax, qword ptr [rbp - 0x368]
    rax = v7721;

    // 0x142767ea9: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3607;

    // 0x142767eb5: mov rax, qword ptr [rbp - 0x150]
    rax = v7836;

    // 0x142767eca: mov rax, qword ptr [rbp - 0x148]
    rax = v7981;

    // 0x142767ee6: mov r14, rsi
    r14 = v17035;

    // 0x142767ee9: mov rax, rsi
    rax = v17035;

    // 0x142767eec: xor r14, rcx
    r14 = v17042;

    // 0x142767ef3: mov rsi, rcx
    rsi = v17042;

    // 0x142767ef6: mov rcx, r14
    rcx = v17055;

    // 0x142767efd: mov r15, r14
    r15 = v17055;

    // 0x142767f11: mov r12, rax
    r12 = v17046;

    // 0x142767f14: xor r12, r9
    r12 = v17086;

    // 0x142767f1b: mov rcx, r12
    rcx = v17097;

    // 0x142767f22: mov r8, r12
    r8 = v17097;

    // 0x142767f54: mov r15, rax
    r15 = v17046;

    // 0x142767f57: xor r15, r9
    r15 = v17164;

    // 0x142767f5e: mov rcx, r15
    rcx = v17175;

    // 0x142767f65: mov r12, r15
    r12 = v17175;

    // 0x142767f90: xor rax, r9
    rax = v17231;

    // 0x142767f97: mov rcx, rax
    rcx = v17240;

    // 0x142767f9e: mov r12, rax
    r12 = v17240;

    // 0x142767fa8: or r15, r14
    r15 = v17157;

    // 0x142767fc9: or rcx, r15
    rcx = v17269;

    // 0x142767fcf: mov rax, qword ptr [rbp - 0x300]
    rax = v11668;

    // 0x142767fd9: mov r14, qword ptr [rbp - 0x168]
    r14 = v3810;

    // 0x142767feb: mov rax, qword ptr [rbp - 0xe8]
    rax = v11796;

    // 0x142768002: mov rax, qword ptr [rbp - 0xe0]
    rax = v11946;

    // 0x14276802b: mov r9, r14
    r9 = v17409;

    // 0x14276802e: xor r9, r8
    r9 = v17416;

    // 0x142768035: mov rcx, r9
    rcx = v17427;

    // 0x14276803c: mov r15, r9
    r15 = v17427;

    // 0x142768053: mov r13, r14
    r13 = v17409;

    // 0x142768056: xor r13, r9
    r13 = v17463;

    // 0x14276805d: mov rcx, r13
    rcx = v17474;

    // 0x142768064: mov r12, r13
    r12 = v17474;

    // 0x142768086: mov r13, r14
    r13 = v17409;

    // 0x142768089: xor r13, r9
    r13 = v17525;

    // 0x142768090: mov rcx, r13
    rcx = v17536;

    // 0x142768097: mov r8, r13
    r8 = v17536;

    // 0x1427680c2: xor r14, r12
    r14 = v17592;

    // 0x1427680c9: mov rcx, r14
    rcx = v17601;

    // 0x1427680d0: mov r9, r14
    r9 = v17601;

    // 0x1427680e7: or rcx, rax
    rcx = v17567;

    // 0x142768107: or rax, rcx
    rax = v17639;

    // 0x14276810e: mov rax, qword ptr [rbp - 0x320]
    rax = v11359;

    // 0x142768118: mov r14, qword ptr [rbp - 0x180]
    r14 = v3790;

    // 0x142768125: mov rax, qword ptr [rbp - 0x110]
    rax = v11494;

    // 0x142768135: mov rax, qword ptr [rbp - 0x108]
    rax = v11629;

    // 0x14276815c: mov r8, r14
    r8 = v17771;

    // 0x14276815f: xor r8, rax
    r8 = v17778;

    // 0x142768166: mov rcx, r8
    rcx = v17789;

    // 0x14276816d: mov r15, r8
    r15 = v17789;

    // 0x142768174: shr r15, cl
    r15 = v17804;

    // 0x142768188: mov r9, r14
    r9 = v17771;

    // 0x14276818b: xor r9, rax
    r9 = v17829;

    // 0x142768192: mov rcx, r9
    rcx = v17840;

    // 0x142768199: mov r8, r9
    r8 = v17840;

    // 0x1427681b7: mov r9, r14
    r9 = v17771;

    // 0x1427681ba: xor r9, rax
    r9 = v17887;

    // 0x1427681c1: mov rcx, r9
    rcx = v17898;

    // 0x1427681c8: mov r12, r9
    r12 = v17898;

    // 0x1427681f3: xor r14, rax
    r14 = v17954;

    // 0x1427681fa: mov rcx, r14
    rcx = v17963;

    // 0x142768201: mov r9, r14
    r9 = v17963;

    // 0x142768218: or rcx, r13
    rcx = v17929;

    // 0x142768239: or rax, rcx
    rax = v18001;

    // 0x14276823f: mov rax, qword ptr [rbp - 0x3c0]
    rax = v5477;

    // 0x142768249: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3843;

    // 0x142768256: mov rax, qword ptr [rbp - 0x2d0]
    rax = v5592;

    // 0x142768270: mov rax, qword ptr [rbp - 0x2c8]
    rax = v5742;

    // 0x14276829c: mov r12, r14
    r12 = v18137;

    // 0x14276829f: xor r12, r8
    r12 = v18146;

    // 0x1427682a6: mov rcx, r12
    rcx = v18157;

    // 0x1427682ad: mov r15, r12
    r15 = v18157;

    // 0x1427682c1: mov r9, r14
    r9 = v18137;

    // 0x1427682c4: xor r9, rax
    r9 = v18186;

    // 0x1427682cb: mov rcx, r9
    rcx = v18197;

    // 0x1427682d2: mov r13, r9
    r13 = v18197;

    // 0x142768304: mov r9, r14
    r9 = v18137;

    // 0x142768307: xor r9, r8
    r9 = v18264;

    // 0x14276830e: mov rcx, r9
    rcx = v18275;

    // 0x142768315: mov r12, r9
    r12 = v18275;

    // 0x142768336: or r8, rax
    r8 = v18257;

    // 0x142768343: xor r14, rax
    r14 = v18338;

    // 0x14276834a: mov rcx, r14
    rcx = v18347;

    // 0x142768351: mov r9, r14
    r9 = v18347;

    // 0x142768378: or rax, r8
    rax = v18331;

    // 0x14276837f: mov rcx, qword ptr [rbp - 0x380]
    rcx = v8707;

    // 0x142768391: mov rax, qword ptr [rbp - 0x178]
    rax = v8847;

    // 0x14276839f: mov rax, qword ptr [rbp - 0x170]
    rax = v8998;

    // 0x1427683bc: mov r8, rcx
    r8 = v18489;

    // 0x1427683bf: mov rdx, rcx
    rdx = v18489;

    // 0x1427683c2: xor r8, rax
    r8 = v18498;

    // 0x1427683c9: mov rcx, r8
    rcx = v18511;

    // 0x1427683d0: mov r14, r8
    r14 = v18511;

    // 0x1427683eb: mov r8, rdx
    r8 = v18502;

    // 0x1427683ee: xor r8, rax
    r8 = v18551;

    // 0x1427683f5: mov rcx, r8
    rcx = v18562;

    // 0x1427683fc: mov r9, r8
    r9 = v18562;

    // 0x142768427: mov r9, rdx
    r9 = v18502;

    // 0x14276842a: xor r9, rax
    r9 = v18618;

    // 0x142768431: mov rcx, r9
    rcx = v18629;

    // 0x142768438: mov r12, r9
    r12 = v18629;

    // 0x142768463: xor rdx, rax
    rdx = v18685;

    // 0x14276846a: mov rcx, rdx
    rcx = v18694;

    // 0x142768471: mov r9, rdx
    r9 = v18694;

    // 0x14276847b: or r15, r8
    r15 = v18611;

    // 0x142768499: or rax, r15
    rax = v18723;

    // 0x1427684ad: add rax, qword ptr [rbp - 0x1b8]
    rax = t187;

    // 0x1427684be: imul rcx, rax
    rcx = t188;

    // 0x1427684c2: mov rax, qword ptr [rbp - 0x58]
    rax = v15949;

    // 0x1427684c6: sub rax, qword ptr [rbp - 0x1c0]
    rax = t189;

    // 0x1427684cd: sub rcx, r11
    rcx = t190;

    // 0x1427684d0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14505;

    // 0x1427684d7: imul rcx, rdx
    rcx = v18827;

    // 0x1427684db: add r11, rcx
    r11 = t191;

    // 0x1427684de: sub rax, rcx
    rax = t192;

    // 0x1427684e1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15693;

    // 0x1427684e5: imul rax, rcx
    rax = t193;

    // 0x1427684e9: add rax, r11
    rax = t194;

    // 0x1427684f0: mov rax, rcx
    rax = v18857;

    // 0x1427684f3: or rax, qword ptr [rbp - 0x118]
    rax = t195;

    // 0x1427684fa: or rax, qword ptr [rbp - 0xc8]
    rax = t196;

    // 0x142768501: mov rcx, qword ptr [rbp - 0x120]
    rcx = v13326;

    // 0x14276850c: or rcx, rax
    rcx = t197;

    // 0x14276850f: or rcx, rdx
    rcx = t198;

    // 0x14276851c: imul rax, rcx
    rax = t199;

    // 0x14276852a: add rcx, rax
    rcx = t200;

    // 0x14276852d: imul rcx, qword ptr [rbp - 0x1d0]
    rcx = t201;

    // 0x142768546: imul rdi, qword ptr [rbp - 0x28]
    rdi = t202;

    // 0x14276854b: mov rax, qword ptr [rbp - 0x3a8]
    rax = v8160;

    // 0x14276855b: mov rcx, qword ptr [rbp - 0x3a0]
    rcx = v8326;

    // 0x142768576: mov r9, rdx
    r9 = v18998;

    // 0x142768579: xor r9, rax
    r9 = v19000;

    // 0x142768580: mov rcx, r9
    rcx = v19011;

    // 0x142768587: mov r8, r9
    r8 = v19011;

    // 0x14276859b: add rcx, rdi
    rcx = t203;

    // 0x14276859e: mov rbx, rcx
    rbx = v19042;

    // 0x1427685b2: mov r9, rdx
    r9 = v18998;

    // 0x1427685b5: xor r9, rax
    r9 = v19063;

    // 0x1427685bc: mov rcx, r9
    rcx = v19074;

    // 0x1427685c3: mov rdi, r9
    rdi = v19074;

    // 0x1427685e1: mov r9, rdx
    r9 = v18998;

    // 0x1427685e4: xor r9, rax
    r9 = v19121;

    // 0x1427685eb: mov rcx, r9
    rcx = v19132;

    // 0x1427685f2: mov r10, r9
    r10 = v19132;

    // 0x14276861d: xor rdx, rax
    rdx = v19188;

    // 0x142768624: mov rcx, rdx
    rcx = v19197;

    // 0x14276862b: mov r8, rdx
    r8 = v19197;

    // 0x142768642: or rcx, r11
    rcx = v19163;

    // 0x14276865c: imul rbx, qword ptr [rbp - 0x2d8]
    rbx = t204;

    // 0x14276866b: or rax, rcx
    rax = v19235;

    // 0x14276869a: mov r9, rdi
    r9 = v19333;

    // 0x14276869d: xor r9, rax
    r9 = v19335;

    // 0x1427686a4: mov rcx, r9
    rcx = v19346;

    // 0x1427686ab: mov r8, r9
    r8 = v19346;

    // 0x1427686c6: mov r9, rdi
    r9 = v19333;

    // 0x1427686c9: xor r9, rax
    r9 = v19386;

    // 0x1427686d0: mov rcx, r9
    rcx = v19397;

    // 0x1427686d7: mov r11, r9
    r11 = v19397;

    // 0x1427686f5: mov r9, rdi
    r9 = v19333;

    // 0x1427686f8: xor r9, rax
    r9 = v19444;

    // 0x1427686ff: mov rcx, r9
    rcx = v19455;

    // 0x142768706: mov r10, r9
    r10 = v19455;

    // 0x142768731: xor rdi, rax
    rdi = v19511;

    // 0x142768738: mov rcx, rdi
    rcx = v19520;

    // 0x14276873f: mov r9, rdi
    r9 = v19520;

    // 0x142768756: or rcx, rbx
    rcx = v19486;

    // 0x142768774: or rax, rcx
    rax = v19558;

    // 0x142768785: mov rax, qword ptr [rbp - 0x370]
    rax = v11152;

    // 0x142768795: mov rcx, qword ptr [rbp - 0x358]
    rcx = v11318;

    // 0x1427687b0: mov r10, rdx
    r10 = v19673;

    // 0x1427687b3: xor r10, r8
    r10 = v19675;

    // 0x1427687ba: mov rcx, r10
    rcx = v19686;

    // 0x1427687c1: mov rdi, r10
    rdi = v19686;

    // 0x1427687d5: mov r9, rdx
    r9 = v19673;

    // 0x1427687d8: xor r9, rax
    r9 = v19715;

    // 0x1427687df: mov rcx, r9
    rcx = v19726;

    // 0x1427687e6: mov r11, r9
    r11 = v19726;

    // 0x1427687ed: shr r11, cl
    r11 = v19741;

    // 0x142768818: mov r9, rdx
    r9 = v19673;

    // 0x14276881b: xor r9, r8
    r9 = v19793;

    // 0x142768822: mov rcx, r9
    rcx = v19804;

    // 0x142768829: mov r10, r9
    r10 = v19804;

    // 0x14276884a: or r8, rax
    r8 = v19786;

    // 0x142768857: xor rdx, rax
    rdx = v19867;

    // 0x14276885e: mov rcx, rdx
    rcx = v19876;

    // 0x142768865: mov r9, rdx
    r9 = v19876;

    // 0x142768888: or rax, r8
    rax = v19860;

    // 0x14276888f: mov rax, qword ptr [rbp - 0x338]
    rax = v12131;

    // 0x14276889f: mov rcx, qword ptr [rbp - 0x330]
    rcx = v12293;

    // 0x1427688c0: mov r8, rdx
    r8 = v20002;

    // 0x1427688c3: xor r8, rax
    r8 = v20004;

    // 0x1427688ca: mov rcx, r8
    rcx = v20015;

    // 0x1427688d1: mov r9, r8
    r9 = v20015;

    // 0x1427688ef: mov r8, rdx
    r8 = v20002;

    // 0x1427688f2: xor r8, rax
    r8 = v20063;

    // 0x1427688f9: mov rcx, r8
    rcx = v20074;

    // 0x142768900: mov rdi, r8
    rdi = v20074;

    // 0x14276892b: mov r9, rdx
    r9 = v20002;

    // 0x14276892e: xor r9, rax
    r9 = v20130;

    // 0x142768935: mov rcx, r9
    rcx = v20141;

    // 0x14276893c: mov r10, r9
    r10 = v20141;

    // 0x142768967: xor rdx, rax
    rdx = v20197;

    // 0x14276896e: mov rcx, rdx
    rcx = v20206;

    // 0x142768975: mov r10, rdx
    r10 = v20206;

    // 0x14276897f: or r9, r8
    r9 = v20123;

    // 0x14276899b: or rax, r9
    rax = v20235;

    // 0x1427689b2: mov r10, qword ptr [rbp - 0x3d8]
    r10 = v3539;

    // 0x1427689c6: mov rdi, r10
    rdi = v20305;

    // 0x1427689c9: xor rdi, rax
    rdi = v20312;

    // 0x1427689d0: mov rcx, rdi
    rcx = v20323;

    // 0x1427689d7: mov r8, rdi
    r8 = v20323;

    // 0x1427689f5: mov rax, r10
    rax = v20305;

    // 0x1427689f8: xor rax, rdi
    rax = v20371;

    // 0x1427689ff: mov rcx, rax
    rcx = v20382;

    // 0x142768a06: mov rdx, rax
    rdx = v20382;

    // 0x142768a31: mov r8, r10
    r8 = v20305;

    // 0x142768a34: xor r8, rax
    r8 = v20438;

    // 0x142768a3b: mov rcx, r8
    rcx = v20449;

    // 0x142768a42: mov r9, r8
    r9 = v20449;

    // 0x142768a6d: mov r9, r10
    r9 = v20305;

    // 0x142768a70: xor r9, rax
    r9 = v20505;

    // 0x142768a77: mov r10, rax
    r10 = v20505;

    // 0x142768a7a: mov rcx, r9
    rcx = v20516;

    // 0x142768a81: mov rax, r9
    rax = v20516;

    // 0x142768a8b: or r8, rdi
    r8 = v20431;

    // 0x142768aa7: or rcx, r8
    rcx = v20547;

    // 0x142768ab4: mov r10, qword ptr [rbp - 0x3e8]
    r10 = v3372;

    // 0x142768ac8: mov r8, r10
    r8 = v20614;

    // 0x142768acb: xor r8, rax
    r8 = v20621;

    // 0x142768ad2: mov rcx, r8
    rcx = v20632;

    // 0x142768ad9: mov rdx, r8
    rdx = v20632;

    // 0x142768af7: mov rdi, r10
    rdi = v20614;

    // 0x142768afa: xor rdi, rax
    rdi = v20679;

    // 0x142768b01: mov rcx, rdi
    rcx = v20690;

    // 0x142768b08: mov r8, rdi
    r8 = v20690;

    // 0x142768b33: mov r8, r10
    r8 = v20614;

    // 0x142768b36: xor r8, rax
    r8 = v20746;

    // 0x142768b3d: mov rcx, r8
    rcx = v20757;

    // 0x142768b44: mov r9, r8
    r9 = v20757;

    // 0x142768b6f: mov r9, r10
    r9 = v20614;

    // 0x142768b72: xor r9, rax
    r9 = v20813;

    // 0x142768b79: mov rcx, r9
    rcx = v20824;

    // 0x142768b7c: mov r10, r9
    r10 = v20824;

    // 0x142768b8a: or r8, rdi
    r8 = v20739;

    // 0x142768ba6: or rax, r8
    rax = v20853;

    // 0x142768bb3: mov rcx, qword ptr [rbp - 0x3e0]
    rcx = v4196;

    // 0x142768bbd: movabs r12, 0x9c4edcb2d2b2aaa5
    r12 = 0x9c4edcb2d2b2aaa5;

    // 0x142768bc7: mov rax, rcx
    rax = v20920;

    // 0x142768bca: mov r11, rcx
    r11 = v20920;

    // 0x142768bcd: xor rax, r12
    rax = v20927;

    // 0x142768bd4: mov rcx, rax
    rcx = v20940;

    // 0x142768bdb: mov rdx, rax
    rdx = v20940;

    // 0x142768be5: movabs r15, 0xffffffffff
    r15 = 0xffffffffff;

    // 0x142768bef: and r14, r15
    r14 = v20969;

    // 0x142768c02: mov rdi, r11
    rdi = v20931;

    // 0x142768c05: xor rdi, rax
    rdi = v20992;

    // 0x142768c0c: mov rcx, rdi
    rcx = v21003;

    // 0x142768c13: mov r8, rdi
    r8 = v21003;

    // 0x142768c35: mov r9, r11
    r9 = v20931;

    // 0x142768c38: xor r9, rax
    r9 = v21054;

    // 0x142768c3f: mov rcx, r9
    rcx = v21065;

    // 0x142768c46: mov rdi, r9
    rdi = v21065;

    // 0x142768c71: mov r9, r11
    r9 = v20931;

    // 0x142768c74: xor r9, rax
    r9 = v21121;

    // 0x142768c7b: mov rcx, r9
    rcx = v21132;

    // 0x142768c82: mov r8, r9
    r8 = v21132;

    // 0x142768c99: or rcx, r10
    rcx = v21096;

    // 0x142768cb5: or rax, rcx
    rax = v21170;

    // 0x142768cc1: movabs r13, 0xffffffffffff
    r13 = 0xffffffffffff;

    // 0x142768ccb: and r14, r13
    r14 = v21235;

    // 0x142768cce: or r14, rdx
    r14 = 0xffffffffffffffff;

    // 0x142768cfa: mov r10, rdx
    r10 = v21291;

    // 0x142768cfd: xor r10, r9
    r10 = v21293;

    // 0x142768d04: mov rcx, r10
    rcx = v21304;

    // 0x142768d0b: mov r8, r10
    r8 = v21304;

    // 0x142768d1f: mov r11, rdx
    r11 = v21291;

    // 0x142768d22: xor r11, rax
    r11 = v21333;

    // 0x142768d29: mov rcx, r11
    rcx = v21344;

    // 0x142768d30: mov rdi, r11
    rdi = v21344;

    // 0x142768d62: mov r9, rdx
    r9 = v21291;

    // 0x142768d65: xor r9, r8
    r9 = v21411;

    // 0x142768d6c: mov rcx, r9
    rcx = v21422;

    // 0x142768d73: mov r10, r9
    r10 = v21422;

    // 0x142768d94: or r8, rax
    r8 = v21404;

    // 0x142768da1: xor rdx, rax
    rdx = v21485;

    // 0x142768da8: mov rcx, rdx
    rcx = v21494;

    // 0x142768daf: mov r9, rdx
    r9 = v21494;

    // 0x142768dd0: or rax, r8
    rax = v21478;

    // 0x142768de0: mov r11, qword ptr [rbp - 0x3d0]
    r11 = v6689;

    // 0x142768de7: mov rax, r11
    rax = v21561;

    // 0x142768dea: xor rax, r8
    rax = v21559;

    // 0x142768df1: mov rcx, rax
    rcx = v21572;

    // 0x142768df8: mov rdi, rax
    rdi = v21572;

    // 0x142768e0f: mov r10, r11
    r10 = v21561;

    // 0x142768e12: xor r10, rax
    r10 = v21608;

    // 0x142768e19: mov rcx, r10
    rcx = v21619;

    // 0x142768e20: mov r9, r10
    r9 = v21619;

    // 0x142768e42: mov r8, r11
    r8 = v21561;

    // 0x142768e45: xor r8, rax
    r8 = v21670;

    // 0x142768e4c: mov rcx, r8
    rcx = v21681;

    // 0x142768e53: mov r10, r8
    r10 = v21681;

    // 0x142768e81: or r8, rcx
    r8 = v21712;

    // 0x142768e8e: mov r10, r11
    r10 = v21561;

    // 0x142768e91: xor r10, rax
    r10 = v21753;

    // 0x142768e98: mov rcx, r10
    rcx = v21764;

    // 0x142768e9f: mov r9, r10
    r9 = v21764;

    // 0x142768ec4: or rax, r8
    rax = v21746;

    // 0x142768ef6: mov r9, rdi
    r9 = v21891;

    // 0x142768ef9: xor r9, rax
    r9 = v21893;

    // 0x142768f00: mov rcx, r9
    rcx = v21904;

    // 0x142768f07: mov r8, r9
    r8 = v21904;

    // 0x142768f27: mov r9, rdi
    r9 = v21891;

    // 0x142768f2a: xor r9, rax
    r9 = v21954;

    // 0x142768f31: mov rcx, r9
    rcx = v21965;

    // 0x142768f38: mov r10, r9
    r10 = v21965;

    // 0x142768f63: mov r10, rdi
    r10 = v21891;

    // 0x142768f66: xor r10, rax
    r10 = v22021;

    // 0x142768f6d: mov rcx, r10
    rcx = v22032;

    // 0x142768f74: mov r11, r10
    r11 = v22032;

    // 0x142768f7b: shr r11, cl
    r11 = v22047;

    // 0x142768f9f: xor rdi, rax
    rdi = v22088;

    // 0x142768fa6: mov rcx, rdi
    rcx = v22097;

    // 0x142768fad: mov r11, rdi
    r11 = v22097;

    // 0x142768fb7: or r10, r9
    r10 = v22014;

    // 0x142768fd3: or rax, r10
    rax = v22126;

    // 0x142769002: mov rax, rdi
    rax = v22232;

    // 0x14276900f: xor rax, r8
    rax = v22236;

    // 0x142769016: mov rcx, rax
    rcx = v22245;

    // 0x14276901d: mov r9, rax
    r9 = v22245;

    // 0x14276903a: mov r10, rdi
    r10 = v22232;

    // 0x14276903d: xor r10, r8
    r10 = v22293;

    // 0x142769044: mov rcx, r10
    rcx = v22304;

    // 0x14276904b: mov rax, r10
    rax = v22304;

    // 0x142769076: mov r10, rdi
    r10 = v22232;

    // 0x142769079: xor r10, r9
    r10 = v22360;

    // 0x142769080: mov rcx, r10
    rcx = v22371;

    // 0x142769087: mov r11, r10
    r11 = v22371;

    // 0x1427690b2: xor rdi, r10
    rdi = v22427;

    // 0x1427690b9: mov rcx, rdi
    rcx = v22436;

    // 0x1427690c0: mov r11, rdi
    r11 = v22436;

    // 0x1427690ca: or r9, r8
    r9 = v22353;

    // 0x1427690e6: or rax, r9
    rax = v22465;

    // 0x142769117: mov r9, rax
    r9 = v22562;

    // 0x14276911a: xor r9, r8
    r9 = v22564;

    // 0x142769121: mov rcx, r9
    rcx = v22575;

    // 0x142769128: mov rdi, r9
    rdi = v22575;

    // 0x142769148: mov r10, rax
    r10 = v22562;

    // 0x14276914b: xor r10, r8
    r10 = v22630;

    // 0x142769152: mov rcx, r10
    rcx = v22641;

    // 0x142769159: mov r9, r10
    r9 = v22641;

    // 0x142769177: mov r11, rax
    r11 = v22562;

    // 0x14276917a: xor r11, r10
    r11 = v22688;

    // 0x14276917d: imul r11, r10
    r11 = 0x65f97b6a19caee61;

    // 0x142769181: mov rcx, r11
    rcx = v22699;

    // 0x142769188: mov r8, r11
    r8 = v22699;

    // 0x14276919c: xor rbx, r9
    rbx = 0x0;

    // 0x1427691b3: xor rax, r9
    rax = v22755;

    // 0x1427691ba: mov rcx, rax
    rcx = v22764;

    // 0x1427691c1: mov r10, rax
    r10 = v22764;

    // 0x1427691d8: or rcx, rbx
    rcx = v22730;

    // 0x1427691f4: or rax, rcx
    rax = v22802;

    // 0x14276920b: mov rsi, qword ptr [rbp - 0x3c8]
    rsi = v9963;

    // 0x142769212: mov r9, rsi
    r9 = v22869;

    // 0x142769215: xor r9, r8
    r9 = v22867;

    // 0x14276921c: mov rcx, r9
    rcx = v22880;

    // 0x142769223: mov rax, r9
    rax = v22880;

    // 0x142769241: mov r8, rsi
    r8 = v22869;

    // 0x142769244: xor r8, rdi
    r8 = v22927;

    // 0x14276924b: mov rcx, r8
    rcx = v22938;

    // 0x142769252: mov r9, r8
    r9 = v22938;

    // 0x142769259: shr r9, cl
    r9 = v22953;

    // 0x142769270: xor rdi, r9
    rdi = 0x0;

    // 0x14276927d: mov r9, rsi
    r9 = v22869;

    // 0x142769280: xor r9, r8
    r9 = v22994;

    // 0x142769287: mov rcx, r9
    rcx = v23005;

    // 0x14276928e: mov r10, r9
    r10 = v23005;

    // 0x1427692af: movabs r9, 0x338c69d6a95ce695
    r9 = 0x338c69d6a95ce695;

    // 0x1427692b9: xor rsi, r9
    rsi = v23061;

    // 0x1427692bc: imul rsi, r9
    rsi = 0x5d7b854344c812b9;

    // 0x1427692c0: mov rcx, rsi
    rcx = v23070;

    // 0x1427692c7: mov r10, rsi
    r10 = v23070;

    // 0x1427692d1: or r8, rdi
    r8 = v22987;

    // 0x1427692db: xor r10, rax
    r10 = 0x92d46ee66046dd4d;

    // 0x1427692ed: or rax, r8
    rax = v23099;

    // 0x1427692f9: and rdx, r15
    rdx = v20969;

    // 0x1427692fc: or rdx, rcx
    rdx = 0xffffffffffffffff;

    // 0x1427692ff: mov rax, qword ptr [rbp - 0x1f8]
    rax = v5255;

    // 0x14276930f: mov rcx, qword ptr [rbp - 0x3f0]
    rcx = v5433;

    // 0x142769316: shl cl, 6
    rcx = 0x0;

    // 0x14276931b: or al, cl
    rax = 0x0;

    // 0x140499266: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x14049926b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x140499275: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b253a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x15;
    *(uint8_t*)0x7fff001fee46 = 0xac;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0x5a;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b253aa: mov dword ptr [r12 + 0x198], 0x46382003
    *(uint8_t*)0x7fff001fefdb = 0x46;
    *(uint8_t*)0x7fff001fefda = 0x38;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint8_t*)0x7fff001fefd8 = 0x3;
    *(uint32_t*)0x7fff001fefd8 = 0x46382003;

    // 0x142b253c0: mov qword ptr [r12 + 0x19c], rdx
    *(uint8_t*)0x7fff001fefe3 = 0x2f;
    *(uint8_t*)0x7fff001fefe2 = 0x8;
    *(uint8_t*)0x7fff001fefe1 = 0xee;
    *(uint8_t*)0x7fff001fefe0 = 0xee;
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0xad;
    *(uint8_t*)0x7fff001fefdd = 0x3d;
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x142b253d2: mov qword ptr [r12 + 0x1a4], rdx
    *(uint8_t*)0x7fff001fefeb = 0x82;
    *(uint8_t*)0x7fff001fefea = 0x1d;
    *(uint8_t*)0x7fff001fefe9 = 0x80;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint8_t*)0x7fff001fefe7 = 0x42;
    *(uint8_t*)0x7fff001fefe6 = 0xcd;
    *(uint8_t*)0x7fff001fefe5 = 0x5e;
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x142b253e7: mov qword ptr [r12 + 0x1ac], rdx
    *(uint8_t*)0x7fff001feff3 = 0xf2;
    *(uint8_t*)0x7fff001feff2 = 0x4d;
    *(uint8_t*)0x7fff001feff1 = 0x31;
    *(uint8_t*)0x7fff001feff0 = 0x80;
    *(uint8_t*)0x7fff001fefef = 0xd5;
    *(uint8_t*)0x7fff001fefee = 0xed;
    *(uint8_t*)0x7fff001fefed = 0x40;
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x1427655ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427655fe: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x15;
    *(uint8_t*)0x7fff001febce = 0xac;
    *(uint8_t*)0x7fff001febcd = 0x7d;
    *(uint8_t*)0x7fff001febcc = 0xc;
    *(uint8_t*)0x7fff001febcb = 0xff;
    *(uint8_t*)0x7fff001febca = 0x5a;
    *(uint8_t*)0x7fff001febc9 = 0xea;
    *(uint64_t*)0x7fff001febc8 = v2825;

    // 0x14276560a: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t289;
    *(uint8_t*)0x7fff001fec4e = t290;
    *(uint8_t*)0x7fff001fec4d = t291;
    *(uint8_t*)0x7fff001fec4c = t292;
    *(uint8_t*)0x7fff001fec4b = t293;
    *(uint8_t*)0x7fff001fec4a = t294;
    *(uint8_t*)0x7fff001fec49 = t295;
    *(uint64_t*)0x7fff001fec48 = v2838;

    // 0x142765616: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t296;
    *(uint8_t*)0x7fff001fed66 = t297;
    *(uint8_t*)0x7fff001fed65 = t298;
    *(uint8_t*)0x7fff001fed64 = t299;
    *(uint8_t*)0x7fff001fed63 = t300;
    *(uint8_t*)0x7fff001fed62 = t301;
    *(uint8_t*)0x7fff001fed61 = t302;
    *(uint64_t*)0x7fff001fed60 = v2851;

    // 0x14276563d: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = t303;
    *(uint8_t*)0x7fff001fec66 = t304;
    *(uint8_t*)0x7fff001fec65 = t305;
    *(uint8_t*)0x7fff001fec64 = t306;
    *(uint8_t*)0x7fff001fec63 = t307;
    *(uint8_t*)0x7fff001fec62 = t308;
    *(uint8_t*)0x7fff001fec61 = t309;
    *(uint64_t*)0x7fff001fec60 = v2864;

    // 0x142765650: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x17f9f50bf1bea9fc;

    // 0x142765657: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x142765666: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5bb2659c4ad8304c;

    // 0x14276566d: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x14276567d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5bb2659c4ad8304b;

    // 0x1427656a1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v2978;

    // 0x1427656b0: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v2991;

    // 0x1427656c7: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x1427656d3: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = t317;
    *(uint8_t*)0x7fff001feb5e = t318;
    *(uint8_t*)0x7fff001feb5d = t319;
    *(uint8_t*)0x7fff001feb5c = t320;
    *(uint8_t*)0x7fff001feb5b = t321;
    *(uint8_t*)0x7fff001feb5a = t322;
    *(uint8_t*)0x7fff001feb59 = t323;
    *(uint64_t*)0x7fff001feb58 = v3019;

    // 0x1427656e2: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t324;
    *(uint8_t*)0x7fff001fec56 = t325;
    *(uint8_t*)0x7fff001fec55 = t326;
    *(uint8_t*)0x7fff001fec54 = t327;
    *(uint8_t*)0x7fff001fec53 = t328;
    *(uint8_t*)0x7fff001fec52 = t329;
    *(uint8_t*)0x7fff001fec51 = t330;
    *(uint64_t*)0x7fff001fec50 = v3032;

    // 0x1427656f9: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3047;

    // 0x142765708: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3060;

    // 0x142765717: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t331;
    *(uint8_t*)0x7fff001fedb6 = t332;
    *(uint8_t*)0x7fff001fedb5 = t333;
    *(uint8_t*)0x7fff001fedb4 = t334;
    *(uint8_t*)0x7fff001fedb3 = t335;
    *(uint8_t*)0x7fff001fedb2 = t336;
    *(uint8_t*)0x7fff001fedb1 = t337;
    *(uint64_t*)0x7fff001fedb0 = v3073;

    // 0x142765723: mov qword ptr [rbp - 0x410], rsi
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v3086;

    // 0x142765732: mov qword ptr [rbp - 0x408], rsi
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v3099;

    // 0x142765741: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x46;
    *(uint8_t*)0x7fff001feb72 = 0x38;
    *(uint8_t*)0x7fff001feb71 = 0x20;
    *(uint64_t*)0x7fff001feb70 = v3112;

    // 0x142765750: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x2f;
    *(uint8_t*)0x7fff001febf6 = 0x8;
    *(uint8_t*)0x7fff001febf5 = 0xee;
    *(uint8_t*)0x7fff001febf4 = 0xee;
    *(uint8_t*)0x7fff001febf3 = 0xfb;
    *(uint8_t*)0x7fff001febf2 = 0xad;
    *(uint8_t*)0x7fff001febf1 = 0x3d;
    *(uint64_t*)0x7fff001febf0 = v3125;

    // 0x14276575f: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x82;
    *(uint8_t*)0x7fff001febee = 0x1d;
    *(uint8_t*)0x7fff001febed = 0x80;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint8_t*)0x7fff001febeb = 0x42;
    *(uint8_t*)0x7fff001febea = 0xcd;
    *(uint8_t*)0x7fff001febe9 = 0x5e;
    *(uint64_t*)0x7fff001febe8 = v3138;

    // 0x1427657b6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xf2;
    *(uint8_t*)0x7fff001fed9e = 0x4d;
    *(uint8_t*)0x7fff001fed9d = 0x31;
    *(uint8_t*)0x7fff001fed9c = 0x80;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0xed;
    *(uint8_t*)0x7fff001fed99 = 0x40;
    *(uint64_t*)0x7fff001fed98 = v3155;

    // 0x1427657dd: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v2972;

    // 0x1427657ea: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x1;
    *(uint8_t*)0x7fff001feb53 = 0x40;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x3d;
    *(uint64_t*)0x7fff001feb50 = v3004;

    // 0x142765834: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3348;

    // 0x142765847: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v3372;

    // 0x14276585a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3406;

    // 0x142765875: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3449;

    // 0x142765895: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3494;

    // 0x1427658a6: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3368;

    // 0x1427658ae: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v3539;

    // 0x1427658f3: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v3607;

    // 0x14276596d: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t338;
    *(uint8_t*)0x7fff001fed16 = t339;
    *(uint8_t*)0x7fff001fed15 = t340;
    *(uint8_t*)0x7fff001fed14 = t341;
    *(uint8_t*)0x7fff001fed13 = t342;
    *(uint8_t*)0x7fff001fed12 = t343;
    *(uint8_t*)0x7fff001fed11 = t344;
    *(uint64_t*)0x7fff001fed10 = v3769;

    // 0x14276597b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3790;

    // 0x14276598c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3810;

    // 0x142765996: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3344;

    // 0x1427659a1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3843;

    // 0x1427659b3: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3865;

    // 0x1427659cb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427659d1: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3914;

    // 0x1427659ec: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3651;

    // 0x142765a27: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x2d;
    *(uint8_t*)0x7fff001fed3e = 0x79;
    *(uint8_t*)0x7fff001fed3d = 0x9d;
    *(uint8_t*)0x7fff001fed3c = 0x66;
    *(uint64_t*)0x7fff001fed38 = v3712;

    // 0x142765a3c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765a42: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v4046;

    // 0x142765a4f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4059;

    // 0x142765a85: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x142765aa0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765aa7: mov qword ptr [rbp - 0x388], rdi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v4174;

    // 0x142765ab2: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x1;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x142765ab9: mov qword ptr [rbp - 0x3e0], r11
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v4196;

    // 0x142765b00: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v4280;

    // 0x142765b12: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4313;

    // 0x142765b35: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b3e: mov byte ptr [rbp - 0xf], dil
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x142765b42: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b54: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4433;

    // 0x142765b86: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b90: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b9a: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765bb3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4596;

    // 0x142765be5: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v4658;

    // 0x142765c19: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c1e: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c32: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4789;

    // 0x142765c64: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c6b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c76: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c8d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4955;

    // 0x142765cb3: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4991;

    // 0x142765cee: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4270;

    // 0x142765cfd: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4352;

    // 0x142765d1e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5143;

    // 0x142765d28: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5015;

    // 0x142765d30: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765d3c: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5190;

    // 0x142765d43: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765d46: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v2673;

    // 0x142765d61: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5255;

    // 0x142765d8a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5308;

    // 0x142765da5: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765dac: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765dba: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765dd7: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v5433;

    // 0x142765dfe: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v5477;

    // 0x142765e20: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e2b: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x142765e2e: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e49: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5592;

    // 0x142765e72: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e79: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e81: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e98: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5742;

    // 0x142765f22: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765f28: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v5915;

    // 0x142765f34: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x142765f47: mov qword ptr [rbp - 0x210], r11
    *(uint64_t*)0x7fff001fec20 = v5771;

    // 0x142765f77: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5889;

    // 0x142765f8c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765f92: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v6052;

    // 0x142765f9e: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x142765fdc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765fe2: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v6149;

    // 0x142765ff1: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x142765ff9: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x142766002: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6187;

    // 0x14276600f: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14276605d: mov dword ptr [rbp - 0x170], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x14276606b: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766075: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660b9: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660c1: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660cc: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660f3: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14276610e: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14276612a: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v6689;

    // 0x14276614c: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v6736;

    // 0x14276615a: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x142766160: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766166: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276617c: mov dword ptr [rbp - 0x2a0], edi
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x142766199: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v6869;

    // 0x1427661ab: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v6896;

    // 0x1427661b9: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427661c9: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427661cf: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427661e7: mov dword ptr [rbp - 0x29c], eax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x142766232: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x142766238: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276623e: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766252: mov dword ptr [rbp - 0x274], edx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x142766276: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276627e: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276628a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427662a1: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x1427662e5: mov dword ptr [rbp - 0x298], edi
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x1427662eb: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427662f2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766305: mov dword ptr [rbp - 0x294], edi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x142766327: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766337: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276633e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766356: mov dword ptr [rbp - 0x290], eax
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x142766381: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v7721;

    // 0x142766399: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663a4: mov byte ptr [rbp - 0xd], bl
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x1427663a7: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663c0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7836;

    // 0x1427663e4: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663f4: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663ff: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276641c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7981;

    // 0x14276647a: mov qword ptr [rbp - 0x3b0], rdi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v8097;

    // 0x142766481: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766487: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276649a: mov qword ptr [rbp - 0x3a8], r8
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v8160;

    // 0x1427664cd: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427664d4: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427664df: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427664f6: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v8326;

    // 0x142766527: mov qword ptr [rbp - 0x328], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v8376;

    // 0x142766553: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276655e: mov byte ptr [rbp - 0xc], bl
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x142766561: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276657e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8504;

    // 0x1427665a0: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427665b2: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427665b8: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427665cf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8639;

    // 0x14276660e: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8707;

    // 0x142766647: mov byte ptr [rbp - 0xe], bl
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x14276664a: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276664f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766664: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8847;

    // 0x142766692: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427666a4: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427666a9: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427666bf: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8998;

    // 0x142766749: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276674f: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v9171;

    // 0x14276675b: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14276676b: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v9027;

    // 0x14276679b: mov qword ptr [rbp - 0x1b8], r10
    *(uint64_t*)0x7fff001fec78 = v9145;

    // 0x1427667b0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427667b7: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v9308;

    // 0x1427667c3: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1427667fe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766804: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v9405;

    // 0x142766813: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142766818: mov dword ptr [rbp - 0x1f0], ebx
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x142766821: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9443;

    // 0x14276682c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v9463;

    // 0x14276684d: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v9505;

    // 0x14276686f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9554;

    // 0x14276688e: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v9596;

    // 0x14276689f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427668a8: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427668cf: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v9710;

    // 0x1427668e4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9739;

    // 0x1427668ef: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427668f6: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766904: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276692e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v9871;

    // 0x14276694a: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9909;

    // 0x14276696c: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v9963;

    // 0x142766994: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001fec00 = v10014;

    // 0x1427669a2: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427669ad: mov dword ptr [rbp - 0x28c], r8d
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x1427669b4: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427669ca: mov dword ptr [rbp - 0x288], edi
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x1427669eb: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10149;

    // 0x142766a00: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v10178;

    // 0x142766a0e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a1b: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a21: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a38: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x142766a81: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a8a: mov dword ptr [rbp - 0x280], edi
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x142766a90: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766aac: mov dword ptr [rbp - 0x27c], ebx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x142766ac9: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766adb: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766ae3: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766b06: mov dword ptr [rbp - 0x270], eax
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x142766b5d: mov dword ptr [rbp - 0x2b0], edi
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x142766b63: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766b69: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766b87: mov dword ptr [rbp - 0x2ac], r8d
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x142766ba2: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766bb1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766bbf: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766be4: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x142766c27: mov qword ptr [rbp - 0x378], rdi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v11080;

    // 0x142766c2e: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c34: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c54: mov qword ptr [rbp - 0x370], r8
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v11152;

    // 0x142766c74: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c83: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c8b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766caf: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v11318;

    // 0x142766cd9: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v11359;

    // 0x142766d0b: mov byte ptr [rbp - 0xa], dl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x142766d0e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d13: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d3a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11494;

    // 0x142766d4f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d61: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d67: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d91: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11629;

    // 0x142766db9: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v11668;

    // 0x142766de0: mov byte ptr [rbp - 9], al
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x142766de3: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766deb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e12: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11796;

    // 0x142766e2a: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e36: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e41: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e6c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11946;

    // 0x142766eb4: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766ebd: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v12068;

    // 0x142766ec4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766ee5: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12131;

    // 0x142766f06: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766f0d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766f17: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766f3b: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v12293;

    // 0x142766fb5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766fbc: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12455;

    // 0x142766fc6: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint32_t*)0x7fff001feb7c = 0x1;

    // 0x142766ffe: mov qword ptr [rbp - 0x2e8], r9
    *(uint8_t*)0x7fff001feb4f = 0xca;
    *(uint8_t*)0x7fff001feb4e = 0x4c;
    *(uint8_t*)0x7fff001feb4d = 0x33;
    *(uint8_t*)0x7fff001feb4c = 0xef;
    *(uint8_t*)0x7fff001feb4b = 0x81;
    *(uint8_t*)0x7fff001feb4a = 0x52;
    *(uint8_t*)0x7fff001feb49 = 0x6f;
    *(uint64_t*)0x7fff001feb48 = v12429;

    // 0x142767013: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142767019: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12574;

    // 0x142767023: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v12587;

    // 0x14276705c: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x142767074: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276707a: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v12702;

    // 0x142767089: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x142767096: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t345;
    *(uint8_t*)0x7fff001fee16 = t346;
    *(uint8_t*)0x7fff001fee15 = t347;
    *(uint8_t*)0x7fff001fee14 = t348;
    *(uint8_t*)0x7fff001fee13 = t349;
    *(uint8_t*)0x7fff001fee12 = t350;
    *(uint8_t*)0x7fff001fee11 = t351;
    *(uint64_t*)0x7fff001fee10 = v12733;

    // 0x1427670b3: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = t352;
    *(uint8_t*)0x7fff001fea3e = t353;
    *(uint8_t*)0x7fff001fea3d = t354;
    *(uint8_t*)0x7fff001fea3c = t355;
    *(uint8_t*)0x7fff001fea3b = t356;
    *(uint8_t*)0x7fff001fea3a = t357;
    *(uint8_t*)0x7fff001fea39 = t358;
    *(uint64_t*)0x7fff001fea38 = v12768;

    // 0x1427671c3: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0xab;
    *(uint8_t*)0x7fff001fec06 = 0x14;
    *(uint8_t*)0x7fff001fec05 = 0x4a;
    *(uint8_t*)0x7fff001fec04 = 0xde;
    *(uint8_t*)0x7fff001fec03 = 0x61;
    *(uint8_t*)0x7fff001fec02 = 0xf4;
    *(uint8_t*)0x7fff001fec01 = 0x1f;
    *(uint64_t*)0x7fff001fec00 = v13074;

    // 0x1427671dc: mov byte ptr [rbp - 0xb], bl
    *(uint8_t*)0x7fff001fee25 = 0x19;

    // 0x1427671f8: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x7038dc6caed72e9;

    // 0x14276720c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13167;

    // 0x142767284: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3dc4110600bcf41;

    // 0x14276728b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13326;

    // 0x142767298: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x1427672db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb96a15b5032866;

    // 0x1427672e2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13432;

    // 0x1427672ec: mov dword ptr [rbp - 0x208], edx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x142767338: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x840548ffce0e62b4;

    // 0x14276733f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13549;

    // 0x14276734c: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14276737e: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x7;
    *(uint8_t*)0x7fff001fec0e = 0xe4;
    *(uint8_t*)0x7fff001fec0d = 0x25;
    *(uint8_t*)0x7fff001fec0c = 0xd9;
    *(uint8_t*)0x7fff001fec0b = 0x4e;
    *(uint8_t*)0x7fff001fec0a = 0x67;
    *(uint8_t*)0x7fff001fec09 = 0xc6;
    *(uint64_t*)0x7fff001fec08 = v13624;

    // 0x14276739b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13662;

    // 0x1427674a6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13959;

    // 0x142767545: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0xb1;
    *(uint8_t*)0x7fff001fec1e = 0x22;
    *(uint8_t*)0x7fff001fec1d = 0xa8;
    *(uint8_t*)0x7fff001fec1c = 0xf5;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xb9;
    *(uint8_t*)0x7fff001fec19 = 0xda;
    *(uint64_t*)0x7fff001fec18 = v14136;

    // 0x14276760e: and r9d, esi
    *(bytes<0>*)<sym> = t359;

    // 0x142767611: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t360;
    *(uint8_t*)0x7fff001fed46 = t361;
    *(uint8_t*)0x7fff001fed45 = t362;
    *(uint8_t*)0x7fff001fed44 = t363;
    *(uint8_t*)0x7fff001fed43 = t364;
    *(uint8_t*)0x7fff001fed42 = t365;
    *(uint8_t*)0x7fff001fed41 = t366;
    *(uint64_t*)0x7fff001fed40 = v14374;

    // 0x142767652: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0xc8;
    *(uint8_t*)0x7fff001fec26 = 0x97;
    *(uint8_t*)0x7fff001fec25 = 0xb2;
    *(uint8_t*)0x7fff001fec24 = 0x84;
    *(uint8_t*)0x7fff001fec23 = 0x6a;
    *(uint8_t*)0x7fff001fec22 = 0xe3;
    *(uint8_t*)0x7fff001fec21 = 0x25;
    *(uint64_t*)0x7fff001fec20 = v14461;

    // 0x14276766b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14505;

    // 0x1427676f2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14666;

    // 0x142767710: cmp r9, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x142767717: mov r8d, edi
    *(bytes<0>*)<sym> = t368;

    // 0x14276771a: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint32_t*)0x7fff001fedec = t368;

    // 0x14276774c: and edi, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x14276775f: cmp r11, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x142767766: mov dword ptr [rbp - 0xf8], r8d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = t372;

    // 0x1427677ac: cmp r13, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x1427677b3: mov r13d, r9d
    *(bytes<0>*)<sym> = t374;

    // 0x1427677b6: mov dword ptr [rbp - 0x100], r9d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = t374;

    // 0x1427677e2: mov ecx, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x1427677e5: and ecx, r13d
    *(bytes<0>*)<sym> = t375;

    // 0x1427677e8: and ecx, edi
    *(bytes<0>*)<sym> = t376;

    // 0x1427677f7: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = t377;
    *(uint8_t*)0x7fff001fec46 = t378;
    *(uint8_t*)0x7fff001fec45 = t379;
    *(uint8_t*)0x7fff001fec44 = t380;
    *(uint8_t*)0x7fff001fec43 = t381;
    *(uint8_t*)0x7fff001fec42 = t382;
    *(uint8_t*)0x7fff001fec41 = t383;
    *(uint64_t*)0x7fff001fec40 = v14978;

    // 0x14276783a: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t384;

    // 0x14276786c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t385;
    *(uint8_t*)0x7fff001fed96 = t386;
    *(uint8_t*)0x7fff001fed95 = t387;
    *(uint8_t*)0x7fff001fed94 = t388;
    *(uint8_t*)0x7fff001fed93 = t389;
    *(uint8_t*)0x7fff001fed92 = t390;
    *(uint8_t*)0x7fff001fed91 = t391;
    *(uint64_t*)0x7fff001fed90 = v15131;

    // 0x142767939: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15376;

    // 0x1427679f7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v15542;

    // 0x1427679fe: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t399;
    *(uint8_t*)0x7fff001fec4e = t400;
    *(uint8_t*)0x7fff001fec4d = t401;
    *(uint8_t*)0x7fff001fec4c = t402;
    *(uint8_t*)0x7fff001fec4b = t403;
    *(uint8_t*)0x7fff001fec4a = t404;
    *(uint8_t*)0x7fff001fec49 = t405;
    *(uint64_t*)0x7fff001fec48 = v15566;

    // 0x142767a3f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t406;
    *(uint8_t*)0x7fff001fed66 = t407;
    *(uint8_t*)0x7fff001fed65 = t408;
    *(uint8_t*)0x7fff001fed64 = t409;
    *(uint8_t*)0x7fff001fed63 = t364;
    *(uint8_t*)0x7fff001fed62 = t365;
    *(uint8_t*)0x7fff001fed61 = t366;
    *(uint64_t*)0x7fff001fed60 = v15625;

    // 0x142767a68: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t410;
    *(uint8_t*)0x7fff001fee06 = t411;
    *(uint8_t*)0x7fff001fee05 = t412;
    *(uint8_t*)0x7fff001fee04 = t413;
    *(uint8_t*)0x7fff001fee03 = t414;
    *(uint8_t*)0x7fff001fee02 = t415;
    *(uint8_t*)0x7fff001fee01 = t416;
    *(uint64_t*)0x7fff001fee00 = v15693;

    // 0x142767a73: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t417;
    *(uint8_t*)0x7fff001fec56 = t418;
    *(uint8_t*)0x7fff001fec55 = t419;
    *(uint8_t*)0x7fff001fec54 = t420;
    *(uint8_t*)0x7fff001fec53 = t421;
    *(uint8_t*)0x7fff001fec52 = t422;
    *(uint8_t*)0x7fff001fec51 = t423;
    *(uint64_t*)0x7fff001fec50 = v15715;

    // 0x142767a9d: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t424;
    *(uint8_t*)0x7fff001fec5e = t425;
    *(uint8_t*)0x7fff001fec5d = t426;
    *(uint8_t*)0x7fff001fec5c = t427;
    *(uint8_t*)0x7fff001fec5b = t428;
    *(uint8_t*)0x7fff001fec5a = t429;
    *(uint8_t*)0x7fff001fec59 = t430;
    *(uint64_t*)0x7fff001fec58 = v15750;

    // 0x142767b4e: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v15949;

    // 0x142767c14: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t431;
    *(uint8_t*)0x7fff001fed6e = t432;
    *(uint8_t*)0x7fff001fed6d = t433;
    *(uint8_t*)0x7fff001fed6c = t434;
    *(uint8_t*)0x7fff001fed6b = t435;
    *(uint8_t*)0x7fff001fed6a = t436;
    *(uint8_t*)0x7fff001fed69 = t437;
    *(uint64_t*)0x7fff001fed68 = v16187;

    // 0x142767c1f: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = t438;
    *(uint8_t*)0x7fff001fec76 = t439;
    *(uint8_t*)0x7fff001fec75 = t440;
    *(uint8_t*)0x7fff001fec74 = t441;
    *(uint8_t*)0x7fff001fec73 = t442;
    *(uint8_t*)0x7fff001fec72 = t443;
    *(uint8_t*)0x7fff001fec71 = t444;
    *(uint64_t*)0x7fff001fec70 = v16205;

    // 0x1427684ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t445;
    *(uint8_t*)0x7fff001fedde = t446;
    *(uint8_t*)0x7fff001feddd = t447;
    *(uint8_t*)0x7fff001feddc = t448;
    *(uint8_t*)0x7fff001feddb = t449;
    *(uint8_t*)0x7fff001fedda = t450;
    *(uint8_t*)0x7fff001fedd9 = t451;
    *(uint64_t*)0x7fff001fedd8 = v18863;

    // 0x142768535: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t452;
    *(uint8_t*)0x7fff001fec6e = t453;
    *(uint8_t*)0x7fff001fec6d = t454;
    *(uint8_t*)0x7fff001fec6c = t455;
    *(uint8_t*)0x7fff001fec6b = t456;
    *(uint8_t*)0x7fff001fec6a = t457;
    *(uint8_t*)0x7fff001fec69 = t458;
    *(uint64_t*)0x7fff001fec68 = v18937;

    // 0x142768664: mov qword ptr [rbp - 0x1d0], rbx
    *(uint8_t*)0x7fff001fec67 = t459;
    *(uint8_t*)0x7fff001fec66 = t460;
    *(uint8_t*)0x7fff001fec65 = t461;
    *(uint8_t*)0x7fff001fec64 = t462;
    *(uint8_t*)0x7fff001fec63 = t463;
    *(uint8_t*)0x7fff001fec62 = t464;
    *(uint8_t*)0x7fff001fec61 = t465;
    *(uint64_t*)0x7fff001fec60 = v19269;
```
