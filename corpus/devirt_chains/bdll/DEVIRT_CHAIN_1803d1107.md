# Devirtualized pseudocode — chain bdll_1803d1107

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1107` |
| seed | `0xdce9d5301f35fcce` |
| insns_emulated | `4000` |
| expected_insns | `9413` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcb4a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2624 |
| raw mem_writes | 4612 |
| stmts after lifting | 5156 |
| constant-only writes before fold | 2996 |
| constant-only writes after fold  | 2996 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 2217 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcb4c
```

## CSE common sub-expressions

```
    t1 = (v5930 + v2054)
    t2 = (v9697 - v9704)
    t3 = (v9714 + v9706)
    t4 = (v9730 - v9704)
    t5 = (v9732 - v9726)
    t6 = (v9726 + v9772)
    t7 = (v9740 - v9772)
    t8 = (v9792 + v9776)
    t9 = -(v9776)
   t10 = (v9857 - v9850)
   t11 = (v9867 + v9859)
   t12 = (v9910 - v9897)
   t13 = (v9926 + v9918)
   t14 = (v9869 - v9897)
   t15 = (v9897 + v9850)
   t16 = (v9972 + v9964)
   t17 = (v10063 + v9996)
   t18 = -(v10088)
   t19 = concat(extract<63:8>(v10151), 0x1)
   t20 = (v10191 + v10088)
   t21 = (v11544 - v11542)
   t22 = (v11556 + v11546)
   t23 = (v11582 + v11563)
   t24 = (v11609 + v11546)
   t25 = (v11624 + v11616)
   t26 = (v11651 + v11546)
   t27 = (v11666 + v11658)
   t28 = zext<?>(v11740)
   t29 = zext<?>(v11745)
   t30 = (v11753 >> 0x19)
   t31 = concat(0x0, ((v11782 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v11790)
   t33 = (v11799 << 0x19)
   t34 = (v11746 | v11801)
   t35 = (v11815 >> 0x32)
   t36 = concat(0x0, ((v11849 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v11853)
   t38 = zext<?>(v11861)
   t39 = (v11862 << 0x32)
   t40 = (v11808 & v11877)
   t41 = (v11879 | v11870)
   t42 = (v11943 - v11886)
   t43 = (v11935 + v11945)
   t44 = (v11886 + v11961)
   t45 = (v12019 + v11945)
   t46 = (v12026 - v11961)
   t47 = (v12042 - v11976)
   t48 = (v11976 + v12052)
   t49 = (v12034 - v12052)
   t50 = (v12083 + v12075)
   t51 = (v12236 + v11517)
   t52 = (v12251 - v12243)
   t53 = (v12261 + v12253)
   t54 = (v12291 + v12243)
   t55 = (v12316 + v12323)
   t56 = (v12333 + v12325)
   t57 = (v12484 + v12323)
   t58 = (v12491 - v12478)
   t59 = (v12509 + v12499)
   t60 = (0x10 + v12521)
   t61 = (v12525 & v12523)
   t62 = (v12568 >> 0x27)
   t63 = zext<?>(v12585)
   t64 = (v12586 << 0x27)
   t65 = (v12594 | v12527)
   t66 = (v12392 - v12601)
   t67 = -((v12521 + zext<?>(v12610)))
   t68 = (v12521 + zext<?>(v12669))
   t69 = (v12707 + v12323)
   t70 = (v12724 ^ v12722)
   t71 = (v12726 * v12722)
   t72 = (v12737 >> 0x3c)
   t73 = (v12755 >> 0x24)
   t74 = zext<?>(v12766)
   t75 = (v12759 >> (zext<64>(extract<7:0>(v12739)) & 0x3f))
   t76 = (v12776 + v12714)
   t77 = (v12769 ^ v12733)
   t78 = (v12788 * v12722)
   t79 = (v12799 ^ v12801)
   t80 = (v12803 * v12801)
   t81 = (v12814 >> 0x3c)
   t82 = (v12823 >> 0x24)
   t83 = zext<?>(v12834)
   t84 = (v12827 >> (zext<64>(extract<7:0>(v12816)) & 0x3f))
   t85 = (v12837 ^ v12810)
   t86 = (v12844 * v12801)
   t87 = (v12795 ^ v12851)
   t88 = (v12862 + v12855)
   t89 = (v12872 ^ v12874)
   t90 = (v12876 * v12874)
   t91 = (v12887 >> 0x3c)
   t92 = (v12896 >> 0x24)
   t93 = zext<?>(v12907)
   t94 = (v12900 >> (zext<64>(extract<7:0>(v12889)) & 0x3f))
   t95 = (v12910 ^ v12883)
   t96 = (v12917 * v12874)
   t97 = (v12924 ^ v12851)
   t98 = (v12935 ^ v12928)
   t99 = (v12944 ^ v12959)
  t100 = (v12961 * v12959)
  t101 = (v12972 >> 0x3c)
  t102 = (v12981 >> 0x24)
  t103 = zext<?>(v12992)
  t104 = (v12985 >> (zext<64>(extract<7:0>(v12974)) & 0x3f))
  t105 = (v12995 ^ v12968)
  t106 = (v13002 * v12959)
  t107 = (v13009 ^ v12851)
  t108 = (v13020 ^ v13013)
  t109 = (v13022 | v12937)
  t110 = concat(0x0, ((v13056 == 1) ? 0x1 : 0x0))
  t111 = (v13060 ^ v13062)
  t112 = (v13064 * v13062)
  t113 = (v13075 >> 0x3c)
  t114 = (v13084 >> 0x24)
  t115 = zext<?>(v13095)
  t116 = (v13088 >> (zext<64>(extract<7:0>(v13077)) & 0x3f))
  t117 = (v13098 ^ v13071)
  t118 = (v13105 * v13062)
  t119 = (v13112 ^ v12851)
  t120 = concat(0x0, ((v13138 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v13207)
  t122 = (v12864 * v13215)
  t123 = (v13396 - v13381)
  t124 = (v13419 + v13381)
  t125 = (v13625 - v13617)
  t126 = (v13635 + v13627)
  t127 = (v13655 ^ v13651)
  t128 = (v13657 * v13651)
  t129 = (v13668 >> 0x3c)
  t130 = (v13694 >> 0x20)
  t131 = zext<?>(v13705)
  t132 = (v13698 >> (zext<64>(extract<7:0>(v13670)) & 0x3f))
  t133 = (v13736 ^ v13734)
  t134 = (v13740 * v13734)
  t135 = (v13751 >> 0x3c)
  t136 = (v13760 >> 0x20)
  t137 = zext<?>(v13771)
  t138 = (v13764 >> (zext<64>(extract<7:0>(v13753)) & 0x3f))
  t139 = (v13708 ^ v13664)
  t140 = (v13781 * v13651)
  t141 = (v13774 ^ v13747)
  t142 = (v13792 * v13734)
  t143 = (v13838 - v13715)
  t144 = (v13788 ^ v13799)
  t145 = concat(0x0, ((v13891 == 1) ? 0x1 : 0x0))
  t146 = (v13907 ^ v13903)
  t147 = (v13909 * v13903)
  t148 = (v13920 >> 0x3c)
  t149 = (v13929 >> 0x20)
  t150 = zext<?>(v13940)
  t151 = (v13933 >> (zext<64>(extract<7:0>(v13922)) & 0x3f))
  t152 = (v13943 ^ v13916)
  t153 = (v13950 * v13903)
  t154 = (v13957 ^ v13799)
  t155 = concat(0x0, ((v13983 == 1) ? 0x1 : 0x0))
  t156 = (v14170 ^ v14168)
  t157 = (v14172 * v14168)
  t158 = (v14183 >> 0x3c)
  t159 = (v14192 >> 0x20)
  t160 = zext<?>(v14203)
  t161 = (v14196 >> (zext<64>(extract<7:0>(v14185)) & 0x3f))
  t162 = (v14206 ^ v14179)
  t163 = (v14245 * v14168)
  t164 = zext<?>(v14256)
  t165 = concat(extract<63:8>(v14257), (((v13891 == 1) ? 0x1 : 0x0) & ((v13983 == 1) ? 0x1 : 0x0)))
  t166 = concat(extract<63:8>(v14257), ((((v13891 == 1) ? 0x1 : 0x0) & ((v13983 == 1) ? 0x1 : 0x0)) & 0x1))
  t167 = (v14252 ^ v13799)
  t168 = concat(0x0, ((v14295 == 1) ? 0x1 : 0x0))
  t169 = (v13905 ^ v14310)
  t170 = (v14312 * v14310)
  t171 = (v14323 >> 0x3c)
  t172 = (v14332 >> 0x20)
  t173 = zext<?>(v14343)
  t174 = (v14336 >> (zext<64>(extract<7:0>(v14325)) & 0x3f))
  t175 = (v14346 ^ v14319)
  t176 = (v14353 * v14310)
  t177 = (v14360 ^ v13799)
  t178 = (v14382 - v13715)
  t179 = (v14384 - v14392)
  t180 = (v14467 + v14394)
  t181 = zext<?>(v14633)
  t182 = zext<?>(v14636)
  t183 = (v14469 * v14637)
  t184 = (v14655 + v14392)
  t185 = (v14670 + v13715)
  t186 = (v14680 - v14672)
  t187 = concat(extract<63:8>(v14392), 0x0)
  t188 = (v14875 - v13715)
  t189 = (v14893 - v13861)
  t190 = (v14901 - v14655)
  t191 = (v14925 + v14917)
  t192 = (v14672 + v13993)
  t193 = (v14951 + v14943)
  t194 = (v15008 - v15010)
  t195 = (v15012 + v14999)
  t196 = (v15028 - v15010)
  t197 = (v15038 * v15030)
  t198 = (v15020 - v15040)
  t199 = (v15052 + v15044)
  t200 = (v15062 + v15040)
  t201 = (v15083 - v15066)
  t202 = (v15085 - v15010)
  t203 = (v15093 + v15076)
  t204 = (v15109 - v15066)
  t205 = (v15123 + v15010)
  t206 = (v15141 | v13848)
  t207 = -(v15123)
  t208 = (v15161 * v15143)
  t209 = (v15139 + v15169)
  t210 = (v15131 - v15169)
  t211 = (v15189 + v15181)
  t212 = zext<?>(v15229)
  t213 = zext<?>(v15234)
  t214 = zext<?>(v15255)
  t215 = concat(0x0, ((v15265 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v15284)
  t217 = zext<?>(v15295)
  t218 = zext<?>(v15303)
  t219 = zext<?>(v15313)
  t220 = zext<?>(v15321)
  t221 = zext<?>(v15329)
  t222 = zext<?>(v15337)
  t223 = zext<?>(v15344)
  t224 = zext<?>(v15352)
  t225 = zext<?>(v15357)
  t226 = zext<?>(v15366)
  t227 = zext<?>(v15371)
  t228 = zext<?>(v15379)
  t229 = zext<?>(v15392)
  t230 = zext<?>(v15400)
  t231 = zext<?>(v15408)
  t232 = zext<?>(v15416)
  t233 = zext<?>(v15426)
  t234 = zext<?>(v15434)
  t235 = zext<?>(v15442)
  t236 = zext<?>(v15462)
  t237 = concat(0x0, (((~(v15456) & ~(v15460)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v15467)
  t239 = zext<?>(v15476)
  t240 = zext<?>(v15485)
  t241 = zext<?>(v15502)
  t242 = zext<?>(v15513)
  t243 = zext<?>(v15521)
  t244 = zext<?>(v15533)
  t245 = zext<?>(v15543)
  t246 = zext<?>(v15556)
  t247 = zext<?>(v15564)
  t248 = zext<?>(v15573)
  t249 = zext<?>(v15584)
  t250 = zext<?>(v15594)
  t251 = zext<?>(v15602)
  t252 = zext<?>(v15611)
  t253 = zext<?>(v15614)
  t254 = zext<?>(v15623)
  t255 = zext<?>(v15628)
  t256 = zext<?>(v15636)
  t257 = zext<?>(v15644)
  t258 = concat(0x0, (((~(v15661) & ~(v15665)) == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, ((v15678 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v15730)
  t261 = zext<?>(v15733)
  t262 = zext<?>(v15736)
  t263 = concat(0x0, (((~(v15695) & ~(v15699)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v15764)
  t265 = zext<?>(v15767)
  t266 = zext<?>(v15784)
  t267 = zext<?>(v15789)
  t268 = (v15813 << 0x19)
  t269 = (v15637 | v15815)
  t270 = zext<?>(v15829)
  t271 = zext<?>(v15837)
  t272 = zext<?>(v15845)
  t273 = concat(0x0, ((v15866 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v15870)
  t275 = concat(0x0, (((~(v15887) & ~(v15891)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v15902)
  t277 = zext<?>(v15905)
  t278 = concat(0x0, ((v15912 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v15916)
  t280 = zext<?>(v15924)
  t281 = concat(extract<63:16>(v15925), (extract<15:0>(v15924) + zext<?>(v15934)))
  t282 = concat(extract<63:16>(v15871), (extract<15:0>(v15870) + zext<?>(v15950)))
  t283 = zext<?>(v15990)
  t284 = (v15991 << 0x32)
  t285 = (v15822 & v16006)
  t286 = (v16008 | v15999)
  t287 = (v16022 - v16015)
  t288 = (v16032 * v16034)
  t289 = (v16015 + v16036)
  t290 = (v16048 - v16040)
  t291 = (v16036 + v16064)
  t292 = (v16024 - v16068)
  t293 = (v16094 - v16040)
  t294 = (v16101 - v16064)
  t295 = (v16133 + v16125)
  t296 = (v16117 + v16040)
  t297 = (v16145 - v16117)
  t298 = (v16135 * v16155)
  t299 = (v16143 + v16157)
  t300 = (v16147 - v16157)
  t301 = (v16213 << 0x19)
  t302 = concat(0x0, ((v16234 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v16238)
  t304 = zext<?>(v16246)
  t305 = (v16215 + v16255)
  t306 = (v16257 & v16265)
  t307 = (v16247 << 0x32)
  t308 = (v16267 | v16274)
  t309 = (v16288 | v16034)
  t310 = (v16297 | v16155)
  t311 = (v16311 - v16281)
  t312 = (v16323 * v16313)
  t313 = (v16332 + v16281)
  t314 = concat(extract<63:8>(v16313), ((v14295 == 0) ? 0x1 : 0x0))
  t315 = concat(extract<63:8>(v16313), (((v14295 == 0) ? 0x1 : 0x0) | ((v13983 == 0) ? 0x1 : 0x0)))
  t316 = concat(extract<63:8>(v16281), 0x0)
  t317 = concat(extract<63:8>(v16336), ((v13891 == 0) ? 0x1 : 0x0))
  t318 = concat(extract<63:8>(v16313), ((((v14295 == 0) ? 0x1 : 0x0) | ((v13983 == 0) ? 0x1 : 0x0)) | ((v13891 == 0) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v16336), 0x36)
  t320 = concat(extract<63:8>(v16336), (0x36 & ((((v14295 == 0) ? 0x1 : 0x0) | ((v13983 == 0) ? 0x1 : 0x0)) | ((v13891 == 0) ? 0x1 : 0x0))))
  t321 = (v16400 - v16402)
  t322 = zext<?>(v16413)
  t323 = (v16418 * v16404)
  t324 = (v16425 + v16402)
  t325 = -(v16402)
  t326 = -((v16398 + zext<?>(v16441)))
  t327 = (v16449 * v16475)
  t328 = (v16475 * v16439)
  t329 = extract<127:64>((zext<?>(v16475) * zext<?>(v16439)))
  t330 = (v16489 | v16486)
  t331 = (v16488 + v16402)
  t332 = ((v16493 + v16398) + zext<?>(v16502))
  t333 = zext<?>(v16540)
  t334 = zext<?>(v16548)
  t335 = zext<?>(v16573)
  t336 = -(v16574)
  t337 = (v16583 * v16304)
  t338 = (v16595 - v16574)
  t339 = (v16574 + v16591)
  t340 = (v16597 - v16591)
  t341 = (v16621 + v16613)
  t342 = -(zext<?>(v16649))
  t343 = zext<?>(v16667)
  t344 = concat(extract<63:8>(v16668), (((v14295 == 1) ? 0x1 : 0x0) & ((v13891 == 1) ? 0x1 : 0x0)))
  t345 = concat(extract<63:8>(v16668), ((((v14295 == 1) ? 0x1 : 0x0) & ((v13891 == 1) ? 0x1 : 0x0)) & 0x1))
  t346 = zext<?>(v16694)
  t347 = zext<?>(v16699)
  t348 = zext<?>(v16707)
  t349 = (v16659 * v16708)
  t350 = (v16647 * v16708)
  t351 = (v16735 + zext<?>(v16729))
  t352 = (v16760 - v16725)
  t353 = -((v16737 + zext<?>(v16780)))
  t354 = (v16739 + zext<?>(v16804))
  t355 = (v16853 - v16851)
  t356 = (v16863 + v16855)
  t357 = (v16865 * v16873)
  t358 = (v16881 - v16875)
  t359 = (v16899 + v16897)
  t360 = (v16909 + v16875)
  t361 = (v16925 + v16917)
  t362 = (v16958 * v16960)
  t363 = (v16966 * v16960)
  t364 = (v16972 + v16968)
  t365 = (v16968 - v16982)
  t366 = (v16994 + v16986)
  t367 = (v17016 + v17008)
  t368 = (v17008 - v17026)
  t369 = (v17038 + v17030)
  t370 = (v17040 * v16873)
  t371 = (v17030 - v17048)
  t372 = (v17060 + v17052)
  t373 = (v17082 + v17074)
  t374 = (v16962 + v11515)
  t375 = (v17096 + v16982)
  t376 = (v17112 + v17026)
  t377 = (v17120 + v17048)
  t378 = (v17152 + v17144)
  t379 = (v17154 + v14976)
  t380 = zext<?>(v17246)
  t381 = zext<?>(v17257)
  t382 = (v17364 * v17362)
  t383 = (v17370 >> 0x20)
  t384 = (v17379 >> 0x3c)
  t385 = (v17372 >> (zext<64>(extract<7:0>(v17381)) & 0x3f))
  t386 = (v17388 ^ v17366)
  t387 = (v17395 * v17362)
  t388 = (v17402 ^ v17360)
  t389 = (v17413 * v17406)
  t390 = -(v17415)
  t391 = (v17431 * v17406)
  t392 = -(v17433)
  t393 = (v17449 * v17406)
  t394 = -(v17451)
  t395 = (v17467 * v17406)
  t396 = -(v17469)
  t397 = (v17485 * v17406)
  t398 = (v17491 ^ v17360)
  t399 = (v17493 ^ v17487)
  t400 = (v17507 * v17406)
  t401 = (v17513 - v17509)
  t402 = extract<63:56>(v2059)
  t403 = extract<55:48>(v2059)
  t404 = extract<47:40>(v2059)
  t405 = extract<39:32>(v2059)
  t406 = extract<31:24>(v2059)
  t407 = extract<23:16>(v2059)
  t408 = extract<15:8>(v2059)
  t409 = extract<63:56>(v2050)
  t410 = extract<55:48>(v2050)
  t411 = extract<47:40>(v2050)
  t412 = extract<39:32>(v2050)
  t413 = extract<31:24>(v2050)
  t414 = extract<23:16>(v2050)
  t415 = extract<15:8>(v2050)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2049)
  t431 = extract<55:48>(v2049)
  t432 = extract<47:40>(v2049)
  t433 = extract<39:32>(v2049)
  t434 = extract<31:24>(v2049)
  t435 = extract<23:16>(v2049)
  t436 = extract<15:8>(v2049)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2054)
  t445 = extract<55:48>(v2054)
  t446 = extract<47:40>(v2054)
  t447 = extract<39:32>(v2054)
  t448 = extract<31:24>(v2054)
  t449 = extract<23:16>(v2054)
  t450 = extract<15:8>(v2054)
  t451 = extract<63:56>(v2051)
  t452 = extract<55:48>(v2051)
  t453 = extract<47:40>(v2051)
  t454 = extract<39:32>(v2051)
  t455 = extract<31:24>(v2051)
  t456 = extract<23:16>(v2051)
  t457 = extract<15:8>(v2051)
  t458 = extract<63:56>(v2247)
  t459 = extract<55:48>(v2247)
  t460 = extract<47:40>(v2247)
  t461 = extract<39:32>(v2247)
  t462 = extract<31:24>(v2247)
  t463 = extract<23:16>(v2247)
  t464 = extract<15:8>(v2247)
  t465 = extract<63:56>(v2058)
  t466 = extract<55:48>(v2058)
  t467 = extract<47:40>(v2058)
  t468 = extract<39:32>(v2058)
  t469 = extract<31:24>(v2058)
  t470 = extract<23:16>(v2058)
  t471 = extract<15:8>(v2058)
  t472 = extract<63:56>(v2053)
  t473 = extract<55:48>(v2053)
  t474 = extract<47:40>(v2053)
  t475 = extract<39:32>(v2053)
  t476 = extract<31:24>(v2053)
  t477 = extract<23:16>(v2053)
  t478 = extract<15:8>(v2053)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v5936)
  t487 = extract<55:48>(v5936)
  t488 = extract<47:40>(v5936)
  t489 = extract<39:32>(v5936)
  t490 = extract<31:24>(v5936)
  t491 = extract<23:16>(v5936)
  t492 = extract<15:8>(v5936)
  t493 = extract<63:56>(v5965)
  t494 = extract<55:48>(v5965)
  t495 = extract<47:40>(v5965)
  t496 = extract<39:32>(v5965)
  t497 = extract<31:24>(v5965)
  t498 = extract<23:16>(v5965)
  t499 = extract<15:8>(v5965)
  t500 = extract<63:56>(v6006)
  t501 = extract<55:48>(v6006)
  t502 = extract<47:40>(v6006)
  t503 = extract<39:32>(v6006)
  t504 = extract<31:24>(v6006)
  t505 = extract<23:16>(v6006)
  t506 = extract<15:8>(v6006)
  t507 = extract<63:56>(v6019)
  t508 = extract<55:48>(v6019)
  t509 = extract<47:40>(v6019)
  t510 = extract<39:32>(v6019)
  t511 = extract<31:24>(v6019)
  t512 = extract<23:16>(v6019)
  t513 = extract<15:8>(v6019)
  t514 = extract<63:56>(v6032)
  t515 = extract<55:48>(v6032)
  t516 = extract<47:40>(v6032)
  t517 = extract<39:32>(v6032)
  t518 = extract<31:24>(v6032)
  t519 = extract<23:16>(v6032)
  t520 = extract<15:8>(v6032)
  t521 = extract<63:56>(v6045)
  t522 = extract<55:48>(v6045)
  t523 = extract<47:40>(v6045)
  t524 = extract<39:32>(v6045)
  t525 = extract<31:24>(v6045)
  t526 = extract<23:16>(v6045)
  t527 = extract<15:8>(v6045)
  t528 = extract<63:56>(v6110)
  t529 = extract<55:48>(v6110)
  t530 = extract<47:40>(v6110)
  t531 = extract<39:32>(v6110)
  t532 = extract<31:24>(v6110)
  t533 = extract<23:16>(v6110)
  t534 = extract<15:8>(v6110)
  t535 = extract<63:56>(v9838)
  t536 = extract<55:48>(v9838)
  t537 = extract<47:40>(v9838)
  t538 = extract<39:32>(v9838)
  t539 = extract<31:24>(v9838)
  t540 = extract<23:16>(v9838)
  t541 = extract<15:8>(v9838)
  t542 = extract<63:56>(v9986)
  t543 = extract<55:48>(v9986)
  t544 = extract<47:40>(v9986)
  t545 = extract<39:32>(v9986)
  t546 = extract<31:24>(v9986)
  t547 = extract<23:16>(v9986)
  t548 = extract<15:8>(v9986)
  t549 = extract<63:56>(v10067)
  t550 = extract<55:48>(v10067)
  t551 = extract<47:40>(v10067)
  t552 = extract<39:32>(v10067)
  t553 = extract<31:24>(v10067)
  t554 = extract<23:16>(v10067)
  t555 = extract<15:8>(v10067)
  t556 = extract<63:56>(v10151)
  t557 = extract<55:48>(v10151)
  t558 = extract<47:40>(v10151)
  t559 = extract<39:32>(v10151)
  t560 = extract<31:24>(v10151)
  t561 = extract<23:16>(v10151)
  t562 = extract<15:8>(v10151)
  t563 = extract<63:56>(v10195)
  t564 = extract<55:48>(v10195)
  t565 = extract<47:40>(v10195)
  t566 = extract<39:32>(v10195)
  t567 = extract<31:24>(v10195)
  t568 = extract<23:16>(v10195)
  t569 = extract<15:8>(v10195)
  t570 = extract<63:56>(v11488)
  t571 = extract<55:48>(v11488)
  t572 = extract<47:40>(v11488)
  t573 = extract<39:32>(v11488)
  t574 = extract<31:24>(v11488)
  t575 = extract<23:16>(v11488)
  t576 = extract<15:8>(v11488)
  t577 = extract<63:56>(v11546)
  t578 = extract<55:48>(v11546)
  t579 = extract<47:40>(v11546)
  t580 = extract<39:32>(v11546)
  t581 = extract<31:24>(v11546)
  t582 = extract<23:16>(v11546)
  t583 = extract<15:8>(v11546)
  t584 = extract<31:0>((0x78 + v11517))
  t585 = (v11740 & 0x1ffffff)
  t586 = extract<63:56>(v11755)
  t587 = extract<55:48>(v11755)
  t588 = extract<47:40>(v11755)
  t589 = extract<39:32>(v11755)
  t590 = extract<31:24>(v11755)
  t591 = extract<23:16>(v11755)
  t592 = extract<15:8>(v11755)
  t593 = (v11745 - 0x78)
  t594 = (extract<31:0>(v11755) + extract<31:0>(v11788))
  t595 = extract<63:56>(v11817)
  t596 = extract<55:48>(v11817)
  t597 = extract<47:40>(v11817)
  t598 = extract<39:32>(v11817)
  t599 = extract<31:24>(v11817)
  t600 = extract<23:16>(v11817)
  t601 = extract<15:8>(v11817)
  t602 = (v11790 & 0x1ffffff)
  t603 = (extract<31:0>(v11851) & extract<31:0>(v11788))
  t604 = (v11853 + extract<31:0>(v11824))
  t605 = extract<63:56>(v12056)
  t606 = extract<55:48>(v12056)
  t607 = extract<47:40>(v12056)
  t608 = extract<39:32>(v12056)
  t609 = extract<31:24>(v12056)
  t610 = extract<23:16>(v12056)
  t611 = extract<15:8>(v12056)
  t612 = extract<63:56>(v12295)
  t613 = extract<55:48>(v12295)
  t614 = extract<47:40>(v12295)
  t615 = extract<39:32>(v12295)
  t616 = extract<31:24>(v12295)
  t617 = extract<23:16>(v12295)
  t618 = extract<15:8>(v12295)
  t619 = (v12527 - 0x10)
  t620 = (extract<31:0>(v12570) + zext<?>(v12579))
  t621 = extract<63:56>(v12601)
  t622 = extract<55:48>(v12601)
  t623 = extract<47:40>(v12601)
  t624 = extract<39:32>(v12601)
  t625 = extract<31:24>(v12601)
  t626 = extract<23:16>(v12601)
  t627 = extract<15:8>(v12601)
  t628 = extract<63:56>(v12521)
  t629 = extract<55:48>(v12521)
  t630 = extract<47:40>(v12521)
  t631 = extract<39:32>(v12521)
  t632 = extract<31:24>(v12521)
  t633 = extract<23:16>(v12521)
  t634 = extract<15:8>(v12521)
  t635 = extract<63:56>(v12667)
  t636 = extract<55:48>(v12667)
  t637 = extract<47:40>(v12667)
  t638 = extract<39:32>(v12667)
  t639 = extract<31:24>(v12667)
  t640 = extract<23:16>(v12667)
  t641 = extract<15:8>(v12667)
  t642 = extract<63:56>(v12686)
  t643 = extract<55:48>(v12686)
  t644 = extract<47:40>(v12686)
  t645 = extract<39:32>(v12686)
  t646 = extract<31:24>(v12686)
  t647 = extract<23:16>(v12686)
  t648 = extract<15:8>(v12686)
  t649 = extract<31:0>(v12739)
  t650 = extract<31:0>(v12816)
  t651 = extract<31:0>(v12889)
  t652 = extract<63:56>(v11517)
  t653 = extract<55:48>(v11517)
  t654 = extract<47:40>(v11517)
  t655 = extract<39:32>(v11517)
  t656 = extract<31:24>(v11517)
  t657 = extract<23:16>(v11517)
  t658 = extract<15:8>(v11517)
  t659 = extract<31:0>(v12974)
  t660 = extract<31:0>(v13077)
  t661 = (v13116 - v13123)
  t662 = (extract<31:0>(v13142) & extract<31:0>(v13058))
  t663 = extract<63:56>(v13208)
  t664 = extract<55:48>(v13208)
  t665 = extract<47:40>(v13208)
  t666 = extract<39:32>(v13208)
  t667 = extract<31:24>(v13207)
  t668 = extract<23:16>(v13207)
  t669 = extract<15:8>(v13207)
  t670 = extract<31:0>(v13670)
  t671 = extract<63:56>(v13715)
  t672 = extract<55:48>(v13715)
  t673 = extract<47:40>(v13715)
  t674 = extract<39:32>(v13715)
  t675 = extract<31:24>(v13715)
  t676 = extract<23:16>(v13715)
  t677 = extract<15:8>(v13715)
  t678 = extract<31:0>(v13753)
  t679 = extract<63:56>(v13861)
  t680 = extract<55:48>(v13861)
  t681 = extract<47:40>(v13861)
  t682 = extract<39:32>(v13861)
  t683 = extract<31:24>(v13861)
  t684 = extract<23:16>(v13861)
  t685 = extract<15:8>(v13861)
  t686 = (v13876 - v13883)
  t687 = ((v13891 == 0) ? 0x1 : 0x0)
  t688 = ((v13891 == 1) ? 0x1 : 0x0)
  t689 = extract<31:0>(v13922)
  t690 = (v13961 - v13968)
  t691 = extract<63:56>(v14006)
  t692 = extract<55:48>(v14006)
  t693 = extract<47:40>(v14006)
  t694 = extract<39:32>(v14006)
  t695 = extract<31:24>(v14006)
  t696 = extract<23:16>(v14006)
  t697 = extract<15:8>(v14006)
  t698 = extract<63:56>(v14021)
  t699 = extract<55:48>(v14021)
  t700 = extract<47:40>(v14021)
  t701 = extract<39:32>(v14021)
  t702 = extract<31:24>(v14021)
  t703 = extract<23:16>(v14021)
  t704 = extract<15:8>(v14021)
  t705 = extract<63:56>(v14034)
  t706 = extract<55:48>(v14034)
  t707 = extract<47:40>(v14034)
  t708 = extract<39:32>(v14034)
  t709 = extract<31:24>(v14034)
  t710 = extract<23:16>(v14034)
  t711 = extract<15:8>(v14034)
  t712 = extract<63:56>(v14047)
  t713 = extract<55:48>(v14047)
  t714 = extract<47:40>(v14047)
  t715 = extract<39:32>(v14047)
  t716 = extract<31:24>(v14047)
  t717 = extract<23:16>(v14047)
  t718 = extract<15:8>(v14047)
  t719 = extract<63:56>(v14060)
  t720 = extract<55:48>(v14060)
  t721 = extract<47:40>(v14060)
  t722 = extract<39:32>(v14060)
  t723 = extract<31:24>(v14060)
  t724 = extract<23:16>(v14060)
  t725 = extract<15:8>(v14060)
  t726 = extract<31:0>(v14047)
  t727 = ((v13983 == 0) ? 0x1 : 0x0)
  t728 = extract<31:0>(v14185)
  t729 = extract<31:0>(v13897)
  t730 = (v14273 - v14280)
  t731 = extract<31:0>(v14297)
  t732 = extract<31:0>(v14325)
  t733 = extract<63:56>(v14364)
  t734 = extract<55:48>(v14364)
  t735 = extract<47:40>(v14364)
  t736 = extract<39:32>(v14364)
  t737 = extract<31:24>(v14364)
  t738 = extract<23:16>(v14364)
  t739 = extract<15:8>(v14364)
  t740 = ((((v13891 == 1) ? 0x1 : 0x0) & ((v13983 == 1) ? 0x1 : 0x0)) & 0x1)
  t741 = zext<?>(v14632)
  t742 = (v14633 & extract<31:0>(v14297))
  t743 = extract<63:56>(v14637)
  t744 = extract<55:48>(v14637)
  t745 = extract<47:40>(v14637)
  t746 = extract<39:32>(v14637)
  t747 = extract<31:24>(v14636)
  t748 = extract<23:16>(v14636)
  t749 = extract<15:8>(v14636)
  t750 = extract<63:56>(v14976)
  t751 = extract<55:48>(v14976)
  t752 = extract<47:40>(v14976)
  t753 = extract<39:32>(v14976)
  t754 = extract<31:24>(v14976)
  t755 = extract<23:16>(v14976)
  t756 = extract<15:8>(v14976)
  t757 = extract<63:56>(v15143)
  t758 = extract<55:48>(v15143)
  t759 = extract<47:40>(v15143)
  t760 = extract<39:32>(v15143)
  t761 = extract<31:24>(v15143)
  t762 = extract<23:16>(v15143)
  t763 = extract<15:8>(v15143)
  t764 = extract<31:0>((0x70 + v15006))
  t765 = (v15229 & 0x1ffffff)
  t766 = extract<63:56>(v15235)
  t767 = extract<55:48>(v15235)
  t768 = extract<47:40>(v15235)
  t769 = extract<39:32>(v15235)
  t770 = extract<31:24>(v15234)
  t771 = extract<23:16>(v15234)
  t772 = extract<15:8>(v15234)
  t773 = (v15234 >> 0x4)
  t774 = (v15234 - 0x70)
  t775 = extract<31:0>(v15273)
  t776 = (extract<31:0>(v15282) + extract<31:0>(v15273))
  t777 = (v15284 << 0x15)
  t778 = (v15295 | v15255)
  t779 = (v15303 & 0xfff000)
  t780 = (v15303 & 0xfff)
  t781 = (v15313 >> 0xc)
  t782 = (v15329 * 0xc8f)
  t783 = (v15337 << 0xc)
  t784 = (v15321 * 0xc8f)
  t785 = (v15344 + v15352)
  t786 = extract<31:0>((v15322 + (v15322 * 0x2)))
  t787 = (v15366 << 0xc)
  t788 = (v15371 + v15357)
  t789 = (v15357 & 0xffffff)
  t790 = (v15379 & 0xffffff)
  t791 = (v15337 >> 0xc)
  t792 = (v15366 >> 0xc)
  t793 = (v15284 >> 0x3)
  t794 = (v15426 & 0xf)
  t795 = (v15434 * 0xc8f)
  t796 = (v15352 - v15392)
  t797 = extract<31:0>((v15330 + (v15330 * 0x2)))
  t798 = (v15442 + v15462)
  t799 = (v15467 + v15416)
  t800 = (v15476 + v15408)
  t801 = (v15400 - v15392)
  t802 = ((v15485 + extract<31:0>(v15465)) + zext<?>(v15496))
  t803 = (v15502 << 0x18)
  t804 = (v15513 | v15400)
  t805 = (v15521 | 0x3ffc)
  t806 = (v15521 - v15533)
  t807 = (v15521 & 0x1ffffff)
  t808 = (v15521 + 0x3ffc)
  t809 = (0x3ffc + v15543)
  t810 = (v15573 & 0x1ffffff)
  t811 = (v15573 & 0x8000)
  t812 = -(v15594)
  t813 = extract<31:0>((v15544 + v15603))
  t814 = (v15611 + 0xbffc)
  t815 = extract<31:0>((0xbffc + v15544))
  t816 = (v15623 & 0x1ffffff)
  t817 = (v15614 & 0x1ffffff)
  t818 = (v15564 & 0x1ffffff)
  t819 = (v15556 - v15644)
  t820 = (v15628 - 0x8000)
  t821 = (v15584 - v15644)
  t822 = concat(0x0, v12667)
  t823 = concat(0x0, v12686)
  t824 = concat(v12686, v12667)
  t825 = extract<7:0>(v12686)
  t826 = extract<31:0>(v15667)
  t827 = (v15764 - extract<31:0>(v15739))
  t828 = (v15628 - v15636)
  t829 = extract<31:0>((v15768 + v15684))
  t830 = (v15784 - zext<?>(v15778))
  t831 = extract<63:56>(v15800)
  t832 = extract<55:48>(v15800)
  t833 = extract<47:40>(v15800)
  t834 = extract<39:32>(v15800)
  t835 = extract<31:24>(v15800)
  t836 = extract<23:16>(v15800)
  t837 = extract<15:8>(v15800)
  t838 = (v15502 >> 0x1)
  t839 = (v15829 & 0x7f)
  t840 = (extract<31:0>(v15667) + v15837)
  t841 = (extract<31:0>(v15868) & extract<31:0>(v15684))
  t842 = (v15767 - v15845)
  t843 = extract<31:0>(v15739)
  t844 = (v15902 + v15837)
  t845 = (extract<31:0>(v15914) & extract<31:0>(v15739))
  t846 = (v15916 | extract<31:0>(v15893))
  t847 = (v15784 - v15789)
  t848 = (v15845 - v15837)
  t849 = extract<63:56>(v15958)
  t850 = extract<55:48>(v15958)
  t851 = extract<47:40>(v15958)
  t852 = extract<39:32>(v15958)
  t853 = extract<31:24>(v15958)
  t854 = extract<23:16>(v15958)
  t855 = extract<15:8>(v15958)
  t856 = extract<63:56>(v15221)
  t857 = extract<55:48>(v15221)
  t858 = extract<47:40>(v15221)
  t859 = extract<39:32>(v15221)
  t860 = extract<31:24>(v15221)
  t861 = extract<23:16>(v15221)
  t862 = extract<15:8>(v15221)
  t863 = (extract<31:0>(v15971) - extract<31:0>(v15940))
  t864 = extract<63:56>(v16183)
  t865 = extract<55:48>(v16183)
  t866 = extract<47:40>(v16183)
  t867 = extract<39:32>(v16183)
  t868 = extract<31:24>(v16183)
  t869 = extract<23:16>(v16183)
  t870 = extract<15:8>(v16183)
  t871 = extract<63:56>(v15285)
  t872 = extract<55:48>(v15285)
  t873 = extract<47:40>(v15285)
  t874 = extract<39:32>(v15285)
  t875 = extract<31:24>(v15284)
  t876 = extract<23:16>(v15284)
  t877 = extract<15:8>(v15284)
  t878 = (v15284 & 0x1ffffff)
  t879 = (extract<31:0>(v16236) & extract<31:0>(v15273))
  t880 = (v16238 + extract<31:0>(v11817))
  t881 = extract<63:56>(v16336)
  t882 = extract<55:48>(v16336)
  t883 = extract<47:40>(v16336)
  t884 = extract<39:32>(v16336)
  t885 = extract<31:24>(v16336)
  t886 = extract<23:16>(v16336)
  t887 = extract<15:8>(v16336)
  t888 = (0x36 & ((((v14295 == 0) ? 0x1 : 0x0) | ((v13983 == 0) ? 0x1 : 0x0)) | ((v13891 == 0) ? 0x1 : 0x0)))
  t889 = zext<?>(v16412)
  t890 = extract<63:56>(v16429)
  t891 = extract<55:48>(v16429)
  t892 = extract<47:40>(v16429)
  t893 = extract<39:32>(v16429)
  t894 = extract<31:24>(v16429)
  t895 = extract<23:16>(v16429)
  t896 = extract<15:8>(v16429)
  t897 = extract<63:56>(v16508)
  t898 = extract<55:48>(v16508)
  t899 = extract<47:40>(v16508)
  t900 = extract<39:32>(v16508)
  t901 = extract<31:24>(v16508)
  t902 = extract<23:16>(v16508)
  t903 = extract<15:8>(v16508)
  t904 = (v15284 << 0x19)
  t905 = (v16540 | v15234)
  t906 = (v16548 >> 0x8)
  t907 = ((((v14295 == 1) ? 0x1 : 0x0) & ((v13891 == 1) ? 0x1 : 0x0)) & 0x1)
  t908 = zext<?>(v16693)
  t909 = (extract<31:0>(v16697) & v16694)
  t910 = (v16699 | 0x1)
  t911 = extract<63:56>(v16500)
  t912 = extract<55:48>(v16500)
  t913 = extract<47:40>(v16500)
  t914 = extract<39:32>(v16500)
  t915 = extract<31:24>(v16500)
  t916 = extract<23:16>(v16500)
  t917 = extract<15:8>(v16500)
  t918 = extract<63:56>(v16635)
  t919 = extract<55:48>(v16635)
  t920 = extract<47:40>(v16635)
  t921 = extract<39:32>(v16635)
  t922 = extract<31:24>(v16635)
  t923 = extract<23:16>(v16635)
  t924 = extract<15:8>(v16635)
  t925 = extract<63:56>(v16810)
  t926 = extract<55:48>(v16810)
  t927 = extract<47:40>(v16810)
  t928 = extract<39:32>(v16810)
  t929 = extract<31:24>(v16810)
  t930 = extract<23:16>(v16810)
  t931 = extract<15:8>(v16810)
  t932 = extract<63:56>(v16802)
  t933 = extract<55:48>(v16802)
  t934 = extract<47:40>(v16802)
  t935 = extract<39:32>(v16802)
  t936 = extract<31:24>(v16802)
  t937 = extract<23:16>(v16802)
  t938 = extract<15:8>(v16802)
  t939 = extract<63:56>(v16939)
  t940 = extract<55:48>(v16939)
  t941 = extract<47:40>(v16939)
  t942 = extract<39:32>(v16939)
  t943 = extract<31:24>(v16939)
  t944 = extract<23:16>(v16939)
  t945 = extract<15:8>(v16939)
  t946 = concat(v16528, v16529, v16530, v16531, v16532, v16533, v16534, v16535, v16748, v16749, v16750, v16751, v16752, v16753, v16754, v16755)
  t947 = concat(v16830, v16831, v16832, v16833, v16834, v16835, v16836, v16837, v16841, v16842, v16843, v16844, v16845, v16846, v16847, v16848)
  t948 = extract<63:56>(v17220)
  t949 = extract<55:48>(v17220)
  t950 = extract<47:40>(v17220)
  t951 = extract<39:32>(v17220)
  t952 = extract<31:24>(v17220)
  t953 = extract<23:16>(v17220)
  t954 = extract<15:8>(v17220)
  t955 = extract<63:56>(v17224)
  t956 = extract<55:48>(v17224)
  t957 = extract<47:40>(v17224)
  t958 = extract<39:32>(v17224)
  t959 = extract<31:24>(v17224)
  t960 = extract<23:16>(v17224)
  t961 = extract<15:8>(v17224)
  t962 = extract<63:56>(v17240)
  t963 = extract<55:48>(v17240)
  t964 = extract<47:40>(v17240)
  t965 = extract<39:32>(v17240)
  t966 = extract<31:24>(v17240)
  t967 = extract<23:16>(v17240)
  t968 = extract<15:8>(v17240)
  t969 = extract<63:56>(v17198)
  t970 = extract<55:48>(v17198)
  t971 = extract<47:40>(v17198)
  t972 = extract<39:32>(v17198)
  t973 = extract<31:24>(v17198)
  t974 = extract<23:16>(v17198)
  t975 = extract<15:8>(v17198)
  t976 = extract<63:56>(v17232)
  t977 = extract<55:48>(v17232)
  t978 = extract<47:40>(v17232)
  t979 = extract<39:32>(v17232)
  t980 = extract<31:24>(v17232)
  t981 = extract<23:16>(v17232)
  t982 = extract<15:8>(v17232)
  t983 = extract<7:0>(v17509)
  t984 = (0x2 * extract<7:0>(v17509))
  t985 = (0x3 * extract<7:0>(v17509))
  t986 = (0x4 * extract<7:0>(v17509))
  t987 = (0x5 * extract<7:0>(v17509))
  t988 = (0x6 * extract<7:0>(v17509))
  t989 = (0x7 * extract<7:0>(v17509))
  t990 = (0x8 * extract<7:0>(v17509))
  t991 = (0x9 * extract<7:0>(v17509))
  t992 = (0xa * extract<7:0>(v17509))
  t993 = (0xb * extract<7:0>(v17509))
  t994 = (0xc * extract<7:0>(v17509))
  t995 = (0xd * extract<7:0>(v17509))
  t996 = (0xe * extract<7:0>(v17509))
  t997 = (0xf * extract<7:0>(v17509))
  t998 = (0x10 * extract<7:0>(v17509))
  t999 = (0x11 * extract<7:0>(v17509))
  t1000 = (0x12 * extract<7:0>(v17509))
  t1001 = (0x13 * extract<7:0>(v17509))
  t1002 = (0x14 * extract<7:0>(v17509))
  t1003 = (0x15 * extract<7:0>(v17509))
  t1004 = (0x16 * extract<7:0>(v17509))
  t1005 = (0x17 * extract<7:0>(v17509))
  t1006 = (0x18 * extract<7:0>(v17509))
  t1007 = (0x19 * extract<7:0>(v17509))
  t1008 = (0x1a * extract<7:0>(v17509))
  t1009 = (0x1b * extract<7:0>(v17509))
  t1010 = (0x1c * extract<7:0>(v17509))
  t1011 = (0x1d * extract<7:0>(v17509))
  t1012 = (0x1e * extract<7:0>(v17509))
  t1013 = (0x1f * extract<7:0>(v17509))
  t1014 = (0x20 * extract<7:0>(v17509))
  t1015 = (0x21 * extract<7:0>(v17509))
  t1016 = (0x22 * extract<7:0>(v17509))
  t1017 = (0x23 * extract<7:0>(v17509))
  t1018 = (0x24 * extract<7:0>(v17509))
  t1019 = (0x25 * extract<7:0>(v17509))
  t1020 = (0x26 * extract<7:0>(v17509))
  t1021 = (0x27 * extract<7:0>(v17509))
  t1022 = (0x28 * extract<7:0>(v17509))
  t1023 = (0x29 * extract<7:0>(v17509))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c2b69d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181026a23: mov rbp, rsp
    rbp = v2770;

    // 0x181026a2d: mov rdi, r12
    rdi = v2673;

    // 0x181026a37: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x181026a49: mov rcx, r15
    rcx = v2805;

    // 0x181026a56: mov rsi, r15
    rsi = v2805;

    // 0x181026a68: mov r10, r12
    r10 = v2849;

    // 0x181026a83: mov r8, r15
    r8 = v2805;

    // 0x181026a86: xor r8, rdx
    r8 = v2883;

    // 0x181026a8d: mov rax, r8
    rax = v2894;

    // 0x181026a94: mov r9, qword ptr [rdi + 0x198]
    r9 = v2731;

    // 0x181026aa6: mov rdi, r8
    rdi = v2894;

    // 0x181026ab4: or rsi, r10
    rsi = v2853;

    // 0x181026ac1: mov rbx, r15
    rbx = v2805;

    // 0x181026ac4: xor rbx, r11
    rbx = v2953;

    // 0x181026acb: mov rax, rbx
    rax = v2964;

    // 0x181026ad2: mov r10, rbx
    r10 = v2964;

    // 0x181026afb: mov r8, r15
    r8 = v2805;

    // 0x181026afe: xor r8, rdx
    r8 = v3026;

    // 0x181026b05: mov rax, r8
    rax = v3037;

    // 0x181026b0c: mov r11, r8
    r11 = v3037;

    // 0x181026b66: mov r11, r15
    r11 = v2805;

    // 0x181026b69: xor r11, r10
    r11 = v3138;

    // 0x181026b70: mov rax, r11
    rax = v3149;

    // 0x181026b77: mov r14, r11
    r14 = v3149;

    // 0x181026bae: add rdx, rsi
    rdx = v2946;

    // 0x181026bff: mov rcx, r15
    rcx = v2805;

    // 0x181026c23: or rsi, rax
    rsi = v3348;

    // 0x181026c28: mov rax, r15
    rax = v2805;

    // 0x181026c4d: or rsi, rax
    rsi = v3481;

    // 0x181026c5a: mov r10, r15
    r10 = v2805;

    // 0x181026c5d: xor r10, rdx
    r10 = v3495;

    // 0x181026c64: mov rax, r10
    rax = v3506;

    // 0x181026c74: mov r8, r10
    r8 = v3506;

    // 0x181026c92: mov r10, r15
    r10 = v2805;

    // 0x181026c95: xor r10, rdi
    r10 = v3567;

    // 0x181026c9c: mov rax, r10
    rax = v3578;

    // 0x181026ca3: mov rdx, r10
    rdx = v3578;

    // 0x181026ce9: mov r10, r15
    r10 = v2805;

    // 0x181026cec: xor r10, r8
    r10 = v3665;

    // 0x181026cf3: mov rax, r10
    rax = v3676;

    // 0x181026cfa: mov r11, r10
    r11 = v3676;

    // 0x181026d40: mov r10, r15
    r10 = v2805;

    // 0x181026d43: xor r10, r8
    r10 = v3770;

    // 0x181026d4a: mov rax, r10
    rax = v3781;

    // 0x181026d51: mov r11, r10
    r11 = v3781;

    // 0x181026d92: imul rdi, rax
    rdi = v3624;

    // 0x181026d96: mov r8, qword ptr [rbp - 0x28]
    r8 = v3236;

    // 0x181026d9d: add rsi, rdi
    rsi = v3882;

    // 0x181026da0: imul rsi, r13
    rsi = v3896;

    // 0x181026db4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2907;

    // 0x181026dd7: mov r13, rcx
    r13 = v3968;

    // 0x181026de8: mov rcx, r15
    rcx = v2805;

    // 0x181026df5: mov rbx, r15
    rbx = v2805;

    // 0x181026e0e: or rbx, r12
    rbx = v4025;

    // 0x181026e1b: mov r11, r15
    r11 = v2805;

    // 0x181026e1e: xor r11, r9
    r11 = v4062;

    // 0x181026e25: mov rax, r11
    rax = v4073;

    // 0x181026e33: mov r10, r11
    r10 = v4073;

    // 0x181026e52: mov r11, r15
    r11 = v2805;

    // 0x181026e55: xor r11, r9
    r11 = v4126;

    // 0x181026e5c: mov rax, r11
    rax = v4137;

    // 0x181026e63: mov rdx, r11
    rdx = v4137;

    // 0x181026e85: mov rdi, rdx
    rdi = v4177;

    // 0x181026eab: mov r11, r15
    r11 = v2805;

    // 0x181026eae: xor r11, r10
    r11 = v4226;

    // 0x181026eb5: mov rax, r11
    rax = v4237;

    // 0x181026ebc: mov r12, r11
    r12 = v4237;

    // 0x181026ed1: xor r12, r11
    r12 = v4237;

    // 0x181026ef4: mov r14, rcx
    r14 = v4322;

    // 0x181026f08: mov r11, r15
    r11 = v2805;

    // 0x181026f0b: xor r11, r10
    r11 = v4337;

    // 0x181026f12: mov rax, r11
    rax = v4348;

    // 0x181026f19: mov r12, r11
    r12 = v4348;

    // 0x181026f26: xor r12, r11
    r12 = v4348;

    // 0x181026f5c: add rbx, r9
    rbx = v4434;

    // 0x181026f75: mov rdx, rax
    rdx = v4481;

    // 0x181026f78: mov rax, qword ptr [rbp - 0x10]
    rax = v3357;

    // 0x181026f85: or rdx, rax
    rdx = v4496;

    // 0x181026f8d: mov rax, qword ptr [rbp - 0x30]
    rax = v3436;

    // 0x181026faa: mov rdi, rdx
    rdi = v4560;

    // 0x181026fb7: mov r10, r15
    r10 = v2805;

    // 0x181026fba: xor r10, r9
    r10 = v4569;

    // 0x181026fc1: mov rax, r10
    rax = v4580;

    // 0x181026fc8: mov rsi, r10
    rsi = v4580;

    // 0x181026fdb: or rdi, r11
    rdi = v4567;

    // 0x181026fec: mov r12, r15
    r12 = v2805;

    // 0x181026fef: xor r12, r11
    r12 = v4633;

    // 0x181026ff6: mov rax, r12
    rax = v4644;

    // 0x181026ffd: mov r13, r12
    r13 = v4644;

    // 0x181027022: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x181027029: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x18102705f: mov r12, r15
    r12 = v2805;

    // 0x181027062: xor r12, r10
    r12 = v4756;

    // 0x181027069: mov rax, r12
    rax = v4767;

    // 0x181027070: mov r13, r12
    r13 = v4767;

    // 0x18102707a: shr r13, cl
    r13 = v4784;

    // 0x1810270bb: mov rax, r15
    rax = v2805;

    // 0x1810270be: xor rax, r11
    rax = v4874;

    // 0x1810270c5: mov r10, rax
    r10 = v4885;

    // 0x1810270cc: mov r13, rax
    r13 = v4885;

    // 0x181027119: mov r10, r15
    r10 = v2805;

    // 0x18102711c: xor r10, r13
    r10 = v4988;

    // 0x181027123: mov rax, r10
    rax = v4999;

    // 0x18102712a: mov r12, r10
    r12 = v4999;

    // 0x181027149: mov rax, r15
    rax = v2805;

    // 0x18102714c: xor rax, r10
    rax = v5041;

    // 0x181027153: mov rdx, rax
    rdx = v5052;

    // 0x18102715a: mov rsi, rax
    rsi = v5052;

    // 0x181027176: mov rax, qword ptr [rbp - 0x20]
    rax = v3313;

    // 0x181027183: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3864;

    // 0x181027190: mov rdi, rax
    rdi = v5102;

    // 0x1810271c2: mov r10, r15
    r10 = v2805;

    // 0x1810271c5: xor r10, rdx
    r10 = v5189;

    // 0x1810271cc: mov rax, r10
    rax = v5200;

    // 0x1810271d3: mov r13, r10
    r13 = v5200;

    // 0x181027220: mov r10, r15
    r10 = v2805;

    // 0x181027223: xor r10, rdx
    r10 = v5307;

    // 0x18102722a: mov rax, r10
    rax = v5318;

    // 0x181027231: mov r13, r10
    r13 = v5318;

    // 0x181027283: mov rdx, r15
    rdx = v2805;

    // 0x181027286: xor rdx, r12
    rdx = v5427;

    // 0x18102728d: mov rax, rdx
    rax = v5438;

    // 0x181027294: mov r13, rdx
    r13 = v5438;

    // 0x1810272b3: mov r10, r15
    r10 = v2805;

    // 0x1810272b6: xor r10, rdi
    r10 = v5480;

    // 0x1810272bd: mov rax, r10
    rax = v5491;

    // 0x1810272c4: mov rsi, r10
    rsi = v5491;

    // 0x1810272d2: shr rsi, cl
    rsi = v5510;

    // 0x1810272e0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3968;

    // 0x1810272ed: mov r8, rcx
    r8 = v5541;

    // 0x18102731f: mov r13, r15
    r13 = v2805;

    // 0x181027322: xor r13, rdi
    r13 = v5607;

    // 0x181027329: mov rax, r13
    rax = v5618;

    // 0x181027330: mov r10, r13
    r10 = v5618;

    // 0x18102733d: xor r10, r13
    r10 = v5618;

    // 0x181027377: mov rax, r15
    rax = v2805;

    // 0x18102737a: xor rax, r8
    rax = v5715;

    // 0x181027381: mov r11, rax
    r11 = v5726;

    // 0x181027388: mov r10, rax
    r10 = v5726;

    // 0x1810273ad: mov rax, qword ptr [rbp - 0x28]
    rax = v3236;

    // 0x1810273b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3904;

    // 0x1810273d6: or r9, qword ptr [rbp - 0xb8]
    r9 = v4754;

    // 0x1810273e4: or r9, qword ptr [rbp - 0x98]
    r9 = v5838;

    // 0x1810273eb: or r14, rcx
    r14 = v5813;

    // 0x1810273fd: or r14, rcx
    r14 = v5870;

    // 0x18102740e: or r9, qword ptr [rbp - 0xd0]
    r9 = v5901;

    // 0x181027415: or r9, r14
    r9 = v5908;

    // 0x181027422: imul rcx, r9
    rcx = v5922;

    // 0x181027435: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x18102743c: add rsi, qword ptr [rdx + 0xb8]
    rsi = t1;

    // 0x181027457: imul rsi, qword ptr [rdx + 0xc8]
    rsi = v2051;

    // 0x181027466: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x181027470: mov r12, qword ptr [rdx + 0x50]
    r12 = v2234;

    // 0x181027478: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x181027483: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x181027491: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x18102749f: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x1810274e5: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x1810274fe: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4970;

    // 0x18102751a: mov rax, rsi
    rax = v6129;

    // 0x18102752e: add rdx, rcx
    rdx = v6155;

    // 0x181027531: sub rax, r15
    rax = v6148;

    // 0x18102753b: sbb rdx, 0
    rdx = v6159;

    // 0x181027546: add rdi, rax
    rdi = v6167;

    // 0x181027561: mov rax, r8
    rax = v6243;

    // 0x181027564: sub rax, r15
    rax = v6245;

    // 0x181027567: mov rsi, r15
    rsi = v2805;

    // 0x18102756a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3214;

    // 0x18102756e: mov rcx, r11
    rcx = v6257;

    // 0x181027575: mov r15, qword ptr [rbp - 0x58]
    r15 = v3864;

    // 0x181027579: mov rdx, r15
    rdx = v6265;

    // 0x18102757c: imul rdx, rax
    rdx = v6247;

    // 0x181027580: sub rdx, rcx
    rdx = v6269;

    // 0x181027583: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4427;

    // 0x18102758b: sub rax, rcx
    rax = v6283;

    // 0x18102758e: add rcx, rsi
    rcx = v6255;

    // 0x181027591: mov rbx, rsi
    rbx = v6255;

    // 0x181027594: mov r10, qword ptr [rbp - 0x20]
    r10 = v3313;

    // 0x181027598: imul rdx, r10
    rdx = v6273;

    // 0x18102759c: add rcx, rdx
    rcx = v6307;

    // 0x1810275ac: mov r14, qword ptr [rbp - 0x18]
    r14 = v2907;

    // 0x1810275d0: imul r9, r10
    r9 = v6357;

    // 0x181027607: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3968;

    // 0x18102760f: add rsi, r10
    rsi = v6422;

    // 0x181027622: mov rcx, rax
    rcx = v6470;

    // 0x181027639: mov r12, qword ptr [rbp - 0x88]
    r12 = v2831;

    // 0x18102764a: or rdx, rcx
    rdx = v6476;

    // 0x18102764d: mov r10, r8
    r10 = v6243;

    // 0x181027650: mov rsi, r8
    rsi = v6243;

    // 0x18102765a: add rsi, rdx
    rsi = v6510;

    // 0x181027670: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3357;

    // 0x18102767d: or r9, rcx
    r9 = v6545;

    // 0x181027689: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3436;

    // 0x1810276a5: or r9, rcx
    r9 = v6626;

    // 0x1810276a8: mov r11, r10
    r11 = v6517;

    // 0x1810276ab: mov rcx, r10
    rcx = v6517;

    // 0x1810276b1: imul rcx, r15
    rcx = v6644;

    // 0x1810276b8: add r9, rcx
    r9 = v6652;

    // 0x1810276bb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3313;

    // 0x1810276bf: imul r9, rdx
    r9 = v6664;

    // 0x1810276d0: mov r15, qword ptr [rbp - 0x120]
    r15 = v3987;

    // 0x1810276da: mov r10, qword ptr [rbp - 0x78]
    r10 = v4007;

    // 0x1810276e6: or r10, rax
    r10 = v6680;

    // 0x1810276e9: mov rax, r11
    rax = v6640;

    // 0x1810276f6: add r10, rax
    r10 = v6731;

    // 0x181027723: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3968;

    // 0x181027737: mov rax, qword ptr [rbp - 0x68]
    rax = v6303;

    // 0x18102773f: mov rcx, rdx
    rcx = v6870;

    // 0x18102775e: or r14, rcx
    r14 = v6876;

    // 0x181027768: mov rcx, rbx
    rcx = v6915;

    // 0x181027773: add rcx, r14
    rcx = v6908;

    // 0x181027785: mov r14, qword ptr [rbp - 0x10]
    r14 = v3357;

    // 0x181027794: or r12, r14
    r12 = v6943;

    // 0x18102779d: mov rax, qword ptr [rbp - 0x30]
    rax = v3436;

    // 0x1810277c1: or r12, rsi
    r12 = v7030;

    // 0x1810277c4: mov rsi, rbx
    rsi = v6915;

    // 0x1810277ca: mov r13, qword ptr [rbp - 0x58]
    r13 = v3864;

    // 0x1810277ce: imul rsi, r13
    rsi = v7046;

    // 0x1810277d5: add r12, rsi
    r12 = v7056;

    // 0x1810277d8: mov r14, qword ptr [rbp - 0x20]
    r14 = v3313;

    // 0x1810277dc: imul r12, r14
    r12 = v7068;

    // 0x1810277f0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4007;

    // 0x1810277ff: or rsi, rdx
    rsi = v7084;

    // 0x181027802: mov rax, rbx
    rax = v6915;

    // 0x181027805: mov r15, rbx
    r15 = v6915;

    // 0x181027813: add rsi, rax
    rsi = v7139;

    // 0x18102781d: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x18102785c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3968;

    // 0x181027872: mov r10, rdx
    r10 = v7250;

    // 0x181027896: mov r9, rbx
    r9 = v6915;

    // 0x181027899: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4615;

    // 0x1810278a0: imul r9, r13
    r9 = v7310;

    // 0x1810278a4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3272;

    // 0x1810278ab: or rsi, r10
    rsi = v7270;

    // 0x1810278b5: mov r10, rax
    r10 = v7331;

    // 0x1810278c9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6303;

    // 0x1810278e1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3357;

    // 0x1810278e9: mov r11, r10
    r11 = v7406;

    // 0x1810278f0: or rcx, r11
    rcx = v7380;

    // 0x181027904: mov r12, qword ptr [rbp - 0x30]
    r12 = v3436;

    // 0x18102791c: or rcx, r11
    rcx = v7466;

    // 0x18102791f: mov r9, r15
    r9 = v7129;

    // 0x181027925: imul r9, r13
    r9 = v7482;

    // 0x181027929: mov r10, rax
    r10 = v7331;

    // 0x181027941: mov rdi, rbx
    rdi = v7374;

    // 0x181027960: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2831;

    // 0x181027970: or rcx, rdx
    rcx = v7553;

    // 0x18102797a: mov rdx, r15
    rdx = v7129;

    // 0x18102797d: mov rax, r15
    rax = v7129;

    // 0x181027983: mov r15, qword ptr [rbp - 0x60]
    r15 = v3214;

    // 0x18102798b: add rdx, rcx
    rdx = v7587;

    // 0x1810279a9: mov r14, r11
    r14 = v7659;

    // 0x1810279b0: or r9, r14
    r9 = v7635;

    // 0x1810279d8: or r9, r14
    r9 = v7717;

    // 0x1810279db: mov r10, rax
    r10 = v7607;

    // 0x1810279e1: imul r10, r13
    r10 = v7733;

    // 0x1810279eb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3313;

    // 0x1810279ef: imul r9, rdi
    r9 = v7753;

    // 0x1810279fa: mov r10, rax
    r10 = v7767;

    // 0x181027a20: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5993;

    // 0x181027a47: imul r14, rdi
    r14 = v7833;

    // 0x181027a4e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3968;

    // 0x181027a82: imul r10, r13
    r10 = v7911;

    // 0x181027a99: add r9, rdx
    r9 = v7959;

    // 0x181027a9c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6303;

    // 0x181027ab8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2811;

    // 0x181027acd: or r10, rsi
    r10 = v7992;

    // 0x181027ad0: mov rsi, r14
    rsi = v7907;

    // 0x181027ad3: mov rbx, r14
    rbx = v7907;

    // 0x181027add: add rsi, r10
    rsi = v8026;

    // 0x181027af1: mov r11, qword ptr [rbp - 0x10]
    r11 = v3357;

    // 0x181027b00: or r10, r11
    r10 = v8061;

    // 0x181027b37: or r10, r9
    r10 = v8142;

    // 0x181027b3a: mov r9, rbx
    r9 = v8035;

    // 0x181027b40: imul r9, r13
    r9 = v8158;

    // 0x181027b4a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3313;

    // 0x181027b4e: imul r10, r15
    r10 = v8178;

    // 0x181027b52: mov r9, rax
    r9 = v7767;

    // 0x181027b74: mov rbx, r8
    rbx = v7169;

    // 0x181027ba9: imul r12, r15
    r12 = v8289;

    // 0x181027bad: imul r13, r15
    r13 = v8281;

    // 0x181027be5: mov r13, rdx
    r13 = v7975;

    // 0x181027bfc: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x181027c0b: or r10, rsi
    r10 = v8372;

    // 0x181027c15: mov r9, r11
    r9 = v8411;

    // 0x181027c20: add r9, r10
    r9 = v8404;

    // 0x181027c26: imul rax, r15
    rax = v8435;

    // 0x181027c2a: mov rdx, rax
    rdx = v8443;

    // 0x181027c2d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7538;

    // 0x181027c48: mov r8, qword ptr [rbp - 0x78]
    r8 = v4007;

    // 0x181027c56: or rsi, rcx
    rsi = v8453;

    // 0x181027c59: mov rcx, r11
    rcx = v8411;

    // 0x181027c5c: mov rax, r11
    rax = v8411;

    // 0x181027c62: mov r14, qword ptr [rbp - 0x70]
    r14 = v4427;

    // 0x181027c70: add rsi, rcx
    rsi = v8520;

    // 0x181027c90: mov r15, rbx
    r15 = v8233;

    // 0x181027cb8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3968;

    // 0x181027cc0: add r9, r10
    r9 = v8603;

    // 0x181027cdc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3357;

    // 0x181027ce3: mov r11, rbx
    r11 = v8659;

    // 0x181027cea: or rcx, r11
    rcx = v8629;

    // 0x181027d12: or rcx, r11
    rcx = v8716;

    // 0x181027d15: mov rdi, rax
    rdi = v8496;

    // 0x181027d18: mov r10, rax
    r10 = v8496;

    // 0x181027d1e: imul r10, qword ptr [rbp - 0x58]
    r10 = v8741;

    // 0x181027d2d: mov rbx, qword ptr [rbp - 0x180]
    rbx = v4712;

    // 0x181027d3d: mov rax, qword ptr [rbp - 0x140]
    rax = v7977;

    // 0x181027d51: mov r10, qword ptr [rbp - 0x20]
    r10 = v3313;

    // 0x181027d55: imul rcx, r10
    rcx = v8773;

    // 0x181027d69: or r8, rax
    r8 = v8785;

    // 0x181027d76: add r8, rdi
    r8 = v8851;

    // 0x181027d83: add rcx, r8
    rcx = v8875;

    // 0x181027d86: mov rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x181027d8a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7587;

    // 0x181027d94: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8256;

    // 0x181027d9b: imul rdx, r10
    rdx = v8909;

    // 0x181027d9f: imul rax, r10
    rax = v8899;

    // 0x181027da3: mov rsi, rax
    rsi = v8921;

    // 0x181027da9: mov r8, rdx
    r8 = v8917;

    // 0x181027de1: mov r10, rdi
    r10 = v8993;

    // 0x181027de4: sbb r10, r13
    r10 = v9020;

    // 0x181027dea: sbb r10, rdx
    r10 = v9022;

    // 0x181027df5: add r9, rsi
    r9 = v8927;

    // 0x181027e22: mov rsi, r13
    rsi = v8366;

    // 0x181027e25: xor rsi, rdx
    rsi = v9097;

    // 0x181027e2c: mov rax, rsi
    rax = v9108;

    // 0x181027e33: mov rdi, rsi
    rdi = v9108;

    // 0x181027e4b: mov r8, rdi
    r8 = v9148;

    // 0x181027e58: mov rsi, r13
    rsi = v8366;

    // 0x181027e5b: xor rsi, rdx
    rsi = v9154;

    // 0x181027e62: mov rax, rsi
    rax = v9165;

    // 0x181027e69: mov r9, rsi
    r9 = v9165;

    // 0x181027eb6: sub r8, rax
    r8 = v9261;

    // 0x181027eb9: imul r8, qword ptr [rbp - 0xb8]
    r8 = v9263;

    // 0x181027ec1: add r8, rax
    r8 = v9271;

    // 0x181027ed1: mov rbx, r13
    rbx = v8366;

    // 0x181027ed4: xor rbx, r10
    rbx = v9291;

    // 0x181027edb: mov rax, rbx
    rax = v9302;

    // 0x181027ee2: mov rsi, rbx
    rsi = v9302;

    // 0x181027f0a: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v9337;

    // 0x181027f22: mov r10, r13
    r10 = v8366;

    // 0x181027f25: xor r10, r9
    r10 = v9383;

    // 0x181027f2c: mov rax, r10
    rax = v9394;

    // 0x181027f33: mov r14, r10
    r14 = v9394;

    // 0x181027f52: xor r14, r10
    r14 = v9394;

    // 0x181027f67: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5409;

    // 0x181027f72: lea r9, [rdx + rbx]
    r9 = v9367;

    // 0x181027f83: mov r11, qword ptr [rbp - 0x50]
    r11 = v5870;

    // 0x181027f8e: sub r14, rbx
    r14 = v9492;

    // 0x181027f91: sub r14, r10
    r14 = v9500;

    // 0x181027f9e: xor r13, rsi
    r13 = v9516;

    // 0x181027fa5: mov rax, r13
    rax = v9525;

    // 0x181027fac: mov r15, r13
    r15 = v9525;

    // 0x181027fc7: xor r15, r13
    r15 = v9525;

    // 0x181027fd5: mov rcx, r15
    rcx = v9579;

    // 0x181027fdb: sub rcx, rbx
    rcx = v9588;

    // 0x181027fe6: sub rcx, r10
    rcx = v9596;

    // 0x181027fe9: sub rcx, rax
    rcx = v9608;

    // 0x181028000: add r9, r10
    r9 = v9634;

    // 0x181028003: add r9, rax
    r9 = v9642;

    // 0x18102801b: add rax, rdx
    rax = v9660;

    // 0x18102801e: mov r13, rax
    r13 = v9672;

    // 0x18102802f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x181028036: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6045;

    // 0x18102803d: sub rcx, rsi
    rcx = t2;

    // 0x18102804a: add rax, rcx
    rax = t3;

    // 0x18102804d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5104;

    // 0x181028054: imul rax, r9
    rax = v9716;

    // 0x181028058: mov r12, qword ptr [rbp - 0x158]
    r12 = v6006;

    // 0x18102805f: sub r12, rsi
    r12 = t4;

    // 0x181028062: sub r12, rax
    r12 = t5;

    // 0x181028065: mov r10, rdi
    r10 = v9468;

    // 0x181028068: mov rcx, rdi
    rcx = v9468;

    // 0x18102806b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5124;

    // 0x181028072: or rcx, rdx
    rcx = v9752;

    // 0x18102807c: imul rcx, r12
    rcx = v9740;

    // 0x181028080: add rax, rcx
    rax = t6;

    // 0x181028083: sub r12, rcx
    r12 = t7;

    // 0x181028086: mov rcx, rsi
    rcx = v9704;

    // 0x181028089: add rcx, rax
    rcx = t8;

    // 0x18102808c: neg rax
    rax = t9;

    // 0x18102808f: mov rdi, r11
    rdi = v9486;

    // 0x181028096: add rcx, rax
    rcx = v9794;

    // 0x181028099: sub r12, rax
    r12 = v9784;

    // 0x18102809c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5852;

    // 0x1810280a7: add r12, rcx
    r12 = v9816;

    // 0x1810280b4: mov r11, r8
    r11 = v9695;

    // 0x1810280ba: mov rbx, qword ptr [rbp - 0x168]
    rbx = v6019;

    // 0x1810280c1: sub rbx, rax
    rbx = t10;

    // 0x1810280ce: add rcx, rbx
    rcx = t11;

    // 0x1810280d1: mov rbx, rdx
    rbx = v9752;

    // 0x1810280d4: mov r8, rdx
    r8 = v9752;

    // 0x1810280da: mov rdx, rbx
    rdx = v9881;

    // 0x1810280dd: or rdx, r10
    rdx = v9888;

    // 0x1810280e0: imul rdx, rcx
    rdx = v9869;

    // 0x1810280f4: sub r9, rdx
    r9 = t12;

    // 0x181028101: add r14, r9
    r14 = t13;

    // 0x181028104: sub rcx, rdx
    rcx = t14;

    // 0x181028107: add rdx, rax
    rdx = t15;

    // 0x18102810e: sub rcx, r14
    rcx = v9936;

    // 0x181028111: add rdx, r14
    rdx = v9944;

    // 0x18102811e: add rax, rdx
    rax = t16;

    // 0x181028125: add rax, rcx
    rax = v9974;

    // 0x181028148: mov r9, qword ptr [rbp - 0x138]
    r9 = v3272;

    // 0x18102814f: mov rdx, r9
    rdx = v10024;

    // 0x181028152: or rdx, r11
    rdx = v10006;

    // 0x181028155: or rdx, rdi
    rdx = v9810;

    // 0x181028158: or rdx, r8
    rdx = v9879;

    // 0x18102815b: or rdx, rsi
    rdx = v10042;

    // 0x18102815e: or rdx, r10
    rdx = v10049;

    // 0x181028161: imul rdx, qword ptr [rbp - 0x188]
    rdx = v5936;

    // 0x181028169: add rdx, rcx
    rdx = t17;

    // 0x18102816c: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v5278;

    // 0x18102817a: mov r8, qword ptr [rbp - 0x68]
    r8 = v6303;

    // 0x18102817e: mov rcx, r8
    rcx = v10084;

    // 0x181028181: mov rsi, qword ptr [rbp - 0x190]
    rsi = v6032;

    // 0x181028188: sub rcx, rsi
    rcx = t18;

    // 0x181028192: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1810281ae: mov rax, qword ptr [rbp - 0x198]
    rax = v5965;

    // 0x1810281bc: setne al
    rax = t19;

    // 0x1810281bf: mov rdx, r9
    rdx = v10024;

    // 0x1810281c9: or rbx, qword ptr [rbp - 0x1a0]
    rbx = v10177;

    // 0x1810281d0: imul rbx, rcx
    rbx = v10090;

    // 0x1810281d4: add rbx, rsi
    rbx = t20;

    // 0x1810281d7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4970;

    // 0x1810281de: mov r11, qword ptr [rbp - 0x118]
    r11 = v7587;

    // 0x181028201: mov rax, rsi
    rax = v10207;

    // 0x181028207: mov r10, rax
    r10 = v10221;

    // 0x18102820a: add rdx, rdi
    rdx = v10213;

    // 0x18102820d: mov r9, qword ptr [rbp - 0x98]
    r9 = v6129;

    // 0x181028218: add r12, rdx
    r12 = v10228;

    // 0x18102821b: add r10, r11
    r10 = v10205;

    // 0x181028228: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v6071;

    // 0x181028232: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6058;

    // 0x181028254: mov rax, rsi
    rax = v10207;

    // 0x18102825a: mov rbx, rax
    rbx = v10307;

    // 0x18102825d: add rdx, rdi
    rdx = v10299;

    // 0x181028264: add r13, rdx
    r13 = v10314;

    // 0x181028267: add rbx, r14
    rbx = v10279;

    // 0x18102826a: adc r13, rcx
    r13 = v10289;

    // 0x18102827f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3313;

    // 0x181028288: mov r9, qword ptr [rbp - 0x18]
    r9 = v2907;

    // 0x181028296: mov rax, qword ptr [rbp - 0x38]
    rax = v3968;

    // 0x1810282ac: mov r8, r9
    r8 = v10420;

    // 0x1810282de: mov r9, qword ptr [rbp - 0x218]
    r9 = v4322;

    // 0x1810282fa: mov r14, rdi
    r14 = v10515;

    // 0x1810282fd: or r14, r8
    r14 = v10522;

    // 0x181028300: mov rax, r14
    rax = v10524;

    // 0x181028303: mul rbx
    rax = v10334;

    // 0x181028306: mov rbx, rax
    rbx = v10533;

    // 0x181028309: imul r13, r14
    r13 = v10342;

    // 0x18102830d: add rdx, r13
    rdx = v10540;

    // 0x181028316: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x181028324: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v6097;

    // 0x181028339: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6084;

    // 0x181028353: mov rax, qword ptr [rbp - 0x220]
    rax = v3938;

    // 0x18102835a: or rax, qword ptr [rbp - 0x80]
    rax = v10621;

    // 0x18102835e: or rax, r9
    rax = v10623;

    // 0x181028361: imul rcx, rax
    rcx = v10613;

    // 0x181028365: mul rdx
    rax = v10605;

    // 0x181028368: or rdx, rcx
    rdx = v10637;

    // 0x1810283a7: add rax, r11
    rax = v10205;

    // 0x1810283ba: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5104;

    // 0x1810283c1: imul rcx, r8
    rcx = v10732;

    // 0x1810283c5: mov r11, qword ptr [rbp - 0x68]
    r11 = v6303;

    // 0x1810283c9: lea rbx, [rdx + r11]
    rbx = v10722;

    // 0x1810283d0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v9754;

    // 0x1810283d7: imul r9, rbx
    r9 = v10750;

    // 0x1810283db: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8564;

    // 0x1810283e8: mov r10, r9
    r10 = v10760;

    // 0x181028406: add r14, rdx
    r14 = v10722;

    // 0x181028417: lea rcx, [r10 + r9]
    rcx = v10790;

    // 0x18102841b: sub r14, r9
    r14 = v10836;

    // 0x181028424: mov r11, qword ptr [rbp - 0x128]
    r11 = v5552;

    // 0x18102842f: add rax, r14
    rax = v10872;

    // 0x181028432: sub rbx, r14
    rbx = v10862;

    // 0x181028435: mov r14, qword ptr [rbp - 0x130]
    r14 = v5813;

    // 0x181028440: add rbx, rax
    rbx = v10876;

    // 0x18102844d: mov rax, qword ptr [rbp - 0x98]
    rax = v6129;

    // 0x181028465: mov r9, rax
    r9 = v10916;

    // 0x181028468: mov rcx, rdx
    rcx = v10917;

    // 0x18102846b: add rcx, r10
    rcx = v10910;

    // 0x18102846e: mov rax, qword ptr [rbp - 0x1e0]
    rax = v6167;

    // 0x181028475: add rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x181028479: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6186;

    // 0x181028484: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10420;

    // 0x181028490: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v6205;

    // 0x181028497: sub r13, rax
    r13 = v10963;

    // 0x18102849a: mov r10, rax
    r10 = v10959;

    // 0x18102849d: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6224;

    // 0x1810284a4: sbb rax, rdx
    rax = v10975;

    // 0x1810284a7: mov r12, rdx
    r12 = v10955;

    // 0x1810284aa: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2673;

    // 0x1810284bc: mov rbx, rax
    rbx = v11000;

    // 0x1810284bf: mov rax, rdi
    rax = v10515;

    // 0x1810284c5: add rdx, rbx
    rdx = v11004;

    // 0x1810284c8: add r10, qword ptr [rbp - 0x68]
    r10 = v6303;

    // 0x1810284d0: add r10, r9
    r10 = v10921;

    // 0x1810284d6: add r10, rax
    r10 = v11008;

    // 0x1810284ea: mov r12, rsi
    r12 = v10987;

    // 0x1810284f7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9200;

    // 0x1810284fe: imul rax, r8
    rax = v11097;

    // 0x181028505: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9229;

    // 0x181028519: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5124;

    // 0x181028520: imul rcx, r9
    rcx = v11129;

    // 0x181028524: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9450;

    // 0x181028531: mov rdi, rdx
    rdi = v11153;

    // 0x18102854b: sub r15, rdx
    r15 = v11185;

    // 0x181028565: add rax, rdx
    rax = v11219;

    // 0x181028579: add rcx, rdi
    rcx = v11237;

    // 0x18102858d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4970;

    // 0x1810285b0: add rcx, rdx
    rcx = v11282;

    // 0x1810285b3: imul rcx, r8
    rcx = v11284;

    // 0x1810285c7: imul rsi, r9
    rsi = v11306;

    // 0x1810285e3: sub rdx, rdi
    rdx = v11318;

    // 0x1810285f8: sub rdx, r8
    rdx = v11340;

    // 0x18102860c: sub rdx, r9
    rdx = v11362;

    // 0x181028620: add rax, qword ptr [rbp - 0x28]
    rax = v5993;

    // 0x18102862a: add rax, rdi
    rax = v11422;

    // 0x18102862d: add rax, r8
    rax = v11430;

    // 0x181028630: add rax, r9
    rax = v11438;

    // 0x181028633: add rax, r10
    rax = v11446;

    // 0x18102864e: pop rbp
    rbp = v2057;

    // 0x18048939c: mov rbp, rsp
    rbp = v11493;

    // 0x1804893a6: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1804893ab: mov r15, qword ptr [r12 + 0xb8]
    r15 = v10067;

    // 0x1804893b3: mov r10, qword ptr [r12 + 0x198]
    r10 = v11249;

    // 0x1804893bb: mov r13, r12
    r13 = v11091;

    // 0x1804893d7: mov rax, r15
    rax = v11517;

    // 0x1804893da: sub rax, r12
    rax = t21;

    // 0x1804893ea: add rcx, rax
    rcx = t22;

    // 0x1804893fb: add rsi, rcx
    rsi = t23;

    // 0x180489413: add rcx, rax
    rcx = t24;

    // 0x180489420: add rsi, rcx
    rsi = t25;

    // 0x180489438: add rcx, rax
    rcx = t26;

    // 0x180489445: add rsi, rcx
    rsi = t27;

    // 0x180489478: lea eax, [r15 + 0x78]
    rax = t28;

    // 0x180489481: and eax, ecx
    rax = t29;

    // 0x180489483: mov rdx, r15
    rdx = v11517;

    // 0x180489486: shr rdx, 0x19
    rdx = t30;

    // 0x180489496: setb cl
    rcx = t31;

    // 0x180489499: add edx, ecx
    rdx = t32;

    // 0x18048949b: mov rsi, rdx
    rsi = v11791;

    // 0x18048949e: shl rsi, 0x19
    rsi = t33;

    // 0x1804894a2: or rax, rsi
    rax = t34;

    // 0x1804894a5: mov rsi, r15
    rsi = v11517;

    // 0x1804894a8: shr rsi, 0x32
    rsi = t35;

    // 0x1804894ac: mov rdi, rsi
    rdi = v11817;

    // 0x1804894be: sete sil
    rsi = t36;

    // 0x1804894c2: and esi, ecx
    rsi = t37;

    // 0x1804894c4: add esi, edi
    rsi = t38;

    // 0x1804894c6: shl rsi, 0x32
    rsi = t39;

    // 0x1804894d4: and rax, rcx
    rax = t40;

    // 0x1804894d7: or rax, rsi
    rax = t41;

    // 0x180489517: mov rsi, r15
    rsi = v11517;

    // 0x18048951a: sub rsi, rax
    rsi = t42;

    // 0x18048951d: add rdx, rsi
    rdx = t43;

    // 0x180489520: imul rdx, rcx
    rdx = v11953;

    // 0x180489528: add rax, rdx
    rax = t44;

    // 0x18048955d: add r8, rsi
    r8 = t45;

    // 0x180489560: sub r8, rdx
    r8 = t46;

    // 0x180489563: mov rdx, r12
    rdx = v11542;

    // 0x180489566: sub rdx, rax
    rdx = t47;

    // 0x180489569: imul rdx, r14
    rdx = v12044;

    // 0x18048956d: add rax, rdx
    rax = t48;

    // 0x180489574: sub r8, rdx
    r8 = t49;

    // 0x180489581: add rdx, r8
    rdx = t50;

    // 0x180489584: mov rdi, rdx
    rdi = v12085;

    // 0x180489594: mov rsi, qword ptr [r13 + 0x170]
    rsi = v10898;

    // 0x1804895b2: imul r8, rcx
    r8 = v12127;

    // 0x1804895f4: add rdx, r9
    rdx = v12211;

    // 0x180489608: add rdx, r15
    rdx = t51;

    // 0x18048960b: mov rsi, r12
    rsi = v11542;

    // 0x18048960e: sub rsi, rdx
    rsi = t52;

    // 0x18048961b: add r8, rsi
    r8 = t53;

    // 0x18048962c: imul rcx, r8
    rcx = v12263;

    // 0x180489630: add rcx, rdx
    rcx = t54;

    // 0x180489644: mov r11, qword ptr [rbp - 0x20]
    r11 = v11546;

    // 0x180489648: add rcx, r11
    rcx = t55;

    // 0x180489655: add rdx, rcx
    rdx = t56;

    // 0x180489685: mov rsi, rdx
    rsi = v12384;

    // 0x180489698: mov r8, rcx
    r8 = v12407;

    // 0x1804896b6: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2398;

    // 0x1804896c0: mov rdi, r12
    rdi = v11542;

    // 0x1804896d3: imul r9, r14
    r9 = v12470;

    // 0x1804896e4: add rcx, r11
    rcx = t57;

    // 0x1804896e7: sub rcx, r9
    rcx = t58;

    // 0x1804896ea: mov r14, r9
    r14 = v12478;

    // 0x1804896f7: add rdx, rcx
    rdx = t59;

    // 0x1804896fa: mov r12, rdx
    r12 = v12511;

    // 0x1804896fd: mov r9, qword ptr [r13 + 0xf0]
    r9 = v10195;

    // 0x180489704: lea rcx, [r9 + 0x10]
    rcx = t60;

    // 0x180489712: and rdx, rcx
    rdx = t61;

    // 0x18048972a: mov rcx, r9
    rcx = v12521;

    // 0x18048972d: shr rcx, 0x27
    rcx = t62;

    // 0x180489735: adc ecx, 0
    rcx = t63;

    // 0x180489738: shl rcx, 0x27
    rcx = t64;

    // 0x18048973c: or rcx, rdx
    rcx = t65;

    // 0x18048973f: sub rsi, rcx
    rsi = t66;

    // 0x180489750: sbb r8, r9
    r8 = t67;

    // 0x180489753: mov rdi, rbx
    rdi = v11540;

    // 0x180489765: add rsi, rcx
    rsi = v12601;

    // 0x18048976f: adc r8, r9
    r8 = t68;

    // 0x180489786: add rsi, r11
    rsi = t69;

    // 0x180489793: mov rbx, r15
    rbx = v11517;

    // 0x180489796: xor rbx, r8
    rbx = t70;

    // 0x180489799: imul rbx, r8
    rbx = t71;

    // 0x18048979d: mov rdx, rbx
    rdx = v12733;

    // 0x1804897a0: shr rdx, 0x3c
    rdx = t72;

    // 0x1804897a9: mov r9, rbx
    r9 = v12733;

    // 0x1804897ae: shr r9, cl
    r9 = t73;

    // 0x1804897b1: mov ecx, edx
    rcx = t74;

    // 0x1804897b3: shr r9, cl
    r9 = t75;

    // 0x1804897c0: add rcx, rsi
    rcx = t76;

    // 0x1804897c3: mov r12, rcx
    r12 = v12778;

    // 0x1804897c6: xor r9, rbx
    r9 = t77;

    // 0x1804897c9: imul r9, r8
    r9 = t78;

    // 0x1804897cd: mov rsi, r15
    rsi = v11517;

    // 0x1804897da: xor rsi, rbx
    rsi = t79;

    // 0x1804897dd: imul rsi, rbx
    rsi = t80;

    // 0x1804897e1: mov rdx, rsi
    rdx = v12810;

    // 0x1804897e4: shr rdx, 0x3c
    rdx = t81;

    // 0x1804897e8: mov r8, rsi
    r8 = v12810;

    // 0x1804897ed: shr r8, cl
    r8 = t82;

    // 0x1804897f0: mov ecx, edx
    rcx = t83;

    // 0x1804897f2: shr r8, cl
    r8 = t84;

    // 0x1804897f5: xor r8, rsi
    r8 = t85;

    // 0x1804897f8: imul r8, rbx
    r8 = t86;

    // 0x1804897fc: xor r9, r8
    r9 = t87;

    // 0x180489809: add rsi, r9
    rsi = t88;

    // 0x18048980c: mov r9, r15
    r9 = v11517;

    // 0x180489819: xor r9, rbx
    r9 = t89;

    // 0x18048981c: imul r9, rbx
    r9 = t90;

    // 0x180489820: mov rdx, r9
    rdx = v12883;

    // 0x180489823: shr rdx, 0x3c
    rdx = t91;

    // 0x180489827: mov r14, r9
    r14 = v12883;

    // 0x18048982c: shr r14, cl
    r14 = t92;

    // 0x18048982f: mov ecx, edx
    rcx = t93;

    // 0x180489831: shr r14, cl
    r14 = t94;

    // 0x180489834: xor r14, r9
    r14 = t95;

    // 0x180489837: imul r14, rbx
    r14 = t96;

    // 0x18048983b: xor r14, r8
    r14 = t97;

    // 0x180489848: xor r9, r14
    r9 = t98;

    // 0x18048984b: mov rbx, r15
    rbx = v11517;

    // 0x18048984e: mov r13, r15
    r13 = v11517;

    // 0x18048985f: xor rbx, r14
    rbx = t99;

    // 0x180489862: imul rbx, r14
    rbx = t100;

    // 0x180489866: mov rdx, rbx
    rdx = v12968;

    // 0x180489869: shr rdx, 0x3c
    rdx = t101;

    // 0x18048986d: mov r15, rbx
    r15 = v12968;

    // 0x180489872: shr r15, cl
    r15 = t102;

    // 0x180489875: mov ecx, edx
    rcx = t103;

    // 0x180489877: shr r15, cl
    r15 = t104;

    // 0x18048987a: xor r15, rbx
    r15 = t105;

    // 0x18048987d: imul r15, r14
    r15 = t106;

    // 0x180489881: xor r15, r8
    r15 = t107;

    // 0x18048988e: xor rcx, r15
    rcx = t108;

    // 0x18048989e: or rcx, r9
    rcx = t109;

    // 0x1804898a1: sete bl
    rbx = t110;

    // 0x1804898a4: mov r9, r13
    r9 = v12946;

    // 0x1804898b1: xor r9, r14
    r9 = t111;

    // 0x1804898b4: imul r9, r14
    r9 = t112;

    // 0x1804898b8: mov rdx, r9
    rdx = v13071;

    // 0x1804898bb: shr rdx, 0x3c
    rdx = t113;

    // 0x1804898bf: mov r15, r9
    r15 = v13071;

    // 0x1804898c4: shr r15, cl
    r15 = t114;

    // 0x1804898c7: mov ecx, edx
    rcx = t115;

    // 0x1804898c9: shr r15, cl
    r15 = t116;

    // 0x1804898cc: xor r15, r9
    r15 = t117;

    // 0x1804898cf: imul r15, r14
    r15 = t118;

    // 0x1804898d3: xor r15, r8
    r15 = t119;

    // 0x1804898e5: sete cl
    rcx = t120;

    // 0x1804898e8: mov r15, rcx
    r15 = v13140;

    // 0x1804898f5: mov r13, qword ptr [rbp - 0x90]
    r13 = v12104;

    // 0x1804898fc: mov r14, r13
    r14 = v13146;

    // 0x1804898ff: xor r14, r9
    r14 = v13144;

    // 0x180489906: mov rdx, r14
    rdx = v13157;

    // 0x180489914: mov r8, r14
    r8 = v13157;

    // 0x180489921: and r15d, ebx
    r15 = t121;

    // 0x180489924: mov r12, r15
    r12 = v13208;

    // 0x18048993f: mov rbx, r13
    rbx = v13146;

    // 0x180489942: xor rbx, r9
    rbx = v13239;

    // 0x180489949: mov rdx, rbx
    rdx = v13250;

    // 0x180489950: mov r14, rbx
    r14 = v13250;

    // 0x18048997e: mov r14, r13
    r14 = v13146;

    // 0x180489981: xor r14, r9
    r14 = v13310;

    // 0x180489988: mov rdx, r14
    rdx = v13321;

    // 0x18048998f: mov r15, r14
    r15 = v13321;

    // 0x1804899b3: imul rsi, r12
    rsi = t122;

    // 0x1804899b7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11922;

    // 0x1804899ca: sub r9, rsi
    r9 = t123;

    // 0x1804899d4: imul r9, rdx
    r9 = v13398;

    // 0x1804899e8: mov r15, r13
    r15 = v13146;

    // 0x1804899eb: mov r11, r13
    r11 = v13146;

    // 0x1804899ee: xor r15, r14
    r15 = v13432;

    // 0x1804899f5: mov rdx, r15
    rdx = v13445;

    // 0x1804899fc: mov r13, r15
    r13 = v13445;

    // 0x180489a28: mov r15, rdx
    r15 = v13520;

    // 0x180489a35: mov r14, r11
    r14 = v13436;

    // 0x180489a38: xor r14, rdi
    r14 = v13524;

    // 0x180489a3f: mov rdx, r14
    rdx = v13535;

    // 0x180489a46: mov r12, r14
    r12 = v13535;

    // 0x180489a6e: add r9, rsi
    r9 = t124;

    // 0x180489a71: mov rax, r12
    rax = v13599;

    // 0x180489a74: sub rax, r9
    rax = t125;

    // 0x180489a81: add rcx, rax
    rcx = t126;

    // 0x180489a88: mov r11, rcx
    r11 = v13645;

    // 0x180489a95: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v12521;

    // 0x180489a9c: mov rbx, rdi
    rbx = v13653;

    // 0x180489a9f: xor rbx, r8
    rbx = t127;

    // 0x180489aa2: imul rbx, r8
    rbx = t128;

    // 0x180489aa6: mov rdx, rbx
    rdx = v13664;

    // 0x180489aa9: shr rdx, 0x3c
    rdx = t129;

    // 0x180489ab4: mov rsi, rbx
    rsi = v13664;

    // 0x180489ab9: shr rsi, cl
    rsi = t130;

    // 0x180489abc: mov ecx, edx
    rcx = t131;

    // 0x180489abe: shr rsi, cl
    rsi = t132;

    // 0x180489ac1: add r11, r9
    r11 = v13617;

    // 0x180489ad2: mov r14, rdi
    r14 = v13653;

    // 0x180489ad5: mov r13, rdi
    r13 = v13653;

    // 0x180489ad8: xor r14, r9
    r14 = t133;

    // 0x180489adb: imul r14, r9
    r14 = t134;

    // 0x180489adf: mov rdx, r14
    rdx = v13747;

    // 0x180489ae2: shr rdx, 0x3c
    rdx = t135;

    // 0x180489ae6: mov rdi, r14
    rdi = v13747;

    // 0x180489aeb: shr rdi, cl
    rdi = t136;

    // 0x180489aee: mov ecx, edx
    rcx = t137;

    // 0x180489af0: shr rdi, cl
    rdi = t138;

    // 0x180489af3: xor rsi, rbx
    rsi = t139;

    // 0x180489af6: imul rsi, r8
    rsi = t140;

    // 0x180489afa: xor rdi, r14
    rdi = t141;

    // 0x180489afd: imul rdi, r9
    rdi = t142;

    // 0x180489b14: mov r14, qword ptr [rbp - 0xc0]
    r14 = v12015;

    // 0x180489b28: sub rdx, r11
    rdx = t143;

    // 0x180489b35: imul rdx, rcx
    rdx = v13840;

    // 0x180489b3d: xor rsi, rdi
    rsi = t144;

    // 0x180489b51: sete r15b
    r15 = t145;

    // 0x180489b63: mov r10, r13
    r10 = v13738;

    // 0x180489b66: mov r8, r13
    r8 = v13738;

    // 0x180489b69: xor r8, rsi
    r8 = t146;

    // 0x180489b6c: imul r8, rsi
    r8 = t147;

    // 0x180489b70: mov rdx, r8
    rdx = v13916;

    // 0x180489b73: shr rdx, 0x3c
    rdx = t148;

    // 0x180489b77: mov r9, r8
    r9 = v13916;

    // 0x180489b7c: shr r9, cl
    r9 = t149;

    // 0x180489b7f: mov ecx, edx
    rcx = t150;

    // 0x180489b81: shr r9, cl
    r9 = t151;

    // 0x180489b84: xor r9, r8
    r9 = t152;

    // 0x180489b87: imul r9, rsi
    r9 = t153;

    // 0x180489b8b: xor r9, rdi
    r9 = t154;

    // 0x180489b9d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11521;

    // 0x180489bad: mov rcx, qword ptr [rsi]
    rcx = v9680;

    // 0x180489bb7: mov rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x180489bc2: mov rcx, rsi
    rcx = v13985;

    // 0x180489bc5: mov rsi, qword ptr [rsi + 0x78]
    rsi = v9838;

    // 0x180489bcd: mov rsi, qword ptr [rcx + 0x80]
    rsi = v9986;

    // 0x180489bdb: mov r8, qword ptr [rcx + 0xa0]
    r8 = v2055;

    // 0x180489be9: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2058;

    // 0x180489bf4: mov rsi, qword ptr [rcx + 0x148]
    rsi = v10560;

    // 0x180489c02: mov rsi, qword ptr [rcx + 0x140]
    rsi = v10552;

    // 0x180489c10: mov rsi, qword ptr [rcx + 0x188]
    rsi = v11061;

    // 0x180489c1e: mov rsi, qword ptr [rcx + 0x180]
    rsi = v11053;

    // 0x180489c33: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11592;

    // 0x180489c3b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11634;

    // 0x180489c43: sete dl
    rdx = t155;

    // 0x180489c46: mov rsi, rdx
    rsi = v14149;

    // 0x180489c5b: mov r9, r13
    r9 = v13738;

    // 0x180489c5e: xor r9, r8
    r9 = t156;

    // 0x180489c61: imul r9, r8
    r9 = t157;

    // 0x180489c65: mov rdx, r9
    rdx = v14179;

    // 0x180489c68: shr rdx, 0x3c
    rdx = t158;

    // 0x180489c6c: mov rbx, r9
    rbx = v14179;

    // 0x180489c71: shr rbx, cl
    rbx = t159;

    // 0x180489c74: mov ecx, edx
    rcx = t160;

    // 0x180489c76: shr rbx, cl
    rbx = t161;

    // 0x180489c79: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11676;

    // 0x180489c7d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11721;

    // 0x180489c85: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12215;

    // 0x180489c89: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12343;

    // 0x180489c8d: mov r11, qword ptr [rbp - 0x58]
    r11 = v12056;

    // 0x180489c95: xor rbx, r9
    rbx = t162;

    // 0x180489c98: imul rbx, r8
    rbx = t163;

    // 0x180489c9c: mov r12d, r15d
    r12 = t164;

    // 0x180489c9f: and r12b, sil
    r12 = t165;

    // 0x180489ca2: and r12b, r14b
    r12 = t166;

    // 0x180489ca5: xor rbx, rdi
    rbx = t167;

    // 0x180489cb7: sete dl
    rdx = t168;

    // 0x180489ccb: xor r10, r8
    r10 = t169;

    // 0x180489cce: imul r10, r8
    r10 = t170;

    // 0x180489cd2: mov rdx, r10
    rdx = v14319;

    // 0x180489cd5: shr rdx, 0x3c
    rdx = t171;

    // 0x180489cd9: mov rsi, r10
    rsi = v14319;

    // 0x180489cde: shr rsi, cl
    rsi = t172;

    // 0x180489ce1: mov ecx, edx
    rcx = t173;

    // 0x180489ce3: shr rsi, cl
    rsi = t174;

    // 0x180489ce6: xor rsi, r10
    rsi = t175;

    // 0x180489ce9: imul rsi, r8
    rsi = t176;

    // 0x180489ced: xor rsi, rdi
    rsi = t177;

    // 0x180489cf4: mov r9, rsi
    r9 = v14364;

    // 0x180489cf7: sub r9, qword ptr [rbp - 0x10]
    r9 = t178;

    // 0x180489cfb: mov r13, qword ptr [rbp - 0x28]
    r13 = v13861;

    // 0x180489cff: sub r9, r13
    r9 = t179;

    // 0x180489d0c: mov r8, qword ptr [rbp - 0x90]
    r8 = v12104;

    // 0x180489d13: mov rbx, r8
    rbx = v14404;

    // 0x180489d16: xor rbx, r11
    rbx = v14402;

    // 0x180489d1d: mov rdx, rbx
    rdx = v14415;

    // 0x180489d24: mov r14, qword ptr [rbp - 0x88]
    r14 = v11519;

    // 0x180489d36: mov rdi, rbx
    rdi = v14415;

    // 0x180489d4d: add r15, r9
    r15 = t180;

    // 0x180489d61: mov rbx, r8
    rbx = v14404;

    // 0x180489d64: xor rbx, r9
    rbx = v14488;

    // 0x180489d6b: mov rdx, rbx
    rdx = v14499;

    // 0x180489d72: mov r11, rbx
    r11 = v14499;

    // 0x180489da0: mov rdx, r8
    rdx = v14404;

    // 0x180489da3: mov r10, r8
    r10 = v14404;

    // 0x180489da6: xor rdx, r9
    rdx = v14559;

    // 0x180489dad: mov r8, rdx
    r8 = v14572;

    // 0x180489db4: mov r11, rdx
    r11 = v14572;

    // 0x180489dbf: shr r11, cl
    r11 = v14589;

    // 0x180489dd9: movzx eax, r12b
    rax = t181;

    // 0x180489ddd: and eax, dword ptr [rbp - 0x38]
    rax = t182;

    // 0x180489de4: imul r15, rax
    r15 = t183;

    // 0x180489deb: mov rax, qword ptr [rbp - 0xa8]
    rax = v11540;

    // 0x180489df4: lea r9, [r15 + r13]
    r9 = t184;

    // 0x180489df8: add r9, qword ptr [rbp - 0x10]
    r9 = t185;

    // 0x180489e06: sub r11, r9
    r11 = t186;

    // 0x180489e24: mov rdx, r10
    rdx = v14563;

    // 0x180489e27: mov r14, r10
    r14 = v14563;

    // 0x180489e2a: xor rdx, r12
    rdx = v14716;

    // 0x180489e31: mov r8, rdx
    r8 = v14729;

    // 0x180489e38: mov r10, rdx
    r10 = v14729;

    // 0x180489e50: mov r8, qword ptr [rbp - 0x80]
    r8 = v12295;

    // 0x180489e54: mov r13b, byte ptr [rbp - 1]
    r13 = t187;

    // 0x180489e82: mov r10, rax
    r10 = v14813;

    // 0x180489e8f: xor r14, r8
    r14 = v14822;

    // 0x180489e96: mov rdx, r14
    rdx = v14831;

    // 0x180489e9d: mov rax, r14
    rax = v14831;

    // 0x180489eb8: sub rax, qword ptr [rbp - 0x10]
    rax = t188;

    // 0x180489ebc: sub rax, qword ptr [rbp - 0x28]
    rax = t189;

    // 0x180489ec0: sub rax, r15
    rax = t190;

    // 0x180489ec3: sub rax, r11
    rax = v14909;

    // 0x180489ed0: add rcx, rax
    rcx = t191;

    // 0x180489ed3: add r9, qword ptr [rbp - 0xc8]
    r9 = t192;

    // 0x180489eda: add r9, r11
    r9 = v14935;

    // 0x180489ee7: add rax, r9
    rax = t193;

    // 0x180489ef2: add rax, rcx
    rax = v14953;

    // 0x180489f03: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11519;

    // 0x180489f0d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11517;

    // 0x180489f11: mov rcx, rdi
    rcx = v15006;

    // 0x180489f14: mov r8, qword ptr [rbp - 0x48]
    r8 = v14060;

    // 0x180489f18: sub rcx, r8
    rcx = t194;

    // 0x180489f1b: add rcx, rax
    rcx = t195;

    // 0x180489f1e: mov r9, qword ptr [rbp - 0x50]
    r9 = v14021;

    // 0x180489f22: sub r9, r8
    r9 = t196;

    // 0x180489f25: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13208;

    // 0x180489f2c: imul rdx, r9
    rdx = t197;

    // 0x180489f30: sub rcx, rdx
    rcx = t198;

    // 0x180489f3d: add rax, rcx
    rax = t199;

    // 0x180489f40: imul rax, qword ptr [rbp - 0x20]
    rax = v15054;

    // 0x180489f45: add rax, rdx
    rax = t200;

    // 0x180489f55: mov rdx, rdi
    rdx = v15006;

    // 0x180489f58: sub rdx, rax
    rdx = t201;

    // 0x180489f5b: sub rdx, r8
    rdx = t202;

    // 0x180489f5e: add rdx, rcx
    rdx = t203;

    // 0x180489f61: mov rcx, r9
    rcx = v15030;

    // 0x180489f64: sub rcx, rax
    rcx = t204;

    // 0x180489f6c: add rax, rcx
    rax = v15066;

    // 0x180489f6f: sub rdx, rcx
    rdx = v15101;

    // 0x180489f72: lea rcx, [rax + r8]
    rcx = t205;

    // 0x180489f76: mov rsi, qword ptr [rbp - 0x30]
    rsi = v14637;

    // 0x180489f7a: or rsi, qword ptr [rbp - 0xd0]
    rsi = t206;

    // 0x180489f85: neg rax
    rax = t207;

    // 0x180489f88: imul rax, rsi
    rax = t208;

    // 0x180489f8c: add rcx, rax
    rcx = t209;

    // 0x180489f8f: sub rdx, rax
    rdx = t210;

    // 0x180489f9c: add rsi, rdx
    rsi = t211;

    // 0x180489f9f: or r10, qword ptr [rbp - 0x40]
    r10 = v14690;

    // 0x180489fab: add rsi, rcx
    rsi = v15173;

    // 0x180489fae: lea ecx, [rdi + 0x70]
    rcx = t212;

    // 0x180489fb6: and ecx, eax
    rcx = t213;

    // 0x180489fbc: mov eax, ecx
    rax = t213;

    // 0x180489fbe: shr eax, 4
    rax = t214;

    // 0x180489fc9: setb cl
    rcx = t215;

    // 0x180489fcf: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11755;

    // 0x180489fd6: add r15d, ecx
    r15 = t216;

    // 0x180489fd9: mov ecx, r15d
    rcx = t216;

    // 0x180489fdc: shl ecx, 0x15
    rcx = t217;

    // 0x180489fdf: or ecx, eax
    rcx = t218;

    // 0x180489fe1: mov r8d, ecx
    r8 = t218;

    // 0x180489fe4: and r8d, 0xfff000
    r8 = t219;

    // 0x180489feb: and ecx, 0xfff
    rcx = t220;

    // 0x180489ff1: shr r8d, 0xc
    r8 = t221;

    // 0x180489ff5: imul eax, r8d, 0xc8f
    rax = t222;

    // 0x180489ffc: mov edi, eax
    rdi = t222;

    // 0x180489ffe: shl edi, 0xc
    rdi = t223;

    // 0x18048a001: imul edx, ecx, 0xc8f
    rdx = t224;

    // 0x18048a007: add edi, edx
    rdi = t225;

    // 0x18048a009: lea ecx, [rcx + rcx*2]
    rcx = t226;

    // 0x18048a00c: mov ebx, ecx
    rbx = t226;

    // 0x18048a00e: shl ebx, 0xc
    rbx = t227;

    // 0x18048a011: add ebx, edi
    rbx = t228;

    // 0x18048a013: mov r9d, edi
    r9 = t225;

    // 0x18048a01b: and r9d, edi
    r9 = t229;

    // 0x18048a01e: and ebx, edi
    rbx = t230;

    // 0x18048a020: shr eax, 0xc
    rax = t231;

    // 0x18048a023: shr ecx, 0xc
    rcx = t232;

    // 0x18048a026: mov edi, r15d
    rdi = t216;

    // 0x18048a029: shr edi, 3
    rdi = t233;

    // 0x18048a02c: and edi, 0xf
    rdi = t234;

    // 0x18048a02f: imul edi, edi, 0xc8f
    rdi = t235;

    // 0x18048a03b: lea edx, [r8 + r8*2]
    rdx = t236;

    // 0x18048a03f: seta r11b
    r11 = t237;

    // 0x18048a043: add edi, edx
    rdi = t238;

    // 0x18048a045: add edi, ecx
    rdi = t239;

    // 0x18048a047: add edi, eax
    rdi = t240;

    // 0x18048a04c: adc edi, r11d
    rdi = t241;

    // 0x18048a04f: mov r9d, edi
    r9 = t241;

    // 0x18048a052: shl r9d, 0x18
    r9 = t242;

    // 0x18048a056: or r9d, ebx
    r9 = t243;

    // 0x18048a05e: mov eax, r9d
    rax = t243;

    // 0x18048a061: or eax, edx
    rax = t244;

    // 0x18048a063: mov ecx, r9d
    rcx = t243;

    // 0x18048a066: sub ecx, eax
    rcx = t245;

    // 0x18048a068: mov eax, r9d
    rax = t243;

    // 0x18048a070: and eax, ebx
    rax = t246;

    // 0x18048a072: add r9d, edx
    r9 = t247;

    // 0x18048a075: add edx, ecx
    rdx = t248;

    // 0x18048a077: mov r12d, edx
    r12 = t248;

    // 0x18048a07a: and r12d, ebx
    r12 = t249;

    // 0x18048a083: and edx, r11d
    rdx = t250;

    // 0x18048a086: neg edx
    rdx = t251;

    // 0x18048a088: lea r8d, [rcx + rdx]
    r8 = t252;

    // 0x18048a08c: add r8d, 0xbffc
    r8 = t253;

    // 0x18048a093: lea r14d, [rcx + 0xbffc]
    r14 = t254;

    // 0x18048a09f: and r14d, ecx
    r14 = t255;

    // 0x18048a0a2: and r8d, ecx
    r8 = t256;

    // 0x18048a0a5: and r9d, ecx
    r9 = t257;

    // 0x18048a0ad: seta bl
    rbx = t258;

    // 0x18048a0b5: setb dl
    rdx = t259;

    // 0x18048a0d1: mov rax, qword ptr [rbp - 0x150]
    rax = v12358;

    // 0x18048a0e4: movsd xmm0, qword ptr [rbp - 0x138]
    zmm0 = t260;

    // 0x18048a0ec: movsd xmm1, qword ptr [rbp - 0x130]
    zmm1 = t261;

    // 0x18048a0f4: movlhps xmm0, xmm1
    zmm0 = t262;

    // 0x18048a0f7: seta r11b
    r11 = t263;

    // 0x18048a0fb: mov rax, qword ptr [rbp - 0x148]
    rax = v12534;

    // 0x18048a102: mov rcx, qword ptr [rbp - 0x140]
    rcx = v12553;

    // 0x18048a10d: mov eax, ebx
    rax = t264;

    // 0x18048a10f: sub eax, r11d
    rax = t265;

    // 0x18048a115: lea r14d, [rax + rdx]
    r14 = t266;

    // 0x18048a119: mov ecx, r14d
    rcx = t266;

    // 0x18048a11c: sbb ecx, 0
    rcx = t267;

    // 0x18048a11f: mov r9, qword ptr [rbp - 0x120]
    r9 = v13029;

    // 0x18048a126: mov r13, qword ptr [rbp - 0xe8]
    r13 = v14047;

    // 0x18048a131: mov r9, rcx
    r9 = v15790;

    // 0x18048a134: shl r9, 0x19
    r9 = t268;

    // 0x18048a138: or r8, r9
    r8 = t269;

    // 0x18048a13b: shr edi, 1
    rdi = t270;

    // 0x18048a13d: and edi, 0x7f
    rdi = t271;

    // 0x18048a140: add ebx, edi
    rbx = t272;

    // 0x18048a148: sete r9b
    r9 = t273;

    // 0x18048a14c: and r9d, edx
    r9 = t274;

    // 0x18048a153: seta dl
    rdx = t275;

    // 0x18048a158: mov r12d, r11d
    r12 = t276;

    // 0x18048a15b: add r12d, edi
    r12 = t277;

    // 0x18048a15e: sete al
    rax = t278;

    // 0x18048a161: and eax, r11d
    rax = t279;

    // 0x18048a164: or eax, edx
    rax = t280;

    // 0x18048a169: adc ax, 0
    rax = t281;

    // 0x18048a16f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v11521;

    // 0x18048a176: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14976;

    // 0x18048a17d: adc r9w, 0
    r9 = t282;

    // 0x18048a186: sub r9d, eax
    r9 = t283;

    // 0x18048a189: shl r9, 0x32
    r9 = t284;

    // 0x18048a197: and r8, rax
    r8 = t285;

    // 0x18048a19a: or r8, r9
    r8 = t286;

    // 0x18048a19d: mov r11, qword ptr [rbp - 0xf0]
    r11 = v14034;

    // 0x18048a1a4: sub r11, r8
    r11 = t287;

    // 0x18048a1a7: mov rax, r11
    rax = v16024;

    // 0x18048a1aa: mov rbx, qword ptr [rbp - 0x98]
    rbx = v13208;

    // 0x18048a1b1: imul rax, rbx
    rax = t288;

    // 0x18048a1b5: add r8, rax
    r8 = t289;

    // 0x18048a1b8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v14006;

    // 0x18048a1bf: sub rdx, r8
    rdx = t290;

    // 0x18048a1c2: mov rcx, rdx
    rcx = v16050;

    // 0x18048a1c5: mov r9, rdx
    r9 = v16050;

    // 0x18048a1c8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13406;

    // 0x18048a1cc: imul rcx, rdi
    rcx = v16058;

    // 0x18048a1d0: add rax, rcx
    rax = t291;

    // 0x18048a1d3: sub r11, rax
    r11 = t292;

    // 0x18048a1d6: mov r12, qword ptr [rbp - 0x18]
    r12 = v13570;

    // 0x18048a1e8: mov r10, qword ptr [rbp - 0x88]
    r10 = v11519;

    // 0x18048a1f2: sub rax, r8
    rax = t293;

    // 0x18048a1f5: sub rax, rcx
    rax = t294;

    // 0x18048a1f8: add rcx, r11
    rcx = v16064;

    // 0x18048a1fb: sub rax, r11
    rax = v16109;

    // 0x18048a208: add rdx, rax
    rdx = t295;

    // 0x18048a20b: lea rax, [rcx + r8]
    rax = t296;

    // 0x18048a20f: mov r8, r9
    r8 = v16060;

    // 0x18048a212: sub r8, rcx
    r8 = t297;

    // 0x18048a215: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15143;

    // 0x18048a219: imul rdx, rsi
    rdx = t298;

    // 0x18048a21d: add rax, rdx
    rax = t299;

    // 0x18048a220: sub r8, rdx
    r8 = t300;

    // 0x18048a223: mov r11, qword ptr [rbp - 0x48]
    r11 = v15199;

    // 0x18048a22b: add r8, rax
    r8 = v16161;

    // 0x18048a23c: mov rax, r15
    rax = v15285;

    // 0x18048a23f: shl rax, 0x19
    rax = t301;

    // 0x18048a24c: sete cl
    rcx = t302;

    // 0x18048a24f: and ecx, dword ptr [rbp - 0x60]
    rcx = t303;

    // 0x18048a252: add ecx, dword ptr [rbp - 0x160]
    rcx = t304;

    // 0x18048a258: mov r15, qword ptr [rbp - 0x28]
    r15 = v15235;

    // 0x18048a25c: add rax, r15
    rax = t305;

    // 0x18048a269: and rax, rdx
    rax = t306;

    // 0x18048a26c: shl rcx, 0x32
    rcx = t307;

    // 0x18048a270: or rax, rcx
    rax = t308;

    // 0x18048a273: mov r9, rdi
    r9 = v16062;

    // 0x18048a276: or r9, rbx
    r9 = t309;

    // 0x18048a279: or r9, r12
    r9 = v16290;

    // 0x18048a27c: or r9, rsi
    r9 = t310;

    // 0x18048a27f: mov rdx, r13
    rdx = v15800;

    // 0x18048a282: sub rdx, rax
    rdx = t311;

    // 0x18048a285: mov rcx, r9
    rcx = v16304;

    // 0x18048a288: or rcx, r11
    rcx = v16321;

    // 0x18048a28b: mov r13, r11
    r13 = v16177;

    // 0x18048a28e: imul rcx, rdx
    rcx = t312;

    // 0x18048a292: add rcx, rax
    rcx = t313;

    // 0x18048a29c: mov dl, byte ptr [rbp - 0x68]
    rdx = t314;

    // 0x18048a29f: or dl, byte ptr [rbp - 2]
    rdx = t315;

    // 0x18048a2a2: mov al, byte ptr [rbp - 6]
    rax = t316;

    // 0x18048a2a5: mov cl, byte ptr [rbp - 3]
    rcx = t317;

    // 0x18048a2a8: or cl, al
    rcx = t317;

    // 0x18048a2aa: or dl, cl
    rdx = t318;

    // 0x18048a2ac: mov cl, byte ptr [rbp - 4]
    rcx = t319;

    // 0x18048a2af: or cl, al
    rcx = t319;

    // 0x18048a2b1: and cl, dl
    rcx = t320;

    // 0x18048a2b3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12521;

    // 0x18048a2ba: mov rdx, r8
    rdx = v16398;

    // 0x18048a2bd: mov rbx, qword ptr [rbp - 0x158]
    rbx = v12601;

    // 0x18048a2c4: sub rdx, rbx
    rdx = t321;

    // 0x18048a2c7: movzx eax, cl
    rax = t322;

    // 0x18048a2ca: mov rcx, rax
    rcx = v16414;

    // 0x18048a2cd: or rcx, r11
    rcx = v16416;

    // 0x18048a2d0: imul rcx, rdx
    rcx = t323;

    // 0x18048a2d4: add rcx, rbx
    rcx = t324;

    // 0x18048a2d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v14086;

    // 0x18048a2de: sub rsi, rbx
    rsi = t325;

    // 0x18048a2e1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v14073;

    // 0x18048a2e8: sbb rdx, r8
    rdx = t326;

    // 0x18048a2eb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v11540;

    // 0x18048a2f5: mov r12, qword ptr [rbp - 0x58]
    r12 = v14820;

    // 0x18048a2fc: or rax, rdi
    rax = v16414;

    // 0x18048a2ff: imul rdx, rax
    rdx = t327;

    // 0x18048a303: mov r11, rdx
    r11 = v16482;

    // 0x18048a306: mul rsi
    rax = t328;
    rdx = t329;

    // 0x18048a309: or rdx, r11
    rdx = t330;

    // 0x18048a30c: add rax, rbx
    rax = t331;

    // 0x18048a30f: adc rdx, r8
    rdx = t332;

    // 0x18048a320: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15285;

    // 0x18048a327: shl edx, 0x19
    rdx = t333;

    // 0x18048a32a: or edx, r15d
    rdx = t334;

    // 0x18048a336: shr edx, cl
    rdx = t335;

    // 0x18048a338: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12104;

    // 0x18048a33f: sub rcx, rdx
    rcx = t336;

    // 0x18048a342: imul rcx, r9
    rcx = t337;

    // 0x18048a346: mov rsi, qword ptr [rbp - 0x168]
    rsi = v12148;

    // 0x18048a34d: sub rsi, rdx
    rsi = t338;

    // 0x18048a350: add rdx, rcx
    rdx = t339;

    // 0x18048a353: sub rsi, rcx
    rsi = t340;

    // 0x18048a360: add rcx, rsi
    rcx = t341;

    // 0x18048a367: add rcx, rdx
    rcx = v16605;

    // 0x18048a36a: mov rsi, r8
    rsi = v16398;

    // 0x18048a36d: mov r13, qword ptr [rbp - 0x110]
    r13 = v14112;

    // 0x18048a374: sub rsi, r13
    rsi = v16643;

    // 0x18048a37d: mov r15, qword ptr [rbp - 0x118]
    r15 = v14099;

    // 0x18048a384: sbb r8, r15
    r8 = t342;

    // 0x18048a387: mov r9d, dword ptr [rbp - 0x38]
    r9 = t343;

    // 0x18048a38b: and r9b, byte ptr [rbp - 5]
    r9 = t344;

    // 0x18048a38f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12015;

    // 0x18048a399: and r9b, dl
    r9 = t345;

    // 0x18048a39c: movzx edx, r9b
    rdx = t346;

    // 0x18048a3a0: mov r9, qword ptr [rbp - 0x78]
    r9 = v14149;

    // 0x18048a3a4: and r9d, edx
    r9 = t347;

    // 0x18048a3a7: or r9d, r10d
    r9 = t348;

    // 0x18048a3aa: imul r8, r9
    r8 = t349;

    // 0x18048a3ae: imul rsi, r9
    rsi = t350;

    // 0x18048a3b2: mov rdx, rsi
    rdx = v16719;

    // 0x18048a3b5: mov r11, rsi
    r11 = v16719;

    // 0x18048a3b8: add rdx, r13
    rdx = v16723;

    // 0x18048a3bb: mov rsi, r8
    rsi = v16715;

    // 0x18048a3be: mov r9, r8
    r9 = v16715;

    // 0x18048a3c1: adc rsi, r15
    rsi = t351;

    // 0x18048a3cb: mov rax, qword ptr [rbp - 0xe0]
    rax = v12384;

    // 0x18048a3d2: sub rax, r13
    rax = v16758;

    // 0x18048a3d5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v12407;

    // 0x18048a3dc: sbb r8, r15
    r8 = v16768;

    // 0x18048a3df: sub rax, r11
    rax = t352;

    // 0x18048a3e2: sbb r8, r9
    r8 = t353;

    // 0x18048a3ed: add rax, rdx
    rax = v16727;

    // 0x18048a3f0: adc r8, rsi
    r8 = t354;

    // 0x18048a408: mov rdx, qword ptr [rbp - 0x128]
    rdx = v13599;

    // 0x18048a40f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v14364;

    // 0x18048a413: sub rcx, rdx
    rcx = t355;

    // 0x18048a420: add rax, rcx
    rax = t356;

    // 0x18048a423: mov r9, qword ptr [rbp - 0x30]
    r9 = v14637;

    // 0x18048a427: imul rax, r9
    rax = t357;

    // 0x18048a42b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14875;

    // 0x18048a432: sub rcx, rax
    rcx = t358;

    // 0x18048a435: mov rsi, rcx
    rsi = v16889;

    // 0x18048a442: add rcx, rsi
    rcx = t359;

    // 0x18048a44c: add rdx, rax
    rdx = t360;

    // 0x18048a459: add rax, rdx
    rax = t361;

    // 0x18048a460: add rax, rcx
    rax = v16927;

    // 0x18048a474: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13208;

    // 0x18048a47b: imul rax, rcx
    rax = t362;

    // 0x18048a489: imul rdx, rcx
    rdx = t363;

    // 0x18048a497: add rcx, rdx
    rcx = t364;

    // 0x18048a49a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v16974;

    // 0x18048a49f: sub rdx, rcx
    rdx = t365;

    // 0x18048a4ac: add rsi, rdx
    rsi = t366;

    // 0x18048a4b4: sub rdx, rsi
    rdx = v16986;

    // 0x18048a4c1: add rdi, rdx
    rdi = t367;

    // 0x18048a4c4: imul rdi, qword ptr [rbp - 0xd0]
    rdi = v17018;

    // 0x18048a4cc: sub rdx, rdi
    rdx = t368;

    // 0x18048a4d9: add r8, rdx
    r8 = t369;

    // 0x18048a4dc: imul r8, r9
    r8 = t370;

    // 0x18048a4e0: sub rdx, r8
    rdx = t371;

    // 0x18048a4ed: add r9, rdx
    r9 = t372;

    // 0x18048a4f5: sub rdx, r9
    rdx = v17052;

    // 0x18048a502: add r10, rdx
    r10 = t373;

    // 0x18048a509: add rax, qword ptr [rbp - 0x170]
    rax = t374;

    // 0x18048a510: add rax, rcx
    rax = t375;

    // 0x18048a513: add rax, rsi
    rax = v17104;

    // 0x18048a516: add rax, rdi
    rax = t376;

    // 0x18048a519: add rax, r8
    rax = t377;

    // 0x18048a51c: add rax, r9
    rax = v17128;

    // 0x18048a51f: add rax, r10
    rax = v17136;

    // 0x18048a52c: add rcx, rax
    rcx = t378;

    // 0x18048a52f: add rcx, qword ptr [rbp - 0x10]
    rcx = t379;

    // 0x18048a533: mov r12, r14
    r12 = v15956;

    // 0x18048a53d: pop rbp
    rbp = v11488;

    // 0x1803f3dba: mov rsp, r12
    rsp = v17170;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15221;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16183;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16336;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10067;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10151;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v16429;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    zmm1 = t380;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16635;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t381;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v17214;

    // 0x180185aa0: mov rbx, rcx
    rbx = v17212;

    // 0x180185aad: mov rdx, rcx
    rdx = v17212;

    // 0x180185ab0: imul rdx, rax
    rdx = t382;

    // 0x180185ab4: mov r15, rdx
    r15 = v17366;

    // 0x180185ab7: shr r15, 0x20
    r15 = t383;

    // 0x180185abb: mov rcx, rdx
    rcx = v17366;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t384;

    // 0x180185ac2: shr r15, cl
    r15 = t385;

    // 0x180185ac5: xor r15, rdx
    r15 = t386;

    // 0x180185ac8: imul r15, rax
    r15 = t387;

    // 0x180185acc: xor r15, rbx
    r15 = t388;

    // 0x180185ad9: imul rax, r15
    rax = t389;

    // 0x180185ae4: neg rax
    rax = t390;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t391;

    // 0x180185b00: neg rax
    rax = t392;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t393;

    // 0x180185b1c: neg rax
    rax = t394;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t395;

    // 0x180185b38: neg rax
    rax = t396;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t397;

    // 0x180185b57: xor r8, rbx
    r8 = t398;

    // 0x180185b5a: xor r8, rax
    r8 = t399;

    // 0x180185b67: imul rax, r15
    rax = t400;

    // 0x180185b72: sub r9, rax
    r9 = t401;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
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
    *(uint8_t*)0x7fff001fee7f = t409;
    *(uint8_t*)0x7fff001fee7e = t410;
    *(uint8_t*)0x7fff001fee7d = t411;
    *(uint8_t*)0x7fff001fee7c = t412;
    *(uint8_t*)0x7fff001fee7b = t413;
    *(uint8_t*)0x7fff001fee7a = t414;
    *(uint8_t*)0x7fff001fee79 = t415;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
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
    *(uint8_t*)0x7fff001feebf = t423;
    *(uint8_t*)0x7fff001feebe = t424;
    *(uint8_t*)0x7fff001feebd = t425;
    *(uint8_t*)0x7fff001feebc = t426;
    *(uint8_t*)0x7fff001feebb = t427;
    *(uint8_t*)0x7fff001feeba = t428;
    *(uint8_t*)0x7fff001feeb9 = t429;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t430;
    *(uint8_t*)0x7fff001feec6 = t431;
    *(uint8_t*)0x7fff001feec5 = t432;
    *(uint8_t*)0x7fff001feec4 = t433;
    *(uint8_t*)0x7fff001feec3 = t434;
    *(uint8_t*)0x7fff001feec2 = t435;
    *(uint8_t*)0x7fff001feec1 = t436;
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
    *(uint8_t*)0x7fff001feee7 = t437;
    *(uint8_t*)0x7fff001feee6 = t438;
    *(uint8_t*)0x7fff001feee5 = t439;
    *(uint8_t*)0x7fff001feee4 = t440;
    *(uint8_t*)0x7fff001feee3 = t441;
    *(uint8_t*)0x7fff001feee2 = t442;
    *(uint8_t*)0x7fff001feee1 = t443;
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
    *(uint8_t*)0x7fff001feeff = t444;
    *(uint8_t*)0x7fff001feefe = t445;
    *(uint8_t*)0x7fff001feefd = t446;
    *(uint8_t*)0x7fff001feefc = t447;
    *(uint8_t*)0x7fff001feefb = t448;
    *(uint8_t*)0x7fff001feefa = t449;
    *(uint8_t*)0x7fff001feef9 = t450;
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
    *(uint8_t*)0x7fff001fef0f = t451;
    *(uint8_t*)0x7fff001fef0e = t452;
    *(uint8_t*)0x7fff001fef0d = t453;
    *(uint8_t*)0x7fff001fef0c = t454;
    *(uint8_t*)0x7fff001fef0b = t455;
    *(uint8_t*)0x7fff001fef0a = t456;
    *(uint8_t*)0x7fff001fef09 = t457;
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
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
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
    *(uint8_t*)0x7fff001fef7f = t472;
    *(uint8_t*)0x7fff001fef7e = t473;
    *(uint8_t*)0x7fff001fef7d = t474;
    *(uint8_t*)0x7fff001fef7c = t475;
    *(uint8_t*)0x7fff001fef7b = t476;
    *(uint8_t*)0x7fff001fef7a = t477;
    *(uint8_t*)0x7fff001fef79 = t478;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t479;
    *(uint8_t*)0x7fff001fefbe = t480;
    *(uint8_t*)0x7fff001fefbd = t481;
    *(uint8_t*)0x7fff001fefbc = t482;
    *(uint8_t*)0x7fff001fefbb = t483;
    *(uint8_t*)0x7fff001fefba = t484;
    *(uint8_t*)0x7fff001fefb9 = t485;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d111e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c2b6ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c2b6bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181026a22: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181026a30: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x181026a4f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2811;

    // 0x181026a5d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x181026a6e: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026b98: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6ae806fe6dd38ae0;

    // 0x181026ba6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3214;

    // 0x181026bb1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3236;

    // 0x181026bc1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4d4b2cf6762a617f;

    // 0x181026bc7: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3272;

    // 0x181026bdb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4d4b2cf6762a6180;

    // 0x181026bde: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x181026be6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3313;

    // 0x181026bf6: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181026c06: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3357;

    // 0x181026c0e: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181026c16: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x181026c2f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x181026c33: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026cd1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026cd8: mov dword ptr [rbp - 0xfc], r9d
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x181026d14: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x21;
    *(uint8_t*)0x7fff001fec26 = 0xc8;
    *(uint8_t*)0x7fff001fec25 = 0x66;
    *(uint8_t*)0x7fff001fec24 = 0xd;
    *(uint8_t*)0x7fff001fec23 = 0x65;
    *(uint8_t*)0x7fff001fec22 = 0x71;
    *(uint8_t*)0x7fff001fec21 = 0x50;
    *(uint64_t*)0x7fff001fec20 = v3618;

    // 0x181026d27: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026d30: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x181026d78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026d83: mov dword ptr [rbp - 0xf4], ecx
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x181026d8e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3864;

    // 0x181026da4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3904;

    // 0x181026db8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x943261a40a45ad67;

    // 0x181026dbe: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3938;

    // 0x181026dd1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x943261a40a45ad68;

    // 0x181026dda: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3968;

    // 0x181026dee: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3987;

    // 0x181026dfc: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4007;

    // 0x181026e03: cmp r12, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026e94: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ffb573c0760dd55;

    // 0x181026e9b: mov dword ptr [rbp - 0xec], esi
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x181026edb: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x78;
    *(uint8_t*)0x7fff001fec2e = 0x26;
    *(uint8_t*)0x7fff001fec2d = 0xc2;
    *(uint8_t*)0x7fff001fec2c = 0x24;
    *(uint8_t*)0x7fff001fec2b = 0x40;
    *(uint8_t*)0x7fff001fec2a = 0x52;
    *(uint8_t*)0x7fff001fec29 = 0x6f;
    *(uint64_t*)0x7fff001fec28 = v4198;

    // 0x181026eee: cmp r12, rax
    *(bytes<0>*)<sym> = 0x533abd1dce0d4ccc;

    // 0x181026ef7: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4322;

    // 0x181026f3d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x406c29e2d11a6ff0;

    // 0x181026f48: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x181026f55: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4427;

    // 0x181026f72: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x10;

    // 0x181026f8a: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026fde: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4615;

    // 0x181027037: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4712;

    // 0x181027087: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x27;
    *(uint8_t*)0x7fff001fec8e = 0x56;
    *(uint8_t*)0x7fff001fec8d = 0xb;
    *(uint8_t*)0x7fff001fec8c = 0xf4;
    *(uint8_t*)0x7fff001fec8b = 0x91;
    *(uint8_t*)0x7fff001fec8a = 0x1c;
    *(uint8_t*)0x7fff001fec89 = 0x5;
    *(uint64_t*)0x7fff001fec88 = v4684;

    // 0x1810270a0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4845;

    // 0x1810270f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf62a8875d7fd3f3a;

    // 0x1810270f6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4953;

    // 0x181027108: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4970;

    // 0x18102717c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5104;

    // 0x181027189: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5124;

    // 0x1810271a5: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x76;
    *(uint8_t*)0x7fff001fec36 = 0x24;
    *(uint8_t*)0x7fff001fec35 = 0x79;
    *(uint8_t*)0x7fff001fec34 = 0xb8;
    *(uint8_t*)0x7fff001fec33 = 0xe1;
    *(uint8_t*)0x7fff001fec32 = 0xb8;
    *(uint8_t*)0x7fff001fec31 = 0xdd;
    *(uint64_t*)0x7fff001fec30 = v5160;

    // 0x1810271b2: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1810271ee: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5096;

    // 0x181027204: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x69;
    *(uint8_t*)0x7fff001fec5e = 0x24;
    *(uint8_t*)0x7fff001fec5d = 0x71;
    *(uint8_t*)0x7fff001fec5c = 0xc8;
    *(uint8_t*)0x7fff001fec5b = 0xba;
    *(uint8_t*)0x7fff001fec5a = 0xf6;
    *(uint8_t*)0x7fff001fec59 = 0xfa;
    *(uint64_t*)0x7fff001fec58 = v5278;

    // 0x181027210: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x181027256: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x99;
    *(uint8_t*)0x7fff001fec66 = 0x50;
    *(uint8_t*)0x7fff001fec65 = 0xad;
    *(uint8_t*)0x7fff001fec64 = 0x68;
    *(uint8_t*)0x7fff001fec63 = 0xab;
    *(uint8_t*)0x7fff001fec62 = 0xbd;
    *(uint8_t*)0x7fff001fec61 = 0x2e;
    *(uint64_t*)0x7fff001fec60 = v5371;

    // 0x181027265: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x181027272: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5409;

    // 0x1810272f0: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v5552;

    // 0x181027306: cmp r13, rax
    *(bytes<0>*)<sym> = 0x891a94f2ab1bfc26;

    // 0x18102730f: mov dword ptr [rbp - 0xdc], ecx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18102734d: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v5537;

    // 0x181027360: cmp r10, rax
    *(bytes<0>*)<sym> = 0xce137557ce94bc7c;

    // 0x181027367: mov dword ptr [rbp - 0xd4], edi
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1810273aa: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf7ef733911f5ec33;

    // 0x1810273c2: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1810273cf: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5813;

    // 0x1810273ee: mov qword ptr [rbp - 0x170], r14
    *(uint64_t*)0x7fff001fecc0 = v5852;

    // 0x1810273f9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5870;

    // 0x181027400: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5883;

    // 0x181027443: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t486;
    *(uint8_t*)0x7fff001fecae = t487;
    *(uint8_t*)0x7fff001fecad = t488;
    *(uint8_t*)0x7fff001fecac = t489;
    *(uint8_t*)0x7fff001fecab = t490;
    *(uint8_t*)0x7fff001fecaa = t491;
    *(uint8_t*)0x7fff001feca9 = t492;
    *(uint64_t*)0x7fff001feca8 = v5936;

    // 0x18102745f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t493;
    *(uint8_t*)0x7fff001fec9e = t494;
    *(uint8_t*)0x7fff001fec9d = t495;
    *(uint8_t*)0x7fff001fec9c = t496;
    *(uint8_t*)0x7fff001fec9b = t497;
    *(uint8_t*)0x7fff001fec9a = t498;
    *(uint8_t*)0x7fff001fec99 = t499;
    *(uint64_t*)0x7fff001fec98 = v5965;

    // 0x181027469: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5980;

    // 0x181027474: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v5993;

    // 0x18102747c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t500;
    *(uint8_t*)0x7fff001fecde = t501;
    *(uint8_t*)0x7fff001fecdd = t502;
    *(uint8_t*)0x7fff001fecdc = t503;
    *(uint8_t*)0x7fff001fecdb = t504;
    *(uint8_t*)0x7fff001fecda = t505;
    *(uint8_t*)0x7fff001fecd9 = t506;
    *(uint64_t*)0x7fff001fecd8 = v6006;

    // 0x18102748a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t507;
    *(uint8_t*)0x7fff001fecce = t508;
    *(uint8_t*)0x7fff001feccd = t509;
    *(uint8_t*)0x7fff001feccc = t510;
    *(uint8_t*)0x7fff001feccb = t511;
    *(uint8_t*)0x7fff001fecca = t512;
    *(uint8_t*)0x7fff001fecc9 = t513;
    *(uint64_t*)0x7fff001fecc8 = v6019;

    // 0x181027498: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t514;
    *(uint8_t*)0x7fff001feca6 = t515;
    *(uint8_t*)0x7fff001feca5 = t516;
    *(uint8_t*)0x7fff001feca4 = t517;
    *(uint8_t*)0x7fff001feca3 = t518;
    *(uint8_t*)0x7fff001feca2 = t519;
    *(uint8_t*)0x7fff001feca1 = t520;
    *(uint64_t*)0x7fff001feca0 = v6032;

    // 0x1810274a6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t521;
    *(uint8_t*)0x7fff001fece6 = t522;
    *(uint8_t*)0x7fff001fece5 = t523;
    *(uint8_t*)0x7fff001fece4 = t524;
    *(uint8_t*)0x7fff001fece3 = t525;
    *(uint8_t*)0x7fff001fece2 = t526;
    *(uint8_t*)0x7fff001fece1 = t527;
    *(uint64_t*)0x7fff001fece0 = v6045;

    // 0x1810274b4: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6058;

    // 0x1810274c2: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6071;

    // 0x1810274d0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6084;

    // 0x1810274de: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6097;

    // 0x1810274fa: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t528;
    *(uint8_t*)0x7fff001fed26 = t529;
    *(uint8_t*)0x7fff001fed25 = t530;
    *(uint8_t*)0x7fff001fed24 = t531;
    *(uint8_t*)0x7fff001fed23 = t532;
    *(uint8_t*)0x7fff001fed22 = t533;
    *(uint8_t*)0x7fff001fed21 = t534;
    *(uint64_t*)0x7fff001fed20 = v6110;

    // 0x181027509: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6129;

    // 0x181027534: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6167;

    // 0x18102753f: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6186;

    // 0x181027549: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6205;

    // 0x181027553: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6224;

    // 0x181027616: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed20 = v6436;

    // 0x18102761a: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v6303;

    // 0x181027632: cmp rcx, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v6476;

    // 0x18102766d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x181027686: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810276d7: cmp rax, r15
    *(bytes<0>*)<sym> = v6680;

    // 0x18102774f: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027782: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18102779a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810277ed: cmp rdx, r15
    *(bytes<0>*)<sym> = v7084;

    // 0x181027875: mov dword ptr [rsi + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0x22;

    // 0x1810278c5: mov qword ptr [r10 + r9], rcx
    *(uint64_t*)0x7fff001fed20 = v7298;

    // 0x1810278da: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810278f6: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027948: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v7538;

    // 0x18102795c: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027973: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7587;

    // 0x18102799d: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810279b6: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027a56: mov qword ptr [r10 + rdx], r11
    *(uint64_t*)0x7fff001fed20 = v7863;

    // 0x181027aa4: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v7977;

    // 0x181027abf: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7992;

    // 0x181027aed: cmp r10d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x30;

    // 0x181027b06: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027b7c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8235;

    // 0x181027b88: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8256;

    // 0x181027bf9: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8372;

    // 0x181027c41: cmp rcx, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = v8453;

    // 0x181027c97: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v8564;

    // 0x181027cd5: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027cf0: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027d59: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027d61: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001fec07 = 0x7f;
    *(uint8_t*)0x7fff001fec06 = 0x6e;
    *(uint8_t*)0x7fff001fec05 = 0xc5;
    *(uint8_t*)0x7fff001fec04 = 0x18;
    *(uint8_t*)0x7fff001fec03 = 0xa0;
    *(uint8_t*)0x7fff001fec02 = 0x5d;
    *(uint8_t*)0x7fff001fec01 = 0x8a;
    *(uint64_t*)0x7fff001fec00 = v8617;

    // 0x181027dbc: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v8947;

    // 0x181027dcf: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v8974;

    // 0x181027dda: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8993;

    // 0x181027e13: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x181027e81: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9200;

    // 0x181027e93: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9229;

    // 0x181027f60: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v9450;

    // 0x181028021: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9672;

    // 0x181028075: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9754;

    // 0x181028144: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v10006;

    // 0x181028199: mov qword ptr [r14], r13
    *(uint64_t*)0x7fff001fee40 = v9680;

    // 0x18102819c: mov qword ptr [r14 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t535;
    *(uint8_t*)0x7fff001feebe = t536;
    *(uint8_t*)0x7fff001feebd = t537;
    *(uint8_t*)0x7fff001feebc = t538;
    *(uint8_t*)0x7fff001feebb = t539;
    *(uint8_t*)0x7fff001feeba = t540;
    *(uint8_t*)0x7fff001feeb9 = t541;
    *(uint64_t*)0x7fff001feeb8 = v9838;

    // 0x1810281a0: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t542;
    *(uint8_t*)0x7fff001feec6 = t543;
    *(uint8_t*)0x7fff001feec5 = t544;
    *(uint8_t*)0x7fff001feec4 = t545;
    *(uint8_t*)0x7fff001feec3 = t546;
    *(uint8_t*)0x7fff001feec2 = t547;
    *(uint8_t*)0x7fff001feec1 = t548;
    *(uint64_t*)0x7fff001feec0 = v9986;

    // 0x1810281a7: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t549;
    *(uint8_t*)0x7fff001feefe = t550;
    *(uint8_t*)0x7fff001feefd = t551;
    *(uint8_t*)0x7fff001feefc = t552;
    *(uint8_t*)0x7fff001feefb = t553;
    *(uint8_t*)0x7fff001feefa = t554;
    *(uint8_t*)0x7fff001feef9 = t555;
    *(uint64_t*)0x7fff001feef8 = v10067;

    // 0x1810281b5: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t556;
    *(uint8_t*)0x7fff001fef0e = t557;
    *(uint8_t*)0x7fff001fef0d = t558;
    *(uint8_t*)0x7fff001fef0c = t559;
    *(uint8_t*)0x7fff001fef0b = t560;
    *(uint8_t*)0x7fff001fef0a = t561;
    *(uint8_t*)0x7fff001fef09 = t562;
    *(uint64_t*)0x7fff001fef08 = v10151;

    // 0x181028221: mov qword ptr [r14 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t563;
    *(uint8_t*)0x7fff001fef36 = t564;
    *(uint8_t*)0x7fff001fef35 = t565;
    *(uint8_t*)0x7fff001fef34 = t566;
    *(uint8_t*)0x7fff001fef33 = t567;
    *(uint8_t*)0x7fff001fef32 = t568;
    *(uint8_t*)0x7fff001fef31 = t569;
    *(uint64_t*)0x7fff001fef30 = v10195;

    // 0x1810282af: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10420;

    // 0x18102831d: mov qword ptr [r8 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v10560;

    // 0x181028376: mov qword ptr [r8 + 0x140], rbx
    *(uint64_t*)0x7fff001fef80 = v10552;

    // 0x18102837d: mov qword ptr [r8 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10661;

    // 0x181028384: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10653;

    // 0x1810284b1: mov qword ptr [rsi + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v10898;

    // 0x1810284dc: mov qword ptr [rsi + 0x188], r12
    *(uint64_t*)0x7fff001fefc8 = v11061;

    // 0x1810284e3: mov qword ptr [rsi + 0x180], r10
    *(uint64_t*)0x7fff001fefc0 = v11053;

    // 0x18102857c: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11249;

    // 0x18048939b: push rbp
    *(uint8_t*)0x7fff001fee37 = t570;
    *(uint8_t*)0x7fff001fee36 = t571;
    *(uint8_t*)0x7fff001fee35 = t572;
    *(uint8_t*)0x7fff001fee34 = t573;
    *(uint8_t*)0x7fff001fee33 = t574;
    *(uint8_t*)0x7fff001fee32 = t575;
    *(uint8_t*)0x7fff001fee31 = t576;
    *(uint64_t*)0x7fff001fee30 = v11488;

    // 0x1804893ca: cmp r10, rax
    *(bytes<0>*)<sym> = 0xef8caf313136e520;

    // 0x1804893ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t577;
    *(uint8_t*)0x7fff001fee16 = t578;
    *(uint8_t*)0x7fff001fee15 = t579;
    *(uint8_t*)0x7fff001fee14 = t580;
    *(uint8_t*)0x7fff001fee13 = t581;
    *(uint8_t*)0x7fff001fee12 = t582;
    *(uint8_t*)0x7fff001fee11 = t583;
    *(uint64_t*)0x7fff001fee10 = v11546;

    // 0x180489402: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11592;

    // 0x180489427: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v11634;

    // 0x18048944c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11676;

    // 0x18048946a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v11515;

    // 0x180489474: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v11721;

    // 0x180489478: lea eax, [r15 + 0x78]
    *(bytes<0>*)<sym> = t584;

    // 0x180489481: and eax, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x18048948a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t586;
    *(uint8_t*)0x7fff001fed96 = t587;
    *(uint8_t*)0x7fff001fed95 = t588;
    *(uint8_t*)0x7fff001fed94 = t589;
    *(uint8_t*)0x7fff001fed93 = t590;
    *(uint8_t*)0x7fff001fed92 = t591;
    *(uint8_t*)0x7fff001fed91 = t592;
    *(uint64_t*)0x7fff001fed90 = v11755;

    // 0x180489493: cmp eax, 0x78
    *(bytes<0>*)<sym> = t593;

    // 0x180489499: add edx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1804894af: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t595;
    *(uint8_t*)0x7fff001fecd6 = t596;
    *(uint8_t*)0x7fff001fecd5 = t597;
    *(uint8_t*)0x7fff001fecd4 = t598;
    *(uint8_t*)0x7fff001fecd3 = t599;
    *(uint8_t*)0x7fff001fecd2 = t600;
    *(uint8_t*)0x7fff001fecd1 = t601;
    *(uint64_t*)0x7fff001fecd0 = v11817;

    // 0x1804894b8: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t602;

    // 0x1804894c2: and esi, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1804894c4: add esi, edi
    *(bytes<0>*)<sym> = t604;

    // 0x1804894e4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x60e411cd6cac3955;

    // 0x1804894f7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x60e411cd6cac3956;

    // 0x180489524: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11922;

    // 0x180489535: cmp r10, r8
    *(bytes<0>*)<sym> = 0x301561a3bd6d02b9;

    // 0x180489538: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180489549: cmp r10, r8
    *(bytes<0>*)<sym> = 0x301561a3bd6d02ba;

    // 0x180489570: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t605;
    *(uint8_t*)0x7fff001fedde = t606;
    *(uint8_t*)0x7fff001feddd = t607;
    *(uint8_t*)0x7fff001feddc = t608;
    *(uint8_t*)0x7fff001feddb = t609;
    *(uint8_t*)0x7fff001fedda = t610;
    *(uint8_t*)0x7fff001fedd9 = t611;
    *(uint64_t*)0x7fff001fedd8 = v12056;

    // 0x18048959b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12104;

    // 0x1804895c6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x90;
    *(uint8_t*)0x7fff001fecce = 0xb8;
    *(uint8_t*)0x7fff001feccd = 0xc3;
    *(uint8_t*)0x7fff001feccc = 0x54;
    *(uint8_t*)0x7fff001feccb = 0xd7;
    *(uint8_t*)0x7fff001fecca = 0xec;
    *(uint8_t*)0x7fff001fecc9 = 0x39;
    *(uint64_t*)0x7fff001fecc8 = v12148;

    // 0x1804895f7: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v12215;

    // 0x18048961e: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12015;

    // 0x180489633: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t612;
    *(uint8_t*)0x7fff001fedb6 = t613;
    *(uint8_t*)0x7fff001fedb5 = t614;
    *(uint8_t*)0x7fff001fedb4 = t615;
    *(uint8_t*)0x7fff001fedb3 = t616;
    *(uint8_t*)0x7fff001fedb2 = t617;
    *(uint8_t*)0x7fff001fedb1 = t618;
    *(uint64_t*)0x7fff001fedb0 = v12295;

    // 0x18048965c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12343;

    // 0x180489664: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12358;

    // 0x180489688: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x39;
    *(uint8_t*)0x7fff001fed56 = 0xf9;
    *(uint8_t*)0x7fff001fed55 = 0xfc;
    *(uint8_t*)0x7fff001fed54 = 0xf9;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0x9c;
    *(uint8_t*)0x7fff001fed51 = 0x1e;
    *(uint64_t*)0x7fff001fed50 = v12384;

    // 0x18048969b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12407;

    // 0x1804896af: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v11521;

    // 0x180489718: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf3;
    *(uint64_t*)0x7fff001fece8 = v12534;

    // 0x180489723: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12553;

    // 0x180489731: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t619;

    // 0x180489735: adc ecx, 0
    *(bytes<0>*)<sym> = t620;

    // 0x180489742: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t621;
    *(uint8_t*)0x7fff001fecde = t622;
    *(uint8_t*)0x7fff001fecdd = t623;
    *(uint8_t*)0x7fff001fecdc = t624;
    *(uint8_t*)0x7fff001fecdb = t625;
    *(uint8_t*)0x7fff001fecda = t626;
    *(uint8_t*)0x7fff001fecd9 = t627;
    *(uint64_t*)0x7fff001fecd8 = v12601;

    // 0x180489749: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t628;
    *(uint8_t*)0x7fff001fed7e = t629;
    *(uint8_t*)0x7fff001fed7d = t630;
    *(uint8_t*)0x7fff001fed7c = t631;
    *(uint8_t*)0x7fff001fed7b = t632;
    *(uint8_t*)0x7fff001fed7a = t633;
    *(uint8_t*)0x7fff001fed79 = t634;
    *(uint64_t*)0x7fff001fed78 = v12521;

    // 0x18048975e: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11540;

    // 0x180489768: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t635;
    *(uint8_t*)0x7fff001fecfe = t636;
    *(uint8_t*)0x7fff001fecfd = t637;
    *(uint8_t*)0x7fff001fecfc = t638;
    *(uint8_t*)0x7fff001fecfb = t639;
    *(uint8_t*)0x7fff001fecfa = t640;
    *(uint8_t*)0x7fff001fecf9 = t641;
    *(uint64_t*)0x7fff001fecf8 = v12667;

    // 0x180489772: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t642;
    *(uint8_t*)0x7fff001fed06 = t643;
    *(uint8_t*)0x7fff001fed05 = t644;
    *(uint8_t*)0x7fff001fed04 = t645;
    *(uint8_t*)0x7fff001fed03 = t646;
    *(uint8_t*)0x7fff001fed02 = t647;
    *(uint8_t*)0x7fff001fed01 = t648;
    *(uint64_t*)0x7fff001fed00 = v12686;

    // 0x1804897b1: mov ecx, edx
    *(bytes<0>*)<sym> = t649;

    // 0x1804897f0: mov ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x18048982f: mov ecx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x180489851: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t652;
    *(uint8_t*)0x7fff001fedd6 = t653;
    *(uint8_t*)0x7fff001fedd5 = t654;
    *(uint8_t*)0x7fff001fedd4 = t655;
    *(uint8_t*)0x7fff001fedd3 = t656;
    *(uint8_t*)0x7fff001fedd2 = t657;
    *(uint8_t*)0x7fff001fedd1 = t658;
    *(uint64_t*)0x7fff001fedd0 = v11517;

    // 0x180489875: mov ecx, edx
    *(bytes<0>*)<sym> = t659;

    // 0x180489895: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13029;

    // 0x1804898c7: mov ecx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1804898e2: cmp r15, rax
    *(bytes<0>*)<sym> = t661;

    // 0x180489921: and r15d, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x180489927: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t663;
    *(uint8_t*)0x7fff001fed9e = t664;
    *(uint8_t*)0x7fff001fed9d = t665;
    *(uint8_t*)0x7fff001fed9c = t666;
    *(uint8_t*)0x7fff001fed9b = t667;
    *(uint8_t*)0x7fff001fed9a = t668;
    *(uint8_t*)0x7fff001fed99 = t669;
    *(uint64_t*)0x7fff001fed98 = v13208;

    // 0x1804899d0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13406;

    // 0x180489a22: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3867c04344c53764;

    // 0x180489a59: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13570;

    // 0x180489a67: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x42;
    *(uint8_t*)0x7fff001fed0e = 0x2a;
    *(uint8_t*)0x7fff001fed0d = 0xd5;
    *(uint8_t*)0x7fff001fed0c = 0xc5;
    *(uint8_t*)0x7fff001fed0b = 0x74;
    *(uint8_t*)0x7fff001fed0a = 0xf5;
    *(uint8_t*)0x7fff001fed09 = 0xe5;
    *(uint64_t*)0x7fff001fed08 = v13599;

    // 0x180489abc: mov ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x180489ac4: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v13715;

    // 0x180489aee: mov ecx, edx
    *(bytes<0>*)<sym> = t678;

    // 0x180489b01: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xb0;
    *(uint8_t*)0x7fff001fedae = 0xa5;
    *(uint8_t*)0x7fff001fedad = 0x42;
    *(uint8_t*)0x7fff001fedac = 0xb2;
    *(uint8_t*)0x7fff001fedab = 0x2c;
    *(uint8_t*)0x7fff001fedaa = 0xf5;
    *(uint8_t*)0x7fff001feda9 = 0x5b;
    *(uint64_t*)0x7fff001feda8 = v11519;

    // 0x180489b0e: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x36;

    // 0x180489b2e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13848;

    // 0x180489b39: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t679;
    *(uint8_t*)0x7fff001fee0e = t680;
    *(uint8_t*)0x7fff001fee0d = t681;
    *(uint8_t*)0x7fff001fee0c = t682;
    *(uint8_t*)0x7fff001fee0b = t683;
    *(uint8_t*)0x7fff001fee0a = t684;
    *(uint8_t*)0x7fff001fee09 = t685;
    *(uint64_t*)0x7fff001fee08 = v13861;

    // 0x180489b4a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x180489b4d: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t687;
    *(uint8_t*)0x7fff001fee2d = t687;

    // 0x180489b55: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = t688;
    *(uint8_t*)0x7fff001fee2b = t688;

    // 0x180489b7f: mov ecx, edx
    *(bytes<0>*)<sym> = t689;

    // 0x180489b9a: cmp r9, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x180489baa: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180489bb0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x42;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x85;
    *(uint8_t*)0x7fff001fed6c = 0x9d;
    *(uint8_t*)0x7fff001fed6b = 0xb4;
    *(uint8_t*)0x7fff001fed6a = 0xdb;
    *(uint8_t*)0x7fff001fed69 = 0xcb;
    *(uint64_t*)0x7fff001fed68 = v13993;

    // 0x180489bbb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t691;
    *(uint8_t*)0x7fff001fed3e = t692;
    *(uint8_t*)0x7fff001fed3d = t693;
    *(uint8_t*)0x7fff001fed3c = t694;
    *(uint8_t*)0x7fff001fed3b = t695;
    *(uint8_t*)0x7fff001fed3a = t696;
    *(uint8_t*)0x7fff001fed39 = t697;
    *(uint64_t*)0x7fff001fed38 = v14006;

    // 0x180489bc9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t698;
    *(uint8_t*)0x7fff001fede6 = t699;
    *(uint8_t*)0x7fff001fede5 = t700;
    *(uint8_t*)0x7fff001fede4 = t701;
    *(uint8_t*)0x7fff001fede3 = t702;
    *(uint8_t*)0x7fff001fede2 = t703;
    *(uint8_t*)0x7fff001fede1 = t704;
    *(uint64_t*)0x7fff001fede0 = v14021;

    // 0x180489bd4: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t705;
    *(uint8_t*)0x7fff001fed46 = t706;
    *(uint8_t*)0x7fff001fed45 = t707;
    *(uint8_t*)0x7fff001fed44 = t708;
    *(uint8_t*)0x7fff001fed43 = t709;
    *(uint8_t*)0x7fff001fed42 = t710;
    *(uint8_t*)0x7fff001fed41 = t711;
    *(uint64_t*)0x7fff001fed40 = v14034;

    // 0x180489be2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t712;
    *(uint8_t*)0x7fff001fed4e = t713;
    *(uint8_t*)0x7fff001fed4d = t714;
    *(uint8_t*)0x7fff001fed4c = t715;
    *(uint8_t*)0x7fff001fed4b = t716;
    *(uint8_t*)0x7fff001fed4a = t717;
    *(uint8_t*)0x7fff001fed49 = t718;
    *(uint64_t*)0x7fff001fed48 = v14047;

    // 0x180489bf0: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t719;
    *(uint8_t*)0x7fff001fedee = t720;
    *(uint8_t*)0x7fff001feded = t721;
    *(uint8_t*)0x7fff001fedec = t722;
    *(uint8_t*)0x7fff001fedeb = t723;
    *(uint8_t*)0x7fff001fedea = t724;
    *(uint8_t*)0x7fff001fede9 = t725;
    *(uint64_t*)0x7fff001fede8 = v14060;

    // 0x180489bfb: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14073;

    // 0x180489c09: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14086;

    // 0x180489c17: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14099;

    // 0x180489c25: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14112;

    // 0x180489c37: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fecb7 = t712;
    *(uint8_t*)0x7fff001fecb6 = t713;
    *(uint8_t*)0x7fff001fecb5 = t714;
    *(uint8_t*)0x7fff001fecb4 = t715;
    *(uint8_t*)0x7fff001fecb3 = t716;
    *(uint8_t*)0x7fff001fecb2 = t717;
    *(uint8_t*)0x7fff001fecb1 = t718;
    *(uint64_t*)0x7fff001fecb0 = v14047;

    // 0x180489c3f: mov dword ptr [rsi + r12], r8d
    *(uint8_t*)0x7fff001fecb3 = t716;
    *(uint8_t*)0x7fff001fecb2 = t717;
    *(uint8_t*)0x7fff001fecb1 = t718;
    *(uint32_t*)0x7fff001fecb0 = t726;

    // 0x180489c49: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14149;

    // 0x180489c4d: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t727;
    *(uint8_t*)0x7fff001fee2e = t727;

    // 0x180489c74: mov ecx, edx
    *(bytes<0>*)<sym> = t728;

    // 0x180489c81: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fecb0 = v14215;

    // 0x180489c91: mov qword ptr [rdx + r11], rcx
    *(uint64_t*)0x7fff001fecb0 = v14228;

    // 0x180489c9c: mov r12d, r15d
    *(bytes<0>*)<sym> = t729;

    // 0x180489cb4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x180489cba: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t731;

    // 0x180489ce1: mov ecx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x180489cf0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t733;
    *(uint8_t*)0x7fff001fedc6 = t734;
    *(uint8_t*)0x7fff001fedc5 = t735;
    *(uint8_t*)0x7fff001fedc4 = t736;
    *(uint8_t*)0x7fff001fedc3 = t737;
    *(uint8_t*)0x7fff001fedc2 = t738;
    *(uint8_t*)0x7fff001fedc1 = t739;
    *(uint64_t*)0x7fff001fedc0 = v14364;

    // 0x180489dd9: movzx eax, r12b
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x180489ddd: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t742;

    // 0x180489de0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t743;
    *(uint8_t*)0x7fff001fee06 = t744;
    *(uint8_t*)0x7fff001fee05 = t745;
    *(uint8_t*)0x7fff001fee04 = t746;
    *(uint8_t*)0x7fff001fee03 = t747;
    *(uint8_t*)0x7fff001fee02 = t748;
    *(uint8_t*)0x7fff001fee01 = t749;
    *(uint64_t*)0x7fff001fee00 = v14637;

    // 0x180489e0c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14690;

    // 0x180489e72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa981b61d687a6130;

    // 0x180489eb4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x80;
    *(uint8_t*)0x7fff001fedb6 = 0x6a;
    *(uint8_t*)0x7fff001fedb5 = 0x66;
    *(uint8_t*)0x7fff001fedb4 = 0x3f;
    *(uint8_t*)0x7fff001fedb3 = 0x4e;
    *(uint8_t*)0x7fff001fedb2 = 0x64;
    *(uint8_t*)0x7fff001fedb1 = 0x48;
    *(uint64_t*)0x7fff001fedb0 = v14875;

    // 0x180489eee: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14820;

    // 0x180489ef5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t750;
    *(uint8_t*)0x7fff001fee26 = t751;
    *(uint8_t*)0x7fff001fee25 = t752;
    *(uint8_t*)0x7fff001fee24 = t753;
    *(uint8_t*)0x7fff001fee23 = t754;
    *(uint8_t*)0x7fff001fee22 = t755;
    *(uint8_t*)0x7fff001fee21 = t756;
    *(uint64_t*)0x7fff001fee20 = v14976;

    // 0x180489f81: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t757;
    *(uint8_t*)0x7fff001fede6 = t758;
    *(uint8_t*)0x7fff001fede5 = t759;
    *(uint8_t*)0x7fff001fede4 = t760;
    *(uint8_t*)0x7fff001fede3 = t761;
    *(uint8_t*)0x7fff001fede2 = t762;
    *(uint8_t*)0x7fff001fede1 = t763;
    *(uint64_t*)0x7fff001fede0 = v15143;

    // 0x180489fa3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15199;

    // 0x180489fae: lea ecx, [rdi + 0x70]
    *(bytes<0>*)<sym> = t764;

    // 0x180489fb6: and ecx, eax
    *(bytes<0>*)<sym> = t765;

    // 0x180489fb8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t766;
    *(uint8_t*)0x7fff001fee0e = t767;
    *(uint8_t*)0x7fff001fee0d = t768;
    *(uint8_t*)0x7fff001fee0c = t769;
    *(uint8_t*)0x7fff001fee0b = t770;
    *(uint8_t*)0x7fff001fee0a = t771;
    *(uint8_t*)0x7fff001fee09 = t772;
    *(uint64_t*)0x7fff001fee08 = v15235;

    // 0x180489fbe: shr eax, 4
    *(bytes<0>*)<sym> = t773;

    // 0x180489fc1: cmp ecx, 0x70
    *(bytes<0>*)<sym> = t774;

    // 0x180489fcc: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t775;

    // 0x180489fd6: add r15d, ecx
    *(bytes<0>*)<sym> = t776;

    // 0x180489fdc: shl ecx, 0x15
    *(bytes<0>*)<sym> = t777;

    // 0x180489fdf: or ecx, eax
    *(bytes<0>*)<sym> = t778;

    // 0x180489fe4: and r8d, 0xfff000
    *(bytes<0>*)<sym> = t779;

    // 0x180489feb: and ecx, 0xfff
    *(bytes<0>*)<sym> = t780;

    // 0x180489ff1: shr r8d, 0xc
    *(bytes<0>*)<sym> = t781;

    // 0x180489ff5: imul eax, r8d, 0xc8f
    *(bytes<0>*)<sym> = t782;

    // 0x180489ffe: shl edi, 0xc
    *(bytes<0>*)<sym> = t783;

    // 0x18048a001: imul edx, ecx, 0xc8f
    *(bytes<0>*)<sym> = t784;

    // 0x18048a007: add edi, edx
    *(bytes<0>*)<sym> = t785;

    // 0x18048a009: lea ecx, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t786;

    // 0x18048a00e: shl ebx, 0xc
    *(bytes<0>*)<sym> = t787;

    // 0x18048a011: add ebx, edi
    *(bytes<0>*)<sym> = t788;

    // 0x18048a01b: and r9d, edi
    *(bytes<0>*)<sym> = t789;

    // 0x18048a01e: and ebx, edi
    *(bytes<0>*)<sym> = t790;

    // 0x18048a020: shr eax, 0xc
    *(bytes<0>*)<sym> = t791;

    // 0x18048a023: shr ecx, 0xc
    *(bytes<0>*)<sym> = t792;

    // 0x18048a029: shr edi, 3
    *(bytes<0>*)<sym> = t793;

    // 0x18048a02c: and edi, 0xf
    *(bytes<0>*)<sym> = t794;

    // 0x18048a02f: imul edi, edi, 0xc8f
    *(bytes<0>*)<sym> = t795;

    // 0x18048a038: cmp edx, r9d
    *(bytes<0>*)<sym> = t796;

    // 0x18048a03b: lea edx, [r8 + r8*2]
    *(bytes<0>*)<sym> = t797;

    // 0x18048a043: add edi, edx
    *(bytes<0>*)<sym> = t798;

    // 0x18048a045: add edi, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x18048a047: add edi, eax
    *(bytes<0>*)<sym> = t800;

    // 0x18048a049: cmp ebx, r9d
    *(bytes<0>*)<sym> = t801;

    // 0x18048a04c: adc edi, r11d
    *(bytes<0>*)<sym> = t802;

    // 0x18048a052: shl r9d, 0x18
    *(bytes<0>*)<sym> = t803;

    // 0x18048a056: or r9d, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x18048a061: or eax, edx
    *(bytes<0>*)<sym> = t805;

    // 0x18048a066: sub ecx, eax
    *(bytes<0>*)<sym> = t806;

    // 0x18048a070: and eax, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x18048a072: add r9d, edx
    *(bytes<0>*)<sym> = t808;

    // 0x18048a075: add edx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x18048a07a: and r12d, ebx
    *(bytes<0>*)<sym> = t810;

    // 0x18048a083: and edx, r11d
    *(bytes<0>*)<sym> = t811;

    // 0x18048a086: neg edx
    *(bytes<0>*)<sym> = t812;

    // 0x18048a088: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t813;

    // 0x18048a08c: add r8d, 0xbffc
    *(bytes<0>*)<sym> = t814;

    // 0x18048a093: lea r14d, [rcx + 0xbffc]
    *(bytes<0>*)<sym> = t815;

    // 0x18048a09f: and r14d, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x18048a0a2: and r8d, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x18048a0a5: and r9d, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x18048a0aa: cmp eax, r9d
    *(bytes<0>*)<sym> = t819;

    // 0x18048a0b2: cmp r14d, r11d
    *(bytes<0>*)<sym> = t820;

    // 0x18048a0bb: cmp r12d, r9d
    *(bytes<0>*)<sym> = t821;

    // 0x18048a0df: movups xmmword ptr [rax + r12], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x39f9fcf9cb9c1eae;

    // 0x18048a0e4: movsd xmm0, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t822;

    // 0x18048a0ec: movsd xmm1, qword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t823;

    // 0x18048a0f4: movlhps xmm0, xmm1
    *(bytes<0>*)<sym> = t824;

    // 0x18048a109: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff33f = t642;
    *(uint8_t*)0x7fff001ff33e = t643;
    *(uint8_t*)0x7fff001ff33d = t644;
    *(uint8_t*)0x7fff001ff33c = t645;
    *(uint8_t*)0x7fff001ff33b = t646;
    *(uint8_t*)0x7fff001ff33a = t647;
    *(uint8_t*)0x7fff001ff339 = t648;
    *(uint8_t*)0x7fff001ff338 = t825;
    *(uint8_t*)0x7fff001ff337 = t635;
    *(uint8_t*)0x7fff001ff336 = t636;
    *(uint8_t*)0x7fff001ff335 = t637;
    *(uint8_t*)0x7fff001ff334 = t638;
    *(uint8_t*)0x7fff001ff333 = t639;
    *(uint8_t*)0x7fff001ff332 = t640;
    *(uint8_t*)0x7fff001ff331 = t641;
    *(uint128_t*)0x7fff001ff330 = v15736;

    // 0x18048a10d: mov eax, ebx
    *(bytes<0>*)<sym> = t826;

    // 0x18048a10f: sub eax, r11d
    *(bytes<0>*)<sym> = t827;

    // 0x18048a112: cmp r14d, r8d
    *(bytes<0>*)<sym> = t828;

    // 0x18048a115: lea r14d, [rax + rdx]
    *(bytes<0>*)<sym> = t829;

    // 0x18048a11c: sbb ecx, 0
    *(bytes<0>*)<sym> = t830;

    // 0x18048a12d: mov qword ptr [r9 + r12], r13
    *(uint8_t*)0x7fff001fecb7 = t831;
    *(uint8_t*)0x7fff001fecb6 = t832;
    *(uint8_t*)0x7fff001fecb5 = t833;
    *(uint8_t*)0x7fff001fecb4 = t834;
    *(uint8_t*)0x7fff001fecb3 = t835;
    *(uint8_t*)0x7fff001fecb2 = t836;
    *(uint8_t*)0x7fff001fecb1 = t837;
    *(uint64_t*)0x7fff001fecb0 = v15800;

    // 0x18048a13b: shr edi, 1
    *(bytes<0>*)<sym> = t838;

    // 0x18048a13d: and edi, 0x7f
    *(bytes<0>*)<sym> = t839;

    // 0x18048a140: add ebx, edi
    *(bytes<0>*)<sym> = t840;

    // 0x18048a145: test r14d, r14d
    *(bytes<0>*)<sym> = v15784;

    // 0x18048a14c: and r9d, edx
    *(bytes<0>*)<sym> = t841;

    // 0x18048a151: cmp eax, ebx
    *(bytes<0>*)<sym> = t842;

    // 0x18048a158: mov r12d, r11d
    *(bytes<0>*)<sym> = t843;

    // 0x18048a15b: add r12d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x18048a161: and eax, r11d
    *(bytes<0>*)<sym> = t845;

    // 0x18048a164: or eax, edx
    *(bytes<0>*)<sym> = t846;

    // 0x18048a166: cmp r14d, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x18048a16d: cmp ebx, edi
    *(bytes<0>*)<sym> = t848;

    // 0x18048a17a: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t849;
    *(uint8_t*)0x7fff001fee46 = t850;
    *(uint8_t*)0x7fff001fee45 = t851;
    *(uint8_t*)0x7fff001fee44 = t852;
    *(uint8_t*)0x7fff001fee43 = t853;
    *(uint8_t*)0x7fff001fee42 = t854;
    *(uint8_t*)0x7fff001fee41 = t855;
    *(uint64_t*)0x7fff001fee40 = v15958;

    // 0x18048a182: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t856;
    *(uint8_t*)0x7fff001feebe = t857;
    *(uint8_t*)0x7fff001feebd = t858;
    *(uint8_t*)0x7fff001feebc = t859;
    *(uint8_t*)0x7fff001feebb = t860;
    *(uint8_t*)0x7fff001feeba = t861;
    *(uint8_t*)0x7fff001feeb9 = t862;
    *(uint64_t*)0x7fff001feeb8 = v15221;

    // 0x18048a186: sub r9d, eax
    *(bytes<0>*)<sym> = t863;

    // 0x18048a22e: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t864;
    *(uint8_t*)0x7fff001feec6 = t865;
    *(uint8_t*)0x7fff001feec5 = t866;
    *(uint8_t*)0x7fff001feec4 = t867;
    *(uint8_t*)0x7fff001feec3 = t868;
    *(uint8_t*)0x7fff001feec2 = t869;
    *(uint8_t*)0x7fff001feec1 = t870;
    *(uint64_t*)0x7fff001feec0 = v16183;

    // 0x18048a235: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t871;
    *(uint8_t*)0x7fff001fed96 = t872;
    *(uint8_t*)0x7fff001fed95 = t873;
    *(uint8_t*)0x7fff001fed94 = t874;
    *(uint8_t*)0x7fff001fed93 = t875;
    *(uint8_t*)0x7fff001fed92 = t876;
    *(uint8_t*)0x7fff001fed91 = t877;
    *(uint64_t*)0x7fff001fed90 = v15285;

    // 0x18048a245: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = t878;

    // 0x18048a24f: and ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t879;

    // 0x18048a252: add ecx, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t880;

    // 0x18048a295: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t881;
    *(uint8_t*)0x7fff001feee6 = t882;
    *(uint8_t*)0x7fff001feee5 = t883;
    *(uint8_t*)0x7fff001feee4 = t884;
    *(uint8_t*)0x7fff001feee3 = t885;
    *(uint8_t*)0x7fff001feee2 = t886;
    *(uint8_t*)0x7fff001feee1 = t887;
    *(uint64_t*)0x7fff001feee0 = v16336;

    // 0x18048a2c7: movzx eax, cl
    *(bytes<0>*)<sym> = t888;
    *(bytes<0>*)<sym> = t889;

    // 0x18048a312: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t890;
    *(uint8_t*)0x7fff001fef36 = t891;
    *(uint8_t*)0x7fff001fef35 = t892;
    *(uint8_t*)0x7fff001fef34 = t893;
    *(uint8_t*)0x7fff001fef33 = t894;
    *(uint8_t*)0x7fff001fef32 = t895;
    *(uint8_t*)0x7fff001fef31 = t896;
    *(uint64_t*)0x7fff001fef30 = v16429;

    // 0x18048a319: mov qword ptr [r14 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t897;
    *(uint8_t*)0x7fff001fef8e = t898;
    *(uint8_t*)0x7fff001fef8d = t899;
    *(uint8_t*)0x7fff001fef8c = t900;
    *(uint8_t*)0x7fff001fef8b = t901;
    *(uint8_t*)0x7fff001fef8a = t902;
    *(uint8_t*)0x7fff001fef89 = t903;
    *(uint64_t*)0x7fff001fef88 = v16508;

    // 0x18048a327: shl edx, 0x19
    *(bytes<0>*)<sym> = t904;

    // 0x18048a32a: or edx, r15d
    *(bytes<0>*)<sym> = t905;

    // 0x18048a336: shr edx, cl
    *(bytes<0>*)<sym> = t906;

    // 0x18048a387: mov r9d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t731;

    // 0x18048a39c: movzx edx, r9b
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x18048a3a4: and r9d, edx
    *(bytes<0>*)<sym> = t909;

    // 0x18048a3a7: or r9d, r10d
    *(bytes<0>*)<sym> = t910;

    // 0x18048a3c4: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t911;
    *(uint8_t*)0x7fff001fef86 = t912;
    *(uint8_t*)0x7fff001fef85 = t913;
    *(uint8_t*)0x7fff001fef84 = t914;
    *(uint8_t*)0x7fff001fef83 = t915;
    *(uint8_t*)0x7fff001fef82 = t916;
    *(uint8_t*)0x7fff001fef81 = t917;
    *(uint64_t*)0x7fff001fef80 = v16500;

    // 0x18048a3f3: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t918;
    *(uint8_t*)0x7fff001fefb6 = t919;
    *(uint8_t*)0x7fff001fefb5 = t920;
    *(uint8_t*)0x7fff001fefb4 = t921;
    *(uint8_t*)0x7fff001fefb3 = t922;
    *(uint8_t*)0x7fff001fefb2 = t923;
    *(uint8_t*)0x7fff001fefb1 = t924;
    *(uint64_t*)0x7fff001fefb0 = v16635;

    // 0x18048a3fa: mov qword ptr [r14 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t925;
    *(uint8_t*)0x7fff001fefce = t926;
    *(uint8_t*)0x7fff001fefcd = t927;
    *(uint8_t*)0x7fff001fefcc = t928;
    *(uint8_t*)0x7fff001fefcb = t929;
    *(uint8_t*)0x7fff001fefca = t930;
    *(uint8_t*)0x7fff001fefc9 = t931;
    *(uint64_t*)0x7fff001fefc8 = v16810;

    // 0x18048a401: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t932;
    *(uint8_t*)0x7fff001fefc6 = t933;
    *(uint8_t*)0x7fff001fefc5 = t934;
    *(uint8_t*)0x7fff001fefc4 = t935;
    *(uint8_t*)0x7fff001fefc3 = t936;
    *(uint8_t*)0x7fff001fefc2 = t937;
    *(uint8_t*)0x7fff001fefc1 = t938;
    *(uint64_t*)0x7fff001fefc0 = v16802;

    // 0x18048a463: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t939;
    *(uint8_t*)0x7fff001fefde = t940;
    *(uint8_t*)0x7fff001fefdd = t941;
    *(uint8_t*)0x7fff001fefdc = t942;
    *(uint8_t*)0x7fff001fefdb = t943;
    *(uint8_t*)0x7fff001fefda = t944;
    *(uint8_t*)0x7fff001fefd9 = t945;
    *(uint64_t*)0x7fff001fefd8 = v16939;

    // 0x1803f3dbd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x1803f3dc2;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t946;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t947;

    // 0x1803f3dca: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x1803f3dcf;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t948;
    *(uint8_t*)0x7fff001feff6 = t949;
    *(uint8_t*)0x7fff001feff5 = t950;
    *(uint8_t*)0x7fff001feff4 = t951;
    *(uint8_t*)0x7fff001feff3 = t952;
    *(uint8_t*)0x7fff001feff2 = t953;
    *(uint8_t*)0x7fff001feff1 = t954;
    *(uint64_t*)0x7fff001feff0 = v17220;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t955;
    *(uint8_t*)0x7fff001fefee = t956;
    *(uint8_t*)0x7fff001fefed = t957;
    *(uint8_t*)0x7fff001fefec = t958;
    *(uint8_t*)0x7fff001fefeb = t959;
    *(uint8_t*)0x7fff001fefea = t960;
    *(uint8_t*)0x7fff001fefe9 = t961;
    *(uint64_t*)0x7fff001fefe8 = v17224;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17234;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t962;
    *(uint8_t*)0x7fff001fefde = t963;
    *(uint8_t*)0x7fff001fefdd = t964;
    *(uint8_t*)0x7fff001fefdc = t965;
    *(uint8_t*)0x7fff001fefdb = t966;
    *(uint8_t*)0x7fff001fefda = t967;
    *(uint8_t*)0x7fff001fefd9 = t968;
    *(uint64_t*)0x7fff001fefd8 = v17240;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t969;
    *(uint8_t*)0x7fff001fefd6 = t970;
    *(uint8_t*)0x7fff001fefd5 = t971;
    *(uint8_t*)0x7fff001fefd4 = t972;
    *(uint8_t*)0x7fff001fefd3 = t973;
    *(uint8_t*)0x7fff001fefd2 = t974;
    *(uint8_t*)0x7fff001fefd1 = t975;
    *(uint64_t*)0x7fff001fefd0 = v17198;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t976;
    *(uint8_t*)0x7fff001fefce = t977;
    *(uint8_t*)0x7fff001fefcd = t978;
    *(uint8_t*)0x7fff001fefcc = t979;
    *(uint8_t*)0x7fff001fefcb = t980;
    *(uint8_t*)0x7fff001fefca = t981;
    *(uint8_t*)0x7fff001fefc9 = t982;
    *(uint64_t*)0x7fff001fefc8 = v17232;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;
```
