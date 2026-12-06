# Devirtualized pseudocode — chain driver_14049b1ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b1ae` |
| seed | `0xffe896bf48c2bfe4` |
| insns_emulated | `4000` |
| expected_insns | `7637` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1422041b5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3577 |
| raw mem_writes | 2680 |
| stmts after lifting | 6257 |
| constant-only writes before fold | 4444 |
| constant-only writes after fold  | 4444 |
| byte-stores coalesced | 275 |
| stmts killed by DCE | 3114 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7
   rdx = 0x1000000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe9e0
   rip = 0x1422041b9
```

## CSE common sub-expressions

```
    t1 = (v3063 + v3044)
    t2 = zext<?>(v12195)
    t3 = (v12200 ^ v12198)
    t4 = (v12202 * v12198)
    t5 = (v12213 >> 0x3c)
    t6 = (v12222 >> 0x20)
    t7 = (v12224 >> (zext<64>(extract<7:0>(v12215)) & 0x3f))
    t8 = (v12240 ^ v12238)
    t9 = (v12242 * v12238)
   t10 = (v12253 >> 0x3c)
   t11 = (v12262 >> 0x20)
   t12 = (v12264 >> (zext<64>(extract<7:0>(v12255)) & 0x3f))
   t13 = (v12231 ^ v12209)
   t14 = (v12278 * v12198)
   t15 = (v12271 ^ v12249)
   t16 = (v12289 * v12238)
   t17 = (v12285 ^ v12296)
   t18 = (v12307 ^ v12300)
   t19 = (v12318 ^ v12316)
   t20 = (v12320 * v12316)
   t21 = (v12331 >> 0x3c)
   t22 = (v12340 >> 0x20)
   t23 = (v12342 >> (zext<64>(extract<7:0>(v12333)) & 0x3f))
   t24 = (v12349 ^ v12327)
   t25 = (v12356 * v12316)
   t26 = (v12363 ^ v12296)
   t27 = (v12374 ^ v12367)
   t28 = (v12385 ^ v12383)
   t29 = (v12387 * v12383)
   t30 = (v12398 >> 0x3c)
   t31 = (v12407 >> 0x20)
   t32 = (v12409 >> (zext<64>(extract<7:0>(v12400)) & 0x3f))
   t33 = (v12416 ^ v12394)
   t34 = (v12423 * v12383)
   t35 = (v12430 ^ v12296)
   t36 = (v12441 ^ v12434)
   t37 = zext<?>(v12492)
   t38 = zext<?>(v12502)
   t39 = zext<?>(v12513)
   t40 = zext<?>(v12524)
   t41 = concat(0x0, ((v12541 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v12561 == 0) ? 0x1 : 0x0))
   t43 = zext<?>(v12565)
   t44 = concat(0x0, ((v12587 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v12591)
   t46 = zext<?>(v12613)
   t47 = concat(0x0, ((v12620 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v12620 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v12626)
   t50 = zext<?>(v12634)
   t51 = zext<?>(v12642)
   t52 = (v12376 | v12309)
   t53 = zext<?>(v12660)
   t54 = zext<?>(v12668)
   t55 = concat(extract<63:8>(v12669), (extract<7:0>(v12668) ^ 0x1))
   t56 = (v12651 | v12443)
   t57 = concat(0x0, ((v12695 == 0) ? 0x1 : 0x0))
   t58 = zext<?>(v12699)
   t59 = zext<?>(v13081)
   t60 = zext<?>(v13093)
   t61 = (v15047 * v12452)
   t62 = (v15054 + v12471)
   t63 = zext<?>(v15561)
   t64 = zext<?>(v15588)
   t65 = zext<?>(v15622)
   t66 = concat(0x0, (((~(v15639) & ~(v15643)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v15649)
   t68 = zext<?>(v15660)
   t69 = zext<?>(v15669)
   t70 = concat(0x0, ((extract<15:0>(v15645) + extract<15:0>(v15561)) + zext<?>(v15681)))
   t71 = zext<?>(v15695)
   t72 = zext<?>(v15703)
   t73 = zext<?>(v15711)
   t74 = zext<?>(v15721)
   t75 = concat(extract<63:8>(v15729), (extract<7:0>(v15721) ^ extract<7:0>(v15711)))
   t76 = zext<?>(v15811)
   t77 = zext<?>(v15819)
   t78 = concat(extract<63:8>(v15729), ((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)))
   t79 = (v15878 ^ v15876)
   t80 = (v15880 * v15876)
   t81 = (v15891 >> 0x3c)
   t82 = (v15900 >> 0x20)
   t83 = (v15902 >> (zext<64>(extract<7:0>(v15893)) & 0x3f))
   t84 = concat(extract<63:8>(v15729), (((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711)))
   t85 = (v15909 ^ v15887)
   t86 = (v15923 * v15876)
   t87 = (v15936 ^ v15934)
   t88 = (v15938 * v15934)
   t89 = (v15949 >> 0x3c)
   t90 = (v15958 >> 0x20)
   t91 = (v15960 >> (zext<64>(extract<7:0>(v15951)) & 0x3f))
   t92 = (v15967 ^ v15945)
   t93 = (v15974 * v15934)
   t94 = (v15981 ^ v15930)
   t95 = (v15992 ^ v15985)
   t96 = (v16003 ^ v16001)
   t97 = (v16005 * v16001)
   t98 = (v16016 >> 0x3c)
   t99 = (v16025 >> 0x20)
  t100 = (v16027 >> (zext<64>(extract<7:0>(v16018)) & 0x3f))
  t101 = (v16034 ^ v16012)
  t102 = (v16041 * v16001)
  t103 = (v16048 ^ v15930)
  t104 = (v16059 ^ v16052)
  t105 = (v15820 ^ v16068)
  t106 = (v16070 * v16068)
  t107 = (v16081 >> 0x3c)
  t108 = (v16090 >> 0x20)
  t109 = (v16092 >> (zext<64>(extract<7:0>(v16083)) & 0x3f))
  t110 = (v16061 | v15994)
  t111 = (v16099 ^ v16077)
  t112 = (v16113 * v16068)
  t113 = (v16120 ^ v15930)
  t114 = (v16131 ^ v16124)
  t115 = (v16133 | v16106)
  t116 = concat(extract<63:8>(v15729), ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711))))
  t117 = concat(extract<63:8>(v16106), ((v16145 == 0) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v16106), (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711)))))
  t119 = concat(extract<63:8>(v15722), (extract<7:0>(v15721) ^ (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711))))))
  t120 = concat(extract<63:8>(v15722), ((extract<7:0>(v15721) ^ (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711))))) & extract<7:0>(v15721)))
  t121 = concat(extract<63:8>(v15722), (((extract<7:0>(v15721) ^ (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711))))) & extract<7:0>(v15721)) ^ (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711))))))
  t122 = zext<?>(v16236)
  t123 = (v16221 | v16237)
  t124 = (v16284 * v16257)
  t125 = (v16276 + v16286)
  t126 = (v16321 * v16257)
  t127 = (v16343 + v16329)
  t128 = (v16443 & v16439)
  t129 = (v16452 + v16441)
  t130 = (v16456 & v16439)
  t131 = (v16465 >> 0x24)
  t132 = zext<?>(v16489)
  t133 = (v16490 << 0x24)
  t134 = (v16498 | v16458)
  t135 = (v16514 ^ v16512)
  t136 = (v16516 * v16512)
  t137 = (v16527 >> 0x3c)
  t138 = (v16536 >> 0x20)
  t139 = (v16538 >> (zext<64>(extract<7:0>(v16529)) & 0x3f))
  t140 = (v16545 ^ v16523)
  t141 = (v16552 * v16512)
  t142 = (v16567 ^ v16565)
  t143 = (v16569 * v16565)
  t144 = (v16580 >> 0x3c)
  t145 = (v16589 >> 0x20)
  t146 = (v16591 >> (zext<64>(extract<7:0>(v16582)) & 0x3f))
  t147 = (v16598 ^ v16576)
  t148 = (v16614 ^ v16612)
  t149 = (v16616 * v16612)
  t150 = (v16627 >> 0x3c)
  t151 = (v16636 >> 0x20)
  t152 = (v16638 >> (zext<64>(extract<7:0>(v16629)) & 0x3f))
  t153 = (v16605 * v16565)
  t154 = (v16645 ^ v16623)
  t155 = (v16656 * v16612)
  t156 = (v16563 ^ v16652)
  t157 = (v16685 + v16667)
  t158 = (v16663 ^ v16652)
  t159 = (v16702 ^ v16695)
  t160 = concat(0x0, ((v16716 == 0) ? 0x1 : 0x0))
  t161 = (v16733 ^ v16731)
  t162 = (v16735 * v16731)
  t163 = (v16746 >> 0x3c)
  t164 = (v16755 >> 0x20)
  t165 = (v16757 >> (zext<64>(extract<7:0>(v16748)) & 0x3f))
  t166 = (v16764 ^ v16742)
  t167 = (v16771 * v16731)
  t168 = (v16778 ^ v16652)
  t169 = (v16789 ^ v16782)
  t170 = concat(0x0, ((v16803 == 0) ? 0x1 : 0x0))
  t171 = (v16798 | v16711)
  t172 = concat(0x0, ((v16830 == 1) ? 0x1 : 0x0))
  t173 = (v16505 ^ v16834)
  t174 = (v16836 * v16834)
  t175 = (v16847 >> 0x3c)
  t176 = (v16856 >> 0x20)
  t177 = (v16858 >> (zext<64>(extract<7:0>(v16849)) & 0x3f))
  t178 = (v16865 ^ v16843)
  t179 = (v16872 * v16834)
  t180 = (v16879 ^ v16652)
  t181 = concat(0x0, ((v16905 == 0) ? 0x1 : 0x0))
  t182 = concat(0x0, ((v16905 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v16924)
  t184 = (v16687 * v16932)
  t185 = (v17354 - v17158)
  t186 = (v17364 + v17356)
  t187 = zext<?>(v17738)
  t188 = zext<?>(v17797)
  t189 = (v17887 - v17460)
  t190 = (v17916 - v17460)
  t191 = (v17924 - v17910)
  t192 = (v17940 + v17932)
  t193 = zext<?>(v18013)
  t194 = zext<?>(v18241)
  t195 = (v17932 - v17972)
  t196 = (v18266 + v18258)
  t197 = (v17460 + v3265)
  t198 = (v18276 + v17910)
  t199 = (v18284 + v17972)
  t200 = (v18300 + v18292)
  t201 = zext<?>(v18312)
  t202 = (v18320 | v18039)
  t203 = (v18268 * v18335)
  t204 = (v18302 + v18353)
  t205 = (v18376 | v16805)
  t206 = (v18378 | v18387)
  t207 = (v18416 * v18412)
  t208 = (v18424 + v18418)
  t209 = (v18443 * v18394)
  t210 = (v18455 * v18414)
  t211 = (v18462 - v18451)
  t212 = (v18476 + v18451)
  t213 = zext<?>(v18490)
  t214 = zext<?>(v18495)
  t215 = (v18503 * v18466)
  t216 = (v18505 + v18480)
  t217 = zext<?>(v18519)
  t218 = concat(extract<63:16>(v18535), (extract<15:0>(v15561) + zext<?>(v18529)))
  t219 = zext<?>(v18545)
  t220 = zext<?>(v18548)
  t221 = zext<?>(v18556)
  t222 = zext<?>(v18568)
  t223 = zext<?>(v18578)
  t224 = zext<?>(v18589)
  t225 = zext<?>(v18600)
  t226 = zext<?>(v18608)
  t227 = zext<?>(v18616)
  t228 = concat(0x0, (((~(v18633) & ~(v18637)) == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, (((~(v18650) & ~(v18654)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v18658)
  t231 = zext<?>(v18661)
  t232 = (v18670 << 0x19)
  t233 = (v18617 | v18672)
  t234 = zext<?>(v18686)
  t235 = zext<?>(v18689)
  t236 = zext<?>(v18697)
  t237 = zext<?>(v18705)
  t238 = concat(0x0, (((~(v18725) & ~(v18729)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v18740)
  t240 = zext<?>(v18743)
  t241 = concat(0x0, ((v18750 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v18754)
  t243 = zext<?>(v18762)
  t244 = concat(extract<63:16>(v18763), (extract<15:0>(v18762) - zext<?>(v18772)))
  t245 = zext<?>(v18786)
  t246 = (v18787 << 0x32)
  t247 = (v18679 & v18802)
  t248 = (v18418 - v18480)
  t249 = (v18804 + v18811)
  t250 = (v18819 + v18795)
  t251 = (v18835 * v18488)
  t252 = (v18837 + v18811)
  t253 = (v18841 - v18849)
  t254 = (v18863 * v18853)
  t255 = (v18874 * v18466)
  t256 = (v18876 - v18480)
  t257 = (v18509 + v18849)
  t258 = (v18880 - v18849)
  t259 = (v18888 + v18870)
  t260 = (v18896 - v18870)
  t261 = (v18912 * v18014)
  t262 = (v18920 + v18904)
  t263 = zext<?>(v20631)
  t264 = zext<?>(v20639)
  t265 = zext<?>(v20672)
  t266 = zext<?>(v20680)
  t267 = (v20749 * v20688)
  t268 = (v20741 * v20688)
  t269 = (v20772 + v20560)
  t270 = ((v20768 + v20568) + zext<?>(v20778))
  t271 = (v20975 - v20982)
  t272 = -(v20982)
  t273 = (v21000 * v20982)
  t274 = (v20982 + v21010)
  t275 = (v21014 - v21010)
  t276 = (v21022 - v21010)
  t277 = (v21034 * v21050)
  t278 = (v21026 + v21052)
  t279 = (v21042 - v21052)
  t280 = (v21064 * v21072)
  t281 = (v21074 + v21056)
  t282 = zext<?>(v21110)
  t283 = zext<?>(v21119)
  t284 = (v21128 * v21120)
  t285 = (v21134 * v21120)
  t286 = (v21136 + v21108)
  t287 = (v21170 | v21072)
  t288 = (v21177 | v21050)
  t289 = (v21140 * v21184)
  t290 = (v21191 + v21130)
  t291 = (v21214 * v21184)
  t292 = (v21220 + v21216)
  t293 = (v21222 * v3343)
  t294 = (v21633 - v21571)
  t295 = (v21670 | v21050)
  t296 = (v21677 * v21635)
  t297 = (v21684 + v21571)
  t298 = zext<?>(v21749)
  t299 = (v21750 | v21757)
  t300 = (v21781 * v21759)
  t301 = (v21787 - v21783)
  t302 = (v21809 - v21783)
  t303 = (v21817 - v21799)
  t304 = (v21825 * v21050)
  t305 = (v21841 - v21783)
  t306 = (v21849 - v21799)
  t307 = (v21857 - v21833)
  t308 = (v21865 * v18032)
  t309 = (v21783 + v18424)
  t310 = (v21877 + v21799)
  t311 = (v21885 + v21833)
  t312 = (v21893 + v21873)
  t313 = (v21920 * v21184)
  t314 = (v21926 + v21922)
  t315 = (v21946 * v21942)
  t316 = (v21952 * v21942)
  t317 = (v21948 + v21940)
  t318 = (v21968 - v21940)
  t319 = (v21976 + v21954)
  t320 = (v21958 + v21994)
  t321 = (v21984 - v21994)
  t322 = (v22006 * v22014)
  t323 = (v22016 + v21998)
  t324 = (v21936 * v22039)
  t325 = (v22039 - v22056)
  t326 = (v22058 * v18394)
  t327 = (v22070 * v22056)
  t328 = (v22072 - v22066)
  t329 = (v22084 + v22066)
  t330 = (v22056 + v22088)
  t331 = -(v22088)
  t332 = (v22112 | v21797)
  t333 = (v22114 * v22104)
  t334 = (v22121 + v22096)
  t335 = (v22152 * v22148)
  t336 = (v22158 * v22148)
  t337 = (v22154 + v22146)
  t338 = (v22172 - v22146)
  t339 = (v22164 + v22190)
  t340 = (v22160 - v22190)
  t341 = (v22202 * v22014)
  t342 = (v22210 + v22194)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v3065)
  t428 = extract<55:48>(v3065)
  t429 = extract<47:40>(v3065)
  t430 = extract<39:32>(v3065)
  t431 = extract<31:24>(v3065)
  t432 = extract<23:16>(v3065)
  t433 = extract<15:8>(v3065)
  t434 = extract<63:56>(v3278)
  t435 = extract<55:48>(v3278)
  t436 = extract<47:40>(v3278)
  t437 = extract<39:32>(v3278)
  t438 = extract<31:24>(v3278)
  t439 = extract<23:16>(v3278)
  t440 = extract<15:8>(v3278)
  t441 = extract<63:56>(v3317)
  t442 = extract<55:48>(v3317)
  t443 = extract<47:40>(v3317)
  t444 = extract<39:32>(v3317)
  t445 = extract<31:24>(v3317)
  t446 = extract<23:16>(v3317)
  t447 = extract<15:8>(v3317)
  t448 = extract<63:56>(v3330)
  t449 = extract<55:48>(v3330)
  t450 = extract<47:40>(v3330)
  t451 = extract<39:32>(v3330)
  t452 = extract<31:24>(v3330)
  t453 = extract<23:16>(v3330)
  t454 = extract<15:8>(v3330)
  t455 = extract<63:56>(v3343)
  t456 = extract<55:48>(v3343)
  t457 = extract<47:40>(v3343)
  t458 = extract<39:32>(v3343)
  t459 = extract<31:24>(v3343)
  t460 = extract<23:16>(v3343)
  t461 = extract<15:8>(v3343)
  t462 = extract<63:56>(v3369)
  t463 = extract<55:48>(v3369)
  t464 = extract<47:40>(v3369)
  t465 = extract<39:32>(v3369)
  t466 = extract<31:24>(v3369)
  t467 = extract<23:16>(v3369)
  t468 = extract<15:8>(v3369)
  t469 = extract<63:56>(v3395)
  t470 = extract<55:48>(v3395)
  t471 = extract<47:40>(v3395)
  t472 = extract<39:32>(v3395)
  t473 = extract<31:24>(v3395)
  t474 = extract<23:16>(v3395)
  t475 = extract<15:8>(v3395)
  t476 = extract<63:56>(v3408)
  t477 = extract<55:48>(v3408)
  t478 = extract<47:40>(v3408)
  t479 = extract<39:32>(v3408)
  t480 = extract<31:24>(v3408)
  t481 = extract<23:16>(v3408)
  t482 = extract<15:8>(v3408)
  t483 = extract<63:56>(v3421)
  t484 = extract<55:48>(v3421)
  t485 = extract<47:40>(v3421)
  t486 = extract<39:32>(v3421)
  t487 = extract<31:24>(v3421)
  t488 = extract<23:16>(v3421)
  t489 = extract<15:8>(v3421)
  t490 = extract<63:56>(v3434)
  t491 = extract<55:48>(v3434)
  t492 = extract<47:40>(v3434)
  t493 = extract<39:32>(v3434)
  t494 = extract<31:24>(v3434)
  t495 = extract<23:16>(v3434)
  t496 = extract<15:8>(v3434)
  t497 = concat(v1055, v1053, v1051, v1049)
  t498 = extract<63:56>(v12196)
  t499 = extract<55:48>(v12196)
  t500 = extract<47:40>(v12196)
  t501 = extract<39:32>(v12196)
  t502 = (v12195 >> 0x19)
  t503 = -(v12195)
  t504 = (0x2 - v12195)
  t505 = (v12513 & 0x1ffffff)
  t506 = (v12524 - 0x2)
  t507 = (v12502 & 0x1ffffff)
  t508 = (v12492 + extract<31:0>(v12563))
  t509 = (extract<31:0>(v12547) - v12565)
  t510 = (extract<31:0>(v12589) & extract<31:0>(v12547))
  t511 = -(v12565)
  t512 = (extract<31:0>(v12624) & extract<31:0>(v12563))
  t513 = (v12626 | extract<31:0>(v12622))
  t514 = (v12591 - v12634)
  t515 = (v12642 & 0xffff)
  t516 = (v12660 >> 0xf)
  t517 = extract<31:0>(v12697)
  t518 = (extract<7:0>(v12668) ^ 0x1)
  t519 = zext<?>(v13080)
  t520 = extract<31:24>(v13081)
  t521 = extract<23:16>(v13081)
  t522 = extract<15:8>(v13081)
  t523 = (v13081 & v12699)
  t524 = (v12195 >> 0x12)
  t525 = extract<31:24>(v15561)
  t526 = extract<23:16>(v15561)
  t527 = extract<15:8>(v15561)
  t528 = (v12195 & 0x3ffff)
  t529 = extract<31:24>(v15588)
  t530 = extract<23:16>(v15588)
  t531 = extract<15:8>(v15588)
  t532 = -(v15622)
  t533 = (v15561 + extract<31:0>(v15645))
  t534 = (v12195 + 0x38000)
  t535 = (v15660 & 0x3ffff)
  t536 = (v15669 - 0x38000)
  t537 = (extract<31:0>(v15687) - 0x1)
  t538 = (v15695 >> 0xd)
  t539 = (v15703 & 0x1)
  t540 = (v12195 >> 0x1f)
  t541 = (v15649 << 0x12)
  t542 = (v15811 | v15622)
  t543 = (((extract<7:0>(v15721) ^ (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711))))) & extract<7:0>(v15721)) ^ (((v16145 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15721) ^ extract<7:0>(v15711)) & extract<7:0>(v15721)) ^ extract<7:0>(v15711)))))
  t544 = zext<?>(v16235)
  t545 = extract<63:56>(v16237)
  t546 = extract<55:48>(v16237)
  t547 = extract<47:40>(v16237)
  t548 = extract<39:32>(v16237)
  t549 = extract<31:24>(v16236)
  t550 = extract<23:16>(v16236)
  t551 = extract<15:8>(v16236)
  t552 = extract<63:56>(v16424)
  t553 = extract<55:48>(v16424)
  t554 = extract<47:40>(v16424)
  t555 = extract<39:32>(v16424)
  t556 = extract<31:24>(v16424)
  t557 = extract<23:16>(v16424)
  t558 = extract<15:8>(v16424)
  t559 = (v16458 - v16445)
  t560 = ((0xfb23ccf + extract<31:0>(v16467)) + zext<?>(v16483))
  t561 = extract<63:56>(v16667)
  t562 = extract<55:48>(v16667)
  t563 = extract<47:40>(v16667)
  t564 = extract<39:32>(v16667)
  t565 = extract<31:24>(v16667)
  t566 = extract<23:16>(v16667)
  t567 = extract<15:8>(v16667)
  t568 = (v16883 - v16890)
  t569 = (extract<31:0>(v16922) & extract<31:0>(v16832))
  t570 = extract<63:56>(v16925)
  t571 = extract<55:48>(v16925)
  t572 = extract<47:40>(v16925)
  t573 = extract<39:32>(v16925)
  t574 = extract<31:24>(v16924)
  t575 = extract<23:16>(v16924)
  t576 = extract<15:8>(v16924)
  t577 = (v13081 & 0x1)
  t578 = (v17738 & extract<31:0>(v12697))
  t579 = extract<31:24>(v17797)
  t580 = extract<23:16>(v17797)
  t581 = extract<15:8>(v17797)
  t582 = (0x1 & v17797)
  t583 = extract<63:56>(v18014)
  t584 = extract<55:48>(v18014)
  t585 = extract<47:40>(v18014)
  t586 = extract<39:32>(v18014)
  t587 = extract<31:24>(v18013)
  t588 = extract<23:16>(v18013)
  t589 = extract<15:8>(v18013)
  t590 = extract<63:56>(v18032)
  t591 = extract<55:48>(v18032)
  t592 = extract<47:40>(v18032)
  t593 = extract<39:32>(v18032)
  t594 = (0x1 & concat(v16244, v16245, v16246, v16247))
  t595 = (v18241 & 0x1)
  t596 = extract<63:56>(v18313)
  t597 = extract<55:48>(v18313)
  t598 = extract<47:40>(v18313)
  t599 = extract<39:32>(v18313)
  t600 = extract<31:24>(v18312)
  t601 = extract<23:16>(v18312)
  t602 = extract<15:8>(v18312)
  t603 = extract<63:56>(v18335)
  t604 = extract<55:48>(v18335)
  t605 = extract<47:40>(v18335)
  t606 = extract<39:32>(v18335)
  t607 = extract<31:24>(v18335)
  t608 = extract<23:16>(v18335)
  t609 = extract<15:8>(v18335)
  t610 = extract<63:56>(v18357)
  t611 = extract<55:48>(v18357)
  t612 = extract<47:40>(v18357)
  t613 = extract<39:32>(v18357)
  t614 = extract<31:24>(v18357)
  t615 = extract<23:16>(v18357)
  t616 = extract<15:8>(v18357)
  t617 = extract<63:56>(v18394)
  t618 = extract<55:48>(v18394)
  t619 = extract<47:40>(v18394)
  t620 = extract<39:32>(v18394)
  t621 = extract<31:24>(v18394)
  t622 = extract<23:16>(v18394)
  t623 = extract<15:8>(v18394)
  t624 = extract<31:0>((0xfffe + v18488))
  t625 = (v18490 & 0x3ffff)
  t626 = (v18495 >> 0x1)
  t627 = (v18495 - v15588)
  t628 = extract<31:0>(v18537)
  t629 = (v18545 << 0x11)
  t630 = (v18548 | v18519)
  t631 = (v18556 | 0x7fff)
  t632 = (v18556 + 0x7fff)
  t633 = (v18578 - v18568)
  t634 = (v18556 & 0x1ffffff)
  t635 = (v18578 & 0x1ffffff)
  t636 = (v18589 & 0x1ffffff)
  t637 = (v18600 - v18608)
  t638 = (v18616 - v18608)
  t639 = extract<31:0>(v18639)
  t640 = (v18658 - extract<31:0>(v18656))
  t641 = (v18686 >> 0x8)
  t642 = (v18689 & 0x3f)
  t643 = (extract<31:0>(v18639) + v18697)
  t644 = (v18661 - v18705)
  t645 = extract<31:0>(v18656)
  t646 = (v18740 + v18697)
  t647 = (extract<31:0>(v18752) & extract<31:0>(v18656))
  t648 = (v18754 | extract<31:0>(v18731))
  t649 = (v18705 - v18697)
  t650 = -(extract<31:0>(v18778))
  t651 = extract<63:56>(v18924)
  t652 = extract<55:48>(v18924)
  t653 = extract<47:40>(v18924)
  t654 = extract<39:32>(v18924)
  t655 = extract<31:24>(v18924)
  t656 = extract<23:16>(v18924)
  t657 = extract<15:8>(v18924)
  t658 = (v17797 & 0x1)
  t659 = (v20639 & 0x1)
  t660 = (v20672 | v20631)
  t661 = extract<63:56>(v20688)
  t662 = extract<55:48>(v20688)
  t663 = extract<47:40>(v20688)
  t664 = extract<39:32>(v20688)
  t665 = extract<31:24>(v20680)
  t666 = extract<23:16>(v20680)
  t667 = extract<15:8>(v20680)
  t668 = extract<63:56>(v20776)
  t669 = extract<55:48>(v20776)
  t670 = extract<47:40>(v20776)
  t671 = extract<39:32>(v20776)
  t672 = extract<31:24>(v20776)
  t673 = extract<23:16>(v20776)
  t674 = extract<15:8>(v20776)
  t675 = extract<63:56>(v20795)
  t676 = extract<55:48>(v20795)
  t677 = extract<47:40>(v20795)
  t678 = extract<39:32>(v20795)
  t679 = extract<31:24>(v20795)
  t680 = extract<23:16>(v20795)
  t681 = extract<15:8>(v20795)
  t682 = extract<63:56>(v21078)
  t683 = extract<55:48>(v21078)
  t684 = extract<47:40>(v21078)
  t685 = extract<39:32>(v21078)
  t686 = extract<31:24>(v21078)
  t687 = extract<23:16>(v21078)
  t688 = extract<15:8>(v21078)
  t689 = (0x585fa0c8 + extract<31:0>(v21108))
  t690 = (v21110 + 0xa7a05f39)
  t691 = extract<63:56>(v21195)
  t692 = extract<55:48>(v21195)
  t693 = extract<47:40>(v21195)
  t694 = extract<39:32>(v21195)
  t695 = extract<31:24>(v21195)
  t696 = extract<23:16>(v21195)
  t697 = extract<15:8>(v21195)
  t698 = extract<63:56>(v21230)
  t699 = extract<55:48>(v21230)
  t700 = extract<47:40>(v21230)
  t701 = extract<39:32>(v21230)
  t702 = extract<31:24>(v21230)
  t703 = extract<23:16>(v21230)
  t704 = extract<15:8>(v21230)
  t705 = extract<63:56>(v21688)
  t706 = extract<55:48>(v21688)
  t707 = extract<47:40>(v21688)
  t708 = extract<39:32>(v21688)
  t709 = extract<31:24>(v21688)
  t710 = extract<23:16>(v21688)
  t711 = extract<15:8>(v21688)
  t712 = (0x1 & v16924)
  t713 = extract<63:56>(v21759)
  t714 = extract<55:48>(v21759)
  t715 = extract<47:40>(v21759)
  t716 = extract<39:32>(v21759)
  t717 = extract<31:24>(v21759)
  t718 = extract<23:16>(v21759)
  t719 = extract<15:8>(v21759)
  t720 = extract<63:56>(v21901)
  t721 = extract<55:48>(v21901)
  t722 = extract<47:40>(v21901)
  t723 = extract<39:32>(v21901)
  t724 = extract<31:24>(v21901)
  t725 = extract<23:16>(v21901)
  t726 = extract<15:8>(v21901)
  t727 = extract<63:56>(v22020)
  t728 = extract<55:48>(v22020)
  t729 = extract<47:40>(v22020)
  t730 = extract<39:32>(v22020)
  t731 = extract<31:24>(v22020)
  t732 = extract<23:16>(v22020)
  t733 = extract<15:8>(v22020)
  t734 = extract<63:56>(v22041)
  t735 = extract<55:48>(v22041)
  t736 = extract<47:40>(v22041)
  t737 = extract<39:32>(v22041)
  t738 = extract<31:24>(v22041)
  t739 = extract<23:16>(v22041)
  t740 = extract<15:8>(v22041)
  t741 = extract<63:56>(v22125)
  t742 = extract<55:48>(v22125)
  t743 = extract<47:40>(v22125)
  t744 = extract<39:32>(v22125)
  t745 = extract<31:24>(v22125)
  t746 = extract<23:16>(v22125)
  t747 = extract<15:8>(v22125)
  t748 = extract<63:56>(v22214)
  t749 = extract<55:48>(v22214)
  t750 = extract<47:40>(v22214)
  t751 = extract<39:32>(v22214)
  t752 = extract<31:24>(v22214)
  t753 = extract<23:16>(v22214)
  t754 = extract<15:8>(v22214)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fbc4c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142200441: mov rbp, rsp
    rbp = v2770;

    // 0x142200444: sub rsp, 0x450
    rsp = 0x7fff001fe9e0;

    // 0x14220044b: mov r13, r12
    r13 = v2673;

    // 0x14220044e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14220045d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14220049d: mov r11, rdx
    r11 = v2860;

    // 0x1422004c8: mov rdi, rcx
    rdi = v2903;

    // 0x142200534: imul rsi, r10
    rsi = v3016;

    // 0x142200560: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142200568: add rdi, r8
    rdi = t1;

    // 0x142200576: imul rcx, r10
    rcx = v2943;

    // 0x14220057a: imul rdx, r10
    rdx = v2970;

    // 0x14220057e: imul rax, r10
    rax = v3008;

    // 0x142200589: mov r8, rdi
    r8 = v3107;

    // 0x14220058c: mov r11, rdi
    r11 = v3107;

    // 0x1422005ae: mov r8, r10
    r8 = v3132;

    // 0x1422005df: mov rdi, r10
    rdi = v3132;

    // 0x1422005e6: mov r10, rdi
    r10 = v3237;

    // 0x1422005f3: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1422005fe: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142200622: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14220062e: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14220063a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142200649: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142200658: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142200667: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142200676: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142200685: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142200694: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1422006a3: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1422006ee: movdqu xmm0, xmmword ptr [rsi + r9]
    zmm0 = 0x0;

    // 0x142200712: add r15, rsi
    r15 = v3529;

    // 0x142200741: mov r10, rcx
    r10 = v3556;

    // 0x142200750: mov r11, rsi
    r11 = v3627;

    // 0x142200772: movdqu xmm1, xmmword ptr [rax + r9]
    zmm1 = 0x0;

    // 0x1422007e8: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1422007ed: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x142200807: mov r12, rdx
    r12 = v3903;

    // 0x142200822: mov r15, rdx
    r15 = v3934;

    // 0x142200838: mov rdx, rcx
    rdx = v3970;

    // 0x142200853: mov rax, r11
    rax = v3885;

    // 0x142200861: mov rcx, r12
    rcx = v3907;

    // 0x142200868: mov rax, r14
    rax = v3916;

    // 0x142200876: mov rax, r15
    rax = v3938;

    // 0x1422008bb: mov rdi, r11
    rdi = v3885;

    // 0x1422008c9: mov rdi, r12
    rdi = v3907;

    // 0x1422008d0: mov r8, r14
    r8 = v3916;

    // 0x1422008de: mov r8, r15
    r8 = v3938;

    // 0x142200925: mov rax, r11
    rax = v3885;

    // 0x14220092c: mov rdi, r14
    rdi = v3916;

    // 0x14220093d: mov r8, rcx
    r8 = v4398;

    // 0x14220095c: mov rcx, r11
    rcx = v3885;

    // 0x142200968: mov rdx, r14
    rdx = v3916;

    // 0x1422009af: mov r8, r11
    r8 = v3885;

    // 0x1422009b6: mov r9, r14
    r9 = v3916;

    // 0x142200a15: mov rdi, r11
    rdi = v3885;

    // 0x142200a23: mov r11, r12
    r11 = v3907;

    // 0x142200a5a: mov r12, r15
    r12 = v3938;

    // 0x142200a74: mov r15, r11
    r15 = v4779;

    // 0x142200b35: mov rdx, r10
    rdx = v5193;

    // 0x142200b38: xor rdx, rax
    rdx = v5200;

    // 0x142200b3f: mov rcx, rdx
    rcx = v5211;

    // 0x142200b46: mov rsi, rdx
    rsi = v5211;

    // 0x142200b53: mov r9, rsi
    r9 = v5240;

    // 0x142200b60: mov rsi, r10
    rsi = v5193;

    // 0x142200b63: xor rsi, rdx
    rsi = v5249;

    // 0x142200b6a: mov rcx, rsi
    rcx = v5260;

    // 0x142200b71: mov r8, rsi
    r8 = v5260;

    // 0x142200bb4: mov rax, r10
    rax = v5193;

    // 0x142200bbe: xor rax, rsi
    rax = v5349;

    // 0x142200bc5: mov rcx, rax
    rcx = v5371;

    // 0x142200bcc: mov rdx, rax
    rdx = v5371;

    // 0x142200c13: xor r10, rax
    r10 = v5467;

    // 0x142200c1a: mov rcx, r10
    rcx = v5476;

    // 0x142200c21: mov rsi, r10
    rsi = v5476;

    // 0x142200c6c: mov rax, r14
    rax = v3916;

    // 0x142200c7a: mov r15, r12
    r15 = v4860;

    // 0x142200c7d: mov rax, r12
    rax = v4860;

    // 0x142200c89: mov rdx, rdi
    rdx = v4761;

    // 0x142200c94: mov r12, qword ptr [rbp - 0x38]
    r12 = v4779;

    // 0x142200c98: mov r9, r12
    r9 = v5646;

    // 0x142200ca2: mov r8, rax
    r8 = v5657;

    // 0x142200caf: mov rax, r14
    rax = v3916;

    // 0x142200cbd: mov rdx, r15
    rdx = v5606;

    // 0x142200cca: mov rbx, rdx
    rbx = v5719;

    // 0x142200ccf: mov rdx, rdi
    rdx = v4761;

    // 0x142200cda: mov rsi, r12
    rsi = v5646;

    // 0x142200d1d: mov r8, r14
    r8 = v3916;

    // 0x142200d2f: mov r8, rdi
    r8 = v4761;

    // 0x142200d88: mov r13, rdi
    r13 = v4761;

    // 0x142200e46: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v3556;

    // 0x142200e68: mov r8, rcx
    r8 = v6394;

    // 0x142200e89: mov rdi, rdx
    rdi = v6362;

    // 0x142200f2a: mov r8, qword ptr [rbp - 0x38]
    r8 = v4779;

    // 0x142200f2e: mov rcx, r8
    rcx = v6723;

    // 0x142200f35: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5606;

    // 0x142200f39: mov rdx, rdi
    rdx = v6734;

    // 0x142200f49: mov r11, rsi
    r11 = v6755;

    // 0x142200f61: mov rcx, r13
    rcx = v6043;

    // 0x142200f71: mov rcx, r14
    rcx = v3916;

    // 0x142200f81: mov rcx, r13
    rcx = v6043;

    // 0x142200f8f: mov r12, r8
    r12 = v6723;

    // 0x142200f9d: mov rcx, r14
    rcx = v3916;

    // 0x142200fab: mov r10, rdi
    r10 = v6734;

    // 0x142200ff3: mov rax, r13
    rax = v6043;

    // 0x142201005: mov rax, r14
    rax = v3916;

    // 0x142201061: mov rcx, r14
    rcx = v3916;

    // 0x142201068: mov rax, r13
    rax = v6043;

    // 0x142201074: mov rcx, rdx
    rcx = v7236;

    // 0x142201082: or r15, rcx
    r15 = v7251;

    // 0x142201089: mov r12, r14
    r12 = v3916;

    // 0x142201090: mov rcx, r13
    rcx = v6043;

    // 0x142201093: mov r8, r13
    r8 = v6043;

    // 0x1422010cf: or r15, rsi
    r15 = v7369;

    // 0x1422010d5: mov r10, r14
    r10 = v3916;

    // 0x1422010dc: mov rsi, r13
    rsi = v6043;

    // 0x14220112e: or r15, rax
    r15 = v7535;

    // 0x142201143: mov rax, rcx
    rax = v7570;

    // 0x142201146: mov rdx, rcx
    rdx = v7570;

    // 0x142201161: or r15, rax
    r15 = v7587;

    // 0x1422011ae: or r15, rsi
    r15 = v7706;

    // 0x142201200: or r15, rax
    r15 = v7856;

    // 0x142201217: mov rax, rdx
    rax = v7907;

    // 0x14220121a: mov rsi, rdx
    rsi = v7907;

    // 0x142201235: or r15, rax
    r15 = v7924;

    // 0x14220128b: or r15, rsi
    r15 = v8058;

    // 0x1422012e3: or r15, rax
    r15 = v8209;

    // 0x1422012f0: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3556;

    // 0x142201306: mov rax, rsi
    rax = v8277;

    // 0x142201321: or r15, rax
    r15 = v8281;

    // 0x14220132c: mov r12, rdi
    r12 = v8243;

    // 0x142201377: or r15, rsi
    r15 = v8418;

    // 0x1422013ba: mov rdx, rax
    rdx = v8575;

    // 0x1422013d2: mov rcx, r15
    rcx = v8445;

    // 0x1422013d8: or rcx, rdx
    rcx = v8590;

    // 0x1422013e5: mov rdx, rcx
    rdx = v8619;

    // 0x1422013e8: mov r10, rcx
    r10 = v8619;

    // 0x1422013ef: xor rdx, rax
    rdx = v8626;

    // 0x1422013f6: mov rcx, rdx
    rcx = v8650;

    // 0x1422013fd: mov rsi, rdx
    rsi = v8650;

    // 0x14220140e: mov rdi, rsi
    rdi = v8686;

    // 0x14220141f: mov rdx, r10
    rdx = v8630;

    // 0x142201422: xor rdx, rax
    rdx = v8703;

    // 0x142201429: mov rcx, rdx
    rcx = v8714;

    // 0x142201430: mov rsi, rdx
    rsi = v8714;

    // 0x142201460: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5628;

    // 0x142201468: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5588;

    // 0x142201477: mov rsi, rdx
    rsi = v8829;

    // 0x14220147a: mov r10, qword ptr [rbp - 0x30]
    r10 = v5739;

    // 0x142201497: mov rdi, qword ptr [rbp - 0x168]
    rdi = v5688;

    // 0x1422014a1: mov rax, r10
    rax = v8839;

    // 0x1422014a7: mov r11, rdi
    r11 = v8880;

    // 0x1422014ac: mov rdi, rax
    rdi = v8900;

    // 0x14220150a: mov r13, qword ptr [rbp - 0x38]
    r13 = v4779;

    // 0x14220150e: mov rcx, r13
    rcx = v9066;

    // 0x14220151a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5606;

    // 0x14220151e: mov rsi, r11
    rsi = v9086;

    // 0x142201531: mov rdi, rcx
    rdi = v9113;

    // 0x14220154c: mov rcx, r8
    rcx = v7291;

    // 0x142201559: mov rax, r14
    rax = v3916;

    // 0x1422015a0: mov rsi, r13
    rsi = v9066;

    // 0x1422015a7: mov r12, r11
    r12 = v9086;

    // 0x1422016b1: mov rcx, qword ptr [rbp - 0x260]
    rcx = v6797;

    // 0x1422016ba: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6824;

    // 0x1422016dc: mov rcx, rsi
    rcx = v9818;

    // 0x1422016df: mov rsi, qword ptr [rbp - 0x270]
    rsi = v6852;

    // 0x142201701: mov rax, qword ptr [rbp - 0x130]
    rax = v6890;

    // 0x14220170d: mov r9, rax
    r9 = v9874;

    // 0x14220171d: mov r8, rsi
    r8 = v9892;

    // 0x14220178d: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3556;

    // 0x142201799: mov rcx, rdx
    rcx = v10091;

    // 0x14220179c: mov rsi, rdx
    rsi = v10091;

    // 0x1422017aa: or r15, rcx
    r15 = v10108;

    // 0x142201809: or r15, r10
    r15 = v10241;

    // 0x142201862: or r15, rcx
    r15 = v10390;

    // 0x142201865: mov rcx, r13
    rcx = v9066;

    // 0x142201871: mov r8, r11
    r8 = v9086;

    // 0x142201881: mov rsi, rax
    rsi = v10456;

    // 0x14220189c: or r15, rsi
    r15 = v10460;

    // 0x14220189f: mov rcx, r13
    rcx = v9066;

    // 0x1422018ab: mov rdi, r11
    rdi = v9086;

    // 0x1422018e4: mov rsi, rax
    rsi = v10592;

    // 0x1422018ff: or r15, rsi
    r15 = v10614;

    // 0x142201902: mov r12, r13
    r12 = v9066;

    // 0x142201909: mov r8, r11
    r8 = v9086;

    // 0x142201945: mov rcx, rax
    rcx = v10748;

    // 0x142201960: or r15, rcx
    r15 = v10763;

    // 0x14220196c: mov rax, rcx
    rax = v10807;

    // 0x14220196f: mov rdx, rcx
    rdx = v10807;

    // 0x14220198a: or r15, rax
    r15 = v10824;

    // 0x1422019d5: or r15, rdi
    r15 = v10951;

    // 0x142201a2e: or r15, rax
    r15 = v11113;

    // 0x142201a3e: mov rcx, rsi
    rcx = v11150;

    // 0x142201a41: mov rdi, rsi
    rdi = v11150;

    // 0x142201a5c: or r15, rcx
    r15 = v11167;

    // 0x142201a65: mov r8, qword ptr [rbp - 0x138]
    r8 = v4045;

    // 0x142201a89: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4016;

    // 0x142201ab7: or r15, rdi
    r15 = v11291;

    // 0x142201b07: or r15, rax
    r15 = v11424;

    // 0x142201b14: mov rax, r15
    rax = v11440;

    // 0x142201b17: xor rax, rdx
    rax = v11447;

    // 0x142201b1e: mov rcx, rax
    rcx = v11458;

    // 0x142201b25: mov rsi, rax
    rsi = v11458;

    // 0x142201b2c: shr rsi, cl
    rsi = v11473;

    // 0x142201b3c: mov rdi, r15
    rdi = v11440;

    // 0x142201b3f: xor rdi, rax
    rdi = v11494;

    // 0x142201b46: mov rcx, rdi
    rcx = v11505;

    // 0x142201b4d: mov r8, rdi
    r8 = v11505;

    // 0x142201b65: mov rdi, rsi
    rdi = v11534;

    // 0x142201b93: mov rax, r15
    rax = v11440;

    // 0x142201b96: xor rax, rsi
    rax = v11596;

    // 0x142201b9d: mov rcx, rax
    rcx = v11607;

    // 0x142201ba4: mov rdx, rax
    rdx = v11607;

    // 0x142201bb8: mov r10, rdi
    r10 = v11556;

    // 0x142201be8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8619;

    // 0x142201bec: mov rdx, rsi
    rdx = v11707;

    // 0x142201bef: xor rdx, rax
    rdx = v11705;

    // 0x142201bf6: mov rcx, rdx
    rcx = v11718;

    // 0x142201bfd: mov rdi, rdx
    rdi = v11718;

    // 0x142201c0e: mov r11, qword ptr [rbp - 0x28]
    r11 = v8686;

    // 0x142201c3e: mov rdx, rsi
    rdx = v11707;

    // 0x142201c41: xor rdx, rax
    rdx = v11805;

    // 0x142201c48: mov rcx, rdx
    rcx = v11816;

    // 0x142201c4f: mov rdi, rdx
    rdi = v11816;

    // 0x142201c8e: mov rdx, r15
    rdx = v11440;

    // 0x142201c91: xor rdx, rax
    rdx = v11901;

    // 0x142201c98: mov rcx, rdx
    rcx = v11912;

    // 0x142201c9f: mov rdi, rdx
    rdi = v11912;

    // 0x142201d00: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3537;

    // 0x142201d04: imul rsi, rcx
    rsi = v12065;

    // 0x142201d0c: imul rsi, qword ptr [rbp - 0x48]
    rsi = v12071;

    // 0x142201d11: mov rax, qword ptr [rbp - 0x108]
    rax = v3132;

    // 0x142201d2a: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3167;

    // 0x142201d33: mov rdx, rcx
    rdx = v12115;

    // 0x142201d61: or rbx, rdx
    rbx = v12179;

    // 0x142201d6b: mov esi, dword ptr [rsi + r11]
    rsi = t2;

    // 0x142201d79: mov r12, rsi
    r12 = v12196;

    // 0x142201d7c: xor r12, r9
    r12 = t3;

    // 0x142201d7f: imul r12, r9
    r12 = t4;

    // 0x142201d83: mov rcx, r12
    rcx = v12209;

    // 0x142201d86: shr rcx, 0x3c
    rcx = t5;

    // 0x142201d8a: mov rdi, r12
    rdi = v12209;

    // 0x142201d8d: shr rdi, 0x20
    rdi = t6;

    // 0x142201d91: shr rdi, cl
    rdi = t7;

    // 0x142201d9e: mov r8, rsi
    r8 = v12196;

    // 0x142201da1: xor r8, rax
    r8 = t8;

    // 0x142201da4: imul r8, rax
    r8 = t9;

    // 0x142201da8: mov rcx, r8
    rcx = v12249;

    // 0x142201dab: shr rcx, 0x3c
    rcx = t10;

    // 0x142201daf: mov rdx, r8
    rdx = v12249;

    // 0x142201db2: shr rdx, 0x20
    rdx = t11;

    // 0x142201db6: shr rdx, cl
    rdx = t12;

    // 0x142201db9: xor rdi, r12
    rdi = t13;

    // 0x142201dbc: imul rdi, r9
    rdi = t14;

    // 0x142201dc0: xor rdx, r8
    rdx = t15;

    // 0x142201dc3: imul rdx, rax
    rdx = t16;

    // 0x142201dc7: xor rdi, rdx
    rdi = t17;

    // 0x142201dd4: xor r10, rdi
    r10 = t18;

    // 0x142201de1: mov rdi, rsi
    rdi = v12196;

    // 0x142201de4: xor rdi, rax
    rdi = t19;

    // 0x142201de7: imul rdi, rax
    rdi = t20;

    // 0x142201deb: mov rcx, rdi
    rcx = v12327;

    // 0x142201dee: shr rcx, 0x3c
    rcx = t21;

    // 0x142201df2: mov r8, rdi
    r8 = v12327;

    // 0x142201df5: shr r8, 0x20
    r8 = t22;

    // 0x142201df9: shr r8, cl
    r8 = t23;

    // 0x142201dfc: xor r8, rdi
    r8 = t24;

    // 0x142201dff: imul r8, rax
    r8 = t25;

    // 0x142201e03: xor r8, rdx
    r8 = t26;

    // 0x142201e10: xor r12, r8
    r12 = t27;

    // 0x142201e1d: mov rdi, rsi
    rdi = v12196;

    // 0x142201e20: xor rdi, rax
    rdi = t28;

    // 0x142201e23: imul rdi, rax
    rdi = t29;

    // 0x142201e27: mov rcx, rdi
    rcx = v12394;

    // 0x142201e2a: shr rcx, 0x3c
    rcx = t30;

    // 0x142201e2e: mov r8, rdi
    r8 = v12394;

    // 0x142201e31: shr r8, 0x20
    r8 = t31;

    // 0x142201e35: shr r8, cl
    r8 = t32;

    // 0x142201e38: xor r8, rdi
    r8 = t33;

    // 0x142201e3b: imul r8, rax
    r8 = t34;

    // 0x142201e3f: xor r8, rdx
    r8 = t35;

    // 0x142201e4c: xor r9, r8
    r9 = t36;

    // 0x142201e67: mov edi, esi
    rdi = t2;

    // 0x142201e69: shr edi, 0x19
    rdi = t37;

    // 0x142201e6c: mov eax, esi
    rax = t2;

    // 0x142201e6e: neg eax
    rax = t38;

    // 0x142201e75: sub edx, esi
    rdx = t39;

    // 0x142201e7c: and edx, ecx
    rdx = t40;

    // 0x142201e84: setb r8b
    r8 = t41;

    // 0x142201e8f: setne cl
    rcx = t42;

    // 0x142201e92: add edi, ecx
    rdi = t43;

    // 0x142201e99: sete dl
    rdx = t44;

    // 0x142201e9c: and edx, r8d
    rdx = t45;

    // 0x142201ea4: neg edi
    rdi = t46;

    // 0x142201ea6: setne al
    rax = t47;

    // 0x142201ea9: sete r8b
    r8 = t48;

    // 0x142201ead: and r8d, ecx
    r8 = t49;

    // 0x142201eb0: or r8d, eax
    r8 = t50;

    // 0x142201eb3: sub edx, r8d
    rdx = t51;

    // 0x142201eb6: or r12, r10
    r12 = t52;

    // 0x142201ebe: and edx, ecx
    rdx = t53;

    // 0x142201ec0: shr edx, 0xf
    rdx = t54;

    // 0x142201ec3: xor dl, 1
    rdx = t55;

    // 0x142201ec8: or r12, r9
    r12 = t56;

    // 0x142201ecb: setne al
    rax = t57;

    // 0x142201ece: mov r10d, eax
    r10 = t58;

    // 0x142201f2f: mov rax, qword ptr [rbp - 0x318]
    rax = v10091;

    // 0x142201f3f: mov rax, qword ptr [rbp - 0x148]
    rax = v10228;

    // 0x142201f55: mov rax, qword ptr [rbp - 0x140]
    rax = v10377;

    // 0x142201f6a: mov rax, qword ptr [rbp - 0xd8]
    rax = v7236;

    // 0x142201f7f: mov rax, qword ptr [rbp - 0x2b8]
    rax = v7356;

    // 0x142201f94: mov rax, qword ptr [rbp - 0x2b0]
    rax = v7522;

    // 0x142201fb4: mov rdi, r9
    rdi = v12971;

    // 0x142201fb7: xor rdi, rsi
    rdi = v12978;

    // 0x142201fbe: mov rcx, rdi
    rcx = v12989;

    // 0x142201fc5: mov rax, rdi
    rax = v12989;

    // 0x142201fd9: mov r13, r9
    r13 = v12971;

    // 0x142201fdc: xor r13, r8
    r13 = v13018;

    // 0x142201fe3: mov rcx, r13
    rcx = v13029;

    // 0x142201fea: mov r12, r13
    r12 = v13029;

    // 0x142202002: movzx ecx, dl
    rcx = t59;

    // 0x142202008: mov r13d, ecx
    r13 = t59;

    // 0x14220200b: and r13d, r10d
    r13 = t60;

    // 0x142202023: mov r8, rdx
    r8 = v13125;

    // 0x142202037: mov rsi, r9
    rsi = v12971;

    // 0x14220203a: xor rsi, rdx
    rsi = v13140;

    // 0x142202041: mov rcx, rsi
    rcx = v13151;

    // 0x142202048: mov rdi, rsi
    rdi = v13151;

    // 0x14220206e: mov r10, rdx
    r10 = v13215;

    // 0x14220207f: xor r9, rdx
    r9 = v13230;

    // 0x142202086: mov rcx, r9
    rcx = v13239;

    // 0x14220208d: mov rdi, r9
    rdi = v13239;

    // 0x1422020a1: mov rsi, r8
    rsi = v13127;

    // 0x1422020a4: or rsi, r10
    rsi = v13217;

    // 0x14220216c: mov rcx, qword ptr [rbp - 0x310]
    rcx = v11150;

    // 0x142202177: or rax, rcx
    rax = v13570;

    // 0x14220217a: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v11278;

    // 0x142202192: or rax, rcx
    rax = v13586;

    // 0x142202195: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v11411;

    // 0x1422021ad: or rax, rcx
    rax = v13611;

    // 0x1422021b0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3970;

    // 0x1422021c8: or rax, rcx
    rax = v13636;

    // 0x1422021cb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4128;

    // 0x1422021e3: or rax, rcx
    rax = v13661;

    // 0x1422021e6: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4334;

    // 0x1422021fe: or rax, rcx
    rax = v13686;

    // 0x142202201: mov rdx, qword ptr [rbp - 0x208]
    rdx = v9113;

    // 0x142202219: or rax, rdx
    rax = v13711;

    // 0x14220221c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v9240;

    // 0x142202234: or rax, rcx
    rax = v13736;

    // 0x142202237: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v9395;

    // 0x14220224f: or rax, rcx
    rax = v13761;

    // 0x142202252: mov rcx, qword ptr [rbp - 0x238]
    rcx = v6755;

    // 0x14220226a: or rax, rcx
    rax = v13786;

    // 0x14220226d: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v6973;

    // 0x142202285: or rax, rcx
    rax = v13811;

    // 0x142202288: mov rcx, qword ptr [rbp - 0x298]
    rcx = v7174;

    // 0x1422022a0: or rax, rcx
    rax = v13836;

    // 0x1422022ad: mov r8, rax
    r8 = v13852;

    // 0x1422022b0: xor r8, rdi
    r8 = v13859;

    // 0x1422022b7: mov rcx, r8
    rcx = v13870;

    // 0x1422022be: mov rdx, r8
    rdx = v13870;

    // 0x1422022d5: mov r9, rax
    r9 = v13852;

    // 0x1422022d8: xor r9, r8
    r9 = v13906;

    // 0x1422022df: mov rcx, r9
    rcx = v13917;

    // 0x1422022e6: mov r10, r9
    r10 = v13917;

    // 0x1422022fb: or rsi, qword ptr [rbp - 0x18]
    rsi = v13312;

    // 0x142202337: mov r14, qword ptr [rbp - 0x308]
    r14 = v4398;

    // 0x142202377: mov rcx, qword ptr [rbp - 0x328]
    rcx = v10807;

    // 0x142202394: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10938;

    // 0x1422023a1: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11100;

    // 0x1422023b6: mov rcx, qword ptr [rbp - 0x228]
    rcx = v7907;

    // 0x1422023d3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8045;

    // 0x1422023e0: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v8196;

    // 0x1422023f5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6394;

    // 0x142202400: or r14, rcx
    r14 = v14276;

    // 0x142202410: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6536;

    // 0x14220241b: or r14, rcx
    r14 = v14301;

    // 0x14220241e: mov rcx, qword ptr [rbp - 0x188]
    rcx = v6687;

    // 0x142202436: or r14, rcx
    r14 = v14317;

    // 0x142202446: add r14, qword ptr [rbp - 0x340]
    r14 = v10460;

    // 0x14220245a: add r14, qword ptr [rbp - 0x338]
    r14 = v10614;

    // 0x14220246e: add r14, qword ptr [rbp - 0x330]
    r14 = v10763;

    // 0x142202482: mov rcx, qword ptr [rbp - 0x230]
    rcx = v7570;

    // 0x14220248d: or r14, rcx
    r14 = v14402;

    // 0x14220249d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7693;

    // 0x1422024a8: or r14, rcx
    r14 = v14427;

    // 0x1422024b8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7843;

    // 0x1422024c3: or r14, rcx
    r14 = v14452;

    // 0x1422024d3: add r14, qword ptr [rbp - 0x220]
    r14 = v8281;

    // 0x1422024e7: add r14, qword ptr [rbp - 0x218]
    r14 = v8418;

    // 0x1422024f1: add r14, qword ptr [rbp - 0x210]
    r14 = v8590;

    // 0x142202502: mov r8, r14
    r8 = v14507;

    // 0x142202505: xor r8, rdx
    r8 = v14515;

    // 0x14220250c: mov rcx, r8
    rcx = v14526;

    // 0x142202513: mov rdi, r8
    rdi = v14526;

    // 0x14220252e: mov r9, r14
    r9 = v14507;

    // 0x142202531: xor r9, r8
    r9 = v14566;

    // 0x142202538: mov rcx, r9
    rcx = v14577;

    // 0x14220253f: mov rdx, r9
    rdx = v14577;

    // 0x142202550: or rsi, r11
    rsi = v13992;

    // 0x14220256a: mov r11, r8
    r11 = v14648;

    // 0x14220257e: mov r8, r14
    r8 = v14507;

    // 0x142202581: xor r8, rdi
    r8 = v14663;

    // 0x142202588: mov rcx, r8
    rcx = v14674;

    // 0x14220258f: mov r9, r8
    r9 = v14674;

    // 0x1422025a0: or rsi, r11
    rsi = v14650;

    // 0x1422025b9: mov r11, rdi
    r11 = v14745;

    // 0x1422025cd: mov r8, rax
    r8 = v13852;

    // 0x1422025d0: xor r8, rdi
    r8 = v14760;

    // 0x1422025d7: mov rcx, r8
    rcx = v14771;

    // 0x1422025de: mov r9, r8
    r9 = v14771;

    // 0x1422025ef: or rsi, r11
    rsi = v14747;

    // 0x142202608: mov r9, rdi
    r9 = v14842;

    // 0x14220261c: xor rax, rdi
    rax = v14857;

    // 0x142202623: mov rcx, rax
    rcx = v14866;

    // 0x14220262a: mov r8, rax
    r8 = v14866;

    // 0x14220263e: or rsi, r9
    rsi = v14844;

    // 0x142202653: mov r8, rcx
    r8 = v14937;

    // 0x142202667: xor r14, rax
    r14 = v14952;

    // 0x14220266e: mov rcx, r14
    rcx = v14961;

    // 0x142202675: mov rdi, r14
    rdi = v14961;

    // 0x142202689: or rsi, r8
    rsi = v14939;

    // 0x1422026a8: or rsi, rax
    rsi = v15027;

    // 0x1422026ab: or rsi, r13
    rsi = v13094;

    // 0x1422026ae: imul rsi, qword ptr [rbp - 0x320]
    rsi = t61;

    // 0x1422026b6: add rsi, rbx
    rsi = t62;

    // 0x1422026f6: imul rsi, qword ptr [rbp - 0x48]
    rsi = v15058;

    // 0x14220271f: mov r11, rcx
    r11 = v15131;

    // 0x14220274e: mov r8, rcx
    r8 = v15131;

    // 0x142202751: xor r8, rdi
    r8 = v15237;

    // 0x142202758: mov rcx, r8
    rcx = v15248;

    // 0x14220275f: mov rdx, r8
    rdx = v15248;

    // 0x142202776: mov rax, r11
    rax = v15157;

    // 0x142202779: xor rax, r8
    rax = v15284;

    // 0x142202780: mov rcx, rax
    rcx = v15295;

    // 0x142202787: mov r12, rax
    r12 = v15295;

    // 0x1422027a9: mov rdi, r11
    rdi = v15157;

    // 0x1422027ac: xor rdi, rax
    rdi = v15346;

    // 0x1422027b3: mov rcx, rdi
    rcx = v15357;

    // 0x1422027ba: mov r8, rdi
    r8 = v15357;

    // 0x1422027f5: mov r8, r11
    r8 = v15157;

    // 0x1422027f8: xor r8, rdi
    r8 = v15429;

    // 0x1422027ff: mov rcx, r8
    rcx = v15440;

    // 0x142202806: mov r12, r8
    r12 = v15440;

    // 0x142202844: or r13, rax
    r13 = v13094;

    // 0x142202847: mov rax, qword ptr [rbp - 0x60]
    rax = v12196;

    // 0x14220284b: mov edx, eax
    rdx = t2;

    // 0x14220284d: shr edx, 0x12
    rdx = t63;

    // 0x142202856: add edx, r9d
    rdx = t63;

    // 0x142202859: mov ecx, eax
    rcx = t2;

    // 0x142202860: and ecx, esi
    rcx = t64;

    // 0x142202868: mov r8, r11
    r8 = v15157;

    // 0x142202872: lea edi, [r11 + rax]
    rdi = t2;

    // 0x142202876: mov r11, rax
    r11 = v15557;

    // 0x142202879: mov ecx, edi
    rcx = t2;

    // 0x14220287b: and ecx, esi
    rcx = t65;

    // 0x142202882: seta al
    rax = t66;

    // 0x142202885: mov r10d, edx
    r10 = t63;

    // 0x142202888: add r10d, eax
    r10 = t67;

    // 0x142202891: add edi, r12d
    rdi = t68;

    // 0x142202894: and edi, esi
    rdi = t69;

    // 0x14220289e: adc ax, dx
    rax = t70;

    // 0x1422028a1: dec eax
    rax = t71;

    // 0x1422028a3: shr eax, 0xd
    rax = t72;

    // 0x1422028a6: and eax, 1
    rax = t73;

    // 0x1422028a9: mov edi, r11d
    rdi = t2;

    // 0x1422028ac: shr edi, 0x1f
    rdi = t74;

    // 0x1422028af: mov r11d, edi
    r11 = t74;

    // 0x1422028b2: xor r11b, al
    r11 = t75;

    // 0x1422028d8: shl r10d, 0x12
    r10 = t76;

    // 0x1422028dc: or r10d, ecx
    r10 = t77;

    // 0x1422028f2: xor ebx, edi
    rbx = t74;

    // 0x1422028f4: and r11b, bl
    r11 = t78;

    // 0x142202901: mov r9, r10
    r9 = v15820;

    // 0x142202904: xor r9, r8
    r9 = t79;

    // 0x142202907: imul r9, r8
    r9 = t80;

    // 0x14220290b: mov rcx, r9
    rcx = v15887;

    // 0x14220290e: shr rcx, 0x3c
    rcx = t81;

    // 0x142202912: mov rdx, r9
    rdx = v15887;

    // 0x142202915: shr rdx, 0x20
    rdx = t82;

    // 0x142202919: shr rdx, cl
    rdx = t83;

    // 0x14220291c: xor r11b, al
    r11 = t84;

    // 0x14220291f: xor rdx, r9
    rdx = t85;

    // 0x142202922: imul rdx, r8
    rdx = t86;

    // 0x142202930: mov r8, r10
    r8 = v15820;

    // 0x142202933: xor r8, rax
    r8 = t87;

    // 0x142202936: imul r8, rax
    r8 = t88;

    // 0x14220293a: mov rcx, r8
    rcx = v15945;

    // 0x14220293d: shr rcx, 0x3c
    rcx = t89;

    // 0x142202941: mov r9, r8
    r9 = v15945;

    // 0x142202944: shr r9, 0x20
    r9 = t90;

    // 0x142202948: shr r9, cl
    r9 = t91;

    // 0x14220294b: xor r9, r8
    r9 = t92;

    // 0x14220294e: imul r9, rax
    r9 = t93;

    // 0x142202952: xor r9, rdx
    r9 = t94;

    // 0x14220295f: xor r8, r9
    r8 = t95;

    // 0x14220296c: mov rsi, r10
    rsi = v15820;

    // 0x14220296f: xor rsi, rax
    rsi = t96;

    // 0x142202972: imul rsi, rax
    rsi = t97;

    // 0x142202976: mov rcx, rsi
    rcx = v16012;

    // 0x142202979: shr rcx, 0x3c
    rcx = t98;

    // 0x14220297d: mov r9, rsi
    r9 = v16012;

    // 0x142202980: shr r9, 0x20
    r9 = t99;

    // 0x142202984: shr r9, cl
    r9 = t100;

    // 0x142202987: xor r9, rsi
    r9 = t101;

    // 0x14220298a: imul r9, rax
    r9 = t102;

    // 0x14220298e: xor r9, rdx
    r9 = t103;

    // 0x14220299b: xor rax, r9
    rax = t104;

    // 0x1422029a8: xor r10, rsi
    r10 = t105;

    // 0x1422029ab: imul r10, rsi
    r10 = t106;

    // 0x1422029af: mov rcx, r10
    rcx = v16077;

    // 0x1422029b2: shr rcx, 0x3c
    rcx = t107;

    // 0x1422029b6: mov r9, r10
    r9 = v16077;

    // 0x1422029b9: shr r9, 0x20
    r9 = t108;

    // 0x1422029bd: shr r9, cl
    r9 = t109;

    // 0x1422029c0: or rax, r8
    rax = t110;

    // 0x1422029c3: xor r9, r10
    r9 = t111;

    // 0x1422029c6: imul r9, rsi
    r9 = t112;

    // 0x1422029ca: xor r9, rdx
    r9 = t113;

    // 0x1422029d7: xor rcx, r9
    rcx = t114;

    // 0x1422029da: or rcx, rax
    rcx = t115;

    // 0x1422029dd: not r11b
    r11 = t116;

    // 0x1422029e0: setne al
    rax = t117;

    // 0x1422029e3: and al, r11b
    rax = t118;

    // 0x1422029e6: xor dil, al
    rdi = t119;

    // 0x1422029e9: and dil, bl
    rdi = t120;

    // 0x1422029ec: or r13, qword ptr [rbp - 0xd8]
    r13 = v15550;

    // 0x1422029f3: or r13, qword ptr [rbp - 0x30]
    r13 = v16172;

    // 0x1422029f7: or r13, qword ptr [rbp - 0x18]
    r13 = v16179;

    // 0x1422029fb: or r13, qword ptr [rbp - 0xa0]
    r13 = v16186;

    // 0x142202a02: or r13, qword ptr [rbp - 0x98]
    r13 = v16193;

    // 0x142202a09: or r13, qword ptr [rbp - 0x90]
    r13 = v16200;

    // 0x142202a10: or r13, qword ptr [rbp - 0x88]
    r13 = v16207;

    // 0x142202a17: or r13, qword ptr [rbp - 0xf8]
    r13 = v16214;

    // 0x142202a1e: xor dil, al
    rdi = t121;

    // 0x142202a21: movzx eax, dil
    rax = t122;

    // 0x142202a2c: or r13, rax
    r13 = t123;

    // 0x142202a2f: or r13, qword ptr [rbp - 0xe8]
    r13 = v16250;

    // 0x142202a36: mov rdx, qword ptr [rbp - 0x198]
    rdx = v2868;

    // 0x142202a4d: mov rax, qword ptr [rbp - 0xe0]
    rax = v15106;

    // 0x142202a54: imul rax, r13
    rax = t124;

    // 0x142202a58: add rbx, rax
    rbx = t125;

    // 0x142202a65: mov r12, qword ptr [rbp - 0x110]
    r12 = v2807;

    // 0x142202a6f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v15077;

    // 0x142202a86: imul rcx, r13
    rcx = t126;

    // 0x142202a9a: add rdx, rcx
    rdx = t127;

    // 0x142202a9d: mov rsi, rdx
    rsi = v16351;

    // 0x142202ae2: mov rax, qword ptr [rbp - 0x48]
    rax = v2856;

    // 0x142202ae6: imul rbx, rax
    rbx = v16290;

    // 0x142202aea: imul rsi, rax
    rsi = v16359;

    // 0x142202aff: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3395;

    // 0x142202b06: mov rax, rdi
    rax = v16441;

    // 0x142202b09: and rax, rsi
    rax = t128;

    // 0x142202b14: lea rcx, [rdx + rdi]
    rcx = t129;

    // 0x142202b18: and rcx, rsi
    rcx = t130;

    // 0x142202b1b: mov rsi, rdi
    rsi = v16441;

    // 0x142202b1e: shr rsi, 0x24
    rsi = t131;

    // 0x142202b29: adc edx, esi
    rdx = t132;

    // 0x142202b2b: shl rdx, 0x24
    rdx = t133;

    // 0x142202b2f: or rdx, rcx
    rdx = t134;

    // 0x142202b3c: mov rsi, rdx
    rsi = v16505;

    // 0x142202b3f: xor rsi, rax
    rsi = t135;

    // 0x142202b42: imul rsi, rax
    rsi = t136;

    // 0x142202b46: mov rcx, rsi
    rcx = v16523;

    // 0x142202b49: shr rcx, 0x3c
    rcx = t137;

    // 0x142202b4d: mov rdi, rsi
    rdi = v16523;

    // 0x142202b50: shr rdi, 0x20
    rdi = t138;

    // 0x142202b54: shr rdi, cl
    rdi = t139;

    // 0x142202b57: xor rdi, rsi
    rdi = t140;

    // 0x142202b5a: imul rdi, rax
    rdi = t141;

    // 0x142202b5e: mov r10, rdi
    r10 = v16559;

    // 0x142202b6b: mov rsi, rdx
    rsi = v16505;

    // 0x142202b6e: xor rsi, rax
    rsi = t142;

    // 0x142202b71: imul rsi, rax
    rsi = t143;

    // 0x142202b75: mov rcx, rsi
    rcx = v16576;

    // 0x142202b78: shr rcx, 0x3c
    rcx = t144;

    // 0x142202b7c: mov r9, rsi
    r9 = v16576;

    // 0x142202b7f: shr r9, 0x20
    r9 = t145;

    // 0x142202b83: shr r9, cl
    r9 = t146;

    // 0x142202b86: xor r9, rsi
    r9 = t147;

    // 0x142202b93: mov rdi, rdx
    rdi = v16505;

    // 0x142202b96: xor rdi, rsi
    rdi = t148;

    // 0x142202b99: imul rdi, rsi
    rdi = t149;

    // 0x142202b9d: mov rcx, rdi
    rcx = v16623;

    // 0x142202ba0: shr rcx, 0x3c
    rcx = t150;

    // 0x142202ba4: mov r8, rdi
    r8 = v16623;

    // 0x142202ba7: shr r8, 0x20
    r8 = t151;

    // 0x142202bab: shr r8, cl
    r8 = t152;

    // 0x142202bae: imul r9, rax
    r9 = t153;

    // 0x142202bb2: xor r8, rdi
    r8 = t154;

    // 0x142202bb5: imul r8, rsi
    r8 = t155;

    // 0x142202bb9: xor r10, r9
    r10 = t156;

    // 0x142202bcd: add r13, r10
    r13 = t157;

    // 0x142202bd0: xor r8, r9
    r8 = t158;

    // 0x142202bdf: xor r14, r8
    r14 = t159;

    // 0x142202be2: setne al
    rax = t160;

    // 0x142202bf6: mov r8, rdx
    r8 = v16505;

    // 0x142202bf9: xor r8, rsi
    r8 = t161;

    // 0x142202bfc: imul r8, rsi
    r8 = t162;

    // 0x142202c00: mov rcx, r8
    rcx = v16742;

    // 0x142202c03: shr rcx, 0x3c
    rcx = t163;

    // 0x142202c07: mov r11, r8
    r11 = v16742;

    // 0x142202c0a: shr r11, 0x20
    r11 = t164;

    // 0x142202c0e: shr r11, cl
    r11 = t165;

    // 0x142202c11: xor r11, r8
    r11 = t166;

    // 0x142202c14: imul r11, rsi
    r11 = t167;

    // 0x142202c18: xor r11, r9
    r11 = t168;

    // 0x142202c27: xor rcx, r11
    rcx = t169;

    // 0x142202c2a: setne al
    rax = t170;

    // 0x142202c36: or rcx, r14
    rcx = t171;

    // 0x142202c39: sete sil
    rsi = t172;

    // 0x142202c47: xor rdx, r8
    rdx = t173;

    // 0x142202c4a: imul rdx, r8
    rdx = t174;

    // 0x142202c4e: mov rcx, rdx
    rcx = v16843;

    // 0x142202c51: shr rcx, 0x3c
    rcx = t175;

    // 0x142202c55: mov r11, rdx
    r11 = v16843;

    // 0x142202c58: shr r11, 0x20
    r11 = t176;

    // 0x142202c5c: shr r11, cl
    r11 = t177;

    // 0x142202c5f: xor r11, rdx
    r11 = t178;

    // 0x142202c62: imul r11, r8
    r11 = t179;

    // 0x142202c66: xor r11, r9
    r11 = t180;

    // 0x142202c78: setne al
    rax = t181;

    // 0x142202c84: sete cl
    rcx = t182;

    // 0x142202c87: and ecx, esi
    rcx = t183;

    // 0x142202c89: mov r14, rcx
    r14 = v16925;

    // 0x142202c9d: mov r9, qword ptr [rbp - 0x108]
    r9 = v3132;

    // 0x142202ca4: mov r8, r9
    r8 = v16947;

    // 0x142202cae: mov rcx, r8
    rcx = v16958;

    // 0x142202cb5: mov rdx, r8
    rdx = v16958;

    // 0x142202cc2: mov r8, r9
    r8 = v16947;

    // 0x142202cc5: mov rax, r9
    rax = v16947;

    // 0x142202cd9: mov rcx, r8
    rcx = v17007;

    // 0x142202ce0: mov r9, r8
    r9 = v17007;

    // 0x142202cf8: mov rsi, rax
    rsi = v16996;

    // 0x142202cfb: mov r10, rax
    r10 = v16996;

    // 0x142202d0f: mov rcx, rsi
    rcx = v17071;

    // 0x142202d16: mov r11, rsi
    r11 = v17071;

    // 0x142202d52: imul r13, r14
    r13 = t184;

    // 0x142202d5f: mov r8, r10
    r8 = v17060;

    // 0x142202d73: mov rcx, r8
    rcx = v17189;

    // 0x142202d7a: mov r11, r8
    r11 = v17189;

    // 0x142202da7: mov r11, rcx
    r11 = v17263;

    // 0x142202daa: mov r8, r10
    r8 = v17060;

    // 0x142202dbe: mov rcx, r8
    rcx = v17278;

    // 0x142202dc5: mov r14, r8
    r14 = v17278;

    // 0x142202dea: mov rcx, r14
    rcx = v17336;

    // 0x142202ded: sub rcx, r13
    rcx = t185;

    // 0x142202dfa: add rdi, rcx
    rdi = t186;

    // 0x142202e07: mov rax, qword ptr [rbp - 0x20]
    rax = v8619;

    // 0x142202e0b: xor rax, rsi
    rax = v17374;

    // 0x142202e12: mov rcx, rax
    rcx = v17385;

    // 0x142202e19: mov r8, rax
    r8 = v17385;

    // 0x142202e23: mov r10, r8
    r10 = v17407;

    // 0x142202e34: mov r14, qword ptr [rbp - 0x180]
    r14 = v5193;

    // 0x142202e3b: xor r14, r8
    r14 = v17420;

    // 0x142202e42: mov rcx, r14
    rcx = v17431;

    // 0x142202e49: mov r9, r14
    r9 = v17431;

    // 0x142202e53: add rdi, r13
    rdi = v17158;

    // 0x142202e67: mov rdx, r12
    rdx = v16300;

    // 0x142202e89: xor r15, rsi
    r15 = v17522;

    // 0x142202e90: mov rcx, r15
    rcx = v17531;

    // 0x142202e97: mov r8, r15
    r8 = v17531;

    // 0x142202ec0: mov r10, qword ptr [rbp - 0x48]
    r10 = v2856;

    // 0x142202f2f: mov r9, r8
    r9 = v17719;

    // 0x142202f39: mov r8d, dword ptr [rbp - 0x68]
    r8 = t59;

    // 0x142202f3d: and r8d, r10d
    r8 = t187;

    // 0x142202f51: mov rsi, r12
    rsi = v17715;

    // 0x142202f54: xor rsi, rax
    rsi = v17746;

    // 0x142202f5b: mov rcx, rsi
    rcx = v17768;

    // 0x142202f62: mov rbx, rsi
    rbx = v17768;

    // 0x142202f6c: and r8d, dword ptr [rbp - 0x38]
    r8 = t188;

    // 0x142202f70: mov r10d, r8d
    r10 = t188;

    // 0x142202f88: mov r8, r12
    r8 = v17715;

    // 0x142202f8b: xor r8, rax
    r8 = v17825;

    // 0x142202f92: mov rcx, r8
    rcx = v17836;

    // 0x142202f99: mov rsi, r8
    rsi = v17836;

    // 0x142202faa: mov rax, qword ptr [rbp - 0x48]
    rax = v2856;

    // 0x142202fbc: sub rdx, rdi
    rdx = t189;

    // 0x142202fc6: imul rdx, rcx
    rdx = v17889;

    // 0x142202fca: mov rcx, qword ptr [rbp - 0x180]
    rcx = v17560;

    // 0x142202fd4: sub r9, rdi
    r9 = t190;

    // 0x142202fd7: sub r9, rdx
    r9 = t191;

    // 0x142202fe4: add r8, r9
    r8 = t192;

    // 0x142202fe7: mov r12, qword ptr [rbp - 0x58]
    r12 = v12047;

    // 0x142202ff4: imul r8, rcx
    r8 = v17942;

    // 0x14220300d: and ecx, r10d
    rcx = t193;

    // 0x142203017: or rcx, qword ptr [rbp - 0x28]
    rcx = v18014;

    // 0x14220301b: mov r10, rcx
    r10 = v18032;

    // 0x142203048: mov r13, qword ptr [rbp - 0x90]
    r13 = v17715;

    // 0x14220304f: mov r14, r13
    r14 = v18077;

    // 0x142203052: xor r14, rbx
    r14 = v18075;

    // 0x142203059: mov rcx, r14
    rcx = v18088;

    // 0x142203060: mov r15, r14
    r15 = v18088;

    // 0x142203096: mov r14, r13
    r14 = v18077;

    // 0x142203099: xor r14, rbx
    r14 = v18151;

    // 0x1422030a0: mov rcx, r14
    rcx = v18162;

    // 0x1422030a7: mov r15, r14
    r15 = v18162;

    // 0x1422030ae: shr r15, cl
    r15 = v18177;

    // 0x1422030d5: and r12d, dword ptr [rbp - 0x98]
    r12 = t194;

    // 0x1422030df: or r12d, ecx
    r12 = t194;

    // 0x1422030e2: sub r9, r8
    r9 = t195;

    // 0x1422030ef: add rcx, r9
    rcx = t196;

    // 0x1422030f2: add rdi, qword ptr [rbp - 0x2e0]
    rdi = t197;

    // 0x1422030f9: add rdi, rdx
    rdi = t198;

    // 0x1422030fc: add rdi, r8
    rdi = t199;

    // 0x142203109: add rax, rdi
    rax = t200;

    // 0x14220310c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2856;

    // 0x142203110: and r12d, ebx
    r12 = t201;

    // 0x142203113: mov rdx, r12
    rdx = v18313;

    // 0x142203116: mov r13, r12
    r13 = v18313;

    // 0x14220311d: or rdx, r10
    rdx = t202;

    // 0x142203124: imul rcx, rdx
    rcx = t203;

    // 0x142203128: add rax, rcx
    rax = t204;

    // 0x142203132: mov r10, qword ptr [rbp - 0x30]
    r10 = v16907;

    // 0x142203136: or r10, qword ptr [rbp - 0x1f8]
    r10 = t205;

    // 0x14220313d: mov rax, qword ptr [rbp - 0x200]
    rax = v16718;

    // 0x142203144: or rax, qword ptr [rbp - 0xa0]
    rax = v18385;

    // 0x14220314b: or r10, rax
    r10 = t206;

    // 0x14220315c: mov rsi, qword ptr [rbp - 0x268]
    rsi = v3278;

    // 0x142203163: mov rdx, rsi
    rdx = v18414;

    // 0x142203166: imul rdx, rax
    rdx = t207;

    // 0x142203182: add rcx, rdx
    rcx = t208;

    // 0x142203185: imul rcx, r10
    rcx = t209;

    // 0x14220318c: imul rax, rsi
    rax = t210;

    // 0x142203190: mov r11, rsi
    r11 = v18414;

    // 0x142203193: sub rax, rcx
    rax = t211;

    // 0x142203196: imul rax, qword ptr [rbp - 0x40]
    rax = v18468;

    // 0x14220319b: add rax, rcx
    rax = t212;

    // 0x14220319e: mov r12, qword ptr [rbp - 0x60]
    r12 = v12196;

    // 0x1422031a2: lea esi, [r12 + 0xfffe]
    rsi = t213;

    // 0x1422031af: and esi, ecx
    rsi = t214;

    // 0x1422031bb: imul rcx, r11
    rcx = t215;

    // 0x1422031bf: add rcx, rax
    rcx = t216;

    // 0x1422031c2: mov r8d, esi
    r8 = t214;

    // 0x1422031c5: shr r8d, 1
    r8 = t217;

    // 0x1422031ce: mov r14d, dword ptr [rbp - 0x218]
    r14 = t63;

    // 0x1422031d5: adc r14w, 0
    r14 = t218;

    // 0x1422031da: mov edi, r14d
    rdi = t219;

    // 0x1422031dd: shl edi, 0x11
    rdi = t220;

    // 0x1422031e0: or edi, r8d
    rdi = t221;

    // 0x1422031e8: mov r8d, edi
    r8 = t221;

    // 0x1422031eb: or r8d, esi
    r8 = t222;

    // 0x1422031ee: mov r9d, edi
    r9 = t221;

    // 0x1422031f1: add edi, esi
    rdi = t223;

    // 0x1422031f3: mov r10d, edi
    r10 = t223;

    // 0x1422031f6: sub edi, r8d
    rdi = t224;

    // 0x1422031fe: and r9d, esi
    r9 = t225;

    // 0x142203201: and r10d, esi
    r10 = t226;

    // 0x142203204: and edi, esi
    rdi = t227;

    // 0x14220320b: seta sil
    rsi = t228;

    // 0x142203215: seta r8b
    r8 = t229;

    // 0x142203219: mov r9d, esi
    r9 = t230;

    // 0x14220321c: sub r9d, r8d
    r9 = t231;

    // 0x14220321f: mov r10, r9
    r10 = v18662;

    // 0x142203222: shl r10, 0x19
    r10 = t232;

    // 0x142203226: or rdi, r10
    rdi = t233;

    // 0x142203229: mov r10d, r14d
    r10 = t234;

    // 0x14220322c: shr r10d, 8
    r10 = t235;

    // 0x142203230: and r10d, 0x3f
    r10 = t236;

    // 0x142203234: add esi, r10d
    rsi = t237;

    // 0x142203237: mov r15d, r10d
    r15 = t236;

    // 0x142203240: seta r10b
    r10 = t238;

    // 0x142203247: mov r14d, r8d
    r14 = t239;

    // 0x14220324a: add r14d, r15d
    r14 = t240;

    // 0x14220324d: sete r9b
    r9 = t241;

    // 0x142203251: and r9d, r8d
    r9 = t242;

    // 0x142203254: or r9d, r10d
    r9 = t243;

    // 0x14220325a: sbb r9w, 0
    r9 = t244;

    // 0x14220325f: neg r9d
    r9 = t245;

    // 0x142203262: shl r9, 0x32
    r9 = t246;

    // 0x142203270: and rdi, rsi
    rdi = t247;

    // 0x142203273: sub rdx, rax
    rdx = t248;

    // 0x142203276: add rdi, rdx
    rdi = t249;

    // 0x142203279: add rdi, r9
    rdi = t250;

    // 0x142203286: imul rsi, r12
    rsi = t251;

    // 0x14220328a: add rsi, rdx
    rsi = t252;

    // 0x14220328d: imul rdi, qword ptr [rbp - 0x18]
    rdi = v18827;

    // 0x142203292: sub rsi, rdi
    rsi = t253;

    // 0x142203295: mov rdx, r13
    rdx = v18322;

    // 0x142203298: or rdx, qword ptr [rbp - 0x28]
    rdx = v18861;

    // 0x14220329c: imul rdx, rsi
    rdx = t254;

    // 0x1422032aa: imul rsi, r11
    rsi = t255;

    // 0x1422032ae: sub rsi, rax
    rsi = t256;

    // 0x1422032b1: add rcx, rdi
    rcx = t257;

    // 0x1422032b4: sub rsi, rdi
    rsi = t258;

    // 0x1422032b7: add rcx, rdx
    rcx = t259;

    // 0x1422032ba: sub rsi, rdx
    rsi = t260;

    // 0x1422032bd: imul rsi, qword ptr [rbp - 0x120]
    rsi = t261;

    // 0x1422032c5: add rsi, rcx
    rsi = t262;

    // 0x1422032cf: mov r11, qword ptr [rbp - 0x110]
    r11 = v2807;

    // 0x1422032dc: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3304;

    // 0x1422032ef: sbb rbx, qword ptr [rbp - 0xa8]
    rbx = v18975;

    // 0x1422032f6: mov rax, qword ptr [rbp - 0x148]
    rax = v10228;

    // 0x142203303: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10377;

    // 0x14220331e: mov rdx, rax
    rdx = v19025;

    // 0x142203321: xor rdx, r9
    rdx = v19027;

    // 0x142203328: mov rcx, rdx
    rcx = v19038;

    // 0x14220332f: mov r8, rdx
    r8 = v19038;

    // 0x142203346: mov r14, rax
    r14 = v19025;

    // 0x142203349: xor r14, r10
    r14 = v19074;

    // 0x142203350: mov rcx, r14
    rcx = v19085;

    // 0x142203357: mov rdx, r14
    rdx = v19085;

    // 0x142203379: mov r10, rax
    r10 = v19025;

    // 0x14220337c: xor r10, r9
    r10 = v19136;

    // 0x142203383: mov rcx, r10
    rcx = v19147;

    // 0x14220338a: mov r14, r10
    r14 = v19147;

    // 0x1422033b8: or r8, rcx
    r8 = v19178;

    // 0x1422033c5: xor rax, r9
    rax = v19219;

    // 0x1422033cc: mov rcx, rax
    rcx = v19228;

    // 0x1422033d3: mov r10, rax
    r10 = v19228;

    // 0x1422033f4: or rax, r8
    rax = v19212;

    // 0x1422033fa: mov rcx, qword ptr [rbp - 0x378]
    rcx = v8398;

    // 0x14220340a: mov rdx, qword ptr [rbp - 0x370]
    rdx = v8575;

    // 0x142203426: mov r9, rdx
    r9 = v19333;

    // 0x142203429: xor r9, r8
    r9 = v19335;

    // 0x142203430: mov rcx, r9
    rcx = v19346;

    // 0x142203437: mov r10, r9
    r10 = v19346;

    // 0x142203452: mov r14, rdx
    r14 = v19333;

    // 0x142203455: xor r14, r9
    r14 = v19386;

    // 0x14220345c: mov rcx, r14
    rcx = v19397;

    // 0x142203463: mov r8, r14
    r8 = v19397;

    // 0x14220348e: mov r14, rdx
    r14 = v19333;

    // 0x142203491: xor r14, r10
    r14 = v19453;

    // 0x142203498: mov rcx, r14
    rcx = v19464;

    // 0x14220349f: mov r15, r14
    r15 = v19464;

    // 0x1422034ca: xor rdx, r14
    rdx = v19520;

    // 0x1422034d1: mov rcx, rdx
    rcx = v19529;

    // 0x1422034d8: mov r15, rdx
    r15 = v19529;

    // 0x1422034e2: or r10, r9
    r10 = v19446;

    // 0x142203500: or rcx, r10
    rcx = v19558;

    // 0x14220350e: mov rax, qword ptr [rbp - 0x190]
    rax = v6536;

    // 0x14220351b: mov rcx, qword ptr [rbp - 0x188]
    rcx = v6687;

    // 0x142203536: mov r10, rax
    r10 = v19673;

    // 0x142203539: xor r10, r9
    r10 = v19675;

    // 0x142203540: mov rcx, r10
    rcx = v19686;

    // 0x142203547: mov rdx, r10
    rdx = v19686;

    // 0x14220355e: mov r15, rax
    r15 = v19673;

    // 0x142203561: xor r15, r14
    r15 = v19722;

    // 0x142203568: mov rcx, r15
    rcx = v19733;

    // 0x14220356f: mov r10, r15
    r10 = v19733;

    // 0x142203576: shr r10, cl
    r10 = v19748;

    // 0x142203591: mov r14, rax
    r14 = v19673;

    // 0x142203594: xor r14, r9
    r14 = v19784;

    // 0x14220359b: mov rcx, r14
    rcx = v19795;

    // 0x1422035a2: mov r15, r14
    r15 = v19795;

    // 0x1422035d0: or r9, rcx
    r9 = v19826;

    // 0x1422035dd: xor rax, r10
    rax = v19867;

    // 0x1422035e4: mov rcx, rax
    rcx = v19876;

    // 0x1422035eb: mov r14, rax
    r14 = v19876;

    // 0x14220360e: or rax, r9
    rax = v19860;

    // 0x142203625: mov rsi, qword ptr [rbp - 0x3a0]
    rsi = v3994;

    // 0x14220362c: mov r10, rsi
    r10 = v19959;

    // 0x14220362f: xor r10, r9
    r10 = v19957;

    // 0x142203636: mov rcx, r10
    rcx = v19970;

    // 0x14220363d: mov rax, r10
    rax = v19970;

    // 0x14220365d: mov r10, rsi
    r10 = v19959;

    // 0x142203660: xor r10, rdx
    r10 = v20025;

    // 0x142203667: mov rcx, r10
    rcx = v20036;

    // 0x14220366e: mov r9, r10
    r9 = v20036;

    // 0x14220368c: mov r14, rsi
    r14 = v19959;

    // 0x14220368f: xor r14, r10
    r14 = v20083;

    // 0x142203696: mov rcx, r14
    rcx = v20094;

    // 0x14220369d: mov rdx, r14
    rdx = v20094;

    // 0x1422036c8: xor rsi, r9
    rsi = v20150;

    // 0x1422036cf: mov rcx, rsi
    rcx = v20159;

    // 0x1422036d6: mov r10, rsi
    r10 = v20159;

    // 0x1422036dd: shr r10, cl
    r10 = v20174;

    // 0x1422036ed: or rcx, r15
    rcx = v20125;

    // 0x142203709: or rax, rcx
    rax = v20197;

    // 0x14220375c: mov rax, rcx
    rax = v20325;

    // 0x14220377a: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3304;

    // 0x142203781: sub rax, r11
    rax = v20336;

    // 0x142203784: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3291;

    // 0x14220378b: sbb r10, r13
    r10 = v20359;

    // 0x142203792: imul r10, r12
    r10 = v20379;

    // 0x142203796: imul rax, r12
    rax = v20369;

    // 0x14220379a: add r11, rax
    r11 = v20402;

    // 0x14220379d: adc r13, r10
    r13 = v20398;

    // 0x1422037a0: mov r14, qword ptr [rbp - 0x20]
    r14 = v18956;

    // 0x1422037b8: mov r10, rbx
    r10 = v20443;

    // 0x1422037c4: mov r9, qword ptr [rbp - 0x48]
    r9 = v2856;

    // 0x1422037fc: imul r10, rax
    r10 = v20472;

    // 0x142203800: imul r14, rax
    r14 = v20462;

    // 0x14220380a: mov rax, qword ptr [rbp - 0x128]
    rax = v15537;

    // 0x142203814: or eax, dword ptr [rbp - 0x68]
    rax = t188;

    // 0x142203817: mov rsi, rax
    rsi = v20585;

    // 0x142203831: and esi, eax
    rsi = t263;

    // 0x142203833: and eax, dword ptr [rbp - 0x98]
    rax = t264;

    // 0x14220384b: or edx, eax
    rdx = t264;

    // 0x14220384d: and edx, r9d
    rdx = t265;

    // 0x142203850: or edx, esi
    rdx = t266;

    // 0x142203852: mov rsi, rdx
    rsi = v20681;

    // 0x14220386d: mov rax, rcx
    rax = v20325;

    // 0x142203892: imul r8, rsi
    r8 = t267;

    // 0x142203896: imul rax, rsi
    rax = t268;

    // 0x14220389a: add rax, r11
    rax = t269;

    // 0x1422038a4: adc r8, r13
    r8 = t270;

    // 0x1422038ab: mov rcx, qword ptr [rbp - 0x238]
    rcx = v15157;

    // 0x1422038b2: mov rax, qword ptr [rbp - 0x108]
    rax = v3132;

    // 0x1422038ce: mov r8, rcx
    r8 = v20814;

    // 0x1422038db: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3167;

    // 0x1422038e7: mov r9, rdi
    r9 = v20876;

    // 0x142203925: mov rdx, qword ptr [rbp - 0x3c0]
    rdx = v3317;

    // 0x14220392c: sub rax, rdx
    rax = t271;

    // 0x14220392f: add rax, rsi
    rax = v20984;

    // 0x142203944: mov r11, qword ptr [rbp - 0x18]
    r11 = v17954;

    // 0x142203948: imul rax, r11
    rax = v20992;

    // 0x14220394c: sub rcx, rdx
    rcx = t272;

    // 0x14220394f: imul rsi, rdx
    rsi = t273;

    // 0x142203953: add rdx, rax
    rdx = t274;

    // 0x142203956: sub rcx, rax
    rcx = t275;

    // 0x142203959: sub rsi, rax
    rsi = t276;

    // 0x14220395c: mov r13, qword ptr [rbp - 0x58]
    r13 = v18313;

    // 0x142203960: imul rcx, r13
    rcx = t277;

    // 0x142203964: add rdx, rcx
    rdx = t278;

    // 0x142203967: sub rsi, rcx
    rsi = t279;

    // 0x14220396a: mov r8, qword ptr [rbp - 0x88]
    r8 = v18032;

    // 0x142203971: imul rsi, r8
    rsi = t280;

    // 0x142203975: add rsi, rdx
    rsi = t281;

    // 0x14220397f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2807;

    // 0x14220398d: mov rdx, qword ptr [rbp - 0x3c8]
    rdx = v3330;

    // 0x142203994: add eax, edx
    rax = t282;

    // 0x142203996: add eax, 0xa7a05f39
    rax = t283;

    // 0x1422039a5: imul rcx, rax
    rcx = t284;

    // 0x1422039b3: imul rdi, rax
    rdi = t285;

    // 0x1422039b7: add rdi, rdx
    rdi = t286;

    // 0x1422039c4: mov r9, qword ptr [rbp - 0x3d8]
    r9 = v2826;

    // 0x1422039cb: or rax, r9
    rax = v21161;

    // 0x1422039ce: or rax, r11
    rax = v21008;

    // 0x1422039d1: or rax, r8
    rax = t287;

    // 0x1422039d4: or rax, r13
    rax = t288;

    // 0x1422039d7: imul rdi, rax
    rdi = t289;

    // 0x1422039db: add rdi, rcx
    rdi = t290;

    // 0x1422039ec: imul rcx, rax
    rcx = t291;

    // 0x1422039fa: add rdx, rcx
    rdx = t292;

    // 0x1422039fd: imul rdx, qword ptr [rbp - 0x3d0]
    rdx = t293;

    // 0x142203a09: mov r11, qword ptr [rbp - 0x90]
    r11 = v17715;

    // 0x142203a39: mov rdx, r11
    rdx = v21245;

    // 0x142203a45: mov rdi, r11
    rdi = v21245;

    // 0x142203a7c: mov r10, r11
    r10 = v21245;

    // 0x142203a83: mov r15, r11
    r15 = v21245;

    // 0x142203aa2: and r12d, ebx
    r12 = 0x0;

    // 0x142203ad9: mov rdx, qword ptr [rbp - 0x3a8]
    rdx = v5543;

    // 0x142203ae0: or rdx, qword ptr [rbp - 0x3b8]
    rdx = v5320;

    // 0x142203ae7: or rdx, qword ptr [rbp - 0x3b0]
    rdx = v5438;

    // 0x142203aee: or rdx, qword ptr [rbp - 0x348]
    rdx = v11961;

    // 0x142203af5: mov rsi, qword ptr [rbp - 0x360]
    rsi = v11676;

    // 0x142203afc: or rsi, qword ptr [rbp - 0x368]
    rsi = v11567;

    // 0x142203b03: or rsi, rdx
    rsi = v21594;

    // 0x142203b06: mov rdx, qword ptr [rbp - 0x358]
    rdx = v11776;

    // 0x142203b0d: or rdx, qword ptr [rbp - 0x388]
    rdx = v8770;

    // 0x142203b14: or rdx, rsi
    rdx = v21610;

    // 0x142203b17: mov rdi, qword ptr [rbp - 0x3e0]
    rdi = v3369;

    // 0x142203b1e: sub rdi, rcx
    rdi = t294;

    // 0x142203b21: or rdx, qword ptr [rbp - 0x350]
    rdx = v11872;

    // 0x142203b2b: mov rsi, r9
    rsi = v21161;

    // 0x142203b35: or rdx, qword ptr [rbp - 0x120]
    rdx = v18014;

    // 0x142203b3c: or rdx, qword ptr [rbp - 0x28]
    rdx = v21663;

    // 0x142203b40: or rdx, r13
    rdx = t295;

    // 0x142203b43: imul rdx, rdi
    rdx = t296;

    // 0x142203b47: add rdx, rcx
    rdx = t297;

    // 0x142203b4e: mov rdx, qword ptr [rbp - 0x220]
    rdx = v17245;

    // 0x142203b68: mov r8, qword ptr [rbp - 0x240]
    r8 = v15827;

    // 0x142203b77: and ecx, dword ptr [rbp - 0x198]
    rcx = t298;

    // 0x142203b7d: mov r10, qword ptr [rbp - 0x40]
    r10 = v17897;

    // 0x142203b81: or rcx, r10
    rcx = t299;

    // 0x142203b88: mov rsi, qword ptr [rbp - 0x3f8]
    rsi = v3044;

    // 0x142203b8f: mov rdi, qword ptr [rbp - 0x3e8]
    rdi = v3382;

    // 0x142203b96: lea r9, [rsi + rdi]
    r9 = v21777;

    // 0x142203b9a: imul r9, rcx
    r9 = t300;

    // 0x142203ba2: sub rcx, r9
    rcx = t301;

    // 0x142203ba5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v17954;

    // 0x142203ba9: imul rcx, rbx
    rcx = v21789;

    // 0x142203bbe: sub r8, r9
    r8 = t302;

    // 0x142203bc1: sub r8, rcx
    r8 = t303;

    // 0x142203bc4: imul r8, r13
    r8 = t304;

    // 0x142203bcc: add rdi, rsi
    rdi = v21777;

    // 0x142203bcf: sub rdi, r9
    rdi = t305;

    // 0x142203bd2: sub rdi, rcx
    rdi = t306;

    // 0x142203bd5: sub rdi, r8
    rdi = t307;

    // 0x142203bd8: imul rdi, qword ptr [rbp - 0x88]
    rdi = t308;

    // 0x142203be0: add r9, qword ptr [rbp - 0x160]
    r9 = t309;

    // 0x142203be7: add r9, rcx
    r9 = t310;

    // 0x142203bea: add r9, r8
    r9 = t311;

    // 0x142203bed: add r9, rdi
    r9 = t312;

    // 0x142203c01: imul rcx, rax
    rcx = t313;

    // 0x142203c0f: add rax, rcx
    rax = t314;

    // 0x142203c12: mov r8, rax
    r8 = v21928;

    // 0x142203c15: mov rax, r10
    rax = v21757;

    // 0x142203c18: mov rdx, qword ptr [rbp - 0x3f0]
    rdx = v3408;

    // 0x142203c1f: imul rax, rdx
    rax = v21940;

    // 0x142203c2d: imul rcx, rax
    rcx = t315;

    // 0x142203c3b: imul rdi, rax
    rdi = t316;

    // 0x142203c3f: add rcx, rdx
    rcx = t317;

    // 0x142203c42: mov rax, qword ptr [rbp - 0x418]
    rax = v2903;

    // 0x142203c50: sub rax, rdx
    rax = t318;

    // 0x142203c53: mov rdx, rdi
    rdx = v21954;

    // 0x142203c56: add rax, rdi
    rax = t319;

    // 0x142203c59: imul rax, rbx
    rax = v21986;

    // 0x142203c5d: add rcx, rax
    rcx = t320;

    // 0x142203c60: sub rdx, rax
    rdx = t321;

    // 0x142203c63: mov r9, qword ptr [rbp - 0x38]
    r9 = v18335;

    // 0x142203c67: imul rdx, r9
    rdx = t322;

    // 0x142203c6b: add rdx, rcx
    rdx = t323;

    // 0x142203c75: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3395;

    // 0x142203c7c: imul r8, rdx
    r8 = t324;

    // 0x142203c87: mov rcx, qword ptr [rbp - 0x408]
    rcx = v3421;

    // 0x142203c8e: sub rdx, rcx
    rdx = t325;

    // 0x142203c91: imul rdx, qword ptr [rbp - 0x30]
    rdx = t326;

    // 0x142203ca0: imul rax, rcx
    rax = t327;

    // 0x142203ca4: sub rax, rdx
    rax = t328;

    // 0x142203ca7: imul rax, r10
    rax = v22076;

    // 0x142203cab: add rax, rdx
    rax = t329;

    // 0x142203cae: add rcx, rax
    rcx = t330;

    // 0x142203cb1: neg rax
    rax = t331;

    // 0x142203cb4: mov rdx, r9
    rdx = v22014;

    // 0x142203cb7: or rdx, rbx
    rdx = t332;

    // 0x142203cba: imul rdx, rax
    rdx = t333;

    // 0x142203cbe: add rdx, rcx
    rdx = t334;

    // 0x142203cc5: mov rax, r10
    rax = v21757;

    // 0x142203cc8: mov rdx, qword ptr [rbp - 0x410]
    rdx = v3434;

    // 0x142203ccf: imul rax, rdx
    rax = v22146;

    // 0x142203cdd: imul rcx, rax
    rcx = t335;

    // 0x142203ceb: imul rsi, rax
    rsi = t336;

    // 0x142203cef: add rcx, rdx
    rcx = t337;

    // 0x142203cf2: mov rax, rsi
    rax = v22160;

    // 0x142203cf5: sub rax, rdx
    rax = t338;

    // 0x142203cf8: add rax, r11
    rax = v22174;

    // 0x142203cfb: imul rax, rbx
    rax = v22182;

    // 0x142203cff: add rcx, rax
    rcx = t339;

    // 0x142203d02: sub rsi, rax
    rsi = t340;

    // 0x142203d05: imul rsi, r9
    rsi = t341;

    // 0x142203d09: add rsi, rcx
    rsi = t342;

    // 0x142203d13: mov rax, qword ptr [rbp - 0x2c0]
    rax = v3460;

    // 0x142203d29: sbb rax, qword ptr [rbp - 0x2c8]
    rax = v22254;

    // 0x142203d37: mov rax, qword ptr [rbp - 0x170]
    rax = v10938;

    // 0x142203d44: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11100;

    // 0x142203d5f: mov rsi, rax
    rsi = v22315;

    // 0x142203d62: xor rsi, rdx
    rsi = v22317;

    // 0x142203d69: mov rcx, rsi
    rcx = v22328;

    // 0x142203d70: mov rdi, rsi
    rdi = v22328;

    // 0x142203d8b: mov r11, rax
    r11 = v22315;

    // 0x142203d8e: xor r11, rsi
    r11 = v22368;

    // 0x142203d95: mov rcx, r11
    rcx = v22379;

    // 0x142203d9c: mov rdx, r11
    rdx = v22379;

    // 0x142203dc7: mov r11, rax
    r11 = v22315;

    // 0x142203dca: xor r11, rdi
    r11 = v22435;

    // 0x142203dd1: mov rcx, r11
    rcx = v22446;

    // 0x142203dd8: mov rbx, r11
    rbx = v22446;

    // 0x142203e03: xor rax, r11
    rax = v22502;

    // 0x142203e0a: mov rcx, rax
    rcx = v22511;

    // 0x142203e11: mov rbx, rax
    rbx = v22511;

    // 0x142203e1b: or rdi, rsi
    rdi = v22428;

    // 0x142203e35: or rax, rdi
    rax = v22540;

    // 0x142203e45: mov r9, qword ptr [rbp - 0x248]
    r9 = v14054;

    // 0x142203e4c: mov rdi, r9
    rdi = v22585;

    // 0x142203e4f: xor rdi, rsi
    rdi = v22583;

    // 0x142203e56: mov rcx, rdi
    rcx = v22596;

    // 0x142203e5d: mov rdx, rdi
    rdx = v22596;

    // 0x142203e78: mov rdi, r9
    rdi = v22585;

    // 0x142203e7b: xor rdi, rsi
    rdi = v22636;

    // 0x142203e82: mov rcx, rdi
    rcx = v22647;

    // 0x142203e89: mov r14, rdi
    r14 = v22647;

    // 0x142203ea7: mov rdi, r9
    rdi = v22585;

    // 0x142203eaa: xor rdi, rsi
    rdi = v22694;

    // 0x142203eb1: mov rcx, rdi
    rcx = v22705;

    // 0x142203eb8: mov r11, rdi
    r11 = v22705;

    // 0x142203ed9: xor r9, r14
    r9 = v22743;

    // 0x142203edc: imul r9, r14
    r9 = 0x936d940ede959591;

    // 0x142203ee0: mov rcx, r9
    rcx = v22752;

    // 0x142203ee7: mov r15, r9
    r15 = v22752;

    // 0x142203f08: or rcx, rbx
    rcx = v22736;

    // 0x142203f26: or rdx, rcx
    rdx = v22808;

    // 0x142203f5e: mov r14, rdx
    r14 = v22923;

    // 0x142203f61: xor r14, rbx
    r14 = v22925;

    // 0x142203f68: mov rcx, r14
    rcx = v22936;

    // 0x142203f6f: mov r11, r14
    r11 = v22936;

    // 0x142203f83: mov r15, rdx
    r15 = v22923;

    // 0x142203f86: xor r15, rax
    r15 = v22965;

    // 0x142203f8d: mov rcx, r15
    rcx = v22976;

    // 0x142203f94: mov rsi, r15
    rsi = v22976;

    // 0x142203fc6: mov r14, rdx
    r14 = v22923;

    // 0x142203fc9: xor r14, r11
    r14 = v23043;

    // 0x142203fd0: mov rcx, r14
    rcx = v23054;

    // 0x142203fd7: mov r15, r14
    r15 = v23054;

    // 0x142203ff8: or r11, rbx
    r11 = v23036;

    // 0x142204005: xor rdx, rbx
    rdx = v23117;

    // 0x14220400c: mov rcx, rdx
    rcx = v23126;

    // 0x142204013: mov r14, rdx
    r14 = v23126;

    // 0x142204036: or rcx, r11
    rcx = v23110;

    // 0x142204048: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4128;

    // 0x142204055: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v4334;

    // 0x142204067: mov rbx, rdx
    rbx = v23262;

    // 0x14220406a: xor rbx, rax
    rbx = v22965;

    // 0x142204071: mov rcx, rbx
    rcx = v23273;

    // 0x142204078: mov r11, rbx
    r11 = v23273;

    // 0x14220408c: mov r15, rdx
    r15 = v23262;

    // 0x14220408f: xor r15, r14
    r15 = v23302;

    // 0x142204092: imul r15, r14
    r15 = 0xbab4c53bd3d3f249;

    // 0x142204096: mov rcx, r15
    rcx = v23313;

    // 0x14220409d: mov rsi, r15
    rsi = v23313;

    // 0x1422040cf: mov r11, rdx
    r11 = v23262;

    // 0x1422040d2: xor r11, rax
    r11 = v23380;

    // 0x1422040d9: mov rcx, r11
    rcx = v23391;

    // 0x1422040e0: mov r14, r11
    r14 = v23391;

    // 0x1422040f1: xor r14, rsi
    r14 = 0x7d815333a437fc0c;

    // 0x142204101: or rax, rbx
    rax = v23373;

    // 0x14220410e: xor rdx, r11
    rdx = v23454;

    // 0x142204115: mov rcx, rdx
    rcx = v23463;

    // 0x14220411c: mov rbx, rdx
    rbx = v23463;

    // 0x14220413f: or rcx, rax
    rcx = v23447;

    // 0x14220414c: mov rax, qword ptr [rbp - 0x398]
    rax = v10592;

    // 0x14220415c: mov rcx, qword ptr [rbp - 0x390]
    rcx = v10748;

    // 0x14220416a: shl edx, 0x18
    rdx = 0x1000000;

    // 0x14220416d: movzx eax, al
    rax = 0x0;

    // 0x14220417a: mov rbx, rax
    rbx = v23591;

    // 0x14220417d: xor rbx, rsi
    rbx = v23593;

    // 0x142204184: mov rcx, rbx
    rcx = v23604;

    // 0x14220418b: mov r11, rbx
    r11 = v23604;

    // 0x142204195: sub edi, edx
    rdi = 0xffffffff;

    // 0x14220419a: imul r11, rsi
    r11 = 0x553d8c6fbb5a84e2;

    // 0x14220419e: movabs rsi, 0x1d2e89a91c922e2f
    rsi = 0x1d2e89a91c922e2f;

    // 0x1422041a8: mov rbx, rax
    rbx = v23591;

    // 0x1422041ab: xor rbx, rsi
    rbx = v23652;

    // 0x1422041ae: imul rbx, rsi
    rbx = 0x708395a0fdf0eca1;

    // 0x1422041b2: mov rcx, rbx
    rcx = v23663;

    // 0x1422041b5: shr rcx, 0x3c
    rcx = 0x7;

    // 0x14049b1b6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x14049b1bb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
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
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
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
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x14049b1c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fbc4d6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2c;
    *(uint8_t*)0x7fff001fee46 = 0xbb;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0xdd;
    *(uint8_t*)0x7fff001fee43 = 0x8c;
    *(uint8_t*)0x7fff001fee42 = 0xb3;
    *(uint8_t*)0x7fff001fee41 = 0xa4;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fbc4e7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0x41;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0x3d;
    *(uint8_t*)0x7fff001fefdb = 0x17;
    *(uint8_t*)0x7fff001fefda = 0x41;
    *(uint8_t*)0x7fff001fefd9 = 0x26;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142200440: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142200456: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v2794;

    // 0x142200471: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6f6dc414affe5855;

    // 0x142200478: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v2826;

    // 0x14220048c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6f6dc414affe5856;

    // 0x1422004ad: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xfb;
    *(uint8_t*)0x7fff001fed26 = 0x41;
    *(uint8_t*)0x7fff001fed25 = 0xd3;
    *(uint8_t*)0x7fff001fed24 = 0x3d;
    *(uint8_t*)0x7fff001fed23 = 0x17;
    *(uint8_t*)0x7fff001fed22 = 0x41;
    *(uint8_t*)0x7fff001fed21 = 0x26;
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x1422004b4: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x31;
    *(uint8_t*)0x7fff001fe9ee = 0x90;
    *(uint8_t*)0x7fff001fe9ed = 0xf5;
    *(uint8_t*)0x7fff001fe9ec = 0xc5;
    *(uint8_t*)0x7fff001fe9eb = 0x17;
    *(uint8_t*)0x7fff001fe9ea = 0x39;
    *(uint8_t*)0x7fff001fe9e9 = 0xab;
    *(uint64_t*)0x7fff001fe9e8 = v2872;

    // 0x1422004cb: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v2903;

    // 0x142200519: mov qword ptr [rbp - 0x198], r11
    *(uint64_t*)0x7fff001fec98 = v2868;

    // 0x142200545: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0xef;
    *(uint8_t*)0x7fff001feb66 = 0xa5;
    *(uint8_t*)0x7fff001feb65 = 0x6e;
    *(uint8_t*)0x7fff001feb64 = 0x27;
    *(uint8_t*)0x7fff001feb63 = 0xc7;
    *(uint8_t*)0x7fff001feb62 = 0xc0;
    *(uint8_t*)0x7fff001feb61 = 0x8;
    *(uint64_t*)0x7fff001feb60 = v3024;

    // 0x142200559: mov qword ptr [rbp - 0x3f8], r8
    *(uint8_t*)0x7fff001fea3f = 0x77;
    *(uint8_t*)0x7fff001fea3e = 0x73;
    *(uint8_t*)0x7fff001fea3d = 0xfb;
    *(uint8_t*)0x7fff001fea3c = 0x35;
    *(uint8_t*)0x7fff001fea3b = 0xe0;
    *(uint8_t*)0x7fff001fea3a = 0xea;
    *(uint8_t*)0x7fff001fea39 = 0x5;
    *(uint64_t*)0x7fff001fea38 = v3044;

    // 0x14220056b: mov qword ptr [rbp - 0x440], rdi
    *(uint8_t*)0x7fff001fe9f7 = t427;
    *(uint8_t*)0x7fff001fe9f6 = t428;
    *(uint8_t*)0x7fff001fe9f5 = t429;
    *(uint8_t*)0x7fff001fe9f4 = t430;
    *(uint8_t*)0x7fff001fe9f3 = t431;
    *(uint8_t*)0x7fff001fe9f2 = t432;
    *(uint8_t*)0x7fff001fe9f1 = t433;
    *(uint64_t*)0x7fff001fe9f0 = v3065;

    // 0x142200572: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2856;

    // 0x142200592: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3113;

    // 0x1422005b1: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v3132;

    // 0x1422005bc: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v3167;

    // 0x1422005c9: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xc;

    // 0x1422005e9: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v3237;

    // 0x1422005f0: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422005f7: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x2c;
    *(uint8_t*)0x7fff001feb56 = 0xbb;
    *(uint8_t*)0x7fff001feb55 = 0x57;
    *(uint8_t*)0x7fff001feb54 = 0xdd;
    *(uint8_t*)0x7fff001feb53 = 0x8c;
    *(uint8_t*)0x7fff001feb52 = 0xb3;
    *(uint8_t*)0x7fff001feb51 = 0xa4;
    *(uint64_t*)0x7fff001feb50 = v3265;

    // 0x142200603: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = t434;
    *(uint8_t*)0x7fff001febce = t435;
    *(uint8_t*)0x7fff001febcd = t436;
    *(uint8_t*)0x7fff001febcc = t437;
    *(uint8_t*)0x7fff001febcb = t438;
    *(uint8_t*)0x7fff001febca = t439;
    *(uint8_t*)0x7fff001febc9 = t440;
    *(uint64_t*)0x7fff001febc8 = v3278;

    // 0x14220060f: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3291;

    // 0x14220061b: mov qword ptr [rbp - 0x1a8], rdi
    *(uint64_t*)0x7fff001fec88 = v3304;

    // 0x142200627: mov qword ptr [rbp - 0x3c0], rdi
    *(uint8_t*)0x7fff001fea77 = t441;
    *(uint8_t*)0x7fff001fea76 = t442;
    *(uint8_t*)0x7fff001fea75 = t443;
    *(uint8_t*)0x7fff001fea74 = t444;
    *(uint8_t*)0x7fff001fea73 = t445;
    *(uint8_t*)0x7fff001fea72 = t446;
    *(uint8_t*)0x7fff001fea71 = t447;
    *(uint64_t*)0x7fff001fea70 = v3317;

    // 0x142200633: mov qword ptr [rbp - 0x3c8], rdi
    *(uint8_t*)0x7fff001fea6f = t448;
    *(uint8_t*)0x7fff001fea6e = t449;
    *(uint8_t*)0x7fff001fea6d = t450;
    *(uint8_t*)0x7fff001fea6c = t451;
    *(uint8_t*)0x7fff001fea6b = t452;
    *(uint8_t*)0x7fff001fea6a = t453;
    *(uint8_t*)0x7fff001fea69 = t454;
    *(uint64_t*)0x7fff001fea68 = v3330;

    // 0x142200642: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea67 = t455;
    *(uint8_t*)0x7fff001fea66 = t456;
    *(uint8_t*)0x7fff001fea65 = t457;
    *(uint8_t*)0x7fff001fea64 = t458;
    *(uint8_t*)0x7fff001fea63 = t459;
    *(uint8_t*)0x7fff001fea62 = t460;
    *(uint8_t*)0x7fff001fea61 = t461;
    *(uint64_t*)0x7fff001fea60 = v3343;

    // 0x142200651: mov qword ptr [rbp - 0x2d8], rdi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x3d;
    *(uint64_t*)0x7fff001feb58 = v3356;

    // 0x142200660: mov qword ptr [rbp - 0x3e0], rdi
    *(uint8_t*)0x7fff001fea57 = t462;
    *(uint8_t*)0x7fff001fea56 = t463;
    *(uint8_t*)0x7fff001fea55 = t464;
    *(uint8_t*)0x7fff001fea54 = t465;
    *(uint8_t*)0x7fff001fea53 = t466;
    *(uint8_t*)0x7fff001fea52 = t467;
    *(uint8_t*)0x7fff001fea51 = t468;
    *(uint64_t*)0x7fff001fea50 = v3369;

    // 0x14220066f: mov qword ptr [rbp - 0x3e8], rdi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v3382;

    // 0x14220067e: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t469;
    *(uint8_t*)0x7fff001fecbe = t470;
    *(uint8_t*)0x7fff001fecbd = t471;
    *(uint8_t*)0x7fff001fecbc = t472;
    *(uint8_t*)0x7fff001fecbb = t473;
    *(uint8_t*)0x7fff001fecba = t474;
    *(uint8_t*)0x7fff001fecb9 = t475;
    *(uint64_t*)0x7fff001fecb8 = v3395;

    // 0x14220068d: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = t476;
    *(uint8_t*)0x7fff001fea46 = t477;
    *(uint8_t*)0x7fff001fea45 = t478;
    *(uint8_t*)0x7fff001fea44 = t479;
    *(uint8_t*)0x7fff001fea43 = t480;
    *(uint8_t*)0x7fff001fea42 = t481;
    *(uint8_t*)0x7fff001fea41 = t482;
    *(uint64_t*)0x7fff001fea40 = v3408;

    // 0x14220069c: mov qword ptr [rbp - 0x408], rdi
    *(uint8_t*)0x7fff001fea2f = t483;
    *(uint8_t*)0x7fff001fea2e = t484;
    *(uint8_t*)0x7fff001fea2d = t485;
    *(uint8_t*)0x7fff001fea2c = t486;
    *(uint8_t*)0x7fff001fea2b = t487;
    *(uint8_t*)0x7fff001fea2a = t488;
    *(uint8_t*)0x7fff001fea29 = t489;
    *(uint64_t*)0x7fff001fea28 = v3421;

    // 0x1422006ab: mov qword ptr [rbp - 0x410], rdi
    *(uint8_t*)0x7fff001fea27 = t490;
    *(uint8_t*)0x7fff001fea26 = t491;
    *(uint8_t*)0x7fff001fea25 = t492;
    *(uint8_t*)0x7fff001fea24 = t493;
    *(uint8_t*)0x7fff001fea23 = t494;
    *(uint8_t*)0x7fff001fea22 = t495;
    *(uint8_t*)0x7fff001fea21 = t496;
    *(uint64_t*)0x7fff001fea20 = v3434;

    // 0x1422006ba: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3447;

    // 0x1422006c9: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3460;

    // 0x1422006d8: mov qword ptr [rbp - 0x438], rdi
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v3473;

    // 0x1422006e7: mov qword ptr [rbp - 0x430], rdi
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v3486;

    // 0x142200715: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3537;

    // 0x142200736: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142200744: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3556;

    // 0x14220075b: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142200761: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220076c: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200783: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3709;

    // 0x1422007ad: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422007bf: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422007c5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220083b: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3970;

    // 0x142200849: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3994;

    // 0x14220085a: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v4016;

    // 0x14220086f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4045;

    // 0x142200880: mov byte ptr [rbp - 9], dl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x142200883: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200889: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220089d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4128;

    // 0x1422008c2: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v4188;

    // 0x1422008d7: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4217;

    // 0x1422008e5: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422008ee: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422008f9: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200910: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4334;

    // 0x142200940: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v4398;

    // 0x14220096f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220097d: mov byte ptr [rbp - 0xb], dil
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x142200981: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200992: mov dword ptr [rbp - 0x118], edi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1422009bd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422009c6: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422009d1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422009ea: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x142200a04: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142200a1d: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142200a3d: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142200a54: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142200a6b: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142200a77: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4779;

    // 0x142200a81: mov dword ptr [rbp - 0x28c], ebx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x142200a87: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200a8d: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200aa5: mov dword ptr [rbp - 0x288], r11d
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x142200ab3: mov dword ptr [rbp - 0xf8], r11d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142200adb: mov dword ptr [rbp - 0x20], r11d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142200ae6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200af5: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200afb: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200b11: mov dword ptr [rbp - 0x284], edx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x142200b1a: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142200b98: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v5320;

    // 0x142200ba4: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x142200bb7: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v5193;

    // 0x142200be0: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v5289;

    // 0x142200bf6: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v5438;

    // 0x142200c03: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x142200c39: mov dword ptr [rbp - 0x280], eax
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x1;
    *(uint32_t*)0x7fff001febb0 = 0x1;

    // 0x142200c4f: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v5543;

    // 0x142200c5e: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x142200c73: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v5588;

    // 0x142200c90: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5628;

    // 0x142200ca5: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5657;

    // 0x142200cb6: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v5688;

    // 0x142200cc0: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5606;

    // 0x142200cd6: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5739;

    // 0x142200ce8: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200cee: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200d02: mov qword ptr [rbp - 0x250], rbx
    *(uint64_t*)0x7fff001febe0 = v5812;

    // 0x142200d24: mov qword ptr [rbp - 0x1c8], r8
    *(uint64_t*)0x7fff001fec68 = v5859;

    // 0x142200d36: mov qword ptr [rbp - 0x1c0], r8
    *(uint64_t*)0x7fff001fec70 = v5886;

    // 0x142200d3d: mov qword ptr [rbp - 0x428], r13
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x7f;
    *(uint8_t*)0x7fff001fea0c = 0xff;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x1f;
    *(uint8_t*)0x7fff001fea09 = 0xee;
    *(uint64_t*)0x7fff001fea08 = v2792;

    // 0x142200d48: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200d4e: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200d59: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200d9f: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v6071;

    // 0x142200db8: mov dword ptr [rbp - 0x258], ebx
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x142200dbe: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200dc5: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200dff: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200e0f: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200e19: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200e32: mov dword ptr [rbp - 0x240], eax
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x142200e6b: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6394;

    // 0x142200e9b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200ea8: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142200eab: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200ec1: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v6536;

    // 0x142200eea: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200ef8: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200efe: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200f15: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v6687;

    // 0x142200f4c: mov qword ptr [rbp - 0x238], rsi
    *(uint64_t*)0x7fff001febf8 = v6755;

    // 0x142200f68: mov qword ptr [rbp - 0x260], rcx
    *(uint64_t*)0x7fff001febd0 = v6797;

    // 0x142200f78: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6824;

    // 0x142200f88: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v6852;

    // 0x142200fa4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6890;

    // 0x142200fb2: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200fbe: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x142200fc1: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142200fd3: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6973;

    // 0x142200ffa: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v7030;

    // 0x14220100c: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v7057;

    // 0x142201017: cmp sil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201024: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201032: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220104c: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v7174;

    // 0x142201077: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7236;

    // 0x14220109d: mov byte ptr [rbp - 0xa], dl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1422010a0: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422010a5: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422010b7: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7356;

    // 0x1422010ea: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422010ef: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422010fd: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201116: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v7522;

    // 0x142201149: mov qword ptr [rbp - 0x230], rcx
    *(uint64_t*)0x7fff001fec00 = v7570;

    // 0x142201172: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201179: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201196: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7693;

    // 0x1422011c0: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422011c6: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422011d0: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422011e8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7843;

    // 0x14220121d: mov qword ptr [rbp - 0x228], rdx
    *(uint64_t*)0x7fff001fec08 = v7907;

    // 0x142201253: mov byte ptr [rbp - 7], sil
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142201257: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220125d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201273: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8045;

    // 0x14220129f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422012af: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422012b4: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422012cb: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8196;

    // 0x14220130d: mov qword ptr [rbp - 0x220], rax
    *(uint64_t*)0x7fff001fec10 = v8281;

    // 0x142201336: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8335;

    // 0x14220133d: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201344: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201355: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v8398;

    // 0x142201363: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8418;

    // 0x142201386: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201395: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220139c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422013b3: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v8575;

    // 0x1422013c1: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8590;

    // 0x1422013eb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8619;

    // 0x142201411: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8686;

    // 0x142201453: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v8770;

    // 0x14220145d: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x142201471: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8810;

    // 0x142201484: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201491: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422014af: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8900;

    // 0x1422014c7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422014d9: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422014e4: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422014fe: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142201534: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9113;

    // 0x142201542: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v9137;

    // 0x142201565: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142201569: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201570: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201585: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9240;

    // 0x1422015ae: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422015bc: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422015ca: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422015e5: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9395;

    // 0x142201630: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x142201633: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220163a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220164b: mov dword ptr [rbp - 0x200], edi
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x142201670: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220167f: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201686: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220169d: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1422016eb: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422016f5: mov dword ptr [rbp - 0x100], edi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1422016fb: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201717: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x14220173a: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220174c: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201757: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201774: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x14220179f: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v10091;

    // 0x1422017cd: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422017d7: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1422017db: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422017f1: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10228;

    // 0x14220181c: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201822: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201830: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220184a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10377;

    // 0x142201888: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v10460;

    // 0x1422018b4: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10521;

    // 0x1422018bb: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422018c0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422018da: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v10592;

    // 0x1422018eb: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v10614;

    // 0x142201910: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201921: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201926: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220193e: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v10748;

    // 0x14220194c: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v10763;

    // 0x142201972: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v10807;

    // 0x1422019a1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422019a9: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1422019ac: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422019bd: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10938;

    // 0x1422019e7: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422019ef: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422019fd: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201a16: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11100;

    // 0x142201a44: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11150;

    // 0x142201a7d: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201a82: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201a9f: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11278;

    // 0x142201ac1: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201ac7: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201ad0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142201aef: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11411;

    // 0x142201b77: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v11567;

    // 0x142201b83: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x142201bbb: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11556;

    // 0x142201bce: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v11676;

    // 0x142201bdb: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x142201c24: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v11776;

    // 0x142201c31: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x142201c72: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v11872;

    // 0x142201c7e: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x142201cc0: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v11961;

    // 0x142201ccf: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x142201cdd: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x142201ce8: mov dword ptr [rbp - 0x27c], edx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint32_t*)0x7fff001febb4 = 0x1;

    // 0x142201cfc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12047;

    // 0x142201d24: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x142201d3f: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x142201d6b: mov esi, dword ptr [rsi + r11]
    *(bytes<0>*)<sym> = t497;

    // 0x142201e59: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x1f;
    *(uint8_t*)0x7fff001feb14 = 0xff;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x1f;
    *(uint8_t*)0x7fff001feb11 = 0xe7;
    *(uint64_t*)0x7fff001feb10 = v12452;

    // 0x142201e63: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t498;
    *(uint8_t*)0x7fff001fedd6 = t499;
    *(uint8_t*)0x7fff001fedd5 = t500;
    *(uint8_t*)0x7fff001fedd4 = t501;
    *(uint8_t*)0x7fff001fedd3 = v1055;
    *(uint8_t*)0x7fff001fedd2 = v1053;
    *(uint8_t*)0x7fff001fedd1 = v1051;
    *(uint64_t*)0x7fff001fedd0 = v12196;

    // 0x142201e69: shr edi, 0x19
    *(bytes<0>*)<sym> = t502;

    // 0x142201e6e: neg eax
    *(bytes<0>*)<sym> = t503;

    // 0x142201e75: sub edx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x142201e7c: and edx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x142201e81: cmp edx, 2
    *(bytes<0>*)<sym> = t506;

    // 0x142201e8a: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t507;

    // 0x142201e92: add edi, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x142201e96: cmp r8d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x142201e9c: and edx, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x142201ea4: neg edi
    *(bytes<0>*)<sym> = t511;

    // 0x142201ead: and r8d, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x142201eb0: or r8d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x142201eb3: sub edx, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x142201ebe: and edx, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x142201ec0: shr edx, 0xf
    *(bytes<0>*)<sym> = t516;

    // 0x142201ece: mov r10d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x142201ed1: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = t517;

    // 0x142201f05: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12762;

    // 0x142202002: movzx ecx, dl
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x142202005: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t520;
    *(uint8_t*)0x7fff001fedca = t521;
    *(uint8_t*)0x7fff001fedc9 = t522;
    *(uint32_t*)0x7fff001fedc8 = v13081;

    // 0x14220200b: and r13d, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x14220201d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142202026: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13125;

    // 0x142202068: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142202071: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v13215;

    // 0x1422020b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422020b9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13312;

    // 0x1422020ec: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v13378;

    // 0x14220230f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142202316: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v13992;

    // 0x142202345: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v14054;

    // 0x142202563: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220256d: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v14648;

    // 0x1422025b2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422025bc: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v14745;

    // 0x142202601: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220260b: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v14842;

    // 0x14220264d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142202656: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v14937;

    // 0x142202696: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422026a1: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v15027;

    // 0x1422026d8: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v15077;

    // 0x1422026ef: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v15106;

    // 0x142202724: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220283d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15537;

    // 0x14220284d: shr edx, 0x12
    *(bytes<0>*)<sym> = t524;

    // 0x142202850: mov dword ptr [rbp - 0x218], edx
    *(uint8_t*)0x7fff001fec1b = t525;
    *(uint8_t*)0x7fff001fec1a = t526;
    *(uint8_t*)0x7fff001fec19 = t527;
    *(uint32_t*)0x7fff001fec18 = v15561;

    // 0x142202860: and ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x142202862: mov dword ptr [rbp - 0x210], ecx
    *(uint8_t*)0x7fff001fec23 = t529;
    *(uint8_t*)0x7fff001fec22 = t530;
    *(uint8_t*)0x7fff001fec21 = t531;
    *(uint32_t*)0x7fff001fec20 = v15588;

    // 0x14220286b: mov qword ptr [rbp - 0x238], r11
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v15157;

    // 0x14220287b: and ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x14220287f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x142202888: add r10d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x142202891: add edi, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x142202894: and edi, esi
    *(bytes<0>*)<sym> = t535;

    // 0x14220289b: cmp edi, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x1422028a1: dec eax
    *(bytes<0>*)<sym> = t537;

    // 0x1422028a3: shr eax, 0xd
    *(bytes<0>*)<sym> = t538;

    // 0x1422028a6: and eax, 1
    *(bytes<0>*)<sym> = t539;

    // 0x1422028ac: shr edi, 0x1f
    *(bytes<0>*)<sym> = t540;

    // 0x1422028c4: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1422028ce: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x8000;

    // 0x1422028d1: cmp esi, edx
    *(bytes<0>*)<sym> = 0x8000;

    // 0x1422028d8: shl r10d, 0x12
    *(bytes<0>*)<sym> = t541;

    // 0x1422028dc: or r10d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1422028e2: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15827;

    // 0x142202a21: movzx eax, dil
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x142202a25: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t545;
    *(uint8_t*)0x7fff001fed9e = t546;
    *(uint8_t*)0x7fff001fed9d = t547;
    *(uint8_t*)0x7fff001fed9c = t548;
    *(uint8_t*)0x7fff001fed9b = t549;
    *(uint8_t*)0x7fff001fed9a = t550;
    *(uint8_t*)0x7fff001fed99 = t551;
    *(uint64_t*)0x7fff001fed98 = v16237;

    // 0x142202ac1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x3;
    *(uint8_t*)0x7fff001fed49 = 0xc5;
    *(uint64_t*)0x7fff001fed48 = v16380;

    // 0x142202aee: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t552;
    *(uint8_t*)0x7fff001fed56 = t553;
    *(uint8_t*)0x7fff001fed55 = t554;
    *(uint8_t*)0x7fff001fed54 = t555;
    *(uint8_t*)0x7fff001fed53 = t556;
    *(uint8_t*)0x7fff001fed52 = t557;
    *(uint8_t*)0x7fff001fed51 = t558;
    *(uint64_t*)0x7fff001fed50 = v16424;

    // 0x142202b26: cmp rcx, rax
    *(bytes<0>*)<sym> = t559;

    // 0x142202b29: adc edx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x142202bbc: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t561;
    *(uint8_t*)0x7fff001fed3e = t562;
    *(uint8_t*)0x7fff001fed3d = t563;
    *(uint8_t*)0x7fff001fed3c = t564;
    *(uint8_t*)0x7fff001fed3b = t565;
    *(uint8_t*)0x7fff001fed3a = t566;
    *(uint8_t*)0x7fff001fed39 = t567;
    *(uint64_t*)0x7fff001fed38 = v16667;

    // 0x142202be5: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16718;

    // 0x142202c2d: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v16805;

    // 0x142202c75: cmp r11, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x142202c7b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v16907;

    // 0x142202c87: and ecx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x142202c8c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t570;
    *(uint8_t*)0x7fff001fec9e = t571;
    *(uint8_t*)0x7fff001fec9d = t572;
    *(uint8_t*)0x7fff001fec9c = t573;
    *(uint8_t*)0x7fff001fec9b = t574;
    *(uint8_t*)0x7fff001fec9a = t575;
    *(uint8_t*)0x7fff001fec99 = t576;
    *(uint64_t*)0x7fff001fec98 = v16925;

    // 0x142202d2d: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0xd1;
    *(uint8_t*)0x7fff001fec0e = 0x42;
    *(uint8_t*)0x7fff001fec0d = 0xe;
    *(uint8_t*)0x7fff001fec0c = 0xd2;
    *(uint8_t*)0x7fff001fec0b = 0x9f;
    *(uint8_t*)0x7fff001fec0a = 0x83;
    *(uint8_t*)0x7fff001fec09 = 0xcc;
    *(uint64_t*)0x7fff001fec08 = v17102;

    // 0x142202d4b: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x12;
    *(uint8_t*)0x7fff001fec06 = 0xe9;
    *(uint8_t*)0x7fff001fec05 = 0x7d;
    *(uint8_t*)0x7fff001fec04 = 0x73;
    *(uint8_t*)0x7fff001fec03 = 0xf1;
    *(uint8_t*)0x7fff001fec02 = 0x64;
    *(uint8_t*)0x7fff001fec01 = 0x4d;
    *(uint64_t*)0x7fff001fec00 = v17140;

    // 0x142202d9d: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x6a;
    *(uint8_t*)0x7fff001fec16 = 0xd;
    *(uint8_t*)0x7fff001fec15 = 0xe7;
    *(uint8_t*)0x7fff001fec14 = 0x17;
    *(uint8_t*)0x7fff001fec13 = 0xc2;
    *(uint8_t*)0x7fff001fec12 = 0x9d;
    *(uint8_t*)0x7fff001fec11 = 0x77;
    *(uint64_t*)0x7fff001fec10 = v17245;

    // 0x142202dd2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17307;

    // 0x142202de3: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x6c;
    *(uint8_t*)0x7fff001fed46 = 0xbe;
    *(uint8_t*)0x7fff001fed45 = 0x1f;
    *(uint8_t*)0x7fff001fed44 = 0x1e;
    *(uint8_t*)0x7fff001fed43 = 0xf2;
    *(uint8_t*)0x7fff001fed42 = 0x4e;
    *(uint8_t*)0x7fff001fed41 = 0x7e;
    *(uint64_t*)0x7fff001fed40 = v17336;

    // 0x142202ea5: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0xea;
    *(uint8_t*)0x7fff001fecb6 = 0x3b;
    *(uint8_t*)0x7fff001fecb5 = 0x7d;
    *(uint8_t*)0x7fff001fecb4 = 0x58;
    *(uint8_t*)0x7fff001fecb3 = 0xde;
    *(uint8_t*)0x7fff001fecb2 = 0x76;
    *(uint8_t*)0x7fff001fecb1 = 0x84;
    *(uint64_t*)0x7fff001fecb0 = v17560;

    // 0x142202f1b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v17695;

    // 0x142202f32: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001febe7 = 0xfe;
    *(uint8_t*)0x7fff001febe6 = 0xfe;
    *(uint8_t*)0x7fff001febe5 = 0xf2;
    *(uint8_t*)0x7fff001febe4 = 0x86;
    *(uint8_t*)0x7fff001febe3 = 0xd7;
    *(uint8_t*)0x7fff001febe2 = 0x4b;
    *(uint8_t*)0x7fff001febe1 = 0x3b;
    *(uint64_t*)0x7fff001febe0 = v17719;

    // 0x142202f3d: and r8d, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x142202f4a: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17715;

    // 0x142202f6c: and r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t578;

    // 0x142202f73: mov dword ptr [rbp - 0x68], r8d
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
    *(uint32_t*)0x7fff001fedc8 = v17797;

    // 0x142202fc2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17897;

    // 0x142202ff0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17954;

    // 0x14220300d: and ecx, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x142203010: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t583;
    *(uint8_t*)0x7fff001fed16 = t584;
    *(uint8_t*)0x7fff001fed15 = t585;
    *(uint8_t*)0x7fff001fed14 = t586;
    *(uint8_t*)0x7fff001fed13 = t587;
    *(uint8_t*)0x7fff001fed12 = t588;
    *(uint8_t*)0x7fff001fed11 = t589;
    *(uint64_t*)0x7fff001fed10 = v18014;

    // 0x14220301e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t590;
    *(uint8_t*)0x7fff001fedae = t591;
    *(uint8_t*)0x7fff001fedad = t592;
    *(uint8_t*)0x7fff001fedac = t593;
    *(uint8_t*)0x7fff001fedab = t587;
    *(uint8_t*)0x7fff001fedaa = t588;
    *(uint8_t*)0x7fff001feda9 = t589;
    *(uint64_t*)0x7fff001feda8 = v18032;

    // 0x142203032: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4ae0108f434bd852;

    // 0x14220307e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf8d199bf9cd211bd;

    // 0x1422030ca: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xa3fb7218660e7f31;

    // 0x1422030d0: mov byte ptr [rbp - 0x7c], al
    *(uint8_t*)0x7fff001fedb4 = 0x0;

    // 0x1422030d5: and r12d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t594;

    // 0x142203110: and r12d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x142203119: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t596;
    *(uint8_t*)0x7fff001fedde = t597;
    *(uint8_t*)0x7fff001feddd = t598;
    *(uint8_t*)0x7fff001feddc = t599;
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint64_t*)0x7fff001fedd8 = v18313;

    // 0x142203120: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t603;
    *(uint8_t*)0x7fff001fedfe = t604;
    *(uint8_t*)0x7fff001fedfd = t605;
    *(uint8_t*)0x7fff001fedfc = t606;
    *(uint8_t*)0x7fff001fedfb = t607;
    *(uint8_t*)0x7fff001fedfa = t608;
    *(uint8_t*)0x7fff001fedf9 = t609;
    *(uint64_t*)0x7fff001fedf8 = v18335;

    // 0x14220312b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t610;
    *(uint8_t*)0x7fff001fecde = t611;
    *(uint8_t*)0x7fff001fecdd = t612;
    *(uint8_t*)0x7fff001fecdc = t613;
    *(uint8_t*)0x7fff001fecdb = t614;
    *(uint8_t*)0x7fff001fecda = t615;
    *(uint8_t*)0x7fff001fecd9 = t616;
    *(uint64_t*)0x7fff001fecd8 = v18357;

    // 0x14220314e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t617;
    *(uint8_t*)0x7fff001fee06 = t618;
    *(uint8_t*)0x7fff001fee05 = t619;
    *(uint8_t*)0x7fff001fee04 = t620;
    *(uint8_t*)0x7fff001fee03 = t621;
    *(uint8_t*)0x7fff001fee02 = t622;
    *(uint8_t*)0x7fff001fee01 = t623;
    *(uint64_t*)0x7fff001fee00 = v18394;

    // 0x14220317b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x88;
    *(uint8_t*)0x7fff001fecd6 = 0x8c;
    *(uint8_t*)0x7fff001fecd5 = 0x4;
    *(uint8_t*)0x7fff001fecd4 = 0xca;
    *(uint8_t*)0x7fff001fecd3 = 0x1f;
    *(uint8_t*)0x7fff001fecd2 = 0x15;
    *(uint8_t*)0x7fff001fecd1 = 0xfa;
    *(uint64_t*)0x7fff001fecd0 = v18424;

    // 0x1422031a2: lea esi, [r12 + 0xfffe]
    *(bytes<0>*)<sym> = t624;

    // 0x1422031af: and esi, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x1422031c5: shr r8d, 1
    *(bytes<0>*)<sym> = t626;

    // 0x1422031c8: cmp esi, dword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = t627;

    // 0x1422031da: mov edi, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x1422031dd: shl edi, 0x11
    *(bytes<0>*)<sym> = t629;

    // 0x1422031e0: or edi, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1422031eb: or r8d, esi
    *(bytes<0>*)<sym> = t631;

    // 0x1422031f1: add edi, esi
    *(bytes<0>*)<sym> = t632;

    // 0x1422031f6: sub edi, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x1422031fe: and r9d, esi
    *(bytes<0>*)<sym> = t634;

    // 0x142203201: and r10d, esi
    *(bytes<0>*)<sym> = t635;

    // 0x142203204: and edi, esi
    *(bytes<0>*)<sym> = t636;

    // 0x142203208: cmp r9d, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x142203212: cmp edi, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x142203219: mov r9d, esi
    *(bytes<0>*)<sym> = t639;

    // 0x14220321c: sub r9d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x142203229: mov r10d, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x14220322c: shr r10d, 8
    *(bytes<0>*)<sym> = t641;

    // 0x142203230: and r10d, 0x3f
    *(bytes<0>*)<sym> = t642;

    // 0x142203234: add esi, r10d
    *(bytes<0>*)<sym> = t643;

    // 0x14220323d: cmp r9d, esi
    *(bytes<0>*)<sym> = t644;

    // 0x142203247: mov r14d, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x14220324a: add r14d, r15d
    *(bytes<0>*)<sym> = t646;

    // 0x142203251: and r9d, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x142203254: or r9d, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x142203257: cmp esi, r15d
    *(bytes<0>*)<sym> = t649;

    // 0x14220325f: neg r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1422032c8: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = t651;
    *(uint8_t*)0x7fff001febce = t652;
    *(uint8_t*)0x7fff001febcd = t653;
    *(uint8_t*)0x7fff001febcc = t654;
    *(uint8_t*)0x7fff001febcb = t655;
    *(uint8_t*)0x7fff001febca = t656;
    *(uint8_t*)0x7fff001febc9 = t657;
    *(uint64_t*)0x7fff001febc8 = v18924;

    // 0x1422032e6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18956;

    // 0x14220371b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v20263;

    // 0x14220378e: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18947;

    // 0x1422037a7: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v20424;

    // 0x1422037ae: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v20443;

    // 0x1422037f5: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v20534;

    // 0x142203831: and esi, eax
    *(bytes<0>*)<sym> = t658;

    // 0x142203833: and eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t594;

    // 0x14220384d: and edx, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x142203850: or edx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x14220388e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t661;
    *(uint8_t*)0x7fff001fedee = t662;
    *(uint8_t*)0x7fff001feded = t663;
    *(uint8_t*)0x7fff001fedec = t664;
    *(uint8_t*)0x7fff001fedeb = t665;
    *(uint8_t*)0x7fff001fedea = t666;
    *(uint8_t*)0x7fff001fede9 = t667;
    *(uint64_t*)0x7fff001fede8 = v20688;

    // 0x14220389d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t668;
    *(uint8_t*)0x7fff001fed66 = t669;
    *(uint8_t*)0x7fff001fed65 = t670;
    *(uint8_t*)0x7fff001fed64 = t671;
    *(uint8_t*)0x7fff001fed63 = t672;
    *(uint8_t*)0x7fff001fed62 = t673;
    *(uint8_t*)0x7fff001fed61 = t674;
    *(uint64_t*)0x7fff001fed60 = v20776;

    // 0x1422038a7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t675;
    *(uint8_t*)0x7fff001fedbe = t676;
    *(uint8_t*)0x7fff001fedbd = t677;
    *(uint8_t*)0x7fff001fedbc = t678;
    *(uint8_t*)0x7fff001fedbb = t679;
    *(uint8_t*)0x7fff001fedba = t680;
    *(uint8_t*)0x7fff001fedb9 = t681;
    *(uint64_t*)0x7fff001fedb8 = v20795;

    // 0x1422038d6: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1422038f8: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffd00000;

    // 0x1422038ff: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x142203978: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t682;
    *(uint8_t*)0x7fff001fed2e = t683;
    *(uint8_t*)0x7fff001fed2d = t684;
    *(uint8_t*)0x7fff001fed2c = t685;
    *(uint8_t*)0x7fff001fed2b = t686;
    *(uint8_t*)0x7fff001fed2a = t687;
    *(uint8_t*)0x7fff001fed29 = t688;
    *(uint64_t*)0x7fff001fed28 = v21078;

    // 0x142203994: add eax, edx
    *(bytes<0>*)<sym> = t689;

    // 0x142203996: add eax, 0xa7a05f39
    *(bytes<0>*)<sym> = t690;

    // 0x1422039de: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t691;
    *(uint8_t*)0x7fff001fedc6 = t692;
    *(uint8_t*)0x7fff001fedc5 = t693;
    *(uint8_t*)0x7fff001fedc4 = t694;
    *(uint8_t*)0x7fff001fedc3 = t695;
    *(uint8_t*)0x7fff001fedc2 = t696;
    *(uint8_t*)0x7fff001fedc1 = t697;
    *(uint64_t*)0x7fff001fedc0 = v21195;

    // 0x142203a05: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t698;
    *(uint8_t*)0x7fff001fedce = t699;
    *(uint8_t*)0x7fff001fedcd = t700;
    *(uint8_t*)0x7fff001fedcc = t701;
    *(uint8_t*)0x7fff001fedcb = t702;
    *(uint8_t*)0x7fff001fedca = t703;
    *(uint8_t*)0x7fff001fedc9 = t704;
    *(uint64_t*)0x7fff001fedc8 = v21230;

    // 0x142203a54: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142203a5a: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x1a7cc76;

    // 0x142203a98: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142203aa7: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142203ab4: cmp edx, esi
    *(bytes<0>*)<sym> = 0xaf25f6;

    // 0x142203b4a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v21688;

    // 0x142203b77: and ecx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t712;

    // 0x142203b84: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t713;
    *(uint8_t*)0x7fff001fee0e = t714;
    *(uint8_t*)0x7fff001fee0d = t715;
    *(uint8_t*)0x7fff001fee0c = t716;
    *(uint8_t*)0x7fff001fee0b = t717;
    *(uint8_t*)0x7fff001fee0a = t718;
    *(uint8_t*)0x7fff001fee09 = t719;
    *(uint64_t*)0x7fff001fee08 = v21759;

    // 0x142203bf0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t720;
    *(uint8_t*)0x7fff001fed8e = t721;
    *(uint8_t*)0x7fff001fed8d = t722;
    *(uint8_t*)0x7fff001fed8c = t723;
    *(uint8_t*)0x7fff001fed8b = t724;
    *(uint8_t*)0x7fff001fed8a = t725;
    *(uint8_t*)0x7fff001fed89 = t726;
    *(uint64_t*)0x7fff001fed88 = v21901;

    // 0x142203c6e: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t727;
    *(uint8_t*)0x7fff001fec5e = t728;
    *(uint8_t*)0x7fff001fec5d = t729;
    *(uint8_t*)0x7fff001fec5c = t730;
    *(uint8_t*)0x7fff001fec5b = t731;
    *(uint8_t*)0x7fff001fec5a = t732;
    *(uint8_t*)0x7fff001fec59 = t733;
    *(uint64_t*)0x7fff001fec58 = v22020;

    // 0x142203c80: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t734;
    *(uint8_t*)0x7fff001fec96 = t735;
    *(uint8_t*)0x7fff001fec95 = t736;
    *(uint8_t*)0x7fff001fec94 = t737;
    *(uint8_t*)0x7fff001fec93 = t738;
    *(uint8_t*)0x7fff001fec92 = t739;
    *(uint8_t*)0x7fff001fec91 = t740;
    *(uint64_t*)0x7fff001fec90 = v22041;

    // 0x142203cc1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t741;
    *(uint8_t*)0x7fff001fedde = t742;
    *(uint8_t*)0x7fff001feddd = t743;
    *(uint8_t*)0x7fff001feddc = t744;
    *(uint8_t*)0x7fff001feddb = t745;
    *(uint8_t*)0x7fff001fedda = t746;
    *(uint8_t*)0x7fff001fedd9 = t747;
    *(uint64_t*)0x7fff001fedd8 = v22125;

    // 0x142203d0c: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t748;
    *(uint8_t*)0x7fff001fec66 = t749;
    *(uint8_t*)0x7fff001fec65 = t750;
    *(uint8_t*)0x7fff001fec64 = t751;
    *(uint8_t*)0x7fff001fec63 = t752;
    *(uint8_t*)0x7fff001fec62 = t753;
    *(uint8_t*)0x7fff001fec61 = t754;
    *(uint64_t*)0x7fff001fec60 = v22214;

    // 0x142203d1d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v22235;

    // 0x142203d30: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22256;
```
