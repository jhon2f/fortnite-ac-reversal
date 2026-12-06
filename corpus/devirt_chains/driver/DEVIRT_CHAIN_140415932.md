# Devirtualized pseudocode — chain driver_140415932

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140415932` |
| seed | `0x93e80324ebb2da4c` |
| insns_emulated | `4000` |
| expected_insns | `2951` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1425bfa13` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3471 |
| raw mem_writes | 3812 |
| stmts after lifting | 7283 |
| constant-only writes before fold | 4676 |
| constant-only writes after fold  | 4676 |
| byte-stores coalesced | 416 |
| stmts killed by DCE | 3811 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfffffffffffffd00
   rdx = 0x888cbd57a6a9b9
   r12 = 0xa66fcb557857fa05
   r13 = 0x1
   rsp = 0x7fff001febe8
   rip = 0x1425bfa17
```

## CSE common sub-expressions

```
    t1 = (v3001 - v3003)
    t2 = (v5158 ^ v5156)
    t3 = (v5160 * v5156)
    t4 = (v5171 >> 0x3c)
    t5 = (v5180 >> 0x20)
    t6 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
    t7 = (v5198 ^ v5196)
    t8 = (v5200 * v5196)
    t9 = (v5211 >> 0x3c)
   t10 = (v5220 >> 0x20)
   t11 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
   t12 = (v5189 ^ v5167)
   t13 = (v5236 * v5156)
   t14 = (v5229 ^ v5207)
   t15 = (v5247 * v5196)
   t16 = (v5243 ^ v5254)
   t17 = (v5265 ^ v5258)
   t18 = (v5276 ^ v5274)
   t19 = (v5278 * v5274)
   t20 = (v5289 >> 0x3c)
   t21 = (v5298 >> 0x20)
   t22 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
   t23 = (v5307 ^ v5285)
   t24 = (v5314 * v5274)
   t25 = (v5321 ^ v5254)
   t26 = (v5332 ^ v5325)
   t27 = (v5343 ^ v5341)
   t28 = (v5345 * v5341)
   t29 = (v5356 >> 0x3c)
   t30 = (v5365 >> 0x20)
   t31 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
   t32 = (v5334 | v5267)
   t33 = (v5374 ^ v5352)
   t34 = (v5388 * v5341)
   t35 = (v5395 ^ v5254)
   t36 = (v5406 ^ v5399)
   t37 = (v5408 | v5381)
   t38 = concat(0x0, ((v5458 == 1) ? 0x1 : 0x0))
   t39 = (v5473 ^ v5471)
   t40 = (v5475 * v5471)
   t41 = (v5486 >> 0x3c)
   t42 = (v5495 >> 0x20)
   t43 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t44 = (v5504 ^ v5482)
   t45 = (v5511 * v5471)
   t46 = (v5518 ^ v5254)
   t47 = (v5558 + v5550)
   t48 = (v5630 >> 0x28)
   t49 = zext<?>(v5641)
   t50 = zext<?>(v5644)
   t51 = (0xffffffffffffffff + v5152)
   t52 = (v5652 & v5654)
   t53 = concat(0x0, ((v5676 == 0) ? 0x1 : 0x0))
   t54 = zext<?>(v5680)
   t55 = (v5689 & v5654)
   t56 = zext<?>(v5706)
   t57 = zext<?>(v5715)
   t58 = (v5716 << 0x28)
   t59 = (v5724 | v5691)
   t60 = (v5738 * v5731)
   t61 = (v5731 - v5744)
   t62 = (v5740 - v5744)
   t63 = (v5824 >> 0xc)
   t64 = (v5833 * v5826)
   t65 = (v5841 - v5839)
   t66 = (v5835 - v5839)
   t67 = (v5947 * v5826)
   t68 = (v5826 - v5152)
   t69 = (v5949 - v5152)
   t70 = (v6099 - v6045)
   t71 = (v6109 + v6101)
   t72 = (v6441 - v6454)
   t73 = (v6450 - v6454)
   t74 = (v6523 + v5522)
   t75 = (0x48 + v6751)
   t76 = (v6766 & v6768)
   t77 = (v6777 >> 0x23)
   t78 = (v6751 & v6768)
   t79 = zext<?>(v6823)
   t80 = zext<?>(v6826)
   t81 = (v6827 << 0x23)
   t82 = (v6835 | v6770)
   t83 = (v6925 - v6842)
   t84 = concat(extract<63:8>(v5885), 0x1)
   t85 = concat(extract<63:8>(v6842), 0x0)
   t86 = concat(extract<63:8>(v6842), 0x1)
   t87 = (0x50 + v9074)
   t88 = (v9076 & v9078)
   t89 = (v9087 >> 0x29)
   t90 = (v9107 & v9078)
   t91 = zext<?>(v9137)
   t92 = zext<?>(v9140)
   t93 = (v9141 << 0x29)
   t94 = (v9191 | v9080)
   t95 = (v9367 - v9198)
   t96 = (v9487 + v9483)
   t97 = (0x40 + v9109)
   t98 = (v9536 & v9538)
   t99 = zext<?>(v9559)
  t100 = zext<?>(v9562)
  t101 = (v9563 << 0x23)
  t102 = (v9571 | v9540)
  t103 = (v9867 - v9578)
  t104 = (0x38 + v9109)
  t105 = (v9928 & v9538)
  t106 = zext<?>(v9945)
  t107 = zext<?>(v9948)
  t108 = (v9924 + v9578)
  t109 = (v9949 << 0x23)
  t110 = (v9930 - v9957)
  t111 = (v9972 + v9965)
  t112 = (v9992 - v9957)
  t113 = (v12961 - v12909)
  t114 = (v12975 + v12963)
  t115 = (v12963 - v13003)
  t116 = (v13018 + v13010)
  t117 = (v12983 - v13030)
  t118 = (v12993 - v13030)
  t119 = (v13030 + v12954)
  t120 = (v13003 - v13050)
  t121 = (v13064 + v13058)
  t122 = (v13118 + v13110)
  t123 = (v13050 + v12971)
  t124 = (0x108 + v13184)
  t125 = (v13186 & v13188)
  t126 = zext<?>(v13207)
  t127 = (v13208 << 0x23)
  t128 = (v13190 + v13227)
  t129 = (v13235 + v13216)
  t130 = (v13243 - v13177)
  t131 = zext<?>(v15530)
  t132 = zext<?>(v15535)
  t133 = (0xffffffffffffffff + v15543)
  t134 = (v15547 & v15549)
  t135 = concat(0x0, ((v15571 == 0) ? 0x1 : 0x0))
  t136 = zext<?>(v15575)
  t137 = zext<?>(v15594)
  t138 = zext<?>(v15603)
  t139 = (v15604 << 0x23)
  t140 = (v15612 | v15584)
  t141 = (v15650 - v15638)
  t142 = (v15665 + v15657)
  t143 = (v15681 - v15638)
  t144 = (v15733 - v15638)
  t145 = -(v15638)
  t146 = zext<?>(v15845)
  t147 = zext<?>(v15848)
  t148 = (v15545 & v15856)
  t149 = concat(0x0, ((v15878 == 0) ? 0x1 : 0x0))
  t150 = zext<?>(v15882)
  t151 = zext<?>(v15901)
  t152 = zext<?>(v15910)
  t153 = (v15891 - v15638)
  t154 = (v15911 << 0x29)
  t155 = (v15927 + v15929)
  t156 = (v16045 >> 0x34)
  t157 = (v16054 - v16056)
  t158 = (v16056 + v16066)
  t159 = -(v16070)
  t160 = (v16090 - v16070)
  t161 = (v16117 >> 0x22)
  t162 = (v16119 - v16070)
  t163 = -(v16194)
  t164 = (v16533 - v16524)
  t165 = (v16586 + v16524)
  t166 = (v16047 - v16609)
  t167 = (v16623 * v16609)
  t168 = (v16625 - v16619)
  t169 = (v16641 + v16609)
  t170 = -(v16641)
  t171 = (v16651 - v16609)
  t172 = (v16663 + v16119)
  t173 = (v16531 & v16847)
  t174 = (v16823 & v16847)
  t175 = (v16812 >> 0x29)
  t176 = zext<?>(v16879)
  t177 = zext<?>(v16895)
  t178 = zext<?>(v16919)
  t179 = (v16920 << 0x29)
  t180 = (v16959 - v16843)
  t181 = (v16835 - v16843)
  t182 = (v17866 - v17822)
  t183 = (v19925 ^ v19923)
  t184 = (v19927 * v19923)
  t185 = (v19938 >> 0x3c)
  t186 = (v19947 >> 0x20)
  t187 = (v19949 >> (zext<64>(extract<7:0>(v19940)) & 0x3f))
  t188 = (v19965 ^ v19963)
  t189 = (v19969 * v19963)
  t190 = (v19980 >> 0x3c)
  t191 = (v19989 >> 0x20)
  t192 = (v19991 >> (zext<64>(extract<7:0>(v19982)) & 0x3f))
  t193 = (v19956 ^ v19934)
  t194 = (v20005 * v19923)
  t195 = (v19998 ^ v19976)
  t196 = (v20016 * v19963)
  t197 = (v20029 ^ v20027)
  t198 = (v20031 * v20027)
  t199 = (v20042 >> 0x3c)
  t200 = (v20051 >> 0x20)
  t201 = (v20053 >> (zext<64>(extract<7:0>(v20044)) & 0x3f))
  t202 = (v20060 ^ v20038)
  t203 = (v20067 * v20027)
  t204 = (v20088 + v20080)
  t205 = (v20080 + v19045)
  t206 = (v20023 ^ v20012)
  t207 = (v20146 + v20128)
  t208 = (v20074 ^ v20012)
  t209 = (v20163 ^ v20156)
  t210 = concat(0x0, ((v20177 == 0) ? 0x1 : 0x0))
  t211 = (v20194 ^ v20192)
  t212 = (v20209 * v20192)
  t213 = (v20220 >> 0x3c)
  t214 = (v20229 >> 0x20)
  t215 = (v20231 >> (zext<64>(extract<7:0>(v20222)) & 0x3f))
  t216 = (v20238 ^ v20216)
  t217 = (v20245 * v20192)
  t218 = (v20252 ^ v20012)
  t219 = (v20263 ^ v20256)
  t220 = concat(0x0, ((v20277 == 0) ? 0x1 : 0x0))
  t221 = (v20272 | v20172)
  t222 = concat(0x0, ((v20304 == 1) ? 0x1 : 0x0))
  t223 = (v20310 ^ v20308)
  t224 = (v20312 * v20308)
  t225 = (v20323 >> 0x3c)
  t226 = (v20332 >> 0x20)
  t227 = (v20334 >> (zext<64>(extract<7:0>(v20325)) & 0x3f))
  t228 = (v20341 ^ v20319)
  t229 = (v20348 * v20308)
  t230 = (v20355 ^ v20012)
  t231 = concat(0x0, ((v20381 == 0) ? 0x1 : 0x0))
  t232 = concat(0x0, ((v20381 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v20400)
  t234 = (v20148 * v20408)
  t235 = (v20638 - v20612)
  t236 = (v20648 + v20612)
  t237 = (v20855 - v20847)
  t238 = (v20865 + v20857)
  t239 = (v20883 ^ v20881)
  t240 = (v20885 * v20881)
  t241 = (v20896 >> 0x3c)
  t242 = (v20905 >> 0x20)
  t243 = (v20907 >> (zext<64>(extract<7:0>(v20898)) & 0x3f))
  t244 = (v20914 ^ v20892)
  t245 = (v20929 * v20881)
  t246 = (v20942 ^ v20940)
  t247 = (v20944 * v20940)
  t248 = (v20955 >> 0x3c)
  t249 = (v20964 >> 0x20)
  t250 = (v20966 >> (zext<64>(extract<7:0>(v20957)) & 0x3f))
  t251 = (v20973 ^ v20951)
  t252 = (v20980 * v20940)
  t253 = (v20987 ^ v20936)
  t254 = (v20998 ^ v20991)
  t255 = (v21009 ^ v21007)
  t256 = (v21011 * v21007)
  t257 = (v21022 >> 0x3c)
  t258 = (v21031 >> 0x20)
  t259 = (v21033 >> (zext<64>(extract<7:0>(v21024)) & 0x3f))
  t260 = (v21040 ^ v21018)
  t261 = (v21047 * v21007)
  t262 = (v21054 ^ v20936)
  t263 = (v21067 ^ v21065)
  t264 = (v21082 * v21065)
  t265 = (v21093 >> 0x3c)
  t266 = (v21102 >> 0x20)
  t267 = (v21104 >> (zext<64>(extract<7:0>(v21095)) & 0x3f))
  t268 = (v21118 ^ v21058)
  t269 = (v21120 | v21000)
  t270 = (v21111 ^ v21089)
  t271 = (v21134 * v21065)
  t272 = (v21141 ^ v20936)
  t273 = (v21152 ^ v21145)
  t274 = (v21181 - v20921)
  t275 = (v21154 | v21127)
  t276 = concat(0x0, ((v21220 == 1) ? 0x1 : 0x0))
  t277 = (v21226 ^ v21224)
  t278 = (v21228 * v21224)
  t279 = (v21239 >> 0x3c)
  t280 = (v21248 >> 0x20)
  t281 = (v21250 >> (zext<64>(extract<7:0>(v21241)) & 0x3f))
  t282 = (v21257 ^ v21235)
  t283 = (v21284 * v21224)
  t284 = (v21291 ^ v20936)
  t285 = (v21295 - v20921)
  t286 = (v21326 ^ v21324)
  t287 = (v21328 * v21324)
  t288 = (v21339 >> 0x3c)
  t289 = (v21348 >> 0x20)
  t290 = (v21350 >> (zext<64>(extract<7:0>(v21341)) & 0x3f))
  t291 = (v21364 + v21310)
  t292 = (v21357 ^ v21335)
  t293 = (v21374 * v21324)
  t294 = (v21387 ^ v21385)
  t295 = (v21389 * v21385)
  t296 = (v21400 >> 0x3c)
  t297 = (v21409 >> 0x20)
  t298 = (v21411 >> (zext<64>(extract<7:0>(v21402)) & 0x3f))
  t299 = (v21418 ^ v21396)
  t300 = (v21425 * v21385)
  t301 = (v21381 ^ v21432)
  t302 = (v21443 ^ v21436)
  t303 = (v21454 ^ v21452)
  t304 = (v21456 * v21452)
  t305 = (v21467 >> 0x3c)
  t306 = (v21476 >> 0x20)
  t307 = (v21478 >> (zext<64>(extract<7:0>(v21469)) & 0x3f))
  t308 = (v21485 ^ v21463)
  t309 = (v21492 * v21452)
  t310 = (v21499 ^ v21432)
  t311 = (v21510 ^ v21503)
  t312 = (v21544 - v21536)
  t313 = (v21512 | v21445)
  t314 = concat(extract<63:8>(v21445), ((v21576 == 1) ? 0x1 : 0x0))
  t315 = (v21582 ^ v21580)
  t316 = (v21584 * v21580)
  t317 = (v21595 >> 0x3c)
  t318 = (v21604 >> 0x20)
  t319 = (v21606 >> (zext<64>(extract<7:0>(v21597)) & 0x3f))
  t320 = concat(extract<63:8>(v21445), 0x0)
  t321 = (v21613 ^ v21591)
  t322 = (v21627 * v21580)
  t323 = (v21634 ^ v21432)
  t324 = concat(0x0, ((v21660 == 1) ? 0x1 : 0x0))
  t325 = (v21666 ^ v21664)
  t326 = (v21668 * v21664)
  t327 = (v21679 >> 0x3c)
  t328 = (v21688 >> 0x20)
  t329 = (v21690 >> (zext<64>(extract<7:0>(v21681)) & 0x3f))
  t330 = (v21697 ^ v21675)
  t331 = (v21713 * v21664)
  t332 = (v21720 ^ v21432)
  t333 = (v21742 - v20921)
  t334 = (v21776 + v21768)
  t335 = (v21536 + v21797)
  t336 = (v21826 + v21818)
  t337 = (v22084 - v22077)
  t338 = (v22121 | v22110)
  t339 = (v22086 * v22135)
  t340 = (v22142 + v22146)
  t341 = (v22368 - v22361)
  t342 = (v22370 * v22135)
  t343 = (v22378 + v22361)
  t344 = (v22401 | v20279)
  t345 = (v22410 | v22403)
  t346 = (v22419 | v22110)
  t347 = (v22442 * v22435)
  t348 = (v22450 + v22444)
  t349 = (v22460 * v22448)
  t350 = (v22466 + v22462)
  t351 = (v22468 * v19967)
  t352 = (v22480 - v22077)
  t353 = (v22482 * v22135)
  t354 = (v22490 + v22146)
  t355 = zext<?>(v22502)
  t356 = zext<?>(v22505)
  t357 = (v22506 + v22506)
  t358 = (v22521 + v21320)
  t359 = (v22523 - v22513)
  t360 = (v22541 & v22184)
  t361 = (v22531 & v22184)
  t362 = (v22533 & v22184)
  t363 = (v22452 * v21320)
  t364 = (v22568 >> 0x21)
  t365 = (v21320 >> 0x20)
  t366 = zext<?>(v22584)
  t367 = concat(0x0, (((~(v22601) & ~(v22605)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v22609)
  t369 = zext<?>(v22699)
  t370 = zext<?>(v22708)
  t371 = zext<?>(v22717)
  t372 = (v22718 << 0x21)
  t373 = (v22726 | v22557)
  t374 = (v22740 - v22733)
  t375 = (v22742 * v22135)
  t376 = (v22750 + v22733)
  t377 = (v22784 - v22792)
  t378 = (v22802 + v22794)
  t379 = (v22821 + v22792)
  t380 = (v22835 - v22825)
  t381 = (v22837 + v21724)
  t382 = (v22853 - v22825)
  t383 = (v22877 + v22869)
  t384 = (v22825 + v22782)
  t385 = (v22903 + v22895)
  t386 = (v22993 * v22995)
  t387 = (v23001 * v22995)
  t388 = (v23007 + v23003)
  t389 = (v23003 - v23017)
  t390 = (v23038 + v23030)
  t391 = (v23060 + v23052)
  t392 = (v23082 + v23074)
  t393 = (v22997 + v22962)
  t394 = (v23096 + v23017)
  t395 = (v23136 + v23128)
  t396 = (v23138 + v22627)
  t397 = (v22625 + v23166)
  t398 = (v23172 + v23166)
  t399 = zext<?>(v23199)
  t400 = zext<?>(v23314)
  t401 = zext<?>(v23391)
  t402 = zext<?>(v23506)
  t403 = zext<?>(v23735)
  t404 = zext<?>(v23888)
  t405 = zext<?>(v24003)
  t406 = zext<?>(v24080)
  t407 = zext<?>(v24157)
  t408 = (v23184 & 0xfffffffffffffff0)
  t409 = (v24198 - 0x8)
  t410 = (v24217 + v24215)
  t411 = (v24238 + v24215)
  t412 = (v24219 + 0x140003dc3)
  t413 = (v24267 + v24259)
  t414 = (v24205 - 0x8)
  t415 = (v24279 - 0x198)
  t416 = (v24320 ^ v24318)
  t417 = concat(0x0, ((v24340 == 1) ? 0x1 : 0x0))
  t418 = concat(0x0, (((~(v24370) & ~(v24374)) == 1) ? 0x1 : 0x0))
  t419 = concat(0x0, (((~(v24402) & ~(v24406)) == 1) ? 0x1 : 0x0))
  t420 = concat(0x0, ((v24432 == 1) ? 0x1 : 0x0))
  t421 = (0xffffffffffffff78 + v24291)
  t422 = (v24453 - v24316)
  t423 = (v24463 - v24322)
  t424 = (v24473 + v24465)
  t425 = (v24483 | v24378)
  t426 = (v24475 * v24485)
  t427 = (v24322 + v24316)
  t428 = (v24496 + v24492)
  t429 = extract<63:56>(v2048)
  t430 = extract<55:48>(v2048)
  t431 = extract<47:40>(v2048)
  t432 = extract<39:32>(v2048)
  t433 = extract<31:24>(v2048)
  t434 = extract<23:16>(v2048)
  t435 = extract<15:8>(v2048)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2054)
  t444 = extract<55:48>(v2054)
  t445 = extract<47:40>(v2054)
  t446 = extract<39:32>(v2054)
  t447 = extract<31:24>(v2054)
  t448 = extract<23:16>(v2054)
  t449 = extract<15:8>(v2054)
  t450 = extract<63:56>(v2058)
  t451 = extract<55:48>(v2058)
  t452 = extract<47:40>(v2058)
  t453 = extract<39:32>(v2058)
  t454 = extract<31:24>(v2058)
  t455 = extract<23:16>(v2058)
  t456 = extract<15:8>(v2058)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2053)
  t472 = extract<55:48>(v2053)
  t473 = extract<47:40>(v2053)
  t474 = extract<39:32>(v2053)
  t475 = extract<31:24>(v2053)
  t476 = extract<23:16>(v2053)
  t477 = extract<15:8>(v2053)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2057)
  t486 = extract<55:48>(v2057)
  t487 = extract<47:40>(v2057)
  t488 = extract<39:32>(v2057)
  t489 = extract<31:24>(v2057)
  t490 = extract<23:16>(v2057)
  t491 = extract<15:8>(v2057)
  t492 = extract<63:56>(v2403)
  t493 = extract<55:48>(v2403)
  t494 = extract<47:40>(v2403)
  t495 = extract<39:32>(v2403)
  t496 = extract<31:24>(v2403)
  t497 = extract<23:16>(v2403)
  t498 = extract<15:8>(v2403)
  t499 = extract<63:56>(v2059)
  t500 = extract<55:48>(v2059)
  t501 = extract<47:40>(v2059)
  t502 = extract<39:32>(v2059)
  t503 = extract<31:24>(v2059)
  t504 = extract<23:16>(v2059)
  t505 = extract<15:8>(v2059)
  t506 = extract<63:56>(v2049)
  t507 = extract<55:48>(v2049)
  t508 = extract<47:40>(v2049)
  t509 = extract<39:32>(v2049)
  t510 = extract<31:24>(v2049)
  t511 = extract<23:16>(v2049)
  t512 = extract<15:8>(v2049)
  t513 = extract<63:56>(v5021)
  t514 = extract<55:48>(v5021)
  t515 = extract<47:40>(v5021)
  t516 = extract<39:32>(v5021)
  t517 = extract<31:24>(v5021)
  t518 = extract<23:16>(v5021)
  t519 = extract<15:8>(v5021)
  t520 = extract<63:56>(v5522)
  t521 = extract<55:48>(v5522)
  t522 = extract<47:40>(v5522)
  t523 = extract<39:32>(v5522)
  t524 = extract<31:24>(v5522)
  t525 = extract<23:16>(v5522)
  t526 = extract<15:8>(v5522)
  t527 = extract<31:0>(v5632)
  t528 = (v5641 | 0xfff)
  t529 = (v5656 - v5654)
  t530 = (extract<31:0>(v5678) + extract<31:0>(v5632))
  t531 = (v5656 - v5691)
  t532 = (v5680 - (v5644 + zext<?>(v5700)))
  t533 = (v5706 + 0xfff)
  t534 = extract<63:56>(v5786)
  t535 = extract<55:48>(v5786)
  t536 = extract<47:40>(v5786)
  t537 = extract<39:32>(v5786)
  t538 = extract<31:24>(v5786)
  t539 = extract<23:16>(v5786)
  t540 = extract<15:8>(v5786)
  t541 = extract<63:56>(v6159)
  t542 = extract<55:48>(v6159)
  t543 = extract<47:40>(v6159)
  t544 = extract<39:32>(v6159)
  t545 = extract<31:24>(v6159)
  t546 = extract<23:16>(v6159)
  t547 = extract<15:8>(v6159)
  t548 = extract<63:56>(v6327)
  t549 = extract<55:48>(v6327)
  t550 = extract<47:40>(v6327)
  t551 = extract<39:32>(v6327)
  t552 = extract<31:24>(v6327)
  t553 = extract<23:16>(v6327)
  t554 = extract<15:8>(v6327)
  t555 = extract<63:56>(v5885)
  t556 = extract<55:48>(v5885)
  t557 = extract<47:40>(v5885)
  t558 = extract<39:32>(v5885)
  t559 = extract<31:24>(v5885)
  t560 = extract<23:16>(v5885)
  t561 = extract<15:8>(v5885)
  t562 = extract<63:56>(v6006)
  t563 = extract<55:48>(v6006)
  t564 = extract<47:40>(v6006)
  t565 = extract<39:32>(v6006)
  t566 = extract<31:24>(v6006)
  t567 = extract<23:16>(v6006)
  t568 = extract<15:8>(v6006)
  t569 = extract<63:56>(v6500)
  t570 = extract<55:48>(v6500)
  t571 = extract<47:40>(v6500)
  t572 = extract<39:32>(v6500)
  t573 = extract<31:24>(v6500)
  t574 = extract<23:16>(v6500)
  t575 = extract<15:8>(v6500)
  t576 = extract<63:56>(v6711)
  t577 = extract<55:48>(v6711)
  t578 = extract<47:40>(v6711)
  t579 = extract<39:32>(v6711)
  t580 = extract<31:24>(v6711)
  t581 = extract<23:16>(v6711)
  t582 = extract<15:8>(v6711)
  t583 = extract<63:56>(v6751)
  t584 = extract<55:48>(v6751)
  t585 = extract<47:40>(v6751)
  t586 = extract<39:32>(v6751)
  t587 = extract<31:24>(v6751)
  t588 = extract<23:16>(v6751)
  t589 = extract<15:8>(v6751)
  t590 = extract<63:56>(v6779)
  t591 = extract<55:48>(v6779)
  t592 = extract<47:40>(v6779)
  t593 = extract<39:32>(v6779)
  t594 = extract<31:24>(v6779)
  t595 = extract<23:16>(v6779)
  t596 = extract<15:8>(v6779)
  t597 = extract<63:56>(v6797)
  t598 = extract<55:48>(v6797)
  t599 = extract<47:40>(v6797)
  t600 = extract<39:32>(v6797)
  t601 = extract<31:24>(v6797)
  t602 = extract<23:16>(v6797)
  t603 = extract<15:8>(v6797)
  t604 = (v6770 - v6797)
  t605 = extract<31:0>(v6779)
  t606 = (v6823 + zext<?>(v6817))
  t607 = extract<63:56>(v7136)
  t608 = extract<55:48>(v7136)
  t609 = extract<47:40>(v7136)
  t610 = extract<39:32>(v7136)
  t611 = extract<31:24>(v7136)
  t612 = extract<23:16>(v7136)
  t613 = extract<15:8>(v7136)
  t614 = extract<63:56>(v7149)
  t615 = extract<55:48>(v7149)
  t616 = extract<47:40>(v7149)
  t617 = extract<39:32>(v7149)
  t618 = extract<31:24>(v7149)
  t619 = extract<23:16>(v7149)
  t620 = extract<15:8>(v7149)
  t621 = extract<63:56>(v7162)
  t622 = extract<55:48>(v7162)
  t623 = extract<47:40>(v7162)
  t624 = extract<39:32>(v7162)
  t625 = extract<31:24>(v7162)
  t626 = extract<23:16>(v7162)
  t627 = extract<15:8>(v7162)
  t628 = extract<63:56>(v7201)
  t629 = extract<55:48>(v7201)
  t630 = extract<47:40>(v7201)
  t631 = extract<39:32>(v7201)
  t632 = extract<31:24>(v7201)
  t633 = extract<23:16>(v7201)
  t634 = extract<15:8>(v7201)
  t635 = extract<63:56>(v7240)
  t636 = extract<55:48>(v7240)
  t637 = extract<47:40>(v7240)
  t638 = extract<39:32>(v7240)
  t639 = extract<31:24>(v7240)
  t640 = extract<23:16>(v7240)
  t641 = extract<15:8>(v7240)
  t642 = extract<63:56>(v7253)
  t643 = extract<55:48>(v7253)
  t644 = extract<47:40>(v7253)
  t645 = extract<39:32>(v7253)
  t646 = extract<31:24>(v7253)
  t647 = extract<23:16>(v7253)
  t648 = extract<15:8>(v7253)
  t649 = extract<63:56>(v7266)
  t650 = extract<55:48>(v7266)
  t651 = extract<47:40>(v7266)
  t652 = extract<39:32>(v7266)
  t653 = extract<31:24>(v7266)
  t654 = extract<23:16>(v7266)
  t655 = extract<15:8>(v7266)
  t656 = extract<63:56>(v7279)
  t657 = extract<55:48>(v7279)
  t658 = extract<47:40>(v7279)
  t659 = extract<39:32>(v7279)
  t660 = extract<31:24>(v7279)
  t661 = extract<23:16>(v7279)
  t662 = extract<15:8>(v7279)
  t663 = extract<63:56>(v9089)
  t664 = extract<55:48>(v9089)
  t665 = extract<47:40>(v9089)
  t666 = extract<39:32>(v9089)
  t667 = extract<31:24>(v9089)
  t668 = extract<23:16>(v9089)
  t669 = extract<15:8>(v9089)
  t670 = extract<63:56>(v9111)
  t671 = extract<55:48>(v9111)
  t672 = extract<47:40>(v9111)
  t673 = extract<39:32>(v9111)
  t674 = extract<31:24>(v9111)
  t675 = extract<23:16>(v9111)
  t676 = extract<15:8>(v9111)
  t677 = (v9080 - v9111)
  t678 = extract<31:0>(v9089)
  t679 = (v9137 + zext<?>(v9131))
  t680 = (v9540 - v9547)
  t681 = extract<31:0>(v9557)
  t682 = (v9559 + zext<?>(v9551))
  t683 = (v9930 - v9547)
  t684 = (v9945 + zext<?>(v9939))
  t685 = extract<63:56>(v10012)
  t686 = extract<55:48>(v10012)
  t687 = extract<47:40>(v10012)
  t688 = extract<39:32>(v10012)
  t689 = extract<31:24>(v10012)
  t690 = extract<23:16>(v10012)
  t691 = extract<15:8>(v10012)
  t692 = extract<63:56>(v13156)
  t693 = extract<55:48>(v13156)
  t694 = extract<47:40>(v13156)
  t695 = extract<39:32>(v13156)
  t696 = extract<31:24>(v13156)
  t697 = extract<23:16>(v13156)
  t698 = extract<15:8>(v13156)
  t699 = (v13190 - v6797)
  t700 = (extract<31:0>(v13205) + zext<?>(v13199))
  t701 = extract<31:0>(v15528)
  t702 = (v15530 | 0x1ffff)
  t703 = (v15551 - v15549)
  t704 = (extract<31:0>(v15573) + extract<31:0>(v15528))
  t705 = (v15551 - v15584)
  t706 = (v15575 - (v15535 + zext<?>(v15588)))
  t707 = (v15594 + 0x1ffff)
  t708 = extract<31:0>(v15843)
  t709 = (v15845 | 0x7ff)
  t710 = (v15858 - v15856)
  t711 = (extract<31:0>(v15880) + extract<31:0>(v15843))
  t712 = (v15858 - v15891)
  t713 = (v15882 - (v15848 + zext<?>(v15895)))
  t714 = (v15901 + 0x7ff)
  t715 = extract<63:56>(v15982)
  t716 = extract<55:48>(v15982)
  t717 = extract<47:40>(v15982)
  t718 = extract<39:32>(v15982)
  t719 = extract<31:24>(v15982)
  t720 = extract<23:16>(v15982)
  t721 = extract<15:8>(v15982)
  t722 = extract<63:56>(v16119)
  t723 = extract<55:48>(v16119)
  t724 = extract<47:40>(v16119)
  t725 = extract<39:32>(v16119)
  t726 = extract<31:24>(v16119)
  t727 = extract<23:16>(v16119)
  t728 = extract<15:8>(v16119)
  t729 = extract<63:56>(v16244)
  t730 = extract<55:48>(v16244)
  t731 = extract<47:40>(v16244)
  t732 = extract<39:32>(v16244)
  t733 = extract<31:24>(v16244)
  t734 = extract<23:16>(v16244)
  t735 = extract<15:8>(v16244)
  t736 = extract<63:56>(v16590)
  t737 = extract<55:48>(v16590)
  t738 = extract<47:40>(v16590)
  t739 = extract<39:32>(v16590)
  t740 = extract<31:24>(v16590)
  t741 = extract<23:16>(v16590)
  t742 = extract<15:8>(v16590)
  t743 = extract<31:0>(v16863)
  t744 = (v16856 - v16849)
  t745 = (extract<31:0>(v16863) + zext<?>(v16889))
  t746 = (v16895 - (v16879 + zext<?>(v16913)))
  t747 = extract<63:56>(v17019)
  t748 = extract<55:48>(v17019)
  t749 = extract<47:40>(v17019)
  t750 = extract<39:32>(v17019)
  t751 = extract<31:24>(v17019)
  t752 = extract<23:16>(v17019)
  t753 = extract<15:8>(v17019)
  t754 = extract<63:56>(v17615)
  t755 = extract<55:48>(v17615)
  t756 = extract<47:40>(v17615)
  t757 = extract<39:32>(v17615)
  t758 = extract<31:24>(v17615)
  t759 = extract<23:16>(v17615)
  t760 = extract<15:8>(v17615)
  t761 = extract<63:56>(v17628)
  t762 = extract<55:48>(v17628)
  t763 = extract<47:40>(v17628)
  t764 = extract<39:32>(v17628)
  t765 = extract<31:24>(v17628)
  t766 = extract<23:16>(v17628)
  t767 = extract<15:8>(v17628)
  t768 = extract<63:56>(v17654)
  t769 = extract<55:48>(v17654)
  t770 = extract<47:40>(v17654)
  t771 = extract<39:32>(v17654)
  t772 = extract<31:24>(v17654)
  t773 = extract<23:16>(v17654)
  t774 = extract<15:8>(v17654)
  t775 = extract<63:56>(v16699)
  t776 = extract<55:48>(v16699)
  t777 = extract<47:40>(v16699)
  t778 = extract<39:32>(v16699)
  t779 = extract<31:24>(v16699)
  t780 = extract<23:16>(v16699)
  t781 = extract<15:8>(v16699)
  t782 = extract<63:56>(v17678)
  t783 = extract<55:48>(v17678)
  t784 = extract<47:40>(v17678)
  t785 = extract<39:32>(v17678)
  t786 = extract<31:24>(v17678)
  t787 = extract<23:16>(v17678)
  t788 = extract<15:8>(v17678)
  t789 = extract<63:56>(v18623)
  t790 = extract<55:48>(v18623)
  t791 = extract<47:40>(v18623)
  t792 = extract<39:32>(v18623)
  t793 = extract<31:24>(v18623)
  t794 = extract<23:16>(v18623)
  t795 = extract<15:8>(v18623)
  t796 = extract<63:56>(v18629)
  t797 = extract<55:48>(v18629)
  t798 = extract<47:40>(v18629)
  t799 = extract<39:32>(v18629)
  t800 = extract<31:24>(v18629)
  t801 = extract<23:16>(v18629)
  t802 = extract<15:8>(v18629)
  t803 = extract<63:56>(v18635)
  t804 = extract<55:48>(v18635)
  t805 = extract<47:40>(v18635)
  t806 = extract<39:32>(v18635)
  t807 = extract<31:24>(v18635)
  t808 = extract<23:16>(v18635)
  t809 = extract<15:8>(v18635)
  t810 = extract<63:56>(v18643)
  t811 = extract<55:48>(v18643)
  t812 = extract<47:40>(v18643)
  t813 = extract<39:32>(v18643)
  t814 = extract<31:24>(v18643)
  t815 = extract<23:16>(v18643)
  t816 = extract<15:8>(v18643)
  t817 = extract<63:56>(v18673)
  t818 = extract<55:48>(v18673)
  t819 = extract<47:40>(v18673)
  t820 = extract<39:32>(v18673)
  t821 = extract<31:24>(v18673)
  t822 = extract<23:16>(v18673)
  t823 = extract<15:8>(v18673)
  t824 = extract<63:56>(v18653)
  t825 = extract<55:48>(v18653)
  t826 = extract<47:40>(v18653)
  t827 = extract<39:32>(v18653)
  t828 = extract<31:24>(v18653)
  t829 = extract<23:16>(v18653)
  t830 = extract<15:8>(v18653)
  t831 = extract<63:56>(v18665)
  t832 = extract<55:48>(v18665)
  t833 = extract<47:40>(v18665)
  t834 = extract<39:32>(v18665)
  t835 = extract<31:24>(v18665)
  t836 = extract<23:16>(v18665)
  t837 = extract<15:8>(v18665)
  t838 = extract<63:56>(v19045)
  t839 = extract<55:48>(v19045)
  t840 = extract<47:40>(v19045)
  t841 = extract<39:32>(v19045)
  t842 = extract<31:24>(v19045)
  t843 = extract<23:16>(v19045)
  t844 = extract<15:8>(v19045)
  t845 = extract<63:56>(v20090)
  t846 = extract<55:48>(v20090)
  t847 = extract<47:40>(v20090)
  t848 = extract<39:32>(v20090)
  t849 = extract<31:24>(v20090)
  t850 = extract<23:16>(v20090)
  t851 = extract<15:8>(v20090)
  t852 = extract<63:56>(v20109)
  t853 = extract<55:48>(v20109)
  t854 = extract<47:40>(v20109)
  t855 = extract<39:32>(v20109)
  t856 = extract<31:24>(v20109)
  t857 = extract<23:16>(v20109)
  t858 = extract<15:8>(v20109)
  t859 = extract<63:56>(v20128)
  t860 = extract<55:48>(v20128)
  t861 = extract<47:40>(v20128)
  t862 = extract<39:32>(v20128)
  t863 = extract<31:24>(v20128)
  t864 = extract<23:16>(v20128)
  t865 = extract<15:8>(v20128)
  t866 = extract<63:56>(v19967)
  t867 = extract<55:48>(v19967)
  t868 = extract<47:40>(v19967)
  t869 = extract<39:32>(v19967)
  t870 = extract<31:24>(v19967)
  t871 = extract<23:16>(v19967)
  t872 = extract<15:8>(v19967)
  t873 = (v20359 - v20366)
  t874 = (extract<31:0>(v20398) & extract<31:0>(v20306))
  t875 = extract<63:56>(v20401)
  t876 = extract<55:48>(v20401)
  t877 = extract<47:40>(v20401)
  t878 = extract<39:32>(v20401)
  t879 = extract<31:24>(v20400)
  t880 = extract<23:16>(v20400)
  t881 = extract<15:8>(v20400)
  t882 = extract<63:56>(v20879)
  t883 = extract<55:48>(v20879)
  t884 = extract<47:40>(v20879)
  t885 = extract<39:32>(v20879)
  t886 = extract<31:24>(v20879)
  t887 = extract<23:16>(v20879)
  t888 = extract<15:8>(v20879)
  t889 = (v21638 - v21645)
  t890 = extract<63:56>(v21724)
  t891 = extract<55:48>(v21724)
  t892 = extract<47:40>(v21724)
  t893 = extract<39:32>(v21724)
  t894 = extract<31:24>(v21724)
  t895 = extract<23:16>(v21724)
  t896 = extract<15:8>(v21724)
  t897 = extract<63:56>(v21853)
  t898 = extract<55:48>(v21853)
  t899 = extract<47:40>(v21853)
  t900 = extract<39:32>(v21853)
  t901 = extract<31:24>(v21853)
  t902 = extract<23:16>(v21853)
  t903 = extract<15:8>(v21853)
  t904 = extract<63:56>(v22165)
  t905 = extract<55:48>(v22165)
  t906 = extract<47:40>(v22165)
  t907 = extract<39:32>(v22165)
  t908 = extract<31:24>(v22165)
  t909 = extract<23:16>(v22165)
  t910 = extract<15:8>(v22165)
  t911 = extract<63:56>(v22382)
  t912 = extract<55:48>(v22382)
  t913 = extract<47:40>(v22382)
  t914 = extract<39:32>(v22382)
  t915 = extract<31:24>(v22382)
  t916 = extract<23:16>(v22382)
  t917 = extract<15:8>(v22382)
  t918 = extract<31:0>(v21320)
  t919 = (v22502 & 0x9b653263)
  t920 = (extract<31:0>(v22577) & 0x632b52cc)
  t921 = (v22557 - v22550)
  t922 = (extract<31:0>(v22607) | v22584)
  t923 = (v22550 - v22543)
  t924 = extract<63:56>(v22627)
  t925 = extract<55:48>(v22627)
  t926 = extract<47:40>(v22627)
  t927 = extract<39:32>(v22627)
  t928 = extract<31:24>(v22627)
  t929 = extract<23:16>(v22627)
  t930 = extract<15:8>(v22627)
  t931 = extract<63:56>(v22640)
  t932 = extract<55:48>(v22640)
  t933 = extract<47:40>(v22640)
  t934 = extract<39:32>(v22640)
  t935 = extract<31:24>(v22640)
  t936 = extract<23:16>(v22640)
  t937 = extract<15:8>(v22640)
  t938 = extract<63:56>(v22653)
  t939 = extract<55:48>(v22653)
  t940 = extract<47:40>(v22653)
  t941 = extract<39:32>(v22653)
  t942 = extract<31:24>(v22653)
  t943 = extract<23:16>(v22653)
  t944 = extract<15:8>(v22653)
  t945 = extract<63:56>(v22564)
  t946 = extract<55:48>(v22564)
  t947 = extract<47:40>(v22564)
  t948 = extract<39:32>(v22564)
  t949 = extract<31:24>(v22564)
  t950 = extract<23:16>(v22564)
  t951 = extract<15:8>(v22564)
  t952 = extract<63:56>(v22476)
  t953 = extract<55:48>(v22476)
  t954 = extract<47:40>(v22476)
  t955 = extract<39:32>(v22476)
  t956 = extract<31:24>(v22476)
  t957 = extract<23:16>(v22476)
  t958 = extract<15:8>(v22476)
  t959 = extract<63:56>(v22494)
  t960 = extract<55:48>(v22494)
  t961 = extract<47:40>(v22494)
  t962 = extract<39:32>(v22494)
  t963 = extract<31:24>(v22494)
  t964 = extract<23:16>(v22494)
  t965 = extract<15:8>(v22494)
  t966 = (extract<31:0>(v22570) + zext<?>(v22619))
  t967 = (v22699 - v22609)
  t968 = (v22708 + 0x3195a966)
  t969 = extract<63:56>(v22754)
  t970 = extract<55:48>(v22754)
  t971 = extract<47:40>(v22754)
  t972 = extract<39:32>(v22754)
  t973 = extract<31:24>(v22754)
  t974 = extract<23:16>(v22754)
  t975 = extract<15:8>(v22754)
  t976 = extract<63:56>(v22919)
  t977 = extract<55:48>(v22919)
  t978 = extract<47:40>(v22919)
  t979 = extract<39:32>(v22919)
  t980 = extract<31:24>(v22919)
  t981 = extract<23:16>(v22919)
  t982 = extract<15:8>(v22919)
  t983 = concat(v22643, v22644, v22645, v22646, v22647, v22648, v22649, v22650, v22630, v22631, v22632, v22633, v22634, v22635, v22636, v22637)
  t984 = concat(v18785, v18786, v18787, v18788, v18789, v18790, v18791, v18792, v22656, v22657, v22658, v22659, v22660, v22661, v22662, v22663)
  t985 = concat(v18826, v18827, v18828, v18829, v18830, v18831, v18832, v18833, v22667, v22668, v22669, v22670, v22671, v22672, v22673, v22674)
  t986 = concat(v22678, v22679, v22680, v22681, v22682, v22683, v22684, v22685, v18856, v18857, v18858, v18859, v18860, v18861, v18862, v18863)
  t987 = concat(v19092, v19093, v19094, v19095, v19096, v19097, v19098, v19099, v19073, v19074, v19075, v19076, v19077, v19078, v19079, v19080)
  t988 = concat(v19177, v19178, v19179, v19180, v19181, v19182, v19183, v19184, v19166, v19167, v19168, v19169, v19170, v19171, v19172, v19173)
  t989 = concat(v19237, v19238, v19239, v19240, v19241, v19242, v19243, v19244, v22689, v22690, v22691, v22692, v22693, v22694, v22695, v22696)
  t990 = concat(v19286, v19287, v19288, v19289, v19290, v19291, v19292, v19293, v22763, v22764, v22765, v22766, v22767, v22768, v22769, v22770)
  t991 = concat(v22928, v22929, v22930, v22931, v22932, v22933, v22934, v22935, v19297, v19298, v19299, v19300, v19301, v19302, v19303, v19304)
  t992 = extract<63:56>(v24219)
  t993 = extract<55:48>(v24219)
  t994 = extract<47:40>(v24219)
  t995 = extract<39:32>(v24219)
  t996 = extract<31:24>(v24219)
  t997 = extract<23:16>(v24219)
  t998 = extract<15:8>(v24219)
  t999 = extract<63:56>(v24240)
  t1000 = extract<55:48>(v24240)
  t1001 = extract<47:40>(v24240)
  t1002 = extract<39:32>(v24240)
  t1003 = extract<31:24>(v24240)
  t1004 = extract<23:16>(v24240)
  t1005 = extract<15:8>(v24240)
  t1006 = extract<63:56>(v23162)
  t1007 = extract<55:48>(v23162)
  t1008 = extract<47:40>(v23162)
  t1009 = extract<39:32>(v23162)
  t1010 = extract<31:24>(v23162)
  t1011 = extract<23:16>(v23162)
  t1012 = extract<15:8>(v23162)
  t1013 = extract<63:56>(v24303)
  t1014 = extract<55:48>(v24303)
  t1015 = extract<47:40>(v24303)
  t1016 = extract<39:32>(v24303)
  t1017 = extract<31:24>(v24303)
  t1018 = extract<23:16>(v24303)
  t1019 = extract<15:8>(v24303)
  t1020 = (v24318 - v24329)
  t1021 = (v24318 - v24359)
  t1022 = (v24318 - v24391)
  t1023 = (v24318 - v24421)
  t1024 = extract<63:56>(v24512)
  t1025 = extract<55:48>(v24512)
  t1026 = extract<47:40>(v24512)
  t1027 = extract<39:32>(v24512)
  t1028 = extract<31:24>(v24512)
  t1029 = extract<23:16>(v24512)
  t1030 = extract<15:8>(v24512)
  t1031 = extract<63:56>(v24525)
  t1032 = extract<55:48>(v24525)
  t1033 = extract<47:40>(v24525)
  t1034 = extract<39:32>(v24525)
  t1035 = extract<31:24>(v24525)
  t1036 = extract<23:16>(v24525)
  t1037 = extract<15:8>(v24525)
  t1038 = extract<63:56>(v24551)
  t1039 = extract<55:48>(v24551)
  t1040 = extract<47:40>(v24551)
  t1041 = extract<39:32>(v24551)
  t1042 = extract<31:24>(v24551)
  t1043 = extract<23:16>(v24551)
  t1044 = extract<15:8>(v24551)
  t1045 = extract<63:56>(v24564)
  t1046 = extract<55:48>(v24564)
  t1047 = extract<47:40>(v24564)
  t1048 = extract<39:32>(v24564)
  t1049 = extract<31:24>(v24564)
  t1050 = extract<23:16>(v24564)
  t1051 = extract<15:8>(v24564)
  t1052 = extract<63:56>(v24590)
  t1053 = extract<55:48>(v24590)
  t1054 = extract<47:40>(v24590)
  t1055 = extract<39:32>(v24590)
  t1056 = extract<31:24>(v24590)
  t1057 = extract<23:16>(v24590)
  t1058 = extract<15:8>(v24590)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14286c0ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b6cb39: mov rbp, rsp
    rbp = v2770;

    // 0x142b6cb43: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x142b6cb75: mov r9, rdx
    r9 = v2836;

    // 0x142b6cb7c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142b6cb84: mov r15, rdi
    r15 = v2851;

    // 0x142b6cb8b: mov r8, rdi
    r8 = v2851;

    // 0x142b6cbbe: mov rsi, r12
    rsi = v2673;

    // 0x142b6cbd1: mov rcx, r10
    rcx = v2911;

    // 0x142b6cbdc: mov r10, rcx
    r10 = v2980;

    // 0x142b6cbe6: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2057;

    // 0x142b6cbf1: sub rcx, rax
    rcx = t1;

    // 0x142b6cc39: mov r14, rdi
    r14 = v2851;

    // 0x142b6cd17: mov r8, qword ptr [rbp - 0x30]
    r8 = v3095;

    // 0x142b6cd79: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3158;

    // 0x142b6cd7d: mov r9, qword ptr [rbp - 0x18]
    r9 = v3259;

    // 0x142b6cdb1: or r8, rax
    r8 = v3752;

    // 0x142b6cdf5: mov rax, qword ptr [rbp - 0x38]
    rax = v2851;

    // 0x142b6ce37: mov r14, qword ptr [rbp - 0x18]
    r14 = v3259;

    // 0x142b6ce3b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3158;

    // 0x142b6cfae: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2945;

    // 0x142b6cfb5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142b6cfd4: or rdx, rcx
    rdx = v4632;

    // 0x142b6cfd7: mov r11, rdx
    r11 = v4648;

    // 0x142b6cfe8: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2792;

    // 0x142b6d009: mov r10, rcx
    r10 = v4699;

    // 0x142b6d016: mov r13, qword ptr [rbp - 0x38]
    r13 = v2851;

    // 0x142b6d01a: mov rdx, r13
    rdx = v4711;

    // 0x142b6d01d: xor rdx, rax
    rdx = v4709;

    // 0x142b6d024: mov rcx, rdx
    rcx = v4722;

    // 0x142b6d02b: mov rsi, rdx
    rsi = v4722;

    // 0x142b6d032: shr rsi, cl
    rsi = v4737;

    // 0x142b6d042: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142b6d073: mov rdi, r13
    rdi = v4711;

    // 0x142b6d076: xor rdi, rax
    rdi = v4813;

    // 0x142b6d07d: mov rcx, rdi
    rcx = v4824;

    // 0x142b6d084: mov rdx, rdi
    rdx = v4824;

    // 0x142b6d0a2: mov r9, r13
    r9 = v4711;

    // 0x142b6d0a5: xor r9, r8
    r9 = v4871;

    // 0x142b6d0ac: mov rcx, r9
    rcx = v4882;

    // 0x142b6d0b3: mov rdi, r9
    rdi = v4882;

    // 0x142b6d0ba: shr rdi, cl
    rdi = v4897;

    // 0x142b6d0de: mov r8, r13
    r8 = v4711;

    // 0x142b6d0e1: xor r8, rsi
    r8 = v4939;

    // 0x142b6d0e8: mov rcx, r8
    rcx = v4950;

    // 0x142b6d0ef: mov r9, r8
    r9 = v4950;

    // 0x142b6d12b: add rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142b6d137: mov r15, qword ptr [rbp - 0x70]
    r15 = v2836;

    // 0x142b6d156: mov r8, r13
    r8 = v4711;

    // 0x142b6d159: xor r8, rdi
    r8 = v5073;

    // 0x142b6d160: mov rcx, r8
    rcx = v5084;

    // 0x142b6d167: mov r9, r8
    r9 = v5084;

    // 0x142b6d192: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142b6d19a: mov r13, r12
    r13 = v4612;

    // 0x142b6d1a7: mov r8, r10
    r8 = v5152;

    // 0x142b6d1aa: xor r8, rsi
    r8 = t2;

    // 0x142b6d1ad: imul r8, rsi
    r8 = t3;

    // 0x142b6d1b1: mov rcx, r8
    rcx = v5167;

    // 0x142b6d1b4: shr rcx, 0x3c
    rcx = t4;

    // 0x142b6d1b8: mov rdx, r8
    rdx = v5167;

    // 0x142b6d1bb: shr rdx, 0x20
    rdx = t5;

    // 0x142b6d1bf: shr rdx, cl
    rdx = t6;

    // 0x142b6d1cc: mov r11, r10
    r11 = v5152;

    // 0x142b6d1cf: xor r11, rdi
    r11 = t7;

    // 0x142b6d1d2: imul r11, rdi
    r11 = t8;

    // 0x142b6d1d6: mov rcx, r11
    rcx = v5207;

    // 0x142b6d1d9: shr rcx, 0x3c
    rcx = t9;

    // 0x142b6d1dd: mov r9, r11
    r9 = v5207;

    // 0x142b6d1e0: shr r9, 0x20
    r9 = t10;

    // 0x142b6d1e4: shr r9, cl
    r9 = t11;

    // 0x142b6d1e7: xor rdx, r8
    rdx = t12;

    // 0x142b6d1ea: imul rdx, rsi
    rdx = t13;

    // 0x142b6d1ee: xor r9, r11
    r9 = t14;

    // 0x142b6d1f1: imul r9, rdi
    r9 = t15;

    // 0x142b6d1f5: xor rdx, r9
    rdx = t16;

    // 0x142b6d202: xor rsi, rdx
    rsi = t17;

    // 0x142b6d20f: mov rdi, r10
    rdi = v5152;

    // 0x142b6d212: xor rdi, rdx
    rdi = t18;

    // 0x142b6d215: imul rdi, rdx
    rdi = t19;

    // 0x142b6d219: mov rcx, rdi
    rcx = v5285;

    // 0x142b6d21c: shr rcx, 0x3c
    rcx = t20;

    // 0x142b6d220: mov r8, rdi
    r8 = v5285;

    // 0x142b6d223: shr r8, 0x20
    r8 = t21;

    // 0x142b6d227: shr r8, cl
    r8 = t22;

    // 0x142b6d22a: xor r8, rdi
    r8 = t23;

    // 0x142b6d22d: imul r8, rdx
    r8 = t24;

    // 0x142b6d231: xor r8, r9
    r8 = t25;

    // 0x142b6d23e: xor rdx, r8
    rdx = t26;

    // 0x142b6d24b: mov r8, r10
    r8 = v5152;

    // 0x142b6d24e: xor r8, rdi
    r8 = t27;

    // 0x142b6d251: imul r8, rdi
    r8 = t28;

    // 0x142b6d255: mov rcx, r8
    rcx = v5352;

    // 0x142b6d258: shr rcx, 0x3c
    rcx = t29;

    // 0x142b6d25c: mov r11, r8
    r11 = v5352;

    // 0x142b6d25f: shr r11, 0x20
    r11 = t30;

    // 0x142b6d263: shr r11, cl
    r11 = t31;

    // 0x142b6d266: or rdx, rsi
    rdx = t32;

    // 0x142b6d269: xor r11, r8
    r11 = t33;

    // 0x142b6d26c: imul r11, rdi
    r11 = t34;

    // 0x142b6d270: xor r11, r9
    r11 = t35;

    // 0x142b6d27d: xor rcx, r11
    rcx = t36;

    // 0x142b6d298: sub rsi, rax
    rsi = v5439;

    // 0x142b6d29f: or rcx, rdx
    rcx = t37;

    // 0x142b6d2a8: sete r8b
    r8 = t38;

    // 0x142b6d2b9: mov rdi, r10
    rdi = v5152;

    // 0x142b6d2bc: xor rdi, rdx
    rdi = t39;

    // 0x142b6d2bf: imul rdi, rdx
    rdi = t40;

    // 0x142b6d2c3: mov rcx, rdi
    rcx = v5482;

    // 0x142b6d2c6: shr rcx, 0x3c
    rcx = t41;

    // 0x142b6d2ca: mov r11, rdi
    r11 = v5482;

    // 0x142b6d2cd: shr r11, 0x20
    r11 = t42;

    // 0x142b6d2d1: shr r11, cl
    r11 = t43;

    // 0x142b6d2d4: xor r11, rdi
    r11 = t44;

    // 0x142b6d2d7: imul r11, rdx
    r11 = t45;

    // 0x142b6d2db: xor r11, r9
    r11 = t46;

    // 0x142b6d2e2: mov rcx, r11
    rcx = v5522;

    // 0x142b6d2e5: sub rcx, rax
    rcx = v5540;

    // 0x142b6d2e8: sub rcx, rsi
    rcx = v5542;

    // 0x142b6d2f5: add rdx, rcx
    rdx = t47;

    // 0x142b6d2f8: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x142b6d300: add rax, rcx
    rax = v5568;

    // 0x142b6d303: add rax, rsi
    rax = v5581;

    // 0x142b6d317: add rcx, rdx
    rcx = v5599;

    // 0x142b6d31e: mov rax, r10
    rax = v5152;

    // 0x142b6d321: shr rax, 0x28
    rax = t48;

    // 0x142b6d32a: mov edx, eax
    rdx = t49;

    // 0x142b6d32c: or edx, ecx
    rdx = t50;

    // 0x142b6d32e: lea rsi, [r10 - 1]
    rsi = t51;

    // 0x142b6d33c: and rsi, r9
    rsi = t52;

    // 0x142b6d344: setne dil
    rdi = t53;

    // 0x142b6d348: add edi, eax
    rdi = t54;

    // 0x142b6d34a: mov rax, r10
    rax = v5152;

    // 0x142b6d34d: and rax, r9
    rax = t55;

    // 0x142b6d353: sbb edi, edx
    rdi = t56;

    // 0x142b6d355: add edi, ecx
    rdi = t57;

    // 0x142b6d357: shl rdi, 0x28
    rdi = t58;

    // 0x142b6d35b: or rdi, rax
    rdi = t59;

    // 0x142b6d368: imul rcx, rdi
    rcx = t60;

    // 0x142b6d36c: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x142b6d370: sub rdi, rax
    rdi = t61;

    // 0x142b6d377: sub rcx, rax
    rcx = t62;

    // 0x142b6d37a: add rax, rdi
    rax = v5744;

    // 0x142b6d37d: sub rcx, rdi
    rcx = v5758;

    // 0x142b6d384: add rcx, rax
    rcx = v5766;

    // 0x142b6d38b: mov rsi, r14
    rsi = v4670;

    // 0x142b6d396: mov rax, r10
    rax = v5152;

    // 0x142b6d399: shr rax, cl
    rax = t63;

    // 0x142b6d3a6: imul r11, rax
    r11 = t64;

    // 0x142b6d3aa: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x142b6d3ae: mov rdx, rax
    rdx = v5826;

    // 0x142b6d3b1: sub rdx, rcx
    rdx = t65;

    // 0x142b6d3b4: mov r14, r12
    r14 = v5432;

    // 0x142b6d3bb: sub r11, rcx
    r11 = t66;

    // 0x142b6d3be: add rcx, rdx
    rcx = v5839;

    // 0x142b6d3c1: sub r11, rdx
    r11 = v5857;

    // 0x142b6d3c8: add r11, rcx
    r11 = v5865;

    // 0x142b6d3cf: or r12, rbx
    r12 = v5145;

    // 0x142b6d3d2: or r12, r8
    r12 = v5464;

    // 0x142b6d3d5: mov rdx, r8
    rdx = v5464;

    // 0x142b6d3d8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3030;

    // 0x142b6d3ea: add r8, rcx
    r8 = v5926;

    // 0x142b6d3fb: imul r8, rax
    r8 = t67;

    // 0x142b6d3ff: sub rax, r10
    rax = t68;

    // 0x142b6d406: sub r8, r10
    r8 = t69;

    // 0x142b6d409: sub r8, rax
    r8 = v5965;

    // 0x142b6d410: mov r9, rdx
    r9 = v5918;

    // 0x142b6d417: add r8, rax
    r8 = v5961;

    // 0x142b6d41a: add r8, r10
    r8 = v5152;

    // 0x142b6d42a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2851;

    // 0x142b6d459: or rsi, r9
    rsi = v6063;

    // 0x142b6d45c: imul rsi, rcx
    rsi = v6035;

    // 0x142b6d470: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x142b6d477: sub rax, rdx
    rax = t70;

    // 0x142b6d484: add rcx, rax
    rcx = t71;

    // 0x142b6d498: add r10, rcx
    r10 = v6129;

    // 0x142b6d4af: add r12, rax
    r12 = v6143;

    // 0x142b6d4b2: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x142b6d4c1: mov rax, qword ptr [rbp - 0xc8]
    rax = v3013;

    // 0x142b6d4d6: mov rax, rcx
    rax = v6176;

    // 0x142b6d4dc: add rax, rax
    rax = v6182;

    // 0x142b6d4df: add rdx, rcx
    rdx = v6178;

    // 0x142b6d4e2: mov rdi, rdx
    rdi = v6197;

    // 0x142b6d4e5: sub rdx, rax
    rdx = v6197;

    // 0x142b6d4e8: mov r9, rcx
    r9 = v6176;

    // 0x142b6d4fe: mov rax, rcx
    rax = v6176;

    // 0x142b6d518: mov r13, qword ptr [rbp - 0x28]
    r13 = v4783;

    // 0x142b6d51c: mov r14, qword ptr [rbp - 0x50]
    r14 = v5042;

    // 0x142b6d52d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2945;

    // 0x142b6d534: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5611;

    // 0x142b6d53b: mov r9, qword ptr [rbp - 0x58]
    r9 = v5786;

    // 0x142b6d547: mov r9, qword ptr [rbp - 0x78]
    r9 = v5928;

    // 0x142b6d56e: mov r12, rcx
    r12 = v6312;

    // 0x142b6d58d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6159;

    // 0x142b6d591: sub rax, rdx
    rax = t72;

    // 0x142b6d594: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5432;

    // 0x142b6d59c: sub rcx, rdx
    rcx = t73;

    // 0x142b6d59f: add rdx, rax
    rdx = v6454;

    // 0x142b6d5a2: sub rcx, rax
    rcx = v6470;

    // 0x142b6d5a5: mov r8, qword ptr [rbp - 0x70]
    r8 = v5918;

    // 0x142b6d5ad: add rcx, rdx
    rcx = v6478;

    // 0x142b6d5c2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5568;

    // 0x142b6d5c9: add rax, qword ptr [rbp - 0x18]
    rax = t74;

    // 0x142b6d5db: add rcx, rax
    rcx = v6543;

    // 0x142b6d629: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5145;

    // 0x142b6d649: add rdx, rcx
    rdx = v6625;

    // 0x142b6d650: sub rcx, rdx
    rcx = v6621;

    // 0x142b6d65d: add rsi, rcx
    rsi = v6647;

    // 0x142b6d664: add rax, qword ptr [rbp - 0x30]
    rax = v4760;

    // 0x142b6d668: add rax, rdx
    rax = v6661;

    // 0x142b6d66b: add rax, rsi
    rax = v6669;

    // 0x142b6d685: pop rbp
    rbp = v2057;

    // 0x141172f04: mov rbp, rsp
    rbp = v6716;

    // 0x141172f0e: mov rcx, qword ptr [r12 + 0x48]
    rcx = v6351;

    // 0x141172f1a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v6006;

    // 0x141172f29: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v6592;

    // 0x141172f31: lea rax, [rdx + 0x48]
    rax = t75;

    // 0x141172f3f: and rax, r9
    rax = t76;

    // 0x141172f42: mov rsi, rdx
    rsi = v6751;

    // 0x141172f45: shr rsi, 0x23
    rsi = t77;

    // 0x141172f50: and rdx, r9
    rdx = t78;

    // 0x141172f5a: mov edx, esi
    rdx = t79;

    // 0x141172f5c: adc edx, 0
    rdx = t80;

    // 0x141172f5f: shl rdx, 0x23
    rdx = t81;

    // 0x141172f63: or rdx, rax
    rdx = t82;

    // 0x141172f7d: mov r8, rsi
    r8 = v6877;

    // 0x141172fb1: sub rsi, rdx
    rsi = t83;

    // 0x141172fb8: mov r8, qword ptr [r12 + 0x100]
    r8 = v6151;

    // 0x141172fd5: mov r8, rax
    r8 = v6954;

    // 0x141172fd8: mov r13, rax
    r13 = v6954;

    // 0x14117301d: setne r11b
    r11 = t84;

    // 0x141173031: mov rdi, qword ptr [r12]
    rdi = v6314;

    // 0x14117303c: mov rdi, qword ptr [r12 + 8]
    rdi = v6327;

    // 0x141173048: mov rdi, qword ptr [r12 + 0x30]
    rdi = v5885;

    // 0x141173054: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141173060: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14117306f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14117307e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14117308d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6091;

    // 0x14117309c: mov r8, qword ptr [r12 + 0xf8]
    r8 = v6133;

    // 0x1411730ab: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1411730ba: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1411730c9: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1411730d8: mov rdi, qword ptr [r12 + 0x170]
    rdi = v6500;

    // 0x1411730e7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v6545;

    // 0x1411730f6: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v6564;

    // 0x141173105: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v6577;

    // 0x141173118: seta dl
    rdx = t85;

    // 0x14117311b: or dl, al
    rdx = t86;

    // 0x14117312b: mov rdx, rsi
    rdx = v7331;

    // 0x14117313f: mov r11, rdx
    r11 = v7384;

    // 0x141173142: or r11, rax
    r11 = v7402;

    // 0x141173145: mov rax, rdx
    rax = v7384;

    // 0x14117314b: add rax, r13
    rax = v7415;

    // 0x141173152: mov rax, rsi
    rax = v7331;

    // 0x141173162: mov rcx, rax
    rcx = v7453;

    // 0x141173165: or rcx, rdx
    rcx = v7455;

    // 0x14117316b: lea rsi, [rax + rcx]
    rsi = v7466;

    // 0x141173176: add rax, rdx
    rax = v7455;

    // 0x141173193: mov r9, rsi
    r9 = v7476;

    // 0x14117319e: mov r10, rsi
    r10 = v7476;

    // 0x1411731fe: mov rdi, rax
    rdi = v7681;

    // 0x141173275: mov rdx, r8
    rdx = v7834;

    // 0x141173278: shl rdx, cl
    rdx = v7889;

    // 0x14117328d: mov rsi, rdx
    rsi = v7891;

    // 0x141173293: mov r14, rsi
    r14 = v7911;

    // 0x14117329d: mov r15, r14
    r15 = v7927;

    // 0x1411732b5: mov rax, r10
    rax = v7900;

    // 0x1411732c3: mov r9, r13
    r9 = v7976;

    // 0x1411732ca: add r9, r15
    r9 = v7959;

    // 0x1411732d7: and r15, rcx
    r15 = v7959;

    // 0x1411732dd: sub r10, rax
    r10 = v7900;

    // 0x1411732e0: mov rax, rdx
    rax = v7891;

    // 0x1411732f4: mov rdx, r10
    rdx = v8013;

    // 0x1411732fb: mov rcx, r14
    rcx = v7927;

    // 0x141173323: add r10, r14
    r10 = v7927;

    // 0x141173329: add rcx, rdx
    rcx = v8041;

    // 0x14117332c: add rcx, r10
    rcx = v8109;

    // 0x14117332f: add rcx, r13
    rcx = v8125;

    // 0x141173332: sub rcx, rdi
    rcx = v8133;

    // 0x141173338: sub rcx, rax
    rcx = v8141;

    // 0x14117333e: adc rcx, rsi
    rcx = v8156;

    // 0x141173341: mov r15, rcx
    r15 = v8172;

    // 0x141173355: mov r8, qword ptr [rbp - 0x38]
    r8 = v7384;

    // 0x141173359: lea r14, [r8 + rsi]
    r14 = v8196;

    // 0x14117335d: mov r13, r14
    r13 = v8200;

    // 0x141173363: mov rax, r15
    rax = v8189;

    // 0x141173366: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6954;

    // 0x14117336d: or rax, rdx
    rax = v8212;

    // 0x141173370: lea r11, [r15 + rdx]
    r11 = v8189;

    // 0x141173374: mov rdi, r11
    rdi = v8223;

    // 0x14117337a: mov r9, qword ptr [rbp - 0x40]
    r9 = v7423;

    // 0x141173381: add rbx, qword ptr [rbp - 0x20]
    rbx = v7581;

    // 0x141173395: mov r10, r11
    r10 = v8227;

    // 0x1411733a4: add rbx, r15
    rbx = v8189;

    // 0x1411733aa: sub rbx, r11
    rbx = v8308;

    // 0x1411733b1: mov rax, rdx
    rax = v8214;

    // 0x1411733b8: mov rsi, rax
    rsi = v8337;

    // 0x1411733bf: mov rax, r13
    rax = v8255;

    // 0x1411733fd: mov r15, r9
    r15 = v8464;

    // 0x141173400: sub r9, r11
    r9 = v8464;

    // 0x141173403: mov r11, r8
    r11 = v8346;

    // 0x14117340c: mov r8, rsi
    r8 = v8344;

    // 0x141173422: mov rdi, r11
    rdi = v8482;

    // 0x14117344c: mov rax, qword ptr [rbp - 0x40]
    rax = v8316;

    // 0x141173462: or rdi, rax
    rdi = v8638;

    // 0x141173465: mov r10, rdi
    r10 = v8684;

    // 0x141173472: mov r13, qword ptr [rbp - 0xc0]
    r13 = v7655;

    // 0x141173479: mov rdx, r13
    rdx = v8695;

    // 0x14117347c: xor rdx, rax
    rdx = v8693;

    // 0x141173483: mov rcx, rdx
    rcx = v8706;

    // 0x14117348a: mov r9, rdx
    r9 = v8706;

    // 0x14117349e: mov rdi, r13
    rdi = v8695;

    // 0x1411734a1: xor rdi, rsi
    rdi = v8735;

    // 0x1411734a8: mov rcx, rdi
    rcx = v8746;

    // 0x1411734af: mov r8, rdi
    r8 = v8746;

    // 0x1411734e1: mov rsi, r13
    rsi = v8695;

    // 0x1411734e4: xor rsi, rax
    rsi = v8813;

    // 0x1411734eb: mov rcx, rsi
    rcx = v8824;

    // 0x1411734f2: mov rdi, rsi
    rdi = v8824;

    // 0x14117352c: mov rsi, r13
    rsi = v8695;

    // 0x14117352f: xor rsi, rdx
    rsi = v8907;

    // 0x141173536: mov rcx, rsi
    rcx = v8918;

    // 0x14117353d: mov rdi, rsi
    rdi = v8918;

    // 0x141173577: sub rax, r10
    rax = v8997;

    // 0x14117357e: add rax, r10
    rax = v8691;

    // 0x141173588: sub rdx, rax
    rdx = v9030;

    // 0x1411735a9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6751;

    // 0x1411735b0: lea rdi, [rcx + 0x50]
    rdi = t87;

    // 0x1411735be: and rdi, r9
    rdi = t88;

    // 0x1411735c1: mov r8, rcx
    r8 = v9074;

    // 0x1411735c4: shr r8, 0x29
    r8 = t89;

    // 0x1411735cf: mov rsi, rcx
    rsi = v9074;

    // 0x1411735d2: mov r14, rcx
    r14 = v9074;

    // 0x1411735d5: and rsi, r9
    rsi = t90;

    // 0x1411735e2: mov esi, r8d
    rsi = t91;

    // 0x1411735e5: adc esi, 0
    rsi = t92;

    // 0x1411735f2: mov r10, qword ptr [rbp - 0x148]
    r10 = v7214;

    // 0x1411735f9: mov r9, r10
    r9 = v9151;

    // 0x1411735fc: xor r9, r8
    r9 = v9149;

    // 0x141173603: mov rcx, r9
    rcx = v9162;

    // 0x14117360a: mov r11, r9
    r11 = v9162;

    // 0x141173614: shl rsi, 0x29
    rsi = t93;

    // 0x141173618: or rsi, rdi
    rsi = t94;

    // 0x14117362c: mov r9, r10
    r9 = v9151;

    // 0x14117362f: xor r9, r8
    r9 = v9216;

    // 0x141173636: mov rcx, r9
    rcx = v9227;

    // 0x14117363d: mov rdi, r9
    rdi = v9227;

    // 0x141173651: mov rbx, r11
    rbx = v9212;

    // 0x14117365e: mov r9, r10
    r9 = v9151;

    // 0x141173661: mov r11, r10
    r11 = v9151;

    // 0x141173664: xor r9, r8
    r9 = v9276;

    // 0x14117366b: mov rcx, r9
    rcx = v9289;

    // 0x141173672: mov r10, r9
    r10 = v9289;

    // 0x141173693: mov r15, rbx
    r15 = v9274;

    // 0x1411736b1: sub rdi, rsi
    rdi = t95;

    // 0x1411736b6: or r8, rcx
    r8 = v9320;

    // 0x1411736c6: mov r9, r11
    r9 = v9280;

    // 0x1411736c9: xor r9, r8
    r9 = v9393;

    // 0x1411736d0: mov rcx, r9
    rcx = v9404;

    // 0x1411736d7: mov r10, r9
    r10 = v9404;

    // 0x141173706: imul rdi, rcx
    rdi = v9369;

    // 0x14117370a: sub rsi, rax
    rsi = v9198;

    // 0x14117370d: add rsi, rdi
    rsi = t96;

    // 0x141173710: add rax, rdx
    rax = v9040;

    // 0x141173713: sub rsi, rdx
    rsi = v9495;

    // 0x141173725: lea rcx, [r14 + 0x40]
    rcx = t97;

    // 0x141173733: and rcx, r15
    rcx = t98;

    // 0x141173736: mov r11, qword ptr [rbp - 0x50]
    r11 = v6797;

    // 0x14117373d: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6779;

    // 0x141173744: mov eax, ebx
    rax = t99;

    // 0x141173746: adc eax, 0
    rax = t100;

    // 0x141173749: shl rax, 0x23
    rax = t101;

    // 0x14117374d: or rax, rcx
    rax = t102;

    // 0x141173764: mov r8, r13
    r8 = v8695;

    // 0x141173767: xor r8, rdi
    r8 = v9608;

    // 0x14117376e: mov rcx, r8
    rcx = v9619;

    // 0x141173775: mov rsi, r8
    rsi = v9619;

    // 0x14117378c: mov r10, r13
    r10 = v8695;

    // 0x14117378f: xor r10, r9
    r10 = v9655;

    // 0x141173796: mov rcx, r10
    rcx = v9666;

    // 0x14117379d: mov r8, r10
    r8 = v9666;

    // 0x1411737bf: mov r9, r13
    r9 = v8695;

    // 0x1411737c2: xor r9, rdi
    r9 = v9717;

    // 0x1411737c9: mov rcx, r9
    rcx = v9728;

    // 0x1411737d0: mov r10, r9
    r10 = v9728;

    // 0x14117380b: mov r9, r13
    r9 = v8695;

    // 0x14117380e: xor r9, r8
    r9 = v9800;

    // 0x141173815: mov rcx, r9
    rcx = v9811;

    // 0x14117381c: mov r10, r9
    r10 = v9811;

    // 0x141173844: sub rsi, rax
    rsi = t103;

    // 0x141173863: imul rcx, rsi
    rcx = v9869;

    // 0x141173867: lea rsi, [r14 + 0x38]
    rsi = t104;

    // 0x14117386b: and rsi, r15
    rsi = t105;

    // 0x141173871: mov edx, ebx
    rdx = t106;

    // 0x141173873: adc edx, 0
    rdx = t107;

    // 0x141173876: add rcx, rax
    rcx = t108;

    // 0x141173879: shl rdx, 0x23
    rdx = t109;

    // 0x14117387d: sub rsi, rcx
    rsi = t110;

    // 0x141173880: add rsi, rdx
    rsi = t111;

    // 0x14117388f: sub rax, rcx
    rax = t112;

    // 0x141173892: sub rax, rsi
    rax = v9994;

    // 0x141173895: mov r8, rax
    r8 = v10002;

    // 0x141173898: add rsi, rcx
    rsi = v9957;

    // 0x1411738ac: mov rdi, r13
    rdi = v8695;

    // 0x1411738af: mov rsi, r13
    rsi = v8695;

    // 0x1411738b2: xor rsi, rax
    rsi = v10031;

    // 0x1411738b9: mov rcx, rsi
    rcx = v10044;

    // 0x1411738c0: mov rdx, rsi
    rdx = v10044;

    // 0x1411738d7: xor rdi, rsi
    rdi = v10080;

    // 0x1411738de: mov rcx, rdi
    rcx = v10089;

    // 0x1411738e5: mov r9, rdi
    r9 = v10089;

    // 0x141173a10: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7331;

    // 0x141173a21: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7655;

    // 0x141173a2e: mov r8, rcx
    r8 = v10598;

    // 0x141173a3d: mov rax, rdx
    rax = v10578;

    // 0x141173a54: mov r12, qword ptr [rbp - 0x10]
    r12 = v10162;

    // 0x141173a58: or rdx, r12
    rdx = v10654;

    // 0x141173a62: mov rdx, r12
    rdx = v10654;

    // 0x141173a7e: mov r9, qword ptr [rbp - 0x60]
    r9 = v7681;

    // 0x141173a9d: mov r15, r9
    r15 = v10716;

    // 0x141173b11: mov r13, qword ptr [rbp - 0x48]
    r13 = v7834;

    // 0x141173b15: shl r13, cl
    r13 = v10977;

    // 0x141173b18: mov r11, r13
    r11 = v10979;

    // 0x141173b23: mov rcx, r12
    rcx = v10654;

    // 0x141173b26: mov r10, r12
    r10 = v10654;

    // 0x141173b2d: mov rdi, r10
    rdi = v11001;

    // 0x141173b33: imul rdi, r11
    rdi = v11010;

    // 0x141173b37: mov r8, r11
    r8 = v10990;

    // 0x141173b3a: mov r9, r11
    r9 = v10990;

    // 0x141173b3d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10678;

    // 0x141173b41: imul r9, rsi
    r9 = v11025;

    // 0x141173b4c: imul r8, rcx
    r8 = v11038;

    // 0x141173b50: mov rdx, r8
    rdx = v11045;

    // 0x141173b57: mov r12, r13
    r12 = v10979;

    // 0x141173b61: mov r14, r12
    r14 = v11067;

    // 0x141173b68: mov rax, rsi
    rax = v11025;

    // 0x141173b6b: mov rsi, r14
    rsi = v11076;

    // 0x141173b72: add rsi, r9
    rsi = v11027;

    // 0x141173b75: mov r15, rsi
    r15 = v11091;

    // 0x141173b7b: mov rdx, r12
    rdx = v11067;

    // 0x141173b86: imul r10, r13
    r10 = v11115;

    // 0x141173b8e: mov r11, r13
    r11 = v11126;

    // 0x141173bd0: add r10, r12
    r10 = v11122;

    // 0x141173bd3: add r13, rax
    r13 = v11195;

    // 0x141173bd6: add r13, r10
    r13 = v11216;

    // 0x141173bd9: add rdi, rdx
    rdi = v11017;

    // 0x141173bdc: add rdi, r8
    rdi = v11240;

    // 0x141173bdf: add r11, r14
    r11 = v11181;

    // 0x141173be2: add r11, rdi
    r11 = v11248;

    // 0x141173bec: adc r11, rcx
    r11 = v11264;

    // 0x141173bf9: mov r13, r11
    r13 = v11295;

    // 0x141173c0d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10133;

    // 0x141173c21: mov rbx, rdx
    rbx = v11343;

    // 0x141173c42: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6894;

    // 0x141173c46: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10217;

    // 0x141173c53: mov rdi, rsi
    rdi = v11389;

    // 0x141173c56: mov r8, rcx
    r8 = v11383;

    // 0x141173c5e: mov rcx, r13
    rcx = v11323;

    // 0x141173c75: mov r14, r13
    r14 = v11323;

    // 0x141173c78: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6954;

    // 0x141173c7f: or r14, rcx
    r14 = v11432;

    // 0x141173c89: mov r9, qword ptr [rbp - 0x90]
    r9 = v10578;

    // 0x141173c90: mov r10, qword ptr [rbp - 0x10]
    r10 = v10162;

    // 0x141173c94: add r9, r10
    r9 = v11456;

    // 0x141173c9e: mov r10, r9
    r10 = v11458;

    // 0x141173cab: add rcx, r9
    rcx = v11458;

    // 0x141173cb5: add rcx, r13
    rcx = v11323;

    // 0x141173cbf: mov r9, rcx
    r9 = v11521;

    // 0x141173cc9: mov rcx, rbx
    rcx = v11351;

    // 0x141173cdf: mov r9, r8
    r9 = v11398;

    // 0x141173ce5: mov r12, qword ptr [rbp - 0xd0]
    r12 = v10283;

    // 0x141173d55: mov r10, r12
    r10 = v11604;

    // 0x141173d7f: mov rax, qword ptr [rbp - 0x28]
    rax = v7331;

    // 0x141173d8c: lea rdi, [rax + rdx]
    rdi = v11375;

    // 0x141173d90: or rdx, rax
    rdx = v11375;

    // 0x141173d93: mov r9, rdi
    r9 = v11881;

    // 0x141173d99: mov r8, rdi
    r8 = v11892;

    // 0x141173da4: mov r14, qword ptr [rbp - 0x58]
    r14 = v11343;

    // 0x141173da8: mov rdx, r14
    rdx = v11911;

    // 0x141173daf: mov rcx, rdx
    rcx = v11915;

    // 0x141173db9: mov r11, r8
    r11 = v11904;

    // 0x141173dbc: mov r15, qword ptr [rbp - 0x60]
    r15 = v11564;

    // 0x141173dd4: mov rbx, r11
    rbx = v11959;

    // 0x141173ddb: mov rsi, rdi
    rsi = v11892;

    // 0x141173de5: mov r10, rsi
    r10 = v11981;

    // 0x141173dec: mov r15, r10
    r15 = v11990;

    // 0x141173df3: add r15, r8
    r15 = v11939;

    // 0x141173df6: mov r12, r15
    r12 = v12003;

    // 0x141173df9: add r15, rbx
    r15 = v11965;

    // 0x141173e19: mov rbx, rsi
    rbx = v11981;

    // 0x141173e4c: mov r8, rdi
    r8 = v12109;

    // 0x141173e8c: add rdx, rsi
    rdx = v12063;

    // 0x141173e8f: add rdx, r14
    rdx = v12202;

    // 0x141173e92: add rdx, rdi
    rdx = v12213;

    // 0x141173e95: add rcx, qword ptr [rbp - 0xd0]
    rcx = v12048;

    // 0x141173e9c: add rcx, r11
    rcx = v12067;

    // 0x141173e9f: add rcx, r10
    rcx = v12074;

    // 0x141173eac: add rcx, rax
    rcx = v12198;

    // 0x141173eaf: add rcx, rdx
    rcx = v12265;

    // 0x141173eb2: mov rdx, rcx
    rdx = v12296;

    // 0x141173eb9: or rdx, r15
    rdx = v12030;

    // 0x141173ebc: mov r14, qword ptr [rbp - 0x180]
    r14 = v11458;

    // 0x141173eca: add r13, qword ptr [rbp - 0xb8]
    r13 = v11323;

    // 0x141173ed1: mov rax, r13
    rax = v12330;

    // 0x141173edb: mov rdi, r13
    rdi = v12340;

    // 0x141173ee1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11521;

    // 0x141173ee5: sub rsi, r13
    rsi = v12357;

    // 0x141173eff: mov r13, rsi
    r13 = v12359;

    // 0x141173f08: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10162;

    // 0x141173f10: mov r15, qword ptr [rbp - 0x90]
    r15 = v10578;

    // 0x141173f21: mov r10, rsi
    r10 = v12410;

    // 0x141173f24: mov r11, qword ptr [rbp - 0x178]
    r11 = v11295;

    // 0x141173f31: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8344;

    // 0x141173f4d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v11479;

    // 0x141173f8b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11542;

    // 0x141173f98: mov rax, r13
    rax = v12392;

    // 0x141173fc3: mov rax, qword ptr [rbp - 0x38]
    rax = v8691;

    // 0x141173fc7: sub r12, rax
    r12 = v12401;

    // 0x141173fca: add r12, rcx
    r12 = v12696;

    // 0x141173fcd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8979;

    // 0x141173fd5: add r12, rax
    r12 = v12703;

    // 0x141173fe6: mov r9, qword ptr [rbp - 0x70]
    r9 = v6764;

    // 0x141173fed: mov r14, qword ptr [rbp - 0x160]
    r14 = v7188;

    // 0x14117400b: mov r11, qword ptr [rbp - 0x18]
    r11 = v9881;

    // 0x14117400f: mov rdi, r11
    rdi = v12779;

    // 0x141174012: or rdi, rcx
    rdi = v12781;

    // 0x141174015: mov r12, rcx
    r12 = v12721;

    // 0x14117401c: imul rdi, rcx
    rdi = v12792;

    // 0x141174020: mov rsi, rdi
    rsi = v12794;

    // 0x141174030: mov rcx, r10
    rcx = v12761;

    // 0x141174056: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9465;

    // 0x14117405a: imul r8, rbx
    r8 = v12821;

    // 0x141174064: mov r8, qword ptr [rbp - 0x30]
    r8 = v6877;

    // 0x14117406c: sub rdi, rax
    rdi = v12877;

    // 0x14117407c: mov rdi, r14
    rdi = v12757;

    // 0x141174082: add rsi, rax
    rsi = v12911;

    // 0x141174085: mov r13, qword ptr [rbp - 0x20]
    r13 = v9061;

    // 0x14117408d: add rsi, rdx
    rsi = v12919;

    // 0x1411740a1: mov r14, qword ptr [rbp - 0x108]
    r14 = v7240;

    // 0x1411740a8: sub r14, rdi
    r14 = t113;

    // 0x1411740ab: mov r15, rdi
    r15 = v12909;

    // 0x1411740be: lea rsi, [rax + r14]
    rsi = t114;

    // 0x1411740d2: sub r14, rcx
    r14 = t115;

    // 0x1411740df: add rdi, r14
    rdi = t116;

    // 0x1411740e2: mov r14, r11
    r14 = v12779;

    // 0x1411740e5: imul rsi, r11
    rsi = v12991;

    // 0x1411740e9: sub r10, rsi
    r10 = t117;

    // 0x1411740ec: sub rax, rsi
    rax = t118;

    // 0x1411740ef: add rsi, rdx
    rsi = t119;

    // 0x1411740f2: imul rdi, rbx
    rdi = v13020;

    // 0x1411740f6: mov r11, rbx
    r11 = v12863;

    // 0x1411740f9: sub rcx, rsi
    rcx = t120;

    // 0x1411740fc: add rcx, rdi
    rcx = t121;

    // 0x1411740ff: mov rdx, r10
    rdx = v13034;

    // 0x141174106: sub rax, rdx
    rax = v13042;

    // 0x141174109: mov r10, r8
    r10 = v12885;

    // 0x141174110: sub rcx, rdx
    rcx = v13072;

    // 0x141174113: mov rdi, rdx
    rdi = v13082;

    // 0x141174116: sub rcx, rax
    rcx = v13100;

    // 0x141174123: add rdx, rcx
    rdx = t122;

    // 0x141174126: add rsi, r15
    rsi = t123;

    // 0x141174129: add rsi, rdi
    rsi = v13128;

    // 0x14117412c: add rsi, rax
    rsi = v13136;

    // 0x141174133: add rsi, rdx
    rsi = v13144;

    // 0x14117414a: mov rax, qword ptr [rbp - 0xa0]
    rax = v6751;

    // 0x141174151: lea rsi, [rax + 0x108]
    rsi = t124;

    // 0x141174162: and rsi, rax
    rsi = t125;

    // 0x141174169: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6779;

    // 0x141174170: adc edx, 0
    rdx = t126;

    // 0x141174173: shl rdx, 0x23
    rdx = t127;

    // 0x141174181: mov r8, qword ptr [rbp - 0x110]
    r8 = v7175;

    // 0x14117418b: add rsi, rax
    rsi = t128;

    // 0x14117418e: add rsi, rdx
    rsi = t129;

    // 0x14117419b: sub rsi, rcx
    rsi = t130;

    // 0x1411741a5: sub rax, rsi
    rax = v13273;

    // 0x1411741a8: add rsi, rcx
    rsi = v13177;

    // 0x1411741bf: sub rcx, rax
    rcx = v13310;

    // 0x1411741d2: add rsi, rax
    rsi = v13336;

    // 0x1411741d9: add rsi, rdx
    rsi = v13344;

    // 0x1411741ed: mov rbx, r9
    rbx = v12748;

    // 0x14117424a: imul rax, r14
    rax = v13405;

    // 0x14117424e: mov rsi, r14
    rsi = v13028;

    // 0x141174295: imul r9, r11
    r9 = v13528;

    // 0x1411742a0: mov r14, r12
    r14 = v12790;

    // 0x1411742a3: sub rdi, rdx
    rdi = v13548;

    // 0x1411742b3: add rdx, rcx
    rdx = v13480;

    // 0x1411742c7: add rcx, rax
    rcx = v13590;

    // 0x1411742db: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7655;

    // 0x1411742e2: xor rdx, rax
    rdx = v13621;

    // 0x1411742e9: mov rcx, rdx
    rcx = v13632;

    // 0x1411742f0: mov rdi, rdx
    rdi = v13632;

    // 0x141174308: mov r15, rdi
    r15 = v13672;

    // 0x141174319: mov r11, qword ptr [rbp - 0x68]
    r11 = v6894;

    // 0x14117431d: mov rdx, r11
    rdx = v13694;

    // 0x141174327: mov rcx, rdx
    rcx = v13705;

    // 0x14117432e: mov rax, rdx
    rax = v13705;

    // 0x141174345: mov r9, r11
    r9 = v13694;

    // 0x14117434f: mov rcx, r9
    rcx = v13752;

    // 0x141174356: mov rdx, r9
    rdx = v13752;

    // 0x141174378: mov r8, r11
    r8 = v13694;

    // 0x141174382: mov rcx, r8
    rcx = v13814;

    // 0x141174389: mov r9, r8
    r9 = v13814;

    // 0x1411743cb: mov r13, rsi
    r13 = v13470;

    // 0x1411743ce: imul r12, rsi
    r12 = v13883;

    // 0x1411743dc: imul r13, r8
    r13 = v13891;

    // 0x1411743f0: mov r10, rsi
    r10 = v13907;

    // 0x141174407: mov r9, r11
    r9 = v13694;

    // 0x141174411: mov rcx, r9
    rcx = v13944;

    // 0x141174418: mov r11, r9
    r11 = v13944;

    // 0x141174422: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10012;

    // 0x141174429: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10246;

    // 0x141174430: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12727;

    // 0x141174454: mov rdi, rcx
    rdi = v14025;

    // 0x141174461: mov r15, qword ptr [rbp - 0x118]
    r15 = v7318;

    // 0x141174468: mov rsi, r15
    rsi = v14031;

    // 0x141174472: mov rcx, rsi
    rcx = v14042;

    // 0x141174479: mov rdx, rsi
    rdx = v14042;

    // 0x14117449b: mov rsi, r15
    rsi = v14031;

    // 0x1411744a5: mov rcx, rsi
    rcx = v14111;

    // 0x1411744ac: mov r8, rsi
    r8 = v14111;

    // 0x1411744d7: mov r8, r15
    r8 = v14031;

    // 0x1411744e1: mov rcx, r8
    rcx = v14178;

    // 0x1411744e8: mov r9, r8
    r9 = v14178;

    // 0x141174509: mov rcx, r14
    rcx = v13560;

    // 0x14117450c: or rcx, rdi
    rcx = v14071;

    // 0x141174520: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6877;

    // 0x14117452a: mov r8, r13
    r8 = v13893;

    // 0x14117452d: sub r8, r10
    r8 = v14291;

    // 0x14117453d: mov rbx, r8
    rbx = v14293;

    // 0x141174555: mov r8, r15
    r8 = v14031;

    // 0x14117455f: mov rcx, r8
    rcx = v14337;

    // 0x141174566: mov r9, r8
    r9 = v14337;

    // 0x14117456d: shr r9, cl
    r9 = v14352;

    // 0x14117458f: mov r9, rcx
    r9 = v14408;

    // 0x14117459c: mov r8, r15
    r8 = v14031;

    // 0x1411745a6: mov rcx, r8
    rcx = v14423;

    // 0x1411745ad: mov r10, r8
    r10 = v14423;

    // 0x1411745be: mov rsi, r9
    rsi = v14454;

    // 0x1411745da: sub rdx, r13
    rdx = v14503;

    // 0x1411745e7: mov r9, r15
    r9 = v14031;

    // 0x1411745f1: mov rcx, r9
    rcx = v14524;

    // 0x1411745f8: mov rax, r9
    rax = v14524;

    // 0x141174620: mov r9, r15
    r9 = v14031;

    // 0x14117462a: mov rcx, r9
    rcx = v14585;

    // 0x141174631: mov rdx, r9
    rdx = v14585;

    // 0x14117465c: mov r9, r15
    r9 = v14031;

    // 0x141174666: mov rcx, r9
    rcx = v14652;

    // 0x14117466d: mov r11, r9
    r11 = v14652;

    // 0x1411746a3: mov r9, r15
    r9 = v14031;

    // 0x1411746ad: mov rcx, r9
    rcx = v14732;

    // 0x1411746b4: mov r11, r9
    r11 = v14732;

    // 0x1411746dd: mov r10, rcx
    r10 = v14803;

    // 0x1411746ea: mov rsi, r15
    rsi = v14031;

    // 0x1411746f4: mov rcx, rsi
    rcx = v14818;

    // 0x1411746fb: mov rdi, rsi
    rdi = v14818;

    // 0x14117472f: sub rax, r13
    rax = v14907;

    // 0x141174732: sub rax, r14
    rax = v14909;

    // 0x141174751: mov rax, rbx
    rax = v14311;

    // 0x141174754: sub rax, rcx
    rax = v14952;

    // 0x141174757: sub rax, r9
    rax = v14954;

    // 0x141174771: mov rsi, qword ptr [rbp - 0x168]
    rsi = v9523;

    // 0x141174778: mov rdx, rsi
    rdx = v14982;

    // 0x14117477b: xor rdx, r15
    rdx = v14980;

    // 0x141174782: mov rcx, rdx
    rcx = v14993;

    // 0x141174789: mov rax, rdx
    rax = v14993;

    // 0x14117479d: mov r8, rsi
    r8 = v14982;

    // 0x1411747a0: mov r10, rsi
    r10 = v14982;

    // 0x1411747a3: xor r8, rdi
    r8 = v15022;

    // 0x1411747aa: mov rcx, r8
    rcx = v15035;

    // 0x1411747b1: mov rsi, r8
    rsi = v15035;

    // 0x1411747e3: mov rdx, r10
    rdx = v15026;

    // 0x1411747e6: xor rdx, rax
    rdx = v15102;

    // 0x1411747ed: mov rcx, rdx
    rcx = v15113;

    // 0x1411747f4: mov rdi, rdx
    rdi = v15113;

    // 0x1411747fb: shr rdi, cl
    rdi = v15128;

    // 0x14117481f: mov rdi, r10
    rdi = v15026;

    // 0x141174822: xor rdi, rdx
    rdi = v15169;

    // 0x141174829: mov rcx, rdi
    rcx = v15180;

    // 0x141174830: mov r8, rdi
    r8 = v15180;

    // 0x141174854: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9061;

    // 0x14117485a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6764;

    // 0x141174867: mov r15, rdx
    r15 = v15256;

    // 0x14117487b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12933;

    // 0x14117487f: mov r10, qword ptr [rax + rcx]
    r10 = v13977;

    // 0x141174898: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7214;

    // 0x14117489f: xor rdx, r8
    rdx = v15299;

    // 0x1411748a6: mov rcx, rdx
    rcx = v15310;

    // 0x1411748ad: mov rsi, rdx
    rsi = v15310;

    // 0x1411748b9: mov rdi, rax
    rdi = v15339;

    // 0x1411748d5: sub rsi, r13
    rsi = v15377;

    // 0x1411748d8: sub rsi, r14
    rsi = v15385;

    // 0x1411748db: sub rsi, r9
    rsi = v15393;

    // 0x1411748de: sub rsi, r11
    rsi = v15401;

    // 0x1411748f5: add r12, qword ptr [rbp - 0x100]
    r12 = v15427;

    // 0x1411748fc: add r12, qword ptr [rbp - 0xf8]
    r12 = v15435;

    // 0x141174903: add r12, r9
    r12 = v15443;

    // 0x141174906: add r12, r11
    r12 = v15451;

    // 0x14117491a: add rcx, rax
    rcx = v15469;

    // 0x141174921: mov r11, rbx
    r11 = v15247;

    // 0x14117492d: mov rsi, r10
    rsi = v15286;

    // 0x141174933: mov r8, qword ptr [rbp - 0x98]
    r8 = v6779;

    // 0x14117493a: mov ecx, r8d
    rcx = t131;

    // 0x141174942: or ecx, ebx
    rcx = t132;

    // 0x141174944: mov rax, qword ptr [rbp - 0xa0]
    rax = v6751;

    // 0x14117494b: lea rdx, [rax - 1]
    rdx = t133;

    // 0x14117494f: mov rdi, rdx
    rdi = v15545;

    // 0x14117495c: and rdi, r9
    rdi = t134;

    // 0x141174964: setne al
    rax = t135;

    // 0x141174967: add eax, r8d
    rax = t136;

    // 0x14117496a: mov r8, qword ptr [rbp - 0x50]
    r8 = v6797;

    // 0x141174971: sbb eax, ecx
    rax = t137;

    // 0x141174973: add eax, ebx
    rax = t138;

    // 0x141174975: shl rax, 0x23
    rax = t139;

    // 0x141174979: or rax, r8
    rax = t140;

    // 0x14117497c: sub rax, rsi
    rax = v15619;

    // 0x14117497f: imul rax, qword ptr [rbp - 0x18]
    rax = v15626;

    // 0x141174984: add rax, rsi
    rax = v15634;

    // 0x141174991: mov r8, r11
    r8 = v15500;

    // 0x141174997: sub rcx, rax
    rcx = t141;

    // 0x1411749a4: add rsi, rcx
    rsi = t142;

    // 0x1411749a7: mov r13, qword ptr [rbp - 0x28]
    r13 = v14236;

    // 0x1411749af: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v7292;

    // 0x1411749b6: sub r14, rax
    r14 = t143;

    // 0x1411749b9: sub r14, rsi
    r14 = v15683;

    // 0x1411749c1: lea rdi, [rax + rsi]
    rdi = v15638;

    // 0x1411749c5: add rdi, r14
    rdi = v15703;

    // 0x1411749c8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14849;

    // 0x1411749cf: or rcx, qword ptr [rbp - 0x90]
    rcx = v14454;

    // 0x1411749da: mov r11, qword ptr [rbp - 0x120]
    r11 = v7136;

    // 0x1411749e1: sub r11, rax
    r11 = t144;

    // 0x1411749e4: sub r11, rsi
    r11 = v15735;

    // 0x1411749e7: sub r11, r14
    r11 = v15743;

    // 0x1411749f7: mov r8, r10
    r8 = v15286;

    // 0x1411749fd: add rdi, r11
    rdi = v15705;

    // 0x141174a00: sub r8, rax
    r8 = t145;

    // 0x141174a03: sub r8, rsi
    r8 = v15797;

    // 0x141174a06: sub r8, r14
    r8 = v15805;

    // 0x141174a09: sub r8, r11
    r8 = v15813;

    // 0x141174a10: add rdi, r8
    rdi = v15789;

    // 0x141174a18: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v9089;

    // 0x141174a1f: mov ebx, r12d
    rbx = t146;

    // 0x141174a22: or ebx, ecx
    rbx = t147;

    // 0x141174a2e: and rdx, r15
    rdx = t148;

    // 0x141174a37: setne r9b
    r9 = t149;

    // 0x141174a3b: add r9d, r12d
    r9 = t150;

    // 0x141174a3e: mov r15, qword ptr [rbp - 0x140]
    r15 = v9111;

    // 0x141174a48: sbb r9d, ebx
    r9 = t151;

    // 0x141174a4b: add r9d, ecx
    r9 = t152;

    // 0x141174a4e: sub r15, rax
    r15 = t153;

    // 0x141174a51: mov rax, r15
    rax = v15919;

    // 0x141174a54: shl r9, 0x29
    r9 = t154;

    // 0x141174a58: add rax, r9
    rax = t155;

    // 0x141174a5b: sub rax, rsi
    rax = v15936;

    // 0x141174a5e: sub rax, r14
    rax = v15944;

    // 0x141174a61: sub rax, r11
    rax = v15952;

    // 0x141174a64: sub rax, r8
    rax = v15960;

    // 0x141174a67: mov rbx, qword ptr [rbp - 0x20]
    rbx = v15339;

    // 0x141174a6f: add rax, rdi
    rax = v15833;

    // 0x141174a79: mov rax, qword ptr [rbp - 0xf0]
    rax = v12661;

    // 0x141174a84: add rax, qword ptr [rbp - 0x48]
    rax = v12635;

    // 0x141174a96: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6764;

    // 0x141174aa2: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6751;

    // 0x141174aa9: mov rdx, r11
    rdx = v16043;

    // 0x141174aac: shr rdx, cl
    rdx = t156;

    // 0x141174aaf: mov rax, rdx
    rax = v16047;

    // 0x141174ab2: mov r9, qword ptr [rbp - 0x128]
    r9 = v7253;

    // 0x141174ab9: sub rax, r9
    rax = t157;

    // 0x141174abc: imul rax, qword ptr [rbp - 0x18]
    rax = v16058;

    // 0x141174ac1: add r9, rax
    r9 = t158;

    // 0x141174ac4: sub rdi, r9
    rdi = t159;

    // 0x141174acb: mov r8, qword ptr [rbp - 0x130]
    r8 = v7149;

    // 0x141174ad2: sub r8, r9
    r8 = t160;

    // 0x141174add: mov rsi, r11
    rsi = v16043;

    // 0x141174ae0: shr rsi, cl
    rsi = t161;

    // 0x141174aea: sub rsi, r9
    rsi = t162;

    // 0x141174aed: lea rcx, [r9 + rdi]
    rcx = v16070;

    // 0x141174af1: sub r8, rdi
    r8 = v16092;

    // 0x141174af4: add rax, rdi
    rax = v16066;

    // 0x141174af7: sub rsi, rdi
    rsi = v16137;

    // 0x141174afa: mov r9, qword ptr [rbp - 0x50]
    r9 = v15715;

    // 0x141174afe: or r9, qword ptr [rbp - 0x10]
    r9 = v14273;

    // 0x141174b02: mov rdi, r8
    rdi = v16147;

    // 0x141174b09: add rcx, rdi
    rcx = v16145;

    // 0x141174b0c: add rax, rdi
    rax = v16155;

    // 0x141174b0f: sub rsi, rdi
    rsi = v16163;

    // 0x141174b12: neg rax
    rax = t163;

    // 0x141174b15: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15256;

    // 0x141174b1d: add rcx, rax
    rcx = v16186;

    // 0x141174b20: sub rsi, rax
    rsi = v16202;

    // 0x141174b27: add rsi, rcx
    rsi = v16224;

    // 0x141174b43: mov rsi, r9
    rsi = v16173;

    // 0x141174b46: or rsi, rdi
    rsi = v16218;

    // 0x141174b49: mov rcx, rbx
    rcx = v15976;

    // 0x141174b4c: or rcx, rsi
    rcx = v16271;

    // 0x141174b5a: add rax, qword ptr [rbp - 0x68]
    rax = v6894;

    // 0x141174b62: mov r15, qword ptr [rbp - 0x168]
    r15 = v9523;

    // 0x141174b69: mov r13, r15
    r13 = v16321;

    // 0x141174b7d: mov rcx, r15
    rcx = v16321;

    // 0x141174b8a: or rcx, rdi
    rcx = v16353;

    // 0x141174b8d: mov r12, r15
    r12 = v16321;

    // 0x141174b96: lea r11, [r15 + rcx]
    r11 = v16372;

    // 0x141174baa: lea r14, [r15 + rdi]
    r14 = v16353;

    // 0x141174bb1: mov rdi, rax
    rdi = v16389;

    // 0x141174bb4: mov rcx, r14
    rcx = v16400;

    // 0x141174bcc: mov r8, qword ptr [rbp - 0x108]
    r8 = v13156;

    // 0x141174c12: or r14, r11
    r14 = v16391;

    // 0x141174c15: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v7162;

    // 0x141174c1c: mov r12, rdi
    r12 = v16531;

    // 0x141174c1f: sub r12, r14
    r12 = t164;

    // 0x141174c22: or r9, qword ptr [rbp - 0x38]
    r9 = v14071;

    // 0x141174c26: or r9, qword ptr [rbp - 0x40]
    r9 = v8979;

    // 0x141174c2a: mov r8, qword ptr [rbp - 0x18]
    r8 = v9881;

    // 0x141174c2e: or r9, r8
    r9 = v16557;

    // 0x141174c31: mov rcx, r9
    rcx = v16559;

    // 0x141174c34: mov rbx, qword ptr [rbp - 0x30]
    rbx = v15256;

    // 0x141174c38: or rcx, rbx
    rcx = v16566;

    // 0x141174c3b: mov rax, qword ptr [rbp - 0x20]
    rax = v15339;

    // 0x141174c3f: or rcx, rax
    rcx = v16570;

    // 0x141174c42: imul rcx, r12
    rcx = v16535;

    // 0x141174c46: add rcx, r14
    rcx = t165;

    // 0x141174c4d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6751;

    // 0x141174c54: sub rdx, rcx
    rdx = t166;

    // 0x141174c57: imul rdx, r8
    rdx = v16611;

    // 0x141174c65: imul r12, rcx
    r12 = t167;

    // 0x141174c69: sub r12, rdx
    r12 = t168;

    // 0x141174c71: add r12, rdx
    r12 = v16619;

    // 0x141174c74: lea rdx, [r12 + rcx]
    rdx = t169;

    // 0x141174c78: neg r12
    r12 = t170;

    // 0x141174c7f: sub r12, rcx
    r12 = t171;

    // 0x141174c82: add r12, qword ptr [rbp - 0x120]
    r12 = t172;

    // 0x141174c89: add rdx, rsi
    rdx = v16649;

    // 0x141174c8c: sub r12, rsi
    r12 = v16671;

    // 0x141174c93: add r12, rdx
    r12 = v16679;

    // 0x141174c96: mov rdx, r10
    rdx = v15286;

    // 0x141174cb6: and r14, rcx
    r14 = v16729;

    // 0x141174cc3: mov rdx, r10
    rdx = v15286;

    // 0x141174cd5: or rax, rdx
    rax = v16765;

    // 0x141174cd8: mov rcx, r10
    rcx = v15286;

    // 0x141174cdb: mov rsi, rdi
    rsi = v16531;

    // 0x141174cde: or rcx, rdi
    rcx = v16531;

    // 0x141174ce1: lea rdx, [r10 + rdi]
    rdx = v16531;

    // 0x141174ce5: mov r14, rdx
    r14 = v16821;

    // 0x141174ceb: mov r11, qword ptr [rbp - 0x150]
    r11 = v7201;

    // 0x141174cf2: sub r11, rax
    r11 = v16833;

    // 0x141174cf5: imul r9, r11
    r9 = v16835;

    // 0x141174d03: and rdi, r8
    rdi = t173;

    // 0x141174d06: and r14, r8
    r14 = t174;

    // 0x141174d09: shr rsi, 0x29
    rsi = t175;

    // 0x141174d14: or ecx, esi
    rcx = t176;

    // 0x141174d19: adc r10d, esi
    r10 = t177;

    // 0x141174d22: sbb r10d, ecx
    r10 = t178;

    // 0x141174d2f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v13356;

    // 0x141174d36: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v13602;

    // 0x141174d41: shl r10, 0x29
    r10 = t179;

    // 0x141174d45: or r10, rdx
    r10 = v16945;

    // 0x141174d48: sub r10, rax
    r10 = v16952;

    // 0x141174d4b: add rax, r9
    rax = v16843;

    // 0x141174d4e: sub r10, r9
    r10 = t180;

    // 0x141174d51: sub r11, r9
    r11 = t181;

    // 0x141174d54: mov r8, rbx
    r8 = v16568;

    // 0x141174d5b: add rax, r10
    rax = v16967;

    // 0x141174d5e: sub r11, r10
    r11 = v16983;

    // 0x141174d61: mov r14, qword ptr [rbp - 0x20]
    r14 = v15339;

    // 0x141174d69: add r11, rax
    r11 = v16997;

    // 0x141174d7d: mov r11, qword ptr [rbp - 0x70]
    r11 = v6764;

    // 0x141174da1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9881;

    // 0x141174da5: imul rax, rdx
    rax = v17068;

    // 0x141174dac: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7214;

    // 0x141174dc3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14071;

    // 0x141174dc7: or rdx, qword ptr [rbp - 0x10]
    rdx = v14273;

    // 0x141174dcf: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8979;

    // 0x141174dd3: or rdx, rdi
    rdx = v17130;

    // 0x141174dda: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v7305;

    // 0x141174de4: sub r9, rdx
    r9 = v17145;

    // 0x141174dea: mov rbx, qword ptr [rbp - 0x50]
    rbx = v15715;

    // 0x141174df2: sub rsi, rdx
    rsi = v17102;

    // 0x141174df5: sub rsi, r9
    rsi = v17175;

    // 0x141174df8: mov r10, r9
    r10 = v17171;

    // 0x141174e0f: sub rcx, rdx
    rcx = v17206;

    // 0x141174e12: sub rcx, r9
    rcx = v17214;

    // 0x141174e15: sub rcx, rsi
    rcx = v17222;

    // 0x141174e25: add rdx, rax
    rdx = v17082;

    // 0x141174e28: add rdx, r10
    rdx = v17248;

    // 0x141174e2b: add rdx, rsi
    rdx = v17256;

    // 0x141174e3f: add rsi, r9
    rsi = v17274;

    // 0x141174e54: mov rax, qword ptr [rbp - 0x138]
    rax = v16280;

    // 0x141174e5f: add r9, qword ptr [rbp - 0xc0]
    r9 = v7655;

    // 0x141174e7c: add r10, qword ptr [rbp - 0xb8]
    r10 = v6954;

    // 0x141174e8f: add r13, qword ptr [rbp - 0x130]
    r13 = v16463;

    // 0x141174e96: or rdi, rbx
    rdi = v17169;

    // 0x141174e99: or rdi, qword ptr [rbp - 0x38]
    rdi = v17112;

    // 0x141174e9d: sub r15, r13
    r15 = v16321;

    // 0x141174ea0: mov rax, r15
    rax = v17371;

    // 0x141174ea8: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v7266;

    // 0x141174eaf: sub rdx, r13
    rdx = v17385;

    // 0x141174eb6: sub rdx, rax
    rdx = v17387;

    // 0x141174eb9: sub r15, rax
    r15 = v17371;

    // 0x141174ebc: mov rax, rdi
    rax = v17364;

    // 0x141174ec3: add rcx, rax
    rcx = v17415;

    // 0x141174ec6: sub r15, rax
    r15 = v17405;

    // 0x141174ec9: sub rdx, rax
    rdx = v17397;

    // 0x141174ecc: mov r11, qword ptr [rbp - 0x30]
    r11 = v15256;

    // 0x141174ed4: add rcx, r15
    rcx = v17445;

    // 0x141174ed7: sub rdx, r15
    rdx = v17435;

    // 0x141174ede: add rdx, rcx
    rdx = v17449;

    // 0x141174ee1: mov r13, rdx
    r13 = v17469;

    // 0x141174eee: mov rbx, qword ptr [rbp - 0x128]
    rbx = v16432;

    // 0x141174ef5: mov rcx, rbx
    rcx = v17481;

    // 0x141174efb: add rcx, rcx
    rcx = v17485;

    // 0x141174efe: add rax, rbx
    rax = v17479;

    // 0x141174f01: mov rdi, rax
    rdi = v17500;

    // 0x141174f04: sub rax, rcx
    rax = v17500;

    // 0x141174f07: mov rcx, rbx
    rcx = v17481;

    // 0x141174f1d: mov rdx, rbx
    rdx = v17481;

    // 0x141174f24: mov r14, rbx
    r14 = v17481;

    // 0x141174f42: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v6416;

    // 0x141174f49: mov rdi, qword ptr [rbp - 0x80]
    rdi = v15481;

    // 0x141174f50: mov rdi, qword ptr [rbp - 0x140]
    rdi = v15982;

    // 0x141174f5b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v16244;

    // 0x141174f66: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16302;

    // 0x141174f6e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16590;

    // 0x141174f7d: mov rdi, qword ptr [rbp - 0x150]
    rdi = v17019;

    // 0x141174fa7: mov r12, rcx
    r12 = v17600;

    // 0x141174fba: sub rax, rbx
    rax = v17536;

    // 0x141174fc0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12161;

    // 0x141174fcb: add rcx, qword ptr [rbp - 0xb0]
    rcx = v12109;

    // 0x141174fee: mov r13, qword ptr [rbp - 0x18]
    r13 = v9881;

    // 0x141174ff2: imul rax, r13
    rax = v17776;

    // 0x141174ff6: lea rdi, [rax + rbx]
    rdi = v17818;

    // 0x141175005: sub rcx, rdx
    rcx = v17836;

    // 0x14117501a: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v7279;

    // 0x141175021: sub r14, rdi
    r14 = t182;

    // 0x141175024: sub r14, rdx
    r14 = v17868;

    // 0x141175027: sub r14, rsi
    r14 = v17876;

    // 0x14117503c: add rcx, rcx
    rcx = v17898;

    // 0x141175049: add r8, rbx
    r8 = v17913;

    // 0x14117504c: mov r10, r8
    r10 = v17915;

    // 0x14117504f: sub r8, rcx
    r8 = v17915;

    // 0x141175052: lea r9, [rdi + rdx]
    r9 = v17822;

    // 0x141175056: add r9, rsi
    r9 = v17933;

    // 0x141175059: add r9, r14
    r9 = v17935;

    // 0x14117505c: add rax, rdx
    rax = v17818;

    // 0x14117505f: add rax, rsi
    rax = v17951;

    // 0x141175062: add rax, r14
    rax = v17959;

    // 0x14117506c: add r9, rax
    r9 = v17943;

    // 0x14117506f: mov rcx, rbx
    rcx = v17481;

    // 0x141175082: mov r11, rbx
    r11 = v17481;

    // 0x1411750b4: sub r8, rdx
    r8 = v18098;

    // 0x1411750b7: sub r8, rsi
    r8 = v18106;

    // 0x1411750ba: sub r8, r14
    r8 = v18114;

    // 0x1411750bd: sub r8, rax
    r8 = v18122;

    // 0x1411750c0: mov r14, qword ptr [rbp - 0x20]
    r14 = v15339;

    // 0x1411750c8: add r8, r9
    r8 = v17987;

    // 0x1411750e5: imul r10, r13
    r10 = v18167;

    // 0x1411750e9: mov rax, qword ptr [rbp - 0x160]
    rax = v7188;

    // 0x1411750f3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13672;

    // 0x141175107: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14273;

    // 0x14117510f: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7123;

    // 0x141175119: add rdx, rcx
    rdx = v18217;

    // 0x141175129: mov r8, qword ptr [rbp - 0x90]
    r8 = v14454;

    // 0x141175134: add rax, rdx
    rax = v18225;

    // 0x141175151: mov r11, qword ptr [rbp - 0x88]
    r11 = v14849;

    // 0x14117515c: add rdx, rcx
    rdx = v18269;

    // 0x141175167: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14485;

    // 0x14117517b: mov rdx, rcx
    rdx = v18304;

    // 0x14117518f: add rcx, rax
    rcx = v18326;

    // 0x1411751d2: imul r13, rax
    r13 = v18399;

    // 0x1411751e8: sub r13, rax
    r13 = v18401;

    // 0x1411751fc: sub r13, rcx
    r13 = v18419;

    // 0x141175210: sub r13, rdx
    r13 = v18441;

    // 0x141175224: sub r13, rsi
    r13 = v18463;

    // 0x141175239: sub r13, rdi
    r13 = v18485;

    // 0x14117524d: mov r9, r10
    r9 = v18181;

    // 0x141175250: add r9, rax
    r9 = v18529;

    // 0x141175253: add r9, rcx
    r9 = v18531;

    // 0x141175256: add r9, rdx
    r9 = v18539;

    // 0x141175259: add r9, rsi
    r9 = v18547;

    // 0x14117525c: add r9, rdi
    r9 = v18555;

    // 0x14117525f: add r9, r8
    r9 = v18563;

    // 0x14117527a: pop rbp
    rbp = v6711;

    // 0x140444888: mov rsp, r12
    rsp = v17735;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17615;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17628;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17641;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v17654;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16699;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v17678;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17286;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v17306;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17324;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v17477;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18144;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v18655;

    // 0x14038d0c9: pop rax
    rax = v18923;

    // 0x14038d18b: pop rbx
    rbx = v18673;

    // 0x14038d18c: pop rax
    rax = v18970;

    // 0x1428a6e99: mov rax, qword ptr [r12]
    rax = v19319;

    // 0x14099e660: mov rbp, rsp
    rbp = v19412;

    // 0x14099e66a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v18957;

    // 0x14099e672: mov r15, qword ptr [r12 + 0x198]
    r15 = v19373;

    // 0x14099e699: mov rdi, rdx
    rdi = v19464;

    // 0x14099e6ba: imul rdi, rsi
    rdi = v19499;

    // 0x14099e6db: mov r9, r11
    r9 = v19434;

    // 0x14099e6de: mov rax, r11
    rax = v19434;

    // 0x14099e6f1: mov r11, r9
    r11 = v19567;

    // 0x14099e6fb: mov r11, rax
    r11 = v19541;

    // 0x14099e72d: mov r10, rax
    r10 = v19541;

    // 0x14099e746: mov r11, qword ptr [r12 + 0x88]
    r11 = v18643;

    // 0x14099e751: mov r10, qword ptr [r12 + 0xc0]
    r10 = v19032;

    // 0x14099e768: btr r13, 0x3f
    r13 = v19654;

    // 0x14099e776: add r13, r9
    r13 = v19747;

    // 0x14099e798: sub rsi, r13
    rsi = v19797;

    // 0x14099e79f: add r13, rcx
    r13 = v19731;

    // 0x14099e7a2: add r13, rsi
    r13 = v19817;

    // 0x14099e7da: mov r13, rdx
    r13 = v19528;

    // 0x14099e7ed: add rsi, rdi
    rsi = v19896;

    // 0x14099e801: mov r8, r11
    r8 = v19697;

    // 0x14099e804: xor r8, rsi
    r8 = t183;

    // 0x14099e807: imul r8, rsi
    r8 = t184;

    // 0x14099e80b: mov rcx, r8
    rcx = v19934;

    // 0x14099e80e: shr rcx, 0x3c
    rcx = t185;

    // 0x14099e812: mov rdi, r8
    rdi = v19934;

    // 0x14099e815: shr rdi, 0x20
    rdi = t186;

    // 0x14099e819: shr rdi, cl
    rdi = t187;

    // 0x14099e826: mov r10, r11
    r10 = v19697;

    // 0x14099e829: mov rbx, r11
    rbx = v19697;

    // 0x14099e82c: xor r10, r9
    r10 = t188;

    // 0x14099e82f: imul r10, r9
    r10 = t189;

    // 0x14099e833: mov rcx, r10
    rcx = v19976;

    // 0x14099e836: shr rcx, 0x3c
    rcx = t190;

    // 0x14099e83a: mov r11, r10
    r11 = v19976;

    // 0x14099e83d: shr r11, 0x20
    r11 = t191;

    // 0x14099e841: shr r11, cl
    r11 = t192;

    // 0x14099e844: xor rdi, r8
    rdi = t193;

    // 0x14099e847: imul rdi, rsi
    rdi = t194;

    // 0x14099e84b: xor r11, r10
    r11 = t195;

    // 0x14099e84e: imul r11, r9
    r11 = t196;

    // 0x14099e85c: mov r8, rbx
    r8 = v19967;

    // 0x14099e85f: xor r8, rsi
    r8 = t197;

    // 0x14099e862: imul r8, rsi
    r8 = t198;

    // 0x14099e866: mov rcx, r8
    rcx = v20038;

    // 0x14099e869: shr rcx, 0x3c
    rcx = t199;

    // 0x14099e86d: mov r9, r8
    r9 = v20038;

    // 0x14099e870: shr r9, 0x20
    r9 = t200;

    // 0x14099e874: shr r9, cl
    r9 = t201;

    // 0x14099e877: xor r9, r8
    r9 = t202;

    // 0x14099e87a: imul r9, rsi
    r9 = t203;

    // 0x14099e88b: mov rax, qword ptr [r12 + 8]
    rax = v18623;

    // 0x14099e890: add rax, rcx
    rax = t204;

    // 0x14099e897: add rcx, qword ptr [r12 + 0x150]
    rcx = t205;

    // 0x14099e8a6: xor r11, rdi
    r11 = t206;

    // 0x14099e8ba: add rsi, r11
    rsi = t207;

    // 0x14099e8bd: xor r9, rdi
    r9 = t208;

    // 0x14099e8cc: xor r8, r9
    r8 = t209;

    // 0x14099e8cf: setne al
    rax = t210;

    // 0x14099e8e3: mov r10, rbx
    r10 = v19967;

    // 0x14099e8e6: mov rax, rbx
    rax = v19967;

    // 0x14099e8f0: xor r10, r9
    r10 = t211;

    // 0x14099e8f3: imul r10, r9
    r10 = t212;

    // 0x14099e8f7: mov rcx, r10
    rcx = v20216;

    // 0x14099e8fa: shr rcx, 0x3c
    rcx = t213;

    // 0x14099e8fe: mov r11, r10
    r11 = v20216;

    // 0x14099e901: shr r11, 0x20
    r11 = t214;

    // 0x14099e905: shr r11, cl
    r11 = t215;

    // 0x14099e908: xor r11, r10
    r11 = t216;

    // 0x14099e90b: imul r11, r9
    r11 = t217;

    // 0x14099e90f: xor r11, rdi
    r11 = t218;

    // 0x14099e91f: xor rcx, r11
    rcx = t219;

    // 0x14099e922: setne r9b
    r9 = t220;

    // 0x14099e92f: or rcx, r8
    rcx = t221;

    // 0x14099e932: sete bl
    rbx = t222;

    // 0x14099e93f: mov r9, rax
    r9 = v20196;

    // 0x14099e942: xor r9, r8
    r9 = t223;

    // 0x14099e945: imul r9, r8
    r9 = t224;

    // 0x14099e949: mov rcx, r9
    rcx = v20319;

    // 0x14099e94c: shr rcx, 0x3c
    rcx = t225;

    // 0x14099e950: mov r10, r9
    r10 = v20319;

    // 0x14099e953: shr r10, 0x20
    r10 = t226;

    // 0x14099e957: shr r10, cl
    r10 = t227;

    // 0x14099e95a: xor r10, r9
    r10 = t228;

    // 0x14099e95d: imul r10, r8
    r10 = t229;

    // 0x14099e961: xor r10, rdi
    r10 = t230;

    // 0x14099e973: setne al
    rax = t231;

    // 0x14099e982: sete cl
    rcx = t232;

    // 0x14099e985: and ecx, ebx
    rcx = t233;

    // 0x14099e987: mov r14, rcx
    r14 = v20401;

    // 0x14099e98e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18679;

    // 0x14099e9a0: mov r10, rcx
    r10 = v20421;

    // 0x14099e9a3: mov rdi, rcx
    rdi = v20421;

    // 0x14099e9ad: mov rcx, r10
    rcx = v20436;

    // 0x14099e9b4: mov r8, r10
    r8 = v20436;

    // 0x14099e9c8: mov rbx, rdi
    rbx = v20427;

    // 0x14099e9cb: mov rax, rdi
    rax = v20427;

    // 0x14099e9d5: mov rcx, rbx
    rcx = v20478;

    // 0x14099e9dc: mov rdi, rbx
    rdi = v20478;

    // 0x14099e9e3: shr rdi, cl
    rdi = v20493;

    // 0x14099ea0e: mov r10, rax
    r10 = v20469;

    // 0x14099ea18: mov rcx, r10
    rcx = v20556;

    // 0x14099ea1f: mov r11, r10
    r11 = v20556;

    // 0x14099ea40: imul rsi, r14
    rsi = t234;

    // 0x14099ea47: mov rdx, qword ptr [rbp - 8]
    rdx = v19464;

    // 0x14099ea5c: sub r8, rsi
    r8 = t235;

    // 0x14099ea5f: imul r8, r10
    r8 = v20640;

    // 0x14099ea73: mov r10, rax
    r10 = v20469;

    // 0x14099ea76: mov r14, rax
    r14 = v20469;

    // 0x14099ea84: mov rcx, r10
    rcx = v20685;

    // 0x14099ea8b: mov r11, r10
    r11 = v20685;

    // 0x14099eabd: mov r10, r14
    r10 = v20665;

    // 0x14099eac7: mov rcx, r10
    rcx = v20769;

    // 0x14099eace: mov r11, r10
    r11 = v20769;

    // 0x14099eaf2: add r8, rsi
    r8 = t236;

    // 0x14099eaf5: mov rcx, r11
    rcx = v20829;

    // 0x14099eaf8: sub rcx, r8
    rcx = t237;

    // 0x14099eb05: add rdi, rcx
    rdi = t238;

    // 0x14099eb0c: mov rax, qword ptr [r12 + 0x30]
    rax = v18629;

    // 0x14099eb1b: mov r9, rax
    r9 = v20879;

    // 0x14099eb1e: xor r9, rsi
    r9 = t239;

    // 0x14099eb21: imul r9, rsi
    r9 = t240;

    // 0x14099eb25: mov rcx, r9
    rcx = v20892;

    // 0x14099eb28: shr rcx, 0x3c
    rcx = t241;

    // 0x14099eb2c: mov rdx, r9
    rdx = v20892;

    // 0x14099eb2f: shr rdx, 0x20
    rdx = t242;

    // 0x14099eb33: shr rdx, cl
    rdx = t243;

    // 0x14099eb36: add rdi, r8
    rdi = v20847;

    // 0x14099eb39: xor rdx, r9
    rdx = t244;

    // 0x14099eb3c: imul rdx, rsi
    rdx = t245;

    // 0x14099eb4a: mov r8, rax
    r8 = v20879;

    // 0x14099eb4d: xor r8, rsi
    r8 = t246;

    // 0x14099eb50: imul r8, rsi
    r8 = t247;

    // 0x14099eb54: mov rcx, r8
    rcx = v20951;

    // 0x14099eb57: shr rcx, 0x3c
    rcx = t248;

    // 0x14099eb5b: mov r9, r8
    r9 = v20951;

    // 0x14099eb5e: shr r9, 0x20
    r9 = t249;

    // 0x14099eb62: shr r9, cl
    r9 = t250;

    // 0x14099eb65: xor r9, r8
    r9 = t251;

    // 0x14099eb68: imul r9, rsi
    r9 = t252;

    // 0x14099eb6c: xor r9, rdx
    r9 = t253;

    // 0x14099eb79: xor rsi, r9
    rsi = t254;

    // 0x14099eb86: mov r10, rax
    r10 = v20879;

    // 0x14099eb89: xor r10, r9
    r10 = t255;

    // 0x14099eb8c: imul r10, r9
    r10 = t256;

    // 0x14099eb90: mov rcx, r10
    rcx = v21018;

    // 0x14099eb93: shr rcx, 0x3c
    rcx = t257;

    // 0x14099eb97: mov r8, r10
    r8 = v21018;

    // 0x14099eb9a: shr r8, 0x20
    r8 = t258;

    // 0x14099eb9e: shr r8, cl
    r8 = t259;

    // 0x14099eba1: xor r8, r10
    r8 = t260;

    // 0x14099eba4: imul r8, r9
    r8 = t261;

    // 0x14099eba8: xor r8, rdx
    r8 = t262;

    // 0x14099ebb5: mov r10, rax
    r10 = v20879;

    // 0x14099ebb8: mov r14, rax
    r14 = v20879;

    // 0x14099ebbf: xor r10, r9
    r10 = t263;

    // 0x14099ebc2: imul r10, r9
    r10 = t264;

    // 0x14099ebc6: mov rcx, r10
    rcx = v21089;

    // 0x14099ebc9: shr rcx, 0x3c
    rcx = t265;

    // 0x14099ebcd: mov r11, r10
    r11 = v21089;

    // 0x14099ebd0: shr r11, 0x20
    r11 = t266;

    // 0x14099ebd4: shr r11, cl
    r11 = t267;

    // 0x14099ebe1: xor rcx, r8
    rcx = t268;

    // 0x14099ebe4: or rcx, rsi
    rcx = t269;

    // 0x14099ebe7: xor r11, r10
    r11 = t270;

    // 0x14099ebea: imul r11, r9
    r11 = t271;

    // 0x14099ebee: xor r11, rdx
    r11 = t272;

    // 0x14099ebfb: xor rsi, r11
    rsi = t273;

    // 0x14099ec12: sub r10, rdi
    r10 = t274;

    // 0x14099ec22: or rsi, rcx
    rsi = t275;

    // 0x14099ec25: sete al
    rax = t276;

    // 0x14099ec32: mov r9, r14
    r9 = v21069;

    // 0x14099ec35: xor r9, r8
    r9 = t277;

    // 0x14099ec38: imul r9, r8
    r9 = t278;

    // 0x14099ec3c: mov rcx, r9
    rcx = v21235;

    // 0x14099ec3f: shr rcx, 0x3c
    rcx = t279;

    // 0x14099ec43: mov rsi, r9
    rsi = v21235;

    // 0x14099ec46: shr rsi, 0x20
    rsi = t280;

    // 0x14099ec4a: shr rsi, cl
    rsi = t281;

    // 0x14099ec50: mov r11, rax
    r11 = v21264;

    // 0x14099ec57: xor rsi, r9
    rsi = t282;

    // 0x14099ec5a: imul rsi, r8
    rsi = t283;

    // 0x14099ec5e: xor rsi, rdx
    rsi = t284;

    // 0x14099ec61: sub rsi, rdi
    rsi = t285;

    // 0x14099ec64: sub rsi, r10
    rsi = v21302;

    // 0x14099ec67: mov rax, r12
    rax = v19315;

    // 0x14099ec6a: mov r12, qword ptr [r12 + 0x50]
    r12 = v18635;

    // 0x14099ec6f: mov r13, rax
    r13 = v21318;

    // 0x14099ec7c: mov r8, r12
    r8 = v21320;

    // 0x14099ec7f: xor r8, rdx
    r8 = t286;

    // 0x14099ec82: imul r8, rdx
    r8 = t287;

    // 0x14099ec86: mov rcx, r8
    rcx = v21335;

    // 0x14099ec89: shr rcx, 0x3c
    rcx = t288;

    // 0x14099ec8d: mov r9, r8
    r9 = v21335;

    // 0x14099ec90: shr r9, 0x20
    r9 = t289;

    // 0x14099ec94: shr r9, cl
    r9 = t290;

    // 0x14099eca1: add rax, rsi
    rax = t291;

    // 0x14099eca4: xor r9, r8
    r9 = t292;

    // 0x14099eca7: imul r9, rdx
    r9 = t293;

    // 0x14099ecb5: mov r8, r12
    r8 = v21320;

    // 0x14099ecb8: xor r8, rsi
    r8 = t294;

    // 0x14099ecbb: imul r8, rsi
    r8 = t295;

    // 0x14099ecbf: mov rcx, r8
    rcx = v21396;

    // 0x14099ecc2: shr rcx, 0x3c
    rcx = t296;

    // 0x14099ecc6: mov rdx, r8
    rdx = v21396;

    // 0x14099ecc9: shr rdx, 0x20
    rdx = t297;

    // 0x14099eccd: shr rdx, cl
    rdx = t298;

    // 0x14099ecd0: xor rdx, r8
    rdx = t299;

    // 0x14099ecd3: imul rdx, rsi
    rdx = t300;

    // 0x14099ecd7: xor r9, rdx
    r9 = t301;

    // 0x14099ece4: xor r8, r9
    r8 = t302;

    // 0x14099ecf1: mov r9, r12
    r9 = v21320;

    // 0x14099ecf4: xor r9, rsi
    r9 = t303;

    // 0x14099ecf7: imul r9, rsi
    r9 = t304;

    // 0x14099ecfb: mov rcx, r9
    rcx = v21463;

    // 0x14099ecfe: shr rcx, 0x3c
    rcx = t305;

    // 0x14099ed02: mov rbx, r9
    rbx = v21463;

    // 0x14099ed05: shr rbx, 0x20
    rbx = t306;

    // 0x14099ed09: shr rbx, cl
    rbx = t307;

    // 0x14099ed0c: xor rbx, r9
    rbx = t308;

    // 0x14099ed0f: imul rbx, rsi
    rbx = t309;

    // 0x14099ed13: xor rbx, rdx
    rbx = t310;

    // 0x14099ed20: xor rcx, rbx
    rcx = t311;

    // 0x14099ed27: mov r11, qword ptr [rbp - 0x18]
    r11 = v19784;

    // 0x14099ed35: add rsi, rdi
    rsi = v20921;

    // 0x14099ed42: sub r9, rsi
    r9 = t312;

    // 0x14099ed50: or rcx, r8
    rcx = t313;

    // 0x14099ed53: sete r8b
    r8 = t314;

    // 0x14099ed61: mov r14, r12
    r14 = v21320;

    // 0x14099ed64: xor r14, rbx
    r14 = t315;

    // 0x14099ed67: imul r14, rbx
    r14 = t316;

    // 0x14099ed6b: mov rcx, r14
    rcx = v21591;

    // 0x14099ed6e: shr rcx, 0x3c
    rcx = t317;

    // 0x14099ed72: mov r15, r14
    r15 = v21591;

    // 0x14099ed75: shr r15, 0x20
    r15 = t318;

    // 0x14099ed79: shr r15, cl
    r15 = t319;

    // 0x14099ed7c: and r8b, r11b
    r8 = t320;

    // 0x14099ed7f: xor r15, r14
    r15 = t321;

    // 0x14099ed82: imul r15, rbx
    r15 = t322;

    // 0x14099ed86: xor r15, rdx
    r15 = t323;

    // 0x14099ed99: sete r11b
    r11 = t324;

    // 0x14099eda7: mov r15, r12
    r15 = v21320;

    // 0x14099edaa: xor r15, r14
    r15 = t325;

    // 0x14099edad: imul r15, r14
    r15 = t326;

    // 0x14099edb1: mov rcx, r15
    rcx = v21675;

    // 0x14099edb4: shr rcx, 0x3c
    rcx = t327;

    // 0x14099edb8: mov rbx, r15
    rbx = v21675;

    // 0x14099edbb: shr rbx, 0x20
    rbx = t328;

    // 0x14099edbf: shr rbx, cl
    rbx = t329;

    // 0x14099edc9: xor rbx, r15
    rbx = t330;

    // 0x14099edcc: imul rbx, r14
    rbx = t331;

    // 0x14099edd0: xor rbx, rdx
    rbx = t332;

    // 0x14099edd7: mov rcx, rbx
    rcx = v21724;

    // 0x14099edda: sub rcx, rdi
    rcx = t333;

    // 0x14099eddd: sub rcx, r10
    rcx = v21744;

    // 0x14099ede0: sub rcx, rax
    rcx = v21752;

    // 0x14099ede3: sub rcx, r9
    rcx = v21760;

    // 0x14099edf0: add rax, rcx
    rax = t334;

    // 0x14099edf7: mov rcx, qword ptr [r13]
    rcx = v19352;

    // 0x14099edff: add rsi, rcx
    rsi = t335;

    // 0x14099ee02: add rsi, r9
    rsi = v21810;

    // 0x14099ee0f: add rcx, rsi
    rcx = t336;

    // 0x14099ee16: mov rbx, r11
    rbx = v21706;

    // 0x14099ee1d: add rcx, rax
    rcx = v21828;

    // 0x14099ee32: mov rsi, qword ptr [r13 + 0xf0]
    rsi = v19048;

    // 0x14099ee3e: mov rax, rsi
    rax = v21882;

    // 0x14099ee44: mov r13, rsi
    r13 = v21882;

    // 0x14099ee55: mov rdi, r9
    rdi = v21911;

    // 0x14099ee6d: mov r10, rdx
    r10 = v21936;

    // 0x14099ee9d: mov r11, r10
    r11 = v21992;

    // 0x14099eeda: mov rax, qword ptr [rbp - 0x20]
    rax = v20090;

    // 0x14099eede: sub rax, r9
    rax = t337;

    // 0x14099eee1: mov r13, qword ptr [rbp - 0x48]
    r13 = v21191;

    // 0x14099eee5: or r13, qword ptr [rbp - 0x38]
    r13 = v21554;

    // 0x14099eee9: or r13, qword ptr [rbp - 0x50]
    r13 = v20620;

    // 0x14099eeed: or r13, rbx
    r13 = v22103;

    // 0x14099eef0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v20401;

    // 0x14099eef4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v21264;

    // 0x14099eef8: or rsi, rbx
    rsi = v22117;

    // 0x14099eefb: or rsi, r13
    rsi = t338;

    // 0x14099eefe: or rsi, qword ptr [rbp - 0x40]
    rsi = v22128;

    // 0x14099ef02: imul rax, rsi
    rax = t339;

    // 0x14099ef0d: add rax, r14
    rax = t340;

    // 0x14099ef21: mov rax, rcx
    rax = v21966;

    // 0x14099ef42: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v19825;

    // 0x14099ef49: mov r15, qword ptr [rbp - 0xb0]
    r15 = v19904;

    // 0x14099ef91: mov rcx, qword ptr [rbp - 8]
    rcx = v20879;

    // 0x14099ef95: sub rcx, rax
    rcx = t341;

    // 0x14099ef98: imul rcx, rsi
    rcx = t342;

    // 0x14099ef9c: add rcx, rax
    rcx = t343;

    // 0x14099efa3: mov rax, qword ptr [rbp - 0xa8]
    rax = v20179;

    // 0x14099efaa: or rax, qword ptr [rbp - 0x98]
    rax = t344;

    // 0x14099efb1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v20383;

    // 0x14099efb8: or rdx, rax
    rdx = t345;

    // 0x14099efbb: or rdx, rbx
    rdx = v22412;

    // 0x14099efbe: or rdx, r13
    rdx = t346;

    // 0x14099efc1: mov r15, qword ptr [rbp - 0x40]
    r15 = v20800;

    // 0x14099efc5: or rdx, r15
    rdx = v22426;

    // 0x14099efd2: imul rcx, rdx
    rcx = t347;

    // 0x14099efd6: mov rdi, rdx
    rdi = v22435;

    // 0x14099efe3: add rax, rcx
    rax = t348;

    // 0x14099eff0: imul rdx, rdi
    rdx = t349;

    // 0x14099effe: add rcx, rdx
    rcx = t350;

    // 0x14099f001: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t351;

    // 0x14099f009: mov r11, qword ptr [rbp - 0xb8]
    r11 = v20109;

    // 0x14099f010: sub r11, r9
    r11 = t352;

    // 0x14099f013: imul r11, rsi
    r11 = t353;

    // 0x14099f017: add r11, qword ptr [rbp - 0x10]
    r11 = t354;

    // 0x14099f01b: mov edi, r12d
    rdi = t355;

    // 0x14099f01e: and edi, 0x9b653263
    rdi = t356;

    // 0x14099f024: add rdi, rdi
    rdi = t357;

    // 0x14099f02c: add rdx, r12
    rdx = t358;

    // 0x14099f02f: mov r8, rdx
    r8 = v22523;

    // 0x14099f032: sub rdx, rdi
    rdx = t359;

    // 0x14099f035: mov r9, r12
    r9 = v21320;

    // 0x14099f038: and r9, r14
    r9 = t360;

    // 0x14099f03b: and r8, r14
    r8 = t361;

    // 0x14099f03e: and rdx, r14
    rdx = t362;

    // 0x14099f041: imul rax, r12
    rax = t363;

    // 0x14099f045: mov rdi, r12
    rdi = v21320;

    // 0x14099f048: shr rdi, 0x21
    rdi = t364;

    // 0x14099f04c: shr r12, 0x20
    r12 = t365;

    // 0x14099f050: and r12d, 0x632b52cc
    r12 = t366;

    // 0x14099f05d: seta r10b
    r10 = t367;

    // 0x14099f061: or r10d, r12d
    r10 = t368;

    // 0x14099f067: mov r12, qword ptr [rbp - 0x68]
    r12 = v21322;

    // 0x14099f06b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v21853;

    // 0x14099f073: mov r8, qword ptr [rbp - 0x20]
    r8 = v22165;

    // 0x14099f07c: mov r8, qword ptr [rbp - 8]
    r8 = v22382;

    // 0x14099f09a: adc edi, 0
    rdi = t369;

    // 0x14099f09d: sub edi, r10d
    rdi = t370;

    // 0x14099f0a0: add edi, 0x3195a966
    rdi = t371;

    // 0x14099f0a6: shl rdi, 0x21
    rdi = t372;

    // 0x14099f0aa: or rdi, rdx
    rdi = t373;

    // 0x14099f0ad: mov rax, qword ptr [rbp - 0x80]
    rax = v20469;

    // 0x14099f0b1: sub rax, rdi
    rax = t374;

    // 0x14099f0b4: imul rax, rsi
    rax = t375;

    // 0x14099f0b8: add rax, rdi
    rax = t376;

    // 0x14099f0d1: mov r14, qword ptr [rbp - 0x78]
    r14 = v21797;

    // 0x14099f0d8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v20128;

    // 0x14099f0df: sub rcx, rdx
    rcx = t377;

    // 0x14099f0ec: add rax, rcx
    rax = t378;

    // 0x14099f0ef: mov r8, qword ptr [rbp - 0x50]
    r8 = v20620;

    // 0x14099f0f3: or r8, r15
    r8 = v22812;

    // 0x14099f0f6: imul rax, r8
    rax = v22804;

    // 0x14099f0fa: add rax, rdx
    rax = t379;

    // 0x14099f0fd: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v19706;

    // 0x14099f104: mov rcx, rdi
    rcx = v22833;

    // 0x14099f107: sub rcx, rax
    rcx = t380;

    // 0x14099f10a: add rcx, qword ptr [rbp - 0x18]
    rcx = t381;

    // 0x14099f118: sub rdx, rax
    rdx = t382;

    // 0x14099f11b: mov r10, qword ptr [rbp - 0x38]
    r10 = v21554;

    // 0x14099f123: sub rcx, rdx
    rcx = v22845;

    // 0x14099f130: add rsi, rcx
    rsi = t383;

    // 0x14099f133: add rax, r14
    rax = t384;

    // 0x14099f136: add rax, rdx
    rax = v22887;

    // 0x14099f143: add rcx, rax
    rcx = t385;

    // 0x14099f146: mov r11, qword ptr [rbp - 0x60]
    r11 = v21706;

    // 0x14099f14e: add rcx, rsi
    rcx = v22905;

    // 0x14099f16e: mov rdx, r14
    rdx = v22782;

    // 0x14099f174: mov r9, rdi
    r9 = v22833;

    // 0x14099f184: add rcx, rax
    rcx = v22966;

    // 0x14099f199: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20401;

    // 0x14099f19d: imul rax, rcx
    rax = t386;

    // 0x14099f1ab: imul rdx, rcx
    rdx = t387;

    // 0x14099f1b9: add rcx, rdx
    rcx = t388;

    // 0x14099f1bc: imul rcx, r8
    rcx = v23009;

    // 0x14099f1c0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21264;

    // 0x14099f1c4: or rdi, qword ptr [rbp - 0x48]
    rdi = v21191;

    // 0x14099f1c8: sub rdx, rcx
    rdx = t389;

    // 0x14099f1d5: add rsi, rdx
    rsi = t390;

    // 0x14099f1dc: sub rdx, rsi
    rdx = v23030;

    // 0x14099f1e9: add rdi, rdx
    rdi = t391;

    // 0x14099f1f0: sub rdx, rdi
    rdx = v23052;

    // 0x14099f1fd: add r8, rdx
    r8 = t392;

    // 0x14099f204: add rax, r9
    rax = t393;

    // 0x14099f207: add rax, rcx
    rax = t394;

    // 0x14099f20a: add rax, rsi
    rax = v23104;

    // 0x14099f20d: add rax, rdi
    rax = v23112;

    // 0x14099f210: add rax, r8
    rax = v23120;

    // 0x14099f21d: add rcx, rax
    rcx = t395;

    // 0x14099f220: add rcx, rbx
    rcx = t396;

    // 0x14099f22a: pop rbp
    rbp = v18665;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v22919;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v22974;

    // 0x14038d534: mov rsp, r12
    rsp = v22625;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t397;

    // 0x14038d554: add rsp, rax
    rsp = t398;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t399;
    zmm0 = t400;
    zmm0 = t401;
    zmm0 = t402;
    zmm0 = t403;
    zmm0 = t404;
    zmm0 = t405;
    zmm0 = t406;
    zmm0 = t407;

    // 0x14038d56b: mov r12, rsp
    r12 = v23184;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t408;

    // 0x14038d572: sub rsp, 8
    rsp = t409;

    // 0x140fc1224: mov rax, qword ptr [r12]
    rax = v22627;

    // 0x140fc1232: add rcx, rax
    rcx = t410;

    // 0x140fc1243: add rdx, rax
    rdx = t411;

    // 0x140fc124e: add rcx, qword ptr [r12 + 0xc0]
    rcx = t412;

    // 0x140fc1260: add rax, rcx
    rax = t413;

    // 0x1425bf8fa: push rbp
    rsp = t414;

    // 0x1425bf8fb: mov rbp, rsp
    rbp = v24279;

    // 0x1425bf8fe: sub rsp, 0x198
    rsp = t415;

    // 0x1425bf905: mov rbx, r12
    rbx = v24196;

    // 0x1425bf908: mov rax, qword ptr [r12]
    rax = v24219;

    // 0x1425bf913: mov r8, qword ptr [r12 + 0xa8]
    r8 = 0x7fff001feff8;

    // 0x1425bf91b: mov r12, qword ptr [r12 + 0x198]
    r12 = v24240;

    // 0x1425bf92d: xor rdx, r12
    rdx = t416;

    // 0x1425bf93f: setb sil
    rsi = t417;

    // 0x1425bf956: seta sil
    rsi = t418;

    // 0x1425bf95a: mov r9, rsi
    r9 = v24376;

    // 0x1425bf970: seta sil
    rsi = t419;

    // 0x1425bf987: setb sil
    rsi = t420;

    // 0x1425bf98b: mov rdi, rsi
    rdi = v24438;

    // 0x1425bf995: lea rcx, [rbp - 0x88]
    rcx = t421;

    // 0x1425bf99c: sub rcx, r8
    rcx = t422;

    // 0x1425bf99f: mov rax, rcx
    rax = v24455;

    // 0x1425bf9a2: sub rax, rdx
    rax = t423;

    // 0x1425bf9af: add rsi, rax
    rsi = t424;

    // 0x1425bf9b2: mov rax, rdi
    rax = v24440;

    // 0x1425bf9b5: or rax, r9
    rax = t425;

    // 0x1425bf9b8: imul rsi, rax
    rsi = t426;

    // 0x1425bf9bc: add rdx, r8
    rdx = t427;

    // 0x1425bf9bf: add rdx, rsi
    rdx = t428;

    // 0x1425bf9c2: mov rsi, qword ptr [rbx + 8]
    rsi = v22640;

    // 0x1425bf9ca: mov rsi, qword ptr [rbx + 0x30]
    rsi = v22653;

    // 0x1425bf9d2: mov r9, qword ptr [rbx + 0x48]
    r9 = 0x27;

    // 0x1425bf9dd: mov r14, qword ptr [rbx + 0x50]
    r14 = v22564;

    // 0x1425bf9e5: mov r10, qword ptr [rbx + 0x88]
    r10 = v22476;

    // 0x1425bfa01: mov rsi, qword ptr [rbx + 0xe8]
    rsi = v18653;

    // 0x1425bfa0c: mov rsi, qword ptr [rbx + 0xf0]
    rsi = 0x498d2f598a14b2e6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t471;
    *(uint8_t*)0x7fff001fef3e = t472;
    *(uint8_t*)0x7fff001fef3d = t473;
    *(uint8_t*)0x7fff001fef3c = t474;
    *(uint8_t*)0x7fff001fef3b = t475;
    *(uint8_t*)0x7fff001fef3a = t476;
    *(uint8_t*)0x7fff001fef39 = t477;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t478;
    *(uint8_t*)0x7fff001fef46 = t479;
    *(uint8_t*)0x7fff001fef45 = t480;
    *(uint8_t*)0x7fff001fef44 = t481;
    *(uint8_t*)0x7fff001fef43 = t482;
    *(uint8_t*)0x7fff001fef42 = t483;
    *(uint8_t*)0x7fff001fef41 = t484;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t485;
    *(uint8_t*)0x7fff001fef66 = t486;
    *(uint8_t*)0x7fff001fef65 = t487;
    *(uint8_t*)0x7fff001fef64 = t488;
    *(uint8_t*)0x7fff001fef63 = t489;
    *(uint8_t*)0x7fff001fef62 = t490;
    *(uint8_t*)0x7fff001fef61 = t491;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t492;
    *(uint8_t*)0x7fff001fef96 = t493;
    *(uint8_t*)0x7fff001fef95 = t494;
    *(uint8_t*)0x7fff001fef94 = t495;
    *(uint8_t*)0x7fff001fef93 = t496;
    *(uint8_t*)0x7fff001fef92 = t497;
    *(uint8_t*)0x7fff001fef91 = t498;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t499;
    *(uint8_t*)0x7fff001fef9e = t500;
    *(uint8_t*)0x7fff001fef9d = t501;
    *(uint8_t*)0x7fff001fef9c = t502;
    *(uint8_t*)0x7fff001fef9b = t503;
    *(uint8_t*)0x7fff001fef9a = t504;
    *(uint8_t*)0x7fff001fef99 = t505;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140415949: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14286c0df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14286c0f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b6cb38: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b6cb4b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x142b6cb5c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd6f96f9a46ba215b;

    // 0x142b6cb6f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd6f96f9a46ba215c;

    // 0x142b6cb78: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2836;

    // 0x142b6cbdf: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2945;

    // 0x142b6cbf8: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3013;

    // 0x142b6cc0d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3030;

    // 0x142b6cc2c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3095;

    // 0x142b6cc35: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2851;

    // 0x142b6cc45: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142b6cc61: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3158;

    // 0x142b6cc87: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cc8c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3259;

    // 0x142b6cc94: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x142b6cca0: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cca7: mov dword ptr [rbp - 0x68], r9d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142b6ccad: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xf8200000;

    // 0x142b6ccb3: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142b6ccb8: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x142b6ccdd: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x7fff000;

    // 0x142b6ccec: mov dword ptr [rbp - 0x94], edx
    *(uint32_t*)0x7fff001fed9c = 0xff8;

    // 0x142b6ccfb: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142b6cd1b: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cd24: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142b6cd46: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142b6cd50: mov dword ptr [rbp - 0x84], edi
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142b6cd5e: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142b6cd72: mov dword ptr [rbp - 0xa4], r9d
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142b6cd88: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x7;

    // 0x142b6cdb4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3759;

    // 0x142b6cdbf: mov dword ptr [rbp - 0xac], edi
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x142b6cdd3: mov dword ptr [rbp - 0x9c], edx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142b6cddc: mov dword ptr [rbp - 0x90], r14d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142b6cde6: mov dword ptr [rbp - 0x8c], r9d
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x142b6cdef: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142b6ce0a: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142b6ce0f: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6ce15: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142b6ce22: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = 0xfffff008;

    // 0x142b6ce35: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6ce49: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6ce54: cmp dword ptr [rbp - 0x40], 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6ce5d: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142b6ce62: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xf8001000;

    // 0x142b6ce71: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6ce7a: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xfffff008;

    // 0x142b6ce85: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142b6ce96: cmp dword ptr [rbp - 0x84], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6ceb8: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cec1: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x142b6cecc: add dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x7;

    // 0x142b6cef7: cmp dword ptr [rbp - 0x8c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cf1a: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cf35: cmp dword ptr [rbp - 0x9c], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cf5d: cmp r13d, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cf83: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cf94: cmp dword ptr [rbp - 0xb0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6cfda: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4648;

    // 0x142b6d04a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4760;

    // 0x142b6d05e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4783;

    // 0x142b6d133: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t513;
    *(uint8_t*)0x7fff001fedee = t514;
    *(uint8_t*)0x7fff001feded = t515;
    *(uint8_t*)0x7fff001fedec = t516;
    *(uint8_t*)0x7fff001fedeb = t517;
    *(uint8_t*)0x7fff001fedea = t518;
    *(uint8_t*)0x7fff001fede9 = t519;
    *(uint64_t*)0x7fff001fede8 = v5021;

    // 0x142b6d13f: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5042;

    // 0x142b6d185: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3085b7a1f1485082;

    // 0x142b6d280: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5145;

    // 0x142b6d2de: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t520;
    *(uint8_t*)0x7fff001fee1e = t521;
    *(uint8_t*)0x7fff001fee1d = t522;
    *(uint8_t*)0x7fff001fee1c = t523;
    *(uint8_t*)0x7fff001fee1b = t524;
    *(uint8_t*)0x7fff001fee1a = t525;
    *(uint8_t*)0x7fff001fee19 = t526;
    *(uint64_t*)0x7fff001fee18 = v5522;

    // 0x142b6d2fc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5568;

    // 0x142b6d31a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5611;

    // 0x142b6d32a: mov edx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x142b6d32c: or edx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x142b6d341: cmp rsi, r9
    *(bytes<0>*)<sym> = t529;

    // 0x142b6d348: add edi, eax
    *(bytes<0>*)<sym> = t530;

    // 0x142b6d350: cmp rsi, rax
    *(bytes<0>*)<sym> = t531;

    // 0x142b6d353: sbb edi, edx
    *(bytes<0>*)<sym> = t532;

    // 0x142b6d355: add edi, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x142b6d387: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t534;
    *(uint8_t*)0x7fff001fedde = t535;
    *(uint8_t*)0x7fff001feddd = t536;
    *(uint8_t*)0x7fff001feddc = t537;
    *(uint8_t*)0x7fff001feddb = t538;
    *(uint8_t*)0x7fff001fedda = t539;
    *(uint8_t*)0x7fff001fedd9 = t540;
    *(uint64_t*)0x7fff001fedd8 = v5786;

    // 0x142b6d3cb: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5432;

    // 0x142b6d3ed: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5928;

    // 0x142b6d413: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5918;

    // 0x142b6d4b9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v6159;

    // 0x142b6d511: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6d524: mov qword ptr [r14 + r15], r13
    *(uint64_t*)0x7fff001fedb0 = v6280;

    // 0x142b6d52a: cmp rdi, r9
    *(bytes<0>*)<sym> = v6226;

    // 0x142b6d538: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v6314;

    // 0x142b6d53f: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v6327;

    // 0x142b6d543: mov qword ptr [rcx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t555;
    *(uint8_t*)0x7fff001fee76 = t556;
    *(uint8_t*)0x7fff001fee75 = t557;
    *(uint8_t*)0x7fff001fee74 = t558;
    *(uint8_t*)0x7fff001fee73 = t559;
    *(uint8_t*)0x7fff001fee72 = t560;
    *(uint8_t*)0x7fff001fee71 = t561;
    *(uint64_t*)0x7fff001fee70 = v5885;

    // 0x142b6d54b: mov qword ptr [rcx + 0x48], r9
    *(uint64_t*)0x7fff001fee88 = v6351;

    // 0x142b6d54f: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t562;
    *(uint8_t*)0x7fff001feece = t563;
    *(uint8_t*)0x7fff001feecd = t564;
    *(uint8_t*)0x7fff001feecc = t565;
    *(uint8_t*)0x7fff001feecb = t566;
    *(uint8_t*)0x7fff001feeca = t567;
    *(uint8_t*)0x7fff001feec9 = t568;
    *(uint64_t*)0x7fff001feec8 = v6006;

    // 0x142b6d556: mov qword ptr [rcx + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v6091;

    // 0x142b6d55d: mov qword ptr [rcx + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v6133;

    // 0x142b6d567: mov qword ptr [rcx + 0x100], r12
    *(uint64_t*)0x7fff001fef40 = v6151;

    // 0x142b6d5b0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v6500;

    // 0x142b6d5de: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6545;

    // 0x142b6d5f0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6564;

    // 0x142b6d602: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6577;

    // 0x142b6d617: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6592;

    // 0x141172f03: push rbp
    *(uint8_t*)0x7fff001fee37 = t576;
    *(uint8_t*)0x7fff001fee36 = t577;
    *(uint8_t*)0x7fff001fee35 = t578;
    *(uint8_t*)0x7fff001fee34 = t579;
    *(uint8_t*)0x7fff001fee33 = t580;
    *(uint8_t*)0x7fff001fee32 = t581;
    *(uint8_t*)0x7fff001fee31 = t582;
    *(uint64_t*)0x7fff001fee30 = v6711;

    // 0x141172f13: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v6738;

    // 0x141172f22: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t583;
    *(uint8_t*)0x7fff001fed96 = t584;
    *(uint8_t*)0x7fff001fed95 = t585;
    *(uint8_t*)0x7fff001fed94 = t586;
    *(uint8_t*)0x7fff001fed93 = t587;
    *(uint8_t*)0x7fff001fed92 = t588;
    *(uint8_t*)0x7fff001fed91 = t589;
    *(uint64_t*)0x7fff001fed90 = v6751;

    // 0x141172f49: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t590;
    *(uint8_t*)0x7fff001fed9e = t591;
    *(uint8_t*)0x7fff001fed9d = t592;
    *(uint8_t*)0x7fff001fed9c = t593;
    *(uint8_t*)0x7fff001fed9b = t594;
    *(uint8_t*)0x7fff001fed9a = t595;
    *(uint8_t*)0x7fff001fed99 = t596;
    *(uint64_t*)0x7fff001fed98 = v6779;

    // 0x141172f53: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v6797;

    // 0x141172f57: cmp rax, rdx
    *(bytes<0>*)<sym> = t604;

    // 0x141172f5a: mov edx, esi
    *(bytes<0>*)<sym> = t605;

    // 0x141172f5c: adc edx, 0
    *(bytes<0>*)<sym> = t606;

    // 0x141172f72: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf504bea228bb5d22;

    // 0x141172f75: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v6764;

    // 0x141172f80: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6877;

    // 0x141172f9f: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v6894;

    // 0x141172fc0: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6939;

    // 0x141172fdb: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6954;

    // 0x141172fe5: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6973;

    // 0x141172ff2: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141172ffc: cmp bl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141173019: cmp r10b, 7
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141173021: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x14117302e: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173035: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x3b;
    *(uint8_t*)0x7fff001fecc6 = 0x15;
    *(uint8_t*)0x7fff001fecc5 = 0x2d;
    *(uint8_t*)0x7fff001fecc4 = 0x80;
    *(uint8_t*)0x7fff001fecc3 = 0x41;
    *(uint8_t*)0x7fff001fecc2 = 0xa9;
    *(uint8_t*)0x7fff001fecc1 = 0x56;
    *(uint64_t*)0x7fff001fecc0 = v7123;

    // 0x141173041: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t607;
    *(uint8_t*)0x7fff001fed16 = t608;
    *(uint8_t*)0x7fff001fed15 = t609;
    *(uint8_t*)0x7fff001fed14 = t610;
    *(uint8_t*)0x7fff001fed13 = t611;
    *(uint8_t*)0x7fff001fed12 = t612;
    *(uint8_t*)0x7fff001fed11 = t613;
    *(uint64_t*)0x7fff001fed10 = v7136;

    // 0x14117304d: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t614;
    *(uint8_t*)0x7fff001fed06 = t615;
    *(uint8_t*)0x7fff001fed05 = t616;
    *(uint8_t*)0x7fff001fed04 = t617;
    *(uint8_t*)0x7fff001fed03 = t618;
    *(uint8_t*)0x7fff001fed02 = t619;
    *(uint8_t*)0x7fff001fed01 = t620;
    *(uint64_t*)0x7fff001fed00 = v7149;

    // 0x141173059: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t621;
    *(uint8_t*)0x7fff001fec86 = t622;
    *(uint8_t*)0x7fff001fec85 = t623;
    *(uint8_t*)0x7fff001fec84 = t624;
    *(uint8_t*)0x7fff001fec83 = t625;
    *(uint8_t*)0x7fff001fec82 = t626;
    *(uint8_t*)0x7fff001fec81 = t627;
    *(uint64_t*)0x7fff001fec80 = v7162;

    // 0x141173068: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v7175;

    // 0x141173077: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v7188;

    // 0x141173086: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t628;
    *(uint8_t*)0x7fff001fece6 = t629;
    *(uint8_t*)0x7fff001fece5 = t630;
    *(uint8_t*)0x7fff001fece4 = t631;
    *(uint8_t*)0x7fff001fece3 = t632;
    *(uint8_t*)0x7fff001fece2 = t633;
    *(uint8_t*)0x7fff001fece1 = t634;
    *(uint64_t*)0x7fff001fece0 = v7201;

    // 0x141173095: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v7214;

    // 0x1411730a4: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7227;

    // 0x1411730b3: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t635;
    *(uint8_t*)0x7fff001fed2e = t636;
    *(uint8_t*)0x7fff001fed2d = t637;
    *(uint8_t*)0x7fff001fed2c = t638;
    *(uint8_t*)0x7fff001fed2b = t639;
    *(uint8_t*)0x7fff001fed2a = t640;
    *(uint8_t*)0x7fff001fed29 = t641;
    *(uint64_t*)0x7fff001fed28 = v7240;

    // 0x1411730c2: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t642;
    *(uint8_t*)0x7fff001fed0e = t643;
    *(uint8_t*)0x7fff001fed0d = t644;
    *(uint8_t*)0x7fff001fed0c = t645;
    *(uint8_t*)0x7fff001fed0b = t646;
    *(uint8_t*)0x7fff001fed0a = t647;
    *(uint8_t*)0x7fff001fed09 = t648;
    *(uint64_t*)0x7fff001fed08 = v7253;

    // 0x1411730d1: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t649;
    *(uint8_t*)0x7fff001fec66 = t650;
    *(uint8_t*)0x7fff001fec65 = t651;
    *(uint8_t*)0x7fff001fec64 = t652;
    *(uint8_t*)0x7fff001fec63 = t653;
    *(uint8_t*)0x7fff001fec62 = t654;
    *(uint8_t*)0x7fff001fec61 = t655;
    *(uint64_t*)0x7fff001fec60 = v7266;

    // 0x1411730e0: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t656;
    *(uint8_t*)0x7fff001fec56 = t657;
    *(uint8_t*)0x7fff001fec55 = t658;
    *(uint8_t*)0x7fff001fec54 = t659;
    *(uint8_t*)0x7fff001fec53 = t660;
    *(uint8_t*)0x7fff001fec52 = t661;
    *(uint8_t*)0x7fff001fec51 = t662;
    *(uint64_t*)0x7fff001fec50 = v7279;

    // 0x1411730ef: mov qword ptr [rbp - 0x1a8], rdi
    *(uint64_t*)0x7fff001fec88 = v7292;

    // 0x1411730fe: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x47;
    *(uint8_t*)0x7fff001fec6e = 0x7a;
    *(uint8_t*)0x7fff001fec6d = 0xca;
    *(uint8_t*)0x7fff001fec6c = 0xc5;
    *(uint8_t*)0x7fff001fec6b = 0xf5;
    *(uint8_t*)0x7fff001fec6a = 0x7b;
    *(uint8_t*)0x7fff001fec69 = 0xd7;
    *(uint64_t*)0x7fff001fec68 = v7305;

    // 0x14117310d: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v7318;

    // 0x141173127: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7331;

    // 0x141173131: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7384;

    // 0x14117314e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7423;

    // 0x1411731a7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411731ad: cmp rax, rsi
    *(bytes<0>*)<sym> = v7484;

    // 0x1411731bb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7581;

    // 0x1411731c7: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7581;

    // 0x1411731d7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v7633;

    // 0x1411731ed: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7655;

    // 0x141173201: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7681;

    // 0x14117320a: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173210: cmp dl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14117322d: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173234: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173242: cmp r9b, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141173262: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v7834;

    // 0x1411732a4: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v6416;

    // 0x14117331c: cmp r12, r15
    *(bytes<0>*)<sym> = 0xfffffffc00020000;

    // 0x14117333b: cmp r9, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411733ad: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v8316;

    // 0x1411733cd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411733d8: cmp r14, r13
    *(bytes<0>*)<sym> = 0xfffffff800001000;

    // 0x1411733e9: cmp qword ptr [rbp - 0x10], rdi
    *(bytes<0>*)<sym> = 0xfffffff800001000;

    // 0x1411733f3: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xfffffff800001000;

    // 0x14117340f: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v8344;

    // 0x141173444: cmp r15, r10
    *(bytes<0>*)<sym> = v8598;

    // 0x141173453: cmp rax, r9
    *(bytes<0>*)<sym> = v8638;

    // 0x141173459: cmp r15, r9
    *(bytes<0>*)<sym> = v8598;

    // 0x141173503: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v8782;

    // 0x14117355b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa77a29340ad3b57d;

    // 0x141173568: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8979;

    // 0x141173573: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v8691;

    // 0x14117359d: cmp qword ptr [rbp - 0x70], rcx
    *(bytes<0>*)<sym> = 0x5974851d00d04cfc;

    // 0x1411735a5: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v9061;

    // 0x1411735c8: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t663;
    *(uint8_t*)0x7fff001fec96 = t664;
    *(uint8_t*)0x7fff001fec95 = t665;
    *(uint8_t*)0x7fff001fec94 = t666;
    *(uint8_t*)0x7fff001fec93 = t667;
    *(uint8_t*)0x7fff001fec92 = t668;
    *(uint8_t*)0x7fff001fec91 = t669;
    *(uint64_t*)0x7fff001fec90 = v9089;

    // 0x1411735d8: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t670;
    *(uint8_t*)0x7fff001fecf6 = t671;
    *(uint8_t*)0x7fff001fecf5 = t672;
    *(uint8_t*)0x7fff001fecf4 = t673;
    *(uint8_t*)0x7fff001fecf3 = t674;
    *(uint8_t*)0x7fff001fecf2 = t675;
    *(uint8_t*)0x7fff001fecf1 = t676;
    *(uint64_t*)0x7fff001fecf0 = v9111;

    // 0x1411735df: cmp rdi, rsi
    *(bytes<0>*)<sym> = t677;

    // 0x1411735e2: mov esi, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x1411735e5: adc esi, 0
    *(bytes<0>*)<sym> = t679;

    // 0x141173696: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x75;
    *(uint8_t*)0x7fff001fec9e = 0x55;
    *(uint8_t*)0x7fff001fec9d = 0x16;
    *(uint8_t*)0x7fff001fec9c = 0x99;
    *(uint8_t*)0x7fff001fec9b = 0xa8;
    *(uint8_t*)0x7fff001fec9a = 0x26;
    *(uint8_t*)0x7fff001fec99 = 0x26;
    *(uint64_t*)0x7fff001fec98 = v9274;

    // 0x1411736f5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173702: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9465;

    // 0x14117371e: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v9523;

    // 0x14117373a: cmp rcx, r11
    *(bytes<0>*)<sym> = t680;

    // 0x141173744: mov eax, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x141173746: adc eax, 0
    *(bytes<0>*)<sym> = t682;

    // 0x141173851: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9881;

    // 0x14117386e: cmp rsi, r11
    *(bytes<0>*)<sym> = t683;

    // 0x141173871: mov edx, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x141173873: adc edx, 0
    *(bytes<0>*)<sym> = t684;

    // 0x14117389b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t685;
    *(uint8_t*)0x7fff001fed3e = t686;
    *(uint8_t*)0x7fff001fed3d = t687;
    *(uint8_t*)0x7fff001fed3c = t688;
    *(uint8_t*)0x7fff001fed3b = t689;
    *(uint8_t*)0x7fff001fed3a = t690;
    *(uint8_t*)0x7fff001fed39 = t691;
    *(uint64_t*)0x7fff001fed38 = v10012;

    // 0x14117390a: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v10133;

    // 0x14117391b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10162;

    // 0x141173956: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v10246;

    // 0x14117398d: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141173996: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1411739cb: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1411739d5: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1411739e3: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1411739ef: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141173a17: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v10217;

    // 0x141173a36: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10578;

    // 0x141173a4d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10636;

    // 0x141173a5b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v10656;

    // 0x141173a6d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10678;

    // 0x141173a74: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v10283;

    // 0x141173a85: cmp byte ptr [rbp - 0xb0], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173a93: cmp sil, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141173aca: cmp byte ptr [rbp - 0xa8], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173ad8: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173ae6: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173af1: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173bca: cmp r9, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173be9: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x344120000;

    // 0x141173bf2: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x2b;
    *(uint8_t*)0x7fff001fecba = 0xda;
    *(uint8_t*)0x7fff001fecb9 = 0x62;
    *(uint64_t*)0x7fff001fecb8 = v11295;

    // 0x141173c24: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11343;

    // 0x141173c6e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x7;
    *(uint8_t*)0x7fff001feca3 = 0x44;
    *(uint8_t*)0x7fff001feca2 = 0x12;
    *(uint8_t*)0x7fff001feca1 = 0x7c;
    *(uint64_t*)0x7fff001feca0 = v11414;

    // 0x141173c82: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0xaf;
    *(uint8_t*)0x7fff001fecae = 0x69;
    *(uint8_t*)0x7fff001fecad = 0x88;
    *(uint8_t*)0x7fff001fecac = 0xb7;
    *(uint8_t*)0x7fff001fecab = 0x44;
    *(uint8_t*)0x7fff001fecaa = 0x12;
    *(uint8_t*)0x7fff001feca9 = 0x7c;
    *(uint64_t*)0x7fff001feca8 = v11436;

    // 0x141173c97: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0xaf;
    *(uint8_t*)0x7fff001fecb6 = 0x69;
    *(uint8_t*)0x7fff001fecb5 = 0x88;
    *(uint8_t*)0x7fff001fecb4 = 0xb7;
    *(uint8_t*)0x7fff001fecb3 = 0x44;
    *(uint8_t*)0x7fff001fecb2 = 0x12;
    *(uint8_t*)0x7fff001fecb1 = 0x7c;
    *(uint64_t*)0x7fff001fecb0 = v11458;

    // 0x141173ca4: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v11479;

    // 0x141173cbb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v11521;

    // 0x141173cc5: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v11542;

    // 0x141173cd4: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11564;

    // 0x141173cf3: cmp byte ptr [rbp - 0xb0], sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141173d00: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141173d32: cmp byte ptr [rbp - 0xa8], r10b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141173d40: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141173d4e: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141173d5e: test r10b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141173d88: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11868;

    // 0x141173e20: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v12048;

    // 0x141173e3c: cmp r8, r12
    *(bytes<0>*)<sym> = v11939;

    // 0x141173e45: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v12109;

    // 0x141173e55: cmp qword ptr [rbp - 0x28], r9
    *(bytes<0>*)<sym> = 0xfffffffebbf151fa;

    // 0x141173e5c: cmp r9, rdi
    *(bytes<0>*)<sym> = v12039;

    // 0x141173e62: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v12161;

    // 0x141173ea6: cmp r15, r12
    *(bytes<0>*)<sym> = v12030;

    // 0x141173f3d: cmp qword ptr [rbp - 0x190], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141173f54: cmp r9, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = v12490;

    // 0x141173f5f: cmp r9, r14
    *(bytes<0>*)<sym> = v12490;

    // 0x141173f75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfffffff8bbed83ff;

    // 0x141173f8f: cmp rsi, r14
    *(bytes<0>*)<sym> = v12605;

    // 0x141173fa8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12635;

    // 0x141173fac: cmp rsi, rax
    *(bytes<0>*)<sym> = v12605;

    // 0x141173fb2: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12661;

    // 0x141173fb9: cmp r12, rdx
    *(bytes<0>*)<sym> = v12401;

    // 0x141173fd8: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v12727;

    // 0x141174090: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12933;

    // 0x141174136: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t692;
    *(uint8_t*)0x7fff001fed2e = t693;
    *(uint8_t*)0x7fff001fed2d = t694;
    *(uint8_t*)0x7fff001fed2c = t695;
    *(uint8_t*)0x7fff001fed2b = t696;
    *(uint8_t*)0x7fff001fed2a = t697;
    *(uint8_t*)0x7fff001fed29 = t698;
    *(uint64_t*)0x7fff001fed28 = v13156;

    // 0x141174165: cmp rsi, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t699;

    // 0x141174170: adc edx, 0
    *(bytes<0>*)<sym> = t700;

    // 0x1411741dc: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v13356;

    // 0x1411742ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v13602;

    // 0x14117430b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v13672;

    // 0x141174434: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13977;

    // 0x14117444e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x735e66307f49186e;

    // 0x141174486: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v14071;

    // 0x14117450f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14236;

    // 0x141174517: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14254;

    // 0x141174526: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14273;

    // 0x141174589: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4ef8d6124246986f;

    // 0x1411745c1: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v14454;

    // 0x1411745d2: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v14485;

    // 0x1411746d7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb52b5fa5e273bdad;

    // 0x14117470c: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v14849;

    // 0x14117471d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0x13;
    *(uint8_t*)0x7fff001fed1d = 0xd;
    *(uint8_t*)0x7fff001fed1c = 0xfb;
    *(uint8_t*)0x7fff001fed1b = 0x1d;
    *(uint8_t*)0x7fff001fed1a = 0x33;
    *(uint8_t*)0x7fff001fed19 = 0xbd;
    *(uint64_t*)0x7fff001fed18 = v14878;

    // 0x141174724: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v14311;

    // 0x14117474a: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v14939;

    // 0x14117486a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15256;

    // 0x1411748bc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15339;

    // 0x14117491d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15481;

    // 0x14117493a: mov ecx, r8d
    *(bytes<0>*)<sym> = t701;

    // 0x141174942: or ecx, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x141174961: cmp rdi, r9
    *(bytes<0>*)<sym> = t703;

    // 0x141174967: add eax, r8d
    *(bytes<0>*)<sym> = t704;

    // 0x14117496e: cmp rdi, r8
    *(bytes<0>*)<sym> = t705;

    // 0x141174971: sbb eax, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x141174973: add eax, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x1411749d6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v15715;

    // 0x141174a1f: mov ebx, r12d
    *(bytes<0>*)<sym> = t708;

    // 0x141174a22: or ebx, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x141174a34: cmp rdx, r15
    *(bytes<0>*)<sym> = t710;

    // 0x141174a3b: add r9d, r12d
    *(bytes<0>*)<sym> = t711;

    // 0x141174a45: cmp rdx, r15
    *(bytes<0>*)<sym> = t712;

    // 0x141174a48: sbb r9d, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x141174a4b: add r9d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x141174a72: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t715;
    *(uint8_t*)0x7fff001fecf6 = t716;
    *(uint8_t*)0x7fff001fecf5 = t717;
    *(uint8_t*)0x7fff001fecf4 = t718;
    *(uint8_t*)0x7fff001fecf3 = t719;
    *(uint8_t*)0x7fff001fecf2 = t720;
    *(uint8_t*)0x7fff001fecf1 = t721;
    *(uint64_t*)0x7fff001fecf0 = v15982;

    // 0x141174ae3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t722;
    *(uint8_t*)0x7fff001fed16 = t723;
    *(uint8_t*)0x7fff001fed15 = t724;
    *(uint8_t*)0x7fff001fed14 = t725;
    *(uint8_t*)0x7fff001fed13 = t726;
    *(uint8_t*)0x7fff001fed12 = t727;
    *(uint8_t*)0x7fff001fed11 = t728;
    *(uint64_t*)0x7fff001fed10 = v16119;

    // 0x141174b2a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t729;
    *(uint8_t*)0x7fff001fed9e = t730;
    *(uint8_t*)0x7fff001fed9d = t731;
    *(uint8_t*)0x7fff001fed9c = t732;
    *(uint8_t*)0x7fff001fed9b = t733;
    *(uint8_t*)0x7fff001fed9a = t734;
    *(uint8_t*)0x7fff001fed99 = t735;
    *(uint64_t*)0x7fff001fed98 = v16244;

    // 0x141174b4f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16280;

    // 0x141174b5e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v16302;

    // 0x141174bc0: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141174bd7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16432;

    // 0x141174bf2: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v16463;

    // 0x141174bf9: cmp r14, r12
    *(bytes<0>*)<sym> = v16400;

    // 0x141174c00: cmp r11, r12
    *(bytes<0>*)<sym> = v16391;

    // 0x141174c49: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t736;
    *(uint8_t*)0x7fff001fedee = t737;
    *(uint8_t*)0x7fff001feded = t738;
    *(uint8_t*)0x7fff001fedec = t739;
    *(uint8_t*)0x7fff001fedeb = t740;
    *(uint8_t*)0x7fff001fedea = t741;
    *(uint8_t*)0x7fff001fede9 = t742;
    *(uint64_t*)0x7fff001fede8 = v16590;

    // 0x141174cbb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141174cc9: cmp r14, rdx
    *(bytes<0>*)<sym> = v16731;

    // 0x141174d14: or ecx, esi
    *(bytes<0>*)<sym> = t743;

    // 0x141174d16: cmp r14, rdi
    *(bytes<0>*)<sym> = t744;

    // 0x141174d19: adc r10d, esi
    *(bytes<0>*)<sym> = t745;

    // 0x141174d1f: cmp r14, rdx
    *(bytes<0>*)<sym> = v16856;

    // 0x141174d22: sbb r10d, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x141174d3d: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v16932;

    // 0x141174d6c: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t747;
    *(uint8_t*)0x7fff001fece6 = t748;
    *(uint8_t*)0x7fff001fece5 = t749;
    *(uint8_t*)0x7fff001fece4 = t750;
    *(uint8_t*)0x7fff001fece3 = t751;
    *(uint8_t*)0x7fff001fece2 = t752;
    *(uint8_t*)0x7fff001fece1 = t753;
    *(uint64_t*)0x7fff001fece0 = v17019;

    // 0x141174dcb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v17112;

    // 0x141174f35: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141174f3f: cmp rdi, rcx
    *(bytes<0>*)<sym> = v17529;

    // 0x141174f4d: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v17602;

    // 0x141174f57: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v17615;

    // 0x141174f62: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t761;
    *(uint8_t*)0x7fff001fee76 = t762;
    *(uint8_t*)0x7fff001fee75 = t763;
    *(uint8_t*)0x7fff001fee74 = t764;
    *(uint8_t*)0x7fff001fee73 = t765;
    *(uint8_t*)0x7fff001fee72 = t766;
    *(uint8_t*)0x7fff001fee71 = t767;
    *(uint64_t*)0x7fff001fee70 = v17628;

    // 0x141174f6a: mov qword ptr [rcx + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v17641;

    // 0x141174f72: mov qword ptr [rcx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t768;
    *(uint8_t*)0x7fff001fee96 = t769;
    *(uint8_t*)0x7fff001fee95 = t770;
    *(uint8_t*)0x7fff001fee94 = t771;
    *(uint8_t*)0x7fff001fee93 = t772;
    *(uint8_t*)0x7fff001fee92 = t773;
    *(uint8_t*)0x7fff001fee91 = t774;
    *(uint64_t*)0x7fff001fee90 = v17654;

    // 0x141174f76: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t775;
    *(uint8_t*)0x7fff001feece = t776;
    *(uint8_t*)0x7fff001feecd = t777;
    *(uint8_t*)0x7fff001feecc = t778;
    *(uint8_t*)0x7fff001feecb = t779;
    *(uint8_t*)0x7fff001feeca = t780;
    *(uint8_t*)0x7fff001feec9 = t781;
    *(uint64_t*)0x7fff001feec8 = v16699;

    // 0x141174f84: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t782;
    *(uint8_t*)0x7fff001fef2e = t783;
    *(uint8_t*)0x7fff001fef2d = t784;
    *(uint8_t*)0x7fff001fef2c = t785;
    *(uint8_t*)0x7fff001fef2b = t786;
    *(uint8_t*)0x7fff001fef2a = t787;
    *(uint8_t*)0x7fff001fef29 = t788;
    *(uint64_t*)0x7fff001fef28 = v17678;

    // 0x141174f8b: mov qword ptr [rcx + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v17286;

    // 0x141174f92: mov qword ptr [rcx + 0xf8], r9
    *(uint64_t*)0x7fff001fef38 = v17306;

    // 0x141174f99: mov qword ptr [rcx + 0x100], r10
    *(uint64_t*)0x7fff001fef40 = v17324;

    // 0x141174fa0: mov qword ptr [rcx + 0x158], r13
    *(uint64_t*)0x7fff001fef98 = v17477;

    // 0x141175093: cmp r10, rcx
    *(bytes<0>*)<sym> = v18006;

    // 0x14117509d: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411750cb: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v18144;

    // 0x14117515f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v18283;

    // 0x141175192: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x32;
    *(uint8_t*)0x7fff001fefe6 = 0x24;
    *(uint8_t*)0x7fff001fefe5 = 0x31;
    *(uint8_t*)0x7fff001fefe4 = 0xb6;
    *(uint8_t*)0x7fff001fefe3 = 0x9d;
    *(uint8_t*)0x7fff001fefe2 = 0xe6;
    *(uint8_t*)0x7fff001fefe1 = 0x92;
    *(uint64_t*)0x7fff001fefe0 = v18338;

    // 0x1411751a4: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x89;
    *(uint8_t*)0x7fff001fefee = 0x76;
    *(uint8_t*)0x7fff001fefed = 0x5c;
    *(uint8_t*)0x7fff001fefec = 0x7b;
    *(uint8_t*)0x7fff001fefeb = 0x55;
    *(uint8_t*)0x7fff001fefea = 0xe3;
    *(uint8_t*)0x7fff001fefe9 = 0x3f;
    *(uint64_t*)0x7fff001fefe8 = v18357;

    // 0x1411751c0: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xc4;
    *(uint8_t*)0x7fff001feff6 = 0x6e;
    *(uint8_t*)0x7fff001feff5 = 0xc5;
    *(uint8_t*)0x7fff001feff4 = 0xa;
    *(uint8_t*)0x7fff001feff3 = 0xa;
    *(uint8_t*)0x7fff001feff2 = 0x3b;
    *(uint8_t*)0x7fff001feff1 = 0x22;
    *(uint64_t*)0x7fff001feff0 = v18380;

    // 0x140444898: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x14044489c;

    // 0x140489a95: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x140489a9a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t789;
    *(uint8_t*)0x7fff001fee46 = t790;
    *(uint8_t*)0x7fff001fee45 = t791;
    *(uint8_t*)0x7fff001fee44 = t792;
    *(uint8_t*)0x7fff001fee43 = t793;
    *(uint8_t*)0x7fff001fee42 = t794;
    *(uint8_t*)0x7fff001fee41 = t795;
    *(uint64_t*)0x7fff001fee40 = v18623;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t796;
    *(uint8_t*)0x7fff001fee6e = t797;
    *(uint8_t*)0x7fff001fee6d = t798;
    *(uint8_t*)0x7fff001fee6c = t799;
    *(uint8_t*)0x7fff001fee6b = t800;
    *(uint8_t*)0x7fff001fee6a = t801;
    *(uint8_t*)0x7fff001fee69 = t802;
    *(uint64_t*)0x7fff001fee68 = v18629;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v18633;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t803;
    *(uint8_t*)0x7fff001fee8e = t804;
    *(uint8_t*)0x7fff001fee8d = t805;
    *(uint8_t*)0x7fff001fee8c = t806;
    *(uint8_t*)0x7fff001fee8b = t807;
    *(uint8_t*)0x7fff001fee8a = t808;
    *(uint8_t*)0x7fff001fee89 = t809;
    *(uint64_t*)0x7fff001fee88 = v18635;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t810;
    *(uint8_t*)0x7fff001feec6 = t811;
    *(uint8_t*)0x7fff001feec5 = t812;
    *(uint8_t*)0x7fff001feec4 = t813;
    *(uint8_t*)0x7fff001feec3 = t814;
    *(uint8_t*)0x7fff001feec2 = t815;
    *(uint8_t*)0x7fff001feec1 = t816;
    *(uint64_t*)0x7fff001feec0 = v18643;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v18655;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v18909;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v18923;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v18957;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v18970;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t817;
    *(uint8_t*)0x7fff001fee1e = t818;
    *(uint8_t*)0x7fff001fee1d = t819;
    *(uint8_t*)0x7fff001fee1c = t820;
    *(uint8_t*)0x7fff001fee1b = t821;
    *(uint8_t*)0x7fff001fee1a = t822;
    *(uint8_t*)0x7fff001fee19 = t823;
    *(uint64_t*)0x7fff001fee18 = v18673;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v19032;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = t824;
    *(uint8_t*)0x7fff001fef26 = t825;
    *(uint8_t*)0x7fff001fef25 = t826;
    *(uint8_t*)0x7fff001fef24 = t827;
    *(uint8_t*)0x7fff001fef23 = t828;
    *(uint8_t*)0x7fff001fef22 = t829;
    *(uint8_t*)0x7fff001fef21 = t830;
    *(uint64_t*)0x7fff001fef20 = v18653;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v19048;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18657;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v18659;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v18661;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t831;
    *(uint8_t*)0x7fff001fef5e = t832;
    *(uint8_t*)0x7fff001fef5d = t833;
    *(uint8_t*)0x7fff001fef5c = t834;
    *(uint8_t*)0x7fff001fef5b = t835;
    *(uint8_t*)0x7fff001fef5a = t836;
    *(uint8_t*)0x7fff001fef59 = t837;
    *(uint64_t*)0x7fff001fef58 = v18665;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v18667;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t838;
    *(uint8_t*)0x7fff001fef8e = t839;
    *(uint8_t*)0x7fff001fef8d = t840;
    *(uint8_t*)0x7fff001fef8c = t841;
    *(uint8_t*)0x7fff001fef8b = t842;
    *(uint8_t*)0x7fff001fef8a = t843;
    *(uint8_t*)0x7fff001fef89 = t844;
    *(uint64_t*)0x7fff001fef88 = v19045;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v18675;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefa8 = v18679;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x140489aa4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v19319;

    // 0x1428a6eaa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v19352;

    // 0x1428a6ebb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v19373;

    // 0x14099e65f: push rbp
    *(uint8_t*)0x7fff001fee27 = t831;
    *(uint8_t*)0x7fff001fee26 = t832;
    *(uint8_t*)0x7fff001fee25 = t833;
    *(uint8_t*)0x7fff001fee24 = t834;
    *(uint8_t*)0x7fff001fee23 = t835;
    *(uint8_t*)0x7fff001fee22 = t836;
    *(uint8_t*)0x7fff001fee21 = t837;
    *(uint64_t*)0x7fff001fee20 = v18665;

    // 0x14099e693: cmp r15, rax
    *(bytes<0>*)<sym> = 0x398bb98ea678648;

    // 0x14099e69c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee18 = v19464;

    // 0x14099e6ca: cmp r15, r9
    *(bytes<0>*)<sym> = 0xf5e7a712709bafc2;

    // 0x14099e6e7: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x1feff8;

    // 0x14099e705: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x14099e730: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee10 = v19541;

    // 0x14099e738: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x14099e759: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed50 = v19706;

    // 0x14099e78a: cmp r15, r8
    *(bytes<0>*)<sym> = 0xd2c847c53cf0c2b8;

    // 0x14099e791: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee08 = v19784;

    // 0x14099e7a5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0x1a;
    *(uint8_t*)0x7fff001fed65 = 0xc2;
    *(uint8_t*)0x7fff001fed64 = 0xb5;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xb1;
    *(uint8_t*)0x7fff001fed61 = 0x85;
    *(uint64_t*)0x7fff001fed60 = v19825;

    // 0x14099e7f0: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed70 = v19904;

    // 0x14099e893: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee07 = t845;
    *(uint8_t*)0x7fff001fee06 = t846;
    *(uint8_t*)0x7fff001fee05 = t847;
    *(uint8_t*)0x7fff001fee04 = t848;
    *(uint8_t*)0x7fff001fee03 = t849;
    *(uint8_t*)0x7fff001fee02 = t850;
    *(uint8_t*)0x7fff001fee01 = t851;
    *(uint64_t*)0x7fff001fee00 = v20090;

    // 0x14099e89f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed6f = t852;
    *(uint8_t*)0x7fff001fed6e = t853;
    *(uint8_t*)0x7fff001fed6d = t854;
    *(uint8_t*)0x7fff001fed6c = t855;
    *(uint8_t*)0x7fff001fed6b = t856;
    *(uint8_t*)0x7fff001fed6a = t857;
    *(uint8_t*)0x7fff001fed69 = t858;
    *(uint64_t*)0x7fff001fed68 = v20109;

    // 0x14099e8a9: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed5f = t859;
    *(uint8_t*)0x7fff001fed5e = t860;
    *(uint8_t*)0x7fff001fed5d = t861;
    *(uint8_t*)0x7fff001fed5c = t862;
    *(uint8_t*)0x7fff001fed5b = t863;
    *(uint8_t*)0x7fff001fed5a = t864;
    *(uint8_t*)0x7fff001fed59 = t865;
    *(uint64_t*)0x7fff001fed58 = v20128;

    // 0x14099e8d2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20179;

    // 0x14099e8e9: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed87 = t866;
    *(uint8_t*)0x7fff001fed86 = t867;
    *(uint8_t*)0x7fff001fed85 = t868;
    *(uint8_t*)0x7fff001fed84 = t869;
    *(uint8_t*)0x7fff001fed83 = t870;
    *(uint8_t*)0x7fff001fed82 = t871;
    *(uint8_t*)0x7fff001fed81 = t872;
    *(uint64_t*)0x7fff001fed80 = v19967;

    // 0x14099e926: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20279;

    // 0x14099e970: cmp r10, rcx
    *(bytes<0>*)<sym> = t873;

    // 0x14099e976: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001fed90 = v20383;

    // 0x14099e985: and ecx, ebx
    *(bytes<0>*)<sym> = t874;

    // 0x14099e98a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fedcf = t875;
    *(uint8_t*)0x7fff001fedce = t876;
    *(uint8_t*)0x7fff001fedcd = t877;
    *(uint8_t*)0x7fff001fedcc = t878;
    *(uint8_t*)0x7fff001fedcb = t879;
    *(uint8_t*)0x7fff001fedca = t880;
    *(uint8_t*)0x7fff001fedc9 = t881;
    *(uint64_t*)0x7fff001fedc8 = v20401;

    // 0x14099ea4e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fedd0 = v20620;

    // 0x14099ea79: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001feda0 = v20469;

    // 0x14099eaad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x466c2f5fc06e0abb;

    // 0x14099eadd: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fede0 = v20800;

    // 0x14099eaeb: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001fed98 = v20829;

    // 0x14099ebbb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee1f = t882;
    *(uint8_t*)0x7fff001fee1e = t883;
    *(uint8_t*)0x7fff001fee1d = t884;
    *(uint8_t*)0x7fff001fee1c = t885;
    *(uint8_t*)0x7fff001fee1b = t886;
    *(uint8_t*)0x7fff001fee1a = t887;
    *(uint8_t*)0x7fff001fee19 = t888;
    *(uint64_t*)0x7fff001fee18 = v20879;

    // 0x14099ec01: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fedf0 = v19436;

    // 0x14099ec18: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fedd8 = v21191;

    // 0x14099ec53: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fedf8 = v21264;

    // 0x14099ed48: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fede8 = v21554;

    // 0x14099ed96: cmp r15, rcx
    *(bytes<0>*)<sym> = t889;

    // 0x14099edd3: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee0f = t890;
    *(uint8_t*)0x7fff001fee0e = t891;
    *(uint8_t*)0x7fff001fee0d = t892;
    *(uint8_t*)0x7fff001fee0c = t893;
    *(uint8_t*)0x7fff001fee0b = t894;
    *(uint8_t*)0x7fff001fee0a = t895;
    *(uint8_t*)0x7fff001fee09 = t896;
    *(uint64_t*)0x7fff001fee08 = v21724;

    // 0x14099edf3: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedb8 = v21322;

    // 0x14099edfb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v21797;

    // 0x14099ee19: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedc0 = v21706;

    // 0x14099ee20: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedb7 = t897;
    *(uint8_t*)0x7fff001fedb6 = t898;
    *(uint8_t*)0x7fff001fedb5 = t899;
    *(uint8_t*)0x7fff001fedb4 = t900;
    *(uint8_t*)0x7fff001fedb3 = t901;
    *(uint8_t*)0x7fff001fedb2 = t902;
    *(uint8_t*)0x7fff001fedb1 = t903;
    *(uint64_t*)0x7fff001fedb0 = v21853;

    // 0x14099ef09: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee10 = v22146;

    // 0x14099ef10: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee07 = t904;
    *(uint8_t*)0x7fff001fee06 = t905;
    *(uint8_t*)0x7fff001fee05 = t906;
    *(uint8_t*)0x7fff001fee04 = t907;
    *(uint8_t*)0x7fff001fee03 = t908;
    *(uint8_t*)0x7fff001fee02 = t909;
    *(uint8_t*)0x7fff001fee01 = t910;
    *(uint64_t*)0x7fff001fee00 = v22165;

    // 0x14099ef2b: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xfff235b6c0000000;

    // 0x14099ef32: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1aa4bf08000000;

    // 0x14099ef50: mov qword ptr [rdx + rdi], r15
    *(uint8_t*)0x7fff001fed4f = 0x16;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x7a;
    *(uint8_t*)0x7fff001fed4c = 0x14;
    *(uint8_t*)0x7fff001fed4b = 0xc9;
    *(uint8_t*)0x7fff001fed4a = 0xd0;
    *(uint8_t*)0x7fff001fed49 = 0x44;
    *(uint64_t*)0x7fff001fed48 = v22239;

    // 0x14099ef5f: cmp r10, r11
    *(bytes<0>*)<sym> = 0xfffffffffbfe5df4;

    // 0x14099ef7e: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xb312d306;

    // 0x14099ef9f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee1f = t911;
    *(uint8_t*)0x7fff001fee1e = t912;
    *(uint8_t*)0x7fff001fee1d = t913;
    *(uint8_t*)0x7fff001fee1c = t914;
    *(uint8_t*)0x7fff001fee1b = t915;
    *(uint8_t*)0x7fff001fee1a = t916;
    *(uint8_t*)0x7fff001fee19 = t917;
    *(uint64_t*)0x7fff001fee18 = v22382;

    // 0x14099f01b: mov edi, r12d
    *(bytes<0>*)<sym> = t918;

    // 0x14099f01e: and edi, 0x9b653263
    *(bytes<0>*)<sym> = t919;

    // 0x14099f050: and r12d, 0x632b52cc
    *(bytes<0>*)<sym> = t920;

    // 0x14099f05a: cmp rdx, r8
    *(bytes<0>*)<sym> = t921;

    // 0x14099f061: or r10d, r12d
    *(bytes<0>*)<sym> = t922;

    // 0x14099f064: cmp r8, r9
    *(bytes<0>*)<sym> = t923;

    // 0x14099f06f: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee3f = t924;
    *(uint8_t*)0x7fff001fee3e = t925;
    *(uint8_t*)0x7fff001fee3d = t926;
    *(uint8_t*)0x7fff001fee3c = t927;
    *(uint8_t*)0x7fff001fee3b = t928;
    *(uint8_t*)0x7fff001fee3a = t929;
    *(uint8_t*)0x7fff001fee39 = t930;
    *(uint64_t*)0x7fff001fee38 = v22627;

    // 0x14099f077: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee47 = t931;
    *(uint8_t*)0x7fff001fee46 = t932;
    *(uint8_t*)0x7fff001fee45 = t933;
    *(uint8_t*)0x7fff001fee44 = t934;
    *(uint8_t*)0x7fff001fee43 = t935;
    *(uint8_t*)0x7fff001fee42 = t936;
    *(uint8_t*)0x7fff001fee41 = t937;
    *(uint64_t*)0x7fff001fee40 = v22640;

    // 0x14099f080: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee6f = t938;
    *(uint8_t*)0x7fff001fee6e = t939;
    *(uint8_t*)0x7fff001fee6d = t940;
    *(uint8_t*)0x7fff001fee6c = t941;
    *(uint8_t*)0x7fff001fee6b = t942;
    *(uint8_t*)0x7fff001fee6a = t943;
    *(uint8_t*)0x7fff001fee69 = t944;
    *(uint64_t*)0x7fff001fee68 = v22653;

    // 0x14099f085: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee8f = t945;
    *(uint8_t*)0x7fff001fee8e = t946;
    *(uint8_t*)0x7fff001fee8d = t947;
    *(uint8_t*)0x7fff001fee8c = t948;
    *(uint8_t*)0x7fff001fee8b = t949;
    *(uint8_t*)0x7fff001fee8a = t950;
    *(uint8_t*)0x7fff001fee89 = t951;
    *(uint64_t*)0x7fff001fee88 = v22564;

    // 0x14099f08a: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feec7 = t952;
    *(uint8_t*)0x7fff001feec6 = t953;
    *(uint8_t*)0x7fff001feec5 = t954;
    *(uint8_t*)0x7fff001feec4 = t955;
    *(uint8_t*)0x7fff001feec3 = t956;
    *(uint8_t*)0x7fff001feec2 = t957;
    *(uint8_t*)0x7fff001feec1 = t958;
    *(uint64_t*)0x7fff001feec0 = v22476;

    // 0x14099f092: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef8f = t959;
    *(uint8_t*)0x7fff001fef8e = t960;
    *(uint8_t*)0x7fff001fef8d = t961;
    *(uint8_t*)0x7fff001fef8c = t962;
    *(uint8_t*)0x7fff001fef8b = t963;
    *(uint8_t*)0x7fff001fef8a = t964;
    *(uint8_t*)0x7fff001fef89 = t965;
    *(uint64_t*)0x7fff001fef88 = v22494;

    // 0x14099f09a: adc edi, 0
    *(bytes<0>*)<sym> = t966;

    // 0x14099f09d: sub edi, r10d
    *(bytes<0>*)<sym> = t967;

    // 0x14099f0a0: add edi, 0x3195a966
    *(bytes<0>*)<sym> = t968;

    // 0x14099f0bb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefaf = t969;
    *(uint8_t*)0x7fff001fefae = t970;
    *(uint8_t*)0x7fff001fefad = t971;
    *(uint8_t*)0x7fff001fefac = t972;
    *(uint8_t*)0x7fff001fefab = t973;
    *(uint8_t*)0x7fff001fefaa = t974;
    *(uint8_t*)0x7fff001fefa9 = t975;
    *(uint64_t*)0x7fff001fefa8 = v22754;

    // 0x14099f151: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = t976;
    *(uint8_t*)0x7fff001fefd6 = t977;
    *(uint8_t*)0x7fff001fefd5 = t978;
    *(uint8_t*)0x7fff001fefd4 = t979;
    *(uint8_t*)0x7fff001fefd3 = t980;
    *(uint8_t*)0x7fff001fefd2 = t981;
    *(uint8_t*)0x7fff001fefd1 = t982;
    *(uint64_t*)0x7fff001fefd0 = v22919;

    // 0x14099f187: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint64_t*)0x7fff001fefd8 = v22974;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v23166;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t983;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v22643;
    *(uint8_t*)0x7fff001fed9e = v22644;
    *(uint8_t*)0x7fff001fed9d = v22645;
    *(uint8_t*)0x7fff001fed9c = v22646;
    *(uint8_t*)0x7fff001fed9b = v22647;
    *(uint8_t*)0x7fff001fed9a = v22648;
    *(uint8_t*)0x7fff001fed99 = v22649;
    *(uint8_t*)0x7fff001fed97 = v22630;
    *(uint8_t*)0x7fff001fed96 = v22631;
    *(uint8_t*)0x7fff001fed95 = v22632;
    *(uint8_t*)0x7fff001fed94 = v22633;
    *(uint8_t*)0x7fff001fed93 = v22634;
    *(uint8_t*)0x7fff001fed92 = v22635;
    *(uint8_t*)0x7fff001fed91 = v22636;
    *(uint128_t*)0x7fff001fed90 = v23199;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t984;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v18785;
    *(uint8_t*)0x7fff001fedce = v18786;
    *(uint8_t*)0x7fff001fedcd = v18787;
    *(uint8_t*)0x7fff001fedcc = v18788;
    *(uint8_t*)0x7fff001fedcb = v18789;
    *(uint8_t*)0x7fff001fedca = v18790;
    *(uint8_t*)0x7fff001fedc9 = v18791;
    *(uint8_t*)0x7fff001fedc7 = v22656;
    *(uint8_t*)0x7fff001fedc6 = v22657;
    *(uint8_t*)0x7fff001fedc5 = v22658;
    *(uint8_t*)0x7fff001fedc4 = v22659;
    *(uint8_t*)0x7fff001fedc3 = v22660;
    *(uint8_t*)0x7fff001fedc2 = v22661;
    *(uint8_t*)0x7fff001fedc1 = v22662;
    *(uint128_t*)0x7fff001fedc0 = v23314;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x270000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t985;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v18826;
    *(uint8_t*)0x7fff001fedee = v18827;
    *(uint8_t*)0x7fff001feded = v18828;
    *(uint8_t*)0x7fff001fedec = v18829;
    *(uint8_t*)0x7fff001fedeb = v18830;
    *(uint8_t*)0x7fff001fedea = v18831;
    *(uint8_t*)0x7fff001fede9 = v18832;
    *(uint8_t*)0x7fff001fede7 = v22667;
    *(uint8_t*)0x7fff001fede6 = v22668;
    *(uint8_t*)0x7fff001fede5 = v22669;
    *(uint8_t*)0x7fff001fede4 = v22670;
    *(uint8_t*)0x7fff001fede3 = v22671;
    *(uint8_t*)0x7fff001fede2 = v22672;
    *(uint8_t*)0x7fff001fede1 = v22673;
    *(uint128_t*)0x7fff001fede0 = v23391;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t986;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v22678;
    *(uint8_t*)0x7fff001fee1e = v22679;
    *(uint8_t*)0x7fff001fee1d = v22680;
    *(uint8_t*)0x7fff001fee1c = v22681;
    *(uint8_t*)0x7fff001fee1b = v22682;
    *(uint8_t*)0x7fff001fee1a = v22683;
    *(uint8_t*)0x7fff001fee19 = v22684;
    *(uint8_t*)0x7fff001fee17 = v18856;
    *(uint8_t*)0x7fff001fee16 = v18857;
    *(uint8_t*)0x7fff001fee15 = v18858;
    *(uint8_t*)0x7fff001fee14 = v18859;
    *(uint8_t*)0x7fff001fee13 = v18860;
    *(uint8_t*)0x7fff001fee12 = v18861;
    *(uint8_t*)0x7fff001fee11 = v18862;
    *(uint128_t*)0x7fff001fee10 = v23506;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t987;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v19092;
    *(uint8_t*)0x7fff001fee7e = v19093;
    *(uint8_t*)0x7fff001fee7d = v19094;
    *(uint8_t*)0x7fff001fee7c = v19095;
    *(uint8_t*)0x7fff001fee7b = v19096;
    *(uint8_t*)0x7fff001fee7a = v19097;
    *(uint8_t*)0x7fff001fee79 = v19098;
    *(uint8_t*)0x7fff001fee77 = v19073;
    *(uint8_t*)0x7fff001fee76 = v19074;
    *(uint8_t*)0x7fff001fee75 = v19075;
    *(uint8_t*)0x7fff001fee74 = v19076;
    *(uint8_t*)0x7fff001fee73 = v19077;
    *(uint8_t*)0x7fff001fee72 = v19078;
    *(uint8_t*)0x7fff001fee71 = v19079;
    *(uint128_t*)0x7fff001fee70 = v23735;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x49;
    *(uint8_t*)0x7fff001fee86 = 0x8d;
    *(uint8_t*)0x7fff001fee85 = 0x2f;
    *(uint8_t*)0x7fff001fee84 = 0x59;
    *(uint8_t*)0x7fff001fee83 = 0x8a;
    *(uint8_t*)0x7fff001fee82 = 0x14;
    *(uint8_t*)0x7fff001fee81 = 0xb2;
    *(uint128_t*)0x7fff001fee80 = 0x498d2f598a14b2e6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t988;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v19177;
    *(uint8_t*)0x7fff001feebe = v19178;
    *(uint8_t*)0x7fff001feebd = v19179;
    *(uint8_t*)0x7fff001feebc = v19180;
    *(uint8_t*)0x7fff001feebb = v19181;
    *(uint8_t*)0x7fff001feeba = v19182;
    *(uint8_t*)0x7fff001feeb9 = v19183;
    *(uint8_t*)0x7fff001feeb7 = v19166;
    *(uint8_t*)0x7fff001feeb6 = v19167;
    *(uint8_t*)0x7fff001feeb5 = v19168;
    *(uint8_t*)0x7fff001feeb4 = v19169;
    *(uint8_t*)0x7fff001feeb3 = v19170;
    *(uint8_t*)0x7fff001feeb2 = v19171;
    *(uint8_t*)0x7fff001feeb1 = v19172;
    *(uint128_t*)0x7fff001feeb0 = v23888;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t989;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v19237;
    *(uint8_t*)0x7fff001feeee = v19238;
    *(uint8_t*)0x7fff001feeed = v19239;
    *(uint8_t*)0x7fff001feeec = v19240;
    *(uint8_t*)0x7fff001feeeb = v19241;
    *(uint8_t*)0x7fff001feeea = v19242;
    *(uint8_t*)0x7fff001feee9 = v19243;
    *(uint8_t*)0x7fff001feee7 = v22689;
    *(uint8_t*)0x7fff001feee6 = v22690;
    *(uint8_t*)0x7fff001feee5 = v22691;
    *(uint8_t*)0x7fff001feee4 = v22692;
    *(uint8_t*)0x7fff001feee3 = v22693;
    *(uint8_t*)0x7fff001feee2 = v22694;
    *(uint8_t*)0x7fff001feee1 = v22695;
    *(uint128_t*)0x7fff001feee0 = v24003;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t990;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v19286;
    *(uint8_t*)0x7fff001fef0e = v19287;
    *(uint8_t*)0x7fff001fef0d = v19288;
    *(uint8_t*)0x7fff001fef0c = v19289;
    *(uint8_t*)0x7fff001fef0b = v19290;
    *(uint8_t*)0x7fff001fef0a = v19291;
    *(uint8_t*)0x7fff001fef09 = v19292;
    *(uint8_t*)0x7fff001fef07 = v22763;
    *(uint8_t*)0x7fff001fef06 = v22764;
    *(uint8_t*)0x7fff001fef05 = v22765;
    *(uint8_t*)0x7fff001fef04 = v22766;
    *(uint8_t*)0x7fff001fef03 = v22767;
    *(uint8_t*)0x7fff001fef02 = v22768;
    *(uint8_t*)0x7fff001fef01 = v22769;
    *(uint128_t*)0x7fff001fef00 = v24080;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t991;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v22928;
    *(uint8_t*)0x7fff001fef2e = v22929;
    *(uint8_t*)0x7fff001fef2d = v22930;
    *(uint8_t*)0x7fff001fef2c = v22931;
    *(uint8_t*)0x7fff001fef2b = v22932;
    *(uint8_t*)0x7fff001fef2a = v22933;
    *(uint8_t*)0x7fff001fef29 = v22934;
    *(uint8_t*)0x7fff001fef27 = v19297;
    *(uint8_t*)0x7fff001fef26 = v19298;
    *(uint8_t*)0x7fff001fef25 = v19299;
    *(uint8_t*)0x7fff001fef24 = v19300;
    *(uint8_t*)0x7fff001fef23 = v19301;
    *(uint8_t*)0x7fff001fef22 = v19302;
    *(uint8_t*)0x7fff001fef21 = v19303;
    *(uint128_t*)0x7fff001fef20 = v24157;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc1235: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed97 = t992;
    *(uint8_t*)0x7fff001fed96 = t993;
    *(uint8_t*)0x7fff001fed95 = t994;
    *(uint8_t*)0x7fff001fed94 = t995;
    *(uint8_t*)0x7fff001fed93 = t996;
    *(uint8_t*)0x7fff001fed92 = t997;
    *(uint8_t*)0x7fff001fed91 = t998;
    *(uint64_t*)0x7fff001fed90 = v24219;

    // 0x140fc1246: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef2f = t999;
    *(uint8_t*)0x7fff001fef2e = t1000;
    *(uint8_t*)0x7fff001fef2d = t1001;
    *(uint8_t*)0x7fff001fef2c = t1002;
    *(uint8_t*)0x7fff001fef2b = t1003;
    *(uint8_t*)0x7fff001fef2a = t1004;
    *(uint8_t*)0x7fff001fef29 = t1005;
    *(uint64_t*)0x7fff001fef28 = v24240;

    // 0x1425bf8fa: push rbp
    *(uint8_t*)0x7fff001fed87 = t1006;
    *(uint8_t*)0x7fff001fed86 = t1007;
    *(uint8_t*)0x7fff001fed85 = t1008;
    *(uint8_t*)0x7fff001fed84 = t1009;
    *(uint8_t*)0x7fff001fed83 = t1010;
    *(uint8_t*)0x7fff001fed82 = t1011;
    *(uint8_t*)0x7fff001fed81 = t1012;
    *(uint64_t*)0x7fff001fed80 = v23162;

    // 0x1425bf90c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fec8f = t1013;
    *(uint8_t*)0x7fff001fec8e = t1014;
    *(uint8_t*)0x7fff001fec8d = t1015;
    *(uint8_t*)0x7fff001fec8c = t1016;
    *(uint8_t*)0x7fff001fec8b = t1017;
    *(uint8_t*)0x7fff001fec8a = t1018;
    *(uint8_t*)0x7fff001fec89 = t1019;
    *(uint64_t*)0x7fff001fec88 = v24303;

    // 0x1425bf93c: cmp r12, rax
    *(bytes<0>*)<sym> = t1020;

    // 0x1425bf943: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v24346;

    // 0x1425bf953: cmp r12, rax
    *(bytes<0>*)<sym> = t1021;

    // 0x1425bf95d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v24376;

    // 0x1425bf96d: cmp r12, rax
    *(bytes<0>*)<sym> = t1022;

    // 0x1425bf974: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v24408;

    // 0x1425bf984: cmp r12, rax
    *(bytes<0>*)<sym> = t1023;

    // 0x1425bf98e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v24438;

    // 0x1425bf9c6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fed27 = t1024;
    *(uint8_t*)0x7fff001fed26 = t1025;
    *(uint8_t*)0x7fff001fed25 = t1026;
    *(uint8_t*)0x7fff001fed24 = t1027;
    *(uint8_t*)0x7fff001fed23 = t1028;
    *(uint8_t*)0x7fff001fed22 = t1029;
    *(uint8_t*)0x7fff001fed21 = t1030;
    *(uint64_t*)0x7fff001fed20 = v24512;

    // 0x1425bf9ce: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fed57 = t1031;
    *(uint8_t*)0x7fff001fed56 = t1032;
    *(uint8_t*)0x7fff001fed55 = t1033;
    *(uint8_t*)0x7fff001fed54 = t1034;
    *(uint8_t*)0x7fff001fed53 = t1035;
    *(uint8_t*)0x7fff001fed52 = t1036;
    *(uint8_t*)0x7fff001fed51 = t1037;
    *(uint64_t*)0x7fff001fed50 = v24525;

    // 0x1425bf9d6: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v24538;

    // 0x1425bf9e1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fed17 = t1038;
    *(uint8_t*)0x7fff001fed16 = t1039;
    *(uint8_t*)0x7fff001fed15 = t1040;
    *(uint8_t*)0x7fff001fed14 = t1041;
    *(uint8_t*)0x7fff001fed13 = t1042;
    *(uint8_t*)0x7fff001fed12 = t1043;
    *(uint8_t*)0x7fff001fed11 = t1044;
    *(uint64_t*)0x7fff001fed10 = v24551;

    // 0x1425bf9ec: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fece7 = t1045;
    *(uint8_t*)0x7fff001fece6 = t1046;
    *(uint8_t*)0x7fff001fece5 = t1047;
    *(uint8_t*)0x7fff001fece4 = t1048;
    *(uint8_t*)0x7fff001fece3 = t1049;
    *(uint8_t*)0x7fff001fece2 = t1050;
    *(uint8_t*)0x7fff001fece1 = t1051;
    *(uint64_t*)0x7fff001fece0 = v24564;

    // 0x1425bf9fa: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v24577;

    // 0x1425bfa08: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fed3f = t1052;
    *(uint8_t*)0x7fff001fed3e = t1053;
    *(uint8_t*)0x7fff001fed3d = t1054;
    *(uint8_t*)0x7fff001fed3c = t1055;
    *(uint8_t*)0x7fff001fed3b = t1056;
    *(uint8_t*)0x7fff001fed3a = t1057;
    *(uint8_t*)0x7fff001fed39 = t1058;
    *(uint64_t*)0x7fff001fed38 = v24590;

    // 0x1425bfa13: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x8d;
    *(uint8_t*)0x7fff001fed5d = 0x2f;
    *(uint8_t*)0x7fff001fed5c = 0x59;
    *(uint8_t*)0x7fff001fed5b = 0x8a;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xb2;
    *(uint64_t*)0x7fff001fed58 = v24603;
```
