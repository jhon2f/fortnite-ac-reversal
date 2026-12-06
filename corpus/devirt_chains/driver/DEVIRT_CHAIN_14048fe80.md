# Devirtualized pseudocode — chain driver_14048fe80

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048fe80` |
| seed | `0xbd03dc707750e075` |
| insns_emulated | `2258` |
| expected_insns | `2162` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400f8723` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 1845 |
| stmts after lifting | 3872 |
| constant-only writes before fold | 2275 |
| constant-only writes after fold  | 2275 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1631 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xf35ff34b19ef847a
   rcx = 0x612e3e3a
   rdx = 0x0
   r12 = 0x7fff001ff040
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x1400f8723
```

## CSE common sub-expressions

```
    t1 = (v8347 - v8345)
    t2 = (v8536 - v8345)
    t3 = (v8538 - v8483)
    t4 = (v8349 - v8483)
    t5 = (v8483 + v8345)
    t6 = zext<?>(v8635)
    t7 = zext<?>(v8640)
    t8 = zext<?>(v8648)
    t9 = zext<?>(v8651)
   t10 = zext<?>(v8659)
   t11 = zext<?>(v8668)
   t12 = zext<?>(v8671)
   t13 = zext<?>(v8679)
   t14 = zext<?>(v8688)
   t15 = zext<?>(v8691)
   t16 = zext<?>(v8700)
   t17 = (v8708 >> 0x1b)
   t18 = zext<?>(v8717)
   t19 = zext<?>(v8720)
   t20 = (v8728 >> 0x1a)
   t21 = zext<?>(v8737)
   t22 = zext<?>(v8740)
   t23 = concat(0x0, (((~(v8757) & ~(v8761)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v8773)
   t25 = zext<?>(v8776)
   t26 = zext<?>(v8804)
   t27 = zext<?>(v8813)
   t28 = (v8814 << 0x1b)
   t29 = (v8701 | v8824)
   t30 = zext<?>(v8838)
   t31 = (v8846 >> 0x36)
   t32 = (v8855 >> 0x35)
   t33 = zext<?>(v8864)
   t34 = zext<?>(v8867)
   t35 = zext<?>(v8875)
   t36 = concat(0x0, (((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v8900)
   t38 = zext<?>(v8909)
   t39 = concat(0x0, ((v8930 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v8934)
   t41 = zext<?>(v8942)
   t42 = zext<?>(v8950)
   t43 = zext<?>(v8966)
   t44 = concat(extract<63:16>(v8967), (extract<15:0>(v8848) + zext<?>(v8960)))
   t45 = zext<?>(v8977)
   t46 = zext<?>(v8986)
   t47 = (v8987 << 0x36)
   t48 = (v8831 & v9002)
   t49 = (v9004 | v8995)
   t50 = (v9018 - v9011)
   t51 = zext<?>(v9034)
   t52 = zext<?>(v9037)
   t53 = zext<?>(v9045)
   t54 = zext<?>(v9054)
   t55 = zext<?>(v9063)
   t56 = zext<?>(v9066)
   t57 = zext<?>(v9075)
   t58 = zext<?>(v9080)
   t59 = zext<?>(v9088)
   t60 = zext<?>(v9098)
   t61 = concat(0x0, (((~(v9115) & ~(v9119)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v9131)
   t63 = zext<?>(v9142)
   t64 = zext<?>(v9151)
   t65 = (v9152 << 0x1b)
   t66 = (v9089 | v9162)
   t67 = zext<?>(v9176)
   t68 = zext<?>(v9184)
   t69 = zext<?>(v9192)
   t70 = concat(0x0, (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v9217)
   t72 = zext<?>(v9226)
   t73 = concat(0x0, ((v9247 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v9251)
   t75 = zext<?>(v9259)
   t76 = zext<?>(v9267)
   t77 = concat(extract<63:16>(v8848), (extract<15:0>(v8848) + zext<?>(v9277)))
   t78 = zext<?>(v9319)
   t79 = (v9169 & v9328)
   t80 = zext<?>(v9337)
   t81 = (v9338 << 0x36)
   t82 = (v9330 | v9346)
   t83 = (v9407 - v9353)
   t84 = (v9417 + v9353)
   t85 = (v9353 - v9011)
   t86 = (v9011 + v9030)
   t87 = (v9431 - v9030)
   t88 = (v9574 - v9510)
   t89 = (v9576 - v9364)
   t90 = (v9592 + v9584)
   t91 = (v9604 - v9602)
   t92 = (v9373 - v9602)
   t93 = (v9642 - v9627)
   t94 = (v9658 + v9650)
   t95 = (v9759 + v9747)
   t96 = (v9983 + v9946)
   t97 = (v9987 - v9983)
   t98 = (v10663 ^ v10661)
   t99 = (v10665 * v10661)
  t100 = (v10676 >> 0x3c)
  t101 = (v10685 >> 0x20)
  t102 = (v10687 >> (zext<64>(extract<7:0>(v10678)) & 0x3f))
  t103 = (v10703 ^ v10701)
  t104 = (v10705 * v10701)
  t105 = (v10716 >> 0x3c)
  t106 = (v10725 >> 0x20)
  t107 = (v10727 >> (zext<64>(extract<7:0>(v10718)) & 0x3f))
  t108 = (v10694 ^ v10672)
  t109 = (v10741 * v10661)
  t110 = (v10734 ^ v10712)
  t111 = (v10752 * v10701)
  t112 = (v10748 ^ v10759)
  t113 = (v10770 + v10763)
  t114 = (v10782 ^ v10780)
  t115 = (v10784 * v10780)
  t116 = (v10795 >> 0x3c)
  t117 = (v10804 >> 0x20)
  t118 = (v10806 >> (zext<64>(extract<7:0>(v10797)) & 0x3f))
  t119 = (v10813 ^ v10791)
  t120 = (v10820 * v10780)
  t121 = (v10827 ^ v10759)
  t122 = (v10838 ^ v10831)
  t123 = (v10849 ^ v10847)
  t124 = (v10851 * v10847)
  t125 = (v10862 >> 0x3c)
  t126 = (v10871 >> 0x20)
  t127 = (v10873 >> (zext<64>(extract<7:0>(v10864)) & 0x3f))
  t128 = (v10880 ^ v10858)
  t129 = (v10887 * v10847)
  t130 = (v10894 ^ v10759)
  t131 = (v10905 ^ v10898)
  t132 = (v10907 | v10840)
  t133 = concat(0x0, ((v10941 == 1) ? 0x1 : 0x0))
  t134 = (v10623 ^ v10945)
  t135 = (v10947 * v10945)
  t136 = (v10958 >> 0x3c)
  t137 = (v10967 >> 0x20)
  t138 = (v10969 >> (zext<64>(extract<7:0>(v10960)) & 0x3f))
  t139 = (v10976 ^ v10954)
  t140 = (v10983 * v10945)
  t141 = (v10990 ^ v10759)
  t142 = concat(0x0, ((v11016 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v11020)
  t144 = (v11021 * v10772)
  t145 = (v11036 ^ v11034)
  t146 = (v11038 * v11034)
  t147 = (v11049 >> 0x3c)
  t148 = (v11058 >> 0x20)
  t149 = (v11060 >> (zext<64>(extract<7:0>(v11051)) & 0x3f))
  t150 = (v11076 ^ v11074)
  t151 = (v11078 * v11074)
  t152 = (v11089 >> 0x3c)
  t153 = (v11098 >> 0x20)
  t154 = (v11100 >> (zext<64>(extract<7:0>(v11091)) & 0x3f))
  t155 = (v11067 ^ v11045)
  t156 = (v11114 * v11034)
  t157 = (v11107 ^ v11085)
  t158 = (v11125 * v11074)
  t159 = (v11132 ^ v11121)
  t160 = (v11143 ^ v11136)
  t161 = (v11154 ^ v11152)
  t162 = (v11156 * v11152)
  t163 = (v11167 >> 0x3c)
  t164 = (v11176 >> 0x20)
  t165 = (v11178 >> (zext<64>(extract<7:0>(v11169)) & 0x3f))
  t166 = (v11185 ^ v11163)
  t167 = (v11192 * v11152)
  t168 = (v11199 ^ v11121)
  t169 = (v11210 ^ v11203)
  t170 = (v11221 ^ v11219)
  t171 = (v11223 * v11219)
  t172 = (v11234 >> 0x3c)
  t173 = (v11243 >> 0x20)
  t174 = (v11245 >> (zext<64>(extract<7:0>(v11236)) & 0x3f))
  t175 = (v11212 | v11145)
  t176 = (v11252 ^ v11230)
  t177 = (v11266 * v11219)
  t178 = (v11273 ^ v11121)
  t179 = (v11284 ^ v11277)
  t180 = (v11302 - v11028)
  t181 = (v11304 + 0x96a66)
  t182 = (v11286 | v11259)
  t183 = concat(0x0, ((v11342 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v11352)
  t185 = (v11375 ^ v11373)
  t186 = (v11377 * v11373)
  t187 = (v11388 >> 0x3c)
  t188 = (v11397 >> 0x20)
  t189 = (v11399 >> (zext<64>(extract<7:0>(v11390)) & 0x3f))
  t190 = (v11406 ^ v11384)
  t191 = (v11413 * v11373)
  t192 = (v11420 ^ v11121)
  t193 = (v11333 + v11028)
  t194 = (v11450 - v11442)
  t195 = (v11460 + v11452)
  t196 = (v11462 * v11360)
  t197 = (v11525 + v11442)
  t198 = (v11715 - v11529)
  t199 = (v11931 - v11529)
  t200 = (v11953 ^ v11951)
  t201 = (v11955 * v11951)
  t202 = (v11966 >> 0x3c)
  t203 = (v11975 >> 0x20)
  t204 = (v11977 >> (zext<64>(extract<7:0>(v11968)) & 0x3f))
  t205 = (v11991 + v11941)
  t206 = (v11984 ^ v11962)
  t207 = (v12001 * v11951)
  t208 = (v12014 ^ v12012)
  t209 = (v12016 * v12012)
  t210 = (v12027 >> 0x3c)
  t211 = (v12036 >> 0x20)
  t212 = (v12038 >> (zext<64>(extract<7:0>(v12029)) & 0x3f))
  t213 = (v12045 ^ v12023)
  t214 = (v12052 * v12012)
  t215 = (v12059 ^ v12008)
  t216 = (v12070 ^ v12063)
  t217 = (v12081 ^ v12079)
  t218 = (v12083 * v12079)
  t219 = (v12094 >> 0x3c)
  t220 = (v12103 >> 0x20)
  t221 = (v12105 >> (zext<64>(extract<7:0>(v12096)) & 0x3f))
  t222 = (v12112 ^ v12090)
  t223 = (v12119 * v12079)
  t224 = (v12126 ^ v12008)
  t225 = (v12139 ^ v12137)
  t226 = (v12141 * v12137)
  t227 = (v12152 >> 0x3c)
  t228 = (v12161 >> 0x20)
  t229 = (v12163 >> (zext<64>(extract<7:0>(v12154)) & 0x3f))
  t230 = (v12177 ^ v12130)
  t231 = (v12179 | v12072)
  t232 = (v12170 ^ v12148)
  t233 = (v12193 * v12137)
  t234 = (v12200 ^ v12008)
  t235 = (v12211 ^ v12204)
  t236 = (v12265 - v12257)
  t237 = (v12213 | v12186)
  t238 = concat(0x0, ((v12304 == 1) ? 0x1 : 0x0))
  t239 = (v11949 ^ v12310)
  t240 = (v12312 * v12310)
  t241 = (v12323 >> 0x3c)
  t242 = (v12332 >> 0x20)
  t243 = (v12334 >> (zext<64>(extract<7:0>(v12325)) & 0x3f))
  t244 = (v12341 ^ v12319)
  t245 = (v12366 * v12310)
  t246 = (v12373 ^ v12008)
  t247 = (v12395 - v11529)
  t248 = (v12429 + v12421)
  t249 = (v12257 + v12441)
  t250 = (v12470 + v12462)
  t251 = zext<?>(v12505)
  t252 = zext<?>(v12508)
  t253 = zext<?>(v12516)
  t254 = zext<?>(v12519)
  t255 = zext<?>(v12527)
  t256 = zext<?>(v12536)
  t257 = zext<?>(v12539)
  t258 = zext<?>(v12547)
  t259 = zext<?>(v12556)
  t260 = zext<?>(v12559)
  t261 = zext<?>(v12568)
  t262 = (v12576 >> 0x16)
  t263 = zext<?>(v12585)
  t264 = zext<?>(v12588)
  t265 = (v12596 >> 0x15)
  t266 = zext<?>(v12607)
  t267 = concat(0x0, (((~(v12624) & ~(v12628)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v12737)
  t269 = zext<?>(v12748)
  t270 = zext<?>(v12757)
  t271 = (v12758 << 0x16)
  t272 = (v12768 | v12569)
  t273 = zext<?>(v12782)
  t274 = zext<?>(v12790)
  t275 = (v12811 >> 0x2c)
  t276 = (v12798 >> 0x2b)
  t277 = zext<?>(v12827)
  t278 = zext<?>(v12835)
  t279 = zext<?>(v12844)
  t280 = concat(0x0, ((v12865 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v12869)
  t282 = concat(0x0, (((~(v12886) & ~(v12890)) == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v12894)
  t284 = zext<?>(v12902)
  t285 = zext<?>(v12919)
  t286 = zext<?>(v12928)
  t287 = (v12937 & v12775)
  t288 = zext<?>(v12946)
  t289 = (v12947 << 0x2c)
  t290 = (v12939 | v12955)
  t291 = concat(extract<63:8>(v12791), 0x0)
  t292 = concat(extract<63:8>(v12791), 0x9c)
  t293 = (v12632 - v12962)
  t294 = (v13015 * v12989)
  t295 = (v13066 - v12962)
  t296 = (v13068 - v13017)
  t297 = (v13017 + v12962)
  t298 = (v13090 - v13088)
  t299 = (v13007 - v13116)
  t300 = (v13168 - v13049)
  t301 = (v13178 + v13170)
  t302 = concat(extract<63:8>(v13170), 0x1)
  t303 = (v13245 + v13058)
  t304 = concat(0xc9c8a08784c9c6, ((v11342 == 0) ? 0x1 : 0x0))
  t305 = concat(0x0, (0x9c & ((v11342 == 0) ? 0x1 : 0x0)))
  t306 = zext<?>(v13291)
  t307 = (v13317 - v13319)
  t308 = (v13329 + v13319)
  t309 = (v13310 * v13362)
  t310 = (v13368 | v11320)
  t311 = (v12962 - v12699)
  t312 = (v13377 * v13370)
  t313 = (v13393 & v13389)
  t314 = (v13395 + v13395)
  t315 = (v13389 + v13391)
  t316 = (v13410 - v13402)
  t317 = (v13418 & v13428)
  t318 = (v13420 & v13428)
  t319 = (v13364 + v13446)
  t320 = (v13462 >> 0x2a)
  t321 = (v13391 >> 0x29)
  t322 = zext<?>(v13478)
  t323 = concat(0x0, (((~(v13497) & ~(v13501)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v13505)
  t325 = zext<?>(v13586)
  t326 = zext<?>(v13595)
  t327 = zext<?>(v13604)
  t328 = (v13605 << 0x2a)
  t329 = (v13613 | v13437)
  t330 = (v13385 + v12699)
  t331 = (v13635 - v13627)
  t332 = (v13651 - v13627)
  t333 = (v13700 - v13266)
  t334 = (v13702 + v13360)
  t335 = (v13710 * v12989)
  t336 = (v13620 - v13266)
  t337 = (v13360 - v13712)
  t338 = (v13716 + v13724)
  t339 = (v13352 + v13724)
  t340 = (v13724 + v13702)
  t341 = (v13712 + v13446)
  t342 = (v13841 - v13839)
  t343 = (v13851 + v13843)
  t344 = (v13867 - v13839)
  t345 = (v13887 + v13885)
  t346 = (v13839 + v12441)
  t347 = (v13913 + v13905)
  t348 = (v13962 * v11353)
  t349 = (v13956 - v13970)
  t350 = (v13982 + v13974)
  t351 = (v14004 + v13996)
  t352 = (v14026 + v14018)
  t353 = (v14050 + v14048)
  t354 = (v14064 + v13970)
  t355 = (v14112 + v14104)
  t356 = (v14114 + v12484)
  t357 = (v14296 * v14294)
  t358 = (v14302 >> 0x20)
  t359 = (v14311 >> 0x3c)
  t360 = (v14304 >> (zext<64>(extract<7:0>(v14313)) & 0x3f))
  t361 = (v14327 + 0x8)
  t362 = (v14298 ^ v14320)
  t363 = (v14348 * v14294)
  t364 = (v14355 ^ v14292)
  t365 = (v14366 * v14359)
  t366 = (v14372 ^ v14292)
  t367 = (v14374 ^ v14368)
  t368 = (v14388 * v14359)
  t369 = (v14394 - v14390)
  t370 = zext<?>(v14413)
  t371 = zext<?>(v14418)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2050)
  t380 = extract<55:48>(v2050)
  t381 = extract<47:40>(v2050)
  t382 = extract<39:32>(v2050)
  t383 = extract<31:24>(v2050)
  t384 = extract<23:16>(v2050)
  t385 = extract<15:8>(v2050)
  t386 = extract<63:56>(v2054)
  t387 = extract<55:48>(v2054)
  t388 = extract<47:40>(v2054)
  t389 = extract<39:32>(v2054)
  t390 = extract<31:24>(v2054)
  t391 = extract<23:16>(v2054)
  t392 = extract<15:8>(v2054)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2056)
  t401 = extract<55:48>(v2056)
  t402 = extract<47:40>(v2056)
  t403 = extract<39:32>(v2056)
  t404 = extract<31:24>(v2056)
  t405 = extract<23:16>(v2056)
  t406 = extract<15:8>(v2056)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2053)
  t415 = extract<55:48>(v2053)
  t416 = extract<47:40>(v2053)
  t417 = extract<39:32>(v2053)
  t418 = extract<31:24>(v2053)
  t419 = extract<23:16>(v2053)
  t420 = extract<15:8>(v2053)
  t421 = extract<63:56>(v2055)
  t422 = extract<55:48>(v2055)
  t423 = extract<47:40>(v2055)
  t424 = extract<39:32>(v2055)
  t425 = extract<31:24>(v2055)
  t426 = extract<23:16>(v2055)
  t427 = extract<15:8>(v2055)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v2403)
  t436 = extract<55:48>(v2403)
  t437 = extract<47:40>(v2403)
  t438 = extract<39:32>(v2403)
  t439 = extract<31:24>(v2403)
  t440 = extract<23:16>(v2403)
  t441 = extract<15:8>(v2403)
  t442 = extract<63:56>(v2059)
  t443 = extract<55:48>(v2059)
  t444 = extract<47:40>(v2059)
  t445 = extract<39:32>(v2059)
  t446 = extract<31:24>(v2059)
  t447 = extract<23:16>(v2059)
  t448 = extract<15:8>(v2059)
  t449 = extract<63:56>(v2049)
  t450 = extract<55:48>(v2049)
  t451 = extract<47:40>(v2049)
  t452 = extract<39:32>(v2049)
  t453 = extract<31:24>(v2049)
  t454 = extract<23:16>(v2049)
  t455 = extract<15:8>(v2049)
  t456 = extract<63:56>(v3373)
  t457 = extract<55:48>(v3373)
  t458 = extract<47:40>(v3373)
  t459 = extract<39:32>(v3373)
  t460 = extract<31:24>(v3373)
  t461 = extract<23:16>(v3373)
  t462 = extract<15:8>(v3373)
  t463 = extract<63:56>(v3386)
  t464 = extract<55:48>(v3386)
  t465 = extract<47:40>(v3386)
  t466 = extract<39:32>(v3386)
  t467 = extract<31:24>(v3386)
  t468 = extract<23:16>(v3386)
  t469 = extract<15:8>(v3386)
  t470 = extract<63:56>(v3412)
  t471 = extract<55:48>(v3412)
  t472 = extract<47:40>(v3412)
  t473 = extract<39:32>(v3412)
  t474 = extract<31:24>(v3412)
  t475 = extract<23:16>(v3412)
  t476 = extract<15:8>(v3412)
  t477 = extract<63:56>(v3425)
  t478 = extract<55:48>(v3425)
  t479 = extract<47:40>(v3425)
  t480 = extract<39:32>(v3425)
  t481 = extract<31:24>(v3425)
  t482 = extract<23:16>(v3425)
  t483 = extract<15:8>(v3425)
  t484 = extract<63:56>(v3451)
  t485 = extract<55:48>(v3451)
  t486 = extract<47:40>(v3451)
  t487 = extract<39:32>(v3451)
  t488 = extract<31:24>(v3451)
  t489 = extract<23:16>(v3451)
  t490 = extract<15:8>(v3451)
  t491 = extract<63:56>(v3464)
  t492 = extract<55:48>(v3464)
  t493 = extract<47:40>(v3464)
  t494 = extract<39:32>(v3464)
  t495 = extract<31:24>(v3464)
  t496 = extract<23:16>(v3464)
  t497 = extract<15:8>(v3464)
  t498 = extract<63:56>(v3477)
  t499 = extract<55:48>(v3477)
  t500 = extract<47:40>(v3477)
  t501 = extract<39:32>(v3477)
  t502 = extract<31:24>(v3477)
  t503 = extract<23:16>(v3477)
  t504 = extract<15:8>(v3477)
  t505 = extract<63:56>(v3490)
  t506 = extract<55:48>(v3490)
  t507 = extract<47:40>(v3490)
  t508 = extract<39:32>(v3490)
  t509 = extract<31:24>(v3490)
  t510 = extract<23:16>(v3490)
  t511 = extract<15:8>(v3490)
  t512 = extract<63:56>(v8614)
  t513 = extract<55:48>(v8614)
  t514 = extract<47:40>(v8614)
  t515 = extract<39:32>(v8614)
  t516 = extract<31:24>(v8614)
  t517 = extract<23:16>(v8614)
  t518 = extract<15:8>(v8614)
  t519 = extract<31:0>(v8633)
  t520 = (v8635 & 0x7ffffff)
  t521 = (v8648 & 0x1af23ea)
  t522 = (v8651 + v8651)
  t523 = extract<31:0>((0x5af23ea + v8633))
  t524 = (v8668 & 0x7ffffff)
  t525 = -(v8659)
  t526 = extract<31:0>((v8633 + v8680))
  t527 = (v8688 + 0x5af23ea)
  t528 = (v8691 & 0x7ffffff)
  t529 = extract<31:0>(v8710)
  t530 = (v8717 & 0x7ffffff)
  t531 = extract<31:0>(v8730)
  t532 = (v8737 & 0x7228063)
  t533 = (v8700 - v8671)
  t534 = (v8671 - v8640)
  t535 = ((v8773 + 0x3914031) + zext<?>(v8767))
  t536 = (v8776 - v8740)
  t537 = (v8804 - extract<31:0>(v8763))
  t538 = (v8813 & 0x7ffffff)
  t539 = extract<31:0>(v8857)
  t540 = (v8864 & 0x3ac)
  t541 = (v8776 & 0x7ffffff)
  t542 = (v8838 - v8875)
  t543 = (v8740 + extract<31:0>(v8763))
  t544 = -(v8900)
  t545 = (v8909 & 0x7ffffff)
  t546 = (extract<31:0>(v8932) & extract<31:0>(v8763))
  t547 = (v8934 | extract<31:0>(v8898))
  t548 = (v8942 | v8867)
  t549 = (v8875 - v8720)
  t550 = extract<31:0>(v8848)
  t551 = (extract<31:0>(v8969) - v8950)
  t552 = (v8977 + 0x1d6)
  t553 = (v9034 & 0x1b75cea)
  t554 = (v9037 + v9037)
  t555 = -(v9045)
  t556 = extract<31:0>((v8633 + v9055))
  t557 = (v9063 + 0x5b75cea)
  t558 = extract<31:0>((0x5b75cea + v8633))
  t559 = (v9075 & 0x7ffffff)
  t560 = (v9066 & 0x7ffffff)
  t561 = (extract<31:0>(v8730) & 0x2382d73)
  t562 = (v9088 - v9080)
  t563 = (v9080 - v8640)
  t564 = ((extract<31:0>(v8710) + 0x11c16b9) + zext<?>(v9125))
  t565 = (v9131 - v9098)
  t566 = (v9142 - extract<31:0>(v9121))
  t567 = (v9151 & 0x7ffffff)
  t568 = (v9131 & 0x7ffffff)
  t569 = (extract<31:0>(v8857) & 0x1ce)
  t570 = (v9176 - v9184)
  t571 = (v9098 + extract<31:0>(v9121))
  t572 = -(v9217)
  t573 = (v9226 & 0x7ffffff)
  t574 = (extract<31:0>(v9249) & extract<31:0>(v9121))
  t575 = (v9251 | extract<31:0>(v9215))
  t576 = (v9259 | v9192)
  t577 = (v9184 - v8720)
  t578 = extract<63:56>(v9306)
  t579 = extract<55:48>(v9306)
  t580 = extract<47:40>(v9306)
  t581 = extract<39:32>(v9306)
  t582 = extract<31:24>(v9306)
  t583 = extract<23:16>(v9306)
  t584 = extract<15:8>(v9306)
  t585 = (extract<31:0>(v9298) - v9267)
  t586 = (v9319 + 0xe7)
  t587 = extract<63:56>(v9487)
  t588 = extract<55:48>(v9487)
  t589 = extract<47:40>(v9487)
  t590 = extract<39:32>(v9487)
  t591 = extract<31:24>(v9487)
  t592 = extract<23:16>(v9487)
  t593 = extract<15:8>(v9487)
  t594 = extract<63:56>(v9429)
  t595 = extract<55:48>(v9429)
  t596 = extract<47:40>(v9429)
  t597 = extract<39:32>(v9429)
  t598 = extract<31:24>(v9429)
  t599 = extract<23:16>(v9429)
  t600 = extract<15:8>(v9429)
  t601 = extract<63:56>(v9606)
  t602 = extract<55:48>(v9606)
  t603 = extract<47:40>(v9606)
  t604 = extract<39:32>(v9606)
  t605 = extract<31:24>(v9606)
  t606 = extract<23:16>(v9606)
  t607 = extract<15:8>(v9606)
  t608 = extract<63:56>(v9627)
  t609 = extract<55:48>(v9627)
  t610 = extract<47:40>(v9627)
  t611 = extract<39:32>(v9627)
  t612 = extract<31:24>(v9627)
  t613 = extract<23:16>(v9627)
  t614 = extract<15:8>(v9627)
  t615 = extract<63:56>(v9767)
  t616 = extract<55:48>(v9767)
  t617 = extract<47:40>(v9767)
  t618 = extract<39:32>(v9767)
  t619 = extract<31:24>(v9767)
  t620 = extract<23:16>(v9767)
  t621 = extract<15:8>(v9767)
  t622 = extract<63:56>(v9927)
  t623 = extract<55:48>(v9927)
  t624 = extract<47:40>(v9927)
  t625 = extract<39:32>(v9927)
  t626 = extract<31:24>(v9927)
  t627 = extract<23:16>(v9927)
  t628 = extract<15:8>(v9927)
  t629 = extract<63:56>(v9964)
  t630 = extract<55:48>(v9964)
  t631 = extract<47:40>(v9964)
  t632 = extract<39:32>(v9964)
  t633 = extract<31:24>(v9964)
  t634 = extract<23:16>(v9964)
  t635 = extract<15:8>(v9964)
  t636 = extract<63:56>(v10017)
  t637 = extract<55:48>(v10017)
  t638 = extract<47:40>(v10017)
  t639 = extract<39:32>(v10017)
  t640 = extract<31:24>(v10017)
  t641 = extract<23:16>(v10017)
  t642 = extract<15:8>(v10017)
  t643 = extract<63:56>(v10236)
  t644 = extract<55:48>(v10236)
  t645 = extract<47:40>(v10236)
  t646 = extract<39:32>(v10236)
  t647 = extract<31:24>(v10236)
  t648 = extract<23:16>(v10236)
  t649 = extract<15:8>(v10236)
  t650 = (v10994 - v11001)
  t651 = (extract<31:0>(v11018) & extract<31:0>(v10943))
  t652 = ((v11342 == 0) ? 0x1 : 0x0)
  t653 = (extract<31:0>(v11346) & 0x1)
  t654 = extract<63:56>(v11353)
  t655 = extract<55:48>(v11353)
  t656 = extract<47:40>(v11353)
  t657 = extract<39:32>(v11353)
  t658 = extract<31:24>(v11352)
  t659 = extract<23:16>(v11352)
  t660 = extract<15:8>(v11352)
  t661 = extract<63:56>(v11424)
  t662 = extract<55:48>(v11424)
  t663 = extract<47:40>(v11424)
  t664 = extract<39:32>(v11424)
  t665 = extract<31:24>(v11424)
  t666 = extract<23:16>(v11424)
  t667 = extract<15:8>(v11424)
  t668 = extract<63:56>(v12377)
  t669 = extract<55:48>(v12377)
  t670 = extract<47:40>(v12377)
  t671 = extract<39:32>(v12377)
  t672 = extract<31:24>(v12377)
  t673 = extract<23:16>(v12377)
  t674 = extract<15:8>(v12377)
  t675 = extract<63:56>(v12484)
  t676 = extract<55:48>(v12484)
  t677 = extract<47:40>(v12484)
  t678 = extract<39:32>(v12484)
  t679 = extract<31:24>(v12484)
  t680 = extract<23:16>(v12484)
  t681 = extract<15:8>(v12484)
  t682 = extract<31:0>(v11032)
  t683 = (v12505 & 0x3fffff)
  t684 = (v12516 & 0x144918)
  t685 = (v12519 + v12519)
  t686 = extract<31:0>((0x344918 + v11032))
  t687 = (v12536 & 0x3fffff)
  t688 = -(v12527)
  t689 = extract<31:0>((v12548 + v11032))
  t690 = (v12556 + 0x344918)
  t691 = (v12559 & 0x3fffff)
  t692 = extract<31:0>(v12578)
  t693 = (v12585 & 0x3fffff)
  t694 = (extract<31:0>(v12600) & 0x33575f)
  t695 = (v12568 - v12539)
  t696 = extract<63:56>(v12634)
  t697 = extract<55:48>(v12634)
  t698 = extract<47:40>(v12634)
  t699 = extract<39:32>(v12634)
  t700 = extract<31:24>(v12634)
  t701 = extract<23:16>(v12634)
  t702 = extract<15:8>(v12634)
  t703 = extract<63:56>(v12660)
  t704 = extract<55:48>(v12660)
  t705 = extract<47:40>(v12660)
  t706 = extract<39:32>(v12660)
  t707 = extract<31:24>(v12660)
  t708 = extract<23:16>(v12660)
  t709 = extract<15:8>(v12660)
  t710 = extract<63:56>(v12673)
  t711 = extract<55:48>(v12673)
  t712 = extract<47:40>(v12673)
  t713 = extract<39:32>(v12673)
  t714 = extract<31:24>(v12673)
  t715 = extract<23:16>(v12673)
  t716 = extract<15:8>(v12673)
  t717 = extract<63:56>(v12686)
  t718 = extract<55:48>(v12686)
  t719 = extract<47:40>(v12686)
  t720 = extract<39:32>(v12686)
  t721 = extract<31:24>(v12686)
  t722 = extract<23:16>(v12686)
  t723 = extract<15:8>(v12686)
  t724 = (v12539 - v12508)
  t725 = ((extract<31:0>(v12578) + 0x39abaf) + zext<?>(v12731))
  t726 = (v12737 - v12607)
  t727 = (v12748 - extract<31:0>(v12630))
  t728 = (v12757 & 0x3fffff)
  t729 = (v12737 & 0x3fffff)
  t730 = extract<63:56>(v12598)
  t731 = extract<55:48>(v12598)
  t732 = extract<47:40>(v12598)
  t733 = extract<39:32>(v12598)
  t734 = extract<31:24>(v12598)
  t735 = extract<23:16>(v12598)
  t736 = extract<15:8>(v12598)
  t737 = (extract<31:0>(v12820) & 0x449c3)
  t738 = (v12607 + extract<31:0>(v12630))
  t739 = -(v12835)
  t740 = (v12844 & 0x3fffff)
  t741 = (extract<31:0>(v12867) & extract<31:0>(v12630))
  t742 = (v12782 - v12790)
  t743 = (extract<31:0>(v12892) | v12869)
  t744 = (v12894 + v12827)
  t745 = (v12790 - v12588)
  t746 = (extract<31:0>(v12813) + zext<?>(v12913))
  t747 = (v12919 - v12902)
  t748 = (v12928 + 0x224e1)
  t749 = extract<63:56>(v12989)
  t750 = extract<55:48>(v12989)
  t751 = extract<47:40>(v12989)
  t752 = extract<39:32>(v12989)
  t753 = (0x9c & ((v11342 == 0) ? 0x1 : 0x0))
  t754 = zext<?>(v13290)
  t755 = extract<63:56>(v13333)
  t756 = extract<55:48>(v13333)
  t757 = extract<47:40>(v13333)
  t758 = extract<39:32>(v13333)
  t759 = extract<31:24>(v13333)
  t760 = extract<23:16>(v13333)
  t761 = extract<15:8>(v13333)
  t762 = (extract<31:0>(v13471) & 0x2a2d9a)
  t763 = (v13437 - v13430)
  t764 = (extract<31:0>(v13503) | v13478)
  t765 = (v13430 - v13513)
  t766 = extract<63:56>(v13525)
  t767 = extract<55:48>(v13525)
  t768 = extract<47:40>(v13525)
  t769 = extract<39:32>(v13525)
  t770 = extract<31:24>(v13525)
  t771 = extract<23:16>(v13525)
  t772 = extract<15:8>(v13525)
  t773 = extract<63:56>(v13160)
  t774 = extract<55:48>(v13160)
  t775 = extract<47:40>(v13160)
  t776 = extract<39:32>(v13160)
  t777 = extract<31:24>(v13160)
  t778 = extract<23:16>(v13160)
  t779 = extract<15:8>(v13160)
  t780 = extract<63:56>(v13249)
  t781 = extract<55:48>(v13249)
  t782 = extract<47:40>(v13249)
  t783 = extract<39:32>(v13249)
  t784 = extract<31:24>(v13249)
  t785 = extract<23:16>(v13249)
  t786 = extract<15:8>(v13249)
  t787 = extract<63:56>(v13454)
  t788 = extract<55:48>(v13454)
  t789 = extract<47:40>(v13454)
  t790 = extract<39:32>(v13454)
  t791 = extract<31:24>(v13454)
  t792 = extract<23:16>(v13454)
  t793 = extract<15:8>(v13454)
  t794 = extract<63:56>(v13571)
  t795 = extract<55:48>(v13571)
  t796 = extract<47:40>(v13571)
  t797 = extract<39:32>(v13571)
  t798 = extract<31:24>(v13571)
  t799 = extract<23:16>(v13571)
  t800 = extract<15:8>(v13571)
  t801 = (extract<31:0>(v13464) + zext<?>(v13517))
  t802 = (v13586 - v13505)
  t803 = (v13595 + 0x1516cd)
  t804 = extract<63:56>(v13681)
  t805 = extract<55:48>(v13681)
  t806 = extract<47:40>(v13681)
  t807 = extract<39:32>(v13681)
  t808 = extract<31:24>(v13681)
  t809 = extract<23:16>(v13681)
  t810 = extract<15:8>(v13681)
  t811 = extract<63:56>(v13820)
  t812 = extract<55:48>(v13820)
  t813 = extract<47:40>(v13820)
  t814 = extract<39:32>(v13820)
  t815 = extract<31:24>(v13820)
  t816 = extract<23:16>(v13820)
  t817 = extract<15:8>(v13820)
  t818 = extract<63:56>(v13927)
  t819 = extract<55:48>(v13927)
  t820 = extract<47:40>(v13927)
  t821 = extract<39:32>(v13927)
  t822 = extract<31:24>(v13927)
  t823 = extract<23:16>(v13927)
  t824 = extract<15:8>(v13927)
  t825 = extract<63:56>(v14170)
  t826 = extract<55:48>(v14170)
  t827 = extract<47:40>(v14170)
  t828 = extract<39:32>(v14170)
  t829 = extract<31:24>(v14170)
  t830 = extract<23:16>(v14170)
  t831 = extract<15:8>(v14170)
  t832 = extract<63:56>(v14178)
  t833 = extract<55:48>(v14178)
  t834 = extract<47:40>(v14178)
  t835 = extract<39:32>(v14178)
  t836 = extract<31:24>(v14178)
  t837 = extract<23:16>(v14178)
  t838 = extract<15:8>(v14178)
  t839 = extract<63:56>(v14210)
  t840 = extract<55:48>(v14210)
  t841 = extract<47:40>(v14210)
  t842 = extract<39:32>(v14210)
  t843 = extract<31:24>(v14210)
  t844 = extract<23:16>(v14210)
  t845 = extract<15:8>(v14210)
  t846 = extract<63:56>(v14208)
  t847 = extract<55:48>(v14208)
  t848 = extract<47:40>(v14208)
  t849 = extract<39:32>(v14208)
  t850 = extract<31:24>(v14208)
  t851 = extract<23:16>(v14208)
  t852 = extract<15:8>(v14208)
  t853 = -(v14331)
  t854 = (extract<31:0>(v14359) * 0xe31258cb)
  t855 = (v14413 ^ 0xb7ee5fdb)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14254c187: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a6219d: mov rbp, rsp
    rbp = v2770;

    // 0x141a621a7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141a621af: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141a621be: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a621dd: mov rdi, rcx
    rdi = v2811;

    // 0x141a621e0: mov r9, rcx
    r9 = v2811;

    // 0x141a621e3: xor rdi, rsi
    rdi = v2813;

    // 0x141a621ea: mov rcx, rdi
    rcx = v2826;

    // 0x141a621f1: mov rdx, rdi
    rdx = v2826;

    // 0x141a6220f: mov r8, r9
    r8 = v2817;

    // 0x141a62212: mov rbx, r9
    rbx = v2817;

    // 0x141a62215: xor r8, rdi
    r8 = v2871;

    // 0x141a6221c: mov rcx, r8
    rcx = v2884;

    // 0x141a62223: mov r9, r8
    r9 = v2884;

    // 0x141a62259: mov rsi, rbx
    rsi = v2875;

    // 0x141a62260: xor rsi, rdx
    rsi = v2963;

    // 0x141a62267: mov rcx, rsi
    rcx = v2985;

    // 0x141a6226e: mov r8, rsi
    r8 = v2985;

    // 0x141a6227b: mov rsi, r10
    rsi = v2913;

    // 0x141a62288: mov r10, r9
    r10 = v2943;

    // 0x141a622ac: mov r14, rsi
    r14 = v3066;

    // 0x141a622b5: or rcx, rdi
    rcx = v2956;

    // 0x141a622c6: mov r8, rbx
    r8 = v2875;

    // 0x141a622c9: xor r8, rdi
    r8 = v3103;

    // 0x141a622d0: mov rcx, r8
    rcx = v3114;

    // 0x141a622d7: mov r9, r8
    r9 = v3114;

    // 0x141a62305: mov rcx, r13
    rcx = v3175;

    // 0x141a6230c: imul rcx, r14
    rcx = v3074;

    // 0x141a62341: mov r8, rdi
    r8 = v3257;

    // 0x141a6236d: mov rax, rdi
    rax = v3290;

    // 0x141a6237a: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141a62385: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141a62391: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141a623a9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141a623b5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141a623c4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141a623d3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141a623e2: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141a623f1: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141a62400: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141a62468: mov rsi, r15
    rsi = v2792;

    // 0x141a6246f: mov rax, rsi
    rax = v3627;

    // 0x141a624a6: mov r9, rdi
    r9 = v3727;

    // 0x141a624b3: mov rax, r15
    rax = v2792;

    // 0x141a624f9: mov r8, r11
    r8 = v3503;

    // 0x141a624fc: xor r8, rdi
    r8 = v3871;

    // 0x141a62503: mov rcx, r8
    rcx = v3882;

    // 0x141a6250a: mov rsi, r8
    rsi = v3882;

    // 0x141a62521: or r10, rdx
    r10 = v3913;

    // 0x141a62535: mov r8, r11
    r8 = v3503;

    // 0x141a62538: xor r8, rdi
    r8 = v3938;

    // 0x141a6253f: mov rcx, r8
    rcx = v3949;

    // 0x141a62546: mov rdx, r8
    rdx = v3949;

    // 0x141a62564: mov r9, r11
    r9 = v3503;

    // 0x141a62567: xor r9, r8
    r9 = v3996;

    // 0x141a6256e: mov rcx, r9
    rcx = v4007;

    // 0x141a62575: mov rdi, r9
    rdi = v4007;

    // 0x141a6258c: mov rbx, rcx
    rbx = v4038;

    // 0x141a625aa: mov r8, r11
    r8 = v3503;

    // 0x141a625ad: xor r8, rsi
    r8 = v4076;

    // 0x141a625b4: mov rcx, r8
    rcx = v4087;

    // 0x141a625bb: mov r9, r8
    r9 = v4087;

    // 0x141a625f7: mov rdx, rcx
    rdx = v4118;

    // 0x141a62654: or rdx, r13
    rdx = v3175;

    // 0x141a6265e: imul rcx, rdx
    rcx = v4330;

    // 0x141a62662: mov r13, rdx
    r13 = v4321;

    // 0x141a62677: mov r14, qword ptr [rbp - 0x20]
    r14 = v3257;

    // 0x141a6267f: mov r8, qword ptr [rbp - 0x48]
    r8 = v2807;

    // 0x141a6269b: imul r13, qword ptr [rbp - 8]
    r13 = v3066;

    // 0x141a626a0: mov r11, qword ptr [rbp - 0x10]
    r11 = v3290;

    // 0x141a62728: mov rax, qword ptr [rbp - 0x28]
    rax = v3627;

    // 0x141a62738: mov r15, r10
    r15 = v4664;

    // 0x141a62781: or r9, rcx
    r9 = v4790;

    // 0x141a6278b: imul rsi, qword ptr [rbp - 0x58]
    rsi = v4806;

    // 0x141a62816: mov r8, rdx
    r8 = v4933;

    // 0x141a62861: mov rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x141a628a2: mov rax, qword ptr [rbp - 0x28]
    rax = v3627;

    // 0x141a628cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3760;

    // 0x141a628fe: or rdi, rax
    rdi = v5380;

    // 0x141a62901: mov rax, r14
    rax = v4447;

    // 0x141a62915: mov rcx, rax
    rcx = v5405;

    // 0x141a6291c: mov r11, rax
    r11 = v5405;

    // 0x141a62929: mov rsi, r14
    rsi = v4447;

    // 0x141a6293d: mov rcx, rsi
    rcx = v5452;

    // 0x141a62944: mov rax, rsi
    rax = v5452;

    // 0x141a6295c: mov rdx, r14
    rdx = v4447;

    // 0x141a62970: mov rcx, rdx
    rcx = v5514;

    // 0x141a62977: mov rbx, rdx
    rbx = v5514;

    // 0x141a629a8: mov rdx, r14
    rdx = v4447;

    // 0x141a629bc: mov rcx, rdx
    rcx = v5597;

    // 0x141a629c3: mov rbx, rdx
    rbx = v5597;

    // 0x141a62a44: mov r12, qword ptr [rbp - 0x58]
    r12 = v4321;

    // 0x141a62a52: imul rax, r12
    rax = v5836;

    // 0x141a62a64: mov r11, qword ptr [rbp - 0x20]
    r11 = v3257;

    // 0x141a62a6c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2807;

    // 0x141a62a80: mov rcx, qword ptr [rbp - 8]
    rcx = v3066;

    // 0x141a62a84: imul rcx, r12
    rcx = v5900;

    // 0x141a62a88: mov rax, qword ptr [rbp - 0x10]
    rax = v3290;

    // 0x141a62ad6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x141a62af7: mov r13, qword ptr [rbp - 0x28]
    r13 = v3627;

    // 0x141a62b12: mov r9, r13
    r9 = v6093;

    // 0x141a62b34: mov r8, qword ptr [rbp - 0x18]
    r8 = v3760;

    // 0x141a62b68: or rcx, rdx
    rcx = v6275;

    // 0x141a62b72: imul rsi, r12
    rsi = v6291;

    // 0x141a62b80: mov r10, rsi
    r10 = v6299;

    // 0x141a62b87: mov r13, r14
    r13 = v5874;

    // 0x141a62be4: mov r15, r9
    r15 = v6469;

    // 0x141a62bf8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2913;

    // 0x141a62bfc: mov rax, rbx
    rax = v6498;

    // 0x141a62c19: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2875;

    // 0x141a62c1d: mov r8, rdx
    r8 = v6522;

    // 0x141a62c20: xor r8, rax
    r8 = v6520;

    // 0x141a62c27: mov rcx, r8
    rcx = v6533;

    // 0x141a62c2e: mov r12, r8
    r12 = v6533;

    // 0x141a62c45: mov r10, rdx
    r10 = v6522;

    // 0x141a62c48: xor r10, r9
    r10 = v6569;

    // 0x141a62c4f: mov rcx, r10
    rcx = v6580;

    // 0x141a62c56: mov r8, r10
    r8 = v6580;

    // 0x141a62c78: mov r9, rdx
    r9 = v6522;

    // 0x141a62c7b: xor r9, rax
    r9 = v6631;

    // 0x141a62c82: mov rcx, r9
    rcx = v6642;

    // 0x141a62c89: mov r10, r9
    r10 = v6642;

    // 0x141a62cb7: mov r14, qword ptr [rbp - 0x50]
    r14 = v2792;

    // 0x141a62cbb: mov r8, r14
    r8 = v6707;

    // 0x141a62cc7: or r9, rcx
    r9 = v6673;

    // 0x141a62cd7: mov r10, rdx
    r10 = v6522;

    // 0x141a62cda: xor r10, r9
    r10 = v6737;

    // 0x141a62ce1: mov rcx, r10
    rcx = v6748;

    // 0x141a62ce8: mov r11, r10
    r11 = v6748;

    // 0x141a62cf2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5935;

    // 0x141a62cf6: mov rdx, qword ptr [rbp - 8]
    rdx = v5916;

    // 0x141a62d2f: imul rdi, rcx
    rdi = v6512;

    // 0x141a62d33: mov r11, rcx
    r11 = v6820;

    // 0x141a62d46: mov rdx, rbx
    rdx = v6498;

    // 0x141a62d49: mov rsi, rbx
    rsi = v6498;

    // 0x141a62d6c: imul r9, r11
    r9 = v6882;

    // 0x141a62d70: mov rbx, r11
    rbx = v6849;

    // 0x141a62d87: mov rsi, rdx
    rsi = v6868;

    // 0x141a62db7: imul r8, rbx
    r8 = v6981;

    // 0x141a62dc1: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6954;

    // 0x141a62ddc: mov r14, qword ptr [rbp - 0x20]
    r14 = v3257;

    // 0x141a62de4: add r11, r8
    r11 = v7039;

    // 0x141a62e30: add rdx, r8
    rdx = v7118;

    // 0x141a62e44: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2794;

    // 0x141a62e4b: mov r8, rdx
    r8 = v7151;

    // 0x141a62e4e: xor r8, rsi
    r8 = v7149;

    // 0x141a62e55: mov rcx, r8
    rcx = v7162;

    // 0x141a62e5c: mov r9, r8
    r9 = v7162;

    // 0x141a62e73: mov r10, rdx
    r10 = v7151;

    // 0x141a62e76: xor r10, r8
    r10 = v7198;

    // 0x141a62e7d: mov rcx, r10
    rcx = v7209;

    // 0x141a62e84: mov rbx, r10
    rbx = v7209;

    // 0x141a62ea3: mov r8, rdx
    r8 = v7151;

    // 0x141a62ea6: mov r15, rdx
    r15 = v7151;

    // 0x141a62ea9: xor r8, rsi
    r8 = v7253;

    // 0x141a62eb0: mov rcx, r8
    rcx = v7266;

    // 0x141a62eb7: mov r10, r8
    r10 = v7266;

    // 0x141a62ec8: mov r8, r14
    r8 = v7047;

    // 0x141a62f12: mov r10, r15
    r10 = v7257;

    // 0x141a62f15: xor r10, rsi
    r10 = v7384;

    // 0x141a62f1c: mov rcx, r10
    rcx = v7395;

    // 0x141a62f23: mov rax, r10
    rax = v7395;

    // 0x141a62f45: mov r10, r15
    r10 = v7257;

    // 0x141a62f48: xor r10, rdi
    r10 = v7444;

    // 0x141a62f4f: mov rcx, r10
    rcx = v7455;

    // 0x141a62f56: mov r15, r10
    r15 = v7455;

    // 0x141a62fa5: mov r10, qword ptr [rbp - 0x40]
    r10 = v2875;

    // 0x141a62fa9: xor r10, rax
    r10 = v7565;

    // 0x141a62fb0: mov rcx, r10
    rcx = v7576;

    // 0x141a62fb7: mov rbx, r10
    rbx = v7576;

    // 0x141a62fcf: mov r14, rbx
    r14 = v7616;

    // 0x141a62fd9: or rsi, qword ptr [rbp - 0xc8]
    rsi = v7563;

    // 0x141a62fe8: imul r11, rsi
    r11 = v7325;

    // 0x141a62ffd: mov rsi, rdx
    rsi = v7424;

    // 0x141a63000: mov r15, rdx
    r15 = v7424;

    // 0x141a63003: xor r15, r10
    r15 = v7675;

    // 0x141a6300a: mov rcx, r15
    rcx = v7688;

    // 0x141a63011: mov rbx, r15
    rbx = v7688;

    // 0x141a63039: mov r15, rdx
    r15 = v7424;

    // 0x141a6303c: xor r15, r10
    r15 = v7738;

    // 0x141a63043: mov rcx, r15
    rcx = v7749;

    // 0x141a6304a: mov r14, r15
    r14 = v7749;

    // 0x141a63068: mov rax, rdx
    rax = v7424;

    // 0x141a6306b: xor rax, r10
    rax = v7796;

    // 0x141a63072: mov rcx, rax
    rcx = v7807;

    // 0x141a63079: mov r15, rax
    r15 = v7807;

    // 0x141a630a7: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7719;

    // 0x141a630ac: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x141a630db: mov rax, rsi
    rax = v7677;

    // 0x141a630e5: xor rax, r10
    rax = v7927;

    // 0x141a630ec: mov rcx, rax
    rcx = v7949;

    // 0x141a630f3: mov r15, rax
    r15 = v7949;

    // 0x141a6311e: mov r15, rdx
    r15 = v8022;

    // 0x141a6312b: mov r10, rsi
    r10 = v7677;

    // 0x141a6312e: xor r10, rdx
    r10 = v8026;

    // 0x141a63135: mov rcx, r10
    rcx = v8037;

    // 0x141a6313c: mov rsi, r10
    rsi = v8037;

    // 0x141a6315d: mov rax, rsi
    rax = v8086;

    // 0x141a63163: sub rax, rbx
    rax = v8106;

    // 0x141a63170: mov r10, qword ptr [rbp - 0x40]
    r10 = v2875;

    // 0x141a63174: xor r10, rdx
    r10 = v8122;

    // 0x141a6317b: mov rcx, r10
    rcx = v8133;

    // 0x141a63182: mov rsi, r10
    rsi = v8133;

    // 0x141a63199: mov r14, qword ptr [rbp - 0x18]
    r14 = v6849;

    // 0x141a631ae: mov rax, rsi
    rax = v8192;

    // 0x141a631bf: sub rax, rbx
    rax = v8212;

    // 0x141a631c2: sub rax, rcx
    rax = v8235;

    // 0x141a631df: add r9, rbx
    r9 = v8277;

    // 0x141a631e2: add r9, rcx
    r9 = v8285;

    // 0x141a631fa: add rax, rdx
    rax = v8303;

    // 0x141a63201: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3464;

    // 0x141a63208: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3373;

    // 0x141a6320f: sub rsi, rdx
    rsi = t1;

    // 0x141a63214: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7524;

    // 0x141a63222: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7371;

    // 0x141a6322c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4156;

    // 0x141a6324b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5812;

    // 0x141a6325e: mov rax, rcx
    rax = v8445;

    // 0x141a63261: or rax, qword ptr [rbp - 0x68]
    rax = v3175;

    // 0x141a63269: imul rax, rsi
    rax = v8349;

    // 0x141a6329a: mov rcx, rdi
    rcx = v8517;

    // 0x141a6329d: sub rcx, rdx
    rcx = t2;

    // 0x141a632a0: sub rcx, rax
    rcx = t3;

    // 0x141a632a3: sub rsi, rax
    rsi = t4;

    // 0x141a632a6: add rax, rdx
    rax = t5;

    // 0x141a632ae: add rax, rcx
    rax = v8562;

    // 0x141a632b1: sub rsi, rcx
    rsi = v8554;

    // 0x141a632b4: mov rcx, rsi
    rcx = v8582;

    // 0x141a632b7: or r15, r14
    r15 = v8174;

    // 0x141a632c2: add rcx, rax
    rcx = v8574;

    // 0x141a632cc: mov r10, qword ptr [rbp - 0x128]
    r10 = v3425;

    // 0x141a632d3: mov r14d, r10d
    r14 = t6;

    // 0x141a632db: and r14d, ecx
    r14 = t7;

    // 0x141a632de: mov eax, r10d
    rax = t8;

    // 0x141a632e1: and eax, 0x1af23ea
    rax = t9;

    // 0x141a632e6: add eax, eax
    rax = t10;

    // 0x141a632e8: lea esi, [r10 + 0x5af23ea]
    rsi = t11;

    // 0x141a632ef: and esi, ecx
    rsi = t12;

    // 0x141a632f1: neg eax
    rax = t13;

    // 0x141a632f3: lea ebx, [r10 + rax]
    rbx = t14;

    // 0x141a632f7: add ebx, 0x5af23ea
    rbx = t15;

    // 0x141a632fd: and ebx, ecx
    rbx = t16;

    // 0x141a632ff: mov r9, r10
    r9 = v8633;

    // 0x141a63302: shr r9, 0x1b
    r9 = t17;

    // 0x141a63306: mov r15d, r9d
    r15 = t18;

    // 0x141a63309: and r15d, ecx
    r15 = t19;

    // 0x141a6330c: mov r8, r10
    r8 = v8633;

    // 0x141a6330f: shr r8, 0x1a
    r8 = t20;

    // 0x141a63313: mov eax, r8d
    rax = t21;

    // 0x141a63316: and eax, 0x7228063
    rax = t22;

    // 0x141a6331f: seta dil
    rdi = t23;

    // 0x141a63326: mov r13d, r9d
    r13 = t24;

    // 0x141a63329: adc r13d, 0x3914031
    r13 = t25;

    // 0x141a6333a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7130;

    // 0x141a63341: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7053;

    // 0x141a6334c: mov esi, r13d
    rsi = t25;

    // 0x141a6334f: sub esi, eax
    rsi = t26;

    // 0x141a63351: sub esi, edi
    rsi = t27;

    // 0x141a63353: mov r12d, esi
    r12 = t27;

    // 0x141a63356: shl rsi, 0x1b
    rsi = t28;

    // 0x141a6335a: or rbx, rsi
    rbx = t29;

    // 0x141a6335d: and r12d, ecx
    r12 = t30;

    // 0x141a63360: mov r11, r10
    r11 = v8633;

    // 0x141a63363: shr r11, 0x36
    r11 = t31;

    // 0x141a63367: mov rsi, r10
    rsi = v8633;

    // 0x141a6336a: shr rsi, 0x35
    rsi = t32;

    // 0x141a6336e: mov edx, esi
    rdx = t33;

    // 0x141a63370: and edx, 0x3ac
    rdx = t34;

    // 0x141a63376: and r13d, ecx
    r13 = t35;

    // 0x141a6337e: seta cl
    rcx = t36;

    // 0x141a63381: add eax, edi
    rax = t37;

    // 0x141a63383: neg eax
    rax = t38;

    // 0x141a6338d: sete r12b
    r12 = t39;

    // 0x141a63391: and r12d, edi
    r12 = t40;

    // 0x141a63394: or r12d, ecx
    r12 = t41;

    // 0x141a63397: or r12d, edx
    r12 = t42;

    // 0x141a6339d: mov eax, r11d
    rax = t43;

    // 0x141a633a0: adc ax, 0
    rax = t44;

    // 0x141a633a4: sub eax, r12d
    rax = t45;

    // 0x141a633a7: add eax, 0x1d6
    rax = t46;

    // 0x141a633ac: shl rax, 0x36
    rax = t47;

    // 0x141a633ba: and rbx, rcx
    rbx = t48;

    // 0x141a633bd: or rbx, rax
    rbx = t49;

    // 0x141a633c0: mov r12, qword ptr [rbp - 0x130]
    r12 = v3386;

    // 0x141a633c7: sub r12, rbx
    r12 = t50;

    // 0x141a633ca: mov r13, qword ptr [rbp - 8]
    r13 = v8465;

    // 0x141a633ce: imul r13, r12
    r13 = v9020;

    // 0x141a633d2: mov eax, r10d
    rax = t51;

    // 0x141a633d5: and eax, 0x1b75cea
    rax = t52;

    // 0x141a633da: add eax, eax
    rax = t53;

    // 0x141a633dc: neg eax
    rax = t54;

    // 0x141a633de: lea edi, [r10 + rax]
    rdi = t55;

    // 0x141a633e2: add edi, 0x5b75cea
    rdi = t56;

    // 0x141a633e8: lea ecx, [r10 + 0x5b75cea]
    rcx = t57;

    // 0x141a633f4: and ecx, eax
    rcx = t58;

    // 0x141a633f6: and edi, eax
    rdi = t59;

    // 0x141a633fe: and r8d, 0x2382d73
    r8 = t60;

    // 0x141a63409: seta al
    rax = t61;

    // 0x141a6340f: adc r9d, 0x11c16b9
    r9 = t62;

    // 0x141a63416: mov ecx, r9d
    rcx = t62;

    // 0x141a63419: sub ecx, r8d
    rcx = t63;

    // 0x141a6341c: sub ecx, eax
    rcx = t64;

    // 0x141a6341e: mov edx, ecx
    rdx = t64;

    // 0x141a63420: shl rcx, 0x1b
    rcx = t65;

    // 0x141a63424: or rdi, rcx
    rdi = t66;

    // 0x141a63427: and edx, r10d
    rdx = t67;

    // 0x141a6342a: and r9d, r10d
    r9 = t68;

    // 0x141a6342d: and esi, 0x1ce
    rsi = t69;

    // 0x141a63438: seta cl
    rcx = t70;

    // 0x141a6343b: add r8d, eax
    r8 = t71;

    // 0x141a6343e: neg r8d
    r8 = t72;

    // 0x141a6344a: sete dl
    rdx = t73;

    // 0x141a6344d: and edx, eax
    rdx = t74;

    // 0x141a6344f: or edx, ecx
    rdx = t75;

    // 0x141a63451: or edx, esi
    rdx = t76;

    // 0x141a63456: mov r10, qword ptr [rbp - 0x118]
    r10 = v2673;

    // 0x141a6345d: mov rax, qword ptr [rbp - 0x20]
    rax = v8326;

    // 0x141a63464: adc r11w, 0
    r11 = t77;

    // 0x141a63469: mov rax, qword ptr [rbp - 0xa8]
    rax = v8614;

    // 0x141a63474: sub r11d, edx
    r11 = t78;

    // 0x141a63481: and rdi, rax
    rdi = t79;

    // 0x141a63484: add r11d, 0xe7
    r11 = t80;

    // 0x141a6348b: shl r11, 0x36
    r11 = t81;

    // 0x141a6348f: or rdi, r11
    rdi = t82;

    // 0x141a6349c: mov rax, qword ptr [rbp - 0x48]
    rax = v2807;

    // 0x141a634b8: or rax, qword ptr [rbp - 0x158]
    rax = v3227;

    // 0x141a634bf: mov r11, qword ptr [rbp - 0x80]
    r11 = v8592;

    // 0x141a634c3: or rax, r11
    rax = v9391;

    // 0x141a634c6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3412;

    // 0x141a634cd: sub rdx, rdi
    rdx = t83;

    // 0x141a634d0: imul rdx, rax
    rdx = v9409;

    // 0x141a634d4: add rdx, rdi
    rdx = t84;

    // 0x141a634d7: mov r8, rdx
    r8 = v9421;

    // 0x141a634da: sub rdi, rbx
    rdi = t85;

    // 0x141a634dd: lea rdx, [rbx + r13]
    rdx = t86;

    // 0x141a634e1: sub rdi, r13
    rdi = t87;

    // 0x141a634e4: mov r9, r12
    r9 = v9020;

    // 0x141a634ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v7878;

    // 0x141a634f2: add rdx, rdi
    rdx = v9439;

    // 0x141a634f5: sub r9, rdi
    r9 = v9451;

    // 0x141a634fc: mov rbx, r11
    rbx = v9398;

    // 0x141a634ff: add r9, rdx
    r9 = v9465;

    // 0x141a63502: mov r12, r10
    r12 = v9283;

    // 0x141a63509: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3399;

    // 0x141a63510: mov r15, qword ptr [rbp - 0x50]
    r15 = v2792;

    // 0x141a6351e: mov rdi, rdx
    rdi = v9520;

    // 0x141a6352e: imul rdx, rax
    rdx = v9532;

    // 0x141a63541: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3451;

    // 0x141a63548: sub rdx, r15
    rdx = t88;

    // 0x141a6354b: sub rdx, rcx
    rdx = t89;

    // 0x141a63558: add r11, rdx
    r11 = t90;

    // 0x141a6355b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3477;

    // 0x141a63562: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3490;

    // 0x141a63569: sub rdi, r8
    rdi = t91;

    // 0x141a63573: mov rdx, qword ptr [rbp - 8]
    rdx = v8465;

    // 0x141a63577: imul rdx, rdi
    rdx = v9606;

    // 0x141a6357f: sub rsi, r8
    rsi = t92;

    // 0x141a63582: sub rsi, rdx
    rsi = t93;

    // 0x141a6358f: add rdx, rsi
    rdx = t94;

    // 0x141a63596: mov r9, r13
    r9 = v9459;

    // 0x141a635a3: mov r14, qword ptr [rbp - 0x78]
    r14 = v7643;

    // 0x141a635a7: imul rdi, r14
    rdi = v9674;

    // 0x141a635b8: mov r10, qword ptr [rbp - 0x68]
    r10 = v3175;

    // 0x141a635bc: imul rsi, r10
    rsi = v9684;

    // 0x141a635d4: or r9, r10
    r9 = v9692;

    // 0x141a635d7: or r9, rbx
    r9 = v9720;

    // 0x141a635da: mov r10, qword ptr [rbp - 0x98]
    r10 = v8445;

    // 0x141a635e1: or r10, r9
    r10 = v9727;

    // 0x141a635e4: imul r10, r11
    r10 = v9594;

    // 0x141a635e8: mov r11, r10
    r11 = v9743;

    // 0x141a635fb: add r10, r11
    r10 = t95;

    // 0x141a63606: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2794;

    // 0x141a6360d: mov r13, qword ptr [rbp - 0x60]
    r13 = v6469;

    // 0x141a63614: mov rcx, r10
    rcx = v9790;

    // 0x141a6361c: add r13, rcx
    r13 = v9788;

    // 0x141a6361f: mov r15, qword ptr [rbp - 0x120]
    r15 = v5014;

    // 0x141a63629: imul r15, qword ptr [rbp - 0x38]
    r15 = v9814;

    // 0x141a6362e: mov r11, qword ptr [rbp - 0x138]
    r11 = v3503;

    // 0x141a63646: add r15, rcx
    r15 = v9822;

    // 0x141a6364c: add r13, r11
    r13 = v9848;

    // 0x141a6364f: sub r10, r11
    r10 = v9864;

    // 0x141a63652: imul r10, r9
    r10 = v9880;

    // 0x141a63661: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3464;

    // 0x141a63668: mov r9, qword ptr [rbp - 0x58]
    r9 = v7358;

    // 0x141a6366c: sub rcx, r9
    rcx = v9911;

    // 0x141a6366f: imul rcx, rax
    rcx = v9915;

    // 0x141a63673: add rcx, r9
    rcx = v9923;

    // 0x141a6367e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3477;

    // 0x141a63685: mov rcx, r10
    rcx = v9946;

    // 0x141a63688: mov r9, qword ptr [rbp - 0x110]
    r9 = v7677;

    // 0x141a6368f: sub rcx, r9
    rcx = v9948;

    // 0x141a63692: imul rcx, rax
    rcx = v9952;

    // 0x141a63696: add rcx, r9
    rcx = v9960;

    // 0x141a636a1: mov r9, qword ptr [rbp - 8]
    r9 = v9627;

    // 0x141a636a5: lea rax, [r9 + r10]
    rax = t96;

    // 0x141a636a9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9606;

    // 0x141a636b0: sub rcx, r9
    rcx = t97;

    // 0x141a636b3: add rax, rdx
    rax = v9985;

    // 0x141a636b6: sub rcx, rdx
    rcx = v9989;

    // 0x141a636bd: add rcx, rax
    rcx = v9997;

    // 0x141a636d2: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3360;

    // 0x141a636eb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8192;

    // 0x141a636f2: sub rdx, rax
    rdx = v10062;

    // 0x141a63711: add rdx, rax
    rdx = v10092;

    // 0x141a63714: add rdx, rcx
    rdx = v10094;

    // 0x141a63745: imul rax, r14
    rax = v10150;

    // 0x141a63749: sub rdi, r8
    rdi = v9698;

    // 0x141a63767: add rax, r8
    rax = v10186;

    // 0x141a6376a: add rax, rcx
    rax = v10194;

    // 0x141a63785: pop rbp
    rbp = v2057;

    // 0x142219893: mov rbp, rsp
    rbp = v10241;

    // 0x14221989d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v10131;

    // 0x1422198c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422198fe: imul rsi, rdx
    rsi = v10340;

    // 0x142219905: mov r9, rdi
    r9 = v10352;

    // 0x14221994f: add r9, rsi
    r9 = v10360;

    // 0x14221997a: sub rdi, rsi
    rdi = v10481;

    // 0x14221998a: mov r14, rcx
    r14 = v10499;

    // 0x1422199cb: sub rsi, rdi
    rsi = v10558;

    // 0x1422199db: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1422199ed: add rcx, rdi
    rcx = v10597;

    // 0x1422199fd: mov rsi, qword ptr [r12 + 0x150]
    rsi = v9927;

    // 0x142219a09: mov r13, r9
    r13 = v10470;

    // 0x142219a10: add rdi, r8
    rdi = v10615;

    // 0x142219a21: mov r10, rsi
    r10 = v10623;

    // 0x142219a24: xor r10, r8
    r10 = t98;

    // 0x142219a27: imul r10, r8
    r10 = t99;

    // 0x142219a2b: mov rcx, r10
    rcx = v10672;

    // 0x142219a2e: shr rcx, 0x3c
    rcx = t100;

    // 0x142219a32: mov r9, r10
    r9 = v10672;

    // 0x142219a35: shr r9, 0x20
    r9 = t101;

    // 0x142219a39: shr r9, cl
    r9 = t102;

    // 0x142219a46: mov rbx, rsi
    rbx = v10623;

    // 0x142219a49: xor rbx, r11
    rbx = t103;

    // 0x142219a4c: imul rbx, r11
    rbx = t104;

    // 0x142219a50: mov rcx, rbx
    rcx = v10712;

    // 0x142219a53: shr rcx, 0x3c
    rcx = t105;

    // 0x142219a57: mov rdi, rbx
    rdi = v10712;

    // 0x142219a5a: shr rdi, 0x20
    rdi = t106;

    // 0x142219a5e: shr rdi, cl
    rdi = t107;

    // 0x142219a61: xor r9, r10
    r9 = t108;

    // 0x142219a64: imul r9, r8
    r9 = t109;

    // 0x142219a68: xor rdi, rbx
    rdi = t110;

    // 0x142219a6b: imul rdi, r11
    rdi = t111;

    // 0x142219a6f: xor r9, rdi
    r9 = t112;

    // 0x142219a7c: add r8, r9
    r8 = t113;

    // 0x142219a89: mov r10, rsi
    r10 = v10623;

    // 0x142219a8c: xor r10, r9
    r10 = t114;

    // 0x142219a8f: imul r10, r9
    r10 = t115;

    // 0x142219a93: mov rcx, r10
    rcx = v10791;

    // 0x142219a96: shr rcx, 0x3c
    rcx = t116;

    // 0x142219a9a: mov r11, r10
    r11 = v10791;

    // 0x142219a9d: shr r11, 0x20
    r11 = t117;

    // 0x142219aa1: shr r11, cl
    r11 = t118;

    // 0x142219aa4: xor r11, r10
    r11 = t119;

    // 0x142219aa7: imul r11, r9
    r11 = t120;

    // 0x142219aab: xor r11, rdi
    r11 = t121;

    // 0x142219ab8: xor r9, r11
    r9 = t122;

    // 0x142219ac5: mov r11, rsi
    r11 = v10623;

    // 0x142219ac8: xor r11, r10
    r11 = t123;

    // 0x142219acb: imul r11, r10
    r11 = t124;

    // 0x142219acf: mov rcx, r11
    rcx = v10858;

    // 0x142219ad2: shr rcx, 0x3c
    rcx = t125;

    // 0x142219ad6: mov rbx, r11
    rbx = v10858;

    // 0x142219ad9: shr rbx, 0x20
    rbx = t126;

    // 0x142219add: shr rbx, cl
    rbx = t127;

    // 0x142219ae0: xor rbx, r11
    rbx = t128;

    // 0x142219ae3: imul rbx, r10
    rbx = t129;

    // 0x142219ae7: xor rbx, rdi
    rbx = t130;

    // 0x142219af4: xor rcx, rbx
    rcx = t131;

    // 0x142219b04: or rcx, r9
    rcx = t132;

    // 0x142219b07: sete bl
    rbx = t133;

    // 0x142219b14: xor rsi, r9
    rsi = t134;

    // 0x142219b17: imul rsi, r9
    rsi = t135;

    // 0x142219b1b: mov rcx, rsi
    rcx = v10954;

    // 0x142219b1e: shr rcx, 0x3c
    rcx = t136;

    // 0x142219b22: mov r10, rsi
    r10 = v10954;

    // 0x142219b25: shr r10, 0x20
    r10 = t137;

    // 0x142219b29: shr r10, cl
    r10 = t138;

    // 0x142219b2c: xor r10, rsi
    r10 = t139;

    // 0x142219b2f: imul r10, r9
    r10 = t140;

    // 0x142219b33: xor r10, rdi
    r10 = t141;

    // 0x142219b45: sete sil
    rsi = t142;

    // 0x142219b49: and esi, ebx
    rsi = t143;

    // 0x142219b4b: imul rsi, r8
    rsi = t144;

    // 0x142219b4f: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142219b61: mov r9, r13
    r9 = v11032;

    // 0x142219b64: xor r9, r8
    r9 = t145;

    // 0x142219b67: imul r9, r8
    r9 = t146;

    // 0x142219b6b: mov rcx, r9
    rcx = v11045;

    // 0x142219b6e: shr rcx, 0x3c
    rcx = t147;

    // 0x142219b72: mov rdi, r9
    rdi = v11045;

    // 0x142219b75: shr rdi, 0x20
    rdi = t148;

    // 0x142219b79: shr rdi, cl
    rdi = t149;

    // 0x142219b86: mov r11, r13
    r11 = v11032;

    // 0x142219b89: xor r11, r10
    r11 = t150;

    // 0x142219b8c: imul r11, r10
    r11 = t151;

    // 0x142219b90: mov rcx, r11
    rcx = v11085;

    // 0x142219b93: shr rcx, 0x3c
    rcx = t152;

    // 0x142219b97: mov rbx, r11
    rbx = v11085;

    // 0x142219b9a: shr rbx, 0x20
    rbx = t153;

    // 0x142219b9e: shr rbx, cl
    rbx = t154;

    // 0x142219ba1: xor rdi, r9
    rdi = t155;

    // 0x142219ba4: imul rdi, r8
    rdi = t156;

    // 0x142219ba8: xor rbx, r11
    rbx = t157;

    // 0x142219bab: imul rbx, r10
    rbx = t158;

    // 0x142219baf: xor rbx, rdi
    rbx = t159;

    // 0x142219bbc: xor r8, rbx
    r8 = t160;

    // 0x142219bc9: mov r10, r13
    r10 = v11032;

    // 0x142219bcc: xor r10, r9
    r10 = t161;

    // 0x142219bcf: imul r10, r9
    r10 = t162;

    // 0x142219bd3: mov rcx, r10
    rcx = v11163;

    // 0x142219bd6: shr rcx, 0x3c
    rcx = t163;

    // 0x142219bda: mov r11, r10
    r11 = v11163;

    // 0x142219bdd: shr r11, 0x20
    r11 = t164;

    // 0x142219be1: shr r11, cl
    r11 = t165;

    // 0x142219be4: xor r11, r10
    r11 = t166;

    // 0x142219be7: imul r11, r9
    r11 = t167;

    // 0x142219beb: xor r11, rdi
    r11 = t168;

    // 0x142219bf8: xor r9, r11
    r9 = t169;

    // 0x142219c05: mov r11, r13
    r11 = v11032;

    // 0x142219c08: xor r11, r10
    r11 = t170;

    // 0x142219c0b: imul r11, r10
    r11 = t171;

    // 0x142219c0f: mov rcx, r11
    rcx = v11230;

    // 0x142219c12: shr rcx, 0x3c
    rcx = t172;

    // 0x142219c16: mov rbx, r11
    rbx = v11230;

    // 0x142219c19: shr rbx, 0x20
    rbx = t173;

    // 0x142219c1d: shr rbx, cl
    rbx = t174;

    // 0x142219c20: or r9, r8
    r9 = t175;

    // 0x142219c23: xor rbx, r11
    rbx = t176;

    // 0x142219c26: imul rbx, r10
    rbx = t177;

    // 0x142219c2a: xor rbx, rdi
    rbx = t178;

    // 0x142219c37: xor rcx, rbx
    rcx = t179;

    // 0x142219c49: sub r8, rsi
    r8 = t180;

    // 0x142219c4c: add r8, 0x96a66
    r8 = t181;

    // 0x142219c5b: imul r8, r10
    r8 = v11312;

    // 0x142219c5f: or rcx, r9
    rcx = t182;

    // 0x142219c67: sete cl
    rcx = t183;

    // 0x142219c6e: and ecx, edx
    rcx = t184;

    // 0x142219c70: mov r10, rcx
    r10 = v11353;

    // 0x142219c81: mov r9, r13
    r9 = v11032;

    // 0x142219c84: xor r9, rdx
    r9 = t185;

    // 0x142219c87: imul r9, rdx
    r9 = t186;

    // 0x142219c8b: mov rcx, r9
    rcx = v11384;

    // 0x142219c8e: shr rcx, 0x3c
    rcx = t187;

    // 0x142219c92: mov r11, r9
    r11 = v11384;

    // 0x142219c95: shr r11, 0x20
    r11 = t188;

    // 0x142219c99: shr r11, cl
    r11 = t189;

    // 0x142219c9c: xor r11, r9
    r11 = t190;

    // 0x142219c9f: imul r11, rdx
    r11 = t191;

    // 0x142219ca3: xor r11, rdi
    r11 = t192;

    // 0x142219cad: add r8, rsi
    r8 = t193;

    // 0x142219cb0: mov rcx, r11
    rcx = v11424;

    // 0x142219cb3: sub rcx, r8
    rcx = t194;

    // 0x142219cc0: add r14, rcx
    r14 = t195;

    // 0x142219cc3: mov r11, r12
    r11 = v9495;

    // 0x142219cca: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v9892;

    // 0x142219cdc: mov r9, rdx
    r9 = v11483;

    // 0x142219cdf: xor r9, rsi
    r9 = v11485;

    // 0x142219ce6: mov rcx, r9
    rcx = v11496;

    // 0x142219ced: mov rdi, r9
    rdi = v11496;

    // 0x142219cf7: imul r14, r10
    r14 = t196;

    // 0x142219cfb: add r14, r8
    r14 = t197;

    // 0x142219d0f: mov r9, rdx
    r9 = v11483;

    // 0x142219d12: xor r9, r8
    r9 = v11548;

    // 0x142219d19: mov rcx, r9
    rcx = v11559;

    // 0x142219d20: mov rsi, r9
    rsi = v11559;

    // 0x142219d3e: mov r9, rdx
    r9 = v11483;

    // 0x142219d41: xor r9, r8
    r9 = v11606;

    // 0x142219d48: mov rcx, r9
    rcx = v11617;

    // 0x142219d4f: mov r10, r9
    r10 = v11617;

    // 0x142219d66: mov rdi, rcx
    rdi = v11648;

    // 0x142219d9d: sub r12, r14
    r12 = t198;

    // 0x142219dab: mov rcx, rdi
    rcx = v11655;

    // 0x142219dc0: mov rdi, rdx
    rdi = v11483;

    // 0x142219dc3: xor rdi, rax
    rdi = v11760;

    // 0x142219dca: mov rcx, rdi
    rcx = v11771;

    // 0x142219dd1: mov r8, rdi
    r8 = v11771;

    // 0x142219e06: mov rdi, rcx
    rdi = v11844;

    // 0x142219e17: xor rdx, rax
    rdx = v11864;

    // 0x142219e1e: mov rcx, rdx
    rcx = v11873;

    // 0x142219e25: mov r8, rdx
    r8 = v11873;

    // 0x142219e40: mov rdx, r8
    rdx = v11913;

    // 0x142219e43: sub rdx, r14
    rdx = t199;

    // 0x142219e46: sub rdx, r12
    rdx = v11933;

    // 0x142219e49: mov rax, qword ptr [r11 + 0x50]
    rax = v9429;

    // 0x142219e57: mov r10, rax
    r10 = v11949;

    // 0x142219e5a: xor r10, rsi
    r10 = t200;

    // 0x142219e5d: imul r10, rsi
    r10 = t201;

    // 0x142219e61: mov rcx, r10
    rcx = v11962;

    // 0x142219e64: shr rcx, 0x3c
    rcx = t202;

    // 0x142219e68: mov r8, r10
    r8 = v11962;

    // 0x142219e6b: shr r8, 0x20
    r8 = t203;

    // 0x142219e6f: shr r8, cl
    r8 = t204;

    // 0x142219e7c: add r9, rdx
    r9 = t205;

    // 0x142219e7f: xor r8, r10
    r8 = t206;

    // 0x142219e82: imul r8, rsi
    r8 = t207;

    // 0x142219e90: mov rsi, rax
    rsi = v11949;

    // 0x142219e93: xor rsi, rdx
    rsi = t208;

    // 0x142219e96: imul rsi, rdx
    rsi = t209;

    // 0x142219e9a: mov rcx, rsi
    rcx = v12023;

    // 0x142219e9d: shr rcx, 0x3c
    rcx = t210;

    // 0x142219ea1: mov r10, rsi
    r10 = v12023;

    // 0x142219ea4: shr r10, 0x20
    r10 = t211;

    // 0x142219ea8: shr r10, cl
    r10 = t212;

    // 0x142219eab: xor r10, rsi
    r10 = t213;

    // 0x142219eae: imul r10, rdx
    r10 = t214;

    // 0x142219eb2: xor r10, r8
    r10 = t215;

    // 0x142219ebf: xor rdx, r10
    rdx = t216;

    // 0x142219ecc: mov r11, rax
    r11 = v11949;

    // 0x142219ecf: xor r11, r10
    r11 = t217;

    // 0x142219ed2: imul r11, r10
    r11 = t218;

    // 0x142219ed6: mov rcx, r11
    rcx = v12090;

    // 0x142219ed9: shr rcx, 0x3c
    rcx = t219;

    // 0x142219edd: mov rsi, r11
    rsi = v12090;

    // 0x142219ee0: shr rsi, 0x20
    rsi = t220;

    // 0x142219ee4: shr rsi, cl
    rsi = t221;

    // 0x142219ee7: xor rsi, r11
    rsi = t222;

    // 0x142219eea: imul rsi, r10
    rsi = t223;

    // 0x142219eee: xor rsi, r8
    rsi = t224;

    // 0x142219efb: mov r11, rax
    r11 = v11949;

    // 0x142219efe: xor r11, r10
    r11 = t225;

    // 0x142219f01: imul r11, r10
    r11 = t226;

    // 0x142219f05: mov rcx, r11
    rcx = v12148;

    // 0x142219f08: shr rcx, 0x3c
    rcx = t227;

    // 0x142219f0c: mov rbx, r11
    rbx = v12148;

    // 0x142219f0f: shr rbx, 0x20
    rbx = t228;

    // 0x142219f13: shr rbx, cl
    rbx = t229;

    // 0x142219f20: xor rcx, rsi
    rcx = t230;

    // 0x142219f23: or rcx, rdx
    rcx = t231;

    // 0x142219f26: xor rbx, r11
    rbx = t232;

    // 0x142219f29: imul rbx, r10
    rbx = t233;

    // 0x142219f2d: xor rbx, r8
    rbx = t234;

    // 0x142219f3a: xor r10, rbx
    r10 = t235;

    // 0x142219f4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10470;

    // 0x142219f5c: add rdx, r14
    rdx = v11529;

    // 0x142219f69: sub rsi, rdx
    rsi = t236;

    // 0x142219f7b: or r10, rcx
    r10 = t237;

    // 0x142219f7e: sete r11b
    r11 = t238;

    // 0x142219f82: mov r15, r11
    r15 = v12306;

    // 0x142219f8f: xor rax, r10
    rax = t239;

    // 0x142219f92: imul rax, r10
    rax = t240;

    // 0x142219f96: mov rcx, rax
    rcx = v12319;

    // 0x142219f99: shr rcx, 0x3c
    rcx = t241;

    // 0x142219f9d: mov r11, rax
    r11 = v12319;

    // 0x142219fa0: shr r11, 0x20
    r11 = t242;

    // 0x142219fa4: shr r11, cl
    r11 = t243;

    // 0x142219fae: xor r11, rax
    r11 = t244;

    // 0x142219fb1: imul r11, r10
    r11 = t245;

    // 0x142219fb5: xor r11, r8
    r11 = t246;

    // 0x142219fbf: mov rax, r11
    rax = v12377;

    // 0x142219fc2: sub rax, r14
    rax = t247;

    // 0x142219fc5: sub rax, r12
    rax = v12397;

    // 0x142219fc8: sub rax, r9
    rax = v12405;

    // 0x142219fcb: sub rax, rsi
    rax = v12413;

    // 0x142219fd8: add rcx, rax
    rcx = t248;

    // 0x142219fdb: mov r8, qword ptr [rbp - 0x48]
    r8 = v9495;

    // 0x142219fdf: mov rax, qword ptr [r8]
    rax = v9285;

    // 0x142219fe9: add rdx, rax
    rdx = t249;

    // 0x142219fec: add rdx, rsi
    rdx = v12454;

    // 0x142219ff9: add rax, rdx
    rax = t250;

    // 0x14221a000: add rax, rcx
    rax = v12472;

    // 0x14221a00c: mov esi, r13d
    rsi = t251;

    // 0x14221a00f: and esi, edx
    rsi = t252;

    // 0x14221a011: mov eax, r13d
    rax = t253;

    // 0x14221a014: and eax, 0x144918
    rax = t254;

    // 0x14221a019: add eax, eax
    rax = t255;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    r12 = t256;

    // 0x14221a022: and r12d, edx
    r12 = t257;

    // 0x14221a025: neg eax
    rax = t258;

    // 0x14221a027: lea r15d, [rax + r13]
    r15 = t259;

    // 0x14221a02b: add r15d, 0x344918
    r15 = t260;

    // 0x14221a032: and r15d, edx
    r15 = t261;

    // 0x14221a035: mov rax, r13
    rax = v11032;

    // 0x14221a038: shr rax, 0x16
    rax = t262;

    // 0x14221a03c: mov ecx, eax
    rcx = t263;

    // 0x14221a03e: and ecx, edx
    rcx = t264;

    // 0x14221a040: mov rdi, r13
    rdi = v11032;

    // 0x14221a043: mov r14, r13
    r14 = v11032;

    // 0x14221a046: shr rdi, 0x15
    rdi = t265;

    // 0x14221a04a: and edi, 0x33575f
    rdi = t266;

    // 0x14221a056: seta r11b
    r11 = t267;

    // 0x14221a05a: mov r13, qword ptr [r8 + 8]
    r13 = v9306;

    // 0x14221a05e: mov r9, qword ptr [r8 + 0x30]
    r9 = v9487;

    // 0x14221a066: mov r9, qword ptr [r8 + 0x48]
    r9 = v9544;

    // 0x14221a071: mov r9, qword ptr [r8 + 0xe8]
    r9 = v9767;

    // 0x14221a07c: mov r9, qword ptr [r8 + 0x100]
    r9 = v2055;

    // 0x14221a087: mov r9, qword ptr [r8 + 0x170]
    r9 = v10017;

    // 0x14221a095: mov r9, qword ptr [r8 + 0x198]
    r9 = v10102;

    // 0x14221a0a0: mov r8, qword ptr [rbp - 0x20]
    r8 = v10434;

    // 0x14221a0a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v10642;

    // 0x14221a0a8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10914;

    // 0x14221a0b6: adc eax, 0x39abaf
    rax = t268;

    // 0x14221a0bb: mov esi, eax
    rsi = t268;

    // 0x14221a0bd: sub esi, edi
    rsi = t269;

    // 0x14221a0bf: sub esi, r11d
    rsi = t270;

    // 0x14221a0c2: mov r12d, esi
    r12 = t270;

    // 0x14221a0c5: shl rsi, 0x16
    rsi = t271;

    // 0x14221a0c9: or rsi, r15
    rsi = t272;

    // 0x14221a0cc: and r12d, edx
    r12 = t273;

    // 0x14221a0cf: and eax, edx
    rax = t274;

    // 0x14221a0d1: mov r8, r14
    r8 = v12598;

    // 0x14221a0d8: mov rdx, r14
    rdx = v12598;

    // 0x14221a0db: shr rdx, 0x2c
    rdx = t275;

    // 0x14221a0df: shr r8, 0x2b
    r8 = t276;

    // 0x14221a0e3: and r8d, 0x449c3
    r8 = t277;

    // 0x14221a0ea: add edi, r11d
    rdi = t278;

    // 0x14221a0ed: neg edi
    rdi = t279;

    // 0x14221a0f8: sete r9b
    r9 = t280;

    // 0x14221a0fc: and r9d, r11d
    r9 = t281;

    // 0x14221a104: seta dil
    rdi = t282;

    // 0x14221a108: or edi, r9d
    rdi = t283;

    // 0x14221a10b: add edi, r8d
    rdi = t284;

    // 0x14221a110: adc edx, 0
    rdx = t285;

    // 0x14221a113: sub edx, edi
    rdx = t286;

    // 0x14221a11f: and r10, rsi
    r10 = t287;

    // 0x14221a122: add edx, 0x224e1
    rdx = t288;

    // 0x14221a128: shl rdx, 0x2c
    rdx = t289;

    // 0x14221a12c: or r10, rdx
    r10 = t290;

    // 0x14221a12f: mov al, byte ptr [rbp - 1]
    rax = t291;

    // 0x14221a132: or al, bl
    rax = t292;

    // 0x14221a13c: or rax, qword ptr [rbp - 0x28]
    rax = v11353;

    // 0x14221a144: sub r13, r10
    r13 = t293;

    // 0x14221a147: mov rsi, r13
    rsi = v13007;

    // 0x14221a14a: imul rsi, rax
    rsi = t294;

    // 0x14221a14e: mov r14, qword ptr [rbp - 0x38]
    r14 = v11844;

    // 0x14221a152: mov rax, r14
    rax = v13021;

    // 0x14221a155: mov r12, qword ptr [rbp - 0x68]
    r12 = v11725;

    // 0x14221a159: or rax, r12
    rax = v13025;

    // 0x14221a16a: mov r15, qword ptr [rbp - 0x88]
    r15 = v10263;

    // 0x14221a181: mov r8, rcx
    r8 = v13058;

    // 0x14221a184: sub r8, r10
    r8 = t295;

    // 0x14221a187: sub r8, rsi
    r8 = t296;

    // 0x14221a18e: lea r9, [rsi + r10]
    r9 = t297;

    // 0x14221a192: mov r11, qword ptr [rbp - 0x58]
    r11 = v12673;

    // 0x14221a196: sub r11, r9
    r11 = t298;

    // 0x14221a199: add r9, r8
    r9 = v13088;

    // 0x14221a19c: sub r11, r8
    r11 = v13092;

    // 0x14221a19f: add r8, rsi
    r8 = v13017;

    // 0x14221a1a2: sub r13, r8
    r13 = t299;

    // 0x14221a1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v12275;

    // 0x14221a1ad: add r9, r11
    r9 = v13100;

    // 0x14221a1b0: sub r13, r11
    r13 = v13124;

    // 0x14221a1b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v12348;

    // 0x14221a1bb: add r13, r9
    r13 = v13138;

    // 0x14221a1be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12634;

    // 0x14221a1c2: sub rsi, rdx
    rsi = t300;

    // 0x14221a1cf: add r8, rsi
    r8 = t301;

    // 0x14221a1d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11820;

    // 0x14221a1e0: or r11, rax
    r11 = v13132;

    // 0x14221a1e3: mov sil, byte ptr [rbp - 3]
    rsi = t302;

    // 0x14221a1fc: or rdx, r11
    rdx = v13236;

    // 0x14221a1ff: imul r8, rdx
    r8 = v13180;

    // 0x14221a203: add r8, rcx
    r8 = t303;

    // 0x14221a21a: mov cl, byte ptr [rbp - 2]
    rcx = t304;

    // 0x14221a21d: or cl, byte ptr [rbp - 1]
    rcx = t304;

    // 0x14221a220: and dil, cl
    rdi = t305;

    // 0x14221a223: movzx ecx, dil
    rcx = t306;

    // 0x14221a227: mov rax, r11
    rax = v13197;

    // 0x14221a22a: or rax, r12
    rax = v13025;

    // 0x14221a22d: or rcx, r14
    rcx = v13292;

    // 0x14221a230: or rcx, rax
    rcx = v13303;

    // 0x14221a233: mov rax, qword ptr [rbp - 0x10]
    rax = v12660;

    // 0x14221a237: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12647;

    // 0x14221a23e: sub rax, rdi
    rax = t307;

    // 0x14221a241: imul rax, rdx
    rax = v13321;

    // 0x14221a245: add rax, rdi
    rax = t308;

    // 0x14221a25d: imul rcx, rax
    rcx = t309;

    // 0x14221a261: mov rax, qword ptr [rbp - 0x28]
    rax = v11353;

    // 0x14221a265: or rax, qword ptr [rbp - 0x70]
    rax = t310;

    // 0x14221a269: sub r10, qword ptr [rbp - 0x50]
    r10 = t311;

    // 0x14221a26d: imul r10, rax
    r10 = t312;

    // 0x14221a27b: mov rax, qword ptr [rbp - 0x80]
    rax = v12598;

    // 0x14221a27f: mov r9, rax
    r9 = v13391;

    // 0x14221a282: and r9, rdx
    r9 = t313;

    // 0x14221a285: add r9, r9
    r9 = t314;

    // 0x14221a288: add rdx, rax
    rdx = t315;

    // 0x14221a28b: mov rsi, rdx
    rsi = v13410;

    // 0x14221a28e: sub rdx, r9
    rdx = t316;

    // 0x14221a29b: and rsi, r9
    rsi = t317;

    // 0x14221a29e: and rdx, r9
    rdx = t318;

    // 0x14221a2ae: add rcx, r9
    rcx = t319;

    // 0x14221a2b1: mov r15, rax
    r15 = v13391;

    // 0x14221a2b4: shr r15, 0x2a
    r15 = t320;

    // 0x14221a2b8: shr rax, 0x29
    rax = t321;

    // 0x14221a2bc: and eax, 0x2a2d9a
    rax = t322;

    // 0x14221a2c1: mov r12, rax
    r12 = v13479;

    // 0x14221a2c9: seta al
    rax = t323;

    // 0x14221a2cc: or eax, r12d
    rax = t324;

    // 0x14221a2dc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9495;

    // 0x14221a2e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v12484;

    // 0x14221a2f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13333;

    // 0x14221a2fe: mov r13, rsi
    r13 = v13523;

    // 0x14221a301: adc r15d, 0
    r15 = t325;

    // 0x14221a305: sub r15d, eax
    r15 = t326;

    // 0x14221a308: add r15d, 0x1516cd
    r15 = t327;

    // 0x14221a30f: shl r15, 0x2a
    r15 = t328;

    // 0x14221a313: or r15, rdx
    r15 = t329;

    // 0x14221a316: add r10, qword ptr [rbp - 0x50]
    r10 = t330;

    // 0x14221a31a: mov rax, r15
    rax = v13620;

    // 0x14221a31d: sub rax, r10
    rax = t331;

    // 0x14221a320: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13027;

    // 0x14221a328: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12673;

    // 0x14221a32c: sub rcx, r10
    rcx = t332;

    // 0x14221a32f: sub rcx, rax
    rcx = v13653;

    // 0x14221a336: add rax, r10
    rax = v13627;

    // 0x14221a339: add rax, rcx
    rax = v13673;

    // 0x14221a343: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12686;

    // 0x14221a34a: sub rcx, rbx
    rcx = t333;

    // 0x14221a34d: lea rax, [rcx + r14]
    rax = t334;

    // 0x14221a351: imul rax, qword ptr [rbp - 0x20]
    rax = t335;

    // 0x14221a356: sub r15, rbx
    r15 = t336;

    // 0x14221a359: sub r14, rax
    r14 = t337;

    // 0x14221a35c: add r15, r14
    r15 = t338;

    // 0x14221a363: add rdi, r14
    rdi = t339;

    // 0x14221a366: add r14, rcx
    r14 = t340;

    // 0x14221a369: add rax, r9
    rax = t341;

    // 0x14221a36c: sub rdi, r15
    rdi = v13744;

    // 0x14221a36f: sub r14, r15
    r14 = v13752;

    // 0x14221a372: add rax, r15
    rax = v13760;

    // 0x14221a375: mov r9, qword ptr [rbp - 0x40]
    r9 = v12275;

    // 0x14221a37d: sub r14, rdi
    r14 = v13776;

    // 0x14221a380: add rax, rdi
    rax = v13784;

    // 0x14221a383: mov r10, qword ptr [rbp - 0x30]
    r10 = v12348;

    // 0x14221a38b: add rax, r14
    rax = v13806;

    // 0x14221a395: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11424;

    // 0x14221a39c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11913;

    // 0x14221a3a3: sub rcx, rdx
    rcx = t342;

    // 0x14221a3b0: add rax, rcx
    rax = t343;

    // 0x14221a3b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11844;

    // 0x14221a3bb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12377;

    // 0x14221a3c2: sub rcx, rdx
    rcx = t344;

    // 0x14221a3c5: sub rcx, rax
    rcx = v13869;

    // 0x14221a3c8: mov rsi, rcx
    rsi = v13877;

    // 0x14221a3d5: add rcx, rsi
    rcx = t345;

    // 0x14221a3d8: add rdx, qword ptr [rbp - 0xa8]
    rdx = t346;

    // 0x14221a3df: add rdx, rax
    rdx = v13897;

    // 0x14221a3ec: add rax, rdx
    rax = t347;

    // 0x14221a3f3: add rax, rcx
    rax = v13915;

    // 0x14221a407: mov r8, qword ptr [rbp - 0x70]
    r8 = v11320;

    // 0x14221a40b: imul rax, r8
    rax = v13946;

    // 0x14221a419: imul r8, rcx
    r8 = v13954;

    // 0x14221a42a: imul rcx, qword ptr [rbp - 0x28]
    rcx = t348;

    // 0x14221a42f: sub r8, rcx
    r8 = t349;

    // 0x14221a43c: add rdx, r8
    rdx = t350;

    // 0x14221a444: sub r8, rdx
    r8 = v13974;

    // 0x14221a451: add rsi, r8
    rsi = t351;

    // 0x14221a458: sub r8, rsi
    r8 = v13996;

    // 0x14221a465: add rdi, r8
    rdi = t352;

    // 0x14221a46c: sub r8, rdi
    r8 = v14018;

    // 0x14221a46f: mov r9, r8
    r9 = v14040;

    // 0x14221a47c: add r8, r9
    r8 = t353;

    // 0x14221a48a: add rax, rcx
    rax = t354;

    // 0x14221a48d: add rax, rdx
    rax = v14072;

    // 0x14221a490: add rax, rsi
    rax = v14080;

    // 0x14221a493: add rax, rdi
    rax = v14088;

    // 0x14221a496: add rax, r8
    rax = v14096;

    // 0x14221a4a3: add rcx, rax
    rcx = t355;

    // 0x14221a4a6: add rcx, qword ptr [rbp - 0x60]
    rcx = t356;

    // 0x14221a4aa: mov r12, r13
    r12 = v13584;

    // 0x14221a4b4: pop rbp
    rbp = v10236;

    // 0x14045660f: mov rsp, r12
    rsp = v14130;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13160;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13249;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13454;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9429;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13571;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9892;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13681;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9927;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9964;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13820;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f8670: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x1400f8674: mov rax, rcx
    rax = v14158;

    // 0x1400f8677: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400f8681: mov rbx, rcx
    rbx = v14158;

    // 0x1400f8684: imul rbx, r8
    rbx = t357;

    // 0x1400f8688: mov r9, rbx
    r9 = v14298;

    // 0x1400f868b: shr r9, 0x20
    r9 = t358;

    // 0x1400f868f: mov rcx, rbx
    rcx = v14298;

    // 0x1400f8692: shr rcx, 0x3c
    rcx = t359;

    // 0x1400f8696: shr r9, cl
    r9 = t360;

    // 0x1400f8699: mov rsi, rdx
    rsi = v14214;

    // 0x1400f869c: mov rdx, qword ptr [rdx + 8]
    rdx = 0x0;

    // 0x1400f86a0: add rsi, 8
    rsi = t361;

    // 0x1400f86a9: xor rbx, r9
    rbx = t362;

    // 0x1400f86ac: imul rbx, r8
    rbx = t363;

    // 0x1400f86b0: xor rbx, rax
    rbx = t364;

    // 0x1400f86bd: imul rcx, rbx
    rcx = t365;

    // 0x1400f86cb: xor rdi, rax
    rdi = t366;

    // 0x1400f86ce: xor rdi, rcx
    rdi = t367;

    // 0x1400f86db: imul rax, rbx
    rax = t368;

    // 0x1400f86e6: sub r14, rax
    r14 = t369;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    rcx = t370;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    rcx = t371;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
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
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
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
    *(uint8_t*)0x7fff001fee97 = t386;
    *(uint8_t*)0x7fff001fee96 = t387;
    *(uint8_t*)0x7fff001fee95 = t388;
    *(uint8_t*)0x7fff001fee94 = t389;
    *(uint8_t*)0x7fff001fee93 = t390;
    *(uint8_t*)0x7fff001fee92 = t391;
    *(uint8_t*)0x7fff001fee91 = t392;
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
    *(uint8_t*)0x7fff001feecf = t393;
    *(uint8_t*)0x7fff001feece = t394;
    *(uint8_t*)0x7fff001feecd = t395;
    *(uint8_t*)0x7fff001feecc = t396;
    *(uint8_t*)0x7fff001feecb = t397;
    *(uint8_t*)0x7fff001feeca = t398;
    *(uint8_t*)0x7fff001feec9 = t399;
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
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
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
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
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
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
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
    *(uint8_t*)0x7fff001fef97 = t435;
    *(uint8_t*)0x7fff001fef96 = t436;
    *(uint8_t*)0x7fff001fef95 = t437;
    *(uint8_t*)0x7fff001fef94 = t438;
    *(uint8_t*)0x7fff001fef93 = t439;
    *(uint8_t*)0x7fff001fef92 = t440;
    *(uint8_t*)0x7fff001fef91 = t441;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t442;
    *(uint8_t*)0x7fff001fef9e = t443;
    *(uint8_t*)0x7fff001fef9d = t444;
    *(uint8_t*)0x7fff001fef9c = t445;
    *(uint8_t*)0x7fff001fef9b = t446;
    *(uint8_t*)0x7fff001fef9a = t447;
    *(uint8_t*)0x7fff001fef99 = t448;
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
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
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

    // 0x14048fe97: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14254c198: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14254c1a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a6219c: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a621b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141a62230: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2913;

    // 0x141a6225c: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2875;

    // 0x141a6228b: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2943;

    // 0x141a622af: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3066;

    // 0x141a622f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62308: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3175;

    // 0x141a6231c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x141a62320: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xd8caa68a6337b9dd;

    // 0x141a62327: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3227;

    // 0x141a6233a: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xd8caa68a6337b9de;

    // 0x141a62344: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3257;

    // 0x141a62355: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3290;

    // 0x141a62369: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3319;

    // 0x141a6237e: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3360;

    // 0x141a6238a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t456;
    *(uint8_t*)0x7fff001fed8e = t457;
    *(uint8_t*)0x7fff001fed8d = t458;
    *(uint8_t*)0x7fff001fed8c = t459;
    *(uint8_t*)0x7fff001fed8b = t460;
    *(uint8_t*)0x7fff001fed8a = t461;
    *(uint8_t*)0x7fff001fed89 = t462;
    *(uint64_t*)0x7fff001fed88 = v3373;

    // 0x141a62396: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t463;
    *(uint8_t*)0x7fff001fed06 = t464;
    *(uint8_t*)0x7fff001fed05 = t465;
    *(uint8_t*)0x7fff001fed04 = t466;
    *(uint8_t*)0x7fff001fed03 = t467;
    *(uint8_t*)0x7fff001fed02 = t468;
    *(uint8_t*)0x7fff001fed01 = t469;
    *(uint64_t*)0x7fff001fed00 = v3386;

    // 0x141a623a2: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3399;

    // 0x141a623ae: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t470;
    *(uint8_t*)0x7fff001fecf6 = t471;
    *(uint8_t*)0x7fff001fecf5 = t472;
    *(uint8_t*)0x7fff001fecf4 = t473;
    *(uint8_t*)0x7fff001fecf3 = t474;
    *(uint8_t*)0x7fff001fecf2 = t475;
    *(uint8_t*)0x7fff001fecf1 = t476;
    *(uint64_t*)0x7fff001fecf0 = v3412;

    // 0x141a623bd: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t477;
    *(uint8_t*)0x7fff001fed0e = t478;
    *(uint8_t*)0x7fff001fed0d = t479;
    *(uint8_t*)0x7fff001fed0c = t480;
    *(uint8_t*)0x7fff001fed0b = t481;
    *(uint8_t*)0x7fff001fed0a = t482;
    *(uint8_t*)0x7fff001fed09 = t483;
    *(uint64_t*)0x7fff001fed08 = v3425;

    // 0x141a623cc: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3438;

    // 0x141a623db: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t484;
    *(uint8_t*)0x7fff001fece6 = t485;
    *(uint8_t*)0x7fff001fece5 = t486;
    *(uint8_t*)0x7fff001fece4 = t487;
    *(uint8_t*)0x7fff001fece3 = t488;
    *(uint8_t*)0x7fff001fece2 = t489;
    *(uint8_t*)0x7fff001fece1 = t490;
    *(uint64_t*)0x7fff001fece0 = v3451;

    // 0x141a623ea: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t491;
    *(uint8_t*)0x7fff001fed76 = t492;
    *(uint8_t*)0x7fff001fed75 = t493;
    *(uint8_t*)0x7fff001fed74 = t494;
    *(uint8_t*)0x7fff001fed73 = t495;
    *(uint8_t*)0x7fff001fed72 = t496;
    *(uint8_t*)0x7fff001fed71 = t497;
    *(uint64_t*)0x7fff001fed70 = v3464;

    // 0x141a623f9: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t498;
    *(uint8_t*)0x7fff001fed66 = t499;
    *(uint8_t*)0x7fff001fed65 = t500;
    *(uint8_t*)0x7fff001fed64 = t501;
    *(uint8_t*)0x7fff001fed63 = t502;
    *(uint8_t*)0x7fff001fed62 = t503;
    *(uint8_t*)0x7fff001fed61 = t504;
    *(uint64_t*)0x7fff001fed60 = v3477;

    // 0x141a62408: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t505;
    *(uint8_t*)0x7fff001fed86 = t506;
    *(uint8_t*)0x7fff001fed85 = t507;
    *(uint8_t*)0x7fff001fed84 = t508;
    *(uint8_t*)0x7fff001fed83 = t509;
    *(uint8_t*)0x7fff001fed82 = t510;
    *(uint8_t*)0x7fff001fed81 = t511;
    *(uint64_t*)0x7fff001fed80 = v3490;

    // 0x141a62437: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62472: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3627;

    // 0x141a62478: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a62480: cmp r10d, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141a6248e: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a624ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x141a624c1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a624d0: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a624dc: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a6258f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4038;

    // 0x141a625d2: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4118;

    // 0x141a625f0: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4156;

    // 0x141a62605: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3503;

    // 0x141a6261e: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf8000009;

    // 0x141a62632: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141a6264d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4303;

    // 0x141a62665: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4321;

    // 0x141a62698: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x141a626d6: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x34a0000;

    // 0x141a626e2: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x141a62705: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a6270d: cmp r9d, 0x5c
    *(bytes<0>*)<sym> = 0x36a5c98;

    // 0x141a6271d: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62747: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a62755: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a6275f: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x100088;

    // 0x141a62790: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x141a627d5: cmp di, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a627f2: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = 0xa8;

    // 0x141a627f6: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62842: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xa8;
    *(uint8_t*)0x7fff001fed12 = 0x69;
    *(uint8_t*)0x7fff001fed11 = 0x4d;
    *(uint64_t*)0x7fff001fed10 = v5014;

    // 0x141a6284f: cmp edi, eax
    *(bytes<0>*)<sym> = 0x34a0000;

    // 0x141a62881: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a62894: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a628b9: cmp edi, esi
    *(bytes<0>*)<sym> = 0x58;

    // 0x141a628cb: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a628d7: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a628e4: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a629f8: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffffd93;

    // 0x141a62a01: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x695;

    // 0x141a62a40: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5812;

    // 0x141a62a93: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5916;

    // 0x141a62a9b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5935;

    // 0x141a62ac1: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1f70000;

    // 0x141a62af1: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a62b06: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141a62b1c: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x141a62b32: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62b3f: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a62b4d: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a62bb1: cmp bx, di
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a62bc6: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62be7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6469;

    // 0x141a62cfa: mov dword ptr [rcx + rdx], r15d
    *(uint32_t*)0x7fff001fedc0 = 0xb4bee8e5;

    // 0x141a62d12: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62d73: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6849;

    // 0x141a62de7: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x35;
    *(uint8_t*)0x7fff001fed46 = 0x42;
    *(uint8_t*)0x7fff001fed45 = 0xdc;
    *(uint8_t*)0x7fff001fed44 = 0x6f;
    *(uint8_t*)0x7fff001fed43 = 0x7d;
    *(uint8_t*)0x7fff001fed42 = 0xa3;
    *(uint8_t*)0x7fff001fed41 = 0xa4;
    *(uint64_t*)0x7fff001fed40 = v7053;

    // 0x141a62e33: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0xf;
    *(uint8_t*)0x7fff001fed31 = 0x6b;
    *(uint64_t*)0x7fff001fed30 = v7130;

    // 0x141a62efd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7358;

    // 0x141a62f04: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7371;

    // 0x141a62f6d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7486;

    // 0x141a62f88: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7524;

    // 0x141a62fd2: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v7616;

    // 0x141a62fe4: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7643;

    // 0x141a630b3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7878;

    // 0x141a630de: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7677;

    // 0x141a63118: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaab6a5346ee50c4a;

    // 0x141a63156: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x7e;
    *(uint8_t*)0x7fff001fed2e = 0x3;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x8d;
    *(uint8_t*)0x7fff001fed2b = 0xdd;
    *(uint8_t*)0x7fff001fed2a = 0x74;
    *(uint8_t*)0x7fff001fed29 = 0xb4;
    *(uint64_t*)0x7fff001fed28 = v8086;

    // 0x141a631aa: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8192;

    // 0x141a631b8: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8068;

    // 0x141a631f6: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8174;

    // 0x141a631fd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8326;

    // 0x141a63228: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8377;

    // 0x141a63257: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8445;

    // 0x141a63265: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8465;

    // 0x141a6327b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8489;

    // 0x141a63293: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v8517;

    // 0x141a632ba: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v8592;

    // 0x141a632c5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v8614;

    // 0x141a632d3: mov r14d, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x141a632db: and r14d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x141a632de: mov eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x141a632e1: and eax, 0x1af23ea
    *(bytes<0>*)<sym> = t521;

    // 0x141a632e6: add eax, eax
    *(bytes<0>*)<sym> = t522;

    // 0x141a632e8: lea esi, [r10 + 0x5af23ea]
    *(bytes<0>*)<sym> = t523;

    // 0x141a632ef: and esi, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x141a632f1: neg eax
    *(bytes<0>*)<sym> = t525;

    // 0x141a632f3: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t526;

    // 0x141a632f7: add ebx, 0x5af23ea
    *(bytes<0>*)<sym> = t527;

    // 0x141a632fd: and ebx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x141a63306: mov r15d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x141a63309: and r15d, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x141a63313: mov eax, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x141a63316: and eax, 0x7228063
    *(bytes<0>*)<sym> = t532;

    // 0x141a6331d: cmp ebx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x141a63323: cmp esi, r14d
    *(bytes<0>*)<sym> = t534;

    // 0x141a63326: mov r13d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x141a63329: adc r13d, 0x3914031
    *(bytes<0>*)<sym> = t535;

    // 0x141a63348: mov qword ptr [rsi + r11], rdx
    *(uint64_t*)0x7fff001fedc0 = v8787;

    // 0x141a6334f: sub esi, eax
    *(bytes<0>*)<sym> = t536;

    // 0x141a63351: sub esi, edi
    *(bytes<0>*)<sym> = t537;

    // 0x141a6335d: and r12d, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x141a6336e: mov edx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x141a63370: and edx, 0x3ac
    *(bytes<0>*)<sym> = t540;

    // 0x141a63376: and r13d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x141a6337b: cmp r12d, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x141a63381: add eax, edi
    *(bytes<0>*)<sym> = t543;

    // 0x141a63383: neg eax
    *(bytes<0>*)<sym> = t544;

    // 0x141a63388: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t545;

    // 0x141a63391: and r12d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x141a63394: or r12d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x141a63397: or r12d, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141a6339a: cmp r13d, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x141a6339d: mov eax, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x141a633a4: sub eax, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x141a633a7: add eax, 0x1d6
    *(bytes<0>*)<sym> = t552;

    // 0x141a633d2: mov eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x141a633d5: and eax, 0x1b75cea
    *(bytes<0>*)<sym> = t553;

    // 0x141a633da: add eax, eax
    *(bytes<0>*)<sym> = t554;

    // 0x141a633dc: neg eax
    *(bytes<0>*)<sym> = t555;

    // 0x141a633de: lea edi, [r10 + rax]
    *(bytes<0>*)<sym> = t556;

    // 0x141a633e2: add edi, 0x5b75cea
    *(bytes<0>*)<sym> = t557;

    // 0x141a633e8: lea ecx, [r10 + 0x5b75cea]
    *(bytes<0>*)<sym> = t558;

    // 0x141a633f4: and ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141a633f6: and edi, eax
    *(bytes<0>*)<sym> = t560;

    // 0x141a633fe: and r8d, 0x2382d73
    *(bytes<0>*)<sym> = t561;

    // 0x141a63407: cmp edi, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141a6340c: cmp ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x141a6340f: adc r9d, 0x11c16b9
    *(bytes<0>*)<sym> = t564;

    // 0x141a63419: sub ecx, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x141a6341c: sub ecx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x141a63427: and edx, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x141a6342a: and r9d, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x141a6342d: and esi, 0x1ce
    *(bytes<0>*)<sym> = t569;

    // 0x141a63435: cmp edx, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x141a6343b: add r8d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x141a6343e: neg r8d
    *(bytes<0>*)<sym> = t572;

    // 0x141a63443: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t573;

    // 0x141a6344d: and edx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x141a6344f: or edx, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x141a63451: or edx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x141a63453: cmp r9d, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x141a63461: mov qword ptr [r10], rax
    *(uint64_t*)0x7fff001fee40 = v9285;

    // 0x141a63470: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t578;
    *(uint8_t*)0x7fff001fee4e = t579;
    *(uint8_t*)0x7fff001fee4d = t580;
    *(uint8_t*)0x7fff001fee4c = t581;
    *(uint8_t*)0x7fff001fee4b = t582;
    *(uint8_t*)0x7fff001fee4a = t583;
    *(uint8_t*)0x7fff001fee49 = t584;
    *(uint64_t*)0x7fff001fee48 = v9306;

    // 0x141a63474: sub r11d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x141a63484: add r11d, 0xe7
    *(bytes<0>*)<sym> = t586;

    // 0x141a63505: mov qword ptr [r10 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v9487;

    // 0x141a63539: mov qword ptr [r10 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v9544;

    // 0x141a6353d: mov qword ptr [r10 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t594;
    *(uint8_t*)0x7fff001fee96 = t595;
    *(uint8_t*)0x7fff001fee95 = t596;
    *(uint8_t*)0x7fff001fee94 = t597;
    *(uint8_t*)0x7fff001fee93 = t598;
    *(uint8_t*)0x7fff001fee92 = t599;
    *(uint8_t*)0x7fff001fee91 = t600;
    *(uint64_t*)0x7fff001fee90 = v9429;

    // 0x141a6356c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t601;
    *(uint8_t*)0x7fff001fed86 = t602;
    *(uint8_t*)0x7fff001fed85 = t603;
    *(uint8_t*)0x7fff001fed84 = t604;
    *(uint8_t*)0x7fff001fed83 = t605;
    *(uint8_t*)0x7fff001fed82 = t606;
    *(uint8_t*)0x7fff001fed81 = t607;
    *(uint64_t*)0x7fff001fed80 = v9606;

    // 0x141a6357b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t608;
    *(uint8_t*)0x7fff001fee2e = t609;
    *(uint8_t*)0x7fff001fee2d = t610;
    *(uint8_t*)0x7fff001fee2c = t611;
    *(uint8_t*)0x7fff001fee2b = t612;
    *(uint8_t*)0x7fff001fee2a = t613;
    *(uint8_t*)0x7fff001fee29 = t614;
    *(uint64_t*)0x7fff001fee28 = v9627;

    // 0x141a635fe: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t615;
    *(uint8_t*)0x7fff001fef2e = t616;
    *(uint8_t*)0x7fff001fef2d = t617;
    *(uint8_t*)0x7fff001fef2c = t618;
    *(uint8_t*)0x7fff001fef2b = t619;
    *(uint8_t*)0x7fff001fef2a = t620;
    *(uint8_t*)0x7fff001fef29 = t621;
    *(uint64_t*)0x7fff001fef28 = v9767;

    // 0x141a63659: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9892;

    // 0x141a63676: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t622;
    *(uint8_t*)0x7fff001fef96 = t623;
    *(uint8_t*)0x7fff001fef95 = t624;
    *(uint8_t*)0x7fff001fef94 = t625;
    *(uint8_t*)0x7fff001fef93 = t626;
    *(uint8_t*)0x7fff001fef92 = t627;
    *(uint8_t*)0x7fff001fef91 = t628;
    *(uint64_t*)0x7fff001fef90 = v9927;

    // 0x141a63699: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v9964;

    // 0x141a636c0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v10017;

    // 0x141a63717: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10102;

    // 0x141a63733: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10131;

    // 0x142219892: push rbp
    *(uint8_t*)0x7fff001fee37 = t643;
    *(uint8_t*)0x7fff001fee36 = t644;
    *(uint8_t*)0x7fff001fee35 = t645;
    *(uint8_t*)0x7fff001fee34 = t646;
    *(uint8_t*)0x7fff001fee33 = t647;
    *(uint8_t*)0x7fff001fee32 = t648;
    *(uint8_t*)0x7fff001fee31 = t649;
    *(uint64_t*)0x7fff001fee30 = v10236;

    // 0x1422198af: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6e3de229b34a43;

    // 0x1422198b2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422198c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6e3de229b34a44;

    // 0x1422198d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v10298;

    // 0x142219912: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca261c2628616fc5;

    // 0x142219915: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142219925: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xca261c2628616fc6;

    // 0x142219952: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v10434;

    // 0x142219963: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb3dd9af9424b44f0;

    // 0x1422199e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v10584;

    // 0x142219a0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10470;

    // 0x142219a13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10642;

    // 0x142219afb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10914;

    // 0x142219b42: cmp r10, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x142219b49: and esi, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x142219c57: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11320;

    // 0x142219c6a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t652;
    *(uint8_t*)0x7fff001fee2e = t652;

    // 0x142219c6e: and ecx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x142219c73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t654;
    *(uint8_t*)0x7fff001fee0e = t655;
    *(uint8_t*)0x7fff001fee0d = t656;
    *(uint8_t*)0x7fff001fee0c = t657;
    *(uint8_t*)0x7fff001fee0b = t658;
    *(uint8_t*)0x7fff001fee0a = t659;
    *(uint8_t*)0x7fff001fee09 = t660;
    *(uint64_t*)0x7fff001fee08 = v11353;

    // 0x142219ca6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t661;
    *(uint8_t*)0x7fff001fed5e = t662;
    *(uint8_t*)0x7fff001fed5d = t663;
    *(uint8_t*)0x7fff001fed5c = t664;
    *(uint8_t*)0x7fff001fed5b = t665;
    *(uint8_t*)0x7fff001fed5a = t666;
    *(uint8_t*)0x7fff001fed59 = t667;
    *(uint64_t*)0x7fff001fed58 = v11424;

    // 0x142219cc6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v9495;

    // 0x142219d69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe2;
    *(uint8_t*)0x7fff001fed76 = 0x90;
    *(uint8_t*)0x7fff001fed75 = 0x2d;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0x75;
    *(uint8_t*)0x7fff001fed72 = 0x74;
    *(uint8_t*)0x7fff001fed71 = 0x30;
    *(uint64_t*)0x7fff001fed70 = v11648;

    // 0x142219d87: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x32;
    *(uint8_t*)0x7fff001fed7e = 0x3d;
    *(uint8_t*)0x7fff001fed7d = 0xb4;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0xc8;
    *(uint64_t*)0x7fff001fed78 = v11688;

    // 0x142219da3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11725;

    // 0x142219df2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x72;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0xba;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0x23;
    *(uint8_t*)0x7fff001fed92 = 0x54;
    *(uint8_t*)0x7fff001fed91 = 0x22;
    *(uint64_t*)0x7fff001fed90 = v11820;

    // 0x142219e09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11844;

    // 0x142219e39: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x37;
    *(uint8_t*)0x7fff001fed6e = 0xdf;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0x47;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0xd0;
    *(uint8_t*)0x7fff001fed69 = 0xfa;
    *(uint64_t*)0x7fff001fed68 = v11913;

    // 0x142219f41: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x78;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x48;
    *(uint8_t*)0x7fff001fedac = 0x80;
    *(uint8_t*)0x7fff001fedab = 0x88;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0xc4;
    *(uint64_t*)0x7fff001feda8 = v10263;

    // 0x142219f70: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12275;

    // 0x142219faa: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12348;

    // 0x142219fb8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t668;
    *(uint8_t*)0x7fff001fed86 = t669;
    *(uint8_t*)0x7fff001fed85 = t670;
    *(uint8_t*)0x7fff001fed84 = t671;
    *(uint8_t*)0x7fff001fed83 = t672;
    *(uint8_t*)0x7fff001fed82 = t673;
    *(uint8_t*)0x7fff001fed81 = t674;
    *(uint64_t*)0x7fff001fed80 = v12377;

    // 0x142219fe2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x28;
    *(uint8_t*)0x7fff001fed8e = 0x56;
    *(uint8_t*)0x7fff001fed8d = 0x59;
    *(uint8_t*)0x7fff001fed8c = 0xfa;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x9d;
    *(uint64_t*)0x7fff001fed88 = v12441;

    // 0x14221a003: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t675;
    *(uint8_t*)0x7fff001fedd6 = t676;
    *(uint8_t*)0x7fff001fedd5 = t677;
    *(uint8_t*)0x7fff001fedd4 = t678;
    *(uint8_t*)0x7fff001fedd3 = t679;
    *(uint8_t*)0x7fff001fedd2 = t680;
    *(uint8_t*)0x7fff001fedd1 = t681;
    *(uint64_t*)0x7fff001fedd0 = v12484;

    // 0x14221a00c: mov esi, r13d
    *(bytes<0>*)<sym> = t682;

    // 0x14221a00f: and esi, edx
    *(bytes<0>*)<sym> = t683;

    // 0x14221a011: mov eax, r13d
    *(bytes<0>*)<sym> = t682;

    // 0x14221a014: and eax, 0x144918
    *(bytes<0>*)<sym> = t684;

    // 0x14221a019: add eax, eax
    *(bytes<0>*)<sym> = t685;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    *(bytes<0>*)<sym> = t686;

    // 0x14221a022: and r12d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x14221a025: neg eax
    *(bytes<0>*)<sym> = t688;

    // 0x14221a027: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t689;

    // 0x14221a02b: add r15d, 0x344918
    *(bytes<0>*)<sym> = t690;

    // 0x14221a032: and r15d, edx
    *(bytes<0>*)<sym> = t691;

    // 0x14221a03c: mov ecx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x14221a03e: and ecx, edx
    *(bytes<0>*)<sym> = t693;

    // 0x14221a04a: and edi, 0x33575f
    *(bytes<0>*)<sym> = t694;

    // 0x14221a053: cmp r15d, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x14221a062: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t696;
    *(uint8_t*)0x7fff001fedbe = t697;
    *(uint8_t*)0x7fff001fedbd = t698;
    *(uint8_t*)0x7fff001fedbc = t699;
    *(uint8_t*)0x7fff001fedbb = t700;
    *(uint8_t*)0x7fff001fedba = t701;
    *(uint8_t*)0x7fff001fedb9 = t702;
    *(uint64_t*)0x7fff001fedb8 = v12634;

    // 0x14221a06a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v12647;

    // 0x14221a078: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t703;
    *(uint8_t*)0x7fff001fee26 = t704;
    *(uint8_t*)0x7fff001fee25 = t705;
    *(uint8_t*)0x7fff001fee24 = t706;
    *(uint8_t*)0x7fff001fee23 = t707;
    *(uint8_t*)0x7fff001fee22 = t708;
    *(uint8_t*)0x7fff001fee21 = t709;
    *(uint64_t*)0x7fff001fee20 = v12660;

    // 0x14221a083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t710;
    *(uint8_t*)0x7fff001fedde = t711;
    *(uint8_t*)0x7fff001feddd = t712;
    *(uint8_t*)0x7fff001feddc = t713;
    *(uint8_t*)0x7fff001feddb = t714;
    *(uint8_t*)0x7fff001fedda = t715;
    *(uint8_t*)0x7fff001fedd9 = t716;
    *(uint64_t*)0x7fff001fedd8 = v12673;

    // 0x14221a08e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t717;
    *(uint8_t*)0x7fff001fed9e = t718;
    *(uint8_t*)0x7fff001fed9d = t719;
    *(uint8_t*)0x7fff001fed9c = t720;
    *(uint8_t*)0x7fff001fed9b = t721;
    *(uint8_t*)0x7fff001fed9a = t722;
    *(uint8_t*)0x7fff001fed99 = t723;
    *(uint64_t*)0x7fff001fed98 = v12686;

    // 0x14221a09c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xe9;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0x63;
    *(uint8_t*)0x7fff001fede3 = 0xdb;
    *(uint8_t*)0x7fff001fede2 = 0xf0;
    *(uint8_t*)0x7fff001fede1 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v12699;

    // 0x14221a0af: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x86;
    *(uint64_t*)0x7fff001ff008 = v12714;

    // 0x14221a0b3: cmp r12d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x14221a0b6: adc eax, 0x39abaf
    *(bytes<0>*)<sym> = t725;

    // 0x14221a0bd: sub esi, edi
    *(bytes<0>*)<sym> = t726;

    // 0x14221a0bf: sub esi, r11d
    *(bytes<0>*)<sym> = t727;

    // 0x14221a0cc: and r12d, edx
    *(bytes<0>*)<sym> = t728;

    // 0x14221a0cf: and eax, edx
    *(bytes<0>*)<sym> = t729;

    // 0x14221a0d4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t730;
    *(uint8_t*)0x7fff001fedb6 = t731;
    *(uint8_t*)0x7fff001fedb5 = t732;
    *(uint8_t*)0x7fff001fedb4 = t733;
    *(uint8_t*)0x7fff001fedb3 = t734;
    *(uint8_t*)0x7fff001fedb2 = t735;
    *(uint8_t*)0x7fff001fedb1 = t736;
    *(uint64_t*)0x7fff001fedb0 = v12598;

    // 0x14221a0e3: and r8d, 0x449c3
    *(bytes<0>*)<sym> = t737;

    // 0x14221a0ea: add edi, r11d
    *(bytes<0>*)<sym> = t738;

    // 0x14221a0ed: neg edi
    *(bytes<0>*)<sym> = t739;

    // 0x14221a0f2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t740;

    // 0x14221a0fc: and r9d, r11d
    *(bytes<0>*)<sym> = t741;

    // 0x14221a101: cmp r12d, eax
    *(bytes<0>*)<sym> = t742;

    // 0x14221a108: or edi, r9d
    *(bytes<0>*)<sym> = t743;

    // 0x14221a10b: add edi, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x14221a10e: cmp eax, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x14221a110: adc edx, 0
    *(bytes<0>*)<sym> = t746;

    // 0x14221a113: sub edx, edi
    *(bytes<0>*)<sym> = t747;

    // 0x14221a122: add edx, 0x224e1
    *(bytes<0>*)<sym> = t748;

    // 0x14221a140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t658;
    *(uint8_t*)0x7fff001fee12 = t659;
    *(uint8_t*)0x7fff001fee11 = t660;
    *(uint64_t*)0x7fff001fee10 = v12989;

    // 0x14221a15c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13027;

    // 0x14221a223: movzx ecx, dil
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x14221a248: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t755;
    *(uint8_t*)0x7fff001fee26 = t756;
    *(uint8_t*)0x7fff001fee25 = t757;
    *(uint8_t*)0x7fff001fee24 = t758;
    *(uint8_t*)0x7fff001fee23 = t759;
    *(uint8_t*)0x7fff001fee22 = t760;
    *(uint8_t*)0x7fff001fee21 = t761;
    *(uint64_t*)0x7fff001fee20 = v13333;

    // 0x14221a2bc: and eax, 0x2a2d9a
    *(bytes<0>*)<sym> = t762;

    // 0x14221a2c6: cmp rdx, rsi
    *(bytes<0>*)<sym> = t763;

    // 0x14221a2cc: or eax, r12d
    *(bytes<0>*)<sym> = t764;

    // 0x14221a2d9: cmp rsi, r12
    *(bytes<0>*)<sym> = t765;

    // 0x14221a2e4: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t766;
    *(uint8_t*)0x7fff001fee46 = t767;
    *(uint8_t*)0x7fff001fee45 = t768;
    *(uint8_t*)0x7fff001fee44 = t769;
    *(uint8_t*)0x7fff001fee43 = t770;
    *(uint8_t*)0x7fff001fee42 = t771;
    *(uint8_t*)0x7fff001fee41 = t772;
    *(uint64_t*)0x7fff001fee40 = v13525;

    // 0x14221a2e7: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t773;
    *(uint8_t*)0x7fff001fee4e = t774;
    *(uint8_t*)0x7fff001fee4d = t775;
    *(uint8_t*)0x7fff001fee4c = t776;
    *(uint8_t*)0x7fff001fee4b = t777;
    *(uint8_t*)0x7fff001fee4a = t778;
    *(uint8_t*)0x7fff001fee49 = t779;
    *(uint64_t*)0x7fff001fee48 = v13160;

    // 0x14221a2eb: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t780;
    *(uint8_t*)0x7fff001fee76 = t781;
    *(uint8_t*)0x7fff001fee75 = t782;
    *(uint8_t*)0x7fff001fee74 = t783;
    *(uint8_t*)0x7fff001fee73 = t784;
    *(uint8_t*)0x7fff001fee72 = t785;
    *(uint8_t*)0x7fff001fee71 = t786;
    *(uint64_t*)0x7fff001fee70 = v13249;

    // 0x14221a2ef: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t787;
    *(uint8_t*)0x7fff001fee8e = t788;
    *(uint8_t*)0x7fff001fee8d = t789;
    *(uint8_t*)0x7fff001fee8c = t790;
    *(uint8_t*)0x7fff001fee8b = t791;
    *(uint8_t*)0x7fff001fee8a = t792;
    *(uint8_t*)0x7fff001fee89 = t793;
    *(uint64_t*)0x7fff001fee88 = v13454;

    // 0x14221a2f7: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t794;
    *(uint8_t*)0x7fff001fef2e = t795;
    *(uint8_t*)0x7fff001fef2d = t796;
    *(uint8_t*)0x7fff001fef2c = t797;
    *(uint8_t*)0x7fff001fef2b = t798;
    *(uint8_t*)0x7fff001fef2a = t799;
    *(uint8_t*)0x7fff001fef29 = t800;
    *(uint64_t*)0x7fff001fef28 = v13571;

    // 0x14221a301: adc r15d, 0
    *(bytes<0>*)<sym> = t801;

    // 0x14221a305: sub r15d, eax
    *(bytes<0>*)<sym> = t802;

    // 0x14221a308: add r15d, 0x1516cd
    *(bytes<0>*)<sym> = t803;

    // 0x14221a33c: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t804;
    *(uint8_t*)0x7fff001fef46 = t805;
    *(uint8_t*)0x7fff001fef45 = t806;
    *(uint8_t*)0x7fff001fef44 = t807;
    *(uint8_t*)0x7fff001fef43 = t808;
    *(uint8_t*)0x7fff001fef42 = t809;
    *(uint8_t*)0x7fff001fef41 = t810;
    *(uint64_t*)0x7fff001fef40 = v13681;

    // 0x14221a38e: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t811;
    *(uint8_t*)0x7fff001fefb6 = t812;
    *(uint8_t*)0x7fff001fefb5 = t813;
    *(uint8_t*)0x7fff001fefb4 = t814;
    *(uint8_t*)0x7fff001fefb3 = t815;
    *(uint8_t*)0x7fff001fefb2 = t816;
    *(uint8_t*)0x7fff001fefb1 = t817;
    *(uint64_t*)0x7fff001fefb0 = v13820;

    // 0x14221a3f6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t818;
    *(uint8_t*)0x7fff001fefde = t819;
    *(uint8_t*)0x7fff001fefdd = t820;
    *(uint8_t*)0x7fff001fefdc = t821;
    *(uint8_t*)0x7fff001fefdb = t822;
    *(uint8_t*)0x7fff001fefda = t823;
    *(uint8_t*)0x7fff001fefd9 = t824;
    *(uint64_t*)0x7fff001fefd8 = v13927;

    // 0x140456612: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x140456617;

    // 0x14045661f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x140456623;

    // 0x1400f866b: push r14
    *(uint8_t*)0x7fff001feff7 = t825;
    *(uint8_t*)0x7fff001feff6 = t826;
    *(uint8_t*)0x7fff001feff5 = t827;
    *(uint8_t*)0x7fff001feff4 = t828;
    *(uint8_t*)0x7fff001feff3 = t829;
    *(uint8_t*)0x7fff001feff2 = t830;
    *(uint8_t*)0x7fff001feff1 = t831;
    *(uint64_t*)0x7fff001feff0 = v14170;

    // 0x1400f866d: push rsi
    *(uint8_t*)0x7fff001fefef = t832;
    *(uint8_t*)0x7fff001fefee = t833;
    *(uint8_t*)0x7fff001fefed = t834;
    *(uint8_t*)0x7fff001fefec = t835;
    *(uint8_t*)0x7fff001fefeb = t836;
    *(uint8_t*)0x7fff001fefea = t837;
    *(uint8_t*)0x7fff001fefe9 = t838;
    *(uint64_t*)0x7fff001fefe8 = v14178;

    // 0x1400f866e: push rdi
    *(uint8_t*)0x7fff001fefe7 = t839;
    *(uint8_t*)0x7fff001fefe6 = t840;
    *(uint8_t*)0x7fff001fefe5 = t841;
    *(uint8_t*)0x7fff001fefe4 = t842;
    *(uint8_t*)0x7fff001fefe3 = t843;
    *(uint8_t*)0x7fff001fefe2 = t844;
    *(uint8_t*)0x7fff001fefe1 = t845;
    *(uint64_t*)0x7fff001fefe0 = v14210;

    // 0x1400f866f: push rbx
    *(uint8_t*)0x7fff001fefdf = t846;
    *(uint8_t*)0x7fff001fefde = t847;
    *(uint8_t*)0x7fff001fefdd = t848;
    *(uint8_t*)0x7fff001fefdc = t849;
    *(uint8_t*)0x7fff001fefdb = t850;
    *(uint8_t*)0x7fff001fefda = t851;
    *(uint8_t*)0x7fff001fefd9 = t852;
    *(uint64_t*)0x7fff001fefd8 = v14208;

    // 0x1400f86a4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t853;

    // 0x1400f86e9: cmp qword ptr [rdx + 8], rsi
    *(bytes<0>*)<sym> = t853;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    *(bytes<0>*)<sym> = t854;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    *(bytes<0>*)<sym> = t855;
```
