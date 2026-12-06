# Devirtualized pseudocode — chain bdll_1803cf631

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cf631` |
| seed | `0xffd744dd4a3196e9` |
| insns_emulated | `4000` |
| expected_insns | `8359` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x41c2d9bf8ed01f30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2880 |
| raw mem_writes | 4020 |
| stmts after lifting | 5393 |
| constant-only writes before fold | 3047 |
| constant-only writes after fold  | 3047 |
| byte-stores coalesced | 246 |
| stmts killed by DCE | 2233 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.21 |

## Final register state (meta.final_regs)

```
   rax = 0x41c2d9bf8ed018fe
   rcx = 0x29442b89c69d0f8e
   rdx = 0x855166c4d3aaac1c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x41c2d9bf8ed01f32
```

## CSE common sub-expressions

```
    t1 = (v6009 ^ v6005)
    t2 = (v6011 * v6005)
    t3 = (v6022 >> 0x3c)
    t4 = (v6031 >> 0x20)
    t5 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
    t6 = (v6040 ^ v6018)
    t7 = (v6061 * v6005)
    t8 = (v6074 ^ v6072)
    t9 = (v6076 * v6072)
   t10 = (v6087 >> 0x3c)
   t11 = (v6096 >> 0x20)
   t12 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t13 = (v6105 ^ v6083)
   t14 = (v6112 * v6072)
   t15 = (v6068 ^ v6119)
   t16 = concat(0x0, ((v6207 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v6211)
   t18 = (v6223 ^ v6221)
   t19 = (v6225 * v6221)
   t20 = (v6236 >> 0x3c)
   t21 = (v6245 >> 0x20)
   t22 = (v6247 >> (zext<64>(extract<7:0>(v6238)) & 0x3f))
   t23 = (v6254 ^ v6232)
   t24 = (v6261 * v6221)
   t25 = (v6268 ^ v6119)
   t26 = concat(0x0, ((v6294 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v6298)
   t28 = (v6310 ^ v6308)
   t29 = (v6312 * v6308)
   t30 = (v6323 >> 0x3c)
   t31 = (v6332 >> 0x20)
   t32 = (v6334 >> (zext<64>(extract<7:0>(v6325)) & 0x3f))
   t33 = (v6341 ^ v6319)
   t34 = (v6348 * v6308)
   t35 = concat(extract<63:8>(v6359), (((v6207 == 1) ? 0x1 : 0x0) & ((v6294 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v6359), 0x0)
   t37 = (v6355 ^ v6119)
   t38 = concat(0x0, ((v6397 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v6401)
   t40 = (v6413 ^ v6411)
   t41 = (v6415 * v6411)
   t42 = (v6426 >> 0x3c)
   t43 = (v6422 >> 0x20)
   t44 = (v6437 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
   t45 = (v6444 ^ v6428)
   t46 = (v6451 * v6411)
   t47 = (v6458 ^ v6119)
   t48 = (v6480 - v6147)
   t49 = (v6498 + v6490)
   t50 = (v7534 ^ v7530)
   t51 = (v7536 * v7530)
   t52 = (v7547 >> 0x3c)
   t53 = (v7556 >> 0x20)
   t54 = (v7558 >> (zext<64>(extract<7:0>(v7549)) & 0x3f))
   t55 = (v7574 ^ v7572)
   t56 = (v7576 * v7572)
   t57 = (v7587 >> 0x3c)
   t58 = (v7596 >> 0x20)
   t59 = (v7598 >> (zext<64>(extract<7:0>(v7589)) & 0x3f))
   t60 = (v7565 ^ v7543)
   t61 = (v7612 * v7530)
   t62 = (v7605 ^ v7583)
   t63 = (v7623 * v7572)
   t64 = (v7630 ^ v7619)
   t65 = concat(0x0, ((v7677 == 1) ? 0x1 : 0x0))
   t66 = (v7687 ^ v7685)
   t67 = (v7689 * v7685)
   t68 = (v7700 >> 0x3c)
   t69 = (v7709 >> 0x20)
   t70 = (v7711 >> (zext<64>(extract<7:0>(v7702)) & 0x3f))
   t71 = (v7718 ^ v7696)
   t72 = (v7725 * v7685)
   t73 = (v7732 ^ v7619)
   t74 = concat(0x0, ((v7751 == 1) ? 0x1 : 0x0))
   t75 = (v7761 ^ v7759)
   t76 = (v7763 * v7759)
   t77 = (v7774 >> 0x3c)
   t78 = (v7783 >> 0x20)
   t79 = (v7785 >> (zext<64>(extract<7:0>(v7776)) & 0x3f))
   t80 = (v7792 ^ v7770)
   t81 = (v7816 * v7759)
   t82 = (v7823 ^ v7619)
   t83 = concat(0x7c31ae25b3ed42, ((v7842 == 1) ? 0x1 : 0x0))
   t84 = (v7852 ^ v7850)
   t85 = (v7854 * v7850)
   t86 = (v7865 >> 0x3c)
   t87 = (v7874 >> 0x20)
   t88 = (v7876 >> (zext<64>(extract<7:0>(v7867)) & 0x3f))
   t89 = (v7883 ^ v7861)
   t90 = (v7907 * v7850)
   t91 = (v7914 ^ v7619)
   t92 = (v7936 - v7938)
   t93 = (v7980 + v7972)
   t94 = concat(0x0, (((v7751 == 1) ? 0x1 : 0x0) & ((v7677 == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, ((((v7751 == 1) ? 0x1 : 0x0) & ((v7677 == 1) ? 0x1 : 0x0)) & ((v7842 == 1) ? 0x1 : 0x0)))
   t96 = zext<?>(v8051)
   t97 = (v8105 - v8097)
   t98 = (v8115 + v8107)
   t99 = (v8127 + v8175)
  t100 = (v8219 - v8221)
  t101 = (v8211 ^ v3010)
  t102 = (v8244 - v8237)
  t103 = (v8254 + v8237)
  t104 = (v8286 - v8279)
  t105 = (v8296 + v8288)
  t106 = concat(extract<63:8>(v8288), 0x1)
  t107 = (v8402 + v8396)
  t108 = (v8431 * v8429)
  t109 = (v8445 * v8439)
  t110 = (v8447 + v8433)
  t111 = (v8459 * v8439)
  t112 = (v8235 + v8221)
  t113 = (v8486 * v8221)
  t114 = (v8443 * v8484)
  t115 = (v8488 + v8461)
  t116 = (v8492 + v8461)
  t117 = (v8520 + v8534)
  t118 = (v9042 + v9055)
  t119 = (v9051 + v9055)
  t120 = (v9633 + v9637)
  t121 = (v9656 - v9645)
  t122 = (v9637 * v9682)
  t123 = (v9688 - v9674)
  t124 = (v9692 + v9633)
  t125 = (v9684 + v9674)
  t126 = (v9639 - v9674)
  t127 = zext<?>(v9831)
  t128 = concat(0xe1e68afdb882e6, ((v7751 == 1) ? 0x1 : 0x0))
  t129 = concat(0xe1e68afdb882e6, (((v7751 == 1) ? 0x1 : 0x0) & ((v7842 == 1) ? 0x1 : 0x0)))
  t130 = concat(0xe1e68afdb882e6, ((((v7751 == 1) ? 0x1 : 0x0) & ((v7842 == 1) ? 0x1 : 0x0)) & ((v7677 == 1) ? 0x1 : 0x0)))
  t131 = zext<?>(v9883)
  t132 = zext<?>(v9893)
  t133 = zext<?>(v9896)
  t134 = (v10247 - v10243)
  t135 = (v10257 + v10249)
  t136 = (v10419 + v7918)
  t137 = (v10693 & v10691)
  t138 = (v10730 & v10691)
  t139 = (v10676 >> 0x21)
  t140 = zext<?>(v10774)
  t141 = (v10775 << 0x21)
  t142 = (v10783 | v10732)
  t143 = (v11058 - v10790)
  t144 = (v11188 * v2054)
  t145 = (v11234 & v10691)
  t146 = (v11245 >> 0x21)
  t147 = (0x30 + v11232)
  t148 = (v11254 & v11236)
  t149 = zext<?>(v11273)
  t150 = zext<?>(v11276)
  t151 = (v11277 << 0x21)
  t152 = (v11258 - v11413)
  t153 = (v11415 + v11406)
  t154 = (v11256 + 0x8)
  t155 = (v11493 & v11501)
  t156 = zext<?>(v11518)
  t157 = zext<?>(v11521)
  t158 = (v11522 << 0x21)
  t159 = (v11503 - v11413)
  t160 = (v11537 + v11530)
  t161 = (0x18 + v11480)
  t162 = (v11623 & v11501)
  t163 = zext<?>(v11640)
  t164 = (v11641 << 0x21)
  t165 = (v11625 - v11413)
  t166 = (v11656 + v11649)
  t167 = zext<?>(v11672)
  t168 = zext<?>(v11675)
  t169 = (v11404 + v11201)
  t170 = (v11676 + v11676)
  t171 = (v11683 - v11685)
  t172 = (v11742 & v11738)
  t173 = (v11751 & v11501)
  t174 = (v11693 & v11501)
  t175 = (v11201 >> 0x21)
  t176 = zext<?>(v11782)
  t177 = (v11695 & v11501)
  t178 = zext<?>(v11806)
  t179 = (v11807 << 0x21)
  t180 = (v11817 | v11791)
  t181 = (v11831 & v11738)
  t182 = (v11824 >> 0x19)
  t183 = (v11840 & v11738)
  t184 = (v11854 >> 0x19)
  t185 = (v11867 & v11738)
  t186 = (v11881 >> 0x32)
  t187 = (v11883 * v11833)
  t188 = (v11833 * v11744)
  t189 = (v11894 * v11874)
  t190 = (v11874 * v11847)
  t191 = (v11847 * v11744)
  t192 = (v11923 << 0x19)
  t193 = (v11932 << 0x19)
  t194 = (v11934 + v11907)
  t195 = (v11941 + v11925)
  t196 = (v11949 & v11959)
  t197 = (v11959 & v11951)
  t198 = (v11951 + v11997)
  t199 = (v11951 | v11997)
  t200 = (v11999 - v12001)
  t201 = zext<?>(v12020)
  t202 = zext<?>(v12023)
  t203 = zext<?>(v12031)
  t204 = zext<?>(v12039)
  t205 = zext<?>(v12042)
  t206 = zext<?>(v12052)
  t207 = zext<?>(v12060)
  t208 = zext<?>(v12079)
  t209 = zext<?>(v12087)
  t210 = (v12088 * v11744)
  t211 = (v11890 + v12095)
  t212 = (v11915 + v12099)
  t213 = (v11919 >> 0x19)
  t214 = (v12115 + v12107)
  t215 = (v11911 >> 0x19)
  t216 = (v12130 + v12122)
  t217 = (v12147 & v12145)
  t218 = (v12008 & v12145)
  t219 = (v12163 & v12145)
  t220 = (v12172 >> 0x20)
  t221 = (v12190 >> 0x21)
  t222 = concat(0x0, (((~(v12208) & ~(v12212)) == 1) ? 0x1 : 0x0))
  t223 = ((v12214 + v12137) + zext<?>(v12218))
  t224 = zext<?>(v12243)
  t225 = zext<?>(v12246)
  t226 = zext<?>(v12254)
  t227 = zext<?>(v12264)
  t228 = zext<?>(v12280)
  t229 = zext<?>(v12307)
  t230 = zext<?>(v12316)
  t231 = zext<?>(v12321)
  t232 = zext<?>(v12329)
  t233 = zext<?>(v12337)
  t234 = zext<?>(v12347)
  t235 = zext<?>(v12355)
  t236 = (v12363 << 0x20)
  t237 = (v12372 | v12365)
  t238 = zext<?>(v12412)
  t239 = zext<?>(v12420)
  t240 = (v12429 & v12374)
  t241 = (v12374 + v12305)
  t242 = (v12438 & v12145)
  t243 = concat(0x0, (((~(v12467) & ~(v12471)) == 1) ? 0x1 : 0x0))
  t244 = (v12305 + v12374)
  t245 = (v12475 + 0x8)
  t246 = (v12477 & v12145)
  t247 = zext<?>(v12500)
  t248 = zext<?>(v12514)
  t249 = (v12515 << 0x21)
  t250 = (v12485 - v12530)
  t251 = (v12532 + v12523)
  t252 = (v12631 + 0x10)
  t253 = (v12633 & v12145)
  t254 = zext<?>(v12658)
  t255 = (v12659 << 0x21)
  t256 = (v12667 | v12641)
  t257 = (v12530 - v12674)
  t258 = (v13217 - v12674)
  t259 = (v13225 - v13189)
  t260 = (v13241 + v13233)
  t261 = (v13189 + v13636)
  t262 = (v13718 << 0x21)
  t263 = (v13720 + v12440)
  t264 = (v14190 - v13735)
  t265 = (v14952 ^ v14948)
  t266 = (v14954 * v14948)
  t267 = (v14965 >> 0x3c)
  t268 = (v14974 >> 0x20)
  t269 = (v14976 >> (zext<64>(extract<7:0>(v14967)) & 0x3f))
  t270 = (v14983 ^ v14961)
  t271 = (v14999 ^ v14997)
  t272 = (v15001 * v14997)
  t273 = (v15012 >> 0x3c)
  t274 = (v15021 >> 0x20)
  t275 = (v15023 >> (zext<64>(extract<7:0>(v15014)) & 0x3f))
  t276 = (v14990 * v14948)
  t277 = (v15030 ^ v15008)
  t278 = (v15041 * v14997)
  t279 = (v15048 ^ v15037)
  t280 = (v15061 ^ v15059)
  t281 = (v15063 * v15059)
  t282 = (v15074 >> 0x3c)
  t283 = (v15083 >> 0x20)
  t284 = (v15085 >> (zext<64>(extract<7:0>(v15076)) & 0x3f))
  t285 = (v15099 ^ v15052)
  t286 = (v15092 ^ v15070)
  t287 = (v15108 * v15059)
  t288 = (v15115 ^ v15037)
  t289 = (v15126 ^ v15119)
  t290 = (v14880 - v15135)
  t291 = (v15137 - v15145)
  t292 = (v15128 | v15101)
  t293 = concat(0x0, ((v15198 == 1) ? 0x1 : 0x0))
  t294 = (v15204 ^ v15202)
  t295 = (v15206 * v15202)
  t296 = (v15217 >> 0x3c)
  t297 = (v15226 >> 0x20)
  t298 = (v15228 >> (zext<64>(extract<7:0>(v15219)) & 0x3f))
  t299 = (v15235 ^ v15213)
  t300 = (v15242 * v15202)
  t301 = (v15249 ^ v15037)
  t302 = (v15145 + v15135)
  t303 = concat(0x0, ((v15268 == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v15289)
  t305 = (v14950 ^ v15310)
  t306 = (v15312 * v15310)
  t307 = (v15323 >> 0x3c)
  t308 = (v15332 >> 0x20)
  t309 = (v15334 >> (zext<64>(extract<7:0>(v15325)) & 0x3f))
  t310 = (v15341 ^ v15319)
  t311 = (v15348 * v15310)
  t312 = (v15355 ^ v15037)
  t313 = (v15425 + v15379)
  t314 = (v15427 * v15297)
  t315 = (v15507 - v15455)
  t316 = (v15557 + v15509)
  t317 = (v15587 + v15455)
  t318 = (v15559 + v15494)
  t319 = (v15461 - v15665)
  t320 = (v15683 + v15673)
  t321 = (v16049 - v16041)
  t322 = (v16158 - v16041)
  t323 = (v16210 - v16206)
  t324 = (v16226 + v16218)
  t325 = (v16244 + v16206)
  t326 = (v16252 + v16260)
  t327 = (v16426 - v16481)
  t328 = (v16483 + v16474)
  t329 = (v16499 + v16481)
  t330 = (v16535 | v15290)
  t331 = zext<?>(v16569)
  t332 = zext<?>(v16572)
  t333 = (v16580 - v16582)
  t334 = (v16594 * v16584)
  t335 = (v16701 + v16601)
  t336 = -(v16703)
  t337 = (v16601 + v16731)
  t338 = (v16584 - v16839)
  t339 = (v16831 - v16731)
  t340 = (v16731 + v16703)
  t341 = (v16847 - v16871)
  t342 = (v16863 + v16871)
  t343 = (v16883 + v16891)
  t344 = (v16914 * v12374)
  t345 = (v16560 * v16922)
  t346 = (v16916 - v16934)
  t347 = (v16922 - v16950)
  t348 = (v17081 - v16934)
  t349 = (v17153 + v17146)
  t350 = (v17227 - v16934)
  t351 = (v17266 + v17259)
  t352 = (v17290 - v17204)
  t353 = (v17306 + v17204)
  t354 = (v17322 + v17330)
  t355 = -(v17346)
  t356 = (v17368 - v17360)
  t357 = (v17380 * v15290)
  t358 = -(v17386)
  t359 = (v17370 - v17382)
  t360 = (v17382 + v17378)
  t361 = (v17438 - v17469)
  t362 = -(v17469)
  t363 = (v17619 - v17605)
  t364 = (v17706 - v17469)
  t365 = (v17724 - v17605)
  t366 = (v17740 + v17605)
  t367 = (v17748 - v17635)
  t368 = (v17756 + v17635)
  t369 = (v17772 + v17782)
  t370 = (v17798 - v17805)
  t371 = (v17815 + v17807)
  t372 = (v17827 - v17805)
  t373 = (v17836 + v17805)
  t374 = (v17840 - v17836)
  t375 = (v17858 + v17850)
  t376 = (v17868 + v17848)
  t377 = (v17880 << 0x32)
  t378 = (v17882 + v11968)
  t379 = (v17897 * v17889)
  t380 = (v17903 * v17889)
  t381 = (v17909 * v17889)
  t382 = (v17915 * v17889)
  t383 = (v17921 * v17889)
  t384 = (v17951 * v15290)
  t385 = (v17937 + v17959)
  t386 = -(v17959)
  t387 = (v17911 + v17971)
  t388 = (v17917 + v17971)
  t389 = (v17923 + v17971)
  t390 = (v18081 + v18043)
  t391 = -(v18121)
  t392 = (v18131 + v18121)
  t393 = -(v18135)
  t394 = (v18135 + v18162)
  t395 = (v18168 - v18162)
  t396 = (v18194 + v18176)
  t397 = (v18214 * v18210)
  t398 = (v18216 + v18208)
  t399 = (v17699 - v18208)
  t400 = (v18236 * v18210)
  t401 = (v18238 + v18228)
  t402 = (v18250 + v18220)
  t403 = concat(extract<63:8>(v18220), 0x0)
  t404 = concat(extract<63:8>(v18198), 0x1)
  t405 = (v18525 * v18529)
  t406 = (v18501 - v18531)
  t407 = (v18641 + v18633)
  t408 = (v18643 + v18605)
  t409 = (v18710 * v18529)
  t410 = (v18700 - v18718)
  t411 = (v18730 + v18722)
  t412 = (v18752 + v18744)
  t413 = (v18762 + v18718)
  t414 = (v18786 + v18778)
  t415 = (v18690 - v18819)
  t416 = (v18829 + v18821)
  t417 = (v18851 + v18843)
  t418 = (v18861 + v18686)
  t419 = (v18881 + v18879)
  t420 = (v18997 * v18529)
  t421 = -(v19005)
  t422 = (v19017 + v19009)
  t423 = (v19039 + v19031)
  t424 = (v19061 + v19053)
  t425 = (v19053 - v19071)
  t426 = (v19083 + v19075)
  t427 = (v19005 + v11213)
  t428 = (v19113 + v19071)
  t429 = (v19121 + v19093)
  t430 = (v19137 + v19129)
  t431 = (v19139 + v16264)
  t432 = (v19357 * v19355)
  t433 = (v19363 >> 0x20)
  t434 = (v19372 >> 0x3c)
  t435 = (v19365 >> (zext<64>(extract<7:0>(v19374)) & 0x3f))
  t436 = (v19381 ^ v19359)
  t437 = (v19388 * v19355)
  t438 = (v19395 ^ v19197)
  t439 = (v19423 * v19399)
  t440 = (v19429 ^ v19197)
  t441 = (v19431 ^ v19425)
  t442 = (v19445 * v19399)
  t443 = (v19451 ^ v19447)
  t444 = (v19399 * v19353)
  t445 = (v19490 - v19486)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2050)
  t454 = extract<55:48>(v2050)
  t455 = extract<47:40>(v2050)
  t456 = extract<39:32>(v2050)
  t457 = extract<31:24>(v2050)
  t458 = extract<23:16>(v2050)
  t459 = extract<15:8>(v2050)
  t460 = extract<63:56>(v2056)
  t461 = extract<55:48>(v2056)
  t462 = extract<47:40>(v2056)
  t463 = extract<39:32>(v2056)
  t464 = extract<31:24>(v2056)
  t465 = extract<23:16>(v2056)
  t466 = extract<15:8>(v2056)
  t467 = extract<63:56>(v2048)
  t468 = extract<55:48>(v2048)
  t469 = extract<47:40>(v2048)
  t470 = extract<39:32>(v2048)
  t471 = extract<31:24>(v2048)
  t472 = extract<23:16>(v2048)
  t473 = extract<15:8>(v2048)
  t474 = extract<63:56>(v2049)
  t475 = extract<55:48>(v2049)
  t476 = extract<47:40>(v2049)
  t477 = extract<39:32>(v2049)
  t478 = extract<31:24>(v2049)
  t479 = extract<23:16>(v2049)
  t480 = extract<15:8>(v2049)
  t481 = extract<63:56>(v2055)
  t482 = extract<55:48>(v2055)
  t483 = extract<47:40>(v2055)
  t484 = extract<39:32>(v2055)
  t485 = extract<31:24>(v2055)
  t486 = extract<23:16>(v2055)
  t487 = extract<15:8>(v2055)
  t488 = extract<63:56>(v2054)
  t489 = extract<55:48>(v2054)
  t490 = extract<47:40>(v2054)
  t491 = extract<39:32>(v2054)
  t492 = extract<31:24>(v2054)
  t493 = extract<23:16>(v2054)
  t494 = extract<15:8>(v2054)
  t495 = extract<63:56>(v2051)
  t496 = extract<55:48>(v2051)
  t497 = extract<47:40>(v2051)
  t498 = extract<39:32>(v2051)
  t499 = extract<31:24>(v2051)
  t500 = extract<23:16>(v2051)
  t501 = extract<15:8>(v2051)
  t502 = extract<63:56>(v2247)
  t503 = extract<55:48>(v2247)
  t504 = extract<47:40>(v2247)
  t505 = extract<39:32>(v2247)
  t506 = extract<31:24>(v2247)
  t507 = extract<23:16>(v2247)
  t508 = extract<15:8>(v2247)
  t509 = extract<63:56>(v2058)
  t510 = extract<55:48>(v2058)
  t511 = extract<47:40>(v2058)
  t512 = extract<39:32>(v2058)
  t513 = extract<31:24>(v2058)
  t514 = extract<23:16>(v2058)
  t515 = extract<15:8>(v2058)
  t516 = extract<63:56>(v2053)
  t517 = extract<55:48>(v2053)
  t518 = extract<47:40>(v2053)
  t519 = extract<39:32>(v2053)
  t520 = extract<31:24>(v2053)
  t521 = extract<23:16>(v2053)
  t522 = extract<15:8>(v2053)
  t523 = extract<63:56>(v2057)
  t524 = extract<55:48>(v2057)
  t525 = extract<47:40>(v2057)
  t526 = extract<39:32>(v2057)
  t527 = extract<31:24>(v2057)
  t528 = extract<23:16>(v2057)
  t529 = extract<15:8>(v2057)
  t530 = extract<63:56>(v2805)
  t531 = extract<55:48>(v2805)
  t532 = extract<47:40>(v2805)
  t533 = extract<39:32>(v2805)
  t534 = extract<31:24>(v2805)
  t535 = extract<23:16>(v2805)
  t536 = extract<15:8>(v2805)
  t537 = extract<63:56>(v2818)
  t538 = extract<55:48>(v2818)
  t539 = extract<47:40>(v2818)
  t540 = extract<39:32>(v2818)
  t541 = extract<31:24>(v2818)
  t542 = extract<23:16>(v2818)
  t543 = extract<15:8>(v2818)
  t544 = extract<63:56>(v2923)
  t545 = extract<55:48>(v2923)
  t546 = extract<47:40>(v2923)
  t547 = extract<39:32>(v2923)
  t548 = extract<31:24>(v2923)
  t549 = extract<23:16>(v2923)
  t550 = extract<15:8>(v2923)
  t551 = extract<63:56>(v2958)
  t552 = extract<55:48>(v2958)
  t553 = extract<47:40>(v2958)
  t554 = extract<39:32>(v2958)
  t555 = extract<31:24>(v2958)
  t556 = extract<23:16>(v2958)
  t557 = extract<15:8>(v2958)
  t558 = extract<63:56>(v2971)
  t559 = extract<55:48>(v2971)
  t560 = extract<47:40>(v2971)
  t561 = extract<39:32>(v2971)
  t562 = extract<31:24>(v2971)
  t563 = extract<23:16>(v2971)
  t564 = extract<15:8>(v2971)
  t565 = extract<63:56>(v2984)
  t566 = extract<55:48>(v2984)
  t567 = extract<47:40>(v2984)
  t568 = extract<39:32>(v2984)
  t569 = extract<31:24>(v2984)
  t570 = extract<23:16>(v2984)
  t571 = extract<15:8>(v2984)
  t572 = extract<63:56>(v2997)
  t573 = extract<55:48>(v2997)
  t574 = extract<47:40>(v2997)
  t575 = extract<39:32>(v2997)
  t576 = extract<31:24>(v2997)
  t577 = extract<23:16>(v2997)
  t578 = extract<15:8>(v2997)
  t579 = extract<63:56>(v3010)
  t580 = extract<55:48>(v3010)
  t581 = extract<47:40>(v3010)
  t582 = extract<39:32>(v3010)
  t583 = extract<31:24>(v3010)
  t584 = extract<23:16>(v3010)
  t585 = extract<15:8>(v3010)
  t586 = extract<63:56>(v3062)
  t587 = extract<55:48>(v3062)
  t588 = extract<47:40>(v3062)
  t589 = extract<39:32>(v3062)
  t590 = extract<31:24>(v3062)
  t591 = extract<23:16>(v3062)
  t592 = extract<15:8>(v3062)
  t593 = (v6185 - v6192)
  t594 = extract<31:0>(v6209)
  t595 = (v6272 - v6279)
  t596 = extract<31:0>(v6296)
  t597 = ((v6294 == 1) ? 0x1 : 0x0)
  t598 = (v6375 - v6382)
  t599 = extract<31:0>(v6399)
  t600 = ((v6397 == 1) ? 0x1 : 0x0)
  t601 = extract<63:56>(v6462)
  t602 = extract<55:48>(v6462)
  t603 = extract<47:40>(v6462)
  t604 = extract<39:32>(v6462)
  t605 = extract<31:24>(v6462)
  t606 = extract<23:16>(v6462)
  t607 = extract<15:8>(v6462)
  t608 = (v7662 - v7669)
  t609 = ((v7677 == 1) ? 0x1 : 0x0)
  t610 = (v7736 - v7743)
  t611 = ((v7751 == 1) ? 0x1 : 0x0)
  t612 = (v7827 - v7834)
  t613 = extract<63:56>(v7918)
  t614 = extract<55:48>(v7918)
  t615 = extract<47:40>(v7918)
  t616 = extract<39:32>(v7918)
  t617 = extract<31:24>(v7918)
  t618 = extract<23:16>(v7918)
  t619 = extract<15:8>(v7918)
  t620 = ((((v7751 == 1) ? 0x1 : 0x0) & ((v7677 == 1) ? 0x1 : 0x0)) & ((v7842 == 1) ? 0x1 : 0x0))
  t621 = zext<?>(v8050)
  t622 = extract<63:56>(v8179)
  t623 = extract<55:48>(v8179)
  t624 = extract<47:40>(v8179)
  t625 = extract<39:32>(v8179)
  t626 = extract<31:24>(v8179)
  t627 = extract<23:16>(v8179)
  t628 = extract<15:8>(v8179)
  t629 = extract<63:56>(v8258)
  t630 = extract<55:48>(v8258)
  t631 = extract<47:40>(v8258)
  t632 = extract<39:32>(v8258)
  t633 = extract<31:24>(v8258)
  t634 = extract<23:16>(v8258)
  t635 = extract<15:8>(v8258)
  t636 = extract<63:56>(v8410)
  t637 = extract<55:48>(v8410)
  t638 = extract<47:40>(v8410)
  t639 = extract<39:32>(v8410)
  t640 = extract<31:24>(v8410)
  t641 = extract<23:16>(v8410)
  t642 = extract<15:8>(v8410)
  t643 = extract<63:56>(v8465)
  t644 = extract<55:48>(v8465)
  t645 = extract<47:40>(v8465)
  t646 = extract<39:32>(v8465)
  t647 = extract<31:24>(v8465)
  t648 = extract<23:16>(v8465)
  t649 = extract<15:8>(v8465)
  t650 = extract<63:56>(v8575)
  t651 = extract<55:48>(v8575)
  t652 = extract<47:40>(v8575)
  t653 = extract<39:32>(v8575)
  t654 = extract<31:24>(v8575)
  t655 = extract<23:16>(v8575)
  t656 = extract<15:8>(v8575)
  t657 = extract<63:56>(v9447)
  t658 = extract<55:48>(v9447)
  t659 = extract<47:40>(v9447)
  t660 = extract<39:32>(v9447)
  t661 = extract<31:24>(v9447)
  t662 = extract<23:16>(v9447)
  t663 = extract<15:8>(v9447)
  t664 = extract<63:56>(v9460)
  t665 = extract<55:48>(v9460)
  t666 = extract<47:40>(v9460)
  t667 = extract<39:32>(v9460)
  t668 = extract<31:24>(v9460)
  t669 = extract<23:16>(v9460)
  t670 = extract<15:8>(v9460)
  t671 = extract<63:56>(v9473)
  t672 = extract<55:48>(v9473)
  t673 = extract<47:40>(v9473)
  t674 = extract<39:32>(v9473)
  t675 = extract<31:24>(v9473)
  t676 = extract<23:16>(v9473)
  t677 = extract<15:8>(v9473)
  t678 = extract<63:56>(v9486)
  t679 = extract<55:48>(v9486)
  t680 = extract<47:40>(v9486)
  t681 = extract<39:32>(v9486)
  t682 = extract<31:24>(v9486)
  t683 = extract<23:16>(v9486)
  t684 = extract<15:8>(v9486)
  t685 = extract<63:56>(v9142)
  t686 = extract<55:48>(v9142)
  t687 = extract<47:40>(v9142)
  t688 = extract<39:32>(v9142)
  t689 = extract<31:24>(v9142)
  t690 = extract<23:16>(v9142)
  t691 = extract<15:8>(v9142)
  t692 = extract<63:56>(v9759)
  t693 = extract<55:48>(v9759)
  t694 = extract<47:40>(v9759)
  t695 = extract<39:32>(v9759)
  t696 = extract<31:24>(v9759)
  t697 = extract<23:16>(v9759)
  t698 = extract<15:8>(v9759)
  t699 = ((((v7751 == 1) ? 0x1 : 0x0) & ((v7842 == 1) ? 0x1 : 0x0)) & ((v7677 == 1) ? 0x1 : 0x0))
  t700 = zext<?>(v9882)
  t701 = (v9893 & extract<31:0>(v6399))
  t702 = extract<63:56>(v10427)
  t703 = extract<55:48>(v10427)
  t704 = extract<47:40>(v10427)
  t705 = extract<39:32>(v10427)
  t706 = extract<31:24>(v10427)
  t707 = extract<23:16>(v10427)
  t708 = extract<15:8>(v10427)
  t709 = extract<63:56>(v10636)
  t710 = extract<55:48>(v10636)
  t711 = extract<47:40>(v10636)
  t712 = extract<39:32>(v10636)
  t713 = extract<31:24>(v10636)
  t714 = extract<23:16>(v10636)
  t715 = extract<15:8>(v10636)
  t716 = extract<63:56>(v10676)
  t717 = extract<55:48>(v10676)
  t718 = extract<47:40>(v10676)
  t719 = extract<39:32>(v10676)
  t720 = extract<31:24>(v10676)
  t721 = extract<23:16>(v10676)
  t722 = extract<15:8>(v10676)
  t723 = extract<63:56>(v10695)
  t724 = extract<55:48>(v10695)
  t725 = extract<47:40>(v10695)
  t726 = extract<39:32>(v10695)
  t727 = extract<31:24>(v10695)
  t728 = extract<23:16>(v10695)
  t729 = extract<15:8>(v10695)
  t730 = extract<63:56>(v10739)
  t731 = extract<55:48>(v10739)
  t732 = extract<47:40>(v10739)
  t733 = extract<39:32>(v10739)
  t734 = extract<31:24>(v10739)
  t735 = extract<23:16>(v10739)
  t736 = extract<15:8>(v10739)
  t737 = (extract<31:0>(v10739) + zext<?>(v10768))
  t738 = (v11258 - 0x30)
  t739 = extract<31:0>(v11247)
  t740 = (v11273 + zext<?>(v11267))
  t741 = extract<63:56>(v11298)
  t742 = extract<55:48>(v11298)
  t743 = extract<47:40>(v11298)
  t744 = extract<39:32>(v11298)
  t745 = extract<31:24>(v11298)
  t746 = extract<23:16>(v11298)
  t747 = extract<15:8>(v11298)
  t748 = extract<63:56>(v11311)
  t749 = extract<55:48>(v11311)
  t750 = extract<47:40>(v11311)
  t751 = extract<39:32>(v11311)
  t752 = extract<31:24>(v11311)
  t753 = extract<23:16>(v11311)
  t754 = extract<15:8>(v11311)
  t755 = extract<63:56>(v11324)
  t756 = extract<55:48>(v11324)
  t757 = extract<47:40>(v11324)
  t758 = extract<39:32>(v11324)
  t759 = extract<31:24>(v11324)
  t760 = extract<23:16>(v11324)
  t761 = extract<15:8>(v11324)
  t762 = extract<63:56>(v11352)
  t763 = extract<55:48>(v11352)
  t764 = extract<47:40>(v11352)
  t765 = extract<39:32>(v11352)
  t766 = extract<31:24>(v11352)
  t767 = extract<23:16>(v11352)
  t768 = extract<15:8>(v11352)
  t769 = extract<63:56>(v11365)
  t770 = extract<55:48>(v11365)
  t771 = extract<47:40>(v11365)
  t772 = extract<39:32>(v11365)
  t773 = extract<31:24>(v11365)
  t774 = extract<23:16>(v11365)
  t775 = extract<15:8>(v11365)
  t776 = extract<63:56>(v11256)
  t777 = extract<55:48>(v11256)
  t778 = extract<47:40>(v11256)
  t779 = extract<39:32>(v11256)
  t780 = extract<31:24>(v11256)
  t781 = extract<23:16>(v11256)
  t782 = extract<15:8>(v11256)
  t783 = (v11503 - v11238)
  t784 = (v11518 + zext<?>(v11512))
  t785 = (v11625 - 0x18)
  t786 = (extract<31:0>(v11247) + zext<?>(v11634))
  t787 = extract<31:0>(v11201)
  t788 = (v11672 & 0x65)
  t789 = (v11760 - v11753)
  t790 = (extract<31:0>(v11767) + zext<?>(v11776))
  t791 = (v11760 - v11791)
  t792 = (v11782 - zext<?>(v11800))
  t793 = extract<63:56>(v11740)
  t794 = extract<55:48>(v11740)
  t795 = extract<47:40>(v11740)
  t796 = extract<39:32>(v11740)
  t797 = extract<31:24>(v11740)
  t798 = extract<23:16>(v11740)
  t799 = extract<15:8>(v11740)
  t800 = extract<63:56>(v11744)
  t801 = extract<55:48>(v11744)
  t802 = extract<47:40>(v11744)
  t803 = extract<39:32>(v11744)
  t804 = extract<31:24>(v11744)
  t805 = extract<23:16>(v11744)
  t806 = extract<15:8>(v11744)
  t807 = extract<63:56>(v11968)
  t808 = extract<55:48>(v11968)
  t809 = extract<47:40>(v11968)
  t810 = extract<39:32>(v11968)
  t811 = extract<31:24>(v11968)
  t812 = extract<23:16>(v11968)
  t813 = extract<15:8>(v11968)
  t814 = extract<63:56>(v11951)
  t815 = extract<55:48>(v11951)
  t816 = extract<47:40>(v11951)
  t817 = extract<39:32>(v11951)
  t818 = extract<31:24>(v11951)
  t819 = extract<23:16>(v11951)
  t820 = extract<15:8>(v11951)
  t821 = extract<31:0>(v12010)
  t822 = (v12020 & 0xffff)
  t823 = (v12023 << 0x4)
  t824 = (v12039 << 0x4)
  t825 = (v12042 & 0xfff00000)
  t826 = (v12052 | v12031)
  t827 = extract<63:56>(v12061)
  t828 = extract<55:48>(v12061)
  t829 = extract<47:40>(v12061)
  t830 = extract<39:32>(v12061)
  t831 = extract<31:24>(v12060)
  t832 = extract<23:16>(v12060)
  t833 = extract<15:8>(v12060)
  t834 = (v11806 & 0x7ffe0000)
  t835 = (v12079 >> 0x11)
  t836 = (v11907 - v11961)
  t837 = (v12188 - v11961)
  t838 = extract<63:56>(v12224)
  t839 = extract<55:48>(v12224)
  t840 = extract<47:40>(v12224)
  t841 = extract<39:32>(v12224)
  t842 = extract<31:24>(v12224)
  t843 = extract<23:16>(v12224)
  t844 = extract<15:8>(v12224)
  t845 = extract<31:0>(v12224)
  t846 = (v12243 << 0x11)
  t847 = (extract<31:0>(v12192) | v12246)
  t848 = (v12254 | 0x273bbec9)
  t849 = (v12156 - v12149)
  t850 = ((v12254 + 0x273bbec9) + zext<?>(v12274))
  t851 = (v12156 - v12165)
  t852 = (v12280 - (v12264 + zext<?>(v12291)))
  t853 = extract<31:0>((v12174 + (v12308 * 0x2)))
  t854 = (v12316 & 0xffff)
  t855 = (v12307 << 0x5)
  t856 = (v12337 & 0xfff00000)
  t857 = (v12347 | v12329)
  t858 = extract<63:56>(v12374)
  t859 = extract<55:48>(v12374)
  t860 = extract<47:40>(v12374)
  t861 = extract<39:32>(v12374)
  t862 = extract<31:24>(v12374)
  t863 = extract<23:16>(v12374)
  t864 = extract<15:8>(v12374)
  t865 = (v12355 >> 0x1)
  t866 = (v12412 + 0x273bbec9)
  t867 = extract<63:56>(v12440)
  t868 = extract<55:48>(v12440)
  t869 = extract<47:40>(v12440)
  t870 = extract<39:32>(v12440)
  t871 = extract<31:24>(v12440)
  t872 = extract<23:16>(v12440)
  t873 = extract<15:8>(v12440)
  t874 = (v12431 - v12440)
  t875 = (v12485 - 0x8)
  t876 = extract<31:0>((v12421 + v12473))
  t877 = extract<63:56>(v12501)
  t878 = extract<55:48>(v12501)
  t879 = extract<47:40>(v12501)
  t880 = extract<39:32>(v12501)
  t881 = extract<31:24>((v12421 + v12473))
  t882 = extract<23:16>((v12421 + v12473))
  t883 = extract<15:8>((v12421 + v12473))
  t884 = ((v12420 + extract<31:0>(v12473)) + zext<?>(v12494))
  t885 = (v12641 - v10695)
  t886 = (extract<31:0>(v12656) + zext<?>(v12650))
  t887 = extract<63:56>(v12674)
  t888 = extract<55:48>(v12674)
  t889 = extract<47:40>(v12674)
  t890 = extract<39:32>(v12674)
  t891 = extract<31:24>(v12674)
  t892 = extract<23:16>(v12674)
  t893 = extract<15:8>(v12674)
  t894 = extract<63:56>(v13727)
  t895 = extract<55:48>(v13727)
  t896 = extract<47:40>(v13727)
  t897 = extract<39:32>(v13727)
  t898 = extract<31:24>(v13727)
  t899 = extract<23:16>(v13727)
  t900 = extract<15:8>(v13727)
  t901 = extract<63:56>(v14200)
  t902 = extract<55:48>(v14200)
  t903 = extract<47:40>(v14200)
  t904 = extract<39:32>(v14200)
  t905 = extract<31:24>(v14200)
  t906 = extract<23:16>(v14200)
  t907 = extract<15:8>(v14200)
  t908 = (v15253 - v15260)
  t909 = (extract<31:0>(v15287) & extract<31:0>(v15200))
  t910 = extract<63:56>(v15290)
  t911 = extract<55:48>(v15290)
  t912 = extract<47:40>(v15290)
  t913 = extract<39:32>(v15290)
  t914 = extract<31:24>(v15289)
  t915 = extract<23:16>(v15289)
  t916 = extract<15:8>(v15289)
  t917 = extract<63:56>(v15359)
  t918 = extract<55:48>(v15359)
  t919 = extract<47:40>(v15359)
  t920 = extract<39:32>(v15359)
  t921 = extract<31:24>(v15359)
  t922 = extract<23:16>(v15359)
  t923 = extract<15:8>(v15359)
  t924 = extract<63:56>(v15595)
  t925 = extract<55:48>(v15595)
  t926 = extract<47:40>(v15595)
  t927 = extract<39:32>(v15595)
  t928 = extract<31:24>(v15595)
  t929 = extract<23:16>(v15595)
  t930 = extract<15:8>(v15595)
  t931 = extract<63:56>(v16264)
  t932 = extract<55:48>(v16264)
  t933 = extract<47:40>(v16264)
  t934 = extract<39:32>(v16264)
  t935 = extract<31:24>(v16264)
  t936 = extract<23:16>(v16264)
  t937 = extract<15:8>(v16264)
  t938 = extract<63:56>(v16514)
  t939 = extract<55:48>(v16514)
  t940 = extract<47:40>(v16514)
  t941 = extract<39:32>(v16514)
  t942 = extract<31:24>(v16514)
  t943 = extract<23:16>(v16514)
  t944 = extract<15:8>(v16514)
  t945 = extract<31:0>(v16560)
  t946 = (v16569 & 0x1)
  t947 = extract<63:56>(v16895)
  t948 = extract<55:48>(v16895)
  t949 = extract<47:40>(v16895)
  t950 = extract<39:32>(v16895)
  t951 = extract<31:24>(v16895)
  t952 = extract<23:16>(v16895)
  t953 = extract<15:8>(v16895)
  t954 = extract<63:56>(v18323)
  t955 = extract<55:48>(v18323)
  t956 = extract<47:40>(v18323)
  t957 = extract<39:32>(v18323)
  t958 = extract<31:24>(v18323)
  t959 = extract<23:16>(v18323)
  t960 = extract<15:8>(v18323)
  t961 = extract<63:56>(v18336)
  t962 = extract<55:48>(v18336)
  t963 = extract<47:40>(v18336)
  t964 = extract<39:32>(v18336)
  t965 = extract<31:24>(v18336)
  t966 = extract<23:16>(v18336)
  t967 = extract<15:8>(v18336)
  t968 = extract<63:56>(v18349)
  t969 = extract<55:48>(v18349)
  t970 = extract<47:40>(v18349)
  t971 = extract<39:32>(v18349)
  t972 = extract<31:24>(v18349)
  t973 = extract<23:16>(v18349)
  t974 = extract<15:8>(v18349)
  t975 = extract<63:56>(v17334)
  t976 = extract<55:48>(v17334)
  t977 = extract<47:40>(v17334)
  t978 = extract<39:32>(v17334)
  t979 = extract<31:24>(v17334)
  t980 = extract<23:16>(v17334)
  t981 = extract<15:8>(v17334)
  t982 = extract<63:56>(v17786)
  t983 = extract<55:48>(v17786)
  t984 = extract<47:40>(v17786)
  t985 = extract<39:32>(v17786)
  t986 = extract<31:24>(v17786)
  t987 = extract<23:16>(v17786)
  t988 = extract<15:8>(v17786)
  t989 = extract<63:56>(v17872)
  t990 = extract<55:48>(v17872)
  t991 = extract<47:40>(v17872)
  t992 = extract<39:32>(v17872)
  t993 = extract<31:24>(v17872)
  t994 = extract<23:16>(v17872)
  t995 = extract<15:8>(v17872)
  t996 = extract<63:56>(v18085)
  t997 = extract<55:48>(v18085)
  t998 = extract<47:40>(v18085)
  t999 = extract<39:32>(v18085)
  t1000 = extract<31:24>(v18085)
  t1001 = extract<23:16>(v18085)
  t1002 = extract<15:8>(v18085)
  t1003 = extract<63:56>(v18198)
  t1004 = extract<55:48>(v18198)
  t1005 = extract<47:40>(v18198)
  t1006 = extract<39:32>(v18198)
  t1007 = extract<31:24>(v18198)
  t1008 = extract<23:16>(v18198)
  t1009 = extract<15:8>(v18198)
  t1010 = extract<63:56>(v18254)
  t1011 = extract<55:48>(v18254)
  t1012 = extract<47:40>(v18254)
  t1013 = extract<39:32>(v18254)
  t1014 = extract<31:24>(v18254)
  t1015 = extract<23:16>(v18254)
  t1016 = extract<15:8>(v18254)
  t1017 = extract<63:56>(v18651)
  t1018 = extract<55:48>(v18651)
  t1019 = extract<47:40>(v18651)
  t1020 = extract<39:32>(v18651)
  t1021 = extract<31:24>(v18651)
  t1022 = extract<23:16>(v18651)
  t1023 = extract<15:8>(v18651)
  t1024 = extract<63:56>(v18800)
  t1025 = extract<55:48>(v18800)
  t1026 = extract<47:40>(v18800)
  t1027 = extract<39:32>(v18800)
  t1028 = extract<31:24>(v18800)
  t1029 = extract<23:16>(v18800)
  t1030 = extract<15:8>(v18800)
  t1031 = extract<63:56>(v18895)
  t1032 = extract<55:48>(v18895)
  t1033 = extract<47:40>(v18895)
  t1034 = extract<39:32>(v18895)
  t1035 = extract<31:24>(v18895)
  t1036 = extract<23:16>(v18895)
  t1037 = extract<15:8>(v18895)
  t1038 = extract<63:56>(v19203)
  t1039 = extract<55:48>(v19203)
  t1040 = extract<47:40>(v19203)
  t1041 = extract<39:32>(v19203)
  t1042 = extract<31:24>(v19203)
  t1043 = extract<23:16>(v19203)
  t1044 = extract<15:8>(v19203)
  t1045 = extract<63:56>(v19207)
  t1046 = extract<55:48>(v19207)
  t1047 = extract<47:40>(v19207)
  t1048 = extract<39:32>(v19207)
  t1049 = extract<31:24>(v19207)
  t1050 = extract<23:16>(v19207)
  t1051 = extract<15:8>(v19207)
  t1052 = extract<63:56>(v19227)
  t1053 = extract<55:48>(v19227)
  t1054 = extract<47:40>(v19227)
  t1055 = extract<39:32>(v19227)
  t1056 = extract<31:24>(v19227)
  t1057 = extract<23:16>(v19227)
  t1058 = extract<15:8>(v19227)
  t1059 = extract<63:56>(v19181)
  t1060 = extract<55:48>(v19181)
  t1061 = extract<47:40>(v19181)
  t1062 = extract<39:32>(v19181)
  t1063 = extract<31:24>(v19181)
  t1064 = extract<23:16>(v19181)
  t1065 = extract<15:8>(v19181)
  t1066 = extract<63:56>(v19215)
  t1067 = extract<55:48>(v19215)
  t1068 = extract<47:40>(v19215)
  t1069 = extract<39:32>(v19215)
  t1070 = extract<31:24>(v19215)
  t1071 = extract<23:16>(v19215)
  t1072 = extract<15:8>(v19215)
  t1073 = extract<7:0>(v19492)
  t1074 = (0x2 * extract<7:0>(v19492))
  t1075 = (0x3 * extract<7:0>(v19492))
  t1076 = (0x4 * extract<7:0>(v19492))
  t1077 = (0x5 * extract<7:0>(v19492))
  t1078 = (0x6 * extract<7:0>(v19492))
  t1079 = (0x7 * extract<7:0>(v19492))
  t1080 = (0x8 * extract<7:0>(v19492))
  t1081 = (0x9 * extract<7:0>(v19492))
  t1082 = (0xa * extract<7:0>(v19492))
  t1083 = (0xb * extract<7:0>(v19492))
  t1084 = (0xc * extract<7:0>(v19492))
  t1085 = (0xd * extract<7:0>(v19492))
  t1086 = (0xe * extract<7:0>(v19492))
  t1087 = (0xf * extract<7:0>(v19492))
  t1088 = (0x10 * extract<7:0>(v19492))
  t1089 = (0x11 * extract<7:0>(v19492))
  t1090 = (0x12 * extract<7:0>(v19492))
  t1091 = (0x13 * extract<7:0>(v19492))
  t1092 = (0x14 * extract<7:0>(v19492))
  t1093 = (0x15 * extract<7:0>(v19492))
  t1094 = (0x16 * extract<7:0>(v19492))
  t1095 = (0x17 * extract<7:0>(v19492))
  t1096 = (0x18 * extract<7:0>(v19492))
  t1097 = (0x19 * extract<7:0>(v19492))
  t1098 = (0x1a * extract<7:0>(v19492))
  t1099 = (0x1b * extract<7:0>(v19492))
  t1100 = (0x1c * extract<7:0>(v19492))
  t1101 = (0x1d * extract<7:0>(v19492))
  t1102 = (0x1e * extract<7:0>(v19492))
  t1103 = (0x1f * extract<7:0>(v19492))
  t1104 = (0x20 * extract<7:0>(v19492))
  t1105 = (0x21 * extract<7:0>(v19492))
  t1106 = (0x22 * extract<7:0>(v19492))
  t1107 = (0x23 * extract<7:0>(v19492))
  t1108 = (0x24 * extract<7:0>(v19492))
  t1109 = (0x25 * extract<7:0>(v19492))
  t1110 = (0x26 * extract<7:0>(v19492))
  t1111 = (0x27 * extract<7:0>(v19492))
  t1112 = (0x28 * extract<7:0>(v19492))
  t1113 = (0x29 * extract<7:0>(v19492))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812cac2b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a37138: mov rbp, rsp
    rbp = v2770;

    // 0x180a37142: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a3714d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a37156: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a37162: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180a3716e: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180a37195: mov rdi, rdx
    rdi = v2872;

    // 0x180a37198: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180a371a7: mov rsi, rax
    rsi = v2878;

    // 0x180a371ad: mov rdx, rsi
    rdx = v2882;

    // 0x180a371b0: mov rbx, rsi
    rbx = v2882;

    // 0x180a371c7: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180a371d7: mov r9, rdi
    r9 = v2874;

    // 0x180a371dd: add rcx, rsi
    rcx = v2942;

    // 0x180a371e0: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180a371ef: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180a371fe: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180a3720d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180a3721c: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180a37249: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180a37258: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180a37272: mov rcx, rsi
    rcx = v2997;

    // 0x180a37275: sub rcx, rdi
    rcx = v3079;

    // 0x180a372ab: sub rax, rdi
    rax = v2878;

    // 0x180a372ae: sub rax, rcx
    rax = v3148;

    // 0x180a372b1: add rcx, rdi
    rcx = v3077;

    // 0x180a372cd: mov rax, rbx
    rax = v2892;

    // 0x180a372ee: add r11, rcx
    r11 = v3233;

    // 0x180a3731e: mov rax, rsi
    rax = v3176;

    // 0x180a37336: mov r15, rax
    r15 = v3291;

    // 0x180a37339: mov r8, rax
    r8 = v3291;

    // 0x180a3734d: mov rcx, rdi
    rcx = v3077;

    // 0x180a37350: mov rax, rdi
    rax = v3077;

    // 0x180a37385: or rbx, r15
    rbx = v3452;

    // 0x180a37393: mov r15, r8
    r15 = v3340;

    // 0x180a3739a: mov r12, rax
    r12 = v3371;

    // 0x180a373eb: or rbx, r14
    rbx = v3611;

    // 0x180a373f8: mov rsi, rbx
    rsi = v3627;

    // 0x180a373fb: xor rsi, rax
    rsi = v3634;

    // 0x180a37402: mov rcx, rsi
    rcx = v3645;

    // 0x180a37409: mov rdi, rsi
    rdi = v3645;

    // 0x180a37424: mov rsi, rbx
    rsi = v3627;

    // 0x180a37427: xor rsi, rax
    rsi = v3685;

    // 0x180a3742e: mov rcx, rsi
    rcx = v3696;

    // 0x180a37435: mov r9, rsi
    r9 = v3696;

    // 0x180a37474: mov rsi, rbx
    rsi = v3627;

    // 0x180a37477: xor rsi, rax
    rsi = v3779;

    // 0x180a3747e: mov rcx, rsi
    rcx = v3790;

    // 0x180a37485: mov r9, rsi
    r9 = v3790;

    // 0x180a374cf: mov rsi, rbx
    rsi = v3627;

    // 0x180a374d2: xor rsi, rax
    rsi = v3896;

    // 0x180a374d9: mov rcx, rsi
    rcx = v3907;

    // 0x180a374e0: mov r9, rsi
    r9 = v3907;

    // 0x180a374f4: mov r14, qword ptr [rbp - 0x128]
    r14 = v3077;

    // 0x180a3753d: mov r15, qword ptr [rbp - 0x18]
    r15 = v3260;

    // 0x180a37545: imul rax, rcx
    rax = v4030;

    // 0x180a37549: mov rdi, rcx
    rdi = v4021;

    // 0x180a3755a: mov r14, qword ptr [rbp - 0x28]
    r14 = v2844;

    // 0x180a37574: mov r9, qword ptr [rbp - 0x50]
    r9 = v2940;

    // 0x180a3757c: mov r8, qword ptr [rbp - 0x20]
    r8 = v2882;

    // 0x180a37583: sub r10, rsi
    r10 = v4094;

    // 0x180a37589: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2876;

    // 0x180a37596: add rdx, rsi
    rdx = v4128;

    // 0x180a375a1: add rdx, r10
    rdx = v4136;

    // 0x180a375d0: imul rcx, rdi
    rcx = v4179;

    // 0x180a375e4: mov rdi, r9
    rdi = v4086;

    // 0x180a375e7: add rsi, rax
    rsi = v4209;

    // 0x180a375ee: mov r9, rdx
    r9 = v4158;

    // 0x180a37629: mov rax, r9
    rax = v4242;

    // 0x180a37633: mov rcx, rax
    rcx = v4319;

    // 0x180a37644: mov rax, r9
    rax = v4242;

    // 0x180a37647: mov rsi, r9
    rsi = v4242;

    // 0x180a3769d: mov r12, rsi
    r12 = v4357;

    // 0x180a376a4: mov rdx, rsi
    rdx = v4357;

    // 0x180a3772a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2844;

    // 0x180a3773e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3260;

    // 0x180a37745: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4713;

    // 0x180a37751: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2876;

    // 0x180a37762: add rcx, rax
    rcx = v4751;

    // 0x180a37797: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4359;

    // 0x180a377b1: mov r15, qword ptr [rbp - 0x108]
    r15 = v4319;

    // 0x180a377d5: mov r13, qword ptr [rbp - 0x100]
    r13 = v4487;

    // 0x180a3784f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3260;

    // 0x180a3785a: imul rdx, qword ptr [rbp - 0x30]
    rdx = v5118;

    // 0x180a3786d: add rcx, rax
    rcx = v5154;

    // 0x180a3787c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4357;

    // 0x180a37953: xor rbx, rax
    rbx = v5512;

    // 0x180a3795a: mov rcx, rbx
    rcx = v5521;

    // 0x180a37961: mov rdx, rbx
    rdx = v5521;

    // 0x180a37980: mov r10, rdx
    r10 = v5579;

    // 0x180a37994: mov r9, qword ptr [rbp - 0x118]
    r9 = v3049;

    // 0x180a3799b: mov rsi, r9
    rsi = v5601;

    // 0x180a3799e: xor rsi, rax
    rsi = v5599;

    // 0x180a379a5: mov rcx, rsi
    rcx = v5612;

    // 0x180a379ac: mov rdx, rsi
    rdx = v5612;

    // 0x180a379c0: mov r8, r9
    r8 = v5601;

    // 0x180a379c3: mov r11, r9
    r11 = v5601;

    // 0x180a379c6: xor r8, rdi
    r8 = v5641;

    // 0x180a379cd: mov rcx, r8
    rcx = v5654;

    // 0x180a379d4: mov r9, r8
    r9 = v5654;

    // 0x180a379f9: imul rax, qword ptr [rbp - 0x30]
    rax = v5707;

    // 0x180a37a1c: mov r10, r11
    r10 = v5645;

    // 0x180a37a1f: mov r8, r11
    r8 = v5645;

    // 0x180a37a22: xor r8, rsi
    r8 = v5739;

    // 0x180a37a29: mov rcx, r8
    rcx = v5752;

    // 0x180a37a30: mov r9, r8
    r9 = v5752;

    // 0x180a37a68: mov r8, r11
    r8 = v5645;

    // 0x180a37a6b: xor r8, rdi
    r8 = v5828;

    // 0x180a37a72: mov rcx, r8
    rcx = v5839;

    // 0x180a37a79: mov r9, r8
    r9 = v5839;

    // 0x180a37aa0: mov r11, rdi
    r11 = v5903;

    // 0x180a37ab1: mov r8, r10
    r8 = v5741;

    // 0x180a37ab4: xor r8, rdi
    r8 = v5911;

    // 0x180a37abb: mov rcx, r8
    rcx = v5922;

    // 0x180a37ac2: mov r9, r8
    r9 = v5922;

    // 0x180a37afa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3062;

    // 0x180a37afe: mov rdi, r10
    rdi = v6007;

    // 0x180a37b01: xor rdi, rsi
    rdi = t1;

    // 0x180a37b04: imul rdi, rsi
    rdi = t2;

    // 0x180a37b08: mov rcx, rdi
    rcx = v6018;

    // 0x180a37b0b: shr rcx, 0x3c
    rcx = t3;

    // 0x180a37b0f: mov rdx, rdi
    rdx = v6018;

    // 0x180a37b12: shr rdx, 0x20
    rdx = t4;

    // 0x180a37b16: shr rdx, cl
    rdx = t5;

    // 0x180a37b1d: add r8, rax
    r8 = v5715;

    // 0x180a37b20: mov r9, r8
    r9 = v6051;

    // 0x180a37b23: xor rdx, rdi
    rdx = t6;

    // 0x180a37b26: imul rdx, rsi
    rdx = t7;

    // 0x180a37b34: mov rdi, r10
    rdi = v6007;

    // 0x180a37b37: xor rdi, rsi
    rdi = t8;

    // 0x180a37b3a: imul rdi, rsi
    rdi = t9;

    // 0x180a37b3e: mov rcx, rdi
    rcx = v6083;

    // 0x180a37b41: shr rcx, 0x3c
    rcx = t10;

    // 0x180a37b45: mov rax, rdi
    rax = v6083;

    // 0x180a37b48: shr rax, 0x20
    rax = t11;

    // 0x180a37b4c: shr rax, cl
    rax = t12;

    // 0x180a37b4f: xor rax, rdi
    rax = t13;

    // 0x180a37b52: imul rax, rsi
    rax = t14;

    // 0x180a37b56: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2844;

    // 0x180a37b5a: mov r8, qword ptr [rbp - 0x50]
    r8 = v2940;

    // 0x180a37b68: mov rsi, r9
    rsi = v6059;

    // 0x180a37b6b: mov r14, r9
    r14 = v6059;

    // 0x180a37b79: mov r11, rsi
    r11 = v6168;

    // 0x180a37b80: xor rdx, rax
    rdx = t15;

    // 0x180a37b92: sete sil
    rsi = t16;

    // 0x180a37b96: mov r9d, esi
    r9 = t17;

    // 0x180a37ba9: mov rsi, r10
    rsi = v6007;

    // 0x180a37bac: xor rsi, rdx
    rsi = t18;

    // 0x180a37baf: imul rsi, rdx
    rsi = t19;

    // 0x180a37bb3: mov rcx, rsi
    rcx = v6232;

    // 0x180a37bb6: shr rcx, 0x3c
    rcx = t20;

    // 0x180a37bba: mov rdi, rsi
    rdi = v6232;

    // 0x180a37bbd: shr rdi, 0x20
    rdi = t21;

    // 0x180a37bc1: shr rdi, cl
    rdi = t22;

    // 0x180a37bc4: xor rdi, rsi
    rdi = t23;

    // 0x180a37bc7: imul rdi, rdx
    rdi = t24;

    // 0x180a37bcb: xor rdi, rax
    rdi = t25;

    // 0x180a37bdd: sete dl
    rdx = t26;

    // 0x180a37be0: mov ebx, edx
    rbx = t27;

    // 0x180a37bf2: mov rsi, r10
    rsi = v6007;

    // 0x180a37bf5: xor rsi, rdx
    rsi = t28;

    // 0x180a37bf8: imul rsi, rdx
    rsi = t29;

    // 0x180a37bfc: mov rcx, rsi
    rcx = v6319;

    // 0x180a37bff: shr rcx, 0x3c
    rcx = t30;

    // 0x180a37c03: mov rdi, rsi
    rdi = v6319;

    // 0x180a37c06: shr rdi, 0x20
    rdi = t31;

    // 0x180a37c0a: shr rdi, cl
    rdi = t32;

    // 0x180a37c0d: xor rdi, rsi
    rdi = t33;

    // 0x180a37c10: imul rdi, rdx
    rdi = t34;

    // 0x180a37c14: mov edx, r9d
    rdx = t17;

    // 0x180a37c17: and dl, bl
    rdx = t35;

    // 0x180a37c19: and dl, r8b
    rdx = t36;

    // 0x180a37c1c: xor rdi, rax
    rdi = t37;

    // 0x180a37c2e: sete sil
    rsi = t38;

    // 0x180a37c32: mov ebx, esi
    rbx = t39;

    // 0x180a37c44: mov rdi, r10
    rdi = v6007;

    // 0x180a37c47: xor rdi, rsi
    rdi = t40;

    // 0x180a37c4a: imul rdi, rsi
    rdi = t41;

    // 0x180a37c4e: mov rcx, rdi
    rcx = v6422;

    // 0x180a37c51: mov r8, rdi
    r8 = v6422;

    // 0x180a37c54: shr rcx, 0x3c
    rcx = t42;

    // 0x180a37c58: shr rdi, 0x20
    rdi = t43;

    // 0x180a37c5c: shr rdi, cl
    rdi = t44;

    // 0x180a37c5f: xor rdi, r8
    rdi = t45;

    // 0x180a37c62: imul rdi, rsi
    rdi = t46;

    // 0x180a37c66: xor rdi, rax
    rdi = t47;

    // 0x180a37c70: mov rax, rdi
    rax = v6462;

    // 0x180a37c73: sub rax, r14
    rax = t48;

    // 0x180a37c76: sub rax, r11
    rax = v6482;

    // 0x180a37c83: add rcx, rax
    rcx = t49;

    // 0x180a37c9c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3291;

    // 0x180a37ca7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4357;

    // 0x180a37cb8: mov rdi, rcx
    rdi = v6556;

    // 0x180a37cbe: mov rcx, rax
    rcx = v6545;

    // 0x180a37cc1: mov r14, rax
    r14 = v6545;

    // 0x180a37cce: mov rax, rdi
    rax = v6578;

    // 0x180a37cfc: or r9, rcx
    r9 = v6677;

    // 0x180a37d08: mov rcx, r14
    rcx = v6589;

    // 0x180a37d15: mov r14, rdi
    r14 = v6578;

    // 0x180a37d6f: or r9, rcx
    r9 = v6851;

    // 0x180a37d76: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3291;

    // 0x180a37dca: btr r9, 0x3f
    r9 = v6867;

    // 0x180a37dcf: or r9, rax
    r9 = v7016;

    // 0x180a37ddc: mov rax, r9
    rax = v7026;

    // 0x180a37ddf: xor rax, rsi
    rax = v7033;

    // 0x180a37de6: mov rcx, rax
    rcx = v7044;

    // 0x180a37ded: mov rdx, rax
    rdx = v7044;

    // 0x180a37e04: mov r8, r9
    r8 = v7026;

    // 0x180a37e07: xor r8, rdi
    r8 = v7080;

    // 0x180a37e0e: mov rcx, r8
    rcx = v7091;

    // 0x180a37e15: mov rax, r8
    rax = v7091;

    // 0x180a37e40: mov r8, rsi
    r8 = v7159;

    // 0x180a37e54: mov rsi, r9
    rsi = v7026;

    // 0x180a37e57: xor rsi, rdx
    rsi = v7174;

    // 0x180a37e5e: mov rcx, rsi
    rcx = v7185;

    // 0x180a37e65: mov rdi, rsi
    rdi = v7185;

    // 0x180a37e9e: mov rsi, r9
    rsi = v7026;

    // 0x180a37ea1: xor rsi, rdx
    rsi = v7260;

    // 0x180a37ea8: mov rcx, rsi
    rcx = v7271;

    // 0x180a37eaf: mov rdi, rsi
    rdi = v7271;

    // 0x180a37ef1: mov rsi, r9
    rsi = v7026;

    // 0x180a37ef4: xor rsi, rdx
    rsi = v7362;

    // 0x180a37efb: mov rcx, rsi
    rcx = v7373;

    // 0x180a37f02: mov rdi, rsi
    rdi = v7373;

    // 0x180a37f1d: mov rax, rdi
    rax = v7413;

    // 0x180a37f20: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6059;

    // 0x180a37f27: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6168;

    // 0x180a37f2b: sub rax, rcx
    rax = v7435;

    // 0x180a37f2e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6528;

    // 0x180a37f32: sub rax, rdi
    rax = v7445;

    // 0x180a37f5b: lea rcx, [rax + rsi]
    rcx = v7433;

    // 0x180a37f5f: add rcx, rdx
    rcx = v7510;

    // 0x180a37f79: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2805;

    // 0x180a37f7d: mov rdi, rbx
    rdi = v7532;

    // 0x180a37f80: xor rdi, rsi
    rdi = t50;

    // 0x180a37f83: imul rdi, rsi
    rdi = t51;

    // 0x180a37f87: mov rcx, rdi
    rcx = v7543;

    // 0x180a37f8a: shr rcx, 0x3c
    rcx = t52;

    // 0x180a37f8e: mov r13, rdi
    r13 = v7543;

    // 0x180a37f91: shr r13, 0x20
    r13 = t53;

    // 0x180a37f95: shr r13, cl
    r13 = t54;

    // 0x180a37fa2: mov r10, rbx
    r10 = v7532;

    // 0x180a37fa5: xor r10, r8
    r10 = t55;

    // 0x180a37fa8: imul r10, r8
    r10 = t56;

    // 0x180a37fac: mov rcx, r10
    rcx = v7583;

    // 0x180a37faf: shr rcx, 0x3c
    rcx = t57;

    // 0x180a37fb3: mov r11, r10
    r11 = v7583;

    // 0x180a37fb6: shr r11, 0x20
    r11 = t58;

    // 0x180a37fba: shr r11, cl
    r11 = t59;

    // 0x180a37fbd: xor r13, rdi
    r13 = t60;

    // 0x180a37fc0: imul r13, rsi
    r13 = t61;

    // 0x180a37fc4: xor r11, r10
    r11 = t62;

    // 0x180a37fc7: imul r11, r8
    r11 = t63;

    // 0x180a37fcb: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3135;

    // 0x180a37fe3: xor r11, r13
    r11 = t64;

    // 0x180a37ff3: sete r12b
    r12 = t65;

    // 0x180a38005: mov rdi, rbx
    rdi = v7532;

    // 0x180a38008: xor rdi, rsi
    rdi = t66;

    // 0x180a3800b: imul rdi, rsi
    rdi = t67;

    // 0x180a3800f: mov rcx, rdi
    rcx = v7696;

    // 0x180a38012: shr rcx, 0x3c
    rcx = t68;

    // 0x180a38016: mov r8, rdi
    r8 = v7696;

    // 0x180a38019: shr r8, 0x20
    r8 = t69;

    // 0x180a3801d: shr r8, cl
    r8 = t70;

    // 0x180a38020: xor r8, rdi
    r8 = t71;

    // 0x180a38023: imul r8, rsi
    r8 = t72;

    // 0x180a38027: xor r8, r13
    r8 = t73;

    // 0x180a38037: sete r14b
    r14 = t74;

    // 0x180a38049: mov rdi, rbx
    rdi = v7532;

    // 0x180a3804c: xor rdi, rsi
    rdi = t75;

    // 0x180a3804f: imul rdi, rsi
    rdi = t76;

    // 0x180a38053: mov rcx, rdi
    rcx = v7770;

    // 0x180a38056: shr rcx, 0x3c
    rcx = t77;

    // 0x180a3805a: mov r8, rdi
    r8 = v7770;

    // 0x180a3805d: shr r8, 0x20
    r8 = t78;

    // 0x180a38061: shr r8, cl
    r8 = t79;

    // 0x180a3806e: mov r11, qword ptr [rbp - 0x70]
    r11 = v4223;

    // 0x180a38072: mov r15, qword ptr [rbp - 0x158]
    r15 = v4672;

    // 0x180a3807d: xor r8, rdi
    r8 = t80;

    // 0x180a38080: imul r8, rsi
    r8 = t81;

    // 0x180a38084: xor r8, r13
    r8 = t82;

    // 0x180a38094: sete r15b
    r15 = t83;

    // 0x180a380a6: mov rdi, rbx
    rdi = v7532;

    // 0x180a380a9: xor rdi, rsi
    rdi = t84;

    // 0x180a380ac: imul rdi, rsi
    rdi = t85;

    // 0x180a380b0: mov rcx, rdi
    rcx = v7861;

    // 0x180a380b3: shr rcx, 0x3c
    rcx = t86;

    // 0x180a380b7: mov rbx, rdi
    rbx = v7861;

    // 0x180a380ba: shr rbx, 0x20
    rbx = t87;

    // 0x180a380be: shr rbx, cl
    rbx = t88;

    // 0x180a380cb: mov r8, qword ptr [rbp - 0x68]
    r8 = v4763;

    // 0x180a380cf: mov r11, qword ptr [rbp - 0x150]
    r11 = v5079;

    // 0x180a380da: xor rbx, rdi
    rbx = t89;

    // 0x180a380dd: imul rbx, rsi
    rbx = t90;

    // 0x180a380e1: xor rbx, r13
    rbx = t91;

    // 0x180a380e8: mov rcx, rbx
    rcx = v7918;

    // 0x180a380eb: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6059;

    // 0x180a380ef: sub rcx, rdi
    rcx = t92;

    // 0x180a380f2: sub rcx, qword ptr [rbp - 0x38]
    rcx = v7940;

    // 0x180a380f6: sub rcx, qword ptr [rbp - 0x58]
    rcx = v7948;

    // 0x180a380fa: sub rcx, rdx
    rcx = v7956;

    // 0x180a380fd: sub rcx, rax
    rcx = v7964;

    // 0x180a3810a: add rsi, rcx
    rsi = t93;

    // 0x180a3810d: mov rcx, rdi
    rcx = v7938;

    // 0x180a38117: add rcx, qword ptr [rbp - 0x140]
    rcx = v7992;

    // 0x180a3811e: add rcx, rdx
    rcx = v8000;

    // 0x180a38121: add rcx, rax
    rcx = v8008;

    // 0x180a38124: mov rax, rcx
    rax = v8016;

    // 0x180a38134: and r14b, r12b
    r14 = t94;

    // 0x180a38137: and r14b, r15b
    r14 = t95;

    // 0x180a3813a: movzx eax, r14b
    rax = t96;

    // 0x180a38145: mov rdi, rax
    rdi = v8054;

    // 0x180a38148: add rcx, rsi
    rcx = v8028;

    // 0x180a38159: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2844;

    // 0x180a38167: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2923;

    // 0x180a3816e: sub rsi, rax
    rsi = t97;

    // 0x180a3817b: add rcx, rsi
    rcx = t98;

    // 0x180a38198: or rax, rdi
    rax = v8148;

    // 0x180a3819b: mov r10, rdi
    r10 = v8065;

    // 0x180a381a2: imul rcx, rax
    rcx = v8117;

    // 0x180a381a6: add rsi, rcx
    rsi = t99;

    // 0x180a381bd: mov rsi, rdx
    rsi = v8088;

    // 0x180a381cd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2818;

    // 0x180a381d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2984;

    // 0x180a381db: sub rcx, rdi
    rcx = t100;

    // 0x180a381de: imul rcx, rax
    rcx = v8223;

    // 0x180a381e2: mov r14, rcx
    r14 = v8231;

    // 0x180a381e5: xor rdx, qword ptr [rbp - 0x120]
    rdx = t101;

    // 0x180a381ec: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2958;

    // 0x180a381f3: sub rcx, rdx
    rcx = t102;

    // 0x180a381f6: imul rcx, rax
    rcx = v8246;

    // 0x180a381fa: add rcx, rdx
    rcx = t103;

    // 0x180a38211: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2971;

    // 0x180a38218: sub rdx, rax
    rdx = t104;

    // 0x180a38225: add rcx, rdx
    rcx = t105;

    // 0x180a38228: mov r11, qword ptr [rbp - 0x48]
    r11 = v7645;

    // 0x180a3822c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6127;

    // 0x180a38233: or r11, r8
    r11 = v8308;

    // 0x180a38236: mov dl, byte ptr [rbp - 8]
    rdx = t106;

    // 0x180a38239: or dl, byte ptr [rbp - 0x60]
    rdx = t106;

    // 0x180a3823c: or dl, byte ptr [rbp - 0xc]
    rdx = t106;

    // 0x180a38242: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4021;

    // 0x180a38248: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7475;

    // 0x180a3824c: or rbx, qword ptr [rbp - 0x20]
    rbx = v6510;

    // 0x180a38257: or r11, rbx
    r11 = v8346;

    // 0x180a3825e: or rdx, r10
    rdx = v8337;

    // 0x180a38261: or rdx, r11
    rdx = v8382;

    // 0x180a38264: imul rdx, rcx
    rdx = v8298;

    // 0x180a38275: add rcx, rdx
    rcx = t107;

    // 0x180a38286: mov rcx, rdi
    rcx = v8221;

    // 0x180a38289: imul rcx, rax
    rcx = t108;

    // 0x180a3828d: mov rdx, rsi
    rdx = v8335;

    // 0x180a38290: imul rdx, rdi
    rdx = v8221;

    // 0x180a38294: mov rsi, rdi
    rsi = v8221;

    // 0x180a382a1: imul r15, rdx
    r15 = t109;

    // 0x180a382a5: add r15, rcx
    r15 = t110;

    // 0x180a382b2: imul rcx, rdx
    rcx = t111;

    // 0x180a382b6: add r14, rdi
    r14 = t112;

    // 0x180a382ce: imul r14, rdi
    r14 = t113;

    // 0x180a382d2: imul rsi, rdx
    rsi = t114;

    // 0x180a382d6: add r14, rcx
    r14 = t115;

    // 0x180a382d9: add rsi, rcx
    rsi = t116;

    // 0x180a382dc: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2876;

    // 0x180a382f4: mov rax, r14
    rax = v8496;

    // 0x180a382ff: sub rsi, rax
    rsi = v8504;

    // 0x180a38302: add rcx, rsi
    rcx = t117;

    // 0x180a38309: add rax, rcx
    rax = v8550;

    // 0x180a3830c: mov rdi, rax
    rdi = v8554;

    // 0x180a38313: sub rsi, rcx
    rsi = v8534;

    // 0x180a38327: mov rdx, r9
    rdx = v7026;

    // 0x180a3832a: xor rdx, rax
    rdx = v8594;

    // 0x180a38331: mov rcx, rdx
    rcx = v8605;

    // 0x180a38338: mov rsi, rdx
    rsi = v8605;

    // 0x180a3833f: shr rsi, cl
    rsi = v8620;

    // 0x180a38353: xor r9, rax
    r9 = v8645;

    // 0x180a3835a: mov rcx, r9
    rcx = v8654;

    // 0x180a38361: mov rdx, r9
    rdx = v8654;

    // 0x180a3838f: add r15, rdi
    r15 = v8451;

    // 0x180a383a1: mov rax, r10
    rax = v8512;

    // 0x180a383a8: mov r8, rdx
    r8 = v8712;

    // 0x180a383d6: mov rdi, r10
    rdi = v8512;

    // 0x180a383dd: mov rsi, rdx
    rsi = v8712;

    // 0x180a38451: btr rcx, 0x3f
    rcx = v8948;

    // 0x180a38456: or rcx, rax
    rcx = v9040;

    // 0x180a38467: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8575;

    // 0x180a3846e: add rcx, rdx
    rcx = t118;

    // 0x180a38471: add rax, rdx
    rax = t119;

    // 0x180a38474: sub r14, qword ptr [rbp - 0x68]
    r14 = v8496;

    // 0x180a3847d: add r15, rcx
    r15 = v8720;

    // 0x180a38480: sub rax, rcx
    rax = v9065;

    // 0x180a38483: sub r14, rcx
    r14 = v9073;

    // 0x180a3848b: add r15, rax
    r15 = v9085;

    // 0x180a3848e: sub r14, rax
    r14 = v9101;

    // 0x180a38491: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8065;

    // 0x180a38495: or rcx, qword ptr [rbp - 0x48]
    rcx = v7645;

    // 0x180a3849d: add r14, r15
    r14 = v9113;

    // 0x180a384a0: mov r10, qword ptr [rbp - 0x190]
    r10 = v2997;

    // 0x180a384a7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3291;

    // 0x180a384ae: sub r10, rax
    r10 = v9150;

    // 0x180a384b5: add r10, rax
    r10 = v9152;

    // 0x180a384bd: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4357;

    // 0x180a384e6: mov r11, qword ptr [rbp - 0x110]
    r11 = v4359;

    // 0x180a3850d: mov r8, qword ptr [rbp - 0x180]
    r8 = v5166;

    // 0x180a38514: mov r9, qword ptr [rbp - 0x168]
    r9 = v5550;

    // 0x180a3851f: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4319;

    // 0x180a38532: mov r15, rdi
    r15 = v9301;

    // 0x180a3854b: mov r13, qword ptr [rbp - 0x100]
    r13 = v4487;

    // 0x180a38579: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x180a38580: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8067;

    // 0x180a38588: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8465;

    // 0x180a38594: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8179;

    // 0x180a385a0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8258;

    // 0x180a385af: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8410;

    // 0x180a385cb: mov r10, r12
    r10 = v9432;

    // 0x180a385d1: mov rdi, r11
    rdi = v9241;

    // 0x180a385d8: mov r9, rdi
    r9 = v9534;

    // 0x180a3861e: mov rdi, rdx
    rdi = v9622;

    // 0x180a38625: mov r9, qword ptr [rbp - 0x120]
    r9 = v3010;

    // 0x180a3862c: lea rax, [rdi + r9]
    rax = t120;

    // 0x180a38630: mov r14, qword ptr [rbp - 0x30]
    r14 = v4021;

    // 0x180a38634: mov r8, r14
    r8 = v9641;

    // 0x180a38637: imul r8, rax
    r8 = v9639;

    // 0x180a38642: sub rsi, r8
    rsi = t121;

    // 0x180a38645: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5951;

    // 0x180a38650: add rsi, r8
    rsi = v9645;

    // 0x180a38661: imul r9, r8
    r9 = t122;

    // 0x180a38665: sub r9, rsi
    r9 = t123;

    // 0x180a38668: add r9, rdi
    r9 = t124;

    // 0x180a3866b: or rcx, qword ptr [rbp - 0x90]
    rcx = v8346;

    // 0x180a38672: add rdx, rsi
    rdx = t125;

    // 0x180a38675: sub rax, rsi
    rax = t126;

    // 0x180a38678: mov rsi, r9
    rsi = v9700;

    // 0x180a3867b: mov r15, qword ptr [rbp - 0xf0]
    r15 = v6127;

    // 0x180a38686: add rdx, rsi
    rdx = v9715;

    // 0x180a38689: sub rax, rsi
    rax = v9723;

    // 0x180a38690: add rax, rdx
    rax = v9739;

    // 0x180a3869d: mov r12, qword ptr [rbp - 0x28]
    r12 = v2844;

    // 0x180a386a4: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3036;

    // 0x180a386b8: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3023;

    // 0x180a386d9: mov rax, qword ptr [rbp - 0x50]
    rax = v2940;

    // 0x180a386dd: mov ebx, dword ptr [rbp - 0xd8]
    rbx = t127;

    // 0x180a386ef: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3135;

    // 0x180a386fc: mov dil, byte ptr [rbp - 1]
    rdi = t128;

    // 0x180a38700: and dil, byte ptr [rbp - 0x70]
    rdi = t129;

    // 0x180a38704: and dil, byte ptr [rbp - 2]
    rdi = t130;

    // 0x180a38708: movzx edi, dil
    rdi = t131;

    // 0x180a3870f: mov r9d, dword ptr [rbp - 0xdc]
    r9 = t132;

    // 0x180a38716: and r9d, dword ptr [rbp - 0xd4]
    r9 = t133;

    // 0x180a38748: mov rax, qword ptr [rbp - 0x148]
    rax = v7159;

    // 0x180a38761: add rdx, r8
    rdx = v9998;

    // 0x180a38764: add rax, rcx
    rax = v9771;

    // 0x180a38767: adc rdx, rsi
    rdx = v9788;

    // 0x180a38784: mov rbx, r10
    rbx = v9521;

    // 0x180a3879f: imul rcx, r14
    rcx = v10075;

    // 0x180a387b0: mov rdx, r13
    rdx = v9668;

    // 0x180a387b7: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3760;

    // 0x180a387be: or rdx, r9
    rdx = v10097;

    // 0x180a387c1: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3872;

    // 0x180a387c8: or rdx, r10
    rdx = v10106;

    // 0x180a387cb: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v3995;

    // 0x180a387d2: or rdx, r11
    rdx = v10115;

    // 0x180a387d5: or rdx, qword ptr [rbp - 0x58]
    rdx = v8364;

    // 0x180a387e3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3049;

    // 0x180a387ee: mov r8, qword ptr [rbp - 0x128]
    r8 = v3077;

    // 0x180a387f5: sub rdi, r8
    rdi = v10133;

    // 0x180a387fc: sub rsi, r8
    rsi = v10135;

    // 0x180a387ff: sub rsi, rdx
    rsi = v10153;

    // 0x180a38802: mov r13, qword ptr [rbp - 0x38]
    r13 = v8065;

    // 0x180a3880a: add rsi, rdx
    rsi = v10149;

    // 0x180a3880d: add rsi, r8
    rsi = v10139;

    // 0x180a38817: mov rdx, r10
    rdx = v10106;

    // 0x180a3881a: or rdx, r9
    rdx = v10097;

    // 0x180a3881d: mov rsi, r11
    rsi = v10115;

    // 0x180a38820: or rsi, r15
    rsi = v9733;

    // 0x180a38823: or rsi, rdx
    rsi = v10204;

    // 0x180a38830: mov r11, qword ptr [rbp - 0x188]
    r11 = v5579;

    // 0x180a3883e: lea rdx, [r11 + rsi]
    rdx = v10229;

    // 0x180a38842: mov r10, rsi
    r10 = v10239;

    // 0x180a38845: mov rdi, qword ptr [rbp - 0x170]
    rdi = v6462;

    // 0x180a3884c: sub rdi, rdx
    rdi = t134;

    // 0x180a38859: add rsi, rdi
    rsi = t135;

    // 0x180a3885c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6510;

    // 0x180a38864: add rdx, rsi
    rdx = v10243;

    // 0x180a38867: mov r8, qword ptr [rbp - 0x160]
    r8 = v7413;

    // 0x180a3887e: mov r12, qword ptr [rbp - 0x18]
    r12 = v7475;

    // 0x180a38886: mov r9, qword ptr [rbp - 0x130]
    r9 = v2792;

    // 0x180a3888d: add rdx, rdi
    rdx = v10273;

    // 0x180a388a0: mov rdx, r11
    rdx = v10229;

    // 0x180a388a6: add rdx, r10
    rdx = v10337;

    // 0x180a388a9: add rdx, rsi
    rdx = v10345;

    // 0x180a388ac: add rdx, rdi
    rdx = v10353;

    // 0x180a388af: mov rsi, rdx
    rsi = v10361;

    // 0x180a388c3: add rdx, r8
    rdx = v10373;

    // 0x180a388eb: add rdx, qword ptr [rbp - 0x78]
    rdx = t136;

    // 0x180a388f6: sub rcx, rax
    rcx = v10077;

    // 0x180a388fd: sub rcx, r15
    rcx = v10446;

    // 0x180a3891b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4021;

    // 0x180a3891f: imul rdx, rdi
    rdx = v10480;

    // 0x180a38923: sub rcx, rsi
    rcx = v10458;

    // 0x180a3892d: sub rcx, rdi
    rcx = v10488;

    // 0x180a38942: sub rcx, r8
    rcx = v10508;

    // 0x180a3895d: add rdx, rax
    rdx = v10552;

    // 0x180a38960: add rdx, r15
    rdx = v10560;

    // 0x180a38963: add rdx, rsi
    rdx = v10568;

    // 0x180a38966: add rdx, rdi
    rdx = v10576;

    // 0x180a38969: add rdx, r8
    rdx = v10584;

    // 0x180a3896c: add rdx, r9
    rdx = v10592;

    // 0x180a38980: mov r12, rbx
    r12 = v10051;

    // 0x180a3898a: pop rbp
    rbp = v2057;

    // 0x1810bc6f6: mov rbp, rsp
    rbp = v10641;

    // 0x1810bc700: mov rax, qword ptr [r12 + 0x170]
    rax = v10183;

    // 0x1810bc70f: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1810bc71b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v10385;

    // 0x1810bc72d: mov rcx, r8
    rcx = v10676;

    // 0x1810bc730: and rcx, r14
    rcx = t137;

    // 0x1810bc749: mov rcx, rdi
    rcx = v10717;

    // 0x1810bc74f: lea rdx, [rdi + r8]
    rdx = v10676;

    // 0x1810bc753: and rdx, r14
    rdx = t138;

    // 0x1810bc756: shr r8, 0x21
    r8 = t139;

    // 0x1810bc75e: mov rax, rdi
    rax = v10717;

    // 0x1810bc768: adc eax, r8d
    rax = t140;

    // 0x1810bc76b: shl rax, 0x21
    rax = t141;

    // 0x1810bc76f: or rax, rdx
    rax = t142;

    // 0x1810bc79c: mov rbx, rdx
    rbx = v10839;

    // 0x1810bc7a9: mov rsi, rdi
    rsi = v10717;

    // 0x1810bc7ac: xor rsi, rdx
    rsi = v10843;

    // 0x1810bc7b3: mov rcx, rsi
    rcx = v10854;

    // 0x1810bc7ba: mov r8, rsi
    r8 = v10854;

    // 0x1810bc7cb: mov r9, r8
    r9 = v10890;

    // 0x1810bc7d8: mov rsi, rdi
    rsi = v10717;

    // 0x1810bc7db: mov r10, rdi
    r10 = v10717;

    // 0x1810bc7de: xor rsi, rdx
    rsi = v10896;

    // 0x1810bc7e5: mov rcx, rsi
    rcx = v10909;

    // 0x1810bc7ec: mov r8, rsi
    r8 = v10909;

    // 0x1810bc800: mov r11, r9
    r11 = v10894;

    // 0x1810bc81e: mov rsi, r10
    rsi = v10900;

    // 0x1810bc821: xor rsi, rdx
    rsi = v10967;

    // 0x1810bc828: mov rcx, rsi
    rcx = v10989;

    // 0x1810bc82f: mov r8, rsi
    r8 = v10989;

    // 0x1810bc85b: mov rdx, r15
    rdx = v11056;

    // 0x1810bc85e: sub rdx, rax
    rdx = t143;

    // 0x1810bc861: imul rdx, rbx
    rdx = v11060;

    // 0x1810bc87c: mov r8, r10
    r8 = v10900;

    // 0x1810bc87f: xor r8, rdi
    r8 = v11099;

    // 0x1810bc886: mov rcx, r8
    rcx = v11110;

    // 0x1810bc88d: mov r9, r8
    r9 = v11110;

    // 0x1810bc8ce: imul r13, qword ptr [r12 + 0xb8]
    r13 = t144;

    // 0x1810bc8e5: mov r9, rdi
    r9 = v11181;

    // 0x1810bc8e8: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1810bc8f4: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1810bc8f9: mov rsi, r8
    rsi = v11232;

    // 0x1810bc8fc: mov r10, r14
    r10 = v10691;

    // 0x1810bc8ff: and rsi, r14
    rsi = t145;

    // 0x1810bc902: mov rcx, r8
    rcx = v11232;

    // 0x1810bc905: shr rcx, 0x21
    rcx = t146;

    // 0x1810bc909: lea rdi, [r8 + 0x30]
    rdi = t147;

    // 0x1810bc90d: mov r14, r8
    r14 = v11232;

    // 0x1810bc910: and rdi, r10
    rdi = t148;

    // 0x1810bc917: mov r8d, ecx
    r8 = t149;

    // 0x1810bc91a: adc r8d, 0
    r8 = t150;

    // 0x1810bc91e: mov r10, qword ptr [r12]
    r10 = v9434;

    // 0x1810bc929: mov r10, qword ptr [r12 + 0x38]
    r10 = v9447;

    // 0x1810bc935: mov r10, qword ptr [r12 + 0x78]
    r10 = v9460;

    // 0x1810bc941: mov r10, qword ptr [r12 + 0x80]
    r10 = v9473;

    // 0x1810bc950: mov r11, qword ptr [r12 + 0xa0]
    r11 = v9486;

    // 0x1810bc958: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1810bc964: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1810bc973: mov r10, qword ptr [r12 + 0xf0]
    r10 = v9142;

    // 0x1810bc98e: mov r10, qword ptr [r12 + 0x120]
    r10 = v9166;

    // 0x1810bc9a1: shl r8, 0x21
    r8 = t151;

    // 0x1810bc9ac: sub rdi, r10
    rdi = t152;

    // 0x1810bc9af: add rdi, r8
    rdi = t153;

    // 0x1810bc9b9: mov rdx, r15
    rdx = v11435;

    // 0x1810bc9bc: mov r8, r15
    r8 = v11435;

    // 0x1810bc9bf: sub rdx, rdi
    rdx = v11443;

    // 0x1810bc9c2: add rdi, r10
    rdi = v11413;

    // 0x1810bc9c5: imul rdx, rbx
    rdx = v11447;

    // 0x1810bc9c9: mov rdx, qword ptr [rdx + rdi]
    rdx = v5579;

    // 0x1810bc9d1: mov rdi, r14
    rdi = v11256;

    // 0x1810bc9db: add r14, 8
    r14 = t154;

    // 0x1810bc9e9: and r14, r12
    r14 = t155;

    // 0x1810bc9ef: mov edx, ecx
    rdx = t156;

    // 0x1810bc9f1: adc edx, 0
    rdx = t157;

    // 0x1810bc9f4: shl rdx, 0x21
    rdx = t158;

    // 0x1810bc9f8: sub r14, r10
    r14 = t159;

    // 0x1810bc9fb: add r14, rdx
    r14 = t160;

    // 0x1810bca06: mov rdx, r15
    rdx = v11435;

    // 0x1810bca09: sub rdx, r14
    rdx = v11568;

    // 0x1810bca0c: add r14, r10
    r14 = v11413;

    // 0x1810bca13: imul rdx, rbx
    rdx = v11570;

    // 0x1810bca1f: lea r15, [rdi + 0x18]
    r15 = t161;

    // 0x1810bca23: and r15, r12
    r15 = t162;

    // 0x1810bca2a: adc ecx, 0
    rcx = t163;

    // 0x1810bca2d: shl rcx, 0x21
    rcx = t164;

    // 0x1810bca31: sub r15, r10
    r15 = t165;

    // 0x1810bca34: add r15, rcx
    r15 = t166;

    // 0x1810bca37: mov edx, r13d
    rdx = t167;

    // 0x1810bca3a: and edx, eax
    rdx = t168;

    // 0x1810bca3c: lea rcx, [rax + r13]
    rcx = t169;

    // 0x1810bca40: add rdx, rdx
    rdx = t170;

    // 0x1810bca43: mov rsi, rcx
    rsi = v11683;

    // 0x1810bca46: sub rcx, rdx
    rcx = t171;

    // 0x1810bca4d: sub r8, r15
    r8 = v11445;

    // 0x1810bca50: add r15, r10
    r15 = v11413;

    // 0x1810bca53: imul r8, rbx
    r8 = v11707;

    // 0x1810bca63: mov rdi, r11
    rdi = v11337;

    // 0x1810bca66: mov r9, r11
    r9 = v11337;

    // 0x1810bca69: and r9, rax
    r9 = t172;

    // 0x1810bca6c: mov rdx, r13
    rdx = v11201;

    // 0x1810bca6f: and rdx, r12
    rdx = t173;

    // 0x1810bca72: and rsi, r12
    rsi = t174;

    // 0x1810bca75: shr r13, 0x21
    r13 = t175;

    // 0x1810bca7c: adc r13d, 0
    r13 = t176;

    // 0x1810bca80: and rcx, r12
    rcx = t177;

    // 0x1810bca86: sbb r13d, 0
    r13 = t178;

    // 0x1810bca8a: mov r11d, r13d
    r11 = t178;

    // 0x1810bca8d: shl r13, 0x21
    r13 = t179;

    // 0x1810bca91: or r13, rcx
    r13 = t180;

    // 0x1810bca94: mov r14, r13
    r14 = v11824;

    // 0x1810bca97: and r14, rax
    r14 = t181;

    // 0x1810bca9a: shr r13, 0x19
    r13 = t182;

    // 0x1810bca9e: and r13, rax
    r13 = t183;

    // 0x1810bcaa1: mov rdx, rdi
    rdx = v11740;

    // 0x1810bcaab: shr rdx, 0x19
    rdx = t184;

    // 0x1810bcaaf: and rdx, rax
    rdx = t185;

    // 0x1810bcab2: mov rax, rdi
    rax = v11740;

    // 0x1810bcab5: shr rax, 0x32
    rax = t186;

    // 0x1810bcab9: imul rax, r14
    rax = t187;

    // 0x1810bcabd: mov rcx, r14
    rcx = v11833;

    // 0x1810bcac7: imul r14, r9
    r14 = t188;

    // 0x1810bcacb: imul rcx, rdx
    rcx = t189;

    // 0x1810bcacf: imul rdx, r13
    rdx = t190;

    // 0x1810bcad3: imul r13, r9
    r13 = t191;

    // 0x1810bcad7: mov rdi, r13
    rdi = v11919;

    // 0x1810bcada: shl rdi, 0x19
    rdi = t192;

    // 0x1810bcade: mov rsi, rcx
    rsi = v11911;

    // 0x1810bcae1: shl rsi, 0x19
    rsi = t193;

    // 0x1810bcae5: add rsi, r14
    rsi = t194;

    // 0x1810bcae8: mov r8, rsi
    r8 = v11941;

    // 0x1810bcaeb: add rsi, rdi
    rsi = t195;

    // 0x1810bcaf8: and r8, rdi
    r8 = t196;

    // 0x1810bcafb: and rdi, rsi
    rdi = t197;

    // 0x1810bcb0c: mov r10, qword ptr [rbp - 0x20]
    r10 = v11467;

    // 0x1810bcb10: lea r9, [rsi + r10]
    r9 = t198;

    // 0x1810bcb14: or rsi, r10
    rsi = t199;

    // 0x1810bcb17: mov rbx, r9
    rbx = v11999;

    // 0x1810bcb1a: sub r9, rsi
    r9 = t200;

    // 0x1810bcb22: mov esi, r9d
    rsi = t201;

    // 0x1810bcb25: and esi, edi
    rsi = t202;

    // 0x1810bcb27: shl esi, 4
    rsi = t203;

    // 0x1810bcb2a: mov edi, r9d
    rdi = t204;

    // 0x1810bcb2d: shl edi, 4
    rdi = t205;

    // 0x1810bcb36: and edi, r12d
    rdi = t206;

    // 0x1810bcb39: or edi, esi
    rdi = t207;

    // 0x1810bcb3f: and r11d, 0x7ffe0000
    r11 = t208;

    // 0x1810bcb46: shr r11d, 0x11
    r11 = t209;

    // 0x1810bcb4a: imul r11, qword ptr [rbp - 0xd0]
    r11 = t210;

    // 0x1810bcb52: add rax, r11
    rax = t211;

    // 0x1810bcb55: add rdx, rax
    rdx = t212;

    // 0x1810bcb58: shr r13, 0x19
    r13 = t213;

    // 0x1810bcb5c: add r13, rdx
    r13 = t214;

    // 0x1810bcb5f: shr rcx, 0x19
    rcx = t215;

    // 0x1810bcb63: add rcx, r13
    rcx = t216;

    // 0x1810bcb70: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11951;

    // 0x1810bcb77: and rdx, r13
    rdx = t217;

    // 0x1810bcb7a: and rbx, r13
    rbx = t218;

    // 0x1810bcb7d: mov rsi, r9
    rsi = v12010;

    // 0x1810bcb80: and rsi, r13
    rsi = t219;

    // 0x1810bcb83: mov rdi, rsi
    rdi = v12165;

    // 0x1810bcb86: shr rdi, 0x20
    rdi = t220;

    // 0x1810bcb8e: mov r11, qword ptr [rbp - 0xf0]
    r11 = v11968;

    // 0x1810bcb95: mov rax, r11
    rax = v12188;

    // 0x1810bcb98: shr rax, 0x21
    rax = t221;

    // 0x1810bcba2: seta r12b
    r12 = t222;

    // 0x1810bcba9: adc r12, rcx
    r12 = t223;

    // 0x1810bcbb3: mov ecx, r12d
    rcx = t224;

    // 0x1810bcbb6: shl ecx, 0x11
    rcx = t225;

    // 0x1810bcbb9: or eax, ecx
    rax = t226;

    // 0x1810bcbbb: mov ecx, eax
    rcx = t226;

    // 0x1810bcbbd: or ecx, r10d
    rcx = t227;

    // 0x1810bcbc3: adc eax, r10d
    rax = t228;

    // 0x1810bcbc9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11578;

    // 0x1810bcbcd: mov r8, qword ptr [rbp - 0x80]
    r8 = v11597;

    // 0x1810bcbd1: mov rsi, qword ptr [r8 + rsi]
    rsi = v5579;

    // 0x1810bcbd5: mov r8, qword ptr [rbp - 0xe0]
    r8 = v11723;

    // 0x1810bcbdc: mov r8, qword ptr [r8 + r15]
    r8 = v5579;

    // 0x1810bcbe0: sbb eax, ecx
    rax = t229;

    // 0x1810bcbe2: lea ecx, [rdi + rax*2]
    rcx = t230;

    // 0x1810bcbea: and ecx, edx
    rcx = t231;

    // 0x1810bcbec: shld ecx, r9d, 4
    rcx = t232;

    // 0x1810bcbf1: shl eax, 5
    rax = t233;

    // 0x1810bcbf9: and eax, edx
    rax = t234;

    // 0x1810bcbfb: or eax, ecx
    rax = t235;

    // 0x1810bcbfd: mov rcx, rax
    rcx = v12356;

    // 0x1810bcc00: shl rcx, 0x20
    rcx = t236;

    // 0x1810bcc04: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12061;

    // 0x1810bcc08: or rdi, rcx
    rdi = t237;

    // 0x1810bcc16: mov rcx, r8
    rcx = v12305;

    // 0x1810bcc1d: shr eax, 1
    rax = t238;

    // 0x1810bcc1f: add eax, ecx
    rax = t239;

    // 0x1810bcc2b: and rcx, rdi
    rcx = t240;

    // 0x1810bcc2e: lea r9, [rdi + r8]
    r9 = t241;

    // 0x1810bcc32: and r9, r13
    r9 = t242;

    // 0x1810bcc3e: seta dl
    rdx = t243;

    // 0x1810bcc41: lea rcx, [r8 + rdi]
    rcx = t244;

    // 0x1810bcc45: add rcx, 8
    rcx = t245;

    // 0x1810bcc49: and rcx, r13
    rcx = t246;

    // 0x1810bcc50: lea edi, [rax + rdx]
    rdi = t247;

    // 0x1810bcc57: adc eax, edx
    rax = t248;

    // 0x1810bcc59: shl rax, 0x21
    rax = t249;

    // 0x1810bcc64: sub rcx, r11
    rcx = t250;

    // 0x1810bcc67: add rcx, rax
    rcx = t251;

    // 0x1810bcca2: sub rax, rcx
    rax = v12601;

    // 0x1810bcca5: add rcx, r11
    rcx = v12530;

    // 0x1810bcca8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10841;

    // 0x1810bccac: imul rax, rbx
    rax = v12609;

    // 0x1810bccb0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10676;

    // 0x1810bccb4: add rdx, 0x10
    rdx = t252;

    // 0x1810bccb8: and rdx, r13
    rdx = t253;

    // 0x1810bccbf: mov r9, qword ptr [rbp - 0x18]
    r9 = v10739;

    // 0x1810bccc3: adc r9d, 0
    r9 = t254;

    // 0x1810bccc7: shl r9, 0x21
    r9 = t255;

    // 0x1810bcccb: or r9, rdx
    r9 = t256;

    // 0x1810bccce: sub r11, r9
    r11 = t257;

    // 0x1810bccd7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11159;

    // 0x1810bcce6: mov r8, rdx
    r8 = v12718;

    // 0x1810bccf0: mov rax, r15
    rax = v12716;

    // 0x1810bccfd: mov rcx, rsi
    rcx = v12301;

    // 0x1810bcd06: mov r10, r13
    r10 = v12145;

    // 0x1810bcd09: mov rdx, r15
    rdx = v12716;

    // 0x1810bcd0f: mov r13, r15
    r13 = v12716;

    // 0x1810bcd40: mov rdx, rdi
    rdx = v12854;

    // 0x1810bcd43: mov r10, rdi
    r10 = v12854;

    // 0x1810bcd4d: mov rcx, rdx
    rcx = v12874;

    // 0x1810bcd54: mov rsi, rdx
    rsi = v12874;

    // 0x1810bcd65: mov rdi, rsi
    rdi = v12910;

    // 0x1810bcd72: mov rdx, r10
    rdx = v12865;

    // 0x1810bcd75: mov r14, r10
    r14 = v12865;

    // 0x1810bcd7f: mov rcx, rdx
    rcx = v12929;

    // 0x1810bcd86: mov rsi, rdx
    rsi = v12929;

    // 0x1810bcd9a: mov r10, rdi
    r10 = v12914;

    // 0x1810bcdb4: mov rsi, r14
    rsi = v12920;

    // 0x1810bcdc5: mov rcx, rsi
    rcx = v13009;

    // 0x1810bcdcc: mov rdi, rsi
    rdi = v13009;

    // 0x1810bce06: mov rsi, r14
    rsi = v12920;

    // 0x1810bce10: mov rcx, rsi
    rcx = v13103;

    // 0x1810bce17: mov rdi, rsi
    rdi = v13103;

    // 0x1810bce49: or r12, r8
    r12 = v12720;

    // 0x1810bce4c: imul r11, r12
    r11 = v12681;

    // 0x1810bce5e: mov rax, qword ptr [rbp - 0x88]
    rax = v10689;

    // 0x1810bce68: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11339;

    // 0x1810bce6f: sub rcx, r9
    rcx = t258;

    // 0x1810bce72: sub rcx, r11
    rcx = t259;

    // 0x1810bce7f: add r10, rcx
    r10 = t260;

    // 0x1810bce82: imul r10, rbx
    r10 = v13243;

    // 0x1810bcea3: or r13, rcx
    r13 = v13259;

    // 0x1810bceca: mov r8, r15
    r8 = v12716;

    // 0x1810bcecd: xor r15, r14
    r15 = v13323;

    // 0x1810bced4: mov rcx, r15
    rcx = v13334;

    // 0x1810bcedb: mov rdi, r15
    rdi = v13334;

    // 0x1810bcee2: shr rdi, cl
    rdi = v13349;

    // 0x1810bcf03: mov r14, r8
    r14 = v13325;

    // 0x1810bcf06: xor r14, rbx
    r14 = v13384;

    // 0x1810bcf0d: mov rcx, r14
    rcx = v13395;

    // 0x1810bcf14: mov rax, r14
    rax = v13395;

    // 0x1810bcf32: mov r14, r8
    r14 = v13325;

    // 0x1810bcf39: xor r14, rbx
    r14 = v13442;

    // 0x1810bcf40: mov rcx, r14
    rcx = v13464;

    // 0x1810bcf47: mov r15, r14
    r15 = v13464;

    // 0x1810bcf86: imul rdi, r12
    rdi = v13542;

    // 0x1810bcf8c: or r14, rcx
    r14 = v13495;

    // 0x1810bcf9c: xor r8, r14
    r8 = v13570;

    // 0x1810bcfa3: mov rcx, r8
    rcx = v13579;

    // 0x1810bcfaa: mov r15, r8
    r15 = v13579;

    // 0x1810bcfcb: mov rax, qword ptr [rbp - 0x18]
    rax = v12674;

    // 0x1810bcfcf: lea rax, [r11 + rax]
    rax = t261;

    // 0x1810bcfe5: imul r9, rax
    r9 = v13365;

    // 0x1810bd00c: mov rbx, qword ptr [rcx + rax]
    rbx = v8346;

    // 0x1810bd010: mov rax, qword ptr [rbp - 0x10]
    rax = v12501;

    // 0x1810bd014: shl rax, 0x21
    rax = t262;

    // 0x1810bd018: add rax, qword ptr [rbp - 0x20]
    rax = t263;

    // 0x1810bd01c: mov r9, rax
    r9 = v13727;

    // 0x1810bd023: mov r13, rdx
    r13 = v13640;

    // 0x1810bd026: mov rax, rdx
    rax = v13640;

    // 0x1810bd036: mov r10, rbx
    r10 = v13716;

    // 0x1810bd03c: mov rcx, r10
    rcx = v13763;

    // 0x1810bd046: sub rdx, rbx
    rdx = v13640;

    // 0x1810bd050: mov rsi, rbx
    rsi = v13716;

    // 0x1810bd06d: or r13, rdx
    r13 = v13799;

    // 0x1810bd07a: mov rsi, r13
    rsi = v13869;

    // 0x1810bd07d: xor rsi, rdx
    rsi = v13876;

    // 0x1810bd084: mov rcx, rsi
    rcx = v13887;

    // 0x1810bd08b: mov rax, rsi
    rax = v13887;

    // 0x1810bd0a2: mov r8, r13
    r8 = v13869;

    // 0x1810bd0a5: xor r8, rdi
    r8 = v13923;

    // 0x1810bd0ac: mov rcx, r8
    rcx = v13934;

    // 0x1810bd0b3: mov r12, r8
    r12 = v13934;

    // 0x1810bd0e6: mov rdi, r13
    rdi = v13869;

    // 0x1810bd0e9: xor rdi, rax
    rdi = v13998;

    // 0x1810bd0f0: mov rcx, rdi
    rcx = v14009;

    // 0x1810bd0f7: mov r8, rdi
    r8 = v14009;

    // 0x1810bd11e: or rcx, rdx
    rcx = v13987;

    // 0x1810bd12e: mov rdi, r13
    rdi = v13869;

    // 0x1810bd131: xor rdi, rdx
    rdi = v14085;

    // 0x1810bd138: mov rcx, rdi
    rcx = v14096;

    // 0x1810bd13f: mov r8, rdi
    r8 = v14096;

    // 0x1810bd146: shr r8, cl
    r8 = v14111;

    // 0x1810bd172: mov rax, rcx
    rax = v14161;

    // 0x1810bd180: mov rcx, r15
    rcx = v14188;

    // 0x1810bd183: sub rcx, r9
    rcx = t264;

    // 0x1810bd186: imul rcx, rax
    rcx = v14192;

    // 0x1810bd198: mov r8, qword ptr [rbp - 0x58]
    r8 = v13325;

    // 0x1810bd19c: mov rax, r8
    rax = v14217;

    // 0x1810bd1a2: mov rcx, r8
    rcx = v14217;

    // 0x1810bd1b3: lea rdi, [r8 + rdx]
    rdi = v14237;

    // 0x1810bd1ce: mov r11, rbx
    r11 = v13716;

    // 0x1810bd1d8: mov rdx, r8
    rdx = v14217;

    // 0x1810bd1db: sub rdx, rbx
    rdx = v14304;

    // 0x1810bd1de: mov rdi, rdx
    rdi = v14306;

    // 0x1810bd1fc: add rdx, r10
    rdx = v14365;

    // 0x1810bd210: mov r10, r8
    r10 = v14217;

    // 0x1810bd219: mov rax, rbx
    rax = v13716;

    // 0x1810bd21c: sub rax, r8
    rax = v14431;

    // 0x1810bd24d: or rsi, rdi
    rsi = v14316;

    // 0x1810bd268: mov r14, rsi
    r14 = v14528;

    // 0x1810bd26b: xor r14, r11
    r14 = v14560;

    // 0x1810bd272: mov rcx, r14
    rcx = v14571;

    // 0x1810bd279: mov r10, r14
    r10 = v14571;

    // 0x1810bd297: mov r11, rsi
    r11 = v14528;

    // 0x1810bd29a: xor r11, rdx
    r11 = v14618;

    // 0x1810bd2a1: mov rcx, r11
    rcx = v14629;

    // 0x1810bd2a8: mov r14, r11
    r14 = v14629;

    // 0x1810bd2d3: mov rax, rsi
    rax = v14528;

    // 0x1810bd2d6: xor rax, r11
    rax = v14685;

    // 0x1810bd2dd: mov rcx, rax
    rcx = v14696;

    // 0x1810bd2e4: mov r14, rax
    r14 = v14696;

    // 0x1810bd30f: xor rsi, r11
    rsi = v14752;

    // 0x1810bd316: mov rcx, rsi
    rcx = v14761;

    // 0x1810bd31d: mov r14, rsi
    r14 = v14761;

    // 0x1810bd358: or rax, qword ptr [rbp - 0x18]
    rax = v14856;

    // 0x1810bd35c: imul rax, r15
    rax = v14280;

    // 0x1810bd36d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10900;

    // 0x1810bd371: xor rdi, rdx
    rdi = v14888;

    // 0x1810bd378: mov rcx, rdi
    rcx = v14899;

    // 0x1810bd37f: mov rsi, rdi
    rsi = v14899;

    // 0x1810bd394: mov r11, rsi
    r11 = v14939;

    // 0x1810bd3a1: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v11324;

    // 0x1810bd3a8: mov rsi, rbx
    rsi = v14950;

    // 0x1810bd3ab: xor rsi, rdx
    rsi = t265;

    // 0x1810bd3ae: imul rsi, rdx
    rsi = t266;

    // 0x1810bd3b2: mov rcx, rsi
    rcx = v14961;

    // 0x1810bd3b5: shr rcx, 0x3c
    rcx = t267;

    // 0x1810bd3b9: mov r8, rsi
    r8 = v14961;

    // 0x1810bd3bc: shr r8, 0x20
    r8 = t268;

    // 0x1810bd3c0: shr r8, cl
    r8 = t269;

    // 0x1810bd3c3: xor r8, rsi
    r8 = t270;

    // 0x1810bd3d0: mov r10, rbx
    r10 = v14950;

    // 0x1810bd3d3: xor r10, rsi
    r10 = t271;

    // 0x1810bd3d6: imul r10, rsi
    r10 = t272;

    // 0x1810bd3da: mov rcx, r10
    rcx = v15008;

    // 0x1810bd3dd: shr rcx, 0x3c
    rcx = t273;

    // 0x1810bd3e1: mov rdi, r10
    rdi = v15008;

    // 0x1810bd3e4: shr rdi, 0x20
    rdi = t274;

    // 0x1810bd3e8: shr rdi, cl
    rdi = t275;

    // 0x1810bd3eb: imul r8, rdx
    r8 = t276;

    // 0x1810bd3ef: xor rdi, r10
    rdi = t277;

    // 0x1810bd3f2: imul rdi, rsi
    rdi = t278;

    // 0x1810bd3f6: xor rdi, r8
    rdi = t279;

    // 0x1810bd403: mov rsi, rbx
    rsi = v14950;

    // 0x1810bd406: xor rsi, rdx
    rsi = t280;

    // 0x1810bd409: imul rsi, rdx
    rsi = t281;

    // 0x1810bd40d: mov rcx, rsi
    rcx = v15070;

    // 0x1810bd410: shr rcx, 0x3c
    rcx = t282;

    // 0x1810bd414: mov r10, rsi
    r10 = v15070;

    // 0x1810bd417: shr r10, 0x20
    r10 = t283;

    // 0x1810bd41b: shr r10, cl
    r10 = t284;

    // 0x1810bd428: xor rcx, rdi
    rcx = t285;

    // 0x1810bd42b: xor r10, rsi
    r10 = t286;

    // 0x1810bd42e: imul r10, rdx
    r10 = t287;

    // 0x1810bd432: xor r10, r8
    r10 = t288;

    // 0x1810bd43f: xor rsi, r10
    rsi = t289;

    // 0x1810bd442: mov r9, qword ptr [rbp - 0x10]
    r9 = v13727;

    // 0x1810bd446: sub rax, r9
    rax = t290;

    // 0x1810bd449: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14200;

    // 0x1810bd44d: sub rax, rdi
    rax = t291;

    // 0x1810bd450: imul rax, qword ptr [rbp - 0x28]
    rax = v15147;

    // 0x1810bd462: mov r14, r11
    r14 = v14946;

    // 0x1810bd473: or rsi, rcx
    rsi = t292;

    // 0x1810bd476: sete dl
    rdx = t293;

    // 0x1810bd483: mov r10, rbx
    r10 = v14950;

    // 0x1810bd486: xor r10, rsi
    r10 = t294;

    // 0x1810bd489: imul r10, rsi
    r10 = t295;

    // 0x1810bd48d: mov rcx, r10
    rcx = v15213;

    // 0x1810bd490: shr rcx, 0x3c
    rcx = t296;

    // 0x1810bd494: mov r11, r10
    r11 = v15213;

    // 0x1810bd497: shr r11, 0x20
    r11 = t297;

    // 0x1810bd49b: shr r11, cl
    r11 = t298;

    // 0x1810bd49e: xor r11, r10
    r11 = t299;

    // 0x1810bd4a1: imul r11, rsi
    r11 = t300;

    // 0x1810bd4a5: xor r11, r8
    r11 = t301;

    // 0x1810bd4b5: lea rcx, [rdi + r9]
    rcx = t302;

    // 0x1810bd4b9: mov rax, qword ptr [rax + rcx]
    rax = v8346;

    // 0x1810bd4c6: sete al
    rax = t303;

    // 0x1810bd4c9: and eax, edx
    rax = t304;

    // 0x1810bd4cb: mov r10, rax
    r10 = v15290;

    // 0x1810bd4dc: xor rbx, rax
    rbx = t305;

    // 0x1810bd4df: imul rbx, rax
    rbx = t306;

    // 0x1810bd4e3: mov rcx, rbx
    rcx = v15319;

    // 0x1810bd4e6: shr rcx, 0x3c
    rcx = t307;

    // 0x1810bd4ea: mov rsi, rbx
    rsi = v15319;

    // 0x1810bd4ed: shr rsi, 0x20
    rsi = t308;

    // 0x1810bd4f1: shr rsi, cl
    rsi = t309;

    // 0x1810bd4f4: xor rsi, rbx
    rsi = t310;

    // 0x1810bd4f7: imul rsi, rax
    rsi = t311;

    // 0x1810bd4fb: xor rsi, r8
    rsi = t312;

    // 0x1810bd505: mov rax, rsi
    rax = v15359;

    // 0x1810bd508: sub rax, r15
    rax = v15377;

    // 0x1810bd515: xor r13, rsi
    r13 = v15387;

    // 0x1810bd51c: mov rcx, r13
    rcx = v15396;

    // 0x1810bd523: mov r8, r13
    r8 = v15396;

    // 0x1810bd537: add rdx, rax
    rdx = t313;

    // 0x1810bd544: mov rsi, r8
    rsi = v15446;

    // 0x1810bd547: imul rdx, r10
    rdx = t314;

    // 0x1810bd54b: mov r8, r14
    r8 = v15169;

    // 0x1810bd54e: sub r8, r15
    r8 = v15459;

    // 0x1810bd551: mov r13, qword ptr [rbp - 0x88]
    r13 = v10689;

    // 0x1810bd568: mov r10, rsi
    r10 = v15490;

    // 0x1810bd572: mov rsi, r8
    rsi = v15461;

    // 0x1810bd575: sub rsi, rdx
    rsi = t315;

    // 0x1810bd582: mov rbx, qword ptr [rbp - 0x98]
    rbx = v12920;

    // 0x1810bd590: mov rcx, rbx
    rcx = v15528;

    // 0x1810bd597: mov r11, rbx
    r11 = v15528;

    // 0x1810bd5ab: add r14, rsi
    r14 = t316;

    // 0x1810bd5bc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11285;

    // 0x1810bd5c3: add rcx, r15
    rcx = v15585;

    // 0x1810bd5c6: add rcx, rdx
    rcx = t317;

    // 0x1810bd5cd: add r14, r10
    r14 = t318;

    // 0x1810bd5dc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11211;

    // 0x1810bd5e0: mov rax, qword ptr [rbp - 0x38]
    rax = v14161;

    // 0x1810bd5ee: add rdx, r14
    rdx = v15455;

    // 0x1810bd5f1: sub r8, rdx
    r8 = t319;

    // 0x1810bd601: add rax, r8
    rax = t320;

    // 0x1810bd60e: mov r12, qword ptr [rbp - 0x78]
    r12 = v11378;

    // 0x1810bd612: mov r10, r12
    r10 = v15701;

    // 0x1810bd61c: mov rcx, r10
    rcx = v15712;

    // 0x1810bd623: mov r8, r10
    r8 = v15712;

    // 0x1810bd63a: mov rbx, r12
    rbx = v15701;

    // 0x1810bd644: mov rcx, rbx
    rcx = v15759;

    // 0x1810bd64b: mov r10, rbx
    r10 = v15759;

    // 0x1810bd66d: mov rbx, r12
    rbx = v15701;

    // 0x1810bd677: mov rcx, rbx
    rcx = v15821;

    // 0x1810bd67e: mov r9, rbx
    r9 = v15821;

    // 0x1810bd6b0: mov rbx, r12
    rbx = v15701;

    // 0x1810bd6ba: mov rcx, rbx
    rcx = v15899;

    // 0x1810bd6c1: mov r11, rbx
    r11 = v15899;

    // 0x1810bd6d8: mov r9, rcx
    r9 = v15930;

    // 0x1810bd700: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13164;

    // 0x1810bd70e: mov r10, qword ptr [rbp - 0x28]
    r10 = v10841;

    // 0x1810bd718: mov rcx, r9
    rcx = v15937;

    // 0x1810bd724: add rdx, r15
    rdx = v15665;

    // 0x1810bd731: sub rdi, rdx
    rdi = t321;

    // 0x1810bd734: sub rdi, rax
    rdi = v16051;

    // 0x1810bd73d: mov rcx, r10
    rcx = v16012;

    // 0x1810bd746: mov r13, qword ptr [rbp - 0x18]
    r13 = v13646;

    // 0x1810bd757: mov r15, qword ptr [rbp - 0x58]
    r15 = v13325;

    // 0x1810bd75b: mov r10, r15
    r10 = v16107;

    // 0x1810bd75e: xor r10, r9
    r10 = v16105;

    // 0x1810bd765: mov rcx, r10
    rcx = v16118;

    // 0x1810bd76c: mov r11, r10
    r11 = v16118;

    // 0x1810bd784: sub r11, rdx
    r11 = t322;

    // 0x1810bd78f: mov rcx, rsi
    rcx = v16078;

    // 0x1810bd799: imul rdi, rcx
    rdi = v16059;

    // 0x1810bd79d: sub r11, rax
    r11 = v16165;

    // 0x1810bd7a0: sub r11, rdi
    r11 = t323;

    // 0x1810bd7ad: add rcx, r11
    rcx = t324;

    // 0x1810bd7b0: add r14, qword ptr [rbp - 0x48]
    r14 = v15595;

    // 0x1810bd7b4: add r14, rax
    r14 = v16236;

    // 0x1810bd7b7: add r14, rdi
    r14 = t325;

    // 0x1810bd7ba: imul rcx, r13
    rcx = v16228;

    // 0x1810bd7be: add r14, rcx
    r14 = t326;

    // 0x1810bd7cf: mov rsi, r15
    rsi = v16107;

    // 0x1810bd7d2: xor rsi, rax
    rsi = v16283;

    // 0x1810bd7d9: mov rcx, rsi
    rcx = v16294;

    // 0x1810bd7e0: mov rdx, rsi
    rdx = v16294;

    // 0x1810bd7f4: mov r8, r15
    r8 = v16107;

    // 0x1810bd7f7: xor r8, rdi
    r8 = v16323;

    // 0x1810bd7fe: mov rcx, r8
    rcx = v16334;

    // 0x1810bd805: mov r15, r8
    r15 = v16334;

    // 0x1810bd83a: mov rax, qword ptr [rbp - 0x60]
    rax = v11339;

    // 0x1810bd83e: mov rdx, rax
    rdx = v16411;

    // 0x1810bd86d: mov rax, qword ptr [rbp - 0xb8]
    rax = v11256;

    // 0x1810bd874: sub rsi, rax
    rsi = t327;

    // 0x1810bd877: add rsi, rcx
    rsi = t328;

    // 0x1810bd87a: imul rsi, r13
    rsi = v16491;

    // 0x1810bd882: add rsi, rax
    rsi = t329;

    // 0x1810bd88c: mov rax, qword ptr [rbp - 0x140]
    rax = v12718;

    // 0x1810bd893: mov rcx, rax
    rcx = v16533;

    // 0x1810bd8a1: or rcx, qword ptr [rbp - 0x10]
    rcx = t330;

    // 0x1810bd8a8: mov edx, ecx
    rdx = t331;

    // 0x1810bd8aa: and edx, esi
    rdx = t332;

    // 0x1810bd8ac: mov rax, qword ptr [rbp - 0xc0]
    rax = v11298;

    // 0x1810bd8b3: mov r11, qword ptr [rbp - 0xb0]
    r11 = v12305;

    // 0x1810bd8ba: sub rax, r11
    rax = t333;

    // 0x1810bd8bd: mov r14, qword ptr [rbp - 0x40]
    r14 = v15990;

    // 0x1810bd8c1: or edx, r14d
    rdx = t332;

    // 0x1810bd8c4: imul rdx, rax
    rdx = t334;

    // 0x1810bd8c8: mov r12, qword ptr [rbp - 0x20]
    r12 = v15272;

    // 0x1810bd8d4: mov r8, rdi
    r8 = v16607;

    // 0x1810bd8d7: or r8, rsi
    r8 = v16609;

    // 0x1810bd8dd: add r8, rdi
    r8 = v16620;

    // 0x1810bd8e7: add rdi, rsi
    rdi = v16609;

    // 0x1810bd8ff: mov rdi, r8
    rdi = v16636;

    // 0x1810bd905: mov r8, r11
    r8 = v16582;

    // 0x1810bd908: add r8, rdx
    r8 = t335;

    // 0x1810bd90b: sub rdi, r8
    rdi = t336;

    // 0x1810bd90e: add rdi, r9
    rdi = v16711;

    // 0x1810bd911: imul rdi, qword ptr [rbp - 0x78]
    rdi = v16719;

    // 0x1810bd916: mov rbx, rdi
    rbx = v16727;

    // 0x1810bd91c: mov r9, rdi
    r9 = v16733;

    // 0x1810bd91f: or r9, rsi
    r9 = v16609;

    // 0x1810bd925: add r9, rdi
    r9 = v16744;

    // 0x1810bd92f: add rdi, rsi
    rdi = v16609;

    // 0x1810bd94a: sub r9, r8
    r9 = t336;

    // 0x1810bd94d: add r9, r11
    r9 = v16823;

    // 0x1810bd950: add rdx, rbx
    rdx = t337;

    // 0x1810bd953: sub rax, rdx
    rax = t338;

    // 0x1810bd956: sub r9, rbx
    r9 = t339;

    // 0x1810bd959: add rbx, r8
    rbx = t340;

    // 0x1810bd95c: imul r9, qword ptr [rbp - 0x70]
    r9 = v16855;

    // 0x1810bd961: sub rax, r9
    rax = t341;

    // 0x1810bd964: add rbx, r9
    rbx = t342;

    // 0x1810bd967: imul rax, r13
    rax = v16875;

    // 0x1810bd96b: add rbx, rax
    rbx = t343;

    // 0x1810bd97f: imul r13, qword ptr [rbp - 0x30]
    r13 = t344;

    // 0x1810bd984: mov r8, qword ptr [rbp - 0xc8]
    r8 = v11311;

    // 0x1810bd98b: sub r8, r12
    r8 = v16920;

    // 0x1810bd98e: imul rcx, r8
    rcx = t345;

    // 0x1810bd992: lea r9, [rcx + r12]
    r9 = v16930;

    // 0x1810bd996: sub r13, r9
    r13 = t346;

    // 0x1810bd999: mov r11, qword ptr [rbp - 0x38]
    r11 = v15643;

    // 0x1810bd9a1: add rcx, r13
    rcx = v16930;

    // 0x1810bd9a4: sub r8, rcx
    r8 = t347;

    // 0x1810bd9b1: mov rax, qword ptr [rbp - 0x80]
    rax = v13640;

    // 0x1810bd9b5: mov rdi, rax
    rdi = v16968;

    // 0x1810bd9bb: add rdi, rdi
    rdi = v16972;

    // 0x1810bd9be: lea rsi, [rax + rcx]
    rsi = v16966;

    // 0x1810bd9c2: mov r12, rsi
    r12 = v16987;

    // 0x1810bd9c5: sub rsi, rdi
    rsi = v16987;

    // 0x1810bd9cc: mov r10, rax
    r10 = v16968;

    // 0x1810bd9e3: mov rdx, rax
    rdx = v16968;

    // 0x1810bd9f1: mov rdi, rax
    rdi = v16968;

    // 0x1810bd9f4: mov r10, rax
    r10 = v16968;

    // 0x1810bda29: sub rsi, r9
    rsi = t348;

    // 0x1810bda2c: add rsi, rcx
    rsi = t349;

    // 0x1810bda49: sub rsi, r8
    rsi = v17161;

    // 0x1810bda4c: sub rsi, r13
    rsi = v17188;

    // 0x1810bda4f: imul rsi, qword ptr [rbp - 0x28]
    rsi = v17196;

    // 0x1810bda54: mov rax, rcx
    rax = v17180;

    // 0x1810bda5a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11339;

    // 0x1810bda64: mov r12, rbx
    r12 = v17005;

    // 0x1810bda78: sub rdi, r9
    rdi = t350;

    // 0x1810bda7b: add rdi, rcx
    rdi = t351;

    // 0x1810bda7e: sub rdi, r8
    rdi = v17274;

    // 0x1810bda81: sub rdi, r13
    rdi = v17282;

    // 0x1810bda84: add r13, r9
    r13 = v16934;

    // 0x1810bda87: add r13, r8
    r13 = v17298;

    // 0x1810bda8a: sub rdi, rsi
    rdi = t352;

    // 0x1810bda8d: add r13, rsi
    r13 = t353;

    // 0x1810bda90: imul rdi, qword ptr [rbp - 0x18]
    rdi = v17314;

    // 0x1810bda95: add r13, rdi
    r13 = t354;

    // 0x1810bda98: mov rcx, r10
    rcx = v17054;

    // 0x1810bda9b: mov r9, r10
    r9 = v17054;

    // 0x1810bda9e: mov rax, qword ptr [rbp - 0xe8]
    rax = v11324;

    // 0x1810bdaa5: sub rcx, rax
    rcx = t355;

    // 0x1810bdaad: add rax, rcx
    rax = v17346;

    // 0x1810bdab0: mov rdi, qword ptr [rbp - 0x148]
    rdi = v12301;

    // 0x1810bdab7: sub rdi, rax
    rdi = t356;

    // 0x1810bdaba: mov rsi, rax
    rsi = v17360;

    // 0x1810bdabd: mov rbx, rdi
    rbx = v17370;

    // 0x1810bdac0: imul rbx, qword ptr [rbp - 0x10]
    rbx = t357;

    // 0x1810bdac5: add rcx, rbx
    rcx = v17382;

    // 0x1810bdac8: neg rcx
    rcx = t358;

    // 0x1810bdacf: sub rdi, rbx
    rdi = t359;

    // 0x1810bdad2: sub rdi, rcx
    rdi = v17406;

    // 0x1810bdad9: mov r8, rdi
    r8 = v17422;

    // 0x1810bdadc: mov rdx, qword ptr [rbp - 0x110]
    rdx = v14433;

    // 0x1810bdaea: mov r10, r12
    r10 = v17234;

    // 0x1810bdaed: mov r12, qword ptr [rbp - 0x120]
    r12 = v14452;

    // 0x1810bdaf7: mov rdi, qword ptr [rbp - 0x118]
    rdi = v14502;

    // 0x1810bdb03: add rbx, rsi
    rbx = t360;

    // 0x1810bdb0a: sub rdx, rbx
    rdx = t361;

    // 0x1810bdb0d: add rdx, rax
    rdx = v17484;

    // 0x1810bdb10: mov rax, rdi
    rax = v17457;

    // 0x1810bdb17: sub r12, rbx
    r12 = t362;

    // 0x1810bdb1a: add r12, rax
    r12 = v17509;

    // 0x1810bdb37: mov rdi, rsi
    rdi = v17536;

    // 0x1810bdb3d: add rdi, rdi
    rdi = v17546;

    // 0x1810bdb40: lea rax, [rsi + r9]
    rax = v17536;

    // 0x1810bdb44: mov r14, rax
    r14 = v17561;

    // 0x1810bdb47: sub rax, rdi
    rax = v17561;

    // 0x1810bdb4a: mov rdi, rsi
    rdi = v17536;

    // 0x1810bdb57: sub rdx, r8
    rdx = v17492;

    // 0x1810bdb5a: sub rdx, rcx
    rdx = v17589;

    // 0x1810bdb5d: imul rdx, qword ptr [rbp - 0x78]
    rdx = v17597;

    // 0x1810bdb62: mov r9, r12
    r9 = v17517;

    // 0x1810bdb65: sub r9, r8
    r9 = v17609;

    // 0x1810bdb68: sub r9, rcx
    r9 = v17611;

    // 0x1810bdb6b: sub r9, rdx
    r9 = t363;

    // 0x1810bdb6e: imul r9, qword ptr [rbp - 0x70]
    r9 = v17627;

    // 0x1810bdb93: mov rax, rdi
    rax = v17699;

    // 0x1810bdb96: sub rax, rbx
    rax = t364;

    // 0x1810bdb99: sub rax, r8
    rax = v17708;

    // 0x1810bdb9c: sub rax, rcx
    rax = v17716;

    // 0x1810bdb9f: add rbx, rcx
    rbx = v17469;

    // 0x1810bdba2: add rbx, r8
    rbx = v17732;

    // 0x1810bdba5: sub rax, rdx
    rax = t365;

    // 0x1810bdba8: add rbx, rdx
    rbx = t366;

    // 0x1810bdbab: sub rax, r9
    rax = t367;

    // 0x1810bdbae: add rbx, r9
    rbx = t368;

    // 0x1810bdbb1: mov r8, qword ptr [rbp - 0x18]
    r8 = v16098;

    // 0x1810bdbb5: imul rax, r8
    rax = v17764;

    // 0x1810bdbb9: add rbx, rax
    rbx = t369;

    // 0x1810bdbc6: mov r12, qword ptr [rbp - 0x88]
    r12 = v10689;

    // 0x1810bdbd0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v11740;

    // 0x1810bdbd7: sub rax, rsi
    rax = t370;

    // 0x1810bdbe4: add rcx, rax
    rcx = t371;

    // 0x1810bdbf4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16188;

    // 0x1810bdbf8: imul rcx, rdx
    rcx = v17817;

    // 0x1810bdbfc: sub rax, rsi
    rax = t372;

    // 0x1810bdbff: lea r9, [rcx + rsi]
    r9 = t373;

    // 0x1810bdc03: sub rax, rcx
    rax = t374;

    // 0x1810bdc10: add rsi, rax
    rsi = t375;

    // 0x1810bdc13: imul rsi, r8
    rsi = v17860;

    // 0x1810bdc17: add rsi, r9
    rsi = t376;

    // 0x1810bdc1a: mov r15, qword ptr [rbp - 0xd0]
    r15 = v12224;

    // 0x1810bdc21: shl r15, 0x32
    r15 = t377;

    // 0x1810bdc25: add r15, qword ptr [rbp - 0xf0]
    r15 = t378;

    // 0x1810bdc36: imul rax, r15
    rax = t379;

    // 0x1810bdc44: imul rcx, r15
    rcx = t380;

    // 0x1810bdc52: imul r11, r15
    r11 = t381;

    // 0x1810bdc60: imul r14, r15
    r14 = t382;

    // 0x1810bdc6e: imul r9, r15
    r9 = t383;

    // 0x1810bdc85: add r10, rax
    r10 = v17899;

    // 0x1810bdc96: add rcx, rax
    rcx = v17905;

    // 0x1810bdc99: imul rcx, qword ptr [rbp - 0x10]
    rcx = t384;

    // 0x1810bdc9e: add r10, rcx
    r10 = t385;

    // 0x1810bdca1: sub rax, rcx
    rax = t386;

    // 0x1810bdca4: add r11, rax
    r11 = t387;

    // 0x1810bdca7: add r14, rax
    r14 = t388;

    // 0x1810bdcaa: add r9, rax
    r9 = t389;

    // 0x1810bdcad: add r9, qword ptr [rbp - 0x80]
    r9 = v17995;

    // 0x1810bdcb6: add r10, r11
    r10 = v17963;

    // 0x1810bdcb9: sub r14, r11
    r14 = v17987;

    // 0x1810bdcbc: sub r9, r11
    r9 = v18003;

    // 0x1810bdcc4: add r10, r14
    r10 = v18015;

    // 0x1810bdcc7: sub r9, r14
    r9 = v18031;

    // 0x1810bdcca: mov rax, rdx
    rax = v17834;

    // 0x1810bdccd: mov r14, r8
    r14 = v17780;

    // 0x1810bdcd7: imul r9, rax
    r9 = v18051;

    // 0x1810bdcdb: add r9, r10
    r9 = t390;

    // 0x1810bdcde: mov r8, r12
    r8 = v17796;

    // 0x1810bdcea: mov r11, qword ptr [rbp - 0x20]
    r11 = v15272;

    // 0x1810bdcf1: mov r10, qword ptr [rbp - 0x158]
    r10 = v11352;

    // 0x1810bdcf8: sub r11, r10
    r11 = t391;

    // 0x1810bdcfb: imul r11, qword ptr [rbp - 0x78]
    r11 = v18123;

    // 0x1810bdd00: add r11, r10
    r11 = t392;

    // 0x1810bdd03: mov r15, qword ptr [rbp - 0x58]
    r15 = v13325;

    // 0x1810bdd07: mov r10, r15
    r10 = v18143;

    // 0x1810bdd0d: sub r10, r11
    r10 = t393;

    // 0x1810bdd10: imul r10, qword ptr [rbp - 0x70]
    r10 = v18154;

    // 0x1810bdd15: mov rcx, r15
    rcx = v18143;

    // 0x1810bdd18: sub rcx, r11
    rcx = t393;

    // 0x1810bdd1b: add r11, r10
    r11 = t394;

    // 0x1810bdd1e: sub rcx, r10
    rcx = t395;

    // 0x1810bdd21: mov rax, r14
    rax = v18061;

    // 0x1810bdd24: imul rcx, r14
    rcx = v18184;

    // 0x1810bdd28: add rcx, r11
    rcx = t396;

    // 0x1810bdd2b: mov r11, rdx
    r11 = v17834;

    // 0x1810bdd2e: mov r10, qword ptr [rbp - 0x160]
    r10 = v11365;

    // 0x1810bdd35: imul r11, r10
    r11 = v18208;

    // 0x1810bdd43: imul r14, r11
    r14 = t397;

    // 0x1810bdd47: add r14, r10
    r14 = t398;

    // 0x1810bdd4a: sub rdi, r10
    rdi = t399;

    // 0x1810bdd57: imul r10, r11
    r10 = t400;

    // 0x1810bdd5b: add r10, rdi
    r10 = t401;

    // 0x1810bdd5e: imul r10, rax
    r10 = v18242;

    // 0x1810bdd62: add r10, r14
    r10 = t402;

    // 0x1810bdd65: mov rdi, qword ptr [rbp - 0x168]
    rdi = v11391;

    // 0x1810bdd77: mov r11, rdi
    r11 = v18272;

    // 0x1810bdd87: mov rdx, qword ptr [rbp - 0x100]
    rdx = v15970;

    // 0x1810bdd95: mov r11, r12
    r11 = v17796;

    // 0x1810bdd9b: mov r14b, byte ptr [rbp - 4]
    r14 = t403;

    // 0x1810bdda9: mov r12, qword ptr [rbp - 0x170]
    r12 = v10626;

    // 0x1810bddb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16264;

    // 0x1810bddb8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v16514;

    // 0x1810bddc4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v16895;

    // 0x1810bddfd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14856;

    // 0x1810bde03: setne cl
    rcx = t404;

    // 0x1810bde13: mov r13, rax
    r13 = v18192;

    // 0x1810bde16: imul rcx, rdi
    rcx = v18284;

    // 0x1810bde29: mov r8, qword ptr [rbp - 0x178]
    r8 = v10663;

    // 0x1810bde30: mov r11, r15
    r11 = v18143;

    // 0x1810bde33: sub r11, r8
    r11 = v18491;

    // 0x1810bde40: lea rcx, [r11 + rdx]
    rcx = v18501;

    // 0x1810bde44: mov r10, qword ptr [rbp - 0x68]
    r10 = v11211;

    // 0x1810bde5a: sub rsi, rcx
    rsi = v18513;

    // 0x1810bde5d: lea rdi, [rsi + rdx]
    rdi = v18501;

    // 0x1810bde61: mov r9, rsi
    r9 = v18517;

    // 0x1810bde64: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15290;

    // 0x1810bde68: imul rdi, rbx
    rdi = t405;

    // 0x1810bde6c: sub rdx, rdi
    rdx = t406;

    // 0x1810bde6f: mov rsi, rdx
    rsi = v18535;

    // 0x1810bde72: add rdx, r9
    rdx = v18535;

    // 0x1810bde75: sub rsi, rcx
    rsi = v18543;

    // 0x1810bde78: add r11, rsi
    r11 = v18553;

    // 0x1810bde7b: mov r14, qword ptr [rbp - 0x38]
    r14 = v15643;

    // 0x1810bde83: sub rdx, r11
    rdx = v18545;

    // 0x1810bde86: mov r15, qword ptr [rbp - 0x40]
    r15 = v15990;

    // 0x1810bde8e: sub rsi, r11
    rsi = v18553;

    // 0x1810bde91: sub rsi, rdx
    rsi = v18589;

    // 0x1810bde94: imul rsi, qword ptr [rbp - 0x30]
    rsi = v18597;

    // 0x1810bde99: add rcx, r8
    rcx = v18489;

    // 0x1810bde9c: add rcx, rdi
    rcx = v18531;

    // 0x1810bde9f: add rcx, r11
    rcx = v18617;

    // 0x1810bdea2: add rcx, rdx
    rcx = v18625;

    // 0x1810bdeaf: add rax, rcx
    rax = t407;

    // 0x1810bdeb2: add rax, rsi
    rax = t408;

    // 0x1810bdec7: mov r11, qword ptr [rbp - 0x128]
    r11 = v14946;

    // 0x1810bded5: mov r9, qword ptr [rbp - 0xf8]
    r9 = v11285;

    // 0x1810bdedc: mov rax, r9
    rax = v18686;

    // 0x1810bdee2: mov rdx, rax
    rdx = v18690;

    // 0x1810bdee5: sub rdx, rcx
    rdx = v18698;

    // 0x1810bdef5: imul rsi, rbx
    rsi = t409;

    // 0x1810bdef9: sub rdx, rsi
    rdx = t410;

    // 0x1810bdf06: add rdi, rdx
    rdi = t411;

    // 0x1810bdf0d: sub rdx, rdi
    rdx = v18722;

    // 0x1810bdf1a: add r8, rdx
    r8 = t412;

    // 0x1810bdf1d: add rcx, r9
    rcx = v18686;

    // 0x1810bdf20: add rcx, rsi
    rcx = t413;

    // 0x1810bdf23: add rcx, rdi
    rcx = v18770;

    // 0x1810bdf30: add rdx, rcx
    rdx = t414;

    // 0x1810bdf37: add rdx, r8
    rdx = v18788;

    // 0x1810bdf42: mov rsi, qword ptr [rbp - 0x138]
    rsi = v15359;

    // 0x1810bdf49: sub rax, rsi
    rax = t415;

    // 0x1810bdf56: add rcx, rax
    rcx = t416;

    // 0x1810bdf5d: sub rax, rcx
    rax = v18821;

    // 0x1810bdf6a: add rdx, rax
    rdx = t417;

    // 0x1810bdf6d: mov rax, rsi
    rax = v18819;

    // 0x1810bdf70: add rax, r9
    rax = t418;

    // 0x1810bdf73: add rax, rcx
    rax = v18863;

    // 0x1810bdf76: mov rcx, rax
    rcx = v18871;

    // 0x1810bdf83: add rax, rcx
    rax = t419;

    // 0x1810bdf8a: add rax, rdx
    rax = v18883;

    // 0x1810bdf95: mov rdx, qword ptr [rbp - 0x130]
    rdx = v15490;

    // 0x1810bdf9c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v15624;

    // 0x1810bdfb3: mov rcx, r11
    rcx = v18672;

    // 0x1810bdfbc: mov rdx, rcx
    rdx = v18946;

    // 0x1810bdfd0: add rcx, rax
    rcx = v18958;

    // 0x1810bdff3: add rax, rcx
    rax = v18995;

    // 0x1810bdff6: imul rax, rbx
    rax = t420;

    // 0x1810bdffa: sub rcx, rax
    rcx = t421;

    // 0x1810be007: add rdx, rcx
    rdx = t422;

    // 0x1810be00e: sub rcx, rdx
    rcx = v19009;

    // 0x1810be01b: add rsi, rcx
    rsi = t423;

    // 0x1810be022: sub rcx, rsi
    rcx = v19031;

    // 0x1810be02f: add rdi, rcx
    rdi = t424;

    // 0x1810be032: imul rdi, qword ptr [rbp - 0x28]
    rdi = v19063;

    // 0x1810be037: sub rcx, rdi
    rcx = t425;

    // 0x1810be044: add r8, rcx
    r8 = t426;

    // 0x1810be047: imul r8, r13
    r8 = v19085;

    // 0x1810be04b: add rax, qword ptr [rbp - 0x180]
    rax = t427;

    // 0x1810be052: add rax, rdx
    rax = v19097;

    // 0x1810be055: add rax, rsi
    rax = v19105;

    // 0x1810be058: add rax, rdi
    rax = t428;

    // 0x1810be05b: add rax, r8
    rax = t429;

    // 0x1810be068: add rcx, rax
    rcx = t430;

    // 0x1810be06b: add rcx, qword ptr [rbp - 0x48]
    rcx = t431;

    // 0x1810be076: pop rbp
    rbp = v10636;

    // 0x1803c07a6: mov rsp, r12
    rsp = v18321;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18336;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18349;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17334;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17786;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v17872;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18085;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v18198;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v18254;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18470;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9759;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18651;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v19195;

    // 0x18006d796: mov r8, rdx
    r8 = v19197;

    // 0x18006d799: imul r8, rax
    r8 = t432;

    // 0x18006d79d: mov r15, r8
    r15 = v19359;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t433;

    // 0x18006d7a4: mov rcx, r8
    rcx = v19359;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t434;

    // 0x18006d7ab: shr r15, cl
    r15 = t435;

    // 0x18006d7ae: xor r15, r8
    r15 = t436;

    // 0x18006d7b1: imul r15, rax
    r15 = t437;

    // 0x18006d7b5: xor r15, rdx
    r15 = t438;

    // 0x18006d7d3: imul rax, r15
    rax = t439;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t440;

    // 0x18006d7e4: xor rdi, rax
    rdi = t441;

    // 0x18006d7f1: imul rax, r15
    rax = t442;

    // 0x18006d7ff: xor rbx, rax
    rbx = t443;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t444;

    // 0x18006d855: sub rax, r15
    rax = t445;

    // 0x18006d858: mov rcx, rdi
    rcx = v19438;

    // 0x18006d85b: mov rdx, rbx
    rdx = v19453;

    // 0x18006d862: pop rbx
    rbx = v19215;

    // 0x18006d863: pop rdi
    rdi = v19181;

    // 0x18006d864: pop rsi
    rsi = v19223;

    // 0x18006d865: pop r12
    r12 = v19217;

    // 0x18006d867: pop r13
    r13 = v19227;

    // 0x18006d869: pop r14
    r14 = v19207;

    // 0x18006d86b: pop r15
    r15 = v19203;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t446;
    *(uint8_t*)0x7fff001fee4e = t447;
    *(uint8_t*)0x7fff001fee4d = t448;
    *(uint8_t*)0x7fff001fee4c = t449;
    *(uint8_t*)0x7fff001fee4b = t450;
    *(uint8_t*)0x7fff001fee4a = t451;
    *(uint8_t*)0x7fff001fee49 = t452;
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
    *(uint8_t*)0x7fff001fee7f = t453;
    *(uint8_t*)0x7fff001fee7e = t454;
    *(uint8_t*)0x7fff001fee7d = t455;
    *(uint8_t*)0x7fff001fee7c = t456;
    *(uint8_t*)0x7fff001fee7b = t457;
    *(uint8_t*)0x7fff001fee7a = t458;
    *(uint8_t*)0x7fff001fee79 = t459;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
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
    *(uint8_t*)0x7fff001feebf = t467;
    *(uint8_t*)0x7fff001feebe = t468;
    *(uint8_t*)0x7fff001feebd = t469;
    *(uint8_t*)0x7fff001feebc = t470;
    *(uint8_t*)0x7fff001feebb = t471;
    *(uint8_t*)0x7fff001feeba = t472;
    *(uint8_t*)0x7fff001feeb9 = t473;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t474;
    *(uint8_t*)0x7fff001feec6 = t475;
    *(uint8_t*)0x7fff001feec5 = t476;
    *(uint8_t*)0x7fff001feec4 = t477;
    *(uint8_t*)0x7fff001feec3 = t478;
    *(uint8_t*)0x7fff001feec2 = t479;
    *(uint8_t*)0x7fff001feec1 = t480;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t481;
    *(uint8_t*)0x7fff001feee6 = t482;
    *(uint8_t*)0x7fff001feee5 = t483;
    *(uint8_t*)0x7fff001feee4 = t484;
    *(uint8_t*)0x7fff001feee3 = t485;
    *(uint8_t*)0x7fff001feee2 = t486;
    *(uint8_t*)0x7fff001feee1 = t487;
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
    *(uint8_t*)0x7fff001feeff = t488;
    *(uint8_t*)0x7fff001feefe = t489;
    *(uint8_t*)0x7fff001feefd = t490;
    *(uint8_t*)0x7fff001feefc = t491;
    *(uint8_t*)0x7fff001feefb = t492;
    *(uint8_t*)0x7fff001feefa = t493;
    *(uint8_t*)0x7fff001feef9 = t494;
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
    *(uint8_t*)0x7fff001fef0f = t495;
    *(uint8_t*)0x7fff001fef0e = t496;
    *(uint8_t*)0x7fff001fef0d = t497;
    *(uint8_t*)0x7fff001fef0c = t498;
    *(uint8_t*)0x7fff001fef0b = t499;
    *(uint8_t*)0x7fff001fef0a = t500;
    *(uint8_t*)0x7fff001fef09 = t501;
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
    *(uint8_t*)0x7fff001fef37 = t502;
    *(uint8_t*)0x7fff001fef36 = t503;
    *(uint8_t*)0x7fff001fef35 = t504;
    *(uint8_t*)0x7fff001fef34 = t505;
    *(uint8_t*)0x7fff001fef33 = t506;
    *(uint8_t*)0x7fff001fef32 = t507;
    *(uint8_t*)0x7fff001fef31 = t508;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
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
    *(uint8_t*)0x7fff001fef7f = t516;
    *(uint8_t*)0x7fff001fef7e = t517;
    *(uint8_t*)0x7fff001fef7d = t518;
    *(uint8_t*)0x7fff001fef7c = t519;
    *(uint8_t*)0x7fff001fef7b = t520;
    *(uint8_t*)0x7fff001fef7a = t521;
    *(uint8_t*)0x7fff001fef79 = t522;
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
    *(uint8_t*)0x7fff001fefbf = t523;
    *(uint8_t*)0x7fff001fefbe = t524;
    *(uint8_t*)0x7fff001fefbd = t525;
    *(uint8_t*)0x7fff001fefbc = t526;
    *(uint8_t*)0x7fff001fefbb = t527;
    *(uint8_t*)0x7fff001fefba = t528;
    *(uint8_t*)0x7fff001fefb9 = t529;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cf648: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812cac3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812cac4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a37137: push rbp
    *(uint8_t*)0x7fff001fee37 = t523;
    *(uint8_t*)0x7fff001fee36 = t524;
    *(uint8_t*)0x7fff001fee35 = t525;
    *(uint8_t*)0x7fff001fee34 = t526;
    *(uint8_t*)0x7fff001fee33 = t527;
    *(uint8_t*)0x7fff001fee32 = t528;
    *(uint8_t*)0x7fff001fee31 = t529;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a37146: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x180a37152: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t530;
    *(uint8_t*)0x7fff001fedbe = t531;
    *(uint8_t*)0x7fff001fedbd = t532;
    *(uint8_t*)0x7fff001fedbc = t533;
    *(uint8_t*)0x7fff001fedbb = t534;
    *(uint8_t*)0x7fff001fedba = t535;
    *(uint8_t*)0x7fff001fedb9 = t536;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x180a3715b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t537;
    *(uint8_t*)0x7fff001fed6e = t538;
    *(uint8_t*)0x7fff001fed6d = t539;
    *(uint8_t*)0x7fff001fed6c = t540;
    *(uint8_t*)0x7fff001fed6b = t541;
    *(uint8_t*)0x7fff001fed6a = t542;
    *(uint8_t*)0x7fff001fed69 = t543;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x180a37167: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2831;

    // 0x180a3718f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe9bc4206556ff45c;

    // 0x180a371b3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2882;

    // 0x180a371cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t544;
    *(uint8_t*)0x7fff001fedae = t545;
    *(uint8_t*)0x7fff001fedad = t546;
    *(uint8_t*)0x7fff001fedac = t547;
    *(uint8_t*)0x7fff001fedab = t548;
    *(uint8_t*)0x7fff001fedaa = t549;
    *(uint8_t*)0x7fff001feda9 = t550;
    *(uint64_t*)0x7fff001feda8 = v2923;

    // 0x180a371e8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t551;
    *(uint8_t*)0x7fff001fed76 = t552;
    *(uint8_t*)0x7fff001fed75 = t553;
    *(uint8_t*)0x7fff001fed74 = t554;
    *(uint8_t*)0x7fff001fed73 = t555;
    *(uint8_t*)0x7fff001fed72 = t556;
    *(uint8_t*)0x7fff001fed71 = t557;
    *(uint64_t*)0x7fff001fed70 = v2958;

    // 0x180a371f7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t558;
    *(uint8_t*)0x7fff001feda6 = t559;
    *(uint8_t*)0x7fff001feda5 = t560;
    *(uint8_t*)0x7fff001feda4 = t561;
    *(uint8_t*)0x7fff001feda3 = t562;
    *(uint8_t*)0x7fff001feda2 = t563;
    *(uint8_t*)0x7fff001feda1 = t564;
    *(uint64_t*)0x7fff001feda0 = v2971;

    // 0x180a37206: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t565;
    *(uint8_t*)0x7fff001fed7e = t566;
    *(uint8_t*)0x7fff001fed7d = t567;
    *(uint8_t*)0x7fff001fed7c = t568;
    *(uint8_t*)0x7fff001fed7b = t569;
    *(uint8_t*)0x7fff001fed7a = t570;
    *(uint8_t*)0x7fff001fed79 = t571;
    *(uint64_t*)0x7fff001fed78 = v2984;

    // 0x180a37215: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t572;
    *(uint8_t*)0x7fff001feca6 = t573;
    *(uint8_t*)0x7fff001feca5 = t574;
    *(uint8_t*)0x7fff001feca4 = t575;
    *(uint8_t*)0x7fff001feca3 = t576;
    *(uint8_t*)0x7fff001feca2 = t577;
    *(uint8_t*)0x7fff001feca1 = t578;
    *(uint64_t*)0x7fff001feca0 = v2997;

    // 0x180a37224: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t579;
    *(uint8_t*)0x7fff001fed16 = t580;
    *(uint8_t*)0x7fff001fed15 = t581;
    *(uint8_t*)0x7fff001fed14 = t582;
    *(uint8_t*)0x7fff001fed13 = t583;
    *(uint8_t*)0x7fff001fed12 = t584;
    *(uint8_t*)0x7fff001fed11 = t585;
    *(uint64_t*)0x7fff001fed10 = v3010;

    // 0x180a37233: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3023;

    // 0x180a37242: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3036;

    // 0x180a37251: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3049;

    // 0x180a37260: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t586;
    *(uint8_t*)0x7fff001fedee = t587;
    *(uint8_t*)0x7fff001feded = t588;
    *(uint8_t*)0x7fff001fedec = t589;
    *(uint8_t*)0x7fff001fedeb = t590;
    *(uint8_t*)0x7fff001fedea = t591;
    *(uint8_t*)0x7fff001fede9 = t592;
    *(uint64_t*)0x7fff001fede8 = v3062;

    // 0x180a3727c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2940;

    // 0x180a3728a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xa5164aa3efae99fb;

    // 0x180a3729d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xa5164aa3efae99fc;

    // 0x180a372a4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3135;

    // 0x180a372c6: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x180a372e4: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v2876;

    // 0x180a37308: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3260;

    // 0x180a37327: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x180a3733c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3291;

    // 0x180a37353: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3077;

    // 0x180a37361: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37369: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a373a3: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a373ac: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a373c0: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37455: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3745b: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3760;

    // 0x180a37499: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3681;

    // 0x180a374ab: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a374b1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3872;

    // 0x180a374bf: mov dword ptr [rbp - 0xe4], esi
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x180a374fb: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v3938;

    // 0x180a3751b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37522: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3995;

    // 0x180a37532: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180a3754c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4021;

    // 0x180a375ea: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4223;

    // 0x180a375fb: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180a37636: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4319;

    // 0x180a37640: mov dword ptr [rbp - 0xc], r10d
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x180a3764e: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4359;

    // 0x180a37662: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3766c: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a376ab: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v4487;

    // 0x180a376be: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a376cc: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a376de: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a376ed: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37719: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v4672;

    // 0x180a37765: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4763;

    // 0x180a3776e: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4357;

    // 0x180a377a8: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a377ae: cmp edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xf3c6a;

    // 0x180a377f7: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37802: cmp ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x4d70f9;

    // 0x180a37808: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v4478;

    // 0x180a3782e: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v5079;

    // 0x180a37870: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v5166;

    // 0x180a378ad: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a378b5: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a378f0: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a378f9: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3790c: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37919: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3796e: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v5550;

    // 0x180a37983: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x4e;
    *(uint8_t*)0x7fff001fecae = 0x77;
    *(uint8_t*)0x7fff001fecad = 0x7d;
    *(uint8_t*)0x7fff001fecac = 0x92;
    *(uint8_t*)0x7fff001fecab = 0xb5;
    *(uint8_t*)0x7fff001fecaa = 0xe7;
    *(uint8_t*)0x7fff001feca9 = 0x86;
    *(uint64_t*)0x7fff001feca8 = v5579;

    // 0x180a37a99: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8cf805df4b5c9916;

    // 0x180a37acf: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v5951;

    // 0x180a37b61: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6127;

    // 0x180a37b6e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6059;

    // 0x180a37b7c: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6168;

    // 0x180a37b8f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x180a37b96: mov r9d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x180a37b99: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = t594;

    // 0x180a37bda: cmp rdi, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x180a37be0: mov ebx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x180a37be2: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed54 = t597;
    *(uint32_t*)0x7fff001fed54 = t596;

    // 0x180a37c2b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x180a37c32: mov ebx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180a37c34: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5c = t600;
    *(uint32_t*)0x7fff001fed5c = t599;

    // 0x180a37c69: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t601;
    *(uint8_t*)0x7fff001fecc6 = t602;
    *(uint8_t*)0x7fff001fecc5 = t603;
    *(uint8_t*)0x7fff001fecc4 = t604;
    *(uint8_t*)0x7fff001fecc3 = t605;
    *(uint8_t*)0x7fff001fecc2 = t606;
    *(uint8_t*)0x7fff001fecc1 = t607;
    *(uint64_t*)0x7fff001fecc0 = v6462;

    // 0x180a37c8b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6510;

    // 0x180a37c93: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6528;

    // 0x180a37cd8: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37ce5: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37d21: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37d38: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37d41: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37d93: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37da6: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37db2: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37e39: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37e43: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v7159;

    // 0x180a37e85: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37e8e: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x180a37ed8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a37ee1: mov dword ptr [rbp - 0xcc], edx
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x180a37f16: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v7413;

    // 0x180a37f48: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7475;

    // 0x180a37f54: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v7497;

    // 0x180a37fdb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7645;

    // 0x180a37ff0: cmp r11, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x180a37ff7: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t609;
    *(uint8_t*)0x7fff001fee2e = t609;

    // 0x180a38034: cmp r8, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x180a3803b: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t611;
    *(uint8_t*)0x7fff001fee2f = t611;

    // 0x180a38079: mov qword ptr [rcx + r11], r15
    *(uint64_t*)0x7fff001fec68 = v7803;

    // 0x180a38091: cmp r8, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x180a380d6: mov qword ptr [rcx + r8], r11
    *(uint64_t*)0x7fff001fec68 = v7894;

    // 0x180a380e4: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t613;
    *(uint8_t*)0x7fff001fedbe = t614;
    *(uint8_t*)0x7fff001fedbd = t615;
    *(uint8_t*)0x7fff001fedbc = t616;
    *(uint8_t*)0x7fff001fedbb = t617;
    *(uint8_t*)0x7fff001fedba = t618;
    *(uint8_t*)0x7fff001fedb9 = t619;
    *(uint64_t*)0x7fff001fedb8 = v7918;

    // 0x180a3813a: movzx eax, r14b
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x180a3814b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8067;

    // 0x180a3819e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8065;

    // 0x180a381a9: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t622;
    *(uint8_t*)0x7fff001fedae = t623;
    *(uint8_t*)0x7fff001fedad = t624;
    *(uint8_t*)0x7fff001fedac = t625;
    *(uint8_t*)0x7fff001fedab = t626;
    *(uint8_t*)0x7fff001fedaa = t627;
    *(uint8_t*)0x7fff001feda9 = t628;
    *(uint64_t*)0x7fff001feda8 = v8179;

    // 0x180a381fd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t629;
    *(uint8_t*)0x7fff001fed76 = t630;
    *(uint8_t*)0x7fff001fed75 = t631;
    *(uint8_t*)0x7fff001fed74 = t632;
    *(uint8_t*)0x7fff001fed73 = t633;
    *(uint8_t*)0x7fff001fed72 = t634;
    *(uint8_t*)0x7fff001fed71 = t635;
    *(uint64_t*)0x7fff001fed70 = v8258;

    // 0x180a38250: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8346;

    // 0x180a3825a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8364;

    // 0x180a38278: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t636;
    *(uint8_t*)0x7fff001fedb6 = t637;
    *(uint8_t*)0x7fff001fedb5 = t638;
    *(uint8_t*)0x7fff001fedb4 = t639;
    *(uint8_t*)0x7fff001fedb3 = t640;
    *(uint8_t*)0x7fff001fedb2 = t641;
    *(uint8_t*)0x7fff001fedb1 = t642;
    *(uint64_t*)0x7fff001fedb0 = v8410;

    // 0x180a382b9: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t643;
    *(uint8_t*)0x7fff001fed6e = t644;
    *(uint8_t*)0x7fff001fed6d = t645;
    *(uint8_t*)0x7fff001fed6c = t646;
    *(uint8_t*)0x7fff001fed6b = t647;
    *(uint8_t*)0x7fff001fed6a = t648;
    *(uint8_t*)0x7fff001fed69 = t649;
    *(uint64_t*)0x7fff001fed68 = v8465;

    // 0x180a3830f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8554;

    // 0x180a38316: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t650;
    *(uint8_t*)0x7fff001fed7e = t651;
    *(uint8_t*)0x7fff001fed7d = t652;
    *(uint8_t*)0x7fff001fed7c = t653;
    *(uint8_t*)0x7fff001fed7b = t654;
    *(uint8_t*)0x7fff001fed7a = t655;
    *(uint8_t*)0x7fff001fed79 = t656;
    *(uint64_t*)0x7fff001fed78 = v8575;

    // 0x180a383bd: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180a383ed: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x180a383f7: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x180a3842e: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x180a3843a: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180a384f6: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a384fd: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3851b: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001fec6f = 0x3d;
    *(uint8_t*)0x7fff001fec6e = 0x8f;
    *(uint8_t*)0x7fff001fec6d = 0x8b;
    *(uint8_t*)0x7fff001fec6c = 0x5e;
    *(uint8_t*)0x7fff001fec6b = 0xf2;
    *(uint8_t*)0x7fff001fec6a = 0x16;
    *(uint8_t*)0x7fff001fec69 = 0xca;
    *(uint64_t*)0x7fff001fec68 = v9286;

    // 0x180a3855b: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3856a: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a38576: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a38584: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v9434;

    // 0x180a3858f: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t657;
    *(uint8_t*)0x7fff001fee7e = t658;
    *(uint8_t*)0x7fff001fee7d = t659;
    *(uint8_t*)0x7fff001fee7c = t660;
    *(uint8_t*)0x7fff001fee7b = t661;
    *(uint8_t*)0x7fff001fee7a = t662;
    *(uint8_t*)0x7fff001fee79 = t663;
    *(uint64_t*)0x7fff001fee78 = v9447;

    // 0x180a3859b: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t664;
    *(uint8_t*)0x7fff001feebe = t665;
    *(uint8_t*)0x7fff001feebd = t666;
    *(uint8_t*)0x7fff001feebc = t667;
    *(uint8_t*)0x7fff001feebb = t668;
    *(uint8_t*)0x7fff001feeba = t669;
    *(uint8_t*)0x7fff001feeb9 = t670;
    *(uint64_t*)0x7fff001feeb8 = v9460;

    // 0x180a385a7: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t671;
    *(uint8_t*)0x7fff001feec6 = t672;
    *(uint8_t*)0x7fff001feec5 = t673;
    *(uint8_t*)0x7fff001feec4 = t674;
    *(uint8_t*)0x7fff001feec3 = t675;
    *(uint8_t*)0x7fff001feec2 = t676;
    *(uint8_t*)0x7fff001feec1 = t677;
    *(uint64_t*)0x7fff001feec0 = v9473;

    // 0x180a385b3: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t678;
    *(uint8_t*)0x7fff001feee6 = t679;
    *(uint8_t*)0x7fff001feee5 = t680;
    *(uint8_t*)0x7fff001feee4 = t681;
    *(uint8_t*)0x7fff001feee3 = t682;
    *(uint8_t*)0x7fff001feee2 = t683;
    *(uint8_t*)0x7fff001feee1 = t684;
    *(uint64_t*)0x7fff001feee0 = v9486;

    // 0x180a385bb: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t685;
    *(uint8_t*)0x7fff001fef36 = t686;
    *(uint8_t*)0x7fff001fef35 = t687;
    *(uint8_t*)0x7fff001fef34 = t688;
    *(uint8_t*)0x7fff001fef33 = t689;
    *(uint8_t*)0x7fff001fef32 = t690;
    *(uint8_t*)0x7fff001fef31 = t691;
    *(uint64_t*)0x7fff001fef30 = v9142;

    // 0x180a385c3: mov qword ptr [r12 + 0x120], r10
    *(uint64_t*)0x7fff001fef60 = v9166;

    // 0x180a385dd: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a386d2: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t692;
    *(uint8_t*)0x7fff001fef7e = t693;
    *(uint8_t*)0x7fff001fef7d = t694;
    *(uint8_t*)0x7fff001fef7c = t695;
    *(uint8_t*)0x7fff001fef7b = t696;
    *(uint8_t*)0x7fff001fef7a = t697;
    *(uint8_t*)0x7fff001fef79 = t698;
    *(uint64_t*)0x7fff001fef78 = v9759;

    // 0x180a386dd: mov ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t594;

    // 0x180a38708: movzx edi, dil
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x180a3870f: mov r9d, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t596;

    // 0x180a38716: and r9d, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t701;

    // 0x180a38787: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10033;

    // 0x180a3878e: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10043;

    // 0x180a38810: mov qword ptr [rbx + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v10183;

    // 0x180a388c6: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10385;

    // 0x180a388d7: mov qword ptr [rbx + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10404;

    // 0x180a388ef: mov qword ptr [rbx + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t702;
    *(uint8_t*)0x7fff001fefee = t703;
    *(uint8_t*)0x7fff001fefed = t704;
    *(uint8_t*)0x7fff001fefec = t705;
    *(uint8_t*)0x7fff001fefeb = t706;
    *(uint8_t*)0x7fff001fefea = t707;
    *(uint8_t*)0x7fff001fefe9 = t708;
    *(uint64_t*)0x7fff001fefe8 = v10427;

    // 0x1810bc6f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v10636;

    // 0x1810bc708: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10663;

    // 0x1810bc717: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t716;
    *(uint8_t*)0x7fff001fedfe = t717;
    *(uint8_t*)0x7fff001fedfd = t718;
    *(uint8_t*)0x7fff001fedfc = t719;
    *(uint8_t*)0x7fff001fedfb = t720;
    *(uint8_t*)0x7fff001fedfa = t721;
    *(uint8_t*)0x7fff001fedf9 = t722;
    *(uint64_t*)0x7fff001fedf8 = v10676;

    // 0x1810bc733: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t723;
    *(uint8_t*)0x7fff001fedf6 = t724;
    *(uint8_t*)0x7fff001fedf5 = t725;
    *(uint8_t*)0x7fff001fedf4 = t726;
    *(uint8_t*)0x7fff001fedf3 = t727;
    *(uint8_t*)0x7fff001fedf2 = t728;
    *(uint8_t*)0x7fff001fedf1 = t729;
    *(uint64_t*)0x7fff001fedf0 = v10695;

    // 0x1810bc75a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t730;
    *(uint8_t*)0x7fff001fee1e = t731;
    *(uint8_t*)0x7fff001fee1d = t732;
    *(uint8_t*)0x7fff001fee1c = t733;
    *(uint8_t*)0x7fff001fee1b = t734;
    *(uint8_t*)0x7fff001fee1a = t735;
    *(uint8_t*)0x7fff001fee19 = t736;
    *(uint64_t*)0x7fff001fee18 = v10739;

    // 0x1810bc765: cmp rdx, rcx
    *(bytes<0>*)<sym> = v10732;

    // 0x1810bc768: adc eax, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x1810bc77c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0xc2;
    *(uint8_t*)0x7fff001fedad = 0xec;
    *(uint8_t*)0x7fff001fedac = 0x5e;
    *(uint8_t*)0x7fff001fedab = 0x2e;
    *(uint8_t*)0x7fff001fedaa = 0x90;
    *(uint8_t*)0x7fff001feda9 = 0xc1;
    *(uint64_t*)0x7fff001feda8 = v10689;

    // 0x1810bc783: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a96caa5a440174b;

    // 0x1810bc786: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1810bc796: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a96caa5a440174c;

    // 0x1810bc81a: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10900;

    // 0x1810bc843: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v10894;

    // 0x1810bc86a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11079;

    // 0x1810bc8ae: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11159;

    // 0x1810bc8c7: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v10626;

    // 0x1810bc8ed: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v11213;

    // 0x1810bc913: cmp rdi, 0x30
    *(bytes<0>*)<sym> = t738;

    // 0x1810bc917: mov r8d, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x1810bc91a: adc r8d, 0
    *(bytes<0>*)<sym> = t740;

    // 0x1810bc922: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xd9;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0x96;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0xb2;
    *(uint8_t*)0x7fff001fed3a = 0x8a;
    *(uint8_t*)0x7fff001fed39 = 0x7;
    *(uint64_t*)0x7fff001fed38 = v11285;

    // 0x1810bc92e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t741;
    *(uint8_t*)0x7fff001fed76 = t742;
    *(uint8_t*)0x7fff001fed75 = t743;
    *(uint8_t*)0x7fff001fed74 = t744;
    *(uint8_t*)0x7fff001fed73 = t745;
    *(uint8_t*)0x7fff001fed72 = t746;
    *(uint8_t*)0x7fff001fed71 = t747;
    *(uint64_t*)0x7fff001fed70 = v11298;

    // 0x1810bc93a: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t748;
    *(uint8_t*)0x7fff001fed6e = t749;
    *(uint8_t*)0x7fff001fed6d = t750;
    *(uint8_t*)0x7fff001fed6c = t751;
    *(uint8_t*)0x7fff001fed6b = t752;
    *(uint8_t*)0x7fff001fed6a = t753;
    *(uint8_t*)0x7fff001fed69 = t754;
    *(uint64_t*)0x7fff001fed68 = v11311;

    // 0x1810bc949: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t755;
    *(uint8_t*)0x7fff001fed4e = t756;
    *(uint8_t*)0x7fff001fed4d = t757;
    *(uint8_t*)0x7fff001fed4c = t758;
    *(uint8_t*)0x7fff001fed4b = t759;
    *(uint8_t*)0x7fff001fed4a = t760;
    *(uint8_t*)0x7fff001fed49 = t761;
    *(uint64_t*)0x7fff001fed48 = v11324;

    // 0x1810bc960: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v11339;

    // 0x1810bc96c: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t762;
    *(uint8_t*)0x7fff001fecde = t763;
    *(uint8_t*)0x7fff001fecdd = t764;
    *(uint8_t*)0x7fff001fecdc = t765;
    *(uint8_t*)0x7fff001fecdb = t766;
    *(uint8_t*)0x7fff001fecda = t767;
    *(uint8_t*)0x7fff001fecd9 = t768;
    *(uint64_t*)0x7fff001fecd8 = v11352;

    // 0x1810bc97b: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t769;
    *(uint8_t*)0x7fff001fecd6 = t770;
    *(uint8_t*)0x7fff001fecd5 = t771;
    *(uint8_t*)0x7fff001fecd4 = t772;
    *(uint8_t*)0x7fff001fecd3 = t773;
    *(uint8_t*)0x7fff001fecd2 = t774;
    *(uint8_t*)0x7fff001fecd1 = t775;
    *(uint64_t*)0x7fff001fecd0 = v11365;

    // 0x1810bc98a: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v11378;

    // 0x1810bc996: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11391;

    // 0x1810bc9cd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11467;

    // 0x1810bc9d4: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t776;
    *(uint8_t*)0x7fff001fed7e = t777;
    *(uint8_t*)0x7fff001fed7d = t778;
    *(uint8_t*)0x7fff001fed7c = t779;
    *(uint8_t*)0x7fff001fed7b = t780;
    *(uint8_t*)0x7fff001fed7a = t781;
    *(uint8_t*)0x7fff001fed79 = t782;
    *(uint64_t*)0x7fff001fed78 = v11256;

    // 0x1810bc9ec: cmp r14, rsi
    *(bytes<0>*)<sym> = t783;

    // 0x1810bc9ef: mov edx, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x1810bc9f1: adc edx, 0
    *(bytes<0>*)<sym> = t784;

    // 0x1810bca02: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11211;

    // 0x1810bca0f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11578;

    // 0x1810bca17: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v11597;

    // 0x1810bca1b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v10841;

    // 0x1810bca26: cmp r15, 0x18
    *(bytes<0>*)<sym> = t785;

    // 0x1810bca2a: adc ecx, 0
    *(bytes<0>*)<sym> = t786;

    // 0x1810bca37: mov edx, r13d
    *(bytes<0>*)<sym> = t787;

    // 0x1810bca3a: and edx, eax
    *(bytes<0>*)<sym> = t788;

    // 0x1810bca57: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v11723;

    // 0x1810bca79: cmp rsi, rdx
    *(bytes<0>*)<sym> = t789;

    // 0x1810bca7c: adc r13d, 0
    *(bytes<0>*)<sym> = t790;

    // 0x1810bca83: cmp rsi, rcx
    *(bytes<0>*)<sym> = t791;

    // 0x1810bca86: sbb r13d, 0
    *(bytes<0>*)<sym> = t792;

    // 0x1810bcaa4: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t793;
    *(uint8_t*)0x7fff001fece6 = t794;
    *(uint8_t*)0x7fff001fece5 = t795;
    *(uint8_t*)0x7fff001fece4 = t796;
    *(uint8_t*)0x7fff001fece3 = t797;
    *(uint8_t*)0x7fff001fece2 = t798;
    *(uint8_t*)0x7fff001fece1 = t799;
    *(uint64_t*)0x7fff001fece0 = v11740;

    // 0x1810bcac0: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t800;
    *(uint8_t*)0x7fff001fed66 = t801;
    *(uint8_t*)0x7fff001fed65 = t802;
    *(uint8_t*)0x7fff001fed64 = t803;
    *(uint8_t*)0x7fff001fed63 = t804;
    *(uint8_t*)0x7fff001fed62 = t805;
    *(uint8_t*)0x7fff001fed61 = t806;
    *(uint64_t*)0x7fff001fed60 = v11744;

    // 0x1810bcafe: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t807;
    *(uint8_t*)0x7fff001fed46 = t808;
    *(uint8_t*)0x7fff001fed45 = t809;
    *(uint8_t*)0x7fff001fed44 = t810;
    *(uint8_t*)0x7fff001fed43 = t811;
    *(uint8_t*)0x7fff001fed42 = t812;
    *(uint8_t*)0x7fff001fed41 = t813;
    *(uint64_t*)0x7fff001fed40 = v11968;

    // 0x1810bcb05: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t814;
    *(uint8_t*)0x7fff001fed5e = t815;
    *(uint8_t*)0x7fff001fed5d = t816;
    *(uint8_t*)0x7fff001fed5c = t817;
    *(uint8_t*)0x7fff001fed5b = t818;
    *(uint8_t*)0x7fff001fed5a = t819;
    *(uint8_t*)0x7fff001fed59 = t820;
    *(uint64_t*)0x7fff001fed58 = v11951;

    // 0x1810bcb22: mov esi, r9d
    *(bytes<0>*)<sym> = t821;

    // 0x1810bcb25: and esi, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1810bcb27: shl esi, 4
    *(bytes<0>*)<sym> = t823;

    // 0x1810bcb2a: mov edi, r9d
    *(bytes<0>*)<sym> = t821;

    // 0x1810bcb2d: shl edi, 4
    *(bytes<0>*)<sym> = t824;

    // 0x1810bcb36: and edi, r12d
    *(bytes<0>*)<sym> = t825;

    // 0x1810bcb39: or edi, esi
    *(bytes<0>*)<sym> = t826;

    // 0x1810bcb3b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t827;
    *(uint8_t*)0x7fff001fee06 = t828;
    *(uint8_t*)0x7fff001fee05 = t829;
    *(uint8_t*)0x7fff001fee04 = t830;
    *(uint8_t*)0x7fff001fee03 = t831;
    *(uint8_t*)0x7fff001fee02 = t832;
    *(uint8_t*)0x7fff001fee01 = t833;
    *(uint64_t*)0x7fff001fee00 = v12061;

    // 0x1810bcb3f: and r11d, 0x7ffe0000
    *(bytes<0>*)<sym> = t834;

    // 0x1810bcb46: shr r11d, 0x11
    *(bytes<0>*)<sym> = t835;

    // 0x1810bcb9f: cmp r14, r8
    *(bytes<0>*)<sym> = t836;

    // 0x1810bcba6: cmp r11, r8
    *(bytes<0>*)<sym> = t837;

    // 0x1810bcbac: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t838;
    *(uint8_t*)0x7fff001fed66 = t839;
    *(uint8_t*)0x7fff001fed65 = t840;
    *(uint8_t*)0x7fff001fed64 = t841;
    *(uint8_t*)0x7fff001fed63 = t842;
    *(uint8_t*)0x7fff001fed62 = t843;
    *(uint8_t*)0x7fff001fed61 = t844;
    *(uint64_t*)0x7fff001fed60 = v12224;

    // 0x1810bcbb3: mov ecx, r12d
    *(bytes<0>*)<sym> = t845;

    // 0x1810bcbb6: shl ecx, 0x11
    *(bytes<0>*)<sym> = t846;

    // 0x1810bcbb9: or eax, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x1810bcbbd: or ecx, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x1810bcbc0: cmp rbx, rdx
    *(bytes<0>*)<sym> = t849;

    // 0x1810bcbc3: adc eax, r10d
    *(bytes<0>*)<sym> = t850;

    // 0x1810bcbc6: cmp rbx, rsi
    *(bytes<0>*)<sym> = t851;

    // 0x1810bcbe0: sbb eax, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x1810bcbe2: lea ecx, [rdi + rax*2]
    *(bytes<0>*)<sym> = t853;

    // 0x1810bcbea: and ecx, edx
    *(bytes<0>*)<sym> = t854;

    // 0x1810bcbf1: shl eax, 5
    *(bytes<0>*)<sym> = t855;

    // 0x1810bcbf9: and eax, edx
    *(bytes<0>*)<sym> = t856;

    // 0x1810bcbfb: or eax, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x1810bcc0b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t858;
    *(uint8_t*)0x7fff001fee06 = t859;
    *(uint8_t*)0x7fff001fee05 = t860;
    *(uint8_t*)0x7fff001fee04 = t861;
    *(uint8_t*)0x7fff001fee03 = t862;
    *(uint8_t*)0x7fff001fee02 = t863;
    *(uint8_t*)0x7fff001fee01 = t864;
    *(uint64_t*)0x7fff001fee00 = v12374;

    // 0x1810bcc0f: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v12305;

    // 0x1810bcc1d: shr eax, 1
    *(bytes<0>*)<sym> = t865;

    // 0x1810bcc1f: add eax, ecx
    *(bytes<0>*)<sym> = t866;

    // 0x1810bcc35: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t867;
    *(uint8_t*)0x7fff001fee16 = t868;
    *(uint8_t*)0x7fff001fee15 = t869;
    *(uint8_t*)0x7fff001fee14 = t870;
    *(uint8_t*)0x7fff001fee13 = t871;
    *(uint8_t*)0x7fff001fee12 = t872;
    *(uint8_t*)0x7fff001fee11 = t873;
    *(uint64_t*)0x7fff001fee10 = v12440;

    // 0x1810bcc3b: cmp rcx, r9
    *(bytes<0>*)<sym> = t874;

    // 0x1810bcc4c: cmp rcx, 8
    *(bytes<0>*)<sym> = t875;

    // 0x1810bcc50: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t876;

    // 0x1810bcc53: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t877;
    *(uint8_t*)0x7fff001fee26 = t878;
    *(uint8_t*)0x7fff001fee25 = t879;
    *(uint8_t*)0x7fff001fee24 = t880;
    *(uint8_t*)0x7fff001fee23 = t881;
    *(uint8_t*)0x7fff001fee22 = t882;
    *(uint8_t*)0x7fff001fee21 = t883;
    *(uint64_t*)0x7fff001fee20 = v12501;

    // 0x1810bcc57: adc eax, edx
    *(bytes<0>*)<sym> = t884;

    // 0x1810bcc80: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x42;
    *(uint8_t*)0x7fff001fed5e = 0xe;
    *(uint8_t*)0x7fff001fed5d = 0x32;
    *(uint8_t*)0x7fff001fed5c = 0x22;
    *(uint8_t*)0x7fff001fed5b = 0xb7;
    *(uint8_t*)0x7fff001fed5a = 0x74;
    *(uint8_t*)0x7fff001fed59 = 0x8a;
    *(uint64_t*)0x7fff001fed58 = v12554;

    // 0x1810bcc98: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v12582;

    // 0x1810bccbb: cmp rdx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t885;

    // 0x1810bccc3: adc r9d, 0
    *(bytes<0>*)<sym> = t886;

    // 0x1810bccd1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t887;
    *(uint8_t*)0x7fff001fee1e = t888;
    *(uint8_t*)0x7fff001fee1d = t889;
    *(uint8_t*)0x7fff001fee1c = t890;
    *(uint8_t*)0x7fff001fee1b = t891;
    *(uint8_t*)0x7fff001fee1a = t892;
    *(uint8_t*)0x7fff001fee19 = t893;
    *(uint64_t*)0x7fff001fee18 = v12674;

    // 0x1810bcce9: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12718;

    // 0x1810bccf6: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x4e;
    *(uint8_t*)0x7fff001fecee = 0x77;
    *(uint8_t*)0x7fff001feced = 0x7d;
    *(uint8_t*)0x7fff001fecec = 0x92;
    *(uint8_t*)0x7fff001feceb = 0xb5;
    *(uint8_t*)0x7fff001fecea = 0xe7;
    *(uint8_t*)0x7fff001fece9 = 0x86;
    *(uint64_t*)0x7fff001fece8 = v12301;

    // 0x1810bcd1d: cmp rdx, rax
    *(bytes<0>*)<sym> = v12798;

    // 0x1810bcd26: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x14a18799a;

    // 0x1810bcdb7: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v12920;

    // 0x1810bcde0: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v12976;

    // 0x1810bce35: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdaf0e2eda7ccc2cc;

    // 0x1810bce45: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v13164;

    // 0x1810bce50: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v13182;

    // 0x1810bce97: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bcf35: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13325;

    // 0x1810bcf68: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v13431;

    // 0x1810bcfc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bcfe1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13646;

    // 0x1810bd01f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t894;
    *(uint8_t*)0x7fff001fee26 = t895;
    *(uint8_t*)0x7fff001fee25 = t896;
    *(uint8_t*)0x7fff001fee24 = t897;
    *(uint8_t*)0x7fff001fee23 = t898;
    *(uint8_t*)0x7fff001fee22 = t899;
    *(uint8_t*)0x7fff001fee21 = t900;
    *(uint64_t*)0x7fff001fee20 = v13727;

    // 0x1810bd042: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13640;

    // 0x1810bd057: cmp rdx, rax
    *(bytes<0>*)<sym> = v13799;

    // 0x1810bd05e: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810bd0d8: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1810bd118: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1810bd15d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bd168: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810bd16e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14161;

    // 0x1810bd18a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t901;
    *(uint8_t*)0x7fff001fee16 = t902;
    *(uint8_t*)0x7fff001fee15 = t903;
    *(uint8_t*)0x7fff001fee14 = t904;
    *(uint8_t*)0x7fff001fee13 = t905;
    *(uint8_t*)0x7fff001fee12 = t906;
    *(uint8_t*)0x7fff001fee11 = t907;
    *(uint64_t*)0x7fff001fee10 = v14200;

    // 0x1810bd1ba: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bd1e4: cmp rdi, rax
    *(bytes<0>*)<sym> = v14316;

    // 0x1810bd1ec: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810bd202: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bd21f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14433;

    // 0x1810bd229: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14452;

    // 0x1810bd230: cmp rax, r10
    *(bytes<0>*)<sym> = v14452;

    // 0x1810bd237: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810bd242: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14502;

    // 0x1810bd354: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14856;

    // 0x1810bd465: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xbb;
    *(uint8_t*)0x7fff001fed0e = 0xb;
    *(uint8_t*)0x7fff001fed0d = 0xf5;
    *(uint8_t*)0x7fff001fed0c = 0xa2;
    *(uint8_t*)0x7fff001fed0b = 0x30;
    *(uint8_t*)0x7fff001fed0a = 0x61;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14946;

    // 0x1810bd4b2: cmp r11, rcx
    *(bytes<0>*)<sym> = t908;

    // 0x1810bd4bd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15272;

    // 0x1810bd4c9: and eax, edx
    *(bytes<0>*)<sym> = t909;

    // 0x1810bd4ce: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t910;
    *(uint8_t*)0x7fff001fee26 = t911;
    *(uint8_t*)0x7fff001fee25 = t912;
    *(uint8_t*)0x7fff001fee24 = t913;
    *(uint8_t*)0x7fff001fee23 = t914;
    *(uint8_t*)0x7fff001fee22 = t915;
    *(uint8_t*)0x7fff001fee21 = t916;
    *(uint64_t*)0x7fff001fee20 = v15290;

    // 0x1810bd4fe: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t917;
    *(uint8_t*)0x7fff001fecfe = t918;
    *(uint8_t*)0x7fff001fecfd = t919;
    *(uint8_t*)0x7fff001fecfc = t920;
    *(uint8_t*)0x7fff001fecfb = t921;
    *(uint8_t*)0x7fff001fecfa = t922;
    *(uint8_t*)0x7fff001fecf9 = t923;
    *(uint64_t*)0x7fff001fecf8 = v15359;

    // 0x1810bd56b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x19;
    *(uint8_t*)0x7fff001fed06 = 0x7b;
    *(uint8_t*)0x7fff001fed05 = 0xe3;
    *(uint8_t*)0x7fff001fed04 = 0x15;
    *(uint8_t*)0x7fff001fed03 = 0x6f;
    *(uint8_t*)0x7fff001fed02 = 0x60;
    *(uint8_t*)0x7fff001fed01 = 0x6;
    *(uint64_t*)0x7fff001fed00 = v15490;

    // 0x1810bd5c9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t924;
    *(uint8_t*)0x7fff001fedee = t925;
    *(uint8_t*)0x7fff001feded = t926;
    *(uint8_t*)0x7fff001fedec = t927;
    *(uint8_t*)0x7fff001fedeb = t928;
    *(uint8_t*)0x7fff001fedea = t929;
    *(uint8_t*)0x7fff001fede9 = t930;
    *(uint64_t*)0x7fff001fede8 = v15595;

    // 0x1810bd5d5: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x88;
    *(uint8_t*)0x7fff001fed8e = 0xa7;
    *(uint8_t*)0x7fff001fed8d = 0x6b;
    *(uint8_t*)0x7fff001fed8c = 0xaf;
    *(uint8_t*)0x7fff001fed8b = 0xd3;
    *(uint8_t*)0x7fff001fed8a = 0x77;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v15624;

    // 0x1810bd5e6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15643;

    // 0x1810bd695: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x97;
    *(uint8_t*)0x7fff001fed9e = 0x1;
    *(uint8_t*)0x7fff001fed9d = 0xd4;
    *(uint8_t*)0x7fff001fed9c = 0xc0;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0xfb;
    *(uint8_t*)0x7fff001fed99 = 0x23;
    *(uint64_t*)0x7fff001fed98 = v15852;

    // 0x1810bd6db: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xc9;
    *(uint8_t*)0x7fff001fed2d = 0x8c;
    *(uint8_t*)0x7fff001fed2c = 0xac;
    *(uint8_t*)0x7fff001fed2b = 0xe8;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v15930;

    // 0x1810bd6f9: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x1;
    *(uint8_t*)0x7fff001fed36 = 0x4b;
    *(uint8_t*)0x7fff001fed35 = 0x58;
    *(uint8_t*)0x7fff001fed34 = 0x2e;
    *(uint8_t*)0x7fff001fed33 = 0x93;
    *(uint8_t*)0x7fff001fed32 = 0x24;
    *(uint8_t*)0x7fff001fed31 = 0x2a;
    *(uint64_t*)0x7fff001fed30 = v15970;

    // 0x1810bd706: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15990;

    // 0x1810bd742: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16078;

    // 0x1810bd78b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16173;

    // 0x1810bd795: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16188;

    // 0x1810bd7c1: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t931;
    *(uint8_t*)0x7fff001fedee = t932;
    *(uint8_t*)0x7fff001feded = t933;
    *(uint8_t*)0x7fff001fedec = t934;
    *(uint8_t*)0x7fff001fedeb = t935;
    *(uint8_t*)0x7fff001fedea = t936;
    *(uint8_t*)0x7fff001fede9 = t937;
    *(uint64_t*)0x7fff001fede8 = v16264;

    // 0x1810bd859: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0xf;
    *(uint64_t*)0x7fff001fed90 = v16433;

    // 0x1810bd864: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe0;

    // 0x1810bd87e: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16098;

    // 0x1810bd885: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t938;
    *(uint8_t*)0x7fff001fed7e = t939;
    *(uint8_t*)0x7fff001fed7d = t940;
    *(uint8_t*)0x7fff001fed7c = t941;
    *(uint8_t*)0x7fff001fed7b = t942;
    *(uint8_t*)0x7fff001fed7a = t943;
    *(uint8_t*)0x7fff001fed79 = t944;
    *(uint64_t*)0x7fff001fed78 = v16514;

    // 0x1810bd8a8: mov edx, ecx
    *(bytes<0>*)<sym> = t945;

    // 0x1810bd8aa: and edx, esi
    *(bytes<0>*)<sym> = t946;

    // 0x1810bd8ed: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bd8f4: cmp rdi, r8
    *(bytes<0>*)<sym> = v16644;

    // 0x1810bd935: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bd93c: cmp rdi, r9
    *(bytes<0>*)<sym> = v16768;

    // 0x1810bd96e: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t947;
    *(uint8_t*)0x7fff001fed76 = t948;
    *(uint8_t*)0x7fff001fed75 = t949;
    *(uint8_t*)0x7fff001fed74 = t950;
    *(uint8_t*)0x7fff001fed73 = t951;
    *(uint8_t*)0x7fff001fed72 = t952;
    *(uint8_t*)0x7fff001fed71 = t953;
    *(uint64_t*)0x7fff001fed70 = v16895;

    // 0x1810bd9dc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v17007;

    // 0x1810bd9ea: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17034;

    // 0x1810bd9fb: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17056;

    // 0x1810bda0d: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bda15: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bda6b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7001ff000;

    // 0x1810bdaf4: cmp rdx, r12
    *(bytes<0>*)<sym> = v17438;

    // 0x1810bdb7a: cmp r14, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = v17639;

    // 0x1810bdb87: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bdcd3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18063;

    // 0x1810bddb4: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t954;
    *(uint8_t*)0x7fff001fee46 = t955;
    *(uint8_t*)0x7fff001fee45 = t956;
    *(uint8_t*)0x7fff001fee44 = t957;
    *(uint8_t*)0x7fff001fee43 = t958;
    *(uint8_t*)0x7fff001fee42 = t959;
    *(uint8_t*)0x7fff001fee41 = t960;
    *(uint64_t*)0x7fff001fee40 = v18323;

    // 0x1810bddbf: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t961;
    *(uint8_t*)0x7fff001fee4e = t962;
    *(uint8_t*)0x7fff001fee4d = t963;
    *(uint8_t*)0x7fff001fee4c = t964;
    *(uint8_t*)0x7fff001fee4b = t965;
    *(uint8_t*)0x7fff001fee4a = t966;
    *(uint8_t*)0x7fff001fee49 = t967;
    *(uint64_t*)0x7fff001fee48 = v18336;

    // 0x1810bddcb: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t968;
    *(uint8_t*)0x7fff001fee7e = t969;
    *(uint8_t*)0x7fff001fee7d = t970;
    *(uint8_t*)0x7fff001fee7c = t971;
    *(uint8_t*)0x7fff001fee7b = t972;
    *(uint8_t*)0x7fff001fee7a = t973;
    *(uint8_t*)0x7fff001fee79 = t974;
    *(uint64_t*)0x7fff001fee78 = v18349;

    // 0x1810bddd0: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t975;
    *(uint8_t*)0x7fff001feebe = t976;
    *(uint8_t*)0x7fff001feebd = t977;
    *(uint8_t*)0x7fff001feebc = t978;
    *(uint8_t*)0x7fff001feebb = t979;
    *(uint8_t*)0x7fff001feeba = t980;
    *(uint8_t*)0x7fff001feeb9 = t981;
    *(uint64_t*)0x7fff001feeb8 = v17334;

    // 0x1810bddd5: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t982;
    *(uint8_t*)0x7fff001feec6 = t983;
    *(uint8_t*)0x7fff001feec5 = t984;
    *(uint8_t*)0x7fff001feec4 = t985;
    *(uint8_t*)0x7fff001feec3 = t986;
    *(uint8_t*)0x7fff001feec2 = t987;
    *(uint8_t*)0x7fff001feec1 = t988;
    *(uint64_t*)0x7fff001feec0 = v17786;

    // 0x1810bdddd: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t989;
    *(uint8_t*)0x7fff001feee6 = t990;
    *(uint8_t*)0x7fff001feee5 = t991;
    *(uint8_t*)0x7fff001feee4 = t992;
    *(uint8_t*)0x7fff001feee3 = t993;
    *(uint8_t*)0x7fff001feee2 = t994;
    *(uint8_t*)0x7fff001feee1 = t995;
    *(uint64_t*)0x7fff001feee0 = v17872;

    // 0x1810bdde5: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t996;
    *(uint8_t*)0x7fff001feefe = t997;
    *(uint8_t*)0x7fff001feefd = t998;
    *(uint8_t*)0x7fff001feefc = t999;
    *(uint8_t*)0x7fff001feefb = t1000;
    *(uint8_t*)0x7fff001feefa = t1001;
    *(uint8_t*)0x7fff001feef9 = t1002;
    *(uint64_t*)0x7fff001feef8 = v18085;

    // 0x1810bdded: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1003;
    *(uint8_t*)0x7fff001fef0e = t1004;
    *(uint8_t*)0x7fff001fef0d = t1005;
    *(uint8_t*)0x7fff001fef0c = t1006;
    *(uint8_t*)0x7fff001fef0b = t1007;
    *(uint8_t*)0x7fff001fef0a = t1008;
    *(uint8_t*)0x7fff001fef09 = t1009;
    *(uint64_t*)0x7fff001fef08 = v18198;

    // 0x1810bddf5: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t1010;
    *(uint8_t*)0x7fff001fef36 = t1011;
    *(uint8_t*)0x7fff001fef35 = t1012;
    *(uint8_t*)0x7fff001fef34 = t1013;
    *(uint8_t*)0x7fff001fef33 = t1014;
    *(uint8_t*)0x7fff001fef32 = t1015;
    *(uint8_t*)0x7fff001fef31 = t1016;
    *(uint64_t*)0x7fff001fef30 = v18254;

    // 0x1810bde21: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v18470;

    // 0x1810bdeb5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1017;
    *(uint8_t*)0x7fff001fefb6 = t1018;
    *(uint8_t*)0x7fff001fefb5 = t1019;
    *(uint8_t*)0x7fff001fefb4 = t1020;
    *(uint8_t*)0x7fff001fefb3 = t1021;
    *(uint8_t*)0x7fff001fefb2 = t1022;
    *(uint8_t*)0x7fff001fefb1 = t1023;
    *(uint64_t*)0x7fff001fefb0 = v18651;

    // 0x1810bdf3a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1024;
    *(uint8_t*)0x7fff001fefde = t1025;
    *(uint8_t*)0x7fff001fefdd = t1026;
    *(uint8_t*)0x7fff001fefdc = t1027;
    *(uint8_t*)0x7fff001fefdb = t1028;
    *(uint8_t*)0x7fff001fefda = t1029;
    *(uint8_t*)0x7fff001fefd9 = t1030;
    *(uint64_t*)0x7fff001fefd8 = v18800;

    // 0x1810bdf8d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1031;
    *(uint8_t*)0x7fff001fefe6 = t1032;
    *(uint8_t*)0x7fff001fefe5 = t1033;
    *(uint8_t*)0x7fff001fefe4 = t1034;
    *(uint8_t*)0x7fff001fefe3 = t1035;
    *(uint8_t*)0x7fff001fefe2 = t1036;
    *(uint8_t*)0x7fff001fefe1 = t1037;
    *(uint64_t*)0x7fff001fefe0 = v18895;

    // 0x1810bdfd3: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v18970;

    // 0x1803c07a9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803c07ae;

    // 0x1803c07b6: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803c07bb;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t1038;
    *(uint8_t*)0x7fff001feff6 = t1039;
    *(uint8_t*)0x7fff001feff5 = t1040;
    *(uint8_t*)0x7fff001feff4 = t1041;
    *(uint8_t*)0x7fff001feff3 = t1042;
    *(uint8_t*)0x7fff001feff2 = t1043;
    *(uint8_t*)0x7fff001feff1 = t1044;
    *(uint64_t*)0x7fff001feff0 = v19203;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t1045;
    *(uint8_t*)0x7fff001fefee = t1046;
    *(uint8_t*)0x7fff001fefed = t1047;
    *(uint8_t*)0x7fff001fefec = t1048;
    *(uint8_t*)0x7fff001fefeb = t1049;
    *(uint8_t*)0x7fff001fefea = t1050;
    *(uint8_t*)0x7fff001fefe9 = t1051;
    *(uint64_t*)0x7fff001fefe8 = v19207;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t1052;
    *(uint8_t*)0x7fff001fefe6 = t1053;
    *(uint8_t*)0x7fff001fefe5 = t1054;
    *(uint8_t*)0x7fff001fefe4 = t1055;
    *(uint8_t*)0x7fff001fefe3 = t1056;
    *(uint8_t*)0x7fff001fefe2 = t1057;
    *(uint8_t*)0x7fff001fefe1 = t1058;
    *(uint64_t*)0x7fff001fefe0 = v19227;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v19217;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v19223;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t1059;
    *(uint8_t*)0x7fff001fefce = t1060;
    *(uint8_t*)0x7fff001fefcd = t1061;
    *(uint8_t*)0x7fff001fefcc = t1062;
    *(uint8_t*)0x7fff001fefcb = t1063;
    *(uint8_t*)0x7fff001fefca = t1064;
    *(uint8_t*)0x7fff001fefc9 = t1065;
    *(uint64_t*)0x7fff001fefc8 = v19181;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1066;
    *(uint8_t*)0x7fff001fefc6 = t1067;
    *(uint8_t*)0x7fff001fefc5 = t1068;
    *(uint8_t*)0x7fff001fefc4 = t1069;
    *(uint8_t*)0x7fff001fefc3 = t1070;
    *(uint8_t*)0x7fff001fefc2 = t1071;
    *(uint8_t*)0x7fff001fefc1 = t1072;
    *(uint64_t*)0x7fff001fefc0 = v19215;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x41c2d9bf8ed018fe: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1073;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1073;

    // 0x41c2d9bf8ed01900: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1074;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1074;

    // 0x41c2d9bf8ed01902: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1075;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1075;

    // 0x41c2d9bf8ed01904: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1076;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1076;

    // 0x41c2d9bf8ed01906: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1077;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1077;

    // 0x41c2d9bf8ed01908: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1078;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1078;

    // 0x41c2d9bf8ed0190a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1079;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1079;

    // 0x41c2d9bf8ed0190c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1080;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1080;

    // 0x41c2d9bf8ed0190e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1081;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1081;

    // 0x41c2d9bf8ed01910: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1082;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1082;

    // 0x41c2d9bf8ed01912: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1083;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1083;

    // 0x41c2d9bf8ed01914: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1084;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1084;

    // 0x41c2d9bf8ed01916: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1085;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1085;

    // 0x41c2d9bf8ed01918: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1086;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1086;

    // 0x41c2d9bf8ed0191a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1087;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1087;

    // 0x41c2d9bf8ed0191c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1088;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1088;

    // 0x41c2d9bf8ed0191e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1089;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1089;

    // 0x41c2d9bf8ed01920: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1090;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1090;

    // 0x41c2d9bf8ed01922: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1091;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1091;

    // 0x41c2d9bf8ed01924: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1092;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1092;

    // 0x41c2d9bf8ed01926: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1093;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1093;

    // 0x41c2d9bf8ed01928: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1094;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1094;

    // 0x41c2d9bf8ed0192a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1095;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1095;

    // 0x41c2d9bf8ed0192c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1096;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1096;

    // 0x41c2d9bf8ed0192e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1097;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1097;

    // 0x41c2d9bf8ed01930: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1098;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1098;

    // 0x41c2d9bf8ed01932: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1099;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1099;

    // 0x41c2d9bf8ed01934: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1100;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1100;

    // 0x41c2d9bf8ed01936: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1101;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1101;

    // 0x41c2d9bf8ed01938: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1102;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1102;

    // 0x41c2d9bf8ed0193a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1103;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1103;

    // 0x41c2d9bf8ed0193c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1104;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1104;

    // 0x41c2d9bf8ed0193e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1105;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1105;

    // 0x41c2d9bf8ed01940: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1106;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1106;

    // 0x41c2d9bf8ed01942: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1107;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1107;

    // 0x41c2d9bf8ed01944: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1108;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1108;

    // 0x41c2d9bf8ed01946: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1109;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1109;

    // 0x41c2d9bf8ed01948: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1110;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1110;

    // 0x41c2d9bf8ed0194a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1111;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1111;

    // 0x41c2d9bf8ed0194c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1112;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1112;

    // 0x41c2d9bf8ed0194e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t1113;
    *(uint8_t*)0x41c2d9bf8ed018fe = t1113;
```
