# Devirtualized pseudocode — chain driver_14047a548

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a548` |
| seed | `0x4e686991e2d9ea9b` |
| insns_emulated | `4000` |
| expected_insns | `1501` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0a66e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2641 |
| raw mem_writes | 5667 |
| stmts after lifting | 6456 |
| constant-only writes before fold | 3964 |
| constant-only writes after fold  | 3964 |
| byte-stores coalesced | 431 |
| stmts killed by DCE | 3381 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0a670
```

## CSE common sub-expressions

```
    t1 = (v2947 - v2849)
    t2 = (v2957 - v2855)
    t3 = (v2967 + v2959)
    t4 = (v2855 + v2849)
    t5 = (v2985 + v2979)
    t6 = concat(extract<63:8>(v2993), 0x0)
    t7 = (v3135 - v3128)
    t8 = (v3145 + v3137)
    t9 = (v3128 + v2849)
   t10 = (v3159 + v3155)
   t11 = (v3192 - v2849)
   t12 = (v3196 + v3215)
   t13 = (v3215 + v2949)
   t14 = (v2949 - v3243)
   t15 = (v3258 + v2849)
   t16 = (v3260 + v3243)
   t17 = (v3223 - v3243)
   t18 = (v3250 + v3284)
   t19 = (v3276 + v3284)
   t20 = (v3206 + v2849)
   t21 = (v3386 + v3394)
   t22 = (v3426 - v3194)
   t23 = (v3419 + v3428)
   t24 = (v3536 + v3447)
   t25 = (v4916 - v4900)
   t26 = (v4900 + v4906)
   t27 = (v4953 + v4955)
   t28 = (v4957 + v4946)
   t29 = (v4984 - v4906)
   t30 = (v4998 - v4994)
   t31 = (v4994 + v4906)
   t32 = (v5033 + v5040)
   t33 = (v5050 + v5042)
   t34 = (v5064 - v5060)
   t35 = (v5060 + v4906)
   t36 = (v5292 + v5040)
   t37 = (v5307 + v5299)
   t38 = (v5331 + v5323)
   t39 = (v5349 - v5321)
   t40 = (v5361 + v5351)
   t41 = (v5370 - v5345)
   t42 = (v5386 + v5378)
   t43 = (v5494 + v5040)
   t44 = (v5511 + v5503)
   t45 = (v5521 + v5323)
   t46 = (v5554 + v5351)
   t47 = (v5561 - v5537)
   t48 = (v5577 + v5569)
   t49 = (v5600 + v5501)
   t50 = (v5615 + v5607)
   t51 = (v5627 + v5351)
   t52 = (v5642 + v5323)
   t53 = (v5634 - v5656)
   t54 = (v5679 + v5671)
   t55 = (v5345 + v6160)
   t56 = concat(extract<63:8>(v6172), 0x1)
   t57 = concat(extract<63:8>(v6172), 0x0)
   t58 = concat(extract<63:8>(v6162), 0x1)
   t59 = concat(extract<63:8>(v6162), 0x0)
   t60 = (v5533 + v6160)
   t61 = (v5656 + v6160)
   t62 = (v8771 * v8773)
   t63 = (v8773 - v8779)
   t64 = (v8775 & v8803)
   t65 = (v8805 + v4407)
   t66 = (v8820 * v8812)
   t67 = (v8845 >> 0x38)
   t68 = (v8847 - v8795)
   t69 = (v8795 + v8866)
   t70 = (v8822 - v8870)
   t71 = (v8854 - v8892)
   t72 = (v8971 - v2849)
   t73 = (v8973 - v8910)
   t74 = (v8981 - v8956)
   t75 = (v8946 + v8989)
   t76 = (v9030 + v9022)
   t77 = (v9032 + v7680)
   t78 = (v9022 + v8623)
   t79 = (v9081 + v9073)
   t80 = -(v8870)
   t81 = (v9339 + v9347)
   t82 = -(v9387)
   t83 = concat(extract<63:8>(v9351), 0x1)
   t84 = (v9387 + v9424)
   t85 = (v9510 - v9424)
   t86 = (v9534 + v9518)
   t87 = zext<?>(v9756)
   t88 = (v9757 - v9764)
   t89 = (v9776 + v9764)
   t90 = (v9764 & v9782)
   t91 = (v9802 * v9795)
   t92 = (v9804 - v9780)
   t93 = (v9766 - v9820)
   t94 = -(v9780)
   t95 = (v9878 + v9866)
   t96 = (v8910 + v2849)
   t97 = (v9905 + v8956)
   t98 = (v9937 + v9929)
   t99 = (v10397 << 0x7)
  t100 = (v10401 | v10271)
  t101 = (v10417 * v10415)
  t102 = (v10423 >> 0x20)
  t103 = (v10432 >> 0x3c)
  t104 = (v10425 >> (zext<64>(extract<7:0>(v10434)) & 0x3f))
  t105 = (v11263 - v11239)
  t106 = (v11492 + v11328)
  t107 = (v11735 - v11737)
  t108 = (v11492 + v11739)
  t109 = (v11256 + v11737)
  t110 = (v11771 + v11797)
  t111 = (v11976 - v11978)
  t112 = (v11990 + v11980)
  t113 = (v12005 + v11997)
  t114 = (v12054 + v11980)
  t115 = (v12069 + v12061)
  t116 = (v11328 + v12094)
  t117 = (v12094 + v11739)
  t118 = (v12118 - v12134)
  t119 = (v12134 + v12081)
  t120 = (v12203 - v12193)
  t121 = (v12210 - v12146)
  t122 = (v12226 + v12218)
  t123 = (v12193 + v11737)
  t124 = (v12236 + v12146)
  t125 = (v12244 + v12252)
  t126 = (v14047 ^ v14043)
  t127 = (v14049 * v14043)
  t128 = (v14060 >> 0x3c)
  t129 = (v14088 >> 0x20)
  t130 = zext<?>(v14099)
  t131 = (v14092 >> (zext<64>(extract<7:0>(v14062)) & 0x3f))
  t132 = (v14102 ^ v14056)
  t133 = (v14118 ^ v14116)
  t134 = (v14120 * v14116)
  t135 = (v14131 >> 0x3c)
  t136 = (v14140 >> 0x20)
  t137 = zext<?>(v14151)
  t138 = (v14144 >> (zext<64>(extract<7:0>(v14133)) & 0x3f))
  t139 = (v14109 * v14043)
  t140 = (v14154 ^ v14127)
  t141 = (v14165 * v14116)
  t142 = (v14161 ^ v14172)
  t143 = (v14185 ^ v14183)
  t144 = (v14187 * v14183)
  t145 = (v14198 >> 0x3c)
  t146 = (v14207 >> 0x20)
  t147 = zext<?>(v14218)
  t148 = (v14211 >> (zext<64>(extract<7:0>(v14200)) & 0x3f))
  t149 = (v14228 ^ v14176)
  t150 = (v14221 ^ v14194)
  t151 = (v14237 * v14183)
  t152 = (v14244 ^ v14172)
  t153 = (v14255 ^ v14248)
  t154 = (v14257 | v14230)
  t155 = concat(0x973057, ((v14321 == 1) ? 0x1 : 0x0))
  t156 = (v14327 ^ v14325)
  t157 = (v14329 * v14325)
  t158 = (v14340 >> 0x3c)
  t159 = (v14349 >> 0x20)
  t160 = zext<?>(v14360)
  t161 = (v14353 >> (zext<64>(extract<7:0>(v14342)) & 0x3f))
  t162 = concat(0x973057, (((v14321 == 1) ? 0x1 : 0x0) & 0x1))
  t163 = (v14363 ^ v14336)
  t164 = (v14377 * v14325)
  t165 = (v14384 ^ v14172)
  t166 = concat(0x0, ((v14410 == 1) ? 0x1 : 0x0))
  t167 = (v14418 ^ v14416)
  t168 = (v14420 * v14416)
  t169 = (v14431 >> 0x3c)
  t170 = (v14440 >> 0x20)
  t171 = zext<?>(v14451)
  t172 = (v14444 >> (zext<64>(extract<7:0>(v14433)) & 0x3f))
  t173 = zext<?>(v14462)
  t174 = zext<?>(v14465)
  t175 = (v14454 ^ v14427)
  t176 = (v14484 * v14416)
  t177 = (v14491 ^ v14172)
  t178 = (v14495 - v13782)
  t179 = (v14502 - v13805)
  t180 = (v14518 - v14312)
  t181 = (v14534 + v14526)
  t182 = (v14536 * v14466)
  t183 = (v14562 + v14570)
  t184 = zext<?>(v14593)
  t185 = zext<?>(v14598)
  t186 = zext<?>(v14606)
  t187 = zext<?>(v14615)
  t188 = zext<?>(v14620)
  t189 = (v14629 >> 0x1d)
  t190 = (v14638 >> 0x1d)
  t191 = zext<?>(v14647)
  t192 = zext<?>(v14657)
  t193 = zext<?>(v14660)
  t194 = zext<?>(v14668)
  t195 = zext<?>(v14676)
  t196 = (v14684 >> 0x1e)
  t197 = (v14693 >> 0x1e)
  t198 = zext<?>(v14702)
  t199 = zext<?>(v14705)
  t200 = concat(0x0, (((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((~(v14739) & ~(v14743)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v14764)
  t203 = zext<?>(v14775)
  t204 = zext<?>(v14783)
  t205 = zext<?>(v14792)
  t206 = zext<?>(v14801)
  t207 = (v14793 << 0x1e)
  t208 = (v14677 | v14809)
  t209 = (v14823 >> 0x3b)
  t210 = (v14596 >> 0x3b)
  t211 = zext<?>(v14841)
  t212 = (v14832 >> 0x3c)
  t213 = (v14045 >> 0x3c)
  t214 = concat(extract<63:8>(v14706), (((~(v14865) & ~(v14869)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v14873)
  t216 = concat(extract<63:8>(v14874), ((v14887 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0) & ((v14887 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0) & ((v14887 == 1) ? 0x1 : 0x0)) | (((~(v14865) & ~(v14869)) == 1) ? 0x1 : 0x0)))
  t219 = concat(extract<63:8>(v14802), (((~(v14907) & ~(v14911)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v14915)
  t221 = zext<?>(v14924)
  t222 = concat(extract<63:8>(v14925), ((v14938 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, ((((~(v14739) & ~(v14743)) == 1) ? 0x1 : 0x0) & ((v14938 == 1) ? 0x1 : 0x0)))
  t224 = concat(0x0, (((((~(v14739) & ~(v14743)) == 1) ? 0x1 : 0x0) & ((v14938 == 1) ? 0x1 : 0x0)) | (((~(v14907) & ~(v14911)) == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, ((((((~(v14739) & ~(v14743)) == 1) ? 0x1 : 0x0) & ((v14938 == 1) ? 0x1 : 0x0)) | (((~(v14907) & ~(v14911)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14841)))
  t226 = concat(extract<63:8>(v14856), (extract<7:0>(v14856) + extract<7:0>(v14849)))
  t227 = concat(extract<63:8>(v14856), ((extract<7:0>(v14856) + extract<7:0>(v14849)) + (((((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0) & ((v14887 == 1) ? 0x1 : 0x0)) | (((~(v14865) & ~(v14869)) == 1) ? 0x1 : 0x0))))
  t228 = concat(extract<63:8>(v14856), (((extract<7:0>(v14856) + extract<7:0>(v14849)) + (((((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0) & ((v14887 == 1) ? 0x1 : 0x0)) | (((~(v14865) & ~(v14869)) == 1) ? 0x1 : 0x0))) - ((((((~(v14739) & ~(v14743)) == 1) ? 0x1 : 0x0) & ((v14938 == 1) ? 0x1 : 0x0)) | (((~(v14907) & ~(v14911)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14841))))
  t229 = (v14988 & v14816)
  t230 = zext<?>(v14998)
  t231 = (v14999 << 0x3c)
  t232 = (v14990 | v15001)
  t233 = (v15015 - v15008)
  t234 = (v15043 + v15050)
  t235 = (v15054 - v15031)
  t236 = (v15056 + v15064)
  t237 = (v15017 - v15080)
  t238 = (v15096 - v15031)
  t239 = -(v15031)
  t240 = (v15031 + v15076)
  t241 = (v15098 - v15076)
  t242 = (v15110 - v15076)
  t243 = (v15142 + v15177)
  t244 = (v15160 - v15177)
  t245 = (v15208 | v14299)
  t246 = (v15200 * v15210)
  t247 = (v15217 + v15192)
  t248 = (v15233 - v15240)
  t249 = (v15250 + v15242)
  t250 = (v15240 + v15260)
  t251 = (v15283 - v15272)
  t252 = (v15285 + v15276)
  t253 = -(v15272)
  t254 = -(v15323)
  t255 = (v15315 + v15347)
  t256 = (v15331 - v15347)
  t257 = (v15367 + v15359)
  t258 = (v15369 * v15210)
  t259 = (v15377 + v15351)
  t260 = (v15389 - v15050)
  t261 = (v15391 - v15043)
  t262 = (v15409 + v15407)
  t263 = (v15457 | v15464)
  t264 = (v15473 * v15411)
  t265 = (v15052 + v15484)
  t266 = (v15486 + v15480)
  t267 = (v15502 | v15464)
  t268 = (v15523 | v15074)
  t269 = (v15532 * v15525)
  t270 = (v15538 + v15534)
  t271 = (v15540 * v15548)
  t272 = (v15554 - v15556)
  t273 = concat(extract<63:8>(v15550), 0x1)
  t274 = concat(extract<63:8>(v15550), 0x0)
  t275 = (v15661 * v15558)
  t276 = (v15668 + v15556)
  t277 = (v15715 - v15695)
  t278 = (v15707 + v15739)
  t279 = -(v15739)
  t280 = (v15751 * v15516)
  t281 = (v15759 + v15743)
  t282 = (v15809 - v15851)
  t283 = (v15869 - v15847)
  t284 = (v15923 - v15901)
  t285 = (v15931 * v15210)
  t286 = (v15951 + v15901)
  t287 = (v15959 + v15939)
  t288 = (v16105 * v14466)
  t289 = (v16149 + v16113)
  t290 = (v16165 + v16157)
  t291 = (v16167 + v14574)
  t292 = zext<?>(v16991)
  t293 = zext<?>(v17068)
  t294 = zext<?>(v17145)
  t295 = zext<?>(v17298)
  t296 = zext<?>(v17527)
  t297 = zext<?>(v17566)
  t298 = zext<?>(v17643)
  t299 = zext<?>(v17758)
  t300 = zext<?>(v17797)
  t301 = zext<?>(v17836)
  t302 = (0x20 + v18005)
  t303 = ((v18118 == 1) ? v18120 : v18111)
  t304 = concat(extract<63:8>(v18037), ((v18118 == 1) ? 0x1 : 0x0))
  t305 = concat(0x140400b, ((v18118 == 1) ? 0x1 : 0x0))
  t306 = (v17992 ^ v18158)
  t307 = ((v18172 == 0) ? v18124 : v18158)
  t308 = ((v18172 == 0) ? v18178 : v18176)
  t309 = ((v18172 == 0) ? v18195 : v18193)
  t310 = ((v18172 == 0) ? v18195 : v18199)
  t311 = ((v18172 == 1) ? v18005 : v18050)
  t312 = ((v18172 == 1) ? v18160 : v18052)
  t313 = ((v18172 == 0) ? v18054 : v18211)
  t314 = ((v18231 == 0) ? v18203 : v18160)
  t315 = ((v18231 == 0) ? v18007 : v18215)
  t316 = ((v18231 == 0) ? v18020 : v18054)
  t317 = ((v18231 == 0) ? v18037 : v18219)
  t318 = ((v18253 == 0) ? v17992 : v18241)
  t319 = ((v18262 == 0) ? v18266 : v18264)
  t320 = (v18575 * v18573)
  t321 = (v18581 >> 0x20)
  t322 = (v18590 >> 0x3c)
  t323 = (v18583 >> (zext<64>(extract<7:0>(v18592)) & 0x3f))
  t324 = (v18599 ^ v18577)
  t325 = (v18608 * v18573)
  t326 = (v18615 ^ v18569)
  t327 = (v18571 << 0x30)
  t328 = (v18626 | v18465)
  t329 = (v18640 * v18619)
  t330 = -(v18642)
  t331 = (v18658 * v18619)
  t332 = (v18664 ^ v18569)
  t333 = (v18666 ^ v18660)
  t334 = (v18680 * v18619)
  t335 = (v18686 - v18682)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2836)
  t421 = extract<55:48>(v2836)
  t422 = extract<47:40>(v2836)
  t423 = extract<39:32>(v2836)
  t424 = extract<31:24>(v2836)
  t425 = extract<23:16>(v2836)
  t426 = extract<15:8>(v2836)
  t427 = extract<63:56>(v3018)
  t428 = extract<55:48>(v3018)
  t429 = extract<47:40>(v3018)
  t430 = extract<39:32>(v3018)
  t431 = extract<31:24>(v3018)
  t432 = extract<23:16>(v3018)
  t433 = extract<15:8>(v3018)
  t434 = extract<63:56>(v3057)
  t435 = extract<55:48>(v3057)
  t436 = extract<47:40>(v3057)
  t437 = extract<39:32>(v3057)
  t438 = extract<31:24>(v3057)
  t439 = extract<23:16>(v3057)
  t440 = extract<15:8>(v3057)
  t441 = extract<63:56>(v3083)
  t442 = extract<55:48>(v3083)
  t443 = extract<47:40>(v3083)
  t444 = extract<39:32>(v3083)
  t445 = extract<31:24>(v3083)
  t446 = extract<23:16>(v3083)
  t447 = extract<15:8>(v3083)
  t448 = extract<63:56>(v2849)
  t449 = extract<55:48>(v2849)
  t450 = extract<47:40>(v2849)
  t451 = extract<39:32>(v2849)
  t452 = extract<31:24>(v2849)
  t453 = extract<23:16>(v2849)
  t454 = extract<15:8>(v2849)
  t455 = extract<63:56>(v3428)
  t456 = extract<55:48>(v3428)
  t457 = extract<47:40>(v3428)
  t458 = extract<39:32>(v3428)
  t459 = extract<31:24>(v3428)
  t460 = extract<23:16>(v3428)
  t461 = extract<15:8>(v3428)
  t462 = extract<63:56>(v3538)
  t463 = extract<55:48>(v3538)
  t464 = extract<47:40>(v3538)
  t465 = extract<39:32>(v3538)
  t466 = extract<31:24>(v3538)
  t467 = extract<23:16>(v3538)
  t468 = extract<15:8>(v3538)
  t469 = extract<63:56>(v4965)
  t470 = extract<55:48>(v4965)
  t471 = extract<47:40>(v4965)
  t472 = extract<39:32>(v4965)
  t473 = extract<31:24>(v4965)
  t474 = extract<23:16>(v4965)
  t475 = extract<15:8>(v4965)
  t476 = extract<63:56>(v5388)
  t477 = extract<55:48>(v5388)
  t478 = extract<47:40>(v5388)
  t479 = extract<39:32>(v5388)
  t480 = extract<31:24>(v5388)
  t481 = extract<23:16>(v5388)
  t482 = extract<15:8>(v5388)
  t483 = extract<63:56>(v5533)
  t484 = extract<55:48>(v5533)
  t485 = extract<47:40>(v5533)
  t486 = extract<39:32>(v5533)
  t487 = extract<31:24>(v5533)
  t488 = extract<23:16>(v5533)
  t489 = extract<15:8>(v5533)
  t490 = extract<63:56>(v5579)
  t491 = extract<55:48>(v5579)
  t492 = extract<47:40>(v5579)
  t493 = extract<39:32>(v5579)
  t494 = extract<31:24>(v5579)
  t495 = extract<23:16>(v5579)
  t496 = extract<15:8>(v5579)
  t497 = extract<63:56>(v5656)
  t498 = extract<55:48>(v5656)
  t499 = extract<47:40>(v5656)
  t500 = extract<39:32>(v5656)
  t501 = extract<31:24>(v5656)
  t502 = extract<23:16>(v5656)
  t503 = extract<15:8>(v5656)
  t504 = extract<63:56>(v5681)
  t505 = extract<55:48>(v5681)
  t506 = extract<47:40>(v5681)
  t507 = extract<39:32>(v5681)
  t508 = extract<31:24>(v5681)
  t509 = extract<23:16>(v5681)
  t510 = extract<15:8>(v5681)
  t511 = extract<63:56>((v5533 + v6160))
  t512 = extract<55:48>((v5533 + v6160))
  t513 = extract<47:40>((v5533 + v6160))
  t514 = extract<39:32>((v5533 + v6160))
  t515 = extract<31:24>((v5533 + v6160))
  t516 = extract<23:16>((v5533 + v6160))
  t517 = extract<15:8>((v5533 + v6160))
  t518 = extract<63:56>(v6195)
  t519 = extract<55:48>(v6195)
  t520 = extract<47:40>(v6195)
  t521 = extract<39:32>(v6195)
  t522 = extract<31:24>(v6195)
  t523 = extract<23:16>(v6195)
  t524 = extract<15:8>(v6195)
  t525 = extract<63:56>((v5656 + v6160))
  t526 = extract<55:48>((v5656 + v6160))
  t527 = extract<47:40>((v5656 + v6160))
  t528 = extract<39:32>((v5656 + v6160))
  t529 = extract<31:24>((v5656 + v6160))
  t530 = extract<23:16>((v5656 + v6160))
  t531 = extract<15:8>((v5656 + v6160))
  t532 = extract<63:56>(v6229)
  t533 = extract<55:48>(v6229)
  t534 = extract<47:40>(v6229)
  t535 = extract<39:32>(v6229)
  t536 = extract<31:24>(v6229)
  t537 = extract<23:16>(v6229)
  t538 = extract<15:8>(v6229)
  t539 = extract<63:56>(v9351)
  t540 = extract<55:48>(v9351)
  t541 = extract<47:40>(v9351)
  t542 = extract<39:32>(v9351)
  t543 = extract<31:24>(v9351)
  t544 = extract<23:16>(v9351)
  t545 = extract<15:8>(v9351)
  t546 = extract<63:56>(v9538)
  t547 = extract<55:48>(v9538)
  t548 = extract<47:40>(v9538)
  t549 = extract<39:32>(v9538)
  t550 = extract<31:24>(v9538)
  t551 = extract<23:16>(v9538)
  t552 = extract<15:8>(v9538)
  t553 = extract<63:56>(v9502)
  t554 = extract<55:48>(v9502)
  t555 = extract<47:40>(v9502)
  t556 = extract<39:32>(v9502)
  t557 = extract<31:24>(v9502)
  t558 = extract<23:16>(v9502)
  t559 = extract<15:8>(v9502)
  t560 = (extract<31:0>(v9754) & 0x9470dc5b)
  t561 = extract<63:56>(v9886)
  t562 = extract<55:48>(v9886)
  t563 = extract<47:40>(v9886)
  t564 = extract<39:32>(v9886)
  t565 = extract<31:24>(v9886)
  t566 = extract<23:16>(v9886)
  t567 = extract<15:8>(v9886)
  t568 = extract<63:56>(v9947)
  t569 = extract<55:48>(v9947)
  t570 = extract<47:40>(v9947)
  t571 = extract<39:32>(v9947)
  t572 = extract<31:24>(v9947)
  t573 = extract<15:8>(v9947)
  t574 = extract<63:56>(v10251)
  t575 = extract<55:48>(v10251)
  t576 = extract<47:40>(v10251)
  t577 = extract<39:32>(v10251)
  t578 = extract<31:24>(v10251)
  t579 = extract<23:16>(v10251)
  t580 = extract<15:8>(v10251)
  t581 = extract<63:56>(v10227)
  t582 = extract<55:48>(v10227)
  t583 = extract<47:40>(v10227)
  t584 = extract<39:32>(v10227)
  t585 = extract<31:24>(v10227)
  t586 = extract<15:8>(v10227)
  t587 = extract<63:56>(v10249)
  t588 = extract<55:48>(v10249)
  t589 = extract<47:40>(v10249)
  t590 = extract<39:32>(v10249)
  t591 = extract<31:24>(v10249)
  t592 = extract<15:8>(v10249)
  t593 = extract<63:56>(v10235)
  t594 = extract<55:48>(v10235)
  t595 = extract<47:40>(v10235)
  t596 = extract<39:32>(v10235)
  t597 = extract<31:24>(v10235)
  t598 = extract<23:16>(v10235)
  t599 = extract<15:8>(v10235)
  t600 = extract<63:56>(v10267)
  t601 = extract<55:48>(v10267)
  t602 = extract<47:40>(v10267)
  t603 = extract<39:32>(v10267)
  t604 = extract<31:24>(v10267)
  t605 = extract<23:16>(v10267)
  t606 = extract<15:8>(v10267)
  t607 = extract<63:56>(v10257)
  t608 = extract<55:48>(v10257)
  t609 = extract<47:40>(v10257)
  t610 = extract<39:32>(v10257)
  t611 = extract<31:24>(v10257)
  t612 = extract<23:16>(v10257)
  t613 = extract<15:8>(v10257)
  t614 = extract<63:56>(v10265)
  t615 = extract<55:48>(v10265)
  t616 = extract<47:40>(v10265)
  t617 = extract<39:32>(v10265)
  t618 = extract<31:24>(v10265)
  t619 = extract<23:16>(v10265)
  t620 = extract<15:8>(v10265)
  t621 = extract<63:56>(v10434)
  t622 = extract<55:48>(v10434)
  t623 = extract<47:40>(v10434)
  t624 = extract<39:32>(v10434)
  t625 = extract<31:24>(v10434)
  t626 = extract<23:16>(v10434)
  t627 = extract<15:8>(v10434)
  t628 = extract<63:56>(v10221)
  t629 = extract<55:48>(v10221)
  t630 = extract<47:40>(v10221)
  t631 = extract<39:32>(v10221)
  t632 = extract<31:24>(v10221)
  t633 = extract<23:16>(v10221)
  t634 = extract<15:8>(v10221)
  t635 = extract<63:56>(v10482)
  t636 = extract<55:48>(v10482)
  t637 = extract<47:40>(v10482)
  t638 = extract<39:32>(v10482)
  t639 = extract<31:24>(v10482)
  t640 = extract<23:16>(v10482)
  t641 = extract<15:8>(v10482)
  t642 = extract<63:56>(v10473)
  t643 = extract<55:48>(v10473)
  t644 = extract<47:40>(v10473)
  t645 = extract<39:32>(v10473)
  t646 = extract<31:24>(v10473)
  t647 = extract<23:16>(v10473)
  t648 = extract<15:8>(v10473)
  t649 = extract<63:56>(v10464)
  t650 = extract<55:48>(v10464)
  t651 = extract<47:40>(v10464)
  t652 = extract<39:32>(v10464)
  t653 = extract<31:24>(v10464)
  t654 = extract<23:16>(v10464)
  t655 = extract<15:8>(v10464)
  t656 = extract<63:56>(v10245)
  t657 = extract<55:48>(v10245)
  t658 = extract<47:40>(v10245)
  t659 = extract<39:32>(v10245)
  t660 = extract<31:24>(v10245)
  t661 = extract<23:16>(v10245)
  t662 = extract<15:8>(v10245)
  t663 = extract<63:56>(v10479)
  t664 = extract<55:48>(v10479)
  t665 = extract<47:40>(v10479)
  t666 = extract<39:32>(v10479)
  t667 = extract<31:24>(v10479)
  t668 = extract<23:16>(v10479)
  t669 = extract<15:8>(v10479)
  t670 = extract<63:56>(v10485)
  t671 = extract<55:48>(v10485)
  t672 = extract<47:40>(v10485)
  t673 = extract<39:32>(v10485)
  t674 = extract<31:24>(v10485)
  t675 = extract<23:16>(v10485)
  t676 = extract<15:8>(v10485)
  t677 = extract<63:56>(v10467)
  t678 = extract<55:48>(v10467)
  t679 = extract<47:40>(v10467)
  t680 = extract<39:32>(v10467)
  t681 = extract<31:24>(v10467)
  t682 = extract<23:16>(v10467)
  t683 = extract<15:8>(v10467)
  t684 = extract<63:56>(v10833)
  t685 = extract<55:48>(v10833)
  t686 = extract<47:40>(v10833)
  t687 = extract<39:32>(v10833)
  t688 = extract<31:24>(v10833)
  t689 = extract<23:16>(v10833)
  t690 = extract<15:8>(v10833)
  t691 = extract<63:56>(v10470)
  t692 = extract<55:48>(v10470)
  t693 = extract<47:40>(v10470)
  t694 = extract<39:32>(v10470)
  t695 = extract<31:24>(v10470)
  t696 = extract<23:16>(v10470)
  t697 = extract<15:8>(v10470)
  t698 = extract<63:56>(v10441)
  t699 = extract<55:48>(v10441)
  t700 = extract<47:40>(v10441)
  t701 = extract<39:32>(v10441)
  t702 = extract<31:24>(v10441)
  t703 = extract<23:16>(v10441)
  t704 = extract<15:8>(v10441)
  t705 = extract<63:56>(v11239)
  t706 = extract<55:48>(v11239)
  t707 = extract<47:40>(v11239)
  t708 = extract<39:32>(v11239)
  t709 = extract<31:24>(v11239)
  t710 = extract<23:16>(v11239)
  t711 = extract<15:8>(v11239)
  t712 = extract<63:56>(v11833)
  t713 = extract<55:48>(v11833)
  t714 = extract<47:40>(v11833)
  t715 = extract<39:32>(v11833)
  t716 = extract<31:24>(v11833)
  t717 = extract<23:16>(v11833)
  t718 = extract<15:8>(v11833)
  t719 = extract<63:56>(v11846)
  t720 = extract<55:48>(v11846)
  t721 = extract<47:40>(v11846)
  t722 = extract<39:32>(v11846)
  t723 = extract<31:24>(v11846)
  t724 = extract<23:16>(v11846)
  t725 = extract<15:8>(v11846)
  t726 = extract<63:56>(v11872)
  t727 = extract<55:48>(v11872)
  t728 = extract<47:40>(v11872)
  t729 = extract<39:32>(v11872)
  t730 = extract<31:24>(v11872)
  t731 = extract<23:16>(v11872)
  t732 = extract<15:8>(v11872)
  t733 = extract<63:56>(v11911)
  t734 = extract<55:48>(v11911)
  t735 = extract<47:40>(v11911)
  t736 = extract<39:32>(v11911)
  t737 = extract<31:24>(v11911)
  t738 = extract<23:16>(v11911)
  t739 = extract<15:8>(v11911)
  t740 = extract<63:56>(v11924)
  t741 = extract<55:48>(v11924)
  t742 = extract<47:40>(v11924)
  t743 = extract<39:32>(v11924)
  t744 = extract<31:24>(v11924)
  t745 = extract<23:16>(v11924)
  t746 = extract<15:8>(v11924)
  t747 = extract<63:56>(v11937)
  t748 = extract<55:48>(v11937)
  t749 = extract<47:40>(v11937)
  t750 = extract<39:32>(v11937)
  t751 = extract<31:24>(v11937)
  t752 = extract<23:16>(v11937)
  t753 = extract<15:8>(v11937)
  t754 = extract<63:56>(v12180)
  t755 = extract<55:48>(v12180)
  t756 = extract<47:40>(v12180)
  t757 = extract<39:32>(v12180)
  t758 = extract<31:24>(v12180)
  t759 = extract<23:16>(v12180)
  t760 = extract<15:8>(v12180)
  t761 = extract<31:0>(v14062)
  t762 = extract<31:0>(v14133)
  t763 = extract<31:0>(v14200)
  t764 = extract<31:0>(v14342)
  t765 = (v14388 - v14395)
  t766 = extract<31:0>(v14433)
  t767 = (((v14321 == 1) ? 0x1 : 0x0) & 0x1)
  t768 = zext<?>(v14461)
  t769 = (extract<31:0>(v14414) & v14462)
  t770 = extract<63:56>(v14466)
  t771 = extract<55:48>(v14466)
  t772 = extract<47:40>(v14466)
  t773 = extract<39:32>(v14466)
  t774 = extract<31:24>(v14465)
  t775 = extract<23:16>(v14465)
  t776 = extract<15:8>(v14465)
  t777 = extract<63:56>(v14574)
  t778 = extract<55:48>(v14574)
  t779 = extract<47:40>(v14574)
  t780 = extract<39:32>(v14574)
  t781 = extract<31:24>(v14574)
  t782 = extract<23:16>(v14574)
  t783 = extract<15:8>(v14574)
  t784 = extract<31:0>(v14045)
  t785 = (v14593 & extract<31:0>(v14596))
  t786 = (v14598 + v14598)
  t787 = extract<31:0>((v14596 + v14045))
  t788 = (v14615 - v14606)
  t789 = (extract<31:0>(v14640) & extract<31:0>(v14631))
  t790 = extract<31:0>(v14596)
  t791 = (v14657 & 0x3fffffff)
  t792 = (v14615 & 0x3fffffff)
  t793 = (v14620 & 0x3fffffff)
  t794 = extract<31:0>((v14686 + v14695))
  t795 = (extract<31:0>(v14695) & 0x3fffffff)
  t796 = (v14660 - v14668)
  t797 = (v14676 - v14668)
  t798 = (v14702 + extract<31:0>(v14728))
  t799 = (v14764 & 0x3fffffff)
  t800 = (v14764 - v14647)
  t801 = (v14783 - extract<31:0>(v14745))
  t802 = (0x3fffffff & v14792)
  t803 = (extract<31:0>(v14825) & extract<31:0>(v14834))
  t804 = (v14705 - v14775)
  t805 = (extract<31:0>(v14686) + extract<31:0>(v14728))
  t806 = (v14873 & 0x3fffffff)
  t807 = (v14801 - v14775)
  t808 = (v14647 + extract<31:0>(v14745))
  t809 = -(v14915)
  t810 = (v14924 & 0x3fffffff)
  t811 = (((extract<7:0>(v14856) + extract<7:0>(v14849)) + (((((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0) & ((v14887 == 1) ? 0x1 : 0x0)) | (((~(v14865) & ~(v14869)) == 1) ? 0x1 : 0x0))) - ((((((~(v14739) & ~(v14743)) == 1) ? 0x1 : 0x0) & ((v14938 == 1) ? 0x1 : 0x0)) | (((~(v14907) & ~(v14911)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14841)))
  t812 = zext<?>(v14997)
  t813 = extract<63:56>(v15586)
  t814 = extract<55:48>(v15586)
  t815 = extract<47:40>(v15586)
  t816 = extract<39:32>(v15586)
  t817 = extract<31:24>(v15586)
  t818 = extract<23:16>(v15586)
  t819 = extract<15:8>(v15586)
  t820 = extract<63:56>(v15221)
  t821 = extract<55:48>(v15221)
  t822 = extract<47:40>(v15221)
  t823 = extract<39:32>(v15221)
  t824 = extract<31:24>(v15221)
  t825 = extract<23:16>(v15221)
  t826 = extract<15:8>(v15221)
  t827 = extract<63:56>(v15381)
  t828 = extract<55:48>(v15381)
  t829 = extract<47:40>(v15381)
  t830 = extract<39:32>(v15381)
  t831 = extract<31:24>(v15381)
  t832 = extract<23:16>(v15381)
  t833 = extract<15:8>(v15381)
  t834 = extract<63:56>(v15494)
  t835 = extract<55:48>(v15494)
  t836 = extract<47:40>(v15494)
  t837 = extract<39:32>(v15494)
  t838 = extract<31:24>(v15494)
  t839 = extract<23:16>(v15494)
  t840 = extract<15:8>(v15494)
  t841 = extract<63:56>(v15550)
  t842 = extract<55:48>(v15550)
  t843 = extract<47:40>(v15550)
  t844 = extract<39:32>(v15550)
  t845 = extract<31:24>(v15550)
  t846 = extract<23:16>(v15550)
  t847 = extract<15:8>(v15550)
  t848 = extract<63:56>(v15672)
  t849 = extract<55:48>(v15672)
  t850 = extract<47:40>(v15672)
  t851 = extract<39:32>(v15672)
  t852 = extract<31:24>(v15672)
  t853 = extract<23:16>(v15672)
  t854 = extract<15:8>(v15672)
  t855 = extract<63:56>(v15763)
  t856 = extract<55:48>(v15763)
  t857 = extract<47:40>(v15763)
  t858 = extract<39:32>(v15763)
  t859 = extract<31:24>(v15763)
  t860 = extract<23:16>(v15763)
  t861 = extract<15:8>(v15763)
  t862 = extract<63:56>(v15967)
  t863 = extract<55:48>(v15967)
  t864 = extract<47:40>(v15967)
  t865 = extract<39:32>(v15967)
  t866 = extract<31:24>(v15967)
  t867 = extract<23:16>(v15967)
  t868 = extract<15:8>(v15967)
  t869 = extract<63:56>(v16211)
  t870 = extract<55:48>(v16211)
  t871 = extract<47:40>(v16211)
  t872 = extract<39:32>(v16211)
  t873 = extract<31:24>(v16211)
  t874 = extract<23:16>(v16211)
  t875 = extract<15:8>(v16211)
  t876 = extract<63:56>(v16217)
  t877 = extract<55:48>(v16217)
  t878 = extract<47:40>(v16217)
  t879 = extract<39:32>(v16217)
  t880 = extract<31:24>(v16217)
  t881 = extract<23:16>(v16217)
  t882 = extract<15:8>(v16217)
  t883 = extract<63:56>(v16223)
  t884 = extract<55:48>(v16223)
  t885 = extract<47:40>(v16223)
  t886 = extract<39:32>(v16223)
  t887 = extract<31:24>(v16223)
  t888 = extract<23:16>(v16223)
  t889 = extract<15:8>(v16223)
  t890 = extract<63:56>(v16231)
  t891 = extract<55:48>(v16231)
  t892 = extract<47:40>(v16231)
  t893 = extract<39:32>(v16231)
  t894 = extract<31:24>(v16231)
  t895 = extract<23:16>(v16231)
  t896 = extract<15:8>(v16231)
  t897 = extract<63:56>(v16243)
  t898 = extract<55:48>(v16243)
  t899 = extract<47:40>(v16243)
  t900 = extract<39:32>(v16243)
  t901 = extract<31:24>(v16243)
  t902 = extract<23:16>(v16243)
  t903 = extract<15:8>(v16243)
  t904 = extract<63:56>(v16511)
  t905 = extract<55:48>(v16511)
  t906 = extract<47:40>(v16511)
  t907 = extract<39:32>(v16511)
  t908 = extract<31:24>(v16511)
  t909 = extract<23:16>(v16511)
  t910 = extract<15:8>(v16511)
  t911 = extract<63:56>(v16558)
  t912 = extract<55:48>(v16558)
  t913 = extract<47:40>(v16558)
  t914 = extract<39:32>(v16558)
  t915 = extract<31:24>(v16558)
  t916 = extract<23:16>(v16558)
  t917 = extract<15:8>(v16558)
  t918 = extract<63:56>(v16261)
  t919 = extract<55:48>(v16261)
  t920 = extract<47:40>(v16261)
  t921 = extract<39:32>(v16261)
  t922 = extract<31:24>(v16261)
  t923 = extract<23:16>(v16261)
  t924 = extract<15:8>(v16261)
  t925 = extract<63:56>(v16241)
  t926 = extract<55:48>(v16241)
  t927 = extract<47:40>(v16241)
  t928 = extract<39:32>(v16241)
  t929 = extract<31:24>(v16241)
  t930 = extract<23:16>(v16241)
  t931 = extract<15:8>(v16241)
  t932 = extract<63:56>(v16636)
  t933 = extract<55:48>(v16636)
  t934 = extract<47:40>(v16636)
  t935 = extract<39:32>(v16636)
  t936 = extract<31:24>(v16636)
  t937 = extract<23:16>(v16636)
  t938 = extract<15:8>(v16636)
  t939 = extract<63:56>(v16245)
  t940 = extract<55:48>(v16245)
  t941 = extract<47:40>(v16245)
  t942 = extract<39:32>(v16245)
  t943 = extract<31:24>(v16245)
  t944 = extract<23:16>(v16245)
  t945 = extract<15:8>(v16245)
  t946 = extract<63:56>(v16247)
  t947 = extract<55:48>(v16247)
  t948 = extract<47:40>(v16247)
  t949 = extract<39:32>(v16247)
  t950 = extract<31:24>(v16247)
  t951 = extract<23:16>(v16247)
  t952 = extract<15:8>(v16247)
  t953 = extract<63:56>(v16253)
  t954 = extract<55:48>(v16253)
  t955 = extract<47:40>(v16253)
  t956 = extract<39:32>(v16253)
  t957 = extract<31:24>(v16253)
  t958 = extract<23:16>(v16253)
  t959 = extract<15:8>(v16253)
  t960 = extract<63:56>(v16633)
  t961 = extract<55:48>(v16633)
  t962 = extract<47:40>(v16633)
  t963 = extract<39:32>(v16633)
  t964 = extract<31:24>(v16633)
  t965 = extract<23:16>(v16633)
  t966 = extract<15:8>(v16633)
  t967 = extract<63:56>(v16263)
  t968 = extract<55:48>(v16263)
  t969 = extract<47:40>(v16263)
  t970 = extract<39:32>(v16263)
  t971 = extract<31:24>(v16263)
  t972 = extract<23:16>(v16263)
  t973 = extract<15:8>(v16263)
  t974 = extract<63:56>(v16267)
  t975 = extract<55:48>(v16267)
  t976 = extract<47:40>(v16267)
  t977 = extract<39:32>(v16267)
  t978 = extract<31:24>(v16267)
  t979 = extract<23:16>(v16267)
  t980 = extract<15:8>(v16267)
  t981 = concat(v16324, v16325, v16326, v16327, v16328, v16329, v16330, v16331, v16305, v16306, v16307, v16308, v16309, v16310, v16311, v16312)
  t982 = concat(v16354, v16355, v16356, v16357, v16358, v16359, v16360, v16361, v16335, v16336, v16337, v16338, v16339, v16340, v16341, v16342)
  t983 = concat(v16395, v16396, v16397, v16398, v16399, v16400, v16401, v16402, v16384, v16385, v16386, v16387, v16388, v16389, v16390, v16391)
  t984 = concat(v16501, v16502, v16503, v16504, v16505, v16506, v16507, v16508, v16463, v16464, v16465, v16466, v16467, v16468, v16469, v16470)
  t985 = concat(v16691, v16692, v16693, v16694, v16695, v16696, v16697, v16698, v16680, v16681, v16682, v16683, v16684, v16685, v16686, v16687)
  t986 = concat(v16713, v16714, v16715, v16716, v16717, v16718, v16719, v16720, v16702, v16703, v16704, v16705, v16706, v16707, v16708, v16709)
  t987 = concat(v16754, v16755, v16756, v16757, v16758, v16759, v16760, v16761, v16735, v16736, v16737, v16738, v16739, v16740, v16741, v16742)
  t988 = concat(v16814, v16815, v16816, v16817, v16818, v16819, v16820, v16821, v16795, v16796, v16797, v16798, v16799, v16800, v16801, v16802)
  t989 = concat(v16844, v16845, v16846, v16847, v16848, v16849, v16850, v16851, v16825, v16826, v16827, v16828, v16829, v16830, v16831, v16832)
  t990 = concat(v16855, v16856, v16857, v16858, v16859, v16860, v16861, v16862, v16836, v16837, v16838, v16839, v16840, v16841, v16842, v16843)
  t991 = extract<63:56>(v17992)
  t992 = extract<55:48>(v17992)
  t993 = extract<47:40>(v17992)
  t994 = extract<39:32>(v17992)
  t995 = extract<31:24>(v17992)
  t996 = extract<23:16>(v17992)
  t997 = extract<15:8>(v17992)
  t998 = extract<63:56>(v18007)
  t999 = extract<55:48>(v18007)
  t1000 = extract<47:40>(v18007)
  t1001 = extract<39:32>(v18007)
  t1002 = extract<31:24>(v18007)
  t1003 = extract<23:16>(v18007)
  t1004 = extract<15:8>(v18007)
  t1005 = extract<63:56>(v18020)
  t1006 = extract<55:48>(v18020)
  t1007 = extract<47:40>(v18020)
  t1008 = extract<39:32>(v18020)
  t1009 = extract<31:24>(v18020)
  t1010 = extract<23:16>(v18020)
  t1011 = extract<15:8>(v18020)
  t1012 = extract<63:56>(v18037)
  t1013 = extract<55:48>(v18037)
  t1014 = extract<47:40>(v18037)
  t1015 = extract<39:32>(v18037)
  t1016 = extract<31:24>(v18037)
  t1017 = extract<23:16>(v18037)
  t1018 = extract<15:8>(v18037)
  t1019 = extract<63:56>(v18052)
  t1020 = extract<55:48>(v18052)
  t1021 = extract<47:40>(v18052)
  t1022 = extract<39:32>(v18052)
  t1023 = extract<31:24>(v18052)
  t1024 = extract<15:8>(v18052)
  t1025 = extract<63:56>(v18050)
  t1026 = extract<55:48>(v18050)
  t1027 = extract<47:40>(v18050)
  t1028 = extract<39:32>(v18050)
  t1029 = extract<31:24>(v18050)
  t1030 = extract<15:8>(v18050)
  t1031 = ((v18118 == 1) ? 0x1 : 0x0)
  t1032 = extract<63:56>(v18180)
  t1033 = extract<55:48>(v18180)
  t1034 = extract<47:40>(v18180)
  t1035 = extract<39:32>(v18180)
  t1036 = extract<31:24>(v18180)
  t1037 = extract<23:16>(v18180)
  t1038 = extract<15:8>(v18180)
  t1039 = extract<63:56>(v18255)
  t1040 = extract<55:48>(v18255)
  t1041 = extract<47:40>(v18255)
  t1042 = extract<39:32>(v18255)
  t1043 = extract<31:24>(v18255)
  t1044 = extract<23:16>(v18255)
  t1045 = extract<15:8>(v18255)
  t1046 = extract<63:56>(v18233)
  t1047 = extract<55:48>(v18233)
  t1048 = extract<47:40>(v18233)
  t1049 = extract<39:32>(v18233)
  t1050 = extract<31:24>(v18233)
  t1051 = extract<23:16>(v18233)
  t1052 = extract<15:8>(v18233)
  t1053 = extract<63:56>(v18235)
  t1054 = extract<55:48>(v18235)
  t1055 = extract<47:40>(v18235)
  t1056 = extract<39:32>(v18235)
  t1057 = extract<31:24>(v18235)
  t1058 = extract<23:16>(v18235)
  t1059 = extract<15:8>(v18235)
  t1060 = extract<63:56>(v18237)
  t1061 = extract<55:48>(v18237)
  t1062 = extract<47:40>(v18237)
  t1063 = extract<39:32>(v18237)
  t1064 = extract<31:24>(v18237)
  t1065 = extract<23:16>(v18237)
  t1066 = extract<15:8>(v18237)
  t1067 = extract<63:56>(v18239)
  t1068 = extract<55:48>(v18239)
  t1069 = extract<47:40>(v18239)
  t1070 = extract<39:32>(v18239)
  t1071 = extract<31:24>(v18239)
  t1072 = extract<23:16>(v18239)
  t1073 = extract<15:8>(v18239)
  t1074 = extract<63:56>(v18174)
  t1075 = extract<55:48>(v18174)
  t1076 = extract<47:40>(v18174)
  t1077 = extract<39:32>(v18174)
  t1078 = extract<31:24>(v18174)
  t1079 = extract<23:16>(v18174)
  t1080 = extract<15:8>(v18174)
  t1081 = extract<63:56>(v18205)
  t1082 = extract<55:48>(v18205)
  t1083 = extract<47:40>(v18205)
  t1084 = extract<39:32>(v18205)
  t1085 = extract<31:24>(v18205)
  t1086 = extract<23:16>(v18205)
  t1087 = extract<15:8>(v18205)
  t1088 = extract<63:56>(v18209)
  t1089 = extract<55:48>(v18209)
  t1090 = extract<47:40>(v18209)
  t1091 = extract<39:32>(v18209)
  t1092 = extract<31:24>(v18209)
  t1093 = extract<23:16>(v18209)
  t1094 = extract<15:8>(v18209)
  t1095 = extract<63:56>(v18213)
  t1096 = extract<55:48>(v18213)
  t1097 = extract<47:40>(v18213)
  t1098 = extract<39:32>(v18213)
  t1099 = extract<31:24>(v18213)
  t1100 = extract<23:16>(v18213)
  t1101 = extract<15:8>(v18213)
  t1102 = extract<63:56>(v18447)
  t1103 = extract<55:48>(v18447)
  t1104 = extract<47:40>(v18447)
  t1105 = extract<39:32>(v18447)
  t1106 = extract<31:24>(v18447)
  t1107 = extract<23:16>(v18447)
  t1108 = extract<15:8>(v18447)
  t1109 = extract<63:56>(v18455)
  t1110 = extract<55:48>(v18455)
  t1111 = extract<47:40>(v18455)
  t1112 = extract<39:32>(v18455)
  t1113 = extract<31:24>(v18455)
  t1114 = extract<23:16>(v18455)
  t1115 = extract<15:8>(v18455)
  t1116 = extract<63:56>(v18487)
  t1117 = extract<55:48>(v18487)
  t1118 = extract<47:40>(v18487)
  t1119 = extract<39:32>(v18487)
  t1120 = extract<31:24>(v18487)
  t1121 = extract<23:16>(v18487)
  t1122 = extract<15:8>(v18487)
  t1123 = extract<63:56>(v18485)
  t1124 = extract<55:48>(v18485)
  t1125 = extract<47:40>(v18485)
  t1126 = extract<39:32>(v18485)
  t1127 = extract<31:24>(v18485)
  t1128 = extract<23:16>(v18485)
  t1129 = extract<15:8>(v18485)
  t1130 = extract<7:0>(v18633)
  t1131 = (0x2 * extract<7:0>(v18633))
  t1132 = (0x3 * extract<7:0>(v18633))
  t1133 = (0x4 * extract<7:0>(v18633))
  t1134 = (0x5 * extract<7:0>(v18633))
  t1135 = (0x6 * extract<7:0>(v18633))
  t1136 = (0x7 * extract<7:0>(v18633))
  t1137 = (0x8 * extract<7:0>(v18633))
  t1138 = (0x9 * extract<7:0>(v18633))
  t1139 = (0xa * extract<7:0>(v18633))
  t1140 = (0xb * extract<7:0>(v18633))
  t1141 = (0xc * extract<7:0>(v18633))
  t1142 = (0xd * extract<7:0>(v18633))
  t1143 = (0xe * extract<7:0>(v18633))
  t1144 = (0xf * extract<7:0>(v18633))
  t1145 = (0x10 * extract<7:0>(v18633))
  t1146 = (0x11 * extract<7:0>(v18633))
  t1147 = (0x12 * extract<7:0>(v18633))
  t1148 = (0x13 * extract<7:0>(v18633))
  t1149 = (0x14 * extract<7:0>(v18633))
  t1150 = (0x15 * extract<7:0>(v18633))
  t1151 = (0x16 * extract<7:0>(v18633))
  t1152 = (0x17 * extract<7:0>(v18633))
  t1153 = (0x18 * extract<7:0>(v18633))
  t1154 = (0x19 * extract<7:0>(v18633))
  t1155 = (0x1a * extract<7:0>(v18633))
  t1156 = (0x1b * extract<7:0>(v18633))
  t1157 = (0x1c * extract<7:0>(v18633))
  t1158 = (0x1d * extract<7:0>(v18633))
  t1159 = (0x1e * extract<7:0>(v18633))
  t1160 = (0x1f * extract<7:0>(v18633))
  t1161 = (0x20 * extract<7:0>(v18633))
  t1162 = (0x21 * extract<7:0>(v18633))
  t1163 = (0x22 * extract<7:0>(v18633))
  t1164 = (0x23 * extract<7:0>(v18633))
  t1165 = (0x24 * extract<7:0>(v18633))
  t1166 = (0x25 * extract<7:0>(v18633))
  t1167 = (0x26 * extract<7:0>(v18633))
  t1168 = (0x27 * extract<7:0>(v18633))
  t1169 = (0x28 * extract<7:0>(v18633))
  t1170 = (0x29 * extract<7:0>(v18633))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14205cb0a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409c1c5d: mov rbp, rsp
    rbp = v2801;

    // 0x1409c1c67: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409c1c72: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409c1c7e: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1409c1c86: mov r9, qword ptr [r12 + 0x1aa]
    r9 = v2762;

    // 0x1409c1cae: mov rdi, rsi
    rdi = v2879;

    // 0x1409c1ce9: sub r14, r8
    r14 = t1;

    // 0x1409c1cec: mov rdx, r14
    rdx = v2949;

    // 0x1409c1cef: sub rdx, rax
    rdx = t2;

    // 0x1409c1cfc: add rsi, rdx
    rsi = t3;

    // 0x1409c1d02: imul rsi, rcx
    rsi = v2969;

    // 0x1409c1d06: mov rbx, rcx
    rbx = v2977;

    // 0x1409c1d09: add rax, r8
    rax = t4;

    // 0x1409c1d0c: add rax, rsi
    rax = t5;

    // 0x1409c1d29: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1409c1d35: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1409c1d41: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1409c1d50: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1409c1d5f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409c1d6e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409c1d8d: mov rcx, qword ptr [r12 + 0x1a2]
    rcx = v2747;

    // 0x1409c1da3: mov al, byte ptr [rcx + rax]
    rax = t6;

    // 0x1409c1db3: mov rdx, r14
    rdx = v2949;

    // 0x1409c1db6: sub rdx, rcx
    rdx = t7;

    // 0x1409c1dc3: add rsi, rdx
    rsi = t8;

    // 0x1409c1dc6: imul rsi, rbx
    rsi = v3147;

    // 0x1409c1dca: add rcx, r8
    rcx = t9;

    // 0x1409c1dcd: add rcx, rsi
    rcx = t10;

    // 0x1409c1dec: mov rcx, rdx
    rcx = v3190;

    // 0x1409c1def: mov r10, rdx
    r10 = v3190;

    // 0x1409c1df2: sub rcx, r8
    rcx = t11;

    // 0x1409c1e0f: mov r11, rcx
    r11 = v3196;

    // 0x1409c1e12: add rcx, rdx
    rcx = t12;

    // 0x1409c1e15: add rdx, r14
    rdx = t13;

    // 0x1409c1e25: sub r14, rsi
    r14 = t14;

    // 0x1409c1e32: add rdi, r8
    rdi = t15;

    // 0x1409c1e35: add rdi, rsi
    rdi = t16;

    // 0x1409c1e38: sub r11, rsi
    r11 = t17;

    // 0x1409c1e45: add r14, rsi
    r14 = t18;

    // 0x1409c1e48: add r11, rsi
    r11 = t19;

    // 0x1409c1e4b: mov rsi, r14
    rsi = v3286;

    // 0x1409c1e52: imul rsi, rbx
    rsi = v3302;

    // 0x1409c1e64: sub r14, r11
    r14 = v3286;

    // 0x1409c1e67: add r11, rdi
    r11 = v3268;

    // 0x1409c1e6e: sub rdx, rcx
    rdx = v3233;

    // 0x1409c1e78: add r15, r8
    r15 = t20;

    // 0x1409c1e7b: add r15, rcx
    r15 = v3378;

    // 0x1409c1e7e: imul rdx, rbx
    rdx = v3359;

    // 0x1409c1e82: add r15, rdx
    r15 = t21;

    // 0x1409c1e96: mov rcx, r8
    rcx = v2849;

    // 0x1409c1e99: sub rcx, r10
    rcx = t22;

    // 0x1409c1ea0: add rdi, rcx
    rdi = t23;

    // 0x1409c1ea3: shr al, 4
    rax = t6;

    // 0x1409c1ebb: mov r12, r8
    r12 = v3462;

    // 0x1409c1ebe: xor r12, rax
    r12 = v3464;

    // 0x1409c1ec5: mov rdx, r12
    rdx = v3486;

    // 0x1409c1ed7: mov rbx, r12
    rbx = v3486;

    // 0x1409c1eef: add rcx, rdi
    rcx = t24;

    // 0x1409c1f00: mov r9, r8
    r9 = v3462;

    // 0x1409c1f03: xor r9, rsi
    r9 = v3557;

    // 0x1409c1f0a: mov rdx, r9
    rdx = v3568;

    // 0x1409c1f11: mov rdi, r9
    rdi = v3568;

    // 0x1409c1f3a: mov r9, r8
    r9 = v3462;

    // 0x1409c1f3d: xor r9, rsi
    r9 = v3630;

    // 0x1409c1f44: mov rdx, r9
    rdx = v3641;

    // 0x1409c1f4b: mov rax, r9
    rax = v3641;

    // 0x1409c1f7e: xor r8, rdi
    r8 = v3712;

    // 0x1409c1f85: mov rdx, r8
    rdx = v3721;

    // 0x1409c1f8c: mov rsi, r8
    rsi = v3721;

    // 0x1409c1fbb: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3177;

    // 0x1409c1fc2: mov rdx, r9
    rdx = v3783;

    // 0x1409c1fc5: xor rdx, r8
    rdx = v3781;

    // 0x1409c1fcc: mov rax, rdx
    rax = v3794;

    // 0x1409c1fd3: mov r12, rdx
    r12 = v3794;

    // 0x1409c1fff: mov rax, r9
    rax = v3783;

    // 0x1409c2002: xor rax, rsi
    rax = v3847;

    // 0x1409c2009: mov rdi, rax
    rdi = v3858;

    // 0x1409c2010: mov rbx, rax
    rbx = v3858;

    // 0x1409c2039: mov rsi, r9
    rsi = v3783;

    // 0x1409c203c: xor rsi, rax
    rsi = v3920;

    // 0x1409c2043: mov rdx, rsi
    rdx = v3931;

    // 0x1409c204a: mov rdi, rsi
    rdi = v3931;

    // 0x1409c2089: mov rdi, r9
    rdi = v3783;

    // 0x1409c208c: xor rdi, rsi
    rdi = v4007;

    // 0x1409c2093: mov rdx, rdi
    rdx = v4018;

    // 0x1409c209a: mov r8, rdi
    r8 = v4018;

    // 0x1409c20bf: imul r14, qword ptr [rbp - 0x20]
    r14 = v3339;

    // 0x1409c20c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2851;

    // 0x1409c20dd: mov rdx, r9
    rdx = v3783;

    // 0x1409c20e8: mov r12, rdx
    r12 = v4112;

    // 0x1409c21e1: mov rdi, rax
    rdi = v4533;

    // 0x1409c21e4: mov r9, rax
    r9 = v4533;

    // 0x1409c21e7: xor rdi, rsi
    rdi = v4535;

    // 0x1409c21ee: mov rdx, rdi
    rdx = v4548;

    // 0x1409c21f5: mov rax, rdi
    rax = v4548;

    // 0x1409c2210: mov r8, r9
    r8 = v4539;

    // 0x1409c2213: xor r8, rdi
    r8 = v4588;

    // 0x1409c221a: mov rdx, r8
    rdx = v4599;

    // 0x1409c2221: mov r10, r8
    r10 = v4599;

    // 0x1409c223d: mov r11, r10
    r11 = v4643;

    // 0x1409c224a: mov r10, r9
    r10 = v4539;

    // 0x1409c2251: xor r9, r8
    r9 = v4656;

    // 0x1409c2258: mov rdx, r9
    rdx = v4678;

    // 0x1409c225f: mov rdi, r9
    rdi = v4678;

    // 0x1409c2299: mov r8, r10
    r8 = v4658;

    // 0x1409c229c: xor r8, rax
    r8 = v4753;

    // 0x1409c22a3: mov rdx, r8
    rdx = v4764;

    // 0x1409c22aa: mov r9, r8
    r9 = v4764;

    // 0x1409c2305: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3538;

    // 0x1409c2309: imul rdi, rcx
    rdi = v4898;

    // 0x1409c231e: mov rax, r13
    rax = v4908;

    // 0x1409c2321: sub rax, rdi
    rax = t25;

    // 0x1409c2324: add rdi, r8
    rdi = t26;

    // 0x1409c2327: mov r14, qword ptr [rbp - 0x20]
    r14 = v2983;

    // 0x1409c232b: imul rax, r14
    rax = v4918;

    // 0x1409c233d: mov r9, qword ptr [rbp - 0x50]
    r9 = v2851;

    // 0x1409c234e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2849;

    // 0x1409c2355: add rsi, rdi
    rsi = t27;

    // 0x1409c2358: add rsi, rdx
    rsi = t28;

    // 0x1409c2362: mov rdx, rsi
    rdx = v4965;

    // 0x1409c2365: sub rdx, r8
    rdx = t29;

    // 0x1409c2368: imul rdx, rcx
    rdx = v4986;

    // 0x1409c236c: mov rsi, r13
    rsi = v4908;

    // 0x1409c236f: sub rsi, rdx
    rsi = t30;

    // 0x1409c2372: add rdx, r8
    rdx = t31;

    // 0x1409c2375: imul rsi, r14
    rsi = v5000;

    // 0x1409c238a: mov r15, qword ptr [rbp - 0x10]
    r15 = v3428;

    // 0x1409c238e: add rsi, r15
    rsi = t32;

    // 0x1409c239b: add rdx, rsi
    rdx = t33;

    // 0x1409c239e: imul rdx, rcx
    rdx = v5052;

    // 0x1409c23a2: mov rsi, r13
    rsi = v4908;

    // 0x1409c23a5: sub rsi, rdx
    rsi = t34;

    // 0x1409c23a8: add rdx, r8
    rdx = t35;

    // 0x1409c23ab: imul rsi, r14
    rsi = v5066;

    // 0x1409c23ba: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3177;

    // 0x1409c23c8: mov r8, rax
    r8 = v4940;

    // 0x1409c2431: or rax, r11
    rax = v5256;

    // 0x1409c2442: mov r8, qword ptr [rbp - 0x50]
    r8 = v2851;

    // 0x1409c2449: add rax, r15
    rax = t36;

    // 0x1409c2456: add rbx, rax
    rbx = t37;

    // 0x1409c2460: mov rdx, r14
    rdx = v5317;

    // 0x1409c246d: imul rbx, rcx
    rbx = v5309;

    // 0x1409c2471: add rbx, rdx
    rbx = t38;

    // 0x1409c2474: mov r10, qword ptr [rbp - 0x70]
    r10 = v2911;

    // 0x1409c2478: imul rbx, r10
    rbx = v5335;

    // 0x1409c247c: mov rsi, rdi
    rsi = v4955;

    // 0x1409c247f: sub rsi, r12
    rsi = t39;

    // 0x1409c248f: mov rdi, r8
    rdi = v5290;

    // 0x1409c2492: add rax, rsi
    rax = t40;

    // 0x1409c2495: sub rax, rbx
    rax = t41;

    // 0x1409c24a2: add r8, rax
    r8 = t42;

    // 0x1409c24b6: mov r8, qword ptr [rbp - 0x28]
    r8 = v3031;

    // 0x1409c24ba: mov r11, r8
    r11 = v5416;

    // 0x1409c24d0: imul r9, rcx
    r9 = v5438;

    // 0x1409c24e1: imul r13, qword ptr [rbp - 0x20]
    r13 = v5469;

    // 0x1409c24fa: mov r14, r15
    r14 = v5040;

    // 0x1409c24fd: add rax, r15
    rax = t43;

    // 0x1409c250a: add r9, rax
    r9 = t44;

    // 0x1409c250d: imul r9, rcx
    r9 = v5513;

    // 0x1409c2511: add r9, rdx
    r9 = t45;

    // 0x1409c2514: imul r9, r10
    r9 = v5525;

    // 0x1409c2518: mov r15, r9
    r15 = v5533;

    // 0x1409c251f: mov r9, r10
    r9 = v5343;

    // 0x1409c252f: add rax, rsi
    rax = t46;

    // 0x1409c2532: sub rax, r15
    rax = t47;

    // 0x1409c253f: add r10, rax
    r10 = t48;

    // 0x1409c2553: add rax, r14
    rax = t49;

    // 0x1409c2560: add r10, rax
    r10 = t50;

    // 0x1409c2570: add rax, rsi
    rax = t51;

    // 0x1409c2573: imul r10, rcx
    r10 = v5617;

    // 0x1409c2577: add r10, rdx
    r10 = t52;

    // 0x1409c257a: mov rsi, r9
    rsi = v5550;

    // 0x1409c257d: imul r10, r9
    r10 = v5646;

    // 0x1409c2585: sub rax, r10
    rax = t53;

    // 0x1409c2592: add r9, rax
    r9 = t54;

    // 0x1409c25b6: imul r9, rcx
    r9 = v5719;

    // 0x1409c25ca: mov rcx, r8
    rcx = v5416;

    // 0x1409c25d3: imul r9, rsi
    r9 = v5731;

    // 0x1409c2608: mov rdx, rdi
    rdx = v5368;

    // 0x1409c262f: mov r12, rcx
    r12 = v5847;

    // 0x1409c2632: mov r15, qword ptr [rbp - 0x78]
    r15 = v2879;

    // 0x1409c2636: imul r9, r15
    r9 = v5829;

    // 0x1409c2644: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3070;

    // 0x1409c264b: mov rax, r14
    rax = v5865;

    // 0x1409c264e: xor rax, rdi
    rax = v5863;

    // 0x1409c2655: mov rsi, rax
    rsi = v5876;

    // 0x1409c2667: mov r10, rax
    r10 = v5876;

    // 0x1409c2689: mov rsi, r14
    rsi = v5865;

    // 0x1409c268c: xor rsi, r13
    rsi = v5945;

    // 0x1409c2693: mov r12, rsi
    r12 = v5956;

    // 0x1409c269a: mov r9, rsi
    r9 = v5956;

    // 0x1409c26c4: mov r13, r14
    r13 = v5865;

    // 0x1409c26c7: xor r13, rdi
    r13 = v6018;

    // 0x1409c26ce: mov rsi, r13
    rsi = v6029;

    // 0x1409c26d5: mov rax, r13
    rax = v6029;

    // 0x1409c2704: mov r10, r14
    r10 = v5865;

    // 0x1409c2707: xor r10, rdi
    r10 = v6089;

    // 0x1409c270e: mov rsi, r10
    rsi = v6100;

    // 0x1409c2715: mov r13, r10
    r13 = v6100;

    // 0x1409c2741: add rbx, rdx
    rbx = t55;

    // 0x1409c2744: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5388;

    // 0x1409c2748: imul rdi, r15
    rdi = v6170;

    // 0x1409c2750: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5579;

    // 0x1409c2754: imul rsi, r15
    rsi = v6193;

    // 0x1409c2760: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5681;

    // 0x1409c2764: imul rdx, r15
    rdx = v6227;

    // 0x1409c276c: imul r8, r15
    r8 = v5791;

    // 0x1409c27a2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3096;

    // 0x1409c27b0: mov rcx, r14
    rcx = v5865;

    // 0x1409c27cf: mov r13, r14
    r13 = v5865;

    // 0x1409c27e7: sete dil
    rdi = t56;

    // 0x1409c27eb: and dil, al
    rdi = t57;

    // 0x1409c27ee: or dil, cl
    rdi = t57;

    // 0x1409c27fd: sete bl
    rbx = t58;

    // 0x1409c2800: and bl, dil
    rbx = t59;

    // 0x1409c2803: or bl, al
    rbx = t59;

    // 0x1409c2805: xor bl, r8b
    rbx = t58;

    // 0x1409c2808: mov rcx, rdx
    rcx = v6320;

    // 0x1409c283b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6287;

    // 0x1409c283f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5450;

    // 0x1409c2846: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5477;

    // 0x1409c28d9: mov rdx, r8
    rdx = v6787;

    // 0x1409c28e3: mov rsi, rdx
    rsi = v6800;

    // 0x1409c28ea: mov r9, rdx
    r9 = v6800;

    // 0x1409c2905: mov rbx, r8
    rbx = v6787;

    // 0x1409c290f: mov rsi, rbx
    rsi = v6851;

    // 0x1409c2916: mov r12, rbx
    r12 = v6851;

    // 0x1409c293c: mov rdx, r8
    rdx = v6787;

    // 0x1409c2946: mov rsi, rdx
    rsi = v6917;

    // 0x1409c294d: mov rbx, rdx
    rbx = v6917;

    // 0x1409c2990: mov rsi, r8
    rsi = v6995;

    // 0x1409c2997: mov rbx, r8
    rbx = v6995;

    // 0x1409c29ea: mov r14, qword ptr [rbp - 0x68]
    r14 = v3109;

    // 0x1409c29ee: mov rdi, r14
    rdi = v7121;

    // 0x1409c29f8: mov rsi, rdi
    rsi = v7132;

    // 0x1409c29ff: mov rax, rdi
    rax = v7132;

    // 0x1409c2a1e: mov r9, r14
    r9 = v7121;

    // 0x1409c2a28: mov rsi, r9
    rsi = v7187;

    // 0x1409c2a2f: mov rdi, r9
    rdi = v7187;

    // 0x1409c2a5e: mov rdx, r14
    rdx = v7121;

    // 0x1409c2a68: mov rsi, rdx
    rsi = v7258;

    // 0x1409c2a6f: mov r9, rdx
    r9 = v7258;

    // 0x1409c2aa2: mov r9, rax
    r9 = v7325;

    // 0x1409c2aa5: or r9, qword ptr [rbp - 0x48]
    r9 = v7338;

    // 0x1409c2ab7: imul r9, rdx
    r9 = v7358;

    // 0x1409c2ac7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6195;

    // 0x1409c2acb: mov rdx, qword ptr [rbp - 0x80]
    rdx = t60;

    // 0x1409c2ad7: mov rcx, qword ptr [rbp - 0x40]
    rcx = t61;

    // 0x1409c2adb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6229;

    // 0x1409c2af4: mov r8, r14
    r8 = v7121;

    // 0x1409c2afe: mov rsi, r8
    rsi = v7436;

    // 0x1409c2b05: mov r10, r8
    r10 = v7436;

    // 0x1409c2b13: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5766;

    // 0x1409c2b24: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5926;

    // 0x1409c2b2b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6244;

    // 0x1409c2b65: mov rcx, r14
    rcx = v7121;

    // 0x1409c2b6f: mov rsi, rcx
    rsi = v7557;

    // 0x1409c2b76: mov r12, rcx
    r12 = v7557;

    // 0x1409c2b79: mov rdx, rcx
    rdx = v7557;

    // 0x1409c2b98: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4539;

    // 0x1409c2b9c: xor rcx, rax
    rcx = v7603;

    // 0x1409c2ba3: mov rdx, rcx
    rdx = v7614;

    // 0x1409c2baa: mov r13, rcx
    r13 = v7614;

    // 0x1409c2bad: mov rsi, rcx
    rsi = v7614;

    // 0x1409c2bd6: mov r15, qword ptr [rbp - 0x70]
    r15 = v2911;

    // 0x1409c2be6: mov r14, qword ptr [rbp - 0x30]
    r14 = v4841;

    // 0x1409c2bfb: mov r10, qword ptr [rbp - 0x18]
    r10 = v7393;

    // 0x1409c2bff: mov rdi, r10
    rdi = v7733;

    // 0x1409c2c02: xor rdi, rax
    rdi = v7731;

    // 0x1409c2c09: mov rdx, rdi
    rdx = v7744;

    // 0x1409c2c10: mov rsi, rdi
    rsi = v7744;

    // 0x1409c2c2e: mov r8, r10
    r8 = v7733;

    // 0x1409c2c31: xor r8, rdi
    r8 = v7788;

    // 0x1409c2c38: mov rdx, r8
    rdx = v7799;

    // 0x1409c2c3f: mov rax, r8
    rax = v7799;

    // 0x1409c2c6d: mov r8, r10
    r8 = v7733;

    // 0x1409c2c70: mov r11, r10
    r11 = v7733;

    // 0x1409c2c73: xor r8, rsi
    r8 = v7859;

    // 0x1409c2c7a: mov rdx, r8
    rdx = v7872;

    // 0x1409c2c81: mov r10, r8
    r10 = v7872;

    // 0x1409c2caf: mov r10, r11
    r10 = v7863;

    // 0x1409c2cb2: xor r10, r8
    r10 = v7932;

    // 0x1409c2cb9: mov rdx, r10
    rdx = v7943;

    // 0x1409c2cc0: mov r11, r10
    r11 = v7943;

    // 0x1409c2cfa: imul rdi, qword ptr [rbp - 0x28]
    rdi = v8014;

    // 0x1409c2d14: mov r12, qword ptr [rbp - 0x50]
    r12 = v2851;

    // 0x1409c2d1b: mov rdx, r15
    rdx = v7698;

    // 0x1409c2d27: sub rdi, r9
    rdi = v8016;

    // 0x1409c2d38: imul r8, rax
    r8 = v8076;

    // 0x1409c2d40: mov rax, rdi
    rax = v8066;

    // 0x1409c2d73: sub rax, rbx
    rax = v8095;

    // 0x1409c2d7d: sub rax, r10
    rax = v8170;

    // 0x1409c2d97: mov r13, qword ptr [rbp - 0x20]
    r13 = v6287;

    // 0x1409c2d9b: mov r11, r13
    r11 = v8210;

    // 0x1409c2d9e: xor r11, rax
    r11 = v8208;

    // 0x1409c2da5: mov rdx, r11
    rdx = v8221;

    // 0x1409c2daf: mov r8, r12
    r8 = v8042;

    // 0x1409c2db6: mov r12, r11
    r12 = v8221;

    // 0x1409c2dd0: mov rdx, r13
    rdx = v8210;

    // 0x1409c2dd3: xor rdx, rsi
    rdx = v8280;

    // 0x1409c2dda: mov r15, rdx
    r15 = v8291;

    // 0x1409c2de1: mov r11, rdx
    r11 = v8291;

    // 0x1409c2e11: mov r15, r13
    r15 = v8210;

    // 0x1409c2e14: xor r15, rsi
    r15 = v8348;

    // 0x1409c2e1b: mov rdx, r15
    rdx = v8359;

    // 0x1409c2e22: mov r13, r15
    r13 = v8359;

    // 0x1409c2e56: mov r11, qword ptr [rbp - 0x78]
    r11 = v2879;

    // 0x1409c2e68: imul r14, rsi
    r14 = v8200;

    // 0x1409c2e80: mov r8, qword ptr [rbp - 0x20]
    r8 = v6287;

    // 0x1409c2e84: mov r15, r8
    r15 = v8474;

    // 0x1409c2e87: xor r15, r11
    r15 = v8472;

    // 0x1409c2e8e: mov rdx, r15
    rdx = v8485;

    // 0x1409c2e95: mov r13, r15
    r13 = v8485;

    // 0x1409c2ed8: xor r8, r11
    r8 = v8570;

    // 0x1409c2edf: mov rdx, r8
    rdx = v8579;

    // 0x1409c2ee6: mov r13, r8
    r13 = v8579;

    // 0x1409c2ef0: shr r13, cl
    r13 = v8596;

    // 0x1409c2f00: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8078;

    // 0x1409c2f07: sub rdi, rbx
    rdi = v8640;

    // 0x1409c2f0a: sub rdi, r10
    rdi = v8648;

    // 0x1409c2f1d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2823;

    // 0x1409c2f24: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7360;

    // 0x1409c2f2e: add rcx, r9
    rcx = v8686;

    // 0x1409c2f34: add rcx, rbx
    rcx = v8702;

    // 0x1409c2f37: add rcx, r10
    rcx = v8710;

    // 0x1409c2f3d: mov rsi, rcx
    rsi = v8726;

    // 0x1409c2f4d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8552;

    // 0x1409c2f58: add rcx, rax
    rcx = v8738;

    // 0x1409c2f69: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2836;

    // 0x1409c2f70: imul rax, r11
    rax = t62;

    // 0x1409c2f74: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3096;

    // 0x1409c2f7b: sub r11, rcx
    r11 = t63;

    // 0x1409c2f7e: mov r9, qword ptr [rbp - 0x10]
    r9 = v7528;

    // 0x1409c2f86: add r11, rcx
    r11 = v8779;

    // 0x1409c2f90: and rax, rcx
    rax = t64;

    // 0x1409c2f93: add rax, qword ptr [rbp - 0xd8]
    rax = t65;

    // 0x1409c2fa4: imul rsi, rax
    rsi = t66;

    // 0x1409c2fa8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2851;

    // 0x1409c2fb4: mov r14, qword ptr [rbp - 0x90]
    r14 = v4965;

    // 0x1409c2fbb: shr r14, cl
    r14 = t67;

    // 0x1409c2fbe: sub r14, r11
    r14 = t68;

    // 0x1409c2fc1: mov rax, r14
    rax = v8854;

    // 0x1409c2fc4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8048;

    // 0x1409c2fcb: imul rax, r10
    rax = v8862;

    // 0x1409c2fcf: add r11, rax
    r11 = t69;

    // 0x1409c2fd2: sub rsi, r11
    rsi = t70;

    // 0x1409c2fd5: mov r8, qword ptr [rbp - 0x30]
    r8 = v7713;

    // 0x1409c2fdd: add rax, rsi
    rax = v8866;

    // 0x1409c2fe0: sub r14, rax
    r14 = t71;

    // 0x1409c301b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7340;

    // 0x1409c301f: imul rcx, rdi
    rcx = v8936;

    // 0x1409c302a: mov rax, rdx
    rax = v8682;

    // 0x1409c302d: sub rax, qword ptr [rbp - 0xe8]
    rax = t72;

    // 0x1409c3034: sub rax, rbx
    rax = t73;

    // 0x1409c3037: sub rax, rcx
    rax = t74;

    // 0x1409c303a: add r15, rax
    r15 = t75;

    // 0x1409c303d: mov rdx, r9
    rdx = v8789;

    // 0x1409c304b: sub rax, r15
    rax = v8989;

    // 0x1409c3058: add r9, rax
    r9 = t76;

    // 0x1409c305b: add r9, qword ptr [rbp - 0x68]
    r9 = t77;

    // 0x1409c305f: add rax, r13
    rax = t78;

    // 0x1409c3062: mov rcx, r8
    rcx = v8886;

    // 0x1409c3070: sub rax, r9
    rax = v9048;

    // 0x1409c307d: add r8, rax
    r8 = t79;

    // 0x1409c3093: imul rax, rdi
    rax = v9095;

    // 0x1409c30ac: sub rax, rdi
    rax = v9103;

    // 0x1409c30bd: imul rdx, r10
    rdx = v9142;

    // 0x1409c30e0: sub rax, rdx
    rax = v9159;

    // 0x1409c30e6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8152;

    // 0x1409c30ee: sub rax, r15
    rax = v9192;

    // 0x1409c30fe: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8439;

    // 0x1409c3105: imul r13, rdi
    r13 = v9224;

    // 0x1409c310c: mov rcx, rax
    rcx = v9238;

    // 0x1409c312f: mov r8, r12
    r8 = v8746;

    // 0x1409c3132: or r8, rdi
    r8 = v9232;

    // 0x1409c3139: mov rcx, rdx
    rcx = v9208;

    // 0x1409c313c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6287;

    // 0x1409c3140: mov rax, rdi
    rax = v9303;

    // 0x1409c3143: sub rax, r11
    rax = t80;

    // 0x1409c3146: sub rax, r14
    rax = v9307;

    // 0x1409c3149: sub rax, rsi
    rax = v9315;

    // 0x1409c314c: add rsi, r11
    rsi = v8870;

    // 0x1409c314f: add rsi, r14
    rsi = v9331;

    // 0x1409c3152: imul rax, r8
    rax = v9323;

    // 0x1409c3156: add rsi, rax
    rsi = t81;

    // 0x1409c3159: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1409c3160: mov rax, qword ptr [rbp - 0x78]
    rax = v8752;

    // 0x1409c316d: mov rax, qword ptr [rbp - 0x18]
    rax = v7393;

    // 0x1409c3171: mov r14, qword ptr [rbp - 0x128]
    r14 = v3018;

    // 0x1409c3178: sub rax, r14
    rax = t82;

    // 0x1409c317e: mov sil, byte ptr [rbp - 1]
    rsi = t83;

    // 0x1409c3182: or sil, dl
    rsi = t83;

    // 0x1409c318e: imul rsi, rax
    rsi = v9389;

    // 0x1409c319d: mov r9, qword ptr [rbp - 0x50]
    r9 = v2851;

    // 0x1409c31b2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7713;

    // 0x1409c31bb: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3057;

    // 0x1409c31c2: mov r11, qword ptr [rbp - 0x40]
    r11 = v7410;

    // 0x1409c31c6: sub rdx, r11
    rdx = v9479;

    // 0x1409c31c9: or rax, r8
    rax = v9290;

    // 0x1409c31cc: imul rax, rdx
    rax = v9483;

    // 0x1409c31d0: add rax, r11
    rax = v9498;

    // 0x1409c31d3: sub r11, r14
    r11 = t82;

    // 0x1409c31d6: add r14, rsi
    r14 = t84;

    // 0x1409c31d9: sub r11, rsi
    r11 = t85;

    // 0x1409c31dc: imul r11, r8
    r11 = v9526;

    // 0x1409c31e0: add r11, r14
    r11 = t86;

    // 0x1409c31f0: mov r14, qword ptr [rbp - 0x138]
    r14 = v3003;

    // 0x1409c31f7: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3070;

    // 0x1409c31fe: sub r14, r11
    r14 = v9568;

    // 0x1409c3218: add r11, r14
    r11 = v9580;

    // 0x1409c321b: sub rdi, r11
    rdi = v9303;

    // 0x1409c321e: mov rsi, rdi
    rsi = v9598;

    // 0x1409c3221: mov rdx, rdi
    rdx = v9598;

    // 0x1409c3228: sub rax, r11
    rax = v9586;

    // 0x1409c322b: mov rdi, r11
    rdi = v9590;

    // 0x1409c322e: sub rax, rsi
    rax = v9614;

    // 0x1409c3235: sub rdx, rsi
    rdx = v9608;

    // 0x1409c3238: sub rdx, rax
    rdx = v9636;

    // 0x1409c323b: add r14, rsi
    r14 = v9610;

    // 0x1409c323e: add rsi, rdi
    rsi = v9622;

    // 0x1409c3241: add r14, rax
    r14 = v9632;

    // 0x1409c3244: add rsi, rax
    rsi = v9632;

    // 0x1409c3247: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8152;

    // 0x1409c324f: add r14, rdx
    r14 = v9686;

    // 0x1409c3252: add rsi, rdx
    rsi = v9686;

    // 0x1409c325c: add rsi, r14
    rsi = v9714;

    // 0x1409c3274: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4965;

    // 0x1409c327b: and edx, eax
    rdx = t87;

    // 0x1409c327d: mov r11, qword ptr [rbp - 0x140]
    r11 = v3083;

    // 0x1409c3284: sub rdx, r11
    rdx = t88;

    // 0x1409c3287: mov rax, rdx
    rax = v9766;

    // 0x1409c328a: imul rax, r10
    rax = v9774;

    // 0x1409c328e: lea rsi, [rax + r11]
    rsi = t89;

    // 0x1409c3299: and r11, rdi
    r11 = t90;

    // 0x1409c329c: mov r14, r11
    r14 = v9784;

    // 0x1409c32a7: or r11, r14
    r11 = v9791;

    // 0x1409c32b4: imul r14, r11
    r14 = t91;

    // 0x1409c32b8: sub r14, rsi
    r14 = t92;

    // 0x1409c32c0: add rax, r14
    rax = v9776;

    // 0x1409c32c3: sub rdx, rax
    rdx = t93;

    // 0x1409c32ca: mov rax, qword ptr [rbp - 0x18]
    rax = v7393;

    // 0x1409c32ce: sub rax, rsi
    rax = t94;

    // 0x1409c32d1: sub rax, rdx
    rax = v9842;

    // 0x1409c32d4: sub rax, r14
    rax = v9850;

    // 0x1409c32d7: imul rax, r8
    rax = v9858;

    // 0x1409c32db: add r14, rsi
    r14 = v9780;

    // 0x1409c32de: add r14, rdx
    r14 = v9870;

    // 0x1409c32e1: add r14, rax
    r14 = t95;

    // 0x1409c32ec: add rbx, qword ptr [rbp - 0xe8]
    rbx = t96;

    // 0x1409c32f3: add rbx, qword ptr [rbp - 0x88]
    rbx = t97;

    // 0x1409c32fa: add rbx, qword ptr [rbp - 0xe0]
    rbx = v9913;

    // 0x1409c3301: add rbx, qword ptr [rbp - 0xd8]
    rbx = v9921;

    // 0x1409c3312: add rax, rbx
    rax = t98;

    // 0x1409c3315: add rax, qword ptr [rbp - 0xb0]
    rax = v9939;

    // 0x1409c3324: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6302;

    // 0x1409c3335: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2823;

    // 0x1409c333c: mov r8, qword ptr [rbp - 0x108]
    r8 = v3044;

    // 0x1409c33a6: imul rax, qword ptr [rbp - 0x28]
    rax = v10107;

    // 0x1409c33ae: add rax, qword ptr [rbp - 0x68]
    rax = v10113;

    // 0x1409c33b6: add rax, qword ptr [rbp - 0xb8]
    rax = v10129;

    // 0x1409c33bd: add rax, r15
    rax = v10137;

    // 0x1409c33c3: add rax, qword ptr [rbp - 0x58]
    rax = v10153;

    // 0x1409c33cb: mov rcx, rax
    rcx = v10169;

    // 0x1409c33e2: pop rbp
    rbp = v2057;

    // 0x1404727a4: mov rsp, r12
    rsp = v9359;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9351;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9538;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9502;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9718;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9886;

    // 0x14019c490: mov rsi, r8
    rsi = v10221;

    // 0x14019c493: mov rdi, rcx
    rdi = v10215;

    // 0x14019c496: shl rsi, 7
    rsi = t99;

    // 0x14019c49a: or rsi, rdx
    rsi = t100;

    // 0x14019c4a7: mov r14, rsi
    r14 = v10408;

    // 0x14019c4aa: imul r14, rax
    r14 = t101;

    // 0x14019c4ae: mov rdx, r14
    rdx = v10419;

    // 0x14019c4b1: shr rdx, 0x20
    rdx = t102;

    // 0x14019c4b5: mov rcx, r14
    rcx = v10419;

    // 0x14019c4b8: shr rcx, 0x3c
    rcx = t103;

    // 0x14019c4bc: shr rdx, cl
    rdx = t104;

    // 0x14019c60d: pop rbx
    rbx = v10265;

    // 0x14019c60e: pop rbp
    rbp = v10257;

    // 0x14019c60f: pop rdi
    rdi = v10267;

    // 0x14019c610: pop rsi
    rsi = v10235;

    // 0x14019c611: pop r12
    r12 = v10225;

    // 0x14019c613: pop r13
    r13 = v10249;

    // 0x14019c615: pop r14
    r14 = v10227;

    // 0x14019c617: pop r15
    r15 = v10251;

    // 0x14038d0ae: pop rax
    rax = v10415;

    // 0x14038d0c9: pop rax
    rax = v10711;

    // 0x14038d18b: pop rbx
    rbx = v10464;

    // 0x14038d18c: pop rax
    rax = v10758;

    // 0x1415a0367: mov rax, qword ptr [r12]
    rax = v11107;

    // 0x140a1b667: mov rbp, rsp
    rbp = v11213;

    // 0x140a1b671: mov r13, r12
    r13 = v11103;

    // 0x140a1b674: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v10836;

    // 0x140a1b67c: mov r10, qword ptr [r12 + 0x120]
    r10 = v10467;

    // 0x140a1b688: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v11174;

    // 0x140a1b6ae: mov rdi, rcx
    rdi = v11237;

    // 0x140a1b6b1: mov r9, rcx
    r9 = v11237;

    // 0x140a1b6bb: mov rdx, rdi
    rdx = v11278;

    // 0x140a1b6cd: mov rbx, rdi
    rbx = v11278;

    // 0x140a1b6db: sub rsi, r10
    rsi = t105;

    // 0x140a1b6e5: mov r10, rbx
    r10 = v11343;

    // 0x140a1b6f2: mov rdi, r9
    rdi = v11269;

    // 0x140a1b6f5: mov rbx, r9
    rbx = v11269;

    // 0x140a1b6ff: mov rdx, rdi
    rdx = v11362;

    // 0x140a1b706: mov r9, rdi
    r9 = v11362;

    // 0x140a1b735: mov rdi, rbx
    rdi = v11353;

    // 0x140a1b738: mov r15, rbx
    r15 = v11353;

    // 0x140a1b749: mov rdx, rdi
    rdx = v11446;

    // 0x140a1b750: mov rbx, rdi
    rbx = v11446;

    // 0x140a1b79c: mov r9, r15
    r9 = v11426;

    // 0x140a1b7a6: mov rdx, r9
    rdx = v11558;

    // 0x140a1b7ad: mov r15, r9
    r15 = v11558;

    // 0x140a1b7d2: lea rdx, [rdi + rsi]
    rdx = t106;

    // 0x140a1b7e4: mov r15, rax
    r15 = v11625;

    // 0x140a1b832: mov r9, rcx
    r9 = v11718;

    // 0x140a1b843: mov rcx, r10
    rcx = v11733;

    // 0x140a1b846: mov r11, qword ptr [rbp - 0x70]
    r11 = v11239;

    // 0x140a1b84a: sub rcx, r11
    rcx = t107;

    // 0x140a1b84d: add rdi, rcx
    rdi = t108;

    // 0x140a1b850: sub rdi, rdx
    rdi = v11747;

    // 0x140a1b853: add r8, r11
    r8 = t109;

    // 0x140a1b856: add r8, rdx
    r8 = v11763;

    // 0x140a1b85d: or r9, rbx
    r9 = v11669;

    // 0x140a1b860: imul rdi, r9
    rdi = v11755;

    // 0x140a1b864: add r8, rdi
    r8 = t110;

    // 0x140a1b86e: mov rax, qword ptr [r13]
    rax = v11140;

    // 0x140a1b876: mov rax, qword ptr [r13 + 8]
    rax = v10434;

    // 0x140a1b87e: mov rax, qword ptr [r13 + 0x30]
    rax = v10221;

    // 0x140a1b889: mov rax, qword ptr [r13 + 0x48]
    rax = v10476;

    // 0x140a1b891: mov rdx, qword ptr [r13 + 0x88]
    rdx = v10473;

    // 0x140a1b89c: mov rax, qword ptr [r13 + 0xa8]
    rax = v10745;

    // 0x140a1b8a7: mov rax, qword ptr [r13 + 0xc0]
    rax = v10820;

    // 0x140a1b8b5: mov rax, qword ptr [r13 + 0x150]
    rax = v10833;

    // 0x140a1b8c3: mov rax, qword ptr [r13 + 0x158]
    rax = v10470;

    // 0x140a1b8ce: mov rax, qword ptr [r13 + 0x170]
    rax = v10441;

    // 0x140a1b8dc: mov rax, qword ptr [r13 + 0x198]
    rax = v11159;

    // 0x140a1b8f8: mov rax, r11
    rax = v11737;

    // 0x140a1b902: sub rax, r14
    rax = t111;

    // 0x140a1b912: add rdi, rax
    rdi = t112;

    // 0x140a1b91f: add rdx, rdi
    rdx = t113;

    // 0x140a1b92a: mov rdi, r10
    rdi = v11733;

    // 0x140a1b930: sub rdi, rdx
    rdi = v12032;

    // 0x140a1b933: imul rdi, r9
    rdi = v12040;

    // 0x140a1b944: add r8, rax
    r8 = t114;

    // 0x140a1b951: add r9, r8
    r9 = t115;

    // 0x140a1b972: add rsi, r8
    rsi = t116;

    // 0x140a1b975: add rsi, r9
    rsi = v12102;

    // 0x140a1b978: add r8, rcx
    r8 = t117;

    // 0x140a1b97b: add rdx, r14
    rdx = v11978;

    // 0x140a1b97e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v12110;

    // 0x140a1b983: sub r8, rsi
    r8 = t118;

    // 0x140a1b986: imul r8, rbx
    r8 = v12138;

    // 0x140a1b9a2: mov rcx, qword ptr [rdi + rdx]
    rcx = v11872;

    // 0x140a1b9ad: add rsi, rax
    rsi = t119;

    // 0x140a1b9bd: sub rax, rsi
    rax = t120;

    // 0x140a1b9c0: sub rax, r8
    rax = t121;

    // 0x140a1b9cd: add rcx, rax
    rcx = t122;

    // 0x140a1b9d0: add rsi, r11
    rsi = t123;

    // 0x140a1b9d3: add rsi, r8
    rsi = t124;

    // 0x140a1b9d6: imul rcx, r9
    rcx = v12228;

    // 0x140a1b9da: add rsi, rcx
    rsi = t125;

    // 0x140a1b9f5: mov rdi, rcx
    rdi = v12266;

    // 0x140a1b9f8: mov r8, rcx
    r8 = v12266;

    // 0x140a1b9fb: xor rdi, rax
    rdi = v12268;

    // 0x140a1ba02: mov rsi, rdi
    rsi = v12281;

    // 0x140a1ba12: mov r15, rdi
    r15 = v12281;

    // 0x140a1ba30: mov rdi, r8
    rdi = v12272;

    // 0x140a1ba33: mov r11, r8
    r11 = v12272;

    // 0x140a1ba36: xor rdi, rax
    rdi = v12342;

    // 0x140a1ba3d: mov rsi, rdi
    rsi = v12355;

    // 0x140a1ba44: mov r9, rdi
    r9 = v12355;

    // 0x140a1ba72: mov rdi, r11
    rdi = v12346;

    // 0x140a1ba75: mov r14, r11
    r14 = v12346;

    // 0x140a1ba78: xor rdi, rax
    rdi = v12415;

    // 0x140a1ba7f: mov rsi, rdi
    rsi = v12428;

    // 0x140a1ba86: mov r9, rdi
    r9 = v12428;

    // 0x140a1bae4: mov rsi, r14
    rsi = v12419;

    // 0x140a1baeb: xor rsi, r11
    rsi = v12541;

    // 0x140a1baf2: mov r8, rsi
    r8 = v12563;

    // 0x140a1baf9: mov r9, rsi
    r9 = v12563;

    // 0x140a1bb39: lea rsi, [rdx + r13]
    rsi = v12490;

    // 0x140a1bb63: mov r9, qword ptr [rbp - 0x10]
    r9 = v11688;

    // 0x140a1bb67: imul rcx, r9
    rcx = v12665;

    // 0x140a1bb6e: imul r10, qword ptr [rbp - 0x20]
    r10 = v12712;

    // 0x140a1bb8a: add r13, rdx
    r13 = v12750;

    // 0x140a1bb93: mov r8, qword ptr [rbp - 0x18]
    r8 = v12167;

    // 0x140a1bb97: imul rsi, r8
    rsi = v12742;

    // 0x140a1bbec: mov r13, qword ptr [rbp - 0x40]
    r13 = v11636;

    // 0x140a1bbf4: add rdi, rsi
    rdi = v12862;

    // 0x140a1bbf7: imul rdi, r9
    rdi = v12876;

    // 0x140a1bc32: imul rsi, r8
    rsi = v12915;

    // 0x140a1bc4a: mov rdi, r14
    rdi = v12419;

    // 0x140a1bc4d: xor rdi, rax
    rdi = v12972;

    // 0x140a1bc54: mov rsi, rdi
    rsi = v12983;

    // 0x140a1bc5b: mov r8, rdi
    r8 = v12983;

    // 0x140a1bc65: shr r8, cl
    r8 = v13000;

    // 0x140a1bc6f: mov r9, r8
    r9 = v13023;

    // 0x140a1bc7c: mov r14, qword ptr [rbp - 0x58]
    r14 = v11859;

    // 0x140a1bc80: mov rax, r14
    rax = v13031;

    // 0x140a1bc8a: mov rsi, rax
    rsi = v13042;

    // 0x140a1bc91: mov rdi, rax
    rdi = v13042;

    // 0x140a1bca3: mov r15, r9
    r15 = v13077;

    // 0x140a1bcb7: mov rbx, r14
    rbx = v13031;

    // 0x140a1bcc1: mov rsi, rbx
    rsi = v13108;

    // 0x140a1bcc8: mov r10, rbx
    r10 = v13108;

    // 0x140a1bcf0: mov r8, r14
    r8 = v13031;

    // 0x140a1bcfa: mov rsi, r8
    rsi = v13181;

    // 0x140a1bd01: mov r9, r8
    r9 = v13181;

    // 0x140a1bd3f: mov r9, r14
    r9 = v13031;

    // 0x140a1bd49: mov rsi, r9
    rsi = v13268;

    // 0x140a1bd50: mov r10, r9
    r10 = v13268;

    // 0x140a1bd8f: mov r11, rax
    r11 = v13349;

    // 0x140a1bd99: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11688;

    // 0x140a1bd9f: mov r10, rax
    r10 = v13373;

    // 0x140a1bdba: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11353;

    // 0x140a1bdc8: mov rdx, rdi
    rdx = v13422;

    // 0x140a1bdcf: mov r8, rdi
    r8 = v13422;

    // 0x140a1bdf6: sub rax, rsi
    rax = v13477;

    // 0x140a1bdf9: imul rax, r10
    rax = v13479;

    // 0x140a1bdfd: add rax, rsi
    rax = v13487;

    // 0x140a1be14: add rcx, rax
    rcx = v13491;

    // 0x140a1be17: mov r11, rcx
    r11 = v13521;

    // 0x140a1be24: mov rdi, r14
    rdi = v13031;

    // 0x140a1be2e: mov rdx, rdi
    rdx = v13542;

    // 0x140a1be3c: mov r8, rdi
    r8 = v13542;

    // 0x140a1be5a: mov r9, r14
    r9 = v13031;

    // 0x140a1be64: mov rdx, r9
    rdx = v13614;

    // 0x140a1be6b: mov rsi, r9
    rsi = v13614;

    // 0x140a1be75: shr rsi, cl
    rsi = v13631;

    // 0x140a1be99: mov r9, r14
    r9 = v13031;

    // 0x140a1bea3: mov rdx, r9
    rdx = v13685;

    // 0x140a1beaa: mov r10, r9
    r10 = v13685;

    // 0x140a1bede: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11669;

    // 0x140a1beee: mov r10, r11
    r10 = v13529;

    // 0x140a1befb: imul r12, rcx
    r12 = v13784;

    // 0x140a1bf1a: mov r9, r14
    r9 = v13031;

    // 0x140a1bf24: mov rdx, r9
    rdx = v13847;

    // 0x140a1bf2b: mov r11, r9
    r11 = v13847;

    // 0x140a1bf64: mov rbx, rdx
    rbx = v13924;

    // 0x140a1bf7c: mov rdx, r14
    rdx = v13953;

    // 0x140a1bf83: mov r9, r14
    r9 = v13953;

    // 0x140a1bf9d: mov r14, r10
    r14 = v13782;

    // 0x140a1bfc1: mov r13, qword ptr [rbp - 0x60]
    r13 = v11924;

    // 0x140a1bfc5: mov r9, r13
    r9 = v14045;

    // 0x140a1bfc8: xor r9, r10
    r9 = t126;

    // 0x140a1bfcb: imul r9, r10
    r9 = t127;

    // 0x140a1bfcf: mov rdx, r9
    rdx = v14056;

    // 0x140a1bfd2: shr rdx, 0x3c
    rdx = t128;

    // 0x140a1bfd6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11252;

    // 0x140a1bfe0: mov rdi, r9
    rdi = v14056;

    // 0x140a1bfe5: shr rdi, cl
    rdi = t129;

    // 0x140a1bfe8: mov ecx, edx
    rcx = t130;

    // 0x140a1bfea: shr rdi, cl
    rdi = t131;

    // 0x140a1bfed: xor rdi, r9
    rdi = t132;

    // 0x140a1bffa: mov rdx, r13
    rdx = v14045;

    // 0x140a1bffd: xor rdx, r9
    rdx = t133;

    // 0x140a1c000: imul rdx, r9
    rdx = t134;

    // 0x140a1c004: mov r8, rdx
    r8 = v14127;

    // 0x140a1c007: shr r8, 0x3c
    r8 = t135;

    // 0x140a1c00b: mov r11, rdx
    r11 = v14127;

    // 0x140a1c010: shr r11, cl
    r11 = t136;

    // 0x140a1c013: mov ecx, r8d
    rcx = t137;

    // 0x140a1c016: shr r11, cl
    r11 = t138;

    // 0x140a1c019: imul rdi, r10
    rdi = t139;

    // 0x140a1c01d: xor r11, rdx
    r11 = t140;

    // 0x140a1c020: imul r11, r9
    r11 = t141;

    // 0x140a1c024: xor rdi, r11
    rdi = t142;

    // 0x140a1c031: mov r9, r13
    r9 = v14045;

    // 0x140a1c034: xor r9, r8
    r9 = t143;

    // 0x140a1c037: imul r9, r8
    r9 = t144;

    // 0x140a1c03b: mov rdx, r9
    rdx = v14194;

    // 0x140a1c03e: shr rdx, 0x3c
    rdx = t145;

    // 0x140a1c042: mov r10, r9
    r10 = v14194;

    // 0x140a1c047: shr r10, cl
    r10 = t146;

    // 0x140a1c04a: mov ecx, edx
    rcx = t147;

    // 0x140a1c04c: shr r10, cl
    r10 = t148;

    // 0x140a1c059: xor rcx, rdi
    rcx = t149;

    // 0x140a1c05c: xor r10, r9
    r10 = t150;

    // 0x140a1c05f: imul r10, r8
    r10 = t151;

    // 0x140a1c063: xor r10, r11
    r10 = t152;

    // 0x140a1c070: xor rdx, r10
    rdx = t153;

    // 0x140a1c07a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12167;

    // 0x140a1c081: lea rdi, [r12 + r15]
    rdi = v13805;

    // 0x140a1c09d: imul r8, rsi
    r8 = v14291;

    // 0x140a1c0a1: or rdx, rcx
    rdx = t154;

    // 0x140a1c0a4: sete r9b
    r9 = t155;

    // 0x140a1c0b2: mov r10, r13
    r10 = v14045;

    // 0x140a1c0b5: xor r10, r14
    r10 = t156;

    // 0x140a1c0b8: imul r10, r14
    r10 = t157;

    // 0x140a1c0bc: mov rsi, r10
    rsi = v14336;

    // 0x140a1c0bf: shr rsi, 0x3c
    rsi = t158;

    // 0x140a1c0c3: mov rdx, r10
    rdx = v14336;

    // 0x140a1c0c8: shr rdx, cl
    rdx = t159;

    // 0x140a1c0cb: mov ecx, esi
    rcx = t160;

    // 0x140a1c0cd: shr rdx, cl
    rdx = t161;

    // 0x140a1c0d0: and r9b, bl
    r9 = t162;

    // 0x140a1c0d3: xor rdx, r10
    rdx = t163;

    // 0x140a1c0d6: imul rdx, r14
    rdx = t164;

    // 0x140a1c0da: xor rdx, r11
    rdx = t165;

    // 0x140a1c0ec: sete sil
    rsi = t166;

    // 0x140a1c0f0: mov r14, rsi
    r14 = v14412;

    // 0x140a1c0fd: mov r10, r13
    r10 = v14045;

    // 0x140a1c100: xor r10, rsi
    r10 = t167;

    // 0x140a1c103: imul r10, rsi
    r10 = t168;

    // 0x140a1c107: mov rdx, r10
    rdx = v14427;

    // 0x140a1c10a: shr rdx, 0x3c
    rdx = t169;

    // 0x140a1c10e: mov rbx, r10
    rbx = v14427;

    // 0x140a1c113: shr rbx, cl
    rbx = t170;

    // 0x140a1c116: mov ecx, edx
    rcx = t171;

    // 0x140a1c118: shr rbx, cl
    rbx = t172;

    // 0x140a1c11b: movzx eax, r9b
    rax = t173;

    // 0x140a1c11f: and r14d, eax
    r14 = t174;

    // 0x140a1c126: xor rbx, r10
    rbx = t175;

    // 0x140a1c129: imul rbx, rsi
    rbx = t176;

    // 0x140a1c12d: xor rbx, r11
    rbx = t177;

    // 0x140a1c130: sub rbx, qword ptr [rbp - 0xa0]
    rbx = t178;

    // 0x140a1c137: sub rbx, r12
    rbx = t179;

    // 0x140a1c13a: sub rbx, r15
    rbx = v14510;

    // 0x140a1c13d: sub rbx, r8
    rbx = t180;

    // 0x140a1c14a: add rax, rbx
    rax = t181;

    // 0x140a1c161: imul rax, r14
    rax = t182;

    // 0x140a1c165: add rcx, rax
    rcx = t183;

    // 0x140a1c16c: mov eax, r13d
    rax = t184;

    // 0x140a1c16f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v11911;

    // 0x140a1c176: and eax, r11d
    rax = t185;

    // 0x140a1c179: add eax, eax
    rax = t186;

    // 0x140a1c17b: lea ecx, [r11 + r13]
    rcx = t187;

    // 0x140a1c17f: mov r10d, ecx
    r10 = t187;

    // 0x140a1c182: sub ecx, eax
    rcx = t188;

    // 0x140a1c184: mov rax, r11
    rax = v14596;

    // 0x140a1c187: shr rax, 0x1d
    rax = t189;

    // 0x140a1c18b: mov rdx, r13
    rdx = v14045;

    // 0x140a1c18e: shr rdx, 0x1d
    rdx = t190;

    // 0x140a1c192: and edx, eax
    rdx = t191;

    // 0x140a1c199: mov edi, r11d
    rdi = t192;

    // 0x140a1c19c: and edi, ebx
    rdi = t193;

    // 0x140a1c19e: and r10d, ebx
    r10 = t194;

    // 0x140a1c1a1: and ecx, ebx
    rcx = t195;

    // 0x140a1c1a3: mov r8, r13
    r8 = v14045;

    // 0x140a1c1a6: shr r8, 0x1e
    r8 = t196;

    // 0x140a1c1aa: mov r9, r11
    r9 = v14596;

    // 0x140a1c1ad: shr r9, 0x1e
    r9 = t197;

    // 0x140a1c1b1: lea eax, [r8 + r9]
    rax = t198;

    // 0x140a1c1b5: and r9d, ebx
    r9 = t199;

    // 0x140a1c1bd: seta sil
    rsi = t200;

    // 0x140a1c1c6: seta dil
    rdi = t201;

    // 0x140a1c1d4: mov r14, qword ptr [rbp - 0xd0]
    r14 = v12788;

    // 0x140a1c1db: mov r15, qword ptr [rbp - 0xc0]
    r15 = v12953;

    // 0x140a1c1e6: add eax, esi
    rax = t202;

    // 0x140a1c1e8: mov r10d, eax
    r10 = t202;

    // 0x140a1c1eb: and r10d, ebx
    r10 = t203;

    // 0x140a1c1ee: sub eax, edx
    rax = t204;

    // 0x140a1c1f0: sub eax, edi
    rax = t205;

    // 0x140a1c1f2: and ebx, eax
    rbx = t206;

    // 0x140a1c1f4: shl rax, 0x1e
    rax = t207;

    // 0x140a1c1f8: or rcx, rax
    rcx = t208;

    // 0x140a1c1fb: mov rax, r13
    rax = v14045;

    // 0x140a1c1fe: shr rax, 0x3b
    rax = t209;

    // 0x140a1c202: mov r12, r11
    r12 = v14596;

    // 0x140a1c205: shr r11, 0x3b
    r11 = t210;

    // 0x140a1c209: and eax, r11d
    rax = t211;

    // 0x140a1c20c: shr r12, 0x3c
    r12 = t212;

    // 0x140a1c210: shr r13, 0x3c
    r13 = t213;

    // 0x140a1c217: seta r9b
    r9 = t214;

    // 0x140a1c21b: add r8d, esi
    r8 = t215;

    // 0x140a1c225: sete r8b
    r8 = t216;

    // 0x140a1c229: and sil, r8b
    rsi = t217;

    // 0x140a1c22c: or sil, r9b
    rsi = t218;

    // 0x140a1c232: seta bl
    rbx = t219;

    // 0x140a1c235: add edx, edi
    rdx = t220;

    // 0x140a1c237: neg edx
    rdx = t221;

    // 0x140a1c23f: sete dl
    rdx = t222;

    // 0x140a1c242: and dil, dl
    rdi = t223;

    // 0x140a1c245: or dil, bl
    rdi = t224;

    // 0x140a1c248: add dil, al
    rdi = t225;

    // 0x140a1c24b: add r13b, r12b
    r13 = t226;

    // 0x140a1c24e: add r13b, sil
    r13 = t227;

    // 0x140a1c251: sub r13b, dil
    r13 = t228;

    // 0x140a1c25e: and rdx, rcx
    rdx = t229;

    // 0x140a1c261: movzx eax, r13b
    rax = t230;

    // 0x140a1c265: shl rax, 0x3c
    rax = t231;

    // 0x140a1c269: or rdx, rax
    rdx = t232;

    // 0x140a1c26c: mov r9, qword ptr [rbp - 0x48]
    r9 = v11833;

    // 0x140a1c270: sub r9, rdx
    r9 = t233;

    // 0x140a1c273: mov rcx, r9
    rcx = v15017;

    // 0x140a1c27b: add rdx, rcx
    rdx = v15008;

    // 0x140a1c288: mov r10, qword ptr [rbp - 0x50]
    r10 = v11252;

    // 0x140a1c28f: mov r12, qword ptr [rbp - 0x70]
    r12 = v11239;

    // 0x140a1c293: lea r8, [rbx + r12]
    r8 = t234;

    // 0x140a1c297: mov rax, r8
    rax = v15052;

    // 0x140a1c29a: sub rax, rdx
    rax = t235;

    // 0x140a1c2a7: add rax, rsi
    rax = t236;

    // 0x140a1c2aa: mov r13, qword ptr [rbp - 0xa8]
    r13 = v13373;

    // 0x140a1c2b1: imul rax, r13
    rax = v15066;

    // 0x140a1c2b5: add rcx, rax
    rcx = v15076;

    // 0x140a1c2b8: sub r9, rcx
    r9 = t237;

    // 0x140a1c2bb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11872;

    // 0x140a1c2bf: sub rcx, rdx
    rcx = t238;

    // 0x140a1c2c2: mov r14, qword ptr [rbp - 0x68]
    r14 = v12419;

    // 0x140a1c2c6: mov r11, r14
    r11 = v15106;

    // 0x140a1c2c9: sub r11, rdx
    r11 = t239;

    // 0x140a1c2cc: lea rdi, [rdx + rax]
    rdi = t240;

    // 0x140a1c2d0: sub rcx, rax
    rcx = t241;

    // 0x140a1c2d3: sub r11, rax
    r11 = t242;

    // 0x140a1c2d6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13393;

    // 0x140a1c2de: add rdi, rcx
    rdi = v15118;

    // 0x140a1c2e1: mov rax, r9
    rax = v15088;

    // 0x140a1c2e4: sub rax, rcx
    rax = v15150;

    // 0x140a1c2e7: sub r11, rcx
    r11 = v15128;

    // 0x140a1c2ea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13924;

    // 0x140a1c2ee: or rdx, qword ptr [rbp - 0x38]
    rdx = v13792;

    // 0x140a1c2f2: imul rax, rdx
    rax = v15152;

    // 0x140a1c2fa: add rdi, rax
    rdi = t243;

    // 0x140a1c2fd: sub r11, rax
    r11 = t244;

    // 0x140a1c300: mov r15, qword ptr [rbp - 0x18]
    r15 = v14466;

    // 0x140a1c304: or r15, qword ptr [rbp - 0x10]
    r15 = t245;

    // 0x140a1c308: imul r11, r15
    r11 = t246;

    // 0x140a1c30c: add r11, rdi
    r11 = t247;

    // 0x140a1c319: mov rcx, r10
    rcx = v15041;

    // 0x140a1c31f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v11846;

    // 0x140a1c326: sub rdi, r9
    rdi = t248;

    // 0x140a1c333: add rax, rdi
    rax = t249;

    // 0x140a1c336: imul rax, r13
    rax = v15252;

    // 0x140a1c33a: add r9, rax
    r9 = t250;

    // 0x140a1c33d: mov r10, r9
    r10 = v15264;

    // 0x140a1c34d: mov r9, r12
    r9 = v15050;

    // 0x140a1c350: sub r9, r10
    r9 = t251;

    // 0x140a1c353: add r9, rdi
    r9 = t252;

    // 0x140a1c356: mov rdi, r14
    rdi = v15106;

    // 0x140a1c359: sub rdi, r10
    rdi = t253;

    // 0x140a1c360: add r10, rdi
    r10 = v15272;

    // 0x140a1c363: add rax, rdi
    rax = v15260;

    // 0x140a1c366: sub r9, rdi
    r9 = v15293;

    // 0x140a1c369: neg rax
    rax = t254;

    // 0x140a1c36c: imul rax, rdx
    rax = v15339;

    // 0x140a1c370: add r10, rax
    r10 = t255;

    // 0x140a1c373: sub r9, rax
    r9 = t256;

    // 0x140a1c380: add rdi, r9
    rdi = t257;

    // 0x140a1c383: imul rdi, r15
    rdi = t258;

    // 0x140a1c387: add rdi, r10
    rdi = t259;

    // 0x140a1c38a: mov rax, qword ptr [rbp - 0x78]
    rax = v11872;

    // 0x140a1c38e: sub rax, r12
    rax = t260;

    // 0x140a1c391: sub rax, rbx
    rax = t261;

    // 0x140a1c394: mov r9, rax
    r9 = v15399;

    // 0x140a1c3a1: add rax, r9
    rax = t262;

    // 0x140a1c3b0: or r10, qword ptr [rbp - 0xf0]
    r10 = v11718;

    // 0x140a1c3b7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13924;

    // 0x140a1c3bb: or rbx, rsi
    rbx = v15136;

    // 0x140a1c3be: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13792;

    // 0x140a1c3c2: or r10, rcx
    r10 = v15446;

    // 0x140a1c3c5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14299;

    // 0x140a1c3cc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14466;

    // 0x140a1c3d0: or r10, rsi
    r10 = t263;

    // 0x140a1c3d3: or r10, rbx
    r10 = v15466;

    // 0x140a1c3d6: imul r10, rax
    r10 = t264;

    // 0x140a1c3e4: add r8, rax
    r8 = t265;

    // 0x140a1c3e7: add r8, r10
    r8 = t266;

    // 0x140a1c3ea: or rcx, rdx
    rcx = v15446;

    // 0x140a1c3ed: or rcx, rsi
    rcx = t267;

    // 0x140a1c3f0: or rcx, rbx
    rcx = v15509;

    // 0x140a1c3f3: mov rax, rcx
    rax = v15516;

    // 0x140a1c3f6: or rax, r13
    rax = t268;

    // 0x140a1c403: imul rsi, rax
    rsi = t269;

    // 0x140a1c411: add rax, rsi
    rax = t270;

    // 0x140a1c414: mov r10, qword ptr [rbp - 0x88]
    r10 = v11353;

    // 0x140a1c41b: imul rax, r10
    rax = t271;

    // 0x140a1c41f: mov rsi, r12
    rsi = v15050;

    // 0x140a1c422: mov r12, qword ptr [rbp - 0xf8]
    r12 = v11950;

    // 0x140a1c429: sub rsi, r12
    rsi = t272;

    // 0x140a1c432: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13900;

    // 0x140a1c440: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11235;

    // 0x140a1c447: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14574;

    // 0x140a1c464: setne al
    rax = t273;

    // 0x140a1c467: or al, bl
    rax = t273;

    // 0x140a1c469: and al, r9b
    rax = t274;

    // 0x140a1c46f: or rax, r15
    rax = v15210;

    // 0x140a1c472: imul rax, rsi
    rax = t275;

    // 0x140a1c476: add rax, r12
    rax = t276;

    // 0x140a1c480: mov r9, qword ptr [rbp - 0x28]
    r9 = v13349;

    // 0x140a1c484: mov rax, r9
    rax = v15691;

    // 0x140a1c487: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11924;

    // 0x140a1c49d: add rsi, rdx
    rsi = v15695;

    // 0x140a1c4a0: mov r8, r10
    r8 = v15548;

    // 0x140a1c4a3: sub r8, rdx
    r8 = t277;

    // 0x140a1c4b4: add r8, rdi
    r8 = v15717;

    // 0x140a1c4b7: imul r8, r13
    r8 = v15731;

    // 0x140a1c4bb: add rsi, r8
    rsi = t278;

    // 0x140a1c4be: sub rdi, r8
    rdi = t279;

    // 0x140a1c4c1: imul rdi, rcx
    rdi = t280;

    // 0x140a1c4c5: add rdi, rsi
    rdi = t281;

    // 0x140a1c4e7: mov rax, r9
    rax = v15691;

    // 0x140a1c4fc: mov r10, qword ptr [rbp - 0x108]
    r10 = v11937;

    // 0x140a1c503: mov r11, qword ptr [rbp - 0x68]
    r11 = v12419;

    // 0x140a1c507: sub r10, r11
    r10 = v15805;

    // 0x140a1c50e: add r11, rax
    r11 = v15817;

    // 0x140a1c511: sub rdi, r11
    rdi = v15784;

    // 0x140a1c521: imul r9, r13
    r9 = v15839;

    // 0x140a1c525: add rax, r9
    rax = v15847;

    // 0x140a1c528: sub r10, rax
    r10 = t282;

    // 0x140a1c52b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v12180;

    // 0x140a1c532: sub rdi, r11
    rdi = v15867;

    // 0x140a1c535: sub rdi, r9
    rdi = t283;

    // 0x140a1c538: mov rbx, qword ptr [rbp - 0x40]
    rbx = v13393;

    // 0x140a1c540: sub r10, rdi
    r10 = v15859;

    // 0x140a1c543: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15170;

    // 0x140a1c547: imul r10, rcx
    r10 = v15891;

    // 0x140a1c54b: mov rax, qword ptr [rbp - 0x58]
    rax = v11859;

    // 0x140a1c54f: sub rax, r11
    rax = v15905;

    // 0x140a1c555: sub rax, rdi
    rax = v15915;

    // 0x140a1c558: sub rax, r10
    rax = t284;

    // 0x140a1c55b: imul rax, r15
    rax = t285;

    // 0x140a1c55f: add r9, r11
    r9 = v15847;

    // 0x140a1c562: add r9, rdi
    r9 = v15943;

    // 0x140a1c565: add r9, r10
    r9 = t286;

    // 0x140a1c568: add r9, rax
    r9 = t287;

    // 0x140a1c598: add rax, r8
    rax = v16015;

    // 0x140a1c59b: imul rax, r13
    rax = v16017;

    // 0x140a1c5b3: sub r8, rdx
    r8 = v16029;

    // 0x140a1c5c3: imul rdi, rcx
    rdi = v16061;

    // 0x140a1c5d7: imul rcx, qword ptr [rbp - 0x10]
    rcx = v16083;

    // 0x140a1c5ec: imul r9, qword ptr [rbp - 0x18]
    r9 = t288;

    // 0x140a1c5f1: add rsi, qword ptr [rbp - 0x90]
    rsi = v11898;

    // 0x140a1c5fb: add rsi, rdx
    rsi = v16125;

    // 0x140a1c604: add rsi, r9
    rsi = t289;

    // 0x140a1c611: add rax, rsi
    rax = t290;

    // 0x140a1c614: add rax, qword ptr [rbp - 0x20]
    rax = t291;

    // 0x140a1c618: mov r12, r14
    r12 = v15584;

    // 0x140a1c622: pop rbp
    rbp = v10467;

    // 0x1404344e1: mov rsp, r12
    rsp = v16183;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15221;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15381;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10476;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10482;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15494;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10245;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10479;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10485;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10253;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15672;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10259;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10833;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15763;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15967;

    // 0x14038d2f8: pop rax
    rax = v16243;

    // 0x14038d313: pop rax
    rax = v16511;

    // 0x14038d3d5: pop rbx
    rbx = v16261;

    // 0x14038d3d6: pop rax
    rax = v16558;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v16620;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v16936;

    // 0x14038efcd: mov rsp, r12
    rsp = v16903;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;
    zmm0 = t300;
    zmm0 = t301;

    // 0x14038f004: mov r12, rsp
    r12 = v16976;

    // 0x141407120: mov rbp, rsp
    rbp = v17970;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v16211;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v16217;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v16223;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v16231;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v16241;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v16633;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v16263;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v16267;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t302;

    // 0x1414071a0: cmove rax, rcx
    rax = t303;

    // 0x1414071b2: sete dl
    rdx = t304;

    // 0x1414071bc: or bl, dl
    rbx = t305;

    // 0x1414071c8: xor r8, r15
    r8 = t306;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t307;

    // 0x1414071df: cmovne rcx, rax
    rcx = t308;

    // 0x1414071f2: cmovne rax, rdx
    rax = t309;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t310;

    // 0x141407201: mov rdi, r10
    rdi = v18005;

    // 0x141407204: cmove r14, r10
    r14 = t311;

    // 0x14140720b: cmove r13, r8
    r13 = t312;

    // 0x141407212: cmovne r10, r11
    r10 = t313;

    // 0x141407220: mov rcx, rax
    rcx = v18207;

    // 0x141407228: cmovne r8, rdi
    r8 = t314;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t315;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t316;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t317;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t318;

    // 0x141407250: cmovne rbx, rdi
    rbx = t319;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v18180;

    // 0x1414072b0: pop rbp
    rbp = v16253;

    // 0x14040cf83: mov rsp, r12
    rsp = v17951;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v18255;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v18233;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v18235;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v18237;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v18239;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v18174;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v16245;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v16247;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v16253;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v18205;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v18209;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v18213;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v18441;

    // 0x14014ff7b: mov rax, rcx
    rax = v18435;

    // 0x14014ff88: mov r10, rsi
    r10 = v18569;

    // 0x14014ff8b: imul r10, r8
    r10 = t320;

    // 0x14014ff8f: mov rbx, r10
    rbx = v18577;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t321;

    // 0x14014ff96: mov rcx, r10
    rcx = v18577;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t322;

    // 0x14014ff9d: shr rbx, cl
    rbx = t323;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v18491;

    // 0x14014ffa3: xor rbx, r10
    rbx = t324;

    // 0x14014ffa6: imul rbx, r8
    rbx = t325;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t326;

    // 0x14014ffad: shl rax, 0x30
    rax = t327;

    // 0x14014ffb1: or rax, r9
    rax = t328;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t329;

    // 0x14014ffc9: neg rcx
    rcx = t330;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t331;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t332;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t333;

    // 0x14014fff8: imul rdx, rbx
    rdx = t334;

    // 0x140150003: sub r9, rdx
    r9 = t335;

    // 0x140150006: mov rdx, rax
    rdx = v18633;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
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
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14047a55f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14205cb1b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14205cb1f: mov word ptr [r12 + 0x198], 0x9595
    *(uint16_t*)0x7fff001fefd8 = 0x9595;

    // 0x14205cb34: mov qword ptr [r12 + 0x19a], rdx
    *(uint64_t*)0x7fff001fefda = v2734;

    // 0x14205cb46: mov qword ptr [r12 + 0x1a2], rdx
    *(uint64_t*)0x7fff001fefe2 = v2747;

    // 0x14205cb5b: mov qword ptr [r12 + 0x1aa], rdx
    *(uint64_t*)0x7fff001fefea = v2762;

    // 0x1409c1c5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409c1c6b: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2823;

    // 0x1409c1c77: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t420;
    *(uint8_t*)0x7fff001fed56 = t421;
    *(uint8_t*)0x7fff001fed55 = t422;
    *(uint8_t*)0x7fff001fed54 = t423;
    *(uint8_t*)0x7fff001fed53 = t424;
    *(uint8_t*)0x7fff001fed52 = t425;
    *(uint8_t*)0x7fff001fed51 = t426;
    *(uint64_t*)0x7fff001fed50 = v2836;

    // 0x1409c1ca7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1764d9c44f4be904;

    // 0x1409c1cb1: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2879;

    // 0x1409c1cc1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9738d6a0ad355456;

    // 0x1409c1cc8: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2911;

    // 0x1409c1cd6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9738d6a0ad355455;

    // 0x1409c1d22: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x77;
    *(uint8_t*)0x7fff001fecfe = 0x13;
    *(uint8_t*)0x7fff001fecfd = 0xa5;
    *(uint8_t*)0x7fff001fecfc = 0xfe;
    *(uint8_t*)0x7fff001fecfb = 0x98;
    *(uint8_t*)0x7fff001fecfa = 0x26;
    *(uint8_t*)0x7fff001fecf9 = 0x53;
    *(uint64_t*)0x7fff001fecf8 = v3003;

    // 0x1409c1d2e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t427;
    *(uint8_t*)0x7fff001fed0e = t428;
    *(uint8_t*)0x7fff001fed0d = t429;
    *(uint8_t*)0x7fff001fed0c = t430;
    *(uint8_t*)0x7fff001fed0b = t431;
    *(uint8_t*)0x7fff001fed0a = t432;
    *(uint8_t*)0x7fff001fed09 = t433;
    *(uint64_t*)0x7fff001fed08 = v3018;

    // 0x1409c1d3d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3031;

    // 0x1409c1d49: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3044;

    // 0x1409c1d58: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t434;
    *(uint8_t*)0x7fff001fed06 = t435;
    *(uint8_t*)0x7fff001fed05 = t436;
    *(uint8_t*)0x7fff001fed04 = t437;
    *(uint8_t*)0x7fff001fed03 = t438;
    *(uint8_t*)0x7fff001fed02 = t439;
    *(uint8_t*)0x7fff001fed01 = t440;
    *(uint64_t*)0x7fff001fed00 = v3057;

    // 0x1409c1d67: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3070;

    // 0x1409c1d76: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t441;
    *(uint8_t*)0x7fff001fecf6 = t442;
    *(uint8_t*)0x7fff001fecf5 = t443;
    *(uint8_t*)0x7fff001fecf4 = t444;
    *(uint8_t*)0x7fff001fecf3 = t445;
    *(uint8_t*)0x7fff001fecf2 = t446;
    *(uint8_t*)0x7fff001fecf1 = t447;
    *(uint64_t*)0x7fff001fecf0 = v3083;

    // 0x1409c1d86: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3096;

    // 0x1409c1d95: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3109;

    // 0x1409c1dde: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3177;

    // 0x1409c1e4e: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x1409c1e5a: mov dword ptr [rbp - 0x34], esi
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1409c1e71: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t448;
    *(uint8_t*)0x7fff001fed4e = t449;
    *(uint8_t*)0x7fff001fed4d = t450;
    *(uint8_t*)0x7fff001fed4c = t451;
    *(uint8_t*)0x7fff001fed4b = t452;
    *(uint8_t*)0x7fff001fed4a = t453;
    *(uint8_t*)0x7fff001fed49 = t454;
    *(uint64_t*)0x7fff001fed48 = v2849;

    // 0x1409c1e8f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2851;

    // 0x1409c1e9c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
    *(uint64_t*)0x7fff001fee20 = v3428;

    // 0x1409c1eb4: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1409c1ef2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t462;
    *(uint8_t*)0x7fff001fee1e = t463;
    *(uint8_t*)0x7fff001fee1d = t464;
    *(uint8_t*)0x7fff001fee1c = t465;
    *(uint8_t*)0x7fff001fee1b = t466;
    *(uint8_t*)0x7fff001fee1a = t467;
    *(uint8_t*)0x7fff001fee19 = t468;
    *(uint64_t*)0x7fff001fee18 = v3538;

    // 0x1409c1f66: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3676;

    // 0x1409c1fee: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3829;

    // 0x1409c20e4: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4114;

    // 0x1409c2108: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c210f: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2126: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2137: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2171: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4375;

    // 0x1409c2185: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4407;

    // 0x1409c2198: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c21a5: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1409c21b6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c21c5: mov dword ptr [rcx + r15], ebx
    *(uint32_t*)0x7fff001fed98 = 0x6ba09cdc;

    // 0x1409c224d: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4539;

    // 0x1409c2288: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4654;

    // 0x1409c22db: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdbee22483776f936;

    // 0x1409c22e1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4841;

    // 0x1409c235b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t469;
    *(uint8_t*)0x7fff001feda6 = t470;
    *(uint8_t*)0x7fff001feda5 = t471;
    *(uint8_t*)0x7fff001feda4 = t472;
    *(uint8_t*)0x7fff001feda3 = t473;
    *(uint8_t*)0x7fff001feda2 = t474;
    *(uint8_t*)0x7fff001feda1 = t475;
    *(uint64_t*)0x7fff001feda0 = v4965;

    // 0x1409c2379: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fed98 = v4940;

    // 0x1409c23de: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2402: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c240c: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2434: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fed98 = v5270;

    // 0x1409c24a5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t476;
    *(uint8_t*)0x7fff001fedee = t477;
    *(uint8_t*)0x7fff001feded = t478;
    *(uint8_t*)0x7fff001fedec = t479;
    *(uint8_t*)0x7fff001fedeb = t480;
    *(uint8_t*)0x7fff001fedea = t481;
    *(uint8_t*)0x7fff001fede9 = t482;
    *(uint64_t*)0x7fff001fede8 = v5388;

    // 0x1409c24d7: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5450;

    // 0x1409c24e6: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v5477;

    // 0x1409c251b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t483;
    *(uint8_t*)0x7fff001fedb6 = t484;
    *(uint8_t*)0x7fff001fedb5 = t485;
    *(uint8_t*)0x7fff001fedb4 = t486;
    *(uint8_t*)0x7fff001fedb3 = t487;
    *(uint8_t*)0x7fff001fedb2 = t488;
    *(uint8_t*)0x7fff001fedb1 = t489;
    *(uint64_t*)0x7fff001fedb0 = v5533;

    // 0x1409c2542: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t490;
    *(uint8_t*)0x7fff001fee1e = t491;
    *(uint8_t*)0x7fff001fee1d = t492;
    *(uint8_t*)0x7fff001fee1c = t493;
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint64_t*)0x7fff001fee18 = v5579;

    // 0x1409c2581: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v5656;

    // 0x1409c2595: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t504;
    *(uint8_t*)0x7fff001fee26 = t505;
    *(uint8_t*)0x7fff001fee25 = t506;
    *(uint8_t*)0x7fff001fee24 = t507;
    *(uint8_t*)0x7fff001fee23 = t508;
    *(uint8_t*)0x7fff001fee22 = t509;
    *(uint8_t*)0x7fff001fee21 = t510;
    *(uint64_t*)0x7fff001fee20 = v5681;

    // 0x1409c25d7: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5766;

    // 0x1409c2678: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v5926;

    // 0x1409c274c: add qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t511;
    *(uint8_t*)0x7fff001fedb6 = t512;
    *(uint8_t*)0x7fff001fedb5 = t513;
    *(uint8_t*)0x7fff001fedb4 = t514;
    *(uint8_t*)0x7fff001fedb3 = t515;
    *(uint8_t*)0x7fff001fedb2 = t516;
    *(uint8_t*)0x7fff001fedb1 = t517;
    *(uint64_t*)0x7fff001fedb0 = t60;

    // 0x1409c2758: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t518;
    *(uint8_t*)0x7fff001fee1e = t519;
    *(uint8_t*)0x7fff001fee1d = t520;
    *(uint8_t*)0x7fff001fee1c = t521;
    *(uint8_t*)0x7fff001fee1b = t522;
    *(uint8_t*)0x7fff001fee1a = t523;
    *(uint8_t*)0x7fff001fee19 = t524;
    *(uint64_t*)0x7fff001fee18 = v6195;

    // 0x1409c275c: add qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = t61;

    // 0x1409c2768: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v6229;

    // 0x1409c2770: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v6244;

    // 0x1409c2781: cmp r13, rax
    *(bytes<0>*)<sym> = 0x38440dc79c228020;

    // 0x1409c2795: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6287;

    // 0x1409c279e: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6302;

    // 0x1409c27be: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1409c27d4: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c27e1: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c27f8: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2835: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c284d: mov qword ptr [r14 + r13], rcx
    *(uint64_t*)0x7fff001fed98 = v6564;

    // 0x1409c285e: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c286b: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2887: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c288d: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c2a9b: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v7325;

    // 0x1409c2aa9: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7340;

    // 0x1409c2abb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7360;

    // 0x1409c2ad3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7393;

    // 0x1409c2ae3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7410;

    // 0x1409c2b32: mov qword ptr [r9 + rcx], rsi
    *(uint64_t*)0x7fff001ff008 = v7481;

    // 0x1409c2b4a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b299d0e28b5c436;

    // 0x1409c2b57: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7528;

    // 0x1409c2bc3: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v7651;

    // 0x1409c2bd2: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v7680;

    // 0x1409c2bed: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v7713;

    // 0x1409c2d20: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8048;

    // 0x1409c2d3c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8078;

    // 0x1409c2d6f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v8152;

    // 0x1409c2e61: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v8439;

    // 0x1409c2eb6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1a51398a58f01129;

    // 0x1409c2ec7: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8552;

    // 0x1409c2f5b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8752;

    // 0x1409c3023: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8956;

    // 0x1409c3044: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v9007;

    // 0x1409c3069: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v9058;

    // 0x1409c30a8: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v9117;

    // 0x1409c30c1: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9144;

    // 0x1409c30d9: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v9177;

    // 0x1409c3120: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v9258;

    // 0x1409c312b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9273;

    // 0x1409c3164: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9361;

    // 0x1409c3168: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v9351;

    // 0x1409c31e3: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v9538;

    // 0x1409c31e8: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v9502;

    // 0x1409c325f: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9718;

    // 0x1409c327b: and edx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1409c32e4: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v9886;

    // 0x1409c331c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefd9 = t573;
    *(uint64_t*)0x7fff001fefd8 = v9947;

    // 0x1409c3372: mov dword ptr [r12 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x403ebada;

    // 0x1409c3388: mov dword ptr [r12 + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x1409c3394: mov dword ptr [r12 + 0x1a8], esi
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x14019c480: push r15
    *(uint8_t*)0x7fff001feff7 = t574;
    *(uint8_t*)0x7fff001feff6 = t575;
    *(uint8_t*)0x7fff001feff5 = t576;
    *(uint8_t*)0x7fff001feff4 = t577;
    *(uint8_t*)0x7fff001feff3 = t578;
    *(uint8_t*)0x7fff001feff2 = t579;
    *(uint8_t*)0x7fff001feff1 = t580;
    *(uint64_t*)0x7fff001feff0 = v10251;

    // 0x14019c482: push r14
    *(uint8_t*)0x7fff001fefef = t581;
    *(uint8_t*)0x7fff001fefee = t582;
    *(uint8_t*)0x7fff001fefed = t583;
    *(uint8_t*)0x7fff001fefec = t584;
    *(uint8_t*)0x7fff001fefeb = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v10227;

    // 0x14019c484: push r13
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe1 = t592;
    *(uint64_t*)0x7fff001fefe0 = v10249;

    // 0x14019c486: push r12
    *(uint64_t*)0x7fff001fefd8 = v10225;

    // 0x14019c488: push rsi
    *(uint8_t*)0x7fff001fefd7 = t593;
    *(uint8_t*)0x7fff001fefd6 = t594;
    *(uint8_t*)0x7fff001fefd5 = t595;
    *(uint8_t*)0x7fff001fefd4 = t596;
    *(uint8_t*)0x7fff001fefd3 = t597;
    *(uint8_t*)0x7fff001fefd2 = t598;
    *(uint8_t*)0x7fff001fefd1 = t599;
    *(uint64_t*)0x7fff001fefd0 = v10235;

    // 0x14019c489: push rdi
    *(uint8_t*)0x7fff001fefcf = t600;
    *(uint8_t*)0x7fff001fefce = t601;
    *(uint8_t*)0x7fff001fefcd = t602;
    *(uint8_t*)0x7fff001fefcc = t603;
    *(uint8_t*)0x7fff001fefcb = t604;
    *(uint8_t*)0x7fff001fefca = t605;
    *(uint8_t*)0x7fff001fefc9 = t606;
    *(uint64_t*)0x7fff001fefc8 = v10267;

    // 0x14019c48a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t607;
    *(uint8_t*)0x7fff001fefc6 = t608;
    *(uint8_t*)0x7fff001fefc5 = t609;
    *(uint8_t*)0x7fff001fefc4 = t610;
    *(uint8_t*)0x7fff001fefc3 = t611;
    *(uint8_t*)0x7fff001fefc2 = t612;
    *(uint8_t*)0x7fff001fefc1 = t613;
    *(uint64_t*)0x7fff001fefc0 = v10257;

    // 0x14019c48b: push rbx
    *(uint8_t*)0x7fff001fefbf = t614;
    *(uint8_t*)0x7fff001fefbe = t615;
    *(uint8_t*)0x7fff001fefbd = t616;
    *(uint8_t*)0x7fff001fefbc = t617;
    *(uint8_t*)0x7fff001fefbb = t618;
    *(uint8_t*)0x7fff001fefba = t619;
    *(uint8_t*)0x7fff001fefb9 = t620;
    *(uint64_t*)0x7fff001fefb8 = v10265;

    // 0x14019c4bf: test rdi, rdi
    *(bytes<0>*)<sym> = v10399;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v10434;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t628;
    *(uint8_t*)0x7fff001fee76 = t629;
    *(uint8_t*)0x7fff001fee75 = t630;
    *(uint8_t*)0x7fff001fee74 = t631;
    *(uint8_t*)0x7fff001fee73 = t632;
    *(uint8_t*)0x7fff001fee72 = t633;
    *(uint8_t*)0x7fff001fee71 = t634;
    *(uint64_t*)0x7fff001fee70 = v10221;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v10476;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t635;
    *(uint8_t*)0x7fff001fee96 = t636;
    *(uint8_t*)0x7fff001fee95 = t637;
    *(uint8_t*)0x7fff001fee94 = t638;
    *(uint8_t*)0x7fff001fee93 = t639;
    *(uint8_t*)0x7fff001fee92 = t640;
    *(uint8_t*)0x7fff001fee91 = t641;
    *(uint64_t*)0x7fff001fee90 = v10482;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t642;
    *(uint8_t*)0x7fff001feece = t643;
    *(uint8_t*)0x7fff001feecd = t644;
    *(uint8_t*)0x7fff001feecc = t645;
    *(uint8_t*)0x7fff001feecb = t646;
    *(uint8_t*)0x7fff001feeca = t647;
    *(uint8_t*)0x7fff001feec9 = t648;
    *(uint64_t*)0x7fff001feec8 = v10473;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10415;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v10697;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v10711;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v10745;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v10758;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t649;
    *(uint8_t*)0x7fff001fee26 = t650;
    *(uint8_t*)0x7fff001fee25 = t651;
    *(uint8_t*)0x7fff001fee24 = t652;
    *(uint8_t*)0x7fff001fee23 = t653;
    *(uint8_t*)0x7fff001fee22 = t654;
    *(uint8_t*)0x7fff001fee21 = t655;
    *(uint64_t*)0x7fff001fee20 = v10464;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v10820;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t656;
    *(uint8_t*)0x7fff001fef2e = t657;
    *(uint8_t*)0x7fff001fef2d = t658;
    *(uint8_t*)0x7fff001fef2c = t659;
    *(uint8_t*)0x7fff001fef2b = t660;
    *(uint8_t*)0x7fff001fef2a = t661;
    *(uint8_t*)0x7fff001fef29 = t662;
    *(uint64_t*)0x7fff001fef28 = v10245;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v10836;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t663;
    *(uint8_t*)0x7fff001fef3e = t664;
    *(uint8_t*)0x7fff001fef3d = t665;
    *(uint8_t*)0x7fff001fef3c = t666;
    *(uint8_t*)0x7fff001fef3b = t667;
    *(uint8_t*)0x7fff001fef3a = t668;
    *(uint8_t*)0x7fff001fef39 = t669;
    *(uint64_t*)0x7fff001fef38 = v10479;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t670;
    *(uint8_t*)0x7fff001fef46 = t671;
    *(uint8_t*)0x7fff001fef45 = t672;
    *(uint8_t*)0x7fff001fef44 = t673;
    *(uint8_t*)0x7fff001fef43 = t674;
    *(uint8_t*)0x7fff001fef42 = t675;
    *(uint8_t*)0x7fff001fef41 = t676;
    *(uint64_t*)0x7fff001fef40 = v10485;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v10253;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t677;
    *(uint8_t*)0x7fff001fef66 = t678;
    *(uint8_t*)0x7fff001fef65 = t679;
    *(uint8_t*)0x7fff001fef64 = t680;
    *(uint8_t*)0x7fff001fef63 = t681;
    *(uint8_t*)0x7fff001fef62 = t682;
    *(uint8_t*)0x7fff001fef61 = t683;
    *(uint64_t*)0x7fff001fef60 = v10467;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v10259;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t684;
    *(uint8_t*)0x7fff001fef96 = t685;
    *(uint8_t*)0x7fff001fef95 = t686;
    *(uint8_t*)0x7fff001fef94 = t687;
    *(uint8_t*)0x7fff001fef93 = t688;
    *(uint8_t*)0x7fff001fef92 = t689;
    *(uint8_t*)0x7fff001fef91 = t690;
    *(uint64_t*)0x7fff001fef90 = v10833;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t691;
    *(uint8_t*)0x7fff001fef9e = t692;
    *(uint8_t*)0x7fff001fef9d = t693;
    *(uint8_t*)0x7fff001fef9c = t694;
    *(uint8_t*)0x7fff001fef9b = t695;
    *(uint8_t*)0x7fff001fef9a = t696;
    *(uint8_t*)0x7fff001fef99 = t697;
    *(uint64_t*)0x7fff001fef98 = v10470;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v10441;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404727cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11107;

    // 0x1415a0378: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11140;

    // 0x1415a0386: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11159;

    // 0x1415a039b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11174;

    // 0x140a1b666: push rbp
    *(uint8_t*)0x7fff001fee37 = t677;
    *(uint8_t*)0x7fff001fee36 = t678;
    *(uint8_t*)0x7fff001fee35 = t679;
    *(uint8_t*)0x7fff001fee34 = t680;
    *(uint8_t*)0x7fff001fee33 = t681;
    *(uint8_t*)0x7fff001fee32 = t682;
    *(uint8_t*)0x7fff001fee31 = t683;
    *(uint64_t*)0x7fff001fee30 = v10467;

    // 0x140a1b684: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t705;
    *(uint8_t*)0x7fff001fedc6 = t706;
    *(uint8_t*)0x7fff001fedc5 = t707;
    *(uint8_t*)0x7fff001fedc4 = t708;
    *(uint8_t*)0x7fff001fedc3 = t709;
    *(uint8_t*)0x7fff001fedc2 = t710;
    *(uint8_t*)0x7fff001fedc1 = t711;
    *(uint64_t*)0x7fff001fedc0 = v11239;

    // 0x140a1b73b: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v11353;

    // 0x140a1b779: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v11347;

    // 0x140a1b7cf: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf3a27d56cfb1df74;

    // 0x140a1b7f1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x681085e45d231029;

    // 0x140a1b804: cmp r12, rax
    *(bytes<0>*)<sym> = 0x681085e45d23102a;

    // 0x140a1b816: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc21920f99c7c4756;

    // 0x140a1b81c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11688;

    // 0x140a1b82c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc21920f99c7c4755;

    // 0x140a1b835: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11718;

    // 0x140a1b859: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v11669;

    // 0x140a1b867: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v11235;

    // 0x140a1b872: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11820;

    // 0x140a1b87a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t712;
    *(uint8_t*)0x7fff001fedee = t713;
    *(uint8_t*)0x7fff001feded = t714;
    *(uint8_t*)0x7fff001fedec = t715;
    *(uint8_t*)0x7fff001fedeb = t716;
    *(uint8_t*)0x7fff001fedea = t717;
    *(uint8_t*)0x7fff001fede9 = t718;
    *(uint64_t*)0x7fff001fede8 = v11833;

    // 0x140a1b882: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t719;
    *(uint8_t*)0x7fff001fed4e = t720;
    *(uint8_t*)0x7fff001fed4d = t721;
    *(uint8_t*)0x7fff001fed4c = t722;
    *(uint8_t*)0x7fff001fed4b = t723;
    *(uint8_t*)0x7fff001fed4a = t724;
    *(uint8_t*)0x7fff001fed49 = t725;
    *(uint64_t*)0x7fff001fed48 = v11846;

    // 0x140a1b88d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11859;

    // 0x140a1b898: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t726;
    *(uint8_t*)0x7fff001fedbe = t727;
    *(uint8_t*)0x7fff001fedbd = t728;
    *(uint8_t*)0x7fff001fedbc = t729;
    *(uint8_t*)0x7fff001fedbb = t730;
    *(uint8_t*)0x7fff001fedba = t731;
    *(uint8_t*)0x7fff001fedb9 = t732;
    *(uint64_t*)0x7fff001fedb8 = v11872;

    // 0x140a1b8a3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11885;

    // 0x140a1b8ae: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v11898;

    // 0x140a1b8bc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t733;
    *(uint8_t*)0x7fff001fed56 = t734;
    *(uint8_t*)0x7fff001fed55 = t735;
    *(uint8_t*)0x7fff001fed54 = t736;
    *(uint8_t*)0x7fff001fed53 = t737;
    *(uint8_t*)0x7fff001fed52 = t738;
    *(uint8_t*)0x7fff001fed51 = t739;
    *(uint64_t*)0x7fff001fed50 = v11911;

    // 0x140a1b8ca: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t740;
    *(uint8_t*)0x7fff001fedd6 = t741;
    *(uint8_t*)0x7fff001fedd5 = t742;
    *(uint8_t*)0x7fff001fedd4 = t743;
    *(uint8_t*)0x7fff001fedd3 = t744;
    *(uint8_t*)0x7fff001fedd2 = t745;
    *(uint8_t*)0x7fff001fedd1 = t746;
    *(uint64_t*)0x7fff001fedd0 = v11924;

    // 0x140a1b8d5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t747;
    *(uint8_t*)0x7fff001fed2e = t748;
    *(uint8_t*)0x7fff001fed2d = t749;
    *(uint8_t*)0x7fff001fed2c = t750;
    *(uint8_t*)0x7fff001fed2b = t751;
    *(uint8_t*)0x7fff001fed2a = t752;
    *(uint8_t*)0x7fff001fed29 = t753;
    *(uint64_t*)0x7fff001fed28 = v11937;

    // 0x140a1b8e3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x37;
    *(uint8_t*)0x7fff001fed3e = 0xda;
    *(uint8_t*)0x7fff001fed3d = 0xba;
    *(uint8_t*)0x7fff001fed3c = 0x4e;
    *(uint8_t*)0x7fff001fed3b = 0x4a;
    *(uint8_t*)0x7fff001fed3a = 0x48;
    *(uint8_t*)0x7fff001fed39 = 0x5f;
    *(uint64_t*)0x7fff001fed38 = v11950;

    // 0x140a1b8f4: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001fed27 = t726;
    *(uint8_t*)0x7fff001fed26 = t727;
    *(uint8_t*)0x7fff001fed25 = t728;
    *(uint8_t*)0x7fff001fed24 = t729;
    *(uint8_t*)0x7fff001fed23 = t730;
    *(uint8_t*)0x7fff001fed22 = t731;
    *(uint8_t*)0x7fff001fed21 = t732;
    *(uint64_t*)0x7fff001fed20 = v11872;

    // 0x140a1b922: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v11636;

    // 0x140a1b997: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2211441d454b8366;

    // 0x140a1b99e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v12167;

    // 0x140a1b9a6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t754;
    *(uint8_t*)0x7fff001fed36 = t755;
    *(uint8_t*)0x7fff001fed35 = t756;
    *(uint8_t*)0x7fff001fed34 = t757;
    *(uint8_t*)0x7fff001fed33 = t758;
    *(uint8_t*)0x7fff001fed32 = t759;
    *(uint8_t*)0x7fff001fed31 = t760;
    *(uint64_t*)0x7fff001fed30 = v12180;

    // 0x140a1bae7: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v12419;

    // 0x140a1bb1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ab56d17bcb5db8f;

    // 0x140a1bb9e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0xe;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0xa8;
    *(uint8_t*)0x7fff001fed62 = 0x66;
    *(uint8_t*)0x7fff001fed61 = 0xaa;
    *(uint64_t*)0x7fff001fed60 = v12788;

    // 0x140a1bc39: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0x8d;
    *(uint64_t*)0x7fff001fed70 = v12953;

    // 0x140a1bca6: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x99;
    *(uint8_t*)0x7fff001fed5e = 0xec;
    *(uint8_t*)0x7fff001fed5d = 0x20;
    *(uint8_t*)0x7fff001fed5c = 0x2c;
    *(uint8_t*)0x7fff001fed5b = 0xb8;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0x88;
    *(uint64_t*)0x7fff001fed58 = v13077;

    // 0x140a1bd92: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13349;

    // 0x140a1bda2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13373;

    // 0x140a1bdac: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v13393;

    // 0x140a1bece: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v11252;

    // 0x140a1bef7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13792;

    // 0x140a1bf02: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xc3;
    *(uint8_t*)0x7fff001fed7e = 0x1e;
    *(uint8_t*)0x7fff001fed7d = 0xfe;
    *(uint8_t*)0x7fff001fed7c = 0xb7;
    *(uint8_t*)0x7fff001fed7b = 0xbf;
    *(uint8_t*)0x7fff001fed7a = 0x9f;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v13809;

    // 0x140a1bf4f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x5c;
    *(uint8_t*)0x7fff001fed86 = 0x5a;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0x28;
    *(uint8_t*)0x7fff001fed83 = 0x29;
    *(uint8_t*)0x7fff001fed82 = 0x64;
    *(uint8_t*)0x7fff001fed81 = 0x24;
    *(uint64_t*)0x7fff001fed80 = v13900;

    // 0x140a1bf67: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v13924;

    // 0x140a1bfa0: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v13782;

    // 0x140a1bfe8: mov ecx, edx
    *(bytes<0>*)<sym> = t761;

    // 0x140a1c013: mov ecx, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x140a1c04a: mov ecx, edx
    *(bytes<0>*)<sym> = t763;

    // 0x140a1c099: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v14299;

    // 0x140a1c0cb: mov ecx, esi
    *(bytes<0>*)<sym> = t764;

    // 0x140a1c0e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x140a1c116: mov ecx, edx
    *(bytes<0>*)<sym> = t766;

    // 0x140a1c11b: movzx eax, r9b
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x140a1c11f: and r14d, eax
    *(bytes<0>*)<sym> = t769;

    // 0x140a1c122: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t770;
    *(uint8_t*)0x7fff001fee1e = t771;
    *(uint8_t*)0x7fff001fee1d = t772;
    *(uint8_t*)0x7fff001fee1c = t773;
    *(uint8_t*)0x7fff001fee1b = t774;
    *(uint8_t*)0x7fff001fee1a = t775;
    *(uint8_t*)0x7fff001fee19 = t776;
    *(uint64_t*)0x7fff001fee18 = v14466;

    // 0x140a1c168: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t777;
    *(uint8_t*)0x7fff001fee16 = t778;
    *(uint8_t*)0x7fff001fee15 = t779;
    *(uint8_t*)0x7fff001fee14 = t780;
    *(uint8_t*)0x7fff001fee13 = t781;
    *(uint8_t*)0x7fff001fee12 = t782;
    *(uint8_t*)0x7fff001fee11 = t783;
    *(uint64_t*)0x7fff001fee10 = v14574;

    // 0x140a1c16c: mov eax, r13d
    *(bytes<0>*)<sym> = t784;

    // 0x140a1c176: and eax, r11d
    *(bytes<0>*)<sym> = t785;

    // 0x140a1c179: add eax, eax
    *(bytes<0>*)<sym> = t786;

    // 0x140a1c17b: lea ecx, [r11 + r13]
    *(bytes<0>*)<sym> = t787;

    // 0x140a1c182: sub ecx, eax
    *(bytes<0>*)<sym> = t788;

    // 0x140a1c192: and edx, eax
    *(bytes<0>*)<sym> = t789;

    // 0x140a1c199: mov edi, r11d
    *(bytes<0>*)<sym> = t790;

    // 0x140a1c19c: and edi, ebx
    *(bytes<0>*)<sym> = t791;

    // 0x140a1c19e: and r10d, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x140a1c1a1: and ecx, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x140a1c1b1: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t794;

    // 0x140a1c1b5: and r9d, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x140a1c1ba: cmp edi, r10d
    *(bytes<0>*)<sym> = t796;

    // 0x140a1c1c3: cmp ecx, r10d
    *(bytes<0>*)<sym> = t797;

    // 0x140a1c1e2: mov qword ptr [r10 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v14751;

    // 0x140a1c1e6: add eax, esi
    *(bytes<0>*)<sym> = t798;

    // 0x140a1c1eb: and r10d, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x140a1c1ee: sub eax, edx
    *(bytes<0>*)<sym> = t800;

    // 0x140a1c1f0: sub eax, edi
    *(bytes<0>*)<sym> = t801;

    // 0x140a1c1f2: and ebx, eax
    *(bytes<0>*)<sym> = t802;

    // 0x140a1c209: and eax, r11d
    *(bytes<0>*)<sym> = t803;

    // 0x140a1c214: cmp r9d, r10d
    *(bytes<0>*)<sym> = t804;

    // 0x140a1c21b: add r8d, esi
    *(bytes<0>*)<sym> = t805;

    // 0x140a1c21e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t806;

    // 0x140a1c22f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t807;

    // 0x140a1c235: add edx, edi
    *(bytes<0>*)<sym> = t808;

    // 0x140a1c237: neg edx
    *(bytes<0>*)<sym> = t809;

    // 0x140a1c239: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t810;

    // 0x140a1c261: movzx eax, r13b
    *(bytes<0>*)<sym> = t811;
    *(bytes<0>*)<sym> = t812;

    // 0x140a1c2f6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15170;

    // 0x140a1c44b: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t813;
    *(uint8_t*)0x7fff001fee46 = t814;
    *(uint8_t*)0x7fff001fee45 = t815;
    *(uint8_t*)0x7fff001fee44 = t816;
    *(uint8_t*)0x7fff001fee43 = t817;
    *(uint8_t*)0x7fff001fee42 = t818;
    *(uint8_t*)0x7fff001fee41 = t819;
    *(uint64_t*)0x7fff001fee40 = v15586;

    // 0x140a1c44e: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t820;
    *(uint8_t*)0x7fff001fee4e = t821;
    *(uint8_t*)0x7fff001fee4d = t822;
    *(uint8_t*)0x7fff001fee4c = t823;
    *(uint8_t*)0x7fff001fee4b = t824;
    *(uint8_t*)0x7fff001fee4a = t825;
    *(uint8_t*)0x7fff001fee49 = t826;
    *(uint64_t*)0x7fff001fee48 = v15221;

    // 0x140a1c452: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t827;
    *(uint8_t*)0x7fff001fee76 = t828;
    *(uint8_t*)0x7fff001fee75 = t829;
    *(uint8_t*)0x7fff001fee74 = t830;
    *(uint8_t*)0x7fff001fee73 = t831;
    *(uint8_t*)0x7fff001fee72 = t832;
    *(uint8_t*)0x7fff001fee71 = t833;
    *(uint64_t*)0x7fff001fee70 = v15381;

    // 0x140a1c456: mov qword ptr [r14 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t834;
    *(uint8_t*)0x7fff001feece = t835;
    *(uint8_t*)0x7fff001feecd = t836;
    *(uint8_t*)0x7fff001feecc = t837;
    *(uint8_t*)0x7fff001feecb = t838;
    *(uint8_t*)0x7fff001feeca = t839;
    *(uint8_t*)0x7fff001feec9 = t840;
    *(uint64_t*)0x7fff001feec8 = v15494;

    // 0x140a1c45d: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t841;
    *(uint8_t*)0x7fff001fef36 = t842;
    *(uint8_t*)0x7fff001fef35 = t843;
    *(uint8_t*)0x7fff001fef34 = t844;
    *(uint8_t*)0x7fff001fef33 = t845;
    *(uint8_t*)0x7fff001fef32 = t846;
    *(uint8_t*)0x7fff001fef31 = t847;
    *(uint64_t*)0x7fff001fef30 = v15550;

    // 0x140a1c479: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t848;
    *(uint8_t*)0x7fff001fef66 = t849;
    *(uint8_t*)0x7fff001fef65 = t850;
    *(uint8_t*)0x7fff001fef64 = t851;
    *(uint8_t*)0x7fff001fef63 = t852;
    *(uint8_t*)0x7fff001fef62 = t853;
    *(uint8_t*)0x7fff001fef61 = t854;
    *(uint64_t*)0x7fff001fef60 = v15672;

    // 0x140a1c4c8: mov qword ptr [r14 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t855;
    *(uint8_t*)0x7fff001fef9e = t856;
    *(uint8_t*)0x7fff001fef9d = t857;
    *(uint8_t*)0x7fff001fef9c = t858;
    *(uint8_t*)0x7fff001fef9b = t859;
    *(uint8_t*)0x7fff001fef9a = t860;
    *(uint8_t*)0x7fff001fef99 = t861;
    *(uint64_t*)0x7fff001fef98 = v15763;

    // 0x140a1c56b: mov qword ptr [r14 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t862;
    *(uint8_t*)0x7fff001fefb6 = t863;
    *(uint8_t*)0x7fff001fefb5 = t864;
    *(uint8_t*)0x7fff001fefb4 = t865;
    *(uint8_t*)0x7fff001fefb3 = t866;
    *(uint8_t*)0x7fff001fefb2 = t867;
    *(uint8_t*)0x7fff001fefb1 = t868;
    *(uint64_t*)0x7fff001fefb0 = v15967;

    // 0x140a1c587: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15996;

    // 0x1404344f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1404344f5;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t869;
    *(uint8_t*)0x7fff001fee3e = t870;
    *(uint8_t*)0x7fff001fee3d = t871;
    *(uint8_t*)0x7fff001fee3c = t872;
    *(uint8_t*)0x7fff001fee3b = t873;
    *(uint8_t*)0x7fff001fee3a = t874;
    *(uint8_t*)0x7fff001fee39 = t875;
    *(uint64_t*)0x7fff001fee38 = v16211;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t876;
    *(uint8_t*)0x7fff001fee66 = t877;
    *(uint8_t*)0x7fff001fee65 = t878;
    *(uint8_t*)0x7fff001fee64 = t879;
    *(uint8_t*)0x7fff001fee63 = t880;
    *(uint8_t*)0x7fff001fee62 = t881;
    *(uint8_t*)0x7fff001fee61 = t882;
    *(uint64_t*)0x7fff001fee60 = v16217;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v16221;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t883;
    *(uint8_t*)0x7fff001fee86 = t884;
    *(uint8_t*)0x7fff001fee85 = t885;
    *(uint8_t*)0x7fff001fee84 = t886;
    *(uint8_t*)0x7fff001fee83 = t887;
    *(uint8_t*)0x7fff001fee82 = t888;
    *(uint8_t*)0x7fff001fee81 = t889;
    *(uint64_t*)0x7fff001fee80 = v16223;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t890;
    *(uint8_t*)0x7fff001feebe = t891;
    *(uint8_t*)0x7fff001feebd = t892;
    *(uint8_t*)0x7fff001feebc = t893;
    *(uint8_t*)0x7fff001feebb = t894;
    *(uint8_t*)0x7fff001feeba = t895;
    *(uint8_t*)0x7fff001feeb9 = t896;
    *(uint64_t*)0x7fff001feeb8 = v16231;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t897;
    *(uint8_t*)0x7fff001fee2e = t898;
    *(uint8_t*)0x7fff001fee2d = t899;
    *(uint8_t*)0x7fff001fee2c = t900;
    *(uint8_t*)0x7fff001fee2b = t901;
    *(uint8_t*)0x7fff001fee2a = t902;
    *(uint8_t*)0x7fff001fee29 = t903;
    *(uint64_t*)0x7fff001fee28 = v16243;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v16497;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t904;
    *(uint8_t*)0x7fff001fee2e = t905;
    *(uint8_t*)0x7fff001fee2d = t906;
    *(uint8_t*)0x7fff001fee2c = t907;
    *(uint8_t*)0x7fff001fee2b = t908;
    *(uint8_t*)0x7fff001fee2a = t909;
    *(uint8_t*)0x7fff001fee29 = t910;
    *(uint64_t*)0x7fff001fee28 = v16511;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v16545;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t911;
    *(uint8_t*)0x7fff001fee26 = t912;
    *(uint8_t*)0x7fff001fee25 = t913;
    *(uint8_t*)0x7fff001fee24 = t914;
    *(uint8_t*)0x7fff001fee23 = t915;
    *(uint8_t*)0x7fff001fee22 = t916;
    *(uint8_t*)0x7fff001fee21 = t917;
    *(uint64_t*)0x7fff001fee20 = v16558;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t918;
    *(uint8_t*)0x7fff001fee1e = t919;
    *(uint8_t*)0x7fff001fee1d = t920;
    *(uint8_t*)0x7fff001fee1c = t921;
    *(uint8_t*)0x7fff001fee1b = t922;
    *(uint8_t*)0x7fff001fee1a = t923;
    *(uint8_t*)0x7fff001fee19 = t924;
    *(uint64_t*)0x7fff001fee18 = v16261;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v16620;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t925;
    *(uint8_t*)0x7fff001fef1e = t926;
    *(uint8_t*)0x7fff001fef1d = t927;
    *(uint8_t*)0x7fff001fef1c = t928;
    *(uint8_t*)0x7fff001fef1b = t929;
    *(uint8_t*)0x7fff001fef1a = t930;
    *(uint8_t*)0x7fff001fef19 = t931;
    *(uint64_t*)0x7fff001fef18 = v16241;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t932;
    *(uint8_t*)0x7fff001fef26 = t933;
    *(uint8_t*)0x7fff001fef25 = t934;
    *(uint8_t*)0x7fff001fef24 = t935;
    *(uint8_t*)0x7fff001fef23 = t936;
    *(uint8_t*)0x7fff001fef22 = t937;
    *(uint8_t*)0x7fff001fef21 = t938;
    *(uint64_t*)0x7fff001fef20 = v16636;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t939;
    *(uint8_t*)0x7fff001fef2e = t940;
    *(uint8_t*)0x7fff001fef2d = t941;
    *(uint8_t*)0x7fff001fef2c = t942;
    *(uint8_t*)0x7fff001fef2b = t943;
    *(uint8_t*)0x7fff001fef2a = t944;
    *(uint8_t*)0x7fff001fef29 = t945;
    *(uint64_t*)0x7fff001fef28 = v16245;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t946;
    *(uint8_t*)0x7fff001fef36 = t947;
    *(uint8_t*)0x7fff001fef35 = t948;
    *(uint8_t*)0x7fff001fef34 = t949;
    *(uint8_t*)0x7fff001fef33 = t950;
    *(uint8_t*)0x7fff001fef32 = t951;
    *(uint8_t*)0x7fff001fef31 = t952;
    *(uint64_t*)0x7fff001fef30 = v16247;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v16249;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t953;
    *(uint8_t*)0x7fff001fef56 = t954;
    *(uint8_t*)0x7fff001fef55 = t955;
    *(uint8_t*)0x7fff001fef54 = t956;
    *(uint8_t*)0x7fff001fef53 = t957;
    *(uint8_t*)0x7fff001fef52 = t958;
    *(uint8_t*)0x7fff001fef51 = t959;
    *(uint64_t*)0x7fff001fef50 = v16253;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v16255;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t960;
    *(uint8_t*)0x7fff001fef86 = t961;
    *(uint8_t*)0x7fff001fef85 = t962;
    *(uint8_t*)0x7fff001fef84 = t963;
    *(uint8_t*)0x7fff001fef83 = t964;
    *(uint8_t*)0x7fff001fef82 = t965;
    *(uint8_t*)0x7fff001fef81 = t966;
    *(uint64_t*)0x7fff001fef80 = v16633;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t967;
    *(uint8_t*)0x7fff001fef8e = t968;
    *(uint8_t*)0x7fff001fef8d = t969;
    *(uint8_t*)0x7fff001fef8c = t970;
    *(uint8_t*)0x7fff001fef8b = t971;
    *(uint8_t*)0x7fff001fef8a = t972;
    *(uint8_t*)0x7fff001fef89 = t973;
    *(uint64_t*)0x7fff001fef88 = v16263;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t974;
    *(uint8_t*)0x7fff001fefa6 = t975;
    *(uint8_t*)0x7fff001fefa5 = t976;
    *(uint8_t*)0x7fff001fefa4 = t977;
    *(uint8_t*)0x7fff001fefa3 = t978;
    *(uint8_t*)0x7fff001fefa2 = t979;
    *(uint8_t*)0x7fff001fefa1 = t980;
    *(uint64_t*)0x7fff001fefa0 = v16267;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v16936;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v16958;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t981;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v16324;
    *(uint8_t*)0x7fff001fedde = v16325;
    *(uint8_t*)0x7fff001feddd = v16326;
    *(uint8_t*)0x7fff001feddc = v16327;
    *(uint8_t*)0x7fff001feddb = v16328;
    *(uint8_t*)0x7fff001fedda = v16329;
    *(uint8_t*)0x7fff001fedd9 = v16330;
    *(uint8_t*)0x7fff001fedd7 = v16305;
    *(uint8_t*)0x7fff001fedd6 = v16306;
    *(uint8_t*)0x7fff001fedd5 = v16307;
    *(uint8_t*)0x7fff001fedd4 = v16308;
    *(uint8_t*)0x7fff001fedd3 = v16309;
    *(uint8_t*)0x7fff001fedd2 = v16310;
    *(uint8_t*)0x7fff001fedd1 = v16311;
    *(uint128_t*)0x7fff001fedd0 = v16991;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t982;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v16354;
    *(uint8_t*)0x7fff001fedfe = v16355;
    *(uint8_t*)0x7fff001fedfd = v16356;
    *(uint8_t*)0x7fff001fedfc = v16357;
    *(uint8_t*)0x7fff001fedfb = v16358;
    *(uint8_t*)0x7fff001fedfa = v16359;
    *(uint8_t*)0x7fff001fedf9 = v16360;
    *(uint8_t*)0x7fff001fedf7 = v16335;
    *(uint8_t*)0x7fff001fedf6 = v16336;
    *(uint8_t*)0x7fff001fedf5 = v16337;
    *(uint8_t*)0x7fff001fedf4 = v16338;
    *(uint8_t*)0x7fff001fedf3 = v16339;
    *(uint8_t*)0x7fff001fedf2 = v16340;
    *(uint8_t*)0x7fff001fedf1 = v16341;
    *(uint128_t*)0x7fff001fedf0 = v17068;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t983;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v16395;
    *(uint8_t*)0x7fff001fee1e = v16396;
    *(uint8_t*)0x7fff001fee1d = v16397;
    *(uint8_t*)0x7fff001fee1c = v16398;
    *(uint8_t*)0x7fff001fee1b = v16399;
    *(uint8_t*)0x7fff001fee1a = v16400;
    *(uint8_t*)0x7fff001fee19 = v16401;
    *(uint8_t*)0x7fff001fee17 = v16384;
    *(uint8_t*)0x7fff001fee16 = v16385;
    *(uint8_t*)0x7fff001fee15 = v16386;
    *(uint8_t*)0x7fff001fee14 = v16387;
    *(uint8_t*)0x7fff001fee13 = v16388;
    *(uint8_t*)0x7fff001fee12 = v16389;
    *(uint8_t*)0x7fff001fee11 = v16390;
    *(uint128_t*)0x7fff001fee10 = v17145;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t984;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v16501;
    *(uint8_t*)0x7fff001fee5e = v16502;
    *(uint8_t*)0x7fff001fee5d = v16503;
    *(uint8_t*)0x7fff001fee5c = v16504;
    *(uint8_t*)0x7fff001fee5b = v16505;
    *(uint8_t*)0x7fff001fee5a = v16506;
    *(uint8_t*)0x7fff001fee59 = v16507;
    *(uint8_t*)0x7fff001fee58 = v16508;
    *(uint8_t*)0x7fff001fee57 = v16463;
    *(uint8_t*)0x7fff001fee56 = v16464;
    *(uint8_t*)0x7fff001fee55 = v16465;
    *(uint8_t*)0x7fff001fee54 = v16466;
    *(uint8_t*)0x7fff001fee53 = v16467;
    *(uint8_t*)0x7fff001fee52 = v16468;
    *(uint8_t*)0x7fff001fee51 = v16469;
    *(uint128_t*)0x7fff001fee50 = v17298;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t985;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v16691;
    *(uint8_t*)0x7fff001feebe = v16692;
    *(uint8_t*)0x7fff001feebd = v16693;
    *(uint8_t*)0x7fff001feebc = v16694;
    *(uint8_t*)0x7fff001feebb = v16695;
    *(uint8_t*)0x7fff001feeba = v16696;
    *(uint8_t*)0x7fff001feeb9 = v16697;
    *(uint8_t*)0x7fff001feeb7 = v16680;
    *(uint8_t*)0x7fff001feeb6 = v16681;
    *(uint8_t*)0x7fff001feeb5 = v16682;
    *(uint8_t*)0x7fff001feeb4 = v16683;
    *(uint8_t*)0x7fff001feeb3 = v16684;
    *(uint8_t*)0x7fff001feeb2 = v16685;
    *(uint8_t*)0x7fff001feeb1 = v16686;
    *(uint128_t*)0x7fff001feeb0 = v17527;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t986;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v16713;
    *(uint8_t*)0x7fff001feece = v16714;
    *(uint8_t*)0x7fff001feecd = v16715;
    *(uint8_t*)0x7fff001feecc = v16716;
    *(uint8_t*)0x7fff001feecb = v16717;
    *(uint8_t*)0x7fff001feeca = v16718;
    *(uint8_t*)0x7fff001feec9 = v16719;
    *(uint8_t*)0x7fff001feec7 = v16702;
    *(uint8_t*)0x7fff001feec6 = v16703;
    *(uint8_t*)0x7fff001feec5 = v16704;
    *(uint8_t*)0x7fff001feec4 = v16705;
    *(uint8_t*)0x7fff001feec3 = v16706;
    *(uint8_t*)0x7fff001feec2 = v16707;
    *(uint8_t*)0x7fff001feec1 = v16708;
    *(uint128_t*)0x7fff001feec0 = v17566;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t987;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v16754;
    *(uint8_t*)0x7fff001feeee = v16755;
    *(uint8_t*)0x7fff001feeed = v16756;
    *(uint8_t*)0x7fff001feeec = v16757;
    *(uint8_t*)0x7fff001feeeb = v16758;
    *(uint8_t*)0x7fff001feeea = v16759;
    *(uint8_t*)0x7fff001feee9 = v16760;
    *(uint8_t*)0x7fff001feee7 = v16735;
    *(uint8_t*)0x7fff001feee6 = v16736;
    *(uint8_t*)0x7fff001feee5 = v16737;
    *(uint8_t*)0x7fff001feee4 = v16738;
    *(uint8_t*)0x7fff001feee3 = v16739;
    *(uint8_t*)0x7fff001feee2 = v16740;
    *(uint8_t*)0x7fff001feee1 = v16741;
    *(uint128_t*)0x7fff001feee0 = v17643;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t988;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v16814;
    *(uint8_t*)0x7fff001fef1e = v16815;
    *(uint8_t*)0x7fff001fef1d = v16816;
    *(uint8_t*)0x7fff001fef1c = v16817;
    *(uint8_t*)0x7fff001fef1b = v16818;
    *(uint8_t*)0x7fff001fef1a = v16819;
    *(uint8_t*)0x7fff001fef19 = v16820;
    *(uint8_t*)0x7fff001fef17 = v16795;
    *(uint8_t*)0x7fff001fef16 = v16796;
    *(uint8_t*)0x7fff001fef15 = v16797;
    *(uint8_t*)0x7fff001fef14 = v16798;
    *(uint8_t*)0x7fff001fef13 = v16799;
    *(uint8_t*)0x7fff001fef12 = v16800;
    *(uint8_t*)0x7fff001fef11 = v16801;
    *(uint128_t*)0x7fff001fef10 = v17758;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t989;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v16844;
    *(uint8_t*)0x7fff001fef2e = v16845;
    *(uint8_t*)0x7fff001fef2d = v16846;
    *(uint8_t*)0x7fff001fef2c = v16847;
    *(uint8_t*)0x7fff001fef2b = v16848;
    *(uint8_t*)0x7fff001fef2a = v16849;
    *(uint8_t*)0x7fff001fef29 = v16850;
    *(uint8_t*)0x7fff001fef27 = v16825;
    *(uint8_t*)0x7fff001fef26 = v16826;
    *(uint8_t*)0x7fff001fef25 = v16827;
    *(uint8_t*)0x7fff001fef24 = v16828;
    *(uint8_t*)0x7fff001fef23 = v16829;
    *(uint8_t*)0x7fff001fef22 = v16830;
    *(uint8_t*)0x7fff001fef21 = v16831;
    *(uint128_t*)0x7fff001fef20 = v17797;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t990;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v16855;
    *(uint8_t*)0x7fff001fef3e = v16856;
    *(uint8_t*)0x7fff001fef3d = v16857;
    *(uint8_t*)0x7fff001fef3c = v16858;
    *(uint8_t*)0x7fff001fef3b = v16859;
    *(uint8_t*)0x7fff001fef3a = v16860;
    *(uint8_t*)0x7fff001fef39 = v16861;
    *(uint8_t*)0x7fff001fef37 = v16836;
    *(uint8_t*)0x7fff001fef36 = v16837;
    *(uint8_t*)0x7fff001fef35 = v16838;
    *(uint8_t*)0x7fff001fef34 = v16839;
    *(uint8_t*)0x7fff001fef33 = v16840;
    *(uint8_t*)0x7fff001fef32 = v16841;
    *(uint8_t*)0x7fff001fef31 = v16842;
    *(uint128_t*)0x7fff001fef30 = v17836;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t953;
    *(uint8_t*)0x7fff001fedc6 = t954;
    *(uint8_t*)0x7fff001fedc5 = t955;
    *(uint8_t*)0x7fff001fedc4 = t956;
    *(uint8_t*)0x7fff001fedc3 = t957;
    *(uint8_t*)0x7fff001fedc2 = t958;
    *(uint8_t*)0x7fff001fedc1 = t959;
    *(uint64_t*)0x7fff001fedc0 = v16253;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t991;
    *(uint8_t*)0x7fff001fedae = t992;
    *(uint8_t*)0x7fff001fedad = t993;
    *(uint8_t*)0x7fff001fedac = t994;
    *(uint8_t*)0x7fff001fedab = t995;
    *(uint8_t*)0x7fff001fedaa = t996;
    *(uint8_t*)0x7fff001feda9 = t997;
    *(uint64_t*)0x7fff001feda8 = v17992;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t998;
    *(uint8_t*)0x7fff001feda6 = t999;
    *(uint8_t*)0x7fff001feda5 = t1000;
    *(uint8_t*)0x7fff001feda4 = t1001;
    *(uint8_t*)0x7fff001feda3 = t1002;
    *(uint8_t*)0x7fff001feda2 = t1003;
    *(uint8_t*)0x7fff001feda1 = t1004;
    *(uint64_t*)0x7fff001feda0 = v18007;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t1005;
    *(uint8_t*)0x7fff001fed9e = t1006;
    *(uint8_t*)0x7fff001fed9d = t1007;
    *(uint8_t*)0x7fff001fed9c = t1008;
    *(uint8_t*)0x7fff001fed9b = t1009;
    *(uint8_t*)0x7fff001fed9a = t1010;
    *(uint8_t*)0x7fff001fed99 = t1011;
    *(uint64_t*)0x7fff001fed98 = v18020;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t1012;
    *(uint8_t*)0x7fff001fed96 = t1013;
    *(uint8_t*)0x7fff001fed95 = t1014;
    *(uint8_t*)0x7fff001fed94 = t1015;
    *(uint8_t*)0x7fff001fed93 = t1016;
    *(uint8_t*)0x7fff001fed92 = t1017;
    *(uint8_t*)0x7fff001fed91 = t1018;
    *(uint64_t*)0x7fff001fed90 = v18037;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t998;
    *(uint8_t*)0x7fff001feff6 = t999;
    *(uint8_t*)0x7fff001feff5 = t1000;
    *(uint8_t*)0x7fff001feff4 = t1001;
    *(uint8_t*)0x7fff001feff3 = t1002;
    *(uint8_t*)0x7fff001feff2 = t1003;
    *(uint8_t*)0x7fff001feff1 = t1004;
    *(uint64_t*)0x7fff001feff0 = v18007;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t1005;
    *(uint8_t*)0x7fff001fefee = t1006;
    *(uint8_t*)0x7fff001fefed = t1007;
    *(uint8_t*)0x7fff001fefec = t1008;
    *(uint8_t*)0x7fff001fefeb = t1009;
    *(uint8_t*)0x7fff001fefe9 = t1011;
    *(uint64_t*)0x7fff001fefe8 = v18020;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t1019;
    *(uint8_t*)0x7fff001fefe6 = t1020;
    *(uint8_t*)0x7fff001fefe5 = t1021;
    *(uint8_t*)0x7fff001fefe4 = t1022;
    *(uint8_t*)0x7fff001fefe3 = t1023;
    *(uint8_t*)0x7fff001fefe1 = t1024;
    *(uint64_t*)0x7fff001fefe0 = v18052;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t1025;
    *(uint8_t*)0x7fff001fefde = t1026;
    *(uint8_t*)0x7fff001fefdd = t1027;
    *(uint8_t*)0x7fff001fefdc = t1028;
    *(uint8_t*)0x7fff001fefdb = t1029;
    *(uint8_t*)0x7fff001fefd9 = t1030;
    *(uint64_t*)0x7fff001fefd8 = v18050;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v18054;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v18124;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t1031;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t1032;
    *(uint8_t*)0x7fff001fedb6 = t1033;
    *(uint8_t*)0x7fff001fedb5 = t1034;
    *(uint8_t*)0x7fff001fedb4 = t1035;
    *(uint8_t*)0x7fff001fedb3 = t1036;
    *(uint8_t*)0x7fff001fedb2 = t1037;
    *(uint8_t*)0x7fff001fedb1 = t1038;
    *(uint64_t*)0x7fff001fedb0 = v18180;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t1031;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t1031;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t1031;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v18270;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t1039;
    *(uint8_t*)0x7fff001fedd6 = t1040;
    *(uint8_t*)0x7fff001fedd5 = t1041;
    *(uint8_t*)0x7fff001fedd4 = t1042;
    *(uint8_t*)0x7fff001fedd3 = t1043;
    *(uint8_t*)0x7fff001fedd2 = t1044;
    *(uint8_t*)0x7fff001fedd1 = t1045;
    *(uint64_t*)0x7fff001fedd0 = v18255;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t1046;
    *(uint8_t*)0x7fff001fedfe = t1047;
    *(uint8_t*)0x7fff001fedfd = t1048;
    *(uint8_t*)0x7fff001fedfc = t1049;
    *(uint8_t*)0x7fff001fedfb = t1050;
    *(uint8_t*)0x7fff001fedfa = t1051;
    *(uint8_t*)0x7fff001fedf9 = t1052;
    *(uint64_t*)0x7fff001fedf8 = v18233;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t1053;
    *(uint8_t*)0x7fff001fee1e = t1054;
    *(uint8_t*)0x7fff001fee1d = t1055;
    *(uint8_t*)0x7fff001fee1c = t1056;
    *(uint8_t*)0x7fff001fee1b = t1057;
    *(uint8_t*)0x7fff001fee1a = t1058;
    *(uint8_t*)0x7fff001fee19 = t1059;
    *(uint64_t*)0x7fff001fee18 = v18235;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t1060;
    *(uint8_t*)0x7fff001fee56 = t1061;
    *(uint8_t*)0x7fff001fee55 = t1062;
    *(uint8_t*)0x7fff001fee54 = t1063;
    *(uint8_t*)0x7fff001fee53 = t1064;
    *(uint8_t*)0x7fff001fee52 = t1065;
    *(uint8_t*)0x7fff001fee51 = t1066;
    *(uint64_t*)0x7fff001fee50 = v18237;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v18333;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t1067;
    *(uint8_t*)0x7fff001feeb6 = t1068;
    *(uint8_t*)0x7fff001feeb5 = t1069;
    *(uint8_t*)0x7fff001feeb4 = t1070;
    *(uint8_t*)0x7fff001feeb3 = t1071;
    *(uint8_t*)0x7fff001feeb2 = t1072;
    *(uint8_t*)0x7fff001feeb1 = t1073;
    *(uint64_t*)0x7fff001feeb0 = v18239;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t1074;
    *(uint8_t*)0x7fff001feebe = t1075;
    *(uint8_t*)0x7fff001feebd = t1076;
    *(uint8_t*)0x7fff001feebc = t1077;
    *(uint8_t*)0x7fff001feebb = t1078;
    *(uint8_t*)0x7fff001feeba = t1079;
    *(uint8_t*)0x7fff001feeb9 = t1080;
    *(uint64_t*)0x7fff001feeb8 = v18174;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t1081;
    *(uint8_t*)0x7fff001fef1e = t1082;
    *(uint8_t*)0x7fff001fef1d = t1083;
    *(uint8_t*)0x7fff001fef1c = t1084;
    *(uint8_t*)0x7fff001fef1b = t1085;
    *(uint8_t*)0x7fff001fef1a = t1086;
    *(uint8_t*)0x7fff001fef19 = t1087;
    *(uint64_t*)0x7fff001fef18 = v18205;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t1088;
    *(uint8_t*)0x7fff001fef26 = t1089;
    *(uint8_t*)0x7fff001fef25 = t1090;
    *(uint8_t*)0x7fff001fef24 = t1091;
    *(uint8_t*)0x7fff001fef23 = t1092;
    *(uint8_t*)0x7fff001fef22 = t1093;
    *(uint8_t*)0x7fff001fef21 = t1094;
    *(uint64_t*)0x7fff001fef20 = v18209;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t1095;
    *(uint8_t*)0x7fff001fef3e = t1096;
    *(uint8_t*)0x7fff001fef3d = t1097;
    *(uint8_t*)0x7fff001fef3c = t1098;
    *(uint8_t*)0x7fff001fef3b = t1099;
    *(uint8_t*)0x7fff001fef3a = t1100;
    *(uint8_t*)0x7fff001fef39 = t1101;
    *(uint64_t*)0x7fff001fef38 = v18213;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t1102;
    *(uint8_t*)0x7fff001fef86 = t1103;
    *(uint8_t*)0x7fff001fef85 = t1104;
    *(uint8_t*)0x7fff001fef84 = t1105;
    *(uint8_t*)0x7fff001fef83 = t1106;
    *(uint8_t*)0x7fff001fef82 = t1107;
    *(uint8_t*)0x7fff001fef81 = t1108;
    *(uint64_t*)0x7fff001fef80 = v18447;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t1109;
    *(uint8_t*)0x7fff001fef7e = t1110;
    *(uint8_t*)0x7fff001fef7d = t1111;
    *(uint8_t*)0x7fff001fef7c = t1112;
    *(uint8_t*)0x7fff001fef7b = t1113;
    *(uint8_t*)0x7fff001fef7a = t1114;
    *(uint8_t*)0x7fff001fef79 = t1115;
    *(uint64_t*)0x7fff001fef78 = v18455;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t1116;
    *(uint8_t*)0x7fff001fef76 = t1117;
    *(uint8_t*)0x7fff001fef75 = t1118;
    *(uint8_t*)0x7fff001fef74 = t1119;
    *(uint8_t*)0x7fff001fef73 = t1120;
    *(uint8_t*)0x7fff001fef72 = t1121;
    *(uint8_t*)0x7fff001fef71 = t1122;
    *(uint64_t*)0x7fff001fef70 = v18487;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t1123;
    *(uint8_t*)0x7fff001fef6e = t1124;
    *(uint8_t*)0x7fff001fef6d = t1125;
    *(uint8_t*)0x7fff001fef6c = t1126;
    *(uint8_t*)0x7fff001fef6b = t1127;
    *(uint8_t*)0x7fff001fef6a = t1128;
    *(uint8_t*)0x7fff001fef69 = t1129;
    *(uint64_t*)0x7fff001fef68 = v18485;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xa58138fe62a09ee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;
```
