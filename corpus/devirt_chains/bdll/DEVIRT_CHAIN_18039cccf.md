# Devirtualized pseudocode — chain bdll_18039cccf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039cccf` |
| seed | `0x9005643dc313270` |
| insns_emulated | `4986` |
| expected_insns | `2524` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfaec201857d36231` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2358 |
| raw mem_writes | 6863 |
| stmts after lifting | 4651 |
| constant-only writes before fold | 2726 |
| constant-only writes after fold  | 2726 |
| byte-stores coalesced | 220 |
| stmts killed by DCE | 2055 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xfaec201857d35007
   rcx = 0x0
   rdx = 0x0
   r12 = 0xd062a75f0ddc3f1d
   r13 = 0x882d4389278cc242
   rsp = 0x7fff001feef8
   rip = 0xfaec201857d36233
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v8619 ^ v8615)
    t3 = (v8621 * v8615)
    t4 = (v8632 >> 0x3c)
    t5 = (v8641 >> 0x20)
    t6 = (v8643 >> (zext<64>(extract<7:0>(v8634)) & 0x3f))
    t7 = (v8650 ^ v8628)
    t8 = (v8667 * v8615)
    t9 = (v8680 ^ v8678)
   t10 = (v8682 * v8678)
   t11 = (v8693 >> 0x3c)
   t12 = (v8702 >> 0x20)
   t13 = (v8704 >> (zext<64>(extract<7:0>(v8695)) & 0x3f))
   t14 = (v8711 ^ v8689)
   t15 = (v8718 * v8678)
   t16 = (v8725 ^ v8674)
   t17 = (v8738 ^ v8736)
   t18 = (v8740 * v8736)
   t19 = (v8751 >> 0x3c)
   t20 = (v8760 >> 0x20)
   t21 = (v8762 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
   t22 = (v8776 ^ v8729)
   t23 = (v8769 ^ v8747)
   t24 = (v8785 * v8736)
   t25 = (v8792 ^ v8674)
   t26 = (v8803 ^ v8796)
   t27 = (v8805 | v8778)
   t28 = concat(0x972755, ((v8865 == 1) ? 0x1 : 0x0))
   t29 = (v8871 ^ v8869)
   t30 = (v8873 * v8869)
   t31 = (v8884 >> 0x3c)
   t32 = (v8893 >> 0x20)
   t33 = (v8895 >> (zext<64>(extract<7:0>(v8886)) & 0x3f))
   t34 = (v8902 ^ v8880)
   t35 = (v8909 * v8869)
   t36 = (v8916 ^ v8674)
   t37 = concat(0x0, ((v8942 == 1) ? 0x1 : 0x0))
   t38 = (v8961 ^ v8959)
   t39 = (v8963 * v8959)
   t40 = (v8974 >> 0x3c)
   t41 = (v8983 >> 0x20)
   t42 = (v8985 >> (zext<64>(extract<7:0>(v8976)) & 0x3f))
   t43 = (v8992 ^ v8970)
   t44 = (v8999 * v8959)
   t45 = (v9006 ^ v8674)
   t46 = (v9062 + v9054)
   t47 = (v9136 - v9143)
   t48 = (v9153 + v9145)
   t49 = (v9175 - v9167)
   t50 = (v10867 + v10865)
   t51 = (v11064 & v11062)
   t52 = (0x60 + v11060)
   t53 = (v11073 & v11062)
   t54 = (v11082 >> 0x24)
   t55 = zext<?>(v11112)
   t56 = (v11113 << 0x24)
   t57 = (v11123 | v11075)
   t58 = (v11243 - v11130)
   t59 = (v11257 ^ v11255)
   t60 = (v11259 * v11255)
   t61 = (v11270 >> 0x3c)
   t62 = (v11279 >> 0x20)
   t63 = (v11281 >> (zext<64>(extract<7:0>(v11272)) & 0x3f))
   t64 = (v11288 ^ v11266)
   t65 = (v11312 * v11255)
   t66 = (v11325 ^ v11323)
   t67 = (v11327 * v11323)
   t68 = (v11338 >> 0x3c)
   t69 = (v11347 >> 0x20)
   t70 = (v11349 >> (zext<64>(extract<7:0>(v11340)) & 0x3f))
   t71 = (v11356 ^ v11334)
   t72 = (v11363 * v11323)
   t73 = (v11319 ^ v11370)
   t74 = (v11383 ^ v11374)
   t75 = (v11394 ^ v11392)
   t76 = (v11396 * v11392)
   t77 = (v11407 >> 0x3c)
   t78 = (v11416 >> 0x20)
   t79 = (v11418 >> (zext<64>(extract<7:0>(v11409)) & 0x3f))
   t80 = (v11425 ^ v11403)
   t81 = (v11432 * v11392)
   t82 = (v11439 ^ v11381)
   t83 = (v11047 ^ v11463)
   t84 = (v11465 * v11463)
   t85 = (v11476 >> 0x3c)
   t86 = (v11485 >> 0x20)
   t87 = (v11487 >> (zext<64>(extract<7:0>(v11478)) & 0x3f))
   t88 = (v11501 ^ v11443)
   t89 = (v11494 ^ v11472)
   t90 = (v11510 * v11463)
   t91 = (v11517 ^ v11450)
   t92 = (v11528 ^ v11521)
   t93 = (v11503 | v11385)
   t94 = (v11828 | v11530)
   t95 = concat(0x0, ((v11854 == 1) ? 0x1 : 0x0))
   t96 = (v11937 ^ v11935)
   t97 = (v11939 * v11935)
   t98 = (v11950 >> 0x3c)
   t99 = (v11959 >> 0x20)
  t100 = (v11961 >> (zext<64>(extract<7:0>(v11952)) & 0x3f))
  t101 = (v11977 ^ v11975)
  t102 = (v11979 * v11975)
  t103 = (v11990 >> 0x3c)
  t104 = (v11999 >> 0x20)
  t105 = (v12001 >> (zext<64>(extract<7:0>(v11992)) & 0x3f))
  t106 = (v11968 ^ v11946)
  t107 = (v12015 * v11935)
  t108 = (v12008 ^ v11986)
  t109 = (v12026 * v11975)
  t110 = (v12022 ^ v12033)
  t111 = (v12046 ^ v12037)
  t112 = (v12057 ^ v12055)
  t113 = (v12070 * v12055)
  t114 = (v12081 >> 0x3c)
  t115 = (v12090 >> 0x20)
  t116 = (v12092 >> (zext<64>(extract<7:0>(v12083)) & 0x3f))
  t117 = (v12099 ^ v12077)
  t118 = (v12106 * v12055)
  t119 = (v12113 ^ v12044)
  t120 = (v12135 ^ v12117)
  t121 = (v12137 | v12048)
  t122 = concat(extract<63:8>(v12048), ((v12158 == 1) ? 0x1 : 0x0))
  t123 = (v12164 ^ v12162)
  t124 = (v12166 * v12162)
  t125 = (v12177 >> 0x3c)
  t126 = (v12186 >> 0x20)
  t127 = (v12188 >> (zext<64>(extract<7:0>(v12179)) & 0x3f))
  t128 = (v12195 ^ v12173)
  t129 = (v12202 * v12162)
  t130 = concat(extract<63:8>(v12048), 0x0)
  t131 = (v12209 ^ v12044)
  t132 = concat(0x0, ((v12235 == 1) ? 0x1 : 0x0))
  t133 = (v12332 ^ v12330)
  t134 = (v12334 * v12330)
  t135 = (v12345 >> 0x3c)
  t136 = (v12354 >> 0x20)
  t137 = (v12356 >> (zext<64>(extract<7:0>(v12347)) & 0x3f))
  t138 = (v12363 ^ v12341)
  t139 = (v12382 * v12330)
  t140 = (v12395 ^ v12393)
  t141 = (v12397 * v12393)
  t142 = (v12408 >> 0x3c)
  t143 = (v12417 >> 0x20)
  t144 = (v12419 >> (zext<64>(extract<7:0>(v12410)) & 0x3f))
  t145 = (v12426 ^ v12404)
  t146 = (v12433 * v12393)
  t147 = (v12389 ^ v12440)
  t148 = (v12453 ^ v12451)
  t149 = (v12455 * v12451)
  t150 = (v12466 >> 0x3c)
  t151 = (v12475 >> 0x20)
  t152 = (v12477 >> (zext<64>(extract<7:0>(v12468)) & 0x3f))
  t153 = (v12491 + v12444)
  t154 = (v12484 ^ v12462)
  t155 = (v12501 * v12451)
  t156 = (v12508 ^ v12440)
  t157 = (v12519 ^ v12512)
  t158 = (v12545 ^ v12543)
  t159 = (v12547 * v12543)
  t160 = (v12558 >> 0x3c)
  t161 = (v12567 >> 0x20)
  t162 = (v12569 >> (zext<64>(extract<7:0>(v12560)) & 0x3f))
  t163 = (v12576 ^ v12554)
  t164 = (v12583 * v12543)
  t165 = (v12590 ^ v12440)
  t166 = (v12601 ^ v12594)
  t167 = (v12603 | v12521)
  t168 = concat(0x0, ((v12622 == 1) ? 0x1 : 0x0))
  t169 = (v12628 ^ v12626)
  t170 = (v12630 * v12626)
  t171 = (v12641 >> 0x3c)
  t172 = (v12650 >> 0x20)
  t173 = (v12652 >> (zext<64>(extract<7:0>(v12643)) & 0x3f))
  t174 = (v12659 ^ v12637)
  t175 = (v12666 * v12626)
  t176 = (v12673 ^ v12440)
  t177 = concat(0x0, ((v12692 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v12698)
  t179 = (v12699 * v12493)
  t180 = (v12714 ^ v12712)
  t181 = (v12716 * v12712)
  t182 = (v12727 >> 0x3c)
  t183 = (v12736 >> 0x20)
  t184 = (v12738 >> (zext<64>(extract<7:0>(v12729)) & 0x3f))
  t185 = zext<?>(v12776)
  t186 = (v12745 ^ v12723)
  t187 = (v12795 * v12712)
  t188 = (v12802 ^ v11381)
  t189 = (v12839 - v12710)
  t190 = (v12852 + 0xad51)
  t191 = (v12710 + v12868)
  t192 = (v12874 - v12872)
  t193 = (v12884 + v12876)
  t194 = (v12886 * v12777)
  t195 = concat(extract<63:8>(v12813), 0x0)
  t196 = zext<?>(v12900)
  t197 = concat(extract<63:8>(v12901), 0x0)
  t198 = (v12872 + v12894)
  t199 = (v12918 - v12910)
  t200 = zext<?>(v13010)
  t201 = (v13139 - v12910)
  t202 = (v13157 + v13149)
  t203 = (v13169 ^ v13167)
  t204 = (v13171 * v13167)
  t205 = (v13182 >> 0x3c)
  t206 = (v13191 >> 0x20)
  t207 = (v13193 >> (zext<64>(extract<7:0>(v13184)) & 0x3f))
  t208 = (v13213 - v12910)
  t209 = (v13200 ^ v13178)
  t210 = (v13231 * v13167)
  t211 = (v13238 ^ v12044)
  t212 = (v13242 - v12910)
  t213 = (v13296 + v13288)
  t214 = (v13308 + v13306)
  t215 = (v12868 + v13310)
  t216 = (v13329 + v12894)
  t217 = (v13361 + v13353)
  t218 = (v12328 - v13398)
  t219 = (v13413 + v13405)
  t220 = concat(extract<63:8>(v13306), 0x0)
  t221 = concat(0x0, ((v11854 == 0) ? 0x1 : 0x0))
  t222 = concat(0x0, (((v11854 == 0) ? 0x1 : 0x0) & 0xca))
  t223 = zext<?>(v13462)
  t224 = (v13415 * v13476)
  t225 = (v13485 + v13493)
  t226 = (v13516 & v12956)
  t227 = (v13518 + v13518)
  t228 = (v12956 + v13533)
  t229 = (v13535 - v13525)
  t230 = (v13537 & v13547)
  t231 = (v13556 >> 0x24)
  t232 = (v12956 >> 0x23)
  t233 = zext<?>(v13572)
  t234 = zext<?>(v13588)
  t235 = (v13539 & v13547)
  t236 = zext<?>(v13612)
  t237 = zext<?>(v13621)
  t238 = (v13622 << 0x24)
  t239 = (v13597 - v13637)
  t240 = (v13639 + v13630)
  t241 = (v13655 | v12826)
  t242 = (v13657 * v13647)
  t243 = (v13668 - v13637)
  t244 = (v13670 - v13664)
  t245 = (v13719 + v13703)
  t246 = -(v13703)
  t247 = (v13780 * v13782)
  t248 = (v13798 * v13790)
  t249 = (v13809 - v13805)
  t250 = (v13790 - v13805)
  t251 = (0x50 + v13884)
  t252 = (v13886 & v13547)
  t253 = zext<?>(v13905)
  t254 = (v13906 << 0x24)
  t255 = (v13914 | v13888)
  t256 = (v13928 - v13921)
  t257 = (v13930 * v13476)
  t258 = (v13938 + v13921)
  t259 = (v14073 >> 0x19)
  t260 = zext<?>(v14084)
  t261 = zext<?>(v14087)
  t262 = zext<?>(v14136)
  t263 = (v14148 << 0x19)
  t264 = zext<?>(v14165)
  t265 = zext<?>(v14168)
  t266 = (v14169 | v14158)
  t267 = zext<?>(v14183)
  t268 = zext<?>(v14191)
  t269 = (v14071 >> 0x32)
  t270 = concat(0x0, extract<15:0>(v14199))
  t271 = zext<?>(v14254)
  t272 = (v14255 << 0x32)
  t273 = zext<?>(v14270)
  t274 = zext<?>(v14273)
  t275 = zext<?>(v14281)
  t276 = (v14176 & v14290)
  t277 = (v14292 | v14263)
  t278 = (v14306 & v14299)
  t279 = (v14299 >> 0x23)
  t280 = zext<?>(v14322)
  t281 = (v14315 * v14327)
  t282 = extract<127:64>((zext<?>(v14315) * 0x42a9008800000000))
  t283 = (v14340 * v14338)
  t284 = extract<127:64>((zext<?>(v14340) * 0xc74be00668552011))
  t285 = zext<?>(v14347)
  t286 = zext<?>(v14356)
  t287 = (v14342 + v14334)
  t288 = zext<?>(v14373)
  t289 = zext<?>(v14382)
  t290 = zext<?>(v14385)
  t291 = zext<?>(v14393)
  t292 = zext<?>(v14396)
  t293 = zext<?>(v14404)
  t294 = zext<?>(v14413)
  t295 = zext<?>(v14416)
  t296 = zext<?>(v14424)
  t297 = zext<?>(v14433)
  t298 = zext<?>(v14436)
  t299 = zext<?>(v14445)
  t300 = (v14453 >> 0x19)
  t301 = zext<?>(v14462)
  t302 = zext<?>(v14465)
  t303 = (v14473 >> 0x18)
  t304 = zext<?>(v14482)
  t305 = concat(0x0, (((~(v14499) & ~(v14503)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v14515)
  t307 = zext<?>(v14526)
  t308 = zext<?>(v14535)
  t309 = (v14536 << 0x19)
  t310 = (v14546 | v14446)
  t311 = zext<?>(v14560)
  t312 = (v14568 >> 0x32)
  t313 = zext<?>(v14577)
  t314 = zext<?>(v14585)
  t315 = zext<?>(v14593)
  t316 = (v14365 >> 0x31)
  t317 = zext<?>(v14608)
  t318 = zext<?>(v14616)
  t319 = zext<?>(v14625)
  t320 = concat(0x0, ((v14646 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v14650)
  t322 = concat(0x0, (((~(v14667) & ~(v14671)) == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v14675)
  t324 = zext<?>(v14683)
  t325 = concat(extract<63:16>(v14578), (extract<15:0>(v14577) + zext<?>(v14694)))
  t326 = zext<?>(v14708)
  t327 = (v14553 & v14290)
  t328 = zext<?>(v14724)
  t329 = (v14725 << 0x32)
  t330 = (v14740 + v14733)
  t331 = (v14892 >> 0x1b)
  t332 = zext<?>(v14944)
  t333 = (v14956 << 0x1b)
  t334 = zext<?>(v14975)
  t335 = zext<?>(v14978)
  t336 = (v14979 | v14966)
  t337 = zext<?>(v15002)
  t338 = zext<?>(v15010)
  t339 = (v14973 >> 0x36)
  t340 = concat(0x0, (extract<15:0>(v15018) + zext<?>(v15059)))
  t341 = zext<?>(v15073)
  t342 = (v15082 << 0x36)
  t343 = (v14986 & v15091)
  t344 = (v15093 | v15084)
  t345 = (v15109 & v15107)
  t346 = (v15100 >> 0x1d)
  t347 = (v15118 & v15107)
  t348 = (v15125 * 0x1818e353)
  t349 = (v15132 << 0x1d)
  t350 = (v15111 * 0x1818e353)
  t351 = (v15147 + v15154)
  t352 = (v15111 * 0x1210b6a)
  t353 = (v15181 << 0x1d)
  t354 = (v15183 + v15169)
  t355 = (v15169 & v15198)
  t356 = (v15198 & v15190)
  t357 = zext<?>(v15214)
  t358 = zext<?>(v15219)
  t359 = zext<?>(v15229)
  t360 = zext<?>(v15232)
  t361 = zext<?>(v15240)
  t362 = zext<?>(v15249)
  t363 = zext<?>(v15258)
  t364 = zext<?>(v15266)
  t365 = zext<?>(v15275)
  t366 = zext<?>(v15278)
  t367 = zext<?>(v15287)
  t368 = (v15295 >> 0x1b)
  t369 = zext<?>(v15304)
  t370 = zext<?>(v15309)
  t371 = (v15190 >> 0x1a)
  t372 = zext<?>(v15331)
  t373 = concat(0x0, (((~(v15348) & ~(v15352)) == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v15364)
  t375 = zext<?>(v15375)
  t376 = zext<?>(v15384)
  t377 = (v15385 << 0x1b)
  t378 = (v15288 | v15395)
  t379 = zext<?>(v15411)
  t380 = zext<?>(v15419)
  t381 = zext<?>(v15427)
  t382 = zext<?>(v15432)
  t383 = zext<?>(v15440)
  t384 = zext<?>(v15448)
  t385 = zext<?>(v15453)
  t386 = zext<?>(v15462)
  t387 = zext<?>(v15467)
  t388 = (v15177 >> 0x1d)
  t389 = zext<?>(v15483)
  t390 = (v15492 >> 0x1d)
  t391 = zext<?>(v15501)
  t392 = (v15510 >> 0x36)
  t393 = concat(0x0, (((~(v15528) & ~(v15532)) == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v15544)
  t395 = (v15207 >> 0x35)
  t396 = zext<?>(v15562)
  t397 = zext<?>(v15570)
  t398 = zext<?>(v15578)
  t399 = zext<?>(v15586)
  t400 = concat(0x0, (((~(v15603) & ~(v15607)) == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v15611)
  t402 = zext<?>(v15619)
  t403 = concat(0x0, ((v15640 == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v15644)
  t405 = zext<?>(v15652)
  t406 = zext<?>(v15660)
  t407 = zext<?>(v15669)
  t408 = concat(extract<63:16>(v15670), (extract<15:0>(v15669) + zext<?>(v15679)))
  t409 = zext<?>(v15773)
  t410 = (v15402 & v15782)
  t411 = zext<?>(v15799)
  t412 = (v15800 << 0x36)
  t413 = (v15791 + v15808)
  t414 = (v15883 + v12806)
  t415 = (v15891 * v15907)
  t416 = (v15899 - v15909)
  t417 = (v15923 + v15921)
  t418 = (v15909 + v15864)
  t419 = (v15955 - v15947)
  t420 = (v15965 + v15947)
  t421 = (v16000 - v12710)
  t422 = (v16002 - v16010)
  t423 = (v16022 + v16020)
  t424 = (v16032 + v16010)
  t425 = (v16042 + v16034)
  t426 = (v16091 * v15907)
  t427 = (v16085 - v16099)
  t428 = (v16111 + v16103)
  t429 = (v16133 + v16125)
  t430 = (v16155 + v16147)
  t431 = (v16179 + v16177)
  t432 = (v16193 + v16099)
  t433 = (v16241 + v16233)
  t434 = (v16243 + v15687)
  t435 = zext<?>(v16469)
  t436 = (v16493 * v16491)
  t437 = (v16499 >> 0x20)
  t438 = (v16508 >> 0x3c)
  t439 = (v16501 >> (zext<64>(extract<7:0>(v16510)) & 0x3f))
  t440 = (v16517 ^ v16495)
  t441 = (v16524 * v16491)
  t442 = (v16531 ^ v16483)
  t443 = zext<?>(v16555)
  t444 = zext<?>(v16560)
  t445 = zext<?>(v16576)
  t446 = zext<?>(v16581)
  t447 = zext<?>(v16589)
  t448 = zext<?>(v16627)
  t449 = zext<?>(v16632)
  t450 = (v16650 * v16546)
  t451 = -(v16652)
  t452 = (v16668 * v16546)
  t453 = -(v16670)
  t454 = (v16697 * v16699)
  t455 = -(v16701)
  t456 = (v16717 * v16489)
  t457 = (v16725 ^ v16485)
  t458 = (v16727 ^ v16719)
  t459 = (v16741 * v16487)
  t460 = (v16747 - v16743)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2048)
  t483 = extract<55:48>(v2048)
  t484 = extract<47:40>(v2048)
  t485 = extract<39:32>(v2048)
  t486 = extract<31:24>(v2048)
  t487 = extract<23:16>(v2048)
  t488 = extract<15:8>(v2048)
  t489 = extract<63:56>(v2049)
  t490 = extract<55:48>(v2049)
  t491 = extract<47:40>(v2049)
  t492 = extract<39:32>(v2049)
  t493 = extract<31:24>(v2049)
  t494 = extract<23:16>(v2049)
  t495 = extract<15:8>(v2049)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2054)
  t504 = extract<55:48>(v2054)
  t505 = extract<47:40>(v2054)
  t506 = extract<39:32>(v2054)
  t507 = extract<31:24>(v2054)
  t508 = extract<23:16>(v2054)
  t509 = extract<15:8>(v2054)
  t510 = extract<63:56>(v2051)
  t511 = extract<55:48>(v2051)
  t512 = extract<47:40>(v2051)
  t513 = extract<39:32>(v2051)
  t514 = extract<31:24>(v2051)
  t515 = extract<23:16>(v2051)
  t516 = extract<15:8>(v2051)
  t517 = extract<63:56>(v2247)
  t518 = extract<55:48>(v2247)
  t519 = extract<47:40>(v2247)
  t520 = extract<39:32>(v2247)
  t521 = extract<31:24>(v2247)
  t522 = extract<23:16>(v2247)
  t523 = extract<15:8>(v2247)
  t524 = extract<63:56>(v2058)
  t525 = extract<55:48>(v2058)
  t526 = extract<47:40>(v2058)
  t527 = extract<39:32>(v2058)
  t528 = extract<31:24>(v2058)
  t529 = extract<23:16>(v2058)
  t530 = extract<15:8>(v2058)
  t531 = extract<63:56>(v2053)
  t532 = extract<55:48>(v2053)
  t533 = extract<47:40>(v2053)
  t534 = extract<39:32>(v2053)
  t535 = extract<31:24>(v2053)
  t536 = extract<23:16>(v2053)
  t537 = extract<15:8>(v2053)
  t538 = extract<63:56>(v2057)
  t539 = extract<55:48>(v2057)
  t540 = extract<47:40>(v2057)
  t541 = extract<39:32>(v2057)
  t542 = extract<31:24>(v2057)
  t543 = extract<23:16>(v2057)
  t544 = extract<15:8>(v2057)
  t545 = extract<63:56>(v3665)
  t546 = extract<55:48>(v3665)
  t547 = extract<47:40>(v3665)
  t548 = extract<39:32>(v3665)
  t549 = extract<31:24>(v3665)
  t550 = extract<23:16>(v3665)
  t551 = extract<15:8>(v3665)
  t552 = extract<63:56>(v3678)
  t553 = extract<55:48>(v3678)
  t554 = extract<47:40>(v3678)
  t555 = extract<39:32>(v3678)
  t556 = extract<31:24>(v3678)
  t557 = extract<23:16>(v3678)
  t558 = extract<15:8>(v3678)
  t559 = (v8927 - v8934)
  t560 = extract<63:56>(v9010)
  t561 = extract<55:48>(v9010)
  t562 = extract<47:40>(v9010)
  t563 = extract<39:32>(v9010)
  t564 = extract<31:24>(v9010)
  t565 = extract<23:16>(v9010)
  t566 = extract<15:8>(v9010)
  t567 = extract<63:56>(v9257)
  t568 = extract<55:48>(v9257)
  t569 = extract<47:40>(v9257)
  t570 = extract<39:32>(v9257)
  t571 = extract<31:24>(v9257)
  t572 = extract<23:16>(v9257)
  t573 = extract<15:8>(v9257)
  t574 = extract<63:56>(v10261)
  t575 = extract<55:48>(v10261)
  t576 = extract<47:40>(v10261)
  t577 = extract<39:32>(v10261)
  t578 = extract<31:24>(v10261)
  t579 = extract<23:16>(v10261)
  t580 = extract<15:8>(v10261)
  t581 = extract<63:56>(v11020)
  t582 = extract<55:48>(v11020)
  t583 = extract<47:40>(v11020)
  t584 = extract<39:32>(v11020)
  t585 = extract<31:24>(v11020)
  t586 = extract<23:16>(v11020)
  t587 = extract<15:8>(v11020)
  t588 = extract<63:56>(v11047)
  t589 = extract<55:48>(v11047)
  t590 = extract<47:40>(v11047)
  t591 = extract<39:32>(v11047)
  t592 = extract<31:24>(v11047)
  t593 = extract<23:16>(v11047)
  t594 = extract<15:8>(v11047)
  t595 = extract<63:56>(v11086)
  t596 = extract<55:48>(v11086)
  t597 = extract<47:40>(v11086)
  t598 = extract<39:32>(v11086)
  t599 = extract<31:24>(v11086)
  t600 = extract<23:16>(v11086)
  t601 = extract<15:8>(v11086)
  t602 = (v11075 - v11066)
  t603 = (extract<31:0>(v11086) + zext<?>(v11106))
  t604 = extract<63:56>(v11130)
  t605 = extract<55:48>(v11130)
  t606 = extract<47:40>(v11130)
  t607 = extract<39:32>(v11130)
  t608 = extract<31:24>(v11130)
  t609 = extract<23:16>(v11130)
  t610 = extract<15:8>(v11130)
  t611 = extract<63:56>(v11381)
  t612 = extract<55:48>(v11381)
  t613 = extract<47:40>(v11381)
  t614 = extract<39:32>(v11381)
  t615 = extract<31:24>(v11381)
  t616 = extract<23:16>(v11381)
  t617 = extract<15:8>(v11381)
  t618 = extract<63:56>(v11084)
  t619 = extract<55:48>(v11084)
  t620 = extract<47:40>(v11084)
  t621 = extract<39:32>(v11084)
  t622 = extract<31:24>(v11084)
  t623 = extract<23:16>(v11084)
  t624 = extract<15:8>(v11084)
  t625 = extract<63:56>(v12044)
  t626 = extract<55:48>(v12044)
  t627 = extract<47:40>(v12044)
  t628 = extract<39:32>(v12044)
  t629 = extract<31:24>(v12044)
  t630 = extract<23:16>(v12044)
  t631 = extract<15:8>(v12044)
  t632 = (v12220 - v12227)
  t633 = (v12677 - v12684)
  t634 = (extract<31:0>(v12696) & extract<31:0>(v12624))
  t635 = (extract<31:0>(v12774) & 0x1)
  t636 = extract<63:56>(v12777)
  t637 = extract<55:48>(v12777)
  t638 = extract<47:40>(v12777)
  t639 = extract<39:32>(v12777)
  t640 = extract<31:24>(v12776)
  t641 = extract<23:16>(v12776)
  t642 = extract<15:8>(v12776)
  t643 = extract<63:56>(v12806)
  t644 = extract<55:48>(v12806)
  t645 = extract<47:40>(v12806)
  t646 = extract<39:32>(v12806)
  t647 = extract<31:24>(v12806)
  t648 = extract<23:16>(v12806)
  t649 = extract<15:8>(v12806)
  t650 = extract<63:56>(v12710)
  t651 = extract<55:48>(v12710)
  t652 = extract<47:40>(v12710)
  t653 = extract<39:32>(v12710)
  t654 = extract<31:24>(v12710)
  t655 = extract<23:16>(v12710)
  t656 = extract<15:8>(v12710)
  t657 = extract<31:0>(v12898)
  t658 = extract<63:56>(v12971)
  t659 = extract<55:48>(v12971)
  t660 = extract<47:40>(v12971)
  t661 = extract<39:32>(v12971)
  t662 = extract<31:24>(v12971)
  t663 = extract<23:16>(v12971)
  t664 = extract<15:8>(v12971)
  t665 = extract<63:56>(v12984)
  t666 = extract<55:48>(v12984)
  t667 = extract<47:40>(v12984)
  t668 = extract<39:32>(v12984)
  t669 = extract<31:24>(v12984)
  t670 = extract<23:16>(v12984)
  t671 = extract<15:8>(v12984)
  t672 = extract<63:56>(v12997)
  t673 = extract<55:48>(v12997)
  t674 = extract<47:40>(v12997)
  t675 = extract<39:32>(v12997)
  t676 = extract<31:24>(v12997)
  t677 = extract<23:16>(v12997)
  t678 = extract<15:8>(v12997)
  t679 = extract<31:0>(v2057)
  t680 = extract<63:56>(v13011)
  t681 = extract<55:48>(v13011)
  t682 = extract<47:40>(v13011)
  t683 = extract<39:32>(v13011)
  t684 = extract<63:56>(v13242)
  t685 = extract<55:48>(v13242)
  t686 = extract<47:40>(v13242)
  t687 = extract<39:32>(v13242)
  t688 = extract<31:24>(v13242)
  t689 = extract<23:16>(v13242)
  t690 = extract<15:8>(v13242)
  t691 = extract<63:56>(v13310)
  t692 = extract<55:48>(v13310)
  t693 = extract<47:40>(v13310)
  t694 = extract<39:32>(v13310)
  t695 = extract<31:24>(v13310)
  t696 = extract<23:16>(v13310)
  t697 = extract<15:8>(v13310)
  t698 = extract<63:56>(v13375)
  t699 = extract<55:48>(v13375)
  t700 = extract<47:40>(v13375)
  t701 = extract<39:32>(v13375)
  t702 = extract<31:24>(v13375)
  t703 = extract<23:16>(v13375)
  t704 = extract<15:8>(v13375)
  t705 = (((v11854 == 0) ? 0x1 : 0x0) & 0xca)
  t706 = zext<?>(v13461)
  t707 = extract<63:56>(v13497)
  t708 = extract<55:48>(v13497)
  t709 = extract<47:40>(v13497)
  t710 = extract<39:32>(v13497)
  t711 = extract<31:24>(v13497)
  t712 = extract<23:16>(v13497)
  t713 = extract<15:8>(v13497)
  t714 = (extract<31:0>(v13565) & 0xa0c54eb)
  t715 = (v13549 - v13533)
  t716 = (extract<31:0>(v13558) + zext<?>(v13582))
  t717 = (v13549 - v13597)
  t718 = (v13588 - (v13572 + zext<?>(v13606)))
  t719 = (v13612 + 0xd062a75)
  t720 = extract<63:56>(v13761)
  t721 = extract<55:48>(v13761)
  t722 = extract<47:40>(v13761)
  t723 = extract<39:32>(v13761)
  t724 = extract<31:24>(v13761)
  t725 = extract<23:16>(v13761)
  t726 = extract<15:8>(v13761)
  t727 = extract<63:56>(v13865)
  t728 = extract<55:48>(v13865)
  t729 = extract<47:40>(v13865)
  t730 = extract<39:32>(v13865)
  t731 = extract<31:24>(v13865)
  t732 = extract<23:16>(v13865)
  t733 = extract<15:8>(v13865)
  t734 = (v13888 - 0x50)
  t735 = (extract<31:0>(v13903) + zext<?>(v13897))
  t736 = extract<63:56>(v13942)
  t737 = extract<55:48>(v13942)
  t738 = extract<47:40>(v13942)
  t739 = extract<39:32>(v13942)
  t740 = extract<31:24>(v13942)
  t741 = extract<23:16>(v13942)
  t742 = extract<15:8>(v13942)
  t743 = extract<31:0>(v14075)
  t744 = (v14084 & 0x1ffffff)
  t745 = extract<31:0>(v14071)
  t746 = (v14165 & 0x1ffffff)
  t747 = (v14136 & 0x1ffffff)
  t748 = extract<31:0>(v14246)
  t749 = extract<31:0>(v14176)
  t750 = (v14270 << 0x6)
  t751 = (v14273 - extract<31:0>(v14176))
  t752 = (extract<31:0>(v14315) * 0x33)
  t753 = (extract<95:64>((zext<?>(v14315) * 0x42a9008800000000)) + v14322)
  t754 = (extract<95:64>((zext<?>(v14340) * 0xc74be00668552011)) + v14281)
  t755 = ((v14356 + v14347) + zext<?>(v14367))
  t756 = extract<31:0>(v14365)
  t757 = (v14382 & 0x1ffffff)
  t758 = (v14393 & 0x928493)
  t759 = (v14396 + v14396)
  t760 = extract<31:0>((0x1928493 + v14365))
  t761 = (v14413 & 0x1ffffff)
  t762 = -(v14404)
  t763 = extract<31:0>((v14365 + v14425))
  t764 = (v14433 + 0x1928493)
  t765 = (v14436 & 0x1ffffff)
  t766 = extract<31:0>(v14455)
  t767 = (v14462 & 0x1ffffff)
  t768 = (extract<31:0>(v14475) & 0x193bcff)
  t769 = (v14445 - v14416)
  t770 = (v14416 - v14385)
  t771 = ((extract<31:0>(v14455) + 0x1c9de7f) + zext<?>(v14509))
  t772 = (v14515 - v14482)
  t773 = (v14526 - extract<31:0>(v14505))
  t774 = (v14373 << 0xe)
  t775 = (extract<31:0>(v14570) | v14560)
  t776 = (v14535 & 0x1ffffff)
  t777 = (v14515 & 0x1ffffff)
  t778 = (extract<31:0>(v14601) & 0x20af)
  t779 = (v14482 + extract<31:0>(v14505))
  t780 = -(v14616)
  t781 = (v14625 & 0x1ffffff)
  t782 = (extract<31:0>(v14648) & extract<31:0>(v14505))
  t783 = (v14585 - v14593)
  t784 = (extract<31:0>(v14673) | v14650)
  t785 = (v14675 + v14608)
  t786 = (v14593 - v14465)
  t787 = (extract<31:0>(v14700) - v14683)
  t788 = (v14708 + 0x1057)
  t789 = extract<31:0>(v14894)
  t790 = extract<31:0>(v14973)
  t791 = (v14975 & 0x7ffffff)
  t792 = (v14944 & 0x7ffffff)
  t793 = extract<31:0>(v15065)
  t794 = extract<63:56>(v15132)
  t795 = extract<55:48>(v15132)
  t796 = extract<47:40>(v15132)
  t797 = extract<39:32>(v15132)
  t798 = extract<31:24>(v15132)
  t799 = extract<23:16>(v15132)
  t800 = extract<15:8>(v15132)
  t801 = extract<63:56>(v15154)
  t802 = extract<55:48>(v15154)
  t803 = extract<47:40>(v15154)
  t804 = extract<39:32>(v15154)
  t805 = extract<31:24>(v15154)
  t806 = extract<23:16>(v15154)
  t807 = extract<15:8>(v15154)
  t808 = extract<31:0>(v15190)
  t809 = (v15214 & 0x7ffffff)
  t810 = (v15229 & 0x460cb9)
  t811 = (v15232 + v15232)
  t812 = (0x460cb9 + extract<31:0>(v15190))
  t813 = (v15249 & 0x7ffffff)
  t814 = -(v15240)
  t815 = extract<31:0>((v15267 + v15190))
  t816 = (v15275 + 0x460cb9)
  t817 = (v15278 & 0x7ffffff)
  t818 = extract<31:0>(v15297)
  t819 = (v15304 & 0x7ffffff)
  t820 = extract<31:24>(v15309)
  t821 = extract<23:16>(v15309)
  t822 = extract<15:8>(v15309)
  t823 = (extract<31:0>(v15324) & 0x527138c)
  t824 = (v15287 - v15258)
  t825 = (v15258 - v15219)
  t826 = ((extract<31:0>(v15297) + 0x69389c6) + zext<?>(v15358))
  t827 = (v15364 - v15331)
  t828 = (v15375 - extract<31:0>(v15354))
  t829 = (v15384 & 0x7ffffff)
  t830 = (v15364 & 0x7ffffff)
  t831 = (extract<31:0>(v15111) * 0x1fffffea)
  t832 = (v15073 >> 0x4)
  t833 = (v15432 & 0x3f)
  t834 = (v15440 * 0x1818e353)
  t835 = (v15448 + v15427)
  t836 = (extract<31:0>(v15125) * 0x1210b6a)
  t837 = (v15462 + v15453)
  t838 = (extract<31:0>(v15476) + v15467)
  t839 = (extract<31:0>(v15494) + v15483)
  t840 = (v15154 - v15200)
  t841 = (v15207 - v15200)
  t842 = ((extract<31:0>(v15534) + v15501) + zext<?>(v15538))
  t843 = (v15544 << 0x5)
  t844 = (extract<31:0>(v15553) | v15562)
  t845 = (v15544 << 0x4)
  t846 = (v15570 & 0xd3)
  t847 = (v15411 - v15419)
  t848 = (v15331 | extract<31:0>(v15354))
  t849 = -(v15611)
  t850 = (v15619 & 0x7ffffff)
  t851 = (extract<31:0>(v15642) & extract<31:0>(v15354))
  t852 = (v15644 | extract<31:0>(v15609))
  t853 = (v15652 + v15586)
  t854 = (extract<31:0>(v15512) | v15578)
  t855 = (v15419 - v15309)
  t856 = extract<63:56>(v15687)
  t857 = extract<55:48>(v15687)
  t858 = extract<47:40>(v15687)
  t859 = extract<39:32>(v15687)
  t860 = extract<31:24>(v15687)
  t861 = extract<23:16>(v15687)
  t862 = extract<15:8>(v15687)
  t863 = extract<63:56>(v15700)
  t864 = extract<55:48>(v15700)
  t865 = extract<47:40>(v15700)
  t866 = extract<39:32>(v15700)
  t867 = extract<31:24>(v15700)
  t868 = extract<23:16>(v15700)
  t869 = extract<15:8>(v15700)
  t870 = extract<63:56>(v15713)
  t871 = extract<55:48>(v15713)
  t872 = extract<47:40>(v15713)
  t873 = extract<39:32>(v15713)
  t874 = extract<31:24>(v15713)
  t875 = extract<23:16>(v15713)
  t876 = extract<15:8>(v15713)
  t877 = extract<63:56>(v15726)
  t878 = extract<55:48>(v15726)
  t879 = extract<47:40>(v15726)
  t880 = extract<39:32>(v15726)
  t881 = extract<31:24>(v15726)
  t882 = extract<23:16>(v15726)
  t883 = extract<15:8>(v15726)
  t884 = extract<63:56>(v15752)
  t885 = extract<55:48>(v15752)
  t886 = extract<47:40>(v15752)
  t887 = extract<39:32>(v15752)
  t888 = extract<31:24>(v15752)
  t889 = extract<23:16>(v15752)
  t890 = extract<15:8>(v15752)
  t891 = (extract<31:0>(v15765) - v15660)
  t892 = (v15773 + 0x69)
  t893 = extract<63:56>(v15981)
  t894 = extract<55:48>(v15981)
  t895 = extract<47:40>(v15981)
  t896 = extract<39:32>(v15981)
  t897 = extract<31:24>(v15981)
  t898 = extract<23:16>(v15981)
  t899 = extract<15:8>(v15981)
  t900 = extract<63:56>(v16056)
  t901 = extract<55:48>(v16056)
  t902 = extract<47:40>(v16056)
  t903 = extract<39:32>(v16056)
  t904 = extract<31:24>(v16056)
  t905 = extract<23:16>(v16056)
  t906 = extract<15:8>(v16056)
  t907 = extract<63:56>(v16309)
  t908 = extract<55:48>(v16309)
  t909 = extract<47:40>(v16309)
  t910 = extract<39:32>(v16309)
  t911 = extract<31:24>(v16309)
  t912 = extract<23:16>(v16309)
  t913 = extract<15:8>(v16309)
  t914 = extract<63:56>(v16313)
  t915 = extract<55:48>(v16313)
  t916 = extract<47:40>(v16313)
  t917 = extract<39:32>(v16313)
  t918 = extract<31:24>(v16313)
  t919 = extract<23:16>(v16313)
  t920 = extract<15:8>(v16313)
  t921 = extract<63:56>(v16333)
  t922 = extract<55:48>(v16333)
  t923 = extract<47:40>(v16333)
  t924 = extract<39:32>(v16333)
  t925 = extract<31:24>(v16333)
  t926 = extract<23:16>(v16333)
  t927 = extract<15:8>(v16333)
  t928 = extract<63:56>(v16329)
  t929 = extract<55:48>(v16329)
  t930 = extract<47:40>(v16329)
  t931 = extract<39:32>(v16329)
  t932 = extract<31:24>(v16329)
  t933 = extract<23:16>(v16329)
  t934 = extract<15:8>(v16329)
  t935 = extract<63:56>(v16287)
  t936 = extract<55:48>(v16287)
  t937 = extract<47:40>(v16287)
  t938 = extract<39:32>(v16287)
  t939 = extract<31:24>(v16287)
  t940 = extract<23:16>(v16287)
  t941 = extract<15:8>(v16287)
  t942 = extract<63:56>(v16343)
  t943 = extract<55:48>(v16343)
  t944 = extract<47:40>(v16343)
  t945 = extract<39:32>(v16343)
  t946 = extract<31:24>(v16343)
  t947 = extract<23:16>(v16343)
  t948 = extract<15:8>(v16343)
  t949 = extract<63:56>(v16321)
  t950 = extract<55:48>(v16321)
  t951 = extract<47:40>(v16321)
  t952 = extract<39:32>(v16321)
  t953 = extract<31:24>(v16321)
  t954 = extract<23:16>(v16321)
  t955 = extract<15:8>(v16321)
  t956 = extract<31:0>(v16293)
  t957 = extract<63:56>(v16303)
  t958 = extract<55:48>(v16303)
  t959 = extract<47:40>(v16303)
  t960 = extract<39:32>(v16303)
  t961 = extract<31:24>(v16303)
  t962 = extract<23:16>(v16303)
  t963 = extract<15:8>(v16303)
  t964 = extract<63:56>(v16483)
  t965 = extract<55:48>(v16483)
  t966 = extract<47:40>(v16483)
  t967 = extract<39:32>(v16483)
  t968 = extract<31:24>(v16483)
  t969 = extract<23:16>(v16483)
  t970 = extract<15:8>(v16483)
  t971 = (extract<31:0>(v16546) * 0x5c1fa8c2)
  t972 = (v16555 ^ 0xd2df5554)
  t973 = (v16469 & v16560)
  t974 = (extract<31:0>(v16546) * 0x5bf61143)
  t975 = (v16576 ^ 0x9b23dac1)
  t976 = (v16581 & v16469)
  t977 = (v16469 - 0xf)
  t978 = (v16469 - 0xfffffff1)
  t979 = (extract<31:0>(v16546) * 0x82cfb751)
  t980 = (v16627 ^ 0xbeb305fa)
  t981 = extract<31:24>(v16632)
  t982 = extract<23:16>(v16632)
  t983 = extract<15:8>(v16632)
  t984 = extract<7:0>(v16632)
  t985 = extract<7:0>(v16749)
  t986 = (0x2 * extract<7:0>(v16749))
  t987 = (0x3 * extract<7:0>(v16749))
  t988 = (0x4 * extract<7:0>(v16749))
  t989 = (0x5 * extract<7:0>(v16749))
  t990 = (0x6 * extract<7:0>(v16749))
  t991 = (0x7 * extract<7:0>(v16749))
  t992 = (0x8 * extract<7:0>(v16749))
  t993 = (0x9 * extract<7:0>(v16749))
  t994 = (0xa * extract<7:0>(v16749))
  t995 = (0xb * extract<7:0>(v16749))
  t996 = (0xc * extract<7:0>(v16749))
  t997 = (0xd * extract<7:0>(v16749))
  t998 = (0xe * extract<7:0>(v16749))
  t999 = (0xf * extract<7:0>(v16749))
  t1000 = (0x10 * extract<7:0>(v16749))
  t1001 = (0x11 * extract<7:0>(v16749))
  t1002 = (0x12 * extract<7:0>(v16749))
  t1003 = (0x13 * extract<7:0>(v16749))
  t1004 = (0x14 * extract<7:0>(v16749))
  t1005 = (0x15 * extract<7:0>(v16749))
  t1006 = (0x16 * extract<7:0>(v16749))
  t1007 = (0x17 * extract<7:0>(v16749))
  t1008 = (0x18 * extract<7:0>(v16749))
  t1009 = (0x19 * extract<7:0>(v16749))
  t1010 = (0x1a * extract<7:0>(v16749))
  t1011 = (0x1b * extract<7:0>(v16749))
  t1012 = (0x1c * extract<7:0>(v16749))
  t1013 = (0x1d * extract<7:0>(v16749))
  t1014 = (0x1e * extract<7:0>(v16749))
  t1015 = (0x1f * extract<7:0>(v16749))
  t1016 = (0x20 * extract<7:0>(v16749))
  t1017 = (0x21 * extract<7:0>(v16749))
  t1018 = (0x22 * extract<7:0>(v16749))
  t1019 = (0x23 * extract<7:0>(v16749))
  t1020 = (0x24 * extract<7:0>(v16749))
  t1021 = (0x25 * extract<7:0>(v16749))
  t1022 = (0x26 * extract<7:0>(v16749))
  t1023 = (0x27 * extract<7:0>(v16749))
  t1024 = (0x28 * extract<7:0>(v16749))
  t1025 = (0x29 * extract<7:0>(v16749))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d2f8fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d3e87b: mov rbp, rsp
    rbp = v2783;

    // 0x180d3e885: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x180d3e891: mov r14, rdx
    r14 = v2805;

    // 0x180d3e894: mov rsi, rdx
    rsi = v2805;

    // 0x180d3e8c8: mov r8, rsi
    r8 = v2811;

    // 0x180d3e8cb: mov r9, rsi
    r9 = v2811;

    // 0x180d3e8d5: mov rcx, r8
    rcx = v2874;

    // 0x180d3e8dc: mov rsi, r8
    rsi = v2874;

    // 0x180d3e8fa: mov r8, r9
    r8 = v2865;

    // 0x180d3e904: mov rcx, r8
    rcx = v2933;

    // 0x180d3e90b: mov r10, r8
    r10 = v2933;

    // 0x180d3e91f: mov r11, r10
    r11 = v2969;

    // 0x180d3e939: mov r8, r9
    r8 = v2865;

    // 0x180d3e93c: mov r10, r9
    r10 = v2865;

    // 0x180d3e94d: mov rcx, r8
    rcx = v3015;

    // 0x180d3e954: mov r9, r8
    r9 = v3015;

    // 0x180d3e98f: mov r8, r10
    r8 = v2995;

    // 0x180d3e999: mov rcx, r8
    rcx = v3109;

    // 0x180d3e9a0: mov r9, r8
    r9 = v3109;

    // 0x180d3e9aa: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x180d3e9ee: seta r15b
    r15 = t1;

    // 0x180d3ea21: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d3ea2d: mov rbx, rsi
    rbx = v3255;

    // 0x180d3ea41: mov rdi, rax
    rdi = v3253;

    // 0x180d3ea44: xor rdi, rsi
    rdi = v3270;

    // 0x180d3ea4b: mov rcx, rdi
    rcx = v3281;

    // 0x180d3ea52: mov r11, rdi
    r11 = v3281;

    // 0x180d3ea6d: mov rdi, rax
    rdi = v3253;

    // 0x180d3ea70: xor rdi, rsi
    rdi = v3321;

    // 0x180d3ea77: mov rcx, rdi
    rcx = v3332;

    // 0x180d3ea7e: mov r8, rdi
    r8 = v3332;

    // 0x180d3eaa9: mov r8, rax
    r8 = v3253;

    // 0x180d3eab3: xor r8, rsi
    r8 = v3388;

    // 0x180d3eaba: mov rcx, r8
    rcx = v3410;

    // 0x180d3eac1: mov r9, r8
    r9 = v3410;

    // 0x180d3eaf6: sub rsi, rdx
    rsi = v3486;

    // 0x180d3eafd: imul rsi, r8
    rsi = v3494;

    // 0x180d3eb01: mov r15, r8
    r15 = v3502;

    // 0x180d3eb16: xor rax, rdi
    rax = v3526;

    // 0x180d3eb1d: mov rcx, rax
    rcx = v3535;

    // 0x180d3eb24: mov r9, rax
    r9 = v3535;

    // 0x180d3eb45: lea rax, [rdx + r14]
    rax = v2852;

    // 0x180d3eb6f: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180d3eb7b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d3eb86: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180d3eb92: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d3eba1: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180d3ebc5: mov rdx, rbx
    rdx = v3706;

    // 0x180d3ebc8: xor rdx, rax
    rdx = v3708;

    // 0x180d3ebcf: mov rcx, rdx
    rcx = v3719;

    // 0x180d3ebd6: mov rsi, rdx
    rsi = v3719;

    // 0x180d3ebea: mov r8, rbx
    r8 = v3706;

    // 0x180d3ebed: xor r8, rdi
    r8 = v3748;

    // 0x180d3ebf4: mov rcx, r8
    rcx = v3759;

    // 0x180d3ebfb: mov r9, r8
    r9 = v3759;

    // 0x180d3ec30: mov rdx, r9
    rdx = v3806;

    // 0x180d3ec54: mov r9, rdi
    r9 = v3875;

    // 0x180d3ec65: mov rdi, rbx
    rdi = v3706;

    // 0x180d3ec6f: xor rdi, rsi
    rdi = v3890;

    // 0x180d3ec76: mov rcx, rdi
    rcx = v3912;

    // 0x180d3ec7d: mov r8, rdi
    r8 = v3912;

    // 0x180d3ecb7: mov r11, rsi
    r11 = v4003;

    // 0x180d3eccb: xor rbx, rsi
    rbx = v4018;

    // 0x180d3ecd2: mov rcx, rbx
    rcx = v4027;

    // 0x180d3ecd9: mov r8, rbx
    r8 = v4027;

    // 0x180d3ece0: shr r8, cl
    r8 = v4042;

    // 0x180d3ecea: mov rcx, r11
    rcx = v4005;

    // 0x180d3ed1c: mov rdx, r13
    rdx = v3172;

    // 0x180d3ed1f: or rdx, rsi
    rdx = v4111;

    // 0x180d3ed30: imul rcx, rdx
    rcx = v4142;

    // 0x180d3ed34: mov rdi, rdx
    rdi = v4133;

    // 0x180d3ed47: imul rax, r15
    rax = v4160;

    // 0x180d3ed79: imul rdx, rdi
    rdx = v4211;

    // 0x180d3ed86: imul rcx, r15
    rcx = v4225;

    // 0x180d3edb8: mov r8, rdi
    r8 = v4148;

    // 0x180d3edbb: imul r9, rdi
    r9 = v4276;

    // 0x180d3edbf: mov rdi, r11
    rdi = v4150;

    // 0x180d3edcb: imul rcx, r15
    rcx = v4294;

    // 0x180d3edf4: imul r9, r8
    r9 = v4352;

    // 0x180d3ee01: imul rcx, r15
    rcx = v4366;

    // 0x180d3ee2a: imul r9, r8
    r9 = v4424;

    // 0x180d3ee37: imul rcx, r15
    rcx = v4438;

    // 0x180d3ee60: imul r9, r8
    r9 = v4496;

    // 0x180d3ee6d: imul rcx, r15
    rcx = v4510;

    // 0x180d3ee99: imul rcx, r8
    rcx = v4576;

    // 0x180d3eeac: imul rax, r15
    rax = v4598;

    // 0x180d3eefe: imul rcx, r8
    rcx = v4705;

    // 0x180d3ef16: imul rax, r15
    rax = v4741;

    // 0x180d3ef4a: imul rcx, r8
    rcx = v4840;

    // 0x180d3ef5a: imul rax, r15
    rax = v4854;

    // 0x180d3ef68: mov r13, rdx
    r13 = v4255;

    // 0x180d3ef96: mov r9, rsi
    r9 = v4190;

    // 0x180d3f00b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4314;

    // 0x180d3f020: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4386;

    // 0x180d3f035: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4458;

    // 0x180d3f04a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4530;

    // 0x180d3f0ce: mov rax, qword ptr [rbp - 0x80]
    rax = v4190;

    // 0x180d3f10a: mov r13, qword ptr [rbp - 0x38]
    r13 = v4626;

    // 0x180d3f10e: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4656;

    // 0x180d3f119: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5068;

    // 0x180d3f1c2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3138;

    // 0x180d3f1d6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4558;

    // 0x180d3f1dd: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5779;

    // 0x180d3f1f0: imul rax, qword ptr [rbp - 0x70]
    rax = v5799;

    // 0x180d3f219: mov rax, qword ptr [rbp - 0x88]
    rax = v3693;

    // 0x180d3f22a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5155;

    // 0x180d3f230: mov rax, rcx
    rax = v5876;

    // 0x180d3f237: mov r8, rax
    r8 = v5884;

    // 0x180d3f246: mov r9, rsi
    r9 = v5880;

    // 0x180d3f2e1: mov rax, qword ptr [rbp - 0xa8]
    rax = v4791;

    // 0x180d3f31d: mov rax, qword ptr [rbp - 0x50]
    rax = v5155;

    // 0x180d3f326: mov rax, qword ptr [rbp - 0x38]
    rax = v5884;

    // 0x180d3f3d5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4558;

    // 0x180d3f3dc: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6550;

    // 0x180d3f3ef: imul rax, qword ptr [rbp - 0x70]
    rax = v6570;

    // 0x180d3f3fe: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5189;

    // 0x180d3f405: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5172;

    // 0x180d3f40f: mov r9, rcx
    r9 = v6621;

    // 0x180d3f41d: mov rbx, rsi
    rbx = v6617;

    // 0x180d3f4c8: mov rax, qword ptr [rbp - 0x48]
    rax = v5172;

    // 0x180d3f4cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5189;

    // 0x180d3f558: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4882;

    // 0x180d3f58f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5827;

    // 0x180d3f5b9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6598;

    // 0x180d3f5de: mov r12, qword ptr [rbp - 0x78]
    r12 = v4558;

    // 0x180d3f5e6: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7336;

    // 0x180d3f5eb: mov r15, qword ptr [rbp - 0x40]
    r15 = v4582;

    // 0x180d3f5fc: mov r13, qword ptr [rbp - 0x70]
    r13 = v3508;

    // 0x180d3f600: imul rcx, r13
    rcx = v7352;

    // 0x180d3f60c: mov r14, qword ptr [rbp - 0x68]
    r14 = v5206;

    // 0x180d3f6e3: mov r10, qword ptr [rbp - 0x58]
    r10 = v3138;

    // 0x180d3f6f7: mov rdx, r12
    rdx = v7334;

    // 0x180d3f6fd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7737;

    // 0x180d3f708: imul rax, r13
    rax = v7757;

    // 0x180d3f731: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3253;

    // 0x180d3f738: xor rsi, rdx
    rsi = v7813;

    // 0x180d3f73f: mov rcx, rsi
    rcx = v7824;

    // 0x180d3f746: mov rdi, rsi
    rdi = v7824;

    // 0x180d3f76b: mov rsi, rdi
    rsi = v7881;

    // 0x180d3f778: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3706;

    // 0x180d3f77f: mov rdx, rdi
    rdx = v7889;

    // 0x180d3f782: xor rdx, rax
    rdx = v7887;

    // 0x180d3f789: mov rcx, rdx
    rcx = v7900;

    // 0x180d3f790: mov r8, rdx
    r8 = v7900;

    // 0x180d3f7a1: mov r9, rsi
    r9 = v7929;

    // 0x180d3f7b9: mov rsi, rdi
    rsi = v7889;

    // 0x180d3f7bc: xor rsi, rdx
    rsi = v7960;

    // 0x180d3f7c3: mov rcx, rsi
    rcx = v7971;

    // 0x180d3f7ca: mov rax, rsi
    rax = v7971;

    // 0x180d3f7f3: mov r13, r10
    r13 = v7716;

    // 0x180d3f811: mov rdx, r12
    rdx = v8051;

    // 0x180d3f814: sub rdx, rsi
    rdx = v8053;

    // 0x180d3f83a: mov r9, rdi
    r9 = v7889;

    // 0x180d3f83d: xor r9, r8
    r9 = v8093;

    // 0x180d3f844: mov rcx, r9
    rcx = v8104;

    // 0x180d3f84b: mov r10, r9
    r10 = v8104;

    // 0x180d3f880: mov r10, rdi
    r10 = v7889;

    // 0x180d3f883: xor r10, r9
    r10 = v8177;

    // 0x180d3f88a: mov rcx, r10
    rcx = v8188;

    // 0x180d3f891: mov r11, r10
    r11 = v8188;

    // 0x180d3f8bd: mov r10, rcx
    r10 = v8249;

    // 0x180d3f8ca: mov r9, rdi
    r9 = v7889;

    // 0x180d3f8cd: xor r9, r8
    r9 = v8258;

    // 0x180d3f8d4: mov rcx, r9
    rcx = v8269;

    // 0x180d3f8db: mov r11, r9
    r11 = v8269;

    // 0x180d3f8fa: add rdx, rsi
    rdx = v8021;

    // 0x180d3f8fd: mov rcx, r11
    rcx = v8327;

    // 0x180d3f900: sub rcx, rdx
    rcx = v8353;

    // 0x180d3f910: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3862;

    // 0x180d3f928: mov r9, rcx
    r9 = v8391;

    // 0x180d3f93c: xor rdi, rsi
    rdi = v8411;

    // 0x180d3f943: mov rcx, rdi
    rcx = v8420;

    // 0x180d3f94a: mov r8, rdi
    r8 = v8420;

    // 0x180d3f951: shr r8, cl
    r8 = v8435;

    // 0x180d3f96d: add rax, rdx
    rax = v8345;

    // 0x180d3f970: mov rcx, r8
    rcx = v8460;

    // 0x180d3f973: sub rcx, rax
    rcx = v8490;

    // 0x180d3f98d: mov r8, qword ptr [rbp - 0x148]
    r8 = v2865;

    // 0x180d3f99b: mov rcx, r8
    rcx = v8521;

    // 0x180d3f9a2: mov rsi, r8
    rsi = v8521;

    // 0x180d3f9ac: mov r15, qword ptr [rbp - 0x90]
    r15 = v3172;

    // 0x180d3f9da: mov r8, rsi
    r8 = v8581;

    // 0x180d3f9dd: sub r8, r14
    r8 = v8605;

    // 0x180d3f9ea: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3665;

    // 0x180d3f9f1: mov r11, rsi
    r11 = v8617;

    // 0x180d3f9f4: xor r11, r10
    r11 = t2;

    // 0x180d3f9f7: imul r11, r10
    r11 = t3;

    // 0x180d3f9fb: mov rcx, r11
    rcx = v8628;

    // 0x180d3f9fe: shr rcx, 0x3c
    rcx = t4;

    // 0x180d3fa02: mov r9, r11
    r9 = v8628;

    // 0x180d3fa05: shr r9, 0x20
    r9 = t5;

    // 0x180d3fa09: shr r9, cl
    r9 = t6;

    // 0x180d3fa19: xor r9, r11
    r9 = t7;

    // 0x180d3fa1c: imul r9, r10
    r9 = t8;

    // 0x180d3fa2a: mov r11, rsi
    r11 = v8617;

    // 0x180d3fa2d: xor r11, r10
    r11 = t9;

    // 0x180d3fa30: imul r11, r10
    r11 = t10;

    // 0x180d3fa34: mov rcx, r11
    rcx = v8689;

    // 0x180d3fa37: shr rcx, 0x3c
    rcx = t11;

    // 0x180d3fa3b: mov r8, r11
    r8 = v8689;

    // 0x180d3fa3e: shr r8, 0x20
    r8 = t12;

    // 0x180d3fa42: shr r8, cl
    r8 = t13;

    // 0x180d3fa45: xor r8, r11
    r8 = t14;

    // 0x180d3fa48: imul r8, r10
    r8 = t15;

    // 0x180d3fa4c: xor r8, r9
    r8 = t16;

    // 0x180d3fa59: mov r11, rsi
    r11 = v8617;

    // 0x180d3fa5c: xor r11, r10
    r11 = t17;

    // 0x180d3fa5f: imul r11, r10
    r11 = t18;

    // 0x180d3fa63: mov rcx, r11
    rcx = v8747;

    // 0x180d3fa66: shr rcx, 0x3c
    rcx = t19;

    // 0x180d3fa6a: mov rbx, r11
    rbx = v8747;

    // 0x180d3fa6d: shr rbx, 0x20
    rbx = t20;

    // 0x180d3fa71: shr rbx, cl
    rbx = t21;

    // 0x180d3fa7e: xor rcx, r8
    rcx = t22;

    // 0x180d3fa81: xor rbx, r11
    rbx = t23;

    // 0x180d3fa84: imul rbx, r10
    rbx = t24;

    // 0x180d3fa88: xor rbx, r9
    rbx = t25;

    // 0x180d3fa95: xor r8, rbx
    r8 = t26;

    // 0x180d3faa9: add r14, rdx
    r14 = v8812;

    // 0x180d3faac: sub r12, r14
    r12 = v8051;

    // 0x180d3fabe: or r8, rcx
    r8 = t27;

    // 0x180d3fac1: sete bl
    rbx = t28;

    // 0x180d3face: mov r10, rsi
    r10 = v8617;

    // 0x180d3fad1: xor r10, r8
    r10 = t29;

    // 0x180d3fad4: imul r10, r8
    r10 = t30;

    // 0x180d3fad8: mov rcx, r10
    rcx = v8880;

    // 0x180d3fadb: shr rcx, 0x3c
    rcx = t31;

    // 0x180d3fadf: mov r11, r10
    r11 = v8880;

    // 0x180d3fae2: shr r11, 0x20
    r11 = t32;

    // 0x180d3fae6: shr r11, cl
    r11 = t33;

    // 0x180d3fae9: xor r11, r10
    r11 = t34;

    // 0x180d3faec: imul r11, r8
    r11 = t35;

    // 0x180d3faf3: xor r11, r9
    r11 = t36;

    // 0x180d3fb09: sete r8b
    r8 = t37;

    // 0x180d3fb13: mov r11, r8
    r11 = v8950;

    // 0x180d3fb20: mov r10, rsi
    r10 = v8617;

    // 0x180d3fb23: xor r10, r8
    r10 = t38;

    // 0x180d3fb26: imul r10, r8
    r10 = t39;

    // 0x180d3fb2a: mov rcx, r10
    rcx = v8970;

    // 0x180d3fb2d: shr rcx, 0x3c
    rcx = t40;

    // 0x180d3fb31: mov rsi, r10
    rsi = v8970;

    // 0x180d3fb34: shr rsi, 0x20
    rsi = t41;

    // 0x180d3fb38: shr rsi, cl
    rsi = t42;

    // 0x180d3fb3b: xor rsi, r10
    rsi = t43;

    // 0x180d3fb3e: imul rsi, r8
    rsi = t44;

    // 0x180d3fb42: xor rsi, r9
    rsi = t45;

    // 0x180d3fb4c: mov rcx, rsi
    rcx = v9010;

    // 0x180d3fb4f: sub rcx, rax
    rcx = v9028;

    // 0x180d3fb52: sub rcx, rdi
    rcx = v9030;

    // 0x180d3fb55: sub rcx, rdx
    rcx = v9038;

    // 0x180d3fb58: sub rcx, r12
    rcx = v9046;

    // 0x180d3fb65: add rax, rcx
    rax = t46;

    // 0x180d3fb68: add r14, qword ptr [rbp - 0x150]
    r14 = v3652;

    // 0x180d3fb6f: add r14, r12
    r14 = v9072;

    // 0x180d3fb8a: add rcx, rax
    rcx = v9090;

    // 0x180d3fb9e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3138;

    // 0x180d3fba5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3678;

    // 0x180d3fbac: sub rax, rdx
    rax = t47;

    // 0x180d3fbb9: add rcx, rax
    rcx = t48;

    // 0x180d3fbc1: add rdx, rcx
    rdx = v9143;

    // 0x180d3fbce: sub r8, rdx
    r8 = t49;

    // 0x180d3fbd9: add rdx, r8
    rdx = v9167;

    // 0x180d3fbdc: add r8, rcx
    r8 = v9163;

    // 0x180d3fbdf: or r11, r15
    r11 = v8843;

    // 0x180d3fbe2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8552;

    // 0x180d3fbe9: mov rax, rsi
    rax = v9212;

    // 0x180d3fbec: or rax, r11
    rax = v9205;

    // 0x180d3fc04: add r8, rdx
    r8 = v9189;

    // 0x180d3fc10: mov r8, rdi
    r8 = v9134;

    // 0x180d3fc19: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3693;

    // 0x180d3fc20: mov rax, rdi
    rax = v9295;

    // 0x180d3fc45: mov rax, r11
    rax = v9205;

    // 0x180d3fc48: or rax, qword ptr [rbp - 0x118]
    rax = v3255;

    // 0x180d3fc53: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4003;

    // 0x180d3fc61: or rdi, rax
    rdi = v9344;

    // 0x180d3fc64: or rdi, rsi
    rdi = v9351;

    // 0x180d3fc67: imul rdi, rdx
    rdi = v9318;

    // 0x180d3fc82: mov r9, qword ptr [rbp - 0x128]
    r9 = v3253;

    // 0x180d3fc89: sub rax, r9
    rax = v9390;

    // 0x180d3fc99: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5189;

    // 0x180d3fc9f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5155;

    // 0x180d3fca5: add rax, rax
    rax = v9423;

    // 0x180d3fca8: mov r11, rcx
    r11 = v9421;

    // 0x180d3fcab: mov rsi, rcx
    rsi = v9421;

    // 0x180d3fcae: sub r11, rax
    r11 = v9438;

    // 0x180d3fcb1: mov rcx, rdx
    rcx = v9417;

    // 0x180d3fcbf: sub r12, rax
    r12 = v9452;

    // 0x180d3fcc9: mov r10, qword ptr [rbp - 0x80]
    r10 = v4190;

    // 0x180d3fccd: mov rsi, r10
    rsi = v9484;

    // 0x180d3fcd0: add rsi, r11
    rsi = v9442;

    // 0x180d3fcd3: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4255;

    // 0x180d3fcda: add rdx, rdi
    rdx = v9496;

    // 0x180d3fcdd: mov r8, qword ptr [rbp - 0x48]
    r8 = v5172;

    // 0x180d3fce1: add rdx, r8
    rdx = v9506;

    // 0x180d3fcea: add rcx, r8
    rcx = v9506;

    // 0x180d3fced: add rcx, r11
    rcx = v9442;

    // 0x180d3fcf8: sub rcx, r8
    rcx = v9533;

    // 0x180d3fd01: add rcx, rcx
    rcx = v9573;

    // 0x180d3fd04: add r11, rdx
    r11 = v9508;

    // 0x180d3fd07: sub r11, r8
    r11 = v9588;

    // 0x180d3fd0e: mov rdi, r11
    rdi = v9596;

    // 0x180d3fd11: sub rdi, rcx
    rdi = v9615;

    // 0x180d3fd1e: mov r10, qword ptr [rbp - 0x68]
    r10 = v5206;

    // 0x180d3fd26: add r13, rsi
    r13 = v9488;

    // 0x180d3fd29: add rdx, rsi
    rdx = v9488;

    // 0x180d3fd2c: sub rdx, r8
    rdx = v9655;

    // 0x180d3fd2f: sub rdx, rcx
    rdx = v9663;

    // 0x180d3fd36: sub r13, rax
    r13 = v9647;

    // 0x180d3fd39: add rdi, rdi
    rdi = v9636;

    // 0x180d3fd3c: mov r12, rdx
    r12 = v9671;

    // 0x180d3fd3f: sub rdx, rdi
    rdx = v9671;

    // 0x180d3fd42: sub r13, rdi
    r13 = v9681;

    // 0x180d3fd45: mov r15, rdx
    r15 = v9699;

    // 0x180d3fd4b: add rdx, rdx
    rdx = v9717;

    // 0x180d3fd4e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5884;

    // 0x180d3fd54: add rax, r13
    rax = v9734;

    // 0x180d3fd57: sub rax, rdx
    rax = v9736;

    // 0x180d3fd5a: mov r11, r13
    r11 = v9707;

    // 0x180d3fd5d: sub r11, rdx
    r11 = v9752;

    // 0x180d3fd65: add rdx, rdx
    rdx = v9764;

    // 0x180d3fd68: mov r10, rax
    r10 = v9744;

    // 0x180d3fd6b: sub rax, rdx
    rax = v9744;

    // 0x180d3fd78: mov rsi, rax
    rsi = v9781;

    // 0x180d3fd83: mov rdi, rax
    rdi = v9810;

    // 0x180d3fd8e: add r14, r9
    r14 = v9397;

    // 0x180d3fd98: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9533;

    // 0x180d3fd9c: mov r8, rbx
    r8 = v9851;

    // 0x180d3fdac: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9554;

    // 0x180d3fdb3: mov r14, qword ptr [rbp - 0x40]
    r14 = v9596;

    // 0x180d3fdba: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9617;

    // 0x180d3fdde: mov r10, rsi
    r10 = v9948;

    // 0x180d3fdea: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9452;

    // 0x180d3fe1d: mov r8, r9
    r8 = v9884;

    // 0x180d3fe20: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9891;

    // 0x180d3fe36: mov r9, qword ptr [rbp - 0x38]
    r9 = v9916;

    // 0x180d3fe59: mov r9, qword ptr [rbp - 0x10]
    r9 = v7785;

    // 0x180d3fe5d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7855;

    // 0x180d3fe7b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9957;

    // 0x180d3fe85: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9596;

    // 0x180d3fea1: mov r11, qword ptr [rbp - 0x160]
    r11 = v2673;

    // 0x180d3fea8: mov r13, qword ptr [rbp - 0xd0]
    r13 = v9113;

    // 0x180d3feb2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9257;

    // 0x180d3fec0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9369;

    // 0x180d3fed8: or rdx, rax
    rdx = v10177;

    // 0x180d3fee5: mov r8, qword ptr [rbp - 0x148]
    r8 = v2865;

    // 0x180d3feec: mov rsi, r8
    rsi = v10319;

    // 0x180d3fef6: mov rcx, rsi
    rcx = v10330;

    // 0x180d3fefd: mov rdi, rsi
    rdi = v10330;

    // 0x180d3ff18: mov rsi, r8
    rsi = v10319;

    // 0x180d3ff22: mov rcx, rsi
    rcx = v10381;

    // 0x180d3ff25: mov r8, rsi
    r8 = v10381;

    // 0x180d3ff66: mov r10, qword ptr [rbp - 0x88]
    r10 = v9832;

    // 0x180d3ff6d: sub rdx, r10
    rdx = v10445;

    // 0x180d3ff70: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8298;

    // 0x180d3ff7c: sub rax, rcx
    rax = v10439;

    // 0x180d3ff7f: mov r15, qword ptr [rbp - 0x98]
    r15 = v8391;

    // 0x180d3ff8e: sub r8, rcx
    r8 = v10481;

    // 0x180d3ff91: sub r8, rax
    r8 = v10485;

    // 0x180d3ffa1: mov r8, qword ptr [rbp - 0x58]
    r8 = v3138;

    // 0x180d3ffad: mov r9, qword ptr [rbp - 0x128]
    r9 = v3253;

    // 0x180d3ffbf: or r8, r9
    r8 = v10537;

    // 0x180d3ffc6: sub r8, r10
    r8 = v10546;

    // 0x180d3ffc9: sub r8, rdx
    r8 = v10550;

    // 0x180d3ffcc: add rcx, rax
    rcx = v10477;

    // 0x180d3ffcf: sub r8, rax
    r8 = v10558;

    // 0x180d3ffd2: mov r12, qword ptr [rbp - 0x90]
    r12 = v8552;

    // 0x180d3ffdd: add rcx, rdi
    rcx = v10584;

    // 0x180d3ffe0: sub r8, rdi
    r8 = v10574;

    // 0x180d3ffeb: add r8, rcx
    r8 = v10588;

    // 0x180d40003: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3598;

    // 0x180d4001c: mov r8, qword ptr [rbp - 0x20]
    r8 = v8038;

    // 0x180d40020: or r8, rbx
    r8 = v10459;

    // 0x180d40023: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8460;

    // 0x180d4002a: sub r9, rax
    r9 = v10658;

    // 0x180d4002d: mov r10, qword ptr [rbp - 0x150]
    r10 = v3652;

    // 0x180d40034: lea rsi, [r10 + rax]
    rsi = v10668;

    // 0x180d4004f: lea rax, [rcx + rdx]
    rax = v10682;

    // 0x180d4005b: sub r9, r8
    r9 = v10660;

    // 0x180d4005e: mov r14, r9
    r14 = v10694;

    // 0x180d4006e: sub rdi, r8
    rdi = v10674;

    // 0x180d40071: add r8, rsi
    r8 = v10670;

    // 0x180d40074: mov r14, r15
    r14 = v10475;

    // 0x180d4007b: sub rdi, r9
    rdi = v10714;

    // 0x180d4007e: add r8, r9
    r8 = v10722;

    // 0x180d4008e: mov r15, qword ptr [rbp - 0x110]
    r15 = v9216;

    // 0x180d40099: add rsi, rdi
    rsi = v10754;

    // 0x180d400b5: mov r8, qword ptr [rbp - 0x108]
    r8 = v8581;

    // 0x180d400bc: sub r8, rsi
    r8 = v10801;

    // 0x180d400d0: add rdi, rsi
    rdi = v10797;

    // 0x180d400d3: mov rsi, rdi
    rsi = v10825;

    // 0x180d400e1: mov r8, qword ptr [rbp - 0x100]
    r8 = v9010;

    // 0x180d400e8: sub r8, rdi
    r8 = v10847;

    // 0x180d400eb: sub r8, rsi
    r8 = v10849;

    // 0x180d400ee: mov r9, r8
    r9 = v10857;

    // 0x180d400fb: add r8, r9
    r8 = t50;

    // 0x180d40106: add rdi, r10
    rdi = v10668;

    // 0x180d40109: add rdi, rsi
    rdi = v10881;

    // 0x180d40119: add rsi, r8
    rsi = v10899;

    // 0x180d40123: sub rcx, rax
    rcx = v10645;

    // 0x180d40130: add rsi, rcx
    rsi = v10934;

    // 0x180d40137: sub rcx, rsi
    rcx = v10926;

    // 0x180d4013a: add rcx, rdx
    rcx = v10682;

    // 0x180d40141: add rax, qword ptr [rbp - 0x168]
    rax = v3633;

    // 0x180d40148: add rax, rsi
    rax = v10968;

    // 0x180d4014b: add rax, rcx
    rax = v10976;

    // 0x180d4015e: mov r12, r11
    r12 = v10246;

    // 0x180d40168: pop rbp
    rbp = v2057;

    // 0x180e12870: mov rbp, rsp
    rbp = v11025;

    // 0x180e1287a: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180e12883: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e12895: mov rax, rdx
    rax = v11060;

    // 0x180e12898: and rax, rsi
    rax = t51;

    // 0x180e1289b: lea rcx, [rdx + 0x60]
    rcx = t52;

    // 0x180e1289f: and rcx, rsi
    rcx = t53;

    // 0x180e128a2: mov rsi, rdx
    rsi = v11060;

    // 0x180e128a5: mov r10, rdx
    r10 = v11060;

    // 0x180e128a8: shr rsi, 0x24
    rsi = t54;

    // 0x180e128b6: adc esi, 0
    rsi = t55;

    // 0x180e128b9: mov r13, qword ptr [r12 + 0x198]
    r13 = v10768;

    // 0x180e128c1: shl rsi, 0x24
    rsi = t56;

    // 0x180e128c5: or rsi, rcx
    rsi = t57;

    // 0x180e1292a: sub rcx, rsi
    rcx = t58;

    // 0x180e1292d: mov r9, rcx
    r9 = v11245;

    // 0x180e1293a: mov rdi, r8
    rdi = v11047;

    // 0x180e1293d: xor rdi, rsi
    rdi = t59;

    // 0x180e12940: imul rdi, rsi
    rdi = t60;

    // 0x180e12944: mov rcx, rdi
    rcx = v11266;

    // 0x180e12947: shr rcx, 0x3c
    rcx = t61;

    // 0x180e1294b: mov rdx, rdi
    rdx = v11266;

    // 0x180e1294e: shr rdx, 0x20
    rdx = t62;

    // 0x180e12952: shr rdx, cl
    rdx = t63;

    // 0x180e12960: xor rdx, rdi
    rdx = t64;

    // 0x180e12963: imul rdx, rsi
    rdx = t65;

    // 0x180e12971: mov rsi, r8
    rsi = v11047;

    // 0x180e12974: xor rsi, rax
    rsi = t66;

    // 0x180e12977: imul rsi, rax
    rsi = t67;

    // 0x180e1297b: mov rcx, rsi
    rcx = v11334;

    // 0x180e1297e: shr rcx, 0x3c
    rcx = t68;

    // 0x180e12982: mov rdi, rsi
    rdi = v11334;

    // 0x180e12985: shr rdi, 0x20
    rdi = t69;

    // 0x180e12989: shr rdi, cl
    rdi = t70;

    // 0x180e1298c: xor rdi, rsi
    rdi = t71;

    // 0x180e1298f: imul rdi, rax
    rdi = t72;

    // 0x180e12993: xor rdx, rdi
    rdx = t73;

    // 0x180e12996: mov r9, rdi
    r9 = v11370;

    // 0x180e129a3: xor rax, rdx
    rax = t74;

    // 0x180e129b0: mov rdi, r8
    rdi = v11047;

    // 0x180e129b3: xor rdi, rsi
    rdi = t75;

    // 0x180e129b6: imul rdi, rsi
    rdi = t76;

    // 0x180e129ba: mov rcx, rdi
    rcx = v11403;

    // 0x180e129bd: shr rcx, 0x3c
    rcx = t77;

    // 0x180e129c1: mov rdx, rdi
    rdx = v11403;

    // 0x180e129c4: shr rdx, 0x20
    rdx = t78;

    // 0x180e129c8: shr rdx, cl
    rdx = t79;

    // 0x180e129cb: xor rdx, rdi
    rdx = t80;

    // 0x180e129ce: imul rdx, rsi
    rdx = t81;

    // 0x180e129d2: xor rdx, r9
    rdx = t82;

    // 0x180e129d5: mov r11, r9
    r11 = v11381;

    // 0x180e129e6: xor r8, rsi
    r8 = t83;

    // 0x180e129e9: imul r8, rsi
    r8 = t84;

    // 0x180e129ed: mov rcx, r8
    rcx = v11472;

    // 0x180e129f0: shr rcx, 0x3c
    rcx = t85;

    // 0x180e129f4: mov r9, r8
    r9 = v11472;

    // 0x180e129f7: shr r9, 0x20
    r9 = t86;

    // 0x180e129fb: shr r9, cl
    r9 = t87;

    // 0x180e12a08: xor rdi, rdx
    rdi = t88;

    // 0x180e12a0b: xor r9, r8
    r9 = t89;

    // 0x180e12a0e: imul r9, rsi
    r9 = t90;

    // 0x180e12a12: xor r9, r11
    r9 = t91;

    // 0x180e12a1f: xor r8, r9
    r8 = t92;

    // 0x180e12a22: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10608;

    // 0x180e12a34: mov r9, rcx
    r9 = v11537;

    // 0x180e12a37: mov rbx, rcx
    rbx = v11537;

    // 0x180e12a3a: xor r9, rsi
    r9 = v11539;

    // 0x180e12a41: mov rcx, r9
    rcx = v11552;

    // 0x180e12a48: mov rdx, r9
    rdx = v11552;

    // 0x180e12a5f: mov r11, rbx
    r11 = v11543;

    // 0x180e12a62: xor r11, r9
    r11 = v11588;

    // 0x180e12a69: mov rcx, r11
    rcx = v11599;

    // 0x180e12a70: mov r15, r11
    r15 = v11599;

    // 0x180e12aaa: mov r9, rbx
    r9 = v11543;

    // 0x180e12ab4: xor r9, rdx
    r9 = v11679;

    // 0x180e12abb: mov rcx, r9
    rcx = v11701;

    // 0x180e12ac2: mov r11, r9
    r11 = v11701;

    // 0x180e12afb: mov r11, rbx
    r11 = v11543;

    // 0x180e12afe: xor r11, rdx
    r11 = v11777;

    // 0x180e12b05: mov rcx, r11
    rcx = v11788;

    // 0x180e12b0c: mov rbx, r11
    rbx = v11788;

    // 0x180e12b1d: or rdi, rax
    rdi = t93;

    // 0x180e12b25: or rdi, r8
    rdi = t94;

    // 0x180e12b28: sete al
    rax = t95;

    // 0x180e12b70: mov rdx, r10
    rdx = v11084;

    // 0x180e12b73: xor rdx, r12
    rdx = t96;

    // 0x180e12b76: imul rdx, r12
    rdx = t97;

    // 0x180e12b7a: mov rcx, rdx
    rcx = v11946;

    // 0x180e12b7d: shr rcx, 0x3c
    rcx = t98;

    // 0x180e12b81: mov rdi, rdx
    rdi = v11946;

    // 0x180e12b84: shr rdi, 0x20
    rdi = t99;

    // 0x180e12b88: shr rdi, cl
    rdi = t100;

    // 0x180e12b95: mov r8, r10
    r8 = v11084;

    // 0x180e12b98: xor r8, r11
    r8 = t101;

    // 0x180e12b9b: imul r8, r11
    r8 = t102;

    // 0x180e12b9f: mov rcx, r8
    rcx = v11986;

    // 0x180e12ba2: shr rcx, 0x3c
    rcx = t103;

    // 0x180e12ba6: mov rax, r8
    rax = v11986;

    // 0x180e12ba9: shr rax, 0x20
    rax = t104;

    // 0x180e12bad: shr rax, cl
    rax = t105;

    // 0x180e12bb0: xor rdi, rdx
    rdi = t106;

    // 0x180e12bb3: imul rdi, r12
    rdi = t107;

    // 0x180e12bb7: xor rax, r8
    rax = t108;

    // 0x180e12bba: imul rax, r11
    rax = t109;

    // 0x180e12bbe: xor rdi, rax
    rdi = t110;

    // 0x180e12bc1: mov rdx, rax
    rdx = v12033;

    // 0x180e12bce: xor rax, rdi
    rax = t111;

    // 0x180e12bdb: mov r8, r10
    r8 = v11084;

    // 0x180e12be2: xor r8, rdi
    r8 = t112;

    // 0x180e12be5: imul r8, rdi
    r8 = t113;

    // 0x180e12be9: mov rcx, r8
    rcx = v12077;

    // 0x180e12bec: shr rcx, 0x3c
    rcx = t114;

    // 0x180e12bf0: mov r11, r8
    r11 = v12077;

    // 0x180e12bf3: shr r11, 0x20
    r11 = t115;

    // 0x180e12bf7: shr r11, cl
    r11 = t116;

    // 0x180e12bfa: xor r11, r8
    r11 = t117;

    // 0x180e12bfd: imul r11, rdi
    r11 = t118;

    // 0x180e12c01: xor r11, rdx
    r11 = t119;

    // 0x180e12c12: xor rcx, r11
    rcx = t120;

    // 0x180e12c1b: or rcx, rax
    rcx = t121;

    // 0x180e12c1e: sete al
    rax = t122;

    // 0x180e12c2b: mov r11, r10
    r11 = v11084;

    // 0x180e12c2e: xor r11, r8
    r11 = t123;

    // 0x180e12c31: imul r11, r8
    r11 = t124;

    // 0x180e12c35: mov rcx, r11
    rcx = v12173;

    // 0x180e12c38: shr rcx, 0x3c
    rcx = t125;

    // 0x180e12c3c: mov r12, r11
    r12 = v12173;

    // 0x180e12c3f: shr r12, 0x20
    r12 = t126;

    // 0x180e12c43: shr r12, cl
    r12 = t127;

    // 0x180e12c46: xor r12, r11
    r12 = t128;

    // 0x180e12c49: imul r12, r8
    r12 = t129;

    // 0x180e12c4d: and al, bl
    rax = t130;

    // 0x180e12c4f: xor r12, rdx
    r12 = t131;

    // 0x180e12c64: sete cl
    rcx = t132;

    // 0x180e12c73: or r9, qword ptr [rbp - 0x30]
    r9 = v11775;

    // 0x180e12c7a: or r14, rsi
    r14 = v11677;

    // 0x180e12c85: or rcx, rax
    rcx = v12282;

    // 0x180e12c8f: or r14, rcx
    r14 = v12275;

    // 0x180e12c9c: imul rax, r14
    rax = v12320;

    // 0x180e12ca0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v11010;

    // 0x180e12ca7: mov r11, qword ptr [r14 + 0x38]
    r11 = v2050;

    // 0x180e12cb5: mov rdi, r11
    rdi = v12328;

    // 0x180e12cb8: xor rdi, rdx
    rdi = t133;

    // 0x180e12cbb: imul rdi, rdx
    rdi = t134;

    // 0x180e12cbf: mov rcx, rdi
    rcx = v12341;

    // 0x180e12cc2: shr rcx, 0x3c
    rcx = t135;

    // 0x180e12cc6: mov rsi, rdi
    rsi = v12341;

    // 0x180e12cc9: shr rsi, 0x20
    rsi = t136;

    // 0x180e12ccd: shr rsi, cl
    rsi = t137;

    // 0x180e12cdd: mov rbx, rcx
    rbx = v12372;

    // 0x180e12ce0: xor rsi, rdi
    rsi = t138;

    // 0x180e12ce3: imul rsi, rdx
    rsi = t139;

    // 0x180e12cf1: mov rdi, r11
    rdi = v12328;

    // 0x180e12cf4: xor rdi, rdx
    rdi = t140;

    // 0x180e12cf7: imul rdi, rdx
    rdi = t141;

    // 0x180e12cfb: mov rcx, rdi
    rcx = v12404;

    // 0x180e12cfe: shr rcx, 0x3c
    rcx = t142;

    // 0x180e12d02: mov rax, rdi
    rax = v12404;

    // 0x180e12d05: shr rax, 0x20
    rax = t143;

    // 0x180e12d09: shr rax, cl
    rax = t144;

    // 0x180e12d0c: xor rax, rdi
    rax = t145;

    // 0x180e12d0f: imul rax, rdx
    rax = t146;

    // 0x180e12d13: xor rsi, rax
    rsi = t147;

    // 0x180e12d20: mov r8, r11
    r8 = v12328;

    // 0x180e12d23: xor r8, rdi
    r8 = t148;

    // 0x180e12d26: imul r8, rdi
    r8 = t149;

    // 0x180e12d2a: mov rcx, r8
    rcx = v12462;

    // 0x180e12d2d: shr rcx, 0x3c
    rcx = t150;

    // 0x180e12d31: mov r9, r8
    r9 = v12462;

    // 0x180e12d34: shr r9, 0x20
    r9 = t151;

    // 0x180e12d38: shr r9, cl
    r9 = t152;

    // 0x180e12d45: add rdx, rsi
    rdx = t153;

    // 0x180e12d48: xor r9, r8
    r9 = t154;

    // 0x180e12d4b: imul r9, rdi
    r9 = t155;

    // 0x180e12d4f: xor r9, rax
    r9 = t156;

    // 0x180e12d5c: xor rdi, r9
    rdi = t157;

    // 0x180e12d5f: imul rbx, qword ptr [r14 + 0xf8]
    rbx = v10274;

    // 0x180e12d78: mov rsi, r11
    rsi = v12328;

    // 0x180e12d7b: xor rsi, rbx
    rsi = t158;

    // 0x180e12d7e: imul rsi, rbx
    rsi = t159;

    // 0x180e12d82: mov rcx, rsi
    rcx = v12554;

    // 0x180e12d85: shr rcx, 0x3c
    rcx = t160;

    // 0x180e12d89: mov r8, rsi
    r8 = v12554;

    // 0x180e12d8c: shr r8, 0x20
    r8 = t161;

    // 0x180e12d90: shr r8, cl
    r8 = t162;

    // 0x180e12d93: xor r8, rsi
    r8 = t163;

    // 0x180e12d96: imul r8, rbx
    r8 = t164;

    // 0x180e12d9a: xor r8, rax
    r8 = t165;

    // 0x180e12da7: xor rcx, r8
    rcx = t166;

    // 0x180e12dac: or rcx, rdi
    rcx = t167;

    // 0x180e12daf: sete sil
    rsi = t168;

    // 0x180e12dbd: mov r8, r11
    r8 = v12328;

    // 0x180e12dc0: xor r8, rdi
    r8 = t169;

    // 0x180e12dc3: imul r8, rdi
    r8 = t170;

    // 0x180e12dc7: mov rcx, r8
    rcx = v12637;

    // 0x180e12dca: shr rcx, 0x3c
    rcx = t171;

    // 0x180e12dce: mov r9, r8
    r9 = v12637;

    // 0x180e12dd1: shr r9, 0x20
    r9 = t172;

    // 0x180e12dd5: shr r9, cl
    r9 = t173;

    // 0x180e12dd8: xor r9, r8
    r9 = t174;

    // 0x180e12ddb: imul r9, rdi
    r9 = t175;

    // 0x180e12ddf: xor r9, rax
    r9 = t176;

    // 0x180e12df4: sete al
    rax = t177;

    // 0x180e12df7: and eax, esi
    rax = t178;

    // 0x180e12df9: imul rax, rdx
    rax = t179;

    // 0x180e12dfd: mov rdi, rax
    rdi = v12706;

    // 0x180e12e0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11047;

    // 0x180e12e0e: xor rdx, rax
    rdx = t180;

    // 0x180e12e11: imul rdx, rax
    rdx = t181;

    // 0x180e12e15: mov rcx, rdx
    rcx = v12723;

    // 0x180e12e18: shr rcx, 0x3c
    rcx = t182;

    // 0x180e12e1c: mov r8, rdx
    r8 = v12723;

    // 0x180e12e1f: shr r8, 0x20
    r8 = t183;

    // 0x180e12e23: shr r8, cl
    r8 = t184;

    // 0x180e12e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11856;

    // 0x180e12e3b: and esi, r9d
    rsi = t185;

    // 0x180e12e42: xor r8, rdx
    r8 = t186;

    // 0x180e12e45: imul r8, rax
    r8 = t187;

    // 0x180e12e49: xor r8, qword ptr [rbp - 0x28]
    r8 = t188;

    // 0x180e12e4d: mov r9, r8
    r9 = v12806;

    // 0x180e12e6f: sub r8, rdi
    r8 = t189;

    // 0x180e12e72: add r8, 0xad51
    r8 = t190;

    // 0x180e12e79: imul r8, rcx
    r8 = v12860;

    // 0x180e12e7d: lea rdx, [rdi + r8]
    rdx = t191;

    // 0x180e12e81: mov rcx, r9
    rcx = v12813;

    // 0x180e12e84: sub rcx, rdx
    rcx = t192;

    // 0x180e12e91: add rdi, rcx
    rdi = t193;

    // 0x180e12e94: imul rdi, rsi
    rdi = t194;

    // 0x180e12e98: mov r9b, byte ptr [rbp - 0x80]
    r9 = t195;

    // 0x180e12e9c: mov ecx, r9d
    rcx = t196;

    // 0x180e12e9f: and cl, r13b
    rcx = t197;

    // 0x180e12ea2: add rdx, rdi
    rdx = t198;

    // 0x180e12eaf: sub r12, rdx
    r12 = t199;

    // 0x180e12eba: mov rax, qword ptr [rbp - 0x98]
    rax = v11757;

    // 0x180e12ec5: mov rax, qword ptr [r14]
    rax = v10248;

    // 0x180e12ecc: mov r10, qword ptr [r14 + 8]
    r10 = v2059;

    // 0x180e12ed0: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x180e12edb: mov rax, qword ptr [r14 + 0x80]
    rax = v10261;

    // 0x180e12ee6: mov rax, qword ptr [r14 + 0xf0]
    rax = v2247;

    // 0x180e12ef4: mov rax, qword ptr [r14 + 0x138]
    rax = v2053;

    // 0x180e12eff: mov eax, dword ptr [r14 + 0x178]
    rax = t200;

    // 0x180e12f0a: mov rax, qword ptr [rbp - 0x90]
    rax = v11130;

    // 0x180e12f11: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11297;

    // 0x180e12f26: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11897;

    // 0x180e12f30: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11543;

    // 0x180e12f37: xor r9, rbx
    r9 = v12543;

    // 0x180e12f3e: mov rcx, r9
    rcx = v13081;

    // 0x180e12f45: mov rax, r9
    rax = v13081;

    // 0x180e12f60: mov rcx, rax
    rcx = v13121;

    // 0x180e12f63: sub rcx, rdx
    rcx = t201;

    // 0x180e12f66: sub rcx, r12
    rcx = v13141;

    // 0x180e12f73: add r9, rcx
    r9 = t202;

    // 0x180e12f80: mov rax, qword ptr [rbp - 0x38]
    rax = v11084;

    // 0x180e12f84: xor rax, r14
    rax = t203;

    // 0x180e12f87: imul rax, r14
    rax = t204;

    // 0x180e12f8b: mov rcx, rax
    rcx = v13178;

    // 0x180e12f8e: shr rcx, 0x3c
    rcx = t205;

    // 0x180e12f92: mov r15, rax
    r15 = v13178;

    // 0x180e12f95: shr r15, 0x20
    r15 = t206;

    // 0x180e12f99: shr r15, cl
    r15 = t207;

    // 0x180e12fae: sub rbx, rdx
    rbx = t208;

    // 0x180e12fb1: sub rbx, rsi
    rbx = v13215;

    // 0x180e12fb4: xor r15, rax
    r15 = t209;

    // 0x180e12fb7: imul r15, r14
    r15 = t210;

    // 0x180e12fbb: xor r15, qword ptr [rbp - 0x70]
    r15 = t211;

    // 0x180e12fc3: sub r15, rdx
    r15 = t212;

    // 0x180e12fc6: sub r15, r12
    r15 = v13260;

    // 0x180e12fc9: sub r15, r9
    r15 = v13268;

    // 0x180e12fd1: sub r15, rbx
    r15 = v13276;

    // 0x180e12fde: add rdx, r15
    rdx = t213;

    // 0x180e12fe1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12710;

    // 0x180e12fe8: mov rax, qword ptr [rbp - 0x20]
    rax = v12943;

    // 0x180e12fec: add rax, rcx
    rax = t214;

    // 0x180e12ff3: add r8, rax
    r8 = t215;

    // 0x180e12ff6: add r8, rdi
    r8 = t216;

    // 0x180e12ff9: add r8, rsi
    r8 = v13337;

    // 0x180e12ffc: add r8, rbx
    r8 = v13345;

    // 0x180e13009: add rax, r8
    rax = t217;

    // 0x180e13014: add rax, rdx
    rax = v13363;

    // 0x180e13025: mov rax, qword ptr [rbp - 0xb8]
    rax = v11121;

    // 0x180e1302f: sub r11, rdx
    r11 = t218;

    // 0x180e1303c: add rsi, r11
    rsi = t219;

    // 0x180e13041: mov cl, byte ptr [rbp - 0x68]
    rcx = t220;

    // 0x180e13046: mov bl, byte ptr [rbp - 0x58]
    rbx = t221;

    // 0x180e13049: or bl, cl
    rbx = t221;

    // 0x180e1304b: and bl, al
    rbx = t222;

    // 0x180e1304d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v12295;

    // 0x180e13054: mov rdi, r8
    rdi = v13450;

    // 0x180e13057: or rdi, r13
    rdi = v12928;

    // 0x180e1305a: movzx eax, bl
    rax = t223;

    // 0x180e1305d: mov rcx, rax
    rcx = v13463;

    // 0x180e13060: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13054;

    // 0x180e13064: or rcx, rbx
    rcx = v13465;

    // 0x180e13067: or rcx, rdi
    rcx = v13469;

    // 0x180e13077: imul rsi, rcx
    rsi = t224;

    // 0x180e1307b: add rdi, rsi
    rdi = t225;

    // 0x180e1308c: and rsi, r10
    rsi = t226;

    // 0x180e1308f: add rsi, rsi
    rsi = t227;

    // 0x180e1309c: lea rdx, [r10 + rdi]
    rdx = t228;

    // 0x180e130a0: mov r9, rdx
    r9 = v13535;

    // 0x180e130a3: sub rdx, rsi
    rdx = t229;

    // 0x180e130b0: and r9, r11
    r9 = t230;

    // 0x180e130b3: mov rsi, r10
    rsi = v12956;

    // 0x180e130b6: shr rsi, 0x24
    rsi = t231;

    // 0x180e130ba: shr r10, 0x23
    r10 = t232;

    // 0x180e130be: and r10d, 0xa0c54eb
    r10 = t233;

    // 0x180e130c8: adc esi, 0
    rsi = t234;

    // 0x180e130cb: and rdx, r11
    rdx = t235;

    // 0x180e130d1: sbb esi, r10d
    rsi = t236;

    // 0x180e130d4: add esi, 0xd062a75
    rsi = t237;

    // 0x180e130da: shl rsi, 0x24
    rsi = t238;

    // 0x180e130de: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11047;

    // 0x180e130e2: sub rdx, rdi
    rdx = t239;

    // 0x180e130e5: add rdx, rsi
    rdx = t240;

    // 0x180e130e8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12777;

    // 0x180e130ec: or rsi, qword ptr [rbp - 0x28]
    rsi = t241;

    // 0x180e130f0: imul rsi, rdx
    rsi = t242;

    // 0x180e130f4: mov r10, qword ptr [rbp - 8]
    r10 = v13011;

    // 0x180e130f8: sub r10, rdi
    r10 = t243;

    // 0x180e130fb: sub r10, rsi
    r10 = t244;

    // 0x180e130fe: mov rdx, r10
    rdx = v13678;

    // 0x180e1310c: add rsi, rdx
    rsi = v13664;

    // 0x180e1310f: sub r10, rdx
    r10 = v13678;

    // 0x180e13112: mov rdx, rdi
    rdx = v13637;

    // 0x180e13115: add rdx, rsi
    rdx = t245;

    // 0x180e13118: neg rsi
    rsi = t246;

    // 0x180e1311f: add rdx, rsi
    rdx = v13721;

    // 0x180e13122: sub r10, rsi
    r10 = v13711;

    // 0x180e13129: add r10, rdx
    r10 = v13741;

    // 0x180e1313a: mov r10, qword ptr [rbp - 0x50]
    r10 = v12971;

    // 0x180e1313e: imul rdx, r10
    rdx = t247;

    // 0x180e13142: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13028;

    // 0x180e13146: sub r10, rsi
    r10 = v13782;

    // 0x180e13149: or rax, r13
    rax = v13463;

    // 0x180e1314c: imul rax, r10
    rax = t248;

    // 0x180e13150: sub rdx, rsi
    rdx = v13784;

    // 0x180e13153: add rsi, rax
    rsi = v13805;

    // 0x180e13156: sub rdx, rax
    rdx = t249;

    // 0x180e13159: sub r10, rax
    r10 = t250;

    // 0x180e13160: add rsi, rdx
    rsi = v13817;

    // 0x180e13163: sub r10, rdx
    r10 = v13833;

    // 0x180e1316a: add r10, rsi
    r10 = v13845;

    // 0x180e13171: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11084;

    // 0x180e13175: lea rax, [rsi + 0x50]
    rax = t251;

    // 0x180e13179: and rax, r11
    rax = t252;

    // 0x180e13180: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11086;

    // 0x180e13187: adc edx, 0
    rdx = t253;

    // 0x180e1318a: shl rdx, 0x24
    rdx = t254;

    // 0x180e1318e: or rdx, rax
    rdx = t255;

    // 0x180e13191: mov rax, rsi
    rax = v13884;

    // 0x180e13194: sub rax, rdx
    rax = t256;

    // 0x180e13197: imul rax, rcx
    rax = t257;

    // 0x180e1319b: add rax, rdx
    rax = t258;

    // 0x180e131a2: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11543;

    // 0x180e131bc: mov rcx, r14
    rcx = v13961;

    // 0x180e131e9: mov r13, qword ptr [rbp - 0xd8]
    r13 = v12984;

    // 0x180e131f0: mov rdi, r13
    rdi = v14071;

    // 0x180e131f3: shr rdi, 0x19
    rdi = t259;

    // 0x180e131fd: mov edx, edi
    rdx = t260;

    // 0x180e131ff: and edx, r15d
    rdx = t261;

    // 0x180e13212: lea r8d, [rdi + rax]
    r8 = t262;

    // 0x180e13218: mov esi, r8d
    rsi = t262;

    // 0x180e1321b: sub r8d, eax
    r8 = t262;

    // 0x180e1321e: mov edi, r8d
    rdi = t262;

    // 0x180e13221: shl r8, 0x19
    r8 = t263;

    // 0x180e13225: mov eax, r13d
    rax = t264;

    // 0x180e13228: and eax, 0x1ffffff
    rax = t265;

    // 0x180e1322d: or rax, r8
    rax = t266;

    // 0x180e13230: and esi, r15d
    rsi = t267;

    // 0x180e13233: and edi, r15d
    rdi = t268;

    // 0x180e13236: shr r13, 0x32
    r13 = t269;

    // 0x180e1324a: adc cx, r13w
    rcx = t270;

    // 0x180e1324e: sub ecx, ebx
    rcx = t271;

    // 0x180e13250: shl rcx, 0x32
    rcx = t272;

    // 0x180e13254: mov ebx, eax
    rbx = t273;

    // 0x180e13256: shl ebx, 6
    rbx = t274;

    // 0x180e13259: sub ebx, eax
    rbx = t275;

    // 0x180e13265: and rax, r11
    rax = t276;

    // 0x180e13268: or rax, rcx
    rax = t277;

    // 0x180e13275: and rcx, rax
    rcx = t278;

    // 0x180e13278: shr rax, 0x23
    rax = t279;

    // 0x180e1327c: imul r8d, eax, 0x33
    r8 = t280;

    // 0x180e1328a: mul rdx
    rax = t281;
    rdx = t282;

    // 0x180e1328d: mov rsi, rax
    rsi = v14329;

    // 0x180e13290: mov rdi, rdx
    rdi = v14330;

    // 0x180e1329d: mov rax, rcx
    rax = v14308;

    // 0x180e132a0: mul rdx
    rax = t283;
    rdx = t284;

    // 0x180e132a3: add edi, r8d
    rdi = t285;

    // 0x180e132a6: add edx, ebx
    rdx = t286;

    // 0x180e132a8: add rax, rsi
    rax = t287;

    // 0x180e132ab: adc edx, edi
    rdx = t288;

    // 0x180e132ad: mov edi, eax
    rdi = t289;

    // 0x180e132af: and edi, r15d
    rdi = t290;

    // 0x180e132b2: mov ecx, eax
    rcx = t291;

    // 0x180e132b4: and ecx, 0x928493
    rcx = t292;

    // 0x180e132ba: add ecx, ecx
    rcx = t293;

    // 0x180e132bc: lea r10d, [rax + 0x1928493]
    r10 = t294;

    // 0x180e132c3: and r10d, r15d
    r10 = t295;

    // 0x180e132c6: neg ecx
    rcx = t296;

    // 0x180e132c8: lea r8d, [rax + rcx]
    r8 = t297;

    // 0x180e132cc: add r8d, 0x1928493
    r8 = t298;

    // 0x180e132d3: and r8d, r15d
    r8 = t299;

    // 0x180e132d6: mov rcx, rax
    rcx = v14365;

    // 0x180e132d9: shr rcx, 0x19
    rcx = t300;

    // 0x180e132dd: mov esi, ecx
    rsi = t301;

    // 0x180e132df: and esi, r15d
    rsi = t302;

    // 0x180e132e2: mov r9, rax
    r9 = v14365;

    // 0x180e132e5: shr r9, 0x18
    r9 = t303;

    // 0x180e132e9: and r9d, 0x193bcff
    r9 = t304;

    // 0x180e132f5: seta bl
    rbx = t305;

    // 0x180e132fb: adc ecx, 0x1c9de7f
    rcx = t306;

    // 0x180e13301: mov r12d, ecx
    r12 = t306;

    // 0x180e13304: sub r12d, r9d
    r12 = t307;

    // 0x180e13307: sub r12d, ebx
    r12 = t308;

    // 0x180e1330a: mov r10d, r12d
    r10 = t308;

    // 0x180e1330d: shl r12, 0x19
    r12 = t309;

    // 0x180e13311: or r12, r8
    r12 = t310;

    // 0x180e13314: shl edx, 0xe
    rdx = t311;

    // 0x180e13317: mov r8, rax
    r8 = v14365;

    // 0x180e1331a: shr r8, 0x32
    r8 = t312;

    // 0x180e1331e: or r8d, edx
    r8 = t313;

    // 0x180e13321: and r10d, r15d
    r10 = t314;

    // 0x180e13324: and ecx, r15d
    rcx = t315;

    // 0x180e13327: shr rax, 0x31
    rax = t316;

    // 0x180e1332b: and eax, 0x20af
    rax = t317;

    // 0x180e13330: add r9d, ebx
    r9 = t318;

    // 0x180e13333: neg r9d
    r9 = t319;

    // 0x180e1333f: sete dl
    rdx = t320;

    // 0x180e13342: and edx, ebx
    rdx = t321;

    // 0x180e13349: seta dil
    rdi = t322;

    // 0x180e1334d: or edi, edx
    rdi = t323;

    // 0x180e1334f: add edi, eax
    rdi = t324;

    // 0x180e13353: adc r8w, 0
    r8 = t325;

    // 0x180e13358: sub r8d, edi
    r8 = t326;

    // 0x180e1335b: and r12, r11
    r12 = t327;

    // 0x180e1335e: add r8d, 0x1057
    r8 = t328;

    // 0x180e13365: shl r8, 0x32
    r8 = t329;

    // 0x180e13369: sub r12, r14
    r12 = v14717;

    // 0x180e1336c: add r12, r8
    r12 = t330;

    // 0x180e1336f: mov rdx, r14
    rdx = v13961;

    // 0x180e13372: mov rax, r14
    rax = v13961;

    // 0x180e1339c: sub rax, r12
    rax = v14803;

    // 0x180e133ac: add rcx, rax
    rcx = v14815;

    // 0x180e133cd: mov r9, qword ptr [rbp - 0x60]
    r9 = v12997;

    // 0x180e133d1: mov rdx, r9
    rdx = v14890;

    // 0x180e133d4: shr rdx, 0x1b
    rdx = t331;

    // 0x180e133ee: lea edi, [r8 + rdx]
    rdi = t332;

    // 0x180e133f5: mov ecx, edi
    rcx = t332;

    // 0x180e133f7: sub edi, r8d
    rdi = t332;

    // 0x180e133fa: mov edx, edi
    rdx = t332;

    // 0x180e133fc: shl rdi, 0x1b
    rdi = t333;

    // 0x180e13400: mov r8, r9
    r8 = v14890;

    // 0x180e13403: mov r14d, r8d
    r14 = t334;

    // 0x180e13406: and r14d, 0x7ffffff
    r14 = t335;

    // 0x180e1340d: or r14, rdi
    r14 = t336;

    // 0x180e1341a: and ecx, edi
    rcx = t337;

    // 0x180e1341c: and edx, edi
    rdx = t338;

    // 0x180e1341e: shr r8, 0x36
    r8 = t339;

    // 0x180e13432: adc si, r8w
    rsi = t340;

    // 0x180e13436: sub esi, edi
    rsi = t341;

    // 0x180e13438: mov rax, rsi
    rax = v15074;

    // 0x180e1343b: shl rax, 0x36
    rax = t342;

    // 0x180e13449: and r14, rcx
    r14 = t343;

    // 0x180e1344c: or r14, rax
    r14 = t344;

    // 0x180e13454: mov rdi, r14
    rdi = v15100;

    // 0x180e13457: and rdi, rax
    rdi = t345;

    // 0x180e1345a: shr r14, 0x1d
    r14 = t346;

    // 0x180e1345e: and r14, rax
    r14 = t347;

    // 0x180e13461: imul r10, r14, 0x1818e353
    r10 = t348;

    // 0x180e1346c: shl r10, 0x1d
    r10 = t349;

    // 0x180e13470: imul rax, rdi, 0x1818e353
    rax = t350;

    // 0x180e1347b: add r10, rax
    r10 = t351;

    // 0x180e1347e: imul rcx, rdi, 0x1210b6a
    rcx = t352;

    // 0x180e13485: mov r13, rcx
    r13 = v15177;

    // 0x180e13488: shl r13, 0x1d
    r13 = t353;

    // 0x180e1348c: add r13, r10
    r13 = t354;

    // 0x180e13499: and r10, r15
    r10 = t355;

    // 0x180e1349c: and r15, r13
    r15 = t356;

    // 0x180e1349f: mov r9d, r13d
    r9 = t357;

    // 0x180e134a7: and r9d, ebx
    r9 = t358;

    // 0x180e134af: mov edx, r13d
    rdx = t359;

    // 0x180e134b2: and edx, eax
    rdx = t360;

    // 0x180e134b4: add edx, edx
    rdx = t361;

    // 0x180e134b6: add eax, r13d
    rax = t362;

    // 0x180e134b9: and eax, ebx
    rax = t363;

    // 0x180e134bb: neg edx
    rdx = t364;

    // 0x180e134bd: lea r11d, [rdx + r13]
    r11 = t365;

    // 0x180e134c1: add r11d, 0x460cb9
    r11 = t366;

    // 0x180e134c8: and r11d, ebx
    r11 = t367;

    // 0x180e134cb: mov rdx, r15
    rdx = v15207;

    // 0x180e134ce: shr rdx, 0x1b
    rdx = t368;

    // 0x180e134d2: mov ebx, edx
    rbx = t369;

    // 0x180e134da: and ebx, r8d
    rbx = t370;

    // 0x180e134e0: shr r13, 0x1a
    r13 = t371;

    // 0x180e134e4: and r13d, 0x527138c
    r13 = t372;

    // 0x180e134f0: seta bl
    rbx = t373;

    // 0x180e134f6: adc edx, 0x69389c6
    rdx = t374;

    // 0x180e134fc: mov eax, edx
    rax = t374;

    // 0x180e134fe: sub eax, r13d
    rax = t375;

    // 0x180e13501: sub eax, ebx
    rax = t376;

    // 0x180e13503: mov r9d, eax
    r9 = t376;

    // 0x180e13506: shl rax, 0x1b
    rax = t377;

    // 0x180e1350a: or r11, rax
    r11 = t378;

    // 0x180e13512: and r9d, eax
    r9 = t379;

    // 0x180e13515: and edx, eax
    rdx = t380;

    // 0x180e13517: imul eax, edi, 0x1fffffea
    rax = t381;

    // 0x180e1351d: shr esi, 4
    rsi = t382;

    // 0x180e13520: and esi, 0x3f
    rsi = t383;

    // 0x180e13523: imul esi, esi, 0x1818e353
    rsi = t384;

    // 0x180e13529: add esi, eax
    rsi = t385;

    // 0x180e1352b: imul eax, r14d, 0x1210b6a
    rax = t386;

    // 0x180e13532: add eax, esi
    rax = t387;

    // 0x180e13534: shr rcx, 0x1d
    rcx = t388;

    // 0x180e13538: add ecx, eax
    rcx = t389;

    // 0x180e1353a: mov rax, qword ptr [rbp - 0x48]
    rax = v15132;

    // 0x180e1353e: shr rax, 0x1d
    rax = t390;

    // 0x180e13542: add eax, ecx
    rax = t391;

    // 0x180e13544: mov rcx, r15
    rcx = v15207;

    // 0x180e13547: shr rcx, 0x36
    rcx = t392;

    // 0x180e13551: seta sil
    rsi = t393;

    // 0x180e13558: adc esi, eax
    rsi = t394;

    // 0x180e1355a: shr r15, 0x35
    r15 = t395;

    // 0x180e1355e: mov eax, esi
    rax = t394;

    // 0x180e13560: shl esi, 5
    rsi = t396;

    // 0x180e13563: or r15d, esi
    r15 = t397;

    // 0x180e13566: shl eax, 4
    rax = t398;

    // 0x180e13569: and r15d, 0xd3
    r15 = t399;

    // 0x180e13575: seta sil
    rsi = t400;

    // 0x180e13579: or r13d, ebx
    r13 = t401;

    // 0x180e1357c: neg r13d
    r13 = t402;

    // 0x180e13588: sete dil
    rdi = t403;

    // 0x180e1358c: and edi, ebx
    rdi = t404;

    // 0x180e1358e: or edi, esi
    rdi = t405;

    // 0x180e13590: add edi, r15d
    rdi = t406;

    // 0x180e13593: or ecx, eax
    rcx = t407;

    // 0x180e13598: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v11010;

    // 0x180e1359f: mov r14, qword ptr [rbp - 0x70]
    r14 = v13375;

    // 0x180e135a6: mov rax, qword ptr [rbp - 0x68]
    rax = v13497;

    // 0x180e135ae: mov rax, qword ptr [rbp - 8]
    rax = v13761;

    // 0x180e135b6: mov rax, qword ptr [rbp - 0x18]
    rax = v13865;

    // 0x180e135c1: mov rax, qword ptr [rbp - 0xe8]
    rax = v12528;

    // 0x180e135cf: mov rax, qword ptr [rbp - 0x38]
    rax = v13942;

    // 0x180e135da: adc cx, 0
    rcx = t408;

    // 0x180e135de: sub ecx, edi
    rcx = t409;

    // 0x180e135ea: and r11, rax
    r11 = t410;

    // 0x180e135ed: sub r11, qword ptr [rbp - 0xa0]
    r11 = v15784;

    // 0x180e135f4: add ecx, 0x69
    rcx = t411;

    // 0x180e135f7: shl rcx, 0x36
    rcx = t412;

    // 0x180e135fb: add r11, rcx
    r11 = t413;

    // 0x180e135fe: sub r11, r12
    r11 = v15815;

    // 0x180e13601: sub r11, qword ptr [rbp - 0x58]
    r11 = v15823;

    // 0x180e1360d: add r11, qword ptr [rbp - 0x88]
    r11 = v14832;

    // 0x180e1362c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12943;

    // 0x180e13640: add rax, qword ptr [rbp - 0xe0]
    rax = t414;

    // 0x180e1364e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12777;

    // 0x180e13652: imul rax, rsi
    rax = t415;

    // 0x180e13656: sub rdx, rax
    rdx = t416;

    // 0x180e13659: mov rdi, rdx
    rdi = v15913;

    // 0x180e13666: add rdx, rdi
    rdx = t417;

    // 0x180e13669: add rax, rcx
    rax = t418;

    // 0x180e1366c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13054;

    // 0x180e13674: add rax, rdx
    rax = v15933;

    // 0x180e13681: sub rcx, rax
    rcx = t419;

    // 0x180e1368e: add rdx, rax
    rdx = t420;

    // 0x180e13691: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12243;

    // 0x180e1369c: add rdx, rcx
    rdx = v15967;

    // 0x180e136a6: mov rax, qword ptr [rbp - 0x80]
    rax = v13242;

    // 0x180e136aa: sub rax, qword ptr [rbp - 0xc8]
    rax = t421;

    // 0x180e136b1: mov r11, qword ptr [rbp - 0x98]
    r11 = v12958;

    // 0x180e136b8: sub rax, r11
    rax = t422;

    // 0x180e136bb: mov rcx, rax
    rcx = v16012;

    // 0x180e136c8: add rax, rcx
    rax = t423;

    // 0x180e136cb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13310;

    // 0x180e136cf: add rdx, r11
    rdx = t424;

    // 0x180e136dc: add rcx, rdx
    rcx = t425;

    // 0x180e136e3: add rcx, rax
    rcx = v16044;

    // 0x180e136f7: mov r8, qword ptr [rbp - 0x28]
    r8 = v12826;

    // 0x180e136fb: imul rax, r8
    rax = v16075;

    // 0x180e13709: imul r8, rcx
    r8 = v16083;

    // 0x180e1371a: imul rcx, rsi
    rcx = t426;

    // 0x180e1371e: sub r8, rcx
    r8 = t427;

    // 0x180e1372b: add rdx, r8
    rdx = t428;

    // 0x180e13736: sub r8, rdx
    r8 = v16103;

    // 0x180e13743: add rsi, r8
    rsi = t429;

    // 0x180e1374a: sub r8, rsi
    r8 = v16125;

    // 0x180e13757: add rdi, r8
    rdi = t430;

    // 0x180e1375f: sub r8, rdi
    r8 = v16147;

    // 0x180e13762: mov r10, r8
    r10 = v16169;

    // 0x180e1376f: add r8, r10
    r8 = t431;

    // 0x180e13779: add rax, rcx
    rax = t432;

    // 0x180e1377c: add rax, rdx
    rax = v16201;

    // 0x180e1377f: add rax, rsi
    rax = v16209;

    // 0x180e13782: add rax, rdi
    rax = v16217;

    // 0x180e13785: add rax, r8
    rax = v16225;

    // 0x180e13792: add rcx, rax
    rcx = t433;

    // 0x180e13795: add rcx, r14
    rcx = t434;

    // 0x180e13798: mov r12, rbx
    r12 = v15685;

    // 0x180e137a2: pop rbp
    rbp = v11020;

    // 0x18039b2d9: mov rsp, r12
    rsp = v16259;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15700;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15713;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15726;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15739;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15752;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15843;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180199dc0: mov ebp, r8d
    rbp = t435;

    // 0x180199dc8: mov r9, rcx
    r9 = v16301;

    // 0x180199dd5: movabs r10, 0xd1a6315b72acea8f
    r10 = 0xd1a6315b72acea8f;

    // 0x180199ddf: movabs r11, 0xab2d8c806e815e78
    r11 = 0xab2d8c806e815e78;

    // 0x180199df3: mov rdx, rcx
    rdx = v16301;

    // 0x180199df6: imul rdx, rax
    rdx = t436;

    // 0x180199dfa: mov rsi, rdx
    rsi = v16495;

    // 0x180199dfd: shr rsi, 0x20
    rsi = t437;

    // 0x180199e01: mov rcx, rdx
    rcx = v16495;

    // 0x180199e04: shr rcx, 0x3c
    rcx = t438;

    // 0x180199e08: shr rsi, cl
    rsi = t439;

    // 0x180199e0b: xor rsi, rdx
    rsi = t440;

    // 0x180199e0e: imul rsi, rax
    rsi = t441;

    // 0x180199e17: xor rsi, r9
    rsi = t442;

    // 0x180199e23: imul eax, esi, 0x5c1fa8c2
    rax = t443;

    // 0x180199e29: xor eax, 0xd2df5554
    rax = t444;

    // 0x180199e32: imul eax, esi, 0x5bf61143
    rax = t445;

    // 0x180199e38: xor eax, 0x9b23dac1
    rax = t446;

    // 0x180199e3d: and eax, ebp
    rax = t447;

    // 0x180199e54: imul eax, esi, 0x82cfb751
    rax = t448;

    // 0x180199e5a: xor eax, 0xbeb305fa
    rax = t449;

    // 0x180199e81: imul rax, rsi
    rax = t450;

    // 0x180199e8c: neg rax
    rax = t451;

    // 0x180199e8f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180199e9d: imul rax, rsi
    rax = t452;

    // 0x180199ea8: neg rax
    rax = t453;

    // 0x180199eb4: mov r13, rsi
    r13 = v16546;

    // 0x180199ec1: imul r13, rax
    r13 = t454;

    // 0x180199ecc: neg r13
    r13 = t455;

    // 0x180199ecf: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180199ed3: mov rax, rsi
    rax = v16546;

    // 0x180199ed6: imul rax, r11
    rax = t456;

    // 0x180199eda: mov r12, qword ptr [rsp + 0x28]
    r12 = v16483;

    // 0x180199edf: mov r15, r12
    r15 = v16723;

    // 0x180199ee2: xor r15, r8
    r15 = t457;

    // 0x180199ee5: xor r15, rax
    r15 = t458;

    // 0x180199ee8: mov r14, rsi
    r14 = v16546;

    // 0x180199eeb: imul r14, r10
    r14 = t459;

    // 0x180199ef6: sub rax, r14
    rax = t460;

    // 0x180199ef9: mov r8, r15
    r8 = v16734;

    // 0x180199efc: call rax
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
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
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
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
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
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
    *(uint8_t*)0x7fff001feebf = t482;
    *(uint8_t*)0x7fff001feebe = t483;
    *(uint8_t*)0x7fff001feebd = t484;
    *(uint8_t*)0x7fff001feebc = t485;
    *(uint8_t*)0x7fff001feebb = t486;
    *(uint8_t*)0x7fff001feeba = t487;
    *(uint8_t*)0x7fff001feeb9 = t488;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t489;
    *(uint8_t*)0x7fff001feec6 = t490;
    *(uint8_t*)0x7fff001feec5 = t491;
    *(uint8_t*)0x7fff001feec4 = t492;
    *(uint8_t*)0x7fff001feec3 = t493;
    *(uint8_t*)0x7fff001feec2 = t494;
    *(uint8_t*)0x7fff001feec1 = t495;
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
    *(uint8_t*)0x7fff001feee7 = t496;
    *(uint8_t*)0x7fff001feee6 = t497;
    *(uint8_t*)0x7fff001feee5 = t498;
    *(uint8_t*)0x7fff001feee4 = t499;
    *(uint8_t*)0x7fff001feee3 = t500;
    *(uint8_t*)0x7fff001feee2 = t501;
    *(uint8_t*)0x7fff001feee1 = t502;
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
    *(uint8_t*)0x7fff001feeff = t503;
    *(uint8_t*)0x7fff001feefe = t504;
    *(uint8_t*)0x7fff001feefd = t505;
    *(uint8_t*)0x7fff001feefc = t506;
    *(uint8_t*)0x7fff001feefb = t507;
    *(uint8_t*)0x7fff001feefa = t508;
    *(uint8_t*)0x7fff001feef9 = t509;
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
    *(uint8_t*)0x7fff001fef0f = t510;
    *(uint8_t*)0x7fff001fef0e = t511;
    *(uint8_t*)0x7fff001fef0d = t512;
    *(uint8_t*)0x7fff001fef0c = t513;
    *(uint8_t*)0x7fff001fef0b = t514;
    *(uint8_t*)0x7fff001fef0a = t515;
    *(uint8_t*)0x7fff001fef09 = t516;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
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
    *(uint8_t*)0x7fff001fef7f = t531;
    *(uint8_t*)0x7fff001fef7e = t532;
    *(uint8_t*)0x7fff001fef7d = t533;
    *(uint8_t*)0x7fff001fef7c = t534;
    *(uint8_t*)0x7fff001fef7b = t535;
    *(uint8_t*)0x7fff001fef7a = t536;
    *(uint8_t*)0x7fff001fef79 = t537;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t538;
    *(uint8_t*)0x7fff001fefbe = t539;
    *(uint8_t*)0x7fff001fefbd = t540;
    *(uint8_t*)0x7fff001fefbc = t541;
    *(uint8_t*)0x7fff001fefbb = t542;
    *(uint8_t*)0x7fff001fefba = t543;
    *(uint8_t*)0x7fff001fefb9 = t544;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039cce6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d2f90c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d2f91a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180d2f92f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180d3e87a: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d3e8a8: cmp rcx, 0x68
    *(bytes<0>*)<sym> = 0x383a9e8498;

    // 0x180d3e93f: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x75;
    *(uint8_t*)0x7fff001fecee = 0x4f;
    *(uint8_t*)0x7fff001feced = 0xe3;
    *(uint8_t*)0x7fff001fecec = 0x78;
    *(uint8_t*)0x7fff001feceb = 0x3a;
    *(uint8_t*)0x7fff001fecea = 0x9e;
    *(uint8_t*)0x7fff001fece9 = 0x84;
    *(uint64_t*)0x7fff001fece8 = v2865;

    // 0x180d3e968: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v2980;

    // 0x180d3e9c6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc06ef8dff113d195;

    // 0x180d3e9da: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3172;

    // 0x180d3e9eb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xed14c7d9718f4a32;

    // 0x180d3ea05: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf33ca5d50c576d10;

    // 0x180d3ea0c: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180d3ea1e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf33ca5d50c576d0f;

    // 0x180d3ea30: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3255;

    // 0x180d3eaac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3253;

    // 0x180d3ead5: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3317;

    // 0x180d3eb42: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x57276b520d8f3390;

    // 0x180d3eb53: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3598;

    // 0x180d3eb68: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180d3eb74: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3633;

    // 0x180d3eb7f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x27;
    *(uint8_t*)0x7fff001fece6 = 0x8d;
    *(uint8_t*)0x7fff001fece5 = 0x26;
    *(uint8_t*)0x7fff001fece4 = 0x4c;
    *(uint8_t*)0x7fff001fece3 = 0x37;
    *(uint8_t*)0x7fff001fece2 = 0x79;
    *(uint8_t*)0x7fff001fece1 = 0x13;
    *(uint64_t*)0x7fff001fece0 = v3652;

    // 0x180d3eb8b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t545;
    *(uint8_t*)0x7fff001fed46 = t546;
    *(uint8_t*)0x7fff001fed45 = t547;
    *(uint8_t*)0x7fff001fed44 = t548;
    *(uint8_t*)0x7fff001fed43 = t549;
    *(uint8_t*)0x7fff001fed42 = t550;
    *(uint8_t*)0x7fff001fed41 = t551;
    *(uint64_t*)0x7fff001fed40 = v3665;

    // 0x180d3eb9a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t552;
    *(uint8_t*)0x7fff001fed26 = t553;
    *(uint8_t*)0x7fff001fed25 = t554;
    *(uint8_t*)0x7fff001fed24 = t555;
    *(uint8_t*)0x7fff001fed23 = t556;
    *(uint8_t*)0x7fff001fed22 = t557;
    *(uint8_t*)0x7fff001fed21 = t558;
    *(uint64_t*)0x7fff001fed20 = v3678;

    // 0x180d3ebb1: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3693;

    // 0x180d3ec42: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9673a62c97d60ed7;

    // 0x180d3ec49: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3862;

    // 0x180d3ec57: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3875;

    // 0x180d3ec68: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3706;

    // 0x180d3ec91: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3836;

    // 0x180d3eca6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf9d5f8dde0836561;

    // 0x180d3ecad: mov dword ptr [rbp - 0xe0], edi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180d3ecba: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4003;

    // 0x180d3ecff: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe662a5a4a787f772;

    // 0x180d3ed06: mov dword ptr [rbp - 0xc8], edi
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180d3ed15: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4111;

    // 0x180d3edd2: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4314;

    // 0x180d3ee08: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4386;

    // 0x180d3ee3e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4458;

    // 0x180d3ee74: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4530;

    // 0x180d3eeb3: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4626;

    // 0x180d3eed1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4656;

    // 0x180d3eef2: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4558;

    // 0x180d3eefa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4278;

    // 0x180d3ef02: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4582;

    // 0x180d3ef0c: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3691;

    // 0x180d3ef1a: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3508;

    // 0x180d3ef21: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v4791;

    // 0x180d3ef35: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3138;

    // 0x180d3ef61: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4882;

    // 0x180d3ef99: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4190;

    // 0x180d3efcf: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4255;

    // 0x180d3efd9: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5068;

    // 0x180d3eff6: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3effe: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f012: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5155;

    // 0x180d3f027: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5172;

    // 0x180d3f03c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5189;

    // 0x180d3f051: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5206;

    // 0x180d3f060: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180d3f07b: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f08d: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5305;

    // 0x180d3f0a0: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f0eb: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x14;
    *(uint8_t*)0x7fff001fed04 = 0xdc;
    *(uint32_t*)0x7fff001fed04 = 0x14dc;

    // 0x180d3f0f8: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f115: mov qword ptr [r15 + r13], r12
    *(uint64_t*)0x7fff001fecb8 = v5488;

    // 0x180d3f123: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f136: test dword ptr [rbp - 0x158], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f14b: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f155: cmp word ptr [rbp - 4], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f163: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f17c: cmp word ptr [rbp - 0x12c], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f18c: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f1b5: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x15373711;

    // 0x180d3f1f8: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5827;

    // 0x180d3f23a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5884;

    // 0x180d3f2a6: cmp bx, ax
    *(bytes<0>*)<sym> = 0xe300;

    // 0x180d3f2ba: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f2cb: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x93b;

    // 0x180d3f2fb: cmp si, r12w
    *(bytes<0>*)<sym> = 0xee00;

    // 0x180d3f340: cmp word ptr [rbp - 4], r11w
    *(bytes<0>*)<sym> = 0xeb28;

    // 0x180d3f34c: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x14d8;

    // 0x180d3f35f: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f36c: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f391: cmp bx, r12w
    *(bytes<0>*)<sym> = 0xf7f0;

    // 0x180d3f39d: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x409;

    // 0x180d3f3f7: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6598;

    // 0x180d3f461: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180d3f470: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f47a: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f493: mov dword ptr [rbp - 4], ecx
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x180d3f496: cmp r11w, di
    *(bytes<0>*)<sym> = 0x1f44;

    // 0x180d3f4ab: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f4e7: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x2810;

    // 0x180d3f4f0: cmp word ptr [rbp - 0x2c], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f4fb: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f511: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f51e: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f547: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f56c: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f57e: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x2810;

    // 0x180d3f64c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f654: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f681: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f688: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f699: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f6a5: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3f6d6: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fecb8 = 0x85bdccc1;

    // 0x180d3f716: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7785;

    // 0x180d3f75d: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7855;

    // 0x180d3f7a4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7929;

    // 0x180d3f803: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8038;

    // 0x180d3f82a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2bc32dfa6d38fa72;

    // 0x180d3f86f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2531a08c8c988d5d;

    // 0x180d3f8af: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc7a55a3117d88072;

    // 0x180d3f8e8: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v8298;

    // 0x180d3f8f6: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v8327;

    // 0x180d3f92b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8391;

    // 0x180d3f962: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v8460;

    // 0x180d3f9b6: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v8552;

    // 0x180d3f9cb: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0xa;
    *(uint8_t*)0x7fff001fed2c = 0xb0;
    *(uint8_t*)0x7fff001fed2b = 0x7a;
    *(uint8_t*)0x7fff001fed2a = 0x96;
    *(uint8_t*)0x7fff001fed29 = 0x67;
    *(uint64_t*)0x7fff001fed28 = v8581;

    // 0x180d3fab7: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v8843;

    // 0x180d3fb00: cmp r11, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x180d3fb45: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t560;
    *(uint8_t*)0x7fff001fed36 = t561;
    *(uint8_t*)0x7fff001fed35 = t562;
    *(uint8_t*)0x7fff001fed34 = t563;
    *(uint8_t*)0x7fff001fed33 = t564;
    *(uint8_t*)0x7fff001fed32 = t565;
    *(uint8_t*)0x7fff001fed31 = t566;
    *(uint64_t*)0x7fff001fed30 = v9010;

    // 0x180d3fb7f: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v8957;

    // 0x180d3fb8d: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9113;

    // 0x180d3fbef: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9205;

    // 0x180d3fbf6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9216;

    // 0x180d3fc07: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v9257;

    // 0x180d3fc6e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v9369;

    // 0x180d3fcb8: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9452;

    // 0x180d3fcc2: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v9465;

    // 0x180d3fcf0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9533;

    // 0x180d3fcfb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9554;

    // 0x180d3fd0a: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v9596;

    // 0x180d3fd14: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9617;

    // 0x180d3fd91: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v9832;

    // 0x180d3fdc7: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v9891;

    // 0x180d3fdd1: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v9916;

    // 0x180d3fde4: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v9957;

    // 0x180d3fdf1: cmp qword ptr [rbp - 0x50], rsi
    *(bytes<0>*)<sym> = v5155;

    // 0x180d3fdf8: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180d3fdfd: cmp qword ptr [rbp - 0x48], rbx
    *(bytes<0>*)<sym> = v5172;

    // 0x180d3fe06: cmp qword ptr [rbp - 0xc0], rsi
    *(bytes<0>*)<sym> = v9465;

    // 0x180d3fe14: cmp rcx, r8
    *(bytes<0>*)<sym> = v9866;

    // 0x180d3fe24: cmp r9, rcx
    *(bytes<0>*)<sym> = v9884;

    // 0x180d3fe2c: cmp r15, rcx
    *(bytes<0>*)<sym> = v9909;

    // 0x180d3fe3a: cmp r11, r9
    *(bytes<0>*)<sym> = 0xffffffff9ac9e300;

    // 0x180d3fe43: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3fe49: cmp r14, r8
    *(bytes<0>*)<sym> = v9875;

    // 0x180d3fe64: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001fecbf = 0x65;
    *(uint8_t*)0x7fff001fecbe = 0xa6;
    *(uint8_t*)0x7fff001fecbd = 0x96;
    *(uint8_t*)0x7fff001fecbc = 0x13;
    *(uint8_t*)0x7fff001fecbb = 0x73;
    *(uint8_t*)0x7fff001fecba = 0xb1;
    *(uint8_t*)0x7fff001fecb9 = 0x14;
    *(uint64_t*)0x7fff001fecb8 = v10146;

    // 0x180d3fe68: cmp r13, r11
    *(bytes<0>*)<sym> = v9934;

    // 0x180d3fe7f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x402c0800;

    // 0x180d3fe89: cmp rcx, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = v10202;

    // 0x180d3fe93: cmp r13, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v9934;

    // 0x180d3fe9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x65361d00;

    // 0x180d3feaf: mov qword ptr [r11], r13
    *(uint64_t*)0x7fff001fee40 = v10248;

    // 0x180d3feb9: mov qword ptr [r11 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t574;
    *(uint8_t*)0x7fff001feec6 = t575;
    *(uint8_t*)0x7fff001feec5 = t576;
    *(uint8_t*)0x7fff001feec4 = t577;
    *(uint8_t*)0x7fff001feec3 = t578;
    *(uint8_t*)0x7fff001feec2 = t579;
    *(uint8_t*)0x7fff001feec1 = t580;
    *(uint64_t*)0x7fff001feec0 = v10261;

    // 0x180d3fec7: mov qword ptr [r11 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v10274;

    // 0x180d3ffee: mov qword ptr [r11 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v10608;

    // 0x180d4009c: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10768;

    // 0x180d4011c: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v10907;

    // 0x180e1286f: push rbp
    *(uint8_t*)0x7fff001fee37 = t581;
    *(uint8_t*)0x7fff001fee36 = t582;
    *(uint8_t*)0x7fff001fee35 = t583;
    *(uint8_t*)0x7fff001fee34 = t584;
    *(uint8_t*)0x7fff001fee33 = t585;
    *(uint8_t*)0x7fff001fee32 = t586;
    *(uint8_t*)0x7fff001fee31 = t587;
    *(uint64_t*)0x7fff001fee30 = v11020;

    // 0x180e1287f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v11047;

    // 0x180e128ac: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t595;
    *(uint8_t*)0x7fff001fedae = t596;
    *(uint8_t*)0x7fff001fedad = t597;
    *(uint8_t*)0x7fff001fedac = t598;
    *(uint8_t*)0x7fff001fedab = t599;
    *(uint8_t*)0x7fff001fedaa = t600;
    *(uint8_t*)0x7fff001feda9 = t601;
    *(uint64_t*)0x7fff001feda8 = v11086;

    // 0x180e128b3: cmp rcx, rax
    *(bytes<0>*)<sym> = t602;

    // 0x180e128b6: adc esi, 0
    *(bytes<0>*)<sym> = t603;

    // 0x180e128c8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t604;
    *(uint8_t*)0x7fff001feda6 = t605;
    *(uint8_t*)0x7fff001feda5 = t606;
    *(uint8_t*)0x7fff001feda4 = t607;
    *(uint8_t*)0x7fff001feda3 = t608;
    *(uint8_t*)0x7fff001feda2 = t609;
    *(uint8_t*)0x7fff001feda1 = t610;
    *(uint64_t*)0x7fff001feda0 = v11130;

    // 0x180e128db: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdacf12fedb1b939d;

    // 0x180e128e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11165;

    // 0x180e128ef: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdacf12fedb1b939e;

    // 0x180e12904: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c039d35bd11dc26;

    // 0x180e1290b: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x180e12918: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c039d35bd11dc25;

    // 0x180e1295c: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v11297;

    // 0x180e129d8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t611;
    *(uint8_t*)0x7fff001fee0e = t612;
    *(uint8_t*)0x7fff001fee0d = t613;
    *(uint8_t*)0x7fff001fee0c = t614;
    *(uint8_t*)0x7fff001fee0b = t615;
    *(uint8_t*)0x7fff001fee0a = t616;
    *(uint8_t*)0x7fff001fee09 = t617;
    *(uint64_t*)0x7fff001fee08 = v11381;

    // 0x180e12a98: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11659;

    // 0x180e12aad: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11543;

    // 0x180e12ae6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11757;

    // 0x180e12b2b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11856;

    // 0x180e12b41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x655d3be58c20d4ea;

    // 0x180e12b47: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11897;

    // 0x180e12b59: cmp r13, rax
    *(bytes<0>*)<sym> = 0x90d682e07dc2b67e;

    // 0x180e12b5f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v11010;

    // 0x180e12bde: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t618;
    *(uint8_t*)0x7fff001fedfe = t619;
    *(uint8_t*)0x7fff001fedfd = t620;
    *(uint8_t*)0x7fff001fedfc = t621;
    *(uint8_t*)0x7fff001fedfb = t622;
    *(uint8_t*)0x7fff001fedfa = t623;
    *(uint8_t*)0x7fff001fedf9 = t624;
    *(uint64_t*)0x7fff001fedf8 = v11084;

    // 0x180e12c04: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t625;
    *(uint8_t*)0x7fff001fedc6 = t626;
    *(uint8_t*)0x7fff001fedc5 = t627;
    *(uint8_t*)0x7fff001fedc4 = t628;
    *(uint8_t*)0x7fff001fedc3 = t629;
    *(uint8_t*)0x7fff001fedc2 = t630;
    *(uint8_t*)0x7fff001fedc1 = t631;
    *(uint64_t*)0x7fff001fedc0 = v12044;

    // 0x180e12c5c: cmp r12, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x180e12c6c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12243;

    // 0x180e12c81: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12282;

    // 0x180e12c88: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12295;

    // 0x180e12d67: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v12528;

    // 0x180e12dec: cmp r9, rax
    *(bytes<0>*)<sym> = t633;

    // 0x180e12df7: and eax, esi
    *(bytes<0>*)<sym> = t634;

    // 0x180e12e26: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x56;
    *(uint8_t*)0x7fff001fed7e = 0x5;
    *(uint8_t*)0x7fff001fed7d = 0xb;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0xf3;
    *(uint8_t*)0x7fff001fed7a = 0xcb;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v11121;

    // 0x180e12e3b: and esi, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x180e12e3e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v12777;

    // 0x180e12e50: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t643;
    *(uint8_t*)0x7fff001fed56 = t644;
    *(uint8_t*)0x7fff001fed55 = t645;
    *(uint8_t*)0x7fff001fed54 = t646;
    *(uint8_t*)0x7fff001fed53 = t647;
    *(uint8_t*)0x7fff001fed52 = t648;
    *(uint8_t*)0x7fff001fed51 = t649;
    *(uint64_t*)0x7fff001fed50 = v12806;

    // 0x180e12e5a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12826;

    // 0x180e12e68: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t650;
    *(uint8_t*)0x7fff001fed6e = t651;
    *(uint8_t*)0x7fff001fed6d = t652;
    *(uint8_t*)0x7fff001fed6c = t653;
    *(uint8_t*)0x7fff001fed6b = t654;
    *(uint8_t*)0x7fff001fed6a = t655;
    *(uint8_t*)0x7fff001fed69 = t656;
    *(uint64_t*)0x7fff001fed68 = v12710;

    // 0x180e12e9c: mov ecx, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x180e12ec8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x1;
    *(uint8_t*)0x7fff001fee16 = 0x94;
    *(uint8_t*)0x7fff001fee15 = 0x4e;
    *(uint8_t*)0x7fff001fee14 = 0x16;
    *(uint8_t*)0x7fff001fee13 = 0xe7;
    *(uint8_t*)0x7fff001fee12 = 0x50;
    *(uint8_t*)0x7fff001fee11 = 0x6e;
    *(uint64_t*)0x7fff001fee10 = v12943;

    // 0x180e12ed4: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v12958;

    // 0x180e12ee2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t658;
    *(uint8_t*)0x7fff001fede6 = t659;
    *(uint8_t*)0x7fff001fede5 = t660;
    *(uint8_t*)0x7fff001fede4 = t661;
    *(uint8_t*)0x7fff001fede3 = t662;
    *(uint8_t*)0x7fff001fede2 = t663;
    *(uint8_t*)0x7fff001fede1 = t664;
    *(uint64_t*)0x7fff001fede0 = v12971;

    // 0x180e12eed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t665;
    *(uint8_t*)0x7fff001fed5e = t666;
    *(uint8_t*)0x7fff001fed5d = t667;
    *(uint8_t*)0x7fff001fed5c = t668;
    *(uint8_t*)0x7fff001fed5b = t669;
    *(uint8_t*)0x7fff001fed5a = t670;
    *(uint8_t*)0x7fff001fed59 = t671;
    *(uint64_t*)0x7fff001fed58 = v12984;

    // 0x180e12efb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t672;
    *(uint8_t*)0x7fff001fedd6 = t673;
    *(uint8_t*)0x7fff001fedd5 = t674;
    *(uint8_t*)0x7fff001fedd4 = t675;
    *(uint8_t*)0x7fff001fedd3 = t676;
    *(uint8_t*)0x7fff001fedd2 = t677;
    *(uint8_t*)0x7fff001fedd1 = t678;
    *(uint64_t*)0x7fff001fedd0 = v12997;

    // 0x180e12eff: mov eax, dword ptr [r14 + 0x178]
    *(bytes<0>*)<sym> = t679;

    // 0x180e12f06: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t680;
    *(uint8_t*)0x7fff001fee2e = t681;
    *(uint8_t*)0x7fff001fee2d = t682;
    *(uint8_t*)0x7fff001fee2c = t683;
    *(uint8_t*)0x7fff001fee2b = t542;
    *(uint8_t*)0x7fff001fee2a = t543;
    *(uint8_t*)0x7fff001fee29 = t544;
    *(uint64_t*)0x7fff001fee28 = v13011;

    // 0x180e12f19: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13028;

    // 0x180e12f2c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13054;

    // 0x180e12f59: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x6f;
    *(uint8_t*)0x7fff001feda5 = 0xd6;
    *(uint8_t*)0x7fff001feda4 = 0xea;
    *(uint8_t*)0x7fff001feda3 = 0x5d;
    *(uint8_t*)0x7fff001feda2 = 0xef;
    *(uint8_t*)0x7fff001feda1 = 0x8f;
    *(uint64_t*)0x7fff001feda0 = v13121;

    // 0x180e12fbf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t684;
    *(uint8_t*)0x7fff001fedb6 = t685;
    *(uint8_t*)0x7fff001fedb5 = t686;
    *(uint8_t*)0x7fff001fedb4 = t687;
    *(uint8_t*)0x7fff001fedb3 = t688;
    *(uint8_t*)0x7fff001fedb2 = t689;
    *(uint8_t*)0x7fff001fedb1 = t690;
    *(uint64_t*)0x7fff001fedb0 = v13242;

    // 0x180e12fef: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v13310;

    // 0x180e13017: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t698;
    *(uint8_t*)0x7fff001fedc6 = t699;
    *(uint8_t*)0x7fff001fedc5 = t700;
    *(uint8_t*)0x7fff001fedc4 = t701;
    *(uint8_t*)0x7fff001fedc3 = t702;
    *(uint8_t*)0x7fff001fedc2 = t703;
    *(uint8_t*)0x7fff001fedc1 = t704;
    *(uint64_t*)0x7fff001fedc0 = v13375;

    // 0x180e1305a: movzx eax, bl
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x180e1307e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t707;
    *(uint8_t*)0x7fff001fedce = t708;
    *(uint8_t*)0x7fff001fedcd = t709;
    *(uint8_t*)0x7fff001fedcc = t710;
    *(uint8_t*)0x7fff001fedcb = t711;
    *(uint8_t*)0x7fff001fedca = t712;
    *(uint8_t*)0x7fff001fedc9 = t713;
    *(uint64_t*)0x7fff001fedc8 = v13497;

    // 0x180e130be: and r10d, 0xa0c54eb
    *(bytes<0>*)<sym> = t714;

    // 0x180e130c5: cmp r9, rdi
    *(bytes<0>*)<sym> = t715;

    // 0x180e130c8: adc esi, 0
    *(bytes<0>*)<sym> = t716;

    // 0x180e130ce: cmp r9, rdx
    *(bytes<0>*)<sym> = t717;

    // 0x180e130d1: sbb esi, r10d
    *(bytes<0>*)<sym> = t718;

    // 0x180e130d4: add esi, 0xd062a75
    *(bytes<0>*)<sym> = t719;

    // 0x180e13101: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12928;

    // 0x180e1312c: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t720;
    *(uint8_t*)0x7fff001fee2e = t721;
    *(uint8_t*)0x7fff001fee2d = t722;
    *(uint8_t*)0x7fff001fee2c = t723;
    *(uint8_t*)0x7fff001fee2b = t724;
    *(uint8_t*)0x7fff001fee2a = t725;
    *(uint8_t*)0x7fff001fee29 = t726;
    *(uint64_t*)0x7fff001fee28 = v13761;

    // 0x180e1316d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t727;
    *(uint8_t*)0x7fff001fee1e = t728;
    *(uint8_t*)0x7fff001fee1d = t729;
    *(uint8_t*)0x7fff001fee1c = t730;
    *(uint8_t*)0x7fff001fee1b = t731;
    *(uint8_t*)0x7fff001fee1a = t732;
    *(uint8_t*)0x7fff001fee19 = t733;
    *(uint64_t*)0x7fff001fee18 = v13865;

    // 0x180e1317c: cmp rax, 0x50
    *(bytes<0>*)<sym> = t734;

    // 0x180e13187: adc edx, 0
    *(bytes<0>*)<sym> = t735;

    // 0x180e1319e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t736;
    *(uint8_t*)0x7fff001fedfe = t737;
    *(uint8_t*)0x7fff001fedfd = t738;
    *(uint8_t*)0x7fff001fedfc = t739;
    *(uint8_t*)0x7fff001fedfb = t740;
    *(uint8_t*)0x7fff001fedfa = t741;
    *(uint8_t*)0x7fff001fedf9 = t742;
    *(uint64_t*)0x7fff001fedf8 = v13942;

    // 0x180e131fd: mov edx, edi
    *(bytes<0>*)<sym> = t743;

    // 0x180e131ff: and edx, r15d
    *(bytes<0>*)<sym> = t744;

    // 0x180e13206: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13212: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t743;

    // 0x180e13225: mov eax, r13d
    *(bytes<0>*)<sym> = t745;

    // 0x180e13228: and eax, 0x1ffffff
    *(bytes<0>*)<sym> = t746;

    // 0x180e13230: and esi, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x180e13233: and edi, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x180e13242: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13248: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e1324e: sub ecx, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x180e13254: mov ebx, eax
    *(bytes<0>*)<sym> = t749;

    // 0x180e13256: shl ebx, 6
    *(bytes<0>*)<sym> = t750;

    // 0x180e13259: sub ebx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x180e1327c: imul r8d, eax, 0x33
    *(bytes<0>*)<sym> = t752;

    // 0x180e132a3: add edi, r8d
    *(bytes<0>*)<sym> = t753;

    // 0x180e132a6: add edx, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x180e132ab: adc edx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x180e132ad: mov edi, eax
    *(bytes<0>*)<sym> = t756;

    // 0x180e132af: and edi, r15d
    *(bytes<0>*)<sym> = t757;

    // 0x180e132b2: mov ecx, eax
    *(bytes<0>*)<sym> = t756;

    // 0x180e132b4: and ecx, 0x928493
    *(bytes<0>*)<sym> = t758;

    // 0x180e132ba: add ecx, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x180e132bc: lea r10d, [rax + 0x1928493]
    *(bytes<0>*)<sym> = t760;

    // 0x180e132c3: and r10d, r15d
    *(bytes<0>*)<sym> = t761;

    // 0x180e132c6: neg ecx
    *(bytes<0>*)<sym> = t762;

    // 0x180e132c8: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t763;

    // 0x180e132cc: add r8d, 0x1928493
    *(bytes<0>*)<sym> = t764;

    // 0x180e132d3: and r8d, r15d
    *(bytes<0>*)<sym> = t765;

    // 0x180e132dd: mov esi, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x180e132df: and esi, r15d
    *(bytes<0>*)<sym> = t767;

    // 0x180e132e9: and r9d, 0x193bcff
    *(bytes<0>*)<sym> = t768;

    // 0x180e132f2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t769;

    // 0x180e132f8: cmp r10d, edi
    *(bytes<0>*)<sym> = t770;

    // 0x180e132fb: adc ecx, 0x1c9de7f
    *(bytes<0>*)<sym> = t771;

    // 0x180e13304: sub r12d, r9d
    *(bytes<0>*)<sym> = t772;

    // 0x180e13307: sub r12d, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x180e13314: shl edx, 0xe
    *(bytes<0>*)<sym> = t774;

    // 0x180e1331e: or r8d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x180e13321: and r10d, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x180e13324: and ecx, r15d
    *(bytes<0>*)<sym> = t777;

    // 0x180e1332b: and eax, 0x20af
    *(bytes<0>*)<sym> = t778;

    // 0x180e13330: add r9d, ebx
    *(bytes<0>*)<sym> = t779;

    // 0x180e13333: neg r9d
    *(bytes<0>*)<sym> = t780;

    // 0x180e13338: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t781;

    // 0x180e13342: and edx, ebx
    *(bytes<0>*)<sym> = t782;

    // 0x180e13346: cmp r10d, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x180e1334d: or edi, edx
    *(bytes<0>*)<sym> = t784;

    // 0x180e1334f: add edi, eax
    *(bytes<0>*)<sym> = t785;

    // 0x180e13351: cmp ecx, esi
    *(bytes<0>*)<sym> = t786;

    // 0x180e13358: sub r8d, edi
    *(bytes<0>*)<sym> = t787;

    // 0x180e1335e: add r8d, 0x1057
    *(bytes<0>*)<sym> = t788;

    // 0x180e133a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14815;

    // 0x180e133af: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14832;

    // 0x180e133dc: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e133ee: lea edi, [r8 + rdx]
    *(bytes<0>*)<sym> = t789;

    // 0x180e13403: mov r14d, r8d
    *(bytes<0>*)<sym> = t790;

    // 0x180e13406: and r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t791;

    // 0x180e1341a: and ecx, edi
    *(bytes<0>*)<sym> = t792;

    // 0x180e1341c: and edx, edi
    *(bytes<0>*)<sym> = t792;

    // 0x180e1342a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13430: cmp ecx, eax
    *(bytes<0>*)<sym> = v15002;

    // 0x180e13436: sub esi, edi
    *(bytes<0>*)<sym> = t793;

    // 0x180e13468: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t794;
    *(uint8_t*)0x7fff001fedee = t795;
    *(uint8_t*)0x7fff001feded = t796;
    *(uint8_t*)0x7fff001fedec = t797;
    *(uint8_t*)0x7fff001fedeb = t798;
    *(uint8_t*)0x7fff001fedea = t799;
    *(uint8_t*)0x7fff001fede9 = t800;
    *(uint64_t*)0x7fff001fede8 = v15132;

    // 0x180e13477: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t801;
    *(uint8_t*)0x7fff001fede6 = t802;
    *(uint8_t*)0x7fff001fede5 = t803;
    *(uint8_t*)0x7fff001fede4 = t804;
    *(uint8_t*)0x7fff001fede3 = t805;
    *(uint8_t*)0x7fff001fede2 = t806;
    *(uint8_t*)0x7fff001fede1 = t807;
    *(uint64_t*)0x7fff001fede0 = v15154;

    // 0x180e1349f: mov r9d, r13d
    *(bytes<0>*)<sym> = t808;

    // 0x180e134a7: and r9d, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x180e134af: mov edx, r13d
    *(bytes<0>*)<sym> = t808;

    // 0x180e134b2: and edx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x180e134b4: add edx, edx
    *(bytes<0>*)<sym> = t811;

    // 0x180e134b6: add eax, r13d
    *(bytes<0>*)<sym> = t812;

    // 0x180e134b9: and eax, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x180e134bb: neg edx
    *(bytes<0>*)<sym> = t814;

    // 0x180e134bd: lea r11d, [rdx + r13]
    *(bytes<0>*)<sym> = t815;

    // 0x180e134c1: add r11d, 0x460cb9
    *(bytes<0>*)<sym> = t816;

    // 0x180e134c8: and r11d, ebx
    *(bytes<0>*)<sym> = t817;

    // 0x180e134d2: mov ebx, edx
    *(bytes<0>*)<sym> = t818;

    // 0x180e134da: and ebx, r8d
    *(bytes<0>*)<sym> = t819;

    // 0x180e134dd: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = t820;
    *(uint8_t*)0x7fff001fedd2 = t821;
    *(uint8_t*)0x7fff001fedd1 = t822;
    *(uint32_t*)0x7fff001fedd0 = v15309;

    // 0x180e134e4: and r13d, 0x527138c
    *(bytes<0>*)<sym> = t823;

    // 0x180e134ed: cmp r11d, eax
    *(bytes<0>*)<sym> = t824;

    // 0x180e134f3: cmp eax, r9d
    *(bytes<0>*)<sym> = t825;

    // 0x180e134f6: adc edx, 0x69389c6
    *(bytes<0>*)<sym> = t826;

    // 0x180e134fe: sub eax, r13d
    *(bytes<0>*)<sym> = t827;

    // 0x180e13501: sub eax, ebx
    *(bytes<0>*)<sym> = t828;

    // 0x180e13512: and r9d, eax
    *(bytes<0>*)<sym> = t829;

    // 0x180e13515: and edx, eax
    *(bytes<0>*)<sym> = t830;

    // 0x180e13517: imul eax, edi, 0x1fffffea
    *(bytes<0>*)<sym> = t831;

    // 0x180e1351d: shr esi, 4
    *(bytes<0>*)<sym> = t832;

    // 0x180e13520: and esi, 0x3f
    *(bytes<0>*)<sym> = t833;

    // 0x180e13523: imul esi, esi, 0x1818e353
    *(bytes<0>*)<sym> = t834;

    // 0x180e13529: add esi, eax
    *(bytes<0>*)<sym> = t835;

    // 0x180e1352b: imul eax, r14d, 0x1210b6a
    *(bytes<0>*)<sym> = t836;

    // 0x180e13532: add eax, esi
    *(bytes<0>*)<sym> = t837;

    // 0x180e13538: add ecx, eax
    *(bytes<0>*)<sym> = t838;

    // 0x180e13542: add eax, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x180e1354d: cmp qword ptr [rbp - 0x50], r10
    *(bytes<0>*)<sym> = t840;

    // 0x180e13555: cmp r15, r10
    *(bytes<0>*)<sym> = t841;

    // 0x180e13558: adc esi, eax
    *(bytes<0>*)<sym> = t842;

    // 0x180e13560: shl esi, 5
    *(bytes<0>*)<sym> = t843;

    // 0x180e13563: or r15d, esi
    *(bytes<0>*)<sym> = t844;

    // 0x180e13566: shl eax, 4
    *(bytes<0>*)<sym> = t845;

    // 0x180e13569: and r15d, 0xd3
    *(bytes<0>*)<sym> = t846;

    // 0x180e13572: cmp r9d, edx
    *(bytes<0>*)<sym> = t847;

    // 0x180e13579: or r13d, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x180e1357c: neg r13d
    *(bytes<0>*)<sym> = t849;

    // 0x180e13581: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t850;

    // 0x180e1358c: and edi, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x180e1358e: or edi, esi
    *(bytes<0>*)<sym> = t852;

    // 0x180e13590: add edi, r15d
    *(bytes<0>*)<sym> = t853;

    // 0x180e13593: or ecx, eax
    *(bytes<0>*)<sym> = t854;

    // 0x180e13595: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t855;

    // 0x180e135a3: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t856;
    *(uint8_t*)0x7fff001fee46 = t857;
    *(uint8_t*)0x7fff001fee45 = t858;
    *(uint8_t*)0x7fff001fee44 = t859;
    *(uint8_t*)0x7fff001fee43 = t860;
    *(uint8_t*)0x7fff001fee42 = t861;
    *(uint8_t*)0x7fff001fee41 = t862;
    *(uint64_t*)0x7fff001fee40 = v15687;

    // 0x180e135aa: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t863;
    *(uint8_t*)0x7fff001fee7e = t864;
    *(uint8_t*)0x7fff001fee7d = t865;
    *(uint8_t*)0x7fff001fee7c = t866;
    *(uint8_t*)0x7fff001fee7b = t867;
    *(uint8_t*)0x7fff001fee7a = t868;
    *(uint8_t*)0x7fff001fee79 = t869;
    *(uint64_t*)0x7fff001fee78 = v15700;

    // 0x180e135b2: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t870;
    *(uint8_t*)0x7fff001feebe = t871;
    *(uint8_t*)0x7fff001feebd = t872;
    *(uint8_t*)0x7fff001feebc = t873;
    *(uint8_t*)0x7fff001feebb = t874;
    *(uint8_t*)0x7fff001feeba = t875;
    *(uint8_t*)0x7fff001feeb9 = t876;
    *(uint64_t*)0x7fff001feeb8 = v15713;

    // 0x180e135ba: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t877;
    *(uint8_t*)0x7fff001feec6 = t878;
    *(uint8_t*)0x7fff001feec5 = t879;
    *(uint8_t*)0x7fff001feec4 = t880;
    *(uint8_t*)0x7fff001feec3 = t881;
    *(uint8_t*)0x7fff001feec2 = t882;
    *(uint8_t*)0x7fff001feec1 = t883;
    *(uint64_t*)0x7fff001feec0 = v15726;

    // 0x180e135c8: mov qword ptr [rbx + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v15739;

    // 0x180e135d3: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t884;
    *(uint8_t*)0x7fff001fef66 = t885;
    *(uint8_t*)0x7fff001fef65 = t886;
    *(uint8_t*)0x7fff001fef64 = t887;
    *(uint8_t*)0x7fff001fef63 = t888;
    *(uint8_t*)0x7fff001fef62 = t889;
    *(uint8_t*)0x7fff001fef61 = t890;
    *(uint64_t*)0x7fff001fef60 = v15752;

    // 0x180e135de: sub ecx, edi
    *(bytes<0>*)<sym> = t891;

    // 0x180e135f4: add ecx, 0x69
    *(bytes<0>*)<sym> = t892;

    // 0x180e13614: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15843;

    // 0x180e1369f: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t893;
    *(uint8_t*)0x7fff001fefde = t894;
    *(uint8_t*)0x7fff001fefdd = t895;
    *(uint8_t*)0x7fff001fefdc = t896;
    *(uint8_t*)0x7fff001fefdb = t897;
    *(uint8_t*)0x7fff001fefda = t898;
    *(uint8_t*)0x7fff001fefd9 = t899;
    *(uint64_t*)0x7fff001fefd8 = v15981;

    // 0x180e136e6: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t900;
    *(uint8_t*)0x7fff001fefe6 = t901;
    *(uint8_t*)0x7fff001fefe5 = t902;
    *(uint8_t*)0x7fff001fefe4 = t903;
    *(uint8_t*)0x7fff001fefe3 = t904;
    *(uint8_t*)0x7fff001fefe2 = t905;
    *(uint8_t*)0x7fff001fefe1 = t906;
    *(uint64_t*)0x7fff001fefe0 = v16056;

    // 0x18039b2dc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x18039b2e1;

    // 0x18039b2e9: call 0x180199dad
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x18039b2ee;

    // 0x180199dad: push r15
    *(uint8_t*)0x7fff001feff7 = t907;
    *(uint8_t*)0x7fff001feff6 = t908;
    *(uint8_t*)0x7fff001feff5 = t909;
    *(uint8_t*)0x7fff001feff4 = t910;
    *(uint8_t*)0x7fff001feff3 = t911;
    *(uint8_t*)0x7fff001feff2 = t912;
    *(uint8_t*)0x7fff001feff1 = t913;
    *(uint64_t*)0x7fff001feff0 = v16309;

    // 0x180199daf: push r14
    *(uint8_t*)0x7fff001fefef = t914;
    *(uint8_t*)0x7fff001fefee = t915;
    *(uint8_t*)0x7fff001fefed = t916;
    *(uint8_t*)0x7fff001fefec = t917;
    *(uint8_t*)0x7fff001fefeb = t918;
    *(uint8_t*)0x7fff001fefea = t919;
    *(uint8_t*)0x7fff001fefe9 = t920;
    *(uint64_t*)0x7fff001fefe8 = v16313;

    // 0x180199db1: push r13
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe4 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v16333;

    // 0x180199db3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16323;

    // 0x180199db5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t928;
    *(uint8_t*)0x7fff001fefd6 = t929;
    *(uint8_t*)0x7fff001fefd5 = t930;
    *(uint8_t*)0x7fff001fefd4 = t931;
    *(uint8_t*)0x7fff001fefd3 = t932;
    *(uint8_t*)0x7fff001fefd2 = t933;
    *(uint8_t*)0x7fff001fefd1 = t934;
    *(uint64_t*)0x7fff001fefd0 = v16329;

    // 0x180199db6: push rdi
    *(uint8_t*)0x7fff001fefcf = t935;
    *(uint8_t*)0x7fff001fefce = t936;
    *(uint8_t*)0x7fff001fefcd = t937;
    *(uint8_t*)0x7fff001fefcc = t938;
    *(uint8_t*)0x7fff001fefcb = t939;
    *(uint8_t*)0x7fff001fefca = t940;
    *(uint8_t*)0x7fff001fefc9 = t941;
    *(uint64_t*)0x7fff001fefc8 = v16287;

    // 0x180199db7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t942;
    *(uint8_t*)0x7fff001fefc6 = t943;
    *(uint8_t*)0x7fff001fefc5 = t944;
    *(uint8_t*)0x7fff001fefc4 = t945;
    *(uint8_t*)0x7fff001fefc3 = t946;
    *(uint8_t*)0x7fff001fefc2 = t947;
    *(uint8_t*)0x7fff001fefc1 = t948;
    *(uint64_t*)0x7fff001fefc0 = v16343;

    // 0x180199db8: push rbx
    *(uint8_t*)0x7fff001fefbf = t949;
    *(uint8_t*)0x7fff001fefbe = t950;
    *(uint8_t*)0x7fff001fefbd = t951;
    *(uint8_t*)0x7fff001fefbc = t952;
    *(uint8_t*)0x7fff001fefbb = t953;
    *(uint8_t*)0x7fff001fefba = t954;
    *(uint8_t*)0x7fff001fefb9 = t955;
    *(uint64_t*)0x7fff001fefb8 = v16321;

    // 0x180199dc0: mov ebp, r8d
    *(bytes<0>*)<sym> = t956;

    // 0x180199dc3: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fef27 = t957;
    *(uint8_t*)0x7fff001fef26 = t958;
    *(uint8_t*)0x7fff001fef25 = t959;
    *(uint8_t*)0x7fff001fef24 = t960;
    *(uint8_t*)0x7fff001fef23 = t961;
    *(uint8_t*)0x7fff001fef22 = t962;
    *(uint8_t*)0x7fff001fef21 = t963;
    *(uint64_t*)0x7fff001fef20 = v16303;

    // 0x180199e12: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fef2f = t964;
    *(uint8_t*)0x7fff001fef2e = t965;
    *(uint8_t*)0x7fff001fef2d = t966;
    *(uint8_t*)0x7fff001fef2c = t967;
    *(uint8_t*)0x7fff001fef2b = t968;
    *(uint8_t*)0x7fff001fef2a = t969;
    *(uint8_t*)0x7fff001fef29 = t970;
    *(uint64_t*)0x7fff001fef28 = v16483;

    // 0x180199e23: imul eax, esi, 0x5c1fa8c2
    *(bytes<0>*)<sym> = t971;

    // 0x180199e29: xor eax, 0xd2df5554
    *(bytes<0>*)<sym> = t972;

    // 0x180199e2e: test ebp, eax
    *(bytes<0>*)<sym> = t973;

    // 0x180199e32: imul eax, esi, 0x5bf61143
    *(bytes<0>*)<sym> = t974;

    // 0x180199e38: xor eax, 0x9b23dac1
    *(bytes<0>*)<sym> = t975;

    // 0x180199e3d: and eax, ebp
    *(bytes<0>*)<sym> = t976;

    // 0x180199e45: cmp ebp, 0xf
    *(bytes<0>*)<sym> = t977;

    // 0x180199e48: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v16553;

    // 0x180199e4f: cmp ebp, -0xf
    *(bytes<0>*)<sym> = t978;

    // 0x180199e54: imul eax, esi, 0x82cfb751
    *(bytes<0>*)<sym> = t979;

    // 0x180199e5a: xor eax, 0xbeb305fa
    *(bytes<0>*)<sym> = t980;

    // 0x180199e75: mov dword ptr [rcx], eax
    *(uint8_t*)0x7fff001fef67 = t981;
    *(uint8_t*)0x7fff001fef66 = t982;
    *(uint8_t*)0x7fff001fef65 = t983;
    *(uint8_t*)0x7fff001fef64 = t984;
    *(uint32_t*)0x7fff001fef64 = v16632;

    // 0x180199eaf: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v16684;

    // 0x180199efc: call rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x19;
    *(uint8_t*)0x7fff001feef9 = 0x9e;
    *(uint64_t*)0x7fff001feef8 = 0x180199efe;

    // 0xfaec201857d35007: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t985;
    *(uint8_t*)0xfaec201857d35007 = t985;

    // 0xfaec201857d35009: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t986;
    *(uint8_t*)0xfaec201857d35007 = t986;

    // 0xfaec201857d3500b: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t987;
    *(uint8_t*)0xfaec201857d35007 = t987;

    // 0xfaec201857d3500d: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t988;
    *(uint8_t*)0xfaec201857d35007 = t988;

    // 0xfaec201857d3500f: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t989;
    *(uint8_t*)0xfaec201857d35007 = t989;

    // 0xfaec201857d35011: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t990;
    *(uint8_t*)0xfaec201857d35007 = t990;

    // 0xfaec201857d35013: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t991;
    *(uint8_t*)0xfaec201857d35007 = t991;

    // 0xfaec201857d35015: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t992;
    *(uint8_t*)0xfaec201857d35007 = t992;

    // 0xfaec201857d35017: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t993;
    *(uint8_t*)0xfaec201857d35007 = t993;

    // 0xfaec201857d35019: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t994;
    *(uint8_t*)0xfaec201857d35007 = t994;

    // 0xfaec201857d3501b: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t995;
    *(uint8_t*)0xfaec201857d35007 = t995;

    // 0xfaec201857d3501d: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t996;
    *(uint8_t*)0xfaec201857d35007 = t996;

    // 0xfaec201857d3501f: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t997;
    *(uint8_t*)0xfaec201857d35007 = t997;

    // 0xfaec201857d35021: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t998;
    *(uint8_t*)0xfaec201857d35007 = t998;

    // 0xfaec201857d35023: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t999;
    *(uint8_t*)0xfaec201857d35007 = t999;

    // 0xfaec201857d35025: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1000;
    *(uint8_t*)0xfaec201857d35007 = t1000;

    // 0xfaec201857d35027: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1001;
    *(uint8_t*)0xfaec201857d35007 = t1001;

    // 0xfaec201857d35029: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1002;
    *(uint8_t*)0xfaec201857d35007 = t1002;

    // 0xfaec201857d3502b: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1003;
    *(uint8_t*)0xfaec201857d35007 = t1003;

    // 0xfaec201857d3502d: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1004;
    *(uint8_t*)0xfaec201857d35007 = t1004;

    // 0xfaec201857d3502f: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1005;
    *(uint8_t*)0xfaec201857d35007 = t1005;

    // 0xfaec201857d35031: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1006;
    *(uint8_t*)0xfaec201857d35007 = t1006;

    // 0xfaec201857d35033: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1007;
    *(uint8_t*)0xfaec201857d35007 = t1007;

    // 0xfaec201857d35035: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1008;
    *(uint8_t*)0xfaec201857d35007 = t1008;

    // 0xfaec201857d35037: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1009;
    *(uint8_t*)0xfaec201857d35007 = t1009;

    // 0xfaec201857d35039: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1010;
    *(uint8_t*)0xfaec201857d35007 = t1010;

    // 0xfaec201857d3503b: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1011;
    *(uint8_t*)0xfaec201857d35007 = t1011;

    // 0xfaec201857d3503d: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1012;
    *(uint8_t*)0xfaec201857d35007 = t1012;

    // 0xfaec201857d3503f: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1013;
    *(uint8_t*)0xfaec201857d35007 = t1013;

    // 0xfaec201857d35041: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1014;
    *(uint8_t*)0xfaec201857d35007 = t1014;

    // 0xfaec201857d35043: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1015;
    *(uint8_t*)0xfaec201857d35007 = t1015;

    // 0xfaec201857d35045: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1016;
    *(uint8_t*)0xfaec201857d35007 = t1016;

    // 0xfaec201857d35047: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1017;
    *(uint8_t*)0xfaec201857d35007 = t1017;

    // 0xfaec201857d35049: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1018;
    *(uint8_t*)0xfaec201857d35007 = t1018;

    // 0xfaec201857d3504b: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1019;
    *(uint8_t*)0xfaec201857d35007 = t1019;

    // 0xfaec201857d3504d: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1020;
    *(uint8_t*)0xfaec201857d35007 = t1020;

    // 0xfaec201857d3504f: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1021;
    *(uint8_t*)0xfaec201857d35007 = t1021;

    // 0xfaec201857d35051: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1022;
    *(uint8_t*)0xfaec201857d35007 = t1022;

    // 0xfaec201857d35053: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1023;
    *(uint8_t*)0xfaec201857d35007 = t1023;

    // 0xfaec201857d35055: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1024;
    *(uint8_t*)0xfaec201857d35007 = t1024;

    // 0xfaec201857d35057: add byte ptr [rax], al
    *(uint8_t*)0xfaec201857d35007 = t1025;
    *(uint8_t*)0xfaec201857d35007 = t1025;
```
