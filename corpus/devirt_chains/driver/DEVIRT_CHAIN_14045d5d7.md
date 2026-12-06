# Devirtualized pseudocode — chain driver_14045d5d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045d5d7` |
| seed | `0xfb33f3d5c8421689` |
| insns_emulated | `4000` |
| expected_insns | `5276` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1415d761f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3441 |
| raw mem_writes | 3589 |
| stmts after lifting | 7030 |
| constant-only writes before fold | 4588 |
| constant-only writes after fold  | 4588 |
| byte-stores coalesced | 368 |
| stmts killed by DCE | 3439 |
| CSE duplicate RHS avoided | 160 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x8645ec2ba1e08a8f
   rcx = 0x79ba93d35e3f6321
   rdx = 0x0
   r12 = 0x0
   r13 = 0xf3ae7ce1
   rsp = 0x7fff001feca0
   rip = 0x1415d7622
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = zext<?>(v3062)
    t4 = concat(extract<63:8>(v3063), 0x1)
    t5 = (v3916 - v3918)
    t6 = (v3889 - v3918)
    t7 = (v3948 + v3940)
    t8 = (v3950 + v3958)
    t9 = zext<?>(v7886)
   t10 = zext<?>(v7889)
   t11 = zext<?>(v7899)
   t12 = zext<?>(v7914)
   t13 = zext<?>(v7917)
   t14 = zext<?>(v7925)
   t15 = zext<?>(v7940)
   t16 = zext<?>(v7952)
   t17 = zext<?>(v7960)
   t18 = zext<?>(v7972)
   t19 = zext<?>(v7981)
   t20 = zext<?>(v7997)
   t21 = zext<?>(v8005)
   t22 = zext<?>(v8133)
   t23 = zext<?>(v8161)
   t24 = zext<?>(v8184)
   t25 = zext<?>(v8199)
   t26 = zext<?>(v8211)
   t27 = zext<?>(v8219)
   t28 = zext<?>(v8228)
   t29 = zext<?>(v8237)
   t30 = zext<?>(v8246)
   t31 = zext<?>(v8249)
   t32 = zext<?>(v8262)
   t33 = zext<?>(v8270)
   t34 = zext<?>(v8278)
   t35 = zext<?>(v8319)
   t36 = zext<?>(v8340)
   t37 = zext<?>(v8375)
   t38 = concat(0x0, (((~(v8408) & ~(v8412)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v8424)
   t40 = zext<?>(v8435)
   t41 = zext<?>(v8494)
   t42 = concat(extract<63:16>(v8517), (extract<15:0>(v8424) + zext<?>(v8511)))
   t43 = zext<?>(v8527)
   t44 = zext<?>(v8536)
   t45 = concat(0x0, (((~(v8553) & ~(v8557)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v8561)
   t47 = zext<?>(v8572)
   t48 = zext<?>(v8581)
   t49 = zext<?>(v8592)
   t50 = zext<?>(v8600)
   t51 = zext<?>(v8608)
   t52 = zext<?>(v8616)
   t53 = concat(0x0, (((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v8670)
   t55 = concat(0x0, ((v8685 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v8689)
   t57 = zext<?>(v8697)
   t58 = zext<?>(v8705)
   t59 = zext<?>(v8710)
   t60 = zext<?>(v8715)
   t61 = (v8724 >> 0x1a)
   t62 = zext<?>(v8735)
   t63 = zext<?>(v8747)
   t64 = zext<?>(v8757)
   t65 = zext<?>(v8767)
   t66 = zext<?>(v8775)
   t67 = concat(0x0, (((~(v8791) & ~(v8795)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v8799)
   t69 = zext<?>(v8808)
   t70 = zext<?>(v8817)
   t71 = zext<?>(v8834)
   t72 = zext<?>(v8843)
   t73 = zext<?>(v8857)
   t74 = zext<?>(v8865)
   t75 = zext<?>(v8916)
   t76 = zext<?>(v9015)
   t77 = concat(0x0, (((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v9047)
   t79 = concat(extract<63:16>(v9048), (extract<15:0>(v8559) | extract<15:0>(v8536)))
   t80 = concat(0x0, ((v9055 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v9059)
   t82 = zext<?>(v9067)
   t83 = zext<?>(v9089)
   t84 = concat(extract<63:16>(v9005), (extract<15:0>(v8916) + zext<?>(v9077)))
   t85 = zext<?>(v9100)
   t86 = zext<?>(v9109)
   t87 = zext<?>(v9119)
   t88 = zext<?>(v9127)
   t89 = zext<?>(v9130)
   t90 = (v10958 & v10954)
   t91 = (v10960 | v10967)
   t92 = (v11006 * v10969)
   t93 = zext<?>(v11039)
   t94 = zext<?>(v11042)
   t95 = zext<?>(v11050)
   t96 = (v11086 * v11051)
   t97 = (v11123 + v11106)
   t98 = (v11127 + v11026)
   t99 = zext<?>(v11353)
  t100 = zext<?>(v11358)
  t101 = zext<?>(v11366)
  t102 = zext<?>(v11369)
  t103 = (v11377 >> 0x18)
  t104 = zext<?>(v11399)
  t105 = zext<?>(v11402)
  t106 = zext<?>(v11418)
  t107 = (v11419 << 0x18)
  t108 = (v11429 | v11370)
  t109 = zext<?>(v11443)
  t110 = (v11379 >> 0x30)
  t111 = zext<?>(v11477)
  t112 = concat(extract<63:16>(v11478), (extract<15:0>(v11451) + zext<?>(v11471)))
  t113 = zext<?>(v11489)
  t114 = (v11490 << 0x30)
  t115 = (v11436 & v11499)
  t116 = (v11501 | v11492)
  t117 = (v11526 - v11508)
  t118 = (v11551 - v11508)
  t119 = (v11553 - v11536)
  t120 = zext<?>(v11910)
  t121 = zext<?>(v11918)
  t122 = zext<?>(v11929)
  t123 = zext<?>(v11940)
  t124 = zext<?>(v12079)
  t125 = zext<?>(v12094)
  t126 = zext<?>(v12109)
  t127 = zext<?>(v12128)
  t128 = zext<?>(v12143)
  t129 = zext<?>(v12158)
  t130 = concat(0x0, (((~(v13051) & ~(v13055)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v13446)
  t132 = zext<?>(v13479)
  t133 = concat(0x0, ((v13539 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v13664)
  t135 = zext<?>(v13701)
  t136 = zext<?>(v13720)
  t137 = zext<?>(v13752)
  t138 = zext<?>(v13781)
  t139 = concat(0x0, (((~(v13811) & ~(v13815)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v13819)
  t141 = zext<?>(v13829)
  t142 = zext<?>(v13843)
  t143 = zext<?>(v13852)
  t144 = zext<?>(v13875)
  t145 = zext<?>(v13888)
  t146 = zext<?>(v13903)
  t147 = zext<?>(v13912)
  t148 = zext<?>(v13921)
  t149 = zext<?>(v13936)
  t150 = zext<?>(v13944)
  t151 = concat(0x0, (((~(v14952) & ~(v14956)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v14960)
  t153 = zext<?>(v14965)
  t154 = concat(0x0, ((v14986 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v14990)
  t156 = zext<?>(v14998)
  t157 = zext<?>(v15354)
  t158 = concat(0x0, ((v15399 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v15403)
  t160 = concat(0x0, ((v15422 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v15430)
  t162 = zext<?>(v15562)
  t163 = zext<?>(v15570)
  t164 = zext<?>(v15590)
  t165 = zext<?>(v15598)
  t166 = zext<?>(v15601)
  t167 = zext<?>(v15611)
  t168 = zext<?>(v15614)
  t169 = zext<?>(v15622)
  t170 = concat(0x0, ((v15645 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v15649)
  t172 = (v15744 + v15742)
  t173 = concat(0x0, (((~(v15668) & ~(v15672)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v15750)
  t175 = zext<?>(v15758)
  t176 = zext<?>(v15767)
  t177 = zext<?>(v15776)
  t178 = zext<?>(v15789)
  t179 = zext<?>(v15797)
  t180 = zext<?>(v15805)
  t181 = zext<?>(v15808)
  t182 = zext<?>(v15828)
  t183 = zext<?>(v15839)
  t184 = concat(0x0, ((v15856 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v15866)
  t186 = (v15875 << 0x18)
  t187 = (v15877 | v15840)
  t188 = concat(0x0, ((v15903 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v15907)
  t190 = zext<?>(v15915)
  t191 = (v15916 << 0x30)
  t192 = (v15884 & v15931)
  t193 = (v15933 | v15924)
  t194 = (v15947 - v15940)
  t195 = (v15940 - v15957)
  t196 = (v15967 + v15959)
  t197 = (v17649 * v17651)
  t198 = (v17685 * v17683)
  t199 = (v17687 + v17653)
  t200 = (v17679 * v17647)
  t201 = (v17703 * v17651)
  t202 = (v17705 * v17683)
  t203 = (v17707 + v17699)
  t204 = (v17711 + v17699)
  t205 = (v18023 - v18021)
  t206 = (v18037 * v18021)
  t207 = (v18102 * v10969)
  t208 = (v18122 + v18124)
  t209 = (v18136 + v18124)
  t210 = (v18217 + v18209)
  t211 = concat(extract<63:8>(v18209), 0x1)
  t212 = concat(extract<63:8>(v18209), 0x0)
  t213 = (v18502 - v18504)
  t214 = (v18516 + v18504)
  t215 = (v18539 - v18541)
  t216 = (v18551 + v18541)
  t217 = (v19446 - v19448)
  t218 = (v19458 + v19448)
  t219 = (v19481 * v11051)
  t220 = (v19501 + v3375)
  t221 = (v19558 * v19560)
  t222 = (v19574 * v19572)
  t223 = (v19576 + v19562)
  t224 = (v19568 * v19556)
  t225 = (v19716 * v19560)
  t226 = (v19722 + v19718)
  t227 = (v19724 + v19588)
  t228 = (v19712 + v19718)
  t229 = (v19770 + v19762)
  t230 = (v19572 * v19560)
  t231 = (v19784 * v19560)
  t232 = (v19772 + v19754)
  t233 = (v19780 + v19754)
  t234 = (v19786 + v19754)
  t235 = (v20533 - v20386)
  t236 = (v20556 + v20535)
  t237 = (v20571 + v20563)
  t238 = (v20611 * v20598)
  t239 = (v20525 ^ v19230)
  t240 = zext<?>(v20654)
  t241 = zext<?>(v20657)
  t242 = zext<?>(v20674)
  t243 = zext<?>(v20677)
  t244 = (v20685 >> 0x1f)
  t245 = zext<?>(v20716)
  t246 = zext<?>(v20719)
  t247 = zext<?>(v20744)
  t248 = zext<?>(v20747)
  t249 = (v20748 << 0x1f)
  t250 = (v20678 | v20758)
  t251 = zext<?>(v20772)
  t252 = (v20780 >> 0x3e)
  t253 = concat(extract<63:8>(v20782), (extract<7:0>(v20782) + zext<?>(v20802)))
  t254 = zext<?>(v20817)
  t255 = (v20818 << 0x3e)
  t256 = (v20765 & v20827)
  t257 = (v20849 * v20836)
  t258 = zext<?>(v20855)
  t259 = (v20860 ^ v20858)
  t260 = (v20862 * v20858)
  t261 = (v20873 >> 0x3c)
  t262 = (v20882 >> 0x20)
  t263 = (v20884 >> (zext<64>(extract<7:0>(v20875)) & 0x3f))
  t264 = (v20829 | v20820)
  t265 = (v20891 ^ v20869)
  t266 = (v20905 * v20858)
  t267 = (v20918 ^ v20916)
  t268 = (v20920 * v20916)
  t269 = (v20931 >> 0x3c)
  t270 = (v20940 >> 0x20)
  t271 = (v20942 >> (zext<64>(extract<7:0>(v20933)) & 0x3f))
  t272 = (v20949 ^ v20927)
  t273 = (v20956 * v20916)
  t274 = (v20912 ^ v20963)
  t275 = (v20974 ^ v20967)
  t276 = (v20985 ^ v20983)
  t277 = (v20987 * v20983)
  t278 = (v20998 >> 0x3c)
  t279 = (v21007 >> 0x20)
  t280 = (v21009 >> (zext<64>(extract<7:0>(v21000)) & 0x3f))
  t281 = (v21016 ^ v20994)
  t282 = (v21023 * v20983)
  t283 = (v21030 ^ v20963)
  t284 = (v21041 ^ v21034)
  t285 = (v20856 ^ v21050)
  t286 = (v21052 * v21050)
  t287 = (v21063 >> 0x3c)
  t288 = (v21072 >> 0x20)
  t289 = (v21074 >> (zext<64>(extract<7:0>(v21065)) & 0x3f))
  t290 = (v21043 | v20976)
  t291 = (v21081 ^ v21059)
  t292 = (v21095 * v21050)
  t293 = (v21102 ^ v20963)
  t294 = (v21113 ^ v21106)
  t295 = (v21122 - v20898)
  t296 = (v21115 | v21088)
  t297 = concat(extract<63:8>(v21106), ((v21137 == 0) ? 0x1 : 0x0))
  t298 = zext<?>(v21143)
  t299 = zext<?>(v21146)
  t300 = zext<?>(v21154)
  t301 = zext<?>(v21157)
  t302 = concat(0x0, ((v21172 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v21176)
  t304 = zext<?>(v21190)
  t305 = zext<?>(v21198)
  t306 = concat(0x0, ((v21219 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v21223)
  t308 = zext<?>(v21233)
  t309 = zext<?>(v21244)
  t310 = concat(0x0, ((v21261 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v21397)
  t312 = zext<?>(v21405)
  t313 = zext<?>(v21408)
  t314 = zext<?>(v21416)
  t315 = zext<?>(v21424)
  t316 = zext<?>(v21432)
  t317 = zext<?>(v21435)
  t318 = concat(extract<63:8>(v21454), (extract<7:0>(v21435) ^ extract<7:0>(v21424)))
  t319 = concat(extract<63:8>(v21454), ((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)))
  t320 = concat(extract<63:8>(v21454), (((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)))
  t321 = concat(extract<63:8>(v21454), ((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1))
  t322 = concat(extract<63:8>(v21454), (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0)))
  t323 = concat(extract<63:8>(v21491), (extract<7:0>(v21435) ^ (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0))))
  t324 = concat(extract<63:8>(v21491), ((extract<7:0>(v21435) ^ (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0))) & extract<7:0>(v21435)))
  t325 = concat(extract<63:8>(v21491), (((extract<7:0>(v21435) ^ (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0))) & extract<7:0>(v21435)) ^ (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0))))
  t326 = zext<?>(v21515)
  t327 = (v21124 * v21516)
  t328 = (v21533 - v20898)
  t329 = (v20898 + v21529)
  t330 = (v21535 - v21529)
  t331 = concat(extract<63:8>(v21570), 0x0)
  t332 = concat(extract<63:8>(v21570), 0x7)
  t333 = (v24159 * v24221)
  t334 = (v24167 - v24223)
  t335 = (v24223 + v24235)
  t336 = zext<?>(v24259)
  t337 = zext<?>(v24264)
  t338 = zext<?>(v24274)
  t339 = zext<?>(v24279)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2403)
  t404 = extract<55:48>(v2403)
  t405 = extract<47:40>(v2403)
  t406 = extract<39:32>(v2403)
  t407 = extract<31:24>(v2403)
  t408 = extract<23:16>(v2403)
  t409 = extract<15:8>(v2403)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v2792)
  t425 = extract<55:48>(v2792)
  t426 = extract<47:40>(v2792)
  t427 = extract<39:32>(v2792)
  t428 = extract<31:24>(v2792)
  t429 = extract<23:16>(v2792)
  t430 = extract<15:8>(v2792)
  t431 = extract<31:0>(v2891)
  t432 = extract<63:56>(v3232)
  t433 = extract<55:48>(v3232)
  t434 = extract<47:40>(v3232)
  t435 = extract<39:32>(v3232)
  t436 = extract<31:24>(v3232)
  t437 = extract<23:16>(v3232)
  t438 = extract<15:8>(v3232)
  t439 = extract<63:56>(v3245)
  t440 = extract<55:48>(v3245)
  t441 = extract<47:40>(v3245)
  t442 = extract<39:32>(v3245)
  t443 = extract<31:24>(v3245)
  t444 = extract<23:16>(v3245)
  t445 = extract<15:8>(v3245)
  t446 = extract<63:56>(v3271)
  t447 = extract<55:48>(v3271)
  t448 = extract<47:40>(v3271)
  t449 = extract<39:32>(v3271)
  t450 = extract<31:24>(v3271)
  t451 = extract<23:16>(v3271)
  t452 = extract<15:8>(v3271)
  t453 = extract<63:56>(v3310)
  t454 = extract<55:48>(v3310)
  t455 = extract<47:40>(v3310)
  t456 = extract<39:32>(v3310)
  t457 = extract<31:24>(v3310)
  t458 = extract<23:16>(v3310)
  t459 = extract<15:8>(v3310)
  t460 = extract<63:56>(v3323)
  t461 = extract<55:48>(v3323)
  t462 = extract<47:40>(v3323)
  t463 = extract<39:32>(v3323)
  t464 = extract<31:24>(v3323)
  t465 = extract<23:16>(v3323)
  t466 = extract<15:8>(v3323)
  t467 = extract<63:56>(v3336)
  t468 = extract<55:48>(v3336)
  t469 = extract<47:40>(v3336)
  t470 = extract<39:32>(v3336)
  t471 = extract<31:24>(v3336)
  t472 = extract<23:16>(v3336)
  t473 = extract<15:8>(v3336)
  t474 = extract<63:56>(v3362)
  t475 = extract<55:48>(v3362)
  t476 = extract<47:40>(v3362)
  t477 = extract<39:32>(v3362)
  t478 = extract<31:24>(v3362)
  t479 = extract<23:16>(v3362)
  t480 = extract<15:8>(v3362)
  t481 = extract<63:56>(v3375)
  t482 = extract<55:48>(v3375)
  t483 = extract<47:40>(v3375)
  t484 = extract<39:32>(v3375)
  t485 = extract<31:24>(v3375)
  t486 = extract<23:16>(v3375)
  t487 = extract<15:8>(v3375)
  t488 = extract<63:56>(v3388)
  t489 = extract<55:48>(v3388)
  t490 = extract<47:40>(v3388)
  t491 = extract<39:32>(v3388)
  t492 = extract<31:24>(v3388)
  t493 = extract<23:16>(v3388)
  t494 = extract<15:8>(v3388)
  t495 = extract<31:0>(v7884)
  t496 = (v7886 >> 0x2)
  t497 = (v7889 & 0xfff)
  t498 = extract<31:24>(v7899)
  t499 = extract<23:16>(v7899)
  t500 = extract<15:8>(v7899)
  t501 = (v7914 >> 0xe)
  t502 = (v7917 & 0xfff)
  t503 = extract<31:24>(v7925)
  t504 = extract<23:16>(v7925)
  t505 = extract<15:8>(v7925)
  t506 = (v7899 * 0x54)
  t507 = extract<31:24>(v7940)
  t508 = extract<23:16>(v7940)
  t509 = extract<15:8>(v7940)
  t510 = (v7940 << 0xc)
  t511 = (v7899 * 0xb01)
  t512 = extract<31:24>(v7960)
  t513 = extract<23:16>(v7960)
  t514 = extract<15:8>(v7960)
  t515 = (v7952 + v7960)
  t516 = (v7925 * 0xb01)
  t517 = extract<63:56>(v7982)
  t518 = extract<55:48>(v7982)
  t519 = extract<47:40>(v7982)
  t520 = extract<39:32>(v7982)
  t521 = extract<31:24>(v7981)
  t522 = extract<23:16>(v7981)
  t523 = extract<15:8>(v7981)
  t524 = (v7981 << 0xc)
  t525 = (v7997 + v7972)
  t526 = (v7972 & 0xffffff)
  t527 = extract<31:24>(v8133)
  t528 = extract<23:16>(v8133)
  t529 = extract<15:8>(v8133)
  t530 = extract<63:56>(v8014)
  t531 = extract<55:48>(v8014)
  t532 = extract<47:40>(v8014)
  t533 = extract<39:32>(v8014)
  t534 = extract<31:24>(v8005)
  t535 = extract<23:16>(v8005)
  t536 = extract<15:8>(v8005)
  t537 = (v8005 & 0xffffff)
  t538 = extract<63:56>(v8162)
  t539 = extract<55:48>(v8162)
  t540 = extract<47:40>(v8162)
  t541 = extract<39:32>(v8162)
  t542 = extract<31:24>(v8161)
  t543 = extract<23:16>(v8161)
  t544 = extract<15:8>(v8161)
  t545 = (v8005 & 0x7ff)
  t546 = extract<31:24>(v8184)
  t547 = extract<23:16>(v8184)
  t548 = extract<15:8>(v8184)
  t549 = extract<7:0>(v8184)
  t550 = (v8005 & 0x147)
  t551 = (v8211 + v8211)
  t552 = (0x147 + v8005)
  t553 = -(v8219)
  t554 = extract<31:0>((v8041 + v8238))
  t555 = (v8246 + 0x147)
  t556 = (v8228 & 0x7ff)
  t557 = (v8249 & 0x7ff)
  t558 = (v8161 >> 0xb)
  t559 = extract<63:56>(v8320)
  t560 = extract<55:48>(v8320)
  t561 = extract<47:40>(v8320)
  t562 = extract<39:32>(v8320)
  t563 = extract<31:24>(v8319)
  t564 = extract<23:16>(v8319)
  t565 = extract<15:8>(v8319)
  t566 = (v8319 & 0x7ff)
  t567 = extract<31:24>(v8340)
  t568 = extract<23:16>(v8340)
  t569 = extract<15:8>(v8340)
  t570 = extract<7:0>(v8340)
  t571 = (v8161 >> 0xa)
  t572 = extract<31:24>(v8375)
  t573 = extract<23:16>(v8375)
  t574 = extract<15:8>(v8375)
  t575 = -(extract<15:0>(v8199))
  t576 = (v8319 + extract<31:0>(v8414))
  t577 = (v8424 & 0x7ff)
  t578 = extract<31:24>(v8435)
  t579 = extract<23:16>(v8435)
  t580 = extract<15:8>(v8435)
  t581 = extract<31:24>(v8494)
  t582 = extract<23:16>(v8494)
  t583 = extract<15:8>(v8494)
  t584 = (extract<15:0>(v8270) - extract<15:0>(v8262))
  t585 = (v8424 + v8424)
  t586 = (v8527 & 0x1f0)
  t587 = (extract<15:0>(v8278) - extract<15:0>(v8270))
  t588 = (extract<31:0>(v8519) + 0xf8)
  t589 = (v8561 - extract<31:0>(v8559))
  t590 = (v8572 - v8536)
  t591 = (v8581 << 0xb)
  t592 = (v8592 | v8278)
  t593 = (v8561 & 0x7ff)
  t594 = (v8581 & 0x7ff)
  t595 = extract<31:24>(v8616)
  t596 = extract<23:16>(v8616)
  t597 = extract<15:8>(v8616)
  t598 = -(extract<15:0>(v8435))
  t599 = extract<31:0>((v8414 + v8668))
  t600 = (v8670 & 0x7ff)
  t601 = (extract<31:0>(v8687) & extract<31:0>(v8414))
  t602 = (v8689 | extract<31:0>(v8666))
  t603 = (v7899 * 0xfd6)
  t604 = (v7925 * 0x54)
  t605 = (v8710 + v8705)
  t606 = (extract<31:0>(v8726) & 0xff)
  t607 = (v8161 >> 0x16)
  t608 = (v7940 >> 0xc)
  t609 = (v7981 >> 0xc)
  t610 = (v8735 * 0xb01)
  t611 = (v7960 - v8133)
  t612 = (v8775 + v8715)
  t613 = (v8767 + v8757)
  t614 = (v8808 + v8799)
  t615 = (v8161 - v8133)
  t616 = ((v8817 + extract<31:0>(v8797)) + zext<?>(v8828))
  t617 = extract<31:0>((v8748 + (v8835 * 0x4)))
  t618 = extract<63:56>(v8844)
  t619 = extract<55:48>(v8844)
  t620 = extract<47:40>(v8844)
  t621 = extract<39:32>(v8844)
  t622 = extract<31:24>((v8748 + (v8835 * 0x4)))
  t623 = extract<23:16>((v8748 + (v8835 * 0x4)))
  t624 = extract<15:8>((v8748 + (v8835 * 0x4)))
  t625 = (v8161 >> 0x15)
  t626 = extract<31:0>((v8858 + (v8835 * 0x8)))
  t627 = extract<31:24>((v8858 + (v8835 * 0x8)))
  t628 = extract<23:16>((v8858 + (v8835 * 0x8)))
  t629 = extract<15:8>((v8858 + (v8835 * 0x8)))
  t630 = (v8843 + v8697)
  t631 = (v8916 & 0x1a9)
  t632 = (extract<15:0>(v8616) - extract<15:0>(v8608))
  t633 = extract<31:0>(v8559)
  t634 = (extract<31:0>(v9057) & extract<31:0>(v8559))
  t635 = (v9059 | extract<31:0>(v9038))
  t636 = (extract<15:0>(v8608) - extract<15:0>(v8494))
  t637 = extract<31:0>((v9068 + (v9016 * 0x2)))
  t638 = (extract<31:0>(v9092) - v9089)
  t639 = (v9100 << 0x16)
  t640 = (v8600 & 0x3fffff)
  t641 = extract<31:0>((v9110 + v9120))
  t642 = (v9127 + 0x6a400000)
  t643 = extract<31:24>(v9130)
  t644 = extract<23:16>(v9130)
  t645 = extract<15:8>(v9130)
  t646 = extract<63:56>(v10969)
  t647 = extract<55:48>(v10969)
  t648 = extract<47:40>(v10969)
  t649 = extract<39:32>(v10969)
  t650 = extract<31:24>(v10969)
  t651 = extract<23:16>(v10969)
  t652 = extract<15:8>(v10969)
  t653 = extract<63:56>(v11018)
  t654 = extract<55:48>(v11018)
  t655 = extract<47:40>(v11018)
  t656 = extract<39:32>(v11018)
  t657 = extract<31:24>(v11018)
  t658 = extract<23:16>(v11018)
  t659 = extract<15:8>(v11018)
  t660 = extract<31:0>(v10956)
  t661 = (v11039 & 0xffffff00)
  t662 = (v11042 | 0x1)
  t663 = extract<63:56>(v11051)
  t664 = extract<55:48>(v11051)
  t665 = extract<47:40>(v11051)
  t666 = extract<39:32>(v11051)
  t667 = extract<31:24>(v11050)
  t668 = extract<23:16>(v11050)
  t669 = extract<15:8>(v11050)
  t670 = extract<63:56>(v11098)
  t671 = extract<55:48>(v11098)
  t672 = extract<47:40>(v11098)
  t673 = extract<39:32>(v11098)
  t674 = extract<31:24>(v11098)
  t675 = extract<23:16>(v11098)
  t676 = extract<15:8>(v11098)
  t677 = extract<63:56>(v11313)
  t678 = extract<55:48>(v11313)
  t679 = extract<47:40>(v11313)
  t680 = extract<39:32>(v11313)
  t681 = extract<31:24>(v11313)
  t682 = extract<23:16>(v11313)
  t683 = extract<15:8>(v11313)
  t684 = extract<63:56>(v11332)
  t685 = extract<55:48>(v11332)
  t686 = extract<47:40>(v11332)
  t687 = extract<39:32>(v11332)
  t688 = extract<31:24>(v11332)
  t689 = extract<23:16>(v11332)
  t690 = extract<15:8>(v11332)
  t691 = extract<31:0>(v11351)
  t692 = (v11353 & 0xffffff)
  t693 = extract<31:0>((0xc + v11351))
  t694 = (v11366 & 0xffffff)
  t695 = extract<63:56>(v11381)
  t696 = extract<55:48>(v11381)
  t697 = extract<47:40>(v11381)
  t698 = extract<39:32>(v11381)
  t699 = extract<31:24>(v11381)
  t700 = extract<23:16>(v11381)
  t701 = extract<15:8>(v11381)
  t702 = extract<31:0>(v11381)
  t703 = (v11399 & 0xffffff)
  t704 = (v11369 - v11358)
  t705 = (extract<31:0>(v11381) + zext<?>(v11412))
  t706 = (v11418 & 0xffffff)
  t707 = extract<63:56>(v11451)
  t708 = extract<55:48>(v11451)
  t709 = extract<47:40>(v11451)
  t710 = extract<39:32>(v11451)
  t711 = extract<31:24>(v11451)
  t712 = extract<23:16>(v11451)
  t713 = extract<15:8>(v11451)
  t714 = (v11443 - v11402)
  t715 = extract<31:0>(v11451)
  t716 = (extract<15:0>(v11451) + zext<?>(v11471))
  t717 = zext<?>(v11488)
  t718 = extract<63:56>(v11508)
  t719 = extract<55:48>(v11508)
  t720 = extract<47:40>(v11508)
  t721 = extract<39:32>(v11508)
  t722 = extract<31:24>(v11508)
  t723 = extract<23:16>(v11508)
  t724 = extract<15:8>(v11508)
  t725 = extract<63:56>(v11536)
  t726 = extract<55:48>(v11536)
  t727 = extract<47:40>(v11536)
  t728 = extract<39:32>(v11536)
  t729 = extract<31:24>(v11536)
  t730 = extract<23:16>(v11536)
  t731 = extract<15:8>(v11536)
  t732 = extract<63:56>(v11569)
  t733 = extract<55:48>(v11569)
  t734 = extract<47:40>(v11569)
  t735 = extract<39:32>(v11569)
  t736 = extract<31:24>(v11569)
  t737 = extract<23:16>(v11569)
  t738 = extract<15:8>(v11569)
  t739 = (v8005 & 0x129)
  t740 = (v11910 + v11910)
  t741 = (v8005 + 0x129)
  t742 = (v11929 - v11918)
  t743 = extract<31:24>(v12079)
  t744 = extract<23:16>(v12079)
  t745 = extract<15:8>(v12079)
  t746 = extract<31:24>(v12094)
  t747 = extract<23:16>(v12094)
  t748 = extract<15:8>(v12094)
  t749 = extract<7:0>(v12094)
  t750 = extract<63:56>(v12110)
  t751 = extract<55:48>(v12110)
  t752 = extract<47:40>(v12110)
  t753 = extract<39:32>(v12110)
  t754 = extract<31:24>(v12109)
  t755 = extract<23:16>(v12109)
  t756 = extract<15:8>(v12109)
  t757 = extract<31:24>(v12128)
  t758 = extract<23:16>(v12128)
  t759 = extract<15:8>(v12128)
  t760 = extract<7:0>(v12128)
  t761 = (v11929 & 0x7ff)
  t762 = extract<31:24>(v12143)
  t763 = extract<23:16>(v12143)
  t764 = extract<15:8>(v12143)
  t765 = (v11940 & 0x7ff)
  t766 = extract<31:24>(v12158)
  t767 = extract<23:16>(v12158)
  t768 = extract<15:8>(v12158)
  t769 = extract<7:0>(v12158)
  t770 = extract<63:56>(v12234)
  t771 = extract<55:48>(v12234)
  t772 = extract<47:40>(v12234)
  t773 = extract<39:32>(v12234)
  t774 = -(extract<15:0>(v12079))
  t775 = extract<31:0>(v13057)
  t776 = (v8319 + extract<31:0>(v13057))
  t777 = (v13446 & 0x7ff)
  t778 = extract<31:24>(v13479)
  t779 = extract<23:16>(v13479)
  t780 = extract<15:8>(v13479)
  t781 = (v12143 - 0x129)
  t782 = (v12109 >> 0xa)
  t783 = extract<63:56>(v13682)
  t784 = extract<55:48>(v13682)
  t785 = extract<47:40>(v13682)
  t786 = extract<39:32>(v13682)
  t787 = extract<31:0>((v13665 + (v13682 * 0x2)))
  t788 = extract<31:24>(v13720)
  t789 = extract<23:16>(v13720)
  t790 = extract<15:8>(v13720)
  t791 = extract<63:56>(v13753)
  t792 = extract<55:48>(v13753)
  t793 = extract<47:40>(v13753)
  t794 = extract<39:32>(v13753)
  t795 = extract<31:24>(v13752)
  t796 = extract<23:16>(v13752)
  t797 = extract<15:8>(v13752)
  t798 = extract<63:56>(v13782)
  t799 = extract<55:48>(v13782)
  t800 = extract<47:40>(v13782)
  t801 = extract<39:32>(v13782)
  t802 = extract<31:24>(v13781)
  t803 = extract<23:16>(v13781)
  t804 = extract<15:8>(v13781)
  t805 = (extract<15:0>(v12158) - extract<15:0>(v12143))
  t806 = extract<31:0>(v13817)
  t807 = extract<31:0>((v13771 + v13545))
  t808 = extract<63:56>(v13830)
  t809 = extract<55:48>(v13830)
  t810 = extract<47:40>(v13830)
  t811 = extract<39:32>(v13830)
  t812 = extract<31:24>((v13771 + v13545))
  t813 = extract<23:16>((v13771 + v13545))
  t814 = extract<15:8>((v13771 + v13545))
  t815 = (v13446 + v13446)
  t816 = (v13843 & 0x28c)
  t817 = extract<63:56>(v13853)
  t818 = extract<55:48>(v13853)
  t819 = extract<47:40>(v13853)
  t820 = extract<39:32>(v13853)
  t821 = extract<31:24>(v13852)
  t822 = extract<23:16>(v13852)
  t823 = extract<15:8>(v13852)
  t824 = (0x546 + v13829)
  t825 = (v13875 & 0x7ff)
  t826 = extract<31:24>(v13888)
  t827 = extract<23:16>(v13888)
  t828 = extract<15:8>(v13888)
  t829 = (v13875 - v13819)
  t830 = (v13903 - v13852)
  t831 = (0x7ff & v13912)
  t832 = extract<31:24>(v13921)
  t833 = extract<23:16>(v13921)
  t834 = extract<15:8>(v13921)
  t835 = (v13912 << 0xb)
  t836 = (v13936 | v12158)
  t837 = extract<63:56>(v13945)
  t838 = extract<55:48>(v13945)
  t839 = extract<47:40>(v13945)
  t840 = extract<39:32>(v13945)
  t841 = extract<31:24>(v13944)
  t842 = extract<23:16>(v13944)
  t843 = extract<15:8>(v13944)
  t844 = -(extract<15:0>(v13479))
  t845 = (v8319 + v14960)
  t846 = (v14965 & 0x7ff)
  t847 = (extract<31:0>(v14988) & v14960)
  t848 = (v14990 | extract<31:0>(v14958))
  t849 = (v8843 + v14998)
  t850 = (extract<31:0>((v13771 + v13545)) & 0x7ff)
  t851 = (extract<31:0>(v15401) & concat(v13552, v13553, v13554, v13555))
  t852 = (v13888 - 0x546)
  t853 = (extract<31:0>(v15428) | v15403)
  t854 = (v13752 >> 0xa)
  t855 = extract<31:0>((v15563 + (v15552 * 0x2)))
  t856 = (v13781 >> 0xa)
  t857 = extract<31:0>((v15591 + (v15580 * 0x2)))
  t858 = (v15598 & 0x273)
  t859 = (v13852 | v15611)
  t860 = -(v15614)
  t861 = (v15622 & 0x7ff)
  t862 = (extract<31:0>(v15647) & v15611)
  t863 = (extract<15:0>(v13921) - extract<15:0>(v13888))
  t864 = (extract<31:0>(v15748) | v15649)
  t865 = (v15750 + v15601)
  t866 = (v15354 + v15430)
  t867 = (v15767 - v15758)
  t868 = (v13944 & 0x3fffff)
  t869 = (v15776 << 0x16)
  t870 = extract<31:0>((v15798 + v15790))
  t871 = (v15805 + 0x4e400000)
  t872 = extract<31:24>(v15808)
  t873 = extract<23:16>(v15808)
  t874 = extract<15:8>(v15808)
  t875 = (extract<31:0>(v15826) + 0x8)
  t876 = (v15828 & 0xffffff)
  t877 = (v15839 - 0x8)
  t878 = (extract<31:0>(v15864) + extract<31:0>(v15862))
  t879 = (v15866 & 0xffffff)
  t880 = (extract<31:0>(v15905) & extract<31:0>(v15862))
  t881 = (v15907 + extract<31:0>(v11451))
  t882 = extract<63:56>(v17779)
  t883 = extract<55:48>(v17779)
  t884 = extract<47:40>(v17779)
  t885 = extract<39:32>(v17779)
  t886 = extract<31:24>(v17779)
  t887 = extract<23:16>(v17779)
  t888 = extract<15:8>(v17779)
  t889 = extract<63:56>(v17881)
  t890 = extract<55:48>(v17881)
  t891 = extract<47:40>(v17881)
  t892 = extract<39:32>(v17881)
  t893 = extract<31:24>(v17881)
  t894 = extract<23:16>(v17881)
  t895 = extract<15:8>(v17881)
  t896 = extract<63:56>(v18083)
  t897 = extract<55:48>(v18083)
  t898 = extract<47:40>(v18083)
  t899 = extract<39:32>(v18083)
  t900 = extract<31:24>(v18083)
  t901 = extract<23:16>(v18083)
  t902 = extract<15:8>(v18083)
  t903 = extract<63:56>(v18267)
  t904 = extract<55:48>(v18267)
  t905 = extract<47:40>(v18267)
  t906 = extract<39:32>(v18267)
  t907 = extract<31:24>(v18267)
  t908 = extract<23:16>(v18267)
  t909 = extract<15:8>(v18267)
  t910 = extract<63:56>(v18370)
  t911 = extract<55:48>(v18370)
  t912 = extract<47:40>(v18370)
  t913 = extract<39:32>(v18370)
  t914 = extract<31:24>(v18370)
  t915 = extract<23:16>(v18370)
  t916 = extract<15:8>(v18370)
  t917 = extract<63:56>(v18520)
  t918 = extract<55:48>(v18520)
  t919 = extract<47:40>(v18520)
  t920 = extract<39:32>(v18520)
  t921 = extract<31:24>(v18520)
  t922 = extract<23:16>(v18520)
  t923 = extract<15:8>(v18520)
  t924 = extract<63:56>(v18555)
  t925 = extract<55:48>(v18555)
  t926 = extract<47:40>(v18555)
  t927 = extract<39:32>(v18555)
  t928 = extract<31:24>(v18555)
  t929 = extract<23:16>(v18555)
  t930 = extract<15:8>(v18555)
  t931 = extract<63:56>(v19141)
  t932 = extract<55:48>(v19141)
  t933 = extract<47:40>(v19141)
  t934 = extract<39:32>(v19141)
  t935 = extract<31:24>(v19141)
  t936 = extract<23:16>(v19141)
  t937 = extract<15:8>(v19141)
  t938 = extract<63:56>(v19154)
  t939 = extract<55:48>(v19154)
  t940 = extract<47:40>(v19154)
  t941 = extract<39:32>(v19154)
  t942 = extract<31:24>(v19154)
  t943 = extract<23:16>(v19154)
  t944 = extract<15:8>(v19154)
  t945 = extract<63:56>(v19180)
  t946 = extract<55:48>(v19180)
  t947 = extract<47:40>(v19180)
  t948 = extract<39:32>(v19180)
  t949 = extract<31:24>(v19180)
  t950 = extract<23:16>(v19180)
  t951 = extract<15:8>(v19180)
  t952 = extract<63:56>(v19193)
  t953 = extract<55:48>(v19193)
  t954 = extract<47:40>(v19193)
  t955 = extract<39:32>(v19193)
  t956 = extract<31:24>(v19193)
  t957 = extract<23:16>(v19193)
  t958 = extract<15:8>(v19193)
  t959 = extract<63:56>(v19206)
  t960 = extract<55:48>(v19206)
  t961 = extract<47:40>(v19206)
  t962 = extract<39:32>(v19206)
  t963 = extract<31:24>(v19206)
  t964 = extract<23:16>(v19206)
  t965 = extract<15:8>(v19206)
  t966 = extract<63:56>(v19230)
  t967 = extract<55:48>(v19230)
  t968 = extract<47:40>(v19230)
  t969 = extract<39:32>(v19230)
  t970 = extract<31:24>(v19230)
  t971 = extract<23:16>(v19230)
  t972 = extract<15:8>(v19230)
  t973 = extract<63:56>(v19243)
  t974 = extract<55:48>(v19243)
  t975 = extract<47:40>(v19243)
  t976 = extract<39:32>(v19243)
  t977 = extract<31:24>(v19243)
  t978 = extract<23:16>(v19243)
  t979 = extract<15:8>(v19243)
  t980 = extract<63:56>(v19462)
  t981 = extract<55:48>(v19462)
  t982 = extract<47:40>(v19462)
  t983 = extract<39:32>(v19462)
  t984 = extract<31:24>(v19462)
  t985 = extract<23:16>(v19462)
  t986 = extract<15:8>(v19462)
  t987 = extract<63:56>(v19537)
  t988 = extract<55:48>(v19537)
  t989 = extract<47:40>(v19537)
  t990 = extract<39:32>(v19537)
  t991 = extract<31:24>(v19537)
  t992 = extract<23:16>(v19537)
  t993 = extract<15:8>(v19537)
  t994 = extract<63:56>(v19870)
  t995 = extract<55:48>(v19870)
  t996 = extract<47:40>(v19870)
  t997 = extract<39:32>(v19870)
  t998 = extract<31:24>(v19870)
  t999 = extract<23:16>(v19870)
  t1000 = extract<15:8>(v19870)
  t1001 = extract<63:56>(v20359)
  t1002 = extract<55:48>(v20359)
  t1003 = extract<47:40>(v20359)
  t1004 = extract<39:32>(v20359)
  t1005 = extract<31:24>(v20359)
  t1006 = extract<23:16>(v20359)
  t1007 = extract<15:8>(v20359)
  t1008 = extract<63:56>(v20535)
  t1009 = extract<55:48>(v20535)
  t1010 = extract<47:40>(v20535)
  t1011 = extract<39:32>(v20535)
  t1012 = extract<31:24>(v20535)
  t1013 = extract<23:16>(v20535)
  t1014 = extract<15:8>(v20535)
  t1015 = extract<63:56>(v20598)
  t1016 = extract<55:48>(v20598)
  t1017 = extract<47:40>(v20598)
  t1018 = extract<39:32>(v20598)
  t1019 = extract<31:24>(v20598)
  t1020 = extract<23:16>(v20598)
  t1021 = extract<15:8>(v20598)
  t1022 = extract<63:56>(v20613)
  t1023 = extract<55:48>(v20613)
  t1024 = extract<47:40>(v20613)
  t1025 = extract<39:32>(v20613)
  t1026 = extract<31:24>(v20613)
  t1027 = extract<23:16>(v20613)
  t1028 = extract<15:8>(v20613)
  t1029 = extract<63:56>(v20630)
  t1030 = extract<55:48>(v20630)
  t1031 = extract<47:40>(v20630)
  t1032 = extract<39:32>(v20630)
  t1033 = extract<31:24>(v20630)
  t1034 = extract<23:16>(v20630)
  t1035 = extract<15:8>(v20630)
  t1036 = extract<31:0>(v20386)
  t1037 = (v20654 & 0x7fffffff)
  t1038 = extract<31:24>(v20657)
  t1039 = extract<23:16>(v20657)
  t1040 = extract<15:8>(v20657)
  t1041 = extract<31:0>((0xc + v20386))
  t1042 = (v20674 & 0x7fffffff)
  t1043 = extract<63:56>(v20386)
  t1044 = extract<55:48>(v20386)
  t1045 = extract<47:40>(v20386)
  t1046 = extract<39:32>(v20386)
  t1047 = extract<31:24>(v20386)
  t1048 = extract<23:16>(v20386)
  t1049 = extract<15:8>(v20386)
  t1050 = extract<63:56>(v20698)
  t1051 = extract<55:48>(v20698)
  t1052 = extract<47:40>(v20698)
  t1053 = extract<39:32>(v20698)
  t1054 = extract<31:24>(v20698)
  t1055 = extract<23:16>(v20698)
  t1056 = extract<15:8>(v20698)
  t1057 = extract<31:0>(v20698)
  t1058 = (v20716 & 0x7fffffff)
  t1059 = extract<31:24>(v20719)
  t1060 = extract<23:16>(v20719)
  t1061 = extract<15:8>(v20719)
  t1062 = extract<7:0>(v20719)
  t1063 = (v20677 - v20657)
  t1064 = (v20744 + zext<?>(v20738))
  t1065 = (v20747 & 0x7fffffff)
  t1066 = extract<63:56>(v20782)
  t1067 = extract<55:48>(v20782)
  t1068 = extract<47:40>(v20782)
  t1069 = extract<39:32>(v20782)
  t1070 = extract<31:24>(v20782)
  t1071 = extract<23:16>(v20782)
  t1072 = extract<15:8>(v20782)
  t1073 = (v20772 - v20719)
  t1074 = (extract<7:0>(v20782) + zext<?>(v20802))
  t1075 = zext<?>(v20816)
  t1076 = extract<63:56>(v20836)
  t1077 = extract<55:48>(v20836)
  t1078 = extract<47:40>(v20836)
  t1079 = extract<39:32>(v20836)
  t1080 = extract<31:24>(v20836)
  t1081 = extract<23:16>(v20836)
  t1082 = extract<15:8>(v20836)
  t1083 = extract<31:0>(v20851)
  t1084 = extract<31:0>(v21141)
  t1085 = (v21143 >> 0x16)
  t1086 = ~(v21154)
  t1087 = (v21157 & 0x7ff)
  t1088 = extract<63:56>(v20851)
  t1089 = extract<55:48>(v20851)
  t1090 = extract<47:40>(v20851)
  t1091 = extract<39:32>(v20851)
  t1092 = extract<31:24>(v20851)
  t1093 = extract<23:16>(v20851)
  t1094 = extract<15:8>(v20851)
  t1095 = (v21176 >> 0xb)
  t1096 = (v21190 + extract<31:0>(v21174))
  t1097 = (v21198 & 0x7ff)
  t1098 = (extract<31:0>(v21221) & extract<31:0>(v21174))
  t1099 = (v21198 + 0x7f0)
  t1100 = (v21233 & 0x7ff)
  t1101 = (v21244 - 0x7f0)
  t1102 = extract<63:56>(v21280)
  t1103 = extract<55:48>(v21280)
  t1104 = extract<47:40>(v21280)
  t1105 = extract<39:32>(v21280)
  t1106 = extract<31:24>(v21280)
  t1107 = extract<23:16>(v21280)
  t1108 = extract<15:8>(v21280)
  t1109 = extract<63:56>(v21293)
  t1110 = extract<55:48>(v21293)
  t1111 = extract<47:40>(v21293)
  t1112 = extract<39:32>(v21293)
  t1113 = extract<31:24>(v21293)
  t1114 = extract<23:16>(v21293)
  t1115 = extract<15:8>(v21293)
  t1116 = extract<63:56>(v21306)
  t1117 = extract<55:48>(v21306)
  t1118 = extract<47:40>(v21306)
  t1119 = extract<39:32>(v21306)
  t1120 = extract<31:24>(v21306)
  t1121 = extract<23:16>(v21306)
  t1122 = extract<15:8>(v21306)
  t1123 = extract<63:56>(v21319)
  t1124 = extract<55:48>(v21319)
  t1125 = extract<47:40>(v21319)
  t1126 = extract<39:32>(v21319)
  t1127 = extract<31:24>(v21319)
  t1128 = extract<23:16>(v21319)
  t1129 = extract<15:8>(v21319)
  t1130 = extract<63:56>(v21345)
  t1131 = extract<55:48>(v21345)
  t1132 = extract<47:40>(v21345)
  t1133 = extract<39:32>(v21345)
  t1134 = extract<31:24>(v21345)
  t1135 = extract<23:16>(v21345)
  t1136 = extract<15:8>(v21345)
  t1137 = extract<63:56>(v20617)
  t1138 = extract<55:48>(v20617)
  t1139 = extract<47:40>(v20617)
  t1140 = extract<39:32>(v20617)
  t1141 = extract<31:24>(v20617)
  t1142 = extract<23:16>(v20617)
  t1143 = extract<15:8>(v20617)
  t1144 = (extract<31:0>(v21395) | v21223)
  t1145 = extract<31:0>((v21147 + v21398))
  t1146 = (v21405 - 0x1)
  t1147 = (v21408 >> 0x9)
  t1148 = (v21416 & 0x1)
  t1149 = (v21432 >> 0x1f)
  t1150 = extract<63:56>(v21436)
  t1151 = extract<55:48>(v21436)
  t1152 = extract<47:40>(v21436)
  t1153 = extract<39:32>(v21436)
  t1154 = extract<31:24>(v21435)
  t1155 = extract<23:16>(v21435)
  t1156 = extract<15:8>(v21435)
  t1157 = (((extract<7:0>(v21435) ^ (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0))) & extract<7:0>(v21435)) ^ (((((extract<7:0>(v21435) ^ extract<7:0>(v21424)) & extract<7:0>(v21435)) ^ extract<7:0>(v21424)) ^ 0x1) & ((v21137 == 0) ? 0x1 : 0x0)))
  t1158 = zext<?>(v21514)
  t1159 = extract<63:56>(v21516)
  t1160 = extract<55:48>(v21516)
  t1161 = extract<47:40>(v21516)
  t1162 = extract<39:32>(v21516)
  t1163 = extract<31:24>(v21515)
  t1164 = extract<23:16>(v21515)
  t1165 = extract<15:8>(v21515)
  t1166 = extract<63:56>(v21543)
  t1167 = extract<55:48>(v21543)
  t1168 = extract<47:40>(v21543)
  t1169 = extract<39:32>(v21543)
  t1170 = extract<31:24>(v21543)
  t1171 = extract<23:16>(v21543)
  t1172 = extract<15:8>(v21543)
  t1173 = extract<63:56>(v21585)
  t1174 = extract<55:48>(v21585)
  t1175 = extract<47:40>(v21585)
  t1176 = extract<39:32>(v21585)
  t1177 = extract<31:24>(v21585)
  t1178 = extract<23:16>(v21585)
  t1179 = extract<15:8>(v21585)
  t1180 = extract<31:0>(v24257)
  t1181 = (v24259 & 0x7fffffff)
  t1182 = (v24274 & 0x7fffffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000e7c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa65fb: mov rbp, rsp
    rbp = v2770;

    // 0x140aa6605: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x140aa660a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140aa6619: sub rax, r13
    rax = t1;

    // 0x140aa6635: mov r15, rdx
    r15 = v2834;

    // 0x140aa6658: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140aa666d: setb bl
    rbx = t2;

    // 0x140aa667d: mov rsi, r11
    rsi = v2879;

    // 0x140aa6680: xor rsi, rdx
    rsi = v2897;

    // 0x140aa6687: mov rcx, rsi
    rcx = v2908;

    // 0x140aa668e: mov r10, rsi
    r10 = v2908;

    // 0x140aa66a2: mov r8, r11
    r8 = v2879;

    // 0x140aa66a5: xor r8, rdi
    r8 = v2937;

    // 0x140aa66ac: mov rcx, r8
    rcx = v2948;

    // 0x140aa66b3: mov r9, r8
    r9 = v2948;

    // 0x140aa66e5: mov rsi, r11
    rsi = v2879;

    // 0x140aa66e8: xor rsi, rdx
    rsi = v3015;

    // 0x140aa66ef: mov rcx, rsi
    rcx = v3026;

    // 0x140aa66f6: mov rdi, rsi
    rdi = v3026;

    // 0x140aa6703: mov ecx, ebx
    rcx = t3;

    // 0x140aa6705: or cl, r15b
    rcx = t4;

    // 0x140aa670f: mov r15, r10
    r15 = v2984;

    // 0x140aa6729: imul rax, rbx
    rax = v2798;

    // 0x140aa6749: or r9, r8
    r9 = v3008;

    // 0x140aa6768: mov r10, r11
    r10 = v2879;

    // 0x140aa676b: xor r10, r8
    r10 = v3157;

    // 0x140aa6772: mov rcx, r10
    rcx = v3179;

    // 0x140aa6779: mov r9, r10
    r9 = v3179;

    // 0x140aa678a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140aa6795: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140aa67a1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140aa67b9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140aa67c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140aa67d4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140aa67e3: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140aa67f2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140aa6801: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140aa681f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140aa682e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140aa683d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aa6886: imul rax, r10
    rax = v3463;

    // 0x140aa689a: mov r9, rbx
    r9 = v3105;

    // 0x140aa689d: imul rdx, rbx
    rdx = v3479;

    // 0x140aa68d3: imul rdx, r10
    rdx = v3543;

    // 0x140aa68e0: imul rcx, rbx
    rcx = v3557;

    // 0x140aa6919: imul rdx, r10
    rdx = v3619;

    // 0x140aa6926: imul rcx, rbx
    rcx = v3633;

    // 0x140aa695f: imul rdx, r10
    rdx = v3695;

    // 0x140aa696c: imul rcx, rbx
    rcx = v3709;

    // 0x140aa69a5: mov r15, r8
    r15 = v3461;

    // 0x140aa69a8: imul rdx, r10
    rdx = v3771;

    // 0x140aa69b5: imul rcx, rbx
    rcx = v3787;

    // 0x140aa69f7: mov rsi, rcx
    rsi = v3872;

    // 0x140aa6a0e: mov rax, r8
    rax = v3461;

    // 0x140aa6a21: mov rax, r13
    rax = v3469;

    // 0x140aa6a24: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3271;

    // 0x140aa6a2b: sub rax, rbx
    rax = t5;

    // 0x140aa6a32: sub rcx, rbx
    rcx = t6;

    // 0x140aa6a35: sub rcx, rsi
    rcx = v3932;

    // 0x140aa6a42: add rdi, rcx
    rdi = t7;

    // 0x140aa6a45: imul rdx, r10
    rdx = v3908;

    // 0x140aa6a49: add rdi, rdx
    rdi = t8;

    // 0x140aa6a4c: sub rax, rsi
    rax = v3920;

    // 0x140aa6a4f: lea rcx, [rsi + rbx]
    rcx = v3918;

    // 0x140aa6a5b: add rcx, rdi
    rcx = v3978;

    // 0x140aa6a5e: sub rax, rdi
    rax = v3970;

    // 0x140aa6a91: mov rdx, r8
    rdx = v3461;

    // 0x140aa6a94: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2879;

    // 0x140aa6a9b: sub rdx, r11
    rdx = v4047;

    // 0x140aa6a9e: imul rdx, r10
    rdx = v4051;

    // 0x140aa6aa2: mov rsi, r13
    rsi = v3469;

    // 0x140aa6aa5: sub rsi, r11
    rsi = v4063;

    // 0x140aa6aab: add rdx, r11
    rdx = v4059;

    // 0x140aa6aae: imul rsi, r9
    rsi = v4073;

    // 0x140aa6aca: mov r8, r11
    r8 = v4049;

    // 0x140aa6acd: mov r9, r11
    r9 = v4049;

    // 0x140aa6af8: or rax, rdi
    rax = v4113;

    // 0x140aa6b03: mov rdx, r8
    rdx = v4122;

    // 0x140aa6b0f: mov r11, rdx
    r11 = v4218;

    // 0x140aa6b31: or rax, rcx
    rax = v4267;

    // 0x140aa6b34: mov rcx, r15
    rcx = v3773;

    // 0x140aa6b41: imul rcx, r10
    rcx = v4283;

    // 0x140aa6b45: mov rdx, r13
    rdx = v3469;

    // 0x140aa6b48: mov rbx, r13
    rbx = v3469;

    // 0x140aa6b54: mov r13, qword ptr [rbp - 0x18]
    r13 = v3105;

    // 0x140aa6b58: imul rdx, r13
    rdx = v4326;

    // 0x140aa6b82: mov rdx, rcx
    rdx = v4396;

    // 0x140aa6b89: or r8, rdx
    r8 = v4372;

    // 0x140aa6ba3: or r8, rdx
    r8 = v4452;

    // 0x140aa6ba9: imul r15, r10
    r15 = v4466;

    // 0x140aa6bb7: imul rbx, r13
    rbx = v4497;

    // 0x140aa6bc5: mov r9, qword ptr [rbp - 0x160]
    r9 = v3587;

    // 0x140aa6bd2: mov r10, qword ptr [rbp - 0x168]
    r10 = v3663;

    // 0x140aa6beb: mov r14, r10
    r14 = v4533;

    // 0x140aa6bf1: mov r15, r9
    r15 = v4522;

    // 0x140aa6bfd: mov r11, rax
    r11 = v4557;

    // 0x140aa6c13: mov rdx, rdi
    rdx = v4590;

    // 0x140aa6c54: mov r15, rdx
    r15 = v4693;

    // 0x140aa6cf9: mov rax, qword ptr [rbp - 0x160]
    rax = v3587;

    // 0x140aa6d07: mov rax, qword ptr [rbp - 0x168]
    rax = v3663;

    // 0x140aa6d30: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4557;

    // 0x140aa6d46: mov r13, qword ptr [rbp - 0x188]
    r13 = v4764;

    // 0x140aa6d60: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4673;

    // 0x140aa6dab: mov r15, qword ptr [rbp - 0x78]
    r15 = v4813;

    // 0x140aa6daf: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4731;

    // 0x140aa6e04: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4474;

    // 0x140aa6e33: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2879;

    // 0x140aa6e47: mov rax, qword ptr [rbp - 0xe0]
    rax = v4126;

    // 0x140aa6e57: or rsi, rax
    rsi = v5411;

    // 0x140aa6e5f: mov rax, qword ptr [rbp - 0xb8]
    rax = v4218;

    // 0x140aa6e7e: or rsi, rax
    rsi = v5488;

    // 0x140aa6e81: mov r8, rsi
    r8 = v5495;

    // 0x140aa6e84: mov rax, rdi
    rax = v5405;

    // 0x140aa6ece: mov rsi, rcx
    rsi = v5597;

    // 0x140aa6ed8: mov rax, qword ptr [rbp - 0x150]
    rax = v3739;

    // 0x140aa6ee7: mov rdi, rax
    rdi = v5618;

    // 0x140aa6eff: imul r9, qword ptr [rbp - 0x88]
    r9 = v5670;

    // 0x140aa6f1b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5703;

    // 0x140aa6f26: mov r8, rdi
    r8 = v5645;

    // 0x140aa6fa2: mov r15, rdi
    r15 = v5904;

    // 0x140aa7054: mov r11, qword ptr [rbp - 0x150]
    r11 = v3739;

    // 0x140aa7074: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5904;

    // 0x140aa709c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2879;

    // 0x140aa70de: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4505;

    // 0x140aa70e2: mov r14, qword ptr [rbp - 0x80]
    r14 = v5322;

    // 0x140aa711a: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v6208;

    // 0x140aa718e: mov rax, qword ptr [rbp - 0x110]
    rax = v5502;

    // 0x140aa7195: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5678;

    // 0x140aa71bf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5711;

    // 0x140aa71c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v2879;

    // 0x140aa71dd: mov rax, qword ptr [rbp - 0xe0]
    rax = v4126;

    // 0x140aa71ed: or r12, rax
    r12 = v6717;

    // 0x140aa71f5: mov rax, qword ptr [rbp - 0xb8]
    rax = v4218;

    // 0x140aa7214: or r12, rax
    r12 = v6794;

    // 0x140aa7217: mov r8, qword ptr [rbp - 0x108]
    r8 = v3828;

    // 0x140aa7221: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3511;

    // 0x140aa723b: imul rdi, qword ptr [rbp - 0x88]
    rdi = v6843;

    // 0x140aa7254: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6876;

    // 0x140aa7262: mov r10, rdx
    r10 = v6812;

    // 0x140aa72b9: mov r9, rdx
    r9 = v7010;

    // 0x140aa737f: mov rdx, r8
    rdx = v6808;

    // 0x140aa738d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3511;

    // 0x140aa73e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7010;

    // 0x140aa7456: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6851;

    // 0x140aa74a8: mov rax, qword ptr [rbp - 0xa8]
    rax = v2879;

    // 0x140aa74be: mov r11, rcx
    r11 = v7778;

    // 0x140aa74c4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4126;

    // 0x140aa74cd: mov rdx, rcx
    rdx = v7806;

    // 0x140aa74d4: or r11, rdx
    r11 = v7800;

    // 0x140aa74fb: or r11, rdx
    r11 = v7870;

    // 0x140aa74fe: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140aa7505: mov edx, eax
    rdx = t9;

    // 0x140aa7507: shr edx, 2
    rdx = t10;

    // 0x140aa750f: and edx, ecx
    rdx = t11;

    // 0x140aa7517: mov edi, eax
    rdi = t12;

    // 0x140aa7519: shr edi, 0xe
    rdi = t13;

    // 0x140aa751c: and edi, ecx
    rdi = t14;

    // 0x140aa7524: imul esi, edx, 0x54
    rsi = t15;

    // 0x140aa752d: shl esi, 0xc
    rsi = t16;

    // 0x140aa7530: imul eax, edx, 0xb01
    rax = t17;

    // 0x140aa753c: add esi, eax
    rsi = t18;

    // 0x140aa753e: imul eax, edi, 0xb01
    rax = t19;

    // 0x140aa754b: shl eax, 0xc
    rax = t20;

    // 0x140aa754e: add eax, esi
    rax = t21;

    // 0x140aa7550: mov r9, rax
    r9 = v8006;

    // 0x140aa7553: mov rax, qword ptr [rbp - 0x40]
    rax = v4004;

    // 0x140aa755e: lea edx, [rax + r9]
    rdx = t21;

    // 0x140aa7562: mov r10, rax
    r10 = v8016;

    // 0x140aa7565: mov edi, edx
    rdi = t21;

    // 0x140aa7567: sub edx, ecx
    rdx = t21;

    // 0x140aa757a: imul rcx, qword ptr [rbp - 0x88]
    rcx = v8062;

    // 0x140aa7596: imul rax, qword ptr [rbp - 0x18]
    rax = v8095;

    // 0x140aa75a5: mov r11, r10
    r11 = v8037;

    // 0x140aa75b4: and esi, eax
    rsi = t22;

    // 0x140aa75c3: mov esi, r9d
    rsi = t21;

    // 0x140aa75c6: and esi, eax
    rsi = t23;

    // 0x140aa75c8: mov r13, rsi
    r13 = v8162;

    // 0x140aa75d2: mov eax, r9d
    rax = t21;

    // 0x140aa75d5: and eax, ebx
    rax = t24;

    // 0x140aa75dd: and edi, ebx
    rdi = t25;

    // 0x140aa75e5: mov esi, edx
    rsi = t21;

    // 0x140aa75e7: and esi, r15d
    rsi = t26;

    // 0x140aa75ea: add esi, esi
    rsi = t27;

    // 0x140aa75ec: add r15d, edx
    r15 = t28;

    // 0x140aa75ef: neg esi
    rsi = t29;

    // 0x140aa75f1: lea r10d, [rdx + rsi]
    r10 = t30;

    // 0x140aa75f5: add r10d, 0x147
    r10 = t31;

    // 0x140aa75fc: mov r9d, edx
    r9 = t21;

    // 0x140aa7604: and r9d, eax
    r9 = t32;

    // 0x140aa7607: and r15d, eax
    r15 = t33;

    // 0x140aa760a: and r10d, eax
    r10 = t34;

    // 0x140aa7616: mov r12, rdx
    r12 = v8288;

    // 0x140aa7623: mov esi, r13d
    rsi = t23;

    // 0x140aa7626: shr esi, 0xb
    rsi = t35;

    // 0x140aa7629: mov edx, esi
    rdx = t35;

    // 0x140aa762f: and edx, eax
    rdx = t36;

    // 0x140aa7649: mov eax, r13d
    rax = t23;

    // 0x140aa764c: shr eax, 0xa
    rax = t37;

    // 0x140aa7660: seta dl
    rdx = t38;

    // 0x140aa7663: add esi, r12d
    rsi = t35;

    // 0x140aa7666: add esi, edx
    rsi = t39;

    // 0x140aa7668: mov eax, esi
    rax = t39;

    // 0x140aa766a: and eax, r8d
    rax = t40;

    // 0x140aa766d: mov ebx, eax
    rbx = t40;

    // 0x140aa7675: sub esi, r13d
    rsi = t39;

    // 0x140aa7687: sub esi, eax
    rsi = t39;

    // 0x140aa7689: mov eax, esi
    rax = t39;

    // 0x140aa768b: and eax, r8d
    rax = t41;

    // 0x140aa7698: mov r9d, esi
    r9 = t39;

    // 0x140aa769b: adc r9w, 0
    r9 = t42;

    // 0x140aa76a0: add esi, esi
    rsi = t43;

    // 0x140aa76a2: and esi, 0x1f0
    rsi = t44;

    // 0x140aa76af: seta r12b
    r12 = t45;

    // 0x140aa76b3: add r9d, 0xf8
    r9 = t46;

    // 0x140aa76ba: mov r15d, r9d
    r15 = t46;

    // 0x140aa76bd: sub r9d, r12d
    r9 = t47;

    // 0x140aa76c0: sub r9d, esi
    r9 = t48;

    // 0x140aa76c3: mov eax, r9d
    rax = t48;

    // 0x140aa76c6: shl r9d, 0xb
    r9 = t49;

    // 0x140aa76ca: or r9d, r10d
    r9 = t50;

    // 0x140aa76cd: and r15d, r8d
    r15 = t51;

    // 0x140aa76d0: and eax, r8d
    rax = t52;

    // 0x140aa76e9: seta cl
    rcx = t53;

    // 0x140aa76ec: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8320;

    // 0x140aa76f0: lea r10d, [rdx + rdi]
    r10 = t54;

    // 0x140aa76fd: sete dil
    rdi = t55;

    // 0x140aa7701: and edi, edx
    rdi = t56;

    // 0x140aa7703: or edi, ecx
    rdi = t57;

    // 0x140aa7705: imul ecx, dword ptr [rbp - 0x238], 0xfd6
    rcx = t58;

    // 0x140aa770f: imul ebx, dword ptr [rbp - 0x230], 0x54
    rbx = t59;

    // 0x140aa7716: add ebx, ecx
    rbx = t60;

    // 0x140aa7718: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2792;

    // 0x140aa771f: shr rcx, 0x1a
    rcx = t61;

    // 0x140aa7729: and ecx, r10d
    rcx = t62;

    // 0x140aa772c: mov r8, qword ptr [rbp - 0x200]
    r8 = v8162;

    // 0x140aa7733: mov r10d, r8d
    r10 = t23;

    // 0x140aa7736: shr r10d, 0x16
    r10 = t63;

    // 0x140aa773a: mov r14d, dword ptr [rbp - 0x240]
    r14 = t15;

    // 0x140aa7741: shr r14d, 0xc
    r14 = t64;

    // 0x140aa7745: mov rax, qword ptr [rbp - 0x220]
    rax = v7982;

    // 0x140aa774c: shr eax, 0xc
    rax = t65;

    // 0x140aa774f: imul ecx, ecx, 0xb01
    rcx = t66;

    // 0x140aa7758: mov edx, dword ptr [rbp - 0x228]
    rdx = t22;

    // 0x140aa7764: seta r11b
    r11 = t67;

    // 0x140aa7768: add ecx, ebx
    rcx = t68;

    // 0x140aa776a: add eax, r14d
    rax = t69;

    // 0x140aa776d: add eax, ecx
    rax = t70;

    // 0x140aa7772: adc eax, r11d
    rax = t71;

    // 0x140aa7775: lea edx, [r10 + rax*4]
    rdx = t72;

    // 0x140aa7780: shr r8d, 0x15
    r8 = t73;

    // 0x140aa7784: lea r8d, [r8 + rax*8]
    r8 = t74;

    // 0x140aa778f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4004;

    // 0x140aa779f: mov r8, qword ptr [rbp - 0x58]
    r8 = v8633;

    // 0x140aa77a3: add edx, r8d
    rdx = t72;

    // 0x140aa77a6: sub edx, ecx
    rdx = t72;

    // 0x140aa77a8: add edx, edi
    rdx = t75;

    // 0x140aa77ac: mov r11d, dword ptr [rbp - 0x210]
    r11 = t41;

    // 0x140aa77be: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6884;

    // 0x140aa77c5: mov r8, qword ptr [rbp - 0x90]
    r8 = v7658;

    // 0x140aa77f4: sub edx, edi
    rdx = t75;

    // 0x140aa77f6: mov ecx, edx
    rcx = t75;

    // 0x140aa77f8: and ecx, 0x1a9
    rcx = t76;

    // 0x140aa7808: seta dil
    rdi = t77;

    // 0x140aa780f: mov ebx, r12d
    rbx = t78;

    // 0x140aa7812: or bx, si
    rbx = t79;

    // 0x140aa7815: sete r8b
    r8 = t80;

    // 0x140aa7819: and r8d, r12d
    r8 = t81;

    // 0x140aa781c: or r8d, edi
    r8 = t82;

    // 0x140aa7823: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7877;

    // 0x140aa782a: mov rdi, qword ptr [rbp - 0x258]
    rdi = v8070;

    // 0x140aa7835: lea ecx, [r8 + rcx*2]
    rcx = t83;

    // 0x140aa7839: adc dx, 0
    rdx = t84;

    // 0x140aa783d: sub edx, ecx
    rdx = t85;

    // 0x140aa783f: shl edx, 0x16
    rdx = t86;

    // 0x140aa7847: and r9d, ecx
    r9 = t87;

    // 0x140aa784a: lea eax, [rdx + r9]
    rax = t88;

    // 0x140aa784e: add eax, 0x6a400000
    rax = t89;

    // 0x140aa7853: mov rcx, qword ptr [rbp - 0x180]
    rcx = v8103;

    // 0x140aa785d: mov r11, qword ptr [rbp - 0x38]
    r11 = v3284;

    // 0x140aa7861: mov rax, r11
    rax = v9148;

    // 0x140aa787f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v2794;

    // 0x140aa78a1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2879;

    // 0x140aa78bb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4126;

    // 0x140aa78c5: mov rsi, r8
    rsi = v9238;

    // 0x140aa78cc: or rcx, rsi
    rcx = v9212;

    // 0x140aa78f5: or rcx, rsi
    rcx = v9302;

    // 0x140aa7902: lea rsi, [rax + r10]
    rsi = v9152;

    // 0x140aa7909: imul rdx, qword ptr [rbp - 0x88]
    rdx = v9318;

    // 0x140aa7914: mov r8, qword ptr [rbp - 0x158]
    r8 = v2866;

    // 0x140aa791f: add rsi, rdx
    rsi = v9326;

    // 0x140aa7922: add rdx, rax
    rdx = v9202;

    // 0x140aa795c: mov rax, r8
    rax = v9348;

    // 0x140aa7963: add rcx, rdi
    rcx = v9408;

    // 0x140aa7982: mov rsi, r10
    rsi = v9152;

    // 0x140aa7988: mov rcx, rsi
    rcx = v9464;

    // 0x140aa79a3: imul rdx, rax
    rdx = v9484;

    // 0x140aa79a7: mov r10, rax
    r10 = v9501;

    // 0x140aa79aa: mov rax, r8
    rax = v9455;

    // 0x140aa79b0: mov r8, r11
    r8 = v9148;

    // 0x140aa79ca: mov rcx, rsi
    rcx = v9464;

    // 0x140aa79dd: imul rdx, r10
    rdx = v9561;

    // 0x140aa79f4: mov rcx, rsi
    rcx = v9464;

    // 0x140aa7a07: imul rdi, r10
    rdi = v9610;

    // 0x140aa7a0b: mov rdx, r8
    rdx = v9519;

    // 0x140aa7a28: mov rcx, rsi
    rcx = v9464;

    // 0x140aa7a42: imul r8, r10
    r8 = v9672;

    // 0x140aa7a59: mov rcx, rsi
    rcx = v9464;

    // 0x140aa7a6c: imul r8, r10
    r8 = v9732;

    // 0x140aa7a73: mov rbx, rax
    rbx = v9744;

    // 0x140aa7a80: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3258;

    // 0x140aa7a87: mov r11, rax
    r11 = v9756;

    // 0x140aa7a91: mov rcx, r11
    rcx = v9767;

    // 0x140aa7a98: mov rdx, r11
    rdx = v9767;

    // 0x140aa7abd: mov r10, rax
    r10 = v9756;

    // 0x140aa7ac7: mov rcx, r10
    rcx = v9837;

    // 0x140aa7ace: mov r8, r10
    r8 = v9837;

    // 0x140aa7ae5: mov r14, rax
    r14 = v9756;

    // 0x140aa7aef: mov rcx, r14
    rcx = v9884;

    // 0x140aa7af6: mov r10, r14
    r10 = v9884;

    // 0x140aa7afd: shr r10, cl
    r10 = v9899;

    // 0x140aa7b15: mov rbx, rax
    rbx = v9756;

    // 0x140aa7b1f: mov rcx, rbx
    rcx = v9939;

    // 0x140aa7b26: mov r14, rbx
    r14 = v9939;

    // 0x140aa7b65: mov rdx, rax
    rdx = v10048;

    // 0x140aa7bb9: mov rbx, r8
    rbx = v10144;

    // 0x140aa7bbc: xor rbx, r11
    rbx = v10146;

    // 0x140aa7bc3: mov rcx, rbx
    rcx = v10157;

    // 0x140aa7bca: mov r10, rbx
    r10 = v10157;

    // 0x140aa7be1: mov r14, r8
    r14 = v10144;

    // 0x140aa7be4: xor r14, rbx
    r14 = v10193;

    // 0x140aa7beb: mov rcx, r14
    rcx = v10204;

    // 0x140aa7bf2: mov r15, r14
    r15 = v10204;

    // 0x140aa7c24: mov r14, r8
    r14 = v10144;

    // 0x140aa7c27: xor r14, r11
    r14 = v10267;

    // 0x140aa7c2e: mov rcx, r14
    rcx = v10278;

    // 0x140aa7c35: mov r15, r14
    r15 = v10278;

    // 0x140aa7c64: xor r8, r14
    r8 = v10337;

    // 0x140aa7c6b: mov rcx, r8
    rcx = v10346;

    // 0x140aa7c72: mov r15, r8
    r15 = v10346;

    // 0x140aa7c96: mov r13, qword ptr [rbp - 0x40]
    r13 = v4004;

    // 0x140aa7cfa: mov r15, r13
    r15 = v10405;

    // 0x140aa7cfd: xor r15, r11
    r15 = v10547;

    // 0x140aa7d04: mov rcx, r15
    rcx = v10558;

    // 0x140aa7d0b: mov r14, r15
    r14 = v10558;

    // 0x140aa7d1f: mov r10, r13
    r10 = v10405;

    // 0x140aa7d22: xor r10, r12
    r10 = v10587;

    // 0x140aa7d29: mov rcx, r10
    rcx = v10598;

    // 0x140aa7d30: mov rax, r10
    rax = v10598;

    // 0x140aa7d62: mov r14, r13
    r14 = v10405;

    // 0x140aa7d65: xor r14, r10
    r14 = v10665;

    // 0x140aa7d6c: mov rcx, r14
    rcx = v10676;

    // 0x140aa7d73: mov r15, r14
    r15 = v10676;

    // 0x140aa7d9e: mov r15, r13
    r15 = v10405;

    // 0x140aa7da1: xor r15, r10
    r15 = v10732;

    // 0x140aa7da8: mov rcx, r15
    rcx = v10743;

    // 0x140aa7daf: mov r12, r15
    r12 = v10743;

    // 0x140aa7de3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9521;

    // 0x140aa7dea: mov rax, qword ptr [rax + rcx]
    rax = v9422;

    // 0x140aa7dff: mov rax, qword ptr [rax + r9]
    rax = v9422;

    // 0x140aa7e42: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3271;

    // 0x140aa7e49: mov rdx, r8
    rdx = v10956;

    // 0x140aa7e4c: and rdx, rax
    rdx = t90;

    // 0x140aa7e52: or rdx, rax
    rdx = t91;

    // 0x140aa7e5c: mov r10, rdx
    r10 = v10969;

    // 0x140aa7e5f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v10126;

    // 0x140aa7e7b: imul rcx, rdx
    rcx = t92;

    // 0x140aa7e8d: add rdx, rcx
    rdx = v11008;

    // 0x140aa7e90: mov r10, rdx
    r10 = v11018;

    // 0x140aa7e9a: mov ecx, r8d
    rcx = t93;

    // 0x140aa7e9d: and ecx, 0xffffff00
    rcx = t94;

    // 0x140aa7ea3: or ecx, eax
    rcx = t95;

    // 0x140aa7eac: mov r8, rcx
    r8 = v11051;

    // 0x140aa7ec4: imul rax, rcx
    rax = t96;

    // 0x140aa7ed6: add rcx, rax
    rcx = v11088;

    // 0x140aa7ed9: mov r8, rcx
    r8 = v11098;

    // 0x140aa7eed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9632;

    // 0x140aa7ef4: mov r9, qword ptr [rax + rcx]
    r9 = v9422;

    // 0x140aa7f02: mov rdi, qword ptr [rax + rdi]
    rdi = v9422;

    // 0x140aa7f10: mov rdx, qword ptr [rbp - 0x198]
    rdx = v2794;

    // 0x140aa7f1a: mov rax, rsi
    rax = v9464;

    // 0x140aa7f2d: mov rbx, qword ptr [rbp - 0x178]
    rbx = v9507;

    // 0x140aa7f34: imul rcx, rbx
    rcx = v11152;

    // 0x140aa7f38: mov r14, qword ptr [rbp - 0x38]
    r14 = v3284;

    // 0x140aa7f56: mov rax, rsi
    rax = v9464;

    // 0x140aa7f69: imul rcx, rbx
    rcx = v11216;

    // 0x140aa7f97: imul rax, rbx
    rax = v11274;

    // 0x140aa7fa8: add r9, r8
    r9 = t97;

    // 0x140aa7fb2: add rdi, r10
    rdi = t98;

    // 0x140aa7fbc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2792;

    // 0x140aa7fc3: mov eax, edx
    rax = t99;

    // 0x140aa7fca: and eax, esi
    rax = t100;

    // 0x140aa7fcc: lea ecx, [rdx + 0xc]
    rcx = t101;

    // 0x140aa7fcf: and ecx, esi
    rcx = t102;

    // 0x140aa7fd1: mov r8, rdx
    r8 = v11351;

    // 0x140aa7fd4: mov rdi, rdx
    rdi = v11351;

    // 0x140aa7fd7: shr r8, 0x18
    r8 = t103;

    // 0x140aa7fe2: mov edx, r8d
    rdx = t104;

    // 0x140aa7fe5: and edx, esi
    rdx = t105;

    // 0x140aa7fe9: adc r8d, 0
    r8 = t106;

    // 0x140aa7fed: mov eax, r8d
    rax = t106;

    // 0x140aa7ff0: shl r8, 0x18
    r8 = t107;

    // 0x140aa7ff4: or r8, rcx
    r8 = t108;

    // 0x140aa7ff7: and eax, esi
    rax = t109;

    // 0x140aa7ff9: shr rdi, 0x30
    rdi = t110;

    // 0x140aa8006: mov eax, edi
    rax = t111;

    // 0x140aa8008: adc ax, 0
    rax = t112;

    // 0x140aa800c: movzx eax, ax
    rax = t113;

    // 0x140aa800f: shl rax, 0x30
    rax = t114;

    // 0x140aa801d: and r8, rcx
    r8 = t115;

    // 0x140aa8020: or r8, rax
    r8 = t116;

    // 0x140aa8031: sub rcx, r8
    rcx = t117;

    // 0x140aa8034: imul rcx, qword ptr [rbp - 0x88]
    rcx = v11528;

    // 0x140aa804a: sub rax, r8
    rax = t118;

    // 0x140aa804d: sub rax, rcx
    rax = t119;

    // 0x140aa8050: imul rax, qword ptr [rbp - 0x18]
    rax = v11561;

    // 0x140aa805c: mov rax, qword ptr [rbp - 0x168]
    rax = v3663;

    // 0x140aa806b: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3739;

    // 0x140aa8072: mov r10, qword ptr [rbp - 0x108]
    r10 = v3828;

    // 0x140aa807f: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3587;

    // 0x140aa808f: mov rdi, qword ptr [rbp - 0x2d0]
    rdi = v4590;

    // 0x140aa80a5: mov rcx, r10
    rcx = v11598;

    // 0x140aa80c3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3511;

    // 0x140aa80f1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8014;

    // 0x140aa80fe: add r10d, edi
    r10 = t21;

    // 0x140aa8101: sub r10d, eax
    r10 = t21;

    // 0x140aa8106: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5597;

    // 0x140aa810d: lea eax, [r10 + rdi]
    rax = t21;

    // 0x140aa8111: sub eax, ebx
    rax = t21;

    // 0x140aa8113: mov r13d, r10d
    r13 = t21;

    // 0x140aa8116: sub r10d, ebx
    r10 = t21;

    // 0x140aa8119: mov r8d, r10d
    r8 = t21;

    // 0x140aa8122: mov r15d, eax
    r15 = t21;

    // 0x140aa8125: sub eax, r10d
    rax = t21;

    // 0x140aa812d: mov ebx, eax
    rbx = t21;

    // 0x140aa812f: and ebx, edi
    rbx = t120;

    // 0x140aa8131: add ebx, ebx
    rbx = t121;

    // 0x140aa8133: mov r10d, eax
    r10 = t21;

    // 0x140aa8136: add eax, edi
    rax = t122;

    // 0x140aa8138: mov edi, eax
    rdi = t122;

    // 0x140aa813a: sub eax, ebx
    rax = t123;

    // 0x140aa813c: mov r11, qword ptr [rbp - 0x10]
    r11 = v7010;

    // 0x140aa815e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11712;

    // 0x140aa8185: and r15d, ebx
    r15 = t124;

    // 0x140aa818f: and r13d, ebx
    r13 = t125;

    // 0x140aa8199: and r8d, ebx
    r8 = t126;

    // 0x140aa81a3: and r10d, ebx
    r10 = t127;

    // 0x140aa81ad: and edi, ebx
    rdi = t128;

    // 0x140aa81b5: and eax, ebx
    rax = t129;

    // 0x140aa81bd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7048;

    // 0x140aa81c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5868;

    // 0x140aa81d1: mov rax, qword ptr [rbp - 0xb0]
    rax = v8288;

    // 0x140aa81da: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v4779;

    // 0x140aa81e8: mov r11, qword ptr [rbp - 0x28]
    r11 = v8320;

    // 0x140aa81ec: add r11d, edi
    r11 = t35;

    // 0x140aa8216: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v11986;

    // 0x140aa8223: mov rdi, rax
    rdi = v12315;

    // 0x140aa8226: mov r13, qword ptr [rbp - 0x60]
    r13 = v5942;

    // 0x140aa8242: mov rbx, rsi
    rbx = v12013;

    // 0x140aa824f: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v4828;

    // 0x140aa825f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4813;

    // 0x140aa8268: mov r11, rsi
    r11 = v12411;

    // 0x140aa82b4: mov rax, qword ptr [rbp - 0x1e0]
    rax = v12027;

    // 0x140aa82c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11951;

    // 0x140aa82d1: mov r9, r12
    r9 = v12211;

    // 0x140aa82dd: mov rsi, r9
    rsi = v12589;

    // 0x140aa82f7: mov r11, r13
    r11 = v12321;

    // 0x140aa8304: mov r14, qword ptr [rbp - 0x20]
    r14 = v12369;

    // 0x140aa8344: mov ebx, dword ptr [rbp - 0x12c]
    rbx = t125;

    // 0x140aa835c: mov r13, qword ptr [rbp - 0x108]
    r13 = v12061;

    // 0x140aa8372: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5868;

    // 0x140aa8392: mov r9, rax
    r9 = v12535;

    // 0x140aa839c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4813;

    // 0x140aa83c2: mov r14, qword ptr [rbp - 0x18]
    r14 = v12545;

    // 0x140aa83c6: mov r11, qword ptr [rbp - 0x70]
    r11 = v12697;

    // 0x140aa8409: mov edx, dword ptr [rbp - 0x98]
    rdx = t124;

    // 0x140aa8416: seta cl
    rcx = t130;

    // 0x140aa8431: mov rcx, r13
    rcx = v12797;

    // 0x140aa843f: mov r15, r10
    r15 = v12871;

    // 0x140aa844b: mov r12, qword ptr [rbp - 0x68]
    r12 = v12213;

    // 0x140aa8458: mov r13, qword ptr [rbp - 0x60]
    r13 = v12321;

    // 0x140aa8462: mov r8, qword ptr [rbp - 0x20]
    r8 = v12369;

    // 0x140aa8469: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12446;

    // 0x140aa8482: mov rdi, r12
    rdi = v13202;

    // 0x140aa8485: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v12807;

    // 0x140aa848c: mov r10, qword ptr [rbp - 0x38]
    r10 = v12971;

    // 0x140aa849a: mov rcx, rdi
    rcx = v13220;

    // 0x140aa84aa: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5904;

    // 0x140aa84d8: mov r12, qword ptr [rbp - 0x28]
    r12 = v12234;

    // 0x140aa84dc: add edi, r12d
    rdi = t35;

    // 0x140aa84e2: add edi, ecx
    rdi = t35;

    // 0x140aa84e4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12317;

    // 0x140aa84eb: sub edi, edx
    rdi = t35;

    // 0x140aa84ed: sub edi, r13d
    rdi = t35;

    // 0x140aa84f4: add edi, r11d
    rdi = t35;

    // 0x140aa84f7: mov r15, r8
    r15 = v13164;

    // 0x140aa84fa: sub edi, r15d
    rdi = t35;

    // 0x140aa84fd: sub edi, r9d
    rdi = t35;

    // 0x140aa8500: add edi, esi
    rdi = t35;

    // 0x140aa8505: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12545;

    // 0x140aa8509: sub edi, esi
    rdi = t35;

    // 0x140aa850b: sub edi, dword ptr [rbp - 0x70]
    rdi = t35;

    // 0x140aa8514: add edi, ebx
    rdi = t35;

    // 0x140aa8516: sub edi, r14d
    rdi = t35;

    // 0x140aa8519: sub edi, r10d
    rdi = t35;

    // 0x140aa851c: add edi, dword ptr [rbp - 0x188]
    rdi = t131;

    // 0x140aa8529: sub edi, r9d
    rdi = t131;

    // 0x140aa8530: sub edi, r10d
    rdi = t131;

    // 0x140aa8533: mov eax, edi
    rax = t131;

    // 0x140aa853b: and eax, r8d
    rax = t132;

    // 0x140aa8546: mov r8d, dword ptr [rbp - 0x27c]
    r8 = t127;

    // 0x140aa855e: sub edi, eax
    rdi = t131;

    // 0x140aa856e: setb r8b
    r8 = t133;

    // 0x140aa8579: add r12d, dword ptr [rbp - 0xbc]
    r12 = t35;

    // 0x140aa8580: add r12d, ecx
    r12 = t35;

    // 0x140aa8583: sub r12d, edx
    r12 = t35;

    // 0x140aa8586: sub r12d, dword ptr [rbp - 0x60]
    r12 = t35;

    // 0x140aa858a: add r12d, r11d
    r12 = t35;

    // 0x140aa858d: sub r12d, r15d
    r12 = t35;

    // 0x140aa8590: sub r12d, dword ptr [rbp - 0xd0]
    r12 = t35;

    // 0x140aa8597: add r12d, r13d
    r12 = t35;

    // 0x140aa859a: sub r12d, esi
    r12 = t35;

    // 0x140aa859d: sub r12d, dword ptr [rbp - 0x70]
    r12 = t35;

    // 0x140aa85a1: add r12d, ebx
    r12 = t35;

    // 0x140aa85a4: sub r12d, r14d
    r12 = t35;

    // 0x140aa85a7: sub r12d, dword ptr [rbp - 0x38]
    r12 = t35;

    // 0x140aa85ab: mov rax, qword ptr [rbp - 0x100]
    rax = v12110;

    // 0x140aa85b2: shr eax, 0xa
    rax = t134;

    // 0x140aa85b8: mov esi, r12d
    rsi = t35;

    // 0x140aa85bb: sub r12d, r10d
    r12 = t35;

    // 0x140aa85c2: lea eax, [rax + r12*2]
    rax = t135;

    // 0x140aa85d7: and esi, edx
    rsi = t136;

    // 0x140aa85e6: mov esi, r12d
    rsi = t35;

    // 0x140aa85e9: and esi, edx
    rsi = t137;

    // 0x140aa85f2: sub edi, eax
    rdi = t131;

    // 0x140aa85f4: mov esi, edi
    rsi = t131;

    // 0x140aa85f6: and esi, edx
    rsi = t138;

    // 0x140aa85fe: mov ecx, dword ptr [rbp - 0x288]
    rcx = t129;

    // 0x140aa860b: seta dl
    rdx = t139;

    // 0x140aa860e: mov eax, edx
    rax = t140;

    // 0x140aa8616: lea esi, [rdi + r8]
    rsi = t141;

    // 0x140aa8621: add edi, edi
    rdi = t142;

    // 0x140aa8623: and edi, 0x28c
    rdi = t143;

    // 0x140aa8629: mov r8, rdi
    r8 = v13853;

    // 0x140aa8638: add edx, esi
    rdx = t144;

    // 0x140aa863a: mov edi, edx
    rdi = t144;

    // 0x140aa8641: and edi, esi
    rdi = t145;

    // 0x140aa8646: sub edx, eax
    rdx = t146;

    // 0x140aa8648: sub edx, r8d
    rdx = t147;

    // 0x140aa864b: and esi, edx
    rsi = t148;

    // 0x140aa8653: shl edx, 0xb
    rdx = t149;

    // 0x140aa8656: or edx, ecx
    rdx = t150;

    // 0x140aa865f: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v6208;

    // 0x140aa866c: mov rax, qword ptr [rbp - 0x110]
    rax = v7336;

    // 0x140aa867c: mov r14, rdi
    r14 = v13965;

    // 0x140aa867f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8633;

    // 0x140aa86cc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7358;

    // 0x140aa8701: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v12425;

    // 0x140aa8737: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v12486;

    // 0x140aa8756: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8288;

    // 0x140aa8774: mov rbx, qword ptr [rbp - 0x300]
    rbx = v12746;

    // 0x140aa8797: mov r8, rbx
    r8 = v14316;

    // 0x140aa87b8: mov r13, r11
    r13 = v14400;

    // 0x140aa87bb: mov rcx, r14
    rcx = v13994;

    // 0x140aa87f7: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v12950;

    // 0x140aa881a: mov r15, qword ptr [rbp - 0x2f8]
    r15 = v13022;

    // 0x140aa8844: mov rcx, qword ptr [rbp - 0x110]
    rcx = v13975;

    // 0x140aa8880: mov esi, dword ptr [rbp - 0x100]
    rsi = t136;

    // 0x140aa8896: mov r8, qword ptr [rbp - 0x68]
    r8 = v13220;

    // 0x140aa88b6: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v13308;

    // 0x140aa88df: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13998;

    // 0x140aa88f8: mov r9, qword ptr [rbp - 0x78]
    r9 = v14191;

    // 0x140aa8930: mov ecx, dword ptr [rbp - 0x108]
    rcx = t132;

    // 0x140aa893d: seta al
    rax = t151;

    // 0x140aa8940: mov ecx, dword ptr [rbp - 0x188]
    rcx = t152;

    // 0x140aa8946: mov r15, qword ptr [rbp - 0x28]
    r15 = v13682;

    // 0x140aa894a: add r15d, ecx
    r15 = t153;

    // 0x140aa8956: sete dl
    rdx = t154;

    // 0x140aa8959: and edx, ecx
    rdx = t155;

    // 0x140aa895b: or edx, eax
    rdx = t156;

    // 0x140aa895f: mov ecx, dword ptr [rbp - 0x100]
    rcx = t136;

    // 0x140aa8987: mov rcx, rsi
    rcx = v14768;

    // 0x140aa898d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v14118;

    // 0x140aa89ca: mov eax, dword ptr [rbp - 0x108]
    rax = t132;

    // 0x140aa89fd: mov r8, qword ptr [rbp - 0x358]
    r8 = v6418;

    // 0x140aa8a04: mov r9, qword ptr [rbp - 0x350]
    r9 = v8844;

    // 0x140aa8a0b: add r8d, r9d
    r8 = t72;

    // 0x140aa8a0e: add r8d, esi
    r8 = t72;

    // 0x140aa8a11: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14191;

    // 0x140aa8a15: add r8d, esi
    r8 = t72;

    // 0x140aa8a18: sub r8d, dword ptr [rbp - 0x50]
    r8 = t72;

    // 0x140aa8a1c: sub r8d, edi
    r8 = t72;

    // 0x140aa8a1f: add r8d, dword ptr [rbp - 0x60]
    r8 = t72;

    // 0x140aa8a23: sub r8d, ebx
    r8 = t72;

    // 0x140aa8a26: sub r8d, dword ptr [rbp - 0x20]
    r8 = t72;

    // 0x140aa8a2a: add r8d, r10d
    r8 = t72;

    // 0x140aa8a2d: sub r8d, r13d
    r8 = t72;

    // 0x140aa8a33: sub r8d, ebx
    r8 = t72;

    // 0x140aa8a39: add r8d, edi
    r8 = t72;

    // 0x140aa8a3c: sub r8d, r14d
    r8 = t72;

    // 0x140aa8a3f: sub r8d, r11d
    r8 = t72;

    // 0x140aa8a42: add r8d, edx
    r8 = t157;

    // 0x140aa8a45: sub r8d, r15d
    r8 = t157;

    // 0x140aa8a48: sub r8d, r12d
    r8 = t157;

    // 0x140aa8a4b: sub r8d, eax
    r8 = t157;

    // 0x140aa8a5a: sete cl
    rcx = t158;

    // 0x140aa8a5d: and ecx, dword ptr [rbp - 0x1f0]
    rcx = t159;

    // 0x140aa8a6d: setb al
    rax = t160;

    // 0x140aa8a70: or eax, ecx
    rax = t161;

    // 0x140aa8a72: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14118;

    // 0x140aa8a79: add ecx, r9d
    rcx = t72;

    // 0x140aa8a7c: add ecx, esi
    rcx = t72;

    // 0x140aa8a7e: sub ecx, dword ptr [rbp - 0x50]
    rcx = t72;

    // 0x140aa8a81: sub ecx, dword ptr [rbp - 0x80]
    rcx = t72;

    // 0x140aa8a84: add ecx, dword ptr [rbp - 0x60]
    rcx = t72;

    // 0x140aa8a87: sub ecx, dword ptr [rbp - 0x40]
    rcx = t72;

    // 0x140aa8a8a: sub ecx, dword ptr [rbp - 0x20]
    rcx = t72;

    // 0x140aa8a8d: add ecx, r10d
    rcx = t72;

    // 0x140aa8a90: sub ecx, r13d
    rcx = t72;

    // 0x140aa8a93: sub ecx, ebx
    rcx = t72;

    // 0x140aa8a95: add ecx, edi
    rcx = t72;

    // 0x140aa8a97: sub ecx, r14d
    rcx = t72;

    // 0x140aa8a9a: sub ecx, r11d
    rcx = t72;

    // 0x140aa8a9d: sub ecx, r15d
    rcx = t72;

    // 0x140aa8aa0: sub ecx, r12d
    rcx = t72;

    // 0x140aa8aa3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v13753;

    // 0x140aa8aaa: shr edx, 0xa
    rdx = t162;

    // 0x140aa8aad: lea ecx, [rdx + rcx*2]
    rcx = t163;

    // 0x140aa8ab6: sub r8d, ecx
    r8 = t157;

    // 0x140aa8ab9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13782;

    // 0x140aa8abd: shr ecx, 0xa
    rcx = t164;

    // 0x140aa8ac0: lea ecx, [rcx + r8*2]
    rcx = t165;

    // 0x140aa8ac4: and ecx, 0x273
    rcx = t166;

    // 0x140aa8aca: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v13853;

    // 0x140aa8ad1: mov edi, dword ptr [rbp - 0xd0]
    rdi = t167;

    // 0x140aa8ad7: or edx, edi
    rdx = t168;

    // 0x140aa8ad9: neg edx
    rdx = t169;

    // 0x140aa8adb: mov rsi, rdx
    rsi = v15623;

    // 0x140aa8ae6: sete dl
    rdx = t170;

    // 0x140aa8ae9: and edx, edi
    rdx = t171;

    // 0x140aa8aed: mov edi, dword ptr [rbp - 0x98]
    rdi = t148;

    // 0x140aa8b01: mov r9, qword ptr [rbp - 0x348]
    r9 = v9796;

    // 0x140aa8b08: mov rdi, qword ptr [rdi + r9]
    rdi = v9422;

    // 0x140aa8b1a: mov r9, qword ptr [rbp - 0x340]
    r9 = v11176;

    // 0x140aa8b21: mov rdi, qword ptr [rdi + r9]
    rdi = v9422;

    // 0x140aa8b36: mov r9, qword ptr [rbp - 0x330]
    r9 = v11236;

    // 0x140aa8b3d: mov rdi, qword ptr [rdi + r9]
    rdi = v9422;

    // 0x140aa8b4f: mov r9, qword ptr [rbp - 0x320]
    r9 = v11294;

    // 0x140aa8b56: mov rdi, qword ptr [rdi + r9]
    rdi = v9422;

    // 0x140aa8b61: mov rdi, qword ptr [rbp - 0x310]
    rdi = v11508;

    // 0x140aa8b68: mov r9, qword ptr [rbp - 0x308]
    r9 = v11536;

    // 0x140aa8b6f: lea rdi, [r9 + rdi]
    rdi = t172;

    // 0x140aa8b73: seta sil
    rsi = t173;

    // 0x140aa8b77: or esi, edx
    rsi = t174;

    // 0x140aa8b79: add esi, ecx
    rsi = t175;

    // 0x140aa8b7b: add r8d, eax
    r8 = t176;

    // 0x140aa8b7e: sub r8d, esi
    r8 = t177;

    // 0x140aa8b86: mov rcx, qword ptr [rbp - 0x148]
    rcx = v13945;

    // 0x140aa8b8d: and ecx, eax
    rcx = t178;

    // 0x140aa8b8f: shl r8d, 0x16
    r8 = t179;

    // 0x140aa8b93: lea eax, [r8 + rcx]
    rax = t180;

    // 0x140aa8b97: add eax, 0x4e400000
    rax = t181;

    // 0x140aa8b9c: mov rcx, qword ptr [rbp - 0x318]
    rcx = v11569;

    // 0x140aa8ba6: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140aa8bad: add eax, 8
    rax = t182;

    // 0x140aa8bb5: and eax, ecx
    rax = t183;

    // 0x140aa8bbc: setb cl
    rcx = t184;

    // 0x140aa8bbf: mov rsi, qword ptr [rbp - 0x338]
    rsi = v11381;

    // 0x140aa8bc6: add esi, ecx
    rsi = t185;

    // 0x140aa8bc8: mov rdx, rsi
    rdx = v15867;

    // 0x140aa8bcb: shl rdx, 0x18
    rdx = t186;

    // 0x140aa8bcf: or rdx, rax
    rdx = t187;

    // 0x140aa8bda: sete al
    rax = t188;

    // 0x140aa8bdd: and eax, ecx
    rax = t189;

    // 0x140aa8bdf: add eax, dword ptr [rbp - 0x328]
    rax = t190;

    // 0x140aa8be5: shl rax, 0x30
    rax = t191;

    // 0x140aa8bf3: and rdx, rcx
    rdx = t192;

    // 0x140aa8bf6: or rdx, rax
    rdx = t193;

    // 0x140aa8c00: sub rax, rdx
    rax = t194;

    // 0x140aa8c0a: sub rdx, rsi
    rdx = t195;

    // 0x140aa8c0d: imul rax, qword ptr [rbp - 0x88]
    rax = v15949;

    // 0x140aa8c15: add rax, rdx
    rax = t196;

    // 0x140aa8c22: mov r15, qword ptr [rbp - 0x198]
    r15 = v2794;

    // 0x140aa8c3b: add rsi, rax
    rsi = v15957;

    // 0x140aa8c42: sub rcx, rax
    rcx = v15990;

    // 0x140aa8c5b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2879;

    // 0x140aa8c6a: mov r11, qword ptr [rbp - 0x118]
    r11 = v2834;

    // 0x140aa8c8a: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3258;

    // 0x140aa8c98: mov rcx, rdi
    rcx = v16093;

    // 0x140aa8c9f: mov r8, rdi
    r8 = v16093;

    // 0x140aa8cb7: mov r14, r8
    r14 = v16133;

    // 0x140aa8ccb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10824;

    // 0x140aa8cd2: mov r8, rdx
    r8 = v16155;

    // 0x140aa8cdc: mov rcx, r8
    rcx = v16166;

    // 0x140aa8ce3: mov rsi, r8
    rsi = v16166;

    // 0x140aa8cfa: mov r10, rdx
    r10 = v16155;

    // 0x140aa8d04: mov rcx, r10
    rcx = v16213;

    // 0x140aa8d0b: mov r8, r10
    r8 = v16213;

    // 0x140aa8d2d: mov r9, rdx
    r9 = v16155;

    // 0x140aa8d37: mov rcx, r9
    rcx = v16275;

    // 0x140aa8d3e: mov r10, r9
    r10 = v16275;

    // 0x140aa8d55: mov r8, rcx
    r8 = v16306;

    // 0x140aa8d73: mov r10, rcx
    r10 = v16346;

    // 0x140aa8d93: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v3872;

    // 0x140aa8daa: sub rdi, r9
    rdi = v16395;

    // 0x140aa8db8: mov rcx, r8
    rcx = v16313;

    // 0x140aa8dcb: mov r11, rdx
    r11 = v16155;

    // 0x140aa8dd5: mov rcx, r11
    rcx = v16444;

    // 0x140aa8ddc: mov r14, r11
    r14 = v16444;

    // 0x140aa8de6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16002;

    // 0x140aa8e1c: mov r11, rcx
    r11 = v16533;

    // 0x140aa8e34: mov rcx, rdx
    rcx = v16562;

    // 0x140aa8e3b: mov rbx, rdx
    rbx = v16562;

    // 0x140aa8e53: add rdi, r9
    rdi = v16380;

    // 0x140aa8e56: mov rax, rbx
    rax = v16602;

    // 0x140aa8e59: sub rax, rdi
    rax = v16628;

    // 0x140aa8e77: mov r11, qword ptr [rbp - 0x150]
    r11 = v3739;

    // 0x140aa8e7e: mov r10, r11
    r10 = v16654;

    // 0x140aa8e81: xor r10, r9
    r10 = v16652;

    // 0x140aa8e88: mov rcx, r10
    rcx = v16665;

    // 0x140aa8e8f: mov rax, r10
    rax = v16665;

    // 0x140aa8e96: shr rax, cl
    rax = v16680;

    // 0x140aa8e99: add rsi, rdi
    rsi = v16620;

    // 0x140aa8ead: mov r9, r11
    r9 = v16654;

    // 0x140aa8eb0: xor r9, rdi
    r9 = v16713;

    // 0x140aa8eb7: mov rcx, r9
    rcx = v16724;

    // 0x140aa8ebe: mov r10, r9
    r10 = v16724;

    // 0x140aa8edf: mov rdx, rcx
    rdx = v16773;

    // 0x140aa8ef0: mov r9, r11
    r9 = v16654;

    // 0x140aa8ef3: xor r9, rdi
    r9 = v16793;

    // 0x140aa8efa: mov rcx, r9
    rcx = v16804;

    // 0x140aa8f01: mov r10, r9
    r10 = v16804;

    // 0x140aa8f22: mov r8, rcx
    r8 = v16853;

    // 0x140aa8f33: mov r10, r11
    r10 = v16654;

    // 0x140aa8f36: xor r10, rdi
    r10 = v16873;

    // 0x140aa8f3d: mov rcx, r10
    rcx = v16884;

    // 0x140aa8f44: mov r9, r10
    r9 = v16884;

    // 0x140aa8f65: mov rcx, rax
    rcx = v16933;

    // 0x140aa8f6c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2866;

    // 0x140aa8f75: mov r11, r15
    r11 = v15981;

    // 0x140aa8f85: sub r14, rsi
    r14 = v16966;

    // 0x140aa8f93: mov rax, r8
    rax = v16860;

    // 0x140aa8fab: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2879;

    // 0x140aa8fb2: xor r9, rax
    r9 = v17018;

    // 0x140aa8fb9: mov rcx, r9
    rcx = v17029;

    // 0x140aa8fc0: mov r10, r9
    r10 = v17029;

    // 0x140aa8fe7: sub r10, rsi
    r10 = v17083;

    // 0x140aa8fea: sub r10, r14
    r10 = v17101;

    // 0x140aa8ff7: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3258;

    // 0x140aa8ffe: mov r15, rdi
    r15 = v17119;

    // 0x140aa9008: mov rcx, r15
    rcx = v17130;

    // 0x140aa900f: mov rax, r15
    rax = v17130;

    // 0x140aa9037: mov r15, rdi
    r15 = v17119;

    // 0x140aa9041: mov rcx, r15
    rcx = v17191;

    // 0x140aa9048: mov r10, r15
    r10 = v17191;

    // 0x140aa9066: mov r15, rdi
    r15 = v17119;

    // 0x140aa9070: mov rcx, r15
    rcx = v17249;

    // 0x140aa9077: mov r13, r15
    r13 = v17249;

    // 0x140aa90b2: mov rbx, rdi
    rbx = v17119;

    // 0x140aa90bc: mov rcx, rbx
    rcx = v17332;

    // 0x140aa90c3: mov r15, rbx
    r15 = v17332;

    // 0x140aa90e8: mov rax, r11
    rax = v16957;

    // 0x140aa90f2: mov rax, qword ptr [rbp - 0x118]
    rax = v2834;

    // 0x140aa9100: add rbx, rsi
    rbx = v16694;

    // 0x140aa910d: sub r15, rbx
    r15 = v17422;

    // 0x140aa9139: mov r13, rdi
    r13 = v17119;

    // 0x140aa9143: mov rcx, r13
    rcx = v17478;

    // 0x140aa914a: mov rax, r13
    rax = v17478;

    // 0x140aa9165: mov rcx, rax
    rcx = v17518;

    // 0x140aa9168: sub rcx, rsi
    rcx = v17536;

    // 0x140aa916b: sub rcx, r14
    rcx = v17538;

    // 0x140aa916e: sub rcx, r9
    rcx = v17546;

    // 0x140aa9171: sub rcx, r15
    rcx = v17554;

    // 0x140aa9181: add rbx, qword ptr [rbp - 0x2e0]
    rbx = v3219;

    // 0x140aa9188: add rbx, r15
    rbx = v17580;

    // 0x140aa919c: add rax, rsi
    rax = v17598;

    // 0x140aa91a3: mov rax, qword ptr [rbp - 0x238]
    rax = v10068;

    // 0x140aa91b1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10097;

    // 0x140aa91c9: mov rax, qword ptr [rbp - 0x260]
    rax = v3232;

    // 0x140aa91d0: imul r9, rax
    r9 = t197;

    // 0x140aa91d4: mov r10, qword ptr [rbp - 0x10]
    r10 = v16405;

    // 0x140aa91d8: or r10, qword ptr [rbp - 0x28]
    r10 = v16533;

    // 0x140aa91dc: or rcx, r10
    rcx = v17640;

    // 0x140aa91df: mov r15, r10
    r15 = v17659;

    // 0x140aa91e2: mov r10, rcx
    r10 = v17666;

    // 0x140aa91e5: mov r12, rcx
    r12 = v17666;

    // 0x140aa91e8: imul r10, rax
    r10 = v17651;

    // 0x140aa91f6: mov rcx, r10
    rcx = v17679;

    // 0x140aa91f9: imul rcx, rbx
    rcx = t198;

    // 0x140aa91fd: add rcx, r9
    rcx = t199;

    // 0x140aa9200: imul r10, rsi
    r10 = t200;

    // 0x140aa920e: mov r9, rax
    r9 = v17651;

    // 0x140aa9211: imul rsi, rax
    rsi = t201;

    // 0x140aa9215: imul r9, rbx
    r9 = t202;

    // 0x140aa9219: add rsi, r10
    rsi = t203;

    // 0x140aa921c: add r9, r10
    r9 = t204;

    // 0x140aa921f: mov r10, rdx
    r10 = v17065;

    // 0x140aa9222: mov rax, qword ptr [rbp - 0x80]
    rax = v16976;

    // 0x140aa9226: or r10, rax
    r10 = v17733;

    // 0x140aa922d: add rcx, rsi
    rcx = v17691;

    // 0x140aa9230: sub r9, rsi
    r9 = v17723;

    // 0x140aa9233: mov rsi, r8
    rsi = v17460;

    // 0x140aa9236: mov r14, r8
    r14 = v17460;

    // 0x140aa9239: mov r8, qword ptr [rbp - 0x88]
    r8 = v17432;

    // 0x140aa9240: or r14, r8
    r14 = v17766;

    // 0x140aa9247: add r9, rcx
    r9 = v17746;

    // 0x140aa9251: mov rcx, rax
    rcx = v17733;

    // 0x140aa9254: or rcx, r8
    rcx = v17766;

    // 0x140aa9257: mov r9, r8
    r9 = v17766;

    // 0x140aa925a: or rcx, rsi
    rcx = v17762;

    // 0x140aa925d: mov r13, rsi
    r13 = v17762;

    // 0x140aa9267: or rcx, r12
    rcx = v17677;

    // 0x140aa9271: or rcx, rdx
    rcx = v17829;

    // 0x140aa9282: imul rsi, rcx
    rsi = v17865;

    // 0x140aa9293: imul rcx, qword ptr [rbp - 0x370]
    rcx = v3245;

    // 0x140aa92a2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16509;

    // 0x140aa92ad: mov rsi, qword ptr [rbp - 0x78]
    rsi = v15678;

    // 0x140aa92b4: mov rcx, r14
    rcx = v17768;

    // 0x140aa92b7: or rcx, rax
    rcx = v17733;

    // 0x140aa92ba: or rcx, rdx
    rcx = v17065;

    // 0x140aa92bd: mov rbx, rcx
    rbx = v17924;

    // 0x140aa92da: or rax, rbx
    rax = v17978;

    // 0x140aa92e4: imul rdi, rax
    rdi = v17907;

    // 0x140aa92f2: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140aa92f9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15712;

    // 0x140aa92fd: sub rcx, rax
    rcx = t205;

    // 0x140aa930e: imul rdx, rax
    rdx = t206;

    // 0x140aa9312: sub rdx, rcx
    rdx = v18039;

    // 0x140aa9319: add rdx, rcx
    rdx = v18033;

    // 0x140aa931c: add rax, rdx
    rax = v18021;

    // 0x140aa9326: add rdx, rax
    rdx = v18063;

    // 0x140aa933a: imul rdx, qword ptr [rbp - 0x228]
    rdx = t207;

    // 0x140aa9354: add rcx, rdx
    rcx = v18104;

    // 0x140aa9357: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3271;

    // 0x140aa935e: mov rsi, qword ptr [rbp - 0x210]
    rsi = v11018;

    // 0x140aa9365: add rax, rsi
    rax = t208;

    // 0x140aa9379: add rdx, rsi
    rdx = t209;

    // 0x140aa937c: mov rsi, qword ptr [rbp - 0x218]
    rsi = v11332;

    // 0x140aa938b: add rcx, rsi
    rcx = v18114;

    // 0x140aa938e: sub rax, rsi
    rax = v18126;

    // 0x140aa9391: sub rdx, rsi
    rdx = v18143;

    // 0x140aa9394: mov rsi, rax
    rsi = v18176;

    // 0x140aa93a2: sub rdx, rsi
    rdx = v18184;

    // 0x140aa93af: add r8, rdx
    r8 = t210;

    // 0x140aa93b2: add rcx, rsi
    rcx = v18168;

    // 0x140aa93b5: sub rax, rsi
    rax = v18176;

    // 0x140aa93bc: add rcx, r8
    rcx = v18227;

    // 0x140aa93bf: sub rax, r8
    rax = v18235;

    // 0x140aa93c6: add rax, rcx
    rax = v18247;

    // 0x140aa93d6: mov rcx, qword ptr [rbp - 0x378]
    rcx = v3432;

    // 0x140aa93dd: or rcx, qword ptr [rbp - 0x380]
    rcx = v3137;

    // 0x140aa93e7: mov rax, qword ptr [rbp - 0x38]
    rax = v16933;

    // 0x140aa93f3: setne dl
    rdx = t211;

    // 0x140aa93f6: and dl, cl
    rdx = t212;

    // 0x140aa93f8: or dl, bl
    rdx = t211;

    // 0x140aa93fa: and dl, r11b
    rdx = t211;

    // 0x140aa9400: or rax, r14
    rax = v18345;

    // 0x140aa940d: imul rcx, rax
    rcx = v18354;

    // 0x140aa941e: imul rax, qword ptr [rbp - 0x388]
    rax = v3310;

    // 0x140aa942a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2879;

    // 0x140aa9442: or rcx, rax
    rcx = v18396;

    // 0x140aa944f: imul rax, rcx
    rax = v18405;

    // 0x140aa945d: imul rdx, rcx
    rdx = v18411;

    // 0x140aa9461: mov rcx, r15
    rcx = v17673;

    // 0x140aa9464: or rcx, qword ptr [rbp - 0xb8]
    rcx = v10126;

    // 0x140aa9479: add rsi, rdx
    rsi = v18413;

    // 0x140aa947c: lea r13, [rdx + rdi]
    r13 = v18413;

    // 0x140aa9484: add rax, rcx
    rax = v18407;

    // 0x140aa9487: sub rsi, rcx
    rsi = v18432;

    // 0x140aa948a: sub r13, rcx
    r13 = v18440;

    // 0x140aa9491: add rax, rsi
    rax = v18446;

    // 0x140aa9494: sub r13, rsi
    r13 = v18462;

    // 0x140aa949b: add r13, rax
    r13 = v18474;

    // 0x140aa949e: mov rax, qword ptr [rbp - 0x268]
    rax = v3323;

    // 0x140aa94a5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15695;

    // 0x140aa94ac: sub rax, rcx
    rax = t213;

    // 0x140aa94af: mov rdx, qword ptr [rbp - 0x118]
    rdx = v17980;

    // 0x140aa94b6: imul rax, rdx
    rax = v18506;

    // 0x140aa94ba: add rax, rcx
    rax = t214;

    // 0x140aa94c4: mov rax, qword ptr [rbp - 0x270]
    rax = v3336;

    // 0x140aa94cb: mov rcx, qword ptr [rbp - 0x250]
    rcx = v10839;

    // 0x140aa94d2: sub rax, rcx
    rax = t215;

    // 0x140aa94d5: imul rax, rdx
    rax = v18543;

    // 0x140aa94d9: add rax, rcx
    rax = t216;

    // 0x140aa94f1: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v3349;

    // 0x140aa94fc: mov r15, r12
    r15 = v17677;

    // 0x140aa950d: mov rdx, r15
    rdx = v18586;

    // 0x140aa9514: add rdx, rcx
    rdx = v18580;

    // 0x140aa9527: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v4590;

    // 0x140aa9534: mov r10, rsi
    r10 = v18623;

    // 0x140aa9541: add rcx, r15
    rcx = v18617;

    // 0x140aa9548: mov r9, qword ptr [rbp - 0x168]
    r9 = v3663;

    // 0x140aa957a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3587;

    // 0x140aa9588: mov rsi, r9
    rsi = v18751;

    // 0x140aa959e: mov rdi, rdx
    rdi = v18788;

    // 0x140aa95a8: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4557;

    // 0x140aa9659: mov r12, qword ptr [rbp - 0x368]
    r12 = v2673;

    // 0x140aa9660: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17610;

    // 0x140aa9668: mov rcx, qword ptr [rbp - 0x260]
    rcx = v17779;

    // 0x140aa9674: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v17881;

    // 0x140aa9680: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v18002;

    // 0x140aa968c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v18083;

    // 0x140aa9698: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v18267;

    // 0x140aa96a7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18370;

    // 0x140aa96bb: mov rcx, qword ptr [rbp - 0x268]
    rcx = v18520;

    // 0x140aa96ca: mov rcx, qword ptr [rbp - 0x270]
    rcx = v18555;

    // 0x140aa96f0: or r8, rax
    r8 = v19274;

    // 0x140aa9701: add rax, qword ptr [rbp - 0x78]
    rax = v19297;

    // 0x140aa970f: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v3349;

    // 0x140aa972c: mov r13, qword ptr [rbp - 0x80]
    r13 = v16976;

    // 0x140aa9734: sub r15, rax
    r15 = v18617;

    // 0x140aa9737: add rcx, r15
    rcx = v19333;

    // 0x140aa973a: add r14, r15
    r14 = v19333;

    // 0x140aa973d: add rdx, r15
    rdx = v19333;

    // 0x140aa9740: add rax, qword ptr [rbp - 0xa0]
    rax = v18598;

    // 0x140aa974c: sub r14, rcx
    r14 = v19349;

    // 0x140aa974f: sub rdx, rcx
    rdx = v19357;

    // 0x140aa9752: add rax, rcx
    rax = v19373;

    // 0x140aa975d: sub rdx, r14
    rdx = v19385;

    // 0x140aa9760: add rax, r14
    rax = v19401;

    // 0x140aa9763: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v17762;

    // 0x140aa976e: add rax, rdx
    rax = v19423;

    // 0x140aa9779: mov rax, qword ptr [rbp - 0x390]
    rax = v3362;

    // 0x140aa9780: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10824;

    // 0x140aa9787: sub rax, rcx
    rax = t217;

    // 0x140aa978a: imul rax, qword ptr [rbp - 0x118]
    rax = v19450;

    // 0x140aa9792: add rax, rcx
    rax = t218;

    // 0x140aa97a7: imul rax, qword ptr [rbp - 0xf8]
    rax = t219;

    // 0x140aa97c1: add rcx, rax
    rcx = v19483;

    // 0x140aa97c4: mov rax, qword ptr [rbp - 0x258]
    rax = v11098;

    // 0x140aa97cb: add rax, qword ptr [rbp - 0x398]
    rax = t220;

    // 0x140aa97d2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11313;

    // 0x140aa97de: add rcx, rdx
    rcx = v19493;

    // 0x140aa97e1: sub rax, rdx
    rax = v19503;

    // 0x140aa97e9: add rax, rcx
    rax = v19517;

    // 0x140aa9802: mov r10, qword ptr [rbp - 0x3a0]
    r10 = v3388;

    // 0x140aa9809: imul rsi, r10
    rsi = t221;

    // 0x140aa980d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v17677;

    // 0x140aa9814: imul rbx, r10
    rbx = v19560;

    // 0x140aa9822: mov rax, rbx
    rax = v19568;

    // 0x140aa9825: imul rax, rdx
    rax = t222;

    // 0x140aa9829: add rax, rsi
    rax = t223;

    // 0x140aa982c: imul rbx, rcx
    rbx = t224;

    // 0x140aa983a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2879;

    // 0x140aa9841: mov r8, r11
    r8 = v19594;

    // 0x140aa9844: xor r8, rsi
    r8 = v19592;

    // 0x140aa984b: mov rcx, r8
    rcx = v19605;

    // 0x140aa9852: mov rdi, r8
    rdi = v19605;

    // 0x140aa9869: xor r11, r8
    r11 = v19641;

    // 0x140aa9870: mov rcx, r11
    rcx = v19650;

    // 0x140aa9877: mov r9, r11
    r9 = v19650;

    // 0x140aa98ae: imul rcx, r10
    rcx = t225;

    // 0x140aa98bc: add rdi, rcx
    rdi = t226;

    // 0x140aa98bf: add rdi, rbx
    rdi = t227;

    // 0x140aa98c2: mov r8, r13
    r8 = v19327;

    // 0x140aa98c9: add rax, rdi
    rax = v19580;

    // 0x140aa98cc: sub rbx, rdi
    rbx = v19588;

    // 0x140aa98cf: add rsi, rcx
    rsi = t228;

    // 0x140aa98dc: add rcx, rsi
    rcx = t229;

    // 0x140aa98df: imul rdx, r10
    rdx = t230;

    // 0x140aa98ed: imul rsi, r10
    rsi = t231;

    // 0x140aa98f1: add rcx, rbx
    rcx = t232;

    // 0x140aa98f4: add rdx, rbx
    rdx = t233;

    // 0x140aa98f7: add rsi, rbx
    rsi = t234;

    // 0x140aa98fa: mov r9, qword ptr [rbp - 0x68]
    r9 = v17065;

    // 0x140aa9902: add rax, rcx
    rax = v19746;

    // 0x140aa9905: sub rdx, rcx
    rdx = v19798;

    // 0x140aa9908: sub rsi, rcx
    rsi = v19806;

    // 0x140aa990b: mov r14, qword ptr [rbp - 0x88]
    r14 = v17432;

    // 0x140aa9916: add rax, rdx
    rax = v19820;

    // 0x140aa9919: sub rsi, rdx
    rsi = v19836;

    // 0x140aa9920: add rsi, rax
    rsi = v19850;

    // 0x140aa993c: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10126;

    // 0x140aa9947: mov r11, qword ptr [rbp - 0x2e0]
    r11 = v3219;

    // 0x140aa994e: lea rcx, [r11 + rdx]
    rcx = v19905;

    // 0x140aa9952: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v15729;

    // 0x140aa9969: mov r13, qword ptr [rbp - 0x10]
    r13 = v17673;

    // 0x140aa9971: add rdx, rax
    rdx = v19931;

    // 0x140aa997e: sub rsi, rdx
    rsi = v19943;

    // 0x140aa9985: mov rdi, qword ptr [rbp - 0x158]
    rdi = v17083;

    // 0x140aa998c: sub rdi, rdx
    rdi = v19957;

    // 0x140aa998f: sub rdi, rsi
    rdi = v19959;

    // 0x140aa9992: mov r8, rdi
    r8 = v19967;

    // 0x140aa99b4: sub r10, r8
    r10 = v19993;

    // 0x140aa99b7: sub r10, rdx
    r10 = v19995;

    // 0x140aa99ba: mov r9, qword ptr [rbp - 0x150]
    r9 = v17518;

    // 0x140aa99c1: sub r9, rdx
    r9 = v20011;

    // 0x140aa99c4: sub r9, rsi
    r9 = v20013;

    // 0x140aa99c7: sub r9, rdi
    r9 = v20021;

    // 0x140aa99ce: sub r9, r10
    r9 = v20029;

    // 0x140aa99de: add rax, rcx
    rax = v19907;

    // 0x140aa99e1: add rax, r8
    rax = v20059;

    // 0x140aa99e4: add rax, r10
    rax = v20067;

    // 0x140aa99f8: add rcx, rdx
    rcx = v20085;

    // 0x140aa9a3c: mov r9, qword ptr [rbp - 0x3a8]
    r9 = v3297;

    // 0x140aa9a43: mov rdx, r11
    rdx = v19905;

    // 0x140aa9a56: add rcx, rax
    rcx = v20174;

    // 0x140aa9a87: add rcx, rdx
    rcx = v20213;

    // 0x140aa9a8e: sub rdx, rcx
    rdx = v20209;

    // 0x140aa9a9b: add rsi, rdx
    rsi = v20235;

    // 0x140aa9aa6: sub rdx, rsi
    rdx = v20227;

    // 0x140aa9ab3: add rdi, rdx
    rdi = v20257;

    // 0x140aa9aba: sub rdx, rdi
    rdx = v20249;

    // 0x140aa9ac7: add r8, rdx
    r8 = v20279;

    // 0x140aa9ace: add rax, r9
    rax = v20160;

    // 0x140aa9ad1: add rax, rcx
    rax = v20293;

    // 0x140aa9ad4: add rax, rsi
    rax = v20301;

    // 0x140aa9ad7: add rax, rdi
    rax = v20309;

    // 0x140aa9ada: add rax, r8
    rax = v20317;

    // 0x140aa9af5: pop rbp
    rbp = v2057;

    // 0x1415d6b67: mov rbp, rsp
    rbp = v20364;

    // 0x1415d6b6a: sub rsp, 0x190
    rsp = 0x7fff001feca0;

    // 0x1415d6b71: mov r8, qword ptr [r12 + 0x50]
    r8 = v19180;

    // 0x1415d6b76: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415d6b82: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1415d6b91: mov rdx, qword ptr [r12 + 0x198]
    rdx = v20097;

    // 0x1415d6bc0: mov rdi, rsi
    rdi = v20447;

    // 0x1415d6bd8: mov rsi, rdx
    rsi = v20414;

    // 0x1415d6bfb: mov r9, rsi
    r9 = v20474;

    // 0x1415d6c0f: mov rax, rcx
    rax = v20401;

    // 0x1415d6c12: sub rax, r8
    rax = t235;

    // 0x1415d6c26: add rcx, rax
    rcx = t236;

    // 0x1415d6c33: add rax, rcx
    rax = t237;

    // 0x1415d6c36: mov r9, rdi
    r9 = v20449;

    // 0x1415d6c3d: imul rdx, rdi
    rdx = v20493;

    // 0x1415d6c41: mov rcx, qword ptr [r12 + 0x158]
    rcx = v19537;

    // 0x1415d6c5a: imul rdi, rcx
    rdi = t238;

    // 0x1415d6c5e: mov r13, rdi
    r13 = v20613;

    // 0x1415d6c68: xor rsi, qword ptr [r12 + 0xf8]
    rsi = t239;

    // 0x1415d6c77: imul rax, r9
    rax = v20573;

    // 0x1415d6c80: mov ecx, r8d
    rcx = t240;

    // 0x1415d6c83: and ecx, ebx
    rcx = t241;

    // 0x1415d6c85: mov edi, ecx
    rdi = t241;

    // 0x1415d6c8a: lea esi, [r8 + 0xc]
    rsi = t242;

    // 0x1415d6c8e: and esi, ebx
    rsi = t243;

    // 0x1415d6c90: mov r10, r8
    r10 = v20386;

    // 0x1415d6c97: shr r10, 0x1f
    r10 = t244;

    // 0x1415d6ca2: mov ecx, r10d
    rcx = t245;

    // 0x1415d6ca5: and ecx, ebx
    rcx = t246;

    // 0x1415d6ca7: mov r9d, ecx
    r9 = t246;

    // 0x1415d6caf: mov ecx, r10d
    rcx = t247;

    // 0x1415d6cb2: adc ecx, 0
    rcx = t248;

    // 0x1415d6cb5: mov edi, ecx
    rdi = t248;

    // 0x1415d6cb7: shl rcx, 0x1f
    rcx = t249;

    // 0x1415d6cbb: or rsi, rcx
    rsi = t250;

    // 0x1415d6cbe: and edi, ebx
    rdi = t251;

    // 0x1415d6cc0: mov rcx, r8
    rcx = v20386;

    // 0x1415d6cc3: shr rcx, 0x3e
    rcx = t252;

    // 0x1415d6cd1: adc cl, 0
    rcx = t253;

    // 0x1415d6cd4: movzx r8d, cl
    r8 = t254;

    // 0x1415d6cd8: shl r8, 0x3e
    r8 = t255;

    // 0x1415d6ce6: and rsi, rcx
    rsi = t256;

    // 0x1415d6ce9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v19870;

    // 0x1415d6d02: imul r14, rcx
    r14 = t257;

    // 0x1415d6d06: mov edi, r14d
    rdi = t258;

    // 0x1415d6d13: mov r11, rdi
    r11 = v20856;

    // 0x1415d6d16: xor r11, r9
    r11 = t259;

    // 0x1415d6d19: imul r11, r9
    r11 = t260;

    // 0x1415d6d1d: mov rcx, r11
    rcx = v20869;

    // 0x1415d6d20: shr rcx, 0x3c
    rcx = t261;

    // 0x1415d6d24: mov r10, r11
    r10 = v20869;

    // 0x1415d6d27: shr r10, 0x20
    r10 = t262;

    // 0x1415d6d2b: shr r10, cl
    r10 = t263;

    // 0x1415d6d2e: or rsi, r8
    rsi = t264;

    // 0x1415d6d31: xor r10, r11
    r10 = t265;

    // 0x1415d6d34: imul r10, r9
    r10 = t266;

    // 0x1415d6d42: mov r11, rdi
    r11 = v20856;

    // 0x1415d6d45: xor r11, r9
    r11 = t267;

    // 0x1415d6d48: imul r11, r9
    r11 = t268;

    // 0x1415d6d4c: mov rcx, r11
    rcx = v20927;

    // 0x1415d6d4f: shr rcx, 0x3c
    rcx = t269;

    // 0x1415d6d53: mov r8, r11
    r8 = v20927;

    // 0x1415d6d56: shr r8, 0x20
    r8 = t270;

    // 0x1415d6d5a: shr r8, cl
    r8 = t271;

    // 0x1415d6d5d: xor r8, r11
    r8 = t272;

    // 0x1415d6d60: imul r8, r9
    r8 = t273;

    // 0x1415d6d64: xor r10, r8
    r10 = t274;

    // 0x1415d6d71: xor r9, r10
    r9 = t275;

    // 0x1415d6d7e: mov r11, rdi
    r11 = v20856;

    // 0x1415d6d81: xor r11, r10
    r11 = t276;

    // 0x1415d6d84: imul r11, r10
    r11 = t277;

    // 0x1415d6d88: mov rcx, r11
    rcx = v20994;

    // 0x1415d6d8b: shr rcx, 0x3c
    rcx = t278;

    // 0x1415d6d8f: mov rbx, r11
    rbx = v20994;

    // 0x1415d6d92: shr rbx, 0x20
    rbx = t279;

    // 0x1415d6d96: shr rbx, cl
    rbx = t280;

    // 0x1415d6d99: xor rbx, r11
    rbx = t281;

    // 0x1415d6d9c: imul rbx, r10
    rbx = t282;

    // 0x1415d6da0: xor rbx, r8
    rbx = t283;

    // 0x1415d6dad: xor r10, rbx
    r10 = t284;

    // 0x1415d6dba: xor rdi, r11
    rdi = t285;

    // 0x1415d6dbd: imul rdi, r11
    rdi = t286;

    // 0x1415d6dc1: mov rcx, rdi
    rcx = v21059;

    // 0x1415d6dc4: shr rcx, 0x3c
    rcx = t287;

    // 0x1415d6dc8: mov rbx, rdi
    rbx = v21059;

    // 0x1415d6dcb: shr rbx, 0x20
    rbx = t288;

    // 0x1415d6dcf: shr rbx, cl
    rbx = t289;

    // 0x1415d6dd2: or r10, r9
    r10 = t290;

    // 0x1415d6dd5: xor rbx, rdi
    rbx = t291;

    // 0x1415d6dd8: imul rbx, r11
    rbx = t292;

    // 0x1415d6ddc: xor rbx, r8
    rbx = t293;

    // 0x1415d6de9: xor rdi, rbx
    rdi = t294;

    // 0x1415d6df3: sub rcx, rsi
    rcx = t295;

    // 0x1415d6df6: or rdi, r10
    rdi = t296;

    // 0x1415d6df9: setne bl
    rbx = t297;

    // 0x1415d6dfc: mov r11, r14
    r11 = v20851;

    // 0x1415d6dff: mov edi, r11d
    rdi = t298;

    // 0x1415d6e02: shr edi, 0x16
    rdi = t299;

    // 0x1415d6e05: mov r8d, r11d
    r8 = t300;

    // 0x1415d6e08: not r8d
    r8 = t301;

    // 0x1415d6e15: sete r9b
    r9 = t302;

    // 0x1415d6e19: mov r10d, r11d
    r10 = t303;

    // 0x1415d6e23: shr r10d, 0xb
    r10 = t304;

    // 0x1415d6e27: add r10d, r9d
    r10 = t305;

    // 0x1415d6e34: sete r8b
    r8 = t306;

    // 0x1415d6e38: and r8d, r9d
    r8 = t307;

    // 0x1415d6e41: add r10d, r9d
    r10 = t308;

    // 0x1415d6e4a: and r10d, r11d
    r10 = t309;

    // 0x1415d6e53: mov r9, qword ptr [r12]
    r9 = v19128;

    // 0x1415d6e5e: mov r9, qword ptr [r12 + 8]
    r9 = v19141;

    // 0x1415d6e6a: mov r9, qword ptr [r12 + 0x30]
    r9 = v19154;

    // 0x1415d6e76: mov r9, qword ptr [r12 + 0x88]
    r9 = v19193;

    // 0x1415d6e85: mov r9, qword ptr [r12 + 0xe8]
    r9 = v19206;

    // 0x1415d6e94: mov r9, qword ptr [r12 + 0xf0]
    r9 = v18494;

    // 0x1415d6ea3: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1415d6ec1: mov r9, qword ptr [r12 + 0x128]
    r9 = v19427;

    // 0x1415d6ed4: setb r11b
    r11 = t310;

    // 0x1415d6ed8: or r11d, r8d
    r11 = t311;

    // 0x1415d6edb: lea edx, [rdi + r11]
    rdx = t312;

    // 0x1415d6edf: dec edx
    rdx = t313;

    // 0x1415d6ee1: shr edx, 9
    rdx = t314;

    // 0x1415d6ee4: and edx, 1
    rdx = t315;

    // 0x1415d6ee7: mov r8d, r14d
    r8 = t316;

    // 0x1415d6eea: shr r8d, 0x1f
    r8 = t317;

    // 0x1415d6ef5: mov edi, r8d
    rdi = t317;

    // 0x1415d6ef8: xor dil, dl
    rdi = t318;

    // 0x1415d6efb: and dil, r8b
    rdi = t319;

    // 0x1415d6efe: xor dil, dl
    rdi = t320;

    // 0x1415d6f01: xor dil, 1
    rdi = t321;

    // 0x1415d6f05: and dil, bl
    rdi = t322;

    // 0x1415d6f08: mov edx, r8d
    rdx = t317;

    // 0x1415d6f0b: xor dl, dil
    rdx = t323;

    // 0x1415d6f0e: and dl, r8b
    rdx = t324;

    // 0x1415d6f11: xor dl, dil
    rdx = t325;

    // 0x1415d6f14: movzx edx, dl
    rdx = t326;

    // 0x1415d6f1b: imul rcx, rdx
    rcx = t327;

    // 0x1415d6f1f: mov rdx, r15
    rdx = v20451;

    // 0x1415d6f22: sub rdx, rsi
    rdx = t328;

    // 0x1415d6f25: add rsi, rcx
    rsi = t329;

    // 0x1415d6f2c: sub rdx, rcx
    rdx = t330;

    // 0x1415d6f2f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20386;

    // 0x1415d6f3b: imul rdx, qword ptr [rbp - 0x20]
    rdx = v21562;

    // 0x1415d6f65: setne cl
    rcx = t331;

    // 0x1415d6f68: add cl, dl
    rcx = t331;

    // 0x1415d6f6a: shl cl, 3
    rcx = t331;

    // 0x1415d6f6d: or cl, al
    rcx = t332;

    // 0x1415d6f97: mov r10, r9
    r10 = v21690;

    // 0x1415d6fb4: mov r15, rsi
    r15 = v21600;

    // 0x1415d6fc4: mov r13, r10
    r13 = v21746;

    // 0x1415d720b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v22265;

    // 0x1415d7408: and r9d, eax
    r9 = 0x380;

    // 0x1415d755a: or r13d, esi
    r13 = 0xf3ae7ce1;

    // 0x1415d7567: mov rsi, qword ptr [rbp - 0x88]
    rsi = v21332;

    // 0x1415d757c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v20388;

    // 0x1415d75d5: mov r14, qword ptr [rbp - 0x38]
    r14 = v21516;

    // 0x1415d75d9: imul rcx, r14
    rcx = t333;

    // 0x1415d75dd: sub rax, rcx
    rax = t334;

    // 0x1415d75e3: add rcx, rdx
    rcx = t335;

    // 0x1415d75e6: mov r11, qword ptr [rbp - 0x20]
    r11 = v20449;

    // 0x1415d75ea: imul rax, r11
    rax = v24227;

    // 0x1415d75ee: mov rdx, qword ptr [rbp - 0x118]
    rdx = v20851;

    // 0x1415d75f5: mov ebx, edx
    rbx = t336;

    // 0x1415d75fc: and ebx, edi
    rbx = t337;

    // 0x1415d75fe: mov r8, qword ptr [rbp - 0x70]
    r8 = v21572;

    // 0x1415d7602: lea esi, [r8 + rdx]
    rsi = t338;

    // 0x1415d7606: mov r10, rdx
    r10 = v24257;

    // 0x1415d7609: and esi, edi
    rsi = t339;

    // 0x1415d760b: mov r15d, 0x7fffffff
    r15 = 0x7fffffff;

    // 0x1415d7611: mov rdi, r8
    rdi = v24272;

    // 0x1415d7614: mov r12, r8
    r12 = v24272;

    // 0x1415d7617: shr rdi, 0x1f
    rdi = 0x0;

    // 0x1415d761f: seta dl
    rdx = 0x0;

    // 0x14045d5df: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14045d5e4;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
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
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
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
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001fef2f = t375;
    *(uint8_t*)0x7fff001fef2e = t376;
    *(uint8_t*)0x7fff001fef2d = t377;
    *(uint8_t*)0x7fff001fef2c = t378;
    *(uint8_t*)0x7fff001fef2b = t379;
    *(uint8_t*)0x7fff001fef2a = t380;
    *(uint8_t*)0x7fff001fef29 = t381;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t382;
    *(uint8_t*)0x7fff001fef3e = t383;
    *(uint8_t*)0x7fff001fef3d = t384;
    *(uint8_t*)0x7fff001fef3c = t385;
    *(uint8_t*)0x7fff001fef3b = t386;
    *(uint8_t*)0x7fff001fef3a = t387;
    *(uint8_t*)0x7fff001fef39 = t388;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t410;
    *(uint8_t*)0x7fff001fef9e = t411;
    *(uint8_t*)0x7fff001fef9d = t412;
    *(uint8_t*)0x7fff001fef9c = t413;
    *(uint8_t*)0x7fff001fef9b = t414;
    *(uint8_t*)0x7fff001fef9a = t415;
    *(uint8_t*)0x7fff001fef99 = t416;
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
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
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

    // 0x14045d5ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000e7d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000e7e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa65fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa661c: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t424;
    *(uint8_t*)0x7fff001fed16 = t425;
    *(uint8_t*)0x7fff001fed15 = t426;
    *(uint8_t*)0x7fff001fed14 = t427;
    *(uint8_t*)0x7fff001fed13 = t428;
    *(uint8_t*)0x7fff001fed12 = t429;
    *(uint8_t*)0x7fff001fed11 = t430;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140aa662f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x67efbab98fd1e476;

    // 0x140aa6638: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v2834;

    // 0x140aa664b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2a4d29674469444;

    // 0x140aa6651: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v2866;

    // 0x140aa666a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2a4d29674469443;

    // 0x140aa6703: mov ecx, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x140aa6712: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = 0xa3;
    *(uint8_t*)0x7fff001fead6 = 0xa3;
    *(uint8_t*)0x7fff001fead5 = 0xc3;
    *(uint8_t*)0x7fff001fead4 = 0x98;
    *(uint8_t*)0x7fff001fead3 = 0x86;
    *(uint8_t*)0x7fff001fead2 = 0xd0;
    *(uint8_t*)0x7fff001fead1 = 0xa5;
    *(uint64_t*)0x7fff001fead0 = v2984;

    // 0x140aa674c: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3137;

    // 0x140aa6761: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v2879;

    // 0x140aa6783: mov qword ptr [rbp - 0x368], r12
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x7f;
    *(uint8_t*)0x7fff001feacc = 0xff;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x1f;
    *(uint8_t*)0x7fff001feac9 = 0xee;
    *(uint64_t*)0x7fff001feac8 = v2673;

    // 0x140aa678e: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x63;
    *(uint8_t*)0x7fff001feb56 = 0xa4;
    *(uint8_t*)0x7fff001feb55 = 0xa3;
    *(uint8_t*)0x7fff001feb54 = 0x7e;
    *(uint8_t*)0x7fff001feb53 = 0x71;
    *(uint8_t*)0x7fff001feb52 = 0xf5;
    *(uint8_t*)0x7fff001feb51 = 0xf6;
    *(uint64_t*)0x7fff001feb50 = v3219;

    // 0x140aa679a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t432;
    *(uint8_t*)0x7fff001febd6 = t433;
    *(uint8_t*)0x7fff001febd5 = t434;
    *(uint8_t*)0x7fff001febd4 = t435;
    *(uint8_t*)0x7fff001febd3 = t436;
    *(uint8_t*)0x7fff001febd2 = t437;
    *(uint8_t*)0x7fff001febd1 = t438;
    *(uint64_t*)0x7fff001febd0 = v3232;

    // 0x140aa67a6: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t439;
    *(uint8_t*)0x7fff001feac6 = t440;
    *(uint8_t*)0x7fff001feac5 = t441;
    *(uint8_t*)0x7fff001feac4 = t442;
    *(uint8_t*)0x7fff001feac3 = t443;
    *(uint8_t*)0x7fff001feac2 = t444;
    *(uint8_t*)0x7fff001feac1 = t445;
    *(uint64_t*)0x7fff001feac0 = v3245;

    // 0x140aa67b2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3258;

    // 0x140aa67c1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t446;
    *(uint8_t*)0x7fff001fec8e = t447;
    *(uint8_t*)0x7fff001fec8d = t448;
    *(uint8_t*)0x7fff001fec8c = t449;
    *(uint8_t*)0x7fff001fec8b = t450;
    *(uint8_t*)0x7fff001fec8a = t451;
    *(uint8_t*)0x7fff001fec89 = t452;
    *(uint64_t*)0x7fff001fec88 = v3271;

    // 0x140aa67d0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3284;

    // 0x140aa67dc: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x1;
    *(uint8_t*)0x7fff001fea8b = 0x40;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x3d;
    *(uint64_t*)0x7fff001fea88 = v3297;

    // 0x140aa67eb: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = t453;
    *(uint8_t*)0x7fff001feaae = t454;
    *(uint8_t*)0x7fff001feaad = t455;
    *(uint8_t*)0x7fff001feaac = t456;
    *(uint8_t*)0x7fff001feaab = t457;
    *(uint8_t*)0x7fff001feaaa = t458;
    *(uint8_t*)0x7fff001feaa9 = t459;
    *(uint64_t*)0x7fff001feaa8 = v3310;

    // 0x140aa67fa: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t460;
    *(uint8_t*)0x7fff001febce = t461;
    *(uint8_t*)0x7fff001febcd = t462;
    *(uint8_t*)0x7fff001febcc = t463;
    *(uint8_t*)0x7fff001febcb = t464;
    *(uint8_t*)0x7fff001febca = t465;
    *(uint8_t*)0x7fff001febc9 = t466;
    *(uint64_t*)0x7fff001febc8 = v3323;

    // 0x140aa6809: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t467;
    *(uint8_t*)0x7fff001febc6 = t468;
    *(uint8_t*)0x7fff001febc5 = t469;
    *(uint8_t*)0x7fff001febc4 = t470;
    *(uint8_t*)0x7fff001febc3 = t471;
    *(uint8_t*)0x7fff001febc2 = t472;
    *(uint8_t*)0x7fff001febc1 = t473;
    *(uint64_t*)0x7fff001febc0 = v3336;

    // 0x140aa6818: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v3349;

    // 0x140aa6827: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t474;
    *(uint8_t*)0x7fff001feaa6 = t475;
    *(uint8_t*)0x7fff001feaa5 = t476;
    *(uint8_t*)0x7fff001feaa4 = t477;
    *(uint8_t*)0x7fff001feaa3 = t478;
    *(uint8_t*)0x7fff001feaa2 = t479;
    *(uint8_t*)0x7fff001feaa1 = t480;
    *(uint64_t*)0x7fff001feaa0 = v3362;

    // 0x140aa6836: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t481;
    *(uint8_t*)0x7fff001fea9e = t482;
    *(uint8_t*)0x7fff001fea9d = t483;
    *(uint8_t*)0x7fff001fea9c = t484;
    *(uint8_t*)0x7fff001fea9b = t485;
    *(uint8_t*)0x7fff001fea9a = t486;
    *(uint8_t*)0x7fff001fea99 = t487;
    *(uint64_t*)0x7fff001fea98 = v3375;

    // 0x140aa6845: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t488;
    *(uint8_t*)0x7fff001fea96 = t489;
    *(uint8_t*)0x7fff001fea95 = t490;
    *(uint8_t*)0x7fff001fea94 = t491;
    *(uint8_t*)0x7fff001fea93 = t492;
    *(uint8_t*)0x7fff001fea92 = t493;
    *(uint8_t*)0x7fff001fea91 = t494;
    *(uint64_t*)0x7fff001fea90 = v3388;

    // 0x140aa684c: mov qword ptr [rax + r13], r11
    *(uint64_t*)0x7fff001fed08 = v2879;

    // 0x140aa6867: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3432;

    // 0x140aa68b1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3511;

    // 0x140aa68f4: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3587;

    // 0x140aa693a: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3663;

    // 0x140aa6980: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3739;

    // 0x140aa69b9: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3105;

    // 0x140aa69cd: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3828;

    // 0x140aa69de: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdcb7b5bf554a87c9;

    // 0x140aa69e1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140aa69f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdcb7b5bf554a87ca;

    // 0x140aa69fa: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v3872;

    // 0x140aa6a6c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4004;

    // 0x140aa6a7a: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x26;
    *(uint8_t*)0x7fff001fec9e = 0x6a;
    *(uint8_t*)0x7fff001fec9d = 0x35;
    *(uint8_t*)0x7fff001fec9c = 0xad;
    *(uint8_t*)0x7fff001fec9b = 0xc9;
    *(uint8_t*)0x7fff001fec9a = 0x3;
    *(uint8_t*)0x7fff001fec99 = 0x93;
    *(uint64_t*)0x7fff001fec98 = v2794;

    // 0x140aa6adc: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140aa6adf: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x140aa6ae4: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4126;

    // 0x140aa6aee: mov qword ptr [rsi + rdx], r12
    *(uint64_t*)0x7fff001fed08 = v4039;

    // 0x140aa6b0a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6b12: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4218;

    // 0x140aa6b3a: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3454;

    // 0x140aa6b77: cmp r8d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6b8e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6bad: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4474;

    // 0x140aa6bbb: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4505;

    // 0x140aa6bdd: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x140aa6c00: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v4557;

    // 0x140aa6c16: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v4590;

    // 0x140aa6c47: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4673;

    // 0x140aa6c57: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x140aa6c5e: mov dword ptr [rbp - 0xf0], r9d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140aa6c6c: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v4731;

    // 0x140aa6c75: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6c7b: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v4764;

    // 0x140aa6c87: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4779;

    // 0x140aa6c90: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6c96: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4813;

    // 0x140aa6ca2: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v4828;

    // 0x140aa6cb8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6cc5: mov dword ptr [rbp - 0x1b8], r11d
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x140aa6cd8: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d16: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x140aa6d3a: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x140aa6d55: cmp word ptr [rbp - 0xf0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d6a: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d79: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x140aa6d89: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d91: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6da4: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6dbd: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6dd1: mov dword ptr [rbp - 0x2a4], ecx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x140aa6de1: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x140aa6dfc: cmp word ptr [rbp - 0x60], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6e0b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5322;

    // 0x140aa6e2d: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0xb3670f57;

    // 0x140aa6e44: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x10;

    // 0x140aa6e5c: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6eb2: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140aa6ed1: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v5597;

    // 0x140aa6ef5: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5502;

    // 0x140aa6f07: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v5678;

    // 0x140aa6f20: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5711;

    // 0x140aa6f8a: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5868;

    // 0x140aa6f94: mov dword ptr [rbp - 0x1ac], edx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x140aa6fa5: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5904;

    // 0x140aa6faf: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x140aa6fbb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5942;

    // 0x140aa6fc5: mov dword ptr [rbp - 0x248], edx
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x140aa6fd3: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6fdd: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6ff4: mov dword ptr [rbp - 0x180], esi
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140aa700a: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x204;

    // 0x140aa7020: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7061: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6208;

    // 0x140aa706a: cmp word ptr [rbp - 0x1ac], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa707f: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70d4: cmp dword ptr [rbp - 0xc4], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70f1: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70fa: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v6418;

    // 0x140aa7109: mov dword ptr [rbp - 0x2b4], esi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x140aa712f: cmp cx, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7148: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7169: cmp word ptr [rbp - 0xf8], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa717c: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa718b: cmp bx, cx
    *(bytes<0>*)<sym> = 0x149;

    // 0x140aa71d9: cmp r12d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x14;

    // 0x140aa71f2: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7243: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6851;

    // 0x140aa7259: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6884;

    // 0x140aa7276: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140aa72bc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7010;

    // 0x140aa72c3: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x140aa72d1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7048;

    // 0x140aa72d8: mov dword ptr [rbp - 0xc4], ecx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140aa72ff: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7308: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa730e: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140aa732d: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140aa733b: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7356: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7386: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v7336;

    // 0x140aa7396: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v7358;

    // 0x140aa73a4: mov dword ptr [rbp - 0x298], r14d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x140aa73b0: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x140aa73da: cmp word ptr [rbp - 0xc4], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa73ee: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7403: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7417: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7421: cmp word ptr [rbp - 0xb0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7436: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7452: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa745e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7658;

    // 0x140aa7476: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa74a2: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x579ec539;

    // 0x140aa74bb: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa74d9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7505: mov edx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x140aa7507: shr edx, 2
    *(bytes<0>*)<sym> = t496;

    // 0x140aa750f: and edx, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x140aa7511: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = t498;
    *(uint8_t*)0x7fff001febfa = t499;
    *(uint8_t*)0x7fff001febf9 = t500;
    *(uint32_t*)0x7fff001febf8 = v7899;

    // 0x140aa7517: mov edi, eax
    *(bytes<0>*)<sym> = t495;

    // 0x140aa7519: shr edi, 0xe
    *(bytes<0>*)<sym> = t501;

    // 0x140aa751c: and edi, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x140aa751e: mov dword ptr [rbp - 0x230], edi
    *(uint8_t*)0x7fff001fec03 = t503;
    *(uint8_t*)0x7fff001fec02 = t504;
    *(uint8_t*)0x7fff001fec01 = t505;
    *(uint32_t*)0x7fff001fec00 = v7925;

    // 0x140aa7524: imul esi, edx, 0x54
    *(bytes<0>*)<sym> = t506;

    // 0x140aa7527: mov dword ptr [rbp - 0x240], esi
    *(uint8_t*)0x7fff001febf3 = t507;
    *(uint8_t*)0x7fff001febf2 = t508;
    *(uint8_t*)0x7fff001febf1 = t509;
    *(uint32_t*)0x7fff001febf0 = v7940;

    // 0x140aa752d: shl esi, 0xc
    *(bytes<0>*)<sym> = t510;

    // 0x140aa7530: imul eax, edx, 0xb01
    *(bytes<0>*)<sym> = t511;

    // 0x140aa7536: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = t512;
    *(uint8_t*)0x7fff001febe2 = t513;
    *(uint8_t*)0x7fff001febe1 = t514;
    *(uint32_t*)0x7fff001febe0 = v7960;

    // 0x140aa753c: add esi, eax
    *(bytes<0>*)<sym> = t515;

    // 0x140aa753e: imul eax, edi, 0xb01
    *(bytes<0>*)<sym> = t516;

    // 0x140aa7544: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t517;
    *(uint8_t*)0x7fff001fec16 = t518;
    *(uint8_t*)0x7fff001fec15 = t519;
    *(uint8_t*)0x7fff001fec14 = t520;
    *(uint8_t*)0x7fff001fec13 = t521;
    *(uint8_t*)0x7fff001fec12 = t522;
    *(uint8_t*)0x7fff001fec11 = t523;
    *(uint64_t*)0x7fff001fec10 = v7982;

    // 0x140aa754b: shl eax, 0xc
    *(bytes<0>*)<sym> = t524;

    // 0x140aa754e: add eax, esi
    *(bytes<0>*)<sym> = t525;

    // 0x140aa7570: mov qword ptr [rbp - 0x178], r11
    *(uint64_t*)0x7fff001fecb8 = v7877;

    // 0x140aa7582: mov qword ptr [rbp - 0x258], rcx
    *(uint64_t*)0x7fff001febd8 = v8070;

    // 0x140aa759b: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v8103;

    // 0x140aa75b4: and esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140aa75b6: mov dword ptr [rbp - 0x228], esi
    *(uint8_t*)0x7fff001fec0b = t527;
    *(uint8_t*)0x7fff001fec0a = t528;
    *(uint8_t*)0x7fff001fec09 = t529;
    *(uint32_t*)0x7fff001fec08 = v8133;

    // 0x140aa75bc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t530;
    *(uint8_t*)0x7fff001fed9e = t531;
    *(uint8_t*)0x7fff001fed9d = t532;
    *(uint8_t*)0x7fff001fed9c = t533;
    *(uint8_t*)0x7fff001fed9b = t534;
    *(uint8_t*)0x7fff001fed9a = t535;
    *(uint8_t*)0x7fff001fed99 = t536;
    *(uint64_t*)0x7fff001fed98 = v8014;

    // 0x140aa75c6: and esi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x140aa75cb: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t538;
    *(uint8_t*)0x7fff001fec36 = t539;
    *(uint8_t*)0x7fff001fec35 = t540;
    *(uint8_t*)0x7fff001fec34 = t541;
    *(uint8_t*)0x7fff001fec33 = t542;
    *(uint8_t*)0x7fff001fec32 = t543;
    *(uint8_t*)0x7fff001fec31 = t544;
    *(uint64_t*)0x7fff001fec30 = v8162;

    // 0x140aa75d5: and eax, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140aa75d7: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = t546;
    *(uint8_t*)0x7fff001fecfe = t547;
    *(uint8_t*)0x7fff001fecfd = t548;
    *(uint8_t*)0x7fff001fecfc = t549;
    *(uint32_t*)0x7fff001fecfc = v8184;

    // 0x140aa75dd: and edi, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140aa75e7: and esi, r15d
    *(bytes<0>*)<sym> = t550;

    // 0x140aa75ea: add esi, esi
    *(bytes<0>*)<sym> = t551;

    // 0x140aa75ec: add r15d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x140aa75ef: neg esi
    *(bytes<0>*)<sym> = t553;

    // 0x140aa75f1: lea r10d, [rdx + rsi]
    *(bytes<0>*)<sym> = t554;

    // 0x140aa75f5: add r10d, 0x147
    *(bytes<0>*)<sym> = t555;

    // 0x140aa7604: and r9d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x140aa7607: and r15d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x140aa760a: and r10d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x140aa7619: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8288;

    // 0x140aa7626: shr esi, 0xb
    *(bytes<0>*)<sym> = t558;

    // 0x140aa762b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t559;
    *(uint8_t*)0x7fff001fee0e = t560;
    *(uint8_t*)0x7fff001fee0d = t561;
    *(uint8_t*)0x7fff001fee0c = t562;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v8320;

    // 0x140aa762f: and edx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x140aa7637: mov dword ptr [rbp - 0x294], edx
    *(uint8_t*)0x7fff001feb9f = t567;
    *(uint8_t*)0x7fff001feb9e = t568;
    *(uint8_t*)0x7fff001feb9d = t569;
    *(uint8_t*)0x7fff001feb9c = t570;
    *(uint32_t*)0x7fff001feb9c = v8340;

    // 0x140aa764c: shr eax, 0xa
    *(bytes<0>*)<sym> = t571;

    // 0x140aa764f: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = t572;
    *(uint8_t*)0x7fff001fec42 = t573;
    *(uint8_t*)0x7fff001fec41 = t574;
    *(uint32_t*)0x7fff001fec40 = v8375;

    // 0x140aa765d: cmp cx, di
    *(bytes<0>*)<sym> = t575;

    // 0x140aa7666: add esi, edx
    *(bytes<0>*)<sym> = t576;

    // 0x140aa766a: and eax, r8d
    *(bytes<0>*)<sym> = t577;

    // 0x140aa766f: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = t578;
    *(uint8_t*)0x7fff001fec3a = t579;
    *(uint8_t*)0x7fff001fec39 = t580;
    *(uint32_t*)0x7fff001fec38 = v8435;

    // 0x140aa767a: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7681: mov dword ptr [rbp - 0x218], eax
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140aa768b: and eax, r8d
    *(bytes<0>*)<sym> = t577;

    // 0x140aa768e: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = t581;
    *(uint8_t*)0x7fff001fec22 = t582;
    *(uint8_t*)0x7fff001fec21 = t583;
    *(uint32_t*)0x7fff001fec20 = v8494;

    // 0x140aa7694: cmp r15w, r9w
    *(bytes<0>*)<sym> = t584;

    // 0x140aa76a0: add esi, esi
    *(bytes<0>*)<sym> = t585;

    // 0x140aa76a2: and esi, 0x1f0
    *(bytes<0>*)<sym> = t586;

    // 0x140aa76ab: cmp r10w, r15w
    *(bytes<0>*)<sym> = t587;

    // 0x140aa76b3: add r9d, 0xf8
    *(bytes<0>*)<sym> = t588;

    // 0x140aa76bd: sub r9d, r12d
    *(bytes<0>*)<sym> = t589;

    // 0x140aa76c0: sub r9d, esi
    *(bytes<0>*)<sym> = t590;

    // 0x140aa76c6: shl r9d, 0xb
    *(bytes<0>*)<sym> = t591;

    // 0x140aa76ca: or r9d, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x140aa76cd: and r15d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x140aa76d0: and eax, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x140aa76d3: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = t595;
    *(uint8_t*)0x7fff001fec2a = t596;
    *(uint8_t*)0x7fff001fec29 = t597;
    *(uint32_t*)0x7fff001fec28 = v8616;

    // 0x140aa76df: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8633;

    // 0x140aa76e5: cmp r14w, bx
    *(bytes<0>*)<sym> = t598;

    // 0x140aa76f0: lea r10d, [rdx + rdi]
    *(bytes<0>*)<sym> = t599;

    // 0x140aa76f6: test r10d, 0x7ff
    *(bytes<0>*)<sym> = t600;

    // 0x140aa7701: and edi, edx
    *(bytes<0>*)<sym> = t601;

    // 0x140aa7703: or edi, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x140aa7705: imul ecx, dword ptr [rbp - 0x238], 0xfd6
    *(bytes<0>*)<sym> = t603;

    // 0x140aa770f: imul ebx, dword ptr [rbp - 0x230], 0x54
    *(bytes<0>*)<sym> = t604;

    // 0x140aa7716: add ebx, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x140aa7729: and ecx, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x140aa7736: shr r10d, 0x16
    *(bytes<0>*)<sym> = t607;

    // 0x140aa7741: shr r14d, 0xc
    *(bytes<0>*)<sym> = t608;

    // 0x140aa774c: shr eax, 0xc
    *(bytes<0>*)<sym> = t609;

    // 0x140aa774f: imul ecx, ecx, 0xb01
    *(bytes<0>*)<sym> = t610;

    // 0x140aa775e: cmp dword ptr [rbp - 0x250], edx
    *(bytes<0>*)<sym> = t611;

    // 0x140aa7768: add ecx, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x140aa776a: add eax, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x140aa776d: add eax, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x140aa776f: cmp r8d, edx
    *(bytes<0>*)<sym> = t615;

    // 0x140aa7772: adc eax, r11d
    *(bytes<0>*)<sym> = t616;

    // 0x140aa7775: lea edx, [r10 + rax*4]
    *(bytes<0>*)<sym> = t617;

    // 0x140aa7779: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = t618;
    *(uint8_t*)0x7fff001feae6 = t619;
    *(uint8_t*)0x7fff001feae5 = t620;
    *(uint8_t*)0x7fff001feae4 = t621;
    *(uint8_t*)0x7fff001feae3 = t622;
    *(uint8_t*)0x7fff001feae2 = t623;
    *(uint8_t*)0x7fff001feae1 = t624;
    *(uint64_t*)0x7fff001feae0 = v8844;

    // 0x140aa7780: shr r8d, 0x15
    *(bytes<0>*)<sym> = t625;

    // 0x140aa7784: lea r8d, [r8 + rax*8]
    *(bytes<0>*)<sym> = t626;

    // 0x140aa7788: mov dword ptr [rbp - 0x200], r8d
    *(uint8_t*)0x7fff001fec33 = t627;
    *(uint8_t*)0x7fff001fec32 = t628;
    *(uint8_t*)0x7fff001fec31 = t629;
    *(uint32_t*)0x7fff001fec30 = v8865;

    // 0x140aa7796: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x140aa77a8: add edx, edi
    *(bytes<0>*)<sym> = t630;

    // 0x140aa77b3: cmp r11w, word ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa77e5: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa77f8: and ecx, 0x1a9
    *(bytes<0>*)<sym> = t631;

    // 0x140aa7800: cmp word ptr [rbp - 0x208], r15w
    *(bytes<0>*)<sym> = t632;

    // 0x140aa780f: mov ebx, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x140aa7819: and r8d, r12d
    *(bytes<0>*)<sym> = t634;

    // 0x140aa781c: or r8d, edi
    *(bytes<0>*)<sym> = t635;

    // 0x140aa781f: cmp r15w, r11w
    *(bytes<0>*)<sym> = t636;

    // 0x140aa7835: lea ecx, [r8 + rcx*2]
    *(bytes<0>*)<sym> = t637;

    // 0x140aa783d: sub edx, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x140aa783f: shl edx, 0x16
    *(bytes<0>*)<sym> = t639;

    // 0x140aa7847: and r9d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x140aa784a: lea eax, [rdx + r9]
    *(bytes<0>*)<sym> = t641;

    // 0x140aa784e: add eax, 0x6a400000
    *(bytes<0>*)<sym> = t642;

    // 0x140aa785a: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001fed0b = t643;
    *(uint8_t*)0x7fff001fed0a = t644;
    *(uint8_t*)0x7fff001fed09 = t645;
    *(uint32_t*)0x7fff001fed08 = v9130;

    // 0x140aa786e: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x2;
    *(uint64_t*)0x7fff001fec28 = v9154;

    // 0x140aa78b5: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa78d1: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7971: mov qword ptr [rdx + rsi], rcx
    *(uint64_t*)0x7fff001fed08 = v9422;

    // 0x140aa79b6: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v9521;

    // 0x140aa7a14: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0x5a;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v9632;

    // 0x140aa7a3b: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v9507;

    // 0x140aa7aa5: mov qword ptr [rbp - 0x348], rbx
    *(uint8_t*)0x7fff001feaef = 0xf1;
    *(uint8_t*)0x7fff001feaee = 0xef;
    *(uint8_t*)0x7fff001feaed = 0x35;
    *(uint8_t*)0x7fff001feaec = 0x18;
    *(uint8_t*)0x7fff001feaeb = 0x18;
    *(uint8_t*)0x7fff001feaea = 0x74;
    *(uint8_t*)0x7fff001feae9 = 0x97;
    *(uint64_t*)0x7fff001feae8 = v9796;

    // 0x140aa7b37: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0xb8;
    *(uint8_t*)0x7fff001fec3e = 0x7b;
    *(uint8_t*)0x7fff001fec3d = 0xba;
    *(uint8_t*)0x7fff001fec3c = 0xda;
    *(uint8_t*)0x7fff001fec3b = 0xe8;
    *(uint8_t*)0x7fff001fec3a = 0x6a;
    *(uint8_t*)0x7fff001fec39 = 0x35;
    *(uint64_t*)0x7fff001fec38 = v9822;

    // 0x140aa7b55: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x575d46c9ab9c8185;

    // 0x140aa7b5b: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10035;

    // 0x140aa7b7a: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10068;

    // 0x140aa7b93: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10097;

    // 0x140aa7ba4: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v10126;

    // 0x140aa7c14: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7c53: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7c90: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7cc0: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140aa7ccd: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7dee: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10824;

    // 0x140aa7e03: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0xd5;
    *(uint8_t*)0x7fff001febe6 = 0x1b;
    *(uint8_t*)0x7fff001febe5 = 0xf9;
    *(uint8_t*)0x7fff001febe4 = 0xf;
    *(uint8_t*)0x7fff001febe3 = 0x39;
    *(uint8_t*)0x7fff001febe2 = 0x5c;
    *(uint8_t*)0x7fff001febe1 = 0x94;
    *(uint64_t*)0x7fff001febe0 = v10839;

    // 0x140aa7e18: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10450;

    // 0x140aa7e29: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140aa7e2f: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140aa7e55: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t646;
    *(uint8_t*)0x7fff001fec0e = t647;
    *(uint8_t*)0x7fff001fec0d = t648;
    *(uint8_t*)0x7fff001fec0c = t649;
    *(uint8_t*)0x7fff001fec0b = t650;
    *(uint8_t*)0x7fff001fec0a = t651;
    *(uint8_t*)0x7fff001fec09 = t652;
    *(uint64_t*)0x7fff001fec08 = v10969;

    // 0x140aa7e6a: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10991;

    // 0x140aa7e93: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t653;
    *(uint8_t*)0x7fff001fec26 = t654;
    *(uint8_t*)0x7fff001fec25 = t655;
    *(uint8_t*)0x7fff001fec24 = t656;
    *(uint8_t*)0x7fff001fec23 = t657;
    *(uint8_t*)0x7fff001fec22 = t658;
    *(uint8_t*)0x7fff001fec21 = t659;
    *(uint64_t*)0x7fff001fec20 = v11018;

    // 0x140aa7e9a: mov ecx, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x140aa7e9d: and ecx, 0xffffff00
    *(bytes<0>*)<sym> = t661;

    // 0x140aa7ea3: or ecx, eax
    *(bytes<0>*)<sym> = t662;

    // 0x140aa7ea5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t663;
    *(uint8_t*)0x7fff001fed3e = t664;
    *(uint8_t*)0x7fff001fed3d = t665;
    *(uint8_t*)0x7fff001fed3c = t666;
    *(uint8_t*)0x7fff001fed3b = t667;
    *(uint8_t*)0x7fff001fed3a = t668;
    *(uint8_t*)0x7fff001fed39 = t669;
    *(uint64_t*)0x7fff001fed38 = v11051;

    // 0x140aa7eb3: mov qword ptr [rbp - 0x180], r8
    *(uint64_t*)0x7fff001fecb0 = v11071;

    // 0x140aa7edc: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t670;
    *(uint8_t*)0x7fff001febde = t671;
    *(uint8_t*)0x7fff001febdd = t672;
    *(uint8_t*)0x7fff001febdc = t673;
    *(uint8_t*)0x7fff001febdb = t674;
    *(uint8_t*)0x7fff001febda = t675;
    *(uint8_t*)0x7fff001febd9 = t676;
    *(uint64_t*)0x7fff001febd8 = v11098;

    // 0x140aa7f42: mov qword ptr [rbp - 0x340], r11
    *(uint8_t*)0x7fff001feaf7 = 0xef;
    *(uint8_t*)0x7fff001feaf6 = 0x72;
    *(uint8_t*)0x7fff001feaf5 = 0x59;
    *(uint8_t*)0x7fff001feaf4 = 0xa1;
    *(uint8_t*)0x7fff001feaf3 = 0x4e;
    *(uint8_t*)0x7fff001feaf2 = 0x2e;
    *(uint8_t*)0x7fff001feaf1 = 0x9c;
    *(uint64_t*)0x7fff001feaf0 = v11176;

    // 0x140aa7f73: mov qword ptr [rbp - 0x330], r11
    *(uint8_t*)0x7fff001feb07 = 0xff;
    *(uint8_t*)0x7fff001feb06 = 0xb6;
    *(uint8_t*)0x7fff001feb05 = 0x94;
    *(uint8_t*)0x7fff001feb04 = 0x58;
    *(uint8_t*)0x7fff001feb03 = 0xc7;
    *(uint8_t*)0x7fff001feb02 = 0x82;
    *(uint8_t*)0x7fff001feb01 = 0x5c;
    *(uint64_t*)0x7fff001feb00 = v11236;

    // 0x140aa7fa1: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x34;
    *(uint8_t*)0x7fff001feb16 = 0xe8;
    *(uint8_t*)0x7fff001feb15 = 0x48;
    *(uint8_t*)0x7fff001feb14 = 0x40;
    *(uint8_t*)0x7fff001feb13 = 0x9a;
    *(uint8_t*)0x7fff001feb12 = 0x3b;
    *(uint8_t*)0x7fff001feb11 = 0xf8;
    *(uint64_t*)0x7fff001feb10 = v11294;

    // 0x140aa7fab: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t677;
    *(uint8_t*)0x7fff001fecbe = t678;
    *(uint8_t*)0x7fff001fecbd = t679;
    *(uint8_t*)0x7fff001fecbc = t680;
    *(uint8_t*)0x7fff001fecbb = t681;
    *(uint8_t*)0x7fff001fecba = t682;
    *(uint8_t*)0x7fff001fecb9 = t683;
    *(uint64_t*)0x7fff001fecb8 = v11313;

    // 0x140aa7fb5: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t684;
    *(uint8_t*)0x7fff001fec1e = t685;
    *(uint8_t*)0x7fff001fec1d = t686;
    *(uint8_t*)0x7fff001fec1c = t687;
    *(uint8_t*)0x7fff001fec1b = t688;
    *(uint8_t*)0x7fff001fec1a = t689;
    *(uint8_t*)0x7fff001fec19 = t690;
    *(uint64_t*)0x7fff001fec18 = v11332;

    // 0x140aa7fc3: mov eax, edx
    *(bytes<0>*)<sym> = t691;

    // 0x140aa7fca: and eax, esi
    *(bytes<0>*)<sym> = t692;

    // 0x140aa7fcc: lea ecx, [rdx + 0xc]
    *(bytes<0>*)<sym> = t693;

    // 0x140aa7fcf: and ecx, esi
    *(bytes<0>*)<sym> = t694;

    // 0x140aa7fdb: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = t695;
    *(uint8_t*)0x7fff001feafe = t696;
    *(uint8_t*)0x7fff001feafd = t697;
    *(uint8_t*)0x7fff001feafc = t698;
    *(uint8_t*)0x7fff001feafb = t699;
    *(uint8_t*)0x7fff001feafa = t700;
    *(uint8_t*)0x7fff001feaf9 = t701;
    *(uint64_t*)0x7fff001feaf8 = v11381;

    // 0x140aa7fe2: mov edx, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x140aa7fe5: and edx, esi
    *(bytes<0>*)<sym> = t703;

    // 0x140aa7fe7: cmp ecx, eax
    *(bytes<0>*)<sym> = t704;

    // 0x140aa7fe9: adc r8d, 0
    *(bytes<0>*)<sym> = t705;

    // 0x140aa7ff7: and eax, esi
    *(bytes<0>*)<sym> = t706;

    // 0x140aa7ffd: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = t707;
    *(uint8_t*)0x7fff001feb0e = t708;
    *(uint8_t*)0x7fff001feb0d = t709;
    *(uint8_t*)0x7fff001feb0c = t710;
    *(uint8_t*)0x7fff001feb0b = t711;
    *(uint8_t*)0x7fff001feb0a = t712;
    *(uint8_t*)0x7fff001feb09 = t713;
    *(uint64_t*)0x7fff001feb08 = v11451;

    // 0x140aa8004: cmp eax, edx
    *(bytes<0>*)<sym> = t714;

    // 0x140aa8006: mov eax, edi
    *(bytes<0>*)<sym> = t715;

    // 0x140aa800c: movzx eax, ax
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x140aa8023: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = t718;
    *(uint8_t*)0x7fff001feb26 = t719;
    *(uint8_t*)0x7fff001feb25 = t720;
    *(uint8_t*)0x7fff001feb24 = t721;
    *(uint8_t*)0x7fff001feb23 = t722;
    *(uint8_t*)0x7fff001feb22 = t723;
    *(uint8_t*)0x7fff001feb21 = t724;
    *(uint64_t*)0x7fff001feb20 = v11508;

    // 0x140aa803c: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t725;
    *(uint8_t*)0x7fff001feb2e = t726;
    *(uint8_t*)0x7fff001feb2d = t727;
    *(uint8_t*)0x7fff001feb2c = t728;
    *(uint8_t*)0x7fff001feb2b = t729;
    *(uint8_t*)0x7fff001feb2a = t730;
    *(uint8_t*)0x7fff001feb29 = t731;
    *(uint64_t*)0x7fff001feb28 = v11536;

    // 0x140aa8055: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t732;
    *(uint8_t*)0x7fff001feb1e = t733;
    *(uint8_t*)0x7fff001feb1d = t734;
    *(uint8_t*)0x7fff001feb1c = t735;
    *(uint8_t*)0x7fff001feb1b = t736;
    *(uint8_t*)0x7fff001feb1a = t737;
    *(uint8_t*)0x7fff001feb19 = t738;
    *(uint64_t*)0x7fff001feb18 = v11569;

    // 0x140aa80bc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11712;

    // 0x140aa812f: and ebx, edi
    *(bytes<0>*)<sym> = t739;

    // 0x140aa8131: add ebx, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x140aa8136: add eax, edi
    *(bytes<0>*)<sym> = t741;

    // 0x140aa813a: sub eax, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x140aa8144: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11951;

    // 0x140aa8155: mov qword ptr [rbp - 0x1e8], r14
    *(uint64_t*)0x7fff001fec48 = v11986;

    // 0x140aa8169: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12027;

    // 0x140aa817e: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12061;

    // 0x140aa8185: and r15d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140aa8188: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = t743;
    *(uint8_t*)0x7fff001fed9a = t744;
    *(uint8_t*)0x7fff001fed99 = t745;
    *(uint32_t*)0x7fff001fed98 = v12079;

    // 0x140aa818f: and r13d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140aa8192: mov dword ptr [rbp - 0x12c], r13d
    *(uint8_t*)0x7fff001fed07 = t746;
    *(uint8_t*)0x7fff001fed06 = t747;
    *(uint8_t*)0x7fff001fed05 = t748;
    *(uint8_t*)0x7fff001fed04 = t749;
    *(uint32_t*)0x7fff001fed04 = v12094;

    // 0x140aa8199: and r8d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140aa819c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t750;
    *(uint8_t*)0x7fff001fed36 = t751;
    *(uint8_t*)0x7fff001fed35 = t752;
    *(uint8_t*)0x7fff001fed34 = t753;
    *(uint8_t*)0x7fff001fed33 = t754;
    *(uint8_t*)0x7fff001fed32 = t755;
    *(uint8_t*)0x7fff001fed31 = t756;
    *(uint64_t*)0x7fff001fed30 = v12110;

    // 0x140aa81a3: and r10d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140aa81a6: mov dword ptr [rbp - 0x27c], r10d
    *(uint8_t*)0x7fff001febb7 = t757;
    *(uint8_t*)0x7fff001febb6 = t758;
    *(uint8_t*)0x7fff001febb5 = t759;
    *(uint8_t*)0x7fff001febb4 = t760;
    *(uint32_t*)0x7fff001febb4 = v12128;

    // 0x140aa81ad: and edi, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x140aa81af: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = t762;
    *(uint8_t*)0x7fff001fecea = t763;
    *(uint8_t*)0x7fff001fece9 = t764;
    *(uint32_t*)0x7fff001fece8 = v12143;

    // 0x140aa81b5: and eax, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x140aa81b7: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = t766;
    *(uint8_t*)0x7fff001febaa = t767;
    *(uint8_t*)0x7fff001feba9 = t768;
    *(uint8_t*)0x7fff001feba8 = t769;
    *(uint32_t*)0x7fff001feba8 = v12158;

    // 0x140aa81e4: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v12213;

    // 0x140aa81ef: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t770;
    *(uint8_t*)0x7fff001fee0e = t771;
    *(uint8_t*)0x7fff001fee0d = t772;
    *(uint8_t*)0x7fff001fee0c = t773;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v12234;

    // 0x140aa81f8: cmp word ptr [rbp - 0xc0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8207: cmp word ptr [rbp - 0x140], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa821d: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8233: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa823f: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8248: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12369;

    // 0x140aa8272: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v12425;

    // 0x140aa828b: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x140aa8293: mov dword ptr [rbp - 0x28c], esi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x140aa829e: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v12486;

    // 0x140aa82a7: cmp word ptr [rbp - 0x44], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa82af: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140aa82bb: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa82c2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12545;

    // 0x140aa82cd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12560;

    // 0x140aa82fa: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v12321;

    // 0x140aa8308: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12446;

    // 0x140aa831e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12697;

    // 0x140aa832a: mov dword ptr [rbp - 0x280], r9d
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x140aa8333: mov dword ptr [rbp - 0x130], edx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140aa833b: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v12746;

    // 0x140aa834a: cmp word ptr [rbp - 0x134], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8354: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140aa8363: cmp r13w, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa836b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12807;

    // 0x140aa83a9: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v12317;

    // 0x140aa83d1: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v12950;

    // 0x140aa83e2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12971;

    // 0x140aa83ed: mov dword ptr [rbp - 0x278], ecx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x140aa83f5: mov dword ptr [rbp - 0x1e0], edx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140aa8400: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13022;

    // 0x140aa840f: cmp word ptr [rbp - 0xbc], dx
    *(bytes<0>*)<sym> = t774;

    // 0x140aa8419: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = t775;

    // 0x140aa8421: cmp word ptr [rbp - 0x100], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa842b: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140aa8445: mov dword ptr [rbp - 0xbc], edx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140aa849d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v13220;

    // 0x140aa84bd: mov dword ptr [rbp - 0x274], eax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x140aa84c6: mov dword ptr [rbp - 0x12c], r12d
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140aa84d1: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v13308;

    // 0x140aa851c: add edi, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t776;

    // 0x140aa853b: and eax, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x140aa853e: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = t778;
    *(uint8_t*)0x7fff001fed2a = t779;
    *(uint8_t*)0x7fff001fed29 = t780;
    *(uint32_t*)0x7fff001fed28 = v13479;

    // 0x140aa854d: cmp r8w, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8558: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140aa8568: cmp dword ptr [rbp - 0x148], eax
    *(bytes<0>*)<sym> = t781;

    // 0x140aa8572: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13545;

    // 0x140aa85b2: shr eax, 0xa
    *(bytes<0>*)<sym> = t782;

    // 0x140aa85be: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t783;
    *(uint8_t*)0x7fff001fee0e = t784;
    *(uint8_t*)0x7fff001fee0d = t785;
    *(uint8_t*)0x7fff001fee0c = t786;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v13682;

    // 0x140aa85c2: lea eax, [rax + r12*2]
    *(bytes<0>*)<sym> = t787;

    // 0x140aa85cc: mov dword ptr [rbp - 0x134], eax
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140aa85d7: and esi, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140aa85d9: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = t788;
    *(uint8_t*)0x7fff001fed32 = t789;
    *(uint8_t*)0x7fff001fed31 = t790;
    *(uint32_t*)0x7fff001fed30 = v13720;

    // 0x140aa85e2: mov dword ptr [rbp - 0x10], r10d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140aa85e9: and esi, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140aa85eb: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t791;
    *(uint8_t*)0x7fff001feca6 = t792;
    *(uint8_t*)0x7fff001feca5 = t793;
    *(uint8_t*)0x7fff001feca4 = t794;
    *(uint8_t*)0x7fff001feca3 = t795;
    *(uint8_t*)0x7fff001feca2 = t796;
    *(uint8_t*)0x7fff001feca1 = t797;
    *(uint64_t*)0x7fff001feca0 = v13753;

    // 0x140aa85f6: and esi, edx
    *(bytes<0>*)<sym> = t777;

    // 0x140aa85f8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t798;
    *(uint8_t*)0x7fff001fedc6 = t799;
    *(uint8_t*)0x7fff001fedc5 = t800;
    *(uint8_t*)0x7fff001fedc4 = t801;
    *(uint8_t*)0x7fff001fedc3 = t802;
    *(uint8_t*)0x7fff001fedc2 = t803;
    *(uint8_t*)0x7fff001fedc1 = t804;
    *(uint64_t*)0x7fff001fedc0 = v13782;

    // 0x140aa8604: cmp cx, word ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t805;

    // 0x140aa860e: mov eax, edx
    *(bytes<0>*)<sym> = t806;

    // 0x140aa8610: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = t806;

    // 0x140aa8616: lea esi, [rdi + r8]
    *(bytes<0>*)<sym> = t807;

    // 0x140aa861a: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t808;
    *(uint8_t*)0x7fff001febee = t809;
    *(uint8_t*)0x7fff001febed = t810;
    *(uint8_t*)0x7fff001febec = t811;
    *(uint8_t*)0x7fff001febeb = t812;
    *(uint8_t*)0x7fff001febea = t813;
    *(uint8_t*)0x7fff001febe9 = t814;
    *(uint64_t*)0x7fff001febe8 = v13830;

    // 0x140aa8621: add edi, edi
    *(bytes<0>*)<sym> = t815;

    // 0x140aa8623: and edi, 0x28c
    *(bytes<0>*)<sym> = t816;

    // 0x140aa862c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t817;
    *(uint8_t*)0x7fff001fed46 = t818;
    *(uint8_t*)0x7fff001fed45 = t819;
    *(uint8_t*)0x7fff001fed44 = t820;
    *(uint8_t*)0x7fff001fed43 = t821;
    *(uint8_t*)0x7fff001fed42 = t822;
    *(uint8_t*)0x7fff001fed41 = t823;
    *(uint64_t*)0x7fff001fed40 = v13853;

    // 0x140aa8638: add edx, esi
    *(bytes<0>*)<sym> = t824;

    // 0x140aa8641: and edi, esi
    *(bytes<0>*)<sym> = t825;

    // 0x140aa8643: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = t826;
    *(uint8_t*)0x7fff001fedfa = t827;
    *(uint8_t*)0x7fff001fedf9 = t828;
    *(uint32_t*)0x7fff001fedf8 = v13888;

    // 0x140aa8646: sub edx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x140aa8648: sub edx, r8d
    *(bytes<0>*)<sym> = t830;

    // 0x140aa864b: and esi, edx
    *(bytes<0>*)<sym> = t831;

    // 0x140aa864d: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = t832;
    *(uint8_t*)0x7fff001fed9a = t833;
    *(uint8_t*)0x7fff001fed99 = t834;
    *(uint32_t*)0x7fff001fed98 = v13921;

    // 0x140aa8653: shl edx, 0xb
    *(bytes<0>*)<sym> = t835;

    // 0x140aa8656: or edx, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x140aa8658: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t837;
    *(uint8_t*)0x7fff001fecee = t838;
    *(uint8_t*)0x7fff001feced = t839;
    *(uint8_t*)0x7fff001fecec = t840;
    *(uint8_t*)0x7fff001feceb = t841;
    *(uint8_t*)0x7fff001fecea = t842;
    *(uint8_t*)0x7fff001fece9 = t843;
    *(uint64_t*)0x7fff001fece8 = v13945;

    // 0x140aa8675: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v13975;

    // 0x140aa8685: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13998;

    // 0x140aa8691: cmp word ptr [rbp - 0x1ac], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa86a9: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa86e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v14118;

    // 0x140aa86f3: cmp word ptr [rbp - 0x29c], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa870d: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa871c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v14191;

    // 0x140aa8722: test dword ptr [rbp - 0x28c], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa873e: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8748: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140aa8765: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8782: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8793: cmp bx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa879f: test dword ptr [rbp - 0x130], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa87e9: cmp word ptr [rbp - 0xc4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8800: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8821: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa882b: test dword ptr [rbp - 0x1e0], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8860: mov dword ptr [rbp - 0x80], r12d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140aa8886: cmp word ptr [rbp - 0x294], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa889d: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa88b1: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140aa88bd: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa88c7: test dword ptr [rbp - 0x12c], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8936: cmp word ptr [rbp - 0x2b0], cx
    *(bytes<0>*)<sym> = t844;

    // 0x140aa8940: mov ecx, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t775;

    // 0x140aa894a: add r15d, ecx
    *(bytes<0>*)<sym> = t845;

    // 0x140aa894f: test r15d, 0x7ff
    *(bytes<0>*)<sym> = t846;

    // 0x140aa8959: and edx, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x140aa895b: or edx, eax
    *(bytes<0>*)<sym> = t848;

    // 0x140aa8965: cmp word ptr [rbp - 0x190], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8972: test dword ptr [rbp - 0x10], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa89d0: cmp word ptr [rbp - 0x70], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa89ee: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8a42: add r8d, edx
    *(bytes<0>*)<sym> = t849;

    // 0x140aa8a50: test dword ptr [rbp - 0x248], 0x7ff
    *(bytes<0>*)<sym> = t850;

    // 0x140aa8a5d: and ecx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t851;

    // 0x140aa8a6a: cmp dword ptr [rbp - 0x38], edx
    *(bytes<0>*)<sym> = t852;

    // 0x140aa8a70: or eax, ecx
    *(bytes<0>*)<sym> = t853;

    // 0x140aa8aaa: shr edx, 0xa
    *(bytes<0>*)<sym> = t854;

    // 0x140aa8aad: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t855;

    // 0x140aa8abd: shr ecx, 0xa
    *(bytes<0>*)<sym> = t856;

    // 0x140aa8ac0: lea ecx, [rcx + r8*2]
    *(bytes<0>*)<sym> = t857;

    // 0x140aa8ac4: and ecx, 0x273
    *(bytes<0>*)<sym> = t858;

    // 0x140aa8ad1: mov edi, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t806;

    // 0x140aa8ad7: or edx, edi
    *(bytes<0>*)<sym> = t859;

    // 0x140aa8ad9: neg edx
    *(bytes<0>*)<sym> = t860;

    // 0x140aa8ae0: test esi, 0x7ff
    *(bytes<0>*)<sym> = t861;

    // 0x140aa8ae9: and edx, edi
    *(bytes<0>*)<sym> = t862;

    // 0x140aa8af3: cmp di, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t863;

    // 0x140aa8b0c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v15678;

    // 0x140aa8b25: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v15695;

    // 0x140aa8b41: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v15712;

    // 0x140aa8b5a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xd5;
    *(uint8_t*)0x7fff001fed46 = 0x1b;
    *(uint8_t*)0x7fff001fed45 = 0xf9;
    *(uint8_t*)0x7fff001fed44 = 0xf;
    *(uint8_t*)0x7fff001fed43 = 0x39;
    *(uint8_t*)0x7fff001fed42 = 0x5c;
    *(uint8_t*)0x7fff001fed41 = 0x94;
    *(uint64_t*)0x7fff001fed40 = v15729;

    // 0x140aa8b77: or esi, edx
    *(bytes<0>*)<sym> = t864;

    // 0x140aa8b79: add esi, ecx
    *(bytes<0>*)<sym> = t865;

    // 0x140aa8b7b: add r8d, eax
    *(bytes<0>*)<sym> = t866;

    // 0x140aa8b7e: sub r8d, esi
    *(bytes<0>*)<sym> = t867;

    // 0x140aa8b8d: and ecx, eax
    *(bytes<0>*)<sym> = t868;

    // 0x140aa8b8f: shl r8d, 0x16
    *(bytes<0>*)<sym> = t869;

    // 0x140aa8b93: lea eax, [r8 + rcx]
    *(bytes<0>*)<sym> = t870;

    // 0x140aa8b97: add eax, 0x4e400000
    *(bytes<0>*)<sym> = t871;

    // 0x140aa8ba3: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001fed0b = t872;
    *(uint8_t*)0x7fff001fed0a = t873;
    *(uint8_t*)0x7fff001fed09 = t874;
    *(uint32_t*)0x7fff001fed08 = v15808;

    // 0x140aa8bad: add eax, 8
    *(bytes<0>*)<sym> = t875;

    // 0x140aa8bb5: and eax, ecx
    *(bytes<0>*)<sym> = t876;

    // 0x140aa8bb9: cmp eax, 8
    *(bytes<0>*)<sym> = t877;

    // 0x140aa8bc6: add esi, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x140aa8bd4: test esi, 0xffffff
    *(bytes<0>*)<sym> = t879;

    // 0x140aa8bdd: and eax, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x140aa8bdf: add eax, dword ptr [rbp - 0x328]
    *(bytes<0>*)<sym> = t881;

    // 0x140aa8c3e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v16002;

    // 0x140aa8cba: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v16133;

    // 0x140aa8d58: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v16306;

    // 0x140aa8d76: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16346;

    // 0x140aa8db0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16405;

    // 0x140aa8dea: mov dword ptr [rax + rcx], r12d
    *(uint32_t*)0x7fff001fed08 = 0xa18b098a;

    // 0x140aa8e08: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v16509;

    // 0x140aa8e1f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16533;

    // 0x140aa8e4f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x99;
    *(uint8_t*)0x7fff001fedd6 = 0xc;
    *(uint8_t*)0x7fff001fedd5 = 0xea;
    *(uint8_t*)0x7fff001fedd4 = 0x6;
    *(uint64_t*)0x7fff001fedd0 = v16602;

    // 0x140aa8ee2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v16773;

    // 0x140aa8f25: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v16853;

    // 0x140aa8f68: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16933;

    // 0x140aa8f8b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16976;

    // 0x140aa8fe0: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x36;
    *(uint8_t*)0x7fff001fecde = 0xfe;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x61;
    *(uint8_t*)0x7fff001fecdb = 0xd4;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0x7f;
    *(uint64_t*)0x7fff001fecd8 = v17083;

    // 0x140aa9114: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v17432;

    // 0x140aa915e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf4;
    *(uint8_t*)0x7fff001fece6 = 0xe1;
    *(uint8_t*)0x7fff001fece5 = 0xdf;
    *(uint8_t*)0x7fff001fece4 = 0x14;
    *(uint8_t*)0x7fff001fece3 = 0xdc;
    *(uint8_t*)0x7fff001fece2 = 0xaa;
    *(uint8_t*)0x7fff001fece1 = 0x22;
    *(uint64_t*)0x7fff001fece0 = v17518;

    // 0x140aa919f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17610;

    // 0x140aa924a: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = t882;
    *(uint8_t*)0x7fff001febd6 = t883;
    *(uint8_t*)0x7fff001febd5 = t884;
    *(uint8_t*)0x7fff001febd4 = t885;
    *(uint8_t*)0x7fff001febd3 = t886;
    *(uint8_t*)0x7fff001febd2 = t887;
    *(uint8_t*)0x7fff001febd1 = t888;
    *(uint64_t*)0x7fff001febd0 = v17779;

    // 0x140aa9260: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17762;

    // 0x140aa926a: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v17677;

    // 0x140aa9274: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v17065;

    // 0x140aa929b: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t889;
    *(uint8_t*)0x7fff001fec66 = t890;
    *(uint8_t*)0x7fff001fec65 = t891;
    *(uint8_t*)0x7fff001fec64 = t892;
    *(uint8_t*)0x7fff001fec63 = t893;
    *(uint8_t*)0x7fff001fec62 = t894;
    *(uint8_t*)0x7fff001fec61 = t895;
    *(uint64_t*)0x7fff001fec60 = v17881;

    // 0x140aa92c0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v17924;

    // 0x140aa92dd: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v17980;

    // 0x140aa92eb: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v18002;

    // 0x140aa9329: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t896;
    *(uint8_t*)0x7fff001fed16 = t897;
    *(uint8_t*)0x7fff001fed15 = t898;
    *(uint8_t*)0x7fff001fed14 = t899;
    *(uint8_t*)0x7fff001fed13 = t900;
    *(uint8_t*)0x7fff001fed12 = t901;
    *(uint8_t*)0x7fff001fed11 = t902;
    *(uint64_t*)0x7fff001fed10 = v18083;

    // 0x140aa9387: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v17673;

    // 0x140aa939b: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v17735;

    // 0x140aa93c9: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t903;
    *(uint8_t*)0x7fff001fec8e = t904;
    *(uint8_t*)0x7fff001fec8d = t905;
    *(uint8_t*)0x7fff001fec8c = t906;
    *(uint8_t*)0x7fff001fec8b = t907;
    *(uint8_t*)0x7fff001fec8a = t908;
    *(uint8_t*)0x7fff001fec89 = t909;
    *(uint64_t*)0x7fff001fec88 = v18267;

    // 0x140aa9426: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t910;
    *(uint8_t*)0x7fff001fedde = t911;
    *(uint8_t*)0x7fff001feddd = t912;
    *(uint8_t*)0x7fff001feddc = t913;
    *(uint8_t*)0x7fff001feddb = t914;
    *(uint8_t*)0x7fff001fedda = t915;
    *(uint8_t*)0x7fff001fedd9 = t916;
    *(uint64_t*)0x7fff001fedd8 = v18370;

    // 0x140aa94bd: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t917;
    *(uint8_t*)0x7fff001febce = t918;
    *(uint8_t*)0x7fff001febcd = t919;
    *(uint8_t*)0x7fff001febcc = t920;
    *(uint8_t*)0x7fff001febcb = t921;
    *(uint8_t*)0x7fff001febca = t922;
    *(uint8_t*)0x7fff001febc9 = t923;
    *(uint64_t*)0x7fff001febc8 = v18520;

    // 0x140aa94dc: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t924;
    *(uint8_t*)0x7fff001febc6 = t925;
    *(uint8_t*)0x7fff001febc5 = t926;
    *(uint8_t*)0x7fff001febc4 = t927;
    *(uint8_t*)0x7fff001febc3 = t928;
    *(uint8_t*)0x7fff001febc2 = t929;
    *(uint8_t*)0x7fff001febc1 = t930;
    *(uint64_t*)0x7fff001febc0 = v18555;

    // 0x140aa9517: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18598;

    // 0x140aa9544: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v18652;

    // 0x140aa958b: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v18751;

    // 0x140aa9595: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa95a1: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18788;

    // 0x140aa95b5: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa95be: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18835;

    // 0x140aa95ce: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x670f57;

    // 0x140aa95e3: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa95fd: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0xb3;

    // 0x140aa9609: cmp dword ptr [rbp - 0x168], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa9615: cmp dword ptr [rbp - 0x160], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa9626: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa962f: cmp dword ptr [rbp - 0x1d8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa964b: cmp dword ptr [rbp - 0x20], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa9657: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xb3;

    // 0x140aa9664: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe7;
    *(uint8_t*)0x7fff001fee46 = 0xe6;
    *(uint8_t*)0x7fff001fee45 = 0xe7;
    *(uint8_t*)0x7fff001fee44 = 0x18;
    *(uint8_t*)0x7fff001fee43 = 0x56;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v19128;

    // 0x140aa966f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t931;
    *(uint8_t*)0x7fff001fee4e = t932;
    *(uint8_t*)0x7fff001fee4d = t933;
    *(uint8_t*)0x7fff001fee4c = t934;
    *(uint8_t*)0x7fff001fee4b = t935;
    *(uint8_t*)0x7fff001fee4a = t936;
    *(uint8_t*)0x7fff001fee49 = t937;
    *(uint64_t*)0x7fff001fee48 = v19141;

    // 0x140aa967b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t938;
    *(uint8_t*)0x7fff001fee76 = t939;
    *(uint8_t*)0x7fff001fee75 = t940;
    *(uint8_t*)0x7fff001fee74 = t941;
    *(uint8_t*)0x7fff001fee73 = t942;
    *(uint8_t*)0x7fff001fee72 = t943;
    *(uint8_t*)0x7fff001fee71 = t944;
    *(uint64_t*)0x7fff001fee70 = v19154;

    // 0x140aa9687: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v19167;

    // 0x140aa9693: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t945;
    *(uint8_t*)0x7fff001fee96 = t946;
    *(uint8_t*)0x7fff001fee95 = t947;
    *(uint8_t*)0x7fff001fee94 = t948;
    *(uint8_t*)0x7fff001fee93 = t949;
    *(uint8_t*)0x7fff001fee92 = t950;
    *(uint8_t*)0x7fff001fee91 = t951;
    *(uint64_t*)0x7fff001fee90 = v19180;

    // 0x140aa969f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t952;
    *(uint8_t*)0x7fff001feece = t953;
    *(uint8_t*)0x7fff001feecd = t954;
    *(uint8_t*)0x7fff001feecc = t955;
    *(uint8_t*)0x7fff001feecb = t956;
    *(uint8_t*)0x7fff001feeca = t957;
    *(uint8_t*)0x7fff001feec9 = t958;
    *(uint64_t*)0x7fff001feec8 = v19193;

    // 0x140aa96ab: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t959;
    *(uint8_t*)0x7fff001fef2e = t960;
    *(uint8_t*)0x7fff001fef2d = t961;
    *(uint8_t*)0x7fff001fef2c = t962;
    *(uint8_t*)0x7fff001fef2b = t963;
    *(uint8_t*)0x7fff001fef2a = t964;
    *(uint8_t*)0x7fff001fef29 = t965;
    *(uint64_t*)0x7fff001fef28 = v19206;

    // 0x140aa96b3: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0xb1;
    *(uint8_t*)0x7fff001fef36 = 0xc5;
    *(uint8_t*)0x7fff001fef35 = 0x81;
    *(uint8_t*)0x7fff001fef34 = 0x92;
    *(uint8_t*)0x7fff001fef33 = 0x87;
    *(uint8_t*)0x7fff001fef32 = 0xd8;
    *(uint8_t*)0x7fff001fef31 = 0xe8;
    *(uint64_t*)0x7fff001fef30 = v18494;

    // 0x140aa96c2: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t966;
    *(uint8_t*)0x7fff001fef3e = t967;
    *(uint8_t*)0x7fff001fef3d = t968;
    *(uint8_t*)0x7fff001fef3c = t969;
    *(uint8_t*)0x7fff001fef3b = t970;
    *(uint8_t*)0x7fff001fef3a = t971;
    *(uint8_t*)0x7fff001fef39 = t972;
    *(uint64_t*)0x7fff001fef38 = v19230;

    // 0x140aa96d1: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t973;
    *(uint8_t*)0x7fff001fef66 = t974;
    *(uint8_t*)0x7fff001fef65 = t975;
    *(uint8_t*)0x7fff001fef64 = t976;
    *(uint8_t*)0x7fff001fef63 = t977;
    *(uint8_t*)0x7fff001fef62 = t978;
    *(uint8_t*)0x7fff001fef61 = t979;
    *(uint64_t*)0x7fff001fef60 = v19243;

    // 0x140aa9771: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19427;

    // 0x140aa9795: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t980;
    *(uint8_t*)0x7fff001fef96 = t981;
    *(uint8_t*)0x7fff001fef95 = t982;
    *(uint8_t*)0x7fff001fef94 = t983;
    *(uint8_t*)0x7fff001fef93 = t984;
    *(uint8_t*)0x7fff001fef92 = t985;
    *(uint8_t*)0x7fff001fef91 = t986;
    *(uint64_t*)0x7fff001fef90 = v19462;

    // 0x140aa97ec: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t987;
    *(uint8_t*)0x7fff001fef9e = t988;
    *(uint8_t*)0x7fff001fef9d = t989;
    *(uint8_t*)0x7fff001fef9c = t990;
    *(uint8_t*)0x7fff001fef9b = t991;
    *(uint8_t*)0x7fff001fef9a = t992;
    *(uint8_t*)0x7fff001fef99 = t993;
    *(uint64_t*)0x7fff001fef98 = v19537;

    // 0x140aa9923: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t994;
    *(uint8_t*)0x7fff001fefb6 = t995;
    *(uint8_t*)0x7fff001fefb5 = t996;
    *(uint8_t*)0x7fff001fefb4 = t997;
    *(uint8_t*)0x7fff001fefb3 = t998;
    *(uint8_t*)0x7fff001fefb2 = t999;
    *(uint8_t*)0x7fff001fefb1 = t1000;
    *(uint64_t*)0x7fff001fefb0 = v19870;

    // 0x140aa99fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe2;
    *(uint8_t*)0x7fff001fefde = 0x16;
    *(uint8_t*)0x7fff001fefdd = 0xb7;
    *(uint8_t*)0x7fff001fefdc = 0x50;
    *(uint8_t*)0x7fff001fefdb = 0xcc;
    *(uint8_t*)0x7fff001fefda = 0x92;
    *(uint8_t*)0x7fff001fefd9 = 0x34;
    *(uint64_t*)0x7fff001fefd8 = v20097;

    // 0x140aa9a21: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x6d;
    *(uint8_t*)0x7fff001fefe6 = 0x64;
    *(uint8_t*)0x7fff001fefe5 = 0x39;
    *(uint8_t*)0x7fff001fefe4 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x64;
    *(uint8_t*)0x7fff001fefe1 = 0x57;
    *(uint64_t*)0x7fff001fefe0 = v20127;

    // 0x140aa9a59: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x48;
    *(uint8_t*)0x7fff001fefe9 = 0x76;
    *(uint64_t*)0x7fff001fefe8 = v20182;

    // 0x1415d6b66: push rbp
    *(uint8_t*)0x7fff001fee37 = t1001;
    *(uint8_t*)0x7fff001fee36 = t1002;
    *(uint8_t*)0x7fff001fee35 = t1003;
    *(uint8_t*)0x7fff001fee34 = t1004;
    *(uint8_t*)0x7fff001fee33 = t1005;
    *(uint8_t*)0x7fff001fee32 = t1006;
    *(uint8_t*)0x7fff001fee31 = t1007;
    *(uint64_t*)0x7fff001fee30 = v20359;

    // 0x1415d6b7e: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v20388;

    // 0x1415d6b8a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v20401;

    // 0x1415d6ba3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1fe7e3624a6507ef;

    // 0x1415d6bb9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1fe7e3624a6507f0;

    // 0x1415d6bca: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v20453;

    // 0x1415d6bfe: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xe2;
    *(uint8_t*)0x7fff001fedbe = 0x16;
    *(uint8_t*)0x7fff001fedbd = 0xb7;
    *(uint8_t*)0x7fff001fedbc = 0x50;
    *(uint8_t*)0x7fff001fedbb = 0xcc;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0x34;
    *(uint64_t*)0x7fff001fedb8 = v20474;

    // 0x1415d6c15: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1008;
    *(uint8_t*)0x7fff001fedee = t1009;
    *(uint8_t*)0x7fff001feded = t1010;
    *(uint8_t*)0x7fff001fedec = t1011;
    *(uint8_t*)0x7fff001fedeb = t1012;
    *(uint8_t*)0x7fff001fedea = t1013;
    *(uint8_t*)0x7fff001fede9 = t1014;
    *(uint64_t*)0x7fff001fede8 = v20535;

    // 0x1415d6c39: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20449;

    // 0x1415d6c49: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1015;
    *(uint8_t*)0x7fff001fed26 = t1016;
    *(uint8_t*)0x7fff001fed25 = t1017;
    *(uint8_t*)0x7fff001fed24 = t1018;
    *(uint8_t*)0x7fff001fed23 = t1019;
    *(uint8_t*)0x7fff001fed22 = t1020;
    *(uint8_t*)0x7fff001fed21 = t1021;
    *(uint64_t*)0x7fff001fed20 = v20598;

    // 0x1415d6c61: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t1022;
    *(uint8_t*)0x7fff001fed76 = t1023;
    *(uint8_t*)0x7fff001fed75 = t1024;
    *(uint8_t*)0x7fff001fed74 = t1025;
    *(uint8_t*)0x7fff001fed73 = t1026;
    *(uint8_t*)0x7fff001fed72 = t1027;
    *(uint8_t*)0x7fff001fed71 = t1028;
    *(uint64_t*)0x7fff001fed70 = v20613;

    // 0x1415d6c70: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t1029;
    *(uint8_t*)0x7fff001fed16 = t1030;
    *(uint8_t*)0x7fff001fed15 = t1031;
    *(uint8_t*)0x7fff001fed14 = t1032;
    *(uint8_t*)0x7fff001fed13 = t1033;
    *(uint8_t*)0x7fff001fed12 = t1034;
    *(uint8_t*)0x7fff001fed11 = t1035;
    *(uint64_t*)0x7fff001fed10 = v20630;

    // 0x1415d6c80: mov ecx, r8d
    *(bytes<0>*)<sym> = t1036;

    // 0x1415d6c83: and ecx, ebx
    *(bytes<0>*)<sym> = t1037;

    // 0x1415d6c87: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t1038;
    *(uint8_t*)0x7fff001fedf2 = t1039;
    *(uint8_t*)0x7fff001fedf1 = t1040;
    *(uint32_t*)0x7fff001fedf0 = v20657;

    // 0x1415d6c8a: lea esi, [r8 + 0xc]
    *(bytes<0>*)<sym> = t1041;

    // 0x1415d6c8e: and esi, ebx
    *(bytes<0>*)<sym> = t1042;

    // 0x1415d6c93: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t1043;
    *(uint8_t*)0x7fff001fedde = t1044;
    *(uint8_t*)0x7fff001feddd = t1045;
    *(uint8_t*)0x7fff001feddc = t1046;
    *(uint8_t*)0x7fff001feddb = t1047;
    *(uint8_t*)0x7fff001fedda = t1048;
    *(uint8_t*)0x7fff001fedd9 = t1049;
    *(uint64_t*)0x7fff001fedd8 = v20386;

    // 0x1415d6c9b: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t1050;
    *(uint8_t*)0x7fff001fed7e = t1051;
    *(uint8_t*)0x7fff001fed7d = t1052;
    *(uint8_t*)0x7fff001fed7c = t1053;
    *(uint8_t*)0x7fff001fed7b = t1054;
    *(uint8_t*)0x7fff001fed7a = t1055;
    *(uint8_t*)0x7fff001fed79 = t1056;
    *(uint64_t*)0x7fff001fed78 = v20698;

    // 0x1415d6ca2: mov ecx, r10d
    *(bytes<0>*)<sym> = t1057;

    // 0x1415d6ca5: and ecx, ebx
    *(bytes<0>*)<sym> = t1058;

    // 0x1415d6caa: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = t1059;
    *(uint8_t*)0x7fff001fedf6 = t1060;
    *(uint8_t*)0x7fff001fedf5 = t1061;
    *(uint8_t*)0x7fff001fedf4 = t1062;
    *(uint32_t*)0x7fff001fedf4 = v20719;

    // 0x1415d6cad: cmp esi, edi
    *(bytes<0>*)<sym> = t1063;

    // 0x1415d6caf: mov ecx, r10d
    *(bytes<0>*)<sym> = t1057;

    // 0x1415d6cb2: adc ecx, 0
    *(bytes<0>*)<sym> = t1064;

    // 0x1415d6cbe: and edi, ebx
    *(bytes<0>*)<sym> = t1065;

    // 0x1415d6cc7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1066;
    *(uint8_t*)0x7fff001fed86 = t1067;
    *(uint8_t*)0x7fff001fed85 = t1068;
    *(uint8_t*)0x7fff001fed84 = t1069;
    *(uint8_t*)0x7fff001fed83 = t1070;
    *(uint8_t*)0x7fff001fed82 = t1071;
    *(uint8_t*)0x7fff001fed81 = t1072;
    *(uint64_t*)0x7fff001fed80 = v20782;

    // 0x1415d6cce: cmp edi, r9d
    *(bytes<0>*)<sym> = t1073;

    // 0x1415d6cd4: movzx r8d, cl
    *(bytes<0>*)<sym> = t1074;
    *(bytes<0>*)<sym> = t1075;

    // 0x1415d6cf1: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t1076;
    *(uint8_t*)0x7fff001feca6 = t1077;
    *(uint8_t*)0x7fff001feca5 = t1078;
    *(uint8_t*)0x7fff001feca4 = t1079;
    *(uint8_t*)0x7fff001feca3 = t1080;
    *(uint8_t*)0x7fff001feca2 = t1081;
    *(uint8_t*)0x7fff001feca1 = t1082;
    *(uint64_t*)0x7fff001feca0 = v20836;

    // 0x1415d6d06: mov edi, r14d
    *(bytes<0>*)<sym> = t1083;

    // 0x1415d6dff: mov edi, r11d
    *(bytes<0>*)<sym> = t1084;

    // 0x1415d6e02: shr edi, 0x16
    *(bytes<0>*)<sym> = t1085;

    // 0x1415d6e05: mov r8d, r11d
    *(bytes<0>*)<sym> = t1084;

    // 0x1415d6e08: not r8d
    *(bytes<0>*)<sym> = t1086;

    // 0x1415d6e0e: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t1087;

    // 0x1415d6e19: mov r10d, r11d
    *(bytes<0>*)<sym> = t1084;

    // 0x1415d6e1c: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t1088;
    *(uint8_t*)0x7fff001fed1e = t1089;
    *(uint8_t*)0x7fff001fed1d = t1090;
    *(uint8_t*)0x7fff001fed1c = t1091;
    *(uint8_t*)0x7fff001fed1b = t1092;
    *(uint8_t*)0x7fff001fed1a = t1093;
    *(uint8_t*)0x7fff001fed19 = t1094;
    *(uint64_t*)0x7fff001fed18 = v20851;

    // 0x1415d6e23: shr r10d, 0xb
    *(bytes<0>*)<sym> = t1095;

    // 0x1415d6e27: add r10d, r9d
    *(bytes<0>*)<sym> = t1096;

    // 0x1415d6e2d: test r10d, 0x7ff
    *(bytes<0>*)<sym> = t1097;

    // 0x1415d6e38: and r8d, r9d
    *(bytes<0>*)<sym> = t1098;

    // 0x1415d6e41: add r10d, r9d
    *(bytes<0>*)<sym> = t1099;

    // 0x1415d6e4a: and r10d, r11d
    *(bytes<0>*)<sym> = t1100;

    // 0x1415d6e50: cmp r10d, r9d
    *(bytes<0>*)<sym> = t1101;

    // 0x1415d6e57: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xe7;
    *(uint8_t*)0x7fff001fecfe = 0xe6;
    *(uint8_t*)0x7fff001fecfd = 0xe7;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0x56;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x8c;
    *(uint64_t*)0x7fff001fecf8 = v21267;

    // 0x1415d6e63: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t1102;
    *(uint8_t*)0x7fff001fed3e = t1103;
    *(uint8_t*)0x7fff001fed3d = t1104;
    *(uint8_t*)0x7fff001fed3c = t1105;
    *(uint8_t*)0x7fff001fed3b = t1106;
    *(uint8_t*)0x7fff001fed3a = t1107;
    *(uint8_t*)0x7fff001fed39 = t1108;
    *(uint64_t*)0x7fff001fed38 = v21280;

    // 0x1415d6e6f: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t1109;
    *(uint8_t*)0x7fff001fed6e = t1110;
    *(uint8_t*)0x7fff001fed6d = t1111;
    *(uint8_t*)0x7fff001fed6c = t1112;
    *(uint8_t*)0x7fff001fed6b = t1113;
    *(uint8_t*)0x7fff001fed6a = t1114;
    *(uint8_t*)0x7fff001fed69 = t1115;
    *(uint64_t*)0x7fff001fed68 = v21293;

    // 0x1415d6e7e: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t1116;
    *(uint8_t*)0x7fff001fecc6 = t1117;
    *(uint8_t*)0x7fff001fecc5 = t1118;
    *(uint8_t*)0x7fff001fecc4 = t1119;
    *(uint8_t*)0x7fff001fecc3 = t1120;
    *(uint8_t*)0x7fff001fecc2 = t1121;
    *(uint8_t*)0x7fff001fecc1 = t1122;
    *(uint64_t*)0x7fff001fecc0 = v21306;

    // 0x1415d6e8d: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t1123;
    *(uint8_t*)0x7fff001fed36 = t1124;
    *(uint8_t*)0x7fff001fed35 = t1125;
    *(uint8_t*)0x7fff001fed34 = t1126;
    *(uint8_t*)0x7fff001fed33 = t1127;
    *(uint8_t*)0x7fff001fed32 = t1128;
    *(uint8_t*)0x7fff001fed31 = t1129;
    *(uint64_t*)0x7fff001fed30 = v21319;

    // 0x1415d6e9c: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xb1;
    *(uint8_t*)0x7fff001fedae = 0xc5;
    *(uint8_t*)0x7fff001fedad = 0x81;
    *(uint8_t*)0x7fff001fedac = 0x92;
    *(uint8_t*)0x7fff001fedab = 0x87;
    *(uint8_t*)0x7fff001fedaa = 0xd8;
    *(uint8_t*)0x7fff001feda9 = 0xe8;
    *(uint64_t*)0x7fff001feda8 = v21332;

    // 0x1415d6eab: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t1130;
    *(uint8_t*)0x7fff001fed56 = t1131;
    *(uint8_t*)0x7fff001fed55 = t1132;
    *(uint8_t*)0x7fff001fed54 = t1133;
    *(uint8_t*)0x7fff001fed53 = t1134;
    *(uint8_t*)0x7fff001fed52 = t1135;
    *(uint8_t*)0x7fff001fed51 = t1136;
    *(uint64_t*)0x7fff001fed50 = v21345;

    // 0x1415d6eba: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21358;

    // 0x1415d6ec9: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v21371;

    // 0x1415d6ed0: mov qword ptr [rdx + r15], r13
    *(uint8_t*)0x7fff001ff05f = t1137;
    *(uint8_t*)0x7fff001ff05e = t1138;
    *(uint8_t*)0x7fff001ff05d = t1139;
    *(uint8_t*)0x7fff001ff05c = t1140;
    *(uint8_t*)0x7fff001ff05b = t1141;
    *(uint8_t*)0x7fff001ff05a = t1142;
    *(uint8_t*)0x7fff001ff059 = t1143;
    *(uint64_t*)0x7fff001ff058 = v20617;

    // 0x1415d6ed8: or r11d, r8d
    *(bytes<0>*)<sym> = t1144;

    // 0x1415d6edb: lea edx, [rdi + r11]
    *(bytes<0>*)<sym> = t1145;

    // 0x1415d6edf: dec edx
    *(bytes<0>*)<sym> = t1146;

    // 0x1415d6ee1: shr edx, 9
    *(bytes<0>*)<sym> = t1147;

    // 0x1415d6ee4: and edx, 1
    *(bytes<0>*)<sym> = t1148;

    // 0x1415d6ee7: mov r8d, r14d
    *(bytes<0>*)<sym> = t1083;

    // 0x1415d6eea: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t1149;

    // 0x1415d6eee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t1150;
    *(uint8_t*)0x7fff001fed8e = t1151;
    *(uint8_t*)0x7fff001fed8d = t1152;
    *(uint8_t*)0x7fff001fed8c = t1153;
    *(uint8_t*)0x7fff001fed8b = t1154;
    *(uint8_t*)0x7fff001fed8a = t1155;
    *(uint8_t*)0x7fff001fed89 = t1156;
    *(uint64_t*)0x7fff001fed88 = v21436;

    // 0x1415d6f14: movzx edx, dl
    *(bytes<0>*)<sym> = t1157;
    *(bytes<0>*)<sym> = t1158;

    // 0x1415d6f17: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1159;
    *(uint8_t*)0x7fff001fedfe = t1160;
    *(uint8_t*)0x7fff001fedfd = t1161;
    *(uint8_t*)0x7fff001fedfc = t1162;
    *(uint8_t*)0x7fff001fedfb = t1163;
    *(uint8_t*)0x7fff001fedfa = t1164;
    *(uint8_t*)0x7fff001fedf9 = t1165;
    *(uint64_t*)0x7fff001fedf8 = v21516;

    // 0x1415d6f28: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t1166;
    *(uint8_t*)0x7fff001fede6 = t1167;
    *(uint8_t*)0x7fff001fede5 = t1168;
    *(uint8_t*)0x7fff001fede4 = t1169;
    *(uint8_t*)0x7fff001fede3 = t1170;
    *(uint8_t*)0x7fff001fede2 = t1171;
    *(uint8_t*)0x7fff001fede1 = t1172;
    *(uint64_t*)0x7fff001fede0 = v21543;

    // 0x1415d6f37: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21572;

    // 0x1415d6f40: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1173;
    *(uint8_t*)0x7fff001fee26 = t1174;
    *(uint8_t*)0x7fff001fee25 = t1175;
    *(uint8_t*)0x7fff001fee24 = t1176;
    *(uint8_t*)0x7fff001fee23 = t1177;
    *(uint8_t*)0x7fff001fee22 = t1178;
    *(uint8_t*)0x7fff001fee21 = t1179;
    *(uint64_t*)0x7fff001fee20 = v21585;

    // 0x1415d6f4c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21604;

    // 0x1415d6f58: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21624;

    // 0x1415d6f63: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d6f7e: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1415d6f8d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21725;

    // 0x1415d6fb7: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21600;

    // 0x1415d6fc7: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21746;

    // 0x1415d6fe1: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d6feb: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7023: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7031: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7043: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7051: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d709e: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v19126;

    // 0x1415d70e9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v22265;

    // 0x1415d70f6: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7122: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d712b: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7169: cmp dword ptr [rbp - 0x60], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d7175: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d71c6: cmp cx, ax
    *(bytes<0>*)<sym> = 0xfac5;

    // 0x1415d71de: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0xfeac;

    // 0x1415d71f5: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xfffff954;

    // 0x1415d7231: cmp r9w, ax
    *(bytes<0>*)<sym> = 0xffac;

    // 0x1415d724f: cmp ax, r15w
    *(bytes<0>*)<sym> = 0xffd8;

    // 0x1415d725e: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x7d8;

    // 0x1415d72db: cmp dx, r8w
    *(bytes<0>*)<sym> = 0xfa6f;

    // 0x1415d72f6: cmp r8w, di
    *(bytes<0>*)<sym> = 0x2;

    // 0x1415d730b: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xfffff9e3;

    // 0x1415d7314: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d734b: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x28ffe646;

    // 0x1415d735a: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x9;
    *(uint8_t*)0x7fff001fedd2 = 0x72;
    *(uint8_t*)0x7fff001fedd1 = 0x32;
    *(uint32_t*)0x7fff001fedd0 = 0x9723274;

    // 0x1415d7368: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0xa8c5ec6;

    // 0x1415d73a5: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x23;
    *(uint8_t*)0x7fff001fed9a = 0xc6;
    *(uint8_t*)0x7fff001fed99 = 0x5e;
    *(uint32_t*)0x7fff001fed98 = 0x23c65ec6;

    // 0x1415d73bc: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfffffec6;

    // 0x1415d7413: mov dword ptr [rbp - 0x90], r8d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint32_t*)0x7fff001feda0 = 0x39f;

    // 0x1415d7422: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint32_t*)0x7fff001fed90 = 0x4c0;

    // 0x1415d742a: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x52c;

    // 0x1415d7438: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xfffffd2c;

    // 0x1415d747e: cmp dword ptr [rbp - 0x30], eax
    *(bytes<0>*)<sym> = 0xe6c60000;

    // 0x1415d7487: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xcdd0000;

    // 0x1415d74da: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1415d7514: cmp ax, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x21;

    // 0x1415d7539: cmp r8w, di
    *(bytes<0>*)<sym> = 0xffc6;

    // 0x1415d7548: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d75bf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x44;
    *(uint8_t*)0x7fff001fee06 = 0xfe;
    *(uint8_t*)0x7fff001fee05 = 0x42;
    *(uint8_t*)0x7fff001fee04 = 0x5a;
    *(uint8_t*)0x7fff001fee03 = 0xd7;
    *(uint8_t*)0x7fff001fee02 = 0xe3;
    *(uint8_t*)0x7fff001fee01 = 0x95;
    *(uint64_t*)0x7fff001fee00 = v24185;

    // 0x1415d75d1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x34;
    *(uint8_t*)0x7fff001fee1e = 0xbc;
    *(uint8_t*)0x7fff001fee1d = 0x51;
    *(uint8_t*)0x7fff001fee1c = 0x78;
    *(uint8_t*)0x7fff001fee1b = 0x86;
    *(uint8_t*)0x7fff001fee1a = 0x5b;
    *(uint8_t*)0x7fff001fee19 = 0xcd;
    *(uint64_t*)0x7fff001fee18 = v24206;

    // 0x1415d75f5: mov ebx, edx
    *(bytes<0>*)<sym> = t1180;

    // 0x1415d75fc: and ebx, edi
    *(bytes<0>*)<sym> = t1181;

    // 0x1415d7602: lea esi, [r8 + rdx]
    *(bytes<0>*)<sym> = t1180;

    // 0x1415d7609: and esi, edi
    *(bytes<0>*)<sym> = t1182;

    // 0x1415d761d: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;
```
