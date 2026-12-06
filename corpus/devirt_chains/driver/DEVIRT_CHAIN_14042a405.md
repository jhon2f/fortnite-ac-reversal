# Devirtualized pseudocode — chain driver_14042a405

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a405` |
| seed | `0x3b15a14e1a6806bc` |
| insns_emulated | `4000` |
| expected_insns | `2112` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141900b0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3602 |
| raw mem_writes | 3768 |
| stmts after lifting | 7370 |
| constant-only writes before fold | 4555 |
| constant-only writes after fold  | 4555 |
| byte-stores coalesced | 392 |
| stmts killed by DCE | 3716 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xa
   rcx = 0xa
   rdx = 0x76351646b6aca24d
   r12 = 0xd9ab1ef132b9a7b
   r13 = 0x84b8758061d77f76
   rsp = 0x7fff001fec40
   rip = 0x141900b0f
```

## CSE common sub-expressions

```
    t1 = (v2852 + v2053)
    t2 = (v2931 - v2921)
    t3 = (v2941 + v2933)
    t4 = (v2951 + v2921)
    t5 = (v2965 * v2818)
    t6 = (v2972 + v2057)
    t7 = (v3189 >> 0x26)
    t8 = zext<?>(v3198)
    t9 = (v3209 & v3207)
   t10 = (v2844 + v3006)
   t11 = (v3226 & v3207)
   t12 = (v3218 + v3235)
   t13 = concat(0x0, (((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0))
   t14 = (v3237 & v3207)
   t15 = zext<?>(v3277)
   t16 = (v3278 << 0x26)
   t17 = (v3286 | v3262)
   t18 = (v3355 - v3293)
   t19 = (v3544 * v3086)
   t20 = (v3551 + 0xd4)
   t21 = (v5697 * v5699)
   t22 = (v5717 - v5713)
   t23 = (v5779 * v5781)
   t24 = (v5809 * v5811)
   t25 = (v5813 + v5783)
   t26 = (v5805 * v5777)
   t27 = (v5829 + v5825)
   t28 = (v5817 + v5839)
   t29 = (v5825 - v5839)
   t30 = (v5859 * v5781)
   t31 = (v5865 * v5781)
   t32 = (v5861 + v5851)
   t33 = (v5867 + v5851)
   t34 = (v5843 + v5889)
   t35 = (v5879 - v5889)
   t36 = (v5954 | v5956)
   t37 = (v5956 + v5686)
   t38 = (v5965 - v5958)
   t39 = (v5979 & v5977)
   t40 = (v5967 & v5977)
   t41 = (v5956 >> 0x21)
   t42 = zext<?>(v6011)
   t43 = zext<?>(v6027)
   t44 = (v5969 & v5977)
   t45 = zext<?>(v6051)
   t46 = (v6052 << 0x21)
   t47 = (v6071 | v6036)
   t48 = (v6085 * v6087)
   t49 = (v6087 - v6078)
   t50 = (v6089 - v6078)
   t51 = (v6105 - v6101)
   t52 = (v6125 + v6078)
   t53 = (v6335 * v6337)
   t54 = (v6368 * v6370)
   t55 = (v6382 * v6384)
   t56 = (v6386 + v6372)
   t57 = (v6378 * v6366)
   t58 = (v6370 * v6384)
   t59 = (v6406 + v6398)
   t60 = (v6402 + v6398)
   t61 = (v6390 + v6426)
   t62 = (v6416 - v6426)
   t63 = (v6455 + v6430)
   t64 = (v6987 + v6871)
   t65 = zext<?>(v7253)
   t66 = zext<?>(v7256)
   t67 = zext<?>(v7270)
   t68 = zext<?>(v7273)
   t69 = (v7281 >> 0x19)
   t70 = zext<?>(v7301)
   t71 = zext<?>(v7304)
   t72 = zext<?>(v7362)
   t73 = (v7363 << 0x19)
   t74 = (v7274 | v7373)
   t75 = zext<?>(v7387)
   t76 = (v7395 >> 0x32)
   t77 = zext<?>(v7435)
   t78 = (v7491 << 0x32)
   t79 = (v7380 & v7506)
   t80 = (v7508 - v7243)
   t81 = (v7515 + v7499)
   t82 = zext<?>(v8171)
   t83 = zext<?>(v8176)
   t84 = zext<?>(v8186)
   t85 = zext<?>(v8189)
   t86 = (v8197 >> 0x19)
   t87 = zext<?>(v8206)
   t88 = zext<?>(v8209)
   t89 = zext<?>(v8246)
   t90 = zext<?>(v8257)
   t91 = (v8247 << 0x19)
   t92 = (v8190 | v8265)
   t93 = (v8163 >> 0x32)
   t94 = zext<?>(v8286)
   t95 = (v8272 & v8350)
   t96 = (v8342 << 0x32)
   t97 = (v8352 - v8165)
   t98 = (v8366 + v8359)
   t99 = (v8382 * v7048)
  t100 = zext<?>(v8397)
  t101 = zext<?>(v8453)
  t102 = zext<?>(v8461)
  t103 = (v8374 - v8167)
  t104 = zext<?>(v8499)
  t105 = concat(extract<63:16>(v8500), (extract<15:0>(v8499) + zext<?>(v8532)))
  t106 = zext<?>(v8546)
  t107 = zext<?>(v8555)
  t108 = zext<?>(v8563)
  t109 = zext<?>(v8572)
  t110 = zext<?>(v8581)
  t111 = (v9615 ^ v9611)
  t112 = (v9617 * v9611)
  t113 = (v9628 >> 0x3c)
  t114 = (v9654 >> 0x32)
  t115 = zext<?>(v9665)
  t116 = (v9658 >> (zext<64>(extract<7:0>(v9630)) & 0x3f))
  t117 = (v9668 ^ v9624)
  t118 = (v9698 * v9611)
  t119 = (v9711 ^ v9709)
  t120 = (v9715 * v9709)
  t121 = (v9726 >> 0x3c)
  t122 = (v9735 >> 0x32)
  t123 = zext<?>(v9746)
  t124 = (v9739 >> (zext<64>(extract<7:0>(v9728)) & 0x3f))
  t125 = (v9749 ^ v9722)
  t126 = (v9756 * v9709)
  t127 = (v9769 ^ v9767)
  t128 = (v9771 * v9767)
  t129 = (v9782 >> 0x3c)
  t130 = (v9791 >> 0x32)
  t131 = zext<?>(v9802)
  t132 = (v9795 >> (zext<64>(extract<7:0>(v9784)) & 0x3f))
  t133 = (v9805 ^ v9778)
  t134 = (v9812 * v9767)
  t135 = (v9819 ^ v9705)
  t136 = (v9830 ^ v9823)
  t137 = (v9841 ^ v9839)
  t138 = (v9843 * v9839)
  t139 = (v9854 >> 0x3c)
  t140 = (v9863 >> 0x32)
  t141 = zext<?>(v9874)
  t142 = (v9867 >> (zext<64>(extract<7:0>(v9856)) & 0x3f))
  t143 = (v9877 ^ v9850)
  t144 = (v9884 * v9839)
  t145 = (v9891 ^ v9705)
  t146 = (v9902 ^ v9895)
  t147 = (v9763 ^ v9705)
  t148 = (v9935 + v9917)
  t149 = (v9904 | v9832)
  t150 = concat(0x0, ((v9957 == 1) ? 0x1 : 0x0))
  t151 = (v9969 ^ v9967)
  t152 = (v9971 * v9967)
  t153 = (v9982 >> 0x3c)
  t154 = (v9991 >> 0x32)
  t155 = zext<?>(v10002)
  t156 = (v9995 >> (zext<64>(extract<7:0>(v9984)) & 0x3f))
  t157 = (v10005 ^ v9978)
  t158 = (v10023 * v9967)
  t159 = (v10030 ^ v9705)
  t160 = concat(0x0, ((v10049 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v10055)
  t162 = (v9937 * v10063)
  t163 = (v10170 - v10142)
  t164 = (v10180 + v10142)
  t165 = (v10135 - v10184)
  t166 = (v10200 + v10192)
  t167 = (v10344 + v10184)
  t168 = (v10694 - v10686)
  t169 = (v10750 + v10696)
  t170 = (v10830 - v10817)
  t171 = (v10778 - v10686)
  t172 = (v10885 ^ v10881)
  t173 = (v10887 * v10881)
  t174 = (v10898 >> 0x3c)
  t175 = (v10907 >> 0x2c)
  t176 = zext<?>(v10920)
  t177 = (v10913 >> (zext<64>(extract<7:0>(v10900)) & 0x3f))
  t178 = (v10930 + v10873)
  t179 = (v10923 ^ v10894)
  t180 = (v10940 * v10881)
  t181 = (v10953 ^ v10951)
  t182 = (v10955 * v10951)
  t183 = (v10966 >> 0x3c)
  t184 = (v10975 >> 0x2c)
  t185 = zext<?>(v10988)
  t186 = (v10981 >> (zext<64>(extract<7:0>(v10968)) & 0x3f))
  t187 = (v10991 ^ v10962)
  t188 = (v10998 * v10951)
  t189 = (v11005 ^ v10947)
  t190 = concat(0x0, ((v11055 == 1) ? 0x1 : 0x0))
  t191 = (v11072 ^ v11070)
  t192 = (v11074 * v11070)
  t193 = (v11085 >> 0x3c)
  t194 = (v11094 >> 0x2c)
  t195 = zext<?>(v11105)
  t196 = (v11098 >> (zext<64>(extract<7:0>(v11087)) & 0x3f))
  t197 = (v11108 ^ v11081)
  t198 = (v11115 * v11070)
  t199 = (v11122 ^ v10947)
  t200 = concat(0x0, ((v11148 == 1) ? 0x1 : 0x0))
  t201 = (v11171 ^ v11169)
  t202 = (v11173 * v11169)
  t203 = (v11184 >> 0x3c)
  t204 = (v11193 >> 0x2c)
  t205 = zext<?>(v11204)
  t206 = (v11197 >> (zext<64>(extract<7:0>(v11186)) & 0x3f))
  t207 = (v11207 ^ v11180)
  t208 = (v11229 * v11169)
  t209 = (v11236 ^ v10947)
  t210 = concat(0x0, ((v11262 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v11266)
  t212 = (v10883 ^ v11274)
  t213 = (v11276 * v11274)
  t214 = (v11287 >> 0x3c)
  t215 = (v11296 >> 0x2c)
  t216 = zext<?>(v11307)
  t217 = (v11300 >> (zext<64>(extract<7:0>(v11289)) & 0x3f))
  t218 = (v11310 ^ v11283)
  t219 = (v11317 * v11274)
  t220 = (v11324 ^ v10947)
  t221 = (v11328 - v10686)
  t222 = (v11367 + v11359)
  t223 = (v11393 + v6856)
  t224 = (v11411 + v11425)
  t225 = zext<?>(v11473)
  t226 = zext<?>(v11489)
  t227 = (v11516 - v11518)
  t228 = (v11518 + v11490)
  t229 = (v11530 * v11528)
  t230 = (v11532 * v10056)
  t231 = (v11542 + v11520)
  t232 = (v11549 - v11490)
  t233 = (v11557 - v11536)
  t234 = (v11573 + v11565)
  t235 = (v11585 + v11520)
  t236 = (v11592 - v11490)
  t237 = (v11600 - v11536)
  t238 = (v11614 - v11610)
  t239 = (v11630 + v11622)
  t240 = zext<?>(v11668)
  t241 = zext<?>(v11673)
  t242 = zext<?>(v11682)
  t243 = zext<?>(v11693)
  t244 = zext<?>(v11718)
  t245 = zext<?>(v11726)
  t246 = (v11734 * v11727)
  t247 = (v11744 - v11528)
  t248 = (v11746 - v11536)
  t249 = (v11754 - v11610)
  t250 = (v11762 - v11740)
  t251 = (v11736 - v11528)
  t252 = (v11784 - v11536)
  t253 = (v11792 - v11610)
  t254 = (v11800 - v11740)
  t255 = (v11832 - v11528)
  t256 = (v11839 - v11536)
  t257 = (v11847 - v11610)
  t258 = (v11855 - v11740)
  t259 = (v11887 + v11879)
  t260 = (v11897 - v11528)
  t261 = (v11528 + v11536)
  t262 = (v11899 - v11536)
  t263 = (v11907 + v11610)
  t264 = (v11915 - v11610)
  t265 = (v11923 + v11740)
  t266 = (v11931 - v11740)
  t267 = (v12069 * v12077)
  t268 = (v12083 * v12077)
  t269 = (v12085 - v12079)
  t270 = (v12089 * v10056)
  t271 = (v12097 + v12079)
  t272 = -(v12101)
  t273 = (v12145 - v12101)
  t274 = (v12101 + v12141)
  t275 = (v12147 - v12141)
  t276 = (v12320 - v12341)
  t277 = (v12334 + v12343)
  t278 = (v12359 + v12351)
  t279 = (v12371 + v12343)
  t280 = (v12378 - v12388)
  t281 = (v12400 + v12392)
  t282 = (v12410 + v12388)
  t283 = (v12341 + v12414)
  t284 = -(v12414)
  t285 = (v12463 * v12465)
  t286 = (v12471 * v12467)
  t287 = (v12477 * v12467)
  t288 = (v12479 - v12465)
  t289 = (v12491 + v12483)
  t290 = (v12505 + v12483)
  t291 = (v12507 - v12501)
  t292 = (v12527 + v12523)
  t293 = (v12483 - v12525)
  t294 = (v12567 - v12555)
  t295 = (v12547 + v12589)
  t296 = (v12617 + v12609)
  t297 = (v12473 + v12465)
  t298 = (v12635 + v12525)
  t299 = (v12627 - v12555)
  t300 = (v12643 + v12555)
  t301 = (v12931 & 0xffffffffffffff00)
  t302 = (v12940 | v12933)
  t303 = (v12949 * v12951)
  t304 = (v12957 * v12951)
  t305 = (v12951 * v12942)
  t306 = (v12967 * v12963)
  t307 = (v12973 * v12963)
  t308 = -(v12942)
  t309 = (v12981 + v12975)
  t310 = (v12969 + v12942)
  t311 = (v12975 - v12942)
  t312 = (v13009 + v12929)
  t313 = (v13001 + v12997)
  t314 = (v13017 - v12997)
  t315 = (v13066 - v13064)
  t316 = (v13076 + v13068)
  t317 = (v13100 - v13092)
  t318 = (v13116 - v13092)
  t319 = (v13136 + v13134)
  t320 = (v13092 + v6856)
  t321 = (v13162 + v13154)
  t322 = (v13195 + v12959)
  t323 = (v12959 - v13205)
  t324 = (v13217 + v13209)
  t325 = (v13209 - v13227)
  t326 = (v13239 + v13231)
  t327 = (v13261 + v13253)
  t328 = (v13263 + 0x3dbf2)
  t329 = (v13291 + v13283)
  t330 = (v13313 + v13305)
  t331 = (v12953 + v7087)
  t332 = (v13327 + v13205)
  t333 = (v13335 + v13227)
  t334 = (v13383 + v13375)
  t335 = (v13385 + v11497)
  t336 = (v13613 * v13611)
  t337 = (v13619 >> 0x20)
  t338 = (v13628 >> 0x3c)
  t339 = (v13621 >> (zext<64>(extract<7:0>(v13630)) & 0x3f))
  t340 = (v15171 ^ v15169)
  t341 = (v15175 * v15169)
  t342 = (v15186 >> 0x3c)
  t343 = (v15214 >> 0x1a)
  t344 = zext<?>(v15225)
  t345 = (v15218 >> (zext<64>(extract<7:0>(v15188)) & 0x3f))
  t346 = (v15245 ^ v15243)
  t347 = (v15247 * v15243)
  t348 = (v15258 >> 0x3c)
  t349 = (v15267 >> 0x1a)
  t350 = zext<?>(v15278)
  t351 = (v15271 >> (zext<64>(extract<7:0>(v15260)) & 0x3f))
  t352 = (v15228 ^ v15182)
  t353 = (v15288 * v15169)
  t354 = (v15281 ^ v15254)
  t355 = (v15299 * v15243)
  t356 = (v15295 ^ v15306)
  t357 = concat(0x0, ((v15332 == 1) ? 0x1 : 0x0))
  t358 = (v15351 ^ v15338)
  t359 = (v15353 * v15338)
  t360 = (v15364 >> 0x3c)
  t361 = (v15373 >> 0x1a)
  t362 = zext<?>(v15388)
  t363 = (v15381 >> (zext<64>(extract<7:0>(v15366)) & 0x3f))
  t364 = (v15391 ^ v15360)
  t365 = (v15398 * v15338)
  t366 = (v15405 ^ v15306)
  t367 = concat(0xb5b4c8cba9b993, ((v15435 == 1) ? 0x1 : 0x0))
  t368 = (v15441 ^ v15439)
  t369 = (v15443 * v15439)
  t370 = (v15454 >> 0x3c)
  t371 = (v15463 >> 0x1a)
  t372 = zext<?>(v15474)
  t373 = (v15467 >> (zext<64>(extract<7:0>(v15456)) & 0x3f))
  t374 = (v15477 ^ v15450)
  t375 = (v15484 * v15439)
  t376 = zext<?>(v15495)
  t377 = concat(extract<63:8>(v15496), (((v15332 == 1) ? 0x1 : 0x0) & ((v15435 == 1) ? 0x1 : 0x0)))
  t378 = concat(extract<63:8>(v15496), 0x0)
  t379 = (v15491 ^ v15306)
  t380 = concat(0x0, ((v15534 == 1) ? 0x1 : 0x0))
  t381 = concat(0x0, (((v15534 == 1) ? 0x1 : 0x0) & ((v15435 == 1) ? 0x1 : 0x0)))
  t382 = (v18972 ^ v18970)
  t383 = (v18974 * v18970)
  t384 = (v18985 >> 0x3c)
  t385 = concat(extract<63:8>(v18981), 0x1a)
  t386 = (v18994 >> 0x1a)
  t387 = zext<?>(v19007)
  t388 = (v19000 >> (zext<64>(extract<7:0>(v18987)) & 0x3f))
  t389 = (v19010 ^ v18996)
  t390 = (v19017 * v18970)
  t391 = (v19024 ^ v15306)
  t392 = (v19046 - v18328)
  t393 = (v19105 + v19097)
  t394 = (v19288 - v19282)
  t395 = (v19267 - v19282)
  t396 = (v19326 * v19265)
  t397 = (v19332 - v19282)
  t398 = (v19348 - v19358)
  t399 = (v19318 - v19358)
  t400 = (v19380 + v19358)
  t401 = (v19513 - v19515)
  t402 = (v19529 - v19515)
  t403 = (v19525 + v19515)
  t404 = (v19531 - v19525)
  t405 = (v19517 - v19525)
  t406 = (v19628 + v19561)
  t407 = (v19657 - v19661)
  t408 = (v19671 + v19663)
  t409 = (v19661 + v19700)
  t410 = (v19712 - v19704)
  t411 = (v19692 + v19714)
  t412 = (v20105 - v19704)
  t413 = (v20117 + v20135)
  t414 = (v20127 + v20135)
  t415 = -(v20147)
  t416 = (v20331 - v20359)
  t417 = (v20347 - v20359)
  t418 = (v20409 + v20391)
  t419 = (v21195 - v21197)
  t420 = (v21197 + v21209)
  t421 = concat(extract<63:8>(v21457), 0x0)
  t422 = (v21505 - v21215)
  t423 = (v21521 + v21514)
  t424 = (v21537 - v21209)
  t425 = (v21567 + v21551)
  t426 = (v21921 + v19028)
  t427 = (v21961 + v21953)
  t428 = zext<?>(v22591)
  t429 = zext<?>(v23029)
  t430 = zext<?>(v23036)
  t431 = concat(extract<63:8>(v23037), extract<7:0>(v23036))
  t432 = zext<?>(v23065)
  t433 = zext<?>(v23077)
  t434 = zext<?>(v23098)
  t435 = zext<?>(v23106)
  t436 = zext<?>(v23126)
  t437 = concat(0x0, (((~(v23143) & ~(v23147)) == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v23151)
  t439 = zext<?>(v23160)
  t440 = zext<?>(v23171)
  t441 = concat(extract<63:8>(v23078), (((~(v23181) & ~(v23185)) == 1) ? 0x1 : 0x0))
  t442 = concat(extract<63:8>(v23152), ((v23194 == 1) ? 0x1 : 0x0))
  t443 = concat(0x0, ((((~(v23143) & ~(v23147)) == 1) ? 0x1 : 0x0) & ((v23194 == 1) ? 0x1 : 0x0)))
  t444 = concat(0x0, (((((~(v23143) & ~(v23147)) == 1) ? 0x1 : 0x0) & ((v23194 == 1) ? 0x1 : 0x0)) | (((~(v23181) & ~(v23185)) == 1) ? 0x1 : 0x0)))
  t445 = concat(0x0, ((((((~(v23143) & ~(v23147)) == 1) ? 0x1 : 0x0) & ((v23194 == 1) ? 0x1 : 0x0)) | (((~(v23181) & ~(v23185)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v23036)))
  t446 = zext<?>(v23220)
  t447 = zext<?>(v23228)
  t448 = zext<?>(v23237)
  t449 = zext<?>(v23240)
  t450 = zext<?>(v23248)
  t451 = zext<?>(v23256)
  t452 = zext<?>(v23264)
  t453 = (v23283 ^ v23281)
  t454 = (v23285 * v23281)
  t455 = (v23296 >> 0x3c)
  t456 = (v23322 >> 0x3c)
  t457 = zext<?>(v23333)
  t458 = (v23326 >> (zext<64>(extract<7:0>(v23298)) & 0x3f))
  t459 = (v23336 ^ v23292)
  t460 = (v23352 * v23281)
  t461 = (v23365 ^ v23363)
  t462 = (v23367 * v23363)
  t463 = (v23378 >> 0x3c)
  t464 = (v23387 >> 0x3c)
  t465 = zext<?>(v23400)
  t466 = (v23393 >> (zext<64>(extract<7:0>(v23380)) & 0x3f))
  t467 = (v23403 ^ v23374)
  t468 = (v23410 * v23363)
  t469 = (v23417 ^ v23359)
  t470 = (v23428 ^ v23421)
  t471 = (v23439 ^ v23437)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2051)
  t508 = extract<55:48>(v2051)
  t509 = extract<47:40>(v2051)
  t510 = extract<39:32>(v2051)
  t511 = extract<31:24>(v2051)
  t512 = extract<23:16>(v2051)
  t513 = extract<15:8>(v2051)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2403)
  t536 = extract<55:48>(v2403)
  t537 = extract<47:40>(v2403)
  t538 = extract<39:32>(v2403)
  t539 = extract<31:24>(v2403)
  t540 = extract<23:16>(v2403)
  t541 = extract<15:8>(v2403)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2049)
  t550 = extract<55:48>(v2049)
  t551 = extract<47:40>(v2049)
  t552 = extract<39:32>(v2049)
  t553 = extract<31:24>(v2049)
  t554 = extract<23:16>(v2049)
  t555 = extract<15:8>(v2049)
  t556 = extract<63:56>(v2805)
  t557 = extract<55:48>(v2805)
  t558 = extract<47:40>(v2805)
  t559 = extract<39:32>(v2805)
  t560 = extract<31:24>(v2805)
  t561 = extract<23:16>(v2805)
  t562 = extract<15:8>(v2805)
  t563 = extract<63:56>(v2818)
  t564 = extract<55:48>(v2818)
  t565 = extract<47:40>(v2818)
  t566 = extract<39:32>(v2818)
  t567 = extract<31:24>(v2818)
  t568 = extract<23:16>(v2818)
  t569 = extract<15:8>(v2818)
  t570 = extract<63:56>(v2987)
  t571 = extract<55:48>(v2987)
  t572 = extract<47:40>(v2987)
  t573 = extract<39:32>(v2987)
  t574 = extract<31:24>(v2987)
  t575 = extract<23:16>(v2987)
  t576 = extract<15:8>(v2987)
  t577 = extract<63:56>(v3021)
  t578 = extract<55:48>(v3021)
  t579 = extract<47:40>(v3021)
  t580 = extract<39:32>(v3021)
  t581 = extract<31:24>(v3021)
  t582 = extract<23:16>(v3021)
  t583 = extract<15:8>(v3021)
  t584 = extract<63:56>(v3073)
  t585 = extract<55:48>(v3073)
  t586 = extract<47:40>(v3073)
  t587 = extract<39:32>(v3073)
  t588 = extract<31:24>(v3073)
  t589 = extract<23:16>(v3073)
  t590 = extract<15:8>(v3073)
  t591 = extract<63:56>(v3086)
  t592 = extract<55:48>(v3086)
  t593 = extract<47:40>(v3086)
  t594 = extract<39:32>(v3086)
  t595 = extract<31:24>(v3086)
  t596 = extract<23:16>(v3086)
  t597 = extract<15:8>(v3086)
  t598 = extract<63:56>(v2844)
  t599 = extract<55:48>(v2844)
  t600 = extract<47:40>(v2844)
  t601 = extract<39:32>(v2844)
  t602 = extract<31:24>(v2844)
  t603 = extract<23:16>(v2844)
  t604 = extract<15:8>(v2844)
  t605 = (extract<31:0>(v3191) + 0x1ff)
  t606 = (v3211 - v3228)
  t607 = (v3262 - v3235)
  t608 = ((extract<31:0>(v3260) + v3198) + zext<?>(v3271))
  t609 = extract<63:56>(v3557)
  t610 = extract<55:48>(v3557)
  t611 = extract<47:40>(v3557)
  t612 = extract<39:32>(v3557)
  t613 = extract<31:24>(v3557)
  t614 = extract<23:16>(v3557)
  t615 = extract<15:8>(v3557)
  t616 = extract<63:56>(v5745)
  t617 = extract<55:48>(v5745)
  t618 = extract<47:40>(v5745)
  t619 = extract<39:32>(v5745)
  t620 = extract<31:24>(v5745)
  t621 = extract<23:16>(v5745)
  t622 = extract<15:8>(v5745)
  t623 = extract<63:56>(v5913)
  t624 = extract<55:48>(v5913)
  t625 = extract<47:40>(v5913)
  t626 = extract<39:32>(v5913)
  t627 = extract<31:24>(v5913)
  t628 = extract<23:16>(v5913)
  t629 = extract<15:8>(v5913)
  t630 = extract<31:0>(v6002)
  t631 = (v5988 - v5981)
  t632 = (extract<31:0>(v6002) + zext<?>(v6021))
  t633 = (v5988 - v6036)
  t634 = (v6027 - (v6011 + zext<?>(v6045)))
  t635 = extract<63:56>(v5948)
  t636 = extract<55:48>(v5948)
  t637 = extract<47:40>(v5948)
  t638 = extract<39:32>(v5948)
  t639 = extract<31:24>(v5948)
  t640 = extract<23:16>(v5948)
  t641 = extract<15:8>(v5948)
  t642 = extract<63:56>(v6133)
  t643 = extract<55:48>(v6133)
  t644 = extract<47:40>(v6133)
  t645 = extract<39:32>(v6133)
  t646 = extract<31:24>(v6133)
  t647 = extract<23:16>(v6133)
  t648 = extract<15:8>(v6133)
  t649 = extract<63:56>(v6347)
  t650 = extract<55:48>(v6347)
  t651 = extract<47:40>(v6347)
  t652 = extract<39:32>(v6347)
  t653 = extract<31:24>(v6347)
  t654 = extract<23:16>(v6347)
  t655 = extract<15:8>(v6347)
  t656 = extract<63:56>(v6459)
  t657 = extract<55:48>(v6459)
  t658 = extract<47:40>(v6459)
  t659 = extract<39:32>(v6459)
  t660 = extract<31:24>(v6459)
  t661 = extract<23:16>(v6459)
  t662 = extract<15:8>(v6459)
  t663 = extract<63:56>(v6829)
  t664 = extract<55:48>(v6829)
  t665 = extract<47:40>(v6829)
  t666 = extract<39:32>(v6829)
  t667 = extract<31:24>(v6829)
  t668 = extract<23:16>(v6829)
  t669 = extract<15:8>(v6829)
  t670 = extract<63:56>(v6871)
  t671 = extract<55:48>(v6871)
  t672 = extract<47:40>(v6871)
  t673 = extract<39:32>(v6871)
  t674 = extract<31:24>(v6871)
  t675 = extract<23:16>(v6871)
  t676 = extract<15:8>(v6871)
  t677 = extract<63:56>(v6989)
  t678 = extract<55:48>(v6989)
  t679 = extract<47:40>(v6989)
  t680 = extract<39:32>(v6989)
  t681 = extract<31:24>(v6989)
  t682 = extract<23:16>(v6989)
  t683 = extract<15:8>(v6989)
  t684 = extract<63:56>(v7048)
  t685 = extract<55:48>(v7048)
  t686 = extract<47:40>(v7048)
  t687 = extract<39:32>(v7048)
  t688 = extract<31:24>(v7048)
  t689 = extract<23:16>(v7048)
  t690 = extract<15:8>(v7048)
  t691 = extract<63:56>(v7061)
  t692 = extract<55:48>(v7061)
  t693 = extract<47:40>(v7061)
  t694 = extract<39:32>(v7061)
  t695 = extract<31:24>(v7061)
  t696 = extract<23:16>(v7061)
  t697 = extract<15:8>(v7061)
  t698 = extract<63:56>(v7074)
  t699 = extract<55:48>(v7074)
  t700 = extract<47:40>(v7074)
  t701 = extract<39:32>(v7074)
  t702 = extract<31:24>(v7074)
  t703 = extract<23:16>(v7074)
  t704 = extract<15:8>(v7074)
  t705 = extract<63:56>(v7100)
  t706 = extract<55:48>(v7100)
  t707 = extract<47:40>(v7100)
  t708 = extract<39:32>(v7100)
  t709 = extract<31:24>(v7100)
  t710 = extract<23:16>(v7100)
  t711 = extract<15:8>(v7100)
  t712 = extract<63:56>(v7152)
  t713 = extract<55:48>(v7152)
  t714 = extract<47:40>(v7152)
  t715 = extract<39:32>(v7152)
  t716 = extract<31:24>(v7152)
  t717 = extract<23:16>(v7152)
  t718 = extract<15:8>(v7152)
  t719 = extract<31:0>(v7165)
  t720 = (v7253 & 0x1ffffff)
  t721 = (v7270 & 0x1ffffff)
  t722 = extract<63:56>(v7165)
  t723 = extract<55:48>(v7165)
  t724 = extract<47:40>(v7165)
  t725 = extract<39:32>(v7165)
  t726 = extract<31:24>(v7165)
  t727 = extract<23:16>(v7165)
  t728 = extract<15:8>(v7165)
  t729 = extract<31:0>(v7294)
  t730 = (v7301 & 0x1ffffff)
  t731 = (v7362 & 0x1ffffff)
  t732 = extract<31:0>(v7397)
  t733 = extract<31:0>(v8163)
  t734 = (v8171 & 0x1ffffff)
  t735 = (v8186 & 0x1ffffff)
  t736 = extract<31:0>(v8199)
  t737 = (v8206 & 0x1ffffff)
  t738 = (0x1ffffff & v8246)
  t739 = extract<31:0>(v8279)
  t740 = extract<31:0>(v8384)
  t741 = extract<63:56>(v8384)
  t742 = extract<55:48>(v8384)
  t743 = extract<47:40>(v8384)
  t744 = extract<39:32>(v8384)
  t745 = extract<31:24>(v8384)
  t746 = extract<23:16>(v8384)
  t747 = extract<15:8>(v8384)
  t748 = (v8397 & 0x3ffff)
  t749 = (extract<31:0>(v8400) >> 0x12)
  t750 = extract<31:0>(v8538)
  t751 = (v8546 << 0x12)
  t752 = (v8461 - 0x164fe992)
  t753 = (v8555 + v8563)
  t754 = (v8572 + 0x164fe991)
  t755 = extract<31:0>(v9630)
  t756 = extract<31:0>(v9728)
  t757 = extract<31:0>(v9784)
  t758 = extract<31:0>(v9856)
  t759 = extract<63:56>(v9917)
  t760 = extract<55:48>(v9917)
  t761 = extract<47:40>(v9917)
  t762 = extract<39:32>(v9917)
  t763 = extract<31:24>(v9917)
  t764 = extract<23:16>(v9917)
  t765 = extract<15:8>(v9917)
  t766 = extract<31:0>(v9984)
  t767 = (v10034 - v10041)
  t768 = (extract<31:0>(v10053) & extract<31:0>(v9965))
  t769 = extract<63:56>(v10056)
  t770 = extract<55:48>(v10056)
  t771 = extract<47:40>(v10056)
  t772 = extract<39:32>(v10056)
  t773 = extract<31:24>(v10055)
  t774 = extract<23:16>(v10055)
  t775 = extract<15:8>(v10055)
  t776 = extract<63:56>(v10686)
  t777 = extract<55:48>(v10686)
  t778 = extract<47:40>(v10686)
  t779 = extract<39:32>(v10686)
  t780 = extract<31:24>(v10686)
  t781 = extract<23:16>(v10686)
  t782 = extract<15:8>(v10686)
  t783 = extract<63:56>(v10817)
  t784 = extract<55:48>(v10817)
  t785 = extract<47:40>(v10817)
  t786 = extract<39:32>(v10817)
  t787 = extract<31:24>(v10817)
  t788 = extract<23:16>(v10817)
  t789 = extract<15:8>(v10817)
  t790 = extract<31:0>(v10900)
  t791 = extract<31:0>(v10968)
  t792 = (v11033 - v11040)
  t793 = extract<31:0>(v11087)
  t794 = (v11126 - v11133)
  t795 = extract<31:0>(v11186)
  t796 = (v11240 - v11247)
  t797 = (extract<31:0>(v11264) & extract<31:0>(v11167))
  t798 = extract<31:0>(v11289)
  t799 = (0xe80ce4d8 * extract<31:0>(v11471))
  t800 = extract<63:56>(v11474)
  t801 = extract<55:48>(v11474)
  t802 = extract<47:40>(v11474)
  t803 = extract<39:32>(v11474)
  t804 = extract<31:24>(v11473)
  t805 = extract<23:16>(v11473)
  t806 = extract<15:8>(v11473)
  t807 = (extract<31:0>(v11471) << 0x12)
  t808 = extract<63:56>(v11497)
  t809 = extract<55:48>(v11497)
  t810 = extract<47:40>(v11497)
  t811 = extract<39:32>(v11497)
  t812 = extract<31:24>(v11497)
  t813 = extract<23:16>(v11497)
  t814 = extract<15:8>(v11497)
  t815 = (0x4206eafb * extract<31:0>(v11666))
  t816 = (v11668 + 0x8bdee071)
  t817 = (v11673 + 0xcae5ac08)
  t818 = (v11682 << 0x1e)
  t819 = (v11682 >> 0xe)
  t820 = (v11718 | v11693)
  t821 = extract<63:56>(v12034)
  t822 = extract<55:48>(v12034)
  t823 = extract<47:40>(v12034)
  t824 = extract<39:32>(v12034)
  t825 = extract<31:24>(v12034)
  t826 = extract<23:16>(v12034)
  t827 = extract<15:8>(v12034)
  t828 = extract<63:56>(v12024)
  t829 = extract<55:48>(v12024)
  t830 = extract<47:40>(v12024)
  t831 = extract<39:32>(v12024)
  t832 = extract<31:24>(v12024)
  t833 = extract<23:16>(v12024)
  t834 = extract<15:8>(v12024)
  t835 = extract<63:56>(v12209)
  t836 = extract<55:48>(v12209)
  t837 = extract<47:40>(v12209)
  t838 = extract<39:32>(v12209)
  t839 = extract<31:24>(v12209)
  t840 = extract<23:16>(v12209)
  t841 = extract<15:8>(v12209)
  t842 = extract<63:56>(v12305)
  t843 = extract<55:48>(v12305)
  t844 = extract<47:40>(v12305)
  t845 = extract<39:32>(v12305)
  t846 = extract<31:24>(v12305)
  t847 = extract<23:16>(v12305)
  t848 = extract<15:8>(v12305)
  t849 = extract<63:56>(v12442)
  t850 = extract<55:48>(v12442)
  t851 = extract<47:40>(v12442)
  t852 = extract<39:32>(v12442)
  t853 = extract<31:24>(v12442)
  t854 = extract<23:16>(v12442)
  t855 = extract<15:8>(v12442)
  t856 = extract<63:56>(v12727)
  t857 = extract<55:48>(v12727)
  t858 = extract<47:40>(v12727)
  t859 = extract<39:32>(v12727)
  t860 = extract<31:24>(v12727)
  t861 = extract<23:16>(v12727)
  t862 = extract<15:8>(v12727)
  t863 = extract<63:56>(v13045)
  t864 = extract<55:48>(v13045)
  t865 = extract<47:40>(v13045)
  t866 = extract<39:32>(v13045)
  t867 = extract<31:24>(v13045)
  t868 = extract<23:16>(v13045)
  t869 = extract<15:8>(v13045)
  t870 = extract<63:56>(v13176)
  t871 = extract<55:48>(v13176)
  t872 = extract<47:40>(v13176)
  t873 = extract<39:32>(v13176)
  t874 = extract<31:24>(v13176)
  t875 = extract<23:16>(v13176)
  t876 = extract<15:8>(v13176)
  t877 = extract<63:56>(v13463)
  t878 = extract<55:48>(v13463)
  t879 = extract<47:40>(v13463)
  t880 = extract<39:32>(v13463)
  t881 = extract<31:24>(v13463)
  t882 = extract<23:16>(v13463)
  t883 = extract<15:8>(v13463)
  t884 = extract<63:56>(v13439)
  t885 = extract<55:48>(v13439)
  t886 = extract<47:40>(v13439)
  t887 = extract<39:32>(v13439)
  t888 = extract<31:24>(v13439)
  t889 = extract<23:16>(v13439)
  t890 = extract<15:8>(v13439)
  t891 = extract<63:56>(v13461)
  t892 = extract<55:48>(v13461)
  t893 = extract<47:40>(v13461)
  t894 = extract<39:32>(v13461)
  t895 = extract<31:24>(v13461)
  t896 = extract<23:16>(v13461)
  t897 = extract<15:8>(v13461)
  t898 = extract<63:56>(v13447)
  t899 = extract<55:48>(v13447)
  t900 = extract<47:40>(v13447)
  t901 = extract<39:32>(v13447)
  t902 = extract<31:24>(v13447)
  t903 = extract<23:16>(v13447)
  t904 = extract<15:8>(v13447)
  t905 = extract<63:56>(v13479)
  t906 = extract<55:48>(v13479)
  t907 = extract<47:40>(v13479)
  t908 = extract<39:32>(v13479)
  t909 = extract<31:24>(v13479)
  t910 = extract<23:16>(v13479)
  t911 = extract<15:8>(v13479)
  t912 = extract<63:56>(v13469)
  t913 = extract<55:48>(v13469)
  t914 = extract<47:40>(v13469)
  t915 = extract<39:32>(v13469)
  t916 = extract<31:24>(v13469)
  t917 = extract<23:16>(v13469)
  t918 = extract<15:8>(v13469)
  t919 = extract<63:56>(v13477)
  t920 = extract<55:48>(v13477)
  t921 = extract<47:40>(v13477)
  t922 = extract<39:32>(v13477)
  t923 = extract<31:24>(v13477)
  t924 = extract<23:16>(v13477)
  t925 = extract<15:8>(v13477)
  t926 = extract<63:56>(v13630)
  t927 = extract<55:48>(v13630)
  t928 = extract<47:40>(v13630)
  t929 = extract<39:32>(v13630)
  t930 = extract<31:24>(v13630)
  t931 = extract<23:16>(v13630)
  t932 = extract<15:8>(v13630)
  t933 = extract<63:56>(v13433)
  t934 = extract<55:48>(v13433)
  t935 = extract<47:40>(v13433)
  t936 = extract<39:32>(v13433)
  t937 = extract<31:24>(v13433)
  t938 = extract<23:16>(v13433)
  t939 = extract<15:8>(v13433)
  t940 = extract<63:56>(v13688)
  t941 = extract<55:48>(v13688)
  t942 = extract<47:40>(v13688)
  t943 = extract<39:32>(v13688)
  t944 = extract<31:24>(v13688)
  t945 = extract<23:16>(v13688)
  t946 = extract<15:8>(v13688)
  t947 = extract<63:56>(v13679)
  t948 = extract<55:48>(v13679)
  t949 = extract<47:40>(v13679)
  t950 = extract<39:32>(v13679)
  t951 = extract<31:24>(v13679)
  t952 = extract<23:16>(v13679)
  t953 = extract<15:8>(v13679)
  t954 = extract<63:56>(v13670)
  t955 = extract<55:48>(v13670)
  t956 = extract<47:40>(v13670)
  t957 = extract<39:32>(v13670)
  t958 = extract<31:24>(v13670)
  t959 = extract<23:16>(v13670)
  t960 = extract<15:8>(v13670)
  t961 = extract<63:56>(v13457)
  t962 = extract<55:48>(v13457)
  t963 = extract<47:40>(v13457)
  t964 = extract<39:32>(v13457)
  t965 = extract<31:24>(v13457)
  t966 = extract<23:16>(v13457)
  t967 = extract<15:8>(v13457)
  t968 = extract<63:56>(v13685)
  t969 = extract<55:48>(v13685)
  t970 = extract<47:40>(v13685)
  t971 = extract<39:32>(v13685)
  t972 = extract<31:24>(v13685)
  t973 = extract<23:16>(v13685)
  t974 = extract<15:8>(v13685)
  t975 = extract<63:56>(v13691)
  t976 = extract<55:48>(v13691)
  t977 = extract<47:40>(v13691)
  t978 = extract<39:32>(v13691)
  t979 = extract<31:24>(v13691)
  t980 = extract<23:16>(v13691)
  t981 = extract<15:8>(v13691)
  t982 = extract<63:56>(v13673)
  t983 = extract<55:48>(v13673)
  t984 = extract<47:40>(v13673)
  t985 = extract<39:32>(v13673)
  t986 = extract<31:24>(v13673)
  t987 = extract<23:16>(v13673)
  t988 = extract<15:8>(v13673)
  t989 = extract<63:56>(v13637)
  t990 = extract<55:48>(v13637)
  t991 = extract<47:40>(v13637)
  t992 = extract<39:32>(v13637)
  t993 = extract<31:24>(v13637)
  t994 = extract<23:16>(v13637)
  t995 = extract<15:8>(v13637)
  t996 = extract<63:56>(v14039)
  t997 = extract<55:48>(v14039)
  t998 = extract<47:40>(v14039)
  t999 = extract<39:32>(v14039)
  t1000 = extract<31:24>(v14039)
  t1001 = extract<23:16>(v14039)
  t1002 = extract<15:8>(v14039)
  t1003 = extract<63:56>(v13676)
  t1004 = extract<55:48>(v13676)
  t1005 = extract<47:40>(v13676)
  t1006 = extract<39:32>(v13676)
  t1007 = extract<31:24>(v13676)
  t1008 = extract<23:16>(v13676)
  t1009 = extract<15:8>(v13676)
  t1010 = extract<63:56>(v13483)
  t1011 = extract<55:48>(v13483)
  t1012 = extract<47:40>(v13483)
  t1013 = extract<39:32>(v13483)
  t1014 = extract<31:24>(v13483)
  t1015 = extract<23:16>(v13483)
  t1016 = extract<15:8>(v13483)
  t1017 = extract<31:0>(v15188)
  t1018 = extract<31:0>(v15260)
  t1019 = (v15310 - v15317)
  t1020 = extract<63:56>(v15173)
  t1021 = extract<55:48>(v15173)
  t1022 = extract<47:40>(v15173)
  t1023 = extract<39:32>(v15173)
  t1024 = extract<31:24>(v15173)
  t1025 = extract<23:16>(v15173)
  t1026 = extract<15:8>(v15173)
  t1027 = extract<31:0>(v15366)
  t1028 = extract<63:56>(v15306)
  t1029 = extract<55:48>(v15306)
  t1030 = extract<47:40>(v15306)
  t1031 = extract<39:32>(v15306)
  t1032 = extract<31:24>(v15306)
  t1033 = extract<23:16>(v15306)
  t1034 = extract<15:8>(v15306)
  t1035 = (v15409 - v15427)
  t1036 = extract<31:0>(v15456)
  t1037 = extract<31:0>(v15336)
  t1038 = (v15512 - v15519)
  t1039 = extract<63:56>(v15744)
  t1040 = extract<55:48>(v15744)
  t1041 = extract<47:40>(v15744)
  t1042 = extract<39:32>(v15744)
  t1043 = extract<31:24>(v15744)
  t1044 = extract<23:16>(v15744)
  t1045 = extract<15:8>(v15744)
  t1046 = extract<63:56>(v15772)
  t1047 = extract<55:48>(v15772)
  t1048 = extract<47:40>(v15772)
  t1049 = extract<39:32>(v15772)
  t1050 = extract<31:24>(v15772)
  t1051 = extract<23:16>(v15772)
  t1052 = extract<15:8>(v15772)
  t1053 = extract<63:56>(v15798)
  t1054 = extract<55:48>(v15798)
  t1055 = extract<47:40>(v15798)
  t1056 = extract<39:32>(v15798)
  t1057 = extract<31:24>(v15798)
  t1058 = extract<23:16>(v15798)
  t1059 = extract<15:8>(v15798)
  t1060 = extract<63:56>(v15811)
  t1061 = extract<55:48>(v15811)
  t1062 = extract<47:40>(v15811)
  t1063 = extract<39:32>(v15811)
  t1064 = extract<31:24>(v15811)
  t1065 = extract<23:16>(v15811)
  t1066 = extract<15:8>(v15811)
  t1067 = extract<63:56>(v15826)
  t1068 = extract<55:48>(v15826)
  t1069 = extract<47:40>(v15826)
  t1070 = extract<39:32>(v15826)
  t1071 = extract<31:24>(v15826)
  t1072 = extract<23:16>(v15826)
  t1073 = extract<15:8>(v15826)
  t1074 = extract<63:56>(v15839)
  t1075 = extract<55:48>(v15839)
  t1076 = extract<47:40>(v15839)
  t1077 = extract<39:32>(v15839)
  t1078 = extract<31:24>(v15839)
  t1079 = extract<23:16>(v15839)
  t1080 = extract<15:8>(v15839)
  t1081 = extract<63:56>(v15852)
  t1082 = extract<55:48>(v15852)
  t1083 = extract<47:40>(v15852)
  t1084 = extract<39:32>(v15852)
  t1085 = extract<31:24>(v15852)
  t1086 = extract<23:16>(v15852)
  t1087 = extract<15:8>(v15852)
  t1088 = extract<63:56>(v15891)
  t1089 = extract<55:48>(v15891)
  t1090 = extract<47:40>(v15891)
  t1091 = extract<39:32>(v15891)
  t1092 = extract<31:24>(v15891)
  t1093 = extract<23:16>(v15891)
  t1094 = extract<15:8>(v15891)
  t1095 = extract<31:0>(v18987)
  t1096 = extract<63:56>(v19028)
  t1097 = extract<55:48>(v19028)
  t1098 = extract<47:40>(v19028)
  t1099 = extract<39:32>(v19028)
  t1100 = extract<31:24>(v19028)
  t1101 = extract<23:16>(v19028)
  t1102 = extract<15:8>(v19028)
  t1103 = extract<63:56>(v19441)
  t1104 = extract<55:48>(v19441)
  t1105 = extract<47:40>(v19441)
  t1106 = extract<39:32>(v19441)
  t1107 = extract<31:24>(v19441)
  t1108 = extract<23:16>(v19441)
  t1109 = extract<15:8>(v19441)
  t1110 = extract<63:56>(v19632)
  t1111 = extract<55:48>(v19632)
  t1112 = extract<47:40>(v19632)
  t1113 = extract<39:32>(v19632)
  t1114 = extract<31:24>(v19632)
  t1115 = extract<23:16>(v19632)
  t1116 = extract<15:8>(v19632)
  t1117 = extract<63:56>(v20167)
  t1118 = extract<55:48>(v20167)
  t1119 = extract<47:40>(v20167)
  t1120 = extract<39:32>(v20167)
  t1121 = extract<31:24>(v20167)
  t1122 = extract<23:16>(v20167)
  t1123 = extract<15:8>(v20167)
  t1124 = extract<63:56>(v20596)
  t1125 = extract<55:48>(v20596)
  t1126 = extract<47:40>(v20596)
  t1127 = extract<39:32>(v20596)
  t1128 = extract<31:24>(v20596)
  t1129 = extract<23:16>(v20596)
  t1130 = extract<15:8>(v20596)
  t1131 = extract<63:56>(v21355)
  t1132 = extract<55:48>(v21355)
  t1133 = extract<47:40>(v21355)
  t1134 = extract<39:32>(v21355)
  t1135 = extract<31:24>(v21355)
  t1136 = extract<23:16>(v21355)
  t1137 = extract<15:8>(v21355)
  t1138 = extract<63:56>(v21394)
  t1139 = extract<55:48>(v21394)
  t1140 = extract<47:40>(v21394)
  t1141 = extract<39:32>(v21394)
  t1142 = extract<31:24>(v21394)
  t1143 = extract<23:16>(v21394)
  t1144 = extract<15:8>(v21394)
  t1145 = extract<63:56>(v21420)
  t1146 = extract<55:48>(v21420)
  t1147 = extract<47:40>(v21420)
  t1148 = extract<39:32>(v21420)
  t1149 = extract<31:24>(v21420)
  t1150 = extract<23:16>(v21420)
  t1151 = extract<15:8>(v21420)
  t1152 = extract<63:56>(v20413)
  t1153 = extract<55:48>(v20413)
  t1154 = extract<47:40>(v20413)
  t1155 = extract<39:32>(v20413)
  t1156 = extract<31:24>(v20413)
  t1157 = extract<23:16>(v20413)
  t1158 = extract<15:8>(v20413)
  t1159 = extract<63:56>(v21457)
  t1160 = extract<55:48>(v21457)
  t1161 = extract<47:40>(v21457)
  t1162 = extract<39:32>(v21457)
  t1163 = extract<31:24>(v21457)
  t1164 = extract<23:16>(v21457)
  t1165 = extract<15:8>(v21457)
  t1166 = extract<63:56>(v21571)
  t1167 = extract<55:48>(v21571)
  t1168 = extract<47:40>(v21571)
  t1169 = extract<39:32>(v21571)
  t1170 = extract<31:24>(v21571)
  t1171 = extract<23:16>(v21571)
  t1172 = extract<15:8>(v21571)
  t1173 = extract<63:56>(v21620)
  t1174 = extract<55:48>(v21620)
  t1175 = extract<47:40>(v21620)
  t1176 = extract<39:32>(v21620)
  t1177 = extract<31:24>(v21620)
  t1178 = extract<23:16>(v21620)
  t1179 = extract<15:8>(v21620)
  t1180 = extract<63:56>(v21828)
  t1181 = extract<55:48>(v21828)
  t1182 = extract<47:40>(v21828)
  t1183 = extract<39:32>(v21828)
  t1184 = extract<31:24>(v21828)
  t1185 = extract<23:16>(v21828)
  t1186 = extract<15:8>(v21828)
  t1187 = extract<63:56>(v22262)
  t1188 = extract<55:48>(v22262)
  t1189 = extract<47:40>(v22262)
  t1190 = extract<39:32>(v22262)
  t1191 = extract<31:24>(v22262)
  t1192 = extract<23:16>(v22262)
  t1193 = extract<15:8>(v22262)
  t1194 = extract<63:56>(v22500)
  t1195 = extract<55:48>(v22500)
  t1196 = extract<47:40>(v22500)
  t1197 = extract<39:32>(v22500)
  t1198 = extract<31:24>(v22500)
  t1199 = extract<23:16>(v22500)
  t1200 = extract<15:8>(v22500)
  t1201 = extract<63:56>(v22513)
  t1202 = extract<55:48>(v22513)
  t1203 = extract<47:40>(v22513)
  t1204 = extract<39:32>(v22513)
  t1205 = extract<31:24>(v22513)
  t1206 = extract<23:16>(v22513)
  t1207 = extract<15:8>(v22513)
  t1208 = extract<63:56>(v22539)
  t1209 = extract<55:48>(v22539)
  t1210 = extract<47:40>(v22539)
  t1211 = extract<39:32>(v22539)
  t1212 = extract<31:24>(v22539)
  t1213 = extract<23:16>(v22539)
  t1214 = extract<15:8>(v22539)
  t1215 = extract<63:56>(v22565)
  t1216 = extract<55:48>(v22565)
  t1217 = extract<47:40>(v22565)
  t1218 = extract<39:32>(v22565)
  t1219 = extract<31:24>(v22565)
  t1220 = extract<23:16>(v22565)
  t1221 = extract<15:8>(v22565)
  t1222 = extract<31:0>(v13691)
  t1223 = extract<63:56>(v22607)
  t1224 = extract<55:48>(v22607)
  t1225 = extract<47:40>(v22607)
  t1226 = extract<39:32>(v22607)
  t1227 = extract<31:24>(v22607)
  t1228 = extract<23:16>(v22607)
  t1229 = extract<15:8>(v22607)
  t1230 = extract<63:56>(v22620)
  t1231 = extract<55:48>(v22620)
  t1232 = extract<47:40>(v22620)
  t1233 = extract<39:32>(v22620)
  t1234 = extract<31:24>(v22620)
  t1235 = extract<23:16>(v22620)
  t1236 = extract<15:8>(v22620)
  t1237 = extract<63:56>(v22633)
  t1238 = extract<55:48>(v22633)
  t1239 = extract<47:40>(v22633)
  t1240 = extract<39:32>(v22633)
  t1241 = extract<31:24>(v22633)
  t1242 = extract<23:16>(v22633)
  t1243 = extract<15:8>(v22633)
  t1244 = extract<63:56>(v22646)
  t1245 = extract<55:48>(v22646)
  t1246 = extract<47:40>(v22646)
  t1247 = extract<39:32>(v22646)
  t1248 = extract<31:24>(v22646)
  t1249 = extract<23:16>(v22646)
  t1250 = extract<15:8>(v22646)
  t1251 = (0x288e2793 * v22591)
  t1252 = (v23029 >> 0x18)
  t1253 = (v23029 >> 0xc)
  t1254 = (v23065 & 0xfff)
  t1255 = (v23029 & 0xfff)
  t1256 = (v23029 + 0x479c)
  t1257 = (v23106 & 0xfff)
  t1258 = (extract<15:0>(v23098) - extract<15:0>(v23126))
  t1259 = (0x4 + extract<31:0>(v23149))
  t1260 = (v23065 + v23151)
  t1261 = (v23160 & 0xfff)
  t1262 = (extract<15:0>(v23077) - extract<15:0>(v23171))
  t1263 = (v23151 & 0xfff)
  t1264 = (v23160 << 0xc)
  t1265 = (v23220 | v23126)
  t1266 = ((((((~(v23143) & ~(v23147)) == 1) ? 0x1 : 0x0) & ((v23194 == 1) ? 0x1 : 0x0)) | (((~(v23181) & ~(v23185)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v23036))
  t1267 = zext<?>(v23236)
  t1268 = (v23237 << 0x18)
  t1269 = (v23228 & 0xffffff)
  t1270 = (v23248 | v23240)
  t1271 = (v22591 >> 0x1f)
  t1272 = extract<31:0>(v23298)
  t1273 = extract<31:0>(v23380)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010aed6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14109d64d: mov rbp, rsp
    rbp = v2770;

    // 0x14109d657: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14109d65f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14109d668: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14109d67d: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14109d685: mov rdi, r12
    rdi = v2673;

    // 0x14109d688: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14109d6ca: mov r9, rcx
    r9 = v2906;

    // 0x14109d6d1: add rdx, qword ptr [rdi + 0xf8]
    rdx = t1;

    // 0x14109d6df: mov rsi, rcx
    rsi = v2929;

    // 0x14109d6e2: sub rsi, rdx
    rsi = t2;

    // 0x14109d6ef: add rax, rsi
    rax = t3;

    // 0x14109d6f2: imul rax, r9
    rax = v2943;

    // 0x14109d6f6: add rax, rdx
    rax = t4;

    // 0x14109d706: imul rdx, r8
    rdx = t5;

    // 0x14109d711: add rdx, qword ptr [rdi + 0x120]
    rdx = t6;

    // 0x14109d71f: mov rdx, qword ptr [rdi + 0xa8]
    rdx = v2315;

    // 0x14109d726: mov rsi, qword ptr [rdi + 0xc0]
    rsi = v2390;

    // 0x14109d731: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v2051;

    // 0x14109d73f: mov rsi, qword ptr [rdi + 0xf0]
    rsi = v2406;

    // 0x14109d766: mov rsi, qword ptr [rdi + 0x150]
    rsi = v2403;

    // 0x14109d771: mov r13, qword ptr [rdi + 0x170]
    r13 = v2049;

    // 0x14109d7b5: mov rax, rdx
    rax = v3006;

    // 0x14109d7c3: mov rsi, r11
    rsi = v2844;

    // 0x14109d7c6: shr rsi, 0x26
    rsi = t7;

    // 0x14109d7ca: add esi, eax
    rsi = t8;

    // 0x14109d7d6: mov r10, r11
    r10 = v2844;

    // 0x14109d7d9: and r10, r8
    r10 = t9;

    // 0x14109d7dc: add r11, rdx
    r11 = t10;

    // 0x14109d7df: mov rbx, r11
    rbx = v3218;

    // 0x14109d7e2: and rbx, r8
    rbx = t11;

    // 0x14109d7eb: add r11, r14
    r11 = t12;

    // 0x14109d7f3: seta al
    rax = t13;

    // 0x14109d7f6: and r11, r8
    r11 = t14;

    // 0x14109d7fc: adc eax, esi
    rax = t15;

    // 0x14109d7fe: shl rax, 0x26
    rax = t16;

    // 0x14109d802: or rax, r11
    rax = t17;

    // 0x14109d83a: mov rsi, rcx
    rsi = v2929;

    // 0x14109d83d: sub rsi, rax
    rsi = t18;

    // 0x14109d844: imul rsi, r8
    rsi = v3357;

    // 0x14109d874: mov r8, rcx
    r8 = v2929;

    // 0x14109d877: mov r15, qword ptr [rbp - 0x60]
    r15 = v3008;

    // 0x14109d87e: mov rax, r8
    rax = v3421;

    // 0x14109d898: imul r10, rax
    r10 = v3441;

    // 0x14109d8d4: imul r10, rax
    r10 = v3514;

    // 0x14109d8eb: imul rdi, r13
    rdi = t19;

    // 0x14109d8f9: add rdi, qword ptr [r8 + rsi]
    rdi = t20;

    // 0x14109d924: imul r14, rax
    r14 = v3603;

    // 0x14109d945: mov rdi, rcx
    rdi = v3634;

    // 0x14109d952: mov rbx, r9
    rbx = v3101;

    // 0x14109d955: xor rbx, r13
    rbx = v3644;

    // 0x14109d95c: mov rsi, rbx
    rsi = v3655;

    // 0x14109d96c: mov r15, rbx
    r15 = v3655;

    // 0x14109d98a: mov r11, r9
    r11 = v3101;

    // 0x14109d98d: xor r11, rdi
    r11 = v3724;

    // 0x14109d994: mov rsi, r11
    rsi = v3735;

    // 0x14109d99b: mov r10, r11
    r10 = v3735;

    // 0x14109d9b5: mov rsi, r9
    rsi = v3101;

    // 0x14109d9b8: xor rsi, r8
    rsi = v3775;

    // 0x14109d9bf: mov rax, rsi
    rax = v3786;

    // 0x14109d9c6: mov rbx, rsi
    rbx = v3786;

    // 0x14109d9ee: mov rdi, r9
    rdi = v3101;

    // 0x14109d9f1: xor rdi, rax
    rdi = v3848;

    // 0x14109d9f8: mov rsi, rdi
    rsi = v3859;

    // 0x14109d9ff: mov r8, rdi
    r8 = v3859;

    // 0x14109da5d: xor r9, rdi
    r9 = v3976;

    // 0x14109da64: mov rsi, r9
    rsi = v3985;

    // 0x14109da6b: mov r8, r9
    r8 = v3985;

    // 0x14109da94: mov rdi, rdx
    rdi = v4053;

    // 0x14109daa1: mov r15, qword ptr [rbp - 0x50]
    r15 = v3034;

    // 0x14109daa5: mov r11, r15
    r11 = v4059;

    // 0x14109daa8: xor r11, r10
    r11 = v4057;

    // 0x14109daaf: mov rsi, r11
    rsi = v4070;

    // 0x14109dab6: mov r13, r12
    r13 = v2848;

    // 0x14109dabf: mov r9, r11
    r9 = v4070;

    // 0x14109dace: mov r12, rdi
    r12 = v4114;

    // 0x14109dadf: mov r8, r15
    r8 = v4059;

    // 0x14109dae2: xor r8, rdi
    r8 = v4134;

    // 0x14109dae9: mov rsi, r8
    rsi = v4145;

    // 0x14109daf0: mov rax, r8
    rax = v4145;

    // 0x14109db04: xor rax, r8
    rax = v4145;

    // 0x14109db18: mov r8, r15
    r8 = v4059;

    // 0x14109db1b: xor r8, rdi
    r8 = v4207;

    // 0x14109db22: mov rsi, r8
    rsi = v4218;

    // 0x14109db29: mov r10, r8
    r10 = v4218;

    // 0x14109db5e: mov r8, qword ptr [rbp - 8]
    r8 = v2906;

    // 0x14109db72: sub rax, rbx
    rax = v4302;

    // 0x14109db7d: imul rax, rdi
    rax = v4304;

    // 0x14109db95: mov r10, r15
    r10 = v4059;

    // 0x14109db98: xor r10, r8
    r10 = v4345;

    // 0x14109db9f: mov rsi, r10
    rsi = v4356;

    // 0x14109dba6: mov r11, r10
    r11 = v4356;

    // 0x14109dbd9: mov r11, rsi
    r11 = v4423;

    // 0x14109dbea: mov r8, r15
    r8 = v4059;

    // 0x14109dbed: xor r8, rdi
    r8 = v4443;

    // 0x14109dbf4: mov rsi, r8
    rsi = v4454;

    // 0x14109dbfb: mov r10, r8
    r10 = v4454;

    // 0x14109dc19: add rax, rbx
    rax = v4325;

    // 0x14109dc1c: mov rcx, r10
    rcx = v4498;

    // 0x14109dc33: add r12, rax
    r12 = v4516;

    // 0x14109dc40: mov r15, qword ptr [rbp - 0x20]
    r15 = v2831;

    // 0x14109dc44: mov rdi, r15
    rdi = v4558;

    // 0x14109dc4e: mov rsi, rdi
    rsi = v4569;

    // 0x14109dc5e: mov r10, rdi
    r10 = v4569;

    // 0x14109dc78: mov r11, r15
    r11 = v4558;

    // 0x14109dc82: mov rsi, r11
    rsi = v4637;

    // 0x14109dc89: mov rdi, r11
    rdi = v4637;

    // 0x14109dcb1: mov r8, r15
    r8 = v4558;

    // 0x14109dcc5: mov rsi, r8
    rsi = v4712;

    // 0x14109dccc: mov r10, r8
    r10 = v4712;

    // 0x14109dd0e: imul r8, rsi
    r8 = v4785;

    // 0x14109dd12: mov r11, r8
    r11 = v4806;

    // 0x14109dd25: mov r10, r15
    r10 = v4558;

    // 0x14109dd2f: mov rsi, r10
    rsi = v4832;

    // 0x14109dd36: mov rbx, r10
    rbx = v4832;

    // 0x14109dd4d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3705;

    // 0x14109dd8a: mov r8, r15
    r8 = v4558;

    // 0x14109dd94: mov rsi, r8
    rsi = v4950;

    // 0x14109dd9b: mov r10, r8
    r10 = v4950;

    // 0x14109ddb8: mov r9, r11
    r9 = v4810;

    // 0x14109ddd6: mov r10, r15
    r10 = v4558;

    // 0x14109dde0: mov rsi, r10
    rsi = v5051;

    // 0x14109ddf4: mov rax, r10
    rax = v5051;

    // 0x14109de0e: mov r14, r15
    r14 = v4558;

    // 0x14109de18: mov rsi, r14
    rsi = v5130;

    // 0x14109de1f: mov r10, r14
    r10 = v5130;

    // 0x14109de44: mov rbx, r15
    rbx = v4558;

    // 0x14109de4e: mov rsi, rbx
    rsi = v5196;

    // 0x14109de55: mov r14, rbx
    r14 = v5196;

    // 0x14109de95: lea rax, [r9 + r11]
    rax = v5017;

    // 0x14109deb1: imul rbx, r8
    rbx = v5292;

    // 0x14109dec6: mov r8, r15
    r8 = v4558;

    // 0x14109ded0: mov r13, r8
    r13 = v5337;

    // 0x14109ded7: mov rsi, r8
    rsi = v5337;

    // 0x14109df0e: mov r8, rsi
    r8 = v5411;

    // 0x14109df22: mov rsi, r15
    rsi = v5429;

    // 0x14109df29: mov r9, r15
    r9 = v5429;

    // 0x14109df44: mov rcx, r9
    rcx = v5473;

    // 0x14109df4e: sub rcx, r11
    rcx = v5501;

    // 0x14109df79: add rcx, rsi
    rcx = v5553;

    // 0x14109df7c: mov r11, rcx
    r11 = v5565;

    // 0x14109df83: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4083;

    // 0x14109df91: mov rax, qword ptr [rbp - 0x10]
    rax = v4921;

    // 0x14109df95: or rax, qword ptr [rbp - 0x18]
    rax = v5300;

    // 0x14109df9d: or rdi, rax
    rdi = v5603;

    // 0x14109dfa0: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2876;

    // 0x14109dfa7: mov rsi, qword ptr [rbp - 8]
    rsi = v4793;

    // 0x14109dfab: or rbx, rsi
    rbx = v5630;

    // 0x14109dfae: mov rdx, r8
    rdx = v5418;

    // 0x14109dfb1: or rbx, r8
    rbx = v5632;

    // 0x14109dfb4: mov r10, qword ptr [rbp - 0x38]
    r10 = v4423;

    // 0x14109dfb8: or rbx, r10
    rbx = v5641;

    // 0x14109dfbe: or rdi, qword ptr [rbp - 0x98]
    rdi = v5621;

    // 0x14109dfcb: mov r13, qword ptr [rbp - 0x90]
    r13 = v3482;

    // 0x14109dfd2: mov rax, r13
    rax = v5686;

    // 0x14109dfe2: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x14109dfe6: imul rcx, r9
    rcx = t21;

    // 0x14109dfea: sub r9, rax
    r9 = v5699;

    // 0x14109dfed: imul r9, rdi
    r9 = v5705;

    // 0x14109dff1: sub rcx, rax
    rcx = v5701;

    // 0x14109dff4: add rax, r9
    rax = v5713;

    // 0x14109dff7: sub rcx, r9
    rcx = t22;

    // 0x14109dffe: add rcx, rax
    rcx = v5725;

    // 0x14109e001: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2846;

    // 0x14109e01f: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x14109e026: imul r9, rax
    r9 = t23;

    // 0x14109e02a: or r10, qword ptr [rbp - 0x40]
    r10 = v4312;

    // 0x14109e032: imul r10, rax
    r10 = v5781;

    // 0x14109e036: mov r11, r10
    r11 = v5805;

    // 0x14109e043: imul r11, r15
    r11 = t24;

    // 0x14109e047: add r11, r9
    r11 = t25;

    // 0x14109e04a: imul r10, rcx
    r10 = t26;

    // 0x14109e04e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2987;

    // 0x14109e055: add rcx, r10
    rcx = t27;

    // 0x14109e058: imul rcx, rsi
    rcx = v5831;

    // 0x14109e05c: add r11, rcx
    r11 = t28;

    // 0x14109e05f: sub r10, rcx
    r10 = t29;

    // 0x14109e062: mov r9, r15
    r9 = v5811;

    // 0x14109e065: imul r9, rax
    r9 = t30;

    // 0x14109e073: imul rcx, rax
    rcx = t31;

    // 0x14109e077: add r9, r10
    r9 = t32;

    // 0x14109e07a: add rcx, r10
    rcx = t33;

    // 0x14109e07d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5603;

    // 0x14109e081: imul r9, rsi
    r9 = v5871;

    // 0x14109e085: add r11, r9
    r11 = t34;

    // 0x14109e088: sub rcx, r9
    rcx = t35;

    // 0x14109e08f: add rcx, r11
    rcx = v5893;

    // 0x14109e0a1: imul r9, rbx
    r9 = v5932;

    // 0x14109e0b2: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x14109e0ba: mov rax, r13
    rax = v5686;

    // 0x14109e0bd: mov r10, r13
    r10 = v5686;

    // 0x14109e0c0: mov r15, qword ptr [rbp - 0x58]
    r15 = v3073;

    // 0x14109e0c4: or r10, r15
    r10 = t36;

    // 0x14109e0c7: lea r9, [r15 + r13]
    r9 = t37;

    // 0x14109e0cb: mov r11, r9
    r11 = v5965;

    // 0x14109e0ce: sub r9, r10
    r9 = t38;

    // 0x14109e0db: mov rbx, r15
    rbx = v5956;

    // 0x14109e0de: and rbx, r10
    rbx = t39;

    // 0x14109e0e1: and r11, r10
    r11 = t40;

    // 0x14109e0e8: shr r15, 0x21
    r15 = t41;

    // 0x14109e0ef: or r13d, r15d
    r13 = t42;

    // 0x14109e0f5: adc eax, r15d
    rax = t43;

    // 0x14109e0f8: and r9, r10
    r9 = t44;

    // 0x14109e0fe: sbb eax, r13d
    rax = t45;

    // 0x14109e109: shl rax, 0x21
    rax = t46;

    // 0x14109e10d: or rax, r9
    rax = t47;

    // 0x14109e11a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3021;

    // 0x14109e121: imul rcx, r9
    rcx = t48;

    // 0x14109e125: sub r9, rax
    r9 = t49;

    // 0x14109e128: imul r9, rdi
    r9 = v6093;

    // 0x14109e12c: sub rcx, rax
    rcx = t50;

    // 0x14109e12f: sub rcx, r9
    rcx = t51;

    // 0x14109e136: add rcx, r9
    rcx = v6101;

    // 0x14109e139: add rcx, rax
    rcx = t52;

    // 0x14109e144: mov r15, r12
    r15 = v5753;

    // 0x14109e158: mov rax, qword ptr [rbp - 0x48]
    rax = v4114;

    // 0x14109e16a: sub rdi, r10
    rdi = v6170;

    // 0x14109e16d: mov r11, qword ptr [rbp - 0x40]
    r11 = v4312;

    // 0x14109e171: imul rdi, r11
    rdi = v6172;

    // 0x14109e18d: add r8, r9
    r8 = v6192;

    // 0x14109e190: imul r8, r11
    r8 = v6194;

    // 0x14109e198: mov r12, rdx
    r12 = v5639;

    // 0x14109e19b: or r11, rdx
    r11 = v6206;

    // 0x14109e19e: mov rdx, rsi
    rdx = v5887;

    // 0x14109e1a4: mov r14, qword ptr [rbp - 0x38]
    r14 = v4423;

    // 0x14109e1a8: or r11, r14
    r11 = v6224;

    // 0x14109e1b5: imul rbx, r11
    rbx = v6240;

    // 0x14109e1cb: mov rsi, r15
    rsi = v6152;

    // 0x14109e1df: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3047;

    // 0x14109e1ee: add r11, rbx
    r11 = v6275;

    // 0x14109e202: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3060;

    // 0x14109e211: add r11, rbx
    r11 = v6306;

    // 0x14109e225: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3073;

    // 0x14109e229: imul r11, rbx
    r11 = t53;

    // 0x14109e231: add r11, rbx
    r11 = v6337;

    // 0x14109e249: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3086;

    // 0x14109e250: imul rbx, r13
    rbx = t54;

    // 0x14109e254: mov r15, qword ptr [rbp - 0x30]
    r15 = v5787;

    // 0x14109e258: imul r15, r13
    r15 = v6370;

    // 0x14109e25c: mov rcx, r15
    rcx = v6378;

    // 0x14109e269: imul rcx, rax
    rcx = t55;

    // 0x14109e26d: add rcx, rbx
    rcx = t56;

    // 0x14109e270: imul r15, r11
    r15 = t57;

    // 0x14109e274: imul r13, rax
    r13 = t58;

    // 0x14109e278: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3557;

    // 0x14109e27f: add r11, r15
    r11 = t59;

    // 0x14109e282: add r13, r15
    r13 = t60;

    // 0x14109e285: mov rbx, qword ptr [rbp - 8]
    rbx = v4793;

    // 0x14109e289: imul r11, rbx
    r11 = v6408;

    // 0x14109e28d: add rcx, r11
    rcx = t61;

    // 0x14109e290: sub r13, r11
    r13 = t62;

    // 0x14109e293: mov rax, rdx
    rax = v6222;

    // 0x14109e296: or rax, r12
    rax = v6446;

    // 0x14109e299: imul r13, rax
    r13 = v6438;

    // 0x14109e29d: add r13, rcx
    r13 = t63;

    // 0x14109e2a0: mov r15, rsi
    r15 = v6260;

    // 0x14109e2aa: add rdi, r10
    rdi = v6182;

    // 0x14109e2ad: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4498;

    // 0x14109e2d5: sub r10, rax
    r10 = v6514;

    // 0x14109e2d8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5300;

    // 0x14109e2dc: imul r10, rdx
    r10 = v6522;

    // 0x14109e2e0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5473;

    // 0x14109e2e7: sub rcx, rax
    rcx = v6538;

    // 0x14109e2fe: add rdi, rax
    rdi = v6572;

    // 0x14109e315: add rax, rsi
    rax = v6598;

    // 0x14109e342: sub r9, rcx
    r9 = v6635;

    // 0x14109e352: imul rsi, rbx
    rsi = v6667;

    // 0x14109e36b: sub r9, r10
    r9 = v6679;

    // 0x14109e37b: imul r11, rdx
    r11 = v6711;

    // 0x14109e393: add rax, qword ptr [rbp - 0x60]
    rax = v3008;

    // 0x14109e39a: add rax, rcx
    rax = v6753;

    // 0x14109e3a0: add rax, r10
    rax = v6769;

    // 0x14109e3a6: add rax, rbx
    rax = v6785;

    // 0x14109e3ba: mov r12, r15
    r12 = v6467;

    // 0x14109e3c4: pop rbp
    rbp = v2057;

    // 0x141049632: mov rbp, rsp
    rbp = v6834;

    // 0x14104963c: mov rax, qword ptr [r12]
    rax = v5573;

    // 0x141049647: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14104964f: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14104965e: mov r15, qword ptr [r12 + 0x198]
    r15 = v6610;

    // 0x141049678: mov rdx, rcx
    rdx = v6903;

    // 0x141049693: mov rdi, r8
    rdi = v6869;

    // 0x141049696: mov r9, r8
    r9 = v6869;

    // 0x1410496a4: mov r8, rcx
    r8 = v6927;

    // 0x1410496bb: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1410496c3: add rax, rsi
    rax = t64;

    // 0x1410496f3: mov rax, qword ptr [r12 + 8]
    rax = v5745;

    // 0x1410496fc: mov rax, qword ptr [r12 + 0x30]
    rax = v5913;

    // 0x141049708: mov rax, qword ptr [r12 + 0x88]
    rax = v5948;

    // 0x141049717: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141049726: mov rax, qword ptr [r12 + 0xe8]
    rax = v6133;

    // 0x141049735: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6256;

    // 0x141049762: mov rax, qword ptr [r12 + 0x170]
    rax = v6459;

    // 0x141049771: mov rdx, qword ptr [rcx + r8]
    rdx = v3086;

    // 0x1410497ac: imul rax, rcx
    rax = v7231;

    // 0x1410497b9: mov r9d, edx
    r9 = t65;

    // 0x1410497bc: and r9d, r11d
    r9 = t66;

    // 0x1410497cd: lea ecx, [rdx + r8]
    rcx = t67;

    // 0x1410497d1: and ecx, r11d
    rcx = t68;

    // 0x1410497d4: mov r10, rdx
    r10 = v7165;

    // 0x1410497db: shr r10, 0x19
    r10 = t69;

    // 0x1410497df: mov edi, r10d
    rdi = t70;

    // 0x1410497e2: and edi, r11d
    rdi = t71;

    // 0x1410497e5: mov rbx, r8
    rbx = v7266;

    // 0x141049804: add r10d, r9d
    r10 = t72;

    // 0x141049807: mov r14d, r10d
    r14 = t72;

    // 0x14104980a: shl r10, 0x19
    r10 = t73;

    // 0x14104980e: or rcx, r10
    rcx = t74;

    // 0x141049811: and r14d, r11d
    r14 = t75;

    // 0x141049814: mov r10, rdx
    r10 = v7165;

    // 0x141049817: shr r10, 0x32
    r10 = t76;

    // 0x141049822: mov rdx, r8
    rdx = v7266;

    // 0x14104982d: add r10d, edx
    r10 = t77;

    // 0x14104984c: add edi, r10d
    rdi = t77;

    // 0x14104984f: shl rdi, 0x32
    rdi = t78;

    // 0x14104985d: and rcx, rdx
    rcx = t79;

    // 0x141049860: sub rcx, rax
    rcx = t80;

    // 0x141049863: add rcx, rdi
    rcx = t81;

    // 0x141049879: mov rdi, r12
    rdi = v7535;

    // 0x14104987c: xor rdi, rsi
    rdi = v7537;

    // 0x141049883: mov rax, rdi
    rax = v7548;

    // 0x141049893: mov r9, rdi
    r9 = v7548;

    // 0x1410498a3: mov r14, r9
    r14 = v7598;

    // 0x1410498b0: mov r10, r12
    r10 = v7535;

    // 0x1410498b3: xor r10, r9
    r10 = v7607;

    // 0x1410498ba: mov rax, r10
    rax = v7618;

    // 0x1410498c1: mov rdi, r10
    rdi = v7618;

    // 0x1410498cb: shr rdi, cl
    rdi = v7635;

    // 0x1410498e6: mov r9, r12
    r9 = v7535;

    // 0x1410498e9: xor r9, rsi
    r9 = v7673;

    // 0x1410498f0: mov rax, r9
    rax = v7684;

    // 0x1410498f7: mov r10, r9
    r10 = v7684;

    // 0x14104991e: mov rdi, r14
    rdi = v7651;

    // 0x141049946: mov r11, qword ptr [rbp - 0x60]
    r11 = v6869;

    // 0x14104994d: mov r13, rdx
    r13 = v7783;

    // 0x141049960: or rcx, rax
    rcx = v7723;

    // 0x141049971: mov rdx, r12
    rdx = v7535;

    // 0x141049974: xor rdx, r8
    rdx = v7819;

    // 0x14104997b: mov r14, rdx
    r14 = v7830;

    // 0x141049982: mov rax, rdx
    rax = v7830;

    // 0x1410499b7: imul rax, rdx
    rax = v7918;

    // 0x1410499bb: mov rbx, rdx
    rbx = v7900;

    // 0x1410499c9: mov rdx, r8
    rdx = v7937;

    // 0x1410499e2: mov rax, qword ptr [rbp - 0xf8]
    rax = v7025;

    // 0x1410499e9: mov r10, qword ptr [rbp - 0x18]
    r10 = v6903;

    // 0x1410499ed: or rax, r10
    rax = v7994;

    // 0x1410499fb: add rsi, r9
    rsi = v7984;

    // 0x141049a3a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6944;

    // 0x141049a5b: mov rdx, r13
    rdx = v7791;

    // 0x141049a7e: imul rdi, rbx
    rdi = v8119;

    // 0x141049a89: mov rbx, r10
    rbx = v7994;

    // 0x141049a8c: mov rax, qword ptr [rcx + r8]
    rax = v3086;

    // 0x141049a90: mov r14, r8
    r14 = v7937;

    // 0x141049a93: imul r13, qword ptr [rbp - 0x10]
    r13 = v8149;

    // 0x141049a98: mov edx, eax
    rdx = t82;

    // 0x141049aa0: and edx, r8d
    rdx = t83;

    // 0x141049aa3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7266;

    // 0x141049aaa: lea r9d, [rax + rcx]
    r9 = t84;

    // 0x141049aae: and r9d, r8d
    r9 = t85;

    // 0x141049ab1: mov rdi, rax
    rdi = v8163;

    // 0x141049ab4: shr rdi, 0x19
    rdi = t86;

    // 0x141049ab8: mov r10d, edi
    r10 = t87;

    // 0x141049abb: and r10d, r8d
    r10 = t88;

    // 0x141049acc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7325;

    // 0x141049ad2: add edi, edx
    rdi = t89;

    // 0x141049ad4: mov r8, rdx
    r8 = v8238;

    // 0x141049ad7: and r11d, edi
    r11 = t90;

    // 0x141049ada: shl rdi, 0x19
    rdi = t91;

    // 0x141049ade: or r9, rdi
    r9 = t92;

    // 0x141049ae1: shr rax, 0x32
    rax = t93;

    // 0x141049ae5: add eax, dword ptr [rbp - 0x78]
    rax = t94;

    // 0x141049b01: add edi, eax
    rdi = t94;

    // 0x141049b0d: and r9, rax
    r9 = t95;

    // 0x141049b10: shl rdi, 0x32
    rdi = t96;

    // 0x141049b14: sub r9, r14
    r9 = t97;

    // 0x141049b17: add r9, rdi
    r9 = t98;

    // 0x141049b24: imul rdx, qword ptr [rbp - 0x38]
    rdx = t99;

    // 0x141049b2e: lea eax, [r12 + rdx]
    rax = t100;

    // 0x141049b32: mov r14, rdx
    r14 = v8384;

    // 0x141049b3c: mov edx, eax
    rdx = t100;

    // 0x141049b3e: sub eax, ecx
    rax = t100;

    // 0x141049b40: sub eax, ecx
    rax = t100;

    // 0x141049b51: and edx, edi
    rdx = t101;

    // 0x141049b53: and eax, edi
    rax = t102;

    // 0x141049b55: sub r9, r13
    r9 = t103;

    // 0x141049b5c: mov r8, r15
    r8 = v6884;

    // 0x141049b6c: shr r14d, 0x12
    r14 = t104;

    // 0x141049b7c: adc r14w, di
    r14 = t105;

    // 0x141049b80: sub r14d, ecx
    r14 = t106;

    // 0x141049b83: shl r14d, 0x12
    r14 = t107;

    // 0x141049b87: sub eax, r15d
    rax = t108;

    // 0x141049b8a: add r14d, eax
    r14 = t109;

    // 0x141049b8d: add r14d, 0x164fe991
    r14 = t110;

    // 0x141049bb1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6869;

    // 0x141049bd3: mov r10, r8
    r10 = v8481;

    // 0x141049c0d: mov rdi, rbx
    rdi = v8693;

    // 0x141049c10: xor rdi, r8
    rdi = v8697;

    // 0x141049c17: mov rax, rdi
    rax = v8708;

    // 0x141049c29: mov rdx, rdi
    rdx = v8708;

    // 0x141049c44: mov r10, rbx
    r10 = v8693;

    // 0x141049c47: xor r10, rdi
    r10 = v8765;

    // 0x141049c4e: mov r12, r10
    r12 = v8776;

    // 0x141049c55: mov rax, r10
    rax = v8776;

    // 0x141049c74: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8609;

    // 0x141049c9e: mov r8, rdx
    r8 = v8809;

    // 0x141049cd1: mov rdx, rbx
    rdx = v8693;

    // 0x141049cd8: xor rbx, r10
    rbx = v8913;

    // 0x141049cdf: mov rax, rbx
    rax = v8935;

    // 0x141049ce6: mov r14, rbx
    r14 = v8935;

    // 0x141049cf5: shr r14, cl
    r14 = v8956;

    // 0x141049d20: mov r10, rcx
    r10 = v9027;

    // 0x141049d34: mov rdi, rdx
    rdi = v8915;

    // 0x141049d37: xor rdi, rax
    rdi = v9042;

    // 0x141049d3e: mov rsi, rdi
    rsi = v9053;

    // 0x141049d45: mov r9, rdi
    r9 = v9053;

    // 0x141049d7e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8672;

    // 0x141049d89: mov r11, r10
    r11 = v9132;

    // 0x141049d90: add r12, qword ptr [rbp - 0x90]
    r12 = v8855;

    // 0x141049da1: mov r8, qword ptr [rbp - 0x80]
    r8 = v8481;

    // 0x141049daf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7184;

    // 0x141049dd0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7087;

    // 0x141049dd7: mov rcx, r10
    rcx = v9217;

    // 0x141049dda: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6869;

    // 0x141049de7: imul r13, qword ptr [rbp - 0x30]
    r13 = v9200;

    // 0x141049dfc: mov r9, qword ptr [rbp - 0x18]
    r9 = v6903;

    // 0x141049e0b: add r13, rax
    r13 = v9275;

    // 0x141049e1b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7941;

    // 0x141049e3d: add rcx, rax
    rcx = v9324;

    // 0x141049e92: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7169;

    // 0x141049e96: imul rax, rdi
    rax = v9379;

    // 0x141049e9a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7791;

    // 0x141049ea4: mov rbx, rcx
    rbx = v9430;

    // 0x141049eb8: add rcx, rsi
    rcx = v9442;

    // 0x141049ec5: mov r11, r9
    r11 = v9269;

    // 0x141049ec8: add r14, rcx
    r14 = v9470;

    // 0x141049ef5: imul rsi, rdi
    rsi = v9520;

    // 0x141049f32: mov r15, rcx
    r15 = v9601;

    // 0x141049f3f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7074;

    // 0x141049f46: mov rbx, rdx
    rbx = v9613;

    // 0x141049f49: xor rbx, r10
    rbx = t111;

    // 0x141049f4c: imul rbx, r10
    rbx = t112;

    // 0x141049f50: mov rdi, rbx
    rdi = v9624;

    // 0x141049f53: shr rdi, 0x3c
    rdi = t113;

    // 0x141049f62: mov rax, rbx
    rax = v9624;

    // 0x141049f67: shr rax, cl
    rax = t114;

    // 0x141049f6a: mov ecx, edi
    rcx = t115;

    // 0x141049f6c: shr rax, cl
    rax = t116;

    // 0x141049f73: add r15, r9
    r15 = v9609;

    // 0x141049f7d: xor rax, rbx
    rax = t117;

    // 0x141049f80: imul rax, r10
    rax = t118;

    // 0x141049f8e: mov r10, rdx
    r10 = v9613;

    // 0x141049f91: mov r8, rdx
    r8 = v9613;

    // 0x141049f94: xor r10, r9
    r10 = t119;

    // 0x141049f97: imul r10, r9
    r10 = t120;

    // 0x141049f9b: mov rdi, r10
    rdi = v9722;

    // 0x141049f9e: shr rdi, 0x3c
    rdi = t121;

    // 0x141049fa2: mov rdx, r10
    rdx = v9722;

    // 0x141049fa7: shr rdx, cl
    rdx = t122;

    // 0x141049faa: mov ecx, edi
    rcx = t123;

    // 0x141049fac: shr rdx, cl
    rdx = t124;

    // 0x141049faf: xor rdx, r10
    rdx = t125;

    // 0x141049fb2: imul rdx, r9
    rdx = t126;

    // 0x141049fc0: mov r10, r8
    r10 = v9713;

    // 0x141049fc3: xor r10, r9
    r10 = t127;

    // 0x141049fc6: imul r10, r9
    r10 = t128;

    // 0x141049fca: mov rdi, r10
    rdi = v9778;

    // 0x141049fcd: shr rdi, 0x3c
    rdi = t129;

    // 0x141049fd1: mov rbx, r10
    rbx = v9778;

    // 0x141049fd6: shr rbx, cl
    rbx = t130;

    // 0x141049fd9: mov ecx, edi
    rcx = t131;

    // 0x141049fdb: shr rbx, cl
    rbx = t132;

    // 0x141049fde: xor rbx, r10
    rbx = t133;

    // 0x141049fe1: imul rbx, r9
    rbx = t134;

    // 0x141049fe5: xor rbx, rax
    rbx = t135;

    // 0x141049ff2: xor r15, rbx
    r15 = t136;

    // 0x141049fff: mov r10, r8
    r10 = v9713;

    // 0x14104a002: xor r10, r9
    r10 = t137;

    // 0x14104a005: imul r10, r9
    r10 = t138;

    // 0x14104a009: mov rdi, r10
    rdi = v9850;

    // 0x14104a00c: shr rdi, 0x3c
    rdi = t139;

    // 0x14104a010: mov rbx, r10
    rbx = v9850;

    // 0x14104a015: shr rbx, cl
    rbx = t140;

    // 0x14104a018: mov ecx, edi
    rcx = t141;

    // 0x14104a01a: shr rbx, cl
    rbx = t142;

    // 0x14104a01d: xor rbx, r10
    rbx = t143;

    // 0x14104a020: imul rbx, r9
    rbx = t144;

    // 0x14104a024: xor rbx, rax
    rbx = t145;

    // 0x14104a031: xor rcx, rbx
    rcx = t146;

    // 0x14104a034: mov r10, r12
    r10 = v9158;

    // 0x14104a03b: xor rdx, rax
    rdx = t147;

    // 0x14104a04f: add r9, rdx
    r9 = t148;

    // 0x14104a054: or rcx, r15
    rcx = t149;

    // 0x14104a057: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8828;

    // 0x14104a069: sete bl
    rbx = t150;

    // 0x14104a076: mov rdi, r8
    rdi = v9713;

    // 0x14104a079: xor rdi, rdx
    rdi = t151;

    // 0x14104a07c: imul rdi, rdx
    rdi = t152;

    // 0x14104a080: mov r15, rdi
    r15 = v9978;

    // 0x14104a083: shr r15, 0x3c
    r15 = t153;

    // 0x14104a087: mov r12, rdi
    r12 = v9978;

    // 0x14104a08c: shr r12, cl
    r12 = t154;

    // 0x14104a08f: mov ecx, r15d
    rcx = t155;

    // 0x14104a092: shr r12, cl
    r12 = t156;

    // 0x14104a099: xor r12, rdi
    r12 = t157;

    // 0x14104a09c: imul r12, rdx
    r12 = t158;

    // 0x14104a0a0: xor r12, rax
    r12 = t159;

    // 0x14104a0b5: sete al
    rax = t160;

    // 0x14104a0b8: and eax, ebx
    rax = t161;

    // 0x14104a0ba: mov rdx, rax
    rdx = v10056;

    // 0x14104a0cb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7535;

    // 0x14104a0cf: xor rcx, rax
    rcx = v10076;

    // 0x14104a0d6: mov rsi, rcx
    rsi = v10087;

    // 0x14104a0dd: mov rdi, rcx
    rdi = v10087;

    // 0x14104a0e0: mov r8, rcx
    r8 = v10087;

    // 0x14104a0fb: imul r9, rdx
    r9 = t162;

    // 0x14104a0ff: mov r15, qword ptr [rbp - 0x80]
    r15 = v8481;

    // 0x14104a106: mov r13, qword ptr [rbp - 0x10]
    r13 = v7169;

    // 0x14104a11b: sub rdx, r9
    rdx = t163;

    // 0x14104a11e: imul rdx, rax
    rdx = v10172;

    // 0x14104a122: add rdx, r9
    rdx = t164;

    // 0x14104a125: sub rdi, rdx
    rdi = t165;

    // 0x14104a132: add r12, rdi
    r12 = t166;

    // 0x14104a13f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7113;

    // 0x14104a146: mov rdi, r8
    rdi = v10212;

    // 0x14104a149: xor rdi, rax
    rdi = v10210;

    // 0x14104a150: mov rsi, rdi
    rsi = v10223;

    // 0x14104a157: mov r9, rdi
    r9 = v10223;

    // 0x14104a175: mov rdi, r8
    rdi = v10212;

    // 0x14104a178: mov r10, r8
    r10 = v10212;

    // 0x14104a17b: xor rdi, rax
    rdi = v10267;

    // 0x14104a182: mov rsi, rdi
    rsi = v10280;

    // 0x14104a189: mov r8, rdi
    r8 = v10280;

    // 0x14104a19d: mov rax, qword ptr [rbp - 0x30]
    rax = v7900;

    // 0x14104a1a8: imul r12, rax
    r12 = v10202;

    // 0x14104a1d2: mov r11, r10
    r11 = v10271;

    // 0x14104a1d5: mov r8, r10
    r8 = v10271;

    // 0x14104a1d8: xor r8, rdi
    r8 = v10384;

    // 0x14104a1df: mov rsi, r8
    rsi = v10397;

    // 0x14104a1e6: mov r10, r8
    r10 = v10397;

    // 0x14104a227: mov r8, r11
    r8 = v10386;

    // 0x14104a22a: xor r8, rdi
    r8 = v10486;

    // 0x14104a231: mov rsi, r8
    rsi = v10497;

    // 0x14104a238: mov r10, r8
    r10 = v10497;

    // 0x14104a24c: mov rcx, r13
    rcx = v10150;

    // 0x14104a279: mov rdi, rsi
    rdi = v10593;

    // 0x14104a28a: mov r8, r11
    r8 = v10386;

    // 0x14104a28d: xor r8, rax
    r8 = v10613;

    // 0x14104a294: mov rsi, r8
    rsi = v10624;

    // 0x14104a29b: mov r10, r8
    r10 = v10624;

    // 0x14104a2b9: add r12, rdx
    r12 = t167;

    // 0x14104a2bc: mov rax, r10
    rax = v10668;

    // 0x14104a2bf: sub rax, r12
    rax = t168;

    // 0x14104a2cc: mov r8, qword ptr [rbp - 0x78]
    r8 = v8693;

    // 0x14104a2d0: xor r8, rsi
    r8 = v10704;

    // 0x14104a2d7: mov rdx, r8
    rdx = v10715;

    // 0x14104a2de: mov r9, r8
    r9 = v10715;

    // 0x14104a2fa: add rbx, rax
    rbx = t169;

    // 0x14104a308: mov rsi, r9
    rsi = v10771;

    // 0x14104a316: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6903;

    // 0x14104a326: lea rcx, [r12 + rbx]
    rcx = v10686;

    // 0x14104a338: sub r13, rcx
    r13 = t170;

    // 0x14104a346: sub rsi, r12
    rsi = t171;

    // 0x14104a349: sub rsi, rbx
    rsi = v10857;

    // 0x14104a34c: sub rsi, r13
    rsi = v10865;

    // 0x14104a359: mov r12, qword ptr [rbp - 0x68]
    r12 = v7165;

    // 0x14104a35d: mov r15, r12
    r15 = v10883;

    // 0x14104a360: xor r15, r8
    r15 = t172;

    // 0x14104a363: imul r15, r8
    r15 = t173;

    // 0x14104a367: mov rdx, r15
    rdx = v10894;

    // 0x14104a36a: shr rdx, 0x3c
    rdx = t174;

    // 0x14104a36e: mov rax, r15
    rax = v10894;

    // 0x14104a377: shr rax, cl
    rax = t175;

    // 0x14104a37a: mov ecx, edx
    rcx = t176;

    // 0x14104a37c: shr rax, cl
    rax = t177;

    // 0x14104a389: add r10, rsi
    r10 = t178;

    // 0x14104a38c: xor rax, r15
    rax = t179;

    // 0x14104a38f: imul rax, r8
    rax = t180;

    // 0x14104a39d: mov r8, r12
    r8 = v10883;

    // 0x14104a3a0: xor r8, rsi
    r8 = t181;

    // 0x14104a3a3: imul r8, rsi
    r8 = t182;

    // 0x14104a3a7: mov rdx, r8
    rdx = v10962;

    // 0x14104a3aa: shr rdx, 0x3c
    rdx = t183;

    // 0x14104a3ae: mov r15, r8
    r15 = v10962;

    // 0x14104a3b7: shr r15, cl
    r15 = t184;

    // 0x14104a3ba: mov ecx, edx
    rcx = t185;

    // 0x14104a3bc: shr r15, cl
    r15 = t186;

    // 0x14104a3bf: xor r15, r8
    r15 = t187;

    // 0x14104a3c2: imul r15, rsi
    r15 = t188;

    // 0x14104a3c6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9132;

    // 0x14104a3d4: xor r15, rax
    r15 = t189;

    // 0x14104a3e6: sete dl
    rdx = t190;

    // 0x14104a3f7: mov r8, r12
    r8 = v10883;

    // 0x14104a3fa: xor r8, rsi
    r8 = t191;

    // 0x14104a3fd: imul r8, rsi
    r8 = t192;

    // 0x14104a401: mov rdx, r8
    rdx = v11081;

    // 0x14104a404: shr rdx, 0x3c
    rdx = t193;

    // 0x14104a408: mov r15, r8
    r15 = v11081;

    // 0x14104a40e: shr r15, cl
    r15 = t194;

    // 0x14104a411: mov ecx, edx
    rcx = t195;

    // 0x14104a413: shr r15, cl
    r15 = t196;

    // 0x14104a416: xor r15, r8
    r15 = t197;

    // 0x14104a419: imul r15, rsi
    r15 = t198;

    // 0x14104a41d: xor r15, rax
    r15 = t199;

    // 0x14104a439: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9332;

    // 0x14104a44b: sete sil
    rsi = t200;

    // 0x14104a459: mov r8, r12
    r8 = v10883;

    // 0x14104a45c: xor r8, r9
    r8 = t201;

    // 0x14104a45f: imul r8, r9
    r8 = t202;

    // 0x14104a463: mov rdi, r8
    rdi = v11180;

    // 0x14104a466: shr rdi, 0x3c
    rdi = t203;

    // 0x14104a46a: mov rdx, r8
    rdx = v11180;

    // 0x14104a470: shr rdx, cl
    rdx = t204;

    // 0x14104a473: mov ecx, edi
    rcx = t205;

    // 0x14104a475: shr rdx, cl
    rdx = t206;

    // 0x14104a482: mov rdi, qword ptr [rbp - 0x120]
    rdi = v9679;

    // 0x14104a48d: xor rdx, r8
    rdx = t207;

    // 0x14104a490: imul rdx, r9
    rdx = t208;

    // 0x14104a494: xor rdx, rax
    rdx = t209;

    // 0x14104a4a7: sete r14b
    r14 = t210;

    // 0x14104a4ab: and r14d, esi
    r14 = t211;

    // 0x14104a4b8: xor r12, rsi
    r12 = t212;

    // 0x14104a4bb: imul r12, rsi
    r12 = t213;

    // 0x14104a4bf: mov rdx, r12
    rdx = v11283;

    // 0x14104a4c2: shr rdx, 0x3c
    rdx = t214;

    // 0x14104a4c6: mov rdi, r12
    rdi = v11283;

    // 0x14104a4cc: shr rdi, cl
    rdi = t215;

    // 0x14104a4cf: mov ecx, edx
    rcx = t216;

    // 0x14104a4d1: shr rdi, cl
    rdi = t217;

    // 0x14104a4d4: xor rdi, r12
    rdi = t218;

    // 0x14104a4d7: imul rdi, rsi
    rdi = t219;

    // 0x14104a4db: xor rdi, rax
    rdi = t220;

    // 0x14104a4de: sub rdi, qword ptr [rbp - 0x118]
    rdi = t221;

    // 0x14104a4e5: sub rdi, rbx
    rdi = v11335;

    // 0x14104a4e8: sub rdi, r13
    rdi = v11343;

    // 0x14104a4eb: sub rdi, r10
    rdi = v11351;

    // 0x14104a4f8: add rdx, rdi
    rdx = t222;

    // 0x14104a4fb: mov r12, qword ptr [rbp - 0x20]
    r12 = v11057;

    // 0x14104a506: mov rax, qword ptr [rbp - 0x10]
    rax = v10817;

    // 0x14104a50a: add rax, qword ptr [rbp - 0x108]
    rax = t223;

    // 0x14104a511: add rax, r13
    rax = v11395;

    // 0x14104a514: add rax, r10
    rax = v11403;

    // 0x14104a51b: mov rbx, r12
    rbx = v11386;

    // 0x14104a528: add rax, rcx
    rax = t224;

    // 0x14104a52b: mov r8, qword ptr [rbp - 0x80]
    r8 = v8481;

    // 0x14104a547: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6871;

    // 0x14104a54e: imul edi, esi
    rdi = t225;

    // 0x14104a555: shl esi, cl
    rsi = t226;

    // 0x14104a557: add rax, rdx
    rax = v11427;

    // 0x14104a55e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6869;

    // 0x14104a562: mov rax, qword ptr [rbp - 0xc8]
    rax = v6989;

    // 0x14104a569: sub rcx, rax
    rcx = t227;

    // 0x14104a56c: lea rdx, [rax + rsi]
    rdx = t228;

    // 0x14104a57a: imul r10, rdx
    r10 = t229;

    // 0x14104a57e: imul r10, qword ptr [rbp - 0x28]
    r10 = t230;

    // 0x14104a590: add rdi, rcx
    rdi = t231;

    // 0x14104a593: sub rdi, rsi
    rdi = t232;

    // 0x14104a596: sub rdi, r10
    rdi = t233;

    // 0x14104a5a3: add r14, rdi
    r14 = t234;

    // 0x14104a5b3: add rdi, rcx
    rdi = t235;

    // 0x14104a5b6: sub rdi, rsi
    rdi = t236;

    // 0x14104a5b9: mov r13, qword ptr [rbp - 0x58]
    r13 = v10152;

    // 0x14104a5bd: imul r14, r13
    r14 = v11575;

    // 0x14104a5c1: sub rdi, r10
    rdi = t237;

    // 0x14104a5c4: sub rdi, r14
    rdi = t238;

    // 0x14104a5d1: add r12, rdi
    r12 = t239;

    // 0x14104a5ec: mov r9, qword ptr [rbp - 0x128]
    r9 = v8384;

    // 0x14104a5f3: imul esi, r9d
    rsi = t240;

    // 0x14104a5f7: add esi, ecx
    rsi = t241;

    // 0x14104a5f9: add esi, 0xcae5ac08
    rsi = t242;

    // 0x14104a5ff: mov edi, esi
    rdi = t242;

    // 0x14104a601: shl edi, 0x1e
    rdi = t243;

    // 0x14104a60d: shr esi, cl
    rsi = t244;

    // 0x14104a60f: or esi, edi
    rsi = t245;

    // 0x14104a61b: imul rcx, rsi
    rcx = t246;

    // 0x14104a61f: imul r12, qword ptr [rbp - 0x30]
    r12 = v11632;

    // 0x14104a624: mov rax, qword ptr [rbp - 0x38]
    rax = v7048;

    // 0x14104a628: sub rax, rdx
    rax = t247;

    // 0x14104a62b: sub rax, r10
    rax = t248;

    // 0x14104a62e: sub rax, r14
    rax = t249;

    // 0x14104a631: sub rax, r12
    rax = t250;

    // 0x14104a634: mov r15, qword ptr [rbp - 0x40]
    r15 = v10593;

    // 0x14104a63c: sub rcx, rdx
    rcx = t251;

    // 0x14104a63f: sub rcx, r10
    rcx = t252;

    // 0x14104a642: sub rcx, r14
    rcx = t253;

    // 0x14104a645: sub rcx, r12
    rcx = t254;

    // 0x14104a648: sub rcx, rax
    rcx = v11808;

    // 0x14104a64b: mov r11, qword ptr [rbp - 0x48]
    r11 = v10840;

    // 0x14104a660: sub rsi, rdx
    rsi = t255;

    // 0x14104a663: sub rsi, r10
    rsi = t256;

    // 0x14104a666: sub rsi, r14
    rsi = t257;

    // 0x14104a669: sub rsi, r12
    rsi = t258;

    // 0x14104a66c: sub rsi, rax
    rsi = v11863;

    // 0x14104a66f: sub rsi, rcx
    rsi = v11871;

    // 0x14104a67c: add rdi, rsi
    rdi = t259;

    // 0x14104a67f: mov rsi, r9
    rsi = v11666;

    // 0x14104a682: sub rsi, rdx
    rsi = t260;

    // 0x14104a685: add rdx, r10
    rdx = t261;

    // 0x14104a688: sub rsi, r10
    rsi = t262;

    // 0x14104a68b: add rdx, r14
    rdx = t263;

    // 0x14104a68e: sub rsi, r14
    rsi = t264;

    // 0x14104a691: add rdx, r12
    rdx = t265;

    // 0x14104a694: sub rsi, r12
    rsi = t266;

    // 0x14104a697: add rdx, rax
    rdx = v11939;

    // 0x14104a69a: sub rsi, rax
    rsi = v11947;

    // 0x14104a69d: add rdx, rcx
    rdx = v11955;

    // 0x14104a6a0: sub rsi, rcx
    rsi = v11963;

    // 0x14104a6a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v11011;

    // 0x14104a6ab: add rdx, rdi
    rdx = v11971;

    // 0x14104a6ae: sub rsi, rdi
    rsi = v11979;

    // 0x14104a6b9: add rsi, rdx
    rsi = v11993;

    // 0x14104a6bc: mov r14, qword ptr [rbp - 0x138]
    r14 = v6819;

    // 0x14104a6c3: mov rax, qword ptr [rbp - 0x10]
    rax = v11497;

    // 0x14104a6e8: mov rax, qword ptr [rbp - 0x68]
    rax = v11474;

    // 0x14104a6ec: imul rdx, rax
    rdx = t267;

    // 0x14104a6fa: imul rsi, rax
    rsi = t268;

    // 0x14104a6fe: sub rsi, rdx
    rsi = t269;

    // 0x14104a701: imul rsi, qword ptr [rbp - 0x28]
    rsi = t270;

    // 0x14104a706: add rsi, rdx
    rsi = t271;

    // 0x14104a709: mov r12, qword ptr [rbp - 0x30]
    r12 = v10326;

    // 0x14104a70d: mov rax, r12
    rax = v12109;

    // 0x14104a71a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11154;

    // 0x14104a721: sub rcx, rsi
    rcx = t272;

    // 0x14104a724: imul rcx, rax
    rcx = v12133;

    // 0x14104a728: mov rax, qword ptr [rbp - 0x140]
    rax = v7061;

    // 0x14104a72f: sub rax, rsi
    rax = t273;

    // 0x14104a732: add rsi, rcx
    rsi = t274;

    // 0x14104a735: sub rax, rcx
    rax = t275;

    // 0x14104a738: mov rdx, rbx
    rdx = v11423;

    // 0x14104a73b: or rdx, r11
    rdx = v11824;

    // 0x14104a73e: or r15, r9
    r15 = v11987;

    // 0x14104a741: or r15, rdx
    r15 = v12173;

    // 0x14104a74c: add rax, rsi
    rax = v12155;

    // 0x14104a753: mov r10, r8
    r10 = v11435;

    // 0x14104a75c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7025;

    // 0x14104a763: or rcx, rsi
    rcx = v12239;

    // 0x14104a766: or rsi, qword ptr [rbp - 0x70]
    rsi = v10574;

    // 0x14104a76a: mov r13, qword ptr [rbp - 0x90]
    r13 = v10464;

    // 0x14104a771: or rsi, r13
    rsi = v12248;

    // 0x14104a774: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10371;

    // 0x14104a77e: mov r8, r9
    r8 = v11987;

    // 0x14104a781: or rsi, r9
    rsi = v12266;

    // 0x14104a784: or rsi, rdx
    rsi = v12275;

    // 0x14104a791: imul rdx, rsi
    rdx = v12289;

    // 0x14104a7a2: imul rsi, qword ptr [rbp - 0xe8]
    rsi = v7074;

    // 0x14104a7b1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6869;

    // 0x14104a7b5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9170;

    // 0x14104a7cc: mov rax, qword ptr [rbp - 0x150]
    rax = v7100;

    // 0x14104a7d3: sub rdx, rax
    rdx = t276;

    // 0x14104a7d6: add rsi, rdx
    rsi = t277;

    // 0x14104a7e3: add rdi, rsi
    rdi = t278;

    // 0x14104a7f3: add rsi, rdx
    rsi = t279;

    // 0x14104a7f6: mov r15, qword ptr [rbp - 0x58]
    r15 = v10152;

    // 0x14104a7fa: imul rdi, r15
    rdi = v12361;

    // 0x14104a7fe: sub rsi, rdi
    rsi = t280;

    // 0x14104a80b: add rdx, rsi
    rdx = t281;

    // 0x14104a80e: imul rdx, r12
    rdx = v12402;

    // 0x14104a812: add rdx, rdi
    rdx = t282;

    // 0x14104a815: add rax, rdx
    rax = t283;

    // 0x14104a818: neg rdx
    rdx = t284;

    // 0x14104a820: add rdx, rax
    rdx = v12422;

    // 0x14104a823: mov r10, r14
    r10 = v12032;

    // 0x14104a82d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10056;

    // 0x14104a831: mov r11, qword ptr [rbp - 0x68]
    r11 = v11474;

    // 0x14104a835: imul rsi, r11
    rsi = t285;

    // 0x14104a843: imul rdx, rsi
    rdx = t286;

    // 0x14104a851: imul r14, rsi
    r14 = t287;

    // 0x14104a855: sub r14, r11
    r14 = t288;

    // 0x14104a858: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7212;

    // 0x14104a85f: add rsi, r14
    rsi = t289;

    // 0x14104a862: imul rsi, r15
    rsi = v12493;

    // 0x14104a866: mov rax, r9
    rax = v12324;

    // 0x14104a869: add rax, r14
    rax = t290;

    // 0x14104a86c: sub rax, rsi
    rax = t291;

    // 0x14104a86f: mov rdi, rax
    rdi = v12515;

    // 0x14104a872: mov rax, rsi
    rax = v12501;

    // 0x14104a87f: add rsi, rdi
    rsi = t292;

    // 0x14104a88c: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7113;

    // 0x14104a8a1: add r9, r15
    r9 = v12545;

    // 0x14104a8a4: imul rsi, r12
    rsi = v12529;

    // 0x14104a8a8: sub r14, rax
    r14 = t293;

    // 0x14104a8ab: mov r15, r14
    r15 = v12559;

    // 0x14104a8ae: sub r15, rsi
    r15 = t294;

    // 0x14104a8b1: add rdi, r15
    rdi = v12569;

    // 0x14104a8b9: sub r15, rdi
    r15 = v12569;

    // 0x14104a8bc: add r9, r15
    r9 = t295;

    // 0x14104a8c4: sub r15, r9
    r15 = v12589;

    // 0x14104a8d1: add r12, r15
    r12 = t296;

    // 0x14104a8d4: add r14, qword ptr [rbp - 0x78]
    r14 = v12559;

    // 0x14104a8d8: add rdx, r11
    rdx = t297;

    // 0x14104a8db: add rdx, rax
    rdx = t298;

    // 0x14104a8de: sub r14, rsi
    r14 = t299;

    // 0x14104a8e1: add rdx, rsi
    rdx = t300;

    // 0x14104a8e4: sub r14, rdi
    r14 = v12651;

    // 0x14104a8e7: add rdx, rdi
    rdx = v12659;

    // 0x14104a8ea: sub r14, r9
    r14 = v12667;

    // 0x14104a8ed: add rdx, r9
    rdx = v12675;

    // 0x14104a8f4: mov r15, r8
    r15 = v12273;

    // 0x14104a8f7: sub r14, r12
    r14 = v12683;

    // 0x14104a8fa: add rdx, r12
    rdx = v12691;

    // 0x14104a8fd: mov r11, qword ptr [rbp - 0x20]
    r11 = v11423;

    // 0x14104a905: add rdx, r14
    rdx = v12713;

    // 0x14104a90f: mov r12, r10
    r12 = v12450;

    // 0x14104a912: or rcx, rbx
    rcx = v12264;

    // 0x14104a915: mov rax, qword ptr [rbp - 0x70]
    rax = v10574;

    // 0x14104a919: or rax, r13
    rax = v12755;

    // 0x14104a91c: or rax, rcx
    rax = v12757;

    // 0x14104a91f: mov rcx, rax
    rcx = v12764;

    // 0x14104a92b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9027;

    // 0x14104a93a: or rdx, rcx
    rdx = v12771;

    // 0x14104a93d: or rdx, r11
    rdx = v12798;

    // 0x14104a94a: imul rsi, rdx
    rsi = v12812;

    // 0x14104a94e: mov rax, rdx
    rax = v12805;

    // 0x14104a95b: mul rdx
    rax = v12820;

    // 0x14104a95e: add rdx, rsi
    rdx = v12814;

    // 0x14104a97b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7139;

    // 0x14104a986: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7126;

    // 0x14104a994: add rdx, rdi
    rdx = v12863;

    // 0x14104a997: add rdx, rsi
    rdx = v12857;

    // 0x14104a9a8: mov rax, qword ptr [rbp - 0x80]
    rax = v8481;

    // 0x14104a9b0: mov rdx, rax
    rdx = v12919;

    // 0x14104a9b3: mov r14, qword ptr [rbp - 0x168]
    r14 = v7152;

    // 0x14104a9ba: mov rax, r14
    rax = v12929;

    // 0x14104a9bd: and rax, 0xffffffffffffff00
    rax = t301;

    // 0x14104a9c6: or rdx, rax
    rdx = t302;

    // 0x14104a9d3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10056;

    // 0x14104a9d7: imul rax, rsi
    rax = t303;

    // 0x14104a9e5: imul r10, rsi
    r10 = t304;

    // 0x14104a9e9: imul rsi, rdx
    rsi = t305;

    // 0x14104a9f7: imul rdi, rsi
    rdi = t306;

    // 0x14104aa05: imul r9, rsi
    r9 = t307;

    // 0x14104aa09: mov rsi, qword ptr [rbp - 0x148]
    rsi = v8037;

    // 0x14104aa10: sub rsi, rdx
    rsi = t308;

    // 0x14104aa13: add rsi, r9
    rsi = t309;

    // 0x14104aa16: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v12989;

    // 0x14104aa1e: add rdi, rdx
    rdi = t310;

    // 0x14104aa21: sub r9, rdx
    r9 = t311;

    // 0x14104aa24: add r9, r14
    r9 = t312;

    // 0x14104aa27: add rdi, rsi
    rdi = t313;

    // 0x14104aa2a: sub r9, rsi
    r9 = t314;

    // 0x14104aa32: add r9, rdi
    r9 = v13025;

    // 0x14104aa3d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9917;

    // 0x14104aa44: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10668;

    // 0x14104aa4b: sub rsi, rdx
    rsi = t315;

    // 0x14104aa58: add rcx, rsi
    rcx = t316;

    // 0x14104aa5b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10593;

    // 0x14104aa63: add rcx, rdx
    rcx = v13064;

    // 0x14104aa70: sub rdx, rcx
    rdx = t317;

    // 0x14104aa73: mov r8, qword ptr [rbp - 0x48]
    r8 = v10840;

    // 0x14104aa7b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10771;

    // 0x14104aa82: sub rsi, rcx
    rsi = t318;

    // 0x14104aa85: sub rsi, rdx
    rsi = v13118;

    // 0x14104aa88: mov r9, rsi
    r9 = v13126;

    // 0x14104aa95: add rsi, r9
    rsi = t319;

    // 0x14104aa98: add rcx, qword ptr [rbp - 0x108]
    rcx = t320;

    // 0x14104aa9f: add rcx, rdx
    rcx = v13146;

    // 0x14104aaac: add rdx, rcx
    rdx = t321;

    // 0x14104aab3: add rdx, rsi
    rdx = v13164;

    // 0x14104aac8: add rcx, r10
    rcx = t322;

    // 0x14104aacb: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13197;

    // 0x14104aad0: sub r10, rcx
    r10 = t323;

    // 0x14104aadd: add rdx, r10
    rdx = t324;

    // 0x14104aae0: imul rdx, qword ptr [rbp - 0x30]
    rdx = v13219;

    // 0x14104aae5: sub r10, rdx
    r10 = t325;

    // 0x14104aaf2: add rsi, r10
    rsi = t326;

    // 0x14104aaf9: sub r10, rsi
    r10 = v13231;

    // 0x14104ab06: add rdi, r10
    rdi = t327;

    // 0x14104ab09: add rdi, 0x3dbf2
    rdi = t328;

    // 0x14104ab14: sub r10, rdi
    r10 = v13253;

    // 0x14104ab21: add r8, r10
    r8 = t329;

    // 0x14104ab28: sub r10, r8
    r10 = v13283;

    // 0x14104ab35: add r9, r10
    r9 = t330;

    // 0x14104ab3c: add rax, qword ptr [rbp - 0xf0]
    rax = t331;

    // 0x14104ab43: add rax, rcx
    rax = t332;

    // 0x14104ab46: add rax, rdx
    rax = t333;

    // 0x14104ab49: add rax, rsi
    rax = v13343;

    // 0x14104ab4c: add rax, rdi
    rax = v13351;

    // 0x14104ab4f: add rax, r8
    rax = v13359;

    // 0x14104ab52: add rax, r9
    rax = v13367;

    // 0x14104ab5f: add rcx, rax
    rcx = t334;

    // 0x14104ab62: add rcx, qword ptr [rbp - 0x10]
    rcx = t335;

    // 0x14104ab6d: pop rbp
    rbp = v6829;

    // 0x1404155f4: mov rsp, r12
    rsp = v12746;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12024;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12209;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12305;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12442;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12727;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6285;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6316;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6347;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13045;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14021171a: mov rsi, rcx
    rsi = v13427;

    // 0x140211727: mov r15, r8
    r15 = v13433;

    // 0x14021172a: imul r15, rax
    r15 = t336;

    // 0x14021172e: mov r10, r15
    r10 = v13615;

    // 0x140211731: shr r10, 0x20
    r10 = t337;

    // 0x140211735: mov rcx, r15
    rcx = v13615;

    // 0x140211738: shr rcx, 0x3c
    rcx = t338;

    // 0x14021173c: shr r10, cl
    r10 = t339;

    // 0x14021192d: pop rbx
    rbx = v13477;

    // 0x14021192e: pop rbp
    rbp = v13469;

    // 0x14021192f: pop rdi
    rdi = v13479;

    // 0x140211930: pop rsi
    rsi = v13447;

    // 0x140211931: pop r12
    r12 = v13437;

    // 0x140211933: pop r13
    r13 = v13461;

    // 0x140211935: pop r14
    r14 = v13439;

    // 0x140211937: pop r15
    r15 = v13463;

    // 0x14038d0ae: pop rax
    rax = v13660;

    // 0x14038d0c9: pop rax
    rax = v13917;

    // 0x14038d18b: pop rbx
    rbx = v13670;

    // 0x14038d18c: pop rax
    rax = v13964;

    // 0x14241092a: mov rax, qword ptr [r12]
    rax = v14313;

    // 0x141f0f2c4: mov rbp, rsp
    rbp = v14406;

    // 0x141f0f2ce: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v13951;

    // 0x141f0f2da: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v14042;

    // 0x141f0f2e9: mov r13, qword ptr [r12 + 0x198]
    r13 = v14367;

    // 0x141f0f304: mov r11, rcx
    r11 = v14441;

    // 0x141f0f330: mov rdx, rcx
    rdx = v14511;

    // 0x141f0f37a: mov rax, rdx
    rax = v14531;

    // 0x141f0f39b: mov rbx, rdx
    rbx = v14644;

    // 0x141f0f39e: xor rbx, r11
    rbx = v14646;

    // 0x141f0f3a5: mov rax, rbx
    rax = v14657;

    // 0x141f0f3b7: mov r14, rbx
    r14 = v14657;

    // 0x141f0f3d2: mov r15, rdx
    r15 = v14644;

    // 0x141f0f3d5: xor r15, rdi
    r15 = v14714;

    // 0x141f0f3dc: mov rax, r15
    rax = v14725;

    // 0x141f0f3e3: mov rbx, r15
    rbx = v14725;

    // 0x141f0f3ff: mov rdi, r14
    rdi = v14758;

    // 0x141f0f40c: mov r14, rdx
    r14 = v14644;

    // 0x141f0f416: xor r14, r11
    r14 = v14782;

    // 0x141f0f41d: mov rax, r14
    rax = v14804;

    // 0x141f0f424: mov r15, r14
    r15 = v14804;

    // 0x141f0f460: or rcx, rax
    rcx = v14843;

    // 0x141f0f479: xor rdx, r11
    rdx = v14913;

    // 0x141f0f480: mov rax, rdx
    rax = v14922;

    // 0x141f0f487: mov r14, rdx
    r14 = v14922;

    // 0x141f0f4b9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14458;

    // 0x141f0f4bd: mov r9, qword ptr [rbp - 0x48]
    r9 = v14544;

    // 0x141f0f4c1: add rdi, r9
    rdi = v15001;

    // 0x141f0f4dd: imul r12, rcx
    r12 = v14636;

    // 0x141f0f4e4: imul rax, qword ptr [rbp - 0x28]
    rax = v15055;

    // 0x141f0f513: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14428;

    // 0x141f0f521: sub r8, r9
    r8 = v15121;

    // 0x141f0f531: mov rax, qword ptr [rbp - 0x110]
    rax = v14309;

    // 0x141f0f538: mov rax, qword ptr [rax + 0x50]
    rax = v13688;

    // 0x141f0f546: mov r11, rax
    r11 = v15167;

    // 0x141f0f549: mov rdx, rax
    rdx = v15167;

    // 0x141f0f54c: xor r11, r10
    r11 = t340;

    // 0x141f0f54f: imul r11, r10
    r11 = t341;

    // 0x141f0f553: mov rax, r11
    rax = v15182;

    // 0x141f0f556: shr rax, 0x3c
    rax = t342;

    // 0x141f0f55d: mov r12, r13
    r12 = v14454;

    // 0x141f0f568: mov r14, r11
    r14 = v15182;

    // 0x141f0f56e: shr r14, cl
    r14 = t343;

    // 0x141f0f571: mov ecx, eax
    rcx = t344;

    // 0x141f0f573: shr r14, cl
    r14 = t345;

    // 0x141f0f576: add rdi, r8
    rdi = v15153;

    // 0x141f0f583: mov r15, rdx
    r15 = v15173;

    // 0x141f0f586: xor r15, r8
    r15 = t346;

    // 0x141f0f589: imul r15, r8
    r15 = t347;

    // 0x141f0f58d: mov rax, r15
    rax = v15254;

    // 0x141f0f590: shr rax, 0x3c
    rax = t348;

    // 0x141f0f594: mov r13, r15
    r13 = v15254;

    // 0x141f0f59a: shr r13, cl
    r13 = t349;

    // 0x141f0f59d: mov ecx, eax
    rcx = t350;

    // 0x141f0f59f: shr r13, cl
    r13 = t351;

    // 0x141f0f5a2: xor r14, r11
    r14 = t352;

    // 0x141f0f5a5: imul r14, r10
    r14 = t353;

    // 0x141f0f5a9: xor r13, r15
    r13 = t354;

    // 0x141f0f5ac: imul r13, r8
    r13 = t355;

    // 0x141f0f5b0: xor r14, r13
    r14 = t356;

    // 0x141f0f5c2: sete cl
    rcx = t357;

    // 0x141f0f5c5: mov r15, rcx
    r15 = v15334;

    // 0x141f0f5d9: mov r10, rdx
    r10 = v15173;

    // 0x141f0f5dc: xor r10, r8
    r10 = t358;

    // 0x141f0f5df: imul r10, r8
    r10 = t359;

    // 0x141f0f5e3: mov rax, r10
    rax = v15360;

    // 0x141f0f5e6: shr rax, 0x3c
    rax = t360;

    // 0x141f0f5ea: mov r11, r10
    r11 = v15360;

    // 0x141f0f5f7: shr r11, cl
    r11 = t361;

    // 0x141f0f5fa: mov ecx, eax
    rcx = t362;

    // 0x141f0f5fc: shr r11, cl
    r11 = t363;

    // 0x141f0f5ff: xor r11, r10
    r11 = t364;

    // 0x141f0f602: imul r11, r8
    r11 = t365;

    // 0x141f0f606: xor r11, r13
    r11 = t366;

    // 0x141f0f61d: sete r8b
    r8 = t367;

    // 0x141f0f62b: mov r11, rdx
    r11 = v15173;

    // 0x141f0f62e: xor r11, r10
    r11 = t368;

    // 0x141f0f631: imul r11, r10
    r11 = t369;

    // 0x141f0f635: mov rax, r11
    rax = v15450;

    // 0x141f0f638: shr rax, 0x3c
    rax = t370;

    // 0x141f0f63c: mov r14, r11
    r14 = v15450;

    // 0x141f0f642: shr r14, cl
    r14 = t371;

    // 0x141f0f645: mov ecx, eax
    rcx = t372;

    // 0x141f0f647: shr r14, cl
    r14 = t373;

    // 0x141f0f64a: xor r14, r11
    r14 = t374;

    // 0x141f0f64d: imul r14, r10
    r14 = t375;

    // 0x141f0f651: mov eax, r15d
    rax = t376;

    // 0x141f0f654: and al, r8b
    rax = t377;

    // 0x141f0f657: and al, sil
    rax = t378;

    // 0x141f0f65a: xor r14, r13
    r14 = t379;

    // 0x141f0f66d: sete r10b
    r10 = t380;

    // 0x141f0f677: mov rdx, rax
    rdx = v15540;

    // 0x141f0f681: and r10b, r8b
    r10 = t381;

    // 0x141f0f687: mov r9, rsi
    r9 = v15096;

    // 0x141f0f6ab: mov rcx, rax
    rcx = v15618;

    // 0x141f0f6ae: or rcx, r15
    rcx = v15625;

    // 0x141f0f6bb: imul r8, rcx
    r8 = v15634;

    // 0x141f0f6c9: imul r10, rcx
    r10 = v15640;

    // 0x141f0f6f2: or rax, rdx
    rax = v15618;

    // 0x141f0f6ff: imul rcx, rax
    rcx = v15695;

    // 0x141f0f71a: imul rcx, rax
    rcx = v15711;

    // 0x141f0f72b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v14309;

    // 0x141f0f732: imul rsi, qword ptr [rcx + 0x48]
    rsi = v13682;

    // 0x141f0f73e: imul rax, qword ptr [rcx + 0x158]
    rax = v13676;

    // 0x141f0f74d: mov rax, qword ptr [rcx]
    rax = v14346;

    // 0x141f0f757: mov rax, qword ptr [rcx + 8]
    rax = v13630;

    // 0x141f0f76d: mov rax, qword ptr [rcx + 0x30]
    rax = v13433;

    // 0x141f0f778: mov rax, qword ptr [rcx + 0x88]
    rax = v13679;

    // 0x141f0f786: mov r14, qword ptr [rcx + 0xc0]
    r14 = v14026;

    // 0x141f0f78d: mov rax, qword ptr [rcx + 0xe8]
    rax = v13457;

    // 0x141f0f79b: mov rax, qword ptr [rcx + 0x120]
    rax = v13673;

    // 0x141f0f7a9: mov rax, qword ptr [rcx + 0x150]
    rax = v14039;

    // 0x141f0f7d3: mov rax, qword ptr [rcx + 0x170]
    rax = v13483;

    // 0x141f0f81e: mov r13, r12
    r13 = v15197;

    // 0x141f0f83b: mov r12, qword ptr [rbp - 0x38]
    r12 = v14428;

    // 0x141f0f845: mov rsi, rdx
    rsi = v15991;

    // 0x141f0f84f: mov r11, qword ptr [rbp - 0x18]
    r11 = v14511;

    // 0x141f0f857: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15033;

    // 0x141f0f85b: imul rdx, rdi
    rdx = v16014;

    // 0x141f0f86c: mov r15, qword ptr [rbp - 0x10]
    r15 = v15102;

    // 0x141f0f8bb: mov r10, r11
    r10 = v16012;

    // 0x141f0f8be: mov rax, r11
    rax = v16012;

    // 0x141f0f8d6: mov rsi, r12
    rsi = v15981;

    // 0x141f0f8e6: sub r8, rcx
    r8 = v16185;

    // 0x141f0f8f6: imul r11, rdi
    r11 = v16144;

    // 0x141f0f8fa: mov rsi, rdi
    rsi = v16016;

    // 0x141f0f900: add rcx, rdx
    rcx = v16087;

    // 0x141f0f903: imul r10, qword ptr [rbp - 0x28]
    r10 = v16217;

    // 0x141f0f93d: add rcx, r8
    rcx = v16303;

    // 0x141f0f94a: mov r10, qword ptr [rdx + rcx]
    r10 = v15945;

    // 0x141f0f973: imul r8, rsi
    r8 = v16357;

    // 0x141f0f987: add rcx, rdx
    rcx = v16387;

    // 0x141f0f9b6: imul r8, rsi
    r8 = v16439;

    // 0x141f0f9ca: add rcx, rdx
    rcx = v16469;

    // 0x141f0f9fa: imul r8, rsi
    r8 = v16512;

    // 0x141f0fa0e: add rcx, rdx
    rcx = v16542;

    // 0x141f0fa2f: mov r9, rax
    r9 = v16132;

    // 0x141f0fa32: imul r10, rsi
    r10 = v16581;

    // 0x141f0fa36: mov rax, rsi
    rax = v16215;

    // 0x141f0fa49: add rdx, r8
    rdx = v16615;

    // 0x141f0faa1: imul r10, rsi
    r10 = v16708;

    // 0x141f0fae4: imul r11, rax
    r11 = v16801;

    // 0x141f0fb1b: mov rdx, rax
    rdx = v16863;

    // 0x141f0fb1e: xor rdx, r11
    rdx = v16865;

    // 0x141f0fb25: mov r8, rdx
    r8 = v16876;

    // 0x141f0fb2c: mov r10, rdx
    r10 = v16876;

    // 0x141f0fb4b: mov r15, rax
    r15 = v16863;

    // 0x141f0fb4e: mov r12, rax
    r12 = v16863;

    // 0x141f0fb51: xor r15, r14
    r15 = v16918;

    // 0x141f0fb58: mov r8, r15
    r8 = v16931;

    // 0x141f0fb5f: mov rdx, r15
    rdx = v16931;

    // 0x141f0fb7a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15930;

    // 0x141f0fba4: mov rsi, rdx
    rsi = v16977;

    // 0x141f0fbd0: mov r15, r12
    r15 = v16922;

    // 0x141f0fbd3: mov rdx, r12
    rdx = v16922;

    // 0x141f0fbdd: xor r15, rdi
    r15 = v17066;

    // 0x141f0fbe4: mov r8, r15
    r8 = v17090;

    // 0x141f0fbeb: mov r12, r15
    r12 = v17090;

    // 0x141f0fc06: mov rax, rsi
    rax = v17024;

    // 0x141f0fc38: xor rdx, rdi
    rdx = v17190;

    // 0x141f0fc3f: mov r8, rdx
    r8 = v17199;

    // 0x141f0fc46: mov r12, rdx
    r12 = v17199;

    // 0x141f0fc52: shr r12, cl
    r12 = v17216;

    // 0x141f0fc84: or r8, rsi
    r8 = v17272;

    // 0x141f0fc87: mov rdx, r9
    rdx = v17053;

    // 0x141f0fc91: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14511;

    // 0x141f0fc99: imul r8, rdx
    r8 = v17310;

    // 0x141f0fcaf: add r11, r14
    r11 = v17344;

    // 0x141f0fccc: mov r10, r13
    r10 = v15960;

    // 0x141f0fcec: mov r14, rcx
    r14 = v17308;

    // 0x141f0fd03: mov r13, qword ptr [rbp - 0x58]
    r13 = v14491;

    // 0x141f0fd0e: sub r8, r15
    r8 = v17441;

    // 0x141f0fd1e: imul r12, rdx
    r12 = v17419;

    // 0x141f0fd25: add r15, rax
    r15 = v17362;

    // 0x141f0fd28: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14602;

    // 0x141f0fd2c: imul rbx, rdi
    rbx = v17471;

    // 0x141f0fd30: mov rax, qword ptr [rbp - 0xb8]
    rax = v16250;

    // 0x141f0fd3d: mov rcx, rax
    rcx = v17503;

    // 0x141f0fd4d: mov r14, qword ptr [rbp - 0x130]
    r14 = v15824;

    // 0x141f0fd5a: mov r12, qword ptr [rbp - 0x40]
    r12 = v15574;

    // 0x141f0fd62: add r15, rax
    r15 = v17533;

    // 0x141f0fd8c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14511;

    // 0x141f0fda4: imul rbx, rdx
    rbx = v17597;

    // 0x141f0fdac: add r9, r8
    r9 = v17557;

    // 0x141f0fdc6: sub rax, r8
    rax = v17647;

    // 0x141f0fdc9: imul rcx, rdi
    rcx = v17639;

    // 0x141f0fddb: add r9, rax
    r9 = v17683;

    // 0x141f0fe23: imul rsi, rdi
    rsi = v17753;

    // 0x141f0fe3b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v15945;

    // 0x141f0fe3f: mov rsi, rdx
    rsi = v17804;

    // 0x141f0fe42: xor rsi, rax
    rsi = v17802;

    // 0x141f0fe49: mov r9, rsi
    r9 = v17815;

    // 0x141f0fe5b: mov rdi, rsi
    rdi = v17815;

    // 0x141f0fe7b: mov rsi, rdx
    rsi = v17804;

    // 0x141f0fe7e: xor rsi, rax
    rsi = v17876;

    // 0x141f0fe85: mov r9, rsi
    r9 = v17887;

    // 0x141f0fe8c: mov rbx, rsi
    rbx = v17887;

    // 0x141f0feac: mov r10, r13
    r10 = v17435;

    // 0x141f0feaf: mov rsi, r13
    rsi = v17435;

    // 0x141f0fec3: add rax, rsi
    rax = v17948;

    // 0x141f0fed7: mov r14, rdx
    r14 = v17804;

    // 0x141f0feda: xor r14, rdi
    r14 = v17977;

    // 0x141f0fee1: mov r9, r14
    r9 = v17988;

    // 0x141f0fee8: mov r13, r14
    r13 = v17988;

    // 0x141f0ff18: mov r14, rdx
    r14 = v17804;

    // 0x141f0ff1b: xor r14, rdi
    r14 = v18048;

    // 0x141f0ff22: mov r9, r14
    r9 = v18059;

    // 0x141f0ff29: mov r13, r14
    r13 = v18059;

    // 0x141f0ff80: xor rdx, r12
    rdx = v18162;

    // 0x141f0ff87: mov rax, rdx
    rax = v18171;

    // 0x141f0ff8e: mov r13, rdx
    r13 = v18171;

    // 0x141f0ffa6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v16829;

    // 0x141f0ffda: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17958;

    // 0x141f0ffe6: mov r13, qword ptr [rbp - 0x28]
    r13 = v14602;

    // 0x141f0fff0: sub rsi, rcx
    rsi = v17937;

    // 0x141f0fffd: add r9, rsi
    r9 = v18305;

    // 0x141f10007: imul r9, rax
    r9 = v18307;

    // 0x141f1000b: mov rax, qword ptr [rbp - 0xa8]
    rax = v17252;

    // 0x141f10020: mov rax, qword ptr [rax + r15]
    rax = v18206;

    // 0x141f10035: mov r14, qword ptr [rbp - 0x120]
    r14 = v16922;

    // 0x141f1003c: mov rax, r14
    rax = v18360;

    // 0x141f1003f: xor rax, r11
    rax = v18358;

    // 0x141f10046: mov r8, rax
    r8 = v18371;

    // 0x141f1004d: mov r10, rax
    r10 = v18371;

    // 0x141f1006d: mov r15, r14
    r15 = v18360;

    // 0x141f10070: mov rdx, r14
    rdx = v18360;

    // 0x141f10073: xor r15, rax
    r15 = v18413;

    // 0x141f1007a: mov r8, r15
    r8 = v18426;

    // 0x141f10081: mov r14, r15
    r14 = v18426;

    // 0x141f100a8: mov r15, rdx
    r15 = v18417;

    // 0x141f100ab: xor r15, rax
    r15 = v18481;

    // 0x141f100b2: mov r8, r15
    r8 = v18492;

    // 0x141f100b9: mov r11, r15
    r11 = v18492;

    // 0x141f100d5: mov rdi, rcx
    rdi = v18527;

    // 0x141f100f3: mov r14, rdx
    r14 = v18417;

    // 0x141f100f6: xor r14, rax
    r14 = v18565;

    // 0x141f100fd: mov r8, r14
    r8 = v18576;

    // 0x141f10104: mov r15, r14
    r15 = v18576;

    // 0x141f10145: mov r15, r13
    r15 = v18286;

    // 0x141f10153: mov rax, rcx
    rax = v18611;

    // 0x141f1016b: mov r10, rdx
    r10 = v18417;

    // 0x141f1016e: xor r10, rax
    r10 = v18712;

    // 0x141f10175: mov r8, r10
    r8 = v18723;

    // 0x141f1017c: mov r14, r10
    r14 = v18723;

    // 0x141f10191: mov rdi, rcx
    rdi = v18758;

    // 0x141f101a6: add r14, rsi
    r14 = v18789;

    // 0x141f101c3: mov r10, qword ptr [rbp - 0x98]
    r10 = v14644;

    // 0x141f101ca: xor r10, rax
    r10 = v18822;

    // 0x141f101d1: mov r8, r10
    r8 = v18833;

    // 0x141f101d8: mov r11, r10
    r11 = v18833;

    // 0x141f101fd: lea rax, [rsi + r11]
    rax = v18877;

    // 0x141f10204: sub rax, rdx
    rax = v18901;

    // 0x141f10214: mov r11, qword ptr [rbp - 0x20]
    r11 = v15033;

    // 0x141f1021f: lea rbx, [r9 + rdx]
    rbx = v18328;

    // 0x141f10223: mov rax, rsi
    rax = v18297;

    // 0x141f10229: sub rax, r10
    rax = v18944;

    // 0x141f10243: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v15173;

    // 0x141f1024a: xor rcx, rdi
    rcx = t382;

    // 0x141f1024d: imul rcx, rdi
    rcx = t383;

    // 0x141f10251: mov r8, rcx
    r8 = v18981;

    // 0x141f10254: shr r8, 0x3c
    r8 = t384;

    // 0x141f10258: mov rax, rcx
    rax = v18981;

    // 0x141f1025b: mov r12, rcx
    r12 = v18981;

    // 0x141f1025e: mov cl, byte ptr [rbp - 0xc8]
    rcx = t385;

    // 0x141f10264: shr rax, cl
    rax = t386;

    // 0x141f10267: mov ecx, r8d
    rcx = t387;

    // 0x141f1026a: shr rax, cl
    rax = t388;

    // 0x141f1026d: xor rax, r12
    rax = t389;

    // 0x141f10270: imul rax, rdi
    rax = t390;

    // 0x141f10274: xor rax, qword ptr [rbp - 0x178]
    rax = t391;

    // 0x141f10282: add rsi, rax
    rsi = v19028;

    // 0x141f10285: sub rsi, r9
    rsi = t392;

    // 0x141f10288: sub rsi, rdx
    rsi = v19054;

    // 0x141f1028b: mov rax, qword ptr [rbp - 0x40]
    rax = v15574;

    // 0x141f1028f: mov r13, qword ptr [rbp - 0x50]
    r13 = v17378;

    // 0x141f1029d: mov r12, rax
    r12 = v19081;

    // 0x141f102a0: sub rsi, r10
    rsi = v19062;

    // 0x141f102a3: sub rsi, r14
    rsi = v19089;

    // 0x141f102b0: add rdx, rsi
    rdx = t393;

    // 0x141f102b3: mov rax, qword ptr [rbp - 0x150]
    rax = v18131;

    // 0x141f102ba: add rax, qword ptr [rbp - 0x148]
    rax = v15759;

    // 0x141f102c1: add rax, qword ptr [rbp - 0x10]
    rax = v19117;

    // 0x141f102c8: add rax, r10
    rax = v19133;

    // 0x141f102cb: add rax, r14
    rax = v19141;

    // 0x141f102ce: mov rcx, rax
    rcx = v19149;

    // 0x141f102e7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16325;

    // 0x141f102f1: mov r9, qword ptr [rbp - 0x128]
    r9 = v15540;

    // 0x141f102fc: add rax, rdx
    rax = v19161;

    // 0x141f10303: mov rcx, rdi
    rcx = v19188;

    // 0x141f10327: add rax, rdi
    rax = v19188;

    // 0x141f1032a: sub rsi, rdi
    rsi = v19234;

    // 0x141f1032d: mov r10, qword ptr [rbp - 0x90]
    r10 = v18251;

    // 0x141f10334: mov r15, qword ptr [rbp - 0x68]
    r15 = v18315;

    // 0x141f10338: or r10, r15
    r10 = v19256;

    // 0x141f1033b: mov rbx, qword ptr [rbp - 0x170]
    rbx = v15772;

    // 0x141f10342: lea rcx, [rsi + rbx]
    rcx = v19265;

    // 0x141f10346: mov rdi, r10
    rdi = v19258;

    // 0x141f1034d: imul rdi, rcx
    rdi = v19267;

    // 0x141f10351: mov r8, qword ptr [rbp - 0x100]
    r8 = v16689;

    // 0x141f10358: add r8, rsi
    r8 = v19286;

    // 0x141f1035b: sub r8, rdi
    r8 = t394;

    // 0x141f1035e: mov r14, qword ptr [rbp - 0x18]
    r14 = v18758;

    // 0x141f10366: sub rcx, rdi
    rcx = t395;

    // 0x141f10369: sub rcx, r8
    rcx = v19310;

    // 0x141f10376: imul rdx, rbx
    rdx = t396;

    // 0x141f1037a: add rdx, rsi
    rdx = v19328;

    // 0x141f1037d: add rax, rdi
    rax = v19282;

    // 0x141f10380: sub rdx, rdi
    rdx = t397;

    // 0x141f10383: mov rsi, rcx
    rsi = v19318;

    // 0x141f10386: imul rsi, r11
    rsi = v19356;

    // 0x141f1038a: sub rdx, rsi
    rdx = t398;

    // 0x141f1038d: mov rbx, r8
    rbx = v19306;

    // 0x141f10390: sub rdx, r8
    rdx = v19362;

    // 0x141f10393: add rbx, rax
    rbx = v19340;

    // 0x141f10396: sub rcx, rsi
    rcx = t399;

    // 0x141f10399: add rbx, rsi
    rbx = t400;

    // 0x141f103a7: sub rcx, rdx
    rcx = v19388;

    // 0x141f103aa: add rbx, rdx
    rbx = v19396;

    // 0x141f103ad: mov rdi, r9
    rdi = v19195;

    // 0x141f103b4: add rbx, rcx
    rbx = v19427;

    // 0x141f103be: mov rax, qword ptr [rbp - 0x78]
    rax = v15648;

    // 0x141f103c2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15785;

    // 0x141f103d0: mov rax, qword ptr [rbp - 0xe0]
    rax = v15669;

    // 0x141f103db: add rdx, rax
    rdx = v19482;

    // 0x141f103de: add rdx, qword ptr [rbp - 0x30]
    rdx = v16983;

    // 0x141f103e9: mov r9, qword ptr [rbp - 0x108]
    r9 = v15798;

    // 0x141f103f0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v15839;

    // 0x141f103f7: sub r9, rdx
    r9 = t401;

    // 0x141f103fa: imul r10, r9
    r10 = v19517;

    // 0x141f103fe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v18343;

    // 0x141f10402: sub rcx, rdx
    rcx = t402;

    // 0x141f10405: lea rsi, [r10 + rdx]
    rsi = t403;

    // 0x141f10409: sub rcx, r10
    rcx = t404;

    // 0x141f1040c: sub r9, r10
    r9 = t405;

    // 0x141f10413: add rsi, rcx
    rsi = v19539;

    // 0x141f10416: sub r9, rcx
    r9 = v19549;

    // 0x141f10419: or rdi, r12
    rdi = v19087;

    // 0x141f10423: mov rax, rdi
    rax = v19577;

    // 0x141f10426: or rax, r11
    rax = v18929;

    // 0x141f1042d: mov r8, r11
    r8 = v18929;

    // 0x141f10434: imul r9, rax
    r9 = v19569;

    // 0x141f10438: add r9, rsi
    r9 = t406;

    // 0x141f1044c: mov r14, qword ptr [rbp - 0x38]
    r14 = v14428;

    // 0x141f10450: mov rax, r14
    rax = v19653;

    // 0x141f10457: mov r12, qword ptr [rbp - 0xe8]
    r12 = v15811;

    // 0x141f1045e: sub rax, r12
    rax = t407;

    // 0x141f1046b: add rsi, rax
    rsi = t408;

    // 0x141f10488: imul rsi, r15
    rsi = v19673;

    // 0x141f1048c: add r12, rsi
    r12 = t409;

    // 0x141f1048f: mov rax, r14
    rax = v19653;

    // 0x141f10492: sub rax, r12
    rax = t410;

    // 0x141f10495: add rdx, rax
    rdx = t411;

    // 0x141f104a2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14644;

    // 0x141f104a9: mov r10, rbx
    r10 = v19732;

    // 0x141f104ac: xor r10, r9
    r10 = v19730;

    // 0x141f104b3: mov rax, r10
    rax = v19743;

    // 0x141f104ba: mov rdi, r10
    rdi = v19743;

    // 0x141f104dd: mov rcx, rbx
    rcx = v19732;

    // 0x141f104e0: xor rcx, r9
    rcx = v19789;

    // 0x141f104e7: mov rax, rcx
    rax = v19800;

    // 0x141f104ee: mov r10, rcx
    r10 = v19800;

    // 0x141f104f1: mov rbx, rcx
    rbx = v19800;

    // 0x141f10533: mov r11, qword ptr [rbp - 0x18]
    r11 = v18758;

    // 0x141f10541: mov rax, r14
    rax = v19653;

    // 0x141f1054d: mov r10, rax
    r10 = v19896;

    // 0x141f10557: mov r15, r10
    r15 = v19916;

    // 0x141f10564: mov r10, rdi
    r10 = v19864;

    // 0x141f105c8: or rcx, rdi
    rcx = v20089;

    // 0x141f105d9: sub rcx, r12
    rcx = t412;

    // 0x141f105dc: lea rdi, [r12 + rdx]
    rdi = v19704;

    // 0x141f105e0: sub rcx, rdx
    rcx = v20109;

    // 0x141f105e3: add rdx, rsi
    rdx = v19700;

    // 0x141f105e6: imul rcx, r8
    rcx = v20119;

    // 0x141f105ea: add rdi, rcx
    rdi = t413;

    // 0x141f105ed: add rdx, rcx
    rdx = t414;

    // 0x141f105f0: neg rdx
    rdx = t415;

    // 0x141f105fb: add rdx, rdi
    rdx = v20139;

    // 0x141f10605: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16325;

    // 0x141f1060c: mov rdx, rcx
    rdx = v20186;

    // 0x141f10620: mov r10, rcx
    r10 = v20186;

    // 0x141f1062d: and r8, r9
    r8 = v20212;

    // 0x141f1063a: mov rdx, r10
    rdx = v20210;

    // 0x141f1064b: or rcx, rdx
    rcx = v20248;

    // 0x141f1064e: mov rsi, rcx
    rsi = v20286;

    // 0x141f10651: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14491;

    // 0x141f10675: add rdx, rcx
    rdx = v20286;

    // 0x141f10678: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v15991;

    // 0x141f1067f: sub rsi, rcx
    rsi = v20321;

    // 0x141f10682: add rsi, r13
    rsi = v20323;

    // 0x141f10685: sub r13, rcx
    r13 = v20309;

    // 0x141f10688: add r13, qword ptr [rbp - 0x1a8]
    r13 = v15826;

    // 0x141f1068f: mov rcx, r13
    rcx = v20347;

    // 0x141f10692: mov r8, qword ptr [rbp - 0x60]
    r8 = v19258;

    // 0x141f10696: imul rcx, r8
    rcx = v20355;

    // 0x141f1069a: add rdx, rcx
    rdx = v20359;

    // 0x141f1069d: sub rsi, rcx
    rsi = t416;

    // 0x141f106a0: sub r13, rcx
    r13 = t417;

    // 0x141f106a7: add rdx, rsi
    rdx = v20363;

    // 0x141f106aa: sub r13, rsi
    r13 = v20379;

    // 0x141f106ad: mov rax, qword ptr [rbp - 0x30]
    rax = v19597;

    // 0x141f106b1: imul r13, rax
    r13 = v20399;

    // 0x141f106b5: add r13, rdx
    r13 = t418;

    // 0x141f106c6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v14441;

    // 0x141f106dd: mov rsi, r8
    rsi = v20357;

    // 0x141f106e0: or rsi, rdi
    rsi = v20450;

    // 0x141f106e3: mov rdi, rax
    rdi = v20407;

    // 0x141f106e6: or rdi, r11
    rdi = v20459;

    // 0x141f106ec: mov r9, rdi
    r9 = v20468;

    // 0x141f106ef: imul rsi, rcx
    rsi = v20442;

    // 0x141f106f3: mov rdi, qword ptr [rbp - 0x198]
    rdi = v16782;

    // 0x141f10700: mov r8, rdi
    r8 = v20491;

    // 0x141f1071a: sub rcx, rdi
    rcx = v20511;

    // 0x141f1071d: add rsi, rdi
    rsi = v20519;

    // 0x141f10731: add rdx, rcx
    rdx = v20557;

    // 0x141f1073b: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v15852;

    // 0x141f10742: mov rdx, qword ptr [rbp - 0x70]
    rdx = v15945;

    // 0x141f10746: sub rcx, rdx
    rcx = v20580;

    // 0x141f10749: imul r9, rcx
    r9 = v20584;

    // 0x141f1074d: add r9, rdx
    r9 = v20592;

    // 0x141f10754: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x141f1075e: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v15878;

    // 0x141f10765: mov rbx, r12
    rbx = v20619;

    // 0x141f10768: sub rbx, r15
    rbx = v20621;

    // 0x141f10770: mov r14, qword ptr [rbp - 0x138]
    r14 = v15865;

    // 0x141f10777: sbb r14, r9
    r14 = v20633;

    // 0x141f1079a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v17173;

    // 0x141f107a3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v17272;

    // 0x141f107b2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v18649;

    // 0x141f107d9: mov rsi, rax
    rsi = v20736;

    // 0x141f107e3: mov r10, rax
    r10 = v20760;

    // 0x141f107e6: mov rdi, rdx
    rdi = v20761;

    // 0x141f107e9: or rdi, rsi
    rdi = v20756;

    // 0x141f107ec: mov r11, rax
    r11 = v20760;

    // 0x141f107ef: add r11, r15
    r11 = v20617;

    // 0x141f107f2: mov rsi, rdi
    rsi = v20769;

    // 0x141f107f8: mov rax, qword ptr [rbp - 0x50]
    rax = v17378;

    // 0x141f1080d: mov rax, r12
    rax = v20619;

    // 0x141f10821: add rdx, rcx
    rdx = v20811;

    // 0x141f10824: mov rcx, qword ptr [rbp - 0x138]
    rcx = v15865;

    // 0x141f1082f: add rcx, rdx
    rcx = v20822;

    // 0x141f10832: sub rax, r15
    rax = v20817;

    // 0x141f10835: sbb rcx, r9
    rcx = v20836;

    // 0x141f10838: sub rax, r10
    rax = v20844;

    // 0x141f1083b: sbb rcx, rdi
    rcx = v20852;

    // 0x141f1084a: add r11, rax
    r11 = v20891;

    // 0x141f10850: sub rbx, r10
    rbx = v20623;

    // 0x141f10853: sbb r14, rdi
    r14 = v20635;

    // 0x141f10856: sub rbx, rax
    rbx = v20911;

    // 0x141f10859: sbb r14, rcx
    r14 = v20919;

    // 0x141f1085c: mov rax, qword ptr [rbp - 0x140]
    rax = v15578;

    // 0x141f1086b: add rbx, r11
    rbx = v20895;

    // 0x141f10886: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v17695;

    // 0x141f1088d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v17783;

    // 0x141f108a2: mov r8, qword ptr [rbp - 0x120]
    r8 = v16922;

    // 0x141f108a9: mov rdi, r8
    rdi = v21010;

    // 0x141f108ac: xor rdi, rsi
    rdi = v21008;

    // 0x141f108b3: mov rax, rdi
    rax = v21021;

    // 0x141f108ba: mov rdx, rdi
    rdx = v21021;

    // 0x141f108c7: shr rdx, cl
    rdx = v21040;

    // 0x141f108db: mov rcx, r8
    rcx = v21010;

    // 0x141f108de: xor rcx, rsi
    rcx = v21067;

    // 0x141f108e5: mov rax, rcx
    rax = v21078;

    // 0x141f108ec: mov rdi, rcx
    rdi = v21078;

    // 0x141f108ef: mov r8, rcx
    r8 = v21078;

    // 0x141f10920: mov rax, qword ptr [rbp - 0x50]
    rax = v17378;

    // 0x141f10928: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14428;

    // 0x141f1093b: mov r11, qword ptr [rbp - 0x48]
    r11 = v15891;

    // 0x141f1093f: mov r14, qword ptr [rbp - 0x80]
    r14 = v18343;

    // 0x141f10943: sub r11, r14
    r11 = t419;

    // 0x141f10946: mov r15, qword ptr [rbp - 0x60]
    r15 = v19258;

    // 0x141f1094a: imul r15, r11
    r15 = v21199;

    // 0x141f1094e: mov r9, r11
    r9 = v21199;

    // 0x141f10951: add r14, r15
    r14 = t420;

    // 0x141f1095f: mov r8, rcx
    r8 = v21142;

    // 0x141f10978: mov r11, qword ptr [rbp - 0x98]
    r11 = v19916;

    // 0x141f1099c: mov r12, qword ptr [rbp - 0x110]
    r12 = v14309;

    // 0x141f109a3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v19201;

    // 0x141f109ab: mov rsi, qword ptr [rbp - 0x100]
    rsi = v19441;

    // 0x141f109b7: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v19494;

    // 0x141f109c3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v19464;

    // 0x141f109cc: mov rsi, qword ptr [rbp - 0x108]
    rsi = v19632;

    // 0x141f109d8: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v15729;

    // 0x141f109e4: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v20167;

    // 0x141f109fb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v20561;

    // 0x141f10a0a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v20596;

    // 0x141f10a20: sete sil
    rsi = t421;

    // 0x141f10a3f: sub rax, r14
    rax = t422;

    // 0x141f10a42: add rax, rcx
    rax = t423;

    // 0x141f10a45: mov rcx, r9
    rcx = v21213;

    // 0x141f10a48: sub rcx, r15
    rcx = t424;

    // 0x141f10a50: add r14, rax
    r14 = v21215;

    // 0x141f10a53: sub rcx, rax
    rcx = v21539;

    // 0x141f10a56: imul rcx, qword ptr [rbp - 0x30]
    rcx = v21559;

    // 0x141f10a5b: add rcx, r14
    rcx = t425;

    // 0x141f10a62: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x141f10a6c: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v15917;

    // 0x141f10a73: mov rsi, r13
    rsi = v21594;

    // 0x141f10a76: sub rsi, r11
    rsi = v21596;

    // 0x141f10a7e: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v15904;

    // 0x141f10a85: mov r8, r15
    r8 = v21608;

    // 0x141f10a88: sbb r8, rbx
    r8 = v21610;

    // 0x141f10a8b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v15744;

    // 0x141f10a9a: mov rax, qword ptr [rbp - 0xf8]
    rax = v20736;

    // 0x141f10aa1: mov r9, rax
    r9 = v21633;

    // 0x141f10aab: mov rdi, rax
    rdi = v21641;

    // 0x141f10aae: mov rcx, rdx
    rcx = v21642;

    // 0x141f10ab1: or rcx, r9
    rcx = v21637;

    // 0x141f10ab4: mov r9, rax
    r9 = v21641;

    // 0x141f10ab7: add r9, r11
    r9 = v21592;

    // 0x141f10aba: mov r10, rcx
    r10 = v21650;

    // 0x141f10aca: mov rax, r13
    rax = v21594;

    // 0x141f10ade: add rdx, r14
    rdx = v21681;

    // 0x141f10ae5: add r15, rdx
    r15 = v21692;

    // 0x141f10ae8: sub rax, r11
    rax = v21687;

    // 0x141f10aeb: sbb r15, rbx
    r15 = v21704;

    // 0x141f10aee: sub rax, rdi
    rax = v21712;

    // 0x141f10af1: sbb r15, rcx
    r15 = v21720;

    // 0x141f10af4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20800;

    // 0x141f10b00: add r9, rax
    r9 = v21750;

    // 0x141f10b06: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v20972;

    // 0x141f10b15: sub rsi, rdi
    rsi = v21598;

    // 0x141f10b18: sbb r8, rcx
    r8 = v21612;

    // 0x141f10b1b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v20953;

    // 0x141f10b27: sub rsi, rax
    rsi = v21783;

    // 0x141f10b2a: sbb r8, r15
    r8 = v21791;

    // 0x141f10b2d: mov rax, qword ptr [rbp - 0x48]
    rax = v21571;

    // 0x141f10b39: mov rax, qword ptr [rbp - 0x140]
    rax = v15578;

    // 0x141f10b48: add rsi, r9
    rsi = v21754;

    // 0x141f10b68: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18315;

    // 0x141f10b6c: imul rcx, rdi
    rcx = v21889;

    // 0x141f10b84: mov rbx, qword ptr [rbp - 0x20]
    rbx = v18929;

    // 0x141f10b8c: sub rcx, rax
    rcx = v21893;

    // 0x141f10b9c: add rcx, qword ptr [rbp - 0xc8]
    rcx = t426;

    // 0x141f10ba3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v19087;

    // 0x141f10bae: sub rcx, rdx
    rcx = v21939;

    // 0x141f10bbb: add rsi, rcx
    rsi = t427;

    // 0x141f10bc8: imul rcx, rdi
    rcx = v21971;

    // 0x141f10bd3: add rcx, rax
    rcx = v21977;

    // 0x141f10bd6: add rcx, rdx
    rcx = v21985;

    // 0x141f10be6: mov r11, qword ptr [rbp - 0x128]
    r11 = v15540;

    // 0x141f10bf1: add rax, rsi
    rax = v22003;

    // 0x141f10c0e: mov r8, qword ptr [rbp - 0x58]
    r8 = v14491;

    // 0x141f10c2e: add rax, r8
    rax = v22060;

    // 0x141f10c39: sub r8, rax
    r8 = v22056;

    // 0x141f10c46: lea rdx, [r8 + rcx]
    rdx = v22082;

    // 0x141f10c4a: imul rdx, rdi
    rdx = v22084;

    // 0x141f10c63: sub r8, rsi
    r8 = v22090;

    // 0x141f10c6d: sub r8, rcx
    r8 = v22112;

    // 0x141f10c81: sub r8, rdi
    r8 = v22132;

    // 0x141f10c84: mov r9, r8
    r9 = v22154;

    // 0x141f10c98: mov r9, r10
    r9 = v22050;

    // 0x141f10c9b: add r9, qword ptr [rbp - 0x130]
    r9 = v15824;

    // 0x141f10ca2: add r9, rax
    r9 = v22180;

    // 0x141f10ca8: add r9, rsi
    r9 = v22196;

    // 0x141f10cab: add r9, rcx
    r9 = v22204;

    // 0x141f10cae: add r9, rdi
    r9 = v22212;

    // 0x141f10cb1: add r9, r8
    r9 = v22220;

    // 0x141f10ccc: pop rbp
    rbp = v13673;

    // 0x14190075e: mov rbp, rsp
    rbp = v22267;

    // 0x141900761: sub rsp, 0x1f0
    rsp = 0x7fff001fec40;

    // 0x141900768: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v13951;

    // 0x141900770: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x141900779: mov r15, qword ptr [r12 + 0x198]
    r15 = v22017;

    // 0x141900798: mov rdx, rcx
    rdx = v22306;

    // 0x14190079b: mov rdi, rcx
    rdi = v22306;

    // 0x1419007ae: mov r10, rdx
    r10 = v22328;

    // 0x1419007c7: mov r8, rdx
    r8 = v22366;

    // 0x1419007fd: or rdx, r8
    rdx = v22368;

    // 0x141900800: mov r8, r10
    r8 = v22336;

    // 0x141900803: imul r8, rdx
    r8 = v22448;

    // 0x141900807: mov r14, rdx
    r14 = v22441;

    // 0x14190081a: mov r9, rdx
    r9 = v22466;

    // 0x141900821: mov rdx, qword ptr [r12]
    rdx = v21342;

    // 0x14190082c: mov rdx, qword ptr [r12 + 8]
    rdx = v21355;

    // 0x141900838: mov rdx, qword ptr [r12 + 0x30]
    rdx = v21394;

    // 0x141900844: mov rdx, qword ptr [r12 + 0x48]
    rdx = v21407;

    // 0x141900850: mov rdx, qword ptr [r12 + 0x88]
    rdx = v21420;

    // 0x14190085f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v14026;

    // 0x14190086e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v20413;

    // 0x14190087d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v21444;

    // 0x14190088c: mov r10d, dword ptr [r12 + 0x100]
    r10 = t428;

    // 0x141900894: mov rdx, qword ptr [r12 + 0x108]
    rdx = v13465;

    // 0x1419008a3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v13673;

    // 0x1419008b2: mov rdx, qword ptr [r12 + 0x128]
    rdx = v13637;

    // 0x1419008c1: mov rdx, qword ptr [r12 + 0x150]
    rdx = v21457;

    // 0x1419008d0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v21828;

    // 0x1419008f1: mov r9, rdi
    r9 = v22316;

    // 0x141900904: imul r11, r14
    r11 = v22699;

    // 0x14190092a: mov r9, rdi
    r9 = v22316;

    // 0x141900941: imul r11, r14
    r11 = v22780;

    // 0x141900945: mov r13, r14
    r13 = v22454;

    // 0x14190094f: mov r14, rbx
    r14 = v22289;

    // 0x141900983: mov r8, rsi
    r8 = v22856;

    // 0x1419009b4: sub r11, rbx
    r11 = v22924;

    // 0x1419009ba: add r9, rbx
    r9 = v22940;

    // 0x1419009bd: imul r11, r13
    r11 = v22932;

    // 0x1419009d2: mov r9, rsi
    r9 = v22889;

    // 0x1419009d8: add r9, rcx
    r9 = 0xe55f75ac6785522c;

    // 0x1419009e3: mov rdi, r15
    rdi = v22293;

    // 0x1419009f4: imul eax, r10d
    rax = t429;

    // 0x1419009f8: mov ecx, eax
    rcx = t429;

    // 0x1419009fa: shr ecx, 0x18
    rcx = t430;

    // 0x1419009fd: add cl, bl
    rcx = t431;

    // 0x1419009ff: mov r11, rdx
    r11 = v22970;

    // 0x141900a09: mov esi, eax
    rsi = t429;

    // 0x141900a0b: shr esi, 0xc
    rsi = t432;

    // 0x141900a13: mov r15d, esi
    r15 = t432;

    // 0x141900a16: and r15d, edx
    r15 = t433;

    // 0x141900a20: mov r12d, eax
    r12 = t429;

    // 0x141900a23: and r12d, edx
    r12 = t434;

    // 0x141900a26: add eax, r11d
    rax = t435;

    // 0x141900a30: and eax, edx
    rax = t436;

    // 0x141900a38: seta bl
    rbx = t437;

    // 0x141900a3b: add r14d, ebx
    r14 = t438;

    // 0x141900a3e: add esi, r14d
    rsi = t439;

    // 0x141900a41: mov r12d, esi
    r12 = t439;

    // 0x141900a44: and r12d, edx
    r12 = t440;

    // 0x141900a4b: seta r15b
    r15 = t441;

    // 0x141900a56: sete r14b
    r14 = t442;

    // 0x141900a5a: and bl, r14b
    rbx = t443;

    // 0x141900a5d: or bl, r15b
    rbx = t444;

    // 0x141900a60: add bl, cl
    rbx = t445;

    // 0x141900a62: shl esi, 0xc
    rsi = t446;

    // 0x141900a65: or esi, eax
    rsi = t447;

    // 0x141900a67: movzx eax, bl
    rax = t448;

    // 0x141900a6a: shl eax, 0x18
    rax = t449;

    // 0x141900a6d: and esi, 0xffffff
    rsi = t450;

    // 0x141900a73: or esi, eax
    rsi = t451;

    // 0x141900a75: shr r10d, 0x1f
    r10 = t452;

    // 0x141900a7c: shr r14d, 0x1f
    r14 = 0x0;

    // 0x141900a8a: mov r11, rsi
    r11 = v23257;

    // 0x141900a8d: xor r11, r13
    r11 = t453;

    // 0x141900a90: imul r11, r13
    r11 = t454;

    // 0x141900a94: mov rax, r11
    rax = v23292;

    // 0x141900a97: shr rax, 0x3c
    rax = t455;

    // 0x141900aa3: mov r12, r11
    r12 = v23292;

    // 0x141900aa8: shr r12, cl
    r12 = t456;

    // 0x141900aab: mov ecx, eax
    rcx = t457;

    // 0x141900aad: shr r12, cl
    r12 = t458;

    // 0x141900ab3: xor r15d, r10d
    r15 = t452;

    // 0x141900ab6: xor r12, r11
    r12 = t459;

    // 0x141900ab9: imul r12, r13
    r12 = t460;

    // 0x141900abd: movabs rdi, 0x58c52352751a53b1
    rdi = 0x58c52352751a53b1;

    // 0x141900ac7: mov r11, rsi
    r11 = v23257;

    // 0x141900aca: xor r11, rdi
    r11 = t461;

    // 0x141900acd: imul r11, rdi
    r11 = t462;

    // 0x141900ad1: mov rax, r11
    rax = v23374;

    // 0x141900ad4: shr rax, 0x3c
    rax = t463;

    // 0x141900ad8: mov r13, r11
    r13 = v23374;

    // 0x141900add: mov r10d, edx
    r10 = 0x1d0b34bc;

    // 0x141900ae0: shr r13, cl
    r13 = t464;

    // 0x141900ae3: mov ecx, eax
    rcx = t465;

    // 0x141900ae5: shr r13, cl
    r13 = t466;

    // 0x141900ae8: xor r13, r11
    r13 = t467;

    // 0x141900aeb: imul r13, rdi
    r13 = t468;

    // 0x141900aef: xor r13, r12
    r13 = t469;

    // 0x141900afc: xor r11, r13
    r11 = t470;

    // 0x141900aff: movabs r8, 0x76351646b6ace5d1
    r8 = 0x76351646b6ace5d1;

    // 0x141900b09: mov rdx, rsi
    rdx = v23257;

    // 0x141900b0c: xor rdx, r8
    rdx = t471;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t521;
    *(uint8_t*)0x7fff001fef46 = t522;
    *(uint8_t*)0x7fff001fef45 = t523;
    *(uint8_t*)0x7fff001fef44 = t524;
    *(uint8_t*)0x7fff001fef43 = t525;
    *(uint8_t*)0x7fff001fef42 = t526;
    *(uint8_t*)0x7fff001fef41 = t527;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14042a41c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010aee7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010aef8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14109d64c: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14109d65b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x14109d664: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t556;
    *(uint8_t*)0x7fff001fee06 = t557;
    *(uint8_t*)0x7fff001fee05 = t558;
    *(uint8_t*)0x7fff001fee04 = t559;
    *(uint8_t*)0x7fff001fee03 = t560;
    *(uint8_t*)0x7fff001fee02 = t561;
    *(uint8_t*)0x7fff001fee01 = t562;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14109d66d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t563;
    *(uint8_t*)0x7fff001fed76 = t564;
    *(uint8_t*)0x7fff001fed75 = t565;
    *(uint8_t*)0x7fff001fed74 = t566;
    *(uint8_t*)0x7fff001fed73 = t567;
    *(uint8_t*)0x7fff001fed72 = t568;
    *(uint8_t*)0x7fff001fed71 = t569;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14109d679: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x14109d6aa: cmp r12, rax
    *(bytes<0>*)<sym> = 0x55ba7c8d7904cb75;

    // 0x14109d6b1: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2876;

    // 0x14109d6c4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x55ba7c8d7904cb76;

    // 0x14109d6cd: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2906;

    // 0x14109d70a: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v2846;

    // 0x14109d718: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t570;
    *(uint8_t*)0x7fff001fed6e = t571;
    *(uint8_t*)0x7fff001fed6d = t572;
    *(uint8_t*)0x7fff001fed6c = t573;
    *(uint8_t*)0x7fff001fed6b = t574;
    *(uint8_t*)0x7fff001fed6a = t575;
    *(uint8_t*)0x7fff001fed69 = t576;
    *(uint64_t*)0x7fff001fed68 = v2987;

    // 0x14109d72d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3008;

    // 0x14109d738: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v3021;

    // 0x14109d746: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3034;

    // 0x14109d751: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3047;

    // 0x14109d75f: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3060;

    // 0x14109d76d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t584;
    *(uint8_t*)0x7fff001fedde = t585;
    *(uint8_t*)0x7fff001feddd = t586;
    *(uint8_t*)0x7fff001feddc = t587;
    *(uint8_t*)0x7fff001feddb = t588;
    *(uint8_t*)0x7fff001fedda = t589;
    *(uint8_t*)0x7fff001fedd9 = t590;
    *(uint64_t*)0x7fff001fedd8 = v3073;

    // 0x14109d778: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v3086;

    // 0x14109d7a5: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x14109d7b2: mov dword ptr [rsi + rax], ebx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x14109d7bc: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t598;
    *(uint8_t*)0x7fff001fed86 = t599;
    *(uint8_t*)0x7fff001fed85 = t600;
    *(uint8_t*)0x7fff001fed84 = t601;
    *(uint8_t*)0x7fff001fed83 = t602;
    *(uint8_t*)0x7fff001fed82 = t603;
    *(uint8_t*)0x7fff001fed81 = t604;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x14109d7ca: add esi, eax
    *(bytes<0>*)<sym> = t605;

    // 0x14109d7f0: cmp r10, rbx
    *(bytes<0>*)<sym> = t606;

    // 0x14109d7f9: cmp r11, r14
    *(bytes<0>*)<sym> = t607;

    // 0x14109d7fc: adc eax, esi
    *(bytes<0>*)<sym> = t608;

    // 0x14109d811: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x2771b1508427ac75;

    // 0x14109d818: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3317;

    // 0x14109d829: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x2771b1508427ac76;

    // 0x14109d86b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x19583e68b37a4c96;

    // 0x14109d8b0: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3482;

    // 0x14109d8fd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t609;
    *(uint8_t*)0x7fff001fed56 = t610;
    *(uint8_t*)0x7fff001fed55 = t611;
    *(uint8_t*)0x7fff001fed54 = t612;
    *(uint8_t*)0x7fff001fed53 = t613;
    *(uint8_t*)0x7fff001fed52 = t614;
    *(uint8_t*)0x7fff001fed51 = t615;
    *(uint64_t*)0x7fff001fed50 = v3557;

    // 0x14109d97c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3705;

    // 0x14109da37: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3932;

    // 0x14109da8e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b5a28b6e067c00;

    // 0x14109dad1: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4114;

    // 0x14109db79: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4312;

    // 0x14109dbc7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x76924841137b0b4f;

    // 0x14109dbdc: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4423;

    // 0x14109dc12: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4498;

    // 0x14109dd0a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4793;

    // 0x14109dd51: mov qword ptr [rcx + r14], rsi
    *(uint64_t*)0x7fff001fed38 = v4867;

    // 0x14109dd6c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x944ce6e18987f1f3;

    // 0x14109dd7c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4921;

    // 0x14109ddbb: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4810;

    // 0x14109ddea: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4083;

    // 0x14109dead: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5300;

    // 0x14109defc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x853e05ec5d58b4d5;

    // 0x14109df40: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5473;

    // 0x14109df7f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5565;

    // 0x14109df99: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x14109e008: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v5573;

    // 0x14109e00c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t616;
    *(uint8_t*)0x7fff001fee4e = t617;
    *(uint8_t*)0x7fff001fee4d = t618;
    *(uint8_t*)0x7fff001fee4c = t619;
    *(uint8_t*)0x7fff001fee4b = t620;
    *(uint8_t*)0x7fff001fee4a = t621;
    *(uint8_t*)0x7fff001fee49 = t622;
    *(uint64_t*)0x7fff001fee48 = v5745;

    // 0x14109e02e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5787;

    // 0x14109e092: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t623;
    *(uint8_t*)0x7fff001fee76 = t624;
    *(uint8_t*)0x7fff001fee75 = t625;
    *(uint8_t*)0x7fff001fee74 = t626;
    *(uint8_t*)0x7fff001fee73 = t627;
    *(uint8_t*)0x7fff001fee72 = t628;
    *(uint8_t*)0x7fff001fee71 = t629;
    *(uint64_t*)0x7fff001fee70 = v5913;

    // 0x14109e0ef: or r13d, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x14109e0f2: cmp r11, rbx
    *(bytes<0>*)<sym> = t631;

    // 0x14109e0f5: adc eax, r15d
    *(bytes<0>*)<sym> = t632;

    // 0x14109e0fb: cmp r11, r9
    *(bytes<0>*)<sym> = t633;

    // 0x14109e0fe: sbb eax, r13d
    *(bytes<0>*)<sym> = t634;

    // 0x14109e101: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t635;
    *(uint8_t*)0x7fff001feece = t636;
    *(uint8_t*)0x7fff001feecd = t637;
    *(uint8_t*)0x7fff001feecc = t638;
    *(uint8_t*)0x7fff001feecb = t639;
    *(uint8_t*)0x7fff001feeca = t640;
    *(uint8_t*)0x7fff001feec9 = t641;
    *(uint64_t*)0x7fff001feec8 = v5948;

    // 0x14109e13c: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t642;
    *(uint8_t*)0x7fff001fef2e = t643;
    *(uint8_t*)0x7fff001fef2d = t644;
    *(uint8_t*)0x7fff001fef2c = t645;
    *(uint8_t*)0x7fff001fef2b = t646;
    *(uint8_t*)0x7fff001fef2a = t647;
    *(uint8_t*)0x7fff001fef29 = t648;
    *(uint64_t*)0x7fff001fef28 = v6133;

    // 0x14109e1ce: mov qword ptr [r15 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v6256;

    // 0x14109e1f1: mov qword ptr [r15 + 0x108], r11
    *(uint64_t*)0x7fff001fef48 = v6285;

    // 0x14109e214: mov qword ptr [r15 + 0x128], r11
    *(uint64_t*)0x7fff001fef68 = v6316;

    // 0x14109e234: mov qword ptr [r15 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t649;
    *(uint8_t*)0x7fff001fef96 = t650;
    *(uint8_t*)0x7fff001fef95 = t651;
    *(uint8_t*)0x7fff001fef94 = t652;
    *(uint8_t*)0x7fff001fef93 = t653;
    *(uint8_t*)0x7fff001fef92 = t654;
    *(uint8_t*)0x7fff001fef91 = t655;
    *(uint64_t*)0x7fff001fef90 = v6347;

    // 0x14109e2a3: mov qword ptr [rsi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t656;
    *(uint8_t*)0x7fff001fefb6 = t657;
    *(uint8_t*)0x7fff001fefb5 = t658;
    *(uint8_t*)0x7fff001fefb4 = t659;
    *(uint8_t*)0x7fff001fefb3 = t660;
    *(uint8_t*)0x7fff001fefb2 = t661;
    *(uint8_t*)0x7fff001fefb1 = t662;
    *(uint64_t*)0x7fff001fefb0 = v6459;

    // 0x14109e318: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6610;

    // 0x141049631: push rbp
    *(uint8_t*)0x7fff001fee37 = t663;
    *(uint8_t*)0x7fff001fee36 = t664;
    *(uint8_t*)0x7fff001fee35 = t665;
    *(uint8_t*)0x7fff001fee34 = t666;
    *(uint8_t*)0x7fff001fee33 = t667;
    *(uint8_t*)0x7fff001fee32 = t668;
    *(uint8_t*)0x7fff001fee31 = t669;
    *(uint64_t*)0x7fff001fee30 = v6829;

    // 0x141049640: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6856;

    // 0x141049657: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t670;
    *(uint8_t*)0x7fff001fed06 = t671;
    *(uint8_t*)0x7fff001fed05 = t672;
    *(uint8_t*)0x7fff001fed04 = t673;
    *(uint8_t*)0x7fff001fed03 = t674;
    *(uint8_t*)0x7fff001fed02 = t675;
    *(uint8_t*)0x7fff001fed01 = t676;
    *(uint64_t*)0x7fff001fed00 = v6871;

    // 0x141049672: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec74b3ad641b0d48;

    // 0x14104967b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6903;

    // 0x141049699: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6869;

    // 0x1410496a0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6944;

    // 0x1410496c6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t677;
    *(uint8_t*)0x7fff001fed6e = t678;
    *(uint8_t*)0x7fff001fed6d = t679;
    *(uint8_t*)0x7fff001fed6c = t680;
    *(uint8_t*)0x7fff001fed6b = t681;
    *(uint8_t*)0x7fff001fed6a = t682;
    *(uint8_t*)0x7fff001fed69 = t683;
    *(uint64_t*)0x7fff001fed68 = v6989;

    // 0x1410496d9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x153cbbae7bc61e43;

    // 0x1410496df: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v7025;

    // 0x1410496f0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x153cbbae7bc61e44;

    // 0x1410496f8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t684;
    *(uint8_t*)0x7fff001fedfe = t685;
    *(uint8_t*)0x7fff001fedfd = t686;
    *(uint8_t*)0x7fff001fedfc = t687;
    *(uint8_t*)0x7fff001fedfb = t688;
    *(uint8_t*)0x7fff001fedfa = t689;
    *(uint8_t*)0x7fff001fedf9 = t690;
    *(uint64_t*)0x7fff001fedf8 = v7048;

    // 0x141049701: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t691;
    *(uint8_t*)0x7fff001fecf6 = t692;
    *(uint8_t*)0x7fff001fecf5 = t693;
    *(uint8_t*)0x7fff001fecf4 = t694;
    *(uint8_t*)0x7fff001fecf3 = t695;
    *(uint8_t*)0x7fff001fecf2 = t696;
    *(uint8_t*)0x7fff001fecf1 = t697;
    *(uint64_t*)0x7fff001fecf0 = v7061;

    // 0x141049710: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t698;
    *(uint8_t*)0x7fff001fed4e = t699;
    *(uint8_t*)0x7fff001fed4d = t700;
    *(uint8_t*)0x7fff001fed4c = t701;
    *(uint8_t*)0x7fff001fed4b = t702;
    *(uint8_t*)0x7fff001fed4a = t703;
    *(uint8_t*)0x7fff001fed49 = t704;
    *(uint64_t*)0x7fff001fed48 = v7074;

    // 0x14104971f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v7087;

    // 0x14104972e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t705;
    *(uint8_t*)0x7fff001fece6 = t706;
    *(uint8_t*)0x7fff001fece5 = t707;
    *(uint8_t*)0x7fff001fece4 = t708;
    *(uint8_t*)0x7fff001fece3 = t709;
    *(uint8_t*)0x7fff001fece2 = t710;
    *(uint8_t*)0x7fff001fece1 = t711;
    *(uint64_t*)0x7fff001fece0 = v7100;

    // 0x14104973d: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v7113;

    // 0x14104974c: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v7126;

    // 0x14104975b: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v7139;

    // 0x14104976a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t712;
    *(uint8_t*)0x7fff001fecce = t713;
    *(uint8_t*)0x7fff001feccd = t714;
    *(uint8_t*)0x7fff001feccc = t715;
    *(uint8_t*)0x7fff001feccb = t716;
    *(uint8_t*)0x7fff001fecca = t717;
    *(uint8_t*)0x7fff001fecc9 = t718;
    *(uint64_t*)0x7fff001fecc8 = v7152;

    // 0x14104977d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7169;

    // 0x14104978e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7184;

    // 0x1410497a2: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v7212;

    // 0x1410497b9: mov r9d, edx
    *(bytes<0>*)<sym> = t719;

    // 0x1410497bc: and r9d, r11d
    *(bytes<0>*)<sym> = t720;

    // 0x1410497cd: lea ecx, [rdx + r8]
    *(bytes<0>*)<sym> = t719;

    // 0x1410497d1: and ecx, r11d
    *(bytes<0>*)<sym> = t721;

    // 0x1410497d7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t722;
    *(uint8_t*)0x7fff001fedce = t723;
    *(uint8_t*)0x7fff001fedcd = t724;
    *(uint8_t*)0x7fff001fedcc = t725;
    *(uint8_t*)0x7fff001fedcb = t726;
    *(uint8_t*)0x7fff001fedca = t727;
    *(uint8_t*)0x7fff001fedc9 = t728;
    *(uint64_t*)0x7fff001fedc8 = v7165;

    // 0x1410497df: mov edi, r10d
    *(bytes<0>*)<sym> = t729;

    // 0x1410497e2: and edi, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x1410497e8: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v7266;

    // 0x1410497f3: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7325;

    // 0x1410497f9: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141049804: add r10d, r9d
    *(bytes<0>*)<sym> = t729;

    // 0x141049811: and r14d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x14104981b: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v6819;

    // 0x141049829: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7417;

    // 0x14104982d: add r10d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x141049833: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104983c: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141049921: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v7651;

    // 0x1410499a6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410499af: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v7791;

    // 0x1410499be: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7900;

    // 0x1410499cf: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7941;

    // 0x1410499f0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7996;

    // 0x141049a18: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v8037;

    // 0x141049a29: mov qword ptr [rax + rsi], rcx
    *(uint64_t*)0x7fff001fed20 = v8037;

    // 0x141049a98: mov edx, eax
    *(bytes<0>*)<sym> = t733;

    // 0x141049aa0: and edx, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x141049aaa: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t733;

    // 0x141049aae: and r9d, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x141049ab8: mov r10d, edi
    *(bytes<0>*)<sym> = t736;

    // 0x141049abb: and r10d, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x141049ac6: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141049ad2: add edi, edx
    *(bytes<0>*)<sym> = t736;

    // 0x141049ad7: and r11d, edi
    *(bytes<0>*)<sym> = t738;

    // 0x141049ae5: add eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t739;

    // 0x141049aea: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141049af2: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141049b2e: lea eax, [r12 + rdx]
    *(bytes<0>*)<sym> = t740;

    // 0x141049b35: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t741;
    *(uint8_t*)0x7fff001fed0e = t742;
    *(uint8_t*)0x7fff001fed0d = t743;
    *(uint8_t*)0x7fff001fed0c = t744;
    *(uint8_t*)0x7fff001fed0b = t745;
    *(uint8_t*)0x7fff001fed0a = t746;
    *(uint8_t*)0x7fff001fed09 = t747;
    *(uint64_t*)0x7fff001fed08 = v8384;

    // 0x141049b4a: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v7535;

    // 0x141049b51: and edx, edi
    *(bytes<0>*)<sym> = t748;

    // 0x141049b53: and eax, edi
    *(bytes<0>*)<sym> = t748;

    // 0x141049b6c: shr r14d, 0x12
    *(bytes<0>*)<sym> = t749;

    // 0x141049b73: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141049b79: cmp edx, r10d
    *(bytes<0>*)<sym> = v8453;

    // 0x141049b80: sub r14d, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x141049b83: shl r14d, 0x12
    *(bytes<0>*)<sym> = t751;

    // 0x141049b87: sub eax, r15d
    *(bytes<0>*)<sym> = t752;

    // 0x141049b8a: add r14d, eax
    *(bytes<0>*)<sym> = t753;

    // 0x141049b8d: add r14d, 0x164fe991
    *(bytes<0>*)<sym> = t754;

    // 0x141049bbf: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8621;

    // 0x141049bd6: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v8481;

    // 0x141049bea: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8672;

    // 0x141049c79: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v8828;

    // 0x141049c94: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8855;

    // 0x141049cae: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x69488371033e184b;

    // 0x141049cc0: mov dword ptr [rbp - 0xe0], r10d
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141049cd4: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v8693;

    // 0x141049cfc: mov dword ptr [r9 + rax], edi
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x141049d07: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v8881;

    // 0x141049d1a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe0809e8e32dd94d4;

    // 0x141049d23: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v9027;

    // 0x141049d6a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3fb8ce6d41804292;

    // 0x141049d75: mov dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x141049d8c: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v9132;

    // 0x141049da8: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9170;

    // 0x141049e40: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9332;

    // 0x141049f6a: mov ecx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x141049f76: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v9679;

    // 0x141049faa: mov ecx, edi
    *(bytes<0>*)<sym> = t756;

    // 0x141049fd9: mov ecx, edi
    *(bytes<0>*)<sym> = t757;

    // 0x14104a018: mov ecx, edi
    *(bytes<0>*)<sym> = t758;

    // 0x14104a03e: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t759;
    *(uint8_t*)0x7fff001fed86 = t760;
    *(uint8_t*)0x7fff001fed85 = t761;
    *(uint8_t*)0x7fff001fed84 = t762;
    *(uint8_t*)0x7fff001fed83 = t763;
    *(uint8_t*)0x7fff001fed82 = t764;
    *(uint8_t*)0x7fff001fed81 = t765;
    *(uint64_t*)0x7fff001fed80 = v9917;

    // 0x14104a08f: mov ecx, r15d
    *(bytes<0>*)<sym> = t766;

    // 0x14104a095: mov qword ptr [r10 + r11], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v9283;

    // 0x14104a0ad: cmp r12, rax
    *(bytes<0>*)<sym> = t767;

    // 0x14104a0b8: and eax, ebx
    *(bytes<0>*)<sym> = t768;

    // 0x14104a0bd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t769;
    *(uint8_t*)0x7fff001fee0e = t770;
    *(uint8_t*)0x7fff001fee0d = t771;
    *(uint8_t*)0x7fff001fee0c = t772;
    *(uint8_t*)0x7fff001fee0b = t773;
    *(uint8_t*)0x7fff001fee0a = t774;
    *(uint8_t*)0x7fff001fee09 = t775;
    *(uint64_t*)0x7fff001fee08 = v10056;

    // 0x14104a10d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10152;

    // 0x14104a1a4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10326;

    // 0x14104a1c1: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10371;

    // 0x14104a210: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10464;

    // 0x14104a260: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa3217d912690583a;

    // 0x14104a267: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v10574;

    // 0x14104a27c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10593;

    // 0x14104a2b2: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v10668;

    // 0x14104a30b: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v10771;

    // 0x14104a31f: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t776;
    *(uint8_t*)0x7fff001fed1e = t777;
    *(uint8_t*)0x7fff001fed1d = t778;
    *(uint8_t*)0x7fff001fed1c = t779;
    *(uint8_t*)0x7fff001fed1b = t780;
    *(uint8_t*)0x7fff001fed1a = t781;
    *(uint8_t*)0x7fff001fed19 = t782;
    *(uint64_t*)0x7fff001fed18 = v10686;

    // 0x14104a32a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t783;
    *(uint8_t*)0x7fff001fee26 = t784;
    *(uint8_t*)0x7fff001fee25 = t785;
    *(uint8_t*)0x7fff001fee24 = t786;
    *(uint8_t*)0x7fff001fee23 = t787;
    *(uint8_t*)0x7fff001fee22 = t788;
    *(uint8_t*)0x7fff001fee21 = t789;
    *(uint64_t*)0x7fff001fee20 = v10817;

    // 0x14104a33e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10840;

    // 0x14104a37a: mov ecx, edx
    *(bytes<0>*)<sym> = t790;

    // 0x14104a3ba: mov ecx, edx
    *(bytes<0>*)<sym> = t791;

    // 0x14104a3cc: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11011;

    // 0x14104a3e3: cmp r15, rcx
    *(bytes<0>*)<sym> = t792;

    // 0x14104a3e9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11057;

    // 0x14104a411: mov ecx, edx
    *(bytes<0>*)<sym> = t793;

    // 0x14104a42c: cmp r15, rcx
    *(bytes<0>*)<sym> = t794;

    // 0x14104a444: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v11154;

    // 0x14104a473: mov ecx, edi
    *(bytes<0>*)<sym> = t795;

    // 0x14104a489: mov qword ptr [rcx + r14], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x17;
    *(uint64_t*)0x7fff001ff008 = v11216;

    // 0x14104a4a4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t796;

    // 0x14104a4ab: and r14d, esi
    *(bytes<0>*)<sym> = t797;

    // 0x14104a4cf: mov ecx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x14104a54e: imul edi, esi
    *(bytes<0>*)<sym> = t799;

    // 0x14104a551: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t800;
    *(uint8_t*)0x7fff001fedce = t801;
    *(uint8_t*)0x7fff001fedcd = t802;
    *(uint8_t*)0x7fff001fedcc = t803;
    *(uint8_t*)0x7fff001fedcb = t804;
    *(uint8_t*)0x7fff001fedca = t805;
    *(uint8_t*)0x7fff001fedc9 = t806;
    *(uint64_t*)0x7fff001fedc8 = v11474;

    // 0x14104a555: shl esi, cl
    *(bytes<0>*)<sym> = t807;

    // 0x14104a55a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t808;
    *(uint8_t*)0x7fff001fee26 = t809;
    *(uint8_t*)0x7fff001fee25 = t810;
    *(uint8_t*)0x7fff001fee24 = t811;
    *(uint8_t*)0x7fff001fee23 = t812;
    *(uint8_t*)0x7fff001fee22 = t813;
    *(uint8_t*)0x7fff001fee21 = t814;
    *(uint64_t*)0x7fff001fee20 = v11497;

    // 0x14104a5f3: imul esi, r9d
    *(bytes<0>*)<sym> = t815;

    // 0x14104a5f7: add esi, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x14104a5f9: add esi, 0xcae5ac08
    *(bytes<0>*)<sym> = t817;

    // 0x14104a601: shl edi, 0x1e
    *(bytes<0>*)<sym> = t818;

    // 0x14104a60d: shr esi, cl
    *(bytes<0>*)<sym> = t819;

    // 0x14104a60f: or esi, edi
    *(bytes<0>*)<sym> = t820;

    // 0x14104a6b1: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v11423;

    // 0x14104a6c7: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t821;
    *(uint8_t*)0x7fff001fee46 = t822;
    *(uint8_t*)0x7fff001fee45 = t823;
    *(uint8_t*)0x7fff001fee44 = t824;
    *(uint8_t*)0x7fff001fee43 = t825;
    *(uint8_t*)0x7fff001fee42 = t826;
    *(uint8_t*)0x7fff001fee41 = t827;
    *(uint64_t*)0x7fff001fee40 = v12034;

    // 0x14104a6ca: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t828;
    *(uint8_t*)0x7fff001fee4e = t829;
    *(uint8_t*)0x7fff001fee4d = t830;
    *(uint8_t*)0x7fff001fee4c = t831;
    *(uint8_t*)0x7fff001fee4b = t832;
    *(uint8_t*)0x7fff001fee4a = t833;
    *(uint8_t*)0x7fff001fee49 = t834;
    *(uint64_t*)0x7fff001fee48 = v12024;

    // 0x14104a713: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v12113;

    // 0x14104a744: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v12187;

    // 0x14104a74f: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t835;
    *(uint8_t*)0x7fff001fee76 = t836;
    *(uint8_t*)0x7fff001fee75 = t837;
    *(uint8_t*)0x7fff001fee74 = t838;
    *(uint8_t*)0x7fff001fee73 = t839;
    *(uint8_t*)0x7fff001fee72 = t840;
    *(uint8_t*)0x7fff001fee71 = t841;
    *(uint64_t*)0x7fff001fee70 = v12209;

    // 0x14104a7aa: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t842;
    *(uint8_t*)0x7fff001feece = t843;
    *(uint8_t*)0x7fff001feecd = t844;
    *(uint8_t*)0x7fff001feecc = t845;
    *(uint8_t*)0x7fff001feecb = t846;
    *(uint8_t*)0x7fff001feeca = t847;
    *(uint8_t*)0x7fff001feec9 = t848;
    *(uint64_t*)0x7fff001feec8 = v12305;

    // 0x14104a826: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t849;
    *(uint8_t*)0x7fff001fef2e = t850;
    *(uint8_t*)0x7fff001fef2d = t851;
    *(uint8_t*)0x7fff001fef2c = t852;
    *(uint8_t*)0x7fff001fef2b = t853;
    *(uint8_t*)0x7fff001fef2a = t854;
    *(uint8_t*)0x7fff001fef29 = t855;
    *(uint64_t*)0x7fff001fef28 = v12442;

    // 0x14104a908: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t856;
    *(uint8_t*)0x7fff001fef36 = t857;
    *(uint8_t*)0x7fff001fef35 = t858;
    *(uint8_t*)0x7fff001fef34 = t859;
    *(uint8_t*)0x7fff001fef33 = t860;
    *(uint8_t*)0x7fff001fef32 = t861;
    *(uint8_t*)0x7fff001fef31 = t862;
    *(uint64_t*)0x7fff001fef30 = v12727;

    // 0x14104a99a: mov qword ptr [r10 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12880;

    // 0x14104a9a1: mov qword ptr [r10 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12867;

    // 0x14104aa35: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v13045;

    // 0x14104aab6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t870;
    *(uint8_t*)0x7fff001fefde = t871;
    *(uint8_t*)0x7fff001fefdd = t872;
    *(uint8_t*)0x7fff001fefdc = t873;
    *(uint8_t*)0x7fff001fefdb = t874;
    *(uint8_t*)0x7fff001fefda = t875;
    *(uint8_t*)0x7fff001fefd9 = t876;
    *(uint64_t*)0x7fff001fefd8 = v13176;

    // 0x140415604: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x140415608;

    // 0x14021170a: push r15
    *(uint8_t*)0x7fff001feff7 = t877;
    *(uint8_t*)0x7fff001feff6 = t878;
    *(uint8_t*)0x7fff001feff5 = t879;
    *(uint8_t*)0x7fff001feff4 = t880;
    *(uint8_t*)0x7fff001feff3 = t881;
    *(uint8_t*)0x7fff001feff2 = t882;
    *(uint8_t*)0x7fff001feff1 = t883;
    *(uint64_t*)0x7fff001feff0 = v13463;

    // 0x14021170c: push r14
    *(uint8_t*)0x7fff001fefef = t884;
    *(uint8_t*)0x7fff001fefee = t885;
    *(uint8_t*)0x7fff001fefed = t886;
    *(uint8_t*)0x7fff001fefec = t887;
    *(uint8_t*)0x7fff001fefeb = t888;
    *(uint8_t*)0x7fff001fefea = t889;
    *(uint8_t*)0x7fff001fefe9 = t890;
    *(uint64_t*)0x7fff001fefe8 = v13439;

    // 0x14021170e: push r13
    *(uint8_t*)0x7fff001fefe7 = t891;
    *(uint8_t*)0x7fff001fefe6 = t892;
    *(uint8_t*)0x7fff001fefe5 = t893;
    *(uint8_t*)0x7fff001fefe4 = t894;
    *(uint8_t*)0x7fff001fefe3 = t895;
    *(uint8_t*)0x7fff001fefe2 = t896;
    *(uint8_t*)0x7fff001fefe1 = t897;
    *(uint64_t*)0x7fff001fefe0 = v13461;

    // 0x140211710: push r12
    *(uint64_t*)0x7fff001fefd8 = v13437;

    // 0x140211712: push rsi
    *(uint8_t*)0x7fff001fefd7 = t898;
    *(uint8_t*)0x7fff001fefd6 = t899;
    *(uint8_t*)0x7fff001fefd5 = t900;
    *(uint8_t*)0x7fff001fefd4 = t901;
    *(uint8_t*)0x7fff001fefd3 = t902;
    *(uint8_t*)0x7fff001fefd2 = t903;
    *(uint8_t*)0x7fff001fefd1 = t904;
    *(uint64_t*)0x7fff001fefd0 = v13447;

    // 0x140211713: push rdi
    *(uint8_t*)0x7fff001fefcf = t905;
    *(uint8_t*)0x7fff001fefce = t906;
    *(uint8_t*)0x7fff001fefcd = t907;
    *(uint8_t*)0x7fff001fefcc = t908;
    *(uint8_t*)0x7fff001fefcb = t909;
    *(uint8_t*)0x7fff001fefca = t910;
    *(uint8_t*)0x7fff001fefc9 = t911;
    *(uint64_t*)0x7fff001fefc8 = v13479;

    // 0x140211714: push rbp
    *(uint8_t*)0x7fff001fefc7 = t912;
    *(uint8_t*)0x7fff001fefc6 = t913;
    *(uint8_t*)0x7fff001fefc5 = t914;
    *(uint8_t*)0x7fff001fefc4 = t915;
    *(uint8_t*)0x7fff001fefc3 = t916;
    *(uint8_t*)0x7fff001fefc2 = t917;
    *(uint8_t*)0x7fff001fefc1 = t918;
    *(uint64_t*)0x7fff001fefc0 = v13469;

    // 0x140211715: push rbx
    *(uint8_t*)0x7fff001fefbf = t919;
    *(uint8_t*)0x7fff001fefbe = t920;
    *(uint8_t*)0x7fff001fefbd = t921;
    *(uint8_t*)0x7fff001fefbc = t922;
    *(uint8_t*)0x7fff001fefbb = t923;
    *(uint8_t*)0x7fff001fefba = t924;
    *(uint8_t*)0x7fff001fefb9 = t925;
    *(uint64_t*)0x7fff001fefb8 = v13477;

    // 0x14021173f: cmp qword ptr [r9], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140415610: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x140415615;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t926;
    *(uint8_t*)0x7fff001fee4e = t927;
    *(uint8_t*)0x7fff001fee4d = t928;
    *(uint8_t*)0x7fff001fee4c = t929;
    *(uint8_t*)0x7fff001fee4b = t930;
    *(uint8_t*)0x7fff001fee4a = t931;
    *(uint8_t*)0x7fff001fee49 = t932;
    *(uint64_t*)0x7fff001fee48 = v13630;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t933;
    *(uint8_t*)0x7fff001fee76 = t934;
    *(uint8_t*)0x7fff001fee75 = t935;
    *(uint8_t*)0x7fff001fee74 = t936;
    *(uint8_t*)0x7fff001fee73 = t937;
    *(uint8_t*)0x7fff001fee72 = t938;
    *(uint8_t*)0x7fff001fee71 = t939;
    *(uint64_t*)0x7fff001fee70 = v13433;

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
    *(uint64_t*)0x7fff001fee88 = v13682;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t940;
    *(uint8_t*)0x7fff001fee96 = t941;
    *(uint8_t*)0x7fff001fee95 = t942;
    *(uint8_t*)0x7fff001fee94 = t943;
    *(uint8_t*)0x7fff001fee93 = t944;
    *(uint8_t*)0x7fff001fee92 = t945;
    *(uint8_t*)0x7fff001fee91 = t946;
    *(uint64_t*)0x7fff001fee90 = v13688;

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
    *(uint8_t*)0x7fff001feecf = t947;
    *(uint8_t*)0x7fff001feece = t948;
    *(uint8_t*)0x7fff001feecd = t949;
    *(uint8_t*)0x7fff001feecc = t950;
    *(uint8_t*)0x7fff001feecb = t951;
    *(uint8_t*)0x7fff001feeca = t952;
    *(uint8_t*)0x7fff001feec9 = t953;
    *(uint64_t*)0x7fff001feec8 = v13679;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v13660;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13903;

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
    *(uint64_t*)0x7fff001fee30 = v13917;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13951;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13964;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t954;
    *(uint8_t*)0x7fff001fee26 = t955;
    *(uint8_t*)0x7fff001fee25 = t956;
    *(uint8_t*)0x7fff001fee24 = t957;
    *(uint8_t*)0x7fff001fee23 = t958;
    *(uint8_t*)0x7fff001fee22 = t959;
    *(uint8_t*)0x7fff001fee21 = t960;
    *(uint64_t*)0x7fff001fee20 = v13670;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v14026;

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
    *(uint8_t*)0x7fff001fef2f = t961;
    *(uint8_t*)0x7fff001fef2e = t962;
    *(uint8_t*)0x7fff001fef2d = t963;
    *(uint8_t*)0x7fff001fef2c = t964;
    *(uint8_t*)0x7fff001fef2b = t965;
    *(uint8_t*)0x7fff001fef2a = t966;
    *(uint8_t*)0x7fff001fef29 = t967;
    *(uint64_t*)0x7fff001fef28 = v13457;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v14042;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t968;
    *(uint8_t*)0x7fff001fef3e = t969;
    *(uint8_t*)0x7fff001fef3d = t970;
    *(uint8_t*)0x7fff001fef3c = t971;
    *(uint8_t*)0x7fff001fef3b = t972;
    *(uint8_t*)0x7fff001fef3a = t973;
    *(uint8_t*)0x7fff001fef39 = t974;
    *(uint64_t*)0x7fff001fef38 = v13685;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t975;
    *(uint8_t*)0x7fff001fef46 = t976;
    *(uint8_t*)0x7fff001fef45 = t977;
    *(uint8_t*)0x7fff001fef44 = t978;
    *(uint8_t*)0x7fff001fef43 = t979;
    *(uint8_t*)0x7fff001fef42 = t980;
    *(uint8_t*)0x7fff001fef41 = t981;
    *(uint64_t*)0x7fff001fef40 = v13691;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13465;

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
    *(uint8_t*)0x7fff001fef67 = t982;
    *(uint8_t*)0x7fff001fef66 = t983;
    *(uint8_t*)0x7fff001fef65 = t984;
    *(uint8_t*)0x7fff001fef64 = t985;
    *(uint8_t*)0x7fff001fef63 = t986;
    *(uint8_t*)0x7fff001fef62 = t987;
    *(uint8_t*)0x7fff001fef61 = t988;
    *(uint64_t*)0x7fff001fef60 = v13673;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t989;
    *(uint8_t*)0x7fff001fef6e = t990;
    *(uint8_t*)0x7fff001fef6d = t991;
    *(uint8_t*)0x7fff001fef6c = t992;
    *(uint8_t*)0x7fff001fef6b = t993;
    *(uint8_t*)0x7fff001fef6a = t994;
    *(uint8_t*)0x7fff001fef69 = t995;
    *(uint64_t*)0x7fff001fef68 = v13637;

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
    *(uint8_t*)0x7fff001fef97 = t996;
    *(uint8_t*)0x7fff001fef96 = t997;
    *(uint8_t*)0x7fff001fef95 = t998;
    *(uint8_t*)0x7fff001fef94 = t999;
    *(uint8_t*)0x7fff001fef93 = t1000;
    *(uint8_t*)0x7fff001fef92 = t1001;
    *(uint8_t*)0x7fff001fef91 = t1002;
    *(uint64_t*)0x7fff001fef90 = v14039;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1003;
    *(uint8_t*)0x7fff001fef9e = t1004;
    *(uint8_t*)0x7fff001fef9d = t1005;
    *(uint8_t*)0x7fff001fef9c = t1006;
    *(uint8_t*)0x7fff001fef9b = t1007;
    *(uint8_t*)0x7fff001fef9a = t1008;
    *(uint8_t*)0x7fff001fef99 = t1009;
    *(uint64_t*)0x7fff001fef98 = v13676;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t1010;
    *(uint8_t*)0x7fff001fefb6 = t1011;
    *(uint8_t*)0x7fff001fefb5 = t1012;
    *(uint8_t*)0x7fff001fefb4 = t1013;
    *(uint8_t*)0x7fff001fefb3 = t1014;
    *(uint8_t*)0x7fff001fefb2 = t1015;
    *(uint8_t*)0x7fff001fefb1 = t1016;
    *(uint64_t*)0x7fff001fefb0 = v13483;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041561f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14313;

    // 0x14241093b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14346;

    // 0x14241094c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14367;

    // 0x141f0f2c3: push rbp
    *(uint8_t*)0x7fff001fee37 = t982;
    *(uint8_t*)0x7fff001fee36 = t983;
    *(uint8_t*)0x7fff001fee35 = t984;
    *(uint8_t*)0x7fff001fee34 = t985;
    *(uint8_t*)0x7fff001fee33 = t986;
    *(uint8_t*)0x7fff001fee32 = t987;
    *(uint8_t*)0x7fff001fee31 = t988;
    *(uint64_t*)0x7fff001fee30 = v13673;

    // 0x141f0f2d6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v14428;

    // 0x141f0f2e2: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v14309;

    // 0x141f0f2fe: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v14458;

    // 0x141f0f307: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v14441;

    // 0x141f0f311: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14491;

    // 0x141f0f333: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14511;

    // 0x141f0f33b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v14544;

    // 0x141f0f34b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4afde5aaa77723d;

    // 0x141f0f351: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141f0f363: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4afde5aaa77723e;

    // 0x141f0f369: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14602;

    // 0x141f0f40f: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v14644;

    // 0x141f0f42a: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141f0f44d: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v14780;

    // 0x141f0f469: mov dword ptr [rbp - 0x114], ebx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x141f0f4ab: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0f4b3: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x141f0f4d9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15033;

    // 0x141f0f4f3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd6c7a4d087ef4015;

    // 0x141f0f505: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd6c7a4d087ef4016;

    // 0x141f0f51a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15102;

    // 0x141f0f571: mov ecx, eax
    *(bytes<0>*)<sym> = t1017;

    // 0x141f0f59d: mov ecx, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x141f0f5bf: cmp r14, rax
    *(bytes<0>*)<sym> = t1019;

    // 0x141f0f5d2: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t1020;
    *(uint8_t*)0x7fff001fed76 = t1021;
    *(uint8_t*)0x7fff001fed75 = t1022;
    *(uint8_t*)0x7fff001fed74 = t1023;
    *(uint8_t*)0x7fff001fed73 = t1024;
    *(uint8_t*)0x7fff001fed72 = t1025;
    *(uint8_t*)0x7fff001fed71 = t1026;
    *(uint64_t*)0x7fff001fed70 = v15173;

    // 0x141f0f5fa: mov ecx, eax
    *(bytes<0>*)<sym> = t1027;

    // 0x141f0f609: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t1028;
    *(uint8_t*)0x7fff001fecbe = t1029;
    *(uint8_t*)0x7fff001fecbd = t1030;
    *(uint8_t*)0x7fff001fecbc = t1031;
    *(uint8_t*)0x7fff001fecbb = t1032;
    *(uint8_t*)0x7fff001fecba = t1033;
    *(uint8_t*)0x7fff001fecb9 = t1034;
    *(uint64_t*)0x7fff001fecb8 = v15306;

    // 0x141f0f61a: cmp r11, rax
    *(bytes<0>*)<sym> = t1035;

    // 0x141f0f645: mov ecx, eax
    *(bytes<0>*)<sym> = t1036;

    // 0x141f0f651: mov eax, r15d
    *(bytes<0>*)<sym> = t1037;

    // 0x141f0f66a: cmp r14, rcx
    *(bytes<0>*)<sym> = t1038;

    // 0x141f0f67a: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v15540;

    // 0x141f0f691: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15578;

    // 0x141f0f6da: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15648;

    // 0x141f0f6eb: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v15669;

    // 0x141f0f737: mov qword ptr [rbp - 0x1c0], rsi
    *(uint64_t*)0x7fff001fec70 = v15729;

    // 0x141f0f746: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t1039;
    *(uint8_t*)0x7fff001fec5e = t1040;
    *(uint8_t*)0x7fff001fec5d = t1041;
    *(uint8_t*)0x7fff001fec5c = t1042;
    *(uint8_t*)0x7fff001fec5b = t1043;
    *(uint8_t*)0x7fff001fec5a = t1044;
    *(uint8_t*)0x7fff001fec59 = t1045;
    *(uint64_t*)0x7fff001fec58 = v15744;

    // 0x141f0f750: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x88;
    *(uint8_t*)0x7fff001fecee = 0xc6;
    *(uint8_t*)0x7fff001feced = 0x43;
    *(uint8_t*)0x7fff001fecec = 0x24;
    *(uint8_t*)0x7fff001feceb = 0x4c;
    *(uint8_t*)0x7fff001fecea = 0xf1;
    *(uint8_t*)0x7fff001fece9 = 0x48;
    *(uint64_t*)0x7fff001fece8 = v15759;

    // 0x141f0f75b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t1046;
    *(uint8_t*)0x7fff001fecc6 = t1047;
    *(uint8_t*)0x7fff001fecc5 = t1048;
    *(uint8_t*)0x7fff001fecc4 = t1049;
    *(uint8_t*)0x7fff001fecc3 = t1050;
    *(uint8_t*)0x7fff001fecc2 = t1051;
    *(uint8_t*)0x7fff001fecc1 = t1052;
    *(uint64_t*)0x7fff001fecc0 = v15772;

    // 0x141f0f766: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v15785;

    // 0x141f0f771: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1053;
    *(uint8_t*)0x7fff001fed2e = t1054;
    *(uint8_t*)0x7fff001fed2d = t1055;
    *(uint8_t*)0x7fff001fed2c = t1056;
    *(uint8_t*)0x7fff001fed2b = t1057;
    *(uint8_t*)0x7fff001fed2a = t1058;
    *(uint8_t*)0x7fff001fed29 = t1059;
    *(uint64_t*)0x7fff001fed28 = v15798;

    // 0x141f0f77f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1060;
    *(uint8_t*)0x7fff001fed4e = t1061;
    *(uint8_t*)0x7fff001fed4d = t1062;
    *(uint8_t*)0x7fff001fed4c = t1063;
    *(uint8_t*)0x7fff001fed4b = t1064;
    *(uint8_t*)0x7fff001fed4a = t1065;
    *(uint8_t*)0x7fff001fed49 = t1066;
    *(uint64_t*)0x7fff001fed48 = v15811;

    // 0x141f0f794: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t1067;
    *(uint8_t*)0x7fff001fec8e = t1068;
    *(uint8_t*)0x7fff001fec8d = t1069;
    *(uint8_t*)0x7fff001fec8c = t1070;
    *(uint8_t*)0x7fff001fec8b = t1071;
    *(uint8_t*)0x7fff001fec8a = t1072;
    *(uint8_t*)0x7fff001fec89 = t1073;
    *(uint64_t*)0x7fff001fec88 = v15826;

    // 0x141f0f7a2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t1074;
    *(uint8_t*)0x7fff001fed5e = t1075;
    *(uint8_t*)0x7fff001fed5d = t1076;
    *(uint8_t*)0x7fff001fed5c = t1077;
    *(uint8_t*)0x7fff001fed5b = t1078;
    *(uint8_t*)0x7fff001fed5a = t1079;
    *(uint8_t*)0x7fff001fed59 = t1080;
    *(uint64_t*)0x7fff001fed58 = v15839;

    // 0x141f0f7b0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t1081;
    *(uint8_t*)0x7fff001fec86 = t1082;
    *(uint8_t*)0x7fff001fec85 = t1083;
    *(uint8_t*)0x7fff001fec84 = t1084;
    *(uint8_t*)0x7fff001fec83 = t1085;
    *(uint8_t*)0x7fff001fec82 = t1086;
    *(uint8_t*)0x7fff001fec81 = t1087;
    *(uint64_t*)0x7fff001fec80 = v15852;

    // 0x141f0f7be: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15865;

    // 0x141f0f7cc: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15878;

    // 0x141f0f7da: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1088;
    *(uint8_t*)0x7fff001fedee = t1089;
    *(uint8_t*)0x7fff001feded = t1090;
    *(uint8_t*)0x7fff001fedec = t1091;
    *(uint8_t*)0x7fff001fedeb = t1092;
    *(uint8_t*)0x7fff001fedea = t1093;
    *(uint8_t*)0x7fff001fede9 = t1094;
    *(uint64_t*)0x7fff001fede8 = v15891;

    // 0x141f0f7e5: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v15904;

    // 0x141f0f7f3: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v15917;

    // 0x141f0f7fe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15930;

    // 0x141f0f810: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v15945;

    // 0x141f0f848: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v15991;

    // 0x141f0f865: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v15574;

    // 0x141f0f880: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fec30 = v15945;

    // 0x141f0f8dc: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v16158;

    // 0x141f0f908: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v15824;

    // 0x141f0f919: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v16250;

    // 0x141f0f94e: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v16325;

    // 0x141f0f994: mov qword ptr [rdx + rcx], r10
    *(uint64_t*)0x7fff001fec30 = v16325;

    // 0x141f0fa96: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v16689;

    // 0x141f0fab2: movdqu xmmword ptr [rdx + r10], xmm1
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x0;

    // 0x141f0fad9: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v16782;

    // 0x141f0faff: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v16829;

    // 0x141f0fb09: mov dword ptr [r8 + r11], ecx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x141f0fb83: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v16983;

    // 0x141f0fbb7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v17035;

    // 0x141f0fbbf: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17053;

    // 0x141f0fbd6: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v16922;

    // 0x141f0fc09: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v17024;

    // 0x141f0fc1c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1a1435ebf269881;

    // 0x141f0fc23: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17173;

    // 0x141f0fc2a: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f0fc6c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v17252;

    // 0x141f0fc7d: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17272;

    // 0x141f0fdde: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x92;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xd5;
    *(uint8_t*)0x7fff001fed7b = 0x54;
    *(uint8_t*)0x7fff001fed7a = 0xd;
    *(uint8_t*)0x7fff001fed79 = 0xd1;
    *(uint64_t*)0x7fff001fed78 = v17695;

    // 0x141f0fdff: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v17378;

    // 0x141f0fe2a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x21;
    *(uint8_t*)0x7fff001fecc9 = 0x17;
    *(uint64_t*)0x7fff001fecc8 = v17783;

    // 0x141f0fec9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17958;

    // 0x141f0ff65: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v18131;

    // 0x141f0ffad: mov qword ptr [rax + r11], rcx
    *(uint64_t*)0x7fff001fec30 = v18206;

    // 0x141f0ffc5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x77ce3ac3dc21df73;

    // 0x141f0ffd3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18251;

    // 0x141f0ffe2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18271;

    // 0x141f10003: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18315;

    // 0x141f10024: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf1;
    *(uint64_t*)0x7fff001fedb0 = v18343;

    // 0x141f100d8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xa9;
    *(uint8_t*)0x7fff001fecd6 = 0xec;
    *(uint8_t*)0x7fff001fecd5 = 0x5d;
    *(uint8_t*)0x7fff001fecd4 = 0xc2;
    *(uint8_t*)0x7fff001fecd3 = 0x70;
    *(uint8_t*)0x7fff001fecd2 = 0xf;
    *(uint8_t*)0x7fff001fecd1 = 0x60;
    *(uint64_t*)0x7fff001fecd0 = v18527;

    // 0x141f10120: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0xdd;
    *(uint8_t*)0x7fff001fed8d = 0x1c;
    *(uint8_t*)0x7fff001fed8c = 0x10;
    *(uint8_t*)0x7fff001fed8b = 0x9d;
    *(uint8_t*)0x7fff001fed8a = 0x29;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v18611;

    // 0x141f1013e: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x58;
    *(uint8_t*)0x7fff001fecde = 0x7d;
    *(uint8_t*)0x7fff001fecdd = 0x70;
    *(uint8_t*)0x7fff001fecdc = 0x4d;
    *(uint8_t*)0x7fff001fecdb = 0x83;
    *(uint8_t*)0x7fff001fecda = 0xfb;
    *(uint8_t*)0x7fff001fecd9 = 0x1d;
    *(uint64_t*)0x7fff001fecd8 = v18649;

    // 0x141f10194: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18758;

    // 0x141f101f2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x10;
    *(uint8_t*)0x7fff001fed86 = 0x4;
    *(uint8_t*)0x7fff001fed85 = 0xb1;
    *(uint8_t*)0x7fff001fed84 = 0x35;
    *(uint8_t*)0x7fff001fed83 = 0xa5;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0x72;
    *(uint64_t*)0x7fff001fed80 = v18877;

    // 0x141f10267: mov ecx, r8d
    *(bytes<0>*)<sym> = t1095;

    // 0x141f1027b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1096;
    *(uint8_t*)0x7fff001fed6e = t1097;
    *(uint8_t*)0x7fff001fed6d = t1098;
    *(uint8_t*)0x7fff001fed6c = t1099;
    *(uint8_t*)0x7fff001fed6b = t1100;
    *(uint8_t*)0x7fff001fed6a = t1101;
    *(uint8_t*)0x7fff001fed69 = t1102;
    *(uint64_t*)0x7fff001fed68 = v19028;

    // 0x141f102ff: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v19201;

    // 0x141f10349: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v19258;

    // 0x141f1039c: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19087;

    // 0x141f103b7: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t1103;
    *(uint8_t*)0x7fff001fed36 = t1104;
    *(uint8_t*)0x7fff001fed35 = t1105;
    *(uint8_t*)0x7fff001fed34 = t1106;
    *(uint8_t*)0x7fff001fed33 = t1107;
    *(uint8_t*)0x7fff001fed32 = t1108;
    *(uint8_t*)0x7fff001fed31 = t1109;
    *(uint64_t*)0x7fff001fed30 = v19441;

    // 0x141f103cc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19464;

    // 0x141f103e2: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v19494;

    // 0x141f1041c: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v19577;

    // 0x141f10429: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v19597;

    // 0x141f10430: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v18929;

    // 0x141f1043b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t1110;
    *(uint8_t*)0x7fff001fed2e = t1111;
    *(uint8_t*)0x7fff001fed2d = t1112;
    *(uint8_t*)0x7fff001fed2c = t1113;
    *(uint8_t*)0x7fff001fed2b = t1114;
    *(uint8_t*)0x7fff001fed2a = t1115;
    *(uint8_t*)0x7fff001fed29 = t1116;
    *(uint64_t*)0x7fff001fed28 = v19632;

    // 0x141f1052d: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141f1055a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x7;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v19916;

    // 0x141f1056d: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfffffd00;

    // 0x141f1058b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v20004;

    // 0x141f10599: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f105a0: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f105fe: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1117;
    *(uint8_t*)0x7fff001fed4e = t1118;
    *(uint8_t*)0x7fff001fed4d = t1119;
    *(uint8_t*)0x7fff001fed4c = t1120;
    *(uint8_t*)0x7fff001fed4b = t1121;
    *(uint8_t*)0x7fff001fed4a = t1122;
    *(uint8_t*)0x7fff001fed49 = t1123;
    *(uint64_t*)0x7fff001fed48 = v20167;

    // 0x141f10632: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f10640: cmp r8, rdx
    *(bytes<0>*)<sym> = v20214;

    // 0x141f10734: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20561;

    // 0x141f10750: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t1124;
    *(uint8_t*)0x7fff001fedc6 = t1125;
    *(uint8_t*)0x7fff001fedc5 = t1126;
    *(uint8_t*)0x7fff001fedc4 = t1127;
    *(uint8_t*)0x7fff001fedc3 = t1128;
    *(uint8_t*)0x7fff001fedc2 = t1129;
    *(uint8_t*)0x7fff001fedc1 = t1130;
    *(uint64_t*)0x7fff001fedc0 = v20596;

    // 0x141f107d2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20736;

    // 0x141f1083e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v20800;

    // 0x141f1086e: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v20953;

    // 0x141f10875: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v20972;

    // 0x141f10894: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x21;
    *(uint8_t*)0x7fff001fec31 = 0x17;
    *(uint64_t*)0x7fff001fec30 = v20995;

    // 0x141f10973: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141f10999: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xfff80010;

    // 0x141f109a7: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0x1b;
    *(uint8_t*)0x7fff001fee45 = 0xcc;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v21342;

    // 0x141f109b2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1131;
    *(uint8_t*)0x7fff001fee4e = t1132;
    *(uint8_t*)0x7fff001fee4d = t1133;
    *(uint8_t*)0x7fff001fee4c = t1134;
    *(uint8_t*)0x7fff001fee4b = t1135;
    *(uint8_t*)0x7fff001fee4a = t1136;
    *(uint8_t*)0x7fff001fee49 = t1137;
    *(uint64_t*)0x7fff001fee48 = v21355;

    // 0x141f109be: mov qword ptr [r12 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v21368;

    // 0x141f109c7: mov qword ptr [r12 + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21381;

    // 0x141f109d3: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1138;
    *(uint8_t*)0x7fff001fee76 = t1139;
    *(uint8_t*)0x7fff001fee75 = t1140;
    *(uint8_t*)0x7fff001fee74 = t1141;
    *(uint8_t*)0x7fff001fee73 = t1142;
    *(uint8_t*)0x7fff001fee72 = t1143;
    *(uint8_t*)0x7fff001fee71 = t1144;
    *(uint64_t*)0x7fff001fee70 = v21394;

    // 0x141f109df: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v21407;

    // 0x141f109eb: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t1145;
    *(uint8_t*)0x7fff001feece = t1146;
    *(uint8_t*)0x7fff001feecd = t1147;
    *(uint8_t*)0x7fff001feecc = t1148;
    *(uint8_t*)0x7fff001feecb = t1149;
    *(uint8_t*)0x7fff001feeca = t1150;
    *(uint8_t*)0x7fff001feec9 = t1151;
    *(uint64_t*)0x7fff001feec8 = v21420;

    // 0x141f109f3: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t1152;
    *(uint8_t*)0x7fff001fef2e = t1153;
    *(uint8_t*)0x7fff001fef2d = t1154;
    *(uint8_t*)0x7fff001fef2c = t1155;
    *(uint8_t*)0x7fff001fef2b = t1156;
    *(uint8_t*)0x7fff001fef2a = t1157;
    *(uint8_t*)0x7fff001fef29 = t1158;
    *(uint64_t*)0x7fff001fef28 = v20413;

    // 0x141f10a02: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21444;

    // 0x141f10a0e: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1159;
    *(uint8_t*)0x7fff001fef96 = t1160;
    *(uint8_t*)0x7fff001fef95 = t1161;
    *(uint8_t*)0x7fff001fef94 = t1162;
    *(uint8_t*)0x7fff001fef93 = t1163;
    *(uint8_t*)0x7fff001fef92 = t1164;
    *(uint8_t*)0x7fff001fef91 = t1165;
    *(uint64_t*)0x7fff001fef90 = v21457;

    // 0x141f10a19: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x141f10a5e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1166;
    *(uint8_t*)0x7fff001fedee = t1167;
    *(uint8_t*)0x7fff001feded = t1168;
    *(uint8_t*)0x7fff001fedec = t1169;
    *(uint8_t*)0x7fff001fedeb = t1170;
    *(uint8_t*)0x7fff001fedea = t1171;
    *(uint8_t*)0x7fff001fede9 = t1172;
    *(uint64_t*)0x7fff001fede8 = v21571;

    // 0x141f10a92: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1173;
    *(uint8_t*)0x7fff001fef9e = t1174;
    *(uint8_t*)0x7fff001fef9d = t1175;
    *(uint8_t*)0x7fff001fef9c = t1176;
    *(uint8_t*)0x7fff001fef9b = t1177;
    *(uint8_t*)0x7fff001fef9a = t1178;
    *(uint8_t*)0x7fff001fef99 = t1179;
    *(uint64_t*)0x7fff001fef98 = v21620;

    // 0x141f10b0d: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v21770;

    // 0x141f10b1f: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v21799;

    // 0x141f10b31: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1180;
    *(uint8_t*)0x7fff001fefb6 = t1181;
    *(uint8_t*)0x7fff001fefb5 = t1182;
    *(uint8_t*)0x7fff001fefb4 = t1183;
    *(uint8_t*)0x7fff001fefb3 = t1184;
    *(uint8_t*)0x7fff001fefb2 = t1185;
    *(uint8_t*)0x7fff001fefb1 = t1186;
    *(uint64_t*)0x7fff001fefb0 = v21828;

    // 0x141f10b4e: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21859;

    // 0x141f10b56: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v21851;

    // 0x141f10bf4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf2;
    *(uint8_t*)0x7fff001fefde = 0xe4;
    *(uint8_t*)0x7fff001fefdd = 0xe9;
    *(uint8_t*)0x7fff001fefdc = 0xc9;
    *(uint8_t*)0x7fff001fefdb = 0x1d;
    *(uint8_t*)0x7fff001fefda = 0xb;
    *(uint8_t*)0x7fff001fefd9 = 0x34;
    *(uint64_t*)0x7fff001fefd8 = v22017;

    // 0x14190075d: push rbp
    *(uint8_t*)0x7fff001fee37 = t1187;
    *(uint8_t*)0x7fff001fee36 = t1188;
    *(uint8_t*)0x7fff001fee35 = t1189;
    *(uint8_t*)0x7fff001fee34 = t1190;
    *(uint8_t*)0x7fff001fee33 = t1191;
    *(uint8_t*)0x7fff001fee32 = t1192;
    *(uint8_t*)0x7fff001fee31 = t1193;
    *(uint64_t*)0x7fff001fee30 = v22262;

    // 0x1419007b1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xe5;
    *(uint8_t*)0x7fff001fedee = 0x5f;
    *(uint8_t*)0x7fff001feded = 0x75;
    *(uint8_t*)0x7fff001fedec = 0xac;
    *(uint8_t*)0x7fff001fedeb = 0x67;
    *(uint8_t*)0x7fff001fedea = 0x85;
    *(uint8_t*)0x7fff001fede9 = 0x50;
    *(uint64_t*)0x7fff001fede8 = v22328;

    // 0x1419007c1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xbd08e54ba42dfe4;

    // 0x1419007ca: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22366;

    // 0x1419007da: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x59de2d8aaf3185e8;

    // 0x1419007e0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22398;

    // 0x1419007f0: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x59de2d8aaf3185e7;

    // 0x1419007f6: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22428;

    // 0x14190081d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x1a;
    *(uint8_t*)0x7fff001fedfe = 0xa1;
    *(uint8_t*)0x7fff001fedfd = 0xa;
    *(uint8_t*)0x7fff001fedfc = 0x52;
    *(uint8_t*)0x7fff001fedfb = 0x98;
    *(uint8_t*)0x7fff001fedfa = 0x9a;
    *(uint8_t*)0x7fff001fedf9 = 0x9b;
    *(uint64_t*)0x7fff001fedf8 = v22466;

    // 0x141900825: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xe6;
    *(uint8_t*)0x7fff001fed0e = 0x1b;
    *(uint8_t*)0x7fff001fed0d = 0xcc;
    *(uint8_t*)0x7fff001fed0c = 0x4a;
    *(uint8_t*)0x7fff001fed0b = 0xce;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xe;
    *(uint64_t*)0x7fff001fed08 = v22487;

    // 0x141900831: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t1194;
    *(uint8_t*)0x7fff001fed66 = t1195;
    *(uint8_t*)0x7fff001fed65 = t1196;
    *(uint8_t*)0x7fff001fed64 = t1197;
    *(uint8_t*)0x7fff001fed63 = t1198;
    *(uint8_t*)0x7fff001fed62 = t1199;
    *(uint8_t*)0x7fff001fed61 = t1200;
    *(uint64_t*)0x7fff001fed60 = v22500;

    // 0x14190083d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t1201;
    *(uint8_t*)0x7fff001fed96 = t1202;
    *(uint8_t*)0x7fff001fed95 = t1203;
    *(uint8_t*)0x7fff001fed94 = t1204;
    *(uint8_t*)0x7fff001fed93 = t1205;
    *(uint8_t*)0x7fff001fed92 = t1206;
    *(uint8_t*)0x7fff001fed91 = t1207;
    *(uint64_t*)0x7fff001fed90 = v22513;

    // 0x141900849: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x60;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x4;
    *(uint64_t*)0x7fff001fec98 = v22526;

    // 0x141900858: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t1208;
    *(uint8_t*)0x7fff001fec8e = t1209;
    *(uint8_t*)0x7fff001fec8d = t1210;
    *(uint8_t*)0x7fff001fec8c = t1211;
    *(uint8_t*)0x7fff001fec8b = t1212;
    *(uint8_t*)0x7fff001fec8a = t1213;
    *(uint8_t*)0x7fff001fec89 = t1214;
    *(uint64_t*)0x7fff001fec88 = v22539;

    // 0x141900867: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v22552;

    // 0x141900876: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t1215;
    *(uint8_t*)0x7fff001fed16 = t1216;
    *(uint8_t*)0x7fff001fed15 = t1217;
    *(uint8_t*)0x7fff001fed14 = t1218;
    *(uint8_t*)0x7fff001fed13 = t1219;
    *(uint8_t*)0x7fff001fed12 = t1220;
    *(uint8_t*)0x7fff001fed11 = t1221;
    *(uint64_t*)0x7fff001fed10 = v22565;

    // 0x141900885: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v22578;

    // 0x14190088c: mov r10d, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t1222;

    // 0x14190089c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22594;

    // 0x1419008ab: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t1223;
    *(uint8_t*)0x7fff001fec66 = t1224;
    *(uint8_t*)0x7fff001fec65 = t1225;
    *(uint8_t*)0x7fff001fec64 = t1226;
    *(uint8_t*)0x7fff001fec63 = t1227;
    *(uint8_t*)0x7fff001fec62 = t1228;
    *(uint8_t*)0x7fff001fec61 = t1229;
    *(uint64_t*)0x7fff001fec60 = v22607;

    // 0x1419008ba: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t1230;
    *(uint8_t*)0x7fff001fed5e = t1231;
    *(uint8_t*)0x7fff001fed5d = t1232;
    *(uint8_t*)0x7fff001fed5c = t1233;
    *(uint8_t*)0x7fff001fed5b = t1234;
    *(uint8_t*)0x7fff001fed5a = t1235;
    *(uint8_t*)0x7fff001fed59 = t1236;
    *(uint64_t*)0x7fff001fed58 = v22620;

    // 0x1419008c9: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t1237;
    *(uint8_t*)0x7fff001fec5e = t1238;
    *(uint8_t*)0x7fff001fec5d = t1239;
    *(uint8_t*)0x7fff001fec5c = t1240;
    *(uint8_t*)0x7fff001fec5b = t1241;
    *(uint8_t*)0x7fff001fec5a = t1242;
    *(uint8_t*)0x7fff001fec59 = t1243;
    *(uint64_t*)0x7fff001fec58 = v22633;

    // 0x1419008d8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1244;
    *(uint8_t*)0x7fff001fed56 = t1245;
    *(uint8_t*)0x7fff001fed55 = t1246;
    *(uint8_t*)0x7fff001fed54 = t1247;
    *(uint8_t*)0x7fff001fed53 = t1248;
    *(uint8_t*)0x7fff001fed52 = t1249;
    *(uint8_t*)0x7fff001fed51 = t1250;
    *(uint64_t*)0x7fff001fed50 = v22646;

    // 0x141900918: movups xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x14190092d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfc;
    *(uint64_t*)0x7fff001fee10 = v22316;

    // 0x141900948: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22454;

    // 0x14190096e: mov word ptr [r9 + r8], bx
    *(uint8_t*)0x7fff001fec41 = 0x47;
    *(uint16_t*)0x7fff001fec40 = 0x479c;

    // 0x141900986: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22856;

    // 0x141900991: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v22813;

    // 0x1419009a9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xfd;
    *(uint64_t*)0x7fff001fee00 = v22889;

    // 0x1419009e6: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xf2;
    *(uint8_t*)0x7fff001fede6 = 0xe4;
    *(uint8_t*)0x7fff001fede5 = 0xe9;
    *(uint8_t*)0x7fff001fede4 = 0xc9;
    *(uint8_t*)0x7fff001fede3 = 0x1d;
    *(uint8_t*)0x7fff001fede2 = 0xb;
    *(uint8_t*)0x7fff001fede1 = 0x34;
    *(uint64_t*)0x7fff001fede0 = v22293;

    // 0x1419009f4: imul eax, r10d
    *(bytes<0>*)<sym> = t1251;

    // 0x1419009fa: shr ecx, 0x18
    *(bytes<0>*)<sym> = t1252;

    // 0x141900a0b: shr esi, 0xc
    *(bytes<0>*)<sym> = t1253;

    // 0x141900a16: and r15d, edx
    *(bytes<0>*)<sym> = t1254;

    // 0x141900a19: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xee;
    *(uint64_t*)0x7fff001fec68 = v21340;

    // 0x141900a23: and r12d, edx
    *(bytes<0>*)<sym> = t1255;

    // 0x141900a26: add eax, r11d
    *(bytes<0>*)<sym> = t1256;

    // 0x141900a29: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x47;
    *(uint64_t*)0x7fff001fed68 = v23052;

    // 0x141900a30: and eax, edx
    *(bytes<0>*)<sym> = t1257;

    // 0x141900a34: cmp r12w, ax
    *(bytes<0>*)<sym> = t1258;

    // 0x141900a3b: add r14d, ebx
    *(bytes<0>*)<sym> = t1259;

    // 0x141900a3e: add esi, r14d
    *(bytes<0>*)<sym> = t1260;

    // 0x141900a44: and r12d, edx
    *(bytes<0>*)<sym> = t1261;

    // 0x141900a47: cmp r15w, r12w
    *(bytes<0>*)<sym> = t1262;

    // 0x141900a4f: test r14d, 0xfff
    *(bytes<0>*)<sym> = t1263;

    // 0x141900a62: shl esi, 0xc
    *(bytes<0>*)<sym> = t1264;

    // 0x141900a65: or esi, eax
    *(bytes<0>*)<sym> = t1265;

    // 0x141900a67: movzx eax, bl
    *(bytes<0>*)<sym> = t1266;
    *(bytes<0>*)<sym> = t1267;

    // 0x141900a6a: shl eax, 0x18
    *(bytes<0>*)<sym> = t1268;

    // 0x141900a6d: and esi, 0xffffff
    *(bytes<0>*)<sym> = t1269;

    // 0x141900a73: or esi, eax
    *(bytes<0>*)<sym> = t1270;

    // 0x141900a75: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t1271;

    // 0x141900aab: mov ecx, eax
    *(bytes<0>*)<sym> = t1272;

    // 0x141900ae3: mov ecx, eax
    *(bytes<0>*)<sym> = t1273;
```
